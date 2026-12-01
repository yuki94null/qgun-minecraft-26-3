scoreboard players operation #window qg.sys = @s qg.id
execute as @e[tag=qgun.view_tile,distance=..3] if score @s qg.owner = #window qg.sys run kill @s
kill @s
