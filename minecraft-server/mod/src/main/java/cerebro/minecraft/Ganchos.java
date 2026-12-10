package cerebro.minecraft;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Holder;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;

import java.util.Set;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

/** Lo que llaman los parches (mixins) del juego: saber si un jugador es un bot y capturar sonidos. */
public final class Ganchos {
	private Ganchos() {
	}

	static final Set<UUID> BOTS = ConcurrentHashMap.newKeySet();
	/** Los bots que otro sostiene en brazos: ni empujan ni los empujan. */
	static final Set<UUID> EN_BRAZOS = ConcurrentHashMap.newKeySet();
	/** Los bots sentados o tumbados: el asiento los sostiene donde están (tampoco empujan ni los empujan). */
	static final Set<UUID> QUIETOS = ConcurrentHashMap.newKeySet();
	/** Quién emite el sonido que se está reproduciendo (la voz de un bot), o null. */
	static Entity emisor;

	public static boolean esBot(Entity e) {
		return e instanceof ServerPlayer && !BOTS.isEmpty() && BOTS.contains(e.getUUID());
	}

	public static boolean enBrazos(Entity e) {
		return !EN_BRAZOS.isEmpty() && e instanceof ServerPlayer && EN_BRAZOS.contains(e.getUUID());
	}

	/** Un bot en brazos de otro, sentado o tumbado: ni empuja ni lo empujan. */
	public static boolean sinEmpujes(Entity e) {
		return e instanceof ServerPlayer && ((!EN_BRAZOS.isEmpty() && EN_BRAZOS.contains(e.getUUID()))
			|| (!QUIETOS.isEmpty() && QUIETOS.contains(e.getUUID())));
	}

	public static void sonido(ServerLevel nivel, double x, double y, double z, Holder<SoundEvent> sonido, float volumen, float tono, Entity origen) {
		try {
			Sonidos.capturar(nivel, x, y, z, sonido.value().location().getPath(), volumen, tono, emisor != null ? emisor : origen);
		} catch (RuntimeException e) {
			CerebroMod.LOG.debug("sonido no capturado: {}", e.toString());
		}
	}

	/** Eventos de nivel con sonido: 2001 es un bloque que se rompe (dato = id del estado del bloque). */
	public static void eventoNivel(ServerLevel nivel, Entity origen, int tipo, BlockPos pos, int dato) {
		try {
			if (tipo == 2001) {
				BlockState s = Block.stateById(dato);
				String id = s.getSounds(nivel).breakSound().map(h -> h.value().location().getPath()).orElse("block.break");
				Sonidos.capturar(nivel, pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5, id, 1.0F, 0.8F, origen);
			} else if (tipo >= 1000 && tipo < 1100) {
				Sonidos.capturar(nivel, pos.getX() + 0.5, pos.getY() + 0.5, pos.getZ() + 0.5, "evento." + tipo, 1.0F, 1.0F, origen);
			}
		} catch (RuntimeException e) {
			CerebroMod.LOG.debug("evento no capturado: {}", e.toString());
		}
	}
}
