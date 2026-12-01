summon minecraft:block_display ~ ~ ~ {Tags:["qgun.rigid","qgun.new_rigid"],block_state:{id:"minecraft:black_concrete"},teleport_duration:1}
execute as @e[tag=qgun.new_rigid,distance=..1,limit=1] run data modify storage qgun:args rigid.id set value "minecraft:black_concrete"
execute unless entity @e[tag=qgun.new_rigid,distance=..1] run return 0
setblock ~ ~ ~ minecraft:air
execute as @e[tag=qgun.new_rigid,distance=..1,limit=1] run function qgun:physics/init
tag @e[tag=qgun.new_rigid,distance=..1] remove qgun.new_rigid
