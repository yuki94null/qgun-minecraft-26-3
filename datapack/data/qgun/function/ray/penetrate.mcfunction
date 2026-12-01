scoreboard players add #solid qg.sys 1
particle minecraft:electric_spark ~ ~ ~ 0.12 0.12 0.12 0.01 2
execute if score #solid qg.sys matches ..8 positioned ^ ^ ^0.5 run function qgun:ray/step
