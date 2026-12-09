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
	 * Segundos del cuerpo por segundo simulado para lo lento (hambre, digestión, sueño...).
	 * 72 hace que un día de Minecraft (20 minutos) sea un día del cuerpo.
	 */
	public double compresion = 72.0;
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
		/** true: el mod arranca y detiene el proceso del cerebro; false: se conecta a uno ya en marcha. */
		public boolean lanzar = true;
		/** 'refleja' (se traga solo lo que entra en la boca) o 'voluntaria' (lo traga la red). */
		public String deglucion = "refleja";
		/** Color de la camiseta (índice de la paleta de la marioneta). */
		public int color = 0;
	}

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
