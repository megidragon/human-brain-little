package cerebro.minecraft;

import com.mojang.brigadier.CommandDispatcher;
import com.mojang.brigadier.context.CommandContext;
import com.mojang.brigadier.exceptions.CommandSyntaxException;
import com.mojang.brigadier.suggestion.SuggestionProvider;
import net.minecraft.commands.CommandPermissionLevels;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.arguments.DoubleArgument;
import net.minecraft.commands.arguments.IntegerArgument;
import net.minecraft.commands.arguments.StringArgument;
import net.minecraft.commands.arguments.item.ItemArgument;
import net.minecraft.commands.suggestions.SuggestionContext;
import net.minecraft.commands.suggestions.SuggestionProviders;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.ItemStack;

import javax.imageio.ImageIO;
import java.awt.image.BufferedImage;
import java.awt.image.WritableRaster;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Locale;

/**
 * /cerebro: nacer, quitar, lista, estado, guardar, pausa y traer.
 *
 * <pre>
 *   /cerebro nacer NOMBRE [ESCALA] [SEMILLA]   un bot nuevo aquí (escala 0.02 = 160.000 neuronas)
 *   /cerebro quitar NOMBRE                     lo saca del mundo (su cerebro queda guardado)
 *   /cerebro lista | estado NOMBRE             dónde está, cómo va su cerebro y cómo se siente
 *   /cerebro guardar                           guarda ya lo aprendido por todos
 *   /cerebro pausa                             detiene / reanuda los cerebros (el mundo sigue)
 *   /cerebro traer NOMBRE                      lo trae junto a quien lo pide
 *   /cerebro alimentar NOMBRE COMIDA [N]       le acerca comida a los labios (como un clic derecho)
 *   /cerebro sostener NOMBRE OTRO              le pone OTRO en la mano derecha (lo sostiene si no la abre)
 *   /cerebro ver | foto | sentidos NOMBRE      guarda en logs/ lo que ve, una foto suya o lo que siente
 *   /cerebro sentar | acostar | levantar NOMBRE  lo sienta (en un asiento cercano o en el suelo), lo tumba en una cama o lo levanta
 *   /cerebro dar NOMBRE OBJETO [N]             le pone un objeto en una mano libre
 *   /cerebro juntar                            trae a todos los bots aquí, uno al lado del otro
 *   /cerebro casa [X Z [SUELO]]                construye la casa de los bots (aquí o con la esquina en X Z; rehecha en su sitio, a su altura)
 *   /cerebro cuidar on | off | estado          el cuidador: lecciones, comidas, consuelo, noche y sueño
 *   /cerebro madre on | off | estado           la Madre: los coge en brazos, les da el biberón, los pasea, juega y los acuesta
 * </pre>
 */
final class Comandos {
	private Comandos() {
	}

	/** Los nombres de los bots (el cliente se los pide al servidor). */
	private static final SuggestionProvider<CommandSourceStack> NOMBRES = SuggestionProviders.serverOnly((server, c, b) -> {
		Bots bots = CerebroMod.bots;
		return SuggestionContext.suggest(bots == null ? java.util.List.<String>of() : bots.lista().stream().map(x -> x.nombre).toList(), b);
	});

	static void registrar(CommandDispatcher<CommandSourceStack> d) {
		d.register(Commands.literal("cerebro")
			.requires(Commands.hasPermission(CommandPermissionLevels.LEVEL_GAMEMASTERS))
			.then(Commands.literal("nacer")
				.then(Commands.argument("nombre", StringArgument.word())
					.executes(c -> nacer(c, 0.02, -1))
					.then(Commands.argument("escala", DoubleArgument.doubleArg(0.005, 1.0))
						.executes(c -> nacer(c, DoubleArgument.getDouble(c, "escala"), -1))
						.then(Commands.argument("semilla", IntegerArgument.integer(1))
							.executes(c -> nacer(c, DoubleArgument.getDouble(c, "escala"), IntegerArgument.getInteger(c, "semilla")))))))
			.then(Commands.literal("quitar")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES).executes(Comandos::quitar)))
			.then(Commands.literal("lista").executes(Comandos::lista))
			.then(Commands.literal("estado")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES).executes(Comandos::estado)))
			.then(Commands.literal("guardar").executes(Comandos::guardar))
			.then(Commands.literal("pausa").executes(Comandos::pausa))
			.then(Commands.literal("traer")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES).executes(Comandos::traer)))
			.then(Commands.literal("ver")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES).executes(c -> imagen(c, false))))
			.then(Commands.literal("foto")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES).executes(c -> imagen(c, true))))
			.then(Commands.literal("sentidos")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES).executes(Comandos::sentidos)))
			.then(Commands.literal("sostener")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES)
					.then(Commands.argument("otro", StringArgument.word()).suggests(NOMBRES).executes(Comandos::sostener))))
			.then(Commands.literal("alimentar")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES)
					.then(Commands.argument("comida", ItemArgument.item())
						.executes(c -> alimentar(c, 1))
						.then(Commands.argument("cantidad", IntegerArgument.integer(1, 64))
							.executes(c -> alimentar(c, IntegerArgument.getInteger(c, "cantidad")))))))
			.then(Commands.literal("sentar")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES).executes(c -> postura(c, 1))))
			.then(Commands.literal("acostar")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES).executes(c -> postura(c, 2))))
			.then(Commands.literal("levantar")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES).executes(c -> postura(c, 0))))
			.then(Commands.literal("dar")
				.then(Commands.argument("nombre", StringArgument.word()).suggests(NOMBRES)
					.then(Commands.argument("objeto", ItemArgument.item())
						.executes(c -> dar(c, 1))
						.then(Commands.argument("cantidad", IntegerArgument.integer(1, 64))
							.executes(c -> dar(c, IntegerArgument.getInteger(c, "cantidad")))))))
			.then(Commands.literal("juntar").executes(Comandos::juntar))
			.then(Commands.literal("casa")
				.executes(c -> casa(c, null, null))
				.then(Commands.argument("x", IntegerArgument.integer())
					.then(Commands.argument("z", IntegerArgument.integer())
						.executes(c -> casa(c, new int[]{IntegerArgument.getInteger(c, "x"), IntegerArgument.getInteger(c, "z")}, null))
						.then(Commands.argument("suelo", IntegerArgument.integer(-64, 319))
							.executes(c -> casa(c, new int[]{IntegerArgument.getInteger(c, "x"), IntegerArgument.getInteger(c, "z")},
								IntegerArgument.getInteger(c, "suelo")))))))
			.then(Commands.literal("cuidar")
				.then(Commands.literal("on").executes(c -> cuidar(c, Boolean.TRUE)))
				.then(Commands.literal("off").executes(c -> cuidar(c, Boolean.FALSE)))
				.then(Commands.literal("estado").executes(c -> cuidar(c, null))))
			.then(Commands.literal("madre")
				.then(Commands.literal("on").executes(c -> madre(c, Boolean.TRUE)))
				.then(Commands.literal("off").executes(c -> madre(c, Boolean.FALSE)))
				.then(Commands.literal("estado").executes(c -> madre(c, null)))));
	}

	/** Sienta (1), tumba (2) o levanta (0) a un bot. */
	private static int postura(CommandContext<CommandSourceStack> c, int que) {
		Bot b = bot(c);
		if (b == null) {
			return 0;
		}
		boolean ok = switch (que) {
			case 1 -> b.sentar();
			case 2 -> b.acostar();
			default -> {
				b.levantar();
				yield true;
			}
		};
		if (!ok) {
			c.getSource().sendFailure(Component.literal(que == 2 ? b.nombre + " no tiene una cama a dos bloques"
				: b.nombre + " no puede sentarse ahora (en el aire, en brazos de otro o sin cuerpo)"));
			return 0;
		}
		c.getSource().sendSuccess(() -> Component.literal(b.resumen()), true);
		return 1;
	}

	private static int dar(CommandContext<CommandSourceStack> c, int cantidad) {
		Bot b = bot(c);
		if (b == null) {
			return 0;
		}
		ItemStack s;
		try {
			s = ItemArgument.getItem(c, "objeto").createItemStack(cantidad);
		} catch (CommandSyntaxException e) {
			c.getSource().sendFailure(Component.literal(e.getMessage()));
			return 0;
		}
		if (!b.dar(s)) {
			c.getSource().sendFailure(Component.literal(b.nombre + " tiene las dos manos ocupadas"));
			return 0;
		}
		c.getSource().sendSuccess(() -> Component.literal("Le das " + s.getHoverName().getString() + " a " + b.nombre), true);
		return 1;
	}

	/** Trae a todos los bots aquí, uno al lado del otro (a 60 cm), mirando hacia donde mira quien lo pide. */
	private static int juntar(CommandContext<CommandSourceStack> c) {
		Bots bots = bots(c);
		if (bots == null) {
			return 0;
		}
		CommandSourceStack src = c.getSource();
		float yaw = src.getRotation().y;
		double psi = Math.toRadians(yaw);
		double lx = Math.cos(psi), lz = Math.sin(psi);                // la izquierda de quien mira
		int n = bots.lista().size(), i = 0;
		for (Bot b : bots.lista()) {
			double d = (i - (n - 1) / 2.0) * 0.6;
			b.traer(src.getLevel(), src.getPosition().add(d * lx, 0.0, d * lz), yaw);
			i++;
		}
		src.sendSuccess(() -> Component.literal(n + " bots juntos aquí"), true);
		return n;
	}

	private static int casa(CommandContext<CommandSourceStack> c, int[] xz, Integer suelo) {
		Bots bots = bots(c);
		if (bots == null) {
			return 0;
		}
		CommandSourceStack src = c.getSource();
		int x = xz != null ? xz[0] : (int) Math.floor(src.getPosition().x);
		int z = xz != null ? xz[1] : (int) Math.floor(src.getPosition().z);
		Config.Casa casa;
		try {
			casa = Casa.construir(src.getServer().overworld(), x, z, bots.cfg.casa, suelo);
		} catch (IllegalArgumentException e) {
			src.sendFailure(Component.literal("No construyo la casa: " + e.getMessage()));
			return 0;
		}
		bots.cfg.casa = casa;
		bots.cfg.guardar(bots.rutaConfig);
		src.sendSuccess(() -> Component.literal(String.format(Locale.ROOT,
			"Casa construida con la esquina en (%d, %d, %d); el patio, al sur de la puerta. /cerebro cuidar on para que el cuidador se ocupe de los bots.",
			casa.x, casa.y, casa.z)), true);
		return 1;
	}

	private static int cuidar(CommandContext<CommandSourceStack> c, Boolean activar) {
		Bots bots = bots(c);
		if (bots == null) {
			return 0;
		}
		if (activar != null) {
			bots.cfg.cuidar = activar;
			bots.cfg.guardar(bots.rutaConfig);
		}
		c.getSource().sendSuccess(() -> Component.literal(bots.cuidador.resumen()), activar != null);
		return 1;
	}

	/** La Madre (hace falta la casa y el cuidador activo: ella se ocupa de lo del cuerpo, él de las lecciones). */
	private static int madre(CommandContext<CommandSourceStack> c, Boolean activar) {
		Bots bots = bots(c);
		if (bots == null) {
			return 0;
		}
		if (activar != null) {
			bots.cfg.madre = activar;
			bots.cfg.guardar(bots.rutaConfig);
		}
		c.getSource().sendSuccess(() -> Component.literal(bots.madre.resumen()), activar != null);
		return 1;
	}

	/** Guarda en logs/ lo que ve el bot (su retina) o una foto suya, como PNG en escala de grises. */
	private static int imagen(CommandContext<CommandSourceStack> c, boolean foto) {
		Bot b = bot(c);
		if (b == null) {
			return 0;
		}
		Object[] img = foto ? b.foto() : b.retina();
		if (img == null) {
			c.getSource().sendFailure(Component.literal(b.nombre + " aún no ha visto nada"));
			return 0;
		}
		byte[] px = (byte[]) img[0];
		int alto = (Integer) img[1], ancho = (Integer) img[2];
		int escala = Math.max(1, 480 / Math.max(alto, ancho));
		BufferedImage bi = new BufferedImage(ancho * escala, alto * escala, BufferedImage.TYPE_BYTE_GRAY);
		WritableRaster r = bi.getRaster();
		for (int y = 0; y < alto * escala; y++) {
			for (int x = 0; x < ancho * escala; x++) {
				r.setSample(x, y, 0, px[(y / escala) * ancho + x / escala] & 255);
			}
		}
		Path archivo = CerebroMod.bots.servidor.resolve("logs").resolve((foto ? "foto-" : "vista-") + b.nombre + ".png");
		try {
			Files.createDirectories(archivo.getParent());
			ImageIO.write(bi, "png", archivo.toFile());
		} catch (IOException e) {
			c.getSource().sendFailure(Component.literal("No se pudo guardar la imagen: " + e.getMessage()));
			return 0;
		}
		c.getSource().sendSuccess(() -> Component.literal(String.format(Locale.ROOT, "%s de %s (%dx%d) en %s",
			foto ? "Foto" : "Lo que ve", b.nombre, ancho, alto, archivo)), false);
		return 1;
	}

	/** Guarda en logs/ la última observación que recibió su cerebro (lo que siente). */
	private static int sentidos(CommandContext<CommandSourceStack> c) {
		Bot b = bot(c);
		if (b == null) {
			return 0;
		}
		String texto = b.sentidos();
		if (texto == null) {
			c.getSource().sendFailure(Component.literal("El cerebro de " + b.nombre + " aún no ha recibido nada"));
			return 0;
		}
		Path archivo = CerebroMod.bots.servidor.resolve("logs").resolve("sentidos-" + b.nombre + ".json");
		try {
			Files.createDirectories(archivo.getParent());
			Files.writeString(archivo, texto);
		} catch (IOException e) {
			c.getSource().sendFailure(Component.literal("No se pudo guardar: " + e.getMessage()));
			return 0;
		}
		c.getSource().sendSuccess(() -> Component.literal("Lo que siente " + b.nombre + " en " + archivo), false);
		return 1;
	}

	/** Pone un bot en la mano derecha de otro; lo sostiene mientras no abra la mano. */
	private static int sostener(CommandContext<CommandSourceStack> c) {
		Bot b = bot(c);
		if (b == null) {
			return 0;
		}
		Bot otro = CerebroMod.bots.buscar(StringArgument.getString(c, "otro"));
		if (otro == null) {
			c.getSource().sendFailure(Component.literal("No hay ningún bot llamado " + StringArgument.getString(c, "otro")));
			return 0;
		}
		if (!b.tomar(otro)) {
			c.getSource().sendFailure(Component.literal(b.nombre + " no puede sostener ahora a " + otro.nombre
				+ " (ya sostiene a alguien, lleva algo en la mano derecha, o no están en el mismo sitio)"));
			return 0;
		}
		c.getSource().sendSuccess(() -> Component.literal(b.nombre + " sostiene a " + otro.nombre + " mientras no abra la mano derecha"),
			true);
		return 1;
	}

	/** Le acerca comida a los labios (como un jugador con clic derecho), desde la consola o un bloque de comandos. */
	private static int alimentar(CommandContext<CommandSourceStack> c, int cantidad) {
		Bot b = bot(c);
		if (b == null) {
			return 0;
		}
		ItemStack comida;
		try {
			comida = ItemArgument.getItem(c, "comida").createItemStack(cantidad);
		} catch (CommandSyntaxException e) {
			c.getSource().sendFailure(Component.literal(e.getMessage()));
			return 0;
		}
		if (!b.alimentar(comida)) {
			c.getSource().sendFailure(Component.literal("Eso no se come, o " + b.nombre + " no puede comer ahora"));
			return 0;
		}
		c.getSource().sendSuccess(() -> Component.literal("Le acercas " + comida.getHoverName().getString() + " a los labios de "
			+ b.nombre + " (unos dos segundos: si abre la boca, entra)"), true);
		return 1;
	}

	private static Bots bots(CommandContext<CommandSourceStack> c) {
		Bots b = CerebroMod.bots;
		if (b == null) {
			c.getSource().sendFailure(Component.literal("El mod aún no está listo"));
		}
		return b;
	}

	private static Bot bot(CommandContext<CommandSourceStack> c) {
		Bots bots = bots(c);
		if (bots == null) {
			return null;
		}
		String nombre = StringArgument.getString(c, "nombre");
		Bot b = bots.buscar(nombre);
		if (b == null) {
			c.getSource().sendFailure(Component.literal("No hay ningún bot llamado " + nombre));
		}
		return b;
	}

	private static int nacer(CommandContext<CommandSourceStack> c, double escala, int semilla) {
		Bots bots = bots(c);
		if (bots == null) {
			return 0;
		}
		String nombre = StringArgument.getString(c, "nombre");
		String error = Bots.nombreValido(nombre);
		if (error != null) {
			c.getSource().sendFailure(Component.literal(error));
			return 0;
		}
		if (bots.buscar(nombre) != null || c.getSource().getServer().getPlayerList().getPlayerByName(nombre) != null) {
			c.getSource().sendFailure(Component.literal("Ya hay alguien llamado " + nombre));
			return 0;
		}
		int s = semilla > 0 ? semilla : bots.cfg.bots.size() + 2;     // cada bot, un individuo distinto
		CommandSourceStack src = c.getSource();
		Bot b = bots.nacer(nombre, escala, s, src.getLevel(), src.getPosition());
		src.sendSuccess(() -> Component.literal(String.format(Locale.ROOT,
			"%s nace aquí con un cerebro de escala %s (semilla %d, puerto %d). Su cerebro tarda en arrancar: "
				+ "la primera vez se desarrolla (unos minutos).", b.nombre, Double.toString(escala), s, b.cfg.puerto)), true);
		return 1;
	}

	private static int quitar(CommandContext<CommandSourceStack> c) {
		Bot b = bot(c);
		if (b == null) {
			return 0;
		}
		CerebroMod.bots.quitar(b);
		c.getSource().sendSuccess(() -> Component.literal(b.nombre + " sale del mundo; su cerebro se guarda en cerebros/" + b.nombre), true);
		return 1;
	}

	private static int lista(CommandContext<CommandSourceStack> c) {
		Bots bots = bots(c);
		if (bots == null) {
			return 0;
		}
		if (bots.lista().isEmpty()) {
			c.getSource().sendSuccess(() -> Component.literal("No hay bots. Crea uno con /cerebro nacer NOMBRE"), false);
			return 0;
		}
		for (Bot b : bots.lista()) {
			c.getSource().sendSuccess(() -> Component.literal(b.resumen()), false);
		}
		if (bots.pausa) {
			c.getSource().sendSuccess(() -> Component.literal("(cerebros en pausa)"), false);
		}
		return bots.lista().size();
	}

	private static int estado(CommandContext<CommandSourceStack> c) {
		Bot b = bot(c);
		if (b == null) {
			return 0;
		}
		c.getSource().sendSuccess(() -> Component.literal(b.resumen()), false);
		return 1;
	}

	private static int guardar(CommandContext<CommandSourceStack> c) {
		Bots bots = bots(c);
		if (bots == null) {
			return 0;
		}
		bots.guardarTodos();
		c.getSource().sendSuccess(() -> Component.literal("Cada cerebro guardará lo aprendido en su próximo paso"), true);
		return 1;
	}

	private static int pausa(CommandContext<CommandSourceStack> c) {
		Bots bots = bots(c);
		if (bots == null) {
			return 0;
		}
		bots.pausa = !bots.pausa;
		c.getSource().sendSuccess(() -> Component.literal(bots.pausa
			? "Cerebros en pausa: los cuerpos se quedan quietos y el mundo va a su ritmo"
			: "Cerebros en marcha"), true);
		return 1;
	}

	private static int traer(CommandContext<CommandSourceStack> c) {
		Bot b = bot(c);
		if (b == null) {
			return 0;
		}
		CommandSourceStack src = c.getSource();
		b.traer(src.getLevel(), src.getPosition(), src.getRotation().y);
		src.sendSuccess(() -> Component.literal(b.nombre + " está aquí"), true);
		return 1;
	}
}
