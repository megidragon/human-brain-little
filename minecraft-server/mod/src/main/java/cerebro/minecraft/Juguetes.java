package cerebro.minecraft;

import com.mojang.math.Transformation;
import net.minecraft.core.BlockPos;
import net.minecraft.core.component.DataComponents;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.entity.Display;
import net.minecraft.world.entity.EntityTypes;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.item.DyeColor;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;
import org.joml.Quaternionf;
import org.joml.Vector3d;
import org.joml.Vector3f;

import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Random;

/**
 * Juguetes que responden a lo que hace el bebé: lo que se mueve o suena porque él se movió.
 *
 * <ul>
 *   <li>El sonajero (un fragmento de amatista que se llama así): en la mano, suena cada vez que la
 *       mano se agita (más de 0,6 m/s respecto del hombro en 200 ms), más fuerte cuanto más deprisa.</li>
 *   <li>El móvil de la cuna: tres piezas de colores colgadas a medio metro sobre la cara del bebé
 *       tumbado, atadas con una cinta a su tobillo derecho (el paradigma de Rovee y Rovee, 1969).
 *       Cada patada de esa pierna (el tobillo, a más de 0,4 m/s respecto de la cadera en 200 ms: la
 *       holgura de la cinta) lo hace girar más deprisa, y cada octavo de vuelta toca la nota
 *       siguiente de su caja de música.  Sin la cinta, se para poco a poco.</li>
 *   <li>El juguete que enseña la Madre: un objeto flotando delante de los ojos del bebé (lo mueve ella).</li>
 * </ul>
 *
 * <p>Es la contingencia entre la acción propia y lo que pasa después lo que un recién nacido
 * aprende pronto (Rovee-Collier; Watson 1972) y lo que, según Redgrave y Gurney (2006), señalan
 * las descargas cortas de dopamina que provoca un suceso inesperado a través del colículo superior.
 * Umbrales, ganancias y melodía son valores elegidos.
 */
final class Juguetes {
	static final String SONAJERO = "Sonajero";
	/** La caja de música del móvil: semitonos sobre la nota más grave de la campanilla (una nota por octavo de vuelta). */
	private static final int[] CAJA = {12, 16, 19, 16, 14, 17, 21, 17, 12, 16, 19, 24, 21, 19, 17, 14};
	private static final BlockState[] COLORES = {Blocks.CONCRETE.pick(DyeColor.RED).defaultBlockState(),
		Blocks.CONCRETE.pick(DyeColor.YELLOW).defaultBlockState(), Blocks.CONCRETE.pick(DyeColor.BLUE).defaultBlockState()};
	private static final double LADO = 0.08;

	private final Bots bots;
	private final Random azar = new Random(11L);
	/** La sacudida de la mano (m/s en 200 ms) a partir de la que suena el sonajero. */
	private static final double SACUDIDA = 0.8;
	/** La holgura de la cinta del móvil: lo que la pierna se mueve sin tirar de él (m/s en 200 ms). */
	static final double HOLGURA = 0.4;
	/** Cuánto acelera el móvil (radianes por tic) cada m/s de la pierna por encima de la holgura. */
	private static final double EMPUJE = 0.06;

	/** Lo que se agita cada mano mientras una sostiene el sonajero: si aprende a agitar esa mano, se moverá más que la otra. */
	private static final class Agitar {
		int tics, sonidos, encima06, encima10, encima15;
		double conEl, otra;
	}

	private final Map<String, Movil> moviles = new HashMap<>();
	private final Map<String, Agitar> agitar = new HashMap<>();
	private final Map<String, Long> esperaSonajero = new HashMap<>();
	private final Map<String, Long> ultimoSonajero = new HashMap<>();
	private final Map<String, Integer> sonidos = new HashMap<>();
	private Display.ItemDisplay flotante;
	private ItemStack flotanteObjeto = ItemStack.EMPTY;
	private Vector3d flotantePos;

	Juguetes(Bots bots) {
		this.bots = bots;
	}

	static ItemStack sonajero() {
		ItemStack s = new ItemStack(Items.AMETHYST_SHARD);
		s.set(DataComponents.CUSTOM_NAME, Component.literal(SONAJERO));
		return s;
	}

	static boolean esSonajero(ItemStack s) {
		if (!s.is(Items.AMETHYST_SHARD)) {
			return false;
		}
		Component n = s.get(DataComponents.CUSTOM_NAME);
		return n != null && SONAJERO.equals(n.getString());
	}

	/** Cada tic, tras moverse los cuerpos: el sonajero de cada mano y los móviles. */
	void tic(long t) {
		for (Bot b : this.bots.lista()) {
			if (b.jugador == null || b.jugador.isDeadOrDying()) {
				continue;
			}
			ServerLevel nivel = b.jugador.level();
			Vec3 o = b.jugador.position();
			int conEl = esSonajero(b.enMano(Cinematica.IZQ)) ? Cinematica.IZQ : esSonajero(b.enMano(Cinematica.DER)) ? Cinematica.DER : -1;
			Agitar ag = this.agitar.get(b.nombre);
			if (conEl >= 0) {
				if (ag == null) {
					ag = new Agitar();
					this.agitar.put(b.nombre, ag);
				}
				double v = b.sacudida[conEl];
				ag.tics++;
				ag.conEl += v;
				ag.otra += b.sacudida[1 - conEl];
				ag.encima06 += v > 0.6 ? 1 : 0;
				ag.encima10 += v > 1.0 ? 1 : 0;
				ag.encima15 += v > 1.5 ? 1 : 0;
			} else if (ag != null) {
				this.agitar.remove(b.nombre);
				if (ag.tics >= 20) {
					CerebroMod.LOG.info("Juguetes: sonajero de {}: {} sonidos en {} s; la mano que lo lleva {} m/s (por encima de 0,6, 1 y 1,5 m/s "
						+ "el {}, el {} y el {} % del tiempo), la otra {} m/s", b.nombre, ag.sonidos, ag.tics / 20,
						String.format(Locale.ROOT, "%.3f", ag.conEl / ag.tics), Math.round(100.0 * ag.encima06 / ag.tics),
						Math.round(100.0 * ag.encima10 / ag.tics), Math.round(100.0 * ag.encima15 / ag.tics),
						String.format(Locale.ROOT, "%.3f", ag.otra / ag.tics));
				}
			}
			for (int l = 0; l < 2; l++) {
				// la mano respecto del hombro en 200 ms: suena al agitarla él, no con el temblor ni porque lo lleven o lo giren
				if (!esSonajero(b.enMano(l))) {
					continue;
				}
				double v = b.sacudida[l];
				long espera = this.esperaSonajero.getOrDefault(b.nombre + l, 0L);
				if (v > SACUDIDA && v < 8.0 && t >= espera) {
					Vector3d mano = new Vector3d(b.cin.mano[l]).add(o.x, o.y, o.z);
					float vol = (float) (0.3 + 0.5 * Math.min(1.0, (v - SACUDIDA) / 1.5));
					nivel.playSound(null, mano.x, mano.y, mano.z, SoundEvents.AMETHYST_BLOCK_CHIME, SoundSource.NEUTRAL, vol,
						(float) (0.9 + 0.4 * this.azar.nextDouble()));
					this.esperaSonajero.put(b.nombre + l, t + 3);
					this.ultimoSonajero.put(b.nombre, t);
					this.sonidos.merge(b.nombre, 1, Integer::sum);
					if (ag != null) {
						ag.sonidos++;
					}
				}
			}
			Movil m = this.moviles.get(b.nombre);
			if (m != null) {
				m.tic(t, b);
			}
		}
	}

	/** El último tic en que sonó el sonajero de este bebé. */
	long ultimoSonajero(Bot b) {
		return this.ultimoSonajero.getOrDefault(b.nombre, Long.MIN_VALUE / 2);
	}

	/** Veces que sonó su sonajero desde la última pregunta (una fila del registro). */
	int sonidosDe(Bot b) {
		Integer n = this.sonidos.remove(b.nombre);
		return n == null ? 0 : n;
	}

	/** Los sonajeros que se cayeron cerca de `p` vuelven a la caja (la Madre los recoge). */
	void recogerSonajeros(ServerLevel nivel, Vec3 p) {
		AABB zona = new AABB(p.x - 16, p.y - 4, p.z - 16, p.x + 16, p.y + 6, p.z + 16);
		for (ItemEntity it : nivel.getEntitiesOfClass(ItemEntity.class, zona, e -> e.isAlive() && esSonajero(e.getItem()))) {
			it.discard();
		}
	}

	// ===================================================================== el móvil de la cuna

	/**
	 * Ata (o desata) la cinta del móvil al tobillo derecho del bebé.  El móvil se cuelga la primera
	 * vez, a 55 cm sobre sus ojos (tiene que estar tumbado); luego se queda allí, sobre su sitio en la cama.
	 */
	void atar(Bot b, boolean atar) {
		Movil m = this.moviles.get(b.nombre);
		if (atar && m == null) {
			if (b.jugador == null || b.asiento() == null || b.asiento().postura() != Cinematica.TUMBADO) {
				return;
			}
			Vec3 o = b.jugador.position();
			Vec3 centro = new Vec3(o.x + b.cin.ojos.x, o.y + b.cin.ojos.y + 0.55, o.z + b.cin.ojos.z);
			m = new Movil(b.jugador.level(), centro);
			this.moviles.put(b.nombre, m);
			CerebroMod.LOG.info("Juguetes: el móvil de {} cuelga sobre su sitio en la cama", b.nombre);
		}
		if (m != null) {
			if (atar && !m.atado) {
				m.desde = this.bots.server.getTickCount();
				m.patadas = m.otra = 0.0;
				m.tics = m.tirones = 0;
				m.notasSesion = 0;
			}
			if (!atar && m.atado) {
				int n = Math.max(1, m.tics);
				CerebroMod.LOG.info("Juguetes: móvil de {}: {} notas en {} s; pierna atada {} m/s (tira del móvil el {} % del tiempo), la otra {} m/s",
					b.nombre, m.notasSesion, m.tics / 20, String.format(Locale.ROOT, "%.3f", m.patadas / n),
					String.format(Locale.ROOT, "%.1f", 100.0 * m.tirones / n), String.format(Locale.ROOT, "%.3f", m.otra / n));
			}
			m.atado = atar;
		}
	}

	boolean atado(Bot b) {
		Movil m = this.moviles.get(b.nombre);
		return m != null && m.atado;
	}

	void desatarTodo() {
		for (Bot b : this.bots.lista()) {
			this.atar(b, false);
		}
	}

	private final class Movil {
		final ServerLevel nivel;
		final Vec3 centro;
		final Display.BlockDisplay[] piezas = new Display.BlockDisplay[3];
		final float[][] ultima = new float[3][];
		double angulo, omega, patadas, otra;
		boolean atado;
		int nota, tics, tirones, notasSesion;
		long desde;

		Movil(ServerLevel nivel, Vec3 centro) {
			this.nivel = nivel;
			this.centro = centro;
			for (int i = 0; i < 3; i++) {
				Display.BlockDisplay d = new Display.BlockDisplay(EntityTypes.BLOCK_DISPLAY, nivel);
				d.setBlockState(COLORES[i]);
				d.setPos(centro.x, centro.y, centro.z);
				d.setTransformationInterpolationDuration(2);
				d.setShadowRadius(0.0F);
				d.addTag(CerebroMod.ETIQUETA);
				Juguetes.this.bots.registrarPieza(d);
				nivel.addFreshEntity(d);
				this.piezas[i] = d;
			}
			this.dibujar();
		}

		void tic(long t, Bot b) {
			if (this.atado) {
				// la cinta: lo que la pierna derecha se mueve más allá de la holgura tira del móvil (con rozamiento)
				double d = b.pierna[Cinematica.DER], tiron = Math.max(0.0, d - HOLGURA);
				this.omega = 0.95 * this.omega + EMPUJE * tiron;
				this.patadas += d;
				this.otra += b.pierna[Cinematica.IZQ];
				this.tirones += tiron > 0.0 ? 1 : 0;
				this.tics++;
			} else {
				this.omega *= 0.95;
			}
			this.omega = Math.min(this.omega, 0.2);
			double antes = this.angulo;
			this.angulo += this.omega;
			if (Math.floor(this.angulo / (Math.PI / 4.0)) > Math.floor(antes / (Math.PI / 4.0))) {
				float tono = (float) Math.pow(2.0, (CAJA[this.nota % CAJA.length] - 12) / 12.0);
				this.nota++;
				if (this.atado) {
					this.notasSesion++;
				}
				this.nivel.playSound(null, this.centro.x, this.centro.y, this.centro.z, SoundEvents.NOTE_BLOCK_CHIME, SoundSource.NEUTRAL,
					0.35F, tono);
			}
			if (this.omega > 1e-4) {
				this.dibujar();
			}
		}

		Vector3d pieza(int i) {
			double a = this.angulo + i * 2.0 * Math.PI / 3.0;
			return new Vector3d(this.centro.x + 0.12 * Math.cos(a), this.centro.y - 0.03 * i + 0.01 * Math.sin(2.0 * a + i),
				this.centro.z + 0.12 * Math.sin(a));
		}

		void dibujar() {
			for (int i = 0; i < 3; i++) {
				Vector3d p = this.pieza(i);
				float[] f = {(float) (p.x - this.centro.x - LADO / 2), (float) (p.y - this.centro.y - LADO / 2),
					(float) (p.z - this.centro.z - LADO / 2)};
				float[] u = this.ultima[i];
				if (u != null && Math.abs(u[0] - f[0]) < 2e-3F && Math.abs(u[1] - f[1]) < 2e-3F && Math.abs(u[2] - f[2]) < 2e-3F) {
					continue;
				}
				this.ultima[i] = f;
				this.piezas[i].setTransformation(new Transformation(new Vector3f(f[0], f[1], f[2]), new Quaternionf(),
					new Vector3f((float) LADO, (float) LADO, (float) LADO), null));
				this.piezas[i].setTransformationInterpolationDelay(0);
			}
		}

		void quitar() {
			for (Display.BlockDisplay d : this.piezas) {
				if (d != null) {
					Juguetes.this.bots.olvidarPieza(d);
					d.discard();
				}
			}
		}
	}

	// ===================================================================== el juguete que enseña la Madre

	void mostrar(ServerLevel nivel, ItemStack objeto, Vector3d p) {
		if (this.flotante == null || !this.flotante.isAlive() || this.flotante.level() != nivel) {
			this.ocultar();
			Display.ItemDisplay d = new Display.ItemDisplay(EntityTypes.ITEM_DISPLAY, nivel);
			d.setPos(p.x, p.y, p.z);
			d.setPosRotInterpolationDuration(2);
			d.setShadowRadius(0.0F);
			d.setTransformation(new Transformation(new Vector3f(), new Quaternionf(), new Vector3f(0.25F, 0.25F, 0.25F), null));
			d.addTag(CerebroMod.ETIQUETA);
			this.bots.registrarPieza(d);
			nivel.addFreshEntity(d);
			this.flotante = d;
			this.flotanteObjeto = ItemStack.EMPTY;
		}
		if (!ItemStack.isSameItemSameComponents(objeto, this.flotanteObjeto)) {
			this.flotante.setItemStack(objeto.copy());
			this.flotanteObjeto = objeto.copy();
		}
		this.flotante.setPos(p.x, p.y, p.z);
		this.flotantePos = new Vector3d(p);
	}

	void ocultar() {
		if (this.flotante != null) {
			this.bots.olvidarPieza(this.flotante);
			this.flotante.discard();
			this.flotante = null;
		}
		this.flotantePos = null;
		this.flotanteObjeto = ItemStack.EMPTY;
	}

	// ===================================================================== lo que ven los bots

	/** Las piezas de los móviles y el juguete flotante, como cajas para la vista de los bots. */
	void figuras(List<Vision.Orientada> lista, ServerLevel nivel, Vector3d punto, double alcance) {
		Vector3d x = new Vector3d(1, 0, 0), y = new Vector3d(0, 1, 0), z = new Vector3d(0, 0, 1);
		for (Movil m : this.moviles.values()) {
			if (m.nivel != nivel || m.centro.distanceToSqr(punto.x, punto.y, punto.z) > alcance * alcance) {
				continue;
			}
			float luz = Bot.luz(nivel, BlockPos.containing(m.centro));
			for (int i = 0; i < 3; i++) {
				lista.add(new Vision.Orientada(m.pieza(i), x, y, z, LADO / 2, LADO / 2, LADO / 2, Vision.lumBloque(COLORES[i]) * luz));
			}
		}
		if (this.flotantePos != null && this.flotante != null && this.flotante.level() == nivel) {
			float luz = Bot.luz(nivel, BlockPos.containing(this.flotantePos.x, this.flotantePos.y, this.flotantePos.z));
			lista.add(new Vision.Orientada(new Vector3d(this.flotantePos), x, y, z, 0.07, 0.07, 0.07,
				Tablas.lumObjeto(this.flotanteObjeto) * luz));
		}
	}

	/** Al parar el servidor: fuera las piezas (se vuelven a colgar al atar la cinta). */
	void quitar() {
		for (Movil m : this.moviles.values()) {
			m.quitar();
		}
		this.moviles.clear();
		this.ocultar();
	}
}
