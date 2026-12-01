scoreboard players set @s qg.cd 34
playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 0.6 1.5
scoreboard players set #kind qg.sys 11
scoreboard players set #range qg.sys 157
scoreboard players set #damage qg.sys 17
data modify storage qgun:args ray set value {particle:"electric_spark"}
execute anchored eyes positioned ^ ^ ^0.4 anchored feet run function qgun:ray/start
