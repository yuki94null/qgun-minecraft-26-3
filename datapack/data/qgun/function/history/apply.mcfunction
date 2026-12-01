execute at @e[tag=qgun.restore,distance=0..,limit=1] unless loaded ~ ~ ~ run return 0
execute at @e[tag=qgun.restore,distance=0..,limit=1] unless block ~ ~ ~ #qgun:pass run return 0
execute at @e[tag=qgun.restore,distance=0..,limit=1] unless block ~ ~1 ~ #qgun:pass run return 0
execute at @e[tag=qgun.restore,distance=0..,limit=1] run particle minecraft:enchant ~ ~0.8 ~ 0.4 0.4 0.4 0.2 40
tp @s @e[tag=qgun.restore,distance=0..,limit=1]
execute if entity @s[type=minecraft:player] run return run function qgun:history/player_health
data remove entity @s active_effects
data modify entity @s Health set from entity @e[tag=qgun.restore,distance=0..,limit=1] data.Health
data modify entity @s Fire set from entity @e[tag=qgun.restore,distance=0..,limit=1] data.Fire
data modify entity @s Motion set from entity @e[tag=qgun.restore,distance=0..,limit=1] data.Motion
data modify entity @s Air set from entity @e[tag=qgun.restore,distance=0..,limit=1] data.Air
data modify entity @s active_effects set from entity @e[tag=qgun.restore,distance=0..,limit=1] data.active_effects
data modify entity @s fall_distance set from entity @e[tag=qgun.restore,distance=0..,limit=1] data.fall_distance
