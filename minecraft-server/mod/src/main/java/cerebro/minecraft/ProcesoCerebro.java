package cerebro.minecraft;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.TimeUnit;

/**
 * El proceso de Python de un cerebro: python -m cerebro.interfaz con su escala, su semilla
 * y su puerto (u otro programa con las mismas opciones, el de la configuración del bot).  Su estado (todo lo aprendido) vive en cerebros/NOMBRE/ultimo; si aún no
 * existe, arranca del cerebro adulto de resultados/ (y lo desarrolla si tampoco existe).
 */
final class ProcesoCerebro {
	private Process proceso;

	static Path carpeta(Path servidor, String nombre) {
		return servidor.resolve("cerebros").resolve(nombre);
	}

	void lanzar(Config cfg, Config.BotConfig b, Path servidor) throws IOException {
		if (this.vivo()) {
			return;
		}
		Path raiz = servidor.resolve(cfg.raiz).normalize();
		Path dir = carpeta(servidor, b.nombre).toAbsolutePath();
		Files.createDirectories(dir);
		String programa = b.programa == null || b.programa.isBlank() ? "cerebro.interfaz" : b.programa;
		List<String> orden = new ArrayList<>(List.of(cfg.python, "-m", programa,
			"--puerto", Integer.toString(b.puerto), "--dt", Integer.toString(cfg.dtMs),
			"--compresion", Double.toString(cfg.compresion),
			"--deglucion", b.deglucion, "--guardar-en", dir.toString(), "--hilos", Integer.toString(b.hilos),
			"--dispositivo", b.dispositivo == null ? "cpu" : b.dispositivo));
		Path ultimo = dir.resolve("ultimo");
		if (Files.exists(ultimo.resolve("meta.txt"))) {
			orden.addAll(List.of("--estado", ultimo.toString()));
		} else {
			orden.addAll(List.of("--escala", Double.toString(b.escala), "--semilla", Integer.toString(b.semilla)));
		}
		if (b.plasticidad != null) {
			orden.addAll(List.of("--plasticidad", Double.toString(b.plasticidad)));
		}
		Path registro = servidor.resolve("logs").resolve("cerebro-" + b.nombre + ".log").toAbsolutePath();
		Files.createDirectories(registro.getParent());
		ProcessBuilder pb = new ProcessBuilder(orden).directory(raiz.toFile()).redirectErrorStream(true)
			.redirectOutput(ProcessBuilder.Redirect.appendTo(new File(registro.toString())));
		pb.environment().put("PYTHONIOENCODING", "utf-8");
		pb.environment().put("NUMBA_NUM_THREADS", Integer.toString(b.hilos));
		this.proceso = pb.start();
		CerebroMod.LOG.info("Cerebro de {} arrancado (pid {}): {}", b.nombre, this.proceso.pid(), String.join(" ", orden));
	}

	boolean vivo() {
		return this.proceso != null && this.proceso.isAlive();
	}

	/** Espera a que el proceso termine (después de 'adios') y, si no, lo mata. */
	void detener(long esperaMs) {
		if (this.proceso == null) {
			return;
		}
		try {
			if (!this.proceso.waitFor(esperaMs, TimeUnit.MILLISECONDS)) {
				this.proceso.destroy();
				if (!this.proceso.waitFor(3, TimeUnit.SECONDS)) {
					this.proceso.destroyForcibly();
				}
			}
		} catch (InterruptedException e) {
			this.proceso.destroyForcibly();
			Thread.currentThread().interrupt();
		}
		this.proceso = null;
	}
}
