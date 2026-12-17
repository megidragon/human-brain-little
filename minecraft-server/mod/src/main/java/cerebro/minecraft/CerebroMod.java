package cerebro.minecraft;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.fabricmc.fabric.api.entity.event.v1.ServerLivingEntityEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerEntityEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.fabricmc.fabric.api.event.player.UseEntityCallback;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.damagesource.DamageTypes;
import net.minecraft.world.phys.Vec3;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * Cerebro: cuerpos de Minecraft para los cerebros de la red neuronal.
 *
 * <p>Cada bot es un jugador simulado del servidor (sin cliente) cuyos músculos, ojos y boca
 * mueve un cerebro de cerebro/interfaz que corre como proceso aparte; el mod le da un cuerpo
 * articulado visible y le traduce el mundo a sus sentidos.  Ver docs/MINECRAFT.md.
 */
public class CerebroMod implements ModInitializer {
	public static final Logger LOG = LoggerFactory.getLogger("cerebro");
	/** Etiqueta de las entidades de las marionetas (las que quedan de una sesión anterior se borran). */
	static final String ETIQUETA = "cerebro_cuerpo";
	static volatile Bots bots;
	static volatile Buzon buzon;

	@Override
	public void onInitialize() {
		ServerLifecycleEvents.SERVER_STARTED.register(server -> {
			Buzon z = new Buzon(server);
			buzon = z;
			z.abrir();
			Bots b = new Bots(server);
			bots = b;
			b.arrancar();
		});
		ServerLifecycleEvents.SERVER_STOPPING.register(server -> {
			Buzon z = buzon;
			buzon = null;
			if (z != null) {
				z.cerrar();
			}
			Bots b = bots;
			bots = null;
			if (b != null) {
				b.apagar();
			}
		});
		ServerTickEvents.END_SERVER_TICK.register(server -> {
			Buzon z = buzon;
			if (z != null) {
				z.tic();
			}
			Bots b = bots;
			if (b != null) {
				b.tic();
			}
		});
		// un bot no se asfixia dentro de un bloque: andando no puede meterse en una pared (como un jugador);
		// si sus ojos quedan dentro es porque el mod movió su cuerpo (en brazos de la Madre al pasar por la
		// puerta, al dejarlo en su sitio o al devolverlo adonde estaba cuando arranca el servidor)
		ServerLivingEntityEvents.ALLOW_DAMAGE.register((entidad, fuente, dano) -> {
			if (!Ganchos.esBot(entidad)) {
				return true;
			}
			if (fuente.is(DamageTypes.IN_WALL)) {
				return false;
			}
			// tampoco se quema con la hoguera mientras lo sostienen (en brazos, sentado en el banco, tumbado): su
			// caja entra en el hueco del bloque al llevarlo al banco que está al lado, aunque las llamas, mucho más
			// pequeñas que el bloque, le queden lejos.  Libre, si se mete en ella, sí
			return !(Ganchos.sinEmpujes(entidad) && (fuente.is(DamageTypes.IN_FIRE) || fuente.is(DamageTypes.CAMPFIRE)));
		});
		ServerLivingEntityEvents.AFTER_DAMAGE.register((entidad, fuente, base, dano, bloqueado) -> {
			Bots b = bots;
			Bot bot = b == null ? null : b.botDe(entidad);
			if (bot != null) {
				bot.herido(fuente, dano);
			}
		});
		ServerEntityEvents.ENTITY_LOAD.register((entidad, nivel) -> {
			if (entidad.entityTags().contains(ETIQUETA)) {
				Bots b = bots;
				if (b == null || !b.esPieza(entidad)) {
					entidad.discard();
				}
			}
		});
		UseEntityCallback.EVENT.register((jugador, nivel, mano, entidad, golpe) -> {
			Bots b = bots;
			if (b == null || nivel.isClientSide() || !(jugador instanceof ServerPlayer sp) || Ganchos.esBot(jugador)) {
				return InteractionResult.PASS;
			}
			Bot bot = b.botDe(entidad);
			if (bot == null) {
				return InteractionResult.PASS;
			}
			Vec3 punto = golpe != null ? golpe.getLocation() : entidad.position().add(0.0, 1.2, 0.0);
			return bot.interactuar(sp, mano, punto);
		});
		CommandRegistrationCallback.EVENT.register((despachador, registros, entorno) -> Comandos.registrar(despachador));
		LOG.info("Cerebro: listo para dar cuerpo a los cerebros (/cerebro nacer NOMBRE)");
	}
}
