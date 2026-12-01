$execute positioned ~$(x) ~ ~ positioned ~0.5 ~0.35 ~0.5 unless block ~ ~ ~ #qgun:pass run scoreboard players set @s qg.dx 0
$execute unless score @s qg.dx matches 0 positioned ~$(x) ~ ~ if loaded ~ ~ ~ run tp @s ~ ~ ~
$execute at @s positioned ~ ~ ~$(z) positioned ~0.5 ~0.35 ~0.5 unless block ~ ~ ~ #qgun:pass run scoreboard players set @s qg.dz 0
$execute at @s unless score @s qg.dz matches 0 positioned ~ ~ ~$(z) if loaded ~ ~ ~ run tp @s ~ ~ ~
$execute at @s if score @s qg.dy matches ..0 positioned ~ ~$(y) ~ positioned ~0.5 ~0.01 ~0.5 unless block ~ ~ ~ #qgun:pass at @s run return run function qgun:physics/settle
$execute at @s positioned ~ ~$(y) ~ if loaded ~ ~ ~ positioned ~0.5 ~0.01 ~0.5 if block ~ ~ ~ #qgun:pass run tp @s ~-0.5 ~-0.01 ~-0.5
