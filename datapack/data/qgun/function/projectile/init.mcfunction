tag @s remove qgun.new_projectile
tag @s add qgun.projectile
scoreboard players operation @s qg.kind = #projectile qg.sys
scoreboard players operation @s qg.age = #life qg.sys
scoreboard players operation @s qg.owner = #owner qg.sys
function qgun:projectile/vector
execute if score @s qg.kind matches 3 run function qgun:projectile/arrow
