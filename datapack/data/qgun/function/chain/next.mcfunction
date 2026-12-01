tag @e[tag=qgun.chain_next,distance=0..] remove qgun.chain_next
execute as @e[distance=..6,tag=!qgun.chain_seen,tag=!qgun.shooter] if data entity @s HurtTime unless entity @s[gamemode=spectator] run tag @s add qgun.chain_next
execute if entity @e[tag=qgun.chain_next,distance=..6] facing entity @e[tag=qgun.chain_next,distance=..6,sort=nearest,limit=1] feet run function qgun:chain/trace
execute as @e[tag=qgun.chain_next,distance=..6,sort=nearest,limit=1] at @s run function qgun:chain/hop
tag @e[tag=qgun.chain_next,distance=0..] remove qgun.chain_next
