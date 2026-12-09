package cerebro.minecraft;

import com.google.gson.JsonObject;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.item.BlockItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.EmptyBlockGetter;
import net.minecraft.core.BlockPos;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.material.MapColor;

import java.util.HashMap;
import java.util.Map;

/**
 * Tablas del mundo para los sentidos químicos y la vista: a qué sabe y qué aporta cada comida,
 * a qué huele cada animal, objeto o bloque, y lo claro u oscuro que se ve cada entidad.
 *
 * <p>Son valores ELEGIDOS para que los sabores tengan sentido (la fruta y la miel, dulces; la carne
 * asada, umami y sal; lo podrido y el ojo de araña, amargos y con toxinas o gérmenes), no datos de
 * la base de conocimiento.  Los nombres de los olores son etiquetas: el cuerpo deriva de cada una,
 * de forma determinista, su código en los 16 tipos de receptor olfativo (sentidos.firma_olor).
 */
final class Tablas {
	private Tablas() {
	}

	/** Perfil de una comida: olor, sabores {dulce, salado, acido, amargo, umami}, agua, sal, toxinas, gérmenes, °C. */
	record Perfil(String olor, double dulce, double salado, double acido, double amargo, double umami,
		double agua, double sal, double toxinas, double patogenos, double temperatura) {
	}

	private static final Map<String, Perfil> COMIDAS = new HashMap<>();

	private static void comida(String id, String olor, double dulce, double salado, double acido, double amargo, double umami,
		double agua, double toxinas, double patogenos, double temperatura) {
		COMIDAS.put(id, new Perfil(olor, dulce, salado, acido, amargo, umami, agua, salado * 0.03, toxinas, patogenos, temperatura));
	}

	static {
		//      id                       olor                dulce salado acido amargo umami  agua   tox   germ  °C
		comida("apple", "manzana", 0.60, 0.00, 0.30, 0.00, 0.00, 0.010, 0.00, 0.00, 20);
		comida("golden_apple", "manzana_dorada", 0.90, 0.00, 0.15, 0.00, 0.00, 0.010, 0.00, 0.00, 20);
		comida("enchanted_golden_apple", "manzana_dorada", 0.95, 0.00, 0.15, 0.00, 0.00, 0.010, 0.00, 0.00, 20);
		comida("golden_carrot", "zanahoria_dorada", 0.70, 0.00, 0.00, 0.05, 0.00, 0.005, 0.00, 0.00, 20);
		comida("carrot", "zanahoria", 0.45, 0.00, 0.00, 0.05, 0.00, 0.005, 0.00, 0.00, 20);
		comida("potato", "patata", 0.05, 0.00, 0.00, 0.15, 0.10, 0.003, 0.00, 0.00, 20);
		comida("baked_potato", "patata_asada", 0.20, 0.10, 0.00, 0.00, 0.30, 0.003, 0.00, 0.00, 45);
		comida("poisonous_potato", "patata_verde", 0.00, 0.00, 0.00, 0.85, 0.05, 0.003, 0.35, 0.00, 20);
		comida("beetroot", "remolacha", 0.50, 0.00, 0.00, 0.10, 0.00, 0.005, 0.00, 0.00, 20);
		comida("beetroot_soup", "sopa_remolacha", 0.35, 0.35, 0.00, 0.00, 0.30, 0.020, 0.00, 0.00, 50);
		comida("bread", "pan", 0.25, 0.35, 0.00, 0.00, 0.15, 0.002, 0.00, 0.00, 22);
		comida("cookie", "galleta", 0.90, 0.10, 0.00, 0.00, 0.00, 0.001, 0.00, 0.00, 22);
		comida("pumpkin_pie", "tarta_calabaza", 0.80, 0.05, 0.00, 0.00, 0.10, 0.004, 0.00, 0.00, 30);
		comida("melon_slice", "sandia", 0.70, 0.00, 0.05, 0.00, 0.00, 0.030, 0.00, 0.00, 18);
		comida("sweet_berries", "bayas", 0.50, 0.00, 0.60, 0.00, 0.00, 0.008, 0.00, 0.00, 18);
		comida("glow_berries", "bayas_luminosas", 0.60, 0.00, 0.30, 0.00, 0.00, 0.008, 0.00, 0.00, 18);
		comida("chorus_fruit", "fruta_coral", 0.30, 0.00, 0.40, 0.20, 0.00, 0.008, 0.00, 0.00, 18);
		comida("honey_bottle", "miel", 1.00, 0.00, 0.00, 0.00, 0.00, 0.010, 0.00, 0.00, 22);
		comida("milk_bucket", "leche", 0.30, 0.05, 0.00, 0.00, 0.20, 0.030, 0.00, 0.00, 8);
		comida("potion", "agua", 0.00, 0.00, 0.00, 0.00, 0.00, 0.030, 0.00, 0.00, 15);
		comida("mushroom_stew", "guiso_hongos", 0.00, 0.40, 0.00, 0.00, 0.85, 0.020, 0.00, 0.00, 50);
		comida("rabbit_stew", "guiso_conejo", 0.10, 0.50, 0.00, 0.00, 0.90, 0.020, 0.00, 0.00, 50);
		comida("suspicious_stew", "guiso_raro", 0.00, 0.20, 0.00, 0.30, 0.50, 0.020, 0.05, 0.00, 50);
		comida("dried_kelp", "alga_seca", 0.00, 0.80, 0.00, 0.00, 0.40, 0.000, 0.00, 0.00, 20);
		comida("beef", "carne_cruda", 0.00, 0.10, 0.10, 0.00, 0.50, 0.004, 0.00, 0.08, 12);
		comida("cooked_beef", "filete", 0.00, 0.40, 0.00, 0.00, 0.95, 0.003, 0.00, 0.00, 45);
		comida("porkchop", "cerdo_crudo", 0.10, 0.10, 0.00, 0.00, 0.40, 0.004, 0.00, 0.10, 12);
		comida("cooked_porkchop", "chuleta", 0.10, 0.45, 0.00, 0.00, 0.90, 0.003, 0.00, 0.00, 45);
		comida("mutton", "cordero_crudo", 0.00, 0.10, 0.00, 0.00, 0.50, 0.004, 0.00, 0.08, 12);
		comida("cooked_mutton", "cordero_asado", 0.00, 0.35, 0.00, 0.00, 0.90, 0.003, 0.00, 0.00, 45);
		comida("chicken", "pollo_crudo", 0.00, 0.05, 0.00, 0.00, 0.30, 0.004, 0.05, 0.25, 12);
		comida("cooked_chicken", "pollo_asado", 0.00, 0.30, 0.00, 0.00, 0.80, 0.003, 0.00, 0.00, 45);
		comida("rabbit", "conejo_crudo", 0.00, 0.05, 0.00, 0.00, 0.40, 0.004, 0.00, 0.10, 12);
		comida("cooked_rabbit", "conejo_asado", 0.00, 0.30, 0.00, 0.00, 0.85, 0.003, 0.00, 0.00, 45);
		comida("cod", "pescado_crudo", 0.00, 0.30, 0.00, 0.00, 0.60, 0.004, 0.00, 0.10, 10);
		comida("cooked_cod", "pescado_asado", 0.00, 0.40, 0.00, 0.00, 0.80, 0.003, 0.00, 0.00, 45);
		comida("salmon", "salmon_crudo", 0.00, 0.30, 0.00, 0.00, 0.65, 0.004, 0.00, 0.10, 10);
		comida("cooked_salmon", "salmon_asado", 0.00, 0.40, 0.00, 0.00, 0.85, 0.003, 0.00, 0.00, 45);
		comida("tropical_fish", "pez_tropical", 0.00, 0.30, 0.00, 0.10, 0.50, 0.004, 0.00, 0.10, 15);
		comida("pufferfish", "pez_globo", 0.00, 0.20, 0.00, 0.70, 0.30, 0.004, 0.60, 0.00, 15);
		comida("rotten_flesh", "carne_podrida", 0.00, 0.10, 0.50, 0.70, 0.20, 0.004, 0.25, 0.30, 18);
		comida("spider_eye", "ojo_de_arana", 0.00, 0.00, 0.30, 0.90, 0.00, 0.004, 0.40, 0.00, 18);
	}

	private static final Perfil POR_OMISION = new Perfil("comida", 0.2, 0.1, 0.0, 0.0, 0.3, 0.004, 0.003, 0.0, 0.0, 20);

	static String id(ItemStack s) {
		return BuiltInRegistries.ITEM.getKey(s.getItem()).getPath();
	}

	private static final Map<String, String> NOMBRES = Map.ofEntries(Map.entry("sandia", "sandía"),
		Map.entry("salmon_crudo", "salmón crudo"), Map.entry("salmon_asado", "salmón asado"), Map.entry("ojo_de_arana", "ojo de araña"),
		Map.entry("guiso_hongos", "guiso de hongos"), Map.entry("guiso_conejo", "guiso de conejo"),
		Map.entry("sopa_remolacha", "sopa de remolacha"), Map.entry("tarta_calabaza", "tarta de calabaza"));

	/** Nombre en español de una comida de la tabla (el del juego, en inglés, si no está). */
	static String nombre(ItemStack s) {
		Perfil p = COMIDAS.get(id(s));
		if (p == null) {
			return s.getHoverName().getString();
		}
		return NOMBRES.getOrDefault(p.olor(), p.olor().replace('_', ' '));
	}

	static boolean esComida(ItemStack s) {
		return !s.isEmpty() && (s.get(DataComponents.FOOD) != null || s.is(Items.MILK_BUCKET) || s.is(Items.POTION));
	}

	/**
	 * El bocado que acerca el mundo a los labios, en el formato del cuerpo ('boca': {'alimento'}):
	 * nutrientes en horas de metabolismo basal (1,2 h por punto de comida de Minecraft), volumen en
	 * fracción del estómago.  Null si no se come.
	 */
	static JsonObject alimento(ItemStack s) {
		if (!esComida(s)) {
			return null;
		}
		FoodProperties fp = s.get(DataComponents.FOOD);
		double nut = fp != null ? fp.nutrition() : 0.0;
		Perfil p = COMIDAS.getOrDefault(id(s), POR_OMISION);
		JsonObject sab = new JsonObject();
		sab.addProperty("dulce", p.dulce());
		sab.addProperty("salado", p.salado());
		sab.addProperty("acido", p.acido());
		sab.addProperty("amargo", p.amargo());
		sab.addProperty("umami", p.umami());
		JsonObject a = new JsonObject();
		a.add("sabores", sab);
		a.addProperty("olor", p.olor());
		a.addProperty("nutrientes", Datos.r4(1.2 * nut));
		a.addProperty("volumen", Datos.r4(0.03 + 0.03 * nut));
		a.addProperty("agua", p.agua());
		a.addProperty("sal", Datos.r4(p.sal()));
		a.addProperty("toxinas", p.toxinas());
		a.addProperty("patogenos", p.patogenos());
		a.addProperty("temperatura", p.temperatura());
		return a;
	}

	/** Olor de un objeto suelto o en la mano (null si no huele a nada notable). */
	static String olorObjeto(ItemStack s) {
		if (s.isEmpty()) {
			return null;
		}
		if (esComida(s)) {
			return COMIDAS.getOrDefault(id(s), POR_OMISION).olor();
		}
		String id = id(s);
		if (esFlor(id)) {
			return "flor";
		}
		return null;
	}

	private static boolean esFlor(String id) {
		return id.contains("tulip") || id.contains("rose") || id.contains("daisy") || id.contains("orchid") || id.contains("allium")
			|| id.contains("cornflower") || id.contains("lily") || id.contains("poppy") || id.contains("dandelion")
			|| id.contains("bluet") || id.contains("lilac") || id.contains("peony") || id.contains("flower");
	}

	/** {olor, intensidad} de una entidad, o null. */
	static Object[] olorEntidad(Entity e) {
		if (e instanceof ItemEntity it) {
			String o = olorObjeto(it.getItem());
			return o == null ? null : new Object[]{o, 0.5};
		}
		String t = BuiltInRegistries.ENTITY_TYPE.getKey(e.getType()).getPath();
		return switch (t) {
			case "cow", "mooshroom" -> new Object[]{"vaca", 0.4};
			case "pig" -> new Object[]{"cerdo", 0.4};
			case "sheep" -> new Object[]{"oveja", 0.35};
			case "chicken" -> new Object[]{"gallina", 0.3};
			case "rabbit" -> new Object[]{"conejo", 0.25};
			case "horse", "donkey", "mule", "camel" -> new Object[]{"caballo", 0.4};
			case "wolf" -> new Object[]{"perro", 0.35};
			case "cat", "ocelot" -> new Object[]{"gato", 0.25};
			case "fox" -> new Object[]{"zorro", 0.4};
			case "goat" -> new Object[]{"cabra", 0.4};
			case "bee" -> new Object[]{"miel", 0.2};
			case "zombie", "husk", "drowned", "zombie_villager", "zombified_piglin", "zombie_horse" -> new Object[]{"podrido", 0.8};
			case "skeleton", "stray", "wither_skeleton", "bogged" -> new Object[]{"hueso", 0.3};
			case "creeper" -> new Object[]{"polvora", 0.5};
			case "spider", "cave_spider" -> new Object[]{"arana", 0.3};
			case "slime", "magma_cube" -> new Object[]{"limo", 0.3};
			case "villager", "wandering_trader", "player", "witch", "pillager", "vindicator" -> new Object[]{"persona", 0.3};
			case "squid", "glow_squid", "cod", "salmon", "tropical_fish", "pufferfish", "dolphin" -> new Object[]{"pescado", 0.3};
			default -> null;
		};
	}

	/** Olor de un bloque cercano (null si nada). */
	static String olorBloque(BlockState s) {
		String id = BuiltInRegistries.BLOCK.getKey(s.getBlock()).getPath();
		if (esFlor(id) || id.contains("azalea")) {
			return "flor";
		}
		if (id.equals("fire") || id.equals("soul_fire") || id.contains("campfire") || id.equals("torch") || id.equals("wall_torch")) {
			return "humo";
		}
		if (id.equals("lava") || id.equals("netherrack") || id.contains("magma")) {
			return "azufre";
		}
		if (id.contains("mushroom") || id.equals("mycelium")) {
			return "hongo";
		}
		if (id.equals("hay_block")) {
			return "heno";
		}
		if (id.equals("melon")) {
			return "sandia";
		}
		if (id.contains("pumpkin")) {
			return "calabaza";
		}
		if (id.contains("cake")) {
			return "pastel";
		}
		if (id.contains("honey")) {
			return "miel";
		}
		if (id.equals("composter")) {
			return "compost";
		}
		if (id.contains("leaves")) {
			return "hojas";
		}
		if (id.equals("grass_block") || id.equals("dirt") || id.equals("farmland") || id.equals("mud") || id.equals("podzol")
			|| id.equals("rooted_dirt") || id.equals("coarse_dirt")) {
			return "tierra";
		}
		if (id.contains("log") || id.contains("planks")) {
			return "madera";
		}
		return null;
	}

	/** Luminancia propia (0-1) de un objeto: el color de su bloque, o un valor medio. */
	static float lumObjeto(ItemStack s) {
		if (s.getItem() instanceof BlockItem bi) {
			MapColor mc = bi.getBlock().defaultBlockState().getMapColor(EmptyBlockGetter.INSTANCE, BlockPos.ZERO);
			if (mc != MapColor.NONE) {
				int c = mc.col;
				return (0.299F * ((c >> 16) & 255) + 0.587F * ((c >> 8) & 255) + 0.114F * (c & 255)) / 255.0F;
			}
		}
		return 0.6F;
	}

	/** Luminancia propia (0-1) de una entidad vista de lejos: su color medio. */
	static float lumEntidad(Entity e) {
		if (e instanceof ItemEntity it) {
			return lumObjeto(it.getItem());
		}
		String t = BuiltInRegistries.ENTITY_TYPE.getKey(e.getType()).getPath();
		return switch (t) {
			case "cow", "horse", "donkey", "mule", "squid" -> 0.32F;
			case "mooshroom", "fox" -> 0.45F;
			case "pig" -> 0.70F;
			case "sheep", "chicken", "polar_bear", "snow_golem", "goat" -> 0.88F;
			case "wolf", "skeleton", "stray", "iron_golem" -> 0.75F;
			case "zombie", "husk", "drowned", "creeper" -> 0.42F;
			case "spider", "cave_spider", "wither_skeleton" -> 0.18F;
			case "enderman", "wither" -> 0.08F;
			case "villager", "wandering_trader", "player", "witch" -> 0.55F;
			case "slime" -> 0.62F;
			case "magma_cube", "blaze" -> 0.60F;
			default -> 0.5F;
		};
	}
}
