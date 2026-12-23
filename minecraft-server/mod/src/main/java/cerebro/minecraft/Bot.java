package cerebro.minecraft;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.mojang.authlib.GameProfile;
import io.netty.channel.embedded.EmbeddedChannel;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.UUIDUtil;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.chat.Component;
import net.minecraft.network.protocol.game.ServerboundAcceptTeleportationPacket;
import net.minecraft.network.protocol.game.ServerboundClientCommandPacket;
import net.minecraft.network.protocol.game.ServerboundPlayerLoadedPacket;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.server.network.CommonListenerCookie;
import net.minecraft.server.network.ServerGamePacketListenerImpl;
import net.minecraft.server.players.NameAndId;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.tags.DamageTypeTags;
import net.minecraft.tags.FluidTags;
import net.minecraft.util.Mth;
import net.minecraft.util.ProblemReporter;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.attribute.EnvironmentAttributes;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.damagesource.DamageTypes;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Display;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityTypes;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.Pose;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.component.SwingAnimation;
import net.minecraft.world.level.block.AbstractBedBlock;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.SlabBlock;
import net.minecraft.world.level.block.StairBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BedPart;
import net.minecraft.world.level.block.state.properties.Half;
import net.minecraft.world.level.block.state.properties.SlabType;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.level.storage.LevelData;
import net.minecraft.world.level.storage.TagValueInput;
import net.minecraft.world.level.storage.ValueInput;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
import net.minecraft.world.phys.shapes.VoxelShape;
import org.joml.Vector3d;

import java.io.IOException;
import java.net.ConnectException;
import java.net.SocketTimeoutException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Optional;
import java.util.UUID;
import java.util.concurrent.ExecutionException;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.TimeoutException;

/**
 * Un bot: un jugador simulado del servidor cuya mente es un cerebro de la red.
 *
 * <p>El jugador de Minecraft pone la física, la vida, el hambre, el inventario y las reglas del
 * juego; el cuerpo articulado (Cinematica) traduce lo que ordena la red (los ángulos de cada
 * articulación, la cabeza, la boca y los ojos) en marcha, giros, saltos, golpes, agarres y
 * bocados; y los sentidos traducen el mundo a la observación del protocolo de cerebro/interfaz:
 * vista, oído, olfato, gusto, tacto, dolor, temperatura, equilibrio y medio interno.
 *
 * <p>Una regla del protocolo que se respeta aquí: la recompensa solo llega por los sentidos (el
 * sabor de la comida, el dolor, el hambre), nunca como un número aparte.
 */
final class Bot {
	private static final int ESPERA_REAPARICION = 60;
	/** Gravedad de Minecraft (0,08 bloques/tic²) en m/s²: escala las aceleraciones al equilibrio humano. */
	private static final double G_MC = 32.0, G = 9.81;
	private static final int IZQ = Cinematica.IZQ, DER = Cinematica.DER;
	/**
	 * Temperatura de un tacto piel con piel (la mano del cuidador o de un jugador, el otro bot): ninguna
	 * propia, así que la piel bajo el contacto se queda a la suya.  Una mano a 32-33 °C sobre una piel
	 * más caliente la enfría un poco, y el genoma no tiene alliestesia (que un poco de fresco agrade
	 * cuando el cuerpo está caliente): ese fresco le llegaba al parabraquial como frío, y de ahí a la
	 * habénula, y una caricia lenta subía la habénula en vez de bajarla.  El abrigo del otro cuerpo
	 * entra por el viento (clima).
	 */
	static final Double PIEL_CON_PIEL = null;

	final Config.BotConfig cfg;
	final String nombre;
	final UUID uuid;
	private final Bots bots;
	ServerPlayer jugador;
	private ConexionSimulada red;
	private EmbeddedChannel canal;
	final Cinematica cin = new Cinematica();
	final Marioneta marioneta;
	private Vision vision;

	// ---- el cerebro
	private final ProcesoCerebro proceso = new ProcesoCerebro();
	private final ExecutorService io;
	private Future<Conexion> conectando;
	private volatile Conexion conexion;
	private Future<JsonObject> enVuelo;
	private long reintentar;
	volatile String estadoCerebro = "sin conectar";
	volatile int neuronas;
	volatile double msPorPaso;
	private boolean pedirGuardado, pedirReanimar;
	private long ticsConCerebro;
	private boolean hayAccion;

	// ---- lo último que ordenó la red
	private final double[][] qCerebro = new double[2][10];
	/**
	 * A dónde irían las articulaciones si nadie las sujetara: lo que quiere el cerebro.  Coincide con qCerebro menos en las que
	 * impone el mundo: de esas, el cerebro devuelve en qCerebro el ángulo que le han puesto.
	 */
	private final double[][] qIntencion = new double[2][10];
	double salud = 1.0, hambre, cansancio, malestar, temperatura = 37.0, dolorMedio;
	private double voz;
	private boolean conBocado, tragado;
	private final double[] parpado = {1.0, 1.0};

	// ---- el cuerpo en el mundo
	private final double[][] qAntes = new double[2][10];
	private final boolean[][] impuesto = new boolean[2][10];
	/** El brazo topó con un bloque en el tic anterior. */
	private final boolean[] frenado = new boolean[2];
	/** Lo que avanza en un tic el brazo que empuja un bloque, para ver si sigue topando (recorrido completo = 2). */
	private static final double EMPUJE = 0.1;
	private final double[][] carga = new double[2][10];
	private final Vector3d[] dedosAntes = {new Vector3d(), new Vector3d()};
	private final Vector3d[] velMano = {new Vector3d(), new Vector3d()};
	/** La velocidad de cada mano que pone su brazo (200 ms), en ejes del mundo (m/s); la usa y la borra Bots.tocarse. */
	final Vector3d[] velPropia = {new Vector3d(), new Vector3d()};
	/** Tics seguidos con el brazo suyo (ni el cuidador ni un bloque lo ponen en un ángulo). */
	private final int[] ticsBrazoLibre = new int[2];
	private final double[] cierreAntes = new double[2];
	private final int[] esperaGolpe = new int[2], esperaAgarre = new int[2], presion = new int[2], esperaUso = new int[2];
	private final BlockPos[] rompiendo = new BlockPos[2];
	private final float[] progreso = new float[2];
	private final int[] sinGolpe = new int[2];
	private final double[] contactoMano = new double[2];
	private final Double[] temperaturaMano = new Double[2], efusividadMano = new Double[2];
	private double zzaSuave;
	private boolean hayAntes;
	private int muertoTics = -1;
	private int cargando = -1;

	// ---- boca y comida
	private ItemStack enBoca = ItemStack.EMPTY;
	private Ofrecido ofrecido;
	private JsonObject alimento;
	private Runnable bocadoPendiente, bocadoEnviado;

	// ---- sostener a otro bot
	Bot sostiene;
	int manoSostiene = -1;
	Bot sostenidoPor;
	/** La Madre, si lo lleva en brazos (ella pone el cuerpo en cada tic: Madre.sostener). */
	Madre brazosMadre;
	/** Bocados tragados desde que nació el cuerpo (la Madre los cuenta al darle el biberón). */
	int tragos;
	/**
	 * Lo que se mueve cada pierna y cada mano: el tobillo respecto de la cadera y la mano respecto del
	 * hombro, en el marco del cuerpo, en una ventana de 4 tics (200 ms, en m/s).  La ventana deja fuera
	 * el temblor de un tic a otro (va y vuelve) y no lo que mueve el cuerpo entero (girarlo, llevarlo).
	 * Para el registro, la media de cada pierna desde la última fila.
	 */
	private final Vector3d[][] tobilloAntes = new Vector3d[2][5], manoAntes = new Vector3d[2][5];
	private String posturaAntes = "";
	private double patadaSumaI, patadaSumaD, manoSumaI, manoSumaD;
	private int patadaN;
	/** Velocidad de cada pierna y cada mano en este tic (m/s, ventana de 200 ms). */
	final double[] pierna = new double[2], sacudida = new double[2];

	// ---- sentidos
	private final List<Dolor> dolores = new ArrayList<>();
	private final List<Contacto> caricias = new ArrayList<>();
	private JsonArray sucesos = new JsonArray();
	private final Vector3d cabezaAntes = new Vector3d(), velCabezaAntes = new Vector3d();
	private final Vector3d[] ejesAntes = {new Vector3d(), new Vector3d(), new Vector3d()};
	private int vestibuloListo;
	private JsonObject olfato = new JsonObject();
	private JsonObject vista;
	private boolean envenenado;
	private String rotulo = "";
	/** La última observación mandada al cerebro (para /cerebro sentidos). */
	private volatile JsonObject ultimaObs;

	// ---- postura: dónde descansa el cuerpo sentado o tumbado (null: de pie)
	private Asiento asiento;
	private int ticsSentarse, ticsLevantarse, ticsTumbarse, ticsIncorporarse;
	/** °C de la cama bajo el cuerpo: se calienta con él. */
	private double calorCama = 20.0;

	// ---- clima alrededor del cuerpo (se recalcula cada tic; el encierro y las fuentes de calor, cada segundo)
	double aire = 20.0, encierro, viento = 1.0, mojado, calorFuentes;
	/** El abrigo de más que le pone la Madre (un jersey de lana: 0,5), sobre la ropa ligera que el cuerpo ya supone. */
	double ropa;
	private boolean cieloAbierto = true;
	private long ticClima = -1000;

	// ---- tacto con otros bots: lo llena Bots.tocarse en cada tic
	final Capsulas capsulas = new Capsulas();
	final List<JsonObject> tactoBots = new ArrayList<>();
	/** Si los dedos de cada mano tocan a otro bot en este tic. */
	final boolean[] dedosEnBot = new boolean[2];
	/** Contactos cuerpo con cuerpo en este tic (acurrucarse abriga). */
	int cuerposJuntos;

	// ---- lo que hace el cuidador con el cuerpo
	/** Ángulos que guía en un brazo {hombro, codo, muñeca, dedos} y su lado; null: nada. */
	private double[] guia;
	private int guiaLado = -1, guiaTics, guiaTotal, guiaAcercar = 15, sujetoTics;
	private int ticsSinGuia = 1_000_000;                         // tics desde que el cuidador soltó su mano (registro)
	private float sujetoYaw;
	private final double[] guiaDesde = new double[4];
	int bloquesPuestos;

	// ---- lo último que contó el cerebro de sí mismo (para registrar)
	private JsonObject animo = new JsonObject();

	// ---- el diario (Bot.diario): dentro o fuera de casa, dormido o despierto, con hambre (-1 sin saber)
	private int enCasa = -1, dormido = -1, conHambre = -1;
	private long salioEn, durmioEn;
	private double lejosMax;
	double piernas, espalda, pielMedia = 33.0, caricia;

	/**
	 * Dónde descansa el cuerpo: sentado (punto del asiento, mirando a `yaw`; `suelo` es la altura
	 * del suelo respecto del asiento) o tumbado boca arriba (centro del colchón, con la cabeza hacia
	 * `haciaCabeza`).  `bloque`: el bloque que lo sostiene (si desaparece, se cae).
	 */
	record Asiento(int postura, Vec3 punto, float yaw, boolean respaldo, Tablas.Material material, double suelo, boolean cama,
		Direction haciaCabeza, BlockPos bloque) {
	}

	private static final class Dolor {
		final String parte, lado;
		final double intensidad, u, v;
		int tics;

		Dolor(String parte, String lado, double intensidad, double u, double v, int tics) {
			this.parte = parte;
			this.lado = lado;
			this.intensidad = intensidad;
			this.u = u;
			this.v = v;
			this.tics = tics;
		}
	}

	/**
	 * Un contacto que dura unos tics (una caricia de un jugador, del cuidador o de la Madre): piel
	 * con piel (sin temperatura propia: PIEL_CON_PIEL) que se desliza despacio (3 cm/s, lo que mejor
	 * excita las fibras C táctiles) y barre la piel a lo largo de la parte.
	 */
	private static final class Contacto {
		final String parte, lado;
		final double presion, v, radio, deslizamiento;
		final int total;
		int tics;

		Contacto(String parte, String lado, double presion, int tics) {
			this(parte, lado, presion, 0.5, 0.25, 3.0, tics);
		}

		Contacto(String parte, String lado, double presion, double v, double radio, double deslizamiento, int tics) {
			this.parte = parte;
			this.lado = lado;
			this.presion = presion;
			this.v = v;
			this.radio = radio;
			this.deslizamiento = deslizamiento;
			this.tics = this.total = tics;
		}

		/** Dónde está la mano ahora: va y viene a lo largo de la parte (3 cm/s ≈ 0,1 de u por segundo en un brazo). */
		double u() {
			double fase = (this.total - this.tics) / 40.0;
			return 0.5 + 0.25 * Math.sin(2.0 * Math.PI * fase);
		}
	}

	/** Comida que alguien acerca a los labios: un jugador (lo que tenga en esa mano) o la consola (una pila propia). */
	private static final class Ofrecido {
		final ServerPlayer quien;
		final InteractionHand mano;
		final ItemStack propia;
		int tics;

		Ofrecido(ServerPlayer quien, InteractionHand mano, ItemStack propia, int tics) {
			this.quien = quien;
			this.mano = mano;
			this.propia = propia;
			this.tics = tics;
		}

		ItemStack pila() {
			return this.quien != null ? this.quien.getItemInHand(this.mano) : this.propia;
		}

		boolean sigue(ServerPlayer bot) {
			return this.quien == null || (this.quien.isAlive() && this.quien.distanceToSqr(bot) < 16.0);
		}
	}

	Bot(Bots bots, Config.BotConfig cfg) {
		this.bots = bots;
		this.cfg = cfg;
		this.nombre = cfg.nombre;
		this.uuid = UUIDUtil.createOfflinePlayerUUID(cfg.nombre);
		this.marioneta = new Marioneta(bots, cfg.color);
		this.io = Executors.newSingleThreadExecutor(r -> {
			Thread t = new Thread(r, "cerebro-" + cfg.nombre);
			t.setDaemon(true);
			return t;
		});
	}

	private static InteractionHand mano(int l) {
		return l == DER ? InteractionHand.MAIN_HAND : InteractionHand.OFF_HAND;
	}

	private Vector3d mundo(Vector3d rel) {
		Vec3 o = this.jugador.position();
		return new Vector3d(rel).add(o.x, o.y, o.z);
	}

	// ===================================================================== nacer y morir

	/** Pone el cuerpo en el mundo: donde se le pide, o donde estaba la última vez, o en el punto de aparición. */
	void nacer(MinecraftServer server, ServerLevel nivelPedido, Vec3 donde) {
		GameProfile perfil = new GameProfile(this.uuid, this.nombre);
		CommonListenerCookie galleta = CommonListenerCookie.createInitial(perfil, false);
		try (ProblemReporter.ScopedCollector rep = new ProblemReporter.ScopedCollector(CerebroMod.LOG)) {
			Optional<ValueInput> datos = server.getPlayerList().loadPlayerData(new NameAndId(perfil))
				.map(t -> TagValueInput.create(rep, server.registryAccess(), t));
			ServerPlayer.SavedPosition guardada = datos.flatMap(t -> t.read(ServerPlayer.SavedPosition.MAP_CODEC))
				.orElse(ServerPlayer.SavedPosition.EMPTY);
			LevelData.RespawnData origen = server.getWorldData().overworldData().getRespawnData();
			ServerLevel nivel = nivelPedido;
			Vec3 pos = donde;
			float yaw = 0.0F;
			if (nivel == null || pos == null) {
				nivel = guardada.dimension().map(server::getLevel).orElse(null);
				if (nivel == null) {
					nivel = server.getLevel(origen.dimension());
					if (nivel == null) {
						nivel = server.overworld();
					}
				}
				pos = guardada.position().orElse(null);
				yaw = guardada.rotation().map(r -> r.x).orElse(origen.yaw());
				if (pos == null) {
					pos = superficie(nivel, origen.pos());
				}
			}
			nivel.getChunk(BlockPos.containing(pos));
			ServerPlayer p = new ServerPlayer(server, nivel, perfil, galleta.clientInformation());
			datos.ifPresent(p::load);
			p.snapTo(pos, yaw, 0.0F);
			ConexionSimulada c = new ConexionSimulada();
			this.canal = new EmbeddedChannel(c);
			Ganchos.BOTS.add(this.uuid);
			server.getPlayerList().placeNewPlayer(c, p, galleta);
			datos.ifPresent(t -> {
				p.loadAndSpawnEnderPearls(t);
				p.loadAndSpawnParentVehicle(t);
			});
			server.getConnection().getConnections().add(c);
			this.red = c;
			this.jugador = p;
		}
		this.cargando = 0;
		this.muertoTics = -1;
		this.cin.yaw = this.jugador.getYRot();
		this.cin.reiniciarMarcha();
		this.cin.calcular();
		this.hayAntes = false;
		this.vestibuloListo = 0;
		this.invisible();
		this.marioneta.crear(this.jugador.level(), this.jugador.position());
		CerebroMod.LOG.info("{} nace en {} {}", this.nombre, this.jugador.level().dimension().identifier(), this.jugador.blockPosition());
	}

	private static Vec3 superficie(ServerLevel nivel, BlockPos p) {
		nivel.getChunk(p);
		int y = nivel.getHeight(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, p.getX(), p.getZ());
		return new Vec3(p.getX() + 0.5, y, p.getZ() + 0.5);
	}

	/** El cuerpo de Minecraft no se ve: lo que se ve es la marioneta articulada. */
	private void invisible() {
		if (!this.jugador.hasEffect(MobEffects.INVISIBILITY)) {
			this.jugador.addEffect(new MobEffectInstance(MobEffects.INVISIBILITY, -1, 0, true, false, false));
		}
	}

	/** Saca el cuerpo del mundo (guarda su inventario y su posición como al salir un jugador). */
	void quitar() {
		this.soltarTodo();
		this.quitarAsiento();
		this.marioneta.quitar();
		if (this.jugador != null && this.red != null) {
			this.red.disconnect(Component.literal("el bot se retira"));
			this.red.handleDisconnection();
			this.jugador.level().getServer().getConnection().getConnections().remove(this.red);
		}
		Ganchos.BOTS.remove(this.uuid);
		this.jugador = null;
		this.red = null;
		if (this.canal != null) {
			this.canal.releaseInbound();
			this.canal.releaseOutbound();
			this.canal = null;
		}
	}

	void soltarTodo() {
		this.liberar();
		if (this.sostenidoPor != null) {
			this.sostenidoPor.liberar();
		}
		if (this.brazosMadre != null) {
			this.brazosMadre.soltar(this);
		}
		for (int l = 0; l < 2; l++) {
			this.dejarDeRomper(l);
		}
		this.enBoca = ItemStack.EMPTY;
		this.ofrecido = null;
		this.bocadoPendiente = this.bocadoEnviado = null;
	}

	// ===================================================================== el cerebro

	/** Arranca (si hace falta) y conecta su cerebro en segundo plano. */
	private void conectar(long tic) {
		if (this.conexion != null) {
			return;
		}
		if (this.conectando != null) {
			if (!this.conectando.isDone()) {
				return;
			}
			try {
				this.conexion = this.conectando.get();
				this.estadoCerebro = "conectado";
				this.ticsConCerebro = 0;
				CerebroMod.LOG.info("Cerebro de {} conectado: {} neuronas", this.nombre, this.neuronas);
			} catch (ExecutionException | InterruptedException e) {
				Throwable causa = e.getCause() != null ? e.getCause() : e;
				this.estadoCerebro = "error: " + causa.getMessage();
				this.reintentar = tic + 600;
				CerebroMod.LOG.warn("No se pudo conectar el cerebro de {}: {}", this.nombre, causa.toString());
			}
			this.conectando = null;
			return;
		}
		if (tic < this.reintentar) {
			return;
		}
		this.estadoCerebro = "arrancando";
		Path servidor = this.bots.servidor;
		Config cfg = this.bots.cfg;
		this.conectando = this.io.submit(() -> this.abrir(cfg, servidor));
	}

	/** En el hilo del cerebro: arranca el proceso, conecta, saluda, configura y da un primer paso. */
	private Conexion abrir(Config cfg, Path servidor) throws Exception {
		if (this.cfg.lanzar && !this.proceso.vivo()) {
			this.proceso.lanzar(cfg, this.cfg, servidor);
			this.estadoCerebro = "cargando la red";
		}
		long limite = System.currentTimeMillis() + 30L * 60_000L;   // el primer desarrollo de un cerebro tarda
		Exception ultimo = null;
		while (System.currentTimeMillis() < limite) {
			if (this.cfg.lanzar && !this.proceso.vivo()) {
				throw new IOException("el proceso del cerebro terminó (ver logs/cerebro-" + this.nombre + ".log)");
			}
			Conexion c;
			try {
				c = new Conexion(this.cfg.host, this.cfg.puerto, 15 * 60_000);
			} catch (ConnectException | SocketTimeoutException e) {
				ultimo = e;
				Thread.sleep(1000);
				continue;
			}
			try {
				JsonObject hola = Conexion.mensaje("hola");
				hola.addProperty("cliente", "minecraft:" + this.nombre);
				JsonObject m = c.pedir(hola);
				this.neuronas = (int) Datos.num(Datos.obj(m, "red"), "neuronas", 0);
				JsonObject conf = Conexion.mensaje("configurar");
				conf.addProperty("dt_ms", cfg.dtMs);
				conf.addProperty("detalle", "minimo");
				c.pedir(conf);
				this.estadoCerebro = "compilando";
				JsonObject paso = Conexion.mensaje("paso");
				paso.addProperty("dt_ms", cfg.dtMs);
				paso.add("obs", new JsonObject());
				c.pedir(paso);                                  // el primer paso compila el código de la red
				c.espera(cfg.esperaSegundos * 1000);
				return c;
			} catch (IOException | RuntimeException e) {
				c.close();
				throw e;
			}
		}
		throw new IOException("el cerebro no respondió a tiempo", ultimo);
	}

	private void perderCerebro(String motivo, long tic) {
		CerebroMod.LOG.warn("Se perdió el cerebro de {}: {}", this.nombre, motivo);
		Conexion c = this.conexion;
		this.conexion = null;
		if (c != null) {
			c.close();
		}
		if (this.enVuelo != null) {
			this.enVuelo.cancel(true);
			this.enVuelo = null;
		}
		this.estadoCerebro = "perdido (" + motivo + ")";
		this.reintentar = tic + 200;
		this.hayAccion = false;
	}

	/** 1. La acción que el cerebro calculó mientras el mundo hacía su tic. */
	void recibir(long tic) {
		if (this.enVuelo == null) {
			return;
		}
		try {
			JsonObject a = this.enVuelo.get(this.bots.cfg.esperaSegundos, TimeUnit.SECONDS);
			this.enVuelo = null;
			this.leerAccion(a);
		} catch (TimeoutException e) {
			this.perderCerebro("no respondió en " + this.bots.cfg.esperaSegundos + " s", tic);
		} catch (ExecutionException e) {
			this.perderCerebro(String.valueOf(e.getCause()), tic);
		} catch (InterruptedException e) {
			Thread.currentThread().interrupt();
			this.perderCerebro("interrumpido", tic);
		}
	}

	private void leerAccion(JsonObject a) {
		JsonObject art = Datos.obj(a, "articulaciones");
		for (int l = 0; l < 2; l++) {
			for (int s = 0; s < 10; s++) {
				JsonObject j = Datos.obj(art, Cinematica.SEGMENTOS[s] + "_" + Cinematica.LADOS[l]);
				if (j != null) {
					this.qCerebro[l][s] = Datos.acota(Datos.num(j, "angulo", this.qCerebro[l][s]), -1.0, 1.0);
					this.qIntencion[l][s] = Datos.acota(Datos.num(j, "intencion", this.qCerebro[l][s]), -1.0, 1.0);
					this.cin.par[l][s] = Datos.num(j, "par", 0.0);
				}
			}
		}
		JsonObject cab = Datos.obj(a, "cabeza");
		this.cin.giro = Datos.acota(Datos.num(cab, "giro", 0.0), -1.0, 1.0);
		this.cin.cabeceo = Datos.acota(Datos.num(cab, "cabeceo", 0.0), -1.0, 1.0);
		this.cin.ladeo = Datos.acota(Datos.num(cab, "ladeo", 0.0), -1.0, 1.0);
		JsonObject boca = Datos.obj(a, "boca");
		this.cin.mandibula = Datos.num(boca, "mandibula", 0.15);
		this.voz = Datos.num(boca, "voz", 0.0);
		this.conBocado = Datos.bool(boca, "con_bocado", false);
		this.tragado = Datos.bool(boca, "tragado", false);
		JsonObject ojos = Datos.obj(a, "ojos");
		for (int l = 0; l < 2; l++) {
			this.parpado[l] = Datos.num(Datos.obj(ojos, Cinematica.LADOS[l]), "parpado", 1.0);
		}
		JsonObject in = Datos.obj(a, "interno");
		if (in != null) {
			this.salud = Datos.num(in, "salud", this.salud);
			this.hambre = Datos.num(in, "hambre", this.hambre);
			this.cansancio = Datos.num(in, "cansancio", this.cansancio);
			this.malestar = Datos.num(in, "malestar", this.malestar);
			this.temperatura = Datos.num(in, "temperatura", this.temperatura);
			this.piernas = Datos.num(in, "piernas", this.piernas);
			this.espalda = Datos.num(in, "espalda", this.espalda);
			this.pielMedia = Datos.num(in, "piel", this.pielMedia);
		}
		// media de todos los nociceptores del cuerpo: un golpe en una sola parte da poco (0,02-0,05)
		this.dolorMedio = Datos.num(Datos.obj(a, "sentidos"), "dolor", 0.0);
		this.caricia = Datos.num(Datos.obj(a, "sentidos"), "caricia", 0.0);
		JsonObject an = Datos.obj(a, "animo");
		if (an != null) {
			this.animo = an;
		}
		this.hayAccion = true;
	}

	/** 6. Lo que siente en este tic, hacia el cerebro (su respuesta se recoge en el tic siguiente). */
	void enviar(long tic) {
		if (this.jugador == null || this.conexion == null || this.enVuelo != null || this.bots.pausa) {
			return;
		}
		JsonObject msg = Conexion.mensaje("paso");
		msg.addProperty("dt_ms", this.bots.cfg.dtMs);
		JsonObject obs = this.observar(tic);
		this.ultimaObs = obs;
		msg.add("obs", obs);
		boolean guardar = this.pedirGuardado
			|| (this.ticsConCerebro > 0 && this.ticsConCerebro % Math.max(200, this.bots.cfg.ticsEntreGuardados) == 0);
		boolean reanimar = this.pedirReanimar;
		this.pedirGuardado = this.pedirReanimar = false;
		this.bocadoEnviado = this.bocadoPendiente;
		Conexion c = this.conexion;
		this.enVuelo = this.io.submit(() -> {
			if (reanimar) {
				c.pedir(Conexion.mensaje("reanimar"));
			}
			if (guardar) {
				JsonObject g = Conexion.mensaje("guardar");
				g.addProperty("nombre", "ultimo");
				c.pedir(g);
			}
			long t0 = System.nanoTime();
			JsonObject r = c.pedir(msg);
			this.msPorPaso = (System.nanoTime() - t0) / 1e6;
			return r;
		});
		this.ticsConCerebro++;
	}

	void guardarPronto() {
		this.pedirGuardado = true;
	}

	/** Al parar el servidor o quitar el bot: guarda lo aprendido, se despide y cierra el proceso. */
	Future<?> apagar() {
		Conexion c = this.conexion;
		this.conexion = null;
		if (this.conectando != null) {
			this.conectando.cancel(true);
			this.conectando = null;
		}
		Future<?> f = this.io.submit(() -> {
			if (c != null) {
				try {
					c.espera(180_000);
					JsonObject g = Conexion.mensaje("guardar");
					g.addProperty("nombre", "ultimo");
					c.pedir(g);
					c.pedir(Conexion.mensaje("adios"));
				} catch (IOException | RuntimeException e) {
					CerebroMod.LOG.warn("No se pudo guardar el cerebro de {}: {}", this.nombre, e.toString());
				}
				c.close();
			}
			this.proceso.detener(1500);
		});
		this.enVuelo = null;
		this.io.shutdown();
		return f;
	}

	// ===================================================================== el tic del cuerpo

	/** 2-4. Mantenimiento, la acción sobre el cuerpo, las manos, la boca y la voz. */
	void vivir(long tic) {
		if (this.jugador == null) {
			return;
		}
		this.mantener(tic);
		ServerPlayer p = this.jugador;
		if (p.isDeadOrDying()) {
			return;
		}
		this.clima(p.level(), tic);
		if (!this.hayAccion) {                                  // sin cerebro: los músculos se relajan
			for (int l = 0; l < 2; l++) {
				for (int s = 0; s < 10; s++) {
					this.qCerebro[l][s] *= 0.95;
					this.qIntencion[l][s] = this.qCerebro[l][s];
				}
			}
			this.voz = 0.0;
			this.conBocado = this.tragado = false;
		}
		this.moverCuerpo();
		this.manos();
		this.boca();
		this.hablar(tic);
	}

	private void mantener(long tic) {
		if (this.red.getPacketListener() instanceof ServerGamePacketListenerImpl oyente && oyente.player != this.jugador) {
			this.jugador = oyente.player;
			this.renacido();
		}
		ServerPlayer p = this.jugador;
		int id = this.red.teleportPendiente;
		if (id >= 0) {
			this.red.teleportPendiente = -1;
			p.connection.resetPosition();                      // la confirmación llega desde donde ya está (sin «moved too quickly»)
			p.connection.handleAcceptTeleportPacket(new ServerboundAcceptTeleportationPacket(id, p.getX(), p.getY(), p.getZ(), p.getYRot(), p.getXRot()));
			this.cin.reiniciarMarcha();
			this.hayAntes = false;
			this.vestibuloListo = 0;
		}
		if (this.cargando >= 0 && ++this.cargando > 1) {
			p.connection.handleAcceptPlayerLoad(new ServerboundPlayerLoadedPacket());
			this.cargando = -1;
		}
		p.resetLastActionTime();
		p.level().getChunkSource().move(p);
		if ((tic & 31) == 0 && this.canal != null) {
			this.canal.releaseInbound();
			this.canal.releaseOutbound();
		}
		if (p.isDeadOrDying()) {
			if (this.muertoTics < 0) {
				this.muertoTics = 0;
				this.soltarTodo();
				this.quitarAsiento();
				this.marioneta.quitar();
			}
			if (++this.muertoTics >= ESPERA_REAPARICION) {
				p.connection.handleClientCommand(new ServerboundClientCommandPacket(ServerboundClientCommandPacket.Action.PERFORM_RESPAWN));
				if (p.connection.player != p) {
					this.jugador = p.connection.player;
					this.renacido();
				}
			}
			return;
		}
		this.invisible();
		if (!this.marioneta.existe() || this.marioneta.nivel() != p.level()) {
			this.marioneta.crear(p.level(), p.position());
		}
		if (!this.bots.pausa) {
			this.conectar(tic);
		}
	}

	private void renacido() {
		this.muertoTics = -1;
		this.cargando = 0;
		this.pedirReanimar = true;
		this.cin.yaw = this.jugador.getYRot();
		this.cin.reiniciarMarcha();
		this.hayAntes = false;
		this.vestibuloListo = 0;
		this.dolores.clear();
		this.caricias.clear();
		this.zzaSuave = 0.0;
		this.invisible();
		CerebroMod.LOG.info("{} reaparece en {}", this.nombre, this.jugador.blockPosition());
	}

	/**
	 * Una articulación que el mundo pone en un ángulo (el asiento, la mano del cuidador, un bloque): el cerebro nota la carga, lo
	 * que sus músculos tiran en contra.  `sinCarga` es el ángulo al que irían los músculos sin notar ninguna: el que le ponen, si
	 * lo lleva una mano o lo frena un bloque, y el de reposo si lo sostiene el asiento, que aguanta el peso de unas piernas
	 * relajadas.
	 */
	private void imponer(int l, int s, double q, double sinCarga) {
		this.carga[l][s] = Datos.acota(3.0 * (this.qIntencion[l][s] - sinCarga), -1.0, 1.0);
		this.cin.q[l][s] = q;
		this.impuesto[l][s] = true;
	}

	/** Las articulaciones (con los brazos que topan con algo detenidos), la marcha y la cabeza. */
	private void moverCuerpo() {
		ServerPlayer p = this.jugador;
		ServerLevel nivel = p.level();
		for (int l = 0; l < 2; l++) {
			for (int s = 0; s < 10; s++) {
				this.cin.q[l][s] = this.qCerebro[l][s];
				this.impuesto[l][s] = false;
				this.carga[l][s] = 0.0;
			}
		}
		this.decidirPostura(p);
		Asiento a = this.asiento;
		if (a != null && a.postura() == Cinematica.SENTADO) {
			// el asiento pone los muslos en horizontal; sentado en el suelo, además, las piernas estiradas
			for (int l = 0; l < 2; l++) {
				this.imponer(l, Cinematica.CADERA, Cinematica.qDe(Cinematica.CADERA, 90.0), 0.0);
				if (a.suelo() > -0.05) {
					this.imponer(l, Cinematica.RODILLA, Cinematica.qDe(Cinematica.RODILLA, 5.0), 0.0);
				}
			}
		}
		// la mano del cuidador lleva un brazo: primero lo acerca poco a poco y luego lo sostiene
		this.ticsSinGuia = this.guia != null && this.guiaTics > 0 ? 0 : Math.min(this.ticsSinGuia + 1, 1_000_000);
		if (this.guia != null && this.guiaTics > 0) {
			int l = this.guiaLado;
			double avance = Math.min(1.0, (this.guiaTotal - this.guiaTics + 1) / (double) this.guiaAcercar);
			int[] segs = {Cinematica.HOMBRO, Cinematica.CODO, Cinematica.MUNECA, Cinematica.DEDOS_MANO};
			for (int k = 0; k < 4; k++) {
				double q = this.guiaDesde[k] + avance * (this.guia[k] - this.guiaDesde[k]);
				this.imponer(l, segs[k], q, q);
			}
			if (--this.guiaTics <= 0) {
				this.guia = null;
			}
		}
		// un brazo que se metería en un bloque sólido se queda donde estaba y nota la carga.  Una vez frenado, el cerebro devuelve
		// el ángulo en el que se quedó: si sigue empujando se sabe por su intención, un poco más allá de donde está
		Vector3d tmp = new Vector3d();
		int[] brazo = {Cinematica.HOMBRO, Cinematica.CODO, Cinematica.MUNECA};
		for (int l = 0; l < 2; l++) {
			if (this.impuesto[l][Cinematica.HOMBRO]) {
				this.frenado[l] = false;
				continue;                                       // lo lleva el cuidador
			}
			double[] q = new double[3];
			for (int k = 0; k < 3; k++) {
				double antes = this.qAntes[l][brazo[k]];
				q[k] = this.frenado[l] ? antes + Datos.acota(this.qIntencion[l][brazo[k]] - antes, -EMPUJE, EMPUJE) : this.qCerebro[l][brazo[k]];
			}
			this.cin.manoCon(l, q[0], q[1], q[2], tmp);
			this.frenado[l] = this.hayAntes && solido(nivel, this.mundo(tmp));
			if (this.frenado[l]) {
				for (int s : brazo) {
					this.imponer(l, s, this.qAntes[l][s], this.qAntes[l][s]);
				}
			}
		}
		boolean sujeto = this.sujetoTics > 0 && a == null && !this.enBrazos();
		if (this.sujetoTics > 0) {
			this.sujetoTics--;
		}
		// el cuidador lo gira hacia donde quiere poco a poco (6° por tic, unos 120°/s), no de golpe:
		// un giro de un tic lanzaría las manos por el aire (y el otro bot lo notaría como un golpe)
		float giroSujeto = sujeto
			? p.getYRot() + (float) Datos.acota(Mth.wrapDegrees(this.sujetoYaw - p.getYRot()), -6.0, 6.0) : Float.NaN;
		this.cin.yaw = a != null && a.postura() == Cinematica.SENTADO ? a.yaw() : sujeto ? giroSujeto : p.getYRot();
		this.cin.calcular();
		double actividad = 0.0;
		for (int l = 0; l < 2; l++) {
			for (int s : new int[]{Cinematica.CADERA, Cinematica.RODILLA, Cinematica.HOMBRO, Cinematica.CODO}) {
				actividad += Math.abs(this.cin.q[l][s] - this.qAntes[l][s]);
			}
			System.arraycopy(this.cin.q[l], 0, this.qAntes[l], 0, 10);
		}
		this.medirMiembros();
		actividad = actividad / 8.0 * 20.0;                      // radianes normalizados por segundo

		if (this.enBrazos() || a != null || sujeto) {
			p.zza = 0.0F;
			p.xxa = 0.0F;
			p.setJumping(false);
			p.setSprinting(false);
			p.setShiftKeyDown(false);
			this.zzaSuave = 0.0;
			// sentado, o sujeto por el cuidador, se gira la cabeza, no el cuerpo
			float quieto = a != null && a.postura() == Cinematica.SENTADO ? a.yaw() : sujeto ? giroSujeto : Float.NaN;
			if (!Float.isNaN(quieto)) {
				p.setYRot(quieto);
				p.yBodyRot = quieto;
				p.setYHeadRot((float) (quieto + (this.cin.yawCabeza - this.cin.yaw)));
				p.setXRot((float) Datos.acota(this.cin.pitchCabeza, -90.0, 90.0));
			}
			return;
		}
		// marcha: el apoyo de los pies lleva el cuerpo; el jugador de Minecraft pone la física
		double v = this.cin.avance * 20.0;
		double velocidad = Math.max(0.01, p.getAttributeValue(Attributes.MOVEMENT_SPEED));
		double zza = Datos.acota(v / (43.17 * velocidad), -1.0, 1.0);
		boolean nada = p.isInWater() || p.isInLava();
		if (nada) {                                              // en el agua: bracear y patalear impulsa
			zza = Datos.acota(0.8 * actividad, 0.0, 1.0);
			p.setJumping(actividad > 0.6 && this.cin.pitchCabeza < -10.0);
		} else {
			p.setJumping(this.cin.salto);
		}
		this.zzaSuave += 0.5 * (zza - this.zzaSuave);
		p.zza = (float) this.zzaSuave;
		p.xxa = 0.0F;
		p.setSprinting(!nada && v > 4.6 && this.zzaSuave > 0.9);
		p.setShiftKeyDown(this.cin.agachado);
		float yaw = p.getYRot() + (float) this.cin.giroYaw;
		p.setYRot(yaw);
		p.yBodyRot = yaw;
		p.setYHeadRot((float) (yaw + (this.cin.yawCabeza - this.cin.yaw)));
		p.setXRot((float) Datos.acota(this.cin.pitchCabeza, -90.0, 90.0));
	}

	private static boolean solido(ServerLevel nivel, Vector3d m) {
		BlockPos bp = BlockPos.containing(m.x, m.y, m.z);
		BlockState s = nivel.getBlockState(bp);
		return !s.isAir() && dentro(nivel, bp, s, m, 0.0);
	}

	/** ¿Está el punto dentro de la forma de colisión del bloque (con un margen)? */
	private static boolean dentro(ServerLevel nivel, BlockPos bp, BlockState s, Vector3d m, double margen) {
		VoxelShape forma = s.getCollisionShape(nivel, bp);
		if (forma.isEmpty()) {
			return false;
		}
		double x = m.x - bp.getX(), y = m.y - bp.getY(), z = m.z - bp.getZ();
		for (AABB b : forma.toAabbs()) {
			if (x >= b.minX - margen && x <= b.maxX + margen && y >= b.minY - margen && y <= b.maxY + margen
				&& z >= b.minZ - margen && z <= b.maxZ + margen) {
				return true;
			}
		}
		return false;
	}

	// ===================================================================== postura

	String postura() {
		return Cinematica.POSTURAS[this.cin.postura];
	}

	/**
	 * El diario: apunta en el registro del servidor (logs/latest.log) cuándo sale de casa, cuándo
	 * vuelve (cuánto tiempo estuvo fuera y hasta dónde llegó), cuándo se duerme y se despierta, y
	 * cuándo empieza a tener hambre.  Con lo que ya apuntan otros sitios (se sienta, se tumba, se
	 * levanta, saca del cofre, se mete en la boca, traga) basta para seguir lo que hace sin mirarlo;
	 * minecraft-server/seguimiento.py lo resume.  Cada medio segundo; con histéresis, para no
	 * apuntar cada vez que roza la puerta o parpadea.
	 */
	void diario(long t) {
		ServerPlayer p = this.jugador;
		if (p == null || p.isDeadOrDying() || t % 10 != 0) {
			return;
		}
		Config.Casa casa = this.bots.cfg.casa;
		if (casa != null && p.level() == this.bots.server.overworld()) {
			// el interior: x0+1..x0+7 y z0+1..z0+5 (bloques), del suelo al techo
			double dx = Math.max(Math.max(casa.x + 1 - p.getX(), p.getX() - (casa.x + 8)), 0.0);
			double dz = Math.max(Math.max(casa.z + 1 - p.getZ(), p.getZ() - (casa.z + 6)), 0.0);
			double dy = Math.max(Math.max(casa.y - p.getY(), p.getY() - (casa.y + 4)), 0.0);
			double fuera = Math.sqrt(dx * dx + dy * dy + dz * dz);
			if (this.enCasa != 1 && fuera == 0.0) {
				if (this.enCasa == 0) {
					CerebroMod.LOG.info("{} vuelve a casa: {} s fuera; llegó a {} m de la casa", this.nombre,
						(t - this.salioEn) / 20, String.format(Locale.ROOT, "%.1f", this.lejosMax));
				} else {
					CerebroMod.LOG.info("{} está en casa", this.nombre);
				}
				this.enCasa = 1;
			} else if (this.enCasa != 0 && fuera > 1.0) {
				CerebroMod.LOG.info(this.enCasa == 1 ? "{} sale de casa" : "{} está fuera de casa, a {} m", this.nombre,
					String.format(Locale.ROOT, "%.1f", fuera));
				this.enCasa = 0;
				this.salioEn = t;
				this.lejosMax = fuera;
			}
			if (this.enCasa == 0) {
				if (fuera > this.lejosMax + 5.0) {
					CerebroMod.LOG.info("{} se aleja: {} m de la casa", this.nombre, String.format(Locale.ROOT, "%.1f", fuera));
				}
				this.lejosMax = Math.max(this.lejosMax, fuera);
			}
		}
		if (this.animo != null && this.animo.has("vigilia")) {
			double v = this.animo.get("vigilia").getAsDouble();
			String donde = this.asiento == null ? "de pie" : this.asiento.cama() ? "en la cama"
				: this.postura() + " en " + this.asiento.material().nombre();
			if (this.dormido != 1 && v < 0.3) {
				CerebroMod.LOG.info("{} se duerme ({})", this.nombre, donde);
				this.dormido = 1;
				this.durmioEn = t;
			} else if (this.dormido != 0 && v > 0.7) {
				if (this.dormido == 1) {
					CerebroMod.LOG.info("{} se despierta ({}; durmió {} min)", this.nombre, donde, (t - this.durmioEn) / 1200);
				}
				this.dormido = 0;
			}
		}
		int comida = p.getFoodData().getFoodLevel();
		if (this.conHambre != 1 && comida <= 14) {
			CerebroMod.LOG.info("{} tiene hambre (comida de Minecraft {} de 20)", this.nombre, comida);
			this.conHambre = 1;
		} else if (this.conHambre != 0 && comida >= 18) {
			if (this.conHambre == 1) {
				CerebroMod.LOG.info("{} está saciado (comida de Minecraft {} de 20)", this.nombre, comida);
			}
			this.conHambre = 0;
		}
	}

	boolean quieto() {
		return this.asiento != null;
	}

	Asiento asiento() {
		return this.asiento;
	}

	/**
	 * Lo que ordenan las piernas y el tronco decide la postura: doblar mucho las piernas (la cadera
	 * a menos de medio metro de la suela) durante medio segundo sienta el cuerpo, en un asiento si hay
	 * uno al alcance; sentado, estirar las piernas con el tronco inclinado hacia delante lo levanta;
	 * sentado en una cama, echarse hacia atrás lo tumba, y tumbado, incorporarse lo sienta.  Umbrales
	 * elegidos.
	 */
	private void decidirPostura(ServerPlayer p) {
		if (!this.hayAccion || this.enBrazos()) {
			this.ticsSentarse = this.ticsLevantarse = this.ticsTumbarse = this.ticsIncorporarse = 0;
			return;
		}
		double[][] q = this.qIntencion;                          // sentado, las caderas las pone el asiento: cuenta lo que quiere
		double ext = Math.max(Cinematica.extensionDe(q[IZQ][Cinematica.CADERA], q[IZQ][Cinematica.RODILLA], q[IZQ][Cinematica.TOBILLO]),
			Cinematica.extensionDe(q[DER][Cinematica.CADERA], q[DER][Cinematica.RODILLA], q[DER][Cinematica.TOBILLO]));
		double qTronco = 0.5 * (q[IZQ][Cinematica.TRONCO] + q[DER][Cinematica.TRONCO]);
		double flex = 0.5 * (Cinematica.grados(Cinematica.TRONCO, q[IZQ][Cinematica.TRONCO])
			+ Cinematica.grados(Cinematica.TRONCO, q[DER][Cinematica.TRONCO]));
		Asiento a = this.asiento;
		if (a == null) {
			boolean puede = this.sostiene == null && p.onGround() && !p.isInWater();
			this.ticsSentarse = puede && ext < 0.5 ? this.ticsSentarse + 1 : 0;
			if (this.ticsSentarse >= 10) {
				this.sentar();
			}
		} else if (a.postura() == Cinematica.SENTADO) {
			this.ticsLevantarse = ext > 0.75 && qTronco > 0.2 ? this.ticsLevantarse + 1 : 0;
			this.ticsTumbarse = a.cama() && flex < -15.0 ? this.ticsTumbarse + 1 : 0;
			if (this.ticsLevantarse >= 6) {
				this.levantar();
			} else if (this.ticsTumbarse >= 10) {
				this.acostar();
			}
		} else {
			this.ticsIncorporarse = flex > 40.0 ? this.ticsIncorporarse + 1 : 0;
			if (this.ticsIncorporarse >= 10) {
				Direction d = a.haciaCabeza();
				Vec3 s = a.punto().add(-0.1 * d.getStepX(), 0.0, -0.1 * d.getStepZ());
				this.ponerEn(new Asiento(Cinematica.SENTADO, s, d.getOpposite().toYRot(), false, Tablas.LANA, 0.0, true, d, a.bloque()),
					"se incorpora en la cama");
			}
		}
	}

	/** Se sienta: en un asiento al alcance (un escalón o una losa por abajo, una cama) o en el suelo. */
	boolean sentar() {
		ServerPlayer p = this.jugador;
		if (p == null || p.isDeadOrDying() || this.enBrazos()) {
			return false;
		}
		if (this.asiento != null) {
			return this.asiento.postura() == Cinematica.SENTADO;
		}
		ServerLevel nivel = p.level();
		Asiento a = this.buscarAsiento(nivel, p);
		if (a == null) {
			if (!p.onGround()) {
				return false;
			}
			Vec3 o = p.position();
			Vector3d atras = new Vector3d(this.cin.adelante).mul(-0.45);
			BlockPos detras = BlockPos.containing(o.x + atras.x, o.y + 0.6, o.z + atras.z);
			boolean respaldo = !nivel.getBlockState(detras).getCollisionShape(nivel, detras).isEmpty();
			a = new Asiento(Cinematica.SENTADO, o, p.getYRot(), respaldo, Tablas.material(nivel.getBlockState(p.getOnPos())), 0.0, false,
				null, null);
		}
		this.ponerEn(a, "se sienta");
		return true;
	}

	/** El cuidador lo sienta en un sitio exacto (un banco para dos, por ejemplo). */
	boolean sentarEn(Vec3 punto, float yaw, boolean respaldo, Tablas.Material material, double suelo, BlockPos bloque) {
		if (this.jugador == null || this.jugador.isDeadOrDying() || this.enBrazos()) {
			return false;
		}
		this.ponerEn(new Asiento(Cinematica.SENTADO, punto, yaw, respaldo, material, suelo, false, null, bloque), "se sienta");
		return true;
	}

	/** Se tumba boca arriba: donde está sentado en una cama, o en la cama más cercana (a dos bloques). */
	boolean acostar() {
		ServerPlayer p = this.jugador;
		if (p == null || p.isDeadOrDying() || this.enBrazos()) {
			return false;
		}
		Asiento a = this.asiento;
		if (a != null && a.postura() == Cinematica.TUMBADO) {
			return true;
		}
		if (a != null && a.cama()) {
			Direction d = a.haciaCabeza();
			Vec3 o = a.punto().add(0.1 * d.getStepX(), 0.0, 0.1 * d.getStepZ());
			this.ponerEn(new Asiento(Cinematica.TUMBADO, o, d.getOpposite().toYRot(), false, Tablas.LANA, -0.5625, true, d, a.bloque()),
				"se tumba en la cama");
			return true;
		}
		ServerLevel nivel = p.level();
		BlockPos base = p.blockPosition();
		BlockPos pie = null;
		double dmin = Double.MAX_VALUE;
		for (int dy = -1; dy <= 0; dy++) {
			for (int dx = -2; dx <= 2; dx++) {
				for (int dz = -2; dz <= 2; dz++) {
					BlockPos bp = base.offset(dx, dy, dz);
					BlockState s = nivel.getBlockState(bp);
					if (s.getBlock() instanceof AbstractBedBlock && s.getValue(AbstractBedBlock.PART) == BedPart.FOOT) {
						double d = Vec3.atCenterOf(bp).distanceToSqr(p.position());
						if (d < dmin) {
							dmin = d;
							pie = bp.immutable();
						}
					}
				}
			}
		}
		return pie != null && this.acostarEn(pie, 0.0);
	}

	/**
	 * Lo tumba en la cama cuyo pie es `pie`, desplazado `lateral` metros a su izquierda (para que
	 * dos duerman juntos en dos camas pegadas).
	 */
	boolean acostarEn(BlockPos pie, double lateral) {
		ServerPlayer p = this.jugador;
		if (p == null || p.isDeadOrDying() || this.enBrazos()) {
			return false;
		}
		BlockState s = p.level().getBlockState(pie);
		if (!(s.getBlock() instanceof AbstractBedBlock)) {
			return false;
		}
		Direction d = s.getValue(AbstractBedBlock.FACING);
		Vec3 o = Vec3.atBottomCenterOf(pie).add(0.5 * d.getStepX() - lateral * d.getStepZ(), 0.5625, 0.5 * d.getStepZ() + lateral * d.getStepX());
		this.ponerEn(new Asiento(Cinematica.TUMBADO, o, d.getOpposite().toYRot(), false, Tablas.LANA, -0.5625, true, d, pie),
			"se tumba en la cama");
		return true;
	}

	/** Un asiento al alcance (a menos de 0,9 m): escalones y losas por abajo, y camas. */
	private Asiento buscarAsiento(ServerLevel nivel, ServerPlayer p) {
		Vec3 o = p.position();
		BlockPos base = p.blockPosition();
		Asiento mejor = null;
		double dmin = 0.9;
		for (int dy = -1; dy <= 0; dy++) {
			for (int dx = -1; dx <= 1; dx++) {
				for (int dz = -1; dz <= 1; dz++) {
					Asiento a = asientoEn(nivel, base.offset(dx, dy, dz), p.getYRot());
					if (a != null) {
						double d = Math.hypot(a.punto().x - o.x, a.punto().z - o.z);
						if (d < dmin) {
							dmin = d;
							mejor = a;
						}
					}
				}
			}
		}
		return mejor;
	}

	/**
	 * El asiento que ofrece un bloque: un escalón por abajo es una silla (se sienta en el peldaño
	 * bajo, de espaldas a la parte alta, que hace de respaldo); una losa por abajo, un taburete; una
	 * cama, sentarse en ella con las piernas sobre el colchón.
	 */
	static Asiento asientoEn(ServerLevel nivel, BlockPos bp, float yaw) {
		BlockState s = nivel.getBlockState(bp);
		if (s.getBlock() instanceof StairBlock && s.getValue(StairBlock.HALF) == Half.BOTTOM) {
			Direction mira = s.getValue(StairBlock.FACING).getOpposite();
			Vec3 c = Vec3.atBottomCenterOf(bp).add(0.2 * mira.getStepX(), 0.5, 0.2 * mira.getStepZ());
			return new Asiento(Cinematica.SENTADO, c, mira.toYRot(), true, Tablas.material(s), -0.5, false, null, bp.immutable());
		}
		if (s.getBlock() instanceof SlabBlock && s.getValue(SlabBlock.TYPE) == SlabType.BOTTOM) {
			return new Asiento(Cinematica.SENTADO, Vec3.atBottomCenterOf(bp).add(0.0, 0.5, 0.0), yaw, false, Tablas.material(s), -0.5,
				false, null, bp.immutable());
		}
		if (s.getBlock() instanceof AbstractBedBlock) {
			Direction d = s.getValue(AbstractBedBlock.FACING);
			BlockPos pie = s.getValue(AbstractBedBlock.PART) == BedPart.FOOT ? bp : bp.relative(d.getOpposite());
			Vec3 c = Vec3.atBottomCenterOf(pie).add(0.4 * d.getStepX(), 0.5625, 0.4 * d.getStepZ());
			return new Asiento(Cinematica.SENTADO, c, d.getOpposite().toYRot(), false, Tablas.LANA, 0.0, true, d, pie.immutable());
		}
		return null;
	}

	private static boolean sostiene(BlockState s) {
		return s.getBlock() instanceof StairBlock || s.getBlock() instanceof SlabBlock || s.getBlock() instanceof AbstractBedBlock;
	}

	private void ponerEn(Asiento a, String que) {
		ServerPlayer p = this.jugador;
		this.liberar();
		for (int l = 0; l < 2; l++) {
			this.dejarDeRomper(l);
		}
		boolean yaEnCama = this.asiento != null && this.asiento.cama();
		this.asiento = a;
		this.cin.postura = a.postura();
		if (a.haciaCabeza() != null) {
			this.cin.haciaCabeza.set(a.haciaCabeza().getStepX(), 0, a.haciaCabeza().getStepZ());
		}
		if (a.cama() && !yaEnCama) {
			this.calorCama = this.aire;
		}
		Ganchos.QUIETOS.add(this.uuid);
		p.setPos(a.punto().x, a.punto().y, a.punto().z);
		p.setDeltaMovement(Vec3.ZERO);
		p.setNoGravity(true);
		p.resetFallDistance();
		if (a.postura() == Cinematica.SENTADO) {
			p.setYRot(a.yaw());
			p.yBodyRot = a.yaw();
			p.setYHeadRot(a.yaw());
		}
		this.cin.reiniciarMarcha();
		this.hayAntes = false;
		this.vestibuloListo = 0;
		this.capsulas.olvidar();
		this.ticsSentarse = this.ticsLevantarse = this.ticsTumbarse = this.ticsIncorporarse = 0;
		CerebroMod.LOG.info("{} {} ({}{})", this.nombre, que, a.material().nombre(), a.respaldo() ? ", con respaldo" : "");
	}

	/** Se levanta: de pie delante del asiento o junto a la cama, donde quepa. */
	void levantar() {
		Asiento a = this.asiento;
		ServerPlayer p = this.jugador;
		if (a == null || p == null) {
			return;
		}
		this.quitarAsiento();
		ServerLevel nivel = p.level();
		double ySuelo = a.punto().y + Math.min(0.0, a.suelo());
		List<Vec3> sitios = new ArrayList<>();
		if (a.cama()) {
			Direction d = a.haciaCabeza();
			double lx = -d.getStepZ(), lz = d.getStepX();
			for (double lado : new double[]{1.0, -1.0, 1.5, -1.5}) {
				sitios.add(new Vec3(a.punto().x + lado * lx, ySuelo, a.punto().z + lado * lz));
			}
			sitios.add(new Vec3(a.punto().x - 1.6 * d.getStepX(), ySuelo, a.punto().z - 1.6 * d.getStepZ()));
		} else {
			double psi = Math.toRadians(a.yaw());
			sitios.add(new Vec3(a.punto().x - 0.6 * Math.sin(psi), ySuelo, a.punto().z + 0.6 * Math.cos(psi)));
		}
		sitios.add(new Vec3(a.punto().x, ySuelo, a.punto().z));
		for (Vec3 s : sitios) {
			if (nivel.noCollision(p, p.getDimensions(Pose.STANDING).makeBoundingBox(s))) {
				p.setPos(s.x, s.y, s.z);
				break;
			}
		}
		p.setDeltaMovement(Vec3.ZERO);
		CerebroMod.LOG.info("{} se levanta", this.nombre);
	}

	/** Deja de estar sentado o tumbado donde está (al morir, al quitarlo, al traerlo o si lo cogen). */
	private void quitarAsiento() {
		if (this.asiento == null) {
			return;
		}
		this.asiento = null;
		this.cin.postura = Cinematica.DE_PIE;
		Ganchos.QUIETOS.remove(this.uuid);
		if (this.jugador != null && !this.enBrazos()) {
			this.jugador.setNoGravity(false);
		}
		this.cin.reiniciarMarcha();
		this.hayAntes = false;
		this.vestibuloListo = 0;
		this.capsulas.olvidar();
	}

	/** Tras moverse todos: el asiento sostiene el cuerpo donde está (si desaparece, se levanta). */
	void sostenerAsiento() {
		Asiento a = this.asiento;
		ServerPlayer p = this.jugador;
		if (a == null || p == null) {
			return;
		}
		if (p.isDeadOrDying()) {
			this.quitarAsiento();
			return;
		}
		if (a.bloque() != null && !sostiene(p.level().getBlockState(a.bloque()))) {
			this.levantar();
			return;
		}
		p.setPos(a.punto().x, a.punto().y, a.punto().z);
		p.setDeltaMovement(Vec3.ZERO);
		p.resetFallDistance();
		p.setNoGravity(true);
	}

	// ===================================================================== el aire que rodea el cuerpo

	/**
	 * El aire alrededor del cuerpo.  Dentro de un sitio cerrado (techo y paredes) el aire se templa
	 * (+5 °C) y no corre; a cielo abierto, el sol calienta de día (+3 °C) y la noche despejada enfría
	 * (−2 °C más que la noche bajo techo); antorchas, faroles, hogueras y hornos calientan lo que
	 * tienen cerca (más en un sitio cerrado); la lluvia moja, y el aire que corre y la ropa mojada se
	 * llevan el calor de la piel.  La manta y el contacto con otro cuerpo abrigan.  Aproximaciones con
	 * valores elegidos, no datos del juego.
	 */
	private void clima(ServerLevel nivel, long tic) {
		ServerPlayer p = this.jugador;
		Vector3d cab = this.mundo(this.cin.cabeza);
		BlockPos bp = BlockPos.containing(cab.x, cab.y, cab.z);
		if (tic - this.ticClima >= 20 || tic < this.ticClima) {
			this.ticClima = tic;
			this.cieloAbierto = nivel.canSeeSky(bp);
			Vector3d pecho = this.mundo(new Vector3d(this.cin.pelvis).add(this.cin.cuello).mul(0.5));
			int paredes = 0;
			for (int k = 0; k < 8; k++) {
				double ang = k * Math.PI / 4.0, dx = Math.cos(ang), dz = Math.sin(ang);
				for (double d = 0.5; d <= 6.0; d += 0.5) {
					BlockPos q = BlockPos.containing(pecho.x + d * dx, pecho.y, pecho.z + d * dz);
					BlockState s = nivel.getBlockState(q);
					if (!s.isAir() && !s.getCollisionShape(nivel, q).isEmpty()) {
						paredes++;
						break;
					}
				}
			}
			double w = paredes / 8.0;
			this.encierro = this.cieloAbierto ? 0.15 * w : 0.4 + 0.6 * w;
			this.calorFuentes = calorCerca(nivel, cab, this.encierro);
		}
		boolean llueve = nivel.isRainingAt(bp.above());
		double t = this.temperaturaExterior(nivel, bp);
		if (this.cieloAbierto && nivel.dimensionType().hasSkyLight()) {
			t += esDeNoche(nivel, bp) ? -2.0 : (llueve ? 0.0 : 3.0);
		}
		this.aire = t + 5.0 * this.encierro + this.calorFuentes;
		double dt = 0.05;
		if (p.isInWater()) {
			this.mojado = 1.0;
		} else if (llueve) {
			this.mojado += (1.0 - this.mojado) * dt / 30.0;
		} else {
			this.mojado = Math.max(0.0, this.mojado - dt / 120.0 * (this.encierro > 0.5 || this.calorFuentes > 2.0 ? 2.0 : 1.0));
		}
		double v = (1.0 + 0.3 * (1.0 - this.encierro) + (llueve ? 0.4 : 0.0)) * (1.0 + 0.5 * this.mojado);
		if (p.isInWater()) {
			v += 2.0;
		}
		Asiento a = this.asiento;
		if (a != null && a.postura() == Cinematica.TUMBADO && a.cama()) {
			// la manta.  Abriga poco porque el cuerpo ya va vestido y no baja el metabolismo al dormir:
			// con 0,5 la temperatura central subía 0,45 °C por hora del cuerpo en una cama a 18 °C
			v *= 0.85;
		}
		v *= Math.max(0.8, 1.0 - 0.1 * this.cuerposJuntos);        // acurrucados
		if (this.enBrazos()) {
			v *= 0.85;                                             // en brazos, contra el cuerpo de quien lo lleva
		}
		this.viento = v;
		if (a != null && a.cama()) {                               // la cama se calienta con el cuerpo en un minuto
			this.calorCama += (33.0 - this.calorCama) * dt / 60.0;
		} else {
			this.calorCama = this.aire;
		}
	}

	/** °C de más que dan las fuentes de calor encendidas a menos de 6 bloques: q/(1 + (d/1,5)²), más si el sitio es cerrado. */
	private static double calorCerca(ServerLevel nivel, Vector3d c, double encierro) {
		double suma = 0.0;
		BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
		int cx = (int) Math.floor(c.x), cy = (int) Math.floor(c.y), cz = (int) Math.floor(c.z);
		for (int dx = -6; dx <= 6; dx++) {
			for (int dy = -3; dy <= 3; dy++) {
				for (int dz = -6; dz <= 6; dz++) {
					m.set(cx + dx, cy + dy, cz + dz);
					BlockState s = nivel.getBlockState(m);
					if (s.isAir()) {
						continue;
					}
					double q = Tablas.calorBloque(s);
					if (q > 0.0) {
						double d = Math.sqrt(Math.pow(m.getX() + 0.5 - c.x, 2) + Math.pow(m.getY() + 0.5 - c.y, 2) + Math.pow(m.getZ() + 0.5 - c.z, 2));
						if (d <= 6.0) {
							suma += q / (1.0 + (d / 1.5) * (d / 1.5));
						}
					}
				}
			}
		}
		return Math.min(15.0, suma * (0.4 + 0.6 * encierro));
	}

	private static boolean esDeNoche(ServerLevel nivel, BlockPos bp) {
		if (!nivel.dimensionType().hasSkyLight()) {
			return false;
		}
		double sol = Math.toRadians(nivel.environmentAttributes().getValue(EnvironmentAttributes.SUN_ANGLE, Vec3.atCenterOf(bp)));
		return Math.cos(sol) < -0.05;
	}

	/** °C de lo que toca la piel: la propia del material o la del aire (el agua, algo más fría). */
	private double temperaturaDe(Tablas.Material m) {
		if (m.temperatura() != null) {
			return m.temperatura();
		}
		return m == Tablas.AGUA ? Math.max(4.0, this.aire - 6.0) : this.aire;
	}

	/** Mientras la mano izquierda actúa, el juego cree que es la principal (herramienta y arma de esa mano). */
	private void conMano(int l, Runnable r) {
		ServerPlayer p = this.jugador;
		if (l == DER) {
			r.run();
			return;
		}
		ItemStack a = p.getMainHandItem(), b = p.getOffhandItem();
		p.setItemInHand(InteractionHand.MAIN_HAND, b);
		p.setItemInHand(InteractionHand.OFF_HAND, a);
		try {
			r.run();
		} finally {
			ItemStack usada = p.getMainHandItem();
			p.setItemInHand(InteractionHand.MAIN_HAND, p.getOffhandItem());
			p.setItemInHand(InteractionHand.OFF_HAND, usada);
		}
	}

	/** Golpear, empujar, agarrar y soltar con cada mano. */
	private void manos() {
		ServerPlayer p = this.jugador;
		ServerLevel nivel = p.level();
		for (int l = 0; l < 2; l++) {
			InteractionHand mano = mano(l);
			Vector3d dedos = this.mundo(this.cin.dedos[l]);
			Vector3d palma = this.mundo(this.cin.mano[l]);
			// la velocidad de la mano en los ejes del propio cuerpo [izquierda, arriba, adelante]: un
			// golpe es un movimiento del brazo o del tronco, no caer, girar entero ni que lo lleven en brazos
			Vector3d rel = this.cin.dedos[l];
			double lx = rel.dot(this.cin.izquierda), ly = rel.y, lz = rel.dot(this.cin.adelante);
			if (this.hayAntes) {
				this.velMano[l].set(lx - this.dedosAntes[l].x, ly - this.dedosAntes[l].y, lz - this.dedosAntes[l].z).mul(20.0);
			} else {
				this.velMano[l].zero();
			}
			this.dedosAntes[l].set(lx, ly, lz);
			// lo que mueve la mano su brazo, en ejes del mundo (Bots.dedos: un manotazo): la mano respecto del hombro en
			// los últimos 200 ms (medirMiembros), como en el sonajero, sin el temblor de un tic a otro; nada si en ese
			// tiempo el brazo lo ha llevado el cuidador o lo ha parado un bloque (ni al soltarlo, cuando vuelve de golpe
			// adonde lo tiene el cerebro)
			boolean libre = !this.impuesto[l][Cinematica.HOMBRO] && !this.impuesto[l][Cinematica.CODO] && !this.impuesto[l][Cinematica.MUNECA];
			this.ticsBrazoLibre[l] = libre ? Math.min(this.ticsBrazoLibre[l] + 1, 1_000) : 0;
			Vector3d[] hm = this.manoAntes[l];
			if (this.ticsBrazoLibre[l] >= 5 && hm[0] != null && hm[4] != null) {
				Vector3d d = new Vector3d(hm[0]).sub(hm[4]).mul(5.0);         // m/s en el marco del cuerpo: [adelante, arriba, izquierda]
				double yaw = Math.toRadians(this.cin.yaw), sen = Math.sin(yaw), cos = Math.cos(yaw);
				// de vuelta a los ejes del mundo: adelante (-sen, 0, cos) e izquierda (cos, 0, sen), como en medirMiembros
				this.velPropia[l].set(-d.x * sen + d.z * cos, d.y, d.x * cos + d.z * sen);
			} else {
				this.velPropia[l].zero();
			}
			double rapidez = this.velMano[l].length();
			double cierre = this.cin.cierre(l);
			boolean cierra = cierre > 0.6 && this.cierreAntes[l] <= 0.6;
			this.cierreAntes[l] = cierre;
			for (int[] espera : new int[][]{this.esperaGolpe, this.esperaAgarre, this.esperaUso}) {
				if (espera[l] > 0) {
					espera[l]--;
				}
			}
			this.contactoMano[l] = 0.0;
			this.temperaturaMano[l] = null;
			this.efusividadMano[l] = null;

			// ---- un bloque en la punta de los dedos: se nota su material (la piedra fría, la lana tibia)
			BlockPos bp = BlockPos.containing(dedos.x, dedos.y, dedos.z);
			BlockState bs = nivel.getBlockState(bp);
			if (!bs.isAir() && (dentro(nivel, bp, bs, dedos, 0.03) || !bs.getFluidState().isEmpty())) {
				Tablas.Material mat = Tablas.material(bs);
				this.temperaturaMano[l] = this.temperaturaDe(mat);
				this.efusividadMano[l] = mat.efusividad();
				if (bs.getFluidState().isEmpty()) {
					float dureza = bs.getDestroySpeed(nivel, bp);
					this.contactoMano[l] = Datos.acota(0.3 + rapidez / 3.0 * (0.5 + 0.5 * Math.min(1.0, Math.max(0.0F, dureza) / 1.5)), 0.3, 1.6);
					if (rapidez > 2.5 && this.esperaGolpe[l] == 0) {
						this.golpear(l, bp, bs, rapidez);
						this.esperaGolpe[l] = 5;
					} else if (rapidez < 0.8 && cierre < 0.45) {
						if (++this.presion[l] >= 10 && this.esperaUso[l] == 0) {
							this.usar(l, bp, dedos);
							this.presion[l] = 0;
							this.esperaUso[l] = 20;
						}
					} else {
						this.presion[l] = 0;
					}
				}
			} else {
				this.presion[l] = 0;
			}
			if (this.rompiendo[l] != null && ++this.sinGolpe[l] > 60) {
				this.dejarDeRomper(l);
			}

			// ---- una entidad
			Entity tocada = this.entidadEn(nivel, dedos);
			if (tocada != null) {
				this.contactoMano[l] = Math.max(this.contactoMano[l], Datos.acota(0.3 + rapidez / 4.0, 0.3, 1.3));
				if (rapidez > 2.5 && this.esperaGolpe[l] == 0 && p.getAttackStrengthScale(0.5F) > 0.9F) {
					this.conMano(l, () -> p.attack(tocada));
					p.resetAttackStrengthTicker();
					p.swing(mano, SwingAnimation.DEFAULT, true);
					this.esperaGolpe[l] = 10;
				}
			}

			// ---- agarrar y soltar
			ItemStack enMano = p.getItemInHand(mano);
			if (enMano.isEmpty() && this.sostiene == null) {
				if (cierra && this.esperaAgarre[l] == 0) {
					// Un bebé no levanta a otro bebé: si la mano se cierra sobre el otro bot, lo agarra
					// sin cogerlo en brazos (el tacto de los dos va por Bots.dedos).  En brazos solo se lo
					// ponen con /cerebro sostener.
					ItemEntity it = objetoCerca(nivel, palma, 0.35, false);
					if (it != null) {
						p.setItemInHand(mano, it.getItem().copy());
						it.discard();
						nivel.playSound(null, palma.x, palma.y, palma.z, SoundEvents.ITEM_PICKUP, SoundSource.PLAYERS, 0.2F, 1.4F);
					} else {
						// la mano que se cierra con los dedos dentro de un cofre saca una pieza de comida
						ItemStack sacado = sacarDeCofre(nivel, dedos, palma);
						if (!sacado.isEmpty()) {
							p.setItemInHand(mano, sacado);
							nivel.playSound(null, palma.x, palma.y, palma.z, SoundEvents.CHEST_OPEN, SoundSource.BLOCKS, 0.3F, 1.2F);
							CerebroMod.LOG.info("{} saca del cofre {}", this.nombre,
								BuiltInRegistries.ITEM.getKey(sacado.getItem()).getPath());
						}
					}
				}
			} else if (!enMano.isEmpty() && cierre < 0.25) {
				this.soltar(l, palma);
			}
			if (this.sostiene != null && this.manoSostiene == l && cierre < 0.3) {
				this.liberar();
			}
		}
		this.hayAntes = true;
	}

	/**
	 * Rebuscar en un cofre: si la punta de los dedos o la palma están dentro de un bloque que guarda
	 * cosas (un cofre, un barril), al cerrar la mano saca una pieza de la primera comida que haya.  Es
	 * lo que haría una mano metida en un cofre abierto; el mod no abre su ventana (un bot no tiene
	 * pantalla).  Lo demás que guarde el cofre no sale.
	 */
	private static ItemStack sacarDeCofre(ServerLevel nivel, Vector3d dedos, Vector3d palma) {
		for (Vector3d punto : new Vector3d[]{dedos, palma}) {
			BlockPos bp = BlockPos.containing(punto.x, punto.y, punto.z);
			if (nivel.getBlockEntity(bp) instanceof net.minecraft.world.Container caja) {
				for (int i = 0; i < caja.getContainerSize(); i++) {
					ItemStack s = caja.getItem(i);
					if (!s.isEmpty() && Tablas.esComida(s)) {
						ItemStack uno = caja.removeItem(i, 1);
						caja.setChanged();
						return uno;
					}
				}
			}
		}
		return ItemStack.EMPTY;
	}

	private void golpear(int l, BlockPos bp, BlockState bs, double rapidez) {
		ServerPlayer p = this.jugador;
		ServerLevel nivel = p.level();
		if (!bp.equals(this.rompiendo[l])) {
			this.dejarDeRomper(l);
			this.rompiendo[l] = bp.immutable();
			this.progreso[l] = 0.0F;
		}
		this.sinGolpe[l] = 0;
		float[] avance = new float[1];
		this.conMano(l, () -> avance[0] = bs.getDestroyProgress(p, nivel, bp));
		// un golpe equivale a unos cinco tics de picar con el botón apretado (parámetro elegido)
		this.progreso[l] += avance[0] * 5.0F * (float) Math.min(2.0, rapidez / 2.5);
		int grieta = 0x40000000 | (p.getId() << 1) | l;
		if (this.progreso[l] >= 1.0F) {
			nivel.destroyBlockProgress(grieta, bp, -1);
			this.conMano(l, () -> p.gameMode.destroyBlock(bp));
			this.rompiendo[l] = null;
			this.progreso[l] = 0.0F;
		} else {
			nivel.destroyBlockProgress(grieta, bp, (int) (this.progreso[l] * 10.0F));
			bs.getSounds(nivel).hitSound().ifPresent(h -> nivel.playSound(null, bp.getX() + 0.5, bp.getY() + 0.5, bp.getZ() + 0.5,
				h, SoundSource.BLOCKS, 0.4F, 0.8F));
		}
		p.swing(mano(l), SwingAnimation.DEFAULT, true);
	}

	private void dejarDeRomper(int l) {
		if (this.rompiendo[l] != null && this.jugador != null) {
			this.jugador.level().destroyBlockProgress(0x40000000 | (this.jugador.getId() << 1) | l, this.rompiendo[l], -1);
		}
		this.rompiendo[l] = null;
		this.progreso[l] = 0.0F;
		this.sinGolpe[l] = 0;
	}

	/** Empujar despacio con la mano abierta: usa el bloque (puertas, palancas...) o pone lo que lleva. */
	private void usar(int l, BlockPos bp, Vector3d dedos) {
		ServerPlayer p = this.jugador;
		Vector3d dir = new Vector3d(this.cin.dedos[l]).sub(this.cin.muneca[l]);
		Direction cara = Direction.getApproximateNearest(dir.x, dir.y, dir.z).getOpposite();
		BlockHitResult golpe = new BlockHitResult(new Vec3(dedos.x, dedos.y, dedos.z), cara, bp, false);
		InteractionHand mano = mano(l);
		ItemStack antes = p.getItemInHand(mano);
		boolean bloque = antes.getItem() instanceof BlockItem;
		int cuantos = antes.getCount();
		BlockState junto = p.level().getBlockState(bp.relative(cara));
		InteractionResult r = p.gameMode.useItemOn(p, p.level(), antes, mano, golpe);
		if (r.consumesAction()) {
			p.swing(mano, SwingAnimation.DEFAULT, true);
			ItemStack despues = p.getItemInHand(mano);
			BlockPos puesto = bp.relative(cara);
			if (bloque && (despues.isEmpty() || despues.getCount() < cuantos || p.hasInfiniteMaterials())
				&& p.level().getBlockState(puesto) != junto) {
				this.bloquesPuestos++;
				CerebroMod.LOG.info("{} pone un bloque ({}) en {} {} {}", this.nombre, BuiltInRegistries.BLOCK.getKey(
					p.level().getBlockState(puesto).getBlock()).getPath(), puesto.getX(), puesto.getY(), puesto.getZ());
				this.bots.puesto(this, puesto);
			}
		}
	}

	private void soltar(int l, Vector3d palma) {
		ServerPlayer p = this.jugador;
		InteractionHand mano = mano(l);
		ItemStack s = p.getItemInHand(mano);
		Vec3 cuerpo = p.getDeltaMovement();
		Vector3d v = new Vector3d(this.cin.izquierda).mul(this.velMano[l].x).add(0.0, this.velMano[l].y, 0.0)
			.fma(this.velMano[l].z, this.cin.adelante).mul(0.05).add(cuerpo.x, cuerpo.y, cuerpo.z);  // m/s -> bloques por tic
		ItemEntity it = new ItemEntity(p.level(), palma.x, palma.y - 0.1, palma.z, s.copy(),
			Datos.acota(v.x, -1.5, 1.5), Datos.acota(v.y, -1.5, 1.5), Datos.acota(v.z, -1.5, 1.5));
		it.setPickUpDelay(20);
		it.setThrower(p);
		p.level().addFreshEntity(it);
		p.setItemInHand(mano, ItemStack.EMPTY);
		this.esperaAgarre[l] = 10;
	}

	/** La entidad que tocan los dedos (los demás bots no: a ellos se los toca por su cuerpo, en Bots.tocarse). */
	private Entity entidadEn(ServerLevel nivel, Vector3d m) {
		AABB caja = new AABB(m.x - 0.05, m.y - 0.05, m.z - 0.05, m.x + 0.05, m.y + 0.05, m.z + 0.05);
		for (Entity e : nivel.getEntities(this.jugador, caja, e -> e.isAlive() && e.isPickable() && !(e instanceof ItemEntity)
			&& !(e instanceof Display) && !Ganchos.esBot(e))) {
			return e;
		}
		return null;
	}

	/**
	 * Los dedos de la mano l llegan rápido (más de 2,5 m/s, `acerca`) contra la piel de otro bot, y es
	 * su brazo el que los lleva (más de 2,5 m/s en 200 ms, `propia`): un manotazo.  Entre dos bebés no
	 * hiere (no quita salud): se nota como un toque fuerte (Bots.dedos) y, si las dos pasan de 4 m/s,
	 * duele un poco donde da.  false si esa mano acaba de golpear.
	 */
	boolean manotazo(int l, Bot otro, String parte, String lado, double u, double v, double acerca, double propia) {
		ServerPlayer p = this.jugador;
		if (p == null || otro.jugador == null || this.esperaGolpe[l] > 0) {
			return false;
		}
		p.swing(mano(l), SwingAnimation.DEFAULT, true);
		this.esperaGolpe[l] = 10;
		double golpe = Math.min(acerca, propia);
		double dolor = golpe > 4.0 ? Math.min(0.5, 0.05 + 0.15 * (golpe - 4.0)) : 0.0;
		if (dolor > 0.0) {
			otro.dolores.add(new Dolor(parte, lado, dolor, u, v, 6));
		}
		CerebroMod.LOG.info("{} da un manotazo a {} en {} {} ({} m/s; su brazo, {} m/s en 200 ms){}", this.nombre, otro.nombre, parte,
			lado, String.format(Locale.ROOT, "%.1f", acerca), String.format(Locale.ROOT, "%.1f", propia),
			dolor > 0.0 ? String.format(Locale.ROOT, ": le duele %.2f", dolor) : ", sin dolor");
		return true;
	}

	/** El cuidador o la Madre acarician una parte (despacio, piel con piel) durante unos tics. */
	void acariciar(String parte, String lado, int tics) {
		this.caricias.add(new Contacto(parte, lado, 0.3, tics));
	}

	/**
	 * El cuidador lleva el brazo `l` a esos ángulos {hombro, codo, muñeca, dedos} durante `tics`
	 * (los `acercar` primeros, acercándolo poco a poco desde donde está).
	 */
	void guiar(int l, double[] q, int tics, int acercar) {
		if (this.guia != null && this.guiaLado != l) {
			return;                                            // ya lleva el otro brazo
		}
		this.guiaLado = l;
		this.guia = q.clone();
		this.guiaTics = this.guiaTotal = tics;
		this.guiaAcercar = Math.max(1, acercar);
		int[] segs = {Cinematica.HOMBRO, Cinematica.CODO, Cinematica.MUNECA, Cinematica.DEDOS_MANO};
		for (int k = 0; k < 4; k++) {
			this.guiaDesde[k] = this.cin.q[l][segs[k]];
		}
	}

	boolean guiado() {
		return this.guia != null && this.guiaTics > 0;
	}

	/**
	 * El cuidador lo sujeta de pie, quieto y mirando hacia `yaw`, durante unos tics (como a un niño
	 * delante de la mesa): no anda ni gira el cuerpo; la cabeza y los brazos siguen siendo suyos.
	 */
	void sujetar(float yaw, int tics) {
		this.sujetoYaw = yaw;
		this.sujetoTics = tics;
	}

	boolean sujeto() {
		return this.sujetoTics > 0;
	}

	/** Da un objeto a una mano libre (la derecha si se puede); false si las dos están ocupadas. */
	boolean dar(ItemStack s) {
		if (this.jugador == null || this.jugador.isDeadOrDying()) {
			return false;
		}
		for (int l : new int[]{DER, IZQ}) {
			if (this.jugador.getItemInHand(mano(l)).isEmpty()) {
				this.jugador.setItemInHand(mano(l), s.copy());
				return true;
			}
		}
		return false;
	}

	ItemStack enMano(int l) {
		return this.jugador == null ? ItemStack.EMPTY : this.jugador.getItemInHand(mano(l));
	}

	private static ItemEntity objetoCerca(ServerLevel nivel, Vector3d m, double radio, boolean soloComida) {
		AABB caja = new AABB(m.x - radio, m.y - radio, m.z - radio, m.x + radio, m.y + radio, m.z + radio);
		ItemEntity mejor = null;
		double d2 = radio * radio;
		for (ItemEntity it : nivel.getEntitiesOfClass(ItemEntity.class, caja, ItemEntity::isAlive)) {
			if (soloComida && !Tablas.esComida(it.getItem())) {
				continue;
			}
			double d = it.position().distanceToSqr(m.x, m.y, m.z);
			if (d < d2) {
				d2 = d;
				mejor = it;
			}
		}
		return mejor;
	}

	// ---- sostener a otro bot

	/** Tras moverse todos: el bot sostenido queda con el pecho en la mano que lo sostiene. */
	void sostener() {
		Bot otro = this.sostiene;
		if (otro == null) {
			return;
		}
		ServerPlayer q = otro.jugador;
		if (q == null || this.jugador == null || q.isDeadOrDying() || this.jugador.isDeadOrDying() || q.level() != this.jugador.level()) {
			this.liberar();
			return;
		}
		Vector3d palma = this.mundo(this.cin.mano[this.manoSostiene]);
		Vector3d pecho = new Vector3d(otro.cin.pelvis).add(otro.cin.cuello).mul(0.5);
		Vec3 nuevo = new Vec3(palma.x - pecho.x, palma.y - pecho.y, palma.z - pecho.z);
		if (nuevo.distanceToSqr(q.position()) > 9.0) {
			this.liberar();
			return;
		}
		q.setPos(nuevo.x, nuevo.y, nuevo.z);
		q.setDeltaMovement(Vec3.ZERO);
		q.resetFallDistance();
		q.setNoGravity(true);
	}

	void liberar() {
		Bot otro = this.sostiene;
		if (otro != null) {
			if (otro.jugador != null) {
				otro.jugador.setNoGravity(false);
			}
			otro.sostenidoPor = null;
			Ganchos.EN_BRAZOS.remove(otro.uuid);
			CerebroMod.LOG.info("{} suelta a {}", this.nombre, otro.nombre);
		}
		this.sostiene = null;
		this.manoSostiene = -1;
	}

	/**
	 * Le ponen a otro bot en la mano derecha (comando sostener, como poner un bebé en brazos):
	 * lo sostiene mientras no abra esa mano.
	 */
	boolean tomar(Bot otro) {
		if (this.jugador == null || otro.jugador == null || otro == this || this.sostiene != null || this.enBrazos()
			|| otro.enBrazos() || otro.jugador.level() != this.jugador.level() || this.jugador.isDeadOrDying()
			|| otro.jugador.isDeadOrDying() || !this.jugador.getMainHandItem().isEmpty() || this.asiento != null) {
			return false;
		}
		otro.quitarAsiento();
		this.sostiene = otro;
		this.manoSostiene = DER;
		otro.sostenidoPor = this;
		Ganchos.EN_BRAZOS.add(otro.uuid);
		CerebroMod.LOG.info("A {} le ponen a {} en la mano derecha", this.nombre, otro.nombre);
		return true;
	}

	/** En brazos de otro bot o de la Madre. */
	boolean enBrazos() {
		return this.sostenidoPor != null || this.brazosMadre != null;
	}

	/**
	 * La Madre lo coge en brazos: deja el asiento y a quien sostenga; desde ahora el cuerpo va
	 * donde ella lo lleve (Madre.sostener) y no anda.  false si no puede (muerto o ya en brazos).
	 */
	boolean cogerEnBrazos(Madre m) {
		if (this.jugador == null || this.jugador.isDeadOrDying() || this.enBrazos()) {
			return false;
		}
		this.liberar();
		this.quitarAsiento();
		for (int l = 0; l < 2; l++) {
			this.dejarDeRomper(l);
		}
		this.brazosMadre = m;
		Ganchos.EN_BRAZOS.add(this.uuid);
		this.jugador.setNoGravity(true);
		this.jugador.setDeltaMovement(Vec3.ZERO);
		this.cin.reiniciarMarcha();
		return true;
	}

	/** La Madre lo suelta (lo deja en algún sitio justo después, o cae de pie). */
	void dejarBrazosMadre() {
		if (this.brazosMadre == null) {
			return;
		}
		this.brazosMadre = null;
		Ganchos.EN_BRAZOS.remove(this.uuid);
		if (this.jugador != null && this.asiento == null) {
			this.jugador.setNoGravity(false);
		}
	}

	/** Algún ojo abierto (párpado a más de la mitad). */
	boolean ojosAbiertos() {
		return this.parpado[0] > 0.5 || this.parpado[1] > 0.5;
	}

	/** Quita de las manos lo que cumpla la condición (la Madre recoge el sonajero). */
	void quitarDeLasManos(java.util.function.Predicate<ItemStack> que) {
		if (this.jugador == null) {
			return;
		}
		for (int l = 0; l < 2; l++) {
			if (que.test(this.jugador.getItemInHand(mano(l)))) {
				this.jugador.setItemInHand(mano(l), ItemStack.EMPTY);
			}
		}
	}

	// ---- la boca

	/**
	 * Lo que entró en la boca y lo que se tragó (lo dice la acción) y lo que hay ahora en los
	 * labios: comida en una mano junto a la boca, la que ofrece un jugador o la que hay en el suelo
	 * a ras de la boca.  Tragar es comer en Minecraft: el bocado da sus puntos de comida y sus efectos.
	 */
	private void boca() {
		ServerPlayer p = this.jugador;
		ServerLevel nivel = p.level();
		Vector3d labios = this.mundo(this.cin.boca);
		if ((this.conBocado || this.tragado) && this.enBoca.isEmpty() && this.bocadoEnviado != null) {
			this.bocadoEnviado.run();
			if (!this.enBoca.isEmpty()) {
				nivel.playSound(null, labios.x, labios.y, labios.z, SoundEvents.GENERIC_EAT, SoundSource.PLAYERS, 0.5F, 1.0F);
				CerebroMod.LOG.info("{} se mete en la boca: {}", this.nombre, Tablas.nombre(this.enBoca));
			}
		}
		this.bocadoEnviado = null;
		if (this.tragado && !this.enBoca.isEmpty()) {
			ItemStack bocado = this.enBoca;
			this.enBoca = ItemStack.EMPTY;
			String que = Tablas.nombre(bocado);
			int antes = p.getFoodData().getFoodLevel();
			this.tragos++;
			// el biberón de la Madre: un trago de leche; no es el cubo del juego (que quitaría los efectos y dejaría el cubo)
			boolean biberon = Tablas.esBiberon(bocado);
			if (biberon) {
				p.getFoodData().eat(Tablas.TRAGO_BIBERON, 0.5F);
			}
			ItemStack resto = biberon ? ItemStack.EMPTY : bocado.finishUsingItem(nivel, p);
			CerebroMod.LOG.info("{} traga: {} (comida de Minecraft {} -> {} de 20)", this.nombre, que, antes, p.getFoodData().getFoodLevel());
			if (!resto.isEmpty() && !ItemStack.isSameItem(resto, bocado)) {
				this.darObjeto(resto);
			}
		}
		this.alimento = null;
		this.bocadoPendiente = null;
		if (!this.enBoca.isEmpty() || this.conBocado) {
			return;
		}
		for (int l = 0; l < 2 && this.alimento == null; l++) {
			ItemStack s = p.getItemInHand(mano(l));
			if (Tablas.esComida(s) && this.mundo(this.cin.mano[l]).distance(labios) < 0.2) {
				this.alimento = Tablas.alimento(s);
				this.bocadoPendiente = () -> {
					if (!s.isEmpty()) {
						this.enBoca = s.split(1);
					}
				};
			}
		}
		if (this.alimento == null && this.ofrecido != null) {
			Ofrecido o = this.ofrecido;
			ItemStack s = o.pila();
			if (o.tics-- > 0 && o.sigue(p) && Tablas.esComida(s)) {
				this.alimento = Tablas.alimento(s);
				this.bocadoPendiente = () -> {
					if (!s.isEmpty()) {
						this.enBoca = o.quien != null && o.quien.hasInfiniteMaterials() ? s.copyWithCount(1) : s.split(1);
					}
				};
			} else {
				this.ofrecido = null;
			}
		}
		if (this.alimento == null) {
			ItemEntity it = objetoCerca(nivel, labios, 0.25, true);
			if (it != null) {
				this.alimento = Tablas.alimento(it.getItem());
				this.bocadoPendiente = () -> {
					if (it.isAlive() && !it.getItem().isEmpty()) {
						this.enBoca = it.getItem().split(1);
						if (it.getItem().isEmpty()) {
							it.discard();
						}
					}
				};
			}
		}
	}

	/** Un objeto para el bot: a una mano libre o, si no hay, al suelo. */
	private void darObjeto(ItemStack s) {
		ServerPlayer p = this.jugador;
		for (int l : new int[]{DER, IZQ}) {
			if (p.getItemInHand(mano(l)).isEmpty()) {
				p.setItemInHand(mano(l), s);
				return;
			}
		}
		Vec3 o = p.position();
		ItemEntity it = new ItemEntity(p.level(), o.x, o.y + 0.5, o.z, s);
		it.setPickUpDelay(20);
		p.level().addFreshEntity(it);
	}

	/** La voz: un sonido de flauta cuyo volumen y tono siguen a la laringe. */
	private void hablar(long tic) {
		if (this.voz > 0.1 && tic % 5 == 0) {
			Vector3d b = this.mundo(this.cin.boca);
			Ganchos.emisor = this.jugador;
			try {
				this.jugador.level().playSound(null, b.x, b.y, b.z, SoundEvents.NOTE_BLOCK_FLUTE, SoundSource.PLAYERS,
					(float) (0.3 + 0.7 * this.voz), (float) (0.8 + 0.6 * this.voz));
			} finally {
				Ganchos.emisor = null;
			}
		}
	}

	// ===================================================================== lo que hacen los demás

	/** Daño de Minecraft: dolor en la parte del cuerpo que lo recibe y una herida en el medio interno. */
	void herido(DamageSource src, float dano) {
		if (this.jugador == null || dano <= 0.0F) {
			return;
		}
		double intensidad = Datos.acota(dano / 4.0, 0.3, 1.5);
		double cantidad = Datos.acota(dano / 12.0, 0.05, 0.6);
		List<String[]> partes = new ArrayList<>();
		boolean sangra = false;
		if (src.is(DamageTypeTags.IS_FALL)) {
			partes.add(new String[]{"pie", "ambos"});
			partes.add(new String[]{"pierna", "ambos"});
		} else if (src.is(DamageTypes.HOT_FLOOR) || src.is(DamageTypes.CAMPFIRE) || src.is(DamageTypes.IN_FIRE)) {
			partes.add(new String[]{"pie", "ambos"});
			partes.add(new String[]{"pierna", "ambos"});
		} else if (src.is(DamageTypes.LAVA) || src.is(DamageTypeTags.IS_EXPLOSION)) {
			for (String p : new String[]{"pie", "pierna", "tronco", "brazo", "mano", "V2_maxilar"}) {
				partes.add(new String[]{p, "ambos"});
			}
		} else if (src.is(DamageTypeTags.IS_FIRE)) {
			partes.add(new String[]{"tronco", "ambos"});
			partes.add(new String[]{"brazo", "ambos"});
			partes.add(new String[]{"V2_maxilar", "ambos"});
		} else if (src.is(DamageTypeTags.IS_FREEZING)) {
			partes.add(new String[]{"mano", "ambos"});
			partes.add(new String[]{"pie", "ambos"});
			partes.add(new String[]{"V2_maxilar", "ambos"});
		} else if (src.is(DamageTypes.CACTUS) || src.is(DamageTypes.SWEET_BERRY_BUSH)) {
			boolean manos = false;
			for (int l = 0; l < 2; l++) {
				if (this.contactoMano[l] > 0.0) {
					partes.add(new String[]{"mano", Cinematica.LADOS[l]});
					manos = true;
				}
			}
			if (!manos) {
				partes.add(new String[]{"pierna", "ambos"});
			}
		} else if (src.is(DamageTypes.IN_WALL)) {
			partes.add(new String[]{"V1_oftalmica", "ambos"});
			partes.add(new String[]{"tronco", "ambos"});
		} else if (src.is(DamageTypeTags.IS_DROWNING) || src.is(DamageTypes.STARVE)) {
			// sin lesión de la piel: lo notan el aire que falta y el hambre
		} else if (src.getSourcePosition() != null) {
			Vec3 de = src.getDirectEntity() != null ? src.getDirectEntity().position().add(0, src.getDirectEntity().getBbHeight() * 0.6, 0)
				: src.getSourcePosition();
			partes.add(this.parteEn(de));
			sangra = true;
		} else {
			partes.add(new String[]{"tronco", "ambos"});
		}
		if (!partes.isEmpty()) {
			StringBuilder donde = new StringBuilder();
			for (String[] pl : partes) {
				donde.append(donde.isEmpty() ? "" : ", ").append(pl[0]).append("ambos".equals(pl[1]) ? "" : " " + pl[1]);
			}
			CerebroMod.LOG.info("{} recibe {} de daño ({}): dolor {} en {}", this.nombre, String.format(Locale.ROOT, "%.1f", dano),
				src.getMsgId(), String.format(Locale.ROOT, "%.2f", intensidad), donde);
		}
		for (String[] pl : partes) {
			for (String lado : "ambos".equals(pl[1]) ? Cinematica.LADOS : new String[]{pl[1]}) {
				this.dolores.add(new Dolor(pl[0], lado, intensidad, 0.5, 0.5, 6));
				JsonObject s = new JsonObject();
				s.addProperty("tipo", "herir");
				s.addProperty("region", pl[0] + "_" + lado);
				s.addProperty("cantidad", Datos.r4(cantidad / Math.max(1, partes.size())));
				if (sangra) {
					s.addProperty("sangrado", Datos.r4(0.3 * cantidad));
				}
				if (src.getEntity() != null && BuiltIn.esZombi(src.getEntity())) {
					s.addProperty("infecta", 0.05);
				}
				this.sucesos.add(s);
			}
		}
	}

	/** La parte del cuerpo más cercana a un punto del mundo (por sus cápsulas, en cualquier postura): {parte, lado}. */
	private String[] parteEn(Vec3 punto) {
		Vector3d m = new Vector3d(punto.x, punto.y, punto.z);
		Capsulas c = new Capsulas();
		c.desde(this.cin, this.jugador.position());
		int mejor = Capsulas.TRONCO;
		double dmin = Double.MAX_VALUE, tMejor = 0.5;
		for (int i = 0; i < Capsulas.N; i++) {
			double t = c.parametro(i, m);
			double d = c.puntoEje(i, t, new Vector3d()).distance(m) - Capsulas.radio(i);
			if (d < dmin) {
				dmin = d;
				mejor = i;
				tMejor = t;
			}
		}
		Object[] pl = c.piel(mejor, tMejor, m);
		return new String[]{(String) pl[0], (String) pl[1]};
	}

	/**
	 * Un jugador hace clic derecho en el bot: con comida se la acerca a los labios (unos dos
	 * segundos), con la mano vacía lo acaricia y con otra cosa se la da a una mano libre.
	 */
	InteractionResult interactuar(ServerPlayer quien, InteractionHand mano, Vec3 punto) {
		if (this.jugador == null || this.jugador.isDeadOrDying()) {
			return InteractionResult.PASS;
		}
		ItemStack s = quien.getItemInHand(mano);
		if (Tablas.esComida(s)) {
			this.ofrecido = new Ofrecido(quien, mano, ItemStack.EMPTY, 40);
			return InteractionResult.SUCCESS;
		}
		if (s.isEmpty()) {                                     // una caricia lenta de unos dos segundos
			String[] pl = this.parteEn(punto);
			this.caricias.add(new Contacto(pl[0], pl[1], 0.3, 40));
			return InteractionResult.SUCCESS;
		}
		for (int l : new int[]{DER, IZQ}) {
			if (this.jugador.getItemInHand(mano(l)).isEmpty()) {
				this.jugador.setItemInHand(mano(l), s.copy());
				if (!quien.hasInfiniteMaterials()) {
					quien.setItemInHand(mano, ItemStack.EMPTY);
				}
				return InteractionResult.SUCCESS;
			}
		}
		return InteractionResult.PASS;
	}

	/** Lleva el bot junto a un sitio (comando traer). */
	void traer(ServerLevel nivel, Vec3 donde, float yaw) {
		if (this.jugador == null) {
			return;
		}
		this.soltarTodo();
		this.quitarAsiento();
		this.jugador.teleportTo(nivel, donde.x, donde.y, donde.z, java.util.Set.of(), yaw, 0.0F, true);
		this.cin.reiniciarMarcha();
		this.hayAntes = false;
		this.vestibuloListo = 0;
		this.capsulas.olvidar();                                  // el salto no es una velocidad de la piel
	}

	// ===================================================================== la marioneta

	void dibujar(long tic) {
		if (this.jugador == null || !this.marioneta.existe()) {
			return;
		}
		if (tic % 10 == 0) {
			this.rotulo = this.textoEstado();
		}
		this.marioneta.actualizar(this.jugador.position(), this.cin, this.jugador.getOffhandItem(), this.jugador.getMainHandItem(),
			this.rotulo, this.parpado[0] < 0.35 && this.parpado[1] < 0.35);
	}

	private String textoEstado() {
		StringBuilder b = new StringBuilder(this.nombre);
		if (this.conexion == null || !this.hayAccion) {
			b.append("\n(cerebro: ").append(this.estadoCerebro).append(')');
		} else {
			ServerPlayer p = this.jugador;
			b.append(String.format(Locale.ROOT, "\nsalud %d%%  hambre %d%%  cansancio %d%%",
				Math.round(100 * p.getHealth() / p.getMaxHealth()), Math.round(100 * this.hambre), Math.round(100 * this.cansancio)));
			if (!this.dolores.isEmpty() || this.dolorMedio > 0.02) {
				b.append("\n¡le duele!");
			}
			if (!this.enBoca.isEmpty()) {
				b.append("\ncomiendo ").append(Tablas.nombre(this.enBoca));
			} else if (this.voz > 0.3) {
				b.append("\n(vocaliza)");
			}
		}
		return b.toString();
	}

	/** Las piezas de su marioneta para la vista de los bots (sin la cabeza en la propia), con la luz que les llega. */
	void figuras(List<Vision.Orientada> lista, boolean propio) {
		Vec3 o = this.jugador.position();
		float l = luz(this.jugador.level(), BlockPos.containing(o.x, o.y + this.cin.cabeza.y, o.z));
		this.marioneta.figuras(lista, o, l, propio);
	}

	// ===================================================================== diagnóstico (/cerebro ver, foto, sentidos, alimentar)

	/** La última imagen de la retina: {imagen, alto, ancho} o null si aún no ha visto nada. */
	Object[] retina() {
		Vision v = this.vision;
		return v == null ? null : new Object[]{v.imagen.clone(), v.alto, v.ancho};
	}

	/**
	 * Una foto del bot desde unos 2,5 m (lo que vería un jugador, en luminancia y sin texturas):
	 * de frente si se puede; si no, desde el primer lado libre con el bot a la vista.
	 * {imagen, alto, ancho}.
	 */
	Object[] foto() {
		if (this.jugador == null) {
			return null;
		}
		ServerLevel nivel = this.jugador.level();
		Vector3d pecho = this.mundo(new Vector3d(this.cin.pelvis).add(this.cin.cuello).mul(0.5));
		Vector3d frente = new Vector3d(this.cin.adelante.x, 0.0, this.cin.adelante.z);
		if (frente.lengthSquared() < 1e-6) {
			frente.set(0, 0, 1);
		}
		frente.normalize();
		Vector3d camara = null;
		double[][] puntos = {{0, 2.6}, {35, 2.6}, {-35, 2.6}, {70, 2.4}, {-70, 2.4}, {120, 2.4}, {-120, 2.4}, {180, 2.4}, {0, 1.5}};
		for (double[] pd : puntos) {
			Vector3d dir = new Vector3d(frente).rotateY(Math.toRadians(pd[0]));
			Vector3d c = new Vector3d(pecho).fma(pd[1], dir).add(0.0, 0.25, 0.0);
			if (camara == null) {
				camara = c;                                    // si ninguno está libre, de frente
			}
			if (aLaVista(nivel, c, pecho)) {
				camara = c;
				break;
			}
		}
		Vector3d adelante = new Vector3d(pecho).sub(camara).normalize();
		Vector3d izquierda = new Vector3d(0, 1, 0).cross(adelante).normalize();
		Vector3d arriba = new Vector3d(adelante).cross(izquierda).normalize();
		double alcance = 32.0;
		AABB zona = new AABB(camara.x - alcance, camara.y - alcance, camara.z - alcance, camara.x + alcance, camara.y + alcance,
			camara.z + alcance);
		List<Vision.Caja> cajas = new ArrayList<>();
		for (Entity e : nivel.getEntities((Entity) null, zona, Bot::seVe)) {
			cajas.add(new Vision.Caja(e.getBoundingBox(), Tablas.lumEntidad(e) * luz(nivel, e.blockPosition())));
		}
		Vision camaraFoto = new Vision(0.4, 64.0, 64.0);
		camaraFoto.ver(nivel, camara, adelante, arriba, izquierda, cajas, this.bots.figuras(nivel, camara, alcance, null), alcance, false);
		return new Object[]{camaraFoto.imagen, camaraFoto.alto, camaraFoto.ancho};
	}

	/** ¿Se ve `b` desde `a` sin bloques sólidos por medio (salvo los últimos 30 cm, junto al cuerpo)? */
	private static boolean aLaVista(ServerLevel nivel, Vector3d a, Vector3d b) {
		double d = a.distance(b);
		Vector3d p = new Vector3d();
		for (double t = 0.0; t < d - 0.3; t += 0.2) {
			a.lerp(b, t / d, p);
			if (solido(nivel, p)) {
				return false;
			}
		}
		return true;
	}

	/** La última observación, legible: la imagen se resume en su tamaño. */
	String sentidos() {
		JsonObject obs = this.ultimaObs;
		if (obs == null) {
			return null;
		}
		JsonObject copia = obs.deepCopy();
		JsonObject v = Datos.obj(copia, "vista");
		if (v != null && Datos.obj(v, "imagen") != null) {
			v.add("imagen", Datos.obj(v, "imagen").get("forma"));
		}
		return new com.google.gson.GsonBuilder().setPrettyPrinting().create().toJson(copia);
	}

	/** La consola le acerca comida a los labios durante unos dos segundos (como un jugador con clic derecho). */
	boolean alimentar(ItemStack comida) {
		if (this.jugador == null || this.jugador.isDeadOrDying() || !Tablas.esComida(comida)) {
			return false;
		}
		this.ofrecido = new Ofrecido(null, InteractionHand.MAIN_HAND, comida, 40);
		return true;
	}

	static float luz(ServerLevel nivel, BlockPos bp) {
		return 0.03F + 0.97F * Vision.brillo(nivel.getRawBrightness(bp, nivel.getSkyDarken()));
	}

	// ===================================================================== los sentidos

	private JsonObject observar(long tic) {
		ServerPlayer p = this.jugador;
		ServerLevel nivel = p.level();
		JsonObject obs = new JsonObject();
		Vector3d ojo = this.mundo(this.cin.ojos);
		Vector3d cabeza = this.mundo(this.cin.cabeza);
		if (this.vista == null || tic % Math.max(1, this.bots.cfg.ticsPorImagen) == 0) {
			this.vista = this.ver(nivel, ojo);
		}
		obs.add("vista", this.vista);

		JsonArray fuentes = Sonidos.fuentes(nivel, cabeza, this.cin.cabAdelante, this.cin.cabIzquierda, this.uuid);
		BlockPos enCabeza = BlockPos.containing(cabeza.x, cabeza.y, cabeza.z);
		boolean llueve = nivel.isRainingAt(enCabeza.above());
		if (llueve) {
			double[] forma = new double[1];
			double[] bandas = Sonidos.espectro("weather.rain", 1.0F, 0.6F, forma);
			JsonObject f = new JsonObject();
			f.add("bandas_db", Datos.lista(bandas));
			f.addProperty("azimut", 0.0);
			f.addProperty("distancia", 3.0);
			fuentes.add(f);
		}
		if (!fuentes.isEmpty()) {
			JsonObject oido = new JsonObject();
			oido.add("fuentes", fuentes);
			obs.add("oido", oido);
		}

		if (tic % 4 == 0) {
			this.olfato = this.oler(nivel, this.mundo(this.cin.boca).add(0.0, 0.04, 0.0), llueve);
		}
		if (this.olfato.size() > 0) {
			obs.add("olfato", this.olfato);
		}

		if (this.alimento != null) {
			JsonObject b = new JsonObject();
			b.add("alimento", this.alimento);
			obs.add("boca", b);
		}

		JsonArray tacto = this.tocar(nivel);
		if (!tacto.isEmpty()) {
			obs.add("tacto", tacto);
		}
		JsonArray dolor = this.doler();
		if (!dolor.isEmpty()) {
			obs.add("dolor", dolor);
		}
		JsonObject piel = this.temperaturaPiel(nivel);
		if (piel.size() > 0) {
			obs.add("temperatura_piel", piel);
		}

		JsonObject art = new JsonObject();
		for (int l = 0; l < 2; l++) {
			for (int s = 0; s < 10; s++) {
				if (this.impuesto[l][s]) {
					JsonObject j = new JsonObject();
					j.addProperty("angulo", Datos.r4(this.cin.q[l][s]));
					j.addProperty("velocidad", 0.0);
					j.addProperty("carga", Datos.r4(this.carga[l][s]));
					art.add(Cinematica.SEGMENTOS[s] + "_" + Cinematica.LADOS[l], j);
				}
			}
		}
		if (art.size() > 0) {
			obs.add("articulaciones", art);
		}

		obs.add("cabeza", this.vestibulo(cabeza));
		obs.add("ambiente", this.ambiente(nivel, ojo, llueve));
		if (!p.isInWater()) {                                   // cómo descansa el cuerpo (en brazos de otro, como sentado y con respaldo)
			JsonObject pos = new JsonObject();
			pos.addProperty("tipo", this.enBrazos() ? "sentado" : this.postura());
			pos.addProperty("respaldo", this.enBrazos() || (this.asiento != null && this.asiento.respaldo()));
			obs.add("postura", pos);
		}

		// Minecraft manda en la salud y en las reservas de energía del cuerpo
		JsonObject interno = new JsonObject();
		interno.addProperty("salud", Datos.r4(Datos.acota(p.getHealth() / p.getMaxHealth(), 0.0, 1.0)));
		interno.addProperty("reservas", Datos.r4(480.0 * p.getFoodData().getFoodLevel() / 20.0));
		if (p.hasEffect(MobEffects.NAUSEA)) {
			interno.addProperty("nausea", 0.7);
		}
		obs.add("interno", interno);

		boolean veneno = p.hasEffect(MobEffects.POISON);
		if (veneno && !this.envenenado) {
			JsonObject s = new JsonObject();
			s.addProperty("tipo", "envenenar");
			s.addProperty("dosis", 0.2);
			this.sucesos.add(s);
		}
		this.envenenado = veneno;
		if (!this.sucesos.isEmpty()) {
			obs.add("sucesos", this.sucesos);
			this.sucesos = new JsonArray();
		}
		return obs;
	}

	/** La imagen de la retina: luminancia del campo visual desde los ojos (ver Vision). */
	private JsonObject ver(ServerLevel nivel, Vector3d ojo) {
		Config cfg = this.bots.cfg;
		if (this.vision == null) {
			this.vision = new Vision(cfg.gradosPorPixel, 210.0, 160.0);
		}
		double alcance = cfg.alcanceVista;
		AABB zona = new AABB(ojo.x - alcance, ojo.y - alcance, ojo.z - alcance, ojo.x + alcance, ojo.y + alcance, ojo.z + alcance);
		List<Vision.Caja> cajas = new ArrayList<>();
		for (Entity e : nivel.getEntities(this.jugador, zona, Bot::seVe)) {
			if (cajas.size() >= 96) {
				break;
			}
			cajas.add(new Vision.Caja(e.getBoundingBox(), Tablas.lumEntidad(e) * luz(nivel, e.blockPosition())));
		}
		List<Vision.Orientada> piezas = this.bots.figuras(nivel, ojo, alcance, this);
		boolean ciego = this.jugador.hasEffect(MobEffects.BLINDNESS) || this.jugador.hasEffect(MobEffects.DARKNESS);
		this.vision.ver(nivel, ojo, this.cin.cabAdelante, this.cin.cabArriba, this.cin.cabIzquierda, cajas, piezas, alcance, ciego);
		JsonObject v = new JsonObject();
		v.add("imagen", Datos.u8(this.vision.imagen, this.vision.alto, this.vision.ancho));
		v.add("campo", Datos.lista(this.vision.campoH, this.vision.campoV));
		v.addProperty("proyeccion", "angular");
		v.addProperty("mirada", "recorte");
		return v;
	}

	private static boolean seVe(Entity e) {
		return e.isAlive() && !e.isInvisible() && !(e instanceof Display) && !e.isSpectator()
			&& e.getType() != EntityTypes.MARKER && e.getType() != EntityTypes.INTERACTION;
	}

	/**
	 * Olores: animales, objetos y bloques cercanos; concentración s·exp(-d/3), hasta 1.  Cada
	 * bloque que huele aporta poco (0,03 a su lado): un bosque entero huele a hojas sin saturar.
	 */
	private JsonObject oler(ServerLevel nivel, Vector3d nariz, boolean llueve) {
		Map<String, Double> c = new HashMap<>();
		AABB zona = new AABB(nariz.x - 12, nariz.y - 12, nariz.z - 12, nariz.x + 12, nariz.y + 12, nariz.z + 12);
		for (Entity e : nivel.getEntities(this.jugador, zona, Entity::isAlive)) {
			Object[] o = Ganchos.esBot(e) ? new Object[]{"persona", 0.3} : Tablas.olorEntidad(e);
			if (o == null) {
				continue;
			}
			double d = e.position().distanceTo(new Vec3(nariz.x, nariz.y, nariz.z));
			c.merge((String) o[0], (Double) o[1] * Math.exp(-d / 3.0), Double::sum);
		}
		// la Madre tiene su olor propio (su piel y su leche): un recién nacido lo distingue en pocos días
		Madre madre = this.bots.madre;
		if (madre.existe() && madre.nivel() == nivel) {
			double d = madre.pecho().distanceTo(new Vec3(nariz.x, nariz.y, nariz.z));
			c.merge(Madre.OLOR, 0.35 * Math.exp(-d / 3.0), Double::sum);
		}
		for (int l = 0; l < 2; l++) {
			String o = Tablas.olorObjeto(this.jugador.getItemInHand(mano(l)));
			if (o != null) {
				double d = this.mundo(this.cin.mano[l]).distance(nariz);
				c.merge(o, 0.6 * Math.exp(-d / 3.0), Double::sum);
			}
		}
		BlockPos centro = BlockPos.containing(nariz.x, nariz.y, nariz.z);
		BlockPos.MutableBlockPos m = new BlockPos.MutableBlockPos();
		for (int dx = -3; dx <= 3; dx++) {
			for (int dy = -3; dy <= 3; dy++) {
				for (int dz = -3; dz <= 3; dz++) {
					m.set(centro.getX() + dx, centro.getY() + dy, centro.getZ() + dz);
					String o = Tablas.olorBloque(nivel.getBlockState(m));
					if (o != null) {
						double d = Math.sqrt(dx * dx + dy * dy + dz * dz);
						c.merge(o, 0.03 * Math.exp(-d / 3.0), Double::sum);
					}
				}
			}
		}
		if (llueve) {
			c.merge("lluvia", 0.3, Double::sum);
		}
		JsonObject r = new JsonObject();
		for (Map.Entry<String, Double> e : c.entrySet()) {
			if (e.getValue() > 0.005) {
				r.addProperty(e.getKey(), Datos.r4(Math.min(1.0, e.getValue())));
			}
		}
		return r;
	}

	private static void contacto(JsonArray t, String parte, String lado, double u, double v, double radio, double presion, Double temp) {
		contacto(t, parte, lado, u, v, radio, presion, temp, null, null);
	}

	/**
	 * Un contacto para el cuerpo.  Con `efusividad`, `temp` es la temperatura del objeto y la piel
	 * nota la de contacto (la calcula el cuerpo); sin ella, `temp` es la que nota la piel.
	 * `deslizamiento`: lo que se desliza sobre la piel, en cm/s.
	 */
	static JsonObject contacto(JsonArray t, String parte, String lado, double u, double v, double radio, double presion, Double temp,
		Double efusividad, Double deslizamiento) {
		JsonObject c = new JsonObject();
		c.addProperty("parte", parte);
		c.addProperty("lado", lado);
		c.addProperty("u", Datos.r4(u));
		c.addProperty("v", Datos.r4(v));
		c.addProperty("radio", Datos.r4(radio));
		c.addProperty("presion", Datos.r4(presion));
		if (temp != null) {
			c.addProperty("temperatura", Datos.r4(temp));
			if (efusividad != null) {
				c.addProperty("efusividad", Datos.r4(efusividad));
			}
		}
		if (deslizamiento != null) {
			c.addProperty("deslizamiento", Datos.r4(deslizamiento));
		}
		if (t != null) {
			t.add(c);
		}
		return c;
	}

	/**
	 * Un apoyo que lleva el peso del cuerpo: la presión la calcula el cuerpo con su postura, la parte
	 * que apoya y la blandura de lo que lo sostiene (cerebro/interfaz/cuerpo.py, PRESION_APOYO).
	 */
	static void apoyo(JsonArray t, String parte, String lado, double u, double v, double radio, double blandura, Double temp,
		Double efusividad) {
		JsonObject c = contacto(null, parte, lado, u, v, radio, 0.0, temp, efusividad, null);
		c.remove("presion");
		c.addProperty("apoyo", true);
		c.addProperty("blandura", Datos.r4(blandura));
		t.add(c);
	}

	/**
	 * Tacto: los apoyos del cuerpo (los pies en el suelo; sentado, el asiento, el respaldo y los pies
	 * si llegan; tumbado, la cama, la almohada y la manta), las manos contra algo, lo que sostiene, lo
	 * que lo sostiene, las caricias y los demás bots.  Lo que se toca lleva la temperatura y la
	 * efusividad de su material: a la misma temperatura la piedra se nota fría y la lana no.  Por
	 * debajo de la ropa, un tercio de la efusividad; los pies van calzados (solo notan lo que quema o
	 * hiela).  Sentado y tumbado, el asiento, el respaldo y el colchón llevan el peso del cuerpo: van
	 * como apoyos con la blandura de su material, y el cuerpo pone la presión (en la lana de la cama,
	 * un 40 % de la que haría el suelo).
	 */
	private JsonArray tocar(ServerLevel nivel) {
		JsonArray t = new JsonArray();
		ServerPlayer p = this.jugador;
		Asiento a = this.asiento;
		if (a == null) {
			if (p.onGround()) {
				Tablas.Material m = Tablas.material(nivel.getBlockState(p.getOnPos()));
				Double temp = m.temperatura() != null && (m.temperatura() > 40.0 || m.temperatura() < 5.0) ? m.temperatura() : null;
				Double ef = temp != null && temp < 5.0 ? 0.3 * m.efusividad() : null;   // lo que quema pasa el calzado tal cual
				int apoyos = (this.cin.apoyo[0] ? 1 : 0) + (this.cin.apoyo[1] ? 1 : 0);
				double pres = (apoyos == 2 ? 0.45 : 0.8) * (1.0 - 0.3 * m.blandura());
				for (int l = 0; l < 2; l++) {
					if (this.cin.apoyo[l] || apoyos == 0) {
						contacto(t, "pie", Cinematica.LADOS[l], 0.5, 0.5, 0.5, pres, temp, ef, null);
					}
				}
			}
		} else if (a.postura() == Cinematica.SENTADO) {
			Tablas.Material m = a.material();
			double tm = this.temperaturaDe(m), ef = 0.3 * m.efusividad();
			boolean enSuelo = a.suelo() > -0.05;
			for (int l = 0; l < 2; l++) {
				String lado = Cinematica.LADOS[l];
				apoyo(t, "pierna", lado, enSuelo ? 0.5 : 0.8, 0.5, enSuelo ? 0.6 : 0.35, m.blandura(), tm, ef);
				apoyo(t, "tronco", lado, 0.05, 0.5, 0.3, m.blandura(), tm, ef);       // las nalgas
				if (a.respaldo()) {
					apoyo(t, "tronco", lado, 0.4, 0.5, 0.4, m.blandura(), tm, ef);
				}
				double suela = Math.min(this.cin.tobillo[l].y - Cinematica.TALON, this.cin.punta[l].y - 0.02);
				if (enSuelo) {
					contacto(t, "pie", lado, 0.1, 0.5, 0.3, 0.25, null);                  // los talones
				} else if (suela - a.suelo() < 0.12) {
					contacto(t, "pie", lado, 0.5, 0.5, 0.5, 0.2, null);                   // los pies en el suelo
				}
			}
		} else {
			// tumbado: en la cama, el colchón, la almohada y la manta; en otro sitio, lo que haya debajo
			Tablas.Material m = a.material();
			double ef = 0.3 * m.efusividad();
			Double tm = a.cama() ? this.calorCama : this.temperaturaDe(m);
			for (String lado : Cinematica.LADOS) {
				for (String parte : new String[]{"tronco", "pierna", "brazo"}) {
					apoyo(t, parte, lado, 0.5, 0.5, 1.0, m.blandura(), tm, ef);                 // el colchón
				}
				apoyo(t, "tronco", lado, 1.0, 0.5, 0.3, m.blandura(), tm, ef);                  // la nuca en la almohada
				if (a.cama()) {
					for (String parte : new String[]{"tronco", "pierna"}) {
						contacto(t, parte, lado, 0.5, 0.0, 1.0, 0.08, this.calorCama, ef, null);  // la manta
					}
				}
			}
		}
		for (int l = 0; l < 2; l++) {
			if (this.contactoMano[l] > 0.0 && !this.dedosEnBot[l]) {
				contacto(t, "mano", Cinematica.LADOS[l], 0.85, 0.5, 0.3, this.contactoMano[l], this.temperaturaMano[l], this.efusividadMano[l],
					null);
			}
			if (!p.getItemInHand(mano(l)).isEmpty() || this.manoSostiene == l) {
				contacto(t, "mano", Cinematica.LADOS[l], 0.6, 0.5, 0.4, this.manoSostiene == l ? 0.5 : 0.3, null);
			}
		}
		if (this.sostenidoPor != null) {
			contacto(t, "tronco", "ambos", 0.5, 0.5, 0.5, 0.5, PIEL_CON_PIEL, null, null);
		}
		if (this.brazosMadre != null) {
			// en brazos de la Madre: de frente, pecho con pecho y su mano en la espalda; mirando afuera, la
			// espalda contra su pecho y su brazo por delante (v: 0 y 1 cara ventral, 0,5 dorsal)
			boolean frente = this.brazosMadre.deFrente(this);
			contacto(t, "tronco", "ambos", 0.5, frente ? 0.0 : 0.5, 0.5, 0.4, PIEL_CON_PIEL, null, null);
			contacto(t, "tronco", "ambos", 0.4, frente ? 0.5 : 0.0, 0.25, 0.3, PIEL_CON_PIEL, null, null);
		}
		for (Iterator<Contacto> it = this.caricias.iterator(); it.hasNext(); ) {
			Contacto c = it.next();
			contacto(t, c.parte, c.lado, c.u(), c.v, c.radio, c.presion, PIEL_CON_PIEL, null, c.deslizamiento);
			if (--c.tics <= 0) {
				it.remove();
			}
		}
		for (JsonObject c : this.tactoBots) {
			t.add(c);
		}
		if (p.isInWater()) {
			contacto(t, "tronco", "ambos", 0.5, 0.5, 1.0, 0.15, null);
		}
		return t;
	}

	private JsonArray doler() {
		JsonArray d = new JsonArray();
		for (Iterator<Dolor> it = this.dolores.iterator(); it.hasNext(); ) {
			Dolor x = it.next();
			JsonObject o = new JsonObject();
			o.addProperty("parte", x.parte);
			o.addProperty("lado", x.lado);
			o.addProperty("intensidad", Datos.r4(x.intensidad * x.tics / 6.0));
			o.addProperty("u", x.u);
			o.addProperty("v", x.v);
			o.addProperty("radio", 0.4);
			d.add(o);
			if (--x.tics <= 0) {
				it.remove();
			}
		}
		return d;
	}

	/** La piel en contacto con el fuego, la lava, la nieve polvo o el agua. */
	private JsonObject temperaturaPiel(ServerLevel nivel) {
		JsonObject t = new JsonObject();
		ServerPlayer p = this.jugador;
		Double todo = null;
		if (p.isInLava()) {
			todo = 60.0;
		} else if (p.isOnFire()) {
			todo = 50.0;
		} else if (p.getTicksFrozen() > 0) {
			todo = 0.0;
		} else if (p.isInWater()) {
			todo = Math.max(4.0, this.temperaturaExterior(nivel, p.blockPosition()) - 6.0);
		}
		if (todo != null) {
			for (String r : new String[]{"pie", "pierna", "tronco", "brazo", "mano", "cara"}) {
				for (String lado : Cinematica.LADOS) {
					t.addProperty(r + "_" + lado, todo);
				}
			}
		}
		return t;
	}

	/** °C del aire libre según el bioma, la hora y la lluvia (aproximación elegida, no un dato del juego). */
	private double temperaturaExterior(ServerLevel nivel, BlockPos bp) {
		double t = nivel.getBiome(bp).value().getBaseTemperature();
		double c = t <= 0.8 ? 2.0 + 22.5 * t : 20.0 + 15.0 * (t - 0.8);
		if (esDeNoche(nivel, bp)) {
			c -= 5.0;
		}
		if (nivel.isRainingAt(bp.above())) {
			c -= 3.0;
		}
		return c;
	}

	/**
	 * El aire que nota el cuerpo (ver clima): °C, oxígeno y lo que se lleva el calor de la piel.  El
	 * balance de calor del cuerpo ya supone ropa ligera, la que lleva el jugador; `ropa` es el abrigo de
	 * más que le pone la Madre, que mojado abriga mucho menos.
	 */
	private JsonObject ambiente(ServerLevel nivel, Vector3d ojo, boolean llueve) {
		ServerPlayer p = this.jugador;
		// con la cabeza dentro de un bloque, no: eso solo pasa cuando el mod mueve su cuerpo (ver CerebroMod)
		boolean sinAire = p.isEyeInFluid(FluidTags.WATER) || p.isEyeInFluid(FluidTags.LAVA);
		JsonObject a = new JsonObject();
		a.addProperty("temperatura", Datos.r4(p.getTicksFrozen() > 0 ? -10.0 : this.aire));
		a.addProperty("aire", sinAire ? 0.0 : 1.0);
		a.addProperty("viento", Datos.r4(this.viento));
		if (this.ropa > 0.0) {
			a.addProperty("ropa", Datos.r4(Datos.acota(this.ropa * (1.0 - 0.7 * this.mojado), 0.0, 0.9)));
		}
		return a;
	}

	/**
	 * Equilibrio: velocidad angular de la cabeza [guiñada (+ izquierda), cabeceo (+ nariz arriba),
	 * balanceo (+ oreja derecha abajo)] y fuerza específica [adelante, izquierda, arriba], que en
	 * reposo es (0, 0, 9,81).  La física de Minecraft cae a 32 m/s²: sus aceleraciones se escalan por
	 * 9,81/32 para que una caída libre se sienta como tal.
	 */
	private JsonObject vestibulo(Vector3d cabeza) {
		double[] giro = {0.0, 0.0, 0.0};
		double[] acel = {0.0, 0.0, G};
		Vector3d f = this.cin.cabAdelante, iz = this.cin.cabIzquierda, ar = this.cin.cabArriba;
		Vector3d vel = new Vector3d(cabeza).sub(this.cabezaAntes).mul(20.0);
		if (this.vestibuloListo >= 1) {
			Vector3d w = new Vector3d(this.ejesAntes[0]).cross(f);
			w.add(new Vector3d(this.ejesAntes[1]).cross(iz));
			w.add(new Vector3d(this.ejesAntes[2]).cross(ar));
			w.mul(0.5 * 20.0);
			giro[0] = Datos.acota(w.dot(ar), -15.0, 15.0);
			giro[1] = Datos.acota(-w.dot(iz), -15.0, 15.0);
			giro[2] = Datos.acota(w.dot(f), -15.0, 15.0);
		}
		if (this.vestibuloListo >= 2) {
			Vector3d a = new Vector3d(vel).sub(this.velCabezaAntes).mul(20.0 * G / G_MC);
			a.y += G;
			acel[0] = Datos.acota(a.dot(f), -60.0, 60.0);
			acel[1] = Datos.acota(a.dot(iz), -60.0, 60.0);
			acel[2] = Datos.acota(a.dot(ar), -60.0, 60.0);
		} else {
			acel[0] = G * f.y;
			acel[1] = G * iz.y;
			acel[2] = G * ar.y;
		}
		this.ejesAntes[0].set(f);
		this.ejesAntes[1].set(iz);
		this.ejesAntes[2].set(ar);
		this.cabezaAntes.set(cabeza);
		this.velCabezaAntes.set(this.vestibuloListo >= 1 ? vel : new Vector3d());
		this.vestibuloListo = Math.min(2, this.vestibuloListo + 1);
		JsonObject c = new JsonObject();
		c.add("giro", Datos.lista(giro));
		c.add("aceleracion", Datos.lista(acel));
		return c;
	}

	// ===================================================================== estado para los comandos

	String resumen() {
		StringBuilder b = new StringBuilder();
		b.append(this.nombre).append(": ");
		if (this.jugador == null) {
			b.append("fuera del mundo");
		} else {
			BlockPos bp = this.jugador.blockPosition();
			b.append(String.format(Locale.ROOT, "%s (%d, %d, %d)", this.jugador.level().dimension().identifier().getPath(), bp.getX(), bp.getY(), bp.getZ()));
		}
		b.append(String.format(Locale.ROOT, "; cerebro %s, escala %s (%,d neuronas), puerto %d", this.estadoCerebro,
			Double.toString(this.cfg.escala), this.neuronas, this.cfg.puerto));
		if (this.hayAccion) {
			b.append(String.format(Locale.ROOT, "; %.0f ms por paso; hambre %.2f, cansancio %.2f, malestar %.2f, %.1f °C",
				this.msPorPaso, this.hambre, this.cansancio, this.malestar, this.temperatura));
		}
		if (this.vision != null) {
			b.append(String.format(Locale.ROOT, "; vista %dx%d en %.1f ms", this.vision.ancho, this.vision.alto, this.vision.ms));
		}
		if (this.jugador != null) {
			b.append(String.format(Locale.ROOT, "; manos cerradas %.2f (izq) y %.2f (der)", this.cin.cierre(IZQ), this.cin.cierre(DER)));
		}
		if (this.sostiene != null) {
			b.append("; sostiene a ").append(this.sostiene.nombre);
		}
		if (this.sostenidoPor != null) {
			b.append("; en brazos de ").append(this.sostenidoPor.nombre);
		}
		if (this.brazosMadre != null) {
			b.append("; en brazos de la Madre");
		}
		if (this.jugador != null) {
			Asiento a = this.asiento;
			b.append("; ").append(this.postura().replace('_', ' '));
			if (a != null) {
				b.append(a.cama() ? " en la cama" : a.suelo() > -0.05 ? " en el suelo (" + a.material().nombre() + ")"
					: " en un asiento de " + a.material().nombre()).append(a.respaldo() ? " con respaldo" : "");
			}
			b.append(String.format(Locale.ROOT, "; aire %.1f °C (%s, encierro %.2f, viento %.2f%s), piel %.1f °C; piernas %.2f, espalda %.2f",
				this.aire, this.cieloAbierto ? "a cielo abierto" : "bajo techo", this.encierro, this.viento,
				this.mojado > 0.05 ? String.format(Locale.ROOT, ", mojado %.2f", this.mojado) : "", this.pielMedia, this.piernas, this.espalda));
			if (this.bloquesPuestos > 0) {
				b.append("; ").append(this.bloquesPuestos).append(" bloques puestos");
			}
		}
		return b.toString();
	}

	/** Lo que se mueve cada pierna y cada mano en este tic (ver tobilloAntes); al cambiar de postura empieza de nuevo. */
	private void medirMiembros() {
		String postura = this.enBrazos() ? "brazos" : this.postura();
		boolean cambio = !postura.equals(this.posturaAntes);
		this.posturaAntes = postura;
		double yaw = Math.toRadians(this.cin.yaw), sen = Math.sin(yaw), cos = Math.cos(yaw);
		for (int l = 0; l < 2; l++) {
			for (int k = 0; k < 2; k++) {
				Vector3d[] h = k == 0 ? this.tobilloAntes[l] : this.manoAntes[l];
				Vector3d v = k == 0 ? new Vector3d(this.cin.tobillo[l]).sub(this.cin.cadera[l]) : new Vector3d(this.cin.mano[l]).sub(this.cin.hombro[l]);
				// al marco del cuerpo: adelante (-sen, 0, cos) e izquierda (cos, 0, sen)
				Vector3d c = new Vector3d(-v.x * sen + v.z * cos, v.y, v.x * cos + v.z * sen);
				if (cambio) {
					java.util.Arrays.fill(h, null);
				}
				System.arraycopy(h, 0, h, 1, 4);
				h[0] = c;
				double vel = h[4] == null ? 0.0 : c.distance(h[4]) / 0.2;
				if (k == 0) {
					this.pierna[l] = vel;
				} else {
					this.sacudida[l] = vel;
				}
			}
		}
		this.patadaSumaI += this.pierna[Cinematica.IZQ];
		this.patadaSumaD += this.pierna[Cinematica.DER];
		this.manoSumaI += this.sacudida[Cinematica.IZQ];
		this.manoSumaD += this.sacudida[Cinematica.DER];
		this.patadaN++;
	}

	/** Columnas del registro (minecraft-server/registros): el orden de fila(). */
	static final String[] COLUMNAS = {"tic", "hora", "cuidador", "postura", "respaldo", "cama", "x", "y", "z", "encierro", "aire", "viento",
		"mojado", "ropa", "piel", "temperatura", "hambre", "cansancio", "piernas", "espalda", "salud", "dolor", "distancia", "contactos_bot",
		"cuerpos_juntos", "caricia", "bloques", "tics_sin_guia", "voz", "madre", "en_brazos", "patada_I", "patada_D", "mano_I", "mano_D", "movil", "sonajero", "mano_sonajero",
		"dopamina", "habenula", "necesidad_social", "compania", "tacto_afectivo",
		"amigdala_central", "parabraquial", "crh", "oxitocina_pvn", "DA_accumbens", "OPI", "OXT", "CRF", "CORT", "NA", "5HT",
		"vigilia", "presion_sueno", "parpados", "movimiento"};
	/** Las últimas columnas, las de la lectura del ánimo y del sueño que devuelve el cuerpo. */
	private static final int COLUMNAS_ANIMO = 20;

	/** Una fila del registro: lo que siente y hace ahora (valores en el orden de COLUMNAS). */
	List<String> fila(long tic, long hora, String cuidador, double distancia) {
		List<String> f = new ArrayList<>();
		ServerPlayer p = this.jugador;
		Asiento a = this.asiento;
		f.add(Long.toString(tic));
		f.add(Long.toString(hora));
		f.add(cuidador);
		f.add(this.postura());
		f.add(a != null && a.respaldo() ? "1" : "0");
		f.add(a != null && a.cama() ? "1" : "0");
		f.add(String.format(Locale.ROOT, "%.2f", p.getX()));
		f.add(String.format(Locale.ROOT, "%.2f", p.getY()));
		f.add(String.format(Locale.ROOT, "%.2f", p.getZ()));
		for (double v : new double[]{this.encierro, this.aire, this.viento, this.mojado, this.ropa, this.pielMedia, this.temperatura, this.hambre,
			this.cansancio, this.piernas, this.espalda, this.salud, this.dolorMedio, distancia}) {
			f.add(String.format(Locale.ROOT, "%.4f", v));
		}
		f.add(Integer.toString(this.tactoBots.size()));
		f.add(Integer.toString(this.cuerposJuntos));
		f.add(String.format(Locale.ROOT, "%.4f", this.caricia));
		f.add(Integer.toString(this.bloquesPuestos));
		f.add(Integer.toString(this.ticsSinGuia));
		f.add(String.format(Locale.ROOT, "%.3f", this.voz));
		// la Madre (distancia de cabeza a cabeza; -1 sin Madre), los brazos, las patadas y los juguetes
		Madre m = this.bots.madre;
		f.add(m.existe() && m.nivel() == p.level() ? String.format(Locale.ROOT, "%.2f", m.distanciaA(this)) : "-1");
		f.add(this.enBrazos() ? "1" : "0");
		int n = Math.max(1, this.patadaN);
		f.add(String.format(Locale.ROOT, "%.3f", this.patadaSumaI / n));
		f.add(String.format(Locale.ROOT, "%.3f", this.patadaSumaD / n));
		f.add(String.format(Locale.ROOT, "%.3f", this.manoSumaI / n));
		f.add(String.format(Locale.ROOT, "%.3f", this.manoSumaD / n));
		this.patadaSumaI = this.patadaSumaD = this.manoSumaI = this.manoSumaD = 0.0;
		this.patadaN = 0;
		f.add(this.bots.juguetes.atado(this) ? "1" : "0");
		f.add(Integer.toString(this.bots.juguetes.sonidosDe(this)));
		f.add(Juguetes.esSonajero(this.enMano(IZQ)) ? "I" : Juguetes.esSonajero(this.enMano(DER)) ? "D" : "");
		JsonObject an = this.animo;
		for (int i = COLUMNAS.length - COLUMNAS_ANIMO; i < COLUMNAS.length; i++) {
			f.add(an != null && an.has(COLUMNAS[i]) ? an.get(COLUMNAS[i]).getAsString() : "");
		}
		return f;
	}

	double voz() {
		return this.voz;
	}

	boolean conectado() {
		return this.conexion != null;
	}

	/** Pequeñas consultas de tipos de entidad. */
	private static final class BuiltIn {
		static boolean esZombi(Entity e) {
			String t = net.minecraft.core.registries.BuiltInRegistries.ENTITY_TYPE.getKey(e.getType()).getPath();
			return t.contains("zombie") || t.equals("husk") || t.equals("drowned");
		}
	}

	boolean esCuerpo(LivingEntity e) {
		return e == this.jugador;
	}
}
