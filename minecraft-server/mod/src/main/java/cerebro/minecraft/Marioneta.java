package cerebro.minecraft;

import com.mojang.math.Transformation;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.Display;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityTypes;
import net.minecraft.world.item.DyeColor;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.Vec3;
import org.joml.Matrix3f;
import org.joml.Quaternionf;
import org.joml.Vector3d;
import org.joml.Vector3f;

import java.util.ArrayList;
import java.util.List;

/**
 * Lo que los demás ven del bot: un muñeco articulado hecho con entidades de visualización
 * (bloques escalados), con codos, rodillas, muñecas, cabeza con ojos y boca que se abre, y lo
 * que tiene en cada mano.  El jugador de Minecraft que lleva su física es invisible.
 */
final class Marioneta {
	private static final BlockState PIEL = terracota(DyeColor.WHITE);
	private static final BlockState PANTALON = terracota(DyeColor.BLUE);
	private static final BlockState ZAPATO = terracota(DyeColor.BROWN);
	private static final BlockState NEGRO = hormigon(DyeColor.BLACK);
	private static final BlockState[] CAMISA = {
		hormigon(DyeColor.LIGHT_BLUE), hormigon(DyeColor.YELLOW), hormigon(DyeColor.LIME), hormigon(DyeColor.PINK),
		hormigon(DyeColor.ORANGE), hormigon(DyeColor.PURPLE), hormigon(DyeColor.CYAN), hormigon(DyeColor.RED)};
	private static final BlockState[] PELO = {lana(DyeColor.BROWN), lana(DyeColor.BLACK), lana(DyeColor.YELLOW), lana(DyeColor.ORANGE)};

	private static BlockState terracota(DyeColor c) {
		return Blocks.DYED_TERRACOTTA.pick(c).defaultBlockState();
	}

	private static BlockState hormigon(DyeColor c) {
		return Blocks.CONCRETE.pick(c).defaultBlockState();
	}

	private static BlockState lana(DyeColor c) {
		return Blocks.WOOL.pick(c).defaultBlockState();
	}

	// piezas (en este orden)
	static final int PELVIS = 0, TRONCO = 1, CABEZA = 2, PELO_P = 3, OJO_I = 4, OJO_D = 5, BOCA = 6,
		MUSLO = 7, PIERNA = 9, PIE = 11, BRAZO = 13, ANTEBRAZO = 15, MANO = 17, N_BLOQUES = 19;

	private final Bots bots;
	private final int color;
	private final Display.BlockDisplay[] bloques = new Display.BlockDisplay[N_BLOQUES];
	private final BlockState[] estados = new BlockState[N_BLOQUES];
	/** La última transformación mandada de cada pieza: traslación (3), giro (4) y escala (3). */
	private final float[][] ultima = new float[N_BLOQUES + 2][];
	private final Display.ItemDisplay[] objetos = new Display.ItemDisplay[2];
	private final ItemStack[] objetoMostrado = {ItemStack.EMPTY, ItemStack.EMPTY};
	private Display.TextDisplay texto;
	private String textoMostrado = "";
	private boolean ojosCerrados;
	private ServerLevel nivel;

	Marioneta(Bots bots, int color) {
		this.bots = bots;
		this.color = Math.floorMod(color, CAMISA.length);
	}

	boolean existe() {
		return this.nivel != null;
	}

	ServerLevel nivel() {
		return this.nivel;
	}

	List<Entity> piezas() {
		List<Entity> l = new ArrayList<>();
		for (Entity e : this.bloques) {
			if (e != null) {
				l.add(e);
			}
		}
		for (Entity e : this.objetos) {
			if (e != null) {
				l.add(e);
			}
		}
		if (this.texto != null) {
			l.add(this.texto);
		}
		return l;
	}

	void crear(ServerLevel nivel, Vec3 o) {
		this.quitar();
		this.nivel = nivel;
		BlockState camisa = CAMISA[this.color];
		BlockState pelo = PELO[this.color % PELO.length];
		BlockState[] estado = new BlockState[N_BLOQUES];
		estado[PELVIS] = PANTALON;
		estado[TRONCO] = camisa;
		estado[CABEZA] = PIEL;
		estado[PELO_P] = pelo;
		estado[OJO_I] = estado[OJO_D] = estado[BOCA] = NEGRO;
		for (int l = 0; l < 2; l++) {
			estado[MUSLO + l] = PANTALON;
			estado[PIERNA + l] = PANTALON;
			estado[PIE + l] = ZAPATO;
			estado[BRAZO + l] = camisa;
			estado[ANTEBRAZO + l] = PIEL;
			estado[MANO + l] = PIEL;
		}
		for (int i = 0; i < N_BLOQUES; i++) {
			Display.BlockDisplay d = new Display.BlockDisplay(EntityTypes.BLOCK_DISPLAY, nivel);
			d.setBlockState(estado[i]);
			this.estados[i] = estado[i];
			this.bloques[i] = this.preparar(d, o);
		}
		for (int l = 0; l < 2; l++) {
			Display.ItemDisplay d = new Display.ItemDisplay(EntityTypes.ITEM_DISPLAY, nivel);
			this.objetos[l] = this.preparar(d, o);
			this.objetoMostrado[l] = ItemStack.EMPTY;
		}
		Display.TextDisplay t = new Display.TextDisplay(EntityTypes.TEXT_DISPLAY, nivel);
		t.setBillboardConstraints(Display.BillboardConstraints.CENTER);
		t.setBackgroundColor(0x40000000);
		this.texto = this.preparar(t, o.add(0, 2.2, 0));
		this.textoMostrado = "";
		this.ojosCerrados = false;
		java.util.Arrays.fill(this.ultima, null);
	}

	private <T extends Display> T preparar(T d, Vec3 o) {
		d.setPos(o.x, o.y, o.z);
		d.setTransformationInterpolationDuration(2);
		d.setPosRotInterpolationDuration(2);
		d.setShadowRadius(0.0F);
		d.addTag(CerebroMod.ETIQUETA);
		this.bots.registrarPieza(d);
		this.nivel.addFreshEntity(d);
		return d;
	}

	void quitar() {
		for (Entity e : this.piezas()) {
			this.bots.olvidarPieza(e);
			e.discard();
		}
		java.util.Arrays.fill(this.bloques, null);
		this.objetos[0] = this.objetos[1] = null;
		this.texto = null;
		this.nivel = null;
	}

	/** Coloca cada pieza según la cinemática.  `o` es el punto de los pies del jugador. */
	void actualizar(Vec3 o, Cinematica c, ItemStack izq, ItemStack der, String rotulo, boolean ojosCerrados) {
		if (this.nivel == null) {
			return;
		}
		if (ojosCerrados != this.ojosCerrados) {                 // párpados: los ojos se tapan con piel
			this.estados[OJO_I] = this.estados[OJO_D] = ojosCerrados ? PIEL : NEGRO;
			this.bloques[OJO_I].setBlockState(this.estados[OJO_I]);
			this.bloques[OJO_D].setBlockState(this.estados[OJO_D]);
			this.ojosCerrados = ojosCerrados;
		}
		for (Entity e : this.piezas()) {
			if (e.position().distanceToSqr(o) > 1e-8 && e != this.texto) {
				e.setPos(o.x, o.y, o.z);
			}
		}
		Vector3d tmp = new Vector3d();
		Vector3d x = new Vector3d(), y = new Vector3d(), z = new Vector3d();

		// pelvis y tronco
		this.caja(PELVIS, tmp.set(c.pelvis).fma(0.02, c.troncoArriba), c.izquierda, new Vector3d(0, 1, 0), 0.30, 0.18, 0.18);
		Vector3d centroTronco = new Vector3d(c.pelvis).add(c.cuello).mul(0.5).fma(0.04, c.troncoArriba);
		this.caja(TRONCO, centroTronco, c.izquierda, c.troncoArriba, 0.36, Cinematica.TRONCO_L - 0.04, 0.20);

		// cabeza, pelo, ojos y boca en los ejes de la cabeza
		double s = Cinematica.CABEZA;
		this.cajaEjes(CABEZA, c.cabeza, c.cabIzquierda, c.cabArriba, c.cabAdelante, s, s, s);
		this.cajaEjes(PELO_P, tmp.set(c.cabeza).fma(s / 2 + 0.015, c.cabArriba).fma(-0.03, c.cabAdelante),
			c.cabIzquierda, c.cabArriba, c.cabAdelante, s + 0.03, 0.05, s - 0.03);
		for (int l = 0; l < 2; l++) {
			double lat = l == Cinematica.IZQ ? 0.055 : -0.055;
			this.cajaEjes(OJO_I + l, tmp.set(c.cabeza).fma(s / 2 + 0.005, c.cabAdelante).fma(0.03, c.cabArriba).fma(lat, c.cabIzquierda),
				c.cabIzquierda, c.cabArriba, c.cabAdelante, 0.04, 0.045, 0.012);
		}
		double abre = 0.012 + 0.07 * Datos.acota((c.mandibula - 0.15) / 0.85, 0.0, 1.0);
		this.cajaEjes(BOCA, tmp.set(c.cabeza).fma(s / 2 + 0.005, c.cabAdelante).fma(-0.06, c.cabArriba),
			c.cabIzquierda, c.cabArriba, c.cabAdelante, 0.08, abre, 0.012);

		// piernas y brazos: cada segmento de una articulación a la siguiente
		for (int l = 0; l < 2; l++) {
			this.segmento(MUSLO + l, c.cadera[l], c.rodilla[l], c.izquierda, 0.16, 0.17);
			this.segmento(PIERNA + l, c.rodilla[l], c.tobillo[l], c.izquierda, 0.13, 0.14);
			this.segmento(PIE + l, c.tobillo[l], c.punta[l], c.izquierda, 0.11, 0.08);
			this.segmento(BRAZO + l, c.hombro[l], c.codo[l], c.izquierda, 0.11, 0.11);
			this.segmento(ANTEBRAZO + l, c.codo[l], c.muneca[l], c.izquierda, 0.09, 0.09);
			double cierre = c.cierre(l);
			this.segmento(MANO + l, c.muneca[l], c.dedos[l], c.izquierda, 0.09, 0.05 + 0.05 * cierre);
		}

		// lo que tiene en cada mano
		ItemStack[] mano = {izq, der};
		for (int l = 0; l < 2; l++) {
			Display.ItemDisplay d = this.objetos[l];
			if (!ItemStack.isSameItemSameComponents(mano[l], this.objetoMostrado[l]) || mano[l].getCount() != this.objetoMostrado[l].getCount()) {
				d.setItemStack(mano[l].copy());
				this.objetoMostrado[l] = mano[l].copy();
			}
			y.set(c.dedos[l]).sub(c.muneca[l]);
			if (y.lengthSquared() < 1e-9) {
				y.set(0, -1, 0);
			}
			y.normalize();
			x.set(c.izquierda);
			z.set(x).cross(y);
			this.poner(N_BLOQUES + l, d, c.mano[l], x, y, z, 0.32, 0.32, 0.32, true);
		}

		// rótulo con el nombre y el estado
		Vec3 sobre = o.add(c.cabeza.x, c.cabeza.y + 0.45, c.cabeza.z);
		if (this.texto.position().distanceToSqr(sobre) > 1e-6) {
			this.texto.setPos(sobre.x, sobre.y, sobre.z);
		}
		if (!rotulo.equals(this.textoMostrado)) {
			this.texto.setText(Component.literal(rotulo));
			this.textoMostrado = rotulo;
		}
	}

	/**
	 * Las piezas tal como las ven los jugadores, como cajas orientadas para la vista de los bots
	 * (`luz`: la luz que les llega).  En el cuerpo propio no entra la cabeza (los ojos están
	 * dentro); lo que lleva en las manos, como un cubo de 16 cm.
	 */
	void figuras(List<Vision.Orientada> lista, Vec3 o, float luz, boolean propio) {
		if (this.nivel == null) {
			return;
		}
		Vector3f u = new Vector3f(), v = new Vector3f(), w = new Vector3f();
		for (int i = 0; i < N_BLOQUES + 2; i++) {
			float[] f = this.ultima[i];
			if (f == null || (propio && i >= CABEZA && i <= BOCA)) {
				continue;
			}
			boolean objeto = i >= N_BLOQUES;
			ItemStack s = objeto ? this.objetoMostrado[i - N_BLOQUES] : ItemStack.EMPTY;
			if (objeto && s.isEmpty()) {
				continue;
			}
			Quaternionf q = new Quaternionf(f[3], f[4], f[5], f[6]);
			q.transform(u.set(1, 0, 0));
			q.transform(v.set(0, 1, 0));
			q.transform(w.set(0, 0, 1));
			Vector3d eu = new Vector3d(u.x, u.y, u.z), ev = new Vector3d(v.x, v.y, v.z), ew = new Vector3d(w.x, w.y, w.z);
			Vector3d centro = new Vector3d(o.x + f[0], o.y + f[1], o.z + f[2]);
			if (objeto) {
				lista.add(new Vision.Orientada(centro, eu, ev, ew, 0.08, 0.08, 0.08, Tablas.lumObjeto(s) * luz));
			} else {
				centro.fma(f[7] / 2.0, eu).fma(f[8] / 2.0, ev).fma(f[9] / 2.0, ew);     // el modelo ocupa [0,1]³
				lista.add(new Vision.Orientada(centro, eu, ev, ew, f[7] / 2.0, f[8] / 2.0, f[9] / 2.0,
					Vision.lumBloque(this.estados[i]) * luz));
			}
		}
	}

	/** Caja de un segmento de `a` a `b`, con su eje lateral en `lado` (perpendicular al plano del miembro). */
	private void segmento(int i, Vector3d a, Vector3d b, Vector3d lado, double ancho, double fondo) {
		Vector3d y = new Vector3d(b).sub(a);
		double largo = y.length();
		if (largo < 1e-6) {
			y.set(0, -1, 0);
			largo = 1e-3;
		} else {
			y.div(largo);
		}
		Vector3d centro = new Vector3d(a).add(b).mul(0.5);
		this.caja(i, centro, lado, y, ancho, largo, fondo);
	}

	private void caja(int i, Vector3d centro, Vector3d lado, Vector3d eje, double ancho, double largo, double fondo) {
		Vector3d y = new Vector3d(eje).normalize();
		Vector3d x = new Vector3d(lado).fma(-lado.dot(y), y);
		if (x.lengthSquared() < 1e-9) {
			x.set(1, 0, 0);
		}
		x.normalize();
		Vector3d z = new Vector3d(x).cross(y);
		this.poner(i, this.bloques[i], centro, x, y, z, ancho, largo, fondo, false);
	}

	private void cajaEjes(int i, Vector3d centro, Vector3d x, Vector3d y, Vector3d z, double sx, double sy, double sz) {
		this.poner(i, this.bloques[i], centro, x, y, z, sx, sy, sz, false);
	}

	/** Pone una pieza: el cubo unidad del modelo, escalado y girado a los ejes (x, y, z) y centrado en `centro`. */
	private void poner(int i, Display d, Vector3d centro, Vector3d x, Vector3d y, Vector3d z, double sx, double sy, double sz, boolean centrado) {
		Quaternionf rot = new Matrix3f((float) x.x, (float) x.y, (float) x.z, (float) y.x, (float) y.y, (float) y.z,
			(float) z.x, (float) z.y, (float) z.z).getNormalizedRotation(new Quaternionf());
		Vector3d t = new Vector3d(centro);
		if (!centrado) {                                   // el modelo de un bloque ocupa [0,1]³
			t.fma(-sx / 2, x).fma(-sy / 2, y).fma(-sz / 2, z);
		}
		float[] firma = {(float) t.x, (float) t.y, (float) t.z, rot.x, rot.y, rot.z, rot.w, (float) sx, (float) sy, (float) sz};
		float[] antes = this.ultima[i];
		if (antes != null) {
			boolean igual = true;
			for (int k = 0; k < firma.length && igual; k++) {
				igual = Math.abs(firma[k] - antes[k]) < 2e-3F;
			}
			if (igual) {
				return;
			}
		}
		this.ultima[i] = firma;
		d.setTransformation(new Transformation(new Vector3f(firma[0], firma[1], firma[2]), rot,
			new Vector3f((float) sx, (float) sy, (float) sz), null));
		d.setTransformationInterpolationDelay(0);
	}
}
