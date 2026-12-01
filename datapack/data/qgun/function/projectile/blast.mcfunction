particle minecraft:explosion_emitter ~ ~ ~ 0 0 0 0 1
playsound minecraft:entity.generic.explode player @a[distance=..48] ~ ~ ~ 1 1
execute as @e[distance=..2.5] if data entity @s HurtTime run damage @s 13 minecraft:explosion
execute as @e[distance=2.51..5] if data entity @s HurtTime run damage @s 6 minecraft:explosion
