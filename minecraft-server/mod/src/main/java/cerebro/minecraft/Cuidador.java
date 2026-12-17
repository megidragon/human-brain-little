package cerebro.minecraft;

import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.stats.Stats;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;
import org.joml.Vector3d;

import java.io.IOException;
import java.io.Writer;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * El cuidador: lo que haría quien cría a dos bebés, hecho por el servidor con reglas fijas.
 *
 * <p>Un día de Minecraft (un día del cuerpo: 80 minutos con la compresión 18), en la casa de
 * /cerebro casa:
 * <pre>
 *   mañana     (0-5500)      en el patio, de pie junto a la mesa: una lección cada 10 s.  Le da
 *                            bloques a la mano derecha; una de cada dos veces lo sujeta de cara a
 *                            la mesa y le lleva la mano abierta hasta ella (la mano, quieta y
 *                            apoyada, pone el bloque).  Cuando pone un bloque, lo acaricia, y una
 *                            vez de cada dos le da a probar algo dulce.
 *   tarde      (5500-11000)  en el patio, cara a cara: cada 15 s los sujeta a los dos y lleva la
 *                            mano de uno a acariciar despacio el brazo del otro (por turnos).
 *   atardecer  (11000-13000) siguen fuera, cara a cara, a su aire.
 *   noche      (13000-14200) un minuto a la intemperie: frío y oscuro.
 *   dentro     (14200-15400) sentados juntos en el banco de casa, hombro con hombro, junto al fuego.
 *   dormir     (15400-23500) tumbados juntos en la cama doble.
 *   amanecer   (23500-24000) se levantan y salen al patio.
 * </pre>
 * Siempre: si uno llora (voz), lo consuela con una caricia; si tiene hambre, le da de comer; si
 * está cansado (de día), lo sienta un rato; si se aleja de su sitio, lo devuelve.
 *
 * <p>Con la Madre (Madre.java, /cerebro madre), ella se ocupa de todo lo del cuerpo: los lleva en
 * brazos a cada sitio, los consuela, les da el biberón y los acuesta; la mañana se acorta
 * (0-4000) para que quepa el paseo (4000-6000) y la tarde es de juegos con ella.  El cuidador se
 * queda con las lecciones de construir (si el bebé está en su sitio del patio y ella no lo tiene) y
 * con la caricia guiada entre los dos (si ella no está jugando).
 *
 * <p>Nada llega como un número: la caricia entra por la piel, lo dulce por el gusto y la comida
 * por el medio interno.  Todos los tiempos, sitios y umbrales son elegidos.  Cada segundo escribe
 * lo que siente cada bot en registros/FECHA_NOMBRE.csv (Bot.COLUMNAS), con la cabecera al principio
 * de cada sesión.
 */
final class Cuidador {
	enum Fase { MANANA, PASEO, TARDE, ATARDECER, NOCHE, DENTRO, DORMIR, AMANECER }

	private final Bots bots;
	private Fase fase;
	private final Map<String, Estado> estados = new HashMap<>();
	private final Map<String, Writer> registros = new HashMap<>();
	private long ultimoAviso = Long.MIN_VALUE / 2, ultimaLimpieza, ultimaCariciaSocial;
	private int turnoSocial;
	// la caricia guiada en curso: quién acaricia a quién, con qué mano y desde cuándo
	private Bot acaricia, acariciado;
	private int manoCaricia;
	private long caricaDesde;

	private static final class Estado {
		int lecciones, guiadas, puestos, premios, consuelos, comidas, devueltos;
		long proximaLeccion, ultimaComida = Long.MIN_VALUE / 2, ultimoConsuelo = Long.MIN_VALUE / 2, sentadoHasta = -1,
			ultimoDevolver, ultimoRecolocar, guiarEn = -1;
		String que = "";
	}

	Cuidador(Bots bots) {
		this.bots = bots;
	}

	boolean activo() {
		return this.bots.cfg.cuidar;
	}

	/** La fase del día a la hora `h` (0-24000); con la Madre, la mañana se acorta y a media mañana hay paseo. */
	static Fase fase(long h, boolean conMadre) {
		if (h < (conMadre ? 4000 : 5500)) {
			return Fase.MANANA;
		}
		if (conMadre && h < 6000) {
			return Fase.PASEO;
		}
		if (h < 11000) {
			return Fase.TARDE;
		}
		if (h < 13000) {
			return Fase.ATARDECER;
		}
		if (h < 14200) {
			return Fase.NOCHE;
		}
		if (h < 15400) {
			return Fase.DENTRO;
		}
		if (h < 23500) {
			return Fase.DORMIR;
		}
		return Fase.AMANECER;
	}

	private Estado estado(Bot b) {
		return this.estados.computeIfAbsent(b.nombre, k -> new Estado());
	}

	/** Lo que hace en este tic (después de que los bots se muevan y sientan). */
	void tic(long t) {
		if (!this.activo() || this.bots.pausa) {         // con los cerebros en pausa no hay a quién enseñar
			return;
		}
		Config.Casa casa = this.bots.cfg.casa;
		if (casa == null) {
			if (t - this.ultimoAviso > 6000) {
				CerebroMod.LOG.warn("El cuidador necesita una casa: /cerebro casa");
				this.ultimoAviso = t;
			}
			return;
		}
		ServerLevel nivel = this.bots.server.overworld();
		List<Bot> l = new ArrayList<>();
		for (Bot b : this.bots.criados()) {
			if (b.jugador != null && !b.jugador.isDeadOrDying() && b.jugador.level() == nivel) {
				l.add(b);
			}
		}
		if (l.isEmpty()) {
			return;
		}
		long hora = Math.floorMod(nivel.getOverworldClockTime(), 24000L);
		boolean conMadre = this.bots.madre.activa();
		Fase f = fase(hora, conMadre);
		if (f != this.fase) {
			CerebroMod.LOG.info("Cuidador: {} (hora {})", f.name().toLowerCase(Locale.ROOT), hora);
			this.terminarCaricia();
			this.fase = f;
			for (int i = 0; i < l.size(); i++) {
				if (conMadre) {
					this.estado(l.get(i)).que = "";               // la Madre los lleva en brazos a su sitio
				} else {
					this.colocar(l.get(i), i, casa, nivel, t);
				}
			}
		}
		for (int i = 0; i < l.size(); i++) {
			if (conMadre) {
				this.ensenar(l.get(i), i, casa, nivel, t, f);
			} else {
				this.cuidar(l.get(i), i, casa, nivel, t, f);
			}
		}
		this.social(l, t, f, casa, nivel, conMadre);
		if (t % 20 == 0) {
			this.registrar(l, t, hora);
		}
		if (t - this.ultimaLimpieza > 1200) {
			this.ultimaLimpieza = t;
			this.limpiar(nivel, casa);
		}
	}

	/** Lleva a cada uno a su sitio según la hora. */
	private void colocar(Bot b, int i, Config.Casa casa, ServerLevel nivel, long t) {
		Estado e = this.estado(b);
		e.sentadoHasta = -1;
		e.ultimoRecolocar = t;
		int k = Math.min(i, 1);
		switch (this.fase) {
			case MANANA, AMANECER -> {
				b.levantar();
				b.traer(nivel, punto(casa.patio[k]), (float) casa.patio[k][3]);
				e.que = "al patio";
			}
			case PASEO, TARDE, ATARDECER, NOCHE -> {
				b.levantar();
				b.traer(nivel, punto(casa.juego[k]), (float) casa.juego[k][3]);
				e.que = this.fase == Fase.NOCHE ? "fuera de noche" : "cara a cara";
			}
			case DENTRO -> {
				b.levantar();
				sentarEnBanco(b, k, casa, nivel);
				e.que = "en el banco";
			}
			case DORMIR -> {
				b.levantar();
				acostarEnCama(b, k, casa, nivel);
				e.que = "a dormir";
			}
		}
	}

	private static Vec3 punto(double[] p) {
		return new Vec3(p[0], p[1], p[2]);
	}

	/** Sentados los dos en el banco (dos escalones), a 44 cm: hombro con hombro (también lo usa la Madre). */
	static void sentarEnBanco(Bot b, int k, Config.Casa casa, ServerLevel nivel) {
		BlockPos s0 = new BlockPos(casa.sillas[0][0], casa.sillas[0][1], casa.sillas[0][2]);
		BlockPos s1 = new BlockPos(casa.sillas[1][0], casa.sillas[1][1], casa.sillas[1][2]);
		Bot.Asiento a0 = Bot.asientoEn(nivel, s0, 0.0F), a1 = Bot.asientoEn(nivel, s1, 0.0F);
		if (a0 == null || a1 == null) {
			b.sentar();
			return;
		}
		Vec3 centro = a0.punto().add(a1.punto()).scale(0.5);
		Vec3 eje = a1.punto().subtract(a0.punto()).normalize();
		Vec3 sitio = centro.add(eje.scale(k == 0 ? -0.22 : 0.22));
		Bot.Asiento a = k == 0 ? a0 : a1;
		b.traer(nivel, sitio, a.yaw());
		b.sentarEn(sitio, a.yaw(), true, a.material(), a.suelo(), a.bloque());
	}

	/** Tumbados los dos en las dos camas pegadas (la cama doble), a 45 cm (también lo usa la Madre). */
	static void acostarEnCama(Bot b, int k, Config.Casa casa, ServerLevel nivel) {
		BlockPos c0 = new BlockPos(casa.camas[0][0], casa.camas[0][1], casa.camas[0][2]);
		BlockPos c1 = new BlockPos(casa.camas[1][0], casa.camas[1][1], casa.camas[1][2]);
		Bot.Asiento a0 = Bot.asientoEn(nivel, c0, 0.0F), a1 = Bot.asientoEn(nivel, c1, 0.0F);
		if (a0 == null || a1 == null || a0.haciaCabeza() == null) {
			b.traer(nivel, Vec3.atBottomCenterOf(c0.above()), 0.0F);
			b.acostar();
			return;
		}
		// los centros de las dos camas, el punto medio y la izquierda del que se tumba (D × arriba)
		Vec3 m0 = Vec3.atBottomCenterOf(c0), m1 = Vec3.atBottomCenterOf(c1);
		Vec3 medio = m0.add(m1).scale(0.5);
		Vec3 eje = m1.subtract(m0).normalize();
		Vec3 sitio = medio.add(eje.scale(k == 0 ? -0.225 : 0.225));
		BlockPos pie = k == 0 ? c0 : c1;
		Vec3 centro = k == 0 ? m0 : m1;
		var d = a0.haciaCabeza();
		double lx = -d.getStepZ(), lz = d.getStepX();
		double lateral = (sitio.x - centro.x) * lx + (sitio.z - centro.z) * lz;
		b.traer(nivel, Vec3.atBottomCenterOf(pie).add(0.0, 0.6, 0.0), 0.0F);
		b.acostarEn(pie, lateral);
	}

	/** Lo de cada tic con cada bot. */
	private void cuidar(Bot b, int i, Config.Casa casa, ServerLevel nivel, long t, Fase f) {
		Estado e = this.estado(b);
		int k = Math.min(i, 1);
		if (!b.conectado()) {
			return;
		}
		// llora: lo consuela (una caricia lenta en la espalda y el brazo, unos tres segundos)
		if (b.voz() > 0.3 && t - e.ultimoConsuelo > 100) {
			b.acariciar("tronco", "ambos", 60);
			b.acariciar("brazo", k == 0 ? "I" : "D", 60);
			e.ultimoConsuelo = t;
			e.consuelos++;
			e.que = "lo consuela";
			CerebroMod.LOG.info("Cuidador: {} llora (voz {}); lo consuela", b.nombre, String.format(Locale.ROOT, "%.2f", b.voz()));
		}
		boolean despierto = f != Fase.DORMIR && f != Fase.NOCHE;
		// hambre: comida a los labios (come si abre la boca)
		if (despierto && b.hambre > 0.4 && t - e.ultimaComida > 600) {
			if (b.alimentar(new ItemStack(Items.BREAD))) {
				e.ultimaComida = t;
				e.comidas++;
				e.que = "le da de comer";
				CerebroMod.LOG.info("Cuidador: {} tiene hambre ({}); le acerca pan", b.nombre, String.format(Locale.ROOT, "%.2f", b.hambre));
			}
		}
		// dormir: si se levantó, otra vez a la cama; dentro: otra vez al banco
		if (f == Fase.DORMIR && b.asiento() == null && t - e.ultimoRecolocar > 400) {
			e.ultimoRecolocar = t;
			acostarEnCama(b, k, casa, nivel);
			e.que = "lo acuesta otra vez";
			return;
		}
		if (f == Fase.DENTRO && b.asiento() == null && t - e.ultimoRecolocar > 200) {
			e.ultimoRecolocar = t;
			sentarEnBanco(b, k, casa, nivel);
			e.que = "lo sienta otra vez";
			return;
		}
		if (f == Fase.DENTRO || f == Fase.DORMIR) {
			return;
		}
		// de día: cansado, lo sienta un rato (medio minuto) donde está
		if ((f == Fase.MANANA || f == Fase.TARDE) && b.cansancio > 0.5 && b.asiento() == null && e.sentadoHasta < 0 && b.sentar()) {
			e.sentadoHasta = t + 600;
			e.que = "lo sienta a descansar";
			CerebroMod.LOG.info("Cuidador: {} está cansado ({}); lo sienta", b.nombre, String.format(Locale.ROOT, "%.2f", b.cansancio));
		}
		if (e.sentadoHasta >= 0) {
			if (t < e.sentadoHasta) {
				return;
			}
			e.sentadoHasta = -1;
			this.colocar(b, i, casa, nivel, t);
			return;
		}
		// la mano guiada de la lección, tres tics después de ponerlo de cara a la mesa
		if (e.guiarEn >= 0 && t >= e.guiarEn) {
			e.guiarEn = -1;
			this.guiarMano(b, k, e, casa);
			return;
		}
		// lejos de su sitio (o sentado por su cuenta fuera de hora): lo devuelve
		double[] sitio = f == Fase.MANANA || f == Fase.AMANECER ? casa.patio[k] : casa.juego[k];
		if (b.guiado() || b.sujeto() || e.guiarEn >= 0 || b == this.acaricia || b == this.acariciado) {
			return;
		}
		boolean lejos = b.jugador.position().distanceToSqr(sitio[0], sitio[1], sitio[2]) > 1.0;
		if ((lejos || b.asiento() != null) && t - e.ultimoDevolver > 200) {
			e.ultimoDevolver = t;
			e.devueltos++;
			b.levantar();
			b.traer(nivel, punto(sitio), (float) sitio[3]);
			e.que = "lo devuelve a su sitio";
			return;
		}
		if (f == Fase.MANANA && t >= e.proximaLeccion) {
			e.proximaLeccion = t + 200;
			this.leccion(b, k, e, casa, nivel, t);
		}
	}

	/**
	 * Con la Madre: solo las lecciones de la mañana, y solo si el bebé está de pie en su sitio del
	 * patio (a menos de 70 cm, lo mismo que ella considera «en su sitio»), fuera de sus brazos y sin
	 * que ella esté haciendo algo con él.
	 */
	private void ensenar(Bot b, int i, Config.Casa casa, ServerLevel nivel, long t, Fase f) {
		Estado e = this.estado(b);
		int k = Math.min(i, 1);
		if (!b.conectado()) {
			return;
		}
		boolean libre = !b.enBrazos() && b.asiento() == null && !this.bots.madre.ocupadaCon(b);
		if (e.guiarEn >= 0 && t >= e.guiarEn) {
			e.guiarEn = -1;
			if (libre) {
				this.guiarMano(b, k, e, casa);
			}
			return;
		}
		double[] sitio = casa.patio[k];
		if (f == Fase.MANANA && t >= e.proximaLeccion && libre && !b.guiado() && !b.sujeto()
			&& b.jugador.position().distanceToSqr(sitio[0], sitio[1], sitio[2]) < 0.49) {
			e.proximaLeccion = t + 200;
			this.leccion(b, k, e, casa, nivel, t);
		}
	}

	/**
	 * Una lección de construir: un bloque a la mano derecha y, una vez de cada dos, la mano guiada
	 * a la mesa.  Para guiarla, primero lo pone de cara a la mesa y lo sujeta (tres tics después,
	 * con el cuerpo ya quieto, le lleva la mano).
	 */
	private void leccion(Bot b, int k, Estado e, Config.Casa casa, ServerLevel nivel, long t) {
		ItemStack der = b.enMano(Cinematica.DER);
		if (der.isEmpty()) {
			if (!b.enMano(Cinematica.IZQ).isEmpty() && !(b.enMano(Cinematica.IZQ).getItem() instanceof BlockItem)) {
				return;
			}
			b.dar(new ItemStack(Items.OAK_PLANKS, 4));
		} else if (!(der.getItem() instanceof BlockItem)) {
			return;
		}
		e.lecciones++;
		BlockPos mesa = new BlockPos(casa.mesas[k][0], casa.mesas[k][1], casa.mesas[k][2]);
		for (int dy = 1; dy <= 3; dy++) {                      // la mesa, despejada
			if (!nivel.getBlockState(mesa.above(dy)).isAir()) {
				nivel.setBlock(mesa.above(dy), Blocks.AIR.defaultBlockState(), 3);
			}
		}
		if (e.lecciones % 2 != 1) {
			e.que = "le da un bloque";
			return;
		}
		double[] sitio = casa.patio[k];
		if (b.jugador.position().distanceToSqr(sitio[0], sitio[1], sitio[2]) > 0.01) {
			b.traer(nivel, punto(sitio), (float) sitio[3]);
		}
		b.sujetar((float) sitio[3], 60);
		e.guiarEn = t + 3;
		e.que = "lo pone de cara a la mesa";
	}

	/** La segunda mitad de la lección: con el cuerpo quieto delante de la mesa, le lleva la mano derecha abierta hasta ella. */
	private void guiarMano(Bot b, int k, Estado e, Config.Casa casa) {
		BlockPos mesa = new BlockPos(casa.mesas[k][0], casa.mesas[k][1], casa.mesas[k][2]);
		// la punta de los dedos, sobre la mesa: el punto de su cara de arriba más cercano al hombro derecho (6 cm adentro)
		Vec3 o = b.jugador.position();
		Vector3d hombro = new Vector3d(b.cin.hombro[Cinematica.DER]).add(o.x, o.y, o.z);
		Vector3d objetivo = new Vector3d(Datos.acota(hombro.x, mesa.getX() + 0.06, mesa.getX() + 0.94), mesa.getY() + 0.99,
			Datos.acota(hombro.z, mesa.getZ() + 0.06, mesa.getZ() + 0.94)).sub(o.x, o.y, o.z);
		double[] q = alcanzar(b.cin, Cinematica.DER, objetivo, -0.6, true);
		if (q == null) {
			e.que = "no llega a la mesa";
			CerebroMod.LOG.info("Cuidador: la mano derecha de {} no llega a la mesa (objetivo a {} m del hombro)", b.nombre,
				String.format(Locale.ROOT, "%.2f", new Vector3d(objetivo).add(o.x, o.y, o.z).distance(hombro)));
			return;
		}
		b.guiar(Cinematica.DER, q, 40, 15);
		e.guiadas++;
		e.que = "le guía la mano a la mesa";
		CerebroMod.LOG.info("Cuidador: guía la mano derecha de {} hasta la mesa (lección {})", b.nombre, e.lecciones);
	}

	/**
	 * Ángulos {hombro, codo, muñeca, dedos} que llevan la punta de los dedos de la mano l a
	 * `objetivo` (relativo a los pies), con la mano entreabierta (`dedos`).  Con `haciaAbajo`, los
	 * dedos tienen que apuntar abajo (para apoyar la mano en una superficie).  null si no llega a 5 cm.
	 */
	static double[] alcanzar(Cinematica c, int l, Vector3d objetivo, double dedos, boolean haciaAbajo) {
		double[] mejor = null;
		double emin = Double.MAX_VALUE, dmin = Double.MAX_VALUE;
		Vector3d mu = new Vector3d(), de = new Vector3d(), dir = new Vector3d();
		for (int ih = 0; ih <= 40; ih++) {
			double qh = -1.0 + ih * 0.05;
			for (int ic = 0; ic <= 40; ic++) {
				double qc = -1.0 + ic * 0.05;
				for (int im = 0; im <= 8; im++) {
					double qm = -1.0 + im * 0.25;
					c.dedosCon(l, qh, qc, qm, mu, de);
					double d2 = de.distanceSquared(objetivo);
					dir.set(de).sub(mu);
					if (dir.lengthSquared() > 1e-12) {
						dir.normalize();
					}
					if (haciaAbajo && dir.y > -0.3) {
						continue;
					}
					double e = d2 + (haciaAbajo ? 0.01 * (1.0 + dir.y) : 0.0);
					if (e < emin) {
						emin = e;
						dmin = d2;
						mejor = new double[]{qh, qc, qm, dedos};
					}
				}
			}
		}
		return mejor != null && dmin < 0.05 * 0.05 ? mejor : null;
	}

	/**
	 * La tarde: cada 15 s, la mano de uno (por turnos) acaricia despacio el brazo del otro, del
	 * hombro al codo y vuelta (unos 5 cm/s, en ocho segundos).  Están cara a cara: la mano izquierda
	 * de uno llega al brazo derecho del otro, en el mismo plano.
	 */
	private void social(List<Bot> l, long t, Fase f, Config.Casa casa, ServerLevel nivel, boolean conMadre) {
		if (this.acaricia != null) {
			long k = t - this.caricaDesde;
			Bot a = this.acaricia, b = this.acariciado;
			if (k > 160 || a.jugador == null || b.jugador == null || a.quieto() || b.quieto() || a.enBrazos() || b.enBrazos()
				|| a.jugador.position().distanceToSqr(b.jugador.position()) > 1.0) {
				this.terminarCaricia();
				return;
			}
			if (k >= 0 && k % 5 == 0) {
				int la = this.manoCaricia, lb = 1 - la;
				double s = 0.15 + 0.65 * (k < 80 ? k / 80.0 : (160 - k) / 80.0);
				Vec3 ob = b.jugador.position(), oa = a.jugador.position();
				Vector3d h = new Vector3d(b.cin.hombro[lb]).add(ob.x, ob.y, ob.z), c = new Vector3d(b.cin.codo[lb]).add(ob.x, ob.y, ob.z);
				Vector3d p = new Vector3d(h).lerp(c, s);
				Vector3d hacia = new Vector3d(a.cin.hombro[la]).add(oa.x, oa.y, oa.z).sub(p);
				hacia.y = 0.0;
				if (hacia.lengthSquared() > 1e-9) {
					p.fma(Capsulas.radio(Capsulas.BRAZO) - 0.008, hacia.normalize());
				}
				double[] q = alcanzar(a.cin, la, p.sub(oa.x, oa.y, oa.z), -0.3, false);
				if (q != null) {
					a.guiar(la, q, 8, 3);
				}
			}
			return;
		}
		if (f != Fase.TARDE || l.size() < 2 || t - this.ultimaCariciaSocial < 300) {
			return;
		}
		int ka = this.turnoSocial % 2, kb = 1 - ka;
		Bot a = l.get(ka), b = l.get(kb);
		if (a.quieto() || b.quieto() || !a.conectado() || a.guiado() || a.jugador.position().distanceToSqr(b.jugador.position()) > 2.25) {
			return;
		}
		if (conMadre) {
			// con la Madre, solo si ella no está jugando ni haciendo nada con ellos y los dos están en su sitio del patio
			Madre m = this.bots.madre;
			if (m.jugando() || m.ocupadaCon(a) || m.ocupadaCon(b) || a.enBrazos() || b.enBrazos()) {
				return;
			}
			for (int i = 0; i < 2; i++) {
				Bot x = i == 0 ? a : b;
				double[] s = casa.juego[i == 0 ? ka : kb];
				if (x.jugador.position().distanceToSqr(s[0], s[1], s[2]) > 0.49) {
					return;
				}
			}
		}
		// los pone cara a cara en sus sitios y los sujeta mientras dura la caricia (los dos quietos)
		for (int i = 0; i < 2; i++) {
			Bot x = i == 0 ? a : b;
			double[] s = casa.juego[i == 0 ? ka : kb];
			if (x.jugador.position().distanceToSqr(s[0], s[1], s[2]) > 0.01) {
				x.traer(nivel, punto(s), (float) s[3]);
			}
			x.sujetar((float) s[3], 170);
		}
		this.turnoSocial++;
		this.ultimaCariciaSocial = t;
		this.acaricia = a;
		this.acariciado = b;
		this.manoCaricia = Cinematica.IZQ;
		this.caricaDesde = t + 3;
		this.estado(a).que = "acaricia a " + b.nombre;
		this.estado(b).que = "lo acaricia " + a.nombre;
		CerebroMod.LOG.info("Cuidador: lleva la mano de {} a acariciar el brazo de {}", a.nombre, b.nombre);
	}

	private void terminarCaricia() {
		for (Bot x : new Bot[]{this.acaricia, this.acariciado}) {
			if (x != null && this.estado(x).que.contains("acaricia")) {
				this.estado(x).que = "";                    // que el registro no siga diciendo «acaricia» cuando ya acabó
			}
		}
		this.acaricia = this.acariciado = null;
	}

	/** ¿Está llevando la mano de uno a acariciar al otro?  (La Madre no empieza un juego mientras tanto.) */
	boolean enCaricia() {
		return this.acaricia != null;
	}

	/** Un bot acaba de poner un bloque: lo acaricia y, una vez de cada dos, le da a probar algo dulce. */
	void puesto(Bot b, BlockPos donde) {
		if (!this.activo()) {
			return;
		}
		Estado e = this.estado(b);
		e.puestos++;
		b.acariciar("tronco", "ambos", 40);
		b.acariciar("brazo", "D", 40);
		if (e.puestos % 2 == 1 && b.alimentar(new ItemStack(Items.MELON_SLICE))) {
			e.premios++;
		}
		e.que = "lo felicita";
		CerebroMod.LOG.info("Cuidador: {} ha puesto un bloque (van {}); lo acaricia{}", b.nombre, e.puestos,
			e.puestos % 2 == 1 ? " y le da a probar sandía" : "");
		if (this.bots.madre.activa()) {
			this.bots.madre.elogiar(b);                         // y la Madre lo celebra con la voz
		}
	}

	/** Lo que se cae en el patio (bloques soltados) se recoge; y los bots duermen «de verdad» para el juego (sin fantasmas). */
	private void limpiar(ServerLevel nivel, Config.Casa casa) {
		AABB patio = new AABB(casa.x - 2, casa.y, casa.z + 6, casa.x + 11, casa.y + 6, casa.z + 15);
		for (ItemEntity it : nivel.getEntitiesOfClass(ItemEntity.class, patio, ItemEntity::isAlive)) {
			if (it.getItem().getItem() instanceof BlockItem) {
				it.discard();
			}
		}
		for (Bot b : this.bots.lista()) {
			if (b.jugador != null) {
				b.jugador.resetStat(Stats.CUSTOM.get(Stats.TIME_SINCE_REST));
			}
		}
	}

	// ===================================================================== el registro

	private void registrar(List<Bot> l, long t, long hora) {
		for (Bot b : l) {
			Object[] otro = this.bots.masCercano(b);
			double d = otro == null ? -1.0 : (Double) otro[1];
			this.escribir(b, b.fila(t, hora, this.bots.madre.queCon(b, this.estado(b).que), d), t);
		}
	}

	/**
	 * Los bots de visita con red (criar = false, como Claudio) no los cuida nadie, pero lo que hacen
	 * se apunta igual en registros/, cada segundo, con «solo» en la columna del cuidador.  Corre
	 * aunque el cuidador esté apagado.  El maestro (sin red) no se apunta.
	 */
	void seguir(long t) {
		if (t % 20 != 0 || this.bots.pausa) {
			return;
		}
		long hora = Math.floorMod(this.bots.server.overworld().getOverworldClockTime(), 24000L);
		for (Bot b : new ArrayList<>(this.bots.lista())) {
			if (b.cfg.criar || !"cerebro.interfaz".equals(b.cfg.programa) || b.jugador == null || b.jugador.isDeadOrDying()) {
				continue;
			}
			Object[] otro = this.bots.masCercano(b);
			double d = otro == null ? -1.0 : (Double) otro[1];
			this.escribir(b, b.fila(t, hora, "solo", d), t);
		}
	}

	private void escribir(Bot b, List<String> fila, long t) {
		Writer w = this.registro(b);
		if (w == null) {
			return;
		}
		try {
			w.write(String.join(",", fila));
			w.write('\n');
			if (t % 200 == 0) {
				w.flush();
			}
		} catch (IOException ex) {
			CerebroMod.LOG.warn("No se pudo escribir el registro de {}: {}", b.nombre, ex.toString());
			this.registros.remove(b.nombre);
		}
	}

	private Writer registro(Bot b) {
		Writer w = this.registros.get(b.nombre);
		if (w != null) {
			return w;
		}
		Path ruta = this.bots.servidor.resolve("registros").resolve(LocalDate.now() + "_" + b.nombre + ".csv");
		try {
			Files.createDirectories(ruta.getParent());
			// si la sesión anterior se cortó a media fila, la termina
			boolean cortada = Files.exists(ruta) && Files.size(ruta) > 0 && ultimoByte(ruta) != '\n';
			w = Files.newBufferedWriter(ruta, StandardCharsets.UTF_8, StandardOpenOption.CREATE, StandardOpenOption.APPEND);
			if (cortada) {
				w.write('\n');
			}
			// la cabecera al empezar cada sesión: marca el arranque y deja que las columnas cambien de
			// una versión del mod a otra sin mezclarse (analizar_registros.py las junta por nombre)
			w.write(String.join(",", Bot.COLUMNAS));
			w.write('\n');
			this.registros.put(b.nombre, w);
			return w;
		} catch (IOException ex) {
			CerebroMod.LOG.warn("No se pudo abrir el registro {}: {}", ruta, ex.toString());
			return null;
		}
	}

	private static int ultimoByte(Path ruta) throws IOException {
		try (java.nio.channels.SeekableByteChannel c = Files.newByteChannel(ruta, StandardOpenOption.READ)) {
			java.nio.ByteBuffer b = java.nio.ByteBuffer.allocate(1);
			c.position(c.size() - 1);
			c.read(b);
			return b.get(0);
		}
	}

	void cerrar() {
		for (Writer w : this.registros.values()) {
			try {
				w.close();
			} catch (IOException ignorada) {
				// nada que hacer
			}
		}
		this.registros.clear();
	}

	/** Resumen para /cerebro cuidar estado. */
	String resumen() {
		StringBuilder s = new StringBuilder("Cuidador ").append(this.activo() ? "activo" : "parado");
		if (this.bots.cfg.casa == null) {
			s.append(" (sin casa: /cerebro casa)");
		}
		if (this.fase != null) {
			s.append("; fase ").append(this.fase.name().toLowerCase(Locale.ROOT));
		}
		for (Map.Entry<String, Estado> x : this.estados.entrySet()) {
			Estado e = x.getValue();
			s.append(String.format(Locale.ROOT, "\n%s: %s; lecciones %d (guiadas %d), bloques puestos %d, premios %d, consuelos %d, comidas %d, devuelto %d veces",
				x.getKey(), e.que, e.lecciones, e.guiadas, e.puestos, e.premios, e.consuelos, e.comidas, e.devueltos));
		}
		return s.toString();
	}

	/** Lo que hay en un bloque (para comprobar la casa). */
	static boolean libre(ServerLevel nivel, BlockPos p) {
		BlockState s = nivel.getBlockState(p);
		return s.isAir() || s.canBeReplaced();
	}
}
