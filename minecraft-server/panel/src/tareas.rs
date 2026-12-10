//! Órdenes de versiones.py en segundo plano (crear, clonar, quitar o montar cerebros; guardar
//! versiones), con su salida para enseñarla.
use std::io::{BufRead, BufReader, Read};
use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};
use std::sync::{Arc, Mutex};
use std::thread;
use std::time::Instant;

use eframe::egui;

/// Que los procesos hijos no abran una ventana de consola en Windows.
pub fn sin_ventana(cmd: &mut Command) {
    #[cfg(windows)]
    {
        use std::os::windows::process::CommandExt;
        cmd.creation_flags(0x0800_0000); // CREATE_NO_WINDOW
    }
    #[cfg(not(windows))]
    let _ = cmd;
}

pub struct Tarea {
    pub titulo: String,
    pub orden: String,
    pub salida: Arc<Mutex<Vec<(bool, String)>>>,
    pub fin: Arc<Mutex<Option<Result<(), String>>>>,
    pub inicio: Instant,
    pub atendida: bool,
}

impl Tarea {
    /// python -u versiones.py ARGS, desde la carpeta del servidor.
    pub fn versiones(titulo: &str, python: &str, servidor: &Path, args: Vec<String>, ctx: egui::Context) -> Tarea {
        let salida = Arc::new(Mutex::new(Vec::new()));
        let fin = Arc::new(Mutex::new(None));
        let orden = format!("python versiones.py {}", args.iter().map(|a| citar(a)).collect::<Vec<_>>().join(" "));
        let (s2, f2, python, servidor) = (salida.clone(), fin.clone(), python.to_string(), PathBuf::from(servidor));
        thread::spawn(move || {
            let mut cmd = Command::new(&python);
            cmd.arg("-u")
                .arg("versiones.py")
                .args(&args)
                .current_dir(&servidor)
                .env("PYTHONIOENCODING", "utf-8")
                .stdin(Stdio::null())
                .stdout(Stdio::piped())
                .stderr(Stdio::piped());
            sin_ventana(&mut cmd);
            let r = match cmd.spawn() {
                Err(e) => Err(format!("no se pudo ejecutar {python}: {e}")),
                Ok(mut h) => {
                    let err = h.stderr.take().unwrap();
                    let s3 = s2.clone();
                    let c2 = ctx.clone();
                    let t = thread::spawn(move || leer_a(err, s3, true, c2));
                    leer_a(h.stdout.take().unwrap(), s2.clone(), false, ctx.clone());
                    let _ = t.join();
                    match h.wait() {
                        Ok(st) if st.success() => Ok(()),
                        Ok(st) => Err(format!("terminó con código {}", st.code().unwrap_or(-1))),
                        Err(e) => Err(e.to_string()),
                    }
                }
            };
            *f2.lock().unwrap() = Some(r);
            ctx.request_repaint();
        });
        Tarea { titulo: titulo.to_string(), orden, salida, fin, inicio: Instant::now(), atendida: false }
    }

    pub fn terminada(&self) -> bool {
        self.fin.lock().unwrap().is_some()
    }

    pub fn resultado(&self) -> Option<Result<(), String>> {
        self.fin.lock().unwrap().clone()
    }
}

fn citar(a: &str) -> String {
    if a.is_empty() || a.contains(' ') { format!("\"{a}\"") } else { a.to_string() }
}

fn leer_a<R: Read>(r: R, salida: Arc<Mutex<Vec<(bool, String)>>>, error: bool, ctx: egui::Context) {
    let mut br = BufReader::new(r);
    let mut buf = Vec::new();
    loop {
        buf.clear();
        match br.read_until(b'\n', &mut buf) {
            Ok(0) | Err(_) => break,
            Ok(_) => {
                let s = String::from_utf8_lossy(&buf).trim_end_matches(['\r', '\n']).to_string();
                salida.lock().unwrap().push((error, s));
                ctx.request_repaint();
            }
        }
    }
}
