tag @s add qgun.shooter
scoreboard players operation #owner qg.sys = @s qg.id
execute if score @s qg.weapon matches 1 run function qgun:fire/handgun
execute if score @s qg.weapon matches 2 run function qgun:fire/sniper
execute if score @s qg.weapon matches 3 run function qgun:fire/crossbow
execute if score @s qg.weapon matches 4 run function qgun:fire/shotgun
execute if score @s qg.weapon matches 5 run function qgun:fire/smg
execute if score @s qg.weapon matches 6 run function qgun:fire/assault
execute if score @s qg.weapon matches 7 run function qgun:fire/revolver
execute if score @s qg.weapon matches 8 run function qgun:fire/grenade
execute if score @s qg.weapon matches 9 run function qgun:fire/rocket
execute if score @s qg.weapon matches 10 run function qgun:fire/flame
execute if score @s qg.weapon matches 11 run function qgun:fire/rail
execute if score @s qg.weapon matches 12 run function qgun:fire/homing
execute if score @s qg.weapon matches 13 run function qgun:fire/laser
execute if score @s qg.weapon matches 14 run function qgun:fire/chain
execute if score @s qg.weapon matches 15 run function qgun:fire/black_hole
execute if score @s qg.weapon matches 16 run function qgun:fire/rewind
execute if score @s qg.weapon matches 17 run function qgun:fire/portal
execute if score @s qg.weapon matches 18 run function qgun:fire/water
execute if score @s qg.weapon matches 19 run function qgun:fire/physics
execute if score @s qg.weapon matches 20 run function qgun:fire/dimension
tag @s remove qgun.shooter
