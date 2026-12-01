execute unless score @s qg.chamber matches 0..5 run function qgun:input/reload
execute if score @s qg.chamber matches 0 if score @s qg.c0 matches 1 run function qgun:ray/revolver
execute if score @s qg.chamber matches 1 if score @s qg.c1 matches 1 run function qgun:ray/revolver
execute if score @s qg.chamber matches 2 if score @s qg.c2 matches 1 run function qgun:ray/revolver
execute if score @s qg.chamber matches 3 if score @s qg.c3 matches 1 run function qgun:ray/revolver
execute if score @s qg.chamber matches 4 if score @s qg.c4 matches 1 run function qgun:ray/revolver
execute if score @s qg.chamber matches 5 if score @s qg.c5 matches 1 run function qgun:ray/revolver
execute unless score @s qg.cd matches 1.. run playsound minecraft:block.lever.click player @s ~ ~ ~ 1 0.7
execute if score @s qg.chamber matches 0 run scoreboard players set @s qg.c0 0
execute if score @s qg.chamber matches 1 run scoreboard players set @s qg.c1 0
execute if score @s qg.chamber matches 2 run scoreboard players set @s qg.c2 0
execute if score @s qg.chamber matches 3 run scoreboard players set @s qg.c3 0
execute if score @s qg.chamber matches 4 run scoreboard players set @s qg.c4 0
execute if score @s qg.chamber matches 5 run scoreboard players set @s qg.c5 0
scoreboard players add @s qg.chamber 1
execute if score @s qg.chamber matches 6.. run scoreboard players set @s qg.chamber 0
scoreboard players set #rounds qg.sys 0
scoreboard players operation #rounds qg.sys += @s qg.c0
scoreboard players operation #rounds qg.sys += @s qg.c1
scoreboard players operation #rounds qg.sys += @s qg.c2
scoreboard players operation #rounds qg.sys += @s qg.c3
scoreboard players operation #rounds qg.sys += @s qg.c4
scoreboard players operation #rounds qg.sys += @s qg.c5
title @s actionbar [{text:"残弾 "},{score:{name:"#rounds",objective:"qg.sys"}},{text:" / 6"}]
