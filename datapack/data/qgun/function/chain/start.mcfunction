tag @e[tag=qgun.chain_seen,distance=0..] remove qgun.chain_seen
scoreboard players set #chain qg.sys 5
scoreboard players set #chain_damage qg.sys 11
execute as @e[tag=qgun.hit,distance=..3,sort=nearest,limit=1] at @s run function qgun:chain/hop
tag @e[tag=qgun.chain_seen,distance=0..] remove qgun.chain_seen
