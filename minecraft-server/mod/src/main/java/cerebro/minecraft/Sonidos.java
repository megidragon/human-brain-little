package cerebro.minecraft;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.Level;
import org.joml.Vector3d;

import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Random;
import java.util.UUID;

/**
 * Lo que suena: cada sonido que el servidor manda a los clientes (pasos, golpes, animales,
 * bloques que se rompen, la voz de los bots...) se captura donde se emite y cada bot lo oye
 * como una fuente puntual con su espectro, su dirección y su distancia.
 *
 * <p>Minecraft no transmite audio, solo el nombre del sonido, su volumen y su tono.  El espectro
 * (nivel en las 12 bandas de la cóclea, de 125 Hz a 8 kHz) se deriva del nombre: una forma según
 * el tipo de sonido (ruido de pasos y golpes, voz de animal, tono de un instrumento, estruendo,
 * agua) con su centro elegido de forma determinista a partir del nombre, desplazada por el tono.
 * Así cada sonido suena siempre igual y distinto de los demás.  El nivel a 1 m y la duración son
 * valores elegidos; la atenuación con la distancia y la sombra de la cabeza las pone el cuerpo
 * (sentidos.Oido.desde_fuentes).
 */
final class Sonidos {
	static final String VOZ = "block.note_block.flute";
	static final int BANDAS = 12;

	record Evento(ResourceKey<Level> dimension, double x, double y, double z, String id, double[] bandas, double ms,
		long tic, UUID emisor) {
	}

	private static final List<Evento> EVENTOS = new ArrayList<>();
	private static long tic;

	private Sonidos() {
	}

	static void tic(long t) {
		tic = t;
		EVENTOS.removeIf(e -> (tic - e.tic) * 50.0 > e.ms);
	}

	static void capturar(ServerLevel nivel, double x, double y, double z, String id, float volumen, float tono, Entity emisor) {
		if (EVENTOS.size() > 4000) {
			return;
		}
		double[] forma = new double[1];
		double[] bandas = espectro(id, tono, volumen, forma);
		EVENTOS.add(new Evento(nivel.dimension(), x, y, z, id, bandas, forma[0], tic, emisor != null ? emisor.getUUID() : null));
	}

	/** Espectro a 1 m (dB SPL por banda) y duración (ms, en salida[0]) de un sonido de Minecraft. */
	static double[] espectro(String id, float tono, float volumen, double[] salida) {
		double db = 60.0 + 20.0 * Math.log10(Math.max(0.05, volumen));
		double ms = 400.0;
		Random r = new Random(id.hashCode());
		double[] L = new double[BANDAS];
		// octavas entre bandas: 6 octavas en 11 saltos
		double desplaza = Math.log(Math.max(0.1, tono)) / Math.log(2.0) / (6.0 / 11.0);
		String s = id;
		if (s.contains("note_block") || s.contains("bell") || s.contains("chime") || s.contains("amethyst")
			|| s.contains("experience") || s.contains("levelup") || s.contains("pling")) {
			// tono puro: la frecuencia la da el tono (una nota de flauta a 1.0 suena a unos 740 Hz)
			double f = (s.contains("flute") ? 740.0 : s.contains("bass") ? 92.0 : 370.0) * tono;
			int c = (int) Math.round(Math.log(f / 125.0) / Math.log(2.0) / (6.0 / 11.0));
			for (int b = 0; b < BANDAS; b++) {
				L[b] = db - (b == c ? 0.0 : Math.abs(b - c) == 1 ? 15.0 : 40.0);
				if (b == c + 2) {
					L[b] = db - 12.0;                       // primer armónico
				}
			}
			ms = s.equals(VOZ) ? 250.0 : 700.0;
			salida[0] = ms;
			return L;
		}
		if (s.contains("explode") || s.contains("thunder") || s.contains("blast") || s.contains("roar")) {
			db += s.contains("thunder") ? 40.0 : 30.0;
			for (int b = 0; b < BANDAS; b++) {
				L[b] = db - 1.5 * b;
			}
			ms = s.contains("thunder") ? 3000.0 : 1500.0;
		} else if (s.contains("rain") || s.contains("water") || s.contains("splash") || s.contains("swim") || s.contains("bubble")) {
			for (int b = 0; b < BANDAS; b++) {
				L[b] = db - 2.0 * Math.abs(b - 8);
			}
			ms = s.contains("rain") ? 1200.0 : 500.0;
		} else if (s.contains("ambient") || s.contains("hurt") || s.contains("death") || s.contains("say") || s.contains("yes")
			|| s.contains("no") || s.contains("growl") || s.contains("hiss") || s.contains("trade") || s.contains("celebrate")) {
			// voz de un animal o de una persona: un formante y su armónico
			int c = 2 + r.nextInt(5);
			for (int b = 0; b < BANDAS; b++) {
				L[b] = db - 7.0 * Math.abs(b - c);
				if (Math.abs(b - (c + 2)) == 0) {
					L[b] = Math.max(L[b], db - 6.0);
				}
			}
			db += s.contains("hurt") ? 3.0 : 0.0;
			ms = s.contains("death") ? 900.0 : s.contains("hurt") ? 350.0 : 700.0;
		} else {
			// ruido: pasos, golpes, bloques que se rompen o se ponen, comer...
			int c = 3 + r.nextInt(4);
			double ajuste = s.contains("step") ? -12.0 : s.contains("place") ? -6.0 : s.contains("break") ? -3.0
				: s.contains("eat") || s.contains("burp") ? -6.0 : 0.0;
			for (int b = 0; b < BANDAS; b++) {
				L[b] = db + ajuste - 2.5 * Math.abs(b - c);
			}
			ms = s.contains("step") ? 150.0 : s.contains("place") ? 200.0 : s.contains("break") ? 260.0 : 350.0;
		}
		// el tono desplaza el espectro (entero de bandas, el resto se interpola)
		double[] M = new double[BANDAS];
		for (int b = 0; b < BANDAS; b++) {
			double fuente = b - desplaza;
			int a = (int) Math.floor(fuente);
			double w = fuente - a;
			double la = a >= 0 && a < BANDAS ? L[a] : L[Math.max(0, Math.min(BANDAS - 1, a))] - 10.0;
			double lb = a + 1 >= 0 && a + 1 < BANDAS ? L[a + 1] : L[Math.max(0, Math.min(BANDAS - 1, a + 1))] - 10.0;
			M[b] = la * (1 - w) + lb * w;
		}
		salida[0] = ms;
		return M;
	}

	/**
	 * Las fuentes que oye un bot en este tic: {'bandas_db' (a 1 m), 'azimut' (grados, + derecha),
	 * 'distancia' (m)}.  Su propia voz no: el cuerpo ya la oye por dentro.
	 */
	static JsonArray fuentes(ServerLevel nivel, Vector3d cabeza, Vector3d adelante, Vector3d izquierda, UUID propio) {
		List<double[]> lista = new ArrayList<>();
		List<Evento> cercanos = new ArrayList<>();
		for (Evento e : EVENTOS) {
			if (e.dimension != nivel.dimension()) {
				continue;
			}
			double dx = e.x - cabeza.x, dy = e.y - cabeza.y, dz = e.z - cabeza.z;
			double d2 = dx * dx + dy * dy + dz * dz;
			if (d2 > 64.0 * 64.0 || (propio.equals(e.emisor) && VOZ.equals(e.id))) {
				continue;
			}
			cercanos.add(e);
		}
		for (Evento e : cercanos) {
			double dx = e.x - cabeza.x, dy = e.y - cabeza.y, dz = e.z - cabeza.z;
			double dist = Math.max(0.1, Math.sqrt(dx * dx + dy * dy + dz * dz));
			double dcha = -(dx * izquierda.x + dy * izquierda.y + dz * izquierda.z);
			double del = dx * adelante.x + dy * adelante.y + dz * adelante.z;
			double az = Math.toDegrees(Math.atan2(dcha, del));
			double edad = (tic - e.tic) * 50.0;
			double cae = 30.0 * Math.min(1.0, edad / Math.max(1.0, e.ms));
			double[] f = new double[BANDAS + 3];
			double maximo = -999;
			for (int b = 0; b < BANDAS; b++) {
				f[b] = e.bandas[b] - cae;
				maximo = Math.max(maximo, f[b]);
			}
			f[BANDAS] = az;
			f[BANDAS + 1] = dist;
			f[BANDAS + 2] = maximo - 20.0 * Math.log10(dist);
			lista.add(f);
		}
		lista.sort(Comparator.comparingDouble(f -> -f[BANDAS + 2]));
		JsonArray out = new JsonArray();
		for (int i = 0; i < Math.min(16, lista.size()); i++) {
			double[] f = lista.get(i);
			JsonObject o = new JsonObject();
			JsonArray bandas = new JsonArray();
			for (int b = 0; b < BANDAS; b++) {
				bandas.add(Math.round(f[b] * 10.0) / 10.0);
			}
			o.add("bandas_db", bandas);
			o.addProperty("azimut", Math.round(f[BANDAS] * 10.0) / 10.0);
			o.addProperty("distancia", Math.round(f[BANDAS + 1] * 100.0) / 100.0);
			out.add(o);
		}
		return out;
	}
}
