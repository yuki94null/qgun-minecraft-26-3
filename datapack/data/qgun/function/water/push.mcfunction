scoreboard players set @s qg.burn 0
execute unless entity @s[type=minecraft:player] run data merge entity @s {Fire:0s}
execute positioned as @s positioned ^ ^ ^0.13 if block ~ ~ ~ #qgun:pass run tp @s ~ ~ ~
