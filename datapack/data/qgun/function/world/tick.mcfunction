execute as @e[distance=0..,scores={qg.gate=1..}] run scoreboard players remove @s qg.gate 1
execute as @e[distance=0..,scores={qg.burn=1..}] at @s run function qgun:world/burn
execute as @e[type=minecraft:marker,tag=qgun.projectile,distance=0..] at @s run function qgun:projectile/tick
execute as @e[type=minecraft:marker,tag=qgun.hole,distance=0..] at @s run function qgun:field/tick
execute as @e[type=minecraft:marker,tag=qgun.water,distance=0..] at @s run function qgun:water/tick
execute as @e[type=minecraft:marker,tag=qgun.portal,distance=0..] at @s run function qgun:portal/tick
execute as @e[type=minecraft:marker,tag=qgun.window,distance=0..] at @s run function qgun:dimension/tick
execute as @e[type=minecraft:block_display,tag=qgun.rigid,distance=0..] at @s run function qgun:physics/tick
execute if score #time qg.sys matches 0 run function qgun:history/snapshot
execute if score #time qg.sys matches 20 run function qgun:history/snapshot
execute if score #time qg.sys matches 40 run function qgun:history/snapshot
