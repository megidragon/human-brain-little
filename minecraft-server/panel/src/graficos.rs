//! Gráficos dibujados a mano con el pintor de egui: líneas en el tiempo con cursor, barras, barras
//! alrededor de un nivel de reposo, mapa de calor de las regiones, la imagen de la retina y chispas.
//! Líneas finas de 2 px, rejilla discreta, un solo eje vertical por gráfico, leyenda con dos o más
//! series (y su nombre al final de cada línea si son pocas) y los valores siempre en color de texto.
use eframe::egui::{
    self, Align2, Color32, CornerRadius, FontId, Pos2, Rect, RichText, Sense, Shape, Stroke, StrokeKind, Ui, pos2, vec2,
};

use crate::estilo::{self, num3};
use crate::telemetria::Vista;

pub struct Serie<'a> {
    pub nombre: &'a str,
    pub color: Color32,
    pub puntos: &'a [(f64, f64)],
}

fn paso_bonito(rango: f64, n: f64) -> f64 {
    if !(rango.is_finite() && rango > 0.0) {
        return 1.0;
    }
    let bruto = rango / n;
    let mag = 10f64.powf(bruto.log10().floor());
    let r = bruto / mag;
    let m = if r < 1.5 {
        1.0
    } else if r < 3.0 {
        2.0
    } else if r < 7.0 {
        5.0
    } else {
        10.0
    };
    m * mag
}

fn texto(p: &egui::Painter, pos: Pos2, anc: Align2, s: impl ToString, tam: f32, color: Color32) -> Rect {
    p.text(pos, anc, s, FontId::proportional(tam), color)
}

/// Líneas en el tiempo.  `x` es el intervalo que se ve; `etiqueta_x` escribe una x («hace 5 min»).
pub fn lineas(
    ui: &mut Ui,
    series: &[Serie],
    alto: f32,
    unidad: &str,
    x: (f64, f64),
    y_fijo: Option<(f64, f64)>,
    etiqueta_x: &dyn Fn(f64) -> String,
) -> egui::Response {
    if series.len() >= 2 {
        ui.horizontal_wrapped(|ui| {
            for s in series {
                let (r, _) = ui.allocate_exact_size(vec2(14.0, 12.0), Sense::hover());
                ui.painter().line_segment([r.left_center(), r.right_center()], Stroke::new(2.0, s.color));
                ui.label(RichText::new(s.nombre).color(estilo::TEXTO_2).size(12.0));
                ui.add_space(6.0);
            }
        });
    }
    let ancho = ui.available_width().max(160.0);
    let (rect, mut resp) = ui.allocate_exact_size(vec2(ancho, alto), Sense::hover());
    let p = ui.painter_at(rect);
    let directas = (2..=4).contains(&series.len());
    let area = Rect::from_min_max(
        pos2(rect.left() + 46.0, rect.top() + 6.0),
        pos2(rect.right() - if directas { 92.0 } else { 10.0 }, rect.bottom() - 18.0),
    );
    let (x0, x1) = x;
    let mut y0 = f64::INFINITY;
    let mut y1 = f64::NEG_INFINITY;
    for s in series {
        for &(px, py) in s.puntos {
            if px >= x0 && px <= x1 && py.is_finite() {
                y0 = y0.min(py);
                y1 = y1.max(py);
            }
        }
    }
    if let Some((a, b)) = y_fijo {
        y0 = y0.min(a);
        y1 = y1.max(b);
    }
    if !y0.is_finite() {
        texto(&p, area.center(), Align2::CENTER_CENTER, "sin datos todavía", 12.0, estilo::TEXTO_2);
        return resp;
    }
    if y1 - y0 < 1e-9 {
        let m = if y0.abs() > 1e-6 { y0.abs() * 0.05 } else { 1.0 };
        y0 -= m;
        y1 += m;
    } else {
        let m = (y1 - y0) * 0.08;
        y0 -= m;
        y1 += m;
    }
    let ax = |v: f64| area.left() + ((v - x0) / (x1 - x0).max(1e-9)) as f32 * area.width();
    let ay = |v: f64| area.bottom() - ((v - y0) / (y1 - y0)) as f32 * area.height();
    // rejilla y ejes
    let paso = paso_bonito(y1 - y0, 4.0);
    // los decimales que pide el paso, para que dos marcas no digan lo mismo
    let dec = (-paso.log10().floor()).clamp(0.0, 6.0) as usize;
    let mut t = (y0 / paso).ceil() * paso;
    while t <= y1 {
        let y = ay(t);
        p.line_segment([pos2(area.left(), y), pos2(area.right(), y)], Stroke::new(1.0, estilo::REJILLA));
        texto(&p, pos2(area.left() - 6.0, y), Align2::RIGHT_CENTER, estilo::num(t, dec), 11.0, estilo::TEXTO_2);
        t += paso;
    }
    let pasox = paso_bonito(x1 - x0, 5.0);
    let mut t = (x0 / pasox).ceil() * pasox;
    while t <= x1 + 1e-9 {
        let xx = ax(t);
        p.line_segment([pos2(xx, area.bottom()), pos2(xx, area.bottom() + 3.0)], Stroke::new(1.0, estilo::EJE));
        // la de cada extremo, hacia dentro, para que no se corte
        let anc = if xx > area.right() - 30.0 {
            Align2::RIGHT_TOP
        } else if xx < area.left() + 30.0 {
            Align2::LEFT_TOP
        } else {
            Align2::CENTER_TOP
        };
        texto(&p, pos2(xx, area.bottom() + 4.0), anc, etiqueta_x(t), 11.0, estilo::TEXTO_2);
        t += pasox;
    }
    p.line_segment([area.left_bottom(), area.right_bottom()], Stroke::new(1.0, estilo::EJE));
    // las series
    let mut finales: Vec<(f32, &str)> = Vec::new();
    for s in series {
        let mut tramo: Vec<Pos2> = Vec::new();
        let mut ultimo = None;
        for &(px, py) in s.puntos {
            if px < x0 || px > x1 {
                continue;
            }
            if py.is_finite() {
                let q = pos2(ax(px), ay(py));
                tramo.push(q);
                ultimo = Some(q);
            } else if !tramo.is_empty() {
                dibujar_tramo(&p, std::mem::take(&mut tramo), s.color);
            }
        }
        dibujar_tramo(&p, tramo, s.color);
        if let (true, Some(q)) = (directas, ultimo) {
            finales.push((q.y, s.nombre));
        }
    }
    // nombre al final de cada línea, sin que se monten
    finales.sort_by(|a, b| a.0.total_cmp(&b.0));
    let mut ocupado = f32::NEG_INFINITY;
    for (y, n) in finales {
        let y = y.max(ocupado + 13.0);
        ocupado = y;
        texto(&p, pos2(area.right() + 6.0, y), Align2::LEFT_CENTER, n, 11.0, estilo::TEXTO_2);
    }
    // cursor
    if let Some(pos) = resp.hover_pos().filter(|q| q.x >= area.left() && q.x <= area.right()) {
        let xd = x0 + ((pos.x - area.left()) / area.width()) as f64 * (x1 - x0);
        p.line_segment([pos2(pos.x, area.top()), pos2(pos.x, area.bottom())], Stroke::new(1.0, estilo::EJE));
        let mut filas = Vec::new();
        for s in series {
            let cerca = s
                .puntos
                .iter()
                .filter(|(px, py)| *px >= x0 && *px <= x1 && py.is_finite())
                .min_by(|a, b| (a.0 - xd).abs().total_cmp(&(b.0 - xd).abs()));
            if let Some(&(px, py)) = cerca {
                let q = pos2(ax(px), ay(py));
                p.circle_filled(q, 5.0, estilo::SUPERFICIE);
                p.circle_filled(q, 3.5, s.color);
                filas.push((s.nombre.to_string(), s.color, py));
            }
        }
        let cab = etiqueta_x(xd);
        let unidad = unidad.to_string();
        resp = resp.on_hover_ui_at_pointer(move |ui| {
            ui.label(RichText::new(cab).color(estilo::TEXTO_2).size(12.0));
            for (n, c, v) in &filas {
                ui.horizontal(|ui| {
                    let (r, _) = ui.allocate_exact_size(vec2(10.0, 10.0), Sense::hover());
                    ui.painter().rect_filled(r, 2.0, *c);
                    ui.label(n.as_str());
                    ui.label(RichText::new(format!("{} {}", num3(*v), unidad)).strong());
                });
            }
        });
    }
    resp
}

fn dibujar_tramo(p: &egui::Painter, tramo: Vec<Pos2>, color: Color32) {
    match tramo.len() {
        0 => {}
        1 => {
            p.circle_filled(tramo[0], 2.0, color);
        }
        _ => {
            p.add(Shape::line(tramo, Stroke::new(2.0, color)));
        }
    }
}

/// Una línea mínima, sin ejes, para las tarjetas.
pub fn chispa(ui: &mut Ui, puntos: &[(f64, f64)], color: Color32, ancho: f32, alto: f32) -> egui::Response {
    let (rect, resp) = ui.allocate_exact_size(vec2(ancho, alto), Sense::hover());
    let validos: Vec<(f64, f64)> = puntos.iter().copied().filter(|(_, y)| y.is_finite()).collect();
    if validos.len() < 2 {
        return resp;
    }
    let (xa, xb) = (validos[0].0, validos[validos.len() - 1].0);
    let (mut ya, mut yb) = (f64::INFINITY, f64::NEG_INFINITY);
    for &(_, y) in &validos {
        ya = ya.min(y);
        yb = yb.max(y);
    }
    if yb - ya < 1e-9 {
        ya -= 1.0;
        yb += 1.0;
    }
    let pts: Vec<Pos2> = validos
        .iter()
        .map(|&(x, y)| {
            pos2(
                rect.left() + ((x - xa) / (xb - xa).max(1e-9)) as f32 * rect.width(),
                rect.bottom() - 2.0 - ((y - ya) / (yb - ya)) as f32 * (rect.height() - 4.0),
            )
        })
        .collect();
    ui.painter().add(Shape::line(pts, Stroke::new(1.5, color)));
    resp
}

/// Barras horizontales: (etiqueta, valor, nota para el cursor).  Devuelve la fila pulsada.
pub fn barras(
    ui: &mut Ui,
    filas: &[(String, f64, String)],
    max: f64,
    color: Color32,
    unidad: &str,
    ancho_etiqueta: f32,
    elegida: Option<usize>,
) -> Option<usize> {
    let mut pulsada = None;
    let max = if max.is_finite() && max > 0.0 { max } else { 1.0 };
    for (i, (etq, v, nota)) in filas.iter().enumerate() {
        let ancho = ui.available_width();
        let (rect, resp) = ui.allocate_exact_size(vec2(ancho, 19.0), Sense::click());
        let p = ui.painter_at(rect);
        if resp.hovered() || elegida == Some(i) {
            p.rect_filled(rect, 3.0, Color32::from_white_alpha(10));
        }
        texto(&p, pos2(rect.left() + 2.0, rect.center().y), Align2::LEFT_CENTER, etq, 12.5, estilo::TEXTO_2);
        let x0 = rect.left() + ancho_etiqueta;
        let largo = (rect.right() - x0 - 64.0).max(10.0);
        let w = if v.is_finite() { ((v / max).clamp(0.0, 1.0) as f32 * largo).max(1.0) } else { 0.0 };
        let barra = Rect::from_min_size(pos2(x0, rect.center().y - 5.0), vec2(w, 10.0));
        p.rect_filled(barra, CornerRadius { nw: 0, sw: 0, ne: 3, se: 3 }, color);
        texto(
            &p,
            pos2(x0 + w + 6.0, rect.center().y),
            Align2::LEFT_CENTER,
            format!("{} {}", num3(*v), unidad),
            12.0,
            estilo::TEXTO,
        );
        let resp = if nota.is_empty() { resp } else { resp.on_hover_text(nota.as_str()) };
        if resp.clicked() {
            pulsada = Some(i);
        }
    }
    pulsada
}

/// Barras alrededor de un nivel de reposo (1 = su nivel basal): azul por debajo, rojo por encima.
pub fn barras_centro(ui: &mut Ui, filas: &[(String, f64, String)], centro: f64, semi: f64, ancho_etiqueta: f32) {
    for (etq, v, nota) in filas {
        let ancho = ui.available_width();
        let (rect, resp) = ui.allocate_exact_size(vec2(ancho, 19.0), Sense::hover());
        let p = ui.painter_at(rect);
        if resp.hovered() {
            p.rect_filled(rect, 3.0, Color32::from_white_alpha(10));
        }
        texto(&p, pos2(rect.left() + 2.0, rect.center().y), Align2::LEFT_CENTER, etq, 12.5, estilo::TEXTO_2);
        let x0 = rect.left() + ancho_etiqueta;
        let largo = (rect.right() - x0 - 110.0).max(20.0);
        let xc = x0 + largo / 2.0;
        p.line_segment([pos2(xc, rect.top() + 2.0), pos2(xc, rect.bottom() - 2.0)], Stroke::new(1.0, estilo::EJE));
        if v.is_finite() {
            let d = ((v - centro) / semi).clamp(-1.0, 1.0) as f32;
            let xe = xc + d * largo / 2.0;
            let (a, b) = if xe < xc { (xe, xc) } else { (xc, xe) };
            let r = Rect::from_min_max(pos2(a, rect.center().y - 5.0), pos2(b.max(a + 1.0), rect.center().y + 5.0));
            let radio = if xe < xc {
                CornerRadius { nw: 3, sw: 3, ne: 0, se: 0 }
            } else {
                CornerRadius { nw: 0, sw: 0, ne: 3, se: 3 }
            };
            p.rect_filled(r, radio, estilo::divergente(d.signum() * (0.55 + 0.45 * d.abs())));
            let rel = (v / centro - 1.0) * 100.0;
            texto(
                &p,
                pos2(x0 + largo + 8.0, rect.center().y),
                Align2::LEFT_CENTER,
                format!("{}  ({}{} %)", num3(*v), if rel >= 0.0 { "+" } else { "" }, estilo::num(rel, 0)),
                12.0,
                estilo::TEXTO,
            );
        }
        if !nota.is_empty() {
            resp.on_hover_text(nota.as_str());
        }
    }
}

pub struct Celda {
    pub clave: String,
    pub etiqueta: String,
    pub hz: f64,
    pub n: f64,
}

/// Mapa de calor: una fila por división, una celda por región; color = tasa (escala logarítmica).
/// Devuelve la región pulsada.
pub fn mapa_calor(ui: &mut Ui, filas: &[(String, Vec<Celda>)], max_hz: f64, elegida: Option<&str>) -> Option<String> {
    let mut pulsada = None;
    let lmax = (1.0 + max_hz.max(0.1)).ln();
    let (lado, hueco, etq) = (22.0f32, 2.0f32, 170.0f32);
    for (division, celdas) in filas {
        let ancho = ui.available_width();
        let por_fila = (((ancho - etq) / (lado + hueco)).floor() as usize).max(4);
        let lineas = celdas.len().div_ceil(por_fila).max(1);
        let alto = lineas as f32 * (lado + hueco) + 2.0;
        let (rect, _) = ui.allocate_exact_size(vec2(ancho, alto), Sense::hover());
        texto(
            ui.painter(),
            pos2(rect.left() + 2.0, rect.top() + lado / 2.0),
            Align2::LEFT_CENTER,
            division,
            12.5,
            estilo::TEXTO_2,
        );
        for (k, c) in celdas.iter().enumerate() {
            let (fila, col) = (k / por_fila, k % por_fila);
            let r = Rect::from_min_size(
                pos2(rect.left() + etq + col as f32 * (lado + hueco), rect.top() + fila as f32 * (lado + hueco)),
                vec2(lado, lado),
            );
            let t = if c.hz.is_finite() { ((1.0 + c.hz.max(0.0)).ln() / lmax) as f32 } else { 0.0 };
            ui.painter().rect_filled(r, 3.0, if c.hz.is_finite() { estilo::secuencial(t) } else { estilo::NEUTRO });
            let id = ui.scope_id().with(("celda", &c.clave));
            let resp = ui.interact(r, id, Sense::click());
            if elegida == Some(c.clave.as_str()) || resp.hovered() {
                ui.painter().rect_stroke(r, 3.0, Stroke::new(1.5, estilo::TEXTO), StrokeKind::Outside);
            }
            let txt = format!("{}\n{} Hz · {} neuronas", c.etiqueta, num3(c.hz), estilo::num(c.n, 0));
            if resp.on_hover_text(txt).clicked() {
                pulsada = Some(c.clave.clone());
            }
        }
    }
    // leyenda de la rampa
    ui.add_space(4.0);
    ui.horizontal(|ui| {
        ui.add_space(etq - 8.0);
        let (r, _) = ui.allocate_exact_size(vec2(180.0, 10.0), Sense::hover());
        let n = 36;
        for i in 0..n {
            let a = r.left() + r.width() * i as f32 / n as f32;
            let b = r.left() + r.width() * (i + 1) as f32 / n as f32;
            ui.painter().rect_filled(
                Rect::from_min_max(pos2(a, r.top()), pos2(b + 0.5, r.bottom())),
                0.0,
                estilo::secuencial(i as f32 / (n - 1) as f32),
            );
        }
        ui.label(
            RichText::new(format!("0 → {} Hz (escala logarítmica)", num3(max_hz))).color(estilo::TEXTO_2).size(11.5),
        );
    });
    pulsada
}

/// La imagen de la retina con las cruces de la mirada de cada ojo: (etiqueta, azimut, elevación,
/// apertura del párpado: 0 cerrado, 1 abierto).
pub fn retina(ui: &mut Ui, tex: egui::TextureId, v: &Vista, ojos: &[(&str, f64, f64, f64)], ancho_max: f32) {
    let ancho = ui.available_width().min(ancho_max).max(160.0);
    let alto = ancho * v.alto as f32 / v.ancho as f32;
    let (rect, resp) = ui.allocate_exact_size(vec2(ancho, alto), Sense::hover());
    let p = ui.painter_at(rect);
    p.image(tex, rect, Rect::from_min_max(pos2(0.0, 0.0), pos2(1.0, 1.0)), Color32::WHITE);
    let a_pantalla = |az: f64, el: f64| -> Option<Pos2> {
        if !v.angular {
            return None;
        }
        let u = 0.5 + az / v.campo[0];
        let w = 0.5 - el / v.campo[1];
        Some(pos2(rect.left() + u as f32 * rect.width(), rect.top() + w as f32 * rect.height()))
    };
    // líneas cada 30 grados, muy suaves
    if v.angular {
        for g in (-180..=180).step_by(30) {
            if let Some(q) = a_pantalla(g as f64, 0.0).filter(|q| q.x > rect.left() && q.x < rect.right()) {
                p.line_segment(
                    [pos2(q.x, rect.top()), pos2(q.x, rect.bottom())],
                    Stroke::new(1.0, Color32::from_white_alpha(if g == 0 { 40 } else { 16 })),
                );
            }
            if let Some(q) = a_pantalla(0.0, g as f64).filter(|q| q.y > rect.top() && q.y < rect.bottom()) {
                p.line_segment(
                    [pos2(rect.left(), q.y), pos2(rect.right(), q.y)],
                    Stroke::new(1.0, Color32::from_white_alpha(if g == 0 { 40 } else { 16 })),
                );
            }
        }
    }
    let mut cerrados = 0;
    let puntos: Vec<Option<Pos2>> = ojos.iter().map(|&(_, az, el, _)| a_pantalla(az, el)).collect();
    let centro_x = {
        let xs: Vec<f32> = puntos.iter().flatten().map(|q| q.x).collect();
        if xs.is_empty() { rect.center().x } else { xs.iter().sum::<f32>() / xs.len() as f32 }
    };
    for (i, &(etq, _, _, apertura)) in ojos.iter().enumerate() {
        if apertura < 0.15 {
            cerrados += 1;
        }
        let Some(q) = puntos[i] else { continue };
        let c = estilo::SERIES[i % 2];
        let s = Stroke::new(2.0, c);
        p.circle_stroke(q, 9.0, Stroke::new(3.5, Color32::from_black_alpha(150)));
        p.circle_stroke(q, 9.0, s);
        for (dx, dy) in [(1.0, 0.0), (-1.0, 0.0), (0.0, 1.0), (0.0, -1.0)] {
            p.line_segment([q + vec2(dx * 11.0, dy * 11.0), q + vec2(dx * 17.0, dy * 17.0)], s);
        }
        // cada etiqueta, por fuera de su cruz (del lado contrario a la otra) y a la altura de su centro: así
        // no se montan aunque los ojos se crucen; con las cruces en el mismo sitio, la del primero a la izquierda
        let fuera_izq = q.x < centro_x - 0.5 || ((q.x - centro_x).abs() <= 0.5 && i == 0);
        if fuera_izq {
            texto(&p, q + vec2(-21.0, 0.0), Align2::RIGHT_CENTER, etq, 13.0, estilo::TEXTO);
        } else {
            texto(&p, q + vec2(21.0, 0.0), Align2::LEFT_CENTER, etq, 13.0, estilo::TEXTO);
        }
    }
    if !ojos.is_empty() && cerrados == ojos.len() {
        p.rect_filled(rect, 0.0, Color32::from_black_alpha(140));
        texto(&p, rect.center(), Align2::CENTER_CENTER, "con los ojos cerrados", 16.0, estilo::TEXTO);
    }
    if let Some(pos) = resp.hover_pos() {
        let u = ((pos.x - rect.left()) / rect.width()).clamp(0.0, 0.9999);
        let w = ((pos.y - rect.top()) / rect.height()).clamp(0.0, 0.9999);
        let (i, j) = ((w * v.alto as f32) as usize, (u * v.ancho as f32) as usize);
        let lum = v.pixeles[i * v.ancho + j] as f64 / 255.0;
        let txt = if v.angular {
            format!(
                "azimut {}°, elevación {}°\nluminancia {}",
                estilo::num((u as f64 - 0.5) * v.campo[0], 0),
                estilo::num((0.5 - w as f64) * v.campo[1], 0),
                estilo::num(lum, 2)
            )
        } else {
            format!("luminancia {}", estilo::num(lum, 2))
        };
        resp.on_hover_text_at_pointer(txt);
    }
}
