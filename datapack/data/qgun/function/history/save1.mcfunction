execute unless score @s qg.id matches 1.. run function qgun:input/id
summon minecraft:marker ~ ~ ~ {Tags:["qgun.snapshot","qgun.snapshot1","qgun.snapshot_new"],data:{}}
function qgun:history/write
