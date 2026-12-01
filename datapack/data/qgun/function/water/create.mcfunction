summon minecraft:marker ~ ~ ~ {Tags:["qgun.water","qgun.fresh_water"]}
execute as @e[tag=qgun.fresh_water,distance=..1,limit=1] run scoreboard players operation @s qg.owner = #owner qg.sys
execute as @e[tag=qgun.fresh_water,distance=..1,limit=1] run scoreboard players set @s qg.age 32
tp @e[tag=qgun.fresh_water,distance=..1,limit=1] ~ ~ ~ ~ ~
tag @e[tag=qgun.fresh_water,distance=..1,limit=1] remove qgun.fresh_water
