execute store result storage qgun:args drift.x double 0.015625 run scoreboard players get #outx qg.sys
execute store result storage qgun:args drift.y double 0.015625 run scoreboard players get #outy qg.sys
execute store result storage qgun:args drift.z double 0.015625 run scoreboard players get #outz qg.sys
execute at @s run function qgun:portal/drift with storage qgun:args drift
