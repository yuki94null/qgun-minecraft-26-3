import net.minecraft.SharedConstants;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Holder;
import java.util.function.Consumer;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.gametest.framework.GameTestMainUtil;
import net.minecraft.resources.Identifier;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.stats.Stats;
import net.minecraft.world.entity.EntityTypes;
import net.minecraft.world.entity.monster.zombie.Zombie;
import net.minecraft.world.item.Items;

import net.minecraft.world.phys.Vec2;
import net.minecraft.world.phys.Vec3;

public class QGunTest {
    public static void main(String[] args) throws Exception {
        SharedConstants.tryDetectVersion();
        GameTestMainUtil.runGameTestServer(args, ignored -> installTestCallback());
    }

    // The vanilla runner registers its built-in callbacks during bootstrap.
    // Replace only the always_pass callback in this isolated verification JVM.
    private static void installTestCallback() {
        try {
            var holder = BuiltInRegistries.TEST_FUNCTION.get(Identifier.parse("minecraft:always_pass")).orElseThrow();
            var bindValue = Holder.Reference.class.getDeclaredMethod("bindValue", Object.class);
            bindValue.setAccessible(true);
            bindValue.invoke(holder, (Consumer<GameTestHelper>) QGunTest::smoke);
        } catch (ReflectiveOperationException e) {
            throw new IllegalStateException("Could not install GameTest callback", e);
        }
    }

    private static void run(GameTestHelper test, CommandSourceStack source, String command) {
        test.getLevel().getServer().getCommands().performPrefixedCommand(source, command);
    }

    private static void require(GameTestHelper test, boolean condition, String error) {
        if (!condition) throw test.assertionException(error);
    }

    private static void smoke(GameTestHelper test) {
        ServerPlayer player = test.makeMockServerPlayerInLevel();
        BlockPos fixture = test.absolutePos(new BlockPos(0, 2, 0));
        BlockPos origin = new BlockPos((fixture.getX() & ~15) + 4, fixture.getY(), (fixture.getZ() & ~15) + 3);
        Vec3 position = Vec3.atBottomCenterOf(origin);
        player.setPos(position);
        CommandSourceStack source = test.getLevel().getServer().createCommandSourceStack().withEntity(player).withPosition(position).withRotation(new Vec2(0, 0));
        run(test, source, "function qgun:give/handgun");
        require(test, player.getMainHandItem().is(Items.CARROT_ON_A_STICK), "give/handgun did not equip the mock player");
        run(test, source, "fill ~-4 ~-1 ~-1 ~5 ~4 ~12 minecraft:air");
        Zombie target = test.spawn(EntityTypes.ZOMBIE, new BlockPos(0, 2, 0));
        target.setNoAi(true);
        target.setNoGravity(true);
        target.setPos(position.add(0, 0, 4));
        float initial = target.getHealth();
        player.getMainHandItem().use(test.getLevel(), player, net.minecraft.world.InteractionHand.MAIN_HAND);
        run(test, source, "function qgun:input/player");
        require(test, target.getHealth() <= initial - 6, "Handgun did not damage target through input/player: " + target.getHealth());

        run(test, source, "scoreboard players set @s qg.held 0");
        run(test, source, "scoreboard players set @s qg.cd 0");
        target.setHealth(initial);
        run(test, source, "setblock ~ ~1 ~2 minecraft:stone");
        run(test, source, "scoreboard players add @s qg.click 1");
        run(test, source, "function qgun:input/player");
        require(test, target.getHealth() == initial, "A stone wall did not stop the handgun");
        run(test, source, "tag @s add qgun.shooter");
        run(test, source, "function qgun:fire/rail");
        require(test, target.getHealth() <= initial - 16, "Railgun did not hit through the wall: " + target.getHealth());
        run(test, source, "setblock ~ ~1 ~2 minecraft:air");
        run(test, source, "function qgun:fire/crossbow");
        var arrows = test.getLevel().getEntities(EntityTypes.ARROW, a -> a.position().distanceTo(position) < 10);
        require(test, arrows.size() == 1 && arrows.getFirst().getDeltaMovement().z > 2.5, "Crossbow did not spawn an arrow moving forward");

        run(test, source, "setblock ~ ~1 ~2 minecraft:stone");
        run(test, source, "function qgun:fire/physics");
        require(test, test.getLevel().getBlockState(origin.offset(0,1,2)).isAir(), "Physics gun did not pick up stone");
        var displays = test.getLevel().getEntities(EntityTypes.BLOCK_DISPLAY, e -> e.entityTags().contains("qgun.rigid"));
        require(test, displays.size() == 1, "Physics gun did not create a block display");
        run(test, source, "fill ~-2 ~-1 ~-1 ~2 ~-1 ~10 minecraft:stone");
        for (int i = 0; i < 30; i++) {
            run(test, source, "execute as @e[tag=qgun.rigid] at @s run function qgun:physics/tick");
        }
        require(test, displays.getFirst().isRemoved(), "Rigid block did not settle");
        boolean landed = BlockPos.betweenClosedStream(origin.offset(-2,0,0), origin.offset(2,0,5))
            .anyMatch(pos -> test.getLevel().getBlockState(pos).is(net.minecraft.world.level.block.Blocks.STONE));
        require(test, landed, "Rigid block did not become an actual block after landing");
        run(test, source, "fill ~-2 ~ ~ ~2 ~ ~5 minecraft:air");

        run(test, source, "setblock ~ ~1 ~2 minecraft:stone");
        run(test, source, "function qgun:fire/portal");
        run(test, source.withRotation(new Vec2(0, -90)), "setblock ~2 ~1 ~ minecraft:stone");
        run(test, source.withRotation(new Vec2(0, -90)), "function qgun:fire/portal");
        require(test, test.getLevel().getEntities(EntityTypes.MARKER, e -> e.entityTags().contains("qgun.portal")).size() == 2,
                "Portal gun did not create a linked pair");
        var entrance = test.getLevel().getEntities(EntityTypes.MARKER, e -> e.entityTags().contains("qgun.portal"))
            .stream().max(java.util.Comparator.comparingDouble(e -> e.getZ())).orElseThrow();
        Zombie traveler = mob(test, entrance.position().add(0,-0.5,0));
        run(test, source.withEntity(entrance).withPosition(entrance.position()).withRotation(new Vec2(entrance.getXRot(), entrance.getYRot())), "function qgun:portal/tick");
        require(test, traveler.getZ() < position.z + 0.6 && score(test, traveler, "gate") == 15, "The linked portal did not transfer the mob");
        traveler.discard();

        run(test, source, "execute in minecraft:the_nether run forceload add 0 0");
        run(test, source, "tag @s remove qgun.shooter");
        exerciseWeapons(test, source, player, position, target);
        test.runAfterDelay(20, () -> {
            var nether = test.getLevel().getServer().getLevel(net.minecraft.world.level.Level.NETHER);
            var sample = new BlockPos(0,64,0);
            nether.setBlockAndUpdate(sample, net.minecraft.world.level.block.Blocks.GOLD_BLOCK.defaultBlockState());
            run(test, source, "setblock ~ ~1 ~2 minecraft:stone");
            run(test, source, "tag @s add qgun.shooter");
            run(test, source, "function qgun:fire/dimension");
            run(test, source, "tag @s remove qgun.shooter");
            require(test, test.getLevel().getEntities(EntityTypes.BLOCK_DISPLAY, e -> e.entityTags().contains("qgun.view_tile")).size() == 25,
                    "Dimension gun did not create 25 viewing tiles");
            run(test, source, "execute if data entity @e[tag=qgun.view_tile,scores={qg.slot=12},limit=1] {block_state:\"minecraft:gold_block\"} run scoreboard players set @s qg.warm 2");
            require(test, score(test, player, "warm") == 2, "The viewing window did not display a block read from the Nether");
            test.succeed();
        });
    }
    private static int score(GameTestHelper test, net.minecraft.world.entity.Entity entity, String name) {
        var board = test.getLevel().getScoreboard();
        var value = board.getPlayerScoreInfo(entity, board.getObjective("qg." + name));
        return value == null ? 0 : value.value();
    }

    private static Zombie mob(GameTestHelper test, Vec3 position) {
        Zombie zombie = test.spawn(EntityTypes.ZOMBIE, new BlockPos(0, 2, 0));
        zombie.setNoAi(true);
        zombie.setNoGravity(true);
        zombie.setPos(position);
        return zombie;
    }

    private static void resetShot(GameTestHelper test, CommandSourceStack source, Zombie target) {
        target.setHealth(target.getMaxHealth());
        run(test, source, "scoreboard players set @s qg.cd 0");
        run(test, source, "scoreboard players set @s qg.held 0");
    }

    private static void select(GameTestHelper test, CommandSourceStack source, ServerPlayer player, String weapon) {
        player.setItemInHand(net.minecraft.world.InteractionHand.MAIN_HAND, Items.AIR.getDefaultInstance());
        run(test, source, "function qgun:give/" + weapon);
        require(test, player.getMainHandItem().is(Items.CARROT_ON_A_STICK), "Could not equip " + weapon);
    }

    private static void click(GameTestHelper test, CommandSourceStack source, ServerPlayer player) {
        player.getMainHandItem().use(test.getLevel(), player, net.minecraft.world.InteractionHand.MAIN_HAND);
        run(test, source, "function qgun:input/player");
    }

    private static void exerciseWeapons(GameTestHelper test, CommandSourceStack source, ServerPlayer player,
                                        Vec3 position, Zombie target) {
        run(test, source, "setblock ~ ~1 ~2 minecraft:air");
        run(test, source, "setblock ~2 ~1 ~ minecraft:air");
        run(test, source, "kill @e[type=marker,tag=qgun.portal]");
        run(test, source, "kill @e[type=arrow,distance=..10]");
        target.getAttribute(net.minecraft.world.entity.ai.attributes.Attributes.MAX_HEALTH).setBaseValue(80);
        float health = target.getMaxHealth();

        select(test, source, player, "shotgun");
        resetShot(test, source, target);
        target.setPos(position.add(0, 0, 1.8));
        click(test, source, player);
        require(test, target.getHealth() < health - 5, "Shotgun pellets did not damage the close target");

        select(test, source, player, "smg");
        resetShot(test, source, target);
        click(test, source, player);
        float first = target.getHealth();
        for (int i = 0; i < 3; i++) run(test, source, "function qgun:input/player");
        require(test, first < health && target.getHealth() < first, "SMG did not fire again during its hold window");

        select(test, source, player, "assault");
        resetShot(test, source, target);
        run(test, source, "function qgun:input/player");
        run(test, source, "scoreboard players set @s qg.control 1");
        run(test, source, "function qgun:input/player");
        require(test, score(test, player, "mode") == 1, "Assault rifle did not enter burst mode");
        click(test, source, player);
        require(test, score(test, player, "burst") == 2 && target.getHealth() < health, "Burst did not fire its first shot");
        for (int i = 0; i < 8; i++) run(test, source, "function qgun:input/player");
        require(test, score(test, player, "burst") == 0, "Burst did not finish");
        run(test, source, "scoreboard players set @s qg.control 1");
        run(test, source, "function qgun:input/player");
        require(test, score(test, player, "mode") == 2, "Assault rifle did not enter full-auto mode");

        select(test, source, player, "revolver");
        resetShot(test, source, target);
        click(test, source, player);
        require(test, score(test, player, "c0") == 0 && score(test, player, "c1") == 1 && score(test, player, "chamber") == 1,
                "Revolver did not consume exactly one chamber");
        run(test, source, "scoreboard players set @s qg.control 2");
        run(test, source, "function qgun:input/player");
        require(test, score(test, player, "c0") == 1 && score(test, player, "chamber") == 0, "Revolver reload failed");

        run(test, source, "tag @s add qgun.shooter");
        target.setPos(position.add(0, 0, 4.5));
        Zombie second = mob(test, position.add(2.25, 0, 4.5));
        resetShot(test, source, target);
        run(test, source, "function qgun:fire/chain");
        require(test, target.getHealth() < health && second.getHealth() < second.getMaxHealth(), "Chain did not propagate");

        resetShot(test, source, target);
        run(test, source, "function qgun:fire/flame");
        require(test, score(test, target, "burn") == 50, "Flame did not set damage-over-time state");
        run(test, source, "execute as @e[type=zombie,distance=..10] at @s run function qgun:world/burn");
        for (int i = 0; i < 9; i++) run(test, source, "execute as @e[type=zombie,distance=..10] at @s run function qgun:world/burn");
        require(test, target.getHealth() < health, "Flame damage over time did not apply");

        run(test, source, "function qgun:fire/water");
        run(test, source, "execute as @e[tag=qgun.water,distance=..12] at @s run function qgun:water/tick");
        require(test, score(test, target, "burn") == 0, "Water did not remove the burn state");

        second.discard();
        target.setPos(position.add(1,0,4.5));
        target.setHealth(12);
        run(test, source, "execute as @e[type=zombie,distance=..10,limit=1] at @s run function qgun:history/save1");
        run(test, source, "scoreboard players set #time qg.sys 5");
        target.setPos(position.add(0,0,4.5));
        target.setHealth(4);
        run(test, source, "function qgun:fire/rewind");
        require(test, target.getHealth() == 12 && Math.abs(target.getX() - position.x - 1) < 0.05, "Rollback did not restore the mob snapshot");

        target.discard();
        run(test, source, "setblock ~ ~1 ~3 minecraft:stone");
        run(test, source, "function qgun:fire/laser");
        run(test, source, "execute if score #bounce qg.sys matches 1.. run scoreboard players set @s qg.warm 1");
        require(test, score(test, player, "warm") == 1, "Laser did not reflect from a wall");
        run(test, source, "setblock ~ ~1 ~3 minecraft:air");

        run(test, source, "function qgun:fire/sniper");
        var sniper = test.getLevel().getEntities(EntityTypes.MARKER, e -> e.entityTags().contains("qgun.projectile")).getFirst();
        int initialDy = score(test, sniper, "dy");
        run(test, source, "execute as @e[tag=qgun.projectile] at @s run function qgun:projectile/tick");
        require(test, score(test, sniper, "dy") == initialDy - 2 && sniper.getZ() > position.z + 1,
                "Sniper projectile did not advance and drop");
        sniper.discard();

        run(test, source, "function qgun:fire/rocket");
        var rocket = test.getLevel().getEntities(EntityTypes.MARKER, e -> e.entityTags().contains("qgun.projectile")).getFirst();
        int initialDz = score(test, rocket, "dz");
        run(test, source, "execute as @e[tag=qgun.projectile] at @s run function qgun:projectile/tick");
        require(test, score(test, rocket, "dz") > initialDz, "Rocket did not accelerate");
        run(test, source, "setblock ~ ~1 ~2 minecraft:stone");
        Zombie blastTarget = mob(test, position.add(1.5,0,2.0));
        for (int i = 0; i < 5; i++) run(test, source, "execute as @e[tag=qgun.projectile] at @s run function qgun:projectile/tick");
        require(test, rocket.isRemoved() && blastTarget.getHealth() < blastTarget.getMaxHealth(), "Rocket impact did not create blast damage");
        blastTarget.discard();
        run(test, source, "setblock ~ ~1 ~2 minecraft:air");

        Zombie homingTarget = mob(test, position.add(3,0,3));
        run(test, source, "function qgun:fire/homing");
        var seeker = test.getLevel().getEntities(EntityTypes.MARKER, e -> e.entityTags().contains("qgun.projectile")).getFirst();
        run(test, source, "execute as @e[tag=qgun.projectile] at @s run function qgun:projectile/tick");
        require(test, seeker.getX() > position.x + 0.3, "Homing projectile did not turn toward the off-axis target");
        seeker.discard();
        homingTarget.discard();

        run(test, source, "fill ~-2 ~-1 ~-1 ~2 ~-1 ~10 minecraft:stone");
        Zombie grenadeTarget = mob(test, position.add(1.5,0,3));
        run(test, source.withRotation(new Vec2(18,0)), "function qgun:fire/grenade");
        var grenade = test.getLevel().getEntities(EntityTypes.MARKER, e -> e.entityTags().contains("qgun.projectile")).getFirst();
        boolean bounced = false;
        for (int i = 0; i < 25 && !bounced && !grenade.isRemoved(); i++) {
            run(test, source, "execute as @e[tag=qgun.projectile] at @s run function qgun:projectile/tick");
            bounced |= score(test, grenade, "dy") > 0;
        }
        require(test, bounced && !grenade.isRemoved(), "Grenade did not bounce before its timer ended");
        grenadeTarget.setPos(grenade.position().add(0.7,0,0));
        run(test, source, "scoreboard players set @e[tag=qgun.projectile] qg.age 1");
        run(test, source, "execute as @e[tag=qgun.projectile] at @s run function qgun:projectile/tick");
        require(test, grenade.isRemoved() && grenadeTarget.getHealth() < grenadeTarget.getMaxHealth(), "Grenade fuse did not cause an explosion");
        grenadeTarget.discard();

        Zombie pulled = mob(test, position.add(0,0,3));
        run(test, source, "function qgun:fire/black_hole");
        for (int i = 0; i < 20; i++) run(test, source, "execute as @e[tag=qgun.hole] at @s run function qgun:field/tick");
        require(test, !pulled.isAlive(), "Black hole did not consume the pulled mob");
        run(test, source, "tag @s remove qgun.shooter");
    }

}









