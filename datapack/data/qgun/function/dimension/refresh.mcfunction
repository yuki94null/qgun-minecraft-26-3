scoreboard players operation #window qg.sys = @s qg.id
tag @s add qgun.current_window
execute if dimension minecraft:overworld run function qgun:dimension/refresh/the_nether
execute if dimension minecraft:the_nether run function qgun:dimension/refresh/overworld
execute if dimension minecraft:the_end run function qgun:dimension/refresh/overworld
tag @s remove qgun.current_window
