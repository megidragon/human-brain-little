//! Colores del panel (tema oscuro) y formato de los números.
//!
//! Paleta categórica de ocho tonos en orden fijo, comprobada para el daltonismo sobre la superficie
//! oscura; una rampa secuencial azul para las magnitudes (mapa de las regiones); una divergente
//! azul-rojo con el centro gris para lo que baja o sube respecto de su nivel de reposo, y cuatro
//! colores de estado reservados, que siempre van con un icono y una palabra.
use eframe::egui::{self, Color32};

pub const fn hex(c: u32) -> Color32 {
    Color32::from_rgb((c >> 16) as u8, (c >> 8) as u8, c as u8)
}

/// Categórica, en este orden (azul, naranja, aguamarina, amarillo, magenta, verde, violeta, rojo).
pub const SERIES: [Color32; 8] = [
    hex(0x338ced),
    hex(0xe76624),
    hex(0x00a888),
    hex(0xd28e05),
    hex(0xe24d8b),
    hex(0x0aac23),
    hex(0x9887ef),
    hex(0xeb6263),
];
pub const SUPERFICIE: Color32 = hex(0x191919);
pub const TARJETA: Color32 = hex(0x222222);
pub const TEXTO: Color32 = hex(0xefefef);
pub const TEXTO_2: Color32 = hex(0x9c9c9c);
pub const REJILLA: Color32 = hex(0x2d2d2d);
pub const EJE: Color32 = hex(0x555555);
pub const BUENO: Color32 = hex(0x0aac23);
pub const AVISO: Color32 = hex(0xfbb315);
#[allow(dead_code)] // del juego de colores de estado, aunque aún no haga falta
pub const SERIO: Color32 = hex(0xf18a59);
pub const CRITICO: Color32 = hex(0xdc3c3d);
pub const NEUTRO: Color32 = hex(0x383838);
pub const FRIO: Color32 = hex(0x338ced);
pub const CALIDO: Color32 = hex(0xeb6263);
/// Rampa secuencial azul para fondo oscuro: lo que casi no hay se funde con el fondo.
pub const SECUENCIAL: [Color32; 9] = [
    hex(0x0e3d7e),
    hex(0x0f4a96),
    hex(0x1757ac),
    hex(0x1b64be),
    hex(0x2370cd),
    hex(0x338ced),
    hex(0x6aabf1),
    hex(0x9dc8f7),
    hex(0xcce3fd),
];

/// El color de un bot: el de su camiseta, en el orden de la paleta.
pub fn de_bot(color: i64) -> Color32 {
    SERIES[color.rem_euclid(SERIES.len() as i64) as usize]
}

fn mezcla(a: Color32, b: Color32, t: f32) -> Color32 {
    let t = t.clamp(0.0, 1.0);
    let m = |x: u8, y: u8| (x as f32 + (y as f32 - x as f32) * t).round() as u8;
    Color32::from_rgb(m(a.r(), b.r()), m(a.g(), b.g()), m(a.b(), b.b()))
}

/// t entre 0 y 1 sobre la rampa secuencial.
pub fn secuencial(t: f32) -> Color32 {
    let t = if t.is_finite() { t.clamp(0.0, 1.0) } else { 0.0 };
    let x = t * (SECUENCIAL.len() - 1) as f32;
    let i = (x.floor() as usize).min(SECUENCIAL.len() - 2);
    mezcla(SECUENCIAL[i], SECUENCIAL[i + 1], x - i as f32)
}

/// v entre -1 (frío) y 1 (cálido); 0 es el gris del centro.
pub fn divergente(v: f32) -> Color32 {
    if !v.is_finite() {
        return NEUTRO;
    }
    if v < 0.0 { mezcla(NEUTRO, FRIO, -v) } else { mezcla(NEUTRO, CALIDO, v) }
}

/// Las fuentes de egui no traen los símbolos de estado (● ○ ◔ ⚠ ✔ ✖ ←): en Windows se toman de
/// Segoe UI Symbol, detrás de las de siempre.
fn fuentes(ctx: &egui::Context) {
    let mut f = egui::FontDefinitions::default();
    let windir = std::env::var("WINDIR").unwrap_or_else(|_| "C:\\Windows".into());
    let ruta = std::path::Path::new(&windir).join("Fonts").join("seguisym.ttf");
    if let Ok(bytes) = std::fs::read(ruta) {
        f.font_data.insert("simbolos".into(), std::sync::Arc::new(egui::FontData::from_owned(bytes)));
        for familia in [egui::FontFamily::Proportional, egui::FontFamily::Monospace] {
            f.families.entry(familia).or_default().push("simbolos".into());
        }
    }
    ctx.set_fonts(f);
}

pub fn aplicar(ctx: &egui::Context) {
    fuentes(ctx);
    ctx.set_visuals(egui::Visuals::dark());
    ctx.global_style_mut(|s| {
        s.spacing.item_spacing = egui::vec2(8.0, 5.0);
        s.spacing.button_padding = egui::vec2(8.0, 3.0);
    });
}

/// Número en castellano: coma decimal y punto de millares (174.372.037; 0,46).
pub fn num(v: f64, dec: usize) -> String {
    if !v.is_finite() {
        return "—".into();
    }
    let s = format!("{:.*}", dec, v.abs());
    let (entera, decimales) = match s.split_once('.') {
        Some((e, d)) => (e.to_string(), Some(d.to_string())),
        None => (s.clone(), None),
    };
    let mut con_puntos = String::new();
    let n = entera.len();
    for (i, ch) in entera.chars().enumerate() {
        if i > 0 && (n - i) % 3 == 0 && n > 4 {
            con_puntos.push('.');
        }
        con_puntos.push(ch);
    }
    let signo = if v < 0.0 && s.chars().any(|c| c != '0' && c != '.') { "-" } else { "" };
    match decimales {
        Some(d) => format!("{signo}{con_puntos},{d}"),
        None => format!("{signo}{con_puntos}"),
    }
}

/// Con tres cifras significativas más o menos: 0,0123; 1,23; 12,3; 123; 1.234.
pub fn num3(v: f64) -> String {
    let a = v.abs();
    let dec = if a >= 100.0 || a == 0.0 {
        0
    } else if a >= 10.0 {
        1
    } else if a >= 1.0 {
        2
    } else if a >= 0.1 {
        3
    } else {
        4
    };
    num(v, dec)
}

/// Sin ceros de sobra: 0,02; 0,005; 1.
pub fn compacto(v: f64) -> String {
    let s = num(v, 4);
    if s.contains(',') { s.trim_end_matches('0').trim_end_matches(',').to_string() } else { s }
}

/// Duración legible: 45 s, 12 min, 3 h 05 min.
pub fn duracion(s: f64) -> String {
    if !s.is_finite() {
        return "—".into();
    }
    let s = s.max(0.0);
    if s < 90.0 {
        format!("{} s", s.round() as i64)
    } else if s < 5400.0 {
        format!("{} min", (s / 60.0).round() as i64)
    } else {
        let m = (s / 60.0).round() as i64;
        format!("{} h {:02} min", m / 60, m % 60)
    }
}
