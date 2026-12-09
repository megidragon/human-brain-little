package cerebro.minecraft.mixin;

import cerebro.minecraft.Ganchos;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Player;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Los bots no tienen cliente: el servidor simula su física (como los jugadores de las pruebas del juego). */
@Mixin(Player.class)
public abstract class JugadorMixin {
	@Inject(method = "isClientAuthoritative", at = @At("HEAD"), cancellable = true)
	private void cerebro$sinCliente(CallbackInfoReturnable<Boolean> cir) {
		if (Ganchos.esBot((Entity) (Object) this)) {
			cir.setReturnValue(false);
		}
	}
}
