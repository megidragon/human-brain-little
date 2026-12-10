//! El proceso del servidor de Minecraft: arrancarlo (como start.ps1, con el Java de runtime/), su
//! consola y pararlo con «stop», que guarda y cierra cada cerebro.  Si el servidor ya estaba en
//! marcha cuando se abrió el panel, no hay consola que gobernar: se sigue logs/latest.log.
use std::fs;
use std::io::{BufRead, BufReader, Read, Seek, SeekFrom, Write};
use std::path::PathBuf;
use std::process::{Child, ChildStdin, Command, Stdio};
use std::sync::mpsc::{self, Receiver, Sender, TryRecvError};
use std::thread;
use std::time::{Duration, Instant};

use crate::datos;
use crate::tareas::sin_ventana;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Estado {
    Parado,
    Arrancando,
    EnMarcha,
    Parando,
    /// En marcha, pero no lo arrancó este panel (no hay consola: se lee logs/latest.log).
    Fuera,
}

/// Una línea de la consola: «[11:19:07] [Server thread/INFO]: Madre: Ana llora (voz 0.31); le habla».
#[derive(Clone, Debug)]
pub struct Linea {
    pub hora: String,
    pub nivel: String,
    pub texto: String,
}

pub fn partir(l: &str) -> Linea {
    let l = l.trim_end();
    if l.len() > 11 && l.starts_with('[') && l.as_bytes().get(9) == Some(&b']') {
        let hora = l[1..9].to_string();
        let resto = &l[10..];
        if let Some(fin) = resto.find("]: ") {
            let cab = resto[..fin].trim_start_matches(" [");
            let nivel = cab.rsplit('/').next().unwrap_or("").to_string();
            return Linea { hora, nivel, texto: resto[fin + 3..].to_string() };
        }
    }
    Linea { hora: String::new(), nivel: String::new(), texto: l.to_string() }
}

pub struct Servidor {
    pub carpeta: PathBuf,
    pub estado: Estado,
    pub memoria: String,
    pub error: Option<String>,
    pub desde: Option<Instant>,
    hijo: Option<Child>,
    entrada: Option<ChildStdin>,
    rx: Option<Receiver<String>>,
    cola: Option<Cola>,
    sondeo: Instant,
}

impl Servidor {
    pub fn nuevo(carpeta: PathBuf) -> Servidor {
        Servidor {
            carpeta,
            estado: Estado::Parado,
            memoria: "3G".into(),
            error: None,
            desde: None,
            hijo: None,
            entrada: None,
            rx: None,
            cola: None,
            sondeo: Instant::now() - Duration::from_secs(60),
        }
    }

    /// true si este panel arrancó el servidor (y puede mandarle órdenes).
    pub fn propio(&self) -> bool {
        self.hijo.is_some()
    }

    /// Se le pueden mandar órdenes ahora mismo.
    pub fn atiende(&self) -> bool {
        self.propio() && self.estado == Estado::EnMarcha
    }

    pub fn java(&self) -> Option<PathBuf> {
        let exe = if cfg!(windows) { "java.exe" } else { "java" };
        fs::read_dir(self.carpeta.join("runtime"))
            .ok()?
            .flatten()
            .map(|e| e.path().join("bin").join(exe))
            .find(|p| p.is_file())
    }

    pub fn arrancar(&mut self) -> Result<(), String> {
        if self.hijo.is_some() || self.estado == Estado::Fuera || datos::en_marcha(&self.carpeta) {
            return Err("el servidor ya está en marcha".into());
        }
        let jar = "fabric-server-launch.jar";
        if !self.carpeta.join(jar).is_file() {
            return Err(format!("no está {jar} en {}", self.carpeta.display()));
        }
        let java =
            self.java().ok_or("no se encontró Java en runtime/ (ver docs/MINECRAFT.md, «Montarlo desde cero»)")?;
        let m = self.memoria.trim().to_string();
        if m.is_empty() || !m.chars().all(|c| c.is_ascii_alphanumeric()) {
            return Err("la memoria es algo como 3G o 4096M".into());
        }
        let mut cmd = Command::new(java);
        cmd.current_dir(&self.carpeta)
            .args([
                format!("-Xms{m}"),
                format!("-Xmx{m}"),
                "-Dstdout.encoding=UTF-8".into(),
                "-Dstderr.encoding=UTF-8".into(),
                "-jar".into(),
                jar.into(),
                "nogui".into(),
            ])
            .stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(Stdio::piped());
        sin_ventana(&mut cmd);
        let mut hijo = cmd.spawn().map_err(|e| format!("no se pudo arrancar Java: {e}"))?;
        let (tx, rx) = mpsc::channel();
        leer_lineas(hijo.stdout.take().unwrap(), tx.clone());
        leer_lineas(hijo.stderr.take().unwrap(), tx);
        self.entrada = hijo.stdin.take();
        self.hijo = Some(hijo);
        self.rx = Some(rx);
        self.cola = None;
        self.estado = Estado::Arrancando;
        self.desde = Some(Instant::now());
        self.error = None;
        Ok(())
    }

    /// Una orden de consola (sin la barra: «cerebro guardar»).
    pub fn orden(&mut self, linea: &str) -> Result<(), String> {
        let e = self.entrada.as_mut().ok_or("el panel no tiene la consola de este servidor")?;
        e.write_all(format!("{}\n", linea.trim().trim_start_matches('/')).as_bytes())
            .and_then(|_| e.flush())
            .map_err(|e| format!("no se pudo escribir en la consola: {e}"))
    }

    /// «stop»: el mod guarda y cierra cada cerebro antes de que el servidor se apague.
    pub fn parar(&mut self) -> Result<(), String> {
        self.orden("stop")?;
        self.estado = Estado::Parando;
        Ok(())
    }

    /// Lo último que queda si el servidor no responde (los cerebros no se guardan).
    pub fn matar(&mut self) {
        if let Some(h) = self.hijo.as_mut() {
            let _ = h.kill();
        }
    }

    /// Las líneas nuevas de la consola; de paso, el estado del proceso.
    pub fn actualizar(&mut self) -> Vec<String> {
        let mut nuevas = Vec::new();
        let mut cerrado = false;
        if let Some(rx) = &self.rx {
            loop {
                match rx.try_recv() {
                    Ok(l) => nuevas.push(l),
                    Err(TryRecvError::Empty) => break,
                    Err(TryRecvError::Disconnected) => {
                        cerrado = true;
                        break;
                    }
                }
            }
        }
        if self.estado == Estado::Arrancando && nuevas.iter().any(|l| l.contains("Done (")) {
            self.estado = Estado::EnMarcha;
        }
        if let Some(h) = self.hijo.as_mut() {
            if let Ok(Some(st)) = h.try_wait()
                && (cerrado || self.rx.is_none())
            {
                if self.estado != Estado::Parando {
                    self.error = Some(match st.code() {
                        Some(c) => format!("el servidor se cerró solo (código {c}): mira la consola"),
                        None => "el servidor se cerró solo".into(),
                    });
                }
                self.hijo = None;
                self.entrada = None;
                self.rx = None;
                self.estado = Estado::Parado;
                self.desde = None;
                self.sondeo = Instant::now();
            }
        } else if self.sondeo.elapsed() >= Duration::from_secs(2) {
            self.sondeo = Instant::now();
            let fuera = datos::en_marcha(&self.carpeta);
            if fuera && self.estado == Estado::Parado {
                self.estado = Estado::Fuera;
                self.cola = Some(Cola::nueva(self.carpeta.join("logs").join("latest.log")));
            } else if !fuera && self.estado == Estado::Fuera {
                self.estado = Estado::Parado;
                self.cola = None;
            }
        }
        if let Some(c) = self.cola.as_mut() {
            nuevas.extend(c.leer());
        }
        nuevas
    }
}

fn leer_lineas<R: Read + Send + 'static>(r: R, tx: Sender<String>) {
    thread::spawn(move || {
        let mut br = BufReader::new(r);
        let mut buf = Vec::new();
        loop {
            buf.clear();
            match br.read_until(b'\n', &mut buf) {
                Ok(0) | Err(_) => break,
                Ok(_) => {
                    let s = String::from_utf8_lossy(&buf).trim_end_matches(['\r', '\n']).to_string();
                    if tx.send(s).is_err() {
                        break;
                    }
                }
            }
        }
    });
}

/// Lo que se va añadiendo a un archivo de registro (sin dejarlo abierto: el servidor lo rota).
struct Cola {
    ruta: PathBuf,
    pos: u64,
    resto: Vec<u8>,
    a_medias: bool,
}

impl Cola {
    fn nueva(ruta: PathBuf) -> Cola {
        let largo = fs::metadata(&ruta).map(|m| m.len()).unwrap_or(0);
        let pos = largo.saturating_sub(96 * 1024);
        Cola { ruta, pos, resto: Vec::new(), a_medias: pos > 0 }
    }

    fn leer(&mut self) -> Vec<String> {
        let mut out = Vec::new();
        let Ok(mut f) = fs::File::open(&self.ruta) else {
            return out;
        };
        let largo = f.metadata().map(|m| m.len()).unwrap_or(0);
        if largo < self.pos {
            self.pos = 0;
            self.resto.clear();
            self.a_medias = false;
        }
        if largo == self.pos || f.seek(SeekFrom::Start(self.pos)).is_err() {
            return out;
        }
        let mut nuevo = Vec::new();
        if let Ok(n) = f.take(4 * 1024 * 1024).read_to_end(&mut nuevo) {
            self.pos += n as u64;
        }
        self.resto.extend_from_slice(&nuevo);
        while let Some(i) = self.resto.iter().position(|&b| b == b'\n') {
            let linea: Vec<u8> = self.resto.drain(..=i).collect();
            if self.a_medias {
                self.a_medias = false;
                continue;
            }
            out.push(String::from_utf8_lossy(&linea).trim_end_matches(['\r', '\n']).to_string());
        }
        out
    }
}
