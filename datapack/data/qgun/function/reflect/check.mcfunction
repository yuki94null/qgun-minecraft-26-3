function qgun:surface/face
execute if score #face qg.sys matches -1 run return 0
scoreboard players add #bounce qg.sys 1
execute positioned ^ ^ ^-0.5 run summon minecraft:marker ~ ~ ~ {Tags:["qgun.reflection"]}
execute positioned ^ ^ ^-0.5 run tp @e[tag=qgun.reflection,distance=..1,limit=1] ~ ~ ~ ~ ~
execute store result score #yaw qg.sys run data get entity @e[tag=qgun.reflection,distance=..2,limit=1] Rotation[0] 100
execute store result score #pitch qg.sys run data get entity @e[tag=qgun.reflection,distance=..2,limit=1] Rotation[1] 100
scoreboard players set #minus qg.sys -1
execute unless score #nowx qg.sys matches 0 run scoreboard players operation #yaw qg.sys *= #minus qg.sys
execute unless score #nowz qg.sys matches 0 run scoreboard players operation #yaw qg.sys *= #minus qg.sys
execute unless score #nowz qg.sys matches 0 run scoreboard players add #yaw qg.sys 18000
execute unless score #nowy qg.sys matches 0 run scoreboard players operation #pitch qg.sys *= #minus qg.sys
execute store result storage qgun:args reflect.yaw double 0.01 run scoreboard players get #yaw qg.sys
execute store result storage qgun:args reflect.pitch double 0.01 run scoreboard players get #pitch qg.sys
kill @e[tag=qgun.reflection,distance=..2]
execute positioned ^ ^ ^-0.5 run function qgun:reflect/turn with storage qgun:args reflect
