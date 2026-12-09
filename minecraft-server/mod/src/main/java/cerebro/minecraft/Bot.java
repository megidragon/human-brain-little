package cerebro.minecraft;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.mojang.authlib.GameProfile;
import io.netty.channel.embedded.EmbeddedChannel;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.UUIDUtil;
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
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.component.SwingAnimation;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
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
	double salud = 1.0, hambre, cansancio, malestar, temperatura = 37.0, dolorMedio;
	private double voz;
	private boolean conBocado, tragado;
	private final double[] parpado = {1.0, 1.0};

	// ---- el cuerpo en el mundo
	private final double[][] qAntes = new double[2][10];
	private final boolean[][] impuesto = new boolean[2][10];
	private final double[][] carga = new double[2][10];
	private final Vector3d[] dedosAntes = {new Vector3d(), new Vector3d()};
	private final Vector3d[] velMano = {new Vector3d(), new Vector3d()};
	private final double[] cierreAntes = new double[2];
	private final int[] esperaGolpe = new int[2], esperaAgarre = new int[2], presion = new int[2], esperaUso = new int[2];
	private final BlockPos[] rompiendo = new BlockPos[2];
	private final float[] progreso = new float[2];
	private final int[] sinGolpe = new int[2];
	private final double[] contactoMano = new double[2];
	private final Double[] temperaturaMano = new Double[2];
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

	private static final class Contacto {
		final String parte, lado;
		final double presion;
		int tics;

		Contacto(String parte, String lado, double presion, int tics) {
			this.parte = parte;
			this.lado = lado;
			this.presion = presion;
			this.tics = tics;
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
		}
		// media de todos los nociceptores del cuerpo: un golpe en una sola parte da poco (0,02-0,05)
		this.dolorMedio = Datos.num(Datos.obj(a, "sentidos"), "dolor", 0.0);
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
		if (!this.hayAccion) {                                  // sin cerebro: los músculos se relajan
			for (int l = 0; l < 2; l++) {
				for (int s = 0; s < 10; s++) {
					this.qCerebro[l][s] *= 0.95;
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
		// un brazo que se metería en un bloque sólido se queda donde estaba y nota la carga
		Vector3d tmp = new Vector3d();
		for (int l = 0; l < 2; l++) {
			this.cin.manoCon(l, this.qCerebro[l][Cinematica.HOMBRO], this.qCerebro[l][Cinematica.CODO], this.qCerebro[l][Cinematica.MUNECA], tmp);
			if (this.hayAntes && solido(nivel, this.mundo(tmp))) {
				for (int s : new int[]{Cinematica.HOMBRO, Cinematica.CODO, Cinematica.MUNECA}) {
					this.cin.q[l][s] = this.qAntes[l][s];
					this.impuesto[l][s] = true;
					this.carga[l][s] = Datos.acota(3.0 * (this.qCerebro[l][s] - this.qAntes[l][s]), -1.0, 1.0);
				}
			}
		}
		this.cin.yaw = p.getYRot();
		this.cin.calcular();
		double actividad = 0.0;
		for (int l = 0; l < 2; l++) {
			for (int s : new int[]{Cinematica.CADERA, Cinematica.RODILLA, Cinematica.HOMBRO, Cinematica.CODO}) {
				actividad += Math.abs(this.cin.q[l][s] - this.qAntes[l][s]);
			}
			System.arraycopy(this.cin.q[l], 0, this.qAntes[l], 0, 10);
		}
		actividad = actividad / 8.0 * 20.0;                      // radianes normalizados por segundo

		if (this.sostenidoPor != null) {
			p.zza = 0.0F;
			p.xxa = 0.0F;
			p.setJumping(false);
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

			// ---- un bloque en la punta de los dedos
			BlockPos bp = BlockPos.containing(dedos.x, dedos.y, dedos.z);
			BlockState bs = nivel.getBlockState(bp);
			if (!bs.isAir() && (dentro(nivel, bp, bs, dedos, 0.03) || !bs.getFluidState().isEmpty())) {
				this.temperaturaMano[l] = temperaturaBloque(bs);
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
					Bot otro = this.bots.botCerca(this, palma, 0.4);
					if (otro != null && otro.sostenidoPor == null && otro.sostiene != this) {
						this.sostiene = otro;
						this.manoSostiene = l;
						otro.sostenidoPor = this;
						Ganchos.EN_BRAZOS.add(otro.uuid);
						CerebroMod.LOG.info("{} coge a {} con la mano {}", this.nombre, otro.nombre, l == IZQ ? "izquierda" : "derecha");
					} else {
						ItemEntity it = objetoCerca(nivel, palma, 0.35, false);
						if (it != null) {
							p.setItemInHand(mano, it.getItem().copy());
							it.discard();
							nivel.playSound(null, palma.x, palma.y, palma.z, SoundEvents.ITEM_PICKUP, SoundSource.PLAYERS, 0.2F, 1.4F);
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
		InteractionResult r = p.gameMode.useItemOn(p, p.level(), p.getItemInHand(mano), mano, golpe);
		if (r.consumesAction()) {
			p.swing(mano, SwingAnimation.DEFAULT, true);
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

	/** La entidad que tocan los dedos (sin contar al bot que sostiene ni al que lo sostiene). */
	private Entity entidadEn(ServerLevel nivel, Vector3d m) {
		AABB caja = new AABB(m.x - 0.05, m.y - 0.05, m.z - 0.05, m.x + 0.05, m.y + 0.05, m.z + 0.05);
		Entity a = this.sostiene != null ? this.sostiene.jugador : null;
		Entity b = this.sostenidoPor != null ? this.sostenidoPor.jugador : null;
		for (Entity e : nivel.getEntities(this.jugador, caja, e -> e.isAlive() && e.isPickable() && !(e instanceof ItemEntity)
			&& !(e instanceof Display) && e != a && e != b)) {
			return e;
		}
		return null;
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
		if (this.jugador == null || otro.jugador == null || otro == this || this.sostiene != null || this.sostenidoPor == otro
			|| otro.sostenidoPor != null || otro.jugador.level() != this.jugador.level() || this.jugador.isDeadOrDying()
			|| otro.jugador.isDeadOrDying() || !this.jugador.getMainHandItem().isEmpty()) {
			return false;
		}
		this.sostiene = otro;
		this.manoSostiene = DER;
		otro.sostenidoPor = this;
		Ganchos.EN_BRAZOS.add(otro.uuid);
		CerebroMod.LOG.info("A {} le ponen a {} en la mano derecha", this.nombre, otro.nombre);
		return true;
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
			ItemStack resto = bocado.finishUsingItem(nivel, p);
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

	/** La parte del cuerpo más cercana a un punto del mundo: {parte, lado}. */
	private String[] parteEn(Vec3 punto) {
		Vec3 o = this.jugador.position();
		double h = punto.y - o.y;
		double lat = (punto.x - o.x) * this.cin.izquierda.x + (punto.z - o.z) * this.cin.izquierda.z;
		String lado = lat >= 0 ? "I" : "D";
		double cab = this.cin.cabeza.y;
		if (h > cab + 0.06) {
			return new String[]{"V1_oftalmica", lado};
		}
		if (h > cab - 0.12) {
			return new String[]{"V2_maxilar", lado};
		}
		if (h > this.cin.pelvis.y) {
			return new String[]{Math.abs(lat) > 0.2 ? "brazo" : "tronco", lado};
		}
		if (h > 0.15) {
			return new String[]{"pierna", lado};
		}
		return new String[]{"pie", lado};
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
		if (s.isEmpty()) {
			String[] pl = this.parteEn(punto);
			this.caricias.add(new Contacto(pl[0], pl[1], 0.35, 10));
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
		this.jugador.teleportTo(nivel, donde.x, donde.y, donde.z, java.util.Set.of(), yaw, 0.0F, true);
		this.cin.reiniciarMarcha();
		this.hayAntes = false;
		this.vestibuloListo = 0;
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

	private static float luz(ServerLevel nivel, BlockPos bp) {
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
		JsonObject c = new JsonObject();
		c.addProperty("parte", parte);
		c.addProperty("lado", lado);
		c.addProperty("u", u);
		c.addProperty("v", v);
		c.addProperty("radio", radio);
		c.addProperty("presion", Datos.r4(presion));
		if (temp != null) {
			c.addProperty("temperatura", temp);
		}
		t.add(c);
	}

	/** Tacto: los pies en el suelo, las manos contra algo, lo que sostiene, lo que lo sostiene y las caricias. */
	private JsonArray tocar(ServerLevel nivel) {
		JsonArray t = new JsonArray();
		ServerPlayer p = this.jugador;
		if (p.onGround()) {
			int apoyos = (this.cin.apoyo[0] ? 1 : 0) + (this.cin.apoyo[1] ? 1 : 0);
			Double temp = temperaturaBloque(nivel.getBlockState(p.getOnPos()));
			for (int l = 0; l < 2; l++) {
				if (this.cin.apoyo[l] || apoyos == 0) {
					contacto(t, "pie", Cinematica.LADOS[l], 0.5, 0.5, 0.5, apoyos == 2 ? 0.45 : 0.8, temp);
				}
			}
		}
		for (int l = 0; l < 2; l++) {
			if (this.contactoMano[l] > 0.0) {
				contacto(t, "mano", Cinematica.LADOS[l], 0.85, 0.5, 0.3, this.contactoMano[l], this.temperaturaMano[l]);
			}
			if (!p.getItemInHand(mano(l)).isEmpty() || this.manoSostiene == l) {
				contacto(t, "mano", Cinematica.LADOS[l], 0.6, 0.5, 0.4, this.manoSostiene == l ? 0.5 : 0.3, null);
			}
		}
		if (this.sostenidoPor != null) {
			contacto(t, "tronco", "ambos", 0.5, 0.5, 0.5, 0.5, null);
		}
		for (Iterator<Contacto> it = this.caricias.iterator(); it.hasNext(); ) {
			Contacto c = it.next();
			contacto(t, c.parte, c.lado, 0.5, 0.5, 0.5, c.presion, null);
			if (--c.tics <= 0) {
				it.remove();
			}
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

	/** Temperatura de los bloques que queman o hielan al tocarlos (null: ninguna especial). */
	private static Double temperaturaBloque(BlockState s) {
		if (s.is(Blocks.LAVA) || s.is(Blocks.FIRE) || s.is(Blocks.SOUL_FIRE)) {
			return 60.0;
		}
		if (s.is(Blocks.MAGMA_BLOCK) || s.is(Blocks.CAMPFIRE) || s.is(Blocks.SOUL_CAMPFIRE)) {
			return 50.0;
		}
		if (s.is(Blocks.ICE) || s.is(Blocks.PACKED_ICE) || s.is(Blocks.BLUE_ICE) || s.is(Blocks.SNOW_BLOCK) || s.is(Blocks.SNOW)
			|| s.is(Blocks.POWDER_SNOW)) {
			return 1.0;
		}
		if (s.is(Blocks.WATER)) {
			return 14.0;
		}
		return null;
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
			todo = Math.max(4.0, this.temperaturaAire(nivel, p.blockPosition()) - 6.0);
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

	/** °C del aire según el bioma, la hora y la lluvia (aproximación elegida, no un dato del juego). */
	private double temperaturaAire(ServerLevel nivel, BlockPos bp) {
		double t = nivel.getBiome(bp).value().getBaseTemperature();
		double c = t <= 0.8 ? 2.0 + 22.5 * t : 20.0 + 15.0 * (t - 0.8);
		if (nivel.dimensionType().hasSkyLight()) {
			double sol = Math.toRadians(nivel.environmentAttributes().getValue(EnvironmentAttributes.SUN_ANGLE, Vec3.atCenterOf(bp)));
			if (Math.cos(sol) < -0.05) {
				c -= 5.0;
			}
		}
		if (nivel.isRainingAt(bp.above())) {
			c -= 3.0;
		}
		return c;
	}

	private JsonObject ambiente(ServerLevel nivel, Vector3d ojo, boolean llueve) {
		ServerPlayer p = this.jugador;
		BlockPos bp = BlockPos.containing(ojo.x, ojo.y, ojo.z);
		boolean sinAire = p.isEyeInFluid(FluidTags.WATER) || p.isEyeInFluid(FluidTags.LAVA) || p.isInWall();
		JsonObject a = new JsonObject();
		a.addProperty("temperatura", Datos.r4(p.getTicksFrozen() > 0 ? -10.0 : this.temperaturaAire(nivel, bp)));
		a.addProperty("aire", sinAire ? 0.0 : 1.0);
		a.addProperty("viento", 1.0 + (llueve ? 0.5 : 0.0) + (p.isInWater() ? 2.0 : 0.0));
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
		return b.toString();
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
