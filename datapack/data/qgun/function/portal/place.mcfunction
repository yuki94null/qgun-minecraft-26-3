function qgun:surface/face
execute unless score #face qg.sys matches 0..5 run return 0
execute as @a[tag=qgun.shooter,limit=1] run scoreboard players add @s qg.slot 0
scoreboard players operation #portal_slot qg.sys = @a[tag=qgun.shooter,limit=1] qg.slot
execute align xyz positioned ~0.5 ~0.5 ~0.5 run function qgun:portal/face
