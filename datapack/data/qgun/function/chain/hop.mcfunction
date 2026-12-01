tag @s add qgun.chain_seen
particle minecraft:electric_spark ~ ~0.75 ~ 0.2 0.6 0.2 0.04 16
playsound minecraft:entity.lightning_bolt.impact player @a[distance=..25] ~ ~ ~ 0.3 1.8
execute store result storage qgun:args chain.damage int 1 run scoreboard players get #chain_damage qg.sys
function qgun:chain/damage with storage qgun:args chain
scoreboard players remove #chain qg.sys 1
scoreboard players remove #chain_damage qg.sys 2
execute if score #chain qg.sys matches 1.. run function qgun:chain/next
