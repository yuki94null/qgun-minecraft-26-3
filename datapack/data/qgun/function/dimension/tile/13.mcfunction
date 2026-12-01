summon minecraft:block_display ~ ~ ~ {Tags:["qgun.view_tile","qgun.tile_new"],block_state:{id:"minecraft:tinted_glass"},transformation:{translation:[0.0f,0.0f,0.0f],left_rotation:[0.0f,0.0f,0.0f,1.0f],right_rotation:[0.0f,0.0f,0.0f,1.0f],scale:[0.29f,0.29f,0.11f]}}
tp @e[tag=qgun.tile_new,distance=..1,limit=1] ~ ~ ~ ~ 0
scoreboard players operation @e[tag=qgun.tile_new,distance=..1,limit=1] qg.owner = #window qg.sys
scoreboard players set @e[tag=qgun.tile_new,distance=..1,limit=1] qg.slot 13
tag @e[tag=qgun.tile_new,distance=..1] remove qgun.tile_new
