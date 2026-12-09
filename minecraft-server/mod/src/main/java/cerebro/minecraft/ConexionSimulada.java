package cerebro.minecraft;

import io.netty.channel.ChannelFutureListener;
import net.minecraft.network.Connection;
import net.minecraft.network.protocol.Packet;
import net.minecraft.network.protocol.PacketFlow;
import net.minecraft.network.protocol.common.ClientboundKeepAlivePacket;
import net.minecraft.network.protocol.common.ServerboundKeepAlivePacket;
import net.minecraft.network.protocol.game.ClientboundPlayerPositionPacket;
import net.minecraft.server.network.ServerCommonPacketListenerImpl;
import org.jspecify.annotations.Nullable;

/**
 * La «red» de un bot: no hay ningún cliente al otro lado.  Los paquetes que el servidor
 * le manda se descartan, salvo dos que un cliente de verdad contesta siempre:
 * <ul>
 * <li>mantener la conexión: se contesta en el acto;</li>
 * <li>un teletransporte (al entrar, al reaparecer, con /tp): se apunta y el bot lo confirma
 * en su siguiente tic (si no, el servidor lo devolvería a ese sitio cada segundo).</li>
 * </ul>
 * Lo que el bot percibe no sale de estos paquetes sino del propio mundo (ver Bot).
 */
final class ConexionSimulada extends Connection {
	/** Identificador del último teletransporte sin confirmar (-1: ninguno). */
	volatile int teleportPendiente = -1;

	ConexionSimulada() {
		super(PacketFlow.SERVERBOUND);
	}

	@Override
	public void send(final Packet<?> packet, final @Nullable ChannelFutureListener listener, final boolean flush) {
		if (packet instanceof ClientboundKeepAlivePacket ka && this.getPacketListener() instanceof ServerCommonPacketListenerImpl oyente) {
			oyente.handleKeepAlive(new ServerboundKeepAlivePacket(ka.getId()));
		} else if (packet instanceof ClientboundPlayerPositionPacket pos) {
			this.teleportPendiente = pos.id();
		}
	}
}
