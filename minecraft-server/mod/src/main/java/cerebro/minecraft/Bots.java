package cerebro.minecraft;

import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.phys.Vec3;
import org.joml.Vector3d;

import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Collection;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;

/**
 * Los bots del servidor y su paso sincronizado con los cerebros.
 *
 * <p>Cada tic, al terminar el del mundo: (1) se recoge la acción que cada cerebro calculó durante
 * el tic, (2-4) cada cuerpo la aplica (marcha, manos, boca, voz), (5) se colocan las marionetas y
 * (6) se manda a cada cerebro lo que siente.  Los cerebros calculan en paralelo con el tic
 * siguiente del mundo; si tardan más de 50 ms, el mundo espera (cámara lenta exacta): el tiempo
 * del cerebro y el del mundo avanzan siempre igual.  Latencia sensoriomotora: dos tics (100 ms).
 */
final class Bots {
	final MinecraftServer server;
	final Path servidor;
	final Path rutaConfig;
	final Config cfg;
	boolean pausa;
	private final Map<String, Bot> porNombre = new LinkedHashMap<>();
	private final Set<UUID> piezas = ConcurrentHashMap.newKeySet();

	Bots(MinecraftServer server) {
		this.server = server;
		this.servidor = server.getServerDirectory().toAbsolutePath().normalize();
		this.rutaConfig = this.servidor.resolve("config").resolve("cerebro.json");
		this.cfg = Config.leer(this.rutaConfig);
	}

	Collection<Bot> lista() {
		return this.porNombre.values();
	}

	Bot buscar(String nombre) {
		return this.porNombre.get(nombre.toLowerCase(Locale.ROOT));
	}

	/** Al arrancar el servidor vuelven los bots que había. */
	void arrancar() {
		for (Config.BotConfig b : this.cfg.bots) {
			Bot bot = new Bot(this, b);
			this.porNombre.put(b.nombre.toLowerCase(Locale.ROOT), bot);
			try {
				bot.nacer(this.server, null, null);
			} catch (RuntimeException e) {
				CerebroMod.LOG.error("No se pudo poner a {} en el mundo", b.nombre, e);
			}
		}
		if (!this.cfg.bots.isEmpty()) {
			CerebroMod.LOG.info("{} bots en el mundo; sus cerebros arrancan en segundo plano", this.cfg.bots.size());
		}
	}

	static String nombreValido(String nombre) {
		if (!nombre.matches("[A-Za-z0-9_]{3,16}")) {
			return "el nombre tiene que tener de 3 a 16 letras, cifras o _ (como el de un jugador)";
		}
		return null;
	}

	/** Un bot nuevo: su configuración se guarda para que vuelva al arrancar el servidor. */
	Bot nacer(String nombre, double escala, int semilla, ServerLevel nivel, Vec3 donde) {
		Config.BotConfig b = new Config.BotConfig();
		b.nombre = nombre;
		b.escala = escala;
		b.semilla = semilla;
		b.puerto = this.puertoLibre();
		b.color = this.cfg.bots.size();
		this.cfg.bots.add(b);
		this.cfg.guardar(this.rutaConfig);
		Bot bot = new Bot(this, b);
		this.porNombre.put(nombre.toLowerCase(Locale.ROOT), bot);
		bot.nacer(this.server, nivel, donde);
		return bot;
	}

	/** Saca al bot del mundo y apaga su cerebro (lo aprendido queda guardado en cerebros/NOMBRE). */
	void quitar(Bot bot) {
		bot.quitar();
		Future<?> f = bot.apagar();
		this.porNombre.remove(bot.nombre.toLowerCase(Locale.ROOT));
		this.cfg.bots.remove(bot.cfg);
		this.cfg.guardar(this.rutaConfig);
		Thread.ofVirtual().start(() -> {
			try {
				f.get(5, TimeUnit.MINUTES);
			} catch (Exception e) {
				CerebroMod.LOG.warn("El cerebro de {} no se cerró bien: {}", bot.nombre, e.toString());
			}
		});
	}

	int puertoLibre() {
		int p = 8771;
		while (true) {
			boolean usado = false;
			for (Config.BotConfig b : this.cfg.bots) {
				usado |= b.puerto == p;
			}
			if (!usado) {
				return p;
			}
			p++;
		}
	}

	/** El paso sincronizado de todos los bots (al final de cada tic del servidor). */
	void tic() {
		long t = this.server.getTickCount();
		Sonidos.tic(t);
		if (this.porNombre.isEmpty()) {
			return;
		}
		List<Bot> l = new ArrayList<>(this.porNombre.values());
		for (Bot b : l) {
			b.recibir(t);
		}
		for (Bot b : l) {
			try {
				b.vivir(t);
			} catch (RuntimeException e) {
				CerebroMod.LOG.error("Error en el tic de {}", b.nombre, e);
			}
		}
		for (Bot b : l) {
			b.sostener();
		}
		for (Bot b : l) {
			b.dibujar(t);
		}
		for (Bot b : l) {
			try {
				b.enviar(t);
			} catch (RuntimeException e) {
				CerebroMod.LOG.error("Error al observar a {}", b.nombre, e);
			}
		}
	}

	/** Al parar el servidor: cada cerebro guarda lo aprendido (en paralelo) y los cuerpos salen. */
	void apagar() {
		List<Future<?>> fs = new ArrayList<>();
		for (Bot b : this.porNombre.values()) {
			b.quitar();
			fs.add(b.apagar());
		}
		for (Future<?> f : fs) {
			try {
				f.get(5, TimeUnit.MINUTES);
			} catch (Exception e) {
				CerebroMod.LOG.warn("Un cerebro no se cerró bien: {}", e.toString());
			}
		}
		this.porNombre.clear();
		CerebroMod.LOG.info("Cerebros guardados y cerrados");
	}

	void guardarTodos() {
		for (Bot b : this.porNombre.values()) {
			b.guardarPronto();
		}
	}

	// ---- piezas de las marionetas (las que no están aquí son restos de una sesión anterior)
	void registrarPieza(Entity e) {
		this.piezas.add(e.getUUID());
	}

	void olvidarPieza(Entity e) {
		this.piezas.remove(e.getUUID());
	}

	boolean esPieza(Entity e) {
		return this.piezas.contains(e.getUUID());
	}

	Bot botDe(Entity e) {
		if (!Ganchos.esBot(e)) {
			return null;
		}
		for (Bot b : this.porNombre.values()) {
			if (b.jugador == e) {
				return b;
			}
		}
		return null;
	}

	/** Las marionetas a la vista desde un punto, como cajas orientadas (`yo`: el bot que mira, sin su cabeza). */
	List<Vision.Orientada> figuras(ServerLevel nivel, Vector3d punto, double alcance, Bot yo) {
		List<Vision.Orientada> l = new ArrayList<>();
		for (Bot b : this.porNombre.values()) {
			if (b.jugador != null && b.jugador.level() == nivel && b.marioneta.existe() && !b.jugador.isDeadOrDying()
				&& b.jugador.position().distanceToSqr(punto.x, punto.y, punto.z) < alcance * alcance) {
				b.figuras(l, b == yo);
			}
		}
		return l;
	}

	/** Otro bot cuyo tronco está al alcance de un punto (para sostenerlo). */
	Bot botCerca(Bot yo, Vector3d punto, double radio) {
		for (Bot b : this.porNombre.values()) {
			if (b == yo || b.jugador == null || yo.jugador == null || b.jugador.level() != yo.jugador.level() || b.jugador.isDeadOrDying()) {
				continue;
			}
			Vec3 o = b.jugador.position();
			Vector3d a = new Vector3d(b.cin.pelvis).add(o.x, o.y, o.z);
			Vector3d c = new Vector3d(b.cin.cuello).add(o.x, o.y, o.z);
			if (distanciaSegmento(punto, a, c) < radio + 0.16) {
				return b;
			}
		}
		return null;
	}

	private static double distanciaSegmento(Vector3d p, Vector3d a, Vector3d b) {
		Vector3d ab = new Vector3d(b).sub(a);
		double t = ab.lengthSquared() < 1e-9 ? 0.0 : Datos.acota(new Vector3d(p).sub(a).dot(ab) / ab.lengthSquared(), 0.0, 1.0);
		return new Vector3d(a).fma(t, ab).distance(p);
	}
}
