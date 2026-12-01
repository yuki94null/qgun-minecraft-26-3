summon minecraft:marker ~ ~ ~ {Tags:["qgun.source_sample"]}
data modify storage qgun:args origins.the_nether set value {x:0,y:64,z:0}
execute store result storage qgun:args origins.the_nether.x int 1 run data get entity @e[tag=qgun.source_sample,distance=..1,limit=1] Pos[0] 1
execute store result storage qgun:args origins.the_nether.y int 1 run data get entity @e[tag=qgun.source_sample,distance=..1,limit=1] Pos[1] 1
execute store result storage qgun:args origins.the_nether.z int 1 run data get entity @e[tag=qgun.source_sample,distance=..1,limit=1] Pos[2] 1
kill @e[tag=qgun.source_sample,distance=..1,limit=1]
tellraw @s {text:"ディメンションガンの観測先を設定しました。"}
