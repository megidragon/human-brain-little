//! La parte central del panel: las tarjetas de todos los bots y, al hacer clic en uno, sus pestañas
//! (lo que ve, la red, la química, el cuerpo, la historia y los sucesos); y los diálogos para crear
//! bots, cambiar sus ajustes, guardar y montar versiones y seguir las tareas.
use eframe::egui::{self, Color32, RichText, Sense, Ui};
use serde_json::Value;
use std::collections::HashMap;

use crate::app::{Accion, App, Confirmacion, FormAjustes, Origen, Pestana};
use crate::datos::{self, BotCfg};
use crate::estilo::{self, num, num3};
use crate::graficos::{self, Celda, Serie};
use crate::servidor::Estado;
use crate::telemetria::{CUERPO, Compartido, Lectura};

/// Las divisiones del encéfalo, por el prefijo de sus poblaciones (docs/POBLACIONES.md).
const DIVISIONES: [(&str, &str); 17] = [
    ("ent", "Entradas (receptores)"),
    ("ctx", "Neocorteza"),
    ("olf", "Sistema olfatorio"),
    ("hip", "Hipocampo"),
    ("amg", "Amígdala"),
    ("cla", "Claustro"),
    ("tal", "Tálamo"),
    ("gb", "Ganglios basales, SNc y ATV"),
    ("prb", "Prosencéfalo basal y septum"),
    ("epi", "Habénula"),
    ("hpt", "Hipotálamo"),
    ("mes", "Mesencéfalo"),
    ("pon", "Protuberancia"),
    ("bul", "Bulbo raquídeo"),
    ("med", "Médula espinal"),
    ("cbl", "Cerebelo"),
    ("sal", "Salidas (efectores)"),
];

const SUSTANCIAS: [(&str, &str); 13] = [
    ("DA", "Dopamina"),
    ("5HT", "Serotonina"),
    ("NA", "Noradrenalina"),
    ("ACh", "Acetilcolina"),
    ("HIS", "Histamina"),
    ("ORX", "Orexina"),
    ("OPI", "Opioides"),
    ("OXT", "Oxitocina"),
    ("AVP", "Vasopresina"),
    ("CRF", "CRF (corticoliberina)"),
    ("CORT", "Cortisol"),
    ("MEL", "Melatonina"),
    ("ADO", "Adenosina"),
];

/// Lo que lee el ánimo: (clave, nombre, poblaciones).
const ANIMO_HZ: [(&str, &str, &str); 9] = [
    ("dopamina", "Dopamina (ATV)", "gb.vta.*.DA"),
    ("habenula", "Habénula lateral", "epi.habenula.*.lateral"),
    ("necesidad_social", "Necesidad social (preóptica)", "hpt.mpo.*.social"),
    ("compania", "Compañía (preóptica)", "hpt.mpo.*.compania"),
    ("tacto_afectivo", "Tacto afectivo (fibras C)", "ent.tacto_afectivo.*"),
    ("amigdala_central", "Amígdala central", "amg.cem.*.GABA"),
    ("parabraquial", "Parabraquial", "pon.pb.*.glu"),
    ("crh", "CRH (paraventricular)", "sal.endo.*.CRH"),
    ("oxitocina_pvn", "Oxitocina (paraventricular)", "sal.endo.*.oxitocina"),
];

const ANIMO_NIVEL: [(&str, &str); 7] = [
    ("DA_accumbens", "Dopamina en el accumbens"),
    ("OPI", "Opioides"),
    ("OXT", "Oxitocina"),
    ("CRF", "CRF"),
    ("CORT", "Cortisol"),
    ("NA", "Noradrenalina"),
    ("5HT", "Serotonina"),
];

const GRUPOS_CUERPO: [(&str, &str); 11] = [
    ("energia", "Energía"),
    ("agua", "Agua"),
    ("temperatura", "Temperatura"),
    ("respiracion", "Respiración"),
    ("circulacion", "Circulación"),
    ("cansancio", "Cansancio"),
    ("hormonas", "Hormonas"),
    ("enfermedad", "Enfermedad"),
    ("dolor", "Dolor"),
    ("postura", "Postura"),
    ("pupila", "Pupila (mm)"),
];

fn etiqueta_campo(k: &str) -> &str {
    match k {
        "hambre" => "hambre (grelina)",
        "saciedad" => "saciedad (leptina)",
        "estomago" => "estómago",
        "osmolaridad" => "osmolaridad",
        "central" => "central (°C)",
        "ambiente" => "ambiente (°C)",
        "fiebre" => "fiebre (°C)",
        "ventilacion" => "ventilación",
        "co2" => "CO₂",
        "oxigeno" => "oxígeno",
        "frecuencia" => "frecuencia cardíaca",
        "presion" => "presión arterial",
        "indice" => "índice",
        "fatiga_muscular" => "fatiga muscular",
        "fatiga_maxima" => "fatiga máxima",
        "infeccion" => "infección",
        "nausea" => "náusea",
        "sensibilizacion" => "sensibilización",
        "heridas" => "heridas",
        "I" => "izquierda",
        "D" => "derecha",
        otro => otro,
    }
}

/// El nombre legible de una columna del registro del cuidador (registros/FECHA_NOMBRE.csv).
fn etiqueta_registro(c: &str) -> String {
    let t = match c {
        "x" | "y" | "z" => return format!("posición {c}"),
        "aire" => "aire (°C)",
        "piel" => "piel (°C)",
        "temperatura" => "temperatura central (°C)",
        "piernas" => "cansancio de las piernas",
        "espalda" => "cansancio de la espalda",
        "distancia" => "distancia al otro bot (m)",
        "contactos_bot" => "contactos con el otro bot",
        "bloques" => "bloques puestos",
        "ropa" => "abrigo",
        "tics_sin_guia" => "tics sin guía",
        "dopamina" => "dopamina del ATV (Hz)",
        "habenula" => "habénula lateral (Hz)",
        "necesidad_social" => "necesidad social (Hz)",
        "compania" => "compañía (Hz)",
        "tacto_afectivo" => "tacto afectivo (Hz)",
        "amigdala_central" => "amígdala central (Hz)",
        "parabraquial" => "parabraquial (Hz)",
        "crh" => "CRH del paraventricular (Hz)",
        "oxitocina_pvn" => "oxitocina del paraventricular (Hz)",
        "DA_accumbens" => "dopamina en el accumbens",
        "OPI" => "opioides",
        "OXT" => "oxitocina",
        "CORT" => "cortisol",
        "NA" => "noradrenalina",
        "5HT" => "serotonina",
        "madre" => "distancia a la Madre (m)",
        "en_brazos" => "en sus brazos",
        "patada_I" => "pierna izquierda (m/s)",
        "patada_D" => "pierna derecha (m/s)",
        "mano_I" => "mano izquierda (m/s)",
        "mano_D" => "mano derecha (m/s)",
        "movil" => "cinta del móvil",
        "sonajero" => "sonajero (veces por segundo)",
        otro => return otro.replace('_', " "),
    };
    t.to_string()
}

fn nombre_cuerpo(clave: &str) -> (&'static str, &'static str) {
    match clave {
        "temperatura" => ("Temperatura central", "°C"),
        "hambre" => ("Hambre (grelina)", ""),
        "glucosa" => ("Glucosa (1 = reposo)", ""),
        "cansancio" => ("Cansancio", ""),
        "salud" => ("Salud", ""),
        "frecuencia" => ("Frecuencia cardíaca (1 = reposo)", ""),
        "cortisol" => ("Cortisol (1 = reposo)", ""),
        "melatonina" => ("Melatonina (1 = reposo)", ""),
        "malestar" => ("Malestar", ""),
        "adrenalina" => ("Adrenalina (1 = reposo)", ""),
        _ => ("", ""),
    }
}

fn f(v: Option<&Value>, ruta: &str) -> Option<f64> {
    v?.pointer(ruta)?.as_f64()
}

fn valor(x: Option<f64>, dec: usize, unidad: &str) -> String {
    match x {
        Some(x) if x.is_finite() => format!("{}{unidad}", num(x, dec)),
        _ => "—".into(),
    }
}

fn texto_valor(v: &Value) -> String {
    match v {
        Value::Null => "—".into(),
        Value::Bool(b) => if *b { "sí" } else { "no" }.into(),
        Value::Number(n) => n.as_f64().map(num3).unwrap_or_default(),
        Value::String(s) => s.replace('_', " "),
        Value::Array(a) => {
            if a.is_empty() {
                "—".into()
            } else {
                a.iter().map(texto_valor).collect::<Vec<_>>().join(", ")
            }
        }
        Value::Object(o) => {
            if o.is_empty() {
                "ninguna".into()
            } else {
                o.iter()
                    .map(|(k, v)| format!("{} {}", k.replace('_', " "), texto_valor(v)))
                    .collect::<Vec<_>>()
                    .join(", ")
            }
        }
    }
}

/// «hace 3 min» para una x en minutos respecto de ahora (negativa).
fn hace_min(m: f64) -> String {
    let a = -m;
    let dec = |x: f64| if (x - x.round()).abs() < 0.05 { 0 } else { 1 };
    if a < 0.02 {
        "ahora".into()
    } else if a < 1.0 {
        format!("hace {} s", (a * 60.0).round())
    } else if a < 120.0 {
        format!("hace {} min", num(a, dec(a)))
    } else {
        format!("hace {} h", num(a / 60.0, dec(a / 60.0)))
    }
}

/// Un campo numérico con coma decimal (acepta también el punto al escribir).
fn decimal(v: &mut f64, dec: usize) -> egui::DragValue<'_> {
    egui::DragValue::new(v).custom_formatter(move |x, _| num(x, dec)).custom_parser(|t| {
        let t = t.trim().trim_start_matches('×');
        if t.contains(',') { t.replace('.', "").replace(',', ".").parse().ok() } else { t.parse().ok() }
    })
}

/// «2026-12-10 11:10:50» -> «10/12/2026, a las 11:10».
fn fecha_legible(f: &str) -> String {
    let (dia, hora) = f.split_once(' ').unwrap_or((f, ""));
    let partes: Vec<&str> = dia.split('-').collect();
    let dia = if partes.len() == 3 { format!("{}/{}/{}", partes[2], partes[1], partes[0]) } else { dia.to_string() };
    match hora.get(..5) {
        Some(h) => format!("{dia}, a las {h}"),
        None => dia,
    }
}

fn titulo(ui: &mut Ui, t: &str) {
    ui.add_space(8.0);
    ui.label(RichText::new(t).size(15.0).strong());
}

fn nota(ui: &mut Ui, t: &str) {
    ui.label(RichText::new(t).color(estilo::TEXTO_2).size(12.0));
}

fn dato(ui: &mut Ui, etiqueta: &str, v: String) {
    ui.label(RichText::new(etiqueta).color(estilo::TEXTO_2).size(12.5));
    ui.label(RichText::new(v).size(13.0));
}

fn grupo(ui: &mut Ui, id: &str, cab: &str, filas: &[(&str, String)]) {
    ui.label(RichText::new(cab).strong());
    egui::Grid::new(id).num_columns(2).spacing([14.0, 4.0]).show(ui, |ui| {
        for (k, v) in filas {
            dato(ui, k, v.clone());
            ui.end_row();
        }
    });
}

fn muestra_color(ui: &mut Ui, c: Color32, lado: f32) {
    let (r, _) = ui.allocate_exact_size(egui::vec2(lado, lado), Sense::hover());
    ui.painter().rect_filled(r, 2.0, c);
}

/// Una gráfica de una serie en vivo (x en minutos).
fn vivo(ui: &mut Ui, l: &Lectura, ahora: f64, ventana_s: f64, clave: &str, nombre: &str, unidad: &str) {
    let pts: Vec<(f64, f64)> = l.serie(clave, ahora, ventana_s).into_iter().map(|(x, y)| (x / 60.0, y)).collect();
    // la historia empieza al abrir el panel: el eje crece con ella hasta llenar la ventana elegida
    let lleno = pts.first().map_or(0.0, |p| -p.0);
    let x0 = -(ventana_s / 60.0).min((lleno * 1.15).max(1.0));
    ui.label(RichText::new(nombre).size(13.0));
    graficos::lineas(
        ui,
        &[Serie { nombre, color: estilo::SERIES[0], puntos: &pts }],
        110.0,
        unidad,
        (x0, 0.0),
        None,
        &hace_min,
    );
    ui.add_space(6.0);
}

fn elegir_ventana(ui: &mut Ui, v: &mut f64, opciones: &[(f64, &str)]) {
    ui.horizontal(|ui| {
        nota(ui, "Ventana:");
        for (x, t) in opciones {
            ui.selectable_value(v, *x, *t);
        }
    });
}

impl App {
    pub fn centro(&mut self, ui: &mut Ui, d: &Compartido) {
        let elegido = self.seleccion.clone().and_then(|n| self.bots().into_iter().find(|b| b.nombre == n));
        match elegido {
            Some(b) => self.bot(ui, d, &b),
            None => {
                self.seleccion = None;
                self.tarjetas(ui, d);
            }
        }
    }

    // ================================================================== todos los bots
    fn tarjetas(&mut self, ui: &mut Ui, d: &Compartido) {
        let bots = self.bots();
        egui::ScrollArea::vertical().auto_shrink([false, false]).show(ui, |ui| {
            ui.add_space(4.0);
            if bots.is_empty() {
                ui.add_space(30.0);
                ui.vertical_centered(|ui| {
                    ui.label(RichText::new("Todavía no vive ningún bot en este servidor").size(17.0));
                    nota(ui, "Crea uno con «+ Bot nuevo…»: con un cerebro recién desarrollado o con la copia de uno guardado.");
                });
                return;
            }
            nota(ui, "Haz clic en un bot para ver lo que ve, su red neuronal, su química y su cuerpo.");
            ui.add_space(4.0);
            let ancho = 318.0;
            let n = ((ui.available_width() + 10.0) / (ancho + 10.0)).floor().max(1.0) as usize;
            for fila in bots.chunks(n) {
                ui.horizontal_top(|ui| {
                    for b in fila {
                        self.tarjeta(ui, b, d, ancho);
                    }
                });
                ui.add_space(8.0);
            }
            titulo(ui, "La casa");
            let madre = self.config.booleano("madre", true) && self.config.booleano("cuidar", false);
            nota(
                ui,
                if madre {
                    "Lo último que han hecho la Madre, el cuidador y los juguetes (de la consola del servidor)."
                } else {
                    "La Madre está apagada: actívala arriba. Aquí aparece lo que hacen ella, el cuidador y los juguetes."
                },
            );
            if self.casa.is_empty() {
                nota(ui, "Nada todavía.");
            }
            for l in self.casa.iter().rev().take(40) {
                ui.horizontal_wrapped(|ui| {
                    ui.label(RichText::new(&l.hora).monospace().color(estilo::TEXTO_2).size(12.0));
                    ui.label(RichText::new(&l.texto).size(13.0));
                });
            }
        });
    }

    fn tarjeta(&mut self, ui: &mut Ui, b: &BotCfg, d: &Compartido, ancho: f32) {
        let l = d.lecturas.get(&b.nombre);
        let (icono, estado, color) = self.estado_de(b, l);
        let r = l.and_then(|l| l.resumen.as_ref());
        let dia_s = self.config.dia_s();
        let resp = egui::Frame::new()
            .fill(estilo::TARJETA)
            .corner_radius(8.0)
            .inner_margin(egui::Margin::same(10))
            .show(ui, |ui| {
                // la tarjeta va en una fila horizontal: dentro, de arriba abajo y con su ancho
                ui.set_width(ancho - 20.0);
                ui.vertical(|ui| self.tarjeta_dentro(ui, b, d, l, r, icono, &estado, color, dia_s, ancho));
            })
            .response;
        let click = ui.interact(resp.rect, ui.scope_id().with(("tarjeta", &b.nombre)), Sense::click());
        if click.hovered() {
            ui.painter().rect_stroke(resp.rect, 8.0, egui::Stroke::new(1.0, estilo::EJE), egui::StrokeKind::Inside);
        }
        if click.clicked() {
            self.seleccion = Some(b.nombre.clone());
            self.region = None;
            self.sistema = None;
        }
    }

    #[allow(clippy::too_many_arguments)]
    fn tarjeta_dentro(
        &self,
        ui: &mut Ui,
        b: &BotCfg,
        d: &Compartido,
        l: Option<&Lectura>,
        r: Option<&Value>,
        icono: &str,
        estado: &str,
        color: Color32,
        dia_s: f64,
        ancho: f32,
    ) {
        ui.horizontal(|ui| {
            muestra_color(ui, estilo::de_bot(b.color), 12.0);
            ui.label(RichText::new(&b.nombre).size(16.0).strong());
        });
        ui.horizontal(|ui| {
            ui.label(RichText::new(icono).color(color));
            ui.label(RichText::new(estado).color(estilo::TEXTO_2).size(12.0));
        });
        match r {
            Some(r) => {
                let dias = f(Some(r), "/t_ms").map(|t| t / 1000.0 / dia_s);
                nota(
                    ui,
                    &format!(
                        "{} días del mundo · {} neuronas",
                        valor(dias, 1, ""),
                        valor(f(Some(r), "/neuronas"), 0, "")
                    ),
                );
                egui::Grid::new(("tarjeta", &b.nombre)).num_columns(4).spacing([10.0, 3.0]).show(ui, |ui| {
                    dato(ui, "Temperatura", valor(f(Some(r), "/cuerpo/temperatura/central"), 1, " °C"));
                    dato(ui, "Hambre", valor(f(Some(r), "/cuerpo/energia/hambre"), 2, ""));
                    ui.end_row();
                    dato(ui, "Cansancio", valor(f(Some(r), "/cuerpo/cansancio/indice"), 2, ""));
                    dato(ui, "Salud", valor(f(Some(r), "/cuerpo/salud"), 2, ""));
                    ui.end_row();
                    dato(ui, "Dopamina", valor(f(Some(r), "/animo/dopamina"), 1, " Hz"));
                    dato(ui, "Habénula", valor(f(Some(r), "/animo/habenula"), 1, " Hz"));
                    ui.end_row();
                    dato(ui, "Compañía", valor(f(Some(r), "/animo/compania"), 1, " Hz"));
                    dato(ui, "Nec. social", valor(f(Some(r), "/animo/necesidad_social"), 1, " Hz"));
                    ui.end_row();
                });
                if let Some(l) = l {
                    let pts = l.serie("animo.dopamina", d.ahora(), 600.0);
                    ui.horizontal(|ui| {
                        nota(ui, "dopamina reciente");
                        graficos::chispa(ui, &pts, estilo::SERIES[0], ancho - 140.0, 22.0);
                    });
                }
            }
            None if b.sin_red() => {
                nota(ui, &format!("sin red · lo mueve {} · puerto {}", b.programa, b.puerto));
            }
            None => {
                nota(
                    ui,
                    &format!("escala {} · semilla {} · puerto {}", estilo::compacto(b.escala), b.semilla, b.puerto),
                );
            }
        }
    }

    // ================================================================== un bot
    fn bot(&mut self, ui: &mut Ui, d: &Compartido, b: &BotCfg) {
        let l = d.lecturas.get(&b.nombre);
        let (icono, estado, color) = self.estado_de(b, l);
        ui.add_space(4.0);
        ui.horizontal(|ui| {
            if ui.button("← Todos").clicked() {
                self.seleccion = None;
            }
            ui.add_space(4.0);
            muestra_color(ui, estilo::de_bot(b.color), 14.0);
            ui.label(RichText::new(&b.nombre).size(20.0).strong());
            ui.label(RichText::new(icono).color(color));
            ui.label(RichText::new(estado).color(estilo::TEXTO_2));
            if let Some(t) = l.and_then(|l| l.detalle_en) {
                ui.with_layout(egui::Layout::right_to_left(egui::Align::Center), |ui| {
                    nota(ui, &format!("detalle de hace {}", estilo::duracion(t.elapsed().as_secs_f64())));
                });
            }
        });
        ui.horizontal(|ui| {
            for (p, t) in Pestana::TODAS {
                ui.selectable_value(&mut self.pestana, p, t);
            }
        });
        ui.separator();
        let pestana = self.pestana;
        egui::ScrollArea::vertical().auto_shrink([false, false]).show(ui, |ui| match pestana {
            Pestana::Historia => self.historia(ui, b),
            Pestana::Sucesos => self.sucesos_ui(ui, b),
            _ if b.sin_red() => self.sin_red_ui(ui, b),
            _ => match l.filter(|l| l.resumen.is_some()) {
                None => self.sin_lecturas(ui, b),
                Some(l) => match pestana {
                    Pestana::Resumen => self.resumen_ui(ui, d, l),
                    Pestana::Vision => self.vision(ui, b, l),
                    Pestana::Red => self.red(ui, d, l),
                    Pestana::Quimica => self.quimica(ui, d, l),
                    Pestana::Cuerpo => self.cuerpo(ui, d, l),
                    _ => {}
                },
            },
        });
    }

    fn sin_red_ui(&self, ui: &mut Ui, b: &BotCfg) {
        ui.add_space(20.0);
        let quien = if b.programa == "entrenamiento.minecraft" {
            ", el maestro del entrenamiento por imitación: un piloto automático que mueve el cuerpo con los patrones \
             de las lecciones"
        } else {
            ""
        };
        ui.label(
            RichText::new(format!(
                "{} no tiene red. Lo mueve el programa {}{quien}. No hay lecturas de cerebro que enseñar: ni lo que \
                 ve, ni su red, ni su química, ni su cuerpo por dentro.",
                b.nombre, b.programa
            ))
            .size(14.0),
        );
        ui.add_space(6.0);
        nota(
            ui,
            &format!(
                "Lo que hace queda en logs/cerebro-{}.log, en la carpeta del servidor; en «Sucesos» están las líneas de la \
                 consola que lo nombran. Ver docs/MINECRAFT.md, «Un bot sin red: el maestro».",
                b.nombre
            ),
        );
    }

    fn sin_lecturas(&self, ui: &mut Ui, b: &BotCfg) {
        ui.add_space(20.0);
        let t = match self.servidor.estado {
            Estado::Parado => format!(
                "El servidor está parado. Arráncalo para ver a {} en vivo; mientras tanto, «Historia» y «Sucesos» \
                 enseñan lo que quedó registrado.",
                b.nombre
            ),
            Estado::Arrancando => "El servidor está arrancando; cada cerebro tarda un poco en cargar.".into(),
            _ => format!(
                "Todavía no llegan lecturas de {}. Su cerebro las da por UDP en el puerto {} entre dos tics, y solo si \
                 arrancó con el código que tiene el buzón del panel (cerebro/interfaz/panel.py): un cerebro que ya \
                 estaba en marcha antes de ese código no contesta hasta que se reinicie el servidor.",
                b.nombre, b.puerto
            ),
        };
        ui.label(RichText::new(t).size(14.0));
    }

    // ------------------------------------------------------------------ resumen
    fn resumen_ui(&mut self, ui: &mut Ui, d: &Compartido, l: &Lectura) {
        let r = l.resumen.as_ref();
        let dia_s = self.config.dia_s();
        let sino = |x: Option<bool>| match x {
            Some(true) => "sí".to_string(),
            Some(false) => "no".to_string(),
            None => "—".to_string(),
        };
        ui.columns(3, |c| {
            grupo(
                &mut c[0],
                "res_cerebro",
                "Cerebro",
                &[
                    ("Edad", valor(f(r, "/t_ms").map(|t| t / 1000.0 / dia_s), 2, " días del mundo")),
                    ("Tiempo de cerebro", estilo::duracion(f(r, "/t_ms").unwrap_or(f64::NAN) / 1000.0)),
                    ("Neuronas", valor(f(r, "/neuronas"), 0, "")),
                    ("Sinapsis", valor(f(r, "/sinapsis"), 0, "")),
                    ("Plasticidad", f(r, "/plasticidad").map(|p| format!("×{}", num(p, 2))).unwrap_or("—".into())),
                    ("Aprende", sino(r.and_then(|r| r.get("aprendizaje")).and_then(|x| x.as_bool()))),
                    (
                        "Velocidad",
                        f(r, "/velocidad").map(|v| format!("×{} del tiempo real", num(v, 2))).unwrap_or("—".into()),
                    ),
                ],
            );
            grupo(
                &mut c[1],
                "res_cuerpo",
                "Cuerpo",
                &[
                    ("Temperatura", valor(f(r, "/cuerpo/temperatura/central"), 2, " °C")),
                    ("Hambre", valor(f(r, "/cuerpo/energia/hambre"), 2, "")),
                    ("Glucosa", valor(f(r, "/cuerpo/energia/glucosa"), 2, "")),
                    ("Cansancio", valor(f(r, "/cuerpo/cansancio/indice"), 2, "")),
                    ("Salud", valor(f(r, "/cuerpo/salud"), 2, "")),
                    ("Frecuencia cardíaca", valor(f(r, "/cuerpo/circulacion/frecuencia"), 2, "")),
                    (
                        "Postura",
                        r.and_then(|r| r.pointer("/cuerpo/postura/tipo")).map(texto_valor).unwrap_or("—".into()),
                    ),
                ],
            );
            grupo(
                &mut c[2],
                "res_animo",
                "Ánimo",
                &[
                    ("Dopamina (ATV)", valor(f(r, "/animo/dopamina"), 2, " Hz")),
                    ("Habénula lateral", valor(f(r, "/animo/habenula"), 2, " Hz")),
                    ("Necesidad social", valor(f(r, "/animo/necesidad_social"), 2, " Hz")),
                    ("Compañía", valor(f(r, "/animo/compania"), 2, " Hz")),
                    ("Tacto afectivo", valor(f(r, "/animo/tacto_afectivo"), 2, " Hz")),
                    ("Oxitocina", valor(f(r, "/quimica/OXT"), 2, "")),
                    ("Cortisol", valor(f(r, "/quimica/CORT"), 2, "")),
                ],
            );
        });
        titulo(ui, "Ojos");
        egui::Grid::new("res_ojos").num_columns(5).spacing([18.0, 4.0]).striped(true).show(ui, |ui| {
            for c in ["Ojo", "Azimut", "Elevación", "Apertura del párpado", "Pupila"] {
                ui.label(RichText::new(c).color(estilo::TEXTO_2).size(12.5));
            }
            ui.end_row();
            for (lado, nombre) in [("I", "izquierdo"), ("D", "derecho")] {
                ui.label(nombre);
                ui.label(valor(f(r, &format!("/ojos/{lado}/azimut")), 0, "°"));
                ui.label(valor(f(r, &format!("/ojos/{lado}/elevacion")), 0, "°"));
                ui.label(valor(f(r, &format!("/ojos/{lado}/parpado")), 2, ""));
                ui.label(valor(f(r, &format!("/ojos/{lado}/pupila")), 1, " mm"));
                ui.end_row();
            }
        });
        titulo(ui, "En vivo");
        elegir_ventana(ui, &mut self.ventana_vivo_s, &[(300.0, "5 min"), (900.0, "15 min"), (3600.0, "1 h")]);
        let (ahora, v) = (d.ahora(), self.ventana_vivo_s);
        ui.columns(2, |c| {
            vivo(&mut c[0], l, ahora, v, "velocidad", "Velocidad (s de cerebro por s real)", "");
            vivo(&mut c[1], l, ahora, v, "animo.dopamina", "Dopamina del ATV (Hz)", "Hz");
            vivo(&mut c[0], l, ahora, v, "cuerpo.temperatura", "Temperatura central (°C)", "°C");
            vivo(&mut c[1], l, ahora, v, "animo.compania", "Compañía (Hz)", "Hz");
        });
    }

    // ------------------------------------------------------------------ lo que ve
    fn vision(&mut self, ui: &mut Ui, b: &BotCfg, l: &Lectura) {
        let Some(v) = l.vista.as_ref() else {
            ui.add_space(12.0);
            ui.label(if l.detalle.is_some() {
                "El mundo todavía no le ha mandado ninguna imagen (o sus ojos no la reciben)."
            } else {
                "Esperando el detalle de este cerebro (llega un segundo después de pedirlo)."
            });
            return;
        };
        let ya = self.texturas.get(&b.nombre).map(|(_, n)| *n);
        if ya != Some(l.vista_n) {
            let img = egui::ColorImage::from_gray([v.ancho, v.alto], &v.pixeles);
            match self.texturas.get_mut(&b.nombre) {
                Some((t, n)) => {
                    t.set(img, egui::TextureOptions::NEAREST);
                    *n = l.vista_n;
                }
                None => {
                    let t = ui.ctx().load_texture(format!("retina-{}", b.nombre), img, egui::TextureOptions::NEAREST);
                    self.texturas.insert(b.nombre.clone(), (t, l.vista_n));
                }
            }
        }
        let tex = self.texturas[&b.nombre].0.id();
        let r = l.resumen.as_ref();
        let mut ojos = Vec::new();
        for (lado, etq) in [("I", "I"), ("D", "D")] {
            if let (Some(az), Some(el)) =
                (f(r, &format!("/ojos/{lado}/azimut")), f(r, &format!("/ojos/{lado}/elevacion")))
            {
                ojos.push((etq, az, el, f(r, &format!("/ojos/{lado}/parpado")).unwrap_or(0.0)));
            }
        }
        ui.add_space(4.0);
        nota(
            ui,
            &format!(
                "La luminancia que le llega del mundo: {} × {} puntos para {}° × {}°{}. Las cruces marcan hacia dónde \
                 mira cada ojo (I, izquierdo; D, derecho); cada retina toma de aquí lo que cae en su campo alrededor de \
                 su mirada.",
                v.ancho,
                v.alto,
                num(v.campo[0], 0),
                num(v.campo[1], 0),
                if v.angular { ", con la misma escala en grados en todo el campo" } else { "" }
            ),
        );
        ui.add_space(4.0);
        graficos::retina(ui, tex, v, &ojos, 980.0);
        let s = l.detalle.as_ref().and_then(|d| d.get("sentidos"));
        titulo(ui, "Lo que acaba de entrar por los sentidos");
        egui::Grid::new("sentidos").num_columns(2).spacing([16.0, 4.0]).show(ui, |ui| {
            dato(ui, "Luz en el ojo izquierdo", valor(f(s, "/luz/I"), 3, ""));
            ui.end_row();
            dato(ui, "Luz en el ojo derecho", valor(f(s, "/luz/D"), 3, ""));
            ui.end_row();
            dato(ui, "Dolor (media de los nociceptores)", valor(f(s, "/dolor"), 3, ""));
            ui.end_row();
            dato(ui, "Caricia (fibras C táctiles)", valor(f(s, "/caricia"), 3, ""));
            ui.end_row();
        });
    }

    // ------------------------------------------------------------------ red neuronal
    fn red(&mut self, ui: &mut Ui, d: &Compartido, l: &Lectura) {
        // los sistemas y el mapa de las regiones, uno al lado del otro
        ui.columns(2, |c| {
            self.red_sistemas(&mut c[0], l);
            self.red_regiones(&mut c[1], l);
        });
        if let Some(s) = self.sistema.clone() {
            titulo(ui, &format!("Historia de {s}"));
            elegir_ventana(ui, &mut self.ventana_vivo_s, &[(300.0, "5 min"), (900.0, "15 min"), (3600.0, "1 h")]);
            vivo(ui, l, d.ahora(), self.ventana_vivo_s, &format!("sistemas.{s}"), &format!("{s} (Hz)"), "Hz");
        }
        if let (Some(reg), Some(p), Some(hz)) = (self.region.clone(), &l.poblaciones, &l.pops)
            && p.nombres.len() == hz.len()
        {
            let pref = format!("{reg}.");
            let pops: Vec<(String, f64, String)> = p
                .nombres
                .iter()
                .enumerate()
                .filter(|(_, n)| n.starts_with(&pref))
                .map(|(i, n)| (n[pref.len()..].to_string(), hz[i] as f64, format!("{n} · {} neuronas", num(p.n[i], 0))))
                .collect();
            titulo(ui, &format!("Poblaciones de {reg}"));
            nota(
                ui,
                "Tasa de disparo de cada población de la región en el último segundo (hemisferio y tipo de neurona).",
            );
            let max = pops.iter().map(|x| x.1).filter(|x| x.is_finite()).fold(0.0, f64::max).max(0.1) * 1.1;
            graficos::barras(ui, &pops, max, estilo::SERIES[0], "Hz", 250.0, None);
        }
        titulo(ui, "Sinapsis");
        let s = l.detalle.as_ref().and_then(|d| d.get("sinapsis"));
        match s {
            None => nota(ui, "Llegan con el detalle."),
            Some(s) => {
                let total = f(Some(s), "/total").unwrap_or(f64::NAN);
                egui::Grid::new("sinapsis").num_columns(4).spacing([20.0, 4.0]).striped(true).show(ui, |ui| {
                    for c in ["Regla de plasticidad", "Sinapsis", "Parte", "Peso medio (w / w máx.)"] {
                        ui.label(RichText::new(c).color(estilo::TEXTO_2).size(12.5));
                    }
                    ui.end_row();
                    if let Some(o) = s.get("por_regla").and_then(|x| x.as_object()) {
                        for (regla, n) in o {
                            let n = n.as_f64().unwrap_or(f64::NAN);
                            let w = s
                                .get("pesos")
                                .and_then(|p| p.get(regla))
                                .and_then(|p| p.get("w_rel"))
                                .and_then(|x| x.as_f64());
                            ui.label(regla);
                            ui.label(num(n, 0));
                            ui.label(format!("{} %", num(100.0 * n / total, 1)));
                            ui.label(valor(w, 3, ""));
                            ui.end_row();
                        }
                    }
                });
                nota(
                    ui,
                    &format!(
                        "En total {} sinapsis; el recambio del adulto tiende a {}. El peso medio se recalcula cada 20 s.",
                        num(total, 0),
                        valor(f(Some(s), "/objetivo"), 0, "")
                    ),
                );
            }
        }
    }

    fn red_sistemas(&mut self, ui: &mut Ui, l: &Lectura) {
        let r = l.resumen.as_ref();
        titulo(ui, "Actividad por sistemas");
        nota(ui, "Tasa media de disparo de cada sistema en el último segundo. Clic en uno: su historia.");
        let sis: Vec<(String, f64, String)> = r
            .and_then(|r| r.get("sistemas"))
            .and_then(|s| s.as_object())
            .map(|o| {
                o.iter()
                    .map(|(k, v)| (k.clone(), v.as_f64().unwrap_or(f64::NAN), "clic: su historia".to_string()))
                    .collect()
            })
            .unwrap_or_default();
        if sis.is_empty() {
            nota(ui, "Hacen falta dos lecturas seguidas para tener las tasas: llegan en un segundo.");
            return;
        }
        let max = sis.iter().map(|x| x.1).filter(|x| x.is_finite()).fold(0.0, f64::max) * 1.1;
        let elegida = self.sistema.as_ref().and_then(|s| sis.iter().position(|x| &x.0 == s));
        if let Some(i) = graficos::barras(ui, &sis, max, estilo::SERIES[0], "Hz", 205.0, elegida) {
            self.sistema = if elegida == Some(i) { None } else { Some(sis[i].0.clone()) };
        }
    }

    fn red_regiones(&mut self, ui: &mut Ui, l: &Lectura) {
        titulo(ui, "Regiones");
        nota(ui, "Una casilla por región, agrupadas por división; el color es su tasa media. Clic: sus poblaciones.");
        let (Some(p), Some(hz)) = (&l.poblaciones, &l.pops) else {
            nota(
                ui,
                "Esperando el nombre de cada población y sus tasas (llegan con el detalle, en un par de segundos).",
            );
            return;
        };
        if p.nombres.len() != hz.len() {
            return;
        }
        // región = las dos primeras partes del nombre de la población (gb.vta.I.DA -> gb.vta)
        let mut regiones: Vec<(String, String, f64, f64)> = Vec::new();
        let mut indice: HashMap<String, usize> = HashMap::new();
        for (i, nombre) in p.nombres.iter().enumerate() {
            let mut partes = nombre.splitn(3, '.');
            let div = partes.next().unwrap_or("").to_string();
            let reg = partes.next().unwrap_or("");
            let clave = format!("{div}.{reg}");
            let k = *indice.entry(clave.clone()).or_insert_with(|| {
                regiones.push((div, clave, 0.0, 0.0));
                regiones.len() - 1
            });
            let h = hz[i] as f64;
            if h.is_finite() {
                regiones[k].2 += h * p.n[i];
            }
            regiones[k].3 += p.n[i];
        }
        let mut divisiones: Vec<(String, String)> =
            DIVISIONES.iter().map(|(a, b)| (a.to_string(), b.to_string())).collect();
        for (div, _, _, _) in &regiones {
            if !divisiones.iter().any(|(a, _)| a == div) {
                divisiones.push((div.clone(), div.clone()));
            }
        }
        let mut filas: Vec<(String, Vec<Celda>)> = Vec::new();
        let mut max_hz: f64 = 1.0;
        for (pref, nombre) in &divisiones {
            let celdas: Vec<Celda> = regiones
                .iter()
                .filter(|x| &x.0 == pref)
                .map(|(_, clave, esp, n)| {
                    let hz = esp / n.max(1.0);
                    max_hz = max_hz.max(hz);
                    Celda { clave: clave.clone(), etiqueta: clave.clone(), hz, n: *n }
                })
                .collect();
            if !celdas.is_empty() {
                filas.push((nombre.clone(), celdas));
            }
        }
        let elegida = self.region.clone();
        if let Some(c) = graficos::mapa_calor(ui, &filas, max_hz, elegida.as_deref()) {
            self.region = if elegida.as_deref() == Some(c.as_str()) { None } else { Some(c) };
        }
    }

    // ------------------------------------------------------------------ química y ánimo
    fn quimica(&mut self, ui: &mut Ui, d: &Compartido, l: &Lectura) {
        let r = l.resumen.as_ref();
        titulo(ui, "Neuromoduladores y hormonas en el encéfalo");
        nota(ui, "Nivel medio en todo el encéfalo respecto del de reposo (1). Azul: por debajo; rojo: por encima.");
        let filas: Vec<(String, f64, String)> = SUSTANCIAS
            .iter()
            .filter_map(|(k, n)| Some((n.to_string(), f(r, &format!("/quimica/{k}"))?, String::new())))
            .collect();
        graficos::barras_centro(ui, &filas, 1.0, 1.0, 210.0);
        ui.add_space(6.0);
        ui.columns(2, |c| {
            c[0].label(RichText::new("Núcleos del ánimo").strong());
            nota(&mut c[0], "Tasa media de disparo (media móvil de 1 s). Pasa el ratón para ver las poblaciones.");
            let hz: Vec<(String, f64, String)> = ANIMO_HZ
                .iter()
                .filter_map(|(k, n, pops)| Some((n.to_string(), f(r, &format!("/animo/{k}"))?, pops.to_string())))
                .collect();
            let max = hz.iter().map(|x| x.1).filter(|x| x.is_finite()).fold(0.0, f64::max).max(1.0) * 1.1;
            graficos::barras(&mut c[0], &hz, max, estilo::SERIES[0], "Hz", 200.0, None);
            c[1].label(RichText::new("En sus regiones").strong());
            nota(&mut c[1], "Nivel respecto del de reposo (1).");
            let nv: Vec<(String, f64, String)> = ANIMO_NIVEL
                .iter()
                .filter_map(|(k, n)| Some((n.to_string(), f(r, &format!("/animo/{k}"))?, String::new())))
                .collect();
            graficos::barras_centro(&mut c[1], &nv, 1.0, 1.0, 190.0);
        });
        titulo(ui, "En vivo");
        elegir_ventana(ui, &mut self.ventana_vivo_s, &[(300.0, "5 min"), (900.0, "15 min"), (3600.0, "1 h")]);
        let (ahora, v) = (d.ahora(), self.ventana_vivo_s);
        ui.columns(2, |c| {
            vivo(&mut c[0], l, ahora, v, "animo.dopamina", "Dopamina del ATV (Hz)", "Hz");
            vivo(&mut c[1], l, ahora, v, "animo.habenula", "Habénula lateral (Hz)", "Hz");
            vivo(&mut c[0], l, ahora, v, "animo.necesidad_social", "Necesidad social (Hz)", "Hz");
            vivo(&mut c[1], l, ahora, v, "animo.compania", "Compañía (Hz)", "Hz");
            vivo(&mut c[0], l, ahora, v, "quimica.OXT", "Oxitocina (1 = reposo)", "");
            vivo(&mut c[1], l, ahora, v, "quimica.CORT", "Cortisol (1 = reposo)", "");
            vivo(&mut c[0], l, ahora, v, "quimica.DA", "Dopamina en el encéfalo (1 = reposo)", "");
            vivo(&mut c[1], l, ahora, v, "quimica.5HT", "Serotonina (1 = reposo)", "");
        });
    }

    // ------------------------------------------------------------------ cuerpo
    fn cuerpo(&mut self, ui: &mut Ui, d: &Compartido, l: &Lectura) {
        let Some(c) = l.resumen.as_ref().and_then(|r| r.get("cuerpo")).filter(|c| c.is_object()) else {
            ui.add_space(12.0);
            ui.label("Este cerebro vive sin medio interno (sin fisiología): no hay cuerpo que leer.");
            return;
        };
        nota(
            ui,
            "El medio interno del bot. Salvo la temperatura (°C) y la pupila (mm), los valores son relativos: 1 es su \
             nivel de reposo; el hambre, el cansancio y el malestar van de 0 a 1.",
        );
        ui.add_space(4.0);
        ui.horizontal(|ui| {
            dato(ui, "Salud", valor(c.get("salud").and_then(|x| x.as_f64()), 2, ""));
            ui.add_space(12.0);
            dato(ui, "Vivo", texto_valor(c.get("vivo").unwrap_or(&Value::Null)));
            ui.add_space(12.0);
            dato(ui, "Reloj del cuerpo", valor(c.get("horas").and_then(|x| x.as_f64()), 1, " h"));
        });
        ui.add_space(4.0);
        let grupos: Vec<(&str, &Value)> =
            GRUPOS_CUERPO.iter().filter_map(|(k, t)| Some((*t, c.get(*k).filter(|g| g.is_object())?))).collect();
        ui.columns(3, |cols| {
            for (i, (t, g)) in grupos.iter().enumerate() {
                let ui = &mut cols[i % 3];
                ui.label(RichText::new(*t).strong());
                egui::Grid::new(("cuerpo", i)).num_columns(2).spacing([12.0, 3.0]).show(ui, |ui| {
                    for (k, v) in g.as_object().unwrap() {
                        dato(ui, etiqueta_campo(k), texto_valor(v));
                        ui.end_row();
                    }
                });
                ui.add_space(8.0);
            }
        });
        if let Some(s) = c.get("sucesos").and_then(|s| s.as_array()).filter(|s| !s.is_empty()) {
            titulo(ui, "Sucesos del cuerpo");
            for x in s {
                ui.label(texto_valor(x));
            }
        }
        titulo(ui, "En vivo");
        elegir_ventana(ui, &mut self.ventana_vivo_s, &[(300.0, "5 min"), (900.0, "15 min"), (3600.0, "1 h")]);
        let (ahora, v) = (d.ahora(), self.ventana_vivo_s);
        ui.columns(2, |cols| {
            for (i, (clave, _)) in CUERPO.iter().enumerate() {
                let (nombre, unidad) = nombre_cuerpo(clave);
                vivo(&mut cols[i % 2], l, ahora, v, &format!("cuerpo.{clave}"), nombre, unidad);
            }
        });
    }

    // ------------------------------------------------------------------ historia (registro del cuidador)
    fn historia(&mut self, ui: &mut Ui, b: &BotCfg) {
        let cola = format!("_{}.csv", b.nombre);
        let reg = self.registro.as_ref().filter(|r| r.ruta.to_string_lossy().ends_with(&cola));
        let Some(reg) = reg else {
            ui.add_space(12.0);
            if !b.criar {
                ui.label(format!(
                    "No hay registro de {}: es un bot de visita (\"criar\": false en config/cerebro.json), y el \
                     cuidador solo registra a los bots que cría.",
                    b.nombre
                ));
                return;
            }
            ui.label(format!(
                "No hay registro de {} (registros/FECHA_{}.csv). Lo escribe el mod mientras el cuidador está activo: \
                 una fila cada 20 tics con su cuerpo, su ánimo y su química.",
                b.nombre, b.nombre
            ));
            return;
        };
        nota(
            ui,
            &format!(
                "{} · {} filas, una cada 20 tics, que son un segundo de juego. El eje cuenta minutos de juego: si el \
                 servidor va con retraso, duran más que un minuto real. Lo escribe el mod: leerlo no le cuesta nada al \
                 cerebro.",
                reg.ruta.file_name().map(|n| n.to_string_lossy().to_string()).unwrap_or_default(),
                num(reg.filas() as f64, 0)
            ),
        );
        elegir_ventana(
            ui,
            &mut self.ventana_hist_min,
            &[(10.0, "10 min"), (60.0, "1 h"), (360.0, "6 h"), (f64::INFINITY, "todo")],
        );
        // las columnas que se pueden dibujar (las que tienen algún número)
        let disponibles: Vec<(usize, String)> = reg
            .cabecera
            .iter()
            .enumerate()
            .filter(|(i, c)| *c != "tic" && *c != "hora" && reg.columnas[*i].iter().any(|v| v.is_finite()))
            .map(|(i, c)| (i, c.clone()))
            .collect();
        ui.horizontal_wrapped(|ui| {
            nota(ui, "Series:");
            for (_, c) in &disponibles {
                let activa = self.columnas.contains(c);
                if ui.selectable_label(activa, etiqueta_registro(c)).clicked() {
                    if activa {
                        self.columnas.retain(|x| x != c);
                    } else {
                        self.columnas.push(c.clone());
                    }
                }
            }
        });
        ui.add_space(6.0);
        let filas_total = reg.filas();
        let n = if self.ventana_hist_min.is_finite() { (self.ventana_hist_min * 60.0) as usize } else { filas_total };
        let ver = n.min(filas_total).max(2);
        let x0 = -((ver as f64 - 1.0) / 60.0);
        let elegidas: Vec<(usize, String)> =
            self.columnas.iter().filter_map(|c| disponibles.iter().find(|(_, d)| d == c).cloned()).collect();
        if elegidas.is_empty() {
            nota(ui, "Elige alguna serie.");
        }
        ui.columns(2, |cols| {
            for (k, (i, c)) in elegidas.iter().enumerate() {
                let ui = &mut cols[k % 2];
                let pts = reg.serie(*i, n, 900);
                let nombre = etiqueta_registro(c);
                ui.label(RichText::new(&nombre).size(13.0));
                graficos::lineas(
                    ui,
                    &[Serie { nombre: &nombre, color: estilo::SERIES[0], puntos: &pts }],
                    110.0,
                    "",
                    (x0, 0.0),
                    None,
                    &hace_min,
                );
                ui.add_space(6.0);
            }
        });
    }

    // ------------------------------------------------------------------ sucesos
    fn sucesos_ui(&mut self, ui: &mut Ui, b: &BotCfg) {
        nota(
            ui,
            &format!(
                "Las líneas de la consola del servidor que nombran a {}, de la más nueva a la más vieja.",
                b.nombre
            ),
        );
        ui.add_space(4.0);
        match self.sucesos.get(&b.nombre) {
            None => nota(ui, "Ninguna todavía."),
            Some(s) => {
                for l in s.iter().rev() {
                    ui.horizontal_wrapped(|ui| {
                        ui.label(RichText::new(&l.hora).monospace().color(estilo::TEXTO_2).size(12.0));
                        match l.nivel.as_str() {
                            "WARN" => {
                                ui.label(RichText::new("⚠").color(estilo::AVISO));
                            }
                            "ERROR" => {
                                ui.label(RichText::new("✖").color(estilo::CRITICO));
                            }
                            _ => {}
                        }
                        ui.label(RichText::new(&l.texto).size(13.0));
                    });
                }
            }
        }
    }

    // ================================================================== diálogos
    pub fn ventanas(&mut self, ctx: &egui::Context) {
        self.ventana_nuevo(ctx);
        self.ventana_ajustes(ctx);
        self.ventana_versiones(ctx);
        self.ventana_tareas(ctx);
        self.ventana_confirmar(ctx);
    }

    fn ventana_confirmar(&mut self, ctx: &egui::Context) {
        let Some(c) = self.confirmar.take() else { return };
        let mut quedar = true;
        let mut si = false;
        egui::Window::new(&c.titulo)
            .collapsible(false)
            .resizable(false)
            .anchor(egui::Align2::CENTER_CENTER, egui::vec2(0.0, 0.0))
            .show(ctx, |ui| {
                ui.set_max_width(440.0);
                ui.label(&c.texto);
                ui.add_space(8.0);
                ui.horizontal(|ui| {
                    if ui.button(&c.si).clicked() {
                        si = true;
                    }
                    if ui.button("Cancelar").clicked() {
                        quedar = false;
                    }
                });
            });
        if si {
            self.ejecutar(c.accion.clone(), ctx);
        } else if quedar {
            self.confirmar = Some(c);
        }
    }

    fn ventana_nuevo(&mut self, ctx: &egui::Context) {
        let Some(mut f) = self.nuevo.take() else { return };
        let mut abierto = true;
        let mut crear = false;
        let en_marcha = self.servidor.atiende();
        let parado = self.parado();
        let bots = self.bots();
        egui::Window::new("Bot nuevo").open(&mut abierto).collapsible(false).resizable(false).default_width(520.0).show(ctx, |ui| {
            ui.horizontal(|ui| {
                ui.label("Nombre");
                ui.add(egui::TextEdit::singleline(&mut f.nombre).hint_text("p. ej. Carla").desired_width(180.0));
            });
            nota(ui, "Es su nombre de jugador: de 3 a 16 letras, cifras o _.");
            ui.add_space(6.0);
            ui.label(RichText::new("Su cerebro").strong());
            ui.radio_value(&mut f.origen, Origen::Plantilla, "Uno nuevo, recién desarrollado (una plantilla)");
            ui.radio_value(&mut f.origen, Origen::Bot, "La copia del cerebro guardado de otro bot");
            ui.radio_value(&mut f.origen, Origen::Version, "Un cerebro de una versión guardada");
            ui.add_space(4.0);
            egui::Frame::new().fill(estilo::TARJETA).corner_radius(6.0).inner_margin(egui::Margin::same(8)).show(ui, |ui| {
                ui.set_width(ui.available_width());
                match f.origen {
                    Origen::Plantilla => self.nuevo_plantilla(ui, &mut f, &bots),
                    Origen::Bot => {
                        if self.guardados.is_empty() {
                            nota(ui, "No hay cerebros guardados en cerebros/.");
                        } else {
                            let sel = self.guardados.iter().find(|g| g.nombre == f.bot);
                            let texto = sel.map(|g| g.nombre.clone()).unwrap_or("elige uno".into());
                            egui::ComboBox::from_id_salt("clonar").selected_text(texto).width(260.0).show_ui(ui, |ui| {
                                for g in &self.guardados {
                                    let t = format!(
                                        "{} · {} días · escala {}",
                                        g.nombre,
                                        g.dias.map(|x| num(x, 1)).unwrap_or("—".into()),
                                        estilo::compacto(g.escala)
                                    );
                                    ui.selectable_value(&mut f.bot, g.nombre.clone(), t);
                                }
                            });
                            nota(
                                ui,
                                "Nace con una copia de lo último que guardó ese cerebro, y con sus ajustes. Desde \
                                 entonces cada uno aprende por su cuenta.",
                            );
                        }
                    }
                    Origen::Version => {
                        if self.versiones.is_empty() {
                            nota(ui, "No hay versiones guardadas (versiones/).");
                        } else {
                            egui::ComboBox::from_id_salt("version").selected_text(f.version.clone()).width(260.0).show_ui(ui, |ui| {
                                for v in &self.versiones {
                                    if ui.selectable_value(&mut f.version, v.nombre.clone(), format!("{} · {}", v.nombre, fecha_legible(&v.fecha))).clicked() {
                                        f.cerebro = v.cerebros.first().map(|c| c.nombre.clone()).unwrap_or_default();
                                    }
                                }
                            });
                            if let Some(v) = self.versiones.iter().find(|v| v.nombre == f.version) {
                                egui::ComboBox::from_id_salt("cerebro_version").selected_text(f.cerebro.clone()).width(260.0).show_ui(ui, |ui| {
                                    for c in &v.cerebros {
                                        let t = format!("{} · {} días · escala {}", c.nombre, num(c.dias, 1), estilo::compacto(c.escala));
                                        ui.selectable_value(&mut f.cerebro, c.nombre.clone(), t);
                                    }
                                });
                                if !v.nota.is_empty() {
                                    nota(ui, &v.nota);
                                }
                            }
                            nota(ui, "Con los ajustes con que vivía en esa versión (versiones.py montar … --como).");
                        }
                    }
                }
            });
            ui.add_space(6.0);
            let error = self.validar_nuevo(&f, &bots);
            let puede_ahora = match f.origen {
                Origen::Plantilla => parado || en_marcha,
                _ => parado,
            };
            if let Err(e) = &error {
                ui.horizontal_wrapped(|ui| {
                    ui.label(RichText::new("⚠").color(estilo::AVISO));
                    ui.label(e.as_str());
                });
            }
            if !puede_ahora {
                ui.horizontal_wrapped(|ui| {
                    ui.label(RichText::new("⚠").color(estilo::AVISO));
                    ui.label(if f.origen == Origen::Plantilla {
                        "El servidor no lo arrancó este panel: créalo desde su consola (/cerebro nacer NOMBRE ESCALA SEMILLA)."
                    } else {
                        "Con el servidor parado: en marcha, el mod reescribe la configuración."
                    });
                });
            }
            if self.tarea_en_curso() {
                nota(ui, "Espera a que acabe la tarea en curso.");
            }
            ui.add_space(4.0);
            ui.horizontal(|ui| {
                let ok = error.is_ok() && puede_ahora && !self.tarea_en_curso();
                if ui.add_enabled(ok, egui::Button::new(RichText::new("Crear").strong())).clicked() {
                    crear = true;
                }
            });
        });
        if crear {
            let nombre = f.nombre.trim().to_string();
            match f.origen {
                Origen::Plantilla if self.servidor.atiende() => {
                    self.orden(&format!("cerebro nacer {} {} {}", nombre, f.escala, f.semilla));
                    self.avisar(format!("{nombre} nace en el punto de aparición; su cerebro tarda en arrancar"), false);
                }
                Origen::Plantilla => {
                    let mut args = vec![
                        "nuevo".to_string(),
                        nombre.clone(),
                        "--escala".into(),
                        format!("{}", f.escala),
                        "--semilla".into(),
                        f.semilla.to_string(),
                        "--deglucion".into(),
                        f.deglucion.clone(),
                        "--hilos".into(),
                        f.hilos.to_string(),
                        "--dispositivo".into(),
                        f.dispositivo.clone(),
                    ];
                    if f.con_plasticidad {
                        args.push("--plasticidad".into());
                        args.push(format!("{}", f.plasticidad));
                    }
                    self.lanzar(&format!("Crear a {nombre}"), args, ctx);
                }
                Origen::Bot => self.lanzar(
                    &format!("Crear a {nombre} con el cerebro de {}", f.bot),
                    vec!["clonar".into(), f.bot.clone(), nombre.clone()],
                    ctx,
                ),
                Origen::Version => {
                    let como = if nombre.eq_ignore_ascii_case(&f.cerebro) { None } else { Some(nombre.clone()) };
                    self.ejecutar(Accion::Montar { version: f.version.clone(), cerebro: f.cerebro.clone(), como }, ctx);
                }
            }
            self.seleccion = None;
            abierto = false;
        }
        if abierto {
            self.nuevo = Some(f);
        }
    }

    fn nuevo_plantilla(&self, ui: &mut Ui, f: &mut crate::app::FormNuevo, bots: &[BotCfg]) {
        let hay =
            self.plantillas.iter().find(|p| (p.escala - f.escala).abs() < 1e-9 && p.semilla == f.semilla).cloned();
        let texto = format!("escala {} · semilla {}", estilo::compacto(f.escala), f.semilla);
        ui.horizontal(|ui| {
            ui.label("Plantilla");
            egui::ComboBox::from_id_salt("plantilla").selected_text(texto).width(300.0).show_ui(ui, |ui| {
                for p in &self.plantillas {
                    let igual = (p.escala - f.escala).abs() < 1e-9 && p.semilla == f.semilla;
                    let t = format!(
                        "escala {} · semilla {} · {} neuronas",
                        estilo::compacto(p.escala),
                        p.semilla,
                        num(p.n as f64, 0)
                    );
                    if ui.selectable_label(igual, t).clicked() {
                        f.escala = p.escala;
                        f.semilla = p.semilla;
                    }
                }
            });
        });
        ui.horizontal(|ui| {
            ui.label("Escala");
            ui.add(decimal(&mut f.escala, 3).range(0.005..=1.0).speed(0.001));
            ui.label("Semilla");
            ui.add(egui::DragValue::new(&mut f.semilla).range(1..=9999));
        });
        match &hay {
            Some(p) => nota(ui, &format!("Nace con ese cerebro recién desarrollado: {} neuronas.", num(p.n as f64, 0))),
            None => nota(
                ui,
                "No hay plantilla de esa escala y semilla: el cerebro se desarrollará la primera vez que arranque (a \
                 escala 0,02 tarda menos de un minuto; a escala 1, un cuarto de hora) y se guardará para los siguientes.",
            ),
        }
        nota(ui, "La escala es la fracción de la red completa de 8 millones de neuronas; la semilla, el individuo.");
        // (un bot sin red no tiene cerebro: su escala y su semilla no son las de ningún individuo)
        if let Some(o) =
            bots.iter().find(|b| !b.sin_red() && (b.escala - f.escala).abs() < 1e-9 && b.semilla == f.semilla)
        {
            ui.horizontal_wrapped(|ui| {
                ui.label(RichText::new("ⓘ").color(estilo::FRIO));
                ui.label(format!(
                    "{} es del mismo individuo (misma escala y semilla): nacerían con el mismo cerebro.",
                    o.nombre
                ));
            });
        }
        ui.add_space(4.0);
        if self.servidor.atiende() {
            nota(
                ui,
                "Con el servidor en marcha nace ya (/cerebro nacer), con la plasticidad de su cerebro, deglución refleja \
                 y 2 hilos de la CPU; se cambian luego, con el servidor parado, en sus ajustes.",
            );
            return;
        }
        ui.horizontal(|ui| {
            ui.checkbox(&mut f.con_plasticidad, "Fijar la plasticidad");
            ui.add_enabled(f.con_plasticidad, decimal(&mut f.plasticidad, 2).range(0.0..=5.0).speed(0.05).prefix("×"));
        });
        nota(
            ui,
            "Multiplica el ritmo de aprendizaje de la red (×1, el del adulto; ×2, un período crítico para que aprenda \
             más deprisa). Sin fijarla, arranca con la que tenía guardada.",
        );
        ui.horizontal(|ui| {
            ui.label("Deglución");
            ui.radio_value(&mut f.deglucion, "refleja".to_string(), "refleja").on_hover_text("Se traga lo que entra.");
            ui.radio_value(&mut f.deglucion, "voluntaria".to_string(), "voluntaria").on_hover_text(
                "Traga la red: su generador de la deglución solo dispara con lo apetecible (dulce, salado, umami).",
            );
            ui.add_space(12.0);
            ui.label("Hilos");
            ui.add(egui::DragValue::new(&mut f.hilos).range(1..=32));
        });
        elegir_dispositivo(ui, &mut f.dispositivo);
    }

    fn validar_nuevo(&self, f: &crate::app::FormNuevo, bots: &[BotCfg]) -> Result<(), String> {
        let n = f.nombre.trim();
        if !datos::nombre_valido(n) {
            return Err("El nombre tiene que tener de 3 a 16 letras, cifras o _.".into());
        }
        if let Some(b) = bots.iter().find(|b| b.nombre.eq_ignore_ascii_case(n)) {
            return Err(format!("Ya hay un bot {} en el mundo.", b.nombre));
        }
        let guardado = self.guardados.iter().find(|g| g.nombre.eq_ignore_ascii_case(n));
        match f.origen {
            Origen::Plantilla => {
                if !(f.escala > 0.0 && f.escala <= 1.0) {
                    return Err("La escala va de 0,005 a 1.".into());
                }
                if let Some(g) = guardado
                    && self.servidor.atiende()
                {
                    return Err(format!(
                        "{} ya tiene un cerebro guardado: nacería con él. Elige otro nombre, o hazlo con el servidor parado \
                             (el guardado queda aparte, en cerebros/{}/anterior_…).",
                        g.nombre, g.nombre
                    ));
                }
            }
            Origen::Bot => {
                if f.bot.is_empty() {
                    return Err("Elige de quién copiar el cerebro.".into());
                }
                if f.bot.eq_ignore_ascii_case(n) {
                    return Err(
                        "Para volver a poner a un bot con su propio cerebro, usa «Volver» en la lista de la izquierda."
                            .into(),
                    );
                }
            }
            Origen::Version => {
                if f.version.is_empty() || f.cerebro.is_empty() {
                    return Err("Elige la versión y el cerebro.".into());
                }
            }
        }
        Ok(())
    }

    fn ventana_ajustes(&mut self, ctx: &egui::Context) {
        let Some(mut a) = self.ajustes.take() else { return };
        let mut abierto = true;
        let mut guardar = false;
        egui::Window::new(format!("Ajustes de {}", a.nombre))
            .open(&mut abierto)
            .collapsible(false)
            .resizable(false)
            .show(ctx, |ui| {
                ui.horizontal(|ui| {
                    ui.checkbox(&mut a.con_plasticidad, "Fijar la plasticidad");
                    ui.add_enabled(
                        a.con_plasticidad,
                        decimal(&mut a.plasticidad, 2).range(0.0..=5.0).speed(0.05).prefix("×"),
                    );
                });
                nota(ui, "Sin fijarla, su cerebro arranca con la que tenía guardada.");
                ui.horizontal(|ui| {
                    ui.label("Deglución");
                    ui.radio_value(&mut a.deglucion, "refleja".to_string(), "refleja");
                    ui.radio_value(&mut a.deglucion, "voluntaria".to_string(), "voluntaria");
                });
                ui.horizontal(|ui| {
                    ui.label("Hilos");
                    ui.add(egui::DragValue::new(&mut a.hilos).range(1..=32));
                });
                elegir_dispositivo(ui, &mut a.dispositivo);
                nota(ui, "Valen desde el próximo arranque del servidor.");
                ui.add_space(6.0);
                if ui.add_enabled(self.parado(), egui::Button::new("Guardar")).clicked() {
                    guardar = true;
                }
            });
        if guardar {
            let n = a.nombre.clone();
            let pl = if a.con_plasticidad { Some(Value::from(a.plasticidad)) } else { None };
            let r = self
                .config
                .fijar_bot(&n, "plasticidad", pl)
                .and_then(|_| self.config.fijar_bot(&n, "deglucion", Some(Value::from(a.deglucion.clone()))))
                .and_then(|_| self.config.fijar_bot(&n, "hilos", Some(Value::from(a.hilos))))
                .and_then(|_| self.config.fijar_bot(&n, "dispositivo", Some(Value::from(a.dispositivo.clone()))));
            match r {
                Ok(()) => self.avisar(format!("Ajustes de {n} guardados"), false),
                Err(e) => self.avisar(e, true),
            }
            abierto = false;
        }
        if abierto {
            self.ajustes = Some(a);
        }
    }

    fn ventana_versiones(&mut self, ctx: &egui::Context) {
        if !self.ver_versiones {
            return;
        }
        let mut abierto = true;
        let mut accion: Option<Accion> = None;
        let mut confirmar: Option<Confirmacion> = None;
        let mut guardar = false;
        let parado = self.parado();
        let ocupado = self.tarea_en_curso();
        let bots = self.bots();
        let raiz = self.config.texto("raiz", "..");
        let del_repositorio = std::fs::canonicalize(self.config.raiz(&self.op.servidor)).ok()
            == std::fs::canonicalize(self.op.servidor.join("..")).ok();
        egui::Window::new("Versiones").open(&mut abierto).default_width(560.0).default_height(520.0).show(ctx, |ui| {
            nota(
                ui,
                &format!(
                    "Los cerebros arrancan con el código de {}.",
                    if del_repositorio { "este repositorio".to_string() } else { raiz.clone() }
                ),
            );
            if !del_repositorio
                && ui.add_enabled(parado && !ocupado, egui::Button::new("Volver al código del repositorio")).clicked() {
                    accion = Some(Accion::Codigo(None));
                }
            ui.add_space(6.0);
            ui.label(RichText::new("Guardar la versión de ahora").strong());
            nota(ui, "El código del cerebro, el mod y una copia del último guardado de cada bot.");
            ui.horizontal(|ui| {
                ui.label("Nombre");
                ui.add(egui::TextEdit::singleline(&mut self.nombre_version).hint_text("p. ej. 2026-12-11").desired_width(150.0));
                ui.label("Nota");
                ui.add(egui::TextEdit::singleline(&mut self.nota_version).desired_width(220.0));
            });
            let nombre_ok = !self.nombre_version.trim().is_empty()
                && self.nombre_version.trim().chars().all(|c| c.is_alphanumeric() || "-_.".contains(c))
                && !self.versiones.iter().any(|v| v.nombre == self.nombre_version.trim());
            if ui.add_enabled(nombre_ok && !ocupado, egui::Button::new("Guardar la versión")).clicked() {
                guardar = true;
            }
            if !parado {
                nota(ui, "Con el servidor en marcha copia el último guardado de cada cerebro: antes, «Guardar cerebros».");
            }
            ui.separator();
            egui::ScrollArea::vertical().auto_shrink([false, true]).show(ui, |ui| {
                if self.versiones.is_empty() {
                    nota(ui, "No hay versiones guardadas.");
                }
                for (i, v) in self.versiones.iter().enumerate() {
                    egui::CollapsingHeader::new(RichText::new(format!("{} · guardada el {}", v.nombre, fecha_legible(&v.fecha))).strong())
                        .id_salt(("version", &v.nombre))
                        .default_open(i == 0)
                        .show(ui, |ui| {
                            if !v.nota.is_empty() {
                                nota(ui, &v.nota);
                            }
                            for c in &v.cerebros {
                                ui.horizontal(|ui| {
                                    ui.label(RichText::new(&c.nombre).strong());
                                    nota(ui, &format!(
                                        "{} días del mundo · escala {} · semilla {} · {} neuronas",
                                        num(c.dias, 1),
                                        estilo::compacto(c.escala),
                                        c.semilla,
                                        num(c.n as f64, 0)
                                    ));
                                    ui.with_layout(egui::Layout::right_to_left(egui::Align::Center), |ui| {
                                        let b = ui
                                            .add_enabled(parado && !ocupado, egui::Button::new("Montar").small())
                                            .on_hover_text(format!("Pone este cerebro en {} (si no está, lo añade al mundo)", c.nombre))
                                            .on_disabled_hover_text("Con el servidor parado");
                                        if b.clicked() {
                                            let montar = Accion::Montar { version: v.nombre.clone(), cerebro: c.nombre.clone(), como: None };
                                            if bots.iter().any(|b| b.nombre.eq_ignore_ascii_case(&c.nombre)) {
                                                confirmar = Some(Confirmacion {
                                                    titulo: format!("Montar a {}", c.nombre),
                                                    texto: format!(
                                                        "{} vive ya en el mundo con su cerebro de ahora, que quedará aparte en \
                                                         cerebros/{}/anterior_FECHA. Desde el próximo arranque vivirá con el de la \
                                                         versión {}.",
                                                        c.nombre, c.nombre, v.nombre
                                                    ),
                                                    si: "Montar".into(),
                                                    accion: montar,
                                                });
                                            } else {
                                                accion = Some(montar);
                                            }
                                        }
                                    });
                                });
                            }
                            ui.horizontal(|ui| {
                                let b = ui
                                    .add_enabled(parado && !ocupado, egui::Button::new("Arrancar con su código"))
                                    .on_hover_text("versiones.py codigo: los cerebros vivirán con las reglas de esa versión")
                                    .on_disabled_hover_text("Con el servidor parado");
                                if b.clicked() {
                                    accion = Some(Accion::Codigo(Some(v.nombre.clone())));
                                }
                            });
                        });
                }
            });
        });
        if guardar {
            let mut args = vec!["guardar".to_string(), self.nombre_version.trim().to_string()];
            if !self.nota_version.trim().is_empty() {
                args.push("--nota".into());
                args.push(self.nota_version.trim().to_string());
            }
            let t = format!("Guardar la versión {}", self.nombre_version.trim());
            self.lanzar(&t, args, ctx);
            self.nombre_version.clear();
            self.nota_version.clear();
        }
        if let Some(a) = accion {
            self.ejecutar(a, ctx);
        }
        if confirmar.is_some() {
            self.confirmar = confirmar;
        }
        self.ver_versiones = abierto;
    }

    fn ventana_tareas(&mut self, ctx: &egui::Context) {
        if !self.ver_tareas {
            return;
        }
        let mut abierto = true;
        egui::Window::new("Tareas").open(&mut abierto).default_width(620.0).default_height(420.0).show(ctx, |ui| {
            if self.tareas.is_empty() {
                nota(
                    ui,
                    "Ninguna todavía: aquí sale lo que hace versiones.py al crear, copiar, quitar o montar cerebros.",
                );
            }
            egui::ScrollArea::vertical().auto_shrink([false, false]).show(ui, |ui| {
                for (i, t) in self.tareas.iter().enumerate().rev() {
                    let (icono, color) = match t.resultado() {
                        None => ("◔", estilo::AVISO),
                        Some(Ok(())) => ("✔", estilo::BUENO),
                        Some(Err(_)) => ("✖", estilo::CRITICO),
                    };
                    let cab = format!("{icono} {}", t.titulo);
                    egui::CollapsingHeader::new(RichText::new(cab).color(color))
                        .id_salt(("tarea", i))
                        .default_open(i + 1 == self.tareas.len())
                        .show(ui, |ui| {
                            ui.label(RichText::new(&t.orden).monospace().color(estilo::TEXTO_2).size(12.0));
                            match t.resultado() {
                                None => {
                                    ui.horizontal(|ui| {
                                        ui.spinner();
                                        nota(
                                            ui,
                                            &format!(
                                                "en curso, {}",
                                                estilo::duracion(t.inicio.elapsed().as_secs_f64())
                                            ),
                                        );
                                    });
                                }
                                Some(Err(e)) => {
                                    ui.label(RichText::new(e).color(estilo::TEXTO));
                                }
                                Some(Ok(())) => {}
                            }
                            for (err, s) in t.salida.lock().unwrap().iter() {
                                ui.horizontal_wrapped(|ui| {
                                    if *err {
                                        ui.label(RichText::new("✖").color(estilo::CRITICO).size(12.0));
                                    }
                                    ui.label(RichText::new(s).monospace().size(12.0));
                                });
                            }
                        });
                }
            });
        });
        self.ver_tareas = abierto;
    }
}

/// El formulario de ajustes de un bot, con lo que tiene ahora.
pub fn ajustes_de(b: &BotCfg) -> FormAjustes {
    FormAjustes {
        nombre: b.nombre.clone(),
        con_plasticidad: b.plasticidad.is_some(),
        plasticidad: b.plasticidad.unwrap_or(1.0),
        hilos: b.hilos,
        deglucion: b.deglucion.clone(),
        dispositivo: b.dispositivo.clone(),
    }
}

/// Dónde corre la red del cerebro: el procesador o la tarjeta gráfica.
fn elegir_dispositivo(ui: &mut Ui, d: &mut String) {
    ui.horizontal(|ui| {
        ui.label("Corre en");
        ui.radio_value(d, "cpu".to_string(), "CPU").on_hover_text("El procesador, con esos hilos.");
        ui.radio_value(d, "gpu".to_string(), "GPU").on_hover_text(
            "Una tarjeta NVIDIA con CUDA (hace falta numba-cuda). La química, los sentidos y el cuerpo siguen en la CPU.",
        );
    });
    nota(
        ui,
        "La GPU va mucho más deprisa con cerebros grandes (la red completa, unas cinco veces). El cerebro guardado vale \
         en las dos, así que se puede cambiar entre sesiones; si no encuentra la tarjeta, corre en la CPU y lo dice su \
         registro.",
    );
}
