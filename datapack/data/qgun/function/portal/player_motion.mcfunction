execute store result score #samplex qg.sys run data get entity @s Pos[0] 64
execute unless score @s qg.x matches -2147483648..2147483647 run scoreboard players operation @s qg.x = #samplex qg.sys
scoreboard players operation @s qg.dx = #samplex qg.sys
scoreboard players operation @s qg.dx -= @s qg.x
scoreboard players operation @s qg.x = #samplex qg.sys
execute if score @s qg.dx matches 65.. run scoreboard players set @s qg.dx 0
execute if score @s qg.dx matches ..-65 run scoreboard players set @s qg.dx 0
execute store result score #sampley qg.sys run data get entity @s Pos[1] 64
execute unless score @s qg.y matches -2147483648..2147483647 run scoreboard players operation @s qg.y = #sampley qg.sys
scoreboard players operation @s qg.dy = #sampley qg.sys
scoreboard players operation @s qg.dy -= @s qg.y
scoreboard players operation @s qg.y = #sampley qg.sys
execute if score @s qg.dy matches 65.. run scoreboard players set @s qg.dy 0
execute if score @s qg.dy matches ..-65 run scoreboard players set @s qg.dy 0
execute store result score #samplez qg.sys run data get entity @s Pos[2] 64
execute unless score @s qg.z matches -2147483648..2147483647 run scoreboard players operation @s qg.z = #samplez qg.sys
scoreboard players operation @s qg.dz = #samplez qg.sys
scoreboard players operation @s qg.dz -= @s qg.z
scoreboard players operation @s qg.z = #samplez qg.sys
execute if score @s qg.dz matches 65.. run scoreboard players set @s qg.dz 0
execute if score @s qg.dz matches ..-65 run scoreboard players set @s qg.dz 0
