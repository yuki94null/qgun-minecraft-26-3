scoreboard players remove @s qg.age 1
execute if score @s qg.age matches ..0 run return run kill @s
particle minecraft:reverse_portal ~ ~ ~ 0.55 0.55 0.55 0.1 25
scoreboard players operation #owner qg.sys = @s qg.owner
tag @s add qgun.center
execute as @e[distance=..6,type=!minecraft:player,type=!minecraft:marker,type=!minecraft:block_display,tag=!qgun.projectile] unless score @s qg.id = #owner qg.sys at @s run function qgun:field/pull
tag @s remove qgun.center
