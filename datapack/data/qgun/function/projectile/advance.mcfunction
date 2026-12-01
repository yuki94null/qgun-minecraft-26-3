particle minecraft:crit ~ ~ ~ 0 0 0 0 1
execute if score @s qg.kind matches 8 run return run function qgun:projectile/next
tag @e[tag=qgun.impact,distance=0..] remove qgun.impact
execute positioned ~-0.38 ~-0.38 ~-0.38 as @e[tag=!qgun.shooter,type=!minecraft:armor_stand,dx=0,dy=0,dz=0] if data entity @s HurtTime unless entity @s[gamemode=spectator] unless score @s qg.id = #owner qg.sys run tag @s add qgun.impact
execute if entity @e[tag=qgun.impact,distance=..3] run return run function qgun:projectile/contact
function qgun:projectile/next
