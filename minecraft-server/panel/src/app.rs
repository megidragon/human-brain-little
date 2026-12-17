//! El estado del panel, lo que hace entre dos cuadros (consola, configuración, tareas, lecturas) y las
//! piezas fijas de la ventana: la barra de arriba, la consola de abajo, la lista de bots y los diálogos.
use eframe::egui::{self, Color32, RichText};
use serde_json::Value;
use std::collections::{HashMap, VecDeque};
use std::sync::Arc;
use std::sync::atomic::{AtomicBool, Ordering};
use std::time::{Duration, Instant};

use crate::Opciones;
use crate::datos::{self, BotCfg, Config, Guardado, Plantilla, Version};
use crate::estilo::{self, num};
use crate::registros::Registro;
use crate::servidor::{self, Estado, Linea, Servidor};
use crate::tareas::Tarea;
use crate::telemetria::{Compartido, Objetivo, Telemetria};

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Pestana {
    Resumen,
    Vision,
    Red,
    Quimica,
    Cuerpo,
    Historia,
    Sucesos,
}

impl Pestana {
    pub const TODAS: [(Pestana, &'static str); 7] = [
        (Pestana::Resumen, "Resumen"),
        (Pestana::Vision, "Lo que ve"),
        (Pestana::Red, "Red neuronal"),
        (Pestana::Quimica, "Química y ánimo"),
        (Pestana::Cuerpo, "Cuerpo"),
        (Pestana::Historia, "Historia"),
        (Pestana::Sucesos, "Sucesos"),
    ];

    fn de_texto(s: &str) -> Option<Pestana> {
        let s = s.to_lowercase();
        Some(match s.as_str() {
            "resumen" => Pestana::Resumen,
            "vision" | "visión" | "vista" => Pestana::Vision,
            "red" => Pestana::Red,
            "quimica" | "química" => Pestana::Quimica,
            "cuerpo" => Pestana::Cuerpo,
            "historia" => Pestana::Historia,
            "sucesos" => Pestana::Sucesos,
            _ => return None,
        })
    }
}

#[derive(Clone, Debug)]
pub enum EstadoBot {
    Arrancando,
    Conectado(u64),
    Fallo(String),
    Cerrado,
}

#[derive(Clone, Copy, PartialEq, Eq)]
pub enum Filtro {
    Todo,
    Casa,
    Avisos,
}

#[derive(Clone, Copy, PartialEq, Eq)]
pub enum Origen {
    Plantilla,
    Bot,
    Version,
}

pub struct FormNuevo {
    pub nombre: String,
    pub origen: Origen,
    pub escala: f64,
    pub semilla: i64,
    pub bot: String,
    pub version: String,
    pub cerebro: String,
    pub con_plasticidad: bool,
    pub plasticidad: f64,
    pub deglucion: String,
    pub hilos: i64,
    /// "cpu" o "gpu".
    pub dispositivo: String,
}

pub struct FormAjustes {
    pub nombre: String,
    pub con_plasticidad: bool,
    pub plasticidad: f64,
    pub hilos: i64,
    pub deglucion: String,
    pub dispositivo: String,
}

#[derive(Clone)]
pub enum Accion {
    Quitar(String),
    Volver(String),
    Montar { version: String, cerebro: String, como: Option<String> },
    Codigo(Option<String>),
    Matar,
}

pub struct Confirmacion {
    pub titulo: String,
    pub texto: String,
    pub si: String,
    pub accion: Accion,
}

pub struct App {
    pub op: Opciones,
    pub aviso: Option<String>,
    pub servidor: Servidor,
    pub config: Config,
    pub tele: Telemetria,
    pub seleccion: Option<String>,
    pub pestana: Pestana,
    pub consola: VecDeque<Linea>,
    pub sucesos: HashMap<String, VecDeque<Linea>>,
    pub casa: VecDeque<Linea>,
    pub estado_bots: HashMap<String, (EstadoBot, Instant)>,
    pub orden: String,
    pub filtro: Filtro,
    pub tareas: Vec<Tarea>,
    pub ver_tareas: bool,
    pub plantillas: Vec<Plantilla>,
    pub versiones: Vec<Version>,
    pub guardados: Vec<Guardado>,
    escaneo: Instant,
    pub nuevo: Option<FormNuevo>,
    pub ajustes: Option<FormAjustes>,
    pub ver_versiones: bool,
    pub nombre_version: String,
    pub nota_version: String,
    pub confirmar: Option<Confirmacion>,
    pub pregunta_cierre: bool,
    cerrar_al_parar: bool,
    pub texturas: HashMap<String, (egui::TextureHandle, u64)>,
    pub registro: Option<Registro>,
    registro_leido: Instant,
    pub columnas: Vec<String>,
    pub ventana_hist_min: f64,
    pub ventana_vivo_s: f64,
    pub region: Option<String>,
    pub sistema: Option<String>,
    config_leida: Instant,
    captura_pedida: bool,
    captura_lista: Arc<AtomicBool>,
    pub inicio: Instant,
    pub mensaje: Option<(String, bool, Instant)>,
}

const MAX_CONSOLA: usize = 5000;
const MAX_SUCESOS: usize = 400;

impl App {
    pub fn nueva(cc: &eframe::CreationContext<'_>, op: Opciones, aviso: Option<String>) -> App {
        estilo::aplicar(&cc.egui_ctx);
        let config = Config::leer(&op.servidor);
        let servidor = Servidor::nuevo(op.servidor.clone());
        let pestana = op.pestana.as_deref().and_then(Pestana::de_texto).unwrap_or(Pestana::Resumen);
        let mut app = App {
            seleccion: op.bot.clone(),
            op,
            aviso,
            servidor,
            config,
            tele: Telemetria::arrancar(cc.egui_ctx.clone()),
            pestana,
            consola: VecDeque::new(),
            sucesos: HashMap::new(),
            casa: VecDeque::new(),
            estado_bots: HashMap::new(),
            orden: String::new(),
            filtro: Filtro::Todo,
            tareas: Vec::new(),
            ver_tareas: false,
            plantillas: Vec::new(),
            versiones: Vec::new(),
            guardados: Vec::new(),
            escaneo: Instant::now() - Duration::from_secs(3600),
            nuevo: None,
            ajustes: None,
            ver_versiones: false,
            nombre_version: String::new(),
            nota_version: String::new(),
            confirmar: None,
            pregunta_cierre: false,
            cerrar_al_parar: false,
            texturas: HashMap::new(),
            registro: None,
            registro_leido: Instant::now() - Duration::from_secs(3600),
            columnas: ["temperatura", "hambre", "dopamina", "habenula", "compania"].map(String::from).to_vec(),
            ventana_hist_min: 60.0,
            ventana_vivo_s: 300.0,
            region: None,
            sistema: None,
            config_leida: Instant::now(),
            captura_pedida: false,
            captura_lista: Arc::new(AtomicBool::new(false)),
            inicio: Instant::now(),
            mensaje: None,
        };
        app.escanear();
        if app.op.arrancar {
            // como «▶ Arrancar»; si ya está en marcha fuera del panel, lo dice y no hace nada
            match app.servidor.arrancar() {
                Ok(()) => {
                    app.consola.clear();
                    app.estado_bots.clear();
                }
                Err(e) => app.avisar(e, true),
            }
        }
        match app.op.abrir.as_deref() {
            Some("nuevo") => app.abrir_nuevo(),
            Some("versiones") => app.ver_versiones = true,
            Some("tareas") => app.ver_tareas = true,
            _ => {}
        }
        app
    }

    pub fn bots(&self) -> Vec<BotCfg> {
        self.config.bots()
    }

    pub fn avisar(&mut self, texto: impl Into<String>, error: bool) {
        self.mensaje = Some((texto.into(), error, Instant::now()));
    }

    pub fn escanear(&mut self) {
        let raiz = self.config.raiz(&self.op.servidor);
        self.plantillas = datos::plantillas(&raiz);
        self.versiones = datos::versiones(&self.op.servidor);
        self.guardados = datos::guardados(&self.op.servidor, self.config.dia_s());
        self.escaneo = Instant::now();
    }

    // ================================================================== entre dos cuadros
    fn actualizar(&mut self, ctx: &egui::Context) {
        for l in self.servidor.actualizar() {
            self.procesar(&l);
        }
        if self.config_leida.elapsed() >= Duration::from_millis(1000) {
            self.config_leida = Instant::now();
            if self.config.recargar_si_cambio() {
                self.escaneo = Instant::now() - Duration::from_secs(3600);
            }
        }
        let mut cambio = false;
        for t in self.tareas.iter_mut() {
            if !t.atendida && t.terminada() {
                t.atendida = true;
                cambio = true;
            }
        }
        if cambio {
            let _ = self.config.recargar_si_cambio();
            self.escaneo = Instant::now() - Duration::from_secs(3600);
            if let Some(t) = self.tareas.last() {
                if let Some(Err(e)) = t.resultado() {
                    let ultima = t.salida.lock().unwrap().iter().rev().find(|(err, _)| *err).map(|(_, s)| s.clone());
                    self.avisar(format!("{}: {}", t.titulo, ultima.unwrap_or(e)), true);
                    self.ver_tareas = true;
                } else {
                    self.avisar(format!("{}: hecho", t.titulo), false);
                }
            }
        }
        if self.escaneo.elapsed() >= Duration::from_secs(20) {
            self.escanear();
        }
        // lecturas: un resumen de cada bot; el detalle, solo del que se mira
        let objetivos = if self.servidor.estado == Estado::Parado {
            Vec::new()
        } else {
            self.bots()
                .into_iter()
                .filter(|b| !b.sin_red()) // los que mueve otro programa no tienen lecturas que dar
                .map(|b| Objetivo {
                    detalle: self.seleccion.as_deref() == Some(b.nombre.as_str()),
                    nombre: b.nombre,
                    puerto: b.puerto,
                })
                .collect()
        };
        self.tele.fijar_objetivos(objetivos);
        // el registro del cuidador del bot que se mira
        if let Some(n) = self.seleccion.clone()
            && self.registro_leido.elapsed() >= Duration::from_secs(2)
        {
            self.registro_leido = Instant::now();
            let ruta = crate::registros::mas_reciente(&self.op.servidor, &n);
            match (&mut self.registro, ruta) {
                (Some(r), Some(p)) if r.ruta == p => r.actualizar(),
                (_, Some(p)) => self.registro = Some(Registro::abrir(p)),
                (_, None) => self.registro = None,
            }
        }
        if self.cerrar_al_parar && self.servidor.estado == Estado::Parado {
            ctx.send_viewport_cmd(egui::ViewportCommand::Close);
        }
    }

    /// Una línea de la consola: estado de los cerebros y sucesos de cada bot y de la casa.
    fn procesar(&mut self, crudo: &str) {
        let l = servidor::partir(crudo);
        let t = l.texto.as_str();
        let ahora = Instant::now();
        if let Some(r) = t.strip_prefix("Cerebro de ")
            && let Some((nombre, cola)) = r.split_once(' ')
        {
            if cola.starts_with("arrancado") {
                self.estado_bots.insert(nombre.to_string(), (EstadoBot::Arrancando, ahora));
            } else if let Some(n) = cola.strip_prefix("conectado: ") {
                let neuronas = n.split_whitespace().next().and_then(|x| x.parse().ok()).unwrap_or(0);
                self.estado_bots.insert(nombre.to_string(), (EstadoBot::Conectado(neuronas), ahora));
            }
        }
        for pref in ["No se pudo conectar el cerebro de ", "Se perdió el cerebro de "] {
            if let Some(r) = t.strip_prefix(pref)
                && let Some((nombre, motivo)) = r.split_once(": ")
            {
                self.estado_bots.insert(nombre.to_string(), (EstadoBot::Fallo(motivo.to_string()), ahora));
            }
        }
        if t == "Cerebros guardados y cerrados" {
            for v in self.estado_bots.values_mut() {
                *v = (EstadoBot::Cerrado, ahora);
            }
        }
        if t.starts_with("Madre:") || t.starts_with("Cuidador:") || t.starts_with("Juguetes:") {
            self.casa.push_back(l.clone());
            if self.casa.len() > MAX_SUCESOS {
                self.casa.pop_front();
            }
        }
        for b in self.config.bots() {
            if contiene_palabra(t, &b.nombre) {
                let s = self.sucesos.entry(b.nombre.clone()).or_default();
                s.push_back(l.clone());
                if s.len() > MAX_SUCESOS {
                    s.pop_front();
                }
            }
        }
        self.consola.push_back(l);
        if self.consola.len() > MAX_CONSOLA {
            self.consola.pop_front();
        }
    }

    pub fn lanzar(&mut self, titulo: &str, args: Vec<String>, ctx: &egui::Context) {
        let python = self.config.texto("python", "python");
        self.tareas.push(Tarea::versiones(titulo, &python, &self.op.servidor, args, ctx.clone()));
        if self.tareas.len() > 30 {
            self.tareas.remove(0);
        }
    }

    pub fn tarea_en_curso(&self) -> bool {
        self.tareas.iter().any(|t| !t.terminada())
    }

    pub fn orden(&mut self, linea: &str) {
        if let Err(e) = self.servidor.orden(linea) {
            self.avisar(e, true);
        }
    }

    /// Cambiar la configuración a mano solo vale con el servidor parado: en marcha, el mod la reescribe.
    pub fn parado(&self) -> bool {
        self.servidor.estado == Estado::Parado
    }

    pub fn ejecutar(&mut self, accion: Accion, ctx: &egui::Context) {
        match accion {
            Accion::Quitar(n) => {
                if self.servidor.atiende() {
                    self.orden(&format!("cerebro quitar {n}"));
                } else {
                    self.lanzar(&format!("Quitar a {n}"), vec!["quitar".into(), n.clone()], ctx);
                }
                if self.seleccion.as_deref() == Some(n.as_str()) {
                    self.seleccion = None;
                }
            }
            Accion::Volver(n) => {
                // en marcha, «nacer» con el nombre de un cerebro guardado lo trae de vuelta con él
                match self.guardados.iter().find(|g| g.nombre == n).cloned() {
                    Some(g) if self.servidor.atiende() => {
                        self.orden(&format!("cerebro nacer {} {} {}", g.nombre, g.escala, g.semilla));
                        self.avisar(format!("{n} vuelve al punto de aparición con su cerebro"), false);
                    }
                    _ => self.lanzar(&format!("Volver a poner a {n}"), vec!["volver".into(), n], ctx),
                }
            }
            Accion::Montar { version, cerebro, como } => {
                let mut args = vec!["montar".into(), version.clone(), cerebro.clone()];
                if let Some(c) = &como {
                    args.push("--como".into());
                    args.push(c.clone());
                }
                let quien = como.unwrap_or_else(|| cerebro.clone());
                self.lanzar(&format!("Montar a {quien} desde la versión {version}"), args, ctx);
            }
            Accion::Codigo(v) => {
                let mut args = vec!["codigo".to_string()];
                let titulo = match &v {
                    Some(v) => {
                        args.push(v.clone());
                        format!("Arrancar con el código de {v}")
                    }
                    None => "Arrancar con el código del repositorio".into(),
                };
                self.lanzar(&titulo, args, ctx);
            }
            Accion::Matar => self.servidor.matar(),
        }
    }

    // ================================================================== barra de arriba
    fn barra(&mut self, ui: &mut egui::Ui, d: &Compartido) {
        ui.add_space(4.0);
        ui.horizontal(|ui| {
            ui.label(RichText::new("Panel de los cerebros").size(18.0).strong());
            ui.add_space(10.0);
            let (icono, texto, color) = match self.servidor.estado {
                Estado::Parado => ("○", "Servidor parado".to_string(), estilo::TEXTO_2),
                Estado::Arrancando => ("◔", "Arrancando…".into(), estilo::AVISO),
                Estado::EnMarcha => {
                    let t =
                        self.servidor.desde.map(|t| estilo::duracion(t.elapsed().as_secs_f64())).unwrap_or_default();
                    ("●", format!("En marcha · {t}"), estilo::BUENO)
                }
                Estado::Parando => ("◑", "Parando: guardando los cerebros…".into(), estilo::AVISO),
                Estado::Fuera => ("●", "En marcha fuera del panel".into(), estilo::BUENO),
            };
            ui.label(RichText::new(icono).color(color).size(16.0));
            let r = ui.label(RichText::new(texto).strong());
            if self.servidor.estado == Estado::Fuera {
                r.on_hover_text(if self.servidor.por_buzon() {
                    "El servidor ya estaba en marcha cuando se abrió el panel (start.ps1 u otra consola): el panel lee \
                     logs/latest.log y las lecturas de los cerebros, y le manda las órdenes por el buzón del mod \
                     (ordenes.txt)."
                } else {
                    "El servidor ya estaba en marcha cuando se abrió el panel (start.ps1 u otra consola): el panel lee \
                     logs/latest.log y las lecturas de los cerebros, pero no puede mandarle órdenes: su mod no tiene \
                     el buzón de órdenes (ordenes.txt). Desde su consola sí se puede."
                });
            }
            ui.add_space(6.0);
            match self.servidor.estado {
                Estado::Parado => {
                    if ui
                        .button("▶ Arrancar")
                        .on_hover_text("Como start.ps1: Fabric con el mod de los cerebros")
                        .clicked()
                    {
                        match self.servidor.arrancar() {
                            Ok(()) => {
                                self.consola.clear();
                                self.estado_bots.clear();
                            }
                            Err(e) => self.avisar(e, true),
                        }
                    }
                    ui.label(RichText::new("memoria").color(estilo::TEXTO_2));
                    ui.add(egui::TextEdit::singleline(&mut self.servidor.memoria).desired_width(42.0));
                }
                Estado::Arrancando => {
                    ui.spinner();
                }
                Estado::EnMarcha => {
                    if ui.button("■ Parar").on_hover_text("stop: cada cerebro se guarda y se cierra").clicked()
                        && let Err(e) = self.servidor.parar()
                    {
                        self.avisar(e, true);
                    }
                    if ui
                        .button("Guardar cerebros")
                        .on_hover_text("/cerebro guardar: lo aprendido de todos, ya")
                        .clicked()
                    {
                        self.orden("cerebro guardar");
                    }
                }
                Estado::Parando => {
                    ui.spinner();
                    if self.servidor.propio() && ui.small_button("Forzar el cierre").clicked() {
                        self.confirmar = Some(Confirmacion {
                            titulo: "Forzar el cierre".into(),
                            texto:
                                "Mata el proceso del servidor. Los cerebros pierden lo que hayan aprendido desde su \
                                    último guardado (cada diez minutos del mundo)."
                                    .into(),
                            si: "Matar el servidor".into(),
                            accion: Accion::Matar,
                        });
                    }
                }
                Estado::Fuera => {}
            }
            ui.separator();
            self.interruptores(ui);
            ui.with_layout(egui::Layout::right_to_left(egui::Align::Center), |ui| {
                let n = self.tareas.iter().filter(|t| !t.terminada()).count();
                let txt = if n > 0 { format!("Tareas ({n})") } else { "Tareas".into() };
                if ui.selectable_label(self.ver_tareas, txt).clicked() {
                    self.ver_tareas = !self.ver_tareas;
                }
                if ui.selectable_label(self.ver_versiones, "Versiones…").clicked() {
                    self.ver_versiones = !self.ver_versiones;
                    self.escaneo = Instant::now() - Duration::from_secs(3600);
                }
                if ui.button("+ Bot nuevo…").clicked() {
                    self.abrir_nuevo();
                }
            });
        });
        // segunda línea: lo último de la Madre y los avisos
        ui.horizontal(|ui| {
            if let Some(e) = &self.aviso {
                ui.label(RichText::new(format!("✖ {e}")).color(estilo::CRITICO));
            }
            if let Some(e) = &self.servidor.error {
                ui.label(RichText::new("✖").color(estilo::CRITICO));
                ui.label(e);
            }
            if let Some(e) = &self.config.error {
                ui.label(RichText::new("⚠").color(estilo::AVISO));
                ui.label(e);
            }
            if let Some(e) = &d.error {
                ui.label(RichText::new("⚠").color(estilo::AVISO));
                ui.label(e);
            }
            if let Some(l) = self.casa.iter().rev().find(|l| l.texto.starts_with("Madre:")) {
                ui.label(RichText::new(format!("{} · {}", l.hora, l.texto)).color(estilo::TEXTO_2));
            }
            let mut quitar = false;
            if let Some((m, error, t)) = &self.mensaje {
                if t.elapsed() < Duration::from_secs(if *error { 20 } else { 8 }) {
                    ui.with_layout(egui::Layout::right_to_left(egui::Align::Center), |ui| {
                        let (icono, c) = if *error { ("✖", estilo::CRITICO) } else { ("✔", estilo::BUENO) };
                        ui.label(m.as_str());
                        ui.label(RichText::new(icono).color(c));
                    });
                } else {
                    quitar = true;
                }
            }
            if quitar {
                self.mensaje = None;
            }
        });
        ui.add_space(2.0);
    }

    /// La Madre y el cuidador: en marcha, con su orden de consola; parado, en la configuración.
    fn interruptores(&mut self, ui: &mut egui::Ui) {
        let madre = self.config.booleano("madre", true);
        let cuidar = self.config.booleano("cuidar", false);
        let casa = self.config.tiene_casa();
        let en_marcha = self.servidor.atiende();
        let puede = self.parado() || en_marcha;
        let razon = "El servidor no lo arrancó este panel: cámbialo desde su consola (/cerebro madre on|off).";
        let mut m = madre && cuidar;
        let r = ui.add_enabled(puede, egui::Checkbox::new(&mut m, RichText::new("Madre").strong()));
        let r = r.on_hover_text(
            "La Madre cría a los bots: los lleva en brazos, les da el biberón, los consuela, los pasea, juega con ellos y \
             los acuesta. Necesita la casa y el cuidador activo (que se queda con las lecciones de construir).",
        );
        let r = if puede { r } else { r.on_disabled_hover_text(razon) };
        if r.changed() {
            if en_marcha {
                if m && !cuidar {
                    self.orden("cerebro cuidar on");
                }
                self.orden(&format!("cerebro madre {}", if m { "on" } else { "off" }));
            } else {
                let mut res = self.config.fijar("madre", Value::Bool(m));
                if m && !cuidar {
                    res = res.and(self.config.fijar("cuidar", Value::Bool(true)));
                }
                if let Err(e) = res {
                    self.avisar(e, true);
                }
            }
        }
        let mut c = cuidar;
        let r = ui.add_enabled(puede, egui::Checkbox::new(&mut c, "Cuidador"));
        let r =
            r.on_hover_text("El cuidador: lecciones de construir, comidas, consuelo, noche y sueño (/cerebro cuidar).");
        if r.changed() {
            if en_marcha {
                self.orden(&format!("cerebro cuidar {}", if c { "on" } else { "off" }));
            } else if let Err(e) = self.config.fijar("cuidar", Value::Bool(c)) {
                self.avisar(e, true);
            }
        }
        if !casa {
            ui.label(RichText::new("⚠").color(estilo::AVISO));
            ui.label("sin casa").on_hover_text(
                "La Madre y el cuidador necesitan la casa de los bots. Con el servidor en marcha, «Construir la casa» \
                 la levanta en el punto de aparición del mundo. Para elegir el sitio: en el juego, de pie donde se \
                 quiera, /cerebro casa; o en la consola, cerebro casa X Z, con su esquina noroeste.",
            );
            if en_marcha && ui.small_button("Construir la casa").clicked() {
                self.orden("cerebro casa");
            }
        } else if madre && cuidar && self.servidor.estado != Estado::Parado {
            ui.label(RichText::new("en casa").color(estilo::TEXTO_2));
        }
    }

    // ================================================================== consola
    fn consola_ui(&mut self, ui: &mut egui::Ui) {
        ui.add_space(3.0);
        ui.horizontal(|ui| {
            ui.label(RichText::new("Consola").strong());
            ui.selectable_value(&mut self.filtro, Filtro::Todo, "Todo");
            ui.selectable_value(&mut self.filtro, Filtro::Casa, "La casa")
                .on_hover_text("La Madre, el cuidador y los juguetes");
            ui.selectable_value(&mut self.filtro, Filtro::Avisos, "Avisos y errores");
            ui.with_layout(egui::Layout::right_to_left(egui::Align::Center), |ui| {
                let puede = self.servidor.atiende();
                let por_que = match self.servidor.estado {
                    Estado::Fuera => {
                        "El servidor no lo arrancó este panel y su mod no tiene el buzón de órdenes \
                         (ordenes.txt): escribe la orden en su consola"
                    }
                    _ => "Con el servidor en marcha",
                };
                let pista = if self.servidor.por_buzon() {
                    "orden de consola (por ordenes.txt), p. ej. cerebro lista"
                } else {
                    "orden de consola, p. ej. cerebro lista"
                };
                let enviar =
                    ui.add_enabled(puede, egui::Button::new("Enviar")).on_disabled_hover_text(por_que).clicked();
                let campo = ui
                    .add_enabled(
                        puede,
                        egui::TextEdit::singleline(&mut self.orden)
                            .hint_text(pista)
                            .desired_width(if self.servidor.por_buzon() { 360.0 } else { 300.0 }),
                    )
                    .on_disabled_hover_text(por_que);
                let intro = campo.lost_focus() && ui.input(|i| i.key_pressed(egui::Key::Enter));
                if (enviar || intro) && !self.orden.trim().is_empty() {
                    let o = std::mem::take(&mut self.orden);
                    self.orden(&o);
                    campo.request_focus();
                }
            });
        });
        let lineas: Vec<&Linea> = match self.filtro {
            Filtro::Todo => self.consola.iter().collect(),
            Filtro::Casa => self.casa.iter().collect(),
            Filtro::Avisos => self.consola.iter().filter(|l| l.nivel == "WARN" || l.nivel == "ERROR").collect(),
        };
        let alto = 17.0;
        egui::ScrollArea::vertical().auto_shrink([false, false]).stick_to_bottom(true).show_rows(
            ui,
            alto,
            lineas.len(),
            |ui, filas| {
                for l in &lineas[filas] {
                    ui.horizontal(|ui| {
                        ui.label(RichText::new(&l.hora).monospace().color(estilo::TEXTO_2).size(12.0));
                        match l.nivel.as_str() {
                            "WARN" => {
                                ui.label(RichText::new("⚠").color(estilo::AVISO).size(12.0));
                            }
                            "ERROR" => {
                                ui.label(RichText::new("✖").color(estilo::CRITICO).size(12.0));
                            }
                            _ => {}
                        }
                        ui.label(RichText::new(&l.texto).monospace().size(12.0));
                    });
                }
            },
        );
    }

    // ================================================================== lista de bots
    fn lista_bots(&mut self, ui: &mut egui::Ui, d: &Compartido) {
        ui.add_space(4.0);
        ui.horizontal(|ui| {
            ui.label(RichText::new("Bots").size(16.0).strong());
            if ui.selectable_label(self.seleccion.is_none(), "Todos").clicked() {
                self.seleccion = None;
            }
        });
        ui.add_space(2.0);
        let bots = self.bots();
        if bots.is_empty() {
            ui.label(
                RichText::new("No hay bots en config/cerebro.json. «+ Bot nuevo…» crea uno.").color(estilo::TEXTO_2),
            );
        }
        egui::ScrollArea::vertical().auto_shrink([false, true]).max_height(ui.available_height() - 210.0).show(
            ui,
            |ui| {
                for b in &bots {
                    self.fila_bot(ui, b, d);
                }
            },
        );
        ui.separator();
        // cerebros guardados de bots que ya no están en el mundo
        let fuera: Vec<Guardado> = self
            .guardados
            .iter()
            .filter(|g| !bots.iter().any(|b| b.nombre.eq_ignore_ascii_case(&g.nombre)))
            .cloned()
            .collect();
        ui.label(RichText::new("Cerebros guardados fuera del mundo").strong());
        if fuera.is_empty() {
            ui.label(
                RichText::new("Ninguno: todos los cerebros guardados tienen su bot.").color(estilo::TEXTO_2).size(12.0),
            );
        }
        let ctx = ui.ctx().clone();
        egui::ScrollArea::vertical().id_salt("fuera").auto_shrink([false, true]).max_height(150.0).show(ui, |ui| {
            for g in &fuera {
                ui.horizontal(|ui| {
                    ui.label(&g.nombre).on_hover_text(format!(
                        "escala {}, semilla {}, {} neuronas; guardado hace {}",
                        estilo::compacto(g.escala),
                        g.semilla,
                        num(g.n as f64, 0),
                        g.hace_s.map(estilo::duracion).unwrap_or("—".into())
                    ));
                    ui.label(
                        RichText::new(format!(
                            "{} días · escala {}",
                            g.dias.map(|x| num(x, 1)).unwrap_or("—".into()),
                            estilo::compacto(g.escala)
                        ))
                        .color(estilo::TEXTO_2)
                        .size(12.0),
                    );
                    ui.with_layout(egui::Layout::right_to_left(egui::Align::Center), |ui| {
                        let puede = (self.parado() || self.servidor.atiende()) && !self.tarea_en_curso();
                        if ui
                            .add_enabled(puede, egui::Button::new("Volver").small())
                            .on_hover_text("Lo vuelve a poner en el mundo con su cerebro y lo aprendido")
                            .on_disabled_hover_text(
                                "El servidor no lo arrancó este panel: /cerebro nacer NOMBRE desde su consola",
                            )
                            .clicked()
                        {
                            self.ejecutar(Accion::Volver(g.nombre.clone()), &ctx);
                        }
                    });
                });
            }
        });
    }

    fn fila_bot(&mut self, ui: &mut egui::Ui, b: &BotCfg, d: &Compartido) {
        let elegido = self.seleccion.as_deref() == Some(b.nombre.as_str());
        let lectura = d.lecturas.get(&b.nombre);
        let (icono, estado, color) = self.estado_de(b, lectura);
        let fondo = if elegido { Color32::from_white_alpha(14) } else { Color32::TRANSPARENT };
        let resp = egui::Frame::new()
            .fill(fondo)
            .corner_radius(5.0)
            .inner_margin(egui::Margin::symmetric(6, 4))
            .show(ui, |ui| {
                ui.set_width(ui.available_width());
                ui.horizontal(|ui| {
                    let (r, _) = ui.allocate_exact_size(egui::vec2(10.0, 10.0), egui::Sense::hover());
                    ui.painter().rect_filled(r, 2.0, estilo::de_bot(b.color));
                    ui.label(RichText::new(&b.nombre).strong());
                    ui.label(RichText::new(icono).color(color));
                    ui.label(RichText::new(estado).color(estilo::TEXTO_2).size(12.0));
                });
                let pl = b.plasticidad.map(|p| format!(" · plasticidad ×{}", num(p, 1))).unwrap_or_default();
                let gpu = if b.dispositivo == "gpu" { " · GPU" } else { "" };
                let linea = if b.sin_red() {
                    format!("sin red · lo mueve {} · puerto {}", b.programa, b.puerto)
                } else {
                    format!(
                        "escala {} · semilla {} · puerto {}{pl}{gpu}",
                        estilo::compacto(b.escala),
                        b.semilla,
                        b.puerto
                    )
                };
                ui.label(RichText::new(linea).color(estilo::TEXTO_2).size(11.5));
            })
            .response;
        let click = ui.interact(resp.rect, ui.scope_id().with(("bot", &b.nombre)), egui::Sense::click());
        if click.hovered() && !elegido {
            ui.painter().rect_stroke(resp.rect, 5.0, egui::Stroke::new(1.0, estilo::EJE), egui::StrokeKind::Inside);
        }
        if click.clicked() {
            self.seleccion = if elegido { None } else { Some(b.nombre.clone()) };
            self.region = None;
            self.sistema = None;
        }
        click.context_menu(|ui| {
            let en_marcha = self.servidor.atiende();
            let por_que = if b.sin_red() {
                "No tiene red: sus ajustes de cerebro no le cambian nada (está en config/cerebro.json)"
            } else {
                "Con el servidor parado"
            };
            if ui
                .add_enabled(self.parado() && !b.sin_red(), egui::Button::new("Ajustes…"))
                .on_disabled_hover_text(por_que)
                .clicked()
            {
                self.ajustes = Some(crate::vistas::ajustes_de(b));
                ui.close();
            }
            if ui.add_enabled(en_marcha, egui::Button::new("Traer al punto de aparición")).clicked() {
                self.orden(&format!("cerebro traer {}", b.nombre));
                ui.close();
            }
            if ui.add_enabled(en_marcha, egui::Button::new("Guardar lo que ve (logs/)")).clicked() {
                self.orden(&format!("cerebro ver {}", b.nombre));
                ui.close();
            }
            ui.separator();
            if ui
                .add_enabled(self.parado() || en_marcha, egui::Button::new("Quitar del mundo…"))
                .on_disabled_hover_text("El servidor no lo arrancó este panel")
                .clicked()
            {
                self.confirmar = Some(Confirmacion {
                    titulo: format!("Quitar a {}", b.nombre),
                    texto: if b.sin_red() {
                        format!(
                            "{} deja el mundo y la configuración. No tiene red ni cerebro guardado: para que vuelva, \
                             hay que añadir otra vez su entrada a config/cerebro.json (ver docs/MINECRAFT.md).",
                            b.nombre
                        )
                    } else {
                        format!(
                            "{} deja el mundo y la configuración. Su cerebro se queda guardado en cerebros/{} y puede \
                             volver cuando quieras, con todo lo aprendido.",
                            b.nombre, b.nombre
                        )
                    },
                    si: "Quitar".into(),
                    accion: Accion::Quitar(b.nombre.clone()),
                });
                ui.close();
            }
        });
    }

    /// (icono, texto, color) del estado de un bot.
    pub fn estado_de(&self, b: &BotCfg, l: Option<&crate::telemetria::Lectura>) -> (&'static str, String, Color32) {
        if let Some(l) = l.filter(|l| l.viva()) {
            let v = l.resumen.as_ref().and_then(|r| r.get("velocidad")).and_then(|v| v.as_f64());
            let txt = match v {
                Some(v) => format!("vivo · ×{} del tiempo real", num(v, 2)),
                None => "vivo".into(),
            };
            return ("●", txt, estilo::BUENO);
        }
        match self.servidor.estado {
            Estado::Parado => return ("○", "servidor parado".into(), estilo::TEXTO_2),
            Estado::Parando => return ("◑", "guardando…".into(), estilo::AVISO),
            _ => {}
        }
        match self.estado_bots.get(&b.nombre) {
            Some((EstadoBot::Arrancando, _)) if b.sin_red() => {
                ("◔", format!("arrancando {}…", b.programa), estilo::AVISO)
            }
            Some((EstadoBot::Conectado(_), _)) if b.sin_red() => {
                ("●", format!("conectado · sin red: lo mueve {}", b.programa), estilo::BUENO)
            }
            Some((EstadoBot::Arrancando, t)) => {
                ("◔", format!("cargando su cerebro… {}", estilo::duracion(t.elapsed().as_secs_f64())), estilo::AVISO)
            }
            Some((EstadoBot::Conectado(_), t)) if t.elapsed() > Duration::from_secs(8) => {
                ("⚠", "conectado, sin lecturas".into(), estilo::AVISO)
            }
            Some((EstadoBot::Conectado(n), _)) => {
                ("●", format!("conectado · {} neuronas", num(*n as f64, 0)), estilo::BUENO)
            }
            Some((EstadoBot::Fallo(m), _)) => ("✖", format!("sin cerebro: {m}"), estilo::CRITICO),
            Some((EstadoBot::Cerrado, _)) => ("○", "cerrado".into(), estilo::TEXTO_2),
            None => ("○", "sin lecturas".into(), estilo::TEXTO_2),
        }
    }

    pub fn abrir_nuevo(&mut self) {
        self.escanear();
        // las semillas de los cerebros que ya viven (un bot sin red no tiene cerebro: la suya no cuenta)
        let usadas: Vec<i64> = self.bots().iter().filter(|b| !b.sin_red()).map(|b| b.semilla).collect();
        let semilla = (1..)
            .find(|s| !usadas.contains(s) && !self.plantillas.iter().any(|p| p.semilla == *s && p.escala == 0.02))
            .unwrap_or(1);
        let (escala, semilla) = match self.plantillas.iter().find(|p| p.escala == 0.02 && !usadas.contains(&p.semilla))
        {
            Some(p) => (p.escala, p.semilla),
            None => (0.02, semilla),
        };
        // la plasticidad de los que ya viven, para que el nuevo aprenda a su ritmo
        let plasticidad = self.bots().iter().find_map(|b| b.plasticidad);
        // y donde corren ellos: si ya hay alguno en la GPU, es que la hay
        let dispositivo =
            if self.bots().iter().any(|b| b.dispositivo == "gpu") { "gpu" } else { "cpu" }.to_string();
        self.nuevo = Some(FormNuevo {
            nombre: String::new(),
            origen: Origen::Plantilla,
            escala,
            semilla,
            bot: self.guardados.first().map(|g| g.nombre.clone()).unwrap_or_default(),
            version: self.versiones.first().map(|v| v.nombre.clone()).unwrap_or_default(),
            cerebro: self
                .versiones
                .first()
                .and_then(|v| v.cerebros.first())
                .map(|c| c.nombre.clone())
                .unwrap_or_default(),
            con_plasticidad: plasticidad.is_some(),
            plasticidad: plasticidad.unwrap_or(1.0),
            deglucion: "refleja".into(),
            hilos: 2,
            dispositivo,
        });
    }

    // ================================================================== captura (para probar el panel)
    fn captura(&mut self, ctx: &egui::Context) {
        let Some(ruta) = self.op.captura.clone() else { return };
        if self.captura_lista.load(Ordering::SeqCst) {
            ctx.send_viewport_cmd(egui::ViewportCommand::Close);
            return;
        }
        if !self.captura_pedida && self.inicio.elapsed().as_secs_f64() >= self.op.tras_s {
            self.captura_pedida = true;
            let lista = self.captura_lista.clone();
            let c2 = ctx.clone();
            ctx.send_viewport_cmd(egui::ViewportCommand::Screenshot(egui::ScreenshotCallback::new(move |img| {
                if let Err(e) = guardar_png(&ruta, &img) {
                    eprintln!("no se pudo guardar la captura: {e}");
                }
                lista.store(true, Ordering::SeqCst);
                c2.request_repaint();
            })));
        }
        ctx.request_repaint_after(Duration::from_millis(100));
    }

    fn cierre(&mut self, ctx: &egui::Context) {
        if ctx.input(|i| i.viewport().close_requested())
            && self.servidor.propio()
            && self.servidor.estado != Estado::Parado
            && !self.cerrar_al_parar
            && self.op.captura.is_none()
        {
            ctx.send_viewport_cmd(egui::ViewportCommand::CancelClose);
            self.pregunta_cierre = true;
        }
        if self.pregunta_cierre {
            egui::Window::new("El servidor sigue en marcha")
                .collapsible(false)
                .resizable(false)
                .anchor(egui::Align2::CENTER_CENTER, egui::vec2(0.0, 0.0))
                .show(ctx, |ui| {
                    ui.label(
                        "Este panel arrancó el servidor y es su consola. Antes de cerrarlo hay que pararlo: cada cerebro \
                         se guarda y se cierra.",
                    );
                    ui.add_space(6.0);
                    ui.horizontal(|ui| {
                        if ui.button("Parar el servidor y cerrar").clicked() {
                            if self.servidor.estado == Estado::EnMarcha {
                                let _ = self.servidor.parar();
                            }
                            self.cerrar_al_parar = true;
                            self.pregunta_cierre = false;
                        }
                        if ui.button("Cancelar").clicked() {
                            self.pregunta_cierre = false;
                        }
                    });
                });
        }
    }
}

impl eframe::App for App {
    fn logic(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {
        self.actualizar(ctx);
    }

    fn ui(&mut self, ui: &mut egui::Ui, _frame: &mut eframe::Frame) {
        let ctx = ui.ctx().clone();
        self.cierre(&ctx);
        let datos = self.tele.datos.clone();
        {
            let d = datos.lock().unwrap();
            egui::Panel::top("barra").show(ui, |ui| self.barra(ui, &d));
            egui::Panel::bottom("consola")
                .resizable(true)
                .default_size(190.0)
                .size_range(80.0..=600.0)
                .show(ui, |ui| self.consola_ui(ui));
            egui::Panel::left("bots")
                .resizable(true)
                .default_size(290.0)
                .size_range(220.0..=480.0)
                .show(ui, |ui| self.lista_bots(ui, &d));
            egui::CentralPanel::default().show(ui, |ui| self.centro(ui, &d));
        }
        self.ventanas(&ctx);
        self.captura(&ctx);
        ctx.request_repaint_after(Duration::from_millis(500));
    }
}

/// true si `t` contiene `palabra` como palabra entera.
fn contiene_palabra(t: &str, palabra: &str) -> bool {
    let es = |c: Option<char>| c.is_some_and(|c| c.is_alphanumeric() || c == '_');
    let mut desde = 0;
    while let Some(i) = t[desde..].find(palabra) {
        let a = desde + i;
        let b = a + palabra.len();
        if !es(t[..a].chars().next_back()) && !es(t[b..].chars().next()) {
            return true;
        }
        desde = b;
    }
    false
}

fn guardar_png(ruta: &std::path::Path, img: &egui::ColorImage) -> Result<(), String> {
    let f = std::fs::File::create(ruta).map_err(|e| e.to_string())?;
    let mut enc = png::Encoder::new(std::io::BufWriter::new(f), img.size[0] as u32, img.size[1] as u32);
    enc.set_color(png::ColorType::Rgba);
    enc.set_depth(png::BitDepth::Eight);
    let mut w = enc.write_header().map_err(|e| e.to_string())?;
    let bytes: Vec<u8> = img.pixels.iter().flat_map(|c| c.to_array()).collect();
    w.write_image_data(&bytes).map_err(|e| e.to_string())
}
