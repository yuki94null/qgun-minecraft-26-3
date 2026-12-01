kill @e[tag=qgun.snapshot,tag=qgun.snapshot1,distance=0..]
tag @e[tag=qgun.record,distance=0..] remove qgun.record
execute at @a[distance=0..] as @e[distance=..24,type=!minecraft:armor_stand,tag=!qgun.record] if data entity @s HurtTime run tag @s add qgun.record
execute as @e[tag=qgun.record,distance=0..] at @s run function qgun:history/save1
tag @e[tag=qgun.record,distance=0..] remove qgun.record
