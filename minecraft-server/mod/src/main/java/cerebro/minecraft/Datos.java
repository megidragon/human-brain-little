package cerebro.minecraft;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;

import java.util.Base64;

/** Utilidades para armar y leer los objetos JSON del protocolo. */
final class Datos {
	private Datos() {
	}

	/** Matriz de bytes (0-255) en el formato compacto del protocolo: {b64, forma, tipo: 'u8'}. */
	static JsonObject u8(byte[] datos, int alto, int ancho) {
		JsonObject o = new JsonObject();
		o.addProperty("b64", Base64.getEncoder().encodeToString(datos));
		JsonArray forma = new JsonArray();
		forma.add(alto);
		forma.add(ancho);
		o.add("forma", forma);
		o.addProperty("tipo", "u8");
		return o;
	}

	static double r4(double v) {
		return Math.round(v * 10000.0) / 10000.0;
	}

	static JsonArray lista(double... v) {
		JsonArray a = new JsonArray();
		for (double x : v) {
			a.add(r4(x));
		}
		return a;
	}

	static JsonObject obj(JsonObject o, String clave) {
		if (o == null) {
			return null;
		}
		JsonElement e = o.get(clave);
		return e != null && e.isJsonObject() ? e.getAsJsonObject() : null;
	}

	static double num(JsonObject o, String clave, double omision) {
		if (o == null) {
			return omision;
		}
		JsonElement e = o.get(clave);
		return e != null && e.isJsonPrimitive() && e.getAsJsonPrimitive().isNumber() ? e.getAsDouble() : omision;
	}

	static boolean bool(JsonObject o, String clave, boolean omision) {
		if (o == null) {
			return omision;
		}
		JsonElement e = o.get(clave);
		return e != null && e.isJsonPrimitive() && e.getAsJsonPrimitive().isBoolean() ? e.getAsBoolean() : omision;
	}

	static double acota(double x, double a, double b) {
		return x < a ? a : (x > b ? b : x);
	}
}
