scoreboard players remove @s qg.age 1
execute if score @s qg.age matches ..0 run return run kill @s
particle minecraft:splash ~ ~0.18 ~ 0.22 0.12 0.22 0.03 5
scoreboard players operation #owner qg.sys = @s qg.owner
execute positioned ~-0.55 ~-0.55 ~-0.55 as @e[dx=0,dy=0,dz=0] if data entity @s HurtTime unless score @s qg.id = #owner qg.sys run function qgun:water/push
execute if score @s qg.age matches 29 unless entity @s[tag=qgun.branch] run function qgun:water/split
execute positioned ~ ~-0.22 ~ if loaded ~ ~ ~ if block ~ ~ ~ #qgun:pass run return run tp @s ~ ~ ~
execute positioned ^ ^ ^0.28 if loaded ~ ~ ~ if block ~ ~ ~ #qgun:pass run tp @s ~ ~ ~
