scoreboard players remove @s qg.age 1
execute if score @s qg.age matches ..0 run return run kill @s
execute positioned ^ ^ ^-0.12 if block ~ ~ ~ #qgun:pass run return run kill @s
execute if score @s qg.slot matches 0 run function qgun:portal/blue
execute if score @s qg.slot matches 1 run function qgun:portal/orange
scoreboard players operation #owner qg.sys = @s qg.owner
scoreboard players operation #portal_slot qg.sys = @s qg.slot
scoreboard players operation #entrance qg.sys = @s qg.kind
execute as @e[type=minecraft:marker,tag=qgun.portal,distance=0..] if score @s qg.owner = #owner qg.sys unless score @s qg.slot = #portal_slot qg.sys run tag @s add qgun.exit
execute if entity @e[tag=qgun.exit,distance=0..] positioned ~-0.5 ~-0.6 ~-0.5 as @e[dx=0,dy=0,dz=0,type=!minecraft:marker,type=!minecraft:block_display] unless score @s qg.gate matches 1.. unless entity @s[gamemode=spectator] run function qgun:portal/travel
tag @e[tag=qgun.exit,distance=0..] remove qgun.exit
