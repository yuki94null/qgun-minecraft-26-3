scoreboard players set #minus qg.sys -1
$execute positioned ~ ~$(y) ~ unless block ~ ~ ~ #qgun:pass run scoreboard players operation @s qg.dy *= #minus qg.sys
$execute positioned ~$(x) ~ ~ unless block ~ ~ ~ #qgun:pass run scoreboard players operation @s qg.dx *= #minus qg.sys
$execute positioned ~ ~ ~$(z) unless block ~ ~ ~ #qgun:pass run scoreboard players operation @s qg.dz *= #minus qg.sys
scoreboard players operation @s qg.dx /= #2 qg.sys
scoreboard players operation @s qg.dy /= #2 qg.sys
scoreboard players operation @s qg.dz /= #2 qg.sys
particle minecraft:poof ~ ~ ~ 0.12 0.12 0.12 0 3
