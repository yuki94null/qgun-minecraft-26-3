data remove storage qgun:args rigid.id
data modify storage qgun:args rigid.id set from entity @s block_state.id
execute unless data storage qgun:args rigid.id run data modify storage qgun:args rigid.id set from entity @s block_state
