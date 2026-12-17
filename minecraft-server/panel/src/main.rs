//! Panel de control del servidor de Minecraft de los cerebros.
//!
//! Arranca y para el servidor, elige cuántos bots viven en él y con qué cerebro (uno nuevo, a partir
//! de las plantillas ya desarrolladas, o la copia de uno guardado), levanta a la Madre y enseña en
//! vivo cómo va cada cerebro: lo que ve, la actividad de su red, su química y su cuerpo.  Las
//! lecturas las prepara cada cerebro entre dos tics y solo mientras el panel las pide
//! (cerebro/interfaz/panel.py); el detalle, solo del bot que se está mirando.
//!
//!     panel [--servidor CARPETA] [--arrancar] [--bot NOMBRE] [--pestana NOMBRE]
//!           [--abrir nuevo|versiones|tareas] [--captura ARCHIVO.png [--tras S]]
//!
//! Sin --servidor busca la carpeta del servidor en la carpeta actual y por encima del ejecutable
//! (minecraft-server/panel/target/release/panel.exe -> minecraft-server).  --arrancar arranca el
//! servidor al abrirse, como «▶ Arrancar», si no está ya en marcha.  --bot y --pestana abren
//! un bot y una de sus pestañas; --abrir, uno de los diálogos.  --captura guarda una imagen de la
//! ventana a los S segundos (4 por omisión) y cierra el panel: sirve para probarlo.
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

mod app;
mod datos;
mod estilo;
mod graficos;
mod registros;
mod servidor;
mod tareas;
mod telemetria;
mod vistas;

use eframe::egui;
use std::path::{Path, PathBuf};

#[derive(Default)]
pub struct Opciones {
    pub servidor: PathBuf,
    pub captura: Option<PathBuf>,
    pub tras_s: f64,
    pub bot: Option<String>,
    pub pestana: Option<String>,
    pub abrir: Option<String>,
    /// Arrancar el servidor nada más abrirse, como el botón «▶ Arrancar».
    pub arrancar: bool,
}

fn es_servidor(p: &Path) -> bool {
    p.join("fabric-server-launch.jar").is_file()
        || p.join("config").join("cerebro.json").is_file()
        || p.join("versiones.py").is_file()
}

fn buscar_servidor() -> PathBuf {
    if let Ok(d) = std::env::current_dir()
        && es_servidor(&d)
    {
        return d;
    }
    if let Ok(exe) = std::env::current_exe()
        && let Some(a) = exe.ancestors().skip(1).find(|a| es_servidor(a))
    {
        return a.to_path_buf();
    }
    std::env::current_dir().unwrap_or_else(|_| PathBuf::from("."))
}

fn leer_opciones() -> Result<Opciones, String> {
    let mut op = Opciones { tras_s: 4.0, ..Default::default() };
    let mut servidor = None;
    let mut args = std::env::args().skip(1);
    while let Some(a) = args.next() {
        let mut valor = || args.next().ok_or(format!("falta el valor de {a}"));
        match a.as_str() {
            "--servidor" => servidor = Some(PathBuf::from(valor()?)),
            "--captura" => op.captura = Some(PathBuf::from(valor()?)),
            "--tras" => op.tras_s = valor()?.parse().map_err(|_| "--tras va con un número de segundos".to_string())?,
            "--bot" => op.bot = Some(valor()?),
            "--pestana" => op.pestana = Some(valor()?),
            "--abrir" => op.abrir = Some(valor()?),
            "--arrancar" => op.arrancar = true,
            otro => return Err(format!("opción desconocida: {otro}")),
        }
    }
    op.servidor = servidor.unwrap_or_else(buscar_servidor);
    if !es_servidor(&op.servidor) {
        return Err(format!(
            "{} no parece la carpeta del servidor (no tiene fabric-server-launch.jar ni config/cerebro.json)",
            op.servidor.display()
        ));
    }
    Ok(op)
}

fn main() -> eframe::Result {
    let (op, aviso) = match leer_opciones() {
        Ok(op) => (op, None),
        Err(e) => {
            eprintln!("{e}");
            (Opciones { servidor: buscar_servidor(), tras_s: 4.0, ..Default::default() }, Some(e))
        }
    };
    let opciones = eframe::NativeOptions {
        viewport: egui::ViewportBuilder::default()
            .with_title("Panel de los cerebros")
            .with_inner_size([1440.0, 920.0])
            .with_min_inner_size([980.0, 640.0]),
        ..Default::default()
    };
    eframe::run_native("panel-cerebros", opciones, Box::new(move |cc| Ok(Box::new(app::App::nueva(cc, op, aviso)))))
}
