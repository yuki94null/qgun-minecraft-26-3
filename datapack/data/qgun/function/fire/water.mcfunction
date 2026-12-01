scoreboard players set @s qg.cd 7
playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 0.6 1.5
scoreboard players set #kind qg.sys 18
scoreboard players set #range qg.sys 21
scoreboard players set #damage qg.sys 0
data modify storage qgun:args ray set value {particle:"splash"}
execute anchored eyes positioned ^ ^ ^0.4 anchored feet run function qgun:ray/start
