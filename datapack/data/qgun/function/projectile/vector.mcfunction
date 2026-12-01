execute store result score @s qg.x run data get entity @s Pos[0] 64
execute store result score @s qg.dx run data get entity @e[tag=qgun.velocity_sample,distance=..5,limit=1] Pos[0] 64
scoreboard players operation @s qg.dx -= @s qg.x
execute store result score @s qg.y run data get entity @s Pos[1] 64
execute store result score @s qg.dy run data get entity @e[tag=qgun.velocity_sample,distance=..5,limit=1] Pos[1] 64
scoreboard players operation @s qg.dy -= @s qg.y
execute store result score @s qg.z run data get entity @s Pos[2] 64
execute store result score @s qg.dz run data get entity @e[tag=qgun.velocity_sample,distance=..5,limit=1] Pos[2] 64
scoreboard players operation @s qg.dz -= @s qg.z
kill @e[tag=qgun.velocity_sample,distance=..5]
