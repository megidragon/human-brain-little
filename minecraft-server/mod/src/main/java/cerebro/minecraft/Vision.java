package cerebro.minecraft;

import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.FluidTags;
import net.minecraft.world.attribute.EnvironmentAttributes;
import net.minecraft.world.level.EmptyBlockGetter;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.chunk.LevelChunk;
import net.minecraft.world.level.chunk.LevelChunkSection;
import net.minecraft.world.level.material.FluidState;
import net.minecraft.world.level.material.MapColor;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.VoxelShape;
import org.joml.Vector3d;
import org.joml.Vector3fc;

import java.util.IdentityHashMap;
import java.util.List;
import java.util.Map;

/**
 * La imagen que llega a la retina: un trazado de rayos del campo visual desde los ojos.
 *
 * <p>La imagen está fija a la cabeza y es equiangular (proyección 'angular' del cuerpo: cada
 * píxel abarca los mismos grados) y cubre lo que los ojos pueden recorrer más el campo de la
 * retina: unos 210° x 160° con los ojos de cerebro/interfaz (giro de ±45° y ±35° más un
 * semicampo de 60° x 45°), cerca del campo visual humano (unos 200° x 135°).  El cuerpo
 * recorta en ella lo que ve cada ojo según su posición ('mirada': 'recorte').
 *
 * <p>Es luminancia, no color: la retina de la red solo tiene células ON y OFF (sentidos.py,
 * luminancia).  Lo que entra: el color de cada bloque (su color de mapa), la luz que le llega
 * (cielo según la hora y antorchas), la orientación de la cara, la niebla de la distancia, el
 * agua, el cielo con el sol y la luna, las demás entidades como cajas y los cuerpos de los bots
 * como las piezas de sus marionetas, las mismas que ven los jugadores, con el sombreado por cara
 * de Minecraft (incluido el cuerpo propio sin la cabeza: el bot se ve las manos y lo que lleva en
 * ellas).  Aproximaciones elegidas: un solo punto de vista para los dos ojos (sin disparidad),
 * sin sombras proyectadas, sin texturas ni nubes.
 */
final class Vision {
	static final class Caja {
		double x0, y0, z0, x1, y1, z1, cx, cy, cz, r2;
		float lum;

		Caja(AABB b, float lum) {
			this.x0 = b.minX;
			this.y0 = b.minY;
			this.z0 = b.minZ;
			this.x1 = b.maxX;
			this.y1 = b.maxY;
			this.z1 = b.maxZ;
			this.cx = (b.minX + b.maxX) / 2;
			this.cy = (b.minY + b.maxY) / 2;
			this.cz = (b.minZ + b.maxZ) / 2;
			double hx = (b.maxX - b.minX) / 2, hy = (b.maxY - b.minY) / 2, hz = (b.maxZ - b.minZ) / 2;
			this.r2 = hx * hx + hy * hy + hz * hz;
			this.lum = lum;
		}
	}

	/**
	 * Caja orientada: una pieza de una marioneta (las mismas que ven los jugadores), con su
	 * centro, sus tres ejes unitarios y sus medias medidas.
	 */
	static final class Orientada {
		final double cx, cy, cz, r2;
		final double[] ejes = new double[9];
		final double[] media = new double[3];
		final float lum;

		Orientada(Vector3d centro, Vector3d u, Vector3d v, Vector3d w, double hu, double hv, double hw, float lum) {
			this.cx = centro.x;
			this.cy = centro.y;
			this.cz = centro.z;
			Vector3d[] e = {u, v, w};
			for (int k = 0; k < 3; k++) {
				this.ejes[3 * k] = e[k].x;
				this.ejes[3 * k + 1] = e[k].y;
				this.ejes[3 * k + 2] = e[k].z;
			}
			this.media[0] = hu;
			this.media[1] = hv;
			this.media[2] = hw;
			this.r2 = hu * hu + hv * hv + hw * hw;
			this.lum = lum;
		}
	}

	/** Luminancia del color de un bloque (su color de mapa); 0,6 si no tiene. */
	static float lumBloque(BlockState s) {
		MapColor mc = s.getMapColor(EmptyBlockGetter.INSTANCE, BlockPos.ZERO);
		return mc == MapColor.NONE ? 0.6F : lum(mc.col);
	}

	final int ancho, alto;
	final double campoH, campoV;
	final byte[] imagen;
	private final float[] dr, du, df;
	private final Map<BlockState, float[]> cache = new IdentityHashMap<>();
	private final BlockPos.MutableBlockPos mpos = new BlockPos.MutableBlockPos();
	/** Milisegundos que tardó el último trazado (diagnóstico). */
	double ms;

	// estado del trazado en curso
	private ServerLevel nivel;
	private LevelChunk chunk;
	private int ccx = Integer.MIN_VALUE, ccz = Integer.MIN_VALUE, minY, maxY, oscurece;
	private float lumCielo, lumNiebla, lumAgua;
	private double solX, solY, luX, luY, lluvia;

	Vision(double gradosPorPixel, double campoH, double campoV) {
		this.campoH = campoH;
		this.campoV = campoV;
		this.ancho = Math.max(8, (int) Math.round(campoH / gradosPorPixel));
		this.alto = Math.max(6, (int) Math.round(campoV / gradosPorPixel));
		int n = this.ancho * this.alto;
		this.imagen = new byte[n];
		this.dr = new float[n];
		this.du = new float[n];
		this.df = new float[n];
		for (int fila = 0; fila < this.alto; fila++) {
			double el = Math.toRadians((0.5 - (fila + 0.5) / this.alto) * campoV);
			for (int col = 0; col < this.ancho; col++) {
				double az = Math.toRadians(((col + 0.5) / this.ancho - 0.5) * campoH);
				int p = fila * this.ancho + col;
				this.dr[p] = (float) (Math.cos(el) * Math.sin(az));
				this.du[p] = (float) Math.sin(el);
				this.df[p] = (float) (Math.cos(el) * Math.cos(az));
			}
		}
	}

	private static float lum(int rgb) {
		return (0.299F * ((rgb >> 16) & 255) + 0.587F * ((rgb >> 8) & 255) + 0.114F * (rgb & 255)) / 255.0F;
	}

	private static float lum(Vector3fc c) {
		return 0.299F * c.x() + 0.587F * c.y() + 0.114F * c.z();
	}

	static float brillo(int luz) {
		float b = luz / 15.0F;
		return b / (4.0F - 3.0F * b);                       // la curva de brillo de Minecraft
	}

	private static double suave(double a, double b, double x) {
		double t = Datos.acota((x - a) / (b - a), 0.0, 1.0);
		return t * t * (3 - 2 * t);
	}

	/**
	 * Propiedades de un estado de bloque: {luminancia del color (-1: transparente), emisión,
	 * caja de su forma (6), forma completa (1/0)}.
	 */
	private float[] propiedades(BlockState s) {
		float[] p = this.cache.get(s);
		if (p == null) {
			p = new float[9];
			MapColor mc = s.getMapColor(EmptyBlockGetter.INSTANCE, BlockPos.ZERO);
			p[0] = mc == MapColor.NONE ? -1.0F : lum(mc.col);
			p[1] = s.getLightEmission();
			VoxelShape forma = s.getShape(EmptyBlockGetter.INSTANCE, BlockPos.ZERO);
			if (forma.isEmpty()) {
				p[2] = p[3] = p[4] = 0.0F;
				p[5] = p[6] = p[7] = 1.0F;
				p[8] = 1.0F;
			} else {
				AABB b = forma.bounds();
				p[2] = (float) b.minX;
				p[3] = (float) b.minY;
				p[4] = (float) b.minZ;
				p[5] = (float) b.maxX;
				p[6] = (float) b.maxY;
				p[7] = (float) b.maxZ;
				p[8] = b.minX <= 0.01 && b.minY <= 0.01 && b.minZ <= 0.01 && b.maxX >= 0.99 && b.maxY >= 0.99 && b.maxZ >= 0.99 ? 1.0F : 0.0F;
			}
			this.cache.put(s, p);
		}
		return p;
	}

	/** La sección de 16³ que contiene el bloque (null fuera del mundo o si el chunk no está cargado). */
	private LevelChunkSection seccion(int x, int y, int z) {
		if (y < this.minY || y > this.maxY) {
			return null;
		}
		int cx = x >> 4, cz = z >> 4;
		if (cx != this.ccx || cz != this.ccz) {
			this.chunk = this.nivel.getChunkSource().getChunkNow(cx, cz);
			this.ccx = cx;
			this.ccz = cz;
		}
		return this.chunk == null ? null : this.chunk.getSection(this.chunk.getSectionIndex(y));
	}

	private BlockState estado(int x, int y, int z) {
		LevelChunkSection sec = this.seccion(x, y, z);
		if (sec == null) {
			return null;
		}
		return sec.hasOnlyAir() ? AIRE : sec.getBlockState(x & 15, y & 15, z & 15);
	}

	private static final BlockState AIRE = net.minecraft.world.level.block.Blocks.AIR.defaultBlockState();

	/**
	 * Dibuja la imagen.  Ejes de la cabeza en el mundo: adelante, arriba e izquierda (unitarios).
	 * `ciego`: ceguera o la oscuridad de un efecto (solo se ve lo que está pegado).
	 */
	void ver(ServerLevel nivel, Vector3d ojo, Vector3d adelante, Vector3d arriba, Vector3d izquierda,
		List<Caja> cajas, List<Orientada> piezas, double alcance, boolean ciego) {
		long t0 = System.nanoTime();
		this.nivel = nivel;
		this.chunk = null;
		this.ccx = this.ccz = Integer.MIN_VALUE;
		this.minY = nivel.getMinY();
		this.maxY = nivel.getMaxY();
		this.oscurece = nivel.getSkyDarken();
		Vec3 p = new Vec3(ojo.x, ojo.y, ojo.z);
		var atr = nivel.environmentAttributes();
		float factor = Math.max(0.12F, atr.getValue(EnvironmentAttributes.SKY_LIGHT_FACTOR, p));
		this.lluvia = nivel.getRainLevel(1.0F);
		this.lumCielo = (float) (lum(atr.getValue(EnvironmentAttributes.SKY_COLOR, p)) * factor * (1.0 - 0.45 * this.lluvia));
		this.lumNiebla = (float) (lum(atr.getValue(EnvironmentAttributes.FOG_COLOR, p)) * factor * (1.0 - 0.35 * this.lluvia));
		this.lumAgua = 0.10F * factor + 0.01F;
		double sol = Math.toRadians(atr.getValue(EnvironmentAttributes.SUN_ANGLE, p));
		double luna = Math.toRadians(atr.getValue(EnvironmentAttributes.MOON_ANGLE, p));
		// el sol y la luna recorren el arco este-oeste: dirección (-sen a, cos a, 0)
		this.solX = -Math.sin(sol);
		this.solY = Math.cos(sol);
		this.luX = -Math.sin(luna);
		this.luY = Math.cos(luna);
		if (ciego) {
			alcance = 2.0;
			this.lumCielo = this.lumNiebla = 0.0F;
		}

		double rx = -izquierda.x, ry = -izquierda.y, rz = -izquierda.z;
		int n = this.ancho * this.alto;
		double[] normal = new double[3];
		for (int i = 0; i < n; i++) {
			double dx = this.dr[i] * rx + this.du[i] * arriba.x + this.df[i] * adelante.x;
			double dy = this.dr[i] * ry + this.du[i] * arriba.y + this.df[i] * adelante.y;
			double dz = this.dr[i] * rz + this.du[i] * arriba.z + this.df[i] * adelante.z;
			double norma = Math.sqrt(dx * dx + dy * dy + dz * dz);
			dx /= norma;
			dy /= norma;
			dz /= norma;
			// lo más cercano entre las entidades y los cuerpos
			double tObj = alcance;
			float lumObj = 0.0F;
			for (Caja c : cajas) {
				double t = cruzaCaja(ojo.x, ojo.y, ojo.z, dx, dy, dz, c, tObj);
				if (t < tObj) {
					tObj = t;
					lumObj = c.lum;
				}
			}
			for (Orientada c : piezas) {
				double t = cruzaOrientada(ojo.x, ojo.y, ojo.z, dx, dy, dz, c, tObj, normal);
				if (t < tObj) {
					tObj = t;
					// sombreado por cara como el de Minecraft: arriba 1, abajo 0,5, este-oeste 0,6, norte-sur 0,8
					double ny = normal[1];
					lumObj = (float) (c.lum * (normal[0] * normal[0] * 0.6 + normal[2] * normal[2] * 0.8 + ny * ny * (ny > 0 ? 1.0 : 0.5)));
				}
			}
			float l = this.trazar(ojo.x, ojo.y, ojo.z, dx, dy, dz, tObj, lumObj, alcance, tObj < alcance);
			this.imagen[i] = (byte) Math.round(Datos.acota(l, 0.0, 1.0) * 255.0);
		}
		this.ms = (System.nanoTime() - t0) / 1e6;
		this.nivel = null;
		this.chunk = null;
	}

	private static double cruzaCaja(double ox, double oy, double oz, double dx, double dy, double dz, Caja c, double tMax) {
		// descarte rápido por la esfera que la contiene
		double wx = c.cx - ox, wy = c.cy - oy, wz = c.cz - oz;
		double proy = wx * dx + wy * dy + wz * dz;
		if (proy < -Math.sqrt(c.r2)) {
			return Double.MAX_VALUE;
		}
		double d2 = wx * wx + wy * wy + wz * wz - proy * proy;
		if (d2 > c.r2) {
			return Double.MAX_VALUE;
		}
		double t0 = 0.0, t1 = tMax;
		double[] o = {ox, oy, oz}, d = {dx, dy, dz}, a = {c.x0, c.y0, c.z0}, b = {c.x1, c.y1, c.z1};
		for (int k = 0; k < 3; k++) {
			if (Math.abs(d[k]) < 1e-12) {
				if (o[k] < a[k] || o[k] > b[k]) {
					return Double.MAX_VALUE;
				}
			} else {
				double ta = (a[k] - o[k]) / d[k], tb = (b[k] - o[k]) / d[k];
				if (ta > tb) {
					double s = ta;
					ta = tb;
					tb = s;
				}
				t0 = Math.max(t0, ta);
				t1 = Math.min(t1, tb);
				if (t0 > t1) {
					return Double.MAX_VALUE;
				}
			}
		}
		return t0 > 1e-3 ? t0 : Double.MAX_VALUE;              // desde dentro de la caja no se ve
	}

	/** Choque del rayo con una caja orientada (método de las franjas en sus ejes); deja en `normal` la de la cara. */
	private static double cruzaOrientada(double ox, double oy, double oz, double dx, double dy, double dz, Orientada c, double tMax,
		double[] normal) {
		double wx = c.cx - ox, wy = c.cy - oy, wz = c.cz - oz;
		double proy = wx * dx + wy * dy + wz * dz;
		if (proy < -Math.sqrt(c.r2) || wx * wx + wy * wy + wz * wz - proy * proy > c.r2) {
			return Double.MAX_VALUE;                            // ni roza la esfera que la contiene
		}
		double t0 = 0.0, t1 = tMax;
		int eje = -1;
		double signo = 0.0;
		for (int k = 0; k < 3; k++) {
			double ax = c.ejes[3 * k], ay = c.ejes[3 * k + 1], az = c.ejes[3 * k + 2];
			double e = ax * wx + ay * wy + az * wz;              // el centro, a lo largo del eje
			double f = ax * dx + ay * dy + az * dz;              // el rayo, a lo largo del eje
			double h = c.media[k];
			if (Math.abs(f) < 1e-12) {
				if (Math.abs(e) > h) {
					return Double.MAX_VALUE;
				}
				continue;
			}
			double ta = (e - h) / f, tb = (e + h) / f;
			double s = -1.0;                                     // entra por la cara de normal -eje si f > 0
			if (ta > tb) {
				double x = ta;
				ta = tb;
				tb = x;
				s = 1.0;
			}
			if (ta > t0) {
				t0 = ta;
				eje = k;
				signo = s;
			}
			t1 = Math.min(t1, tb);
			if (t0 > t1) {
				return Double.MAX_VALUE;
			}
		}
		if (eje < 0 || t0 <= 1e-3) {
			return Double.MAX_VALUE;                            // desde dentro de la caja no se ve
		}
		normal[0] = signo * c.ejes[3 * eje];
		normal[1] = signo * c.ejes[3 * eje + 1];
		normal[2] = signo * c.ejes[3 * eje + 2];
		return t0;
	}

	/** Recorre la rejilla de bloques (Amanatides y Woo) hasta chocar, salir del alcance o llegar a `tObj`. */
	private float trazar(double ox, double oy, double oz, double dx, double dy, double dz, double tObj, float lumObj,
		double alcance, boolean hayObj) {
		int x = (int) Math.floor(ox), y = (int) Math.floor(oy), z = (int) Math.floor(oz);
		int sx = dx > 0 ? 1 : -1, sy = dy > 0 ? 1 : -1, sz = dz > 0 ? 1 : -1;
		double tdx = dx == 0 ? Double.MAX_VALUE : Math.abs(1.0 / dx);
		double tdy = dy == 0 ? Double.MAX_VALUE : Math.abs(1.0 / dy);
		double tdz = dz == 0 ? Double.MAX_VALUE : Math.abs(1.0 / dz);
		double tmx = dx == 0 ? Double.MAX_VALUE : (dx > 0 ? (x + 1 - ox) : (ox - x)) * tdx;
		double tmy = dy == 0 ? Double.MAX_VALUE : (dy > 0 ? (y + 1 - oy) : (oy - y)) * tdy;
		double tmz = dz == 0 ? Double.MAX_VALUE : (dz > 0 ? (z + 1 - oz) : (oz - z)) * tdz;
		double t = 0.0, agua = 0.0;
		int cara = -1, px = x, py = y, pz = z;
		double limite = Math.min(alcance, tObj);
		float lumFinal = -1.0F;
		double tFinal = limite;
		boolean primero = true;
		while (t < limite) {
			LevelChunkSection sec = this.seccion(x, y, z);
			if (sec != null && sec.hasOnlyAir()) {
				// una sección entera de aire: el rayo la cruza de un salto
				int bx = x & ~15, by = y & ~15, bz = z & ~15;
				double ex = dx > 0 ? (bx + 16 - ox) / dx : dx < 0 ? (bx - ox) / dx : Double.MAX_VALUE;
				double ey = dy > 0 ? (by + 16 - oy) / dy : dy < 0 ? (by - oy) / dy : Double.MAX_VALUE;
				double ez = dz > 0 ? (bz + 16 - oz) / dz : dz < 0 ? (bz - oz) / dz : Double.MAX_VALUE;
				double tSal = Math.min(ex, Math.min(ey, ez));
				if (tSal >= limite) {
					t = limite;
					break;
				}
				t = tSal;
				cara = tSal == ex ? 0 : tSal == ey ? 1 : 2;
				px = (int) Math.floor(ox + dx * (t - 1e-6));
				py = (int) Math.floor(oy + dy * (t - 1e-6));
				pz = (int) Math.floor(oz + dz * (t - 1e-6));
				x = (int) Math.floor(ox + dx * (t + 1e-6));
				y = (int) Math.floor(oy + dy * (t + 1e-6));
				z = (int) Math.floor(oz + dz * (t + 1e-6));
				tmx = dx > 0 ? (x + 1 - ox) / dx : dx < 0 ? (x - ox) / dx : Double.MAX_VALUE;
				tmy = dy > 0 ? (y + 1 - oy) / dy : dy < 0 ? (y - oy) / dy : Double.MAX_VALUE;
				tmz = dz > 0 ? (z + 1 - oz) / dz : dz < 0 ? (z - oz) / dz : Double.MAX_VALUE;
				primero = false;
				continue;
			}
			double tSig = Math.min(tmx, Math.min(tmy, tmz));
			BlockState s = sec == null ? null : sec.getBlockState(x & 15, y & 15, z & 15);
			if (s == null) {                                  // fuera del mundo o sin cargar
				if (y > this.maxY && dy > 0) {
					break;                                     // por encima del mundo: cielo
				}
				lumFinal = y < this.minY ? 0.0F : this.lumNiebla;
				tFinal = t;
				break;
			}
			if (!s.isAir()) {
				FluidState f = s.getFluidState();
				if (!f.isEmpty()) {
					if (f.is(FluidTags.LAVA)) {
						lumFinal = 0.85F;
						tFinal = t;
						break;
					}
					if (f.is(FluidTags.WATER)) {
						agua += Math.min(tSig, limite) - t;
					}
				}
				float[] pr = this.propiedades(s);
				if (pr[0] >= 0.0F && !(primero && pr[8] > 0.5F)) {
					double tChoque = -1.0;
					int caraChoque = cara;
					if (pr[8] > 0.5F) {
						tChoque = t;
					} else {
						double[] res = cruzaCelda(ox, oy, oz, dx, dy, dz, x + pr[2], y + pr[3], z + pr[4], x + pr[5], y + pr[6], z + pr[7], t, tSig);
						if (res != null) {
							tChoque = res[0];
							caraChoque = (int) res[1];
						}
					}
					if (tChoque >= 0.0 && tChoque < limite) {
						boolean dentro = pr[8] <= 0.5F;
						this.mpos.set(dentro ? x : px, dentro ? y : py, dentro ? z : pz);
						int luz = Math.max(this.nivel.getRawBrightness(this.mpos, this.oscurece), (int) pr[1]);
						float sombra = caraChoque == 0 ? 0.6F : caraChoque == 2 ? 0.8F
							: caraChoque == 1 ? (sy > 0 ? 0.5F : 1.0F) : 0.85F;
						float l = pr[0] * sombra * (0.03F + 0.97F * brillo(luz));
						if (pr[1] > 0) {
							l = Math.max(l, pr[0] * pr[1] / 15.0F);
						}
						lumFinal = l;
						tFinal = tChoque;
						break;
					}
				}
			}
			primero = false;
			px = x;
			py = y;
			pz = z;
			if (tmx <= tmy && tmx <= tmz) {
				x += sx;
				t = tmx;
				tmx += tdx;
				cara = 0;
			} else if (tmy <= tmz) {
				y += sy;
				t = tmy;
				tmy += tdy;
				cara = 1;
			} else {
				z += sz;
				t = tmz;
				tmz += tdz;
				cara = 2;
			}
		}
		float l;
		if (lumFinal >= 0.0F) {
			l = lumFinal;
		} else if (hayObj && tObj <= alcance) {
			l = lumObj;
			tFinal = tObj;
		} else {
			l = this.cielo(dx, dy, dz);
			tFinal = alcance;
		}
		if (lumFinal >= 0.0F || hayObj) {
			double k = suave(0.55 * alcance, alcance, tFinal);
			l = (float) (l * (1 - k) + this.lumNiebla * k);
		}
		if (agua > 0.0) {
			double a = 1.0 - Math.exp(-agua / 5.0);
			l = (float) (l * (1 - a) + this.lumAgua * a);
		}
		return l;
	}

	private float cielo(double dx, double dy, double dz) {
		double l = dy > 0 ? this.lumNiebla + (this.lumCielo - this.lumNiebla) * suave(0.0, 0.35, dy) : this.lumNiebla * 0.85;
		double cosSol = dx * this.solX + dy * this.solY;
		if (this.solY > -0.05 && cosSol > 0.9976) {            // disco de unos 4° de radio
			l = Math.max(l, 1.0 - 0.7 * this.lluvia);
		}
		double cosLuna = dx * this.luX + dy * this.luY;
		if (this.luY > -0.05 && cosLuna > 0.9986) {
			l = Math.max(l, 0.45 * (1.0 - this.lluvia));
		}
		return (float) l;
	}

	/** Choque del rayo con una caja dentro de una celda: {t, eje de la cara} o null. */
	private static double[] cruzaCelda(double ox, double oy, double oz, double dx, double dy, double dz,
		double x0, double y0, double z0, double x1, double y1, double z1, double tMin, double tMax) {
		double t0 = tMin, t1 = tMax;
		int eje = -1;
		double[] o = {ox, oy, oz}, d = {dx, dy, dz}, a = {x0, y0, z0}, b = {x1, y1, z1};
		for (int k = 0; k < 3; k++) {
			if (Math.abs(d[k]) < 1e-12) {
				if (o[k] < a[k] || o[k] > b[k]) {
					return null;
				}
			} else {
				double ta = (a[k] - o[k]) / d[k], tb = (b[k] - o[k]) / d[k];
				if (ta > tb) {
					double s = ta;
					ta = tb;
					tb = s;
				}
				if (ta > t0) {
					t0 = ta;
					eje = k;
				}
				t1 = Math.min(t1, tb);
				if (t0 > t1) {
					return null;
				}
			}
		}
		return new double[]{t0, eje};
	}
}
