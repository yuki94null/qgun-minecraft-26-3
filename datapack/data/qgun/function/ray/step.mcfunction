scoreboard players remove #left qg.sys 1
execute unless score #left qg.sys matches 0.. run return 0
execute unless loaded ~ ~ ~ run return 0
execute unless block ~ ~ ~ #qgun:pass run return run function qgun:ray/wall
scoreboard players set #solid qg.sys 0
execute if score #left qg.sys matches 0 run function qgun:ray/end
execute if score #left qg.sys matches 0 run return 0
function qgun:ray/particle with storage qgun:args ray
tag @e[tag=qgun.hit,distance=0..] remove qgun.hit
execute positioned ~-0.49 ~-0.49 ~-0.49 as @e[tag=!qgun.ray_seen,tag=!qgun.shooter,type=!minecraft:armor_stand,dx=0,dy=0,dz=0] if data entity @s HurtTime unless entity @s[gamemode=spectator] run tag @s add qgun.hit
execute if entity @e[tag=qgun.hit,distance=..3] run function qgun:ray/hit
execute if score #left qg.sys matches 1.. positioned ^ ^ ^0.5 run function qgun:ray/step
