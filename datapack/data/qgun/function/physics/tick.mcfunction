scoreboard players add @s qg.age 1
execute if score @s qg.age matches 14.. at @s positioned ~0.5 ~-0.15 ~0.5 unless block ~ ~ ~ #qgun:pass run return run function qgun:physics/settle
execute if score @s qg.age matches 120.. run return run function qgun:physics/drop
execute if score @s qg.dy matches -28.. run scoreboard players remove @s qg.dy 3
execute store result storage qgun:args rigid.x double 0.015625 run scoreboard players get @s qg.dx
execute store result storage qgun:args rigid.y double 0.015625 run scoreboard players get @s qg.dy
execute store result storage qgun:args rigid.z double 0.015625 run scoreboard players get @s qg.dz
function qgun:physics/move with storage qgun:args rigid
execute if score @s qg.age matches 1 run function qgun:physics/spin
