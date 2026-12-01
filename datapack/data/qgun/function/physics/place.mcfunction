$execute if block ~ ~ ~ #minecraft:air unless block ~ ~-1 ~ #qgun:pass run setblock ~ ~ ~ $(id)
$execute if block ~ ~ ~ $(id) run kill @s
