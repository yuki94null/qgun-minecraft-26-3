scoreboard players operation #exit qg.sys = @e[tag=qgun.exit,distance=0..,limit=1] qg.kind
execute at @e[tag=qgun.exit,distance=0..,limit=1] positioned ^ ^ ^1.25 unless loaded ~ ~ ~ run return 0
execute at @e[tag=qgun.exit,distance=0..,limit=1] positioned ^ ^ ^1.25 unless block ~ ~ ~ #qgun:pass run return 0
execute at @e[tag=qgun.exit,distance=0..,limit=1] positioned ^ ^ ^1.25 unless block ~ ~1 ~ #qgun:pass run return 0
scoreboard players set @s qg.gate 15
execute unless entity @s[type=minecraft:player] store result score #velx qg.sys run data get entity @s Motion[0] 1000
execute unless entity @s[type=minecraft:player] store result score #vely qg.sys run data get entity @s Motion[1] 1000
execute unless entity @s[type=minecraft:player] store result score #velz qg.sys run data get entity @s Motion[2] 1000
execute if entity @s[type=minecraft:player] run scoreboard players operation #velx qg.sys = @s qg.dx
execute if entity @s[type=minecraft:player] run scoreboard players operation #vely qg.sys = @s qg.dy
execute if entity @s[type=minecraft:player] run scoreboard players operation #velz qg.sys = @s qg.dz
execute store result score #yaw qg.sys run data get entity @s Rotation[0] 100
execute store result score #pitch qg.sys run data get entity @s Rotation[1] 100
scoreboard players set #minus qg.sys -1
execute if score #entrance qg.sys matches 0 if score #exit qg.sys matches 0 run function qgun:portal/transfer/0_0
execute if score #entrance qg.sys matches 0 if score #exit qg.sys matches 1 run function qgun:portal/transfer/0_1
execute if score #entrance qg.sys matches 0 if score #exit qg.sys matches 2 run function qgun:portal/transfer/0_2
execute if score #entrance qg.sys matches 0 if score #exit qg.sys matches 3 run function qgun:portal/transfer/0_3
execute if score #entrance qg.sys matches 0 if score #exit qg.sys matches 4 run function qgun:portal/transfer/0_4
execute if score #entrance qg.sys matches 0 if score #exit qg.sys matches 5 run function qgun:portal/transfer/0_5
execute if score #entrance qg.sys matches 1 if score #exit qg.sys matches 0 run function qgun:portal/transfer/1_0
execute if score #entrance qg.sys matches 1 if score #exit qg.sys matches 1 run function qgun:portal/transfer/1_1
execute if score #entrance qg.sys matches 1 if score #exit qg.sys matches 2 run function qgun:portal/transfer/1_2
execute if score #entrance qg.sys matches 1 if score #exit qg.sys matches 3 run function qgun:portal/transfer/1_3
execute if score #entrance qg.sys matches 1 if score #exit qg.sys matches 4 run function qgun:portal/transfer/1_4
execute if score #entrance qg.sys matches 1 if score #exit qg.sys matches 5 run function qgun:portal/transfer/1_5
execute if score #entrance qg.sys matches 2 if score #exit qg.sys matches 0 run function qgun:portal/transfer/2_0
execute if score #entrance qg.sys matches 2 if score #exit qg.sys matches 1 run function qgun:portal/transfer/2_1
execute if score #entrance qg.sys matches 2 if score #exit qg.sys matches 2 run function qgun:portal/transfer/2_2
execute if score #entrance qg.sys matches 2 if score #exit qg.sys matches 3 run function qgun:portal/transfer/2_3
execute if score #entrance qg.sys matches 2 if score #exit qg.sys matches 4 run function qgun:portal/transfer/2_4
execute if score #entrance qg.sys matches 2 if score #exit qg.sys matches 5 run function qgun:portal/transfer/2_5
execute if score #entrance qg.sys matches 3 if score #exit qg.sys matches 0 run function qgun:portal/transfer/3_0
execute if score #entrance qg.sys matches 3 if score #exit qg.sys matches 1 run function qgun:portal/transfer/3_1
execute if score #entrance qg.sys matches 3 if score #exit qg.sys matches 2 run function qgun:portal/transfer/3_2
execute if score #entrance qg.sys matches 3 if score #exit qg.sys matches 3 run function qgun:portal/transfer/3_3
execute if score #entrance qg.sys matches 3 if score #exit qg.sys matches 4 run function qgun:portal/transfer/3_4
execute if score #entrance qg.sys matches 3 if score #exit qg.sys matches 5 run function qgun:portal/transfer/3_5
execute if score #entrance qg.sys matches 4 if score #exit qg.sys matches 0 run function qgun:portal/transfer/4_0
execute if score #entrance qg.sys matches 4 if score #exit qg.sys matches 1 run function qgun:portal/transfer/4_1
execute if score #entrance qg.sys matches 4 if score #exit qg.sys matches 2 run function qgun:portal/transfer/4_2
execute if score #entrance qg.sys matches 4 if score #exit qg.sys matches 3 run function qgun:portal/transfer/4_3
execute if score #entrance qg.sys matches 4 if score #exit qg.sys matches 4 run function qgun:portal/transfer/4_4
execute if score #entrance qg.sys matches 4 if score #exit qg.sys matches 5 run function qgun:portal/transfer/4_5
execute if score #entrance qg.sys matches 5 if score #exit qg.sys matches 0 run function qgun:portal/transfer/5_0
execute if score #entrance qg.sys matches 5 if score #exit qg.sys matches 1 run function qgun:portal/transfer/5_1
execute if score #entrance qg.sys matches 5 if score #exit qg.sys matches 2 run function qgun:portal/transfer/5_2
execute if score #entrance qg.sys matches 5 if score #exit qg.sys matches 3 run function qgun:portal/transfer/5_3
execute if score #entrance qg.sys matches 5 if score #exit qg.sys matches 4 run function qgun:portal/transfer/5_4
execute if score #entrance qg.sys matches 5 if score #exit qg.sys matches 5 run function qgun:portal/transfer/5_5
