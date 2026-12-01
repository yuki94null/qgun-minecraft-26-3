execute store result score #old_hp qg.sys run data get entity @e[tag=qgun.restore,distance=0..,limit=1] data.Health 100
execute store result score #hp qg.sys run data get entity @s Health 100
execute if score #old_hp qg.sys = #hp qg.sys run return 0
execute if score #old_hp qg.sys < #hp qg.sys run return run function qgun:history/player_damage
effect give @s minecraft:instant_health 1 4 true
execute store result score #hp qg.sys run data get entity @s Health 100
execute if score #old_hp qg.sys < #hp qg.sys run function qgun:history/player_damage
