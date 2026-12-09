package cerebro.minecraft;

import com.google.gson.JsonObject;
import com.google.gson.JsonParser;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.Closeable;
import java.io.EOFException;
import java.io.IOException;
import java.io.InputStreamReader;
import java.io.OutputStreamWriter;
import java.io.Writer;
import java.net.InetSocketAddress;
import java.net.Socket;
import java.nio.charset.StandardCharsets;

/**
 * El protocolo de cerebro/interfaz/protocolo.py visto desde el mundo: TCP, un objeto
 * JSON por línea, petición y respuesta estrictas.  El mundo (este mod) es el cliente.
 */
final class Conexion implements Closeable {
	private final Socket sock;
	private final BufferedReader entrada;
	private final Writer salida;

	Conexion(String host, int puerto, int esperaMs) throws IOException {
		this.sock = new Socket();
		this.sock.connect(new InetSocketAddress(host, puerto), 2000);
		this.sock.setTcpNoDelay(true);
		this.sock.setSoTimeout(esperaMs);
		this.entrada = new BufferedReader(new InputStreamReader(this.sock.getInputStream(), StandardCharsets.UTF_8), 1 << 16);
		this.salida = new BufferedWriter(new OutputStreamWriter(this.sock.getOutputStream(), StandardCharsets.UTF_8), 1 << 16);
	}

	void espera(int ms) throws IOException {
		this.sock.setSoTimeout(ms);
	}

	void enviar(JsonObject msg) throws IOException {
		this.salida.write(msg.toString());
		this.salida.write('\n');
		this.salida.flush();
	}

	JsonObject recibir() throws IOException {
		String linea = this.entrada.readLine();
		if (linea == null) {
			throw new EOFException("el cerebro cerró la conexión");
		}
		JsonObject r = JsonParser.parseString(linea).getAsJsonObject();
		if (r.has("tipo") && "error".equals(r.get("tipo").getAsString())) {
			throw new IOException("el cerebro respondió con un error: " + (r.has("mensaje") ? r.get("mensaje").getAsString() : "?"));
		}
		return r;
	}

	JsonObject pedir(JsonObject msg) throws IOException {
		this.enviar(msg);
		return this.recibir();
	}

	static JsonObject mensaje(String tipo) {
		JsonObject m = new JsonObject();
		m.addProperty("tipo", tipo);
		return m;
	}

	@Override
	public void close() {
		try {
			this.sock.close();
		} catch (IOException ignored) {
		}
	}
}
