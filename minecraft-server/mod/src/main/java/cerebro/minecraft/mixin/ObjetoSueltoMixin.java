package cerebro.minecraft.mixin;

import cerebro.minecraft.Ganchos;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.entity.player.Player;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Un bot no recoge los objetos al pisarlos: los coge con la mano, si cierra los dedos sobre ellos. */
@Mixin(ItemEntity.class)
public abstract class ObjetoSueltoMixin {
	@Inject(method = "playerTouch", at = @At("HEAD"), cancellable = true)
	private void cerebro$noRecoger(Player jugador, CallbackInfo ci) {
		if (Ganchos.esBot(jugador)) {
			ci.cancel();
		}
	}
}
