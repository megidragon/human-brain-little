package cerebro.minecraft;

import net.minecraft.core.Holder;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.clock.WorldClock;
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
import java.util.Optional;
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
	final Cuidador cuidador;
	final Juguetes juguetes;
	final Madre madre;

	Bots(MinecraftServer server) {
		this.server = server;
		this.servidor = server.getServerDirectory().toAbsolutePath().normalize();
		this.rutaConfig = this.servidor.resolve("config").resolve("cerebro.json");
		this.cfg = Config.leer(this.rutaConfig);
		this.cuidador = new Cuidador(this);
		this.juguetes = new Juguetes(this);
		this.madre = new Madre(this);
	}

	Collection<Bot> lista() {
		return this.porNombre.values();
	}

	/** Los bots que cría la casa: el cuidador y la Madre solo se ocupan de estos (no de los de visita, criar = false). */
	List<Bot> criados() {
		List<Bot> l = new ArrayList<>();
		for (Bot b : this.porNombre.values()) {
			if (b.cfg.criar) {
				l.add(b);
			}
		}
		return l;
	}

	Bot buscar(String nombre) {
		return this.porNombre.get(nombre.toLowerCase(Locale.ROOT));
	}

	/** Al arrancar el servidor vuelven los bots que había. */
	void arrancar() {
		this.ritmoDelDia();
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

	/**
	 * El reloj del mundo (el del día y la noche) va a compresion / 72 de su velocidad, para que un día de
	 * Minecraft sea un día del cuerpo de los bots: con la compresión 18, el día dura 80 minutos.  El
	 * ritmo se guarda con el mundo; se vuelve a poner en cada arranque por si cambió la configuración.
	 */
	private void ritmoDelDia() {
		ServerLevel ow = this.server.overworld();
		Optional<Holder<WorldClock>> reloj = ow.dimensionType().defaultClock();
		if (reloj.isEmpty()) {
			CerebroMod.LOG.warn("El mundo no tiene reloj del día: el día dura lo de siempre");
			return;
		}
		float ritmo = (float) (this.cfg.compresion / 72.0);
		this.server.clockManager().setRate(reloj.get(), ritmo);
		CerebroMod.LOG.info("El día dura {} minutos: el reloj del mundo va a {} de su velocidad (compresión {})",
				Math.round(20.0 / ritmo), ritmo, this.cfg.compresion);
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
				b.diario(t);
			} catch (RuntimeException e) {
				CerebroMod.LOG.error("Error en el tic de {}", b.nombre, e);
			}
		}
		// la Madre decide y anda después de que los bebés se muevan; luego cada cuerpo va donde lo sostienen
		try {
			this.madre.tic(t);
		} catch (RuntimeException e) {
			CerebroMod.LOG.error("Error en la Madre", e);
		}
		this.madre.sostener();
		for (Bot b : l) {
			b.sostener();
			b.sostenerAsiento();
		}
		try {
			this.juguetes.tic(t);
		} catch (RuntimeException e) {
			CerebroMod.LOG.error("Error en los juguetes", e);
		}
		try {
			this.tocarse(l);
		} catch (RuntimeException e) {
			CerebroMod.LOG.error("Error en el tacto entre bots", e);
		}
		for (Bot b : l) {
			b.dibujar(t);
		}
		this.madre.dibujar();
		for (Bot b : l) {
			try {
				b.enviar(t);
			} catch (RuntimeException e) {
				CerebroMod.LOG.error("Error al observar a {}", b.nombre, e);
			}
		}
		try {
			this.cuidador.tic(t);
			this.cuidador.seguir(t);
		} catch (RuntimeException e) {
			CerebroMod.LOG.error("Error en el cuidador", e);
		}
	}

	/** Un bot acaba de poner un bloque (lo avisa Bot.usar). */
	void puesto(Bot b, net.minecraft.core.BlockPos donde) {
		this.cuidador.puesto(b, donde);
	}

	// ===================================================================== el tacto entre bots

	/**
	 * Lo que se tocan los bots en este tic.  Los dedos de uno sobre la piel del otro: los dos lo
	 * notan (uno en la mano, el otro donde lo tocan), piel con piel (sin cambiar la temperatura de la
	 * piel: Bot.PIEL_CON_PIEL) y con lo que se deslizan (una caricia lenta excita las fibras C táctiles
	 * del que la recibe); si los dedos llegan a más de 2,5 m/s, es un golpe.  Cuerpo contra cuerpo
	 * (hombro con hombro, acurrucados): los dos lo notan y abriga (menos viento en Bot.clima).  La
	 * presión sale de lo que se hunde una cápsula en la otra.
	 */
	private void tocarse(List<Bot> todos) {
		List<Bot> l = new ArrayList<>();
		for (Bot b : todos) {
			b.tactoBots.clear();
			b.dedosEnBot[0] = b.dedosEnBot[1] = false;
			b.cuerposJuntos = 0;
			if (b.jugador != null && !b.jugador.isDeadOrDying() && b.marioneta.existe()) {
				b.capsulas.desde(b.cin, b.jugador.position());
				l.add(b);
			}
		}
		for (int i = 0; i < l.size(); i++) {
			for (int j = i + 1; j < l.size(); j++) {
				Bot a = l.get(i), b = l.get(j);
				if (a.jugador.level() != b.jugador.level() || a.jugador.position().distanceToSqr(b.jugador.position()) > 9.0) {
					continue;
				}
				this.dedos(a, b);
				this.dedos(b, a);
				this.cuerpos(a, b);
			}
		}
		for (Bot b : l) {
			b.capsulas.guardarAntes();
		}
		for (Bot b : todos) {
			b.velPropia[0].zero();                                  // la del próximo tic la pone Bot.manos
			b.velPropia[1].zero();
		}
	}

	/** Los dedos de `a` sobre la piel de `b`. */
	private void dedos(Bot a, Bot b) {
		Vector3d vA = new Vector3d(), vB = new Vector3d(), eje = new Vector3d();
		for (int m = 0; m < 2; m++) {
			int mano = Capsulas.MANO + m;
			Vector3d punta = a.capsulas.b[mano];
			int mejor = -1;
			double hueco = 0.02, tMejor = 0.0;
			for (int k = 0; k < Capsulas.N; k++) {
				double t = b.capsulas.parametro(k, punta);
				double h = b.capsulas.puntoEje(k, t, eje).distance(punta) - Capsulas.radio(k);
				if (h < hueco) {
					hueco = h;
					mejor = k;
					tMejor = t;
				}
			}
			if (mejor < 0) {
				continue;
			}
			a.capsulas.velocidad(mano, 1.0, vA);
			b.capsulas.velocidad(mejor, tMejor, vB);
			Vector3d rel = new Vector3d(vA).sub(vB);
			Vector3d n = b.capsulas.puntoEje(mejor, tMejor, eje).sub(punta).negate();
			if (n.lengthSquared() > 1e-12) {
				n.normalize();
			}
			double acerca = -rel.dot(n);                          // velocidad con que los dedos entran en la piel
			// lo que pone su brazo (Bot.velPropia: la mano respecto del hombro en 200 ms): sin el temblor de un tic a
			// otro, lo que se mueve su cuerpo entero (en brazos de la Madre, al botarlo, al traerlo o al girarlo) ni lo
			// que lleva la mano del cuidador
			double propia = -a.velPropia[m].dot(n);
			double desliza = new Vector3d(rel).fma(-rel.dot(n), n).length() * 100.0;   // cm/s
			double presion = Datos.acota(0.15 + 3.0 * Math.max(0.0, 0.02 - hueco) + 0.05 * rel.length(), 0.1, 1.2);
			Object[] pl = b.capsulas.piel(mejor, tMejor, punta);
			if (acerca > 2.5 && propia > 2.5 && a.manotazo(m, b, (String) pl[0], (String) pl[1], (Double) pl[2], (Double) pl[3], acerca,
				propia)) {
				presion = Math.min(1.0, 0.6 + 0.2 * (acerca - 2.5));    // el manotazo: un toque fuerte y breve (el dolor, aparte)
			}
			// piel con piel, sin temperatura propia (ver Bot.PIEL_CON_PIEL)
			b.tactoBots.add(Bot.contacto(null, (String) pl[0], (String) pl[1], (Double) pl[2], (Double) pl[3], 0.08, presion, null,
				null, desliza));
			a.tactoBots.add(Bot.contacto(null, "mano", Cinematica.LADOS[m], 0.9, 0.5, 0.1, presion, null, null, desliza));
			a.dedosEnBot[m] = true;
		}
	}

	/** Cuerpo contra cuerpo (sin las manos, que van por dedos()). */
	private void cuerpos(Bot a, Bot b) {
		Vector3d vA = new Vector3d(), vB = new Vector3d(), pa = new Vector3d(), pb = new Vector3d();
		int n = 0;
		for (int i = 0; i < Capsulas.N && n < 6; i++) {
			if (i == Capsulas.MANO || i == Capsulas.MANO + 1) {
				continue;
			}
			for (int k = 0; k < Capsulas.N && n < 6; k++) {
				if (k == Capsulas.MANO || k == Capsulas.MANO + 1) {
					continue;
				}
				double[] c = a.capsulas.cercania(i, b.capsulas, k);
				double hueco = c[0] - Capsulas.radio(i) - Capsulas.radio(k);
				if (hueco >= 0.01) {
					continue;
				}
				a.capsulas.puntoEje(i, c[1], pa);
				b.capsulas.puntoEje(k, c[2], pb);
				Vector3d rel = a.capsulas.velocidad(i, c[1], vA).sub(b.capsulas.velocidad(k, c[2], vB));
				Vector3d nrm = new Vector3d(pb).sub(pa);
				if (nrm.lengthSquared() > 1e-12) {
					nrm.normalize();
				}
				double desliza = new Vector3d(rel).fma(-rel.dot(nrm), nrm).length() * 100.0;
				double presion = Math.min(0.8, 0.25 + 2.0 * Math.max(0.0, -hueco));
				// el punto de contacto, en la superficie de cada uno
				Vector3d enA = new Vector3d(pa).fma(Capsulas.radio(i), nrm), enB = new Vector3d(pb).fma(-Capsulas.radio(k), nrm);
				Object[] pla = a.capsulas.piel(i, c[1], enA), plb = b.capsulas.piel(k, c[2], enB);
				a.tactoBots.add(Bot.contacto(null, (String) pla[0], (String) pla[1], (Double) pla[2], (Double) pla[3], 0.15, presion, null,
					null, desliza));
				b.tactoBots.add(Bot.contacto(null, (String) plb[0], (String) plb[1], (Double) plb[2], (Double) plb[3], 0.15, presion, null,
					null, desliza));
				a.cuerposJuntos++;
				b.cuerposJuntos++;
				n++;
			}
		}
	}

	/** El otro bot más cercano (en el mismo mundo) y su distancia, o null. */
	Object[] masCercano(Bot yo) {
		Bot mejor = null;
		double d2 = Double.MAX_VALUE;
		for (Bot b : this.porNombre.values()) {
			if (b == yo || b.jugador == null || yo.jugador == null || b.jugador.level() != yo.jugador.level()) {
				continue;
			}
			double d = b.jugador.position().distanceToSqr(yo.jugador.position());
			if (d < d2) {
				d2 = d;
				mejor = b;
			}
		}
		return mejor == null ? null : new Object[]{mejor, Math.sqrt(d2)};
	}

	/** Al parar el servidor: cada cerebro guarda lo aprendido (en paralelo) y los cuerpos salen. */
	void apagar() {
		this.cuidador.cerrar();
		try {
			this.madre.quitar();
			this.juguetes.quitar();
		} catch (RuntimeException e) {
			CerebroMod.LOG.warn("La Madre no se fue bien: {}", e.toString());
		}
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

	/**
	 * Las marionetas a la vista desde un punto, como cajas orientadas (`yo`: el bot que mira, sin su
	 * cabeza): los bots, la Madre (con su pañuelo si se tapa la cara) y los juguetes.
	 */
	List<Vision.Orientada> figuras(ServerLevel nivel, Vector3d punto, double alcance, Bot yo) {
		List<Vision.Orientada> l = new ArrayList<>();
		for (Bot b : this.porNombre.values()) {
			if (b.jugador != null && b.jugador.level() == nivel && b.marioneta.existe() && !b.jugador.isDeadOrDying()
				&& b.jugador.position().distanceToSqr(punto.x, punto.y, punto.z) < alcance * alcance) {
				b.figuras(l, b == yo);
			}
		}
		this.madre.figuras(l, nivel, punto, alcance);
		this.juguetes.figuras(l, nivel, punto, alcance);
		return l;
	}
}
