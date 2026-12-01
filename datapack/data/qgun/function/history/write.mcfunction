scoreboard players operation @e[tag=qgun.snapshot_new,distance=..1,limit=1] qg.owner = @s qg.id
tp @e[tag=qgun.snapshot_new,distance=..1,limit=1] ~ ~ ~ ~ ~
data modify entity @e[tag=qgun.snapshot_new,distance=..1,limit=1] data.Health set from entity @s Health
data modify entity @e[tag=qgun.snapshot_new,distance=..1,limit=1] data.Fire set from entity @s Fire
data modify entity @e[tag=qgun.snapshot_new,distance=..1,limit=1] data.Motion set from entity @s Motion
data modify entity @e[tag=qgun.snapshot_new,distance=..1,limit=1] data.Air set from entity @s Air
data modify entity @e[tag=qgun.snapshot_new,distance=..1,limit=1] data.active_effects set from entity @s active_effects
data modify entity @e[tag=qgun.snapshot_new,distance=..1,limit=1] data.fall_distance set from entity @s fall_distance
tag @e[tag=qgun.snapshot_new,distance=..1,limit=1] remove qgun.snapshot_new
