scoreboard players operation #owner qg.sys = @s qg.owner
execute store result storage qgun:args move.x double 0.001953125 run scoreboard players get @s qg.dx
execute store result storage qgun:args move.y double 0.001953125 run scoreboard players get @s qg.dy
execute store result storage qgun:args move.z double 0.001953125 run scoreboard players get @s qg.dz
function qgun:projectile/move with storage qgun:args move
