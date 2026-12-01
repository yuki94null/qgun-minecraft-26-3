scoreboard players remove @s qg.burn 1
particle minecraft:small_flame ~ ~0.7 ~ 0.2 0.4 0.2 0.01 2
execute if score @s qg.pulse matches 1.. run scoreboard players remove @s qg.pulse 1
execute unless score @s qg.pulse matches 1.. run function qgun:world/burn_pulse
