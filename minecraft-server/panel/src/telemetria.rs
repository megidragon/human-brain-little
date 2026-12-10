//! Las lecturas en vivo de los cerebros.  Cada segundo, el panel pide por UDP al puerto de cada
//! cerebro (el mismo número que el del protocolo) un resumen, o el detalle si es el bot que se está
//! mirando; el cerebro contesta entre dos tics, después de mandar su acción al mundo
//! (cerebro/interfaz/panel.py).  Sin peticiones, el cerebro no prepara nada.
use base64::Engine;
use eframe::egui;
use serde_json::Value;
use std::collections::{HashMap, VecDeque};
use std::io::ErrorKind;
use std::net::UdpSocket;
use std::sync::{Arc, Mutex};
use std::thread;
use std::time::{Duration, Instant};

/// Lo que se guarda de historia en vivo: una hora.
pub const HISTORIA_S: f64 = 3600.0;
const CADA: Duration = Duration::from_millis(1000);

#[derive(Clone, Debug, PartialEq)]
pub struct Objetivo {
    pub nombre: String,
    pub puerto: u16,
    pub detalle: bool,
}

/// La imagen que llega a la retina (luminancia, una fila tras otra).
pub struct Vista {
    pub ancho: usize,
    pub alto: usize,
    pub pixeles: Vec<u8>,
    /// Ángulo que abarca (horizontal, vertical), en grados.
    pub campo: [f64; 2],
    pub angular: bool,
}

pub struct Poblaciones {
    pub nombres: Vec<String>,
    pub n: Vec<f64>,
}

#[derive(Default)]
pub struct Lectura {
    pub resumen: Option<Value>,
    pub resumen_en: Option<Instant>,
    pub detalle: Option<Value>,
    pub detalle_en: Option<Instant>,
    pub vista: Option<Vista>,
    /// Sube con cada imagen nueva (para rehacer la textura solo entonces).
    pub vista_n: u64,
    pub pops: Option<Vec<f32>>,
    pub poblaciones: Option<Poblaciones>,
    /// Serie -> (segundos desde que se abrió el panel, valor).
    pub historia: HashMap<String, VecDeque<(f64, f32)>>,
}

impl Lectura {
    /// Segundos desde el último resumen (infinito si no ha llegado ninguno).
    pub fn edad(&self) -> f64 {
        self.resumen_en.map_or(f64::INFINITY, |t| t.elapsed().as_secs_f64())
    }

    pub fn viva(&self) -> bool {
        self.edad() < 3.5
    }

    /// La serie de los últimos `ventana_s` segundos, con x = segundos respecto de ahora (negativos).
    pub fn serie(&self, clave: &str, ahora: f64, ventana_s: f64) -> Vec<(f64, f64)> {
        self.historia
            .get(clave)
            .map(|s| s.iter().filter(|(t, _)| *t >= ahora - ventana_s).map(|&(t, v)| (t - ahora, v as f64)).collect())
            .unwrap_or_default()
    }
}

pub struct Compartido {
    pub lecturas: HashMap<String, Lectura>,
    pub objetivos: Vec<Objetivo>,
    pub error: Option<String>,
    pub inicio: Instant,
}

impl Compartido {
    pub fn ahora(&self) -> f64 {
        self.inicio.elapsed().as_secs_f64()
    }
}

pub struct Telemetria {
    pub datos: Arc<Mutex<Compartido>>,
}

impl Telemetria {
    pub fn arrancar(ctx: egui::Context) -> Telemetria {
        let datos = Arc::new(Mutex::new(Compartido {
            lecturas: HashMap::new(),
            objetivos: Vec::new(),
            error: None,
            inicio: Instant::now(),
        }));
        let d2 = datos.clone();
        thread::Builder::new()
            .name("lecturas".into())
            .spawn(move || bucle(d2, ctx))
            .expect("no se pudo arrancar el hilo de las lecturas");
        Telemetria { datos }
    }

    pub fn fijar_objetivos(&self, objetivos: Vec<Objetivo>) {
        let mut d = self.datos.lock().unwrap();
        if d.objetivos != objetivos {
            d.objetivos = objetivos;
        }
    }
}

fn bucle(datos: Arc<Mutex<Compartido>>, ctx: egui::Context) {
    let sock = match UdpSocket::bind("127.0.0.1:0") {
        Ok(s) => s,
        Err(e) => {
            datos.lock().unwrap().error = Some(format!("no se pudo abrir un socket UDP: {e}"));
            return;
        }
    };
    let _ = sock.set_read_timeout(Some(Duration::from_millis(100)));
    let mut enviado: HashMap<String, (Instant, bool)> = HashMap::new();
    let mut buf = vec![0u8; 65536];
    loop {
        let (objetivos, sin_nombres): (Vec<Objetivo>, Vec<bool>) = {
            let d = datos.lock().unwrap();
            let o = d.objetivos.clone();
            let s = o.iter().map(|o| d.lecturas.get(&o.nombre).is_none_or(|l| l.poblaciones.is_none())).collect();
            (o, s)
        };
        let ahora = Instant::now();
        for (o, faltan) in objetivos.iter().zip(sin_nombres) {
            let toca = match enviado.get(&o.nombre) {
                None => true,
                Some((t, det)) => ahora.duration_since(*t) >= CADA || *det != o.detalle,
            };
            if toca {
                let msg: &[u8] = match (o.detalle, faltan) {
                    (true, true) => br#"{"pide":"detalle","nombres":true}"#,
                    (true, false) => br#"{"pide":"detalle"}"#,
                    _ => br#"{"pide":"resumen"}"#,
                };
                let _ = sock.send_to(msg, ("127.0.0.1", o.puerto));
                enviado.insert(o.nombre.clone(), (ahora, o.detalle));
            }
        }
        match sock.recv_from(&mut buf) {
            Ok((n, origen)) => {
                if let Ok(v) = serde_json::from_slice::<Value>(&buf[..n]) {
                    // cada respuesta es del bot cuyo puerto la manda (el nombre del mensaje es el de su carpeta)
                    let quien = objetivos.iter().find(|o| o.puerto == origen.port()).map(|o| o.nombre.clone());
                    recibir(&datos, v, quien);
                    ctx.request_repaint();
                }
            }
            Err(e) if matches!(e.kind(), ErrorKind::WouldBlock | ErrorKind::TimedOut) => {}
            // en Windows, mandar a un puerto donde no escucha nadie se paga con un error al leer
            Err(_) => thread::sleep(Duration::from_millis(20)),
        }
    }
}

fn recibir(datos: &Arc<Mutex<Compartido>>, v: Value, quien: Option<String>) {
    let Some(nombre) = quien.or_else(|| v.get("nombre").and_then(|n| n.as_str()).map(String::from)) else {
        return;
    };
    let tipo = v.get("tipo").and_then(|t| t.as_str()).unwrap_or("").to_string();
    let mut d = datos.lock().unwrap();
    let t = d.ahora();
    let l = d.lecturas.entry(nombre).or_default();
    match tipo.as_str() {
        "resumen" => {
            apuntar(l, t, &v);
            l.resumen = Some(v);
            l.resumen_en = Some(Instant::now());
        }
        "detalle" => {
            if let Some(vista) = v.get("vista").and_then(leer_vista) {
                l.vista = Some(vista);
                l.vista_n += 1;
            }
            l.pops = v
                .get("pops")
                .and_then(|p| p.as_array())
                .map(|a| a.iter().map(|x| x.as_f64().map_or(f32::NAN, |x| x as f32)).collect());
            l.detalle = Some(v);
            l.detalle_en = Some(Instant::now());
        }
        "poblaciones" => {
            let nombres: Vec<String> = v
                .get("nombres")
                .and_then(|n| n.as_array())
                .map(|a| a.iter().filter_map(|x| x.as_str().map(String::from)).collect())
                .unwrap_or_default();
            let n: Vec<f64> = v
                .get("n")
                .and_then(|n| n.as_array())
                .map(|a| a.iter().map(|x| x.as_f64().unwrap_or(0.0)).collect())
                .unwrap_or_default();
            if !nombres.is_empty() && nombres.len() == n.len() {
                l.poblaciones = Some(Poblaciones { nombres, n });
            }
        }
        _ => {}
    }
}

fn leer_vista(v: &Value) -> Option<Vista> {
    let forma = v.get("forma")?.as_array()?;
    let (alto, ancho) = (forma.first()?.as_u64()? as usize, forma.get(1)?.as_u64()? as usize);
    let pixeles = base64::engine::general_purpose::STANDARD.decode(v.get("b64")?.as_str()?).ok()?;
    if pixeles.len() != alto * ancho || ancho == 0 {
        return None;
    }
    let campo = v
        .get("campo")
        .and_then(|c| c.as_array())
        .and_then(|c| Some([c.first()?.as_f64()?, c.get(1)?.as_f64()?]))
        .unwrap_or([120.0, 90.0]);
    let angular = v.get("proyeccion").and_then(|p| p.as_str()) == Some("angular");
    Some(Vista { ancho, alto, pixeles, campo, angular })
}

/// Lo que se guarda de cada resumen para las gráficas en vivo.
fn apuntar(l: &mut Lectura, t: f64, v: &Value) {
    let mut poner = |clave: String, x: Option<f64>| {
        if let Some(x) = x.filter(|x| x.is_finite()) {
            let s = l.historia.entry(clave).or_default();
            s.push_back((t, x as f32));
            while s.front().is_some_and(|(t0, _)| *t0 < t - HISTORIA_S) {
                s.pop_front();
            }
        }
    };
    poner("velocidad".into(), v.get("velocidad").and_then(|x| x.as_f64()));
    for grupo in ["animo", "quimica", "sistemas"] {
        if let Some(o) = v.get(grupo).and_then(|g| g.as_object()) {
            for (k, x) in o {
                poner(format!("{grupo}.{k}"), x.as_f64());
            }
        }
    }
    if let Some(c) = v.get("cuerpo").filter(|c| c.is_object()) {
        for (clave, ruta) in CUERPO {
            poner(format!("cuerpo.{clave}"), c.pointer(ruta).and_then(|x| x.as_f64()));
        }
    }
}

/// Las variables del cuerpo que se siguen en el tiempo: (clave, ruta en el medio interno).
pub const CUERPO: [(&str, &str); 10] = [
    ("temperatura", "/temperatura/central"),
    ("hambre", "/energia/hambre"),
    ("glucosa", "/energia/glucosa"),
    ("cansancio", "/cansancio/indice"),
    ("salud", "/salud"),
    ("frecuencia", "/circulacion/frecuencia"),
    ("cortisol", "/hormonas/cortisol"),
    ("melatonina", "/hormonas/melatonina"),
    ("malestar", "/enfermedad/malestar"),
    ("adrenalina", "/circulacion/adrenalina"),
];
