execute if score #kind qg.sys matches 11 run return run function qgun:ray/penetrate
execute if score #kind qg.sys matches 13 if score #bounce qg.sys matches ..2 run return run function qgun:reflect/check
execute if score #kind qg.sys matches 17 run function qgun:portal/place
execute if score #kind qg.sys matches 19 run function qgun:physics/lift
execute if score #kind qg.sys matches 20 positioned ^ ^ ^-0.7 run function qgun:dimension/open
execute if score #kind qg.sys matches 15 positioned ^ ^ ^-0.7 run function qgun:field/create
execute if score #kind qg.sys matches 18 positioned ^ ^ ^-0.7 run function qgun:water/create
