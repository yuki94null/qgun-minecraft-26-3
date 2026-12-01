function qgun:dimension/read
execute in minecraft:overworld at @e[tag=qgun.current_window,distance=0..,limit=1] as @e[tag=qgun.view_tile,distance=..3,scores={qg.slot=23}] if score @s qg.owner = #window qg.sys run function qgun:dimension/update with storage qgun:args sample
execute in minecraft:the_nether at @e[tag=qgun.current_window,distance=0..,limit=1] as @e[tag=qgun.view_tile,distance=..3,scores={qg.slot=23}] if score @s qg.owner = #window qg.sys run function qgun:dimension/update with storage qgun:args sample
execute in minecraft:the_end at @e[tag=qgun.current_window,distance=0..,limit=1] as @e[tag=qgun.view_tile,distance=..3,scores={qg.slot=23}] if score @s qg.owner = #window qg.sys run function qgun:dimension/update with storage qgun:args sample
