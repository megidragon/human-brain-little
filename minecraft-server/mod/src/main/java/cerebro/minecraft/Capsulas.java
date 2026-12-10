package cerebro.minecraft;

import net.minecraft.world.phys.Vec3;
import org.joml.Vector3d;

/**
 * El cuerpo de un bot como cápsulas (un segmento con un radio) para el tacto entre bots: el
 * tronco, la cabeza, y brazo, antebrazo, mano, muslo, pierna y pie de cada lado.  Cada cápsula
 * sabe qué parte de la piel cubre y cómo varía a lo largo de ella la coordenada u del mapa de la
 * piel (cerebro/interfaz/sentidos.py: u va de la raíz del miembro a su punta; en el tronco, de la
 * pelvis al cuello; v = 0,5 es la cara dorsal y 0 o 1 la ventral).  Los radios son medidas
 * elegidas del muñeco (Marioneta), en metros.
 *
 * <p>Guarda también dónde estaba cada extremo en el tic anterior, para saber a qué velocidad se
 * desliza un punto de la piel sobre otro (la caricia lenta es la que excita las fibras C táctiles).
 */
final class Capsulas {
	static final int TRONCO = 0, CABEZA = 1, BRAZO = 2, ANTEBRAZO = 4, MANO = 6, MUSLO = 8, PIERNA = 10, PIE = 12, N = 14;
	private static final String[] PARTE = {"tronco", "cabeza", "brazo", "brazo", "brazo", "brazo", "mano", "mano",
		"pierna", "pierna", "pierna", "pierna", "pie", "pie"};
	private static final double[] RADIO = {0.15, 0.13, 0.055, 0.055, 0.045, 0.045, 0.04, 0.04, 0.08, 0.08, 0.065, 0.065, 0.05, 0.05};
	/** u del mapa de la piel en el extremo a y en el b de cada cápsula. */
	private static final double[] UA = {0.0, 0.0, 0.0, 0.0, 0.5, 0.5, 0.6, 0.6, 1.0, 1.0, 0.5, 0.5, 0.0, 0.0};
	private static final double[] UB = {1.0, 0.0, 0.5, 0.5, 1.0, 1.0, 1.0, 1.0, 0.5, 0.5, 0.0, 0.0, 1.0, 1.0};

	final Vector3d[] a = new Vector3d[N], b = new Vector3d[N];
	private final Vector3d[] aAntes = new Vector3d[N], bAntes = new Vector3d[N];
	private final Vector3d frente = new Vector3d(), izquierda = new Vector3d(), cabFrente = new Vector3d(), cabArriba = new Vector3d(),
		cabIzquierda = new Vector3d();
	private boolean hayAntes;
	/** Tics que quedan sin velocidades tras un salto (ver olvidar). */
	private int olvido;

	Capsulas() {
		for (int i = 0; i < N; i++) {
			this.a[i] = new Vector3d();
			this.b[i] = new Vector3d();
			this.aAntes[i] = new Vector3d();
			this.bAntes[i] = new Vector3d();
		}
	}

	static double radio(int i) {
		return RADIO[i];
	}

	/** Coloca las cápsulas según la cinemática (o: el punto de los pies del jugador). */
	void desde(Cinematica c, Vec3 o) {
		this.pon(TRONCO, c.pelvis, c.cuello, o);
		this.pon(CABEZA, c.cabeza, c.cabeza, o);
		for (int l = 0; l < 2; l++) {
			this.pon(BRAZO + l, c.hombro[l], c.codo[l], o);
			this.pon(ANTEBRAZO + l, c.codo[l], c.muneca[l], o);
			this.pon(MANO + l, c.muneca[l], c.dedos[l], o);
			this.pon(MUSLO + l, c.cadera[l], c.rodilla[l], o);
			this.pon(PIERNA + l, c.rodilla[l], c.tobillo[l], o);
			this.pon(PIE + l, c.tobillo[l], c.punta[l], o);
		}
		this.frente.set(c.adelante);
		this.izquierda.set(c.izquierda);
		this.cabFrente.set(c.cabAdelante);
		this.cabArriba.set(c.cabArriba);
		this.cabIzquierda.set(c.cabIzquierda);
	}

	private void pon(int i, Vector3d p, Vector3d q, Vec3 o) {
		this.a[i].set(p).add(o.x, o.y, o.z);
		this.b[i].set(q).add(o.x, o.y, o.z);
	}

	/** Al terminar el tic: lo de ahora pasa a ser lo de antes (para las velocidades). */
	void guardarAntes() {
		for (int i = 0; i < N; i++) {
			this.aAntes[i].set(this.a[i]);
			this.bAntes[i].set(this.b[i]);
		}
		this.hayAntes = this.olvido == 0;
		this.olvido = Math.max(0, this.olvido - 1);
	}

	/**
	 * Tras un salto (traerlo, sentarlo, soltarlo en su sitio): sin velocidades en este tic ni en el
	 * siguiente.  Si el salto llega a mitad de tic, las cápsulas de este tic aún llevan la postura y el
	 * giro de antes en el sitio nuevo, y el siguiente las vería moverse de golpe.
	 */
	void olvidar() {
		this.hayAntes = false;
		this.olvido = 1;
	}

	/** Velocidad (m/s) del punto de la cápsula i en el parámetro t (0 en a, 1 en b). */
	Vector3d velocidad(int i, double t, Vector3d out) {
		if (!this.hayAntes) {
			return out.zero();
		}
		double va = 1.0 - t;
		out.set(this.a[i]).sub(this.aAntes[i]).mul(va * 20.0);
		return out.add(new Vector3d(this.b[i]).sub(this.bAntes[i]).mul(t * 20.0));
	}

	/** Punto del eje de la cápsula i más cercano a p: el parámetro t (0-1). */
	double parametro(int i, Vector3d p) {
		Vector3d ab = new Vector3d(this.b[i]).sub(this.a[i]);
		double l2 = ab.lengthSquared();
		return l2 < 1e-9 ? 0.0 : Datos.acota(new Vector3d(p).sub(this.a[i]).dot(ab) / l2, 0.0, 1.0);
	}

	Vector3d puntoEje(int i, double t, Vector3d out) {
		return out.set(this.a[i]).lerp(this.b[i], t);
	}

	/**
	 * Dónde cae en la piel un punto de contacto sobre la cápsula i: {parte, lado, u, v}.  En la
	 * cabeza, la frente y los párpados son la oftálmica, las mejillas la maxilar, el mentón la
	 * mandibular y la nuca, el extremo del tronco.
	 */
	Object[] piel(int i, double t, Vector3d punto) {
		Vector3d eje = this.puntoEje(i, t, new Vector3d());
		Vector3d r = new Vector3d(punto).sub(eje);
		if (i == CABEZA) {
			String lado = r.dot(this.cabIzquierda) >= 0 ? "I" : "D";
			if (r.dot(this.cabFrente) < -0.03) {
				return new Object[]{"tronco", lado, 1.0, 0.5};
			}
			double h = r.dot(this.cabArriba);
			String rama = h > 0.04 ? "V1_oftalmica" : h > -0.04 ? "V2_maxilar" : "V3_mandibular";
			return new Object[]{rama, lado, 0.5, 0.5};
		}
		String lado = i == TRONCO ? (r.dot(this.izquierda) >= 0 ? "I" : "D") : ((i - BRAZO) % 2 == 0 ? "I" : "D");
		double u = UA[i] + (UB[i] - UA[i]) * t;
		double v = r.dot(this.frente) >= 0 ? 0.0 : 0.5;           // por delante, ventral; por detrás, dorsal
		return new Object[]{PARTE[i], lado, u, v};
	}

	/**
	 * Distancia entre los ejes de dos cápsulas y los parámetros de sus puntos más cercanos:
	 * {d, s, t} (s en la cápsula i de este cuerpo, t en la j del otro).  Ericson, Real-Time Collision
	 * Detection, 5.1.9.
	 */
	double[] cercania(int i, Capsulas otro, int j) {
		Vector3d p1 = this.a[i], q1 = this.b[i], p2 = otro.a[j], q2 = otro.b[j];
		Vector3d d1 = new Vector3d(q1).sub(p1), d2 = new Vector3d(q2).sub(p2), r = new Vector3d(p1).sub(p2);
		double a = d1.lengthSquared(), e = d2.lengthSquared(), f = d2.dot(r);
		double s, t;
		if (a <= 1e-9 && e <= 1e-9) {
			s = t = 0.0;
		} else if (a <= 1e-9) {
			s = 0.0;
			t = Datos.acota(f / e, 0.0, 1.0);
		} else {
			double c = d1.dot(r);
			if (e <= 1e-9) {
				t = 0.0;
				s = Datos.acota(-c / a, 0.0, 1.0);
			} else {
				double b = d1.dot(d2), den = a * e - b * b;
				s = den > 1e-12 ? Datos.acota((b * f - c * e) / den, 0.0, 1.0) : 0.0;
				t = (b * s + f) / e;
				if (t < 0.0) {
					t = 0.0;
					s = Datos.acota(-c / a, 0.0, 1.0);
				} else if (t > 1.0) {
					t = 1.0;
					s = Datos.acota((b - c) / a, 0.0, 1.0);
				}
			}
		}
		Vector3d c1 = new Vector3d(p1).fma(s, d1), c2 = new Vector3d(p2).fma(t, d2);
		return new double[]{c1.distance(c2), s, t};
	}
}
