scoreboard players add #time qg.sys 1
execute if score #time qg.sys matches 60.. run scoreboard players set #time qg.sys 0
scoreboard players enable @a qg.control
execute as @a at @s run function qgun:input/player
execute in minecraft:overworld run function qgun:world/tick
execute in minecraft:the_nether run function qgun:world/tick
execute in minecraft:the_end run function qgun:world/tick
