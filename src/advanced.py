from itertools import product
from math import cos, sin, radians


def coords(tag, prefix):
    return [f"execute store result score #{prefix}{axis} qg.sys run data get entity {entity(tag,'distance=..2,limit=1')} Pos[{i}] 1"
            for i, axis in enumerate("xyz")]


fn("surface/face",
   new("marker", "surface_now"),
   f"execute positioned ^ ^ ^-0.5 run {new('marker','surface_prev')}",
   *coords("surface_now","now"), *coords("surface_prev","old"),
   "kill @e[tag=qgun.surface_now,distance=..2]", "kill @e[tag=qgun.surface_prev,distance=..2]",
   *[f"scoreboard players operation #now{a} qg.sys -= #old{a} qg.sys" for a in "xyz"],
   score("#face", "sys", -1),
   *[f"execute if score #now{axis} qg.sys matches {change} run {score('#face','sys',index)}"
     for index,(axis,change) in enumerate((("z",1),("z",-1),("x",1),("x",-1),("y",1),("y",-1)))])
fn("reflect/check",
   "function qgun:surface/face",
   "execute if score #face qg.sys matches -1 run return 0",
   "scoreboard players add #bounce qg.sys 1",
   f"execute positioned ^ ^ ^-0.5 run {new('marker','reflection')}",
   "execute positioned ^ ^ ^-0.5 run tp @e[tag=qgun.reflection,distance=..1,limit=1] ~ ~ ~ ~ ~",
   *[f"execute store result score #{axis} qg.sys run data get entity @e[tag=qgun.reflection,distance=..2,limit=1] Rotation[{i}] 100"
     for i,axis in enumerate(("yaw","pitch"))],
   score("#minus","sys",-1),
   "execute unless score #nowx qg.sys matches 0 run scoreboard players operation #yaw qg.sys *= #minus qg.sys",
   "execute unless score #nowz qg.sys matches 0 run scoreboard players operation #yaw qg.sys *= #minus qg.sys",
   "execute unless score #nowz qg.sys matches 0 run scoreboard players add #yaw qg.sys 18000",
   "execute unless score #nowy qg.sys matches 0 run scoreboard players operation #pitch qg.sys *= #minus qg.sys",
   "execute store result storage qgun:args reflect.yaw double 0.01 run scoreboard players get #yaw qg.sys",
   "execute store result storage qgun:args reflect.pitch double 0.01 run scoreboard players get #pitch qg.sys",
   "kill @e[tag=qgun.reflection,distance=..2]",
   "execute positioned ^ ^ ^-0.5 run function qgun:reflect/turn with storage qgun:args reflect")
fn("reflect/turn", "$execute rotated $(yaw) $(pitch) positioned ^ ^ ^0.25 run function qgun:ray/step")

# Cardinal walls, floors and ceilings. A linked pair belongs to one player.
# The transfer matrices use integer basis vectors, avoiding trigonometric
# rounding of mob velocity when the two portal planes differ.
ORIENTATIONS = ((180,0),(0,0),(90,0),(-90,0),(0,90),(0,-90))
WALLS = tuple(range(4))


def basis(yaw, pitch):
    y, p = radians(yaw), radians(pitch)
    return tuple(tuple(round(v) for v in col) for col in (
        (cos(y), 0, sin(y)),
        (-sin(y)*sin(p), cos(p), cos(y)*sin(p)),
        (-sin(y)*cos(p), -sin(p), cos(y)*cos(p)),
    ))


fn("portal/place",
   "function qgun:surface/face",
   "execute unless score #face qg.sys matches 0..5 run return 0",
   "execute as @a[tag=qgun.shooter,limit=1] run scoreboard players add @s qg.slot 0",
   "scoreboard players operation #portal_slot qg.sys = @a[tag=qgun.shooter,limit=1] qg.slot",
   "execute align xyz positioned ~0.5 ~0.5 ~0.5 run function qgun:portal/face")
fn("portal/face",
   *[f"execute if score #face qg.sys matches {i} rotated {yaw} {pitch} positioned ^ ^ ^0.55 if loaded ~ ~ ~ if block ~ ~ ~ #qgun:pass run function qgun:portal/install"
     for i,(yaw,pitch) in enumerate(ORIENTATIONS)])
fn("portal/install",
   "execute as @e[type=minecraft:marker,tag=qgun.portal,distance=0..] if score @s qg.owner = #owner qg.sys if score @s qg.slot = #portal_slot qg.sys run kill @s",
   new("marker","portal new_portal"),
   "tp @e[tag=qgun.new_portal,distance=..1,limit=1] ~ ~ ~ ~ ~",
   *[f"scoreboard players operation @e[tag=qgun.new_portal,distance=..1,limit=1] qg.{objective} = #{source} qg.sys"
     for objective, source in (("kind","face"),("owner","owner"),("slot","portal_slot"))],
   score("@e[tag=qgun.new_portal,distance=..1,limit=1]","age",1200),
   "tag @e[tag=qgun.new_portal,distance=..1] remove qgun.new_portal",
   "scoreboard players add @a[tag=qgun.shooter,limit=1] qg.slot 1",
   "scoreboard players operation @a[tag=qgun.shooter,limit=1] qg.slot %= #2 qg.sys")
fn("portal/tick",
   "scoreboard players remove @s qg.age 1",
   "execute if score @s qg.age matches ..0 run return run kill @s",
   "execute positioned ^ ^ ^-0.12 if block ~ ~ ~ #qgun:pass run return run kill @s",
   "execute if score @s qg.slot matches 0 run function qgun:portal/blue",
   "execute if score @s qg.slot matches 1 run function qgun:portal/orange",
   "scoreboard players operation #owner qg.sys = @s qg.owner",
   "scoreboard players operation #portal_slot qg.sys = @s qg.slot",
   "scoreboard players operation #entrance qg.sys = @s qg.kind",
   "execute as @e[type=minecraft:marker,tag=qgun.portal,distance=0..] if score @s qg.owner = #owner qg.sys unless score @s qg.slot = #portal_slot qg.sys run tag @s add qgun.exit",
   "execute if entity @e[tag=qgun.exit,distance=0..] positioned ~-0.5 ~-0.6 ~-0.5 as @e[dx=0,dy=0,dz=0,type=!minecraft:marker,type=!minecraft:block_display] unless score @s qg.gate matches 1.. unless entity @s[gamemode=spectator] run function qgun:portal/travel",
   "tag @e[tag=qgun.exit,distance=0..] remove qgun.exit")
# Count down portal lockout for mobs as well as players.
FILES["data/qgun/function/world/tick.mcfunction"] = FILES["data/qgun/function/world/tick.mcfunction"].replace(
    "as @a[distance=0..,scores={qg.gate=1..}]", "as @e[distance=0..,scores={qg.gate=1..}]")
for key, color in (("blue","0.15,0.55,1.0"),("orange","1.0,0.45,0.1")):
    points = [(x,y) for x in (-0.36,0,0.36) for y in (-0.45,0,0.45) if x or y]
    fn(f"portal/{key}", *[f"particle minecraft:dust{{color:[{color}],scale:0.8}} ^{x} ^{y} ^0.03 0 0 0 0 1" for x,y in points])
EXIT = entity("exit","distance=0..,limit=1")
fn("portal/player_motion",
   *[cmd for i,a in enumerate("xyz") for cmd in (
        f"execute store result score #sample{a} qg.sys run data get entity @s Pos[{i}] 64",
        f"execute unless score @s qg.{a} matches -2147483648..2147483647 run scoreboard players operation @s qg.{a} = #sample{a} qg.sys",
        f"scoreboard players operation @s qg.d{a} = #sample{a} qg.sys",
        f"scoreboard players operation @s qg.d{a} -= @s qg.{a}",
        f"scoreboard players operation @s qg.{a} = #sample{a} qg.sys",
        f"execute if score @s qg.d{a} matches 65.. run scoreboard players set @s qg.d{a} 0",
        f"execute if score @s qg.d{a} matches ..-65 run scoreboard players set @s qg.d{a} 0",
   )])
fn("portal/player_exit",
   *[f"execute store result storage qgun:args drift.{a} double 0.015625 run scoreboard players get #out{a} qg.sys" for a in "xyz"],
   "execute at @s run function qgun:portal/drift with storage qgun:args drift")
fn("portal/drift",
   "$execute positioned ~$(x) ~$(y) ~$(z) if loaded ~ ~ ~ if block ~ ~ ~ #qgun:pass if block ~ ~1 ~ #qgun:pass run tp @s ~ ~ ~")
fn("portal/travel",
   f"scoreboard players operation #exit qg.sys = {EXIT} qg.kind",
   f"execute at {EXIT} positioned ^ ^ ^1.25 unless loaded ~ ~ ~ run return 0",
   f"execute at {EXIT} positioned ^ ^ ^1.25 unless block ~ ~ ~ #qgun:pass run return 0",
   f"execute at {EXIT} positioned ^ ^ ^1.25 unless block ~ ~1 ~ #qgun:pass run return 0",
   score("@s","gate",15),
   *[f"execute unless entity @s[type=minecraft:player] store result score #vel{a} qg.sys run data get entity @s Motion[{i}] 1000" for i,a in enumerate("xyz")],
   *[f"execute if entity @s[type=minecraft:player] run scoreboard players operation #vel{a} qg.sys = @s qg.d{a}" for a in "xyz"],
   *[f"execute store result score #{a} qg.sys run data get entity @s Rotation[{i}] 100" for i,a in enumerate(("yaw","pitch"))],
   score("#minus","sys",-1),
   *[f"execute if score #entrance qg.sys matches {a} if score #exit qg.sys matches {b} run function qgun:portal/transfer/{a}_{b}"
     for a,b in product(range(6),repeat=2)])
for a,b in product(range(6), repeat=2):
    source = basis(*ORIENTATIONS[a])
    dest = basis(*ORIENTATIONS[b])
    matrix = [[sum(dest[k][i]*source[k][j]*(-1 if k in (0,2) else 1) for k in range(3)) for j in range(3)] for i in range(3)]
    commands = []
    for i, axis in enumerate("xyz"):
        j = next(j for j in range(3) if matrix[i][j])
        commands.append(f"scoreboard players operation #out{axis} qg.sys = #vel{'xyz'[j]} qg.sys")
        if matrix[i][j] < 0:
            commands.append(f"scoreboard players operation #out{axis} qg.sys *= #minus qg.sys")
    if a in WALLS and b in WALLS:
        delta = (ORIENTATIONS[b][0] - ORIENTATIONS[a][0] + 180 + 180) % 360 - 180
        commands.append(f"scoreboard players add #yaw qg.sys {(delta % 360)*100}")
    else:
        commands += [score("#yaw","sys",ORIENTATIONS[b][0]*100), score("#pitch","sys",ORIENTATIONS[b][1]*100)]
    fn(f"portal/transfer/{a}_{b}", *commands, "function qgun:portal/finish")
fn("portal/finish",
   *[f"execute store result storage qgun:args teleport.{a} double 0.01 run scoreboard players get #{a} qg.sys" for a in ("yaw","pitch")],
   f"execute at {EXIT} positioned ^ ^ ^1.25 run function qgun:portal/teleport with storage qgun:args teleport",
   "execute if entity @s[type=minecraft:player] run return run function qgun:portal/player_exit",
   *[f"execute store result entity @s Motion[{i}] double 0.001 run scoreboard players get #out{a} qg.sys" for i,a in enumerate("xyz")])
fn("portal/teleport", "$tp @s ~ ~ ~ $(yaw) $(pitch)")

# The physics tool lifts full cubes from a deliberately limited list. Blocks
# are turned back into terrain when they settle on an unoccupied support cube.
CUBES = ("stone","cobblestone","dirt","grass_block","oak_planks","spruce_planks",
         "birch_planks","bricks","iron_block","gold_block","diamond_block",
         "obsidian","netherrack","end_stone","white_concrete","black_concrete")
fn("physics/lift",
   "function qgun:physics/count",
   "execute if score #rigid qg.sys matches 16.. run return 0",
   "execute align xyz run function qgun:physics/select")
fn("physics/count",
   "execute store result score #rigid qg.sys if entity @e[tag=qgun.rigid,distance=..20]")
fn("physics/select",
   *[f"execute if block ~ ~ ~ minecraft:{block} run return run function qgun:physics/lift/{block}" for block in CUBES])
for block in CUBES:
    fn(f"physics/lift/{block}",
       new("block_display","rigid new_rigid",extra=f',block_state:{{id:"minecraft:{block}"}},teleport_duration:1'),
       f"execute as {entity('new_rigid','distance=..1,limit=1')} run data modify storage qgun:args rigid.id set value \"minecraft:{block}\"",
       "execute unless entity @e[tag=qgun.new_rigid,distance=..1] run return 0",
       "setblock ~ ~ ~ minecraft:air",
       f"execute as {entity('new_rigid','distance=..1,limit=1')} run function qgun:physics/init",
       "tag @e[tag=qgun.new_rigid,distance=..1] remove qgun.new_rigid")
fn("physics/init", score("@s","age",0), score("@s","dy",12),
   "execute store result score @s qg.dx run random value -7..7",
   "execute store result score @s qg.dz run random value -7..7")
fn("physics/tick",
   "scoreboard players add @s qg.age 1",
   "execute if score @s qg.age matches 14.. at @s positioned ~0.5 ~-0.15 ~0.5 unless block ~ ~ ~ #qgun:pass run return run function qgun:physics/settle",
   "execute if score @s qg.age matches 120.. run return run function qgun:physics/drop",
   "execute if score @s qg.dy matches -28.. run scoreboard players remove @s qg.dy 3",
   *[f"execute store result storage qgun:args rigid.{a} double 0.015625 run scoreboard players get @s qg.d{a}" for a in "xyz"],
   "function qgun:physics/move with storage qgun:args rigid",
   "execute if score @s qg.age matches 1 run function qgun:physics/spin")
fn("physics/move",
   "$execute positioned ~$(x) ~ ~ positioned ~0.5 ~0.35 ~0.5 unless block ~ ~ ~ #qgun:pass run scoreboard players set @s qg.dx 0",
   "$execute unless score @s qg.dx matches 0 positioned ~$(x) ~ ~ if loaded ~ ~ ~ run tp @s ~ ~ ~",
   "$execute at @s positioned ~ ~ ~$(z) positioned ~0.5 ~0.35 ~0.5 unless block ~ ~ ~ #qgun:pass run scoreboard players set @s qg.dz 0",
   "$execute at @s unless score @s qg.dz matches 0 positioned ~ ~ ~$(z) if loaded ~ ~ ~ run tp @s ~ ~ ~",
   "$execute at @s if score @s qg.dy matches ..0 positioned ~ ~$(y) ~ positioned ~0.5 ~0.01 ~0.5 unless block ~ ~ ~ #qgun:pass at @s run return run function qgun:physics/settle",
   "$execute at @s positioned ~ ~$(y) ~ if loaded ~ ~ ~ positioned ~0.5 ~0.01 ~0.5 if block ~ ~ ~ #qgun:pass run tp @s ~-0.5 ~-0.01 ~-0.5")
fn("physics/spin",
   "data merge entity @s {interpolation_duration:8,start_interpolation:0,transformation:{translation:[0.5f,0.0f,0.0f],scale:[1.0f,1.0f,1.0f],left_rotation:[0.1825742f,0.3651484f,0.5477226f,0.7302967f],right_rotation:[0.0f,0.0f,0.0f,1.0f]}}")
fn("physics/read",
   "data remove storage qgun:args rigid.id",
   "data modify storage qgun:args rigid.id set from entity @s block_state.id",
   "execute unless data storage qgun:args rigid.id run data modify storage qgun:args rigid.id set from entity @s block_state")
fn("physics/settle",
   "function qgun:physics/read",
   "execute positioned ~0.5 ~0.06 ~0.5 align xyz unless block ~ ~ ~ #minecraft:air run return run function qgun:physics/drop",
   "execute positioned ~0.5 ~0.06 ~0.5 align xyz run function qgun:physics/place with storage qgun:args rigid")
fn("physics/place", "$execute if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #qgun:pass run setblock ~ ~ ~ $(id)",
   "$execute if block ~ ~ ~ $(id) run kill @s")
fn("physics/drop", "function qgun:physics/read", "function qgun:physics/item with storage qgun:args rigid")
fn("physics/item", "$summon minecraft:item ~ ~ ~ {Item:{id:\"$(id)\",count:1}}", "kill @s")


