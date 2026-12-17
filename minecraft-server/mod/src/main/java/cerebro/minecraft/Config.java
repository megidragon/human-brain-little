package cerebro.minecraft;

import com.google.gson.Gson;
import com.google.gson.GsonBuilder;

import java.io.IOException;
import java.io.Reader;
import java.io.Writer;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

/**
 * Configuración del mod: config/cerebro.json en la carpeta del servidor.
 * La lista de bots se guarda aquí, así que los que nacen con /cerebro nacer
 * vuelven al arrancar el servidor.
 */
public final class Config {
	/** Intérprete de Python que arranca los cerebros. */
	public String python = "python";
	/** Raíz del repositorio (donde está el paquete cerebro), relativa a la carpeta del servidor. */
	public String raiz = "..";
	/** Milisegundos de cerebro por tic de Minecraft (un tic son 50 ms). */
	public int dtMs = 50;
	/** Tics entre guardados de cada cerebro (12000 = diez minutos simulados). */
	public int ticsEntreGuardados = 12000;
	/** Segundos que se espera la respuesta de un cerebro antes de darlo por perdido. */
	public int esperaSegundos = 50;
	/**
	 * Segundos del cuerpo por segundo simulado para lo lento (hambre, digestión, sueño...).  El reloj del
	 * mundo va a compresion / 72 de su velocidad, así que un día de Minecraft es siempre un día del cuerpo:
	 * con 72 dura sus 20 minutos de siempre; con 18, 80 minutos, y le da tiempo al cerebro a dormir.
	 */
	public double compresion = 18.0;
	/** Resolución de la imagen que se proyecta en la retina, en grados por píxel. */
	public double gradosPorPixel = 3.0;
	/** Cada cuántos tics se redibuja la imagen (2: 10 imágenes por segundo). */
	public int ticsPorImagen = 2;
	/** Alcance de la vista en bloques (más allá, bruma y cielo). */
	public double alcanceVista = 48.0;
	/** Bots que viven en el servidor. */
	public List<BotConfig> bots = new ArrayList<>();

	public static final class BotConfig {
		public String nombre;
		/** Fracción de la red de 8 millones de neuronas. */
		public double escala = 0.02;
		/** Individuo: el mismo genoma cableado con otro azar. */
		public int semilla = 1;
		public String host = "127.0.0.1";
		public int puerto = 8771;
		/** Hilos de cálculo del cerebro. */
		public int hilos = 2;
		/**
		 * Dónde corre la red: "cpu" o "gpu" (una tarjeta NVIDIA con CUDA).  El estado guardado vale en
		 * los dos, así que se puede cambiar entre sesiones.
		 */
		public String dispositivo = "cpu";
		/** true: el mod arranca y detiene el proceso del cerebro; false: se conecta a uno ya en marcha. */
		public boolean lanzar = true;
		/** 'refleja' (se traga solo lo que entra en la boca) o 'voluntaria' (lo traga la red). */
		public String deglucion = "refleja";
		/** Color de la camiseta (índice de la paleta de la marioneta). */
		public int color = 0;
		/**
		 * Factor global de la plasticidad sináptica (null: el del estado guardado; 1 es el adulto,
		 * el desarrollo usa 3).  Un valor mayor que 1 es un «período crítico» para un aprendizaje
		 * más intensivo.
		 */
		public Double plasticidad = null;
		/**
		 * El módulo de Python que hace de cerebro (python -m PROGRAMA, con las mismas opciones):
		 * "cerebro.interfaz", la red; o "entrenamiento.minecraft", el maestro del entrenamiento por
		 * imitación, un piloto automático sin red que mueve el cuerpo con los patrones de las lecciones.
		 */
		public String programa = "cerebro.interfaz";
		/** false: ni el cuidador ni la Madre se ocupan de él (un bot de visita, como el maestro). */
		public boolean criar = true;
	}

	/** La casa de los bots, si se construyó con /cerebro casa (posiciones absolutas del mundo). */
	public Casa casa = null;

	public static final class Casa {
		/** Esquina noroeste del suelo de la casa. */
		public int x, y, z;
		/** Sitios de cada bot {x, y, z, yaw}: de pie junto a su mesa (patio) y cara a cara (juego). */
		public double[][] patio, juego;
		/** Bloques: la mesa de cada bot, los dos escalones del banco y el pie de las dos camas. */
		public int[][] mesas, sillas, camas;
	}

	/** Si el cuidador está activo (vuelve a estarlo al arrancar el servidor). */
	public boolean cuidar = false;

	/**
	 * Si la Madre cría a los bots (con el cuidador activo y la casa hecha): ella los lleva en brazos
	 * a cada sitio, les da el biberón, los consuela, los pasea, juega con ellos y los acuesta; el
	 * cuidador se queda con las lecciones de construir y la caricia entre los dos.
	 */
	public boolean madre = true;

	private static final Gson GSON = new GsonBuilder().setPrettyPrinting().disableHtmlEscaping().create();

	public static Config leer(Path ruta) {
		if (Files.exists(ruta)) {
			try (Reader r = Files.newBufferedReader(ruta, StandardCharsets.UTF_8)) {
				Config c = GSON.fromJson(r, Config.class);
				if (c != null) {
					if (c.bots == null) {
						c.bots = new ArrayList<>();
					}
					return c;
				}
			} catch (IOException | RuntimeException e) {
				CerebroMod.LOG.error("No se pudo leer {}: {}", ruta, e.toString());
			}
		}
		Config c = new Config();
		c.guardar(ruta);
		return c;
	}

	public void guardar(Path ruta) {
		try {
			Files.createDirectories(ruta.getParent());
			try (Writer w = Files.newBufferedWriter(ruta, StandardCharsets.UTF_8)) {
				GSON.toJson(this, w);
			}
		} catch (IOException e) {
			CerebroMod.LOG.error("No se pudo guardar {}: {}", ruta, e.toString());
		}
	}

	public BotConfig buscar(String nombre) {
		for (BotConfig b : this.bots) {
			if (b.nombre.equalsIgnoreCase(nombre)) {
				return b;
			}
		}
		return null;
	}
}
