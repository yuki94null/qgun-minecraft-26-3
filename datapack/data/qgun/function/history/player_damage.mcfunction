scoreboard players operation #hp qg.sys -= #old_hp qg.sys
execute store result storage qgun:args health.amount double 0.01 run scoreboard players get #hp qg.sys
function qgun:history/damage with storage qgun:args health
