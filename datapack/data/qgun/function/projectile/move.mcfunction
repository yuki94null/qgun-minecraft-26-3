$execute positioned ~$(x) ~$(y) ~$(z) unless loaded ~ ~ ~ run return run kill @s
$execute positioned ~$(x) ~$(y) ~$(z) unless block ~ ~ ~ #qgun:pass run return run function qgun:projectile/impact
$tp @s ~$(x) ~$(y) ~$(z)
execute at @s run function qgun:projectile/advance
