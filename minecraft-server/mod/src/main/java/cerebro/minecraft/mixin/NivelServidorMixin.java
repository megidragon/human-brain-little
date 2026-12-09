package cerebro.minecraft.mixin;

import cerebro.minecraft.Ganchos;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Holder;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.entity.Entity;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Captura cada sonido que el servidor manda a los clientes, para que lo oigan los bots. */
@Mixin(ServerLevel.class)
public abstract class NivelServidorMixin {
	@Inject(method = "playSeededSound(Lnet/minecraft/world/entity/Entity;DDDLnet/minecraft/core/Holder;Lnet/minecraft/sounds/SoundSource;FFJ)V",
		at = @At("HEAD"))
	private void cerebro$sonido(Entity excepto, double x, double y, double z, Holder<SoundEvent> sonido, SoundSource fuente,
		float volumen, float tono, long semilla, CallbackInfo ci) {
		Ganchos.sonido((ServerLevel) (Object) this, x, y, z, sonido, volumen, tono, excepto);
	}

	@Inject(method = "playSeededSound(Lnet/minecraft/world/entity/Entity;Lnet/minecraft/world/entity/Entity;Lnet/minecraft/core/Holder;Lnet/minecraft/sounds/SoundSource;FFJ)V",
		at = @At("HEAD"))
	private void cerebro$sonidoEntidad(Entity excepto, Entity origen, Holder<SoundEvent> sonido, SoundSource fuente,
		float volumen, float tono, long semilla, CallbackInfo ci) {
		Ganchos.sonido((ServerLevel) (Object) this, origen.getX(), origen.getY(), origen.getZ(), sonido, volumen, tono, origen);
	}

	@Inject(method = "levelEvent(Lnet/minecraft/world/entity/Entity;ILnet/minecraft/core/BlockPos;I)V", at = @At("HEAD"))
	private void cerebro$evento(Entity origen, int tipo, BlockPos pos, int dato, CallbackInfo ci) {
		Ganchos.eventoNivel((ServerLevel) (Object) this, origen, tipo, pos, dato);
	}
}
