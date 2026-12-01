summon minecraft:marker ~ ~ ~ {Tags:["qgun.water","qgun.branch","qgun.fresh_branch"]}
tp @e[tag=qgun.fresh_branch,distance=..1,limit=1] ~ ~ ~ ~ ~
execute as @e[tag=qgun.fresh_branch,distance=..1,limit=1] run scoreboard players operation @s qg.owner = #owner qg.sys
scoreboard players set @e[tag=qgun.fresh_branch,distance=..1,limit=1] qg.age 17
tag @e[tag=qgun.fresh_branch,distance=..1] remove qgun.fresh_branch
