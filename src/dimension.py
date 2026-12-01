# The display is a sampled 5-by-5 slice of real block states from the configured
# loaded destination. Tile entities are reused for the lifetime of the window.
PALETTE = CUBES + ("sand","red_sand","gravel","deepslate","bedrock","water","lava",
                   "glowstone","basalt","blackstone","soul_sand","crimson_nylium",
                   "warped_nylium","oak_leaves","spruce_leaves","snow_block","ice",
                   "blue_ice","stone_bricks","purpur_block","end_stone_bricks",
                   "orange_terracotta","magma_block","smooth_quartz")
VIEW_DEST = (("overworld","the_nether"),("the_nether","overworld"),("the_end","overworld"))
WINDOW = entity("current_window","distance=0..,limit=1")
fn("dimension/set_source",
   *[f"execute at @s if dimension minecraft:{d} anchored eyes positioned ^ ^ ^ anchored feet run function qgun:dimension/source/{d}"
     for d in DIMENSIONS])
for d in DIMENSIONS:
    SOURCE = entity("source_sample","distance=..1,limit=1")
    fn(f"dimension/source/{d}",
       new("marker","source_sample"),
       "data modify storage qgun:args origins." + d + " set value {x:0,y:64,z:0}",
       *[f"execute store result storage qgun:args origins.{d}.{a} int 1 run data get entity {SOURCE} Pos[{i}] 1" for i,a in enumerate("xyz")],
       f"kill {SOURCE}", 'tellraw @s {text:"ディメンションガンの観測先を設定しました。"}')
fn("dimension/open",
   "execute as @e[tag=qgun.window,distance=0..] if score @s qg.owner = #owner qg.sys at @s run function qgun:dimension/close",
   new("marker","window new_window"),
   "execute as @e[tag=qgun.new_window,distance=..1,limit=1] run function qgun:input/id",
   "scoreboard players operation @e[tag=qgun.new_window,distance=..1,limit=1] qg.owner = #owner qg.sys",
   score("@e[tag=qgun.new_window,distance=..1,limit=1]","age",160),
   "tp @e[tag=qgun.new_window,distance=..1,limit=1] ~ ~ ~ ~ 0",
   "execute as @e[tag=qgun.new_window,distance=..1,limit=1] at @s run function qgun:dimension/build",
   "tag @e[tag=qgun.new_window,distance=..1] remove qgun.new_window")
GRID = [(x,y) for y in range(-2,3) for x in range(-2,3)]
fn("dimension/build",
   "scoreboard players operation #window qg.sys = @s qg.id",
   *[f"execute positioned ^{x*0.3-0.15:.2f} ^{y*0.3-0.15:.2f} ^0 run function qgun:dimension/tile/{i}"
     for i,(x,y) in enumerate(GRID)],
   "function qgun:dimension/refresh")
for i,(x,y) in enumerate(GRID):
    fn(f"dimension/tile/{i}",
       new("block_display","view_tile tile_new",
           extra=',block_state:{id:"minecraft:tinted_glass"},transformation:{translation:[0.0f,0.0f,0.0f],left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],scale:[0.29f,0.29f,0.11f]}'),
       "tp @e[tag=qgun.tile_new,distance=..1,limit=1] ~ ~ ~ ~ 0",
       "scoreboard players operation @e[tag=qgun.tile_new,distance=..1,limit=1] qg.owner = #window qg.sys",
       score("@e[tag=qgun.tile_new,distance=..1,limit=1]","slot",i),
       "tag @e[tag=qgun.tile_new,distance=..1] remove qgun.tile_new")
fn("dimension/close",
   "scoreboard players operation #window qg.sys = @s qg.id",
   "execute as @e[tag=qgun.view_tile,distance=..3] if score @s qg.owner = #window qg.sys run kill @s",
   "kill @s")
fn("dimension/tick",
   "scoreboard players remove @s qg.age 1",
   "execute if score @s qg.age matches ..0 run return run function qgun:dimension/close",
   "particle minecraft:reverse_portal ~ ~ ~ 0.42 0.42 0.42 0.01 5",
   *[f"execute if score @s qg.age matches {i} run function qgun:dimension/refresh" for i in range(10,160,10)])
fn("dimension/refresh",
   "scoreboard players operation #window qg.sys = @s qg.id",
   "tag @s add qgun.current_window",
   *[f"execute if dimension minecraft:{here} run function qgun:dimension/refresh/{there}" for here,there in VIEW_DEST],
   "tag @s remove qgun.current_window")
for d in DIMENSIONS:
    fn(f"dimension/refresh/{d}",
       f"execute unless data storage qgun:args origins.{d} run data modify storage qgun:args origins.{d} set value {{x:0,y:64,z:0}}",
       f"function qgun:dimension/origin/{d} with storage qgun:args origins.{d}")
    fn(f"dimension/origin/{d}",
       *[f"$execute in minecraft:{d} positioned $(x) $(y) $(z) positioned ~{x} ~{y} ~ run function qgun:dimension/sample/{i}"
         for i,(x,y) in enumerate(GRID)])
for i in range(len(GRID)):
    fn(f"dimension/sample/{i}",
       "function qgun:dimension/read",
       f"execute in minecraft:overworld at {WINDOW} as @e[tag=qgun.view_tile,distance=..3,scores={{qg.slot={i}}}] if score @s qg.owner = #window qg.sys run function qgun:dimension/update with storage qgun:args sample",
       f"execute in minecraft:the_nether at {WINDOW} as @e[tag=qgun.view_tile,distance=..3,scores={{qg.slot={i}}}] if score @s qg.owner = #window qg.sys run function qgun:dimension/update with storage qgun:args sample",
       f"execute in minecraft:the_end at {WINDOW} as @e[tag=qgun.view_tile,distance=..3,scores={{qg.slot={i}}}] if score @s qg.owner = #window qg.sys run function qgun:dimension/update with storage qgun:args sample")
fn("dimension/read",
   'data modify storage qgun:args sample set value {id:"minecraft:tinted_glass"}',
   "execute unless loaded ~ ~ ~ run return 0",
   'execute if block ~ ~ ~ #minecraft:air run return run data modify storage qgun:args sample.id set value "minecraft:air"',
   *[f'execute if block ~ ~ ~ minecraft:{b} run return run data modify storage qgun:args sample.id set value "minecraft:{b}"' for b in PALETTE])
fn("dimension/update", "$data merge entity @s {block_state:{id:\"$(id)\"}}")

