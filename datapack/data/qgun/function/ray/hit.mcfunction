execute if score #kind qg.sys matches 16 run function qgun:history/restore
execute if score #kind qg.sys matches 14 run function qgun:chain/start
execute if score #kind qg.sys matches 10 as @e[tag=qgun.hit,distance=..3] run scoreboard players set @s qg.burn 50
execute if score #kind qg.sys matches 15 run function qgun:field/create
execute if score #kind qg.sys matches 18 run function qgun:water/create
execute if score #damage qg.sys matches 1.. store result storage qgun:args damage.points int 1 run scoreboard players get #damage qg.sys
execute if score #damage qg.sys matches 1.. run function qgun:ray/damage with storage qgun:args damage
tag @e[tag=qgun.hit,distance=..3] add qgun.ray_seen
tag @e[tag=qgun.hit,distance=..3] remove qgun.hit
execute unless score #kind qg.sys matches 10..11 unless score #kind qg.sys matches 13 run scoreboard players set #left qg.sys 0
