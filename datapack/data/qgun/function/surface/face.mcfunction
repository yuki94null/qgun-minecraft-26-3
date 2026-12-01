summon minecraft:marker ~ ~ ~ {Tags:["qgun.surface_now"]}
execute positioned ^ ^ ^-0.5 run summon minecraft:marker ~ ~ ~ {Tags:["qgun.surface_prev"]}
execute store result score #nowx qg.sys run data get entity @e[tag=qgun.surface_now,distance=..2,limit=1] Pos[0] 1
execute store result score #nowy qg.sys run data get entity @e[tag=qgun.surface_now,distance=..2,limit=1] Pos[1] 1
execute store result score #nowz qg.sys run data get entity @e[tag=qgun.surface_now,distance=..2,limit=1] Pos[2] 1
execute store result score #oldx qg.sys run data get entity @e[tag=qgun.surface_prev,distance=..2,limit=1] Pos[0] 1
execute store result score #oldy qg.sys run data get entity @e[tag=qgun.surface_prev,distance=..2,limit=1] Pos[1] 1
execute store result score #oldz qg.sys run data get entity @e[tag=qgun.surface_prev,distance=..2,limit=1] Pos[2] 1
kill @e[tag=qgun.surface_now,distance=..2]
kill @e[tag=qgun.surface_prev,distance=..2]
scoreboard players operation #nowx qg.sys -= #oldx qg.sys
scoreboard players operation #nowy qg.sys -= #oldy qg.sys
scoreboard players operation #nowz qg.sys -= #oldz qg.sys
scoreboard players set #face qg.sys -1
execute if score #nowz qg.sys matches 1 run scoreboard players set #face qg.sys 0
execute if score #nowz qg.sys matches -1 run scoreboard players set #face qg.sys 1
execute if score #nowx qg.sys matches 1 run scoreboard players set #face qg.sys 2
execute if score #nowx qg.sys matches -1 run scoreboard players set #face qg.sys 3
execute if score #nowy qg.sys matches 1 run scoreboard players set #face qg.sys 4
execute if score #nowy qg.sys matches -1 run scoreboard players set #face qg.sys 5
