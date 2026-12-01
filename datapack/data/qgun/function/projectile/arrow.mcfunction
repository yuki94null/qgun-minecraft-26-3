summon minecraft:arrow ~ ~ ~ {Tags:["qgun.new_arrow"],pickup:0b,damage:4.0d}
execute store result entity @e[tag=qgun.new_arrow,distance=..1,limit=1] Motion[0] double 0.015625 run scoreboard players get @s qg.dx
execute store result entity @e[tag=qgun.new_arrow,distance=..1,limit=1] Motion[1] double 0.015625 run scoreboard players get @s qg.dy
execute store result entity @e[tag=qgun.new_arrow,distance=..1,limit=1] Motion[2] double 0.015625 run scoreboard players get @s qg.dz
data modify entity @e[tag=qgun.new_arrow,distance=..1,limit=1] Owner set from entity @a[tag=qgun.shooter,limit=1] UUID
tag @e[tag=qgun.new_arrow,distance=..1] remove qgun.new_arrow
kill @s
