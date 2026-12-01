execute if score @s qg.kind matches 2 as @e[tag=qgun.impact,distance=..3] run damage @s 16 qgun:shot
execute if score @s qg.kind matches 12 as @e[tag=qgun.impact,distance=..3] run damage @s 11 qgun:shot
tag @e[tag=qgun.impact,distance=..3] remove qgun.impact
function qgun:projectile/impact
