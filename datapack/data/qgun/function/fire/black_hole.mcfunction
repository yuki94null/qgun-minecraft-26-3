scoreboard players set @s qg.cd 100
playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 0.6 1.5
scoreboard players set #kind qg.sys 15
scoreboard players set #range qg.sys 49
scoreboard players set #damage qg.sys 0
data modify storage qgun:args ray set value {particle:"reverse_portal"}
execute anchored eyes positioned ^ ^ ^0.4 anchored feet run function qgun:ray/start
