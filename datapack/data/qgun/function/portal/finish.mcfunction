execute store result storage qgun:args teleport.yaw double 0.01 run scoreboard players get #yaw qg.sys
execute store result storage qgun:args teleport.pitch double 0.01 run scoreboard players get #pitch qg.sys
execute at @e[tag=qgun.exit,distance=0..,limit=1] positioned ^ ^ ^1.25 run function qgun:portal/teleport with storage qgun:args teleport
execute if entity @s[type=minecraft:player] run return run function qgun:portal/player_exit
execute store result entity @s Motion[0] double 0.001 run scoreboard players get #outx qg.sys
execute store result entity @s Motion[1] double 0.001 run scoreboard players get #outy qg.sys
execute store result entity @s Motion[2] double 0.001 run scoreboard players get #outz qg.sys
