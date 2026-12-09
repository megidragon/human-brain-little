package cerebro.minecraft.mixin;

import cerebro.minecraft.Ganchos;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.server.network.ServerGamePacketListenerImpl;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.Redirect;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/**
 * El tic de un jugador en el servidor devuelve su posición a la del principio del tic (la
 * posición la manda el cliente).  Un bot no tiene cliente: su posición la pone la física del
 * servidor, así que no se le devuelve; y no se le echa por «flotar», porque nunca manda
 * paquetes de movimiento.
 */
@Mixin(ServerGamePacketListenerImpl.class)
public abstract class OyenteJuegoMixin {
	@Shadow
	public ServerPlayer player;
	@Shadow
	private boolean clientIsFloating;
	@Shadow
	private boolean clientVehicleIsFloating;

	@Inject(method = "tickPlayer", at = @At("HEAD"))
	private void cerebro$noFlota(CallbackInfoReturnable<Boolean> cir) {
		if (Ganchos.esBot(this.player)) {
			this.clientIsFloating = false;
			this.clientVehicleIsFloating = false;
		}
	}

	@Redirect(method = "tickPlayer", at = @At(value = "INVOKE", target = "Lnet/minecraft/server/level/ServerPlayer;absSnapTo(DDDFF)V"))
	private void cerebro$posicion(ServerPlayer p, double x, double y, double z, float yRot, float xRot) {
		if (!Ganchos.esBot(p)) {
			p.absSnapTo(x, y, z, yRot, xRot);
		}
	}
}
