execute as @e[type=minecraft:marker,tag=qgun.portal,distance=0..] if score @s qg.owner = #owner qg.sys if score @s qg.slot = #portal_slot qg.sys run kill @s
summon minecraft:marker ~ ~ ~ {Tags:["qgun.portal","qgun.new_portal"]}
tp @e[tag=qgun.new_portal,distance=..1,limit=1] ~ ~ ~ ~ ~
scoreboard players operation @e[tag=qgun.new_portal,distance=..1,limit=1] qg.kind = #face qg.sys
scoreboard players operation @e[tag=qgun.new_portal,distance=..1,limit=1] qg.owner = #owner qg.sys
scoreboard players operation @e[tag=qgun.new_portal,distance=..1,limit=1] qg.slot = #portal_slot qg.sys
scoreboard players set @e[tag=qgun.new_portal,distance=..1,limit=1] qg.age 1200
tag @e[tag=qgun.new_portal,distance=..1] remove qgun.new_portal
scoreboard players add @a[tag=qgun.shooter,limit=1] qg.slot 1
scoreboard players operation @a[tag=qgun.shooter,limit=1] qg.slot %= #2 qg.sys
