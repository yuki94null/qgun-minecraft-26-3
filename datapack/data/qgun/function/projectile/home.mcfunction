tag @e[tag=qgun.homing_target,distance=0..] remove qgun.homing_target
execute as @e[distance=0.1..18,tag=!qgun.projectile] if data entity @s HurtTime unless entity @s[gamemode=spectator] unless score @s qg.id = #owner qg.sys run tag @s add qgun.homing_target
execute if entity @e[tag=qgun.homing_target,distance=..18] facing entity @e[tag=qgun.homing_target,distance=..18,sort=nearest,limit=1] eyes positioned ^ ^ ^0.9 run summon minecraft:marker ~ ~ ~ {Tags:["qgun.velocity_sample"]}
execute if entity @e[tag=qgun.velocity_sample,distance=..2] run function qgun:projectile/vector
tag @e[tag=qgun.homing_target,distance=0..] remove qgun.homing_target
