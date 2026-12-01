scoreboard players set @s qg.cd 35
scoreboard players set #projectile qg.sys 8
scoreboard players set #life qg.sys 70
playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 0.8 0.9
execute anchored eyes positioned ^ ^ ^0.55 anchored feet run function qgun:projectile/spawn_grenade
