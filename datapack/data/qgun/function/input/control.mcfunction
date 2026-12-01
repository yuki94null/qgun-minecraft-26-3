execute if score @s qg.control matches 1 if score @s qg.weapon matches 6 run scoreboard players add @s qg.mode 1
execute if score @s qg.mode matches 3.. run scoreboard players set @s qg.mode 0
execute if score @s qg.control matches 1 if score @s qg.weapon matches 6 if score @s qg.mode matches 0 run title @s actionbar {text:"セミオート"}
execute if score @s qg.control matches 1 if score @s qg.weapon matches 6 if score @s qg.mode matches 1 run title @s actionbar {text:"3点バースト"}
execute if score @s qg.control matches 1 if score @s qg.weapon matches 6 if score @s qg.mode matches 2 run title @s actionbar {text:"フルオート"}
execute if score @s qg.control matches 2 if score @s qg.weapon matches 7 run function qgun:input/reload
