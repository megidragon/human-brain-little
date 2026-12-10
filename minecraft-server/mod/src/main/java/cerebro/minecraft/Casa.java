package cerebro.minecraft;

import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.item.DyeColor;
import net.minecraft.world.level.block.AbstractBedBlock;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.CampfireBlock;
import net.minecraft.world.level.block.DoorBlock;
import net.minecraft.world.level.block.LanternBlock;
import net.minecraft.world.level.block.RotatedPillarBlock;
import net.minecraft.world.level.block.StairBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.BedPart;
import net.minecraft.world.level.block.state.properties.DoubleBlockHalf;
import net.minecraft.world.level.block.state.properties.Half;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.tags.BlockTags;
import net.minecraft.tags.TagKey;

import java.util.List;
import java.util.Locale;

/**
 * La casa de los bots (/cerebro casa): una cabaña de madera de 9 × 7 bloques con la puerta al sur,
 * y un patio delante.
 * <pre>
 *        x0 ............ x0+8
 *   z0   L P P P P P P P L      L tronco, P tablones, V vidrio, D puerta
 *        P . c c . . . . P      c las dos camas pegadas (la cama doble), cabecero al norte
 *        P . c c . . . . P
 *        V . . . A . . . V      A farol colgado del techo
 *        P . . . . s s F P      s banco (dos escalones de espaldas al norte), F hoguera
 *        P t . a a a a a P      t antorcha, a alfombra
 *   z0+6 L P V P D P V P L
 *                                patio: las dos mesas (tablones de abeto) en z0+9, x0+4 y x0+5;
 *                                de pie delante de ellas, mirando al sur; cara a cara en z0+11
 * </pre>
 * El suelo, de tablones; el techo, de tablones a 4 bloques del suelo.  Los muebles y los sitios
 * se guardan en config/cerebro.json para el cuidador.
 */
final class Casa {
	private Casa() {
	}

	private static final int F = Block.UPDATE_ALL;

	/** Las etiquetas de bloques que no salen solos en el terreno: si hay alguno, alguien construyó allí. */
	private static final List<TagKey<Block>> HECHOS = List.of(BlockTags.PLANKS, BlockTags.STONE_BRICKS, BlockTags.DOORS,
		BlockTags.FENCES, BlockTags.FENCE_GATES, BlockTags.WALLS, BlockTags.TRAPDOORS, BlockTags.RAILS, BlockTags.BUTTONS,
		BlockTags.PRESSURE_PLATES, BlockTags.CANDLES, BlockTags.WOOL, BlockTags.WOOL_CARPETS, BlockTags.BEDS,
		BlockTags.STAIRS, BlockTags.SLABS, BlockTags.GLAZED_TERRACOTTA, BlockTags.BANNERS);

	/**
	 * Construye la casa con su esquina noroeste en (x, z), sobre el terreno que haya allí.  No
	 * construye (IllegalArgumentException con el motivo) si en la parcela hay algo hecho por alguien
	 * (cofres, camas, tablones, vidrio, antorchas...) o si el suelo es agua; salvo que la parcela
	 * toque la casa `anterior` (rehacerla en el mismo sitio).
	 */
	static Config.Casa construir(ServerLevel nivel, int x0, int z0, Config.Casa anterior, Integer altura) {
		boolean rehacer = anterior != null && Math.abs(anterior.x - x0) <= 12 && Math.abs(anterior.z - z0) <= 16;
		// rehecha en su sitio, conserva su suelo (si no, el tejado de la vieja parecería el suelo)
		int y0 = altura != null ? altura : rehacer ? anterior.y : suelo(nivel, x0 + 4, z0 + 6);
		if (!nivel.getFluidState(new BlockPos(x0 + 4, y0, z0 + 6)).isEmpty()) {
			throw new IllegalArgumentException("ahí el suelo es agua; elige tierra firme");
		}
		if (!rehacer) {
			for (int x = x0 - 1; x <= x0 + 9; x++) {
				for (int z = z0 - 1; z <= z0 + 13; z++) {
					for (int y = y0 - 3; y <= y0 + 8; y++) {
						BlockPos p = new BlockPos(x, y, z);
						BlockState s = nivel.getBlockState(p);
						if (hecho(s)) {
							throw new IllegalArgumentException(String.format(Locale.ROOT,
								"en (%d, %d, %d) hay %s: parece que alguien construyó ahí; elige otro sitio", x, y, z,
								s.getBlock().getName().getString()));
						}
					}
				}
			}
		}
		BlockState aire = Blocks.AIR.defaultBlockState();
		BlockState tablon = Blocks.OAK_PLANKS.defaultBlockState();
		BlockState tronco = Blocks.OAK_LOG.defaultBlockState().setValue(RotatedPillarBlock.AXIS, Direction.Axis.Y);
		// despejar y allanar: la casa (x0..x0+8, z0..z0+6) y el patio (x0-1..x0+9, z0+7..z0+13)
		for (int x = x0 - 1; x <= x0 + 9; x++) {
			for (int z = z0 - 1; z <= z0 + 13; z++) {
				for (int y = y0 + 1; y <= y0 + 8; y++) {
					pon(nivel, x, y, z, aire);
				}
				for (int y = y0 + 9; y <= y0 + 30; y++) {          // las copas de los árboles: el patio, a cielo abierto
					BlockState s = nivel.getBlockState(new BlockPos(x, y, z));
					if (s.is(BlockTags.LOGS) || s.is(BlockTags.LEAVES) || s.is(Blocks.VINE)) {
						pon(nivel, x, y, z, aire);
					}
				}
				boolean casa = x >= x0 && x <= x0 + 8 && z >= z0 && z <= z0 + 6;
				pon(nivel, x, y0, z, casa ? tablon : Blocks.GRASS_BLOCK.defaultBlockState());
				for (int y = y0 - 3; y < y0; y++) {
					if (nivel.getBlockState(new BlockPos(x, y, z)).canBeReplaced()) {
						pon(nivel, x, y, z, casa ? Blocks.COBBLESTONE.defaultBlockState() : Blocks.DIRT.defaultBlockState());
					}
				}
			}
		}
		// paredes (esquinas de tronco) y techo
		for (int x = x0; x <= x0 + 8; x++) {
			for (int z = z0; z <= z0 + 6; z++) {
				boolean borde = x == x0 || x == x0 + 8 || z == z0 || z == z0 + 6;
				boolean esquina = (x == x0 || x == x0 + 8) && (z == z0 || z == z0 + 6);
				if (borde) {
					for (int y = y0 + 1; y <= y0 + 3; y++) {
						pon(nivel, x, y, z, esquina ? tronco : tablon);
					}
				}
				pon(nivel, x, y0 + 4, z, tablon);
			}
		}
		// puerta y ventanas
		BlockState puerta = Blocks.OAK_DOOR.defaultBlockState().setValue(DoorBlock.FACING, Direction.NORTH);
		pon(nivel, x0 + 4, y0 + 1, z0 + 6, puerta.setValue(DoorBlock.HALF, DoubleBlockHalf.LOWER));
		pon(nivel, x0 + 4, y0 + 2, z0 + 6, puerta.setValue(DoorBlock.HALF, DoubleBlockHalf.UPPER));
		for (int[] v : new int[][]{{x0 + 2, z0 + 6}, {x0 + 6, z0 + 6}, {x0, z0 + 3}, {x0 + 8, z0 + 3}}) {
			pon(nivel, v[0], y0 + 2, v[1], Blocks.GLASS.defaultBlockState());
		}
		// la cama doble: dos camas pegadas, con el cabecero al norte
		for (int i = 0; i < 2; i++) {
			BlockState cama = Blocks.BED.pick(i == 0 ? DyeColor.WHITE : DyeColor.LIGHT_BLUE).defaultBlockState()
				.setValue(AbstractBedBlock.FACING, Direction.NORTH);
			pon(nivel, x0 + 2 + i, y0 + 1, z0 + 2, cama.setValue(AbstractBedBlock.PART, BedPart.FOOT));
			pon(nivel, x0 + 2 + i, y0 + 1, z0 + 1, cama.setValue(AbstractBedBlock.PART, BedPart.HEAD));
		}
		// el banco: dos escalones de espaldas al norte (se sientan mirando al sur), junto a la hoguera
		BlockState escalon = Blocks.OAK_STAIRS.defaultBlockState().setValue(StairBlock.FACING, Direction.NORTH)
			.setValue(StairBlock.HALF, Half.BOTTOM);
		pon(nivel, x0 + 5, y0 + 1, z0 + 4, escalon);
		pon(nivel, x0 + 6, y0 + 1, z0 + 4, escalon);
		pon(nivel, x0 + 7, y0 + 1, z0 + 4, Blocks.CAMPFIRE.defaultBlockState().setValue(CampfireBlock.LIT, true));
		pon(nivel, x0 + 4, y0 + 3, z0 + 3, Blocks.LANTERN.defaultBlockState().setValue(LanternBlock.HANGING, true));
		pon(nivel, x0 + 1, y0 + 1, z0 + 5, Blocks.TORCH.defaultBlockState());
		for (int x = x0 + 3; x <= x0 + 7; x++) {
			pon(nivel, x, y0 + 1, z0 + 5, Blocks.CARPET.pick(DyeColor.RED).defaultBlockState());
		}
		// el patio: una mesa por bot
		for (int i = 0; i < 2; i++) {
			pon(nivel, x0 + 4 + i, y0 + 1, z0 + 9, Blocks.SPRUCE_PLANKS.defaultBlockState());
		}
		Config.Casa c = new Config.Casa();
		c.x = x0;
		c.y = y0;
		c.z = z0;
		c.mesas = new int[][]{{x0 + 4, y0 + 1, z0 + 9}, {x0 + 5, y0 + 1, z0 + 9}};
		c.patio = new double[][]{{x0 + 4.7, y0 + 1, z0 + 9 - 0.35, 0.0}, {x0 + 5.3, y0 + 1, z0 + 9 - 0.35, 0.0}};
		c.juego = new double[][]{{x0 + 4.2, y0 + 1, z0 + 11.5, -90.0}, {x0 + 4.8, y0 + 1, z0 + 11.5, 90.0}};
		c.sillas = new int[][]{{x0 + 5, y0 + 1, z0 + 4}, {x0 + 6, y0 + 1, z0 + 4}};
		c.camas = new int[][]{{x0 + 2, y0 + 1, z0 + 2}, {x0 + 3, y0 + 1, z0 + 2}};
		CerebroMod.LOG.info("Casa construida en x {}..{}, z {}..{} (suelo en y {}); patio hasta z {}", x0, x0 + 8, z0, z0 + 6, y0, z0 + 13);
		return c;
	}

	private static void pon(ServerLevel nivel, int x, int y, int z, BlockState s) {
		nivel.setBlock(new BlockPos(x, y, z), s, F);
	}

	/** La altura del suelo en (x, z): el bloque sólido más alto que no es de un árbol. */
	private static int suelo(ServerLevel nivel, int x, int z) {
		int y = nivel.getHeight(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, x, z) - 1;
		while (y > nivel.getMinY()) {
			BlockState s = nivel.getBlockState(new BlockPos(x, y, z));
			if (!s.is(BlockTags.LOGS) && !s.is(BlockTags.LEAVES) && !s.canBeReplaced()) {
				break;
			}
			if (!s.getFluidState().isEmpty()) {
				break;                                       // agua: el suelo es el agua (y se rechaza)
			}
			y--;
		}
		return y;
	}

	/** ¿Lo puso alguien?  (Lo que guarda algo, o un bloque que no sale solo en el terreno.) */
	private static boolean hecho(BlockState s) {
		if (s.isAir()) {
			return false;
		}
		if (s.hasBlockEntity()) {
			return true;
		}
		for (TagKey<Block> t : HECHOS) {
			if (s.is(t)) {
				return true;
			}
		}
		return s.is(Blocks.GLASS) || s.is(Blocks.TORCH) || s.is(Blocks.WALL_TORCH) || s.is(Blocks.LANTERN)
			|| s.is(Blocks.COBBLESTONE) || s.is(Blocks.CRAFTING_TABLE) || s.is(Blocks.BRICKS) || s.is(Blocks.FARMLAND);
	}
}
