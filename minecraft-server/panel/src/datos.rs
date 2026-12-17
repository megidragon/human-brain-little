//! Lo que hay en disco: config/cerebro.json, las plantillas (cerebros recién desarrollados de cada
//! escala y semilla), las versiones guardadas y los cerebros guardados de los bots.
use serde_json::{Map, Value};
use std::collections::HashMap;
use std::fs;
use std::path::{Path, PathBuf};
use std::time::SystemTime;

#[derive(Clone, Debug, PartialEq)]
pub struct BotCfg {
    pub nombre: String,
    pub escala: f64,
    pub semilla: i64,
    pub puerto: u16,
    pub hilos: i64,
    pub deglucion: String,
    pub color: i64,
    pub plasticidad: Option<f64>,
    /// "cpu" o "gpu": dónde corre la red del cerebro.
    pub dispositivo: String,
    /// El programa que hace de cerebro (python -m PROGRAMA): "cerebro.interfaz", la red, u otro, como
    /// "entrenamiento.minecraft", el maestro del entrenamiento, que mueve el cuerpo sin red.
    pub programa: String,
    /// false: un bot de visita, del que no se ocupan ni el cuidador ni la Madre (si tiene red, se apunta
    /// igual en registros/, con «solo» en la columna del cuidador).
    pub criar: bool,
}

impl BotCfg {
    /// Lo mueve otro programa, sin red: no tiene lecturas, ni cerebro guardado, ni ajustes de cerebro.
    pub fn sin_red(&self) -> bool {
        self.programa != "cerebro.interfaz"
    }
}

/// config/cerebro.json, tal cual (se conservan las claves que el panel no conoce).
pub struct Config {
    pub ruta: PathBuf,
    pub valor: Value,
    pub error: Option<String>,
    mtime: Option<SystemTime>,
}

impl Config {
    pub fn leer(servidor: &Path) -> Config {
        let mut c = Config {
            ruta: servidor.join("config").join("cerebro.json"),
            valor: Value::Object(Map::new()),
            error: None,
            mtime: None,
        };
        c.recargar();
        c
    }

    fn recargar(&mut self) {
        self.mtime = fs::metadata(&self.ruta).and_then(|m| m.modified()).ok();
        match fs::read_to_string(&self.ruta) {
            Ok(s) => match serde_json::from_str::<Value>(&s) {
                Ok(v) if v.is_object() => {
                    self.valor = v;
                    self.error = None;
                }
                Ok(_) => self.error = Some("config/cerebro.json no es un objeto JSON".into()),
                // el mod puede estar escribiéndolo justo ahora: se vuelve a leer en el próximo cambio
                Err(e) => self.error = Some(format!("config/cerebro.json: {e}")),
            },
            Err(_) => {
                self.error =
                    Some("no hay config/cerebro.json: arranca el servidor una vez para que el mod la cree".into())
            }
        }
    }

    /// Vuelve a leerla si cambió en disco (la reescriben el mod y versiones.py).
    pub fn recargar_si_cambio(&mut self) -> bool {
        let m = fs::metadata(&self.ruta).and_then(|m| m.modified()).ok();
        if m != self.mtime || self.error.is_some() {
            self.recargar();
            true
        } else {
            false
        }
    }

    pub fn bots(&self) -> Vec<BotCfg> {
        let Some(lista) = self.valor.get("bots").and_then(|b| b.as_array()) else {
            return Vec::new();
        };
        lista
            .iter()
            .filter_map(|b| {
                Some(BotCfg {
                    nombre: b.get("nombre")?.as_str()?.to_string(),
                    escala: b.get("escala").and_then(|v| v.as_f64()).unwrap_or(0.02),
                    semilla: b.get("semilla").and_then(|v| v.as_i64()).unwrap_or(1),
                    puerto: b.get("puerto").and_then(|v| v.as_u64()).unwrap_or(8771) as u16,
                    hilos: b.get("hilos").and_then(|v| v.as_i64()).unwrap_or(2),
                    deglucion: b.get("deglucion").and_then(|v| v.as_str()).unwrap_or("refleja").to_string(),
                    color: b.get("color").and_then(|v| v.as_i64()).unwrap_or(0),
                    plasticidad: b.get("plasticidad").and_then(|v| v.as_f64()),
                    dispositivo: b.get("dispositivo").and_then(|v| v.as_str()).unwrap_or("cpu").to_lowercase(),
                    programa: b
                        .get("programa")
                        .and_then(|v| v.as_str())
                        .map(str::trim)
                        .filter(|s| !s.is_empty())
                        .unwrap_or("cerebro.interfaz")
                        .to_string(),
                    criar: b.get("criar").and_then(|v| v.as_bool()).unwrap_or(true),
                })
            })
            .collect()
    }

    pub fn booleano(&self, clave: &str, omision: bool) -> bool {
        self.valor.get(clave).and_then(|v| v.as_bool()).unwrap_or(omision)
    }

    pub fn texto(&self, clave: &str, omision: &str) -> String {
        self.valor.get(clave).and_then(|v| v.as_str()).unwrap_or(omision).to_string()
    }

    pub fn numero(&self, clave: &str, omision: f64) -> f64 {
        self.valor.get(clave).and_then(|v| v.as_f64()).unwrap_or(omision)
    }

    pub fn tiene_casa(&self) -> bool {
        self.valor.get("casa").is_some_and(|v| !v.is_null())
    }

    /// La carpeta del código con que arrancan los cerebros (la que contiene el paquete cerebro).
    pub fn raiz(&self, servidor: &Path) -> PathBuf {
        let r = self.texto("raiz", "..");
        let p = Path::new(&r);
        if p.is_absolute() { p.to_path_buf() } else { servidor.join(p) }
    }

    /// Segundos de cerebro de un día del mundo (24.000 tics).
    pub fn dia_s(&self) -> f64 {
        24000.0 * self.numero("dtMs", 50.0) / 1000.0
    }

    pub fn fijar(&mut self, clave: &str, v: Value) -> Result<(), String> {
        if let Some(o) = self.valor.as_object_mut() {
            o.insert(clave.to_string(), v);
        }
        self.escribir()
    }

    /// Cambia un ajuste de un bot (None lo quita: vuelve al valor por omisión).
    pub fn fijar_bot(&mut self, nombre: &str, clave: &str, v: Option<Value>) -> Result<(), String> {
        let bots = self.valor.get_mut("bots").and_then(|b| b.as_array_mut()).ok_or("no hay lista de bots")?;
        let b = bots
            .iter_mut()
            .find(|b| b.get("nombre").and_then(|n| n.as_str()) == Some(nombre))
            .and_then(|b| b.as_object_mut())
            .ok_or(format!("no hay ningún bot {nombre}"))?;
        match v {
            Some(v) => {
                b.insert(clave.to_string(), v);
            }
            None => {
                b.remove(clave);
            }
        }
        self.escribir()
    }

    fn escribir(&mut self) -> Result<(), String> {
        let s = serde_json::to_string_pretty(&self.valor).map_err(|e| e.to_string())?;
        let tmp = self.ruta.with_extension("json.tmp");
        fs::write(&tmp, s).map_err(|e| format!("no se pudo escribir {}: {e}", tmp.display()))?;
        fs::rename(&tmp, &self.ruta).map_err(|e| format!("no se pudo guardar {}: {e}", self.ruta.display()))?;
        self.mtime = fs::metadata(&self.ruta).and_then(|m| m.modified()).ok();
        Ok(())
    }
}

/// meta.txt de un cerebro guardado: escala, semilla, N y firma.
pub fn leer_meta(carpeta: &Path) -> Option<HashMap<String, String>> {
    let s = fs::read_to_string(carpeta.join("meta.txt")).ok()?;
    Some(
        s.lines()
            .filter_map(|l| l.split_once('='))
            .map(|(k, v)| (k.trim().to_string(), v.trim().to_string()))
            .collect(),
    )
}

fn meta_f(m: &HashMap<String, String>, k: &str) -> Option<f64> {
    m.get(k)?.parse().ok()
}

#[derive(Clone, Debug)]
pub struct Plantilla {
    pub escala: f64,
    pub semilla: i64,
    pub n: u64,
}

/// Los cerebros recién desarrollados que hay (resultados/estado_adulto_E[_sS]): con ellos nace un bot nuevo.
pub fn plantillas(raiz: &Path) -> Vec<Plantilla> {
    let mut out = Vec::new();
    if let Ok(rd) = fs::read_dir(raiz.join("resultados")) {
        for e in rd.flatten() {
            let nombre = e.file_name().to_string_lossy().to_string();
            if !nombre.starts_with("estado_adulto_") {
                continue;
            }
            if let Some(m) = leer_meta(&e.path())
                && let (Some(escala), Some(semilla)) = (meta_f(&m, "escala"), meta_f(&m, "semilla"))
            {
                out.push(Plantilla { escala, semilla: semilla as i64, n: meta_f(&m, "N").unwrap_or(0.0) as u64 });
            }
        }
    }
    out.sort_by(|a, b| a.escala.total_cmp(&b.escala).then(a.semilla.cmp(&b.semilla)));
    out
}

#[derive(Clone, Debug)]
pub struct CerebroVersion {
    pub nombre: String,
    pub escala: f64,
    pub semilla: i64,
    pub n: u64,
    pub dias: f64,
}

#[derive(Clone, Debug)]
pub struct Version {
    pub nombre: String,
    pub fecha: String,
    pub nota: String,
    pub cerebros: Vec<CerebroVersion>,
}

/// Las versiones guardadas con versiones.py (versiones/NOMBRE/version.json).
pub fn versiones(servidor: &Path) -> Vec<Version> {
    let mut out = Vec::new();
    let Ok(rd) = fs::read_dir(servidor.join("versiones")) else {
        return out;
    };
    for e in rd.flatten() {
        let Ok(s) = fs::read_to_string(e.path().join("version.json")) else {
            continue;
        };
        let Ok(v) = serde_json::from_str::<Value>(&s) else {
            continue;
        };
        let dt = v.pointer("/mundo/dtMs").and_then(|x| x.as_f64()).unwrap_or(50.0);
        let dia = 24000.0 * dt / 1000.0;
        let mut cerebros = Vec::new();
        if let Some(cs) = v.get("cerebros").and_then(|c| c.as_object()) {
            for (n, c) in cs {
                cerebros.push(CerebroVersion {
                    nombre: n.clone(),
                    escala: c.get("escala").and_then(|x| x.as_f64()).unwrap_or(0.0),
                    semilla: c.get("semilla").and_then(|x| x.as_i64()).unwrap_or(1),
                    n: c.get("N").and_then(|x| x.as_u64()).unwrap_or(0),
                    dias: c.get("t_s").and_then(|x| x.as_f64()).unwrap_or(0.0) / dia,
                });
            }
        }
        out.push(Version {
            nombre: v
                .get("version")
                .and_then(|x| x.as_str())
                .map(String::from)
                .unwrap_or_else(|| e.file_name().to_string_lossy().to_string()),
            fecha: v.get("fecha").and_then(|x| x.as_str()).unwrap_or("").replace('T', " "),
            nota: v.get("nota").and_then(|x| x.as_str()).unwrap_or("").to_string(),
            cerebros,
        });
    }
    out.sort_by(|a, b| b.fecha.cmp(&a.fecha));
    out
}

#[derive(Clone, Debug)]
pub struct Guardado {
    pub nombre: String,
    pub escala: f64,
    pub semilla: i64,
    pub n: u64,
    pub dias: Option<f64>,
    pub hace_s: Option<f64>,
}

/// Los cerebros guardados de los bots (cerebros/NOMBRE/ultimo), estén o no en la configuración.
pub fn guardados(servidor: &Path, dia_s: f64) -> Vec<Guardado> {
    let mut out = Vec::new();
    let Ok(rd) = fs::read_dir(servidor.join("cerebros")) else {
        return out;
    };
    for e in rd.flatten() {
        let ultimo = e.path().join("ultimo");
        let Some(m) = leer_meta(&ultimo) else {
            continue;
        };
        let t = fs::read_to_string(ultimo.join("cerebro.json"))
            .ok()
            .and_then(|s| serde_json::from_str::<Value>(&s).ok())
            .and_then(|v| v.get("t").and_then(|t| t.as_f64()));
        let hace_s = fs::metadata(ultimo.join("cerebro.json"))
            .and_then(|m| m.modified())
            .ok()
            .and_then(|m| SystemTime::now().duration_since(m).ok())
            .map(|d| d.as_secs_f64());
        out.push(Guardado {
            nombre: e.file_name().to_string_lossy().to_string(),
            escala: meta_f(&m, "escala").unwrap_or(0.0),
            semilla: meta_f(&m, "semilla").unwrap_or(1.0) as i64,
            n: meta_f(&m, "N").unwrap_or(0.0) as u64,
            dias: t.map(|t| t / 1000.0 / dia_s),
            hace_s,
        });
    }
    out.sort_by_key(|a| a.nombre.to_lowercase());
    out
}

/// true si un servidor tiene abierto el mundo (Minecraft bloquea session.lock mientras vive).
pub fn en_marcha(servidor: &Path) -> bool {
    let Ok(rd) = fs::read_dir(servidor) else {
        return false;
    };
    rd.flatten().any(|e| {
        let p = e.path().join("session.lock");
        p.is_file() && bloqueado(&p)
    })
}

fn bloqueado(p: &Path) -> bool {
    match fs::File::open(p) {
        Err(e) => e.kind() == std::io::ErrorKind::PermissionDenied,
        Ok(f) => match f.try_lock() {
            Ok(()) => {
                let _ = f.unlock();
                false
            }
            Err(fs::TryLockError::WouldBlock) => true,
            Err(_) => false,
        },
    }
}

/// Un nombre de bot como el de un jugador: de 3 a 16 letras, cifras o _.
pub fn nombre_valido(n: &str) -> bool {
    (3..=16).contains(&n.chars().count()) && n.chars().all(|c| c.is_ascii_alphanumeric() || c == '_')
}
