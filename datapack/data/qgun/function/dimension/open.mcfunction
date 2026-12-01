execute as @e[tag=qgun.window,distance=0..] if score @s qg.owner = #owner qg.sys at @s run function qgun:dimension/close
summon minecraft:marker ~ ~ ~ {Tags:["qgun.window","qgun.new_window"]}
execute as @e[tag=qgun.new_window,distance=..1,limit=1] run function qgun:input/id
scoreboard players operation @e[tag=qgun.new_window,distance=..1,limit=1] qg.owner = #owner qg.sys
scoreboard players set @e[tag=qgun.new_window,distance=..1,limit=1] qg.age 160
tp @e[tag=qgun.new_window,distance=..1,limit=1] ~ ~ ~ ~ 0
execute as @e[tag=qgun.new_window,distance=..1,limit=1] at @s run function qgun:dimension/build
tag @e[tag=qgun.new_window,distance=..1] remove qgun.new_window
