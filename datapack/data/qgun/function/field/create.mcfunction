summon minecraft:marker ~ ~ ~ {Tags:["qgun.hole","qgun.fresh_hole"]}
execute as @e[tag=qgun.fresh_hole,distance=..1,limit=1] run scoreboard players operation @s qg.owner = #owner qg.sys
execute as @e[tag=qgun.fresh_hole,distance=..1,limit=1] run scoreboard players set @s qg.age 80
tp @e[tag=qgun.fresh_hole,distance=..1,limit=1] ~ ~ ~ ~ ~
tag @e[tag=qgun.fresh_hole,distance=..1,limit=1] remove qgun.fresh_hole
