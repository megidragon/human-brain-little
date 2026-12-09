package cerebro.minecraft.mixin;

import cerebro.minecraft.Ganchos;
import net.minecraft.server.level.ServerEntity;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/** Al empezar a ver a un bot, el cliente no recibe su equipo: lo lleva la marioneta. */
@Mixin(ServerEntity.class)
public abstract class EntidadServidorMixin {
	@Redirect(method = "sendPairingData", at = @At(value = "INVOKE",
		target = "Lnet/minecraft/world/entity/LivingEntity;getItemBySlot(Lnet/minecraft/world/entity/EquipmentSlot;)Lnet/minecraft/world/item/ItemStack;"))
	private ItemStack cerebro$sinEquipo(LivingEntity e, EquipmentSlot ranura) {
		return Ganchos.esBot(e) ? ItemStack.EMPTY : e.getItemBySlot(ranura);
	}
}
