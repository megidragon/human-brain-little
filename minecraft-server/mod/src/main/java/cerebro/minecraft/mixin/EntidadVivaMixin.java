package cerebro.minecraft.mixin;

import cerebro.minecraft.Ganchos;
import com.mojang.datafixers.util.Pair;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.Redirect;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

import java.util.List;

/**
 * El jugador de un bot es invisible (lo que se ve es su marioneta), pero los monstruos lo ven
 * como a cualquiera, y lo que lleva en las manos no se dibuja sobre el jugador invisible (la
 * marioneta lo lleva en sus manos).
 */
@Mixin(LivingEntity.class)
public abstract class EntidadVivaMixin {
	@Redirect(method = "getVisibilityPercent", at = @At(value = "INVOKE", target = "Lnet/minecraft/world/entity/LivingEntity;isInvisible()Z"))
	private boolean cerebro$visibleParaLosMonstruos(LivingEntity e) {
		return !Ganchos.esBot(e) && e.isInvisible();
	}

	@Inject(method = "updatePlayersWithNewEquipment", at = @At("HEAD"), cancellable = true)
	private void cerebro$sinEquipoVisible(ServerLevel nivel, List<Pair<EquipmentSlot, ItemStack>> cambios, CallbackInfo ci) {
		if (Ganchos.esBot((LivingEntity) (Object) this)) {
			ci.cancel();
		}
	}

	/** Un bot en brazos de otro (o sentado o tumbado) no se deja empujar (si no, los dos se apartarían sin parar)... */
	@Inject(method = "isPushable", at = @At("HEAD"), cancellable = true)
	private void cerebro$noEmpujable(CallbackInfoReturnable<Boolean> cir) {
		if (Ganchos.sinEmpujes((LivingEntity) (Object) this)) {
			cir.setReturnValue(false);
		}
	}

	/** ...ni empuja a quien lo sostiene. */
	@Inject(method = "pushEntities", at = @At("HEAD"), cancellable = true)
	private void cerebro$noEmpuja(CallbackInfo ci) {
		if (Ganchos.sinEmpujes((LivingEntity) (Object) this)) {
			ci.cancel();
		}
	}
}
