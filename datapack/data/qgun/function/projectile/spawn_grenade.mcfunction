summon minecraft:marker ~ ~ ~ {Tags:["qgun.new_projectile"]}
tp @e[tag=qgun.new_projectile,distance=..1,limit=1] ~ ~ ~ ~ ~
execute positioned ^ ^ ^0.875 run summon minecraft:marker ~ ~ ~ {Tags:["qgun.velocity_sample"]}
execute as @e[tag=qgun.new_projectile,distance=..1,limit=1] at @s run function qgun:projectile/init
