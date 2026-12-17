package cerebro.minecraft;

import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.channels.SeekableByteChannel;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.util.Arrays;
import net.minecraft.server.MinecraftServer;

/**
 * El buzón de órdenes: cada línea que se añade a ordenes.txt, en la carpeta del servidor, se ejecuta
 * como si se escribiera en su consola («cerebro lista»; la barra sobra).  Así el panel manda órdenes a un
 * servidor que no arrancó él (con start.ps1, por ejemplo), y lo mismo puede hacer cualquier programa: en
 * PowerShell, Add-Content ordenes.txt "cerebro lista".
 *
 * <p>El archivo solo existe mientras el servidor está en marcha: se crea vacío al arrancar (lo que se
 * hubiera escrito antes no se ejecuta) y se borra al parar.  Se mira dos veces por segundo y se leen solo
 * las líneas completas, en UTF-8.  Cada orden queda en el registro del servidor, con su respuesta.  Quien
 * pueda escribir en la carpeta del servidor puede mandarle órdenes de consola, como ya podía cambiar
 * ops.json o los mods.
 */
final class Buzon {
	static final String ARCHIVO = "ordenes.txt";
	/** Cada cuántos tics se mira el archivo (10: dos veces por segundo). */
	private static final int TICS_ENTRE_LECTURAS = 10;
	/** Lo más que se lee de una vez, y lo más que puede medir una orden. */
	private static final int MAX_BYTES = 64 * 1024;

	private final MinecraftServer server;
	private final Path ruta;
	private long leido;
	private byte[] resto = new byte[0];
	private long tic;

	Buzon(MinecraftServer server) {
		this.server = server;
		this.ruta = server.getServerDirectory().resolve(ARCHIVO).toAbsolutePath().normalize();
	}

	/** Al arrancar el servidor: el buzón, vacío. */
	void abrir() {
		try {
			Files.write(this.ruta, new byte[0]);
			this.leido = 0;
			this.resto = new byte[0];
			CerebroMod.LOG.info("Buzón de órdenes abierto: cada línea que se añada a {} se ejecuta en la consola", ARCHIVO);
		} catch (IOException e) {
			CerebroMod.LOG.warn("No se pudo abrir el buzón de órdenes {}: {}", this.ruta, e.toString());
		}
	}

	/** Al parar el servidor: sin el archivo, nadie cree que alguien lee las órdenes. */
	void cerrar() {
		try {
			Files.deleteIfExists(this.ruta);
		} catch (IOException e) {
			CerebroMod.LOG.warn("No se pudo borrar el buzón de órdenes {}: {}", this.ruta, e.toString());
		}
	}

	/** Cada tic del servidor, en su hilo, como la consola. */
	void tic() {
		if (++this.tic % TICS_ENTRE_LECTURAS != 0) {
			return;
		}
		long largo;
		try {
			largo = Files.size(this.ruta);
		} catch (IOException e) {
			return; // sin archivo no hay órdenes
		}
		if (largo < this.leido) {
			// lo vaciaron o lo crearon de nuevo: se lee desde el principio
			this.leido = 0;
			this.resto = new byte[0];
		}
		if (largo == this.leido) {
			return;
		}
		byte[] nuevo;
		try (SeekableByteChannel c = Files.newByteChannel(this.ruta, StandardOpenOption.READ)) {
			c.position(this.leido);
			ByteBuffer buf = ByteBuffer.allocate((int) Math.min(largo - this.leido, MAX_BYTES));
			while (buf.hasRemaining() && c.read(buf) > 0) {
				// hasta tener lo que medía al mirarlo
			}
			nuevo = Arrays.copyOf(buf.array(), buf.position());
		} catch (IOException e) {
			return; // otro programa lo tiene ocupado: se vuelve a mirar en el próximo turno
		}
		this.leido += nuevo.length;
		byte[] todo = new byte[this.resto.length + nuevo.length];
		System.arraycopy(this.resto, 0, todo, 0, this.resto.length);
		System.arraycopy(nuevo, 0, todo, this.resto.length, nuevo.length);
		int inicio = 0;
		for (int i = 0; i < todo.length; i++) {
			if (todo[i] == '\n') {
				this.ejecutar(new String(todo, inicio, i - inicio, StandardCharsets.UTF_8));
				inicio = i + 1;
			}
		}
		this.resto = Arrays.copyOfRange(todo, inicio, todo.length);
		if (this.resto.length > MAX_BYTES) {
			CerebroMod.LOG.warn("Buzón de órdenes: una línea de más de {} bytes sin terminar; se descarta", MAX_BYTES);
			this.resto = new byte[0];
		}
	}

	private void ejecutar(String linea) {
		// la marca de orden de bytes de UTF-8 y el \r de un final de línea de Windows sobran
		String orden = linea.replace("﻿", "").strip();
		while (orden.startsWith("/")) {
			orden = orden.substring(1).strip();
		}
		if (orden.isEmpty()) {
			return;
		}
		CerebroMod.LOG.info("Orden del buzón ({}): {}", ARCHIVO, orden);
		try {
			this.server.getCommands().performPrefixedCommand(this.server.createCommandSourceStack(), orden);
		} catch (RuntimeException e) {
			CerebroMod.LOG.warn("La orden del buzón «{}» falló: {}", orden, e.toString());
		}
	}
}
