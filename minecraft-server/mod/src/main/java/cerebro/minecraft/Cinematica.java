package cerebro.minecraft;

import org.joml.Vector3d;

/**
 * El cuerpo articulado del bot: de los ángulos que ordena la red a la posición de cada parte
 * (cinemática directa), la marcha que producen las piernas y el sitio de la cabeza, los ojos,
 * la boca y las manos.
 *
 * <p>Cada articulación del genoma (cerebro/genoma/salidas.py, SEGMENTOS) es de un grado de
 * libertad, flexión-extensión, con su ángulo normalizado q en -1..+1 (+ = flexión) que calcula
 * el esqueleto del cuerpo a partir de sus dos músculos.  Así cada miembro se mueve en un plano
 * paralelo al plano sagital: hombro, codo, muñeca y dedos de cada brazo, cadera, rodilla y
 * tobillo de cada pierna, y el tronco.  Los dos lados son independientes.
 *
 * <p>Todas las medidas, los rangos articulares y la regla de la marcha son PARÁMETROS ELEGIDOS
 * (un cuerpo humano de 1,8 m, el alto del jugador de Minecraft), no datos de la base de
 * conocimiento.  El ángulo q = 0, el de los dos músculos en equilibrio, se hace corresponder
 * con la postura neutra de un cuerpo relajado (caderas, rodillas y codos algo doblados).
 *
 * <p>Posiciones: relativas al punto de los pies del jugador (O), en los ejes del mundo.
 *
 * <p>Posturas (las pone el mundo, Bot): de pie (la marcha de siempre); sentado (O es el punto
 * del asiento: la cadera queda a 10 cm sobre él y no hay marcha); tumbado boca arriba (O es el
 * centro del colchón: se calcula la postura de pie y se gira entera, de modo que lo que de pie
 * va hacia arriba va hacia la cabecera y lo que va hacia delante, hacia el techo).
 */
final class Cinematica {
	static final int DE_PIE = 0, SENTADO = 1, TUMBADO = 2;
	static final String[] POSTURAS = {"de_pie", "sentado", "tumbado"};
	/** Altura de la cadera sobre el asiento (sentado) y sobre el colchón (tumbado), en metros. */
	static final double CADERA_SENTADO = 0.10, CADERA_TUMBADO = 0.12;
	static final String[] SEGMENTOS = {"dedos_pie", "tobillo", "rodilla", "cadera", "tronco", "cuello", "hombro", "codo", "muneca", "dedos_mano"};
	static final int DEDOS_PIE = 0, TOBILLO = 1, RODILLA = 2, CADERA = 3, TRONCO = 4, CUELLO = 5, HOMBRO = 6, CODO = 7, MUNECA = 8, DEDOS_MANO = 9;
	static final String[] LADOS = {"I", "D"};
	static final int IZQ = 0, DER = 1;

	/** Rango de cada articulación en grados: {q = -1 (extensión), q = 0 (reposo), q = +1 (flexión)}. */
	private static final double[][] RANGO = new double[10][];

	static {
		RANGO[DEDOS_PIE] = new double[]{-30, 0, 30};
		RANGO[TOBILLO] = new double[]{-25, 0, 40};   // - baja la punta del pie, + la sube (el flexor del genoma es el tibial anterior)
		RANGO[RODILLA] = new double[]{0, 40, 140};
		RANGO[CADERA] = new double[]{-20, 30, 120};
		RANGO[TRONCO] = new double[]{-25, 0, 80};
		RANGO[CUELLO] = new double[]{-40, 0, 50};
		RANGO[HOMBRO] = new double[]{-50, 20, 170};
		RANGO[CODO] = new double[]{0, 60, 145};
		RANGO[MUNECA] = new double[]{-60, 0, 70};
		RANGO[DEDOS_MANO] = new double[]{0, 45, 90};
	}

	// medidas en metros (un bloque = 1 m)
	static final double MUSLO = 0.44, PIERNA = 0.42, TALON = 0.06, PIE = 0.22;
	static final double TRONCO_L = 0.50, CUELLO_L = 0.08, CABEZA = 0.24;
	static final double HOMBRO_LAT = 0.19, CADERA_LAT = 0.09;
	static final double BRAZO = 0.30, ANTEBRAZO = 0.26, MANO = 0.10;
	/** Fracción del empuje lateral de un pie que hace girar el cuerpo (parámetro de la marcha). */
	static final double K_GIRO = 0.25;

	static double grados(int seg, double q) {
		double[] r = RANGO[seg];
		q = Datos.acota(q, -1.0, 1.0);
		return q >= 0 ? r[1] + q * (r[2] - r[1]) : r[1] + q * (r[1] - r[0]);
	}

	// ---- lo que ordena el cerebro
	final double[][] q = new double[2][10];
	final double[][] par = new double[2][10];
	double giro, cabeceo, ladeo;
	double mandibula = 0.15;
	/** Orientación del cuerpo (grados de Minecraft: 0 = sur, 90 = oeste). */
	double yaw;

	// ---- posiciones (relativas a los pies, ejes del mundo)
	final Vector3d[] cadera = par2(), rodilla = par2(), tobillo = par2(), punta = par2();
	final Vector3d[] hombro = par2(), codo = par2(), muneca = par2(), mano = par2(), dedos = par2();
	final Vector3d pelvis = new Vector3d(), cuello = new Vector3d(), cabeza = new Vector3d(), ojos = new Vector3d(), boca = new Vector3d();
	final Vector3d adelante = new Vector3d(), izquierda = new Vector3d(), troncoArriba = new Vector3d();
	final Vector3d cabAdelante = new Vector3d(), cabIzquierda = new Vector3d(), cabArriba = new Vector3d();
	double yawCabeza, pitchCabeza, rollCabeza, flexTronco;
	double alturaCadera = 0.9;
	final boolean[] apoyo = new boolean[2];
	final double[] extension = new double[2];

	// ---- postura
	int postura = DE_PIE;
	/** Tumbado: dirección horizontal de los pies a la cabeza. */
	final Vector3d haciaCabeza = new Vector3d(0, 0, -1);
	/** Eje largo de la pelvis (arriba de pie y sentado; hacia la cabeza tumbado), para dibujarla. */
	final Vector3d pelvisArriba = new Vector3d(0, 1, 0);
	/** Ejes del plano de los miembros antes de girar el cuerpo tumbado. */
	private final Vector3d adelantePie = new Vector3d(), izquierdaPie = new Vector3d();

	// ---- marcha
	private final double[] pieAntes = {Double.NaN, Double.NaN};
	private final double[] extAntes = new double[2];
	private final boolean[] apoyoAntes = new boolean[2];
	/** Metros que el apoyo de los pies empuja el cuerpo hacia delante en este tic. */
	double avance;
	/** Grados que gira el cuerpo en este tic por el empuje desigual de los dos pies. */
	double giroYaw;
	boolean salto, agachado;

	// coordenadas sagitales (adelante, arriba) de la pierna respecto de la cadera
	private final double[] rodS = new double[2], rodH = new double[2], tobS = new double[2], tobH = new double[2], punS = new double[2], punH = new double[2];

	private static Vector3d[] par2() {
		return new Vector3d[]{new Vector3d(), new Vector3d()};
	}

	private static double rad(double g) {
		return Math.toRadians(g);
	}

	/** Olvida la marcha anterior (tras un teletransporte o al reaparecer). */
	void reiniciarMarcha() {
		this.pieAntes[0] = this.pieAntes[1] = Double.NaN;
		this.apoyoAntes[0] = this.apoyoAntes[1] = false;
	}

	/** Extensión de una pierna (altura de la cadera sobre la suela) con esos ángulos de cadera, rodilla y tobillo. */
	static double extensionDe(double qCadera, double qRodilla, double qTobillo) {
		double th = rad(grados(CADERA, qCadera)), tk = rad(grados(RODILLA, qRodilla)), ta = rad(grados(TOBILLO, qTobillo));
		double rodH = -MUSLO * Math.cos(th);
		double a2 = th - tk;
		double tobH = rodH - PIERNA * Math.cos(a2);
		double punH = tobH - PIE * Math.cos(a2 + Math.PI / 2 + ta);
		return -Math.min(tobH - TALON, punH - 0.02);
	}

	/** Ángulo normalizado q que da esos grados (la inversa de grados()). */
	static double qDe(int seg, double g) {
		double[] r = RANGO[seg];
		return g >= r[1] ? Datos.acota((g - r[1]) / (r[2] - r[1]), 0.0, 1.0) : Datos.acota((g - r[1]) / (r[1] - r[0]), -1.0, 0.0);
	}

	void calcular() {
		boolean tumbado = this.postura == TUMBADO;
		double psi = tumbado ? 0.0 : rad(this.yaw);             // tumbado: se calcula de pie mirando al sur y luego se gira
		this.adelantePie.set(-Math.sin(psi), 0, Math.cos(psi));
		this.izquierdaPie.set(Math.cos(psi), 0, Math.sin(psi));
		this.adelante.set(this.adelantePie);
		this.izquierda.set(this.izquierdaPie);

		// ---- piernas en su plano: el pie más bajo es el que apoya y fija la altura de la cadera
		double[] contacto = new double[2];
		for (int l = 0; l < 2; l++) {
			double th = rad(grados(CADERA, this.q[l][CADERA]));
			double tk = rad(grados(RODILLA, this.q[l][RODILLA]));
			double ta = rad(grados(TOBILLO, this.q[l][TOBILLO]));
			this.rodS[l] = MUSLO * Math.sin(th);
			this.rodH[l] = -MUSLO * Math.cos(th);
			double a2 = th - tk;
			this.tobS[l] = this.rodS[l] + PIERNA * Math.sin(a2);
			this.tobH[l] = this.rodH[l] - PIERNA * Math.cos(a2);
			double a3 = a2 + Math.PI / 2 + ta;
			this.punS[l] = this.tobS[l] + PIE * Math.sin(a3);
			this.punH[l] = this.tobH[l] - PIE * Math.cos(a3);
			double suela = Math.min(this.tobH[l] - TALON, this.punH[l] - 0.02);
			this.extension[l] = -suela;
			contacto[l] = this.tobS[l];
		}
		if (this.postura == DE_PIE) {
			this.alturaCadera = Datos.acota(Math.max(this.extension[0], this.extension[1]), 0.3, 1.0);
			for (int l = 0; l < 2; l++) {
				this.apoyo[l] = this.extension[l] >= this.alturaCadera - 0.025;
			}

			// ---- marcha: el pie que apoya no resbala, así que su barrido hacia atrás lleva el cuerpo hacia delante
			double[] empuje = new double[2];
			double suma = 0;
			int n = 0;
			for (int l = 0; l < 2; l++) {
				if (this.apoyo[l] && this.apoyoAntes[l] && !Double.isNaN(this.pieAntes[l])) {
					empuje[l] = -(contacto[l] - this.pieAntes[l]);
					suma += empuje[l];
					n++;
				}
			}
			this.avance = n > 0 ? suma / n : 0.0;
			this.giroYaw = Datos.acota(Math.toDegrees(K_GIRO * (empuje[IZQ] - empuje[DER]) / (2 * CADERA_LAT)), -8.0, 8.0);
			this.salto = this.apoyo[0] && this.apoyo[1] && this.extension[0] - this.extAntes[0] > 0.035
				&& this.extension[1] - this.extAntes[1] > 0.035;
			this.agachado = this.alturaCadera < 0.72;
			for (int l = 0; l < 2; l++) {
				this.pieAntes[l] = contacto[l];
				this.extAntes[l] = this.extension[l];
				this.apoyoAntes[l] = this.apoyo[l];
			}
		} else {                                                // sentado o tumbado: el asiento sostiene el cuerpo, no hay marcha
			this.alturaCadera = tumbado ? 0.9 : CADERA_SENTADO;
			this.apoyo[0] = this.apoyo[1] = false;
			this.avance = this.giroYaw = 0.0;
			this.salto = this.agachado = false;
			this.reiniciarMarcha();
			this.extAntes[0] = this.extension[0];
			this.extAntes[1] = this.extension[1];
		}

		// ---- posiciones de las piernas
		this.pelvis.set(0, this.alturaCadera, 0);
		for (int l = 0; l < 2; l++) {
			double lat = (l == IZQ ? 1 : -1) * CADERA_LAT;
			this.punto(this.cadera[l], 0, this.alturaCadera, lat);
			this.punto(this.rodilla[l], this.rodS[l], this.alturaCadera + this.rodH[l], lat);
			this.punto(this.tobillo[l], this.tobS[l], this.alturaCadera + this.tobH[l], lat);
			this.punto(this.punta[l], this.punS[l], this.alturaCadera + this.punH[l], lat);
		}

		// ---- tronco (la flexión media de sus dos lados) y brazos
		double tt = rad(0.5 * (grados(TRONCO, this.q[IZQ][TRONCO]) + grados(TRONCO, this.q[DER][TRONCO])));
		this.flexTronco = Math.toDegrees(tt);
		double tS = Math.sin(tt), tH = Math.cos(tt);
		this.troncoArriba.set(this.adelante.x * tS, tH, this.adelante.z * tS);
		double hS = TRONCO_L * tS, hH = this.alturaCadera + TRONCO_L * tH;
		this.punto(this.cuello, hS, hH, 0);
		for (int l = 0; l < 2; l++) {
			this.brazo(l, this.q[l][HOMBRO], this.q[l][CODO], this.q[l][MUNECA], tt, hS, hH, this.hombro[l], this.codo[l], this.muneca[l], this.mano[l], this.dedos[l]);
		}

		// ---- cabeza: el cuello la gira (giro), la inclina (cabeceo) y la ladea; el tronco la lleva consigo
		this.yawCabeza = (tumbado ? 0.0 : this.yaw) + 70.0 * this.giro;
		this.pitchCabeza = Datos.acota(this.flexTronco - 50.0 * this.cabeceo, -80.0, 90.0);
		this.rollCabeza = 35.0 * this.ladeo;
		this.basesCabeza();
		this.cabeza.set(this.cuello).fma(CUELLO_L + CABEZA / 2, this.troncoArriba);
		this.ojos.set(this.cabeza).fma(0.09, this.cabAdelante).fma(0.03, this.cabArriba);
		this.boca.set(this.cabeza).fma(0.11, this.cabAdelante).fma(-0.07, this.cabArriba);
		this.pelvisArriba.set(0, 1, 0);
		if (tumbado) {
			this.tumbar();
		}
	}

	// ---- tumbado boca arriba: lo de arriba va a la cabecera (D), lo de delante al techo (Y) y lo de la izquierda a D × Y
	private final Vector3d ejeL = new Vector3d();
	private final Vector3d origenTumbado = new Vector3d();

	private void ejesTumbado() {
		this.ejeL.set(this.haciaCabeza).cross(0, 1, 0).normalize();
		this.origenTumbado.set(0, CADERA_TUMBADO, 0).fma(-0.1, this.haciaCabeza);
	}

	private void girarPunto(Vector3d p) {
		double x = p.x, y = p.y - this.alturaCadera, z = p.z;
		p.set(this.origenTumbado).fma(y, this.haciaCabeza).add(0, z, 0).fma(x, this.ejeL);
	}

	private void girarDireccion(Vector3d v) {
		double x = v.x, y = v.y, z = v.z;
		v.set(this.haciaCabeza).mul(y).add(0, z, 0).fma(x, this.ejeL);
	}

	private void tumbar() {
		this.ejesTumbado();
		for (Vector3d[] par : new Vector3d[][]{this.cadera, this.rodilla, this.tobillo, this.punta, this.hombro, this.codo, this.muneca,
			this.mano, this.dedos}) {
			this.girarPunto(par[0]);
			this.girarPunto(par[1]);
		}
		for (Vector3d p : new Vector3d[]{this.pelvis, this.cuello, this.cabeza, this.ojos, this.boca}) {
			this.girarPunto(p);
		}
		for (Vector3d v : new Vector3d[]{this.adelante, this.izquierda, this.troncoArriba, this.cabAdelante, this.cabIzquierda, this.cabArriba}) {
			this.girarDireccion(v);
		}
		this.pelvisArriba.set(this.haciaCabeza);
	}

	/** Cinemática de un brazo con los ángulos dados (sirve también para probar posturas). */
	private void brazo(int l, double qh, double qc, double qm, double tt, double hS, double hH,
		Vector3d hombro, Vector3d codo, Vector3d muneca, Vector3d mano, Vector3d dedos) {
		double lat = (l == IZQ ? 1 : -1) * HOMBRO_LAT;
		this.punto(hombro, hS, hH, lat);
		double as = rad(grados(HOMBRO, qh)) - tt;          // colgando respecto del tronco = -tt
		double eS = hS + BRAZO * Math.sin(as), eH = hH - BRAZO * Math.cos(as);
		double ae = as + rad(grados(CODO, qc));
		double wS = eS + ANTEBRAZO * Math.sin(ae), wH = eH - ANTEBRAZO * Math.cos(ae);
		double aw = ae + rad(grados(MUNECA, qm));
		this.punto(codo, eS, eH, lat);
		this.punto(muneca, wS, wH, lat);
		if (mano != null) {
			this.punto(mano, wS + 0.5 * MANO * Math.sin(aw), wH - 0.5 * MANO * Math.cos(aw), lat);
		}
		if (dedos != null) {
			this.punto(dedos, wS + MANO * Math.sin(aw), wH - MANO * Math.cos(aw), lat);
		}
	}

	/** Dónde quedaría la mano con otros ángulos de hombro, codo y muñeca (relativo a los pies). */
	Vector3d manoCon(int l, double qh, double qc, double qm, Vector3d salida) {
		double tt = rad(this.flexTronco);
		double hS = TRONCO_L * Math.sin(tt), hH = this.alturaCadera + TRONCO_L * Math.cos(tt);
		Vector3d tmp = new Vector3d();
		this.brazo(l, qh, qc, qm, tt, hS, hH, new Vector3d(), new Vector3d(), tmp, salida, null);
		if (this.postura == TUMBADO) {
			this.ejesTumbado();
			this.girarPunto(salida);
		}
		return salida;
	}

	/** Dónde quedarían la muñeca y la punta de los dedos con otros ángulos del brazo (relativo a los pies). */
	void dedosCon(int l, double qh, double qc, double qm, Vector3d muneca, Vector3d dedos) {
		double tt = rad(this.flexTronco);
		double hS = TRONCO_L * Math.sin(tt), hH = this.alturaCadera + TRONCO_L * Math.cos(tt);
		this.brazo(l, qh, qc, qm, tt, hS, hH, new Vector3d(), new Vector3d(), muneca, null, dedos);
		if (this.postura == TUMBADO) {
			this.ejesTumbado();
			this.girarPunto(muneca);
			this.girarPunto(dedos);
		}
	}

	private void basesCabeza() {
		double psi = rad(this.yawCabeza), th = rad(this.pitchCabeza), ph = rad(this.rollCabeza);
		Vector3d f = new Vector3d(-Math.sin(psi) * Math.cos(th), -Math.sin(th), Math.cos(psi) * Math.cos(th));
		Vector3d r0 = new Vector3d(-Math.cos(psi), 0, -Math.sin(psi));
		Vector3d u0 = new Vector3d(r0).cross(f).normalize();
		// ladeo + : la coronilla va hacia la izquierda
		Vector3d u = new Vector3d(u0).mul(Math.cos(ph)).fma(-Math.sin(ph), r0);
		Vector3d r = new Vector3d(r0).mul(Math.cos(ph)).fma(Math.sin(ph), u0);
		this.cabAdelante.set(f);
		this.cabArriba.set(u);
		this.cabIzquierda.set(r).negate();
	}

	private void punto(Vector3d out, double s, double h, double lat) {
		out.set(this.adelantePie.x * s + this.izquierdaPie.x * lat, h, this.adelantePie.z * s + this.izquierdaPie.z * lat);
	}

	/** Cierre de la mano (0 abierta ... 1 puño) según los dedos. */
	double cierre(int l) {
		return (Datos.acota(this.q[l][DEDOS_MANO], -1, 1) + 1.0) / 2.0;
	}
}
