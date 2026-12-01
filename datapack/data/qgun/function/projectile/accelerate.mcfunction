scoreboard players operation @s qg.dx *= #105 qg.sys
scoreboard players operation @s qg.dx /= #100 qg.sys
execute if score @s qg.dx matches 160.. run scoreboard players set @s qg.dx 160
execute if score @s qg.dx matches ..-160 run scoreboard players set @s qg.dx -160
scoreboard players operation @s qg.dy *= #105 qg.sys
scoreboard players operation @s qg.dy /= #100 qg.sys
execute if score @s qg.dy matches 160.. run scoreboard players set @s qg.dy 160
execute if score @s qg.dy matches ..-160 run scoreboard players set @s qg.dy -160
scoreboard players operation @s qg.dz *= #105 qg.sys
scoreboard players operation @s qg.dz /= #100 qg.sys
execute if score @s qg.dz matches 160.. run scoreboard players set @s qg.dz 160
execute if score @s qg.dz matches ..-160 run scoreboard players set @s qg.dz -160
