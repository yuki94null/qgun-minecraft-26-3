scoreboard players operation #victim qg.sys = @s qg.id
tag @e[tag=qgun.restore,distance=0..] remove qgun.restore
execute if score #time qg.sys matches 0..19 as @e[tag=qgun.snapshot1,distance=0..] if score @s qg.owner = #victim qg.sys run tag @s add qgun.restore
execute if score #time qg.sys matches 20..39 as @e[tag=qgun.snapshot2,distance=0..] if score @s qg.owner = #victim qg.sys run tag @s add qgun.restore
execute if score #time qg.sys matches 40..59 as @e[tag=qgun.snapshot0,distance=0..] if score @s qg.owner = #victim qg.sys run tag @s add qgun.restore
execute if entity @e[tag=qgun.restore,distance=0..,limit=1] run function qgun:history/apply
tag @e[tag=qgun.restore,distance=0..] remove qgun.restore
