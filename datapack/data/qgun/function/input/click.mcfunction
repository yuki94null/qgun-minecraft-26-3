execute if score @s qg.weapon matches 5 run return run scoreboard players set @s qg.held 5
execute if score @s qg.weapon matches 6 if score @s qg.mode matches 2 run return run scoreboard players set @s qg.held 5
execute if score @s qg.weapon matches 10 run return run scoreboard players set @s qg.held 5
execute if score @s qg.weapon matches 13 run return run scoreboard players set @s qg.held 5
execute if score @s qg.weapon matches 18 run return run scoreboard players set @s qg.held 5
execute if score @s qg.held matches 1.. run return run scoreboard players set @s qg.held 5
scoreboard players set @s qg.held 5
execute if score @s qg.cd matches 1.. run return 0
execute if score @s qg.weapon matches 6 if score @s qg.mode matches 1 run return run scoreboard players set @s qg.burst 3
function qgun:input/fire
