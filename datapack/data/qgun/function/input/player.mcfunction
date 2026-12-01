execute unless score @s qg.id matches 1.. run function qgun:input/id
function qgun:portal/player_motion
execute if score @s qg.cd matches 1.. run scoreboard players remove @s qg.cd 1
execute if score @s qg.held matches 1.. run scoreboard players remove @s qg.held 1
scoreboard players add @s qg.mode 0
scoreboard players add @s qg.burst 0
scoreboard players operation #previous qg.sys = @s qg.weapon
scoreboard players set @s qg.weapon 0
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:1}] run scoreboard players set @s qg.weapon 1
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:2}] run scoreboard players set @s qg.weapon 2
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:3}] run scoreboard players set @s qg.weapon 3
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:4}] run scoreboard players set @s qg.weapon 4
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:5}] run scoreboard players set @s qg.weapon 5
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:6}] run scoreboard players set @s qg.weapon 6
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:7}] run scoreboard players set @s qg.weapon 7
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:8}] run scoreboard players set @s qg.weapon 8
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:9}] run scoreboard players set @s qg.weapon 9
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:10}] run scoreboard players set @s qg.weapon 10
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:11}] run scoreboard players set @s qg.weapon 11
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:12}] run scoreboard players set @s qg.weapon 12
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:13}] run scoreboard players set @s qg.weapon 13
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:14}] run scoreboard players set @s qg.weapon 14
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:15}] run scoreboard players set @s qg.weapon 15
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:16}] run scoreboard players set @s qg.weapon 16
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:17}] run scoreboard players set @s qg.weapon 17
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:18}] run scoreboard players set @s qg.weapon 18
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:19}] run scoreboard players set @s qg.weapon 19
execute if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{qgun:20}] run scoreboard players set @s qg.weapon 20
execute unless score #previous qg.sys = @s qg.weapon run function qgun:input/reset
execute if score @s qg.control matches 1..2 run function qgun:input/control
execute if score @s qg.click matches 1.. if score @s qg.weapon matches 1.. run function qgun:input/click
scoreboard players set @s qg.click 0
scoreboard players set @s qg.control 0
execute if score @s qg.burst matches 1.. unless score @s qg.cd matches 1.. run function qgun:input/burst
execute if score @s qg.weapon matches 5 if score @s qg.held matches 1.. unless score @s qg.cd matches 1.. run function qgun:input/fire
execute if score @s qg.weapon matches 6 if score @s qg.mode matches 2 if score @s qg.held matches 1.. unless score @s qg.cd matches 1.. run function qgun:input/fire
execute if score @s qg.weapon matches 10 if score @s qg.held matches 1.. unless score @s qg.cd matches 1.. run function qgun:input/fire
execute if score @s qg.weapon matches 13 if score @s qg.held matches 1.. unless score @s qg.cd matches 1.. run function qgun:input/fire
execute if score @s qg.weapon matches 18 if score @s qg.held matches 1.. unless score @s qg.cd matches 1.. run function qgun:input/fire
