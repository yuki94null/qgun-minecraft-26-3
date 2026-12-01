execute store result storage qgun:args spread.yaw int 1 run random value -9..9
execute store result storage qgun:args spread.pitch int 1 run random value -7..7
function qgun:ray/spread_macro with storage qgun:args spread
