scoreboard players operation #left qg.sys = #range qg.sys
tag @e[tag=qgun.ray_seen,distance=0..] remove qgun.ray_seen
scoreboard players set #solid qg.sys 0
scoreboard players set #bounce qg.sys 0
function qgun:ray/step
tag @e[tag=qgun.ray_seen,distance=0..] remove qgun.ray_seen
