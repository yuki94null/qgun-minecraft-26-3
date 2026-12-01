$execute if entity @a[tag=qgun.shooter,limit=1] as @e[tag=qgun.hit,distance=..3] run damage @s $(points) qgun:shot by @a[tag=qgun.shooter,limit=1]
$execute unless entity @a[tag=qgun.shooter,limit=1] as @e[tag=qgun.hit,distance=..3] run damage @s $(points) qgun:shot
