fn("chain/start",
   "tag @e[tag=qgun.chain_seen,distance=0..] remove qgun.chain_seen",
   score("#chain", "sys", 5), score("#chain_damage", "sys", 11),
   "execute as @e[tag=qgun.hit,distance=..3,sort=nearest,limit=1] at @s run function qgun:chain/hop",
   "tag @e[tag=qgun.chain_seen,distance=0..] remove qgun.chain_seen")
fn("chain/hop",
   "tag @s add qgun.chain_seen",
   "particle minecraft:electric_spark ~ ~0.75 ~ 0.2 0.6 0.2 0.04 16",
   "playsound minecraft:entity.lightning_bolt.impact player @a[distance=..25] ~ ~ ~ 0.3 1.8",
   "execute store result storage qgun:args chain.damage int 1 run scoreboard players get #chain_damage qg.sys",
   "function qgun:chain/damage with storage qgun:args chain",
   "scoreboard players remove #chain qg.sys 1",
   "scoreboard players remove #chain_damage qg.sys 2",
   "execute if score #chain qg.sys matches 1.. run function qgun:chain/next")
fn("chain/damage", "$damage @s $(damage) qgun:shot")
fn("chain/next",
   "tag @e[tag=qgun.chain_next,distance=0..] remove qgun.chain_next",
   "execute as @e[distance=..6,tag=!qgun.chain_seen,tag=!qgun.shooter] if data entity @s HurtTime unless entity @s[gamemode=spectator] run tag @s add qgun.chain_next",
   "execute if entity @e[tag=qgun.chain_next,distance=..6] facing entity @e[tag=qgun.chain_next,distance=..6,sort=nearest,limit=1] feet run function qgun:chain/trace",
   "execute as @e[tag=qgun.chain_next,distance=..6,sort=nearest,limit=1] at @s run function qgun:chain/hop",
   "tag @e[tag=qgun.chain_next,distance=0..] remove qgun.chain_next")
fn("chain/trace",
   *[f"particle minecraft:electric_spark ^ ^0.2 ^{d / 2} 0.09 0.09 0.09 0 1" for d in range(1,7)])

for kind, age in (("hole", 80), ("water", 32)):
    fn(f"{'field' if kind == 'hole' else kind}/create",
       new("marker", f"{kind} fresh_{kind}"),
       f"execute as {entity(f'fresh_{kind}','distance=..1,limit=1')} run scoreboard players operation @s qg.owner = #owner qg.sys",
       f"execute as {entity(f'fresh_{kind}','distance=..1,limit=1')} run {score('@s','age',age)}",
       f"tp {entity(f'fresh_{kind}','distance=..1,limit=1')} ~ ~ ~ ~ ~",
       f"tag {entity(f'fresh_{kind}','distance=..1,limit=1')} remove qgun.fresh_{kind}")
fn("field/tick",
   "scoreboard players remove @s qg.age 1",
   "execute if score @s qg.age matches ..0 run return run kill @s",
   "particle minecraft:reverse_portal ~ ~ ~ 0.55 0.55 0.55 0.1 25",
   "scoreboard players operation #owner qg.sys = @s qg.owner",
   "tag @s add qgun.center",
   "execute as @e[distance=..6,type=!minecraft:player,type=!minecraft:marker,type=!minecraft:block_display,tag=!qgun.projectile] unless score @s qg.id = #owner qg.sys at @s run function qgun:field/pull",
   "tag @s remove qgun.center")
fn("field/pull",
   "execute if entity @e[tag=qgun.center,distance=..0.55] run return run kill @s",
   "execute facing entity @e[tag=qgun.center,distance=..7,limit=1] feet positioned ^ ^ ^0.28 if block ~ ~ ~ #qgun:pass run tp @s ~ ~ ~")

# A parcel traces downhill first. On a level surface it fans left, straight and
# right; the two side branches cannot branch again. Markers carry flow direction.
fn("water/tick",
   "scoreboard players remove @s qg.age 1",
   "execute if score @s qg.age matches ..0 run return run kill @s",
   "particle minecraft:splash ~ ~0.18 ~ 0.22 0.12 0.22 0.03 5",
   "scoreboard players operation #owner qg.sys = @s qg.owner",
   'execute positioned ~-0.55 ~-0.55 ~-0.55 as @e[dx=0,dy=0,dz=0] if data entity @s HurtTime unless score @s qg.id = #owner qg.sys run function qgun:water/push',
   "execute if score @s qg.age matches 29 unless entity @s[tag=qgun.branch] run function qgun:water/split",
   "execute positioned ~ ~-0.22 ~ if loaded ~ ~ ~ if block ~ ~ ~ #qgun:pass run return run tp @s ~ ~ ~",
   "execute positioned ^ ^ ^0.28 if loaded ~ ~ ~ if block ~ ~ ~ #qgun:pass run tp @s ~ ~ ~")
fn("water/push", "scoreboard players set @s qg.burn 0",
   "execute unless entity @s[type=minecraft:player] run data merge entity @s {Fire:0s}",
   "execute positioned as @s positioned ^ ^ ^0.13 if block ~ ~ ~ #qgun:pass run tp @s ~ ~ ~")
fn("water/split",
   *[f"execute rotated ~{yaw} 0 run function qgun:water/branch" for yaw in (-32,32)])
fn("water/branch", new("marker","water branch fresh_branch"),
   f"tp {entity('fresh_branch','distance=..1,limit=1')} ~ ~ ~ ~ ~",
   f"execute as {entity('fresh_branch','distance=..1,limit=1')} run scoreboard players operation @s qg.owner = #owner qg.sys",
   score(entity("fresh_branch","distance=..1,limit=1"),"age",17),
   "tag @e[tag=qgun.fresh_branch,distance=..1] remove qgun.fresh_branch")

# Three one-second slots. A slot is replaced only after the rest of the tick
# has used the preceding samples. A target needs to have been inside a
# player's tracking radius continuously for the full rollback window.
fn("history/snapshot",
   "execute if score #time qg.sys matches 0 run function qgun:history/cycle0",
   "execute if score #time qg.sys matches 20 run function qgun:history/cycle1",
   "execute if score #time qg.sys matches 40 run function qgun:history/cycle2")
# Each dimension uses the same clock, but its marker entities are local.
for slot in range(3):
    fn(f"history/cycle{slot}",
       f"kill @e[tag=qgun.snapshot,tag=qgun.snapshot{slot},distance=0..]",
       "tag @e[tag=qgun.record,distance=0..] remove qgun.record",
       "execute at @a[distance=0..] as @e[distance=..24,type=!minecraft:armor_stand,tag=!qgun.record] if data entity @s HurtTime run tag @s add qgun.record",
       f"execute as @e[tag=qgun.record,distance=0..] at @s run function qgun:history/save{slot}",
       "tag @e[tag=qgun.record,distance=0..] remove qgun.record")
    fn(f"history/save{slot}",
       "execute unless score @s qg.id matches 1.. run function qgun:input/id",
       new("marker",f"snapshot snapshot{slot} snapshot_new",extra=",data:{}"),
       "function qgun:history/write")
SNAP = entity("snapshot_new","distance=..1,limit=1")
fn("history/write",
   f"scoreboard players operation {SNAP} qg.owner = @s qg.id",
   f"tp {SNAP} ~ ~ ~ ~ ~",
   *[f"data modify entity {SNAP} data.{field} set from entity @s {field}"
     for field in ("Health","Fire","Motion","Air","active_effects","fall_distance")],
   f"tag {SNAP} remove qgun.snapshot_new")
fn("history/restore",
   "execute as @e[tag=qgun.hit,distance=..3,sort=nearest,limit=1] at @s run function qgun:history/find")
fn("history/find",
   "scoreboard players operation #victim qg.sys = @s qg.id",
   "tag @e[tag=qgun.restore,distance=0..] remove qgun.restore",
   *[f"execute if score #time qg.sys matches {lo}..{lo+19} as @e[tag=qgun.snapshot{slot},distance=0..] if score @s qg.owner = #victim qg.sys run tag @s add qgun.restore"
     for lo,slot in ((0,1),(20,2),(40,0))],
   "execute if entity @e[tag=qgun.restore,distance=0..,limit=1] run function qgun:history/apply",
   "tag @e[tag=qgun.restore,distance=0..] remove qgun.restore")
OLD = entity("restore","distance=0..,limit=1")
fn("history/apply",
   f"execute at {OLD} unless loaded ~ ~ ~ run return 0",
   f"execute at {OLD} unless block ~ ~ ~ #qgun:pass run return 0",
   f"execute at {OLD} unless block ~ ~1 ~ #qgun:pass run return 0",
   f"execute at {OLD} run particle minecraft:enchant ~ ~0.8 ~ 0.4 0.4 0.4 0.2 40",
   f"tp @s {OLD}",
   "execute if entity @s[type=minecraft:player] run return run function qgun:history/player_health",
   "data remove entity @s active_effects",
   *[f"data modify entity @s {field} set from entity {OLD} data.{field}"
     for field in ("Health","Fire","Motion","Air","active_effects","fall_distance")])
fn("history/player_health",
   f"execute store result score #old_hp qg.sys run data get entity {OLD} data.Health 100",
   "execute store result score #hp qg.sys run data get entity @s Health 100",
   "execute if score #old_hp qg.sys = #hp qg.sys run return 0",
   "execute if score #old_hp qg.sys < #hp qg.sys run return run function qgun:history/player_damage",
   "effect give @s minecraft:instant_health 1 4 true",
   "execute store result score #hp qg.sys run data get entity @s Health 100",
   "execute if score #old_hp qg.sys < #hp qg.sys run function qgun:history/player_damage")
fn("history/player_damage",
   "scoreboard players operation #hp qg.sys -= #old_hp qg.sys",
   "execute store result storage qgun:args health.amount double 0.01 run scoreboard players get #hp qg.sys",
   "function qgun:history/damage with storage qgun:args health")
fn("history/damage", "$damage @s $(amount) qgun:rollback")
js("data/qgun/damage_type/rollback.json", {"message_id":"magic","scaling":"never","exhaustion":0.0})
for key in ("bypasses_armor","bypasses_resistance","bypasses_enchantments","bypasses_cooldown","bypasses_shield"):
    path = f"data/minecraft/tags/damage_type/{key}.json"
    data = json.loads(FILES.get(path, '{"values":[]}'))
    data["values"].append("qgun:rollback")
    js(path, data)

