execute if entity @e[tag=qgun.center,distance=..0.55] run return run kill @s
execute facing entity @e[tag=qgun.center,distance=..7,limit=1] feet positioned ^ ^ ^0.28 if block ~ ~ ~ #qgun:pass run tp @s ~ ~ ~
