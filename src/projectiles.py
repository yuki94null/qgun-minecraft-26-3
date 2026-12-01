# Projectile coordinates are quantized at 64 units/block. This covers the world border
# within a signed scoreboard integer and preserves fractional velocity per step.
SCALE = 64
PROJECT = "@e[type=minecraft:marker,tag=qgun.projectile,distance=0..]"
fn("world/tick",
   "execute as @a[distance=0..,scores={qg.gate=1..}] run scoreboard players remove @s qg.gate 1",
   "execute as @e[distance=0..,scores={qg.burn=1..}] at @s run function qgun:world/burn",
   f"execute as {PROJECT} at @s run function qgun:projectile/tick",
   "execute as @e[type=minecraft:marker,tag=qgun.hole,distance=0..] at @s run function qgun:field/tick",
   "execute as @e[type=minecraft:marker,tag=qgun.water,distance=0..] at @s run function qgun:water/tick",
   "execute as @e[type=minecraft:marker,tag=qgun.portal,distance=0..] at @s run function qgun:portal/tick",
   "execute as @e[type=minecraft:marker,tag=qgun.window,distance=0..] at @s run function qgun:dimension/tick",
   "execute as @e[type=minecraft:block_display,tag=qgun.rigid,distance=0..] at @s run function qgun:physics/tick",
   "execute if score #time qg.sys matches 0 run function qgun:history/snapshot",
   "execute if score #time qg.sys matches 20 run function qgun:history/snapshot",
   "execute if score #time qg.sys matches 40 run function qgun:history/snapshot")
js("data/qgun/damage_type/shot.json", {"message_id":"arrow","scaling":"never","exhaustion":0.1})
js("data/minecraft/tags/damage_type/is_projectile.json", {"values":["qgun:shot"]})
js("data/qgun/damage_type/flame.json", {"message_id":"onFire","scaling":"never","exhaustion":0.0})
js("data/minecraft/tags/damage_type/is_fire.json", {"values":["qgun:flame"]})
js("data/minecraft/tags/damage_type/bypasses_cooldown.json", {"values":["qgun:shot","qgun:flame"]})
fn("world/burn", "scoreboard players remove @s qg.burn 1",
   "particle minecraft:small_flame ~ ~0.7 ~ 0.2 0.4 0.2 0.01 2",
   "execute if score @s qg.pulse matches 1.. run scoreboard players remove @s qg.pulse 1",
   "execute unless score @s qg.pulse matches 1.. run function qgun:world/burn_pulse")
fn("world/burn_pulse", score("@s", "pulse", 10), "damage @s 2 qgun:flame")
for kind, key, speed, life, cooldown in (
    (2,"sniper",2.5,50,25), (3,"crossbow",2.7,80,17), (8,"grenade",0.875,70,35),
    (9,"rocket",0.5,65,35), (12,"homing",0.875,80,29),
):
    fn(f"fire/{key}", score("@s", "cd", cooldown),
       score("#projectile", "sys", kind), score("#life", "sys", life),
       "playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 0.8 0.9",
       f"execute anchored eyes positioned ^ ^ ^0.55 anchored feet run function qgun:projectile/spawn_{key}")
    fn(f"projectile/spawn_{key}", new("marker","new_projectile"),
       f"tp {entity('new_projectile','distance=..1,limit=1')} ~ ~ ~ ~ ~",
       f"execute positioned ^ ^ ^{speed} run {new('marker','velocity_sample')}",
       f"execute as {entity('new_projectile','distance=..1,limit=1')} at @s run function qgun:projectile/init")
fn("projectile/init",
   "tag @s remove qgun.new_projectile",
   "tag @s add qgun.projectile",
   "scoreboard players operation @s qg.kind = #projectile qg.sys",
   "scoreboard players operation @s qg.age = #life qg.sys",
   "scoreboard players operation @s qg.owner = #owner qg.sys",
   "function qgun:projectile/vector",
   "execute if score @s qg.kind matches 3 run function qgun:projectile/arrow")
fn("projectile/vector",
   *[cmd for i, axis in enumerate("xyz") for cmd in (
       f"execute store result score @s qg.{axis} run data get entity @s Pos[{i}] {SCALE}",
       f"execute store result score @s qg.d{axis} run data get entity {entity('velocity_sample','distance=..5,limit=1')} Pos[{i}] {SCALE}",
       f"scoreboard players operation @s qg.d{axis} -= @s qg.{axis}",
   )],
   f"kill {entity('velocity_sample','distance=..5')}")
fn("projectile/arrow",
   new("arrow", "new_arrow", extra=',pickup:0b,damage:4.0d'),
   *[f"execute store result entity {entity('new_arrow','distance=..1,limit=1')} Motion[{i}] double {1/SCALE} run scoreboard players get @s qg.d{axis}" for i,axis in enumerate("xyz")],
   f"data modify entity {entity('new_arrow','distance=..1,limit=1')} Owner set from entity @a[tag=qgun.shooter,limit=1] UUID",
   "tag @e[tag=qgun.new_arrow,distance=..1] remove qgun.new_arrow",
   "kill @s")
fn("projectile/tick",
   "scoreboard players remove @s qg.age 1",
   "execute unless score @s qg.age matches 1.. run return run function qgun:projectile/expire",
   "execute if score @s qg.kind matches 2 run scoreboard players remove @s qg.dy 2",
   "execute if score @s qg.kind matches 8 run scoreboard players remove @s qg.dy 4",
   "execute if score @s qg.kind matches 9 run function qgun:projectile/accelerate",
   "scoreboard players operation #owner qg.sys = @s qg.owner",
   "execute if score @s qg.kind matches 12 run function qgun:projectile/home",
   score("@s","n",8),
   "function qgun:projectile/substep")
fn("projectile/accelerate",
   *[cmd for a in "xyz" for cmd in (
       f"scoreboard players operation @s qg.d{a} *= #105 qg.sys",
       f"scoreboard players operation @s qg.d{a} /= #100 qg.sys",
       f"execute if score @s qg.d{a} matches 160.. run scoreboard players set @s qg.d{a} 160",
       f"execute if score @s qg.d{a} matches ..-160 run scoreboard players set @s qg.d{a} -160",
   )])
fn("projectile/home",
   "tag @e[tag=qgun.homing_target,distance=0..] remove qgun.homing_target",
   "execute as @e[distance=0.1..18,tag=!qgun.projectile] if data entity @s HurtTime unless entity @s[gamemode=spectator] unless score @s qg.id = #owner qg.sys run tag @s add qgun.homing_target",
   "execute if entity @e[tag=qgun.homing_target,distance=..18] facing entity @e[tag=qgun.homing_target,distance=..18,sort=nearest,limit=1] eyes positioned ^ ^ ^0.9 run summon minecraft:marker ~ ~ ~ {Tags:[\"qgun.velocity_sample\"]}",
   "execute if entity @e[tag=qgun.velocity_sample,distance=..2] run function qgun:projectile/vector",
   "tag @e[tag=qgun.homing_target,distance=0..] remove qgun.homing_target")
fn("projectile/substep",
   "scoreboard players operation #owner qg.sys = @s qg.owner",
   *[f"execute store result storage qgun:args move.{a} double {1/(8*SCALE)} run scoreboard players get @s qg.d{a}" for a in "xyz"],
   "function qgun:projectile/move with storage qgun:args move")
fn("projectile/move",
   "$execute positioned ~$(x) ~$(y) ~$(z) unless loaded ~ ~ ~ run return run kill @s",
   "$execute positioned ~$(x) ~$(y) ~$(z) unless block ~ ~ ~ #qgun:pass run return run function qgun:projectile/impact",
   "$tp @s ~$(x) ~$(y) ~$(z)",
   "execute at @s run function qgun:projectile/advance")
fn("projectile/advance",
   "particle minecraft:crit ~ ~ ~ 0 0 0 0 1",
   "execute if score @s qg.kind matches 8 run return run function qgun:projectile/next",
   "tag @e[tag=qgun.impact,distance=0..] remove qgun.impact",
   f"execute positioned ~-0.38 ~-0.38 ~-0.38 as {HITBOX.replace('tag=!qgun.ray_seen,','')} if data entity @s HurtTime unless entity @s[gamemode=spectator] unless score @s qg.id = #owner qg.sys run tag @s add qgun.impact",
   "execute if entity @e[tag=qgun.impact,distance=..3] run return run function qgun:projectile/contact",
   "function qgun:projectile/next")
fn("projectile/next",
   "scoreboard players remove @s qg.n 1",
   "execute if score @s qg.n matches 1.. run function qgun:projectile/substep")
fn("projectile/contact",
   "execute if score @s qg.kind matches 2 as @e[tag=qgun.impact,distance=..3] run damage @s 16 qgun:shot",
   "execute if score @s qg.kind matches 12 as @e[tag=qgun.impact,distance=..3] run damage @s 11 qgun:shot",
   "tag @e[tag=qgun.impact,distance=..3] remove qgun.impact",
   "function qgun:projectile/impact")
fn("projectile/impact",
   "execute if score @s qg.kind matches 8 run return run function qgun:projectile/bounce with storage qgun:args move",
   "execute if score @s qg.kind matches 9 run function qgun:projectile/blast",
   "kill @s")
fn("projectile/bounce",
   score("#minus","sys",-1),
   "$execute positioned ~ ~$(y) ~ unless block ~ ~ ~ #qgun:pass run scoreboard players operation @s qg.dy *= #minus qg.sys",
   "$execute positioned ~$(x) ~ ~ unless block ~ ~ ~ #qgun:pass run scoreboard players operation @s qg.dx *= #minus qg.sys",
   "$execute positioned ~ ~ ~$(z) unless block ~ ~ ~ #qgun:pass run scoreboard players operation @s qg.dz *= #minus qg.sys",
   *[f"scoreboard players operation @s qg.d{a} /= #2 qg.sys" for a in "xyz"],
   "particle minecraft:poof ~ ~ ~ 0.12 0.12 0.12 0 3")
fn("projectile/expire",
   "execute if score @s qg.kind matches 8 run function qgun:projectile/blast",
   "kill @s")
fn("projectile/blast",
   "particle minecraft:explosion_emitter ~ ~ ~ 0 0 0 0 1",
   "playsound minecraft:entity.generic.explode player @a[distance=..48] ~ ~ ~ 1 1",
   "execute as @e[distance=..2.5] if data entity @s HurtTime run damage @s 13 minecraft:explosion",
   "execute as @e[distance=2.51..5] if data entity @s HurtTime run damage @s 6 minecraft:explosion")


