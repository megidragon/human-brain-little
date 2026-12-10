//! El registro del cuidador (registros/FECHA_NOMBRE.csv): una fila cada 20 tics con el cuerpo, el
//! ánimo y la química de cada bot.  Lo escribe el mod, así que leerlo no le cuesta nada al cerebro.
use std::fs;
use std::io::{Read, Seek, SeekFrom};
use std::path::{Path, PathBuf};

/// El registro más reciente de un bot.
pub fn mas_reciente(servidor: &Path, nombre: &str) -> Option<PathBuf> {
    let cola = format!("_{nombre}.csv");
    fs::read_dir(servidor.join("registros"))
        .ok()?
        .flatten()
        .map(|e| e.path())
        .filter(|p| p.file_name().is_some_and(|n| n.to_string_lossy().ends_with(&cola)))
        .max()
}

/// Cada sesión del servidor empieza con su cabecera, y las columnas han cambiado con el mod: se juntan
/// por nombre (una columna que una sesión no tenía queda en NaN en sus filas).
pub struct Registro {
    pub ruta: PathBuf,
    pub cabecera: Vec<String>,
    /// Una columna por campo (NaN donde no es un número).
    pub columnas: Vec<Vec<f32>>,
    /// La columna de cada campo de la cabecera de la sesión en curso.
    mapa: Vec<usize>,
    pos: u64,
    resto: Vec<u8>,
}

impl Registro {
    pub fn abrir(ruta: PathBuf) -> Registro {
        let mut r =
            Registro { ruta, cabecera: Vec::new(), columnas: Vec::new(), mapa: Vec::new(), pos: 0, resto: Vec::new() };
        r.actualizar();
        r
    }

    fn nueva_cabecera(&mut self, campos: Vec<String>) {
        let filas = self.filas();
        self.mapa = campos
            .into_iter()
            .map(|c| match self.cabecera.iter().position(|x| *x == c) {
                Some(i) => i,
                None => {
                    self.cabecera.push(c);
                    self.columnas.push(vec![f32::NAN; filas]);
                    self.cabecera.len() - 1
                }
            })
            .collect();
    }

    pub fn filas(&self) -> usize {
        self.columnas.first().map_or(0, |c| c.len())
    }

    /// Lee lo que se haya añadido desde la última vez.
    pub fn actualizar(&mut self) {
        let Ok(mut f) = fs::File::open(&self.ruta) else {
            return;
        };
        let largo = f.metadata().map(|m| m.len()).unwrap_or(0);
        if largo < self.pos {
            *self = Registro {
                ruta: self.ruta.clone(),
                cabecera: Vec::new(),
                columnas: Vec::new(),
                mapa: Vec::new(),
                pos: 0,
                resto: Vec::new(),
            };
        }
        if largo == self.pos || f.seek(SeekFrom::Start(self.pos)).is_err() {
            return;
        }
        let mut nuevo = Vec::new();
        if let Ok(n) = f.take(64 * 1024 * 1024).read_to_end(&mut nuevo) {
            self.pos += n as u64;
        }
        self.resto.extend_from_slice(&nuevo);
        let mut inicio = 0;
        while let Some(i) = self.resto[inicio..].iter().position(|&b| b == b'\n') {
            let linea = String::from_utf8_lossy(&self.resto[inicio..inicio + i]).trim_end_matches('\r').to_string();
            inicio += i + 1;
            let campos = partir_csv(&linea);
            if campos.first().is_some_and(|c| c == "tic") {
                self.nueva_cabecera(campos);
                continue;
            }
            if self.mapa.is_empty() || linea.is_empty() {
                continue;
            }
            for col in self.columnas.iter_mut() {
                col.push(f32::NAN);
            }
            for (k, c) in campos.iter().enumerate() {
                if let (Some(&j), Ok(v)) = (self.mapa.get(k), c.parse::<f32>())
                    && let Some(x) = self.columnas[j].last_mut()
                {
                    *x = v;
                }
            }
        }
        self.resto.drain(..inicio);
    }

    /// (minutos respecto de la última fila, valor) de las últimas `n` filas; una fila son 20 tics
    /// (un segundo de juego a velocidad normal).  Con más de `max` puntos, se promedian de a trozos.
    pub fn serie(&self, col: usize, n: usize, max: usize) -> Vec<(f64, f64)> {
        let Some(c) = self.columnas.get(col) else {
            return Vec::new();
        };
        let total = c.len();
        let desde = total.saturating_sub(n);
        let tramo = &c[desde..];
        let paso = tramo.len().div_ceil(max.max(1)).max(1);
        let mut out = Vec::with_capacity(tramo.len() / paso + 1);
        for (j, trozo) in tramo.chunks(paso).enumerate() {
            let validos: Vec<f32> = trozo.iter().copied().filter(|v| v.is_finite()).collect();
            let i = desde + j * paso + trozo.len() / 2;
            let x = (i as f64 - (total as f64 - 1.0)) / 60.0;
            if validos.is_empty() {
                out.push((x, f64::NAN));
            } else {
                out.push((x, validos.iter().map(|&v| v as f64).sum::<f64>() / validos.len() as f64));
            }
        }
        out
    }
}

/// Una línea CSV (con comillas dobles si un campo lleva comas).
fn partir_csv(l: &str) -> Vec<String> {
    let mut out = Vec::new();
    let mut campo = String::new();
    let mut comillas = false;
    let mut it = l.chars().peekable();
    while let Some(c) = it.next() {
        match c {
            '"' if comillas && it.peek() == Some(&'"') => {
                campo.push('"');
                it.next();
            }
            '"' => comillas = !comillas,
            ',' if !comillas => out.push(std::mem::take(&mut campo)),
            _ => campo.push(c),
        }
    }
    out.push(campo);
    out
}
