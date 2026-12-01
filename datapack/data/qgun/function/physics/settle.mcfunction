function qgun:physics/read
execute positioned ~0.5 ~0.06 ~0.5 align xyz unless block ~ ~ ~ #minecraft:air run return run function qgun:physics/drop
execute positioned ~0.5 ~0.06 ~0.5 align xyz run function qgun:physics/place with storage qgun:args rigid
