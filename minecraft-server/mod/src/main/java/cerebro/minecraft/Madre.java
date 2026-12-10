package cerebro.minecraft;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.tags.BlockTags;
import net.minecraft.tags.FluidTags;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.DyeColor;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.DoorBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.VoxelShape;
import org.joml.Vector3d;

import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.PriorityQueue;
import java.util.Random;

/**
 * La Madre: quien cría a los dos bots como a los bebés que son.  No tiene cerebro ni IA: es un
 * guion con reglas fijas, como el cuidador, pero con cuerpo (un muñeco articulado como el de los
 * bots, con cara, ojos y boca, que ellos ven), voz, canciones y un olor propio, y sin
 * teletransportes: anda, los coge en brazos y los lleva.  Tiene comida sin fin (un biberón de
 * leche tibia).
 *
 * <p>Lo que hace, por orden de prioridad:
 * <ol>
 *   <li>Si uno llora, le habla y lo acaricia; si sigue llorando, lo coge en brazos y lo mece hasta que
 *       se calma (llevar en brazos calma al bebé: Esposito et al. 2013).</li>
 *   <li>Lleva a cada uno a su sitio según la hora (el día del cuidador, con un paseo a media mañana).</li>
 *   <li>Si uno tiene hambre, lo coge y le da el biberón; si tiene sueño de día, lo acuesta la siesta con una nana.</li>
 *   <li>Lo de la hora: a media mañana los saca a pasear (en brazos, uno en cada brazo, por un camino
 *       distinto cada día, parándose a enseñarles animales, flores o agua); por la tarde juega con
 *       ellos por turnos (cucú-tras, un juguete que se mueve y suena delante de sus ojos, una canción
 *       con saltitos al compás, un masaje, el sonajero y el móvil de la cuna); al anochecer los deja
 *       un minuto fuera y luego los mete en casa, junto al fuego; les canta una nana al acostarlos y
 *       la canción de los buenos días al despertarlos.</li>
 *   <li>Siempre: cuando uno vocaliza (sin llorar), le contesta en menos de un segundo, imitando su
 *       nota o con su voz (la «protoconversación»); y acaricia despacio a quien tiene cerca.</li>
 * </ol>
 *
 * <p>Nada llega al cerebro como un número: la caricia por la piel, la leche por el gusto y el medio
 * interno, su voz y sus canciones por el oído, su cara por la vista, su olor por el olfato y el
 * vaivén por el vestíbulo.  Todos los tiempos, umbrales, melodías y distancias son valores elegidos.
 */
final class Madre {
	static final String NOMBRE = "Madre";
	/** Su olor (su piel y su leche): un odorante propio, distinto del de cualquier otra persona. */
	static final String OLOR = "madre";
	private static final int IZQ = Cinematica.IZQ, DER = Cinematica.DER;
	/** Metros por tic andando sola (1,1 m/s) y con los bebés en brazos (0,9 m/s). */
	private static final double PASO = 0.055, PASO_CARGADA = 0.045;
	/** Grados por tic que gira sola y con bebés en brazos (despacio: un giro rápido lanzaría sus manos). */
	private static final float GIRO = 12.0F, GIRO_CARGADA = 5.0F;
	/** El color de su ropa en la paleta de la marioneta. */
	private static final int COLOR = 5;
	private static final ItemStack PANO = new ItemStack(Blocks.WOOL.pick(DyeColor.WHITE));
	private static final ItemStack TOALLA = new ItemStack(Blocks.WOOL.pick(DyeColor.LIGHT_BLUE));
	private static final ItemStack JERSEY = new ItemStack(Blocks.WOOL.pick(DyeColor.RED));
	/** Lo que abriga el jersey de lana (la fracción del calor que retiene en lo que tapa). */
	private static final double ABRIGO_JERSEY = 0.5;
	/**
	 * Los planes que no se dejan a medias al cambiar la hora: los cuidados, y el sonajero y el móvil, que
	 * son medio minuto y un minuto al día (si no, el cambio de hora los cortaba a 1 s y a 26 s).
	 */
	private static final List<String> ENTEROS = List.of("comer", "consolar", "secar", "abrigar", "jersey", "sonajero", "movil");
	/** °C de la temperatura central: por debajo, le pone el jersey; por encima, se lo quita; por debajo de FRIO, lo calienta en brazos. */
	private static final double PONER_JERSEY = 36.3, QUITAR_JERSEY = 37.3, FRIO = 35.8;
	private static final String[][] SECAR = {{"tronco", "ambos"}, {"brazo", "I"}, {"brazo", "D"}, {"pierna", "I"}, {"pierna", "D"}, {"mejilla", "I"},
		{"mejilla", "D"}};

	// Canciones propias: {semitono (12 = el tono 1,0 de la flauta, la misma voz que la de los bots), corcheas}
	private static final int[][] NANA = {{12, 2}, {15, 2}, {17, 2}, {15, 4}, {12, 2}, {10, 2}, {12, 2}, {15, 2}, {12, 6},
		{15, 2}, {17, 2}, {18, 2}, {17, 4}, {15, 2}, {12, 2}, {10, 2}, {8, 2}, {10, 6},
		{12, 2}, {15, 2}, {17, 2}, {15, 4}, {12, 2}, {10, 2}, {12, 2}, {15, 2}, {12, 6}};
	private static final int[][] BUENOS_DIAS = {{10, 1}, {12, 1}, {15, 2}, {15, 1}, {17, 1}, {18, 2}, {17, 1}, {15, 1}, {12, 2}, {15, 4},
		{10, 1}, {12, 1}, {15, 2}, {17, 1}, {15, 1}, {12, 2}, {10, 1}, {8, 1}, {10, 4}};
	private static final int[][] JUEGO = {{12, 2}, {12, 2}, {17, 2}, {17, 2}, {15, 2}, {12, 2}, {10, 4},
		{12, 2}, {12, 2}, {17, 2}, {18, 2}, {15, 4}, {12, 4}};
	private static final String[][] CARICIAS = {{"brazo", "I"}, {"brazo", "D"}, {"tronco", "ambos"}, {"mejilla", "I"}, {"mejilla", "D"}};
	private static final String[][] MASAJE = {{"brazo", "I"}, {"brazo", "D"}, {"tronco", "ambos"}, {"mejilla", "I"}, {"mejilla", "D"},
		{"pierna", "I"}, {"pierna", "D"}};
	private static final String[] JUEGOS = {"juega al cucú-tras con %s", "le enseña un juguete a %s", "le canta una canción con saltitos a %s",
		"le da un masaje a %s", "juega al sonajero con %s", "les pone el móvil de la cuna a %s"};

	/** Un sonido que puede hacer. */
	@FunctionalInterface
	private interface Sonido {
		void en(ServerLevel n, double x, double y, double z, float vol, float tono);
	}

	/** Su voz al hablar (dos «vocales» distintas) y al cantar (la flauta, como la voz de los bots); la campanita de los juguetes. */
	private static final Sonido HABLA_A = (n, x, y, z, v, p) -> n.playSound(null, x, y, z, SoundEvents.ALLAY_AMBIENT_WITHOUT_ITEM, SoundSource.NEUTRAL, v, p);
	private static final Sonido HABLA_B = (n, x, y, z, v, p) -> n.playSound(null, x, y, z, SoundEvents.ALLAY_AMBIENT_WITH_ITEM, SoundSource.NEUTRAL, v, p);
	private static final Sonido CANTO = (n, x, y, z, v, p) -> n.playSound(null, x, y, z, SoundEvents.NOTE_BLOCK_FLUTE, SoundSource.NEUTRAL, v, p);
	private static final Sonido CAMPANITA = (n, x, y, z, v, p) -> n.playSound(null, x, y, z, SoundEvents.NOTE_BLOCK_BELL, SoundSource.NEUTRAL, v, p);

	private record Silaba(long tic, Sonido sonido, float vol, float tono, double boca, boolean golpe) {
	}

	private enum Tipo { PIE, BANCO, CAMA }

	/** Dónde va un bebé (punto y hacia dónde mira) y dónde se pone ella para dejarlo allí. */
	private record Sitio(Tipo tipo, Vec3 punto, float yaw, Vec3 madre, float yawMadre, String nombre) {
	}

	/** Lo que sabe de cada bebé. */
	private static final class Bebe {
		long ultimaComida = Long.MIN_VALUE / 2, ultimoLlanto = Long.MIN_VALUE / 2, inicioRacha, ultimoAupado = Long.MIN_VALUE / 2,
			ultimaRespuesta = Long.MIN_VALUE / 2, ultimaCaricia, siestaDesde, finSiesta = Long.MIN_VALUE / 2, ultimoAbrigo = Long.MIN_VALUE / 2,
			ultimoJersey = Long.MIN_VALUE / 2;
		int silencio, llantos, proximaCaricia = 400;
		boolean siesta;
	}

	/** Un paso de lo que está haciendo: se llama cada tic hasta que devuelve true. */
	private abstract class Paso {
		final String que;
		final Bot con;
		int n;

		Paso(String que, Bot con) {
			this.que = que;
			this.con = con;
		}

		abstract boolean hacer();
	}

	private final Bots bots;
	private final Cinematica cin = new Cinematica();
	private final Marioneta marioneta;
	private final Random azar = new Random(20261210L);
	private ServerLevel nivel;
	private Vec3 pos;
	private float yaw;
	private double marcha;
	/** Si en este tic ha andado y si se ha vuelto hacia su camino (entonces no gira el cuerpo para mirar otra cosa). */
	private boolean andando, giro;
	/** Sentada: el punto del asiento (null de pie); en el suelo, con las piernas estiradas. */
	private Vec3 asiento;
	private boolean enElSuelo;
	private Vec3 mirar;
	private long mirarHasta;
	private final Bot[] brazos = new Bot[2];
	private final double[] llegada = {1.0, 1.0}, ritmoLlegada = {0.1, 0.1}, lado = {0.30, 0.30};
	private final Vec3[] desde = new Vec3[2];
	private boolean deFrente, botar, abrioPuerta;
	private long mecerHasta, ultimoGolpe = Long.MIN_VALUE / 2, ultimaAlabanza = Long.MIN_VALUE / 2;
	private long tic;
	private double boca = 0.15;
	private final PriorityQueue<Silaba> silabas = new PriorityQueue<>((a, b) -> Long.compare(a.tic(), b.tic()));
	private ItemStack manoIzq = ItemStack.EMPTY, manoDer = ItemStack.EMPTY;
	private boolean tapada;
	private final ArrayDeque<Paso> pasos = new ArrayDeque<>();
	private boolean interrumpible;
	private String que = "", plan = "", rotulo = NOMBRE;
	private Bot con;
	private Cuidador.Fase fase;
	private final Map<String, Bebe> bebes = new HashMap<>();
	private boolean paseoPendiente, nanaPendiente, buenosDiasPendiente, cenaPendiente, movilHecho, sonajeroHecho;
	/** Llueve en el patio (o acaba de parar): los tiene dentro, junto al fuego. */
	private boolean refugio;
	private long sinLluviaDesde;
	private long ultimoJuego = Long.MIN_VALUE / 2;
	private int turnoJuego;
	// lo que lleva hecho (para /cerebro madre y el registro)
	private int respuestas, caricias, tomas, consuelos, aupados, paseos, juegos, nanas, llevadas;

	Madre(Bots bots) {
		this.bots = bots;
		this.marioneta = new Marioneta(bots, COLOR);
	}

	boolean activa() {
		Config c = this.bots.cfg;
		return c.cuidar && c.madre && c.casa != null;
	}

	boolean existe() {
		return this.nivel != null && this.pos != null;
	}

	ServerLevel nivel() {
		return this.nivel;
	}

	// ===================================================================== cada tic

	void tic(long t) {
		this.tic = t;
		if (!this.activa()) {
			if (this.existe()) {
				this.quitar();
				CerebroMod.LOG.info("Madre: se va");
			}
			return;
		}
		if (this.bots.pausa) {
			return;                                         // con los cerebros en pausa, quieta
		}
		ServerLevel ow = this.bots.server.overworld();
		if (!this.existe()) {
			this.llegar(ow);
		}
		List<Bot> l = this.bebes(ow);
		long hora = Math.floorMod(ow.getOverworldClockTime(), 24000L);
		Cuidador.Fase f = Cuidador.fase(hora, true);
		// un cuidado empezado (el biberón, consolarlo, secarlo, abrigarlo), el sonajero o el móvil se acaban antes de pasar a lo de la hora
		if (f != this.fase && (this.fase == null || this.pasos.isEmpty() || !ENTEROS.contains(this.plan))) {
			this.cambiarFase(f);
		}
		this.andando = false;
		this.giro = false;
		this.tiempo();
		this.atender(l);
		if (this.pasos.isEmpty()) {
			this.planear(l);
		}
		Paso p = this.pasos.peek();
		if (p != null) {
			this.que = p.que;
			this.con = p.con;
			boolean fin;
			try {
				fin = p.hacer();
			} catch (RuntimeException e) {
				CerebroMod.LOG.error("Madre: error en «{}»", p.que, e);
				fin = true;
			}
			p.n++;
			if (fin || p.n > 4000) {
				this.pasos.remove(p);
			}
		} else {
			this.que = "";
			this.con = null;
		}
		this.hablar();
		this.puerta();
		this.posar();
	}

	private void llegar(ServerLevel ow) {
		Config.Casa c = this.bots.cfg.casa;
		this.nivel = ow;
		this.pos = new Vec3(c.x + 4.5, c.y + 1, c.z + 5.4);
		this.yaw = 0.0F;
		this.fase = null;
		this.asiento = null;
		this.posar();
		this.marioneta.crear(ow, this.pos);
		CerebroMod.LOG.info("Madre: llega a casa (x {}, z {})", c.x + 4, c.z + 5);
	}

	/** Se va (al apagar el servidor o desactivarla): suelta a quien lleve y quita su muñeco. */
	void quitar() {
		for (int k = 0; k < 2; k++) {
			if (this.brazos[k] != null) {
				this.soltar(this.brazos[k]);
			}
		}
		this.pasos.clear();
		this.silabas.clear();
		this.tapada = false;
		this.bots.juguetes.desatarTodo();
		this.bots.juguetes.ocultar();
		this.marioneta.quitar();
		this.nivel = null;
		this.pos = null;
		this.fase = null;
	}

	private List<Bot> bebes(ServerLevel ow) {
		List<Bot> l = new ArrayList<>();
		for (Bot b : this.bots.criados()) {
			if (b.jugador != null && !b.jugador.isDeadOrDying() && b.jugador.level() == ow) {
				l.add(b);
			}
		}
		return l;
	}

	/** Su número en la casa (0 o 1): el sitio que le toca en la mesa, el banco y la cama. */
	private int k(Bot b) {
		int i = 0;
		for (Bot x : this.bots.criados()) {
			if (x == b) {
				return Math.min(i, 1);
			}
			i++;
		}
		return 0;
	}

	private Bebe bebe(Bot b) {
		return this.bebes.computeIfAbsent(b.nombre, n -> new Bebe());
	}

	private static boolean dia(Cuidador.Fase f) {
		return f == Cuidador.Fase.MANANA || f == Cuidador.Fase.PASEO || f == Cuidador.Fase.TARDE || f == Cuidador.Fase.ATARDECER;
	}

	private void cambiarFase(Cuidador.Fase f) {
		boolean primera = this.fase == null;
		this.fase = f;
		this.pasos.clear();
		this.silabas.clear();
		this.tapada = false;
		this.botar = false;
		this.manoDer = this.manoIzq = ItemStack.EMPTY;
		this.bots.juguetes.ocultar();
		this.bots.juguetes.desatarTodo();
		for (Bot b : this.bots.criados()) {
			b.quitarDeLasManos(Juguetes::esSonajero);
		}
		if (!dia(f)) {
			for (Bebe e : this.bebes.values()) {
				e.siesta = false;
			}
		}
		switch (f) {
			case MANANA -> {
				this.movilHecho = false;
				this.sonajeroHecho = false;
			}
			case PASEO -> this.paseoPendiente = true;
			case NOCHE -> this.decir(this.tic + 10, 3, 1.0, -0.25, 0.8F);          // «ahora vuelvo»
			case DENTRO -> this.cenaPendiente = true;
			case DORMIR -> this.nanaPendiente = true;
			case AMANECER -> this.buenosDiasPendiente = true;
			default -> {
			}
		}
		if (!primera) {
			CerebroMod.LOG.info("Madre: {}", nombreFase(f));
		}
	}

	// ===================================================================== la lluvia

	/**
	 * Si llueve en el patio, los mete en casa (deja lo que estuviera haciendo fuera); vuelven a salir
	 * cuando lleva 20 s sin llover.  Lo que hace fuera ya no vale: el paseo, los juegos del patio...
	 */
	private void tiempo() {
		Config.Casa c = this.bots.cfg.casa;
		boolean llueve = this.nivel.isRainingAt(BlockPos.containing(c.x + 4.5, c.y + 2, c.z + 10.0));
		if (llueve) {
			this.sinLluviaDesde = this.tic;
		}
		boolean antes = this.refugio;
		this.refugio = llueve || (this.refugio && this.tic - this.sinLluviaDesde < 400);
		if (this.refugio && !antes) {
			CerebroMod.LOG.info("Madre: llueve; los mete en casa, junto al fuego");
			if (!this.pasos.isEmpty() && List.of("paseo", "juego", "sonajero", "quieta", "llevar").contains(this.plan)) {
				this.dejarLoQueHace();
			}
		} else if (!this.refugio && antes) {
			CerebroMod.LOG.info("Madre: ha parado de llover");
		}
	}

	private static String nombreFase(Cuidador.Fase f) {
		return f == Cuidador.Fase.MANANA ? "mañana" : f.name().toLowerCase(Locale.ROOT);
	}

	/** ¿Esta fase los pondría fuera (y con lluvia, entonces, dentro)? */
	private static boolean fuera(Cuidador.Fase f) {
		return f != Cuidador.Fase.DENTRO && f != Cuidador.Fase.DORMIR;
	}

	// ===================================================================== lo que atiende siempre

	private void atender(List<Bot> l) {
		for (Bot b : l) {
			if (!b.conectado()) {
				continue;
			}
			Bebe e = this.bebe(b);
			double v = b.voz();
			boolean inicio = v >= 0.08 && e.silencio >= 6;
			e.silencio = v < 0.05 ? e.silencio + 1 : 0;
			if (v > 0.3) {
				if (this.tic - e.ultimoLlanto > 100) {
					this.llanto(b, e, v);
				}
			} else if (inicio) {
				this.responder(b, e, v);
			}
			// caricias despacio a quien tiene cerca o en brazos (de noche, no: duermen)
			if (this.fase != Cuidador.Fase.DORMIR && this.tic - e.ultimaCaricia > e.proximaCaricia
				&& (this.brazoDe(b) >= 0 || this.cabeza().distanceTo(cabezaDe(b)) < 1.3)) {
				String[] c = CARICIAS[this.azar.nextInt(CARICIAS.length)];
				b.acariciar(c[0], c[1], 60 + this.azar.nextInt(40));
				e.ultimaCaricia = this.tic;
				e.proximaCaricia = 400 + this.azar.nextInt(500);
				this.caricias++;
			}
		}
	}

	/** Llora: le habla y lo acaricia si está cerca; si sigue llorando, lo coge y lo mece. */
	private void llanto(Bot b, Bebe e, double v) {
		e.ultimoLlanto = this.tic;
		if (this.tic - e.inicioRacha > 600) {
			e.inicioRacha = this.tic;
			e.llantos = 0;
		}
		e.llantos++;
		this.consuelos++;
		this.mirarA(cabezaDe(b), 60);
		String voz = String.format(Locale.ROOT, "%.2f", v);
		if (this.brazoDe(b) >= 0) {
			this.mecerHasta = this.tic + 160;
			b.acariciar("tronco", "ambos", 80);
			this.decir(this.tic + 6, 3, 0.9, -0.15, 0.6F);
			CerebroMod.LOG.info("Madre: {} llora (voz {}); lo mece en brazos", b.nombre, voz);
			return;
		}
		this.decir(this.tic + 8, 3, 0.9, -0.15, 0.7F);
		if (this.fase == Cuidador.Fase.NOCHE) {
			CerebroMod.LOG.info("Madre: {} llora fuera (voz {}); le habla desde dentro", b.nombre, voz);
			return;
		}
		if (this.cabeza().distanceTo(cabezaDe(b)) < 1.4) {
			b.acariciar("tronco", "ambos", 60);
			b.acariciar("mejilla", this.k(b) == 0 ? "I" : "D", 40);
			CerebroMod.LOG.info("Madre: {} llora (voz {}); lo consuela con una caricia", b.nombre, voz);
		} else {
			CerebroMod.LOG.info("Madre: {} llora (voz {}); le habla", b.nombre, voz);
		}
		if (e.llantos >= 3 && !this.cargada() && (this.pasos.isEmpty() || this.interrumpible) && this.tic - e.ultimoAupado > 600) {
			e.ultimoAupado = this.tic;
			this.dejarLoQueHace();
			this.planConsolar(b);
		}
	}

	/**
	 * Vocaliza sin llorar: le contesta en 0,4-0,7 s, la mitad de las veces imitando su nota (la voz de
	 * los bots es una flauta cuyo tono sube con la fuerza de la voz) y la otra mitad con dos sílabas
	 * que suben, como una pregunta.  De noche no da conversación.
	 */
	private void responder(Bot b, Bebe e, double v) {
		if (this.tic - e.ultimaRespuesta < 30 || !this.silabas.isEmpty() || this.fase == Cuidador.Fase.DORMIR
			|| this.cabeza().distanceTo(cabezaDe(b)) > 8.0) {
			return;
		}
		e.ultimaRespuesta = this.tic;
		this.respuestas++;
		long cuando = this.tic + 8 + this.azar.nextInt(6);
		if (this.azar.nextBoolean()) {
			float tono = (float) (0.8 + 0.6 * v);
			this.silabas.add(new Silaba(cuando, CANTO, 0.6F, tono, 0.45, false));
			if (this.azar.nextBoolean()) {
				this.silabas.add(new Silaba(cuando + 6, CANTO, 0.6F, tono * 1.06F, 0.45, false));
			}
		} else {
			this.decir(cuando, 2, 1.0, 0.3, 0.8F);
		}
		this.mirarA(cabezaDe(b), 40);
	}

	/** Un bot acaba de poner un bloque en la lección: lo felicita (el cuidador ya lo acaricia). */
	void elogiar(Bot b) {
		if (!this.existe() || b.jugador == null) {
			return;
		}
		this.decir(this.tic + 6, 3, 1.0, 0.4, 1.0F);
		this.mirarA(cabezaDe(b), 40);
	}

	// ===================================================================== qué hacer ahora

	private void planear(List<Bot> l) {
		Cuidador.Fase f = this.fase;
		this.interrumpible = false;
		this.plan = "";
		// la siesta acaba al descansar (o a los dos minutos, al acabar el día o si se ha levantado de la cama)
		for (Bot b : l) {
			Bebe e = this.bebe(b);
			boolean enCama = b.asiento() != null && b.asiento().cama();
			if (e.siesta && (b.cansancio < 0.25 || this.tic - e.siestaDesde > 2400 || !dia(f) || (!enCama && this.brazoDe(b) < 0))) {
				e.siesta = false;
				e.finSiesta = this.tic;
				CerebroMod.LOG.info("Madre: {} se despierta de la siesta (cansancio {})", b.nombre, String.format(Locale.ROOT, "%.2f", b.cansancio));
			}
		}
		boolean alguno = false;                         // sin cerebros conectados no hay a quién cuidar (al arrancar, unos segundos)
		for (Bot b : l) {
			alguno |= b.conectado();
		}
		if (!alguno) {
			this.planQuieta(f);
			return;
		}
		if (f == Cuidador.Fase.PASEO && this.paseoPendiente && !this.refugio) {
			this.planPaseo(l);
			return;
		}
		// los que no están en su sitio (o siguen en sus brazos)
		List<Bot> fuera = new ArrayList<>();
		for (Bot b : l) {
			Bebe e = this.bebe(b);
			if (this.brazoDe(b) >= 0 || (b.conectado() && !e.siesta && !this.enSitio(b, this.sitio(b, f)))) {
				fuera.add(b);
			}
		}
		if (!fuera.isEmpty()) {
			this.planLlevar(fuera, f);
			return;
		}
		// el calor del cuerpo: secarlos si están mojados, calentar en brazos junto al fuego al que se ha
		// quedado frío y ponerle o quitarle el jersey de lana según tenga frío o calor
		for (Bot b : l) {
			if (b.conectado() && b.mojado > 0.15 && !this.llueveEn(b)) {
				this.planSecar(b);
				return;
			}
		}
		for (Bot b : l) {
			Bebe e = this.bebe(b);
			if (b.conectado() && b.temperatura < FRIO && b.mojado <= 0.15 && f != Cuidador.Fase.DORMIR && !e.siesta
				&& this.tic - e.ultimoAbrigo > 1200) {
				this.planAbrigar(b, f);
				return;
			}
		}
		for (Bot b : l) {
			Bebe e = this.bebe(b);
			boolean poner = b.ropa <= 0.0 && b.temperatura < PONER_JERSEY && b.mojado <= 0.15;
			boolean quitar = b.ropa > 0.0 && b.temperatura > QUITAR_JERSEY;
			if (b.conectado() && (poner || quitar) && this.tic - e.ultimoJersey > 400) {
				this.planJersey(b, poner);
				return;
			}
		}
		if (f == Cuidador.Fase.NOCHE && !this.refugio) {    // el minuto fuera, de noche: se quedan solos
			this.planQuieta(f);
			return;
		}
		// hambre (la más fuerte primero) y sueño de día
		double umbral = f == Cuidador.Fase.DENTRO ? 0.25 : f == Cuidador.Fase.DORMIR ? 0.5 : 0.4;
		Bot hambriento = null;
		for (Bot b : l) {
			if (b.conectado() && b.hambre > umbral && this.tic - this.bebe(b).ultimaComida > 600
				&& (hambriento == null || b.hambre > hambriento.hambre)) {
				hambriento = b;
			}
		}
		if (hambriento != null) {
			this.planComer(hambriento, f);
			return;
		}
		if (dia(f)) {
			for (Bot b : l) {
				Bebe e = this.bebe(b);
				if (b.conectado() && !e.siesta && b.cansancio > 0.5 && this.tic - e.finSiesta > 1200) {
					this.planSiesta(b);
					return;
				}
			}
		}
		// lo de la hora
		switch (f) {
			case DORMIR -> {
				if (this.nanaPendiente) {
					this.planNana(l);
					return;
				}
			}
			case DENTRO -> {
				if (this.cenaPendiente) {
					this.planCena(l);
					return;
				}
			}
			case TARDE -> {
				if (this.tic - this.ultimoJuego > 200 && !this.bots.cuidador.enCaricia() && !l.isEmpty()) {
					this.planJuego(l);
					return;
				}
			}
			default -> {
			}
		}
		this.planQuieta(f);
	}

	/** Deja lo que estaba haciendo (un juego o esperar): el pañuelo, el juguete, el sonajero... */
	private void dejarLoQueHace() {
		this.pasos.clear();
		this.tapada = false;
		this.botar = false;
		this.manoDer = this.manoIzq = ItemStack.EMPTY;
		this.bots.juguetes.ocultar();
		if ("movil".equals(this.plan)) {
			this.bots.juguetes.desatarTodo();
		}
		if ("sonajero".equals(this.plan)) {
			for (Bot b : this.bots.criados()) {
				b.quitarDeLasManos(Juguetes::esSonajero);
			}
		}
	}

	private int brazoLibre(boolean[] ocupado) {
		return !ocupado[IZQ] ? IZQ : !ocupado[DER] ? DER : -1;
	}

	/** Coge a los que no están donde deben (dos a la vez como mucho) y los lleva a su sitio. */
	private void planLlevar(List<Bot> fuera, Cuidador.Fase f) {
		this.plan = "llevar";
		if (f == Cuidador.Fase.AMANECER && this.buenosDiasPendiente) {
			this.buenosDiasPendiente = false;
			boolean enCama = false;
			for (Bot b : fuera) {
				enCama |= b.asiento() != null && b.asiento().cama();
			}
			if (enCama) {
				Sitio c0 = this.cama(0);
				this.pasos.add(this.ir(c0.madre(), c0.yawMadre(), "va a despertarlos", null));
				this.pasos.add(this.cancion(BUENOS_DIAS, 5, 0.7F, false, "les canta los buenos días", null));
				this.pasos.add(this.hecho(() -> {
					for (Bot b : fuera) {
						b.acariciar("mejilla", this.k(b) == 0 ? "I" : "D", 40);
					}
				}, "les da los buenos días", null));
			}
		}
		boolean[] ocupado = {this.brazos[IZQ] != null, this.brazos[DER] != null};
		List<Bot> lleva = new ArrayList<>();
		for (Bot b : this.brazos) {
			if (b != null) {
				lleva.add(b);
			}
		}
		for (Bot b : fuera) {
			if (lleva.contains(b)) {
				continue;
			}
			int brazo = this.brazoLibre(ocupado);
			if (brazo < 0) {
				break;
			}
			ocupado[brazo] = true;
			this.pasos.add(this.irJunto(b, "va a por " + b.nombre));
			this.pasos.add(this.coger(b, brazo, false, "coge en brazos a " + b.nombre));
			lleva.add(b);
		}
		for (Bot b : lleva) {
			Sitio s = this.sitio(b, f);
			this.pasos.add(this.ir(s.madre(), s.yawMadre(), "lleva a " + b.nombre + " " + s.nombre(), b));
			this.pasos.add(this.dejar(b, s, "deja a " + b.nombre + " " + s.nombre()));
		}
	}

	private void planComer(Bot b, Cuidador.Fase f) {
		this.plan = "comer";
		// sentado en el banco o en la cama (también en la siesta), sin cogerlo; si no, en brazos, de frente
		boolean enSuSitio = b.asiento() != null && (f == Cuidador.Fase.DENTRO || f == Cuidador.Fase.DORMIR || this.bebe(b).siesta);
		this.pasos.add(this.irJunto(b, "va a darle de comer a " + b.nombre));
		if (!enSuSitio) {
			this.pasos.add(this.coger(b, DER, true, "coge a " + b.nombre + " para darle el biberón"));
		}
		this.pasos.add(this.biberon(b));
		this.pasos.add(this.hecho(() -> b.acariciar("tronco", "ambos", 50), "le da palmaditas en la espalda a " + b.nombre, b));
		this.pasos.add(this.esperar(50, "le da palmaditas en la espalda a " + b.nombre, b));
		if (!enSuSitio) {
			this.devolver(b, f);
		}
	}

	private void devolver(Bot b, Cuidador.Fase f) {
		Sitio s = this.sitio(b, f);
		this.pasos.add(this.ir(s.madre(), s.yawMadre(), "lleva a " + b.nombre + " " + s.nombre(), b));
		this.pasos.add(this.dejar(b, s, "deja a " + b.nombre + " " + s.nombre()));
	}

	private void planSiesta(Bot b) {
		this.plan = "siesta";
		Sitio s = this.cama(this.k(b));
		CerebroMod.LOG.info("Madre: {} tiene sueño (cansancio {}); lo lleva a dormir la siesta", b.nombre,
			String.format(Locale.ROOT, "%.2f", b.cansancio));
		this.pasos.add(this.irJunto(b, "va a por " + b.nombre + " que tiene sueño"));
		this.pasos.add(this.coger(b, DER, true, "coge a " + b.nombre + " para la siesta"));
		this.pasos.add(this.ir(s.madre(), s.yawMadre(), "lleva a " + b.nombre + " a dormir la siesta", b));
		this.pasos.add(this.dejar(b, s, "acuesta a " + b.nombre));
		this.pasos.add(this.hecho(() -> {
			Bebe e = this.bebe(b);
			e.siesta = true;
			e.siestaDesde = this.tic;
		}, "acuesta a " + b.nombre, b));
		this.pasos.add(this.cancion(NANA, 7, 0.45F, false, "le canta una nana a " + b.nombre, b));
		this.pasos.add(this.hecho(() -> b.acariciar("mejilla", this.k(b) == 0 ? "I" : "D", 60), "le acaricia la mejilla a " + b.nombre, b));
		this.pasos.add(this.esperar(60, "le acaricia la mejilla a " + b.nombre, b));
	}

	private void planConsolar(Bot b) {
		this.plan = "consolar";
		this.aupados++;
		CerebroMod.LOG.info("Madre: {} sigue llorando; lo coge en brazos para mecerlo", b.nombre);
		this.pasos.add(this.irJunto(b, "va a consolar a " + b.nombre));
		this.pasos.add(this.coger(b, DER, true, "coge en brazos a " + b.nombre + " que llora"));
		this.pasos.add(new Paso("mece a " + b.nombre + " en brazos", b) {
			int calma;

			@Override
			boolean hacer() {
				Madre.this.mecerHasta = Madre.this.tic + 5;
				Madre.this.mirarA(cabezaDe(b), 5);
				if (this.n % 60 == 0) {
					b.acariciar("tronco", "ambos", 60);
					if (this.n % 120 == 0) {
						Madre.this.decir(Madre.this.tic + 3, 3, 0.9, -0.15, 0.5F);
					}
				}
				this.calma = b.voz() < 0.08 ? this.calma + 1 : 0;
				return (this.calma > 60 && this.n > 120) || this.n > 400 || Madre.this.brazoDe(b) < 0;
			}
		});
		this.devolver(b, this.fase);
	}

	private boolean llueveEn(Bot b) {
		return b.jugador != null && this.nivel.isRainingAt(BlockPos.containing(b.jugador.getX(), b.jugador.getY() + 2.0, b.jugador.getZ()));
	}

	/** Mojado (y ya a cubierto): le quita el jersey si lo lleva y lo seca con una toalla, frotando despacio de arriba abajo. */
	private void planSecar(Bot b) {
		this.plan = "secar";
		CerebroMod.LOG.info("Madre: {} está mojado ({}); lo seca con una toalla", b.nombre, String.format(Locale.ROOT, "%.2f", b.mojado));
		this.pasos.add(this.irJunto(b, "va a secar a " + b.nombre));
		this.pasos.add(new Paso("seca a " + b.nombre + " con una toalla", b) {
			@Override
			boolean hacer() {
				if (b.jugador == null || horiz(Madre.this.pos, b.jugador.position()) > 1.6) {
					Madre.this.manoDer = ItemStack.EMPTY;
					return true;
				}
				if (this.n == 0) {
					Madre.this.manoDer = TOALLA;
					b.ropa = 0.0;                                   // el jersey mojado fuera
					Madre.this.decir(Madre.this.tic + 4, 3, 0.95, -0.1, 0.6F);
				}
				b.mojado = Math.max(0.0, b.mojado - 0.006);         // de empapado a seco en unos 8 s
				if (this.n % 30 == 0) {
					String[] s = SECAR[(this.n / 30) % SECAR.length];
					b.acariciar(s[0], s[1], 30);
				}
				Madre.this.mirarA(cabezaDe(b), 5);
				if (b.mojado <= 0.02 || this.n >= 400) {
					Madre.this.manoDer = ItemStack.EMPTY;
					return true;
				}
				return false;
			}
		});
	}

	/**
	 * Se ha quedado frío: lo coge en brazos de frente, piel con piel, y lo tiene junto al fuego,
	 * meciéndolo despacio, hasta que pasa de 36,3 °C (como mucho un minuto).  El contacto piel con piel
	 * es lo que se recomienda para calentar a un recién nacido frío (el «método canguro», OMS).
	 */
	private void planAbrigar(Bot b, Cuidador.Fase f) {
		this.plan = "abrigar";
		this.bebe(b).ultimoAbrigo = this.tic;
		CerebroMod.LOG.info("Madre: {} está frío ({} °C); lo calienta en brazos junto al fuego", b.nombre,
			String.format(Locale.ROOT, "%.1f", b.temperatura));
		Sitio fuego = this.banco(1);
		this.pasos.add(this.irJunto(b, "va a por " + b.nombre + " que tiene frío"));
		this.pasos.add(this.coger(b, DER, true, "coge a " + b.nombre + " para calentarlo"));
		this.pasos.add(this.ir(fuego.madre(), fuego.yawMadre(), "lleva a " + b.nombre + " junto al fuego", b));
		this.pasos.add(new Paso("calienta a " + b.nombre + " en brazos junto al fuego", b) {
			@Override
			boolean hacer() {
				Madre.this.mecerHasta = Madre.this.tic + 5;
				Madre.this.mirarA(cabezaDe(b), 5);
				if (this.n % 80 == 0) {
					b.acariciar("tronco", "ambos", 80);
					if (this.n % 240 == 0) {
						Madre.this.decir(Madre.this.tic + 3, 3, 0.9, -0.15, 0.5F);
					}
				}
				boolean fin = b.temperatura >= 36.3 || this.n >= 1200 || Madre.this.brazoDe(b) < 0;
				if (fin) {
					CerebroMod.LOG.info("Madre: {} ya está a {} °C", b.nombre, String.format(Locale.ROOT, "%.1f", b.temperatura));
				}
				return fin;
			}
		});
		this.devolver(b, f);
	}

	/** Le pone (o le quita) el jersey de lana: el abrigo de más que retiene el calor del tronco y las piernas. */
	private void planJersey(Bot b, boolean poner) {
		this.plan = "jersey";
		this.bebe(b).ultimoJersey = this.tic;
		CerebroMod.LOG.info("Madre: {} tiene {} ({} °C); le {} el jersey de lana", b.nombre, poner ? "frío" : "calor",
			String.format(Locale.ROOT, "%.1f", b.temperatura), poner ? "pone" : "quita");
		this.pasos.add(this.irJunto(b, "va a " + (poner ? "abrigar" : "quitarle el jersey") + " a " + b.nombre));
		this.pasos.add(new Paso((poner ? "le pone el jersey a " : "le quita el jersey a ") + b.nombre, b) {
			@Override
			boolean hacer() {
				if (b.jugador == null || horiz(Madre.this.pos, b.jugador.position()) > 1.6) {
					Madre.this.manoDer = ItemStack.EMPTY;
					return true;
				}
				Madre.this.manoDer = JERSEY;
				Madre.this.mirarA(cabezaDe(b), 5);
				if (this.n == 0) {
					b.acariciar("brazo", "I", 30);
					b.acariciar("brazo", "D", 30);
					Madre.this.decir(Madre.this.tic + 4, 2, 1.0, 0.1, 0.6F);
				}
				if (this.n == 30) {
					b.acariciar("tronco", "ambos", 30);
					b.ropa = poner ? ABRIGO_JERSEY : 0.0;
				}
				if (this.n >= 60) {
					Madre.this.manoDer = ItemStack.EMPTY;
					return true;
				}
				return false;
			}
		});
	}

	private void planNana(List<Bot> l) {
		this.plan = "nana";
		this.nanaPendiente = false;
		this.nanas++;
		Sitio c0 = this.cama(0);
		this.pasos.add(this.ir(c0.madre(), c0.yawMadre(), "se acerca a la cama", null));
		this.pasos.add(this.cancion(NANA, 7, 0.45F, false, "les canta una nana", null));
		this.pasos.add(this.hecho(() -> {
			for (Bot b : l) {
				b.acariciar("mejilla", this.k(b) == 0 ? "I" : "D", 60);
			}
		}, "les acaricia la mejilla", null));
		this.pasos.add(this.esperar(60, "les acaricia la mejilla", null));
	}

	private void planCena(List<Bot> l) {
		this.plan = "cena";
		this.cenaPendiente = false;
		Sitio b0 = this.banco(0);
		this.pasos.add(this.ir(b0.madre(), b0.yawMadre(), "se pone con ellos junto al fuego", null));
		this.pasos.add(this.hecho(() -> {
			for (Bot b : l) {
				b.acariciar("brazo", this.k(b) == 0 ? "I" : "D", 80);
			}
		}, "les acaricia junto al fuego", null));
		this.pasos.add(this.cancion(NANA, 6, 0.4F, false, "les canta bajito junto al fuego", null));
	}

	// ===================================================================== el paseo

	private void planPaseo(List<Bot> l) {
		this.plan = "paseo";
		this.paseoPendiente = false;
		boolean[] ocupado = {this.brazos[IZQ] != null, this.brazos[DER] != null};
		int lleva = (ocupado[IZQ] ? 1 : 0) + (ocupado[DER] ? 1 : 0);
		for (Bot b : l) {
			if (this.brazoDe(b) >= 0 || !b.conectado()) {
				continue;
			}
			int brazo = this.brazoLibre(ocupado);
			if (brazo < 0) {
				break;
			}
			ocupado[brazo] = true;
			lleva++;
			this.pasos.add(this.irJunto(b, "va a por " + b.nombre + " para el paseo"));
			this.pasos.add(this.coger(b, brazo, false, "coge a " + b.nombre + " para el paseo"));
		}
		Config.Casa c = this.bots.cfg.casa;
		Vec3 salida = new Vec3(c.x + 4.5, c.y + 1, c.z + 13.4);
		List<Vec3> ruta = this.rutaPaseo(salida);
		double largo = 0.0;
		Vec3 a = salida;
		this.pasos.add(this.ir(salida, Float.NaN, "sale de paseo con ellos", null));
		for (Vec3 p : ruta) {
			largo += horiz(a, p);
			a = p;
			this.pasos.add(this.ir(p, Float.NaN, "de paseo con ellos", null));
			this.pasos.add(this.parada());
		}
		largo += horiz(a, salida);
		this.pasos.add(this.ir(salida, Float.NaN, "vuelve del paseo", null));
		this.paseos++;
		CerebroMod.LOG.info("Madre: sale de paseo con {} ({} paradas{}, {} m)", lleva == 2 ? "los dos" : lleva == 1 ? "un bebé" : "nadie",
			ruta.size(), ruta.size() == 4 ? ": la vuelta al patio" : "", String.format(Locale.ROOT, "%.0f", largo));   // siempre 2 o más
	}

	/** Se para, busca algo que enseñarles (un animal, una flor, agua) y se vuelve hacia ello. */
	private Paso parada() {
		int dura = 100 + this.azar.nextInt(60);
		return new Paso("se para a enseñarles algo", null) {
			Vec3 interes;

			@Override
			boolean hacer() {
				if (this.n == 0) {
					this.interes = Madre.this.algoInteresante();
					if (this.interes != null) {
						Madre.this.decir(Madre.this.tic + 10, 2, 1.0, 0.35, 0.9F);         // «¡mira!»
					}
				}
				if (this.interes != null) {
					Madre.this.girarHacia(yawHacia(Madre.this.pos, this.interes));
					Madre.this.mirarA(this.interes, 5);
				}
				return this.n >= dura;
			}
		};
	}

	private Vec3 algoInteresante() {
		AABB zona = new AABB(this.pos.x - 12, this.pos.y - 4, this.pos.z - 12, this.pos.x + 12, this.pos.y + 6, this.pos.z + 12);
		Entity mejor = null;
		double d2 = Double.MAX_VALUE;
		for (Entity e : this.nivel.getEntities((Entity) null, zona, e -> e instanceof LivingEntity && !(e instanceof Player) && e.isAlive())) {
			double d = e.distanceToSqr(this.pos);
			if (d < d2) {
				d2 = d;
				mejor = e;
			}
		}
		if (mejor != null) {
			return mejor.position().add(0.0, mejor.getBbHeight() * 0.6, 0.0);
		}
		BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
		BlockPos cerca = null;
		double dmin = Double.MAX_VALUE;
		int x0 = Mth.floor(this.pos.x), y0 = Mth.floor(this.pos.y), z0 = Mth.floor(this.pos.z);
		for (int dx = -6; dx <= 6; dx++) {
			for (int dz = -6; dz <= 6; dz++) {
				for (int dy = -1; dy <= 1; dy++) {
					m.set(x0 + dx, y0 + dy, z0 + dz);
					BlockState s = this.nivel.getBlockState(m);
					if (s.is(BlockTags.FLOWERS) || s.getFluidState().is(FluidTags.WATER)) {
						double d = dx * dx + dz * dz + dy * dy;
						if (d < dmin && d > 2) {
							dmin = d;
							cerca = m.immutable();
						}
					}
				}
			}
		}
		return cerca == null ? null : Vec3.atCenterOf(cerca);
	}

	/** Tres paradas a 6-12 m de la casa, por donde se pueda andar; si no hay, una vuelta por el patio. */
	private List<Vec3> rutaPaseo(Vec3 salida) {
		Config.Casa c = this.bots.cfg.casa;
		double cx = c.x + 4.5, cz = c.z + 10.0;
		List<Vec3> r = new ArrayList<>();
		Vec3 actual = salida;
		double ang0 = this.azar.nextDouble() * 2.0 * Math.PI;
		for (int i = 0; i < 3; i++) {
			Vec3 elegido = null;
			for (int intento = 0; intento < 30 && elegido == null; intento++) {
				double ang = ang0 + i * 2.0 * Math.PI / 3.0 + (this.azar.nextDouble() - 0.5);
				double rad = 6.0 + this.azar.nextDouble() * 6.0;
				double x = cx + rad * Math.cos(ang), z = cz + rad * Math.sin(ang);
				if (x > c.x - 1.5 && x < c.x + 9.5 && z > c.z - 1.5 && z < c.z + 7.5) {
					continue;                                       // la casa
				}
				int y = this.nivel.getHeight(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, Mth.floor(x), Mth.floor(z));
				BlockPos debajo = new BlockPos(Mth.floor(x), y - 1, Mth.floor(z));
				if (this.nivel.getBlockState(debajo).is(BlockTags.LOGS) || !this.nivel.getFluidState(debajo).isEmpty()
					|| Math.abs(y - (c.y + 1)) > 4) {
					continue;
				}
				Vec3 p = new Vec3(x, y, z);
				if (this.transitable(actual, p)) {
					elegido = p;
				}
			}
			if (elegido == null) {
				break;
			}
			r.add(elegido);
			actual = elegido;
		}
		if (r.size() < 2 || !this.transitable(actual, salida)) {     // con una parada el paseo se queda en nada
			r.clear();
			r.add(new Vec3(c.x - 0.4, c.y + 1, c.z + 13.4));
			r.add(new Vec3(c.x - 0.4, c.y + 1, c.z + 7.6));
			r.add(new Vec3(c.x + 9.4, c.y + 1, c.z + 7.6));
			r.add(new Vec3(c.x + 9.4, c.y + 1, c.z + 13.4));
		}
		return r;
	}

	/** ¿Se puede ir andando en línea recta de a a b?  Suelo firme, sin agua, escalones de un bloque y sitio para ella y los bebés. */
	private boolean transitable(Vec3 a, Vec3 b) {
		double d = horiz(a, b);
		int n = (int) Math.ceil(d / 0.3);
		double y = a.y;
		for (int i = 1; i <= n; i++) {
			double x = a.x + (b.x - a.x) * i / n, z = a.z + (b.z - a.z) * i / n;
			double s = this.suelo(x, y, z);
			if (Double.isNaN(s) || Math.abs(s - y) > 1.05) {
				return false;
			}
			BlockPos bp = BlockPos.containing(x, s + 0.1, z);
			if (!this.nivel.getFluidState(bp).isEmpty() || !this.nivel.getFluidState(bp.below()).isEmpty()) {
				return false;
			}
			// sitio para ella y, por encima de un escalón, para los dos que lleva a los lados (sus caras, a 55 cm de su eje)
			if (!this.nivel.noCollision(new AABB(x - 0.3, s + 0.05, z - 0.3, x + 0.3, s + 1.9, z + 0.3))
				|| !this.nivel.noCollision(new AABB(x - 0.6, s + 1.05, z - 0.6, x + 0.6, s + 2.1, z + 0.6))) {
				return false;
			}
			y = s;
		}
		return true;
	}

	// ===================================================================== los juegos de la tarde

	private void planJuego(List<Bot> l) {
		this.plan = "juego";
		this.interrumpible = true;
		// Primero los juguetes, que son medio minuto y un minuto al día: la tarde no siempre da para los seis juegos (un
		// día se quedó sin móvil y el siguiente sin sonajero).  El sonajero, un día a cada uno; el móvil, a los dos.
		// Después, los otros cuatro por turnos y a uno cada vez: los que no caben siguen al día siguiente, y en cada vuelta
		// el reparto se invierte, para que el juego que en una vuelta es de uno en la siguiente sea del otro.  (Al
		// principio, con seis juegos y dos bebés, ir alternando sin más le dio a Ana nueve días seguidos el cucú-tras, la
		// canción y el sonajero, y a Beto el juguete y el masaje.)
		long dia = Math.floorDiv(this.bots.server.overworld().getOverworldClockTime(), 24000L);
		int juego, quien;
		if (!this.sonajeroHecho) {
			juego = 4;
			quien = (int) Math.floorMod(dia + 1, (long) l.size());
		} else if (!this.movilHecho) {
			juego = 5;
			quien = 0;
		} else {
			juego = this.turnoJuego % 4;
			quien = Math.floorMod(juego + this.turnoJuego / 4, l.size());
		}
		Bot b = l.get(quien);
		if (!b.conectado()) {
			b = l.stream().filter(Bot::conectado).findFirst().orElse(null);     // si a quien le toca no está, con el otro
			if (b == null) {
				return;
			}
		}
		if (juego < 4) {
			this.turnoJuego++;
		}
		this.juegos++;
		CerebroMod.LOG.info("Madre: {}", String.format(JUEGOS[juego], juego == 5 ? "los dos" : b.nombre));
		switch (juego) {
			case 0 -> {
				this.pasos.add(this.irJunto(b, "va a jugar con " + b.nombre));
				this.pasos.add(this.coger(b, DER, true, "coge a " + b.nombre + " para jugar"));
				this.pasos.add(this.cucu(b));
				this.devolver(b, this.fase);
			}
			case 1 -> {
				// mirando afuera, para que el juguete quede delante de sus ojos (y no entre su cara y la de ella)
				this.pasos.add(this.irJunto(b, "va a jugar con " + b.nombre));
				this.pasos.add(this.coger(b, DER, false, "coge a " + b.nombre + " para jugar"));
				this.pasos.add(this.juguete(b));
				this.devolver(b, this.fase);
			}
			case 2 -> {
				this.pasos.add(this.irJunto(b, "va a jugar con " + b.nombre));
				this.pasos.add(this.coger(b, DER, true, "coge a " + b.nombre + " para jugar"));
				this.pasos.add(this.cancionBotar(b));
				this.devolver(b, this.fase);
			}
			case 3 -> {
				this.pasos.add(this.irJunto(b, "va a darle un masaje a " + b.nombre));
				this.pasos.add(this.masaje(b));
			}
			case 4 -> {
				this.plan = "sonajero";
				this.planSonajero(b);
			}
			default -> {
				this.plan = "movil";
				this.planMovil(l);
			}
		}
		this.pasos.add(this.hecho(() -> this.ultimoJuego = this.tic, "descansa un poco", null));
	}

	/** Cucú-tras: cuatro veces se tapa la cara y, al destaparse, «¡cu-cú!»; la última tarda un poco más y acaba en cosquillas. */
	private Paso cucu(Bot b) {
		return new Paso("juega al cucú-tras con " + b.nombre, b) {
			@Override
			boolean hacer() {
				int ronda = this.n / 75, k = this.n % 75;
				int tapa = ronda == 3 ? 45 : 30;
				if (ronda >= 4 || Madre.this.brazoDe(b) < 0) {
					Madre.this.tapada = false;
					return true;
				}
				Madre.this.mirarA(cabezaDe(b), 10);
				if (k == 0) {
					Madre.this.tapada = true;
					Madre.this.decir(Madre.this.tic + 2, 3, 0.95, -0.1, 0.5F);          // «¿dónde está mamá?»
				}
				if (k == tapa) {
					Madre.this.tapada = false;
					Madre.this.decir(Madre.this.tic, 2, 1.0, 0.35, 1.0F);                // «¡cu-cú!»
					if (ronda == 3) {
						b.acariciar("tronco", "ambos", 40);
					}
				}
				return false;
			}
		};
	}

	/** Un juguete a 30 cm de sus ojos que va y viene despacio de un lado a otro, y suena al llegar a cada lado. */
	private Paso juguete(Bot b) {
		ItemStack[] juguetes = {new ItemStack(Items.SNOWBALL), new ItemStack(Items.INK_SAC), new ItemStack(Items.SUNFLOWER),
			new ItemStack(Items.FEATHER)};
		ItemStack j = juguetes[this.azar.nextInt(juguetes.length)];
		return new Paso("le enseña un juguete a " + b.nombre, b) {
			@Override
			boolean hacer() {
				if (this.n >= 320 || b.jugador == null || Madre.this.brazoDe(b) < 0) {
					Madre.this.bots.juguetes.ocultar();
					return true;
				}
				if (this.n == 0) {
					Madre.this.decir(Madre.this.tic + 2, 2, 1.0, 0.3, 0.9F);
				}
				Vec3 o = b.jugador.position();
				Vector3d p = new Vector3d(b.cin.ojos).add(o.x, o.y, o.z).fma(0.30, b.cin.adelante)
					.fma(0.20 * Math.sin(2.0 * Math.PI * this.n / 80.0), b.cin.izquierda).add(0.0, 0.03 * Math.sin(2.0 * Math.PI * this.n / 40.0), 0.0);
				Madre.this.bots.juguetes.mostrar(Madre.this.nivel, j, p);
				Madre.this.mirarA(new Vec3(p.x, p.y, p.z), 5);
				if (this.n % 40 == 20) {
					CAMPANITA.en(Madre.this.nivel, p.x, p.y, p.z, 0.6F, (float) (0.8 + 0.4 * Madre.this.azar.nextDouble()));
				}
				return false;
			}
		};
	}

	/** Le canta la canción de jugar dos veces y, a cada nota, le da un saltito en brazos (el compás se siente en el cuerpo). */
	private Paso cancionBotar(Bot b) {
		return new Paso("le canta y le da saltitos a " + b.nombre, b) {
			int dura;

			@Override
			boolean hacer() {
				if (this.n == 0) {
					Madre.this.botar = true;
					int d1 = Madre.this.cantar(Madre.this.tic, JUEGO, 6, 0.8F, true);
					this.dura = d1 + 12 + Madre.this.cantar(Madre.this.tic + d1 + 12, JUEGO, 6, 0.8F, true);
				}
				Madre.this.mirarA(cabezaDe(b), 5);
				if (this.n >= this.dura + 6 || Madre.this.brazoDe(b) < 0) {
					Madre.this.botar = false;
					return true;
				}
				return false;
			}
		};
	}

	/** Un masaje: caricias lentas por los brazos, la espalda, las mejillas y las piernas, hablándole bajito. */
	private Paso masaje(Bot b) {
		return new Paso("le da un masaje a " + b.nombre, b) {
			@Override
			boolean hacer() {
				if (b.jugador == null || horiz(Madre.this.pos, b.jugador.position()) > 1.6) {
					return true;
				}
				int i = this.n / 60;
				if (i >= MASAJE.length) {
					return true;
				}
				if (this.n % 60 == 0) {
					b.acariciar(MASAJE[i][0], MASAJE[i][1], 60);
					Madre.this.caricias++;
					if (i % 2 == 0) {
						Madre.this.decir(Madre.this.tic + 5, 2, 0.95, -0.1, 0.45F);
					}
				}
				Madre.this.mirarA(cabezaDe(b), 5);
				return false;
			}
		};
	}

	/** Le pone el sonajero en la mano y lo mira jugar: cuando suena, lo celebra. */
	private void planSonajero(Bot b) {
		this.sonajeroHecho = true;
		this.pasos.add(this.irJunto(b, "va a darle el sonajero a " + b.nombre));
		this.pasos.add(this.hecho(() -> {
			if (b.dar(Juguetes.sonajero())) {
				this.decir(this.tic + 2, 2, 1.0, 0.3, 0.9F);
				CerebroMod.LOG.info("Madre: le da el sonajero a {}", b.nombre);
			}
		}, "le da el sonajero a " + b.nombre, b));
		this.pasos.add(new Paso("mira a " + b.nombre + " con el sonajero", b) {
			@Override
			boolean hacer() {
				if (!Juguetes.esSonajero(b.enMano(IZQ)) && !Juguetes.esSonajero(b.enMano(DER))) {
					return true;                                    // no se lo pudo dar (manos llenas) o lo ha soltado
				}
				long u = Madre.this.bots.juguetes.ultimoSonajero(b);
				if (Madre.this.tic - u < 3 && Madre.this.tic - Madre.this.ultimaAlabanza > 60) {
					Madre.this.decir(Madre.this.tic + 6, 2, 1.05, 0.3, 0.8F);
					Madre.this.ultimaAlabanza = Madre.this.tic;
				}
				Madre.this.mirarA(cabezaDe(b), 5);
				return this.n >= 600;
			}
		});
		this.pasos.add(this.hecho(() -> {
			b.quitarDeLasManos(Juguetes::esSonajero);
			this.bots.juguetes.recogerSonajeros(this.nivel, this.pos);
		}, "le quita el sonajero a " + b.nombre, b));
	}

	/** Los acuesta a los dos en la cama con la cinta del móvil atada al tobillo derecho, y los mira (sin hablar) un minuto. */
	private void planMovil(List<Bot> l) {
		this.movilHecho = true;
		boolean[] ocupado = {this.brazos[IZQ] != null, this.brazos[DER] != null};
		List<Bot> lleva = new ArrayList<>();
		for (Bot b : l) {
			int brazo = this.brazoLibre(ocupado);
			if (brazo < 0 || !b.conectado()) {
				continue;
			}
			ocupado[brazo] = true;
			lleva.add(b);
			this.pasos.add(this.irJunto(b, "va a por " + b.nombre));
			this.pasos.add(this.coger(b, brazo, false, "coge a " + b.nombre));
		}
		for (Bot b : lleva) {
			Sitio s = this.cama(this.k(b));
			this.pasos.add(this.ir(s.madre(), s.yawMadre(), "los lleva a la cuna del móvil", b));
			this.pasos.add(this.dejar(b, s, "acuesta a " + b.nombre + " bajo el móvil"));
		}
		this.pasos.add(this.hecho(() -> {
			for (Bot b : lleva) {
				this.bots.juguetes.atar(b, true);
				// en la cuna, sin el jersey: es un minuto en el que no se lo puede quitar, y tapado en la cama con el
				// jersey Beto llegó dos veces a 38 °C (no abrigar de más a un bebé que duerme o está acostado)
				if (b.ropa > 0.0) {
					b.ropa = 0.0;
					b.acariciar("tronco", "ambos", 30);
					this.bebe(b).ultimoJersey = this.tic;
					CerebroMod.LOG.info("Madre: le quita el jersey a {} para dejarlo en la cuna", b.nombre);
				}
			}
			this.decir(this.tic + 4, 3, 1.0, 0.3, 0.8F);
			CerebroMod.LOG.info("Madre: les ata la cinta del móvil al tobillo derecho");
		}, "les ata la cinta del móvil", null));
		this.pasos.add(new Paso("los mira jugar con el móvil", null) {
			@Override
			boolean hacer() {
				if (!lleva.isEmpty() && lleva.get(0).jugador != null) {
					Madre.this.mirarA(cabezaDe(lleva.get(0)), 5);
				}
				return this.n >= 1200;
			}
		});
		this.pasos.add(this.hecho(() -> {
			for (Bot b : lleva) {
				this.bots.juguetes.atar(b, false);
			}
		}, "les quita la cinta del móvil", null));
	}

	// ===================================================================== estar quieta

	private void planQuieta(Cuidador.Fase f) {
		this.plan = "quieta";
		this.interrumpible = true;
		Config.Casa c = this.bots.cfg.casa;
		Vec3 sitio;
		float y;
		boolean sentarse = false, suelo = false;
		String texto;
		if (this.refugio && fuera(f)) {
			f = Cuidador.Fase.DENTRO;                       // llueve: con ellos, junto al fuego
		}
		switch (f) {
			case MANANA -> {
				// al otro lado de las mesas, de cara a ellos: la ven mientras aprenden
				sitio = new Vec3(c.x + 5.0, c.y + 1, c.z + 10.9);
				y = 180.0F;
				texto = "los mira aprender";
			}
			case NOCHE -> {
				Bot.Asiento a = Bot.asientoEn(this.nivel, new BlockPos(c.sillas[0][0], c.sillas[0][1], c.sillas[0][2]), 0.0F);
				sitio = a != null ? a.punto() : this.banco(0).madre();
				y = a != null ? a.yaw() : 180.0F;
				sentarse = a != null;
				texto = "espera dentro junto al fuego";
			}
			case DENTRO -> {
				sitio = this.banco(0).madre().add(0.5, 0.0, 0.0);
				y = 180.0F;
				texto = "está con ellos junto al fuego";
			}
			case DORMIR -> {
				sitio = new Vec3(c.x + 4.5, c.y + 1, c.z + 1.8);
				y = 90.0F;
				sentarse = true;
				suelo = true;
				texto = "los vela mientras duermen";
			}
			case AMANECER -> {
				sitio = this.cama(0).madre();
				y = 90.0F;
				texto = "junto a la cama";
			}
			default -> {
				sitio = new Vec3(c.x + 4.5, c.y + 1, c.z + 12.8);
				y = 180.0F;
				texto = "los mira";
			}
		}
		if (this.asiento != null && (!sentarse || horiz(this.asiento, sitio) > 0.3)) {
			this.levantarse();
		}
		if (this.asiento == null) {
			// para sentarse en el banco se pone delante de él y luego se sienta
			Vec3 a = sentarse && !suelo ? new Vec3(sitio.x, c.y + 1, sitio.z + 0.85) : sitio;
			if (horiz(this.pos, a) > 0.2) {
				this.pasos.add(this.ir(a, y, texto, null));
			}
			if (sentarse) {
				boolean enSuelo = suelo;
				this.pasos.add(this.hecho(() -> this.sentarse(sitio, y, enSuelo), texto, null));
			}
		}
		this.pasos.add(this.esperar(40, texto, null));
	}

	private void sentarse(Vec3 punto, float y, boolean suelo) {
		this.asiento = punto;
		this.enElSuelo = suelo;
		this.pos = punto;
		this.yaw = y;
	}

	private void levantarse() {
		if (this.asiento == null) {
			return;
		}
		Config.Casa c = this.bots.cfg.casa;
		if (!this.enElSuelo) {
			Vec3 f = adelante(this.yaw);
			this.pos = new Vec3(this.asiento.x + 0.7 * f.x, c.y + 1, this.asiento.z + 0.7 * f.z);
		}
		this.asiento = null;
		this.enElSuelo = false;
	}

	// ===================================================================== los pasos

	private Paso esperar(int ticks, String que, Bot con) {
		return new Paso(que, con) {
			@Override
			boolean hacer() {
				return this.n >= ticks;
			}
		};
	}

	private Paso hecho(Runnable r, String que, Bot con) {
		return new Paso(que, con) {
			@Override
			boolean hacer() {
				r.run();
				return true;
			}
		};
	}

	private Paso cancion(int[][] m, int pulso, float vol, boolean golpes, String que, Bot con) {
		return new Paso(que, con) {
			int dura;

			@Override
			boolean hacer() {
				if (this.n == 0) {
					this.dura = Madre.this.cantar(Madre.this.tic, m, pulso, vol, golpes);
				}
				Madre.this.mirarA(con != null && con.jugador != null ? cabezaDe(con) : Madre.this.aLosBebes(), 5);
				return this.n >= this.dura + 10;
			}
		};
	}

	/** Anda por una ruta (por la puerta si hace falta) hasta `destino` y se vuelve hacia `yawFinal` (NaN: da igual). */
	private Paso ir(Vec3 destino, float yawFinal, String que, Bot con) {
		return new Paso(que, con) {
			Camino c;

			@Override
			boolean hacer() {
				if (this.c == null) {
					this.c = new Camino(Madre.this.ruta(Madre.this.pos, destino));
				}
				if (!this.c.andar()) {
					return false;
				}
				return Float.isNaN(yawFinal) || Madre.this.girarHacia(yawFinal);
			}
		};
	}

	/** Va junto a un bebé (junto a la cama, delante del banco o a 65 cm de él), aunque se mueva. */
	private Paso irJunto(Bot b, String que) {
		return new Paso(que, b) {
			Camino c;
			Vec3 objetivo, bebeEn;

			@Override
			boolean hacer() {
				if (b.jugador == null || b.jugador.isDeadOrDying() || Madre.this.brazoDe(b) >= 0) {
					return true;
				}
				// el sitio junto a él se elige al salir y otra vez solo si él se mueve más de 30 cm
				Vec3 p = b.jugador.position();
				if (this.c == null || horiz(this.bebeEn, p) > 0.3) {
					this.objetivo = Madre.this.junto(b);
					this.bebeEn = p;
					this.c = new Camino(Madre.this.ruta(Madre.this.pos, this.objetivo));
				}
				if (horiz(Madre.this.pos, this.objetivo) < 0.15) {
					Madre.this.mirarA(cabezaDe(b), 40);
					return true;
				}
				return this.c.andar();
			}
		};
	}

	/** Lo coge en brazos: en el brazo `brazo`, mirando afuera o (si va solo) de frente a ella. */
	private Paso coger(Bot b, int brazo, boolean frente, String que) {
		return new Paso(que, b) {
			@Override
			boolean hacer() {
				if (Madre.this.brazos[brazo] == b) {
					return Madre.this.llegada[brazo] >= 1.0;
				}
				if (b.jugador == null || b.jugador.isDeadOrDying() || Madre.this.brazos[brazo] != null || Madre.this.brazoDe(b) >= 0) {
					return true;
				}
				if (horiz(Madre.this.pos, b.jugador.position()) > 2.0) {
					Madre.this.avanzarHacia(b.jugador.position());
					return this.n > 300;
				}
				Vec3 antes = b.jugador.position();
				if (!b.cogerEnBrazos(Madre.this)) {
					return true;
				}
				Madre.this.levantarse();
				Madre.this.brazos[brazo] = b;
				Madre.this.llegada[brazo] = 0.0;
				Madre.this.desde[brazo] = antes;
				// lo sube despacio: medio metro por segundo de media (un tirón haría volar sus manos)
				double recorrido = horiz(antes, Madre.this.pos) + Math.abs(antes.y - Madre.this.pos.y - 0.15);
				Madre.this.ritmoLlegada[brazo] = Math.min(0.1, 0.025 / Math.max(0.05, recorrido));
				Madre.this.deFrente = frente && Madre.this.brazos[1 - brazo] == null;
				Madre.this.lado[brazo] = Madre.this.deFrente ? 0.0 : 0.30;
				b.acariciar("tronco", "ambos", 30);
				Madre.this.decir(Madre.this.tic + 4, 2, 1.0, 0.15, 0.7F);
				Madre.this.llevadas++;
				return false;
			}
		};
	}

	/** Lo deja en su sitio: de pie, sentado en el banco o tumbado en la cama. */
	private Paso dejar(Bot b, Sitio s, String que) {
		return new Paso(que, b) {
			@Override
			boolean hacer() {
				if (Madre.this.brazoDe(b) < 0) {
					return true;
				}
				Madre.this.soltar(b);
				Madre.this.poner(b, s);
				b.acariciar(s.tipo() == Tipo.CAMA ? "mejilla" : "brazo", Madre.this.k(b) == 0 ? "I" : "D", 40);
				return true;
			}
		};
	}

	/** El biberón a los labios (dos segundos cada vez) hasta que traga dos veces, se sacia o pasan 20 s. */
	private Paso biberon(Bot b) {
		// hasta que se sacia o deja de tragar (12 s sin un trago: no quiere más), como mucho un minuto
		return new Paso("le da el biberón a " + b.nombre, b) {
			int antes, ultimo, desdeTrago;
			double hambreAntes;

			@Override
			boolean hacer() {
				if (this.n == 0) {
					this.antes = this.ultimo = b.tragos;
					this.hambreAntes = b.hambre;
					Madre.this.manoDer = Tablas.biberon();
					Madre.this.decir(Madre.this.tic + 2, 2, 1.1, -0.2, 0.7F);
				}
				Madre.this.mirarA(cabezaDe(b), 5);
				if (this.n % 40 == 0) {
					b.alimentar(Tablas.biberon());
				}
				if (b.tragos != this.ultimo) {
					this.ultimo = b.tragos;
					this.desdeTrago = this.n;
				}
				int tragos = b.tragos - this.antes;
				if (b.hambre < 0.15 || this.n - this.desdeTrago > 240 || this.n >= 1200 || b.jugador == null) {
					Madre.this.manoDer = ItemStack.EMPTY;
					Madre.this.bebe(b).ultimaComida = Madre.this.tic;
					Madre.this.tomas++;
					CerebroMod.LOG.info("Madre: da el biberón a {} ({} tragos en {} s; hambre de {} a {})", b.nombre, tragos, this.n / 20,
						String.format(Locale.ROOT, "%.2f", this.hambreAntes), String.format(Locale.ROOT, "%.2f", b.hambre));
					return true;
				}
				return false;
			}
		};
	}

	// ===================================================================== sitios

	private Sitio sitio(Bot b, Cuidador.Fase f) {
		Config.Casa c = this.bots.cfg.casa;
		int k = this.k(b);
		if (this.refugio && fuera(f)) {
			return this.banco(k);                       // llueve: en el banco, junto al fuego
		}
		return switch (f) {
			case MANANA, AMANECER -> this.pie(c.patio[k], "a su mesa");
			case PASEO, TARDE, ATARDECER, NOCHE -> this.pie(c.juego[k], "al patio");
			case DENTRO -> this.banco(k);
			case DORMIR -> this.cama(k);
		};
	}

	/** De pie en un sitio del patio; ella, 70 cm detrás. */
	private Sitio pie(double[] s, String nombre) {
		Vec3 p = new Vec3(s[0], s[1], s[2]);
		float y = (float) s[3];
		return new Sitio(Tipo.PIE, p, y, p.subtract(adelante(y).scale(0.7)), y, nombre);
	}

	/** Sentado en su escalón del banco (mira al sur); ella, delante, mirando al banco. */
	private Sitio banco(int k) {
		Config.Casa c = this.bots.cfg.casa;
		int[] s = c.sillas[k];
		return new Sitio(Tipo.BANCO, new Vec3(s[0] + 0.5, s[1] + 0.5, s[2] + 0.7), 0.0F, new Vec3(s[0] + 0.5, c.y + 1, s[2] + 1.55), 180.0F,
			"al banco junto al fuego");
	}

	/** Tumbado en su cama; ella, de pie al lado de la cama doble. */
	private Sitio cama(int k) {
		Config.Casa c = this.bots.cfg.casa;
		int[] s = c.camas[k];
		return new Sitio(Tipo.CAMA, new Vec3(s[0] + 0.5, s[1], s[2] + 0.5), 0.0F, new Vec3(c.x + 4.45, c.y + 1, c.z + 1.9), 90.0F, "a la cama");
	}

	private Vec3 camaCentro() {
		Config.Casa c = this.bots.cfg.casa;
		return new Vec3(c.x + 3.0, c.y + 1.8, c.z + 1.6);
	}

	private boolean enSitio(Bot b, Sitio s) {
		if (b.enBrazos() || b.jugador == null) {
			return false;
		}
		Bot.Asiento a = b.asiento();
		Vec3 p = b.jugador.position();
		return switch (s.tipo()) {
			case PIE -> a == null && horiz(p, s.punto()) < 0.7 && Math.abs(p.y - s.punto().y) < 1.2;
			case BANCO -> a != null && a.postura() == Cinematica.SENTADO && horiz(a.punto(), s.punto()) < 0.45;
			case CAMA -> a != null && a.postura() == Cinematica.TUMBADO && horiz(a.punto(), s.punto()) < 0.8;
		};
	}

	private void poner(Bot b, Sitio s) {
		Config.Casa c = this.bots.cfg.casa;
		switch (s.tipo()) {
			case PIE -> {
				b.traer(this.nivel, s.punto(), s.yaw());
				b.sujetar(s.yaw(), 20);
			}
			case BANCO -> Cuidador.sentarEnBanco(b, this.k(b), c, this.nivel);
			case CAMA -> Cuidador.acostarEnCama(b, this.k(b), c, this.nivel);
		}
	}

	private Vec3 junto(Bot b) {
		Bot.Asiento a = b.asiento();
		if (a != null && a.postura() == Cinematica.TUMBADO) {
			return this.cama(this.k(b)).madre();
		}
		Vec3 p = b.jugador.position();
		if (a != null && a.postura() == Cinematica.SENTADO && this.dentro(p)) {
			return this.banco(this.k(b)).madre();
		}
		// a 65 cm de él, del lado por el que llega ella, en un sitio libre (no encima de una mesa ni contra una pared)
		Config.Casa c = this.bots.cfg.casa;
		Vec3 mejor = null;
		double dmin = Double.MAX_VALUE;
		for (int i = 0; i < 12; i++) {
			double ang = i * Math.PI / 6.0;
			Vec3 q = new Vec3(p.x + 0.65 * Math.cos(ang), p.y, p.z + 0.65 * Math.sin(ang));
			boolean mesa = q.x > c.x + 3.7 && q.x < c.x + 6.3 && q.z > c.z + 8.7 && q.z < c.z + 10.3;
			if (mesa || !this.nivel.noCollision(new AABB(q.x - 0.3, q.y + 0.05, q.z - 0.3, q.x + 0.3, q.y + 1.9, q.z + 0.3))) {
				continue;
			}
			boolean otro = false;                               // tampoco encima del otro bebé
			for (Bot x : this.bots.lista()) {
				otro |= x != b && x.jugador != null && x.jugador.level() == this.nivel && horiz(x.jugador.position(), q) < 0.5;
			}
			if (otro) {
				continue;
			}
			double d = horiz(q, this.pos);
			if (d < dmin) {
				dmin = d;
				mejor = q;
			}
		}
		if (mejor != null) {
			return mejor;
		}
		Vec3 d = new Vec3(this.pos.x - p.x, 0.0, this.pos.z - p.z);
		if (d.lengthSqr() < 1e-4) {
			d = adelante(b.jugador.getYRot()).scale(-1.0);
		}
		d = d.normalize();
		return new Vec3(p.x + 0.65 * d.x, p.y, p.z + 0.65 * d.z);
	}

	/** Hacia dónde mira mientras canta a los dos: entre sus cabezas (si están cerca) o a la cama. */
	private Vec3 aLosBebes() {
		double x = 0.0, y = 0.0, z = 0.0;
		int n = 0;
		for (Bot b : this.bots.criados()) {
			if (b.jugador != null && b.jugador.level() == this.nivel && horiz(b.jugador.position(), this.pos) < 5.0) {
				Vec3 h = cabezaDe(b);
				x += h.x;
				y += h.y;
				z += h.z;
				n++;
			}
		}
		return n == 0 ? this.camaCentro() : new Vec3(x / n, y / n, z / n);
	}

	// ===================================================================== andar

	/** Un camino de puntos que va siguiendo. */
	private final class Camino {
		final List<Vec3> puntos;
		final int limite;
		int i, tics;

		Camino(List<Vec3> puntos) {
			this.puntos = puntos;
			double largo = 0.0;
			Vec3 a = Madre.this.pos;
			for (Vec3 q : puntos) {
				largo += horiz(a, q);
				a = q;
			}
			this.limite = (int) (largo / PASO_CARGADA * 2.0) + 100;
		}

		/**
		 * Un tic de andar; true al llegar al final.  Pisa cada punto (la puerta, con los bebés en brazos,
		 * deja 4 cm a cada lado).  Si tarda el doble de lo normal, salta allí (no se queda atascada).
		 */
		boolean andar() {
			while (this.i < this.puntos.size() && horiz(Madre.this.pos, this.puntos.get(this.i)) < 0.02) {
				this.i++;
			}
			if (this.i >= this.puntos.size()) {
				return true;
			}
			if (++this.tics > this.limite) {
				Madre.this.saltar(this.puntos.get(this.puntos.size() - 1));
				return true;
			}
			Madre.this.avanzarHacia(this.puntos.get(this.i));
			return false;
		}
	}

	/** De a a b, por la puerta si una está dentro de casa y la otra fuera, rodeando las mesas del patio. */
	private List<Vec3> ruta(Vec3 a, Vec3 b) {
		List<Vec3> r = new ArrayList<>();
		boolean da = this.dentro(a), db = this.dentro(b);
		Vec3 desde = a;
		if (da != db) {
			Vec3 p1 = da ? this.puertaDentro() : this.puertaFuera(), p2 = da ? this.puertaFuera() : this.puertaDentro();
			this.rodearMesas(desde, p1, r);
			r.add(p1);
			r.add(p2);
			desde = p2;
		}
		this.rodearMesas(desde, b, r);
		r.add(b);
		return this.rodearBebes(a, r);
	}

	/**
	 * Si el camino pasa por encima de un bebé que no lleva en brazos, lo rodea por un lado libre (con
	 * los que lleva a los lados hace falta más sitio).  No rodea al bebé al que va.
	 */
	private List<Vec3> rodearBebes(Vec3 a, List<Vec3> r) {
		double radio = this.cargada() ? 0.85 : 0.55;
		for (Bot x : this.bots.lista()) {
			if (x.jugador == null || x.jugador.level() != this.nivel || this.brazoDe(x) >= 0) {
				continue;
			}
			Vec3 o = x.jugador.position();
			List<Vec3> nueva = new ArrayList<>();
			Vec3 p = a;
			for (Vec3 q : r) {
				nueva.addAll(this.rodeo(p, q, o, radio, x));
				nueva.add(q);
				p = q;
			}
			r = nueva;
		}
		return r;
	}

	/**
	 * Si la recta de p a q pasa a menos de radio del bebé que está en o, dos puntos para rodearlo: a su
	 * altura del camino, a radio + 10 cm de él, por el lado contrario al suyo o, si ahí no hay sitio, por
	 * el otro.  Si no hay sitio por ninguno, nada (pasa por donde está).
	 */
	private List<Vec3> rodeo(Vec3 p, Vec3 q, Vec3 o, double radio, Bot bebe) {
		double ux = q.x - p.x, uz = q.z - p.z, l = Math.hypot(ux, uz);
		if (l < 1e-3 || horiz(q, o) < radio + 0.15) {
			return List.of();                                   // va a él
		}
		ux /= l;
		uz /= l;
		double t = (o.x - p.x) * ux + (o.z - p.z) * uz;        // a qué altura del camino está
		double lat = -(o.x - p.x) * uz + (o.z - p.z) * ux;     // y a qué distancia de la recta (con signo)
		if (t <= 0.0 || t >= l || Math.abs(lat) >= radio) {
			return List.of();
		}
		double d = radio + 0.1;
		int primero = lat >= 0.0 ? -1 : 1;
		for (int lado : new int[]{primero, -primero}) {
			double s = lat + lado * d;
			double t1 = Math.max(0.0, t - d), t2 = Math.min(l, t + d);
			Vec3 w1 = new Vec3(p.x + ux * t1 - uz * s, p.y, p.z + uz * t1 + ux * s);
			Vec3 w2 = new Vec3(p.x + ux * t2 - uz * s, q.y, p.z + uz * t2 + ux * s);
			if (this.libre(w1, bebe) && this.libre(w2, bebe)) {
				return List.of(w1, w2);
			}
		}
		return List.of();
	}

	/** ¿Cabe ella (y lo que lleva) en w, sin pisar las mesas ni a otro bebé? */
	private boolean libre(Vec3 w, Bot salvo) {
		Config.Casa c = this.bots.cfg.casa;
		double m = this.cargada() ? 0.7 : 0.3;
		if (w.x > c.x + 4 - m && w.x < c.x + 6 + m && w.z > c.z + 9 - m && w.z < c.z + 10 + m) {
			return false;
		}
		if (!this.nivel.noCollision(new AABB(w.x - 0.3, w.y + 0.05, w.z - 0.3, w.x + 0.3, w.y + 1.9, w.z + 0.3))) {
			return false;
		}
		if (this.cargada() && !this.nivel.noCollision(new AABB(w.x - 0.6, w.y + 1.05, w.z - 0.6, w.x + 0.6, w.y + 2.1, w.z + 0.6))) {
			return false;
		}
		for (Bot x : this.bots.lista()) {
			if (x != salvo && x.jugador != null && x.jugador.level() == this.nivel && this.brazoDe(x) < 0
				&& horiz(x.jugador.position(), w) < 0.6) {
				return false;
			}
		}
		return true;
	}

	/**
	 * Si la recta de a a b pasa por las mesas del patio (con 70 cm de margen: lleva a los bebés a los
	 * lados), la rodea por el lado más corto, por sus esquinas.
	 */
	private void rodearMesas(Vec3 a, Vec3 b, List<Vec3> r) {
		Config.Casa c = this.bots.cfg.casa;
		double x0 = c.x + 4 - 0.7, x1 = c.x + 6 + 0.7, z0 = c.z + 9 - 0.7, z1 = c.z + 10 + 0.7;
		if (!cruza(a, b, x0, x1, z0, z1)) {
			return;
		}
		double y = c.y + 1;
		Vec3[] oeste = {new Vec3(c.x + 3.2, y, c.z + 8.2), new Vec3(c.x + 3.2, y, c.z + 10.8)};
		Vec3[] este = {new Vec3(c.x + 6.8, y, c.z + 8.2), new Vec3(c.x + 6.8, y, c.z + 10.8)};
		List<Vec3> mejor = null;
		double largo = Double.MAX_VALUE;
		for (Vec3[] lado : new Vec3[][]{oeste, este}) {
			// la esquina más cercana a a primero; la otra, solo si la recta hasta b vuelve a cruzar
			Vec3 e1 = horiz(a, lado[0]) <= horiz(a, lado[1]) ? lado[0] : lado[1], e2 = e1 == lado[0] ? lado[1] : lado[0];
			List<Vec3> v = new ArrayList<>(List.of(e1));
			if (cruza(e1, b, x0, x1, z0, z1)) {
				v.add(e2);
			}
			double l = 0.0;
			Vec3 p = a;
			for (Vec3 q : v) {
				l += horiz(p, q);
				p = q;
			}
			l += horiz(p, b);
			if (l < largo) {
				largo = l;
				mejor = v;
			}
		}
		r.addAll(mejor);
	}

	private static boolean cruza(Vec3 a, Vec3 b, double x0, double x1, double z0, double z1) {
		int n = Math.max(1, (int) Math.ceil(horiz(a, b) / 0.1));
		for (int i = 1; i < n; i++) {
			double x = a.x + (b.x - a.x) * i / n, z = a.z + (b.z - a.z) * i / n;
			if (x > x0 + 1e-6 && x < x1 - 1e-6 && z > z0 + 1e-6 && z < z1 - 1e-6) {
				return true;
			}
		}
		return false;
	}

	private boolean dentro(Vec3 p) {
		Config.Casa c = this.bots.cfg.casa;
		return p.x > c.x && p.x < c.x + 9 && p.z > c.z && p.z < c.z + 6.0;
	}

	private Vec3 puertaFuera() {
		Config.Casa c = this.bots.cfg.casa;
		return new Vec3(c.x + 4.5, c.y + 1, c.z + 7.5);
	}

	private Vec3 puertaDentro() {
		Config.Casa c = this.bots.cfg.casa;
		return new Vec3(c.x + 4.5, c.y + 1, c.z + 5.4);
	}

	/**
	 * Un paso hacia p: gira hacia allí y avanza por el suelo.  Con bebés en brazos gira despacio y
	 * no echa a andar hasta mirar justo hacia donde va (así sigue la línea del camino al pasar la puerta).
	 */
	private void avanzarHacia(Vec3 p) {
		if (this.asiento != null) {
			this.levantarse();
		}
		double dx = p.x - this.pos.x, dz = p.z - this.pos.z, d = Math.hypot(dx, dz);
		if (d < 1e-6) {
			return;
		}
		float dif = Mth.wrapDegrees((float) Math.toDegrees(Math.atan2(-dx, dz)) - this.yaw);
		boolean cargada = this.cargada();
		float giro = cargada ? GIRO_CARGADA : GIRO;
		this.yaw += Math.clamp(dif, -giro, giro);
		this.giro |= Math.abs(dif) > 0.5F;
		if (Math.abs(dif) > (cargada ? GIRO_CARGADA : 60.0F)) {
			return;                                             // primero se vuelve
		}
		double paso = (cargada ? PASO_CARGADA : PASO) * (cargada || Math.abs(dif) < 25.0F ? 1.0 : 0.4);
		double s = Math.min(paso, d);
		double nx = this.pos.x + dx / d * s, nz = this.pos.z + dz / d * s;
		double ny = this.suelo(nx, this.pos.y, nz);
		if (Double.isNaN(ny)) {
			ny = this.pos.y;
		}
		ny = this.pos.y + Math.clamp(ny - this.pos.y, -0.25, 0.25);
		this.pos = new Vec3(nx, ny, nz);
		this.marcha += s / 1.2 * 2.0 * Math.PI;
		this.andando = true;
	}

	private void saltar(Vec3 p) {
		double s = this.suelo(p.x, p.y + 0.5, p.z);
		this.pos = new Vec3(p.x, Double.isNaN(s) ? p.y : s, p.z);
		CerebroMod.LOG.info("Madre: no encontraba el camino; aparece en {}", BlockPos.containing(this.pos));
	}

	private boolean girarHacia(float y) {
		float dif = Mth.wrapDegrees(y - this.yaw);
		float g = this.cargada() ? GIRO_CARGADA : GIRO;
		this.yaw += Math.clamp(dif, -g, g);
		this.giro |= Math.abs(dif) > 0.5F;
		return Math.abs(dif) <= g;
	}

	/** La altura del suelo bajo (x, z) cerca de y: el bloque más alto al que llegue de un paso (como mucho uno). */
	private double suelo(double x, double y, double z) {
		int bx = Mth.floor(x), bz = Mth.floor(z);
		for (int by = Mth.floor(y + 1.05); by >= Mth.floor(y) - 4; by--) {
			BlockPos bp = new BlockPos(bx, by, bz);
			BlockState s = this.nivel.getBlockState(bp);
			if (s.isAir() || s.is(BlockTags.DOORS)) {
				continue;
			}
			VoxelShape f = s.getCollisionShape(this.nivel, bp);
			if (f.isEmpty()) {
				continue;
			}
			double arriba = by + f.max(Direction.Axis.Y);
			if (arriba > y + 1.05) {
				continue;
			}
			return arriba;
		}
		return Double.NaN;
	}

	/** Abre la puerta de casa al llegar a ella y la cierra al alejarse (los bebés oyen la puerta). */
	private void puerta() {
		Config.Casa c = this.bots.cfg.casa;
		BlockPos p = new BlockPos(c.x + 4, c.y + 1, c.z + 6);
		BlockState s = this.nivel.getBlockState(p);
		if (!(s.getBlock() instanceof DoorBlock puerta)) {
			return;
		}
		double d = Math.hypot(this.pos.x - (p.getX() + 0.5), this.pos.z - (p.getZ() + 0.5));
		boolean abierta = s.getValue(DoorBlock.OPEN);
		if (d < 1.6 && !abierta && this.andando) {
			puerta.setOpen(null, this.nivel, s, p, true);
			this.abrioPuerta = true;
		} else if (d > 2.2 && abierta && this.abrioPuerta) {
			puerta.setOpen(null, this.nivel, s, p, false);
			this.abrioPuerta = false;
		}
	}

	// ===================================================================== los brazos

	private int brazoDe(Bot b) {
		return this.brazos[IZQ] == b ? IZQ : this.brazos[DER] == b ? DER : -1;
	}

	private boolean cargada() {
		return this.brazos[IZQ] != null || this.brazos[DER] != null;
	}

	/** ¿Lo lleva de frente (pecho con pecho)?  Solo si lo lleva a él solo. */
	boolean deFrente(Bot b) {
		int k = this.brazoDe(b);
		return k >= 0 && this.deFrente && this.brazos[1 - k] == null;
	}

	/** Lo suelta (para dejarlo en algún sitio, o porque se lo quitan: Bot.soltarTodo). */
	void soltar(Bot b) {
		int k = this.brazoDe(b);
		if (k >= 0) {
			this.brazos[k] = null;
			this.llegada[k] = 1.0;
		}
		if (!this.cargada()) {
			this.deFrente = false;
			this.mecerHasta = 0;
		}
		b.dejarBrazosMadre();
	}

	/**
	 * Tras moverse todos: cada bebé que lleva, con el pecho a la altura del suyo.  Mirando afuera,
	 * uno a cada lado, a 30 cm (al acercarse a la puerta se juntan, despacio, hasta 20 cm: hombro con
	 * hombro, para que quepan los tres sin que sus caras rocen la pared); de frente, delante de su
	 * cara, a la distancia a la que un recién nacido enfoca.  Mecer es un vaivén lento de lado a lado
	 * (0,5 Hz, ±4,5 cm); botar, un saltito suave de 5 cm (0,4 s) a cada nota de la canción.  Al
	 * cogerlo, el cuerpo sube a sus brazos a medio metro por segundo; y gira con ella, como mucho 6° por tic.
	 */
	void sostener() {
		if (!this.existe()) {
			return;
		}
		Config.Casa c = this.bots.cfg.casa;
		double dPuerta = c == null ? 99.0 : Math.hypot(this.pos.x - (c.x + 4.5), this.pos.z - (c.z + 6.5));
		boolean junto = dPuerta < 1.8;
		Vec3 f = adelante(this.yaw), iz = izquierda(this.yaw);
		for (int k = 0; k < 2; k++) {
			Bot b = this.brazos[k];
			if (b == null) {
				continue;
			}
			ServerPlayer q = b.jugador;
			if (q == null || q.isDeadOrDying() || q.level() != this.nivel || b.brazosMadre != this) {
				this.brazos[k] = null;
				if (b.brazosMadre == this) {
					b.dejarBrazosMadre();
				}
				continue;
			}
			boolean frente = this.deFrente && this.brazos[1 - k] == null;
			double objetivo = frente ? 0.0 : junto ? 0.20 : 0.30;
			this.lado[k] += Math.clamp(objetivo - this.lado[k], -0.01, 0.01);           // 20 cm/s como mucho
			double lat = (k == IZQ ? 1.0 : -1.0) * this.lado[k];
			double alto = frente ? 1.12 : 1.30, ade = frente ? 0.36 : 0.42;
			boolean meciendo = this.tic < this.mecerHasta && !junto;
			double m = meciendo ? 0.045 * Math.sin(2.0 * Math.PI * this.tic / 40.0) : 0.0;
			long dg = this.tic - this.ultimoGolpe;
			double sube = (meciendo ? 0.015 * Math.sin(4.0 * Math.PI * this.tic / 40.0) : 0.0)
				+ (this.botar && dg >= 0 && dg < 8 ? 0.05 * Math.sin(Math.PI * dg / 8.0) : 0.0);
			Vec3 pecho = this.pos.add(f.scale(ade)).add(iz.scale(lat + m)).add(0.0, alto + sube, 0.0);
			Vector3d rel = new Vector3d(b.cin.pelvis).add(b.cin.cuello).mul(0.5);
			Vec3 pies = new Vec3(pecho.x - rel.x, pecho.y - rel.y, pecho.z - rel.z);
			if (this.llegada[k] < 1.0 && this.desde[k] != null) {
				this.llegada[k] = Math.min(1.0, this.llegada[k] + this.ritmoLlegada[k]);
				double a = this.llegada[k] * this.llegada[k] * (3.0 - 2.0 * this.llegada[k]);
				pies = this.desde[k].lerp(pies, a);
			}
			q.setPos(pies.x, pies.y, pies.z);
			q.setDeltaMovement(Vec3.ZERO);
			q.resetFallDistance();
			q.setNoGravity(true);
			float yb = frente ? this.yaw + 180.0F : this.yaw;
			float nuevo = q.getYRot() + Math.clamp(Mth.wrapDegrees(yb - q.getYRot()), -6.0F, 6.0F);
			q.setYRot(nuevo);
			q.yBodyRot = nuevo;
			q.setYHeadRot(nuevo);
		}
	}

	// ===================================================================== la voz

	/** n sílabas, una cada 0,3 s, con el tono de tono0 a tono0 + subida (la entonación exagerada con la que se habla a un bebé). */
	private void decir(long cuando, int n, double tono0, double subida, float vol) {
		for (int i = 0; i < n; i++) {
			double p = tono0 + (n > 1 ? subida * i / (n - 1) : 0.0);
			this.silabas.add(new Silaba(cuando + 6L * i, i % 2 == 0 ? HABLA_A : HABLA_B, vol, (float) p, 0.55, false));
		}
	}

	/** Canta una melodía (cada corchea son `pulso` tics); devuelve cuánto dura. */
	private int cantar(long cuando, int[][] m, int pulso, float vol, boolean golpes) {
		long t = cuando;
		for (int[] nota : m) {
			this.silabas.add(new Silaba(t, CANTO, vol, (float) Math.pow(2.0, (nota[0] - 12) / 12.0), 0.4, golpes));
			t += (long) nota[1] * pulso;
		}
		return (int) (t - cuando);
	}

	private void hablar() {
		while (!this.silabas.isEmpty() && this.silabas.peek().tic() <= this.tic) {
			Silaba s = this.silabas.poll();
			if (this.tic - s.tic() > 40) {
				continue;
			}
			Vec3 b = this.mundo(this.cin.boca);
			s.sonido().en(this.nivel, b.x, b.y, b.z, s.vol(), s.tono());
			this.boca = Math.max(this.boca, s.boca() + 0.15);
			if (s.golpe()) {
				this.ultimoGolpe = this.tic;
			}
		}
		this.boca += (0.15 - this.boca) * 0.3;
	}

	// ===================================================================== el cuerpo

	private void mirarA(Vec3 p, int ticks) {
		this.mirar = p;
		this.mirarHasta = this.tic + ticks;
	}

	/** Los ángulos de su cuerpo: andar, estar de pie o sentada, los brazos (llevar, ofrecer, taparse la cara) y la cabeza. */
	private void posar() {
		double[][] q = this.cin.q;
		boolean cargada = this.cargada();
		for (int l = 0; l < 2; l++) {
			double fase = this.marcha + (l == IZQ ? 0.0 : Math.PI);
			double s = Math.sin(fase);
			double cadera, rodilla;
			if (this.asiento != null) {
				// en una silla, rodillas en ángulo recto; en el suelo, con las rodillas dobladas hacia arriba
				cadera = this.enElSuelo ? 120.0 : 90.0;
				rodilla = this.enElSuelo ? 140.0 : 90.0;
			} else if (this.andando) {
				cadera = 8.0 + 22.0 * s;
				rodilla = 8.0 + 35.0 * Math.max(0.0, Math.cos(fase));
			} else {
				cadera = 3.0;
				rodilla = 4.0;
			}
			q[l][Cinematica.CADERA] = Cinematica.qDe(Cinematica.CADERA, cadera);
			q[l][Cinematica.RODILLA] = Cinematica.qDe(Cinematica.RODILLA, rodilla);
			q[l][Cinematica.TOBILLO] = 0.0;
			q[l][Cinematica.DEDOS_PIE] = 0.0;
			q[l][Cinematica.TRONCO] = Cinematica.qDe(Cinematica.TRONCO, 3.0);
			q[l][Cinematica.CUELLO] = 0.0;
			double hombro, codo, dedos = 30.0;
			ItemStack enMano = l == DER ? this.manoDer : this.manoIzq;
			// el pañuelo del cucú-tras: con la mano izquierda (con la derecha lo sostiene, si lo lleva en brazos)
			if (this.tapada && (l == IZQ || !cargada)) {
				hombro = 150.0;
				codo = 125.0;
				dedos = 10.0;
			} else if (!enMano.isEmpty()) {
				hombro = 60.0;
				codo = 70.0;
				dedos = 70.0;
			} else if (cargada) {
				hombro = 50.0;
				codo = 95.0;
				dedos = 70.0;
			} else if (this.andando) {
				hombro = 18.0 - 18.0 * s;
				codo = 25.0;
			} else {
				hombro = 10.0;
				codo = 20.0;
			}
			q[l][Cinematica.HOMBRO] = Cinematica.qDe(Cinematica.HOMBRO, hombro);
			q[l][Cinematica.CODO] = Cinematica.qDe(Cinematica.CODO, codo);
			q[l][Cinematica.MUNECA] = 0.0;
			q[l][Cinematica.DEDOS_MANO] = Cinematica.qDe(Cinematica.DEDOS_MANO, dedos);
		}
		this.cin.postura = this.asiento != null ? Cinematica.SENTADO : Cinematica.DE_PIE;
		this.cin.yaw = this.yaw;
		// la cabeza: hacia lo que mira (el cuello gira hasta 70° y cabecea 50°); si no, al frente y algo abajo
		double giro = 0.0, cabeceo = -0.15;
		if (this.mirar != null && this.tic < this.mirarHasta && this.pos != null) {
			Vec3 ojo = this.mundo(this.cin.ojos);
			double dx = this.mirar.x - ojo.x, dy = this.mirar.y - ojo.y, dz = this.mirar.z - ojo.z;
			double rel = Mth.wrapDegrees(Math.toDegrees(Math.atan2(-dx, dz)) - this.yaw);
			double pitch = -Math.toDegrees(Math.atan2(dy, Math.hypot(dx, dz)));
			giro = Datos.acota(rel / 70.0, -1.0, 1.0);
			cabeceo = Datos.acota((this.cin.flexTronco - pitch) / 50.0, -1.0, 1.0);
			// lo que queda fuera del alcance del cuello lo gira el cuerpo, si está de pie, quieta y no se está volviendo hacia su camino
			if (Math.abs(rel) > 65.0 && !this.andando && !this.giro && this.asiento == null) {
				float g = this.cargada() ? GIRO_CARGADA : 6.0F;
				this.yaw += Math.clamp((float) (rel - Math.signum(rel) * 65.0), -g, g);
			}
		}
		this.cin.giro += (giro - this.cin.giro) * 0.3;
		this.cin.cabeceo += (cabeceo - this.cin.cabeceo) * 0.3;
		this.cin.ladeo = 0.0;
		this.cin.mandibula = this.boca;
		this.cin.calcular();
	}

	/** Lo que ven los demás: su muñeco, con el pañuelo o el biberón en las manos. */
	void dibujar() {
		if (!this.existe()) {
			return;
		}
		if (this.tic % 10 == 0) {
			this.rotulo = this.que.isEmpty() ? NOMBRE : NOMBRE + " · " + this.que;
		}
		boolean dosManos = this.tapada && !this.cargada();
		this.marioneta.actualizar(this.pos, this.cin, this.tapada ? PANO : this.manoIzq, dosManos ? PANO : this.manoDer, this.rotulo, false);
	}

	/** Para la vista de los bots: su muñeco (con la cara) y, si se tapa, el pañuelo delante de la cara. */
	void figuras(List<Vision.Orientada> lista, ServerLevel n, Vector3d punto, double alcance) {
		if (!this.existe() || n != this.nivel || this.pos.distanceToSqr(punto.x, punto.y, punto.z) > alcance * alcance) {
			return;
		}
		float luz = Bot.luz(this.nivel, BlockPos.containing(this.pos.x, this.pos.y + 1.6, this.pos.z));
		this.marioneta.figuras(lista, this.pos, luz, false);
		if (this.tapada) {
			Vector3d centro = new Vector3d(this.cin.cabeza).add(this.pos.x, this.pos.y, this.pos.z).fma(0.17, this.cin.cabAdelante);
			lista.add(new Vision.Orientada(centro, new Vector3d(this.cin.cabIzquierda), new Vector3d(this.cin.cabArriba),
				new Vector3d(this.cin.cabAdelante), 0.16, 0.13, 0.012, 0.85F * luz));
		}
	}

	// ===================================================================== consultas

	private Vec3 mundo(Vector3d rel) {
		return new Vec3(this.pos.x + rel.x, this.pos.y + rel.y, this.pos.z + rel.z);
	}

	Vec3 pecho() {
		return this.mundo(new Vector3d(this.cin.pelvis).add(this.cin.cuello).mul(0.5));
	}

	Vec3 cabeza() {
		return this.mundo(this.cin.cabeza);
	}

	double distanciaA(Bot b) {
		return b.jugador == null ? -1.0 : this.cabeza().distanceTo(cabezaDe(b));
	}

	private static Vec3 cabezaDe(Bot b) {
		Vec3 o = b.jugador.position();
		return new Vec3(o.x + b.cin.cabeza.x, o.y + b.cin.cabeza.y, o.z + b.cin.cabeza.z);
	}

	private static double horiz(Vec3 a, Vec3 b) {
		return Math.hypot(a.x - b.x, a.z - b.z);
	}

	private static Vec3 adelante(float yaw) {
		double r = Math.toRadians(yaw);
		return new Vec3(-Math.sin(r), 0.0, Math.cos(r));
	}

	private static Vec3 izquierda(float yaw) {
		double r = Math.toRadians(yaw);
		return new Vec3(Math.cos(r), 0.0, Math.sin(r));
	}

	private static float yawHacia(Vec3 desde, Vec3 hacia) {
		return (float) Math.toDegrees(Math.atan2(-(hacia.x - desde.x), hacia.z - desde.z));
	}

	/** ¿Está ocupada con este bebé (lo lleva, o lo que hace es con él)? */
	boolean ocupadaCon(Bot b) {
		return this.existe() && (this.brazoDe(b) >= 0 || (this.con == b && !this.pasos.isEmpty()));
	}

	/** ¿Está en un juego o en el paseo?  (El cuidador no pone la caricia entre ellos mientras tanto.) */
	boolean jugando() {
		return this.existe() && !this.pasos.isEmpty() && ("juego".equals(this.plan) || "sonajero".equals(this.plan)
			|| "movil".equals(this.plan) || "paseo".equals(this.plan) || "consolar".equals(this.plan));
	}

	/** Lo que pasa con este bebé, para la columna del registro (sin comas). */
	String queCon(Bot b, String delCuidador) {
		String r;
		if (!this.existe()) {
			r = delCuidador;
		} else if (this.brazoDe(b) >= 0 || this.con == b) {
			r = "Madre: " + this.que;
		} else if (this.bebes.containsKey(b.nombre) && this.bebes.get(b.nombre).siesta) {
			r = "siesta";
		} else if (delCuidador != null && !delCuidador.isEmpty()) {
			r = delCuidador;
		} else {
			r = this.que.isEmpty() ? "" : "Madre: " + this.que;
		}
		return r == null ? "" : r.replace(',', ';');
	}

	String resumen() {
		if (!this.activa()) {
			return "La Madre no está (" + (this.bots.cfg.casa == null ? "hace falta la casa: /cerebro casa"
				: !this.bots.cfg.cuidar ? "el cuidador está apagado: /cerebro cuidar on" : "está apagada: /cerebro madre on") + ")";
		}
		StringBuilder s = new StringBuilder("Madre: ").append(this.que.isEmpty() ? "nada" : this.que);
		if (this.fase != null) {
			s.append(" (").append(nombreFase(this.fase)).append(this.refugio ? ", llueve" : "").append(")");
		}
		for (int k = 0; k < 2; k++) {
			if (this.brazos[k] != null) {
				s.append("; lleva en brazos a ").append(this.brazos[k].nombre);
			}
		}
		s.append(String.format(Locale.ROOT, ". Desde que llegó: %d tomas de biberón, %d llantos atendidos (%d en brazos), %d respuestas a sus"
				+ " voces, %d caricias, %d veces en brazos, %d paseos, %d juegos, %d nanas", this.tomas, this.consuelos, this.aupados,
			this.respuestas, this.caricias, this.llevadas, this.paseos, this.juegos, this.nanas));
		return s.toString();
	}
}
