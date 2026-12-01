scoreboard players remove @s qg.age 1
execute unless score @s qg.age matches 1.. run return run function qgun:projectile/expire
execute if score @s qg.kind matches 2 run scoreboard players remove @s qg.dy 2
execute if score @s qg.kind matches 8 run scoreboard players remove @s qg.dy 4
execute if score @s qg.kind matches 9 run function qgun:projectile/accelerate
scoreboard players operation #owner qg.sys = @s qg.owner
execute if score @s qg.kind matches 12 run function qgun:projectile/home
scoreboard players set @s qg.n 8
function qgun:projectile/substep
