from pathlib import Path
import json
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FILES = {}
NAMES = (
    "ハンドガン", "スナイパーライフル", "ボウガン", "ショットガン",
    "サブマシンガン", "アサルトライフル", "リボルバー",
    "グレネードランチャー", "ロケットランチャー", "火炎放射器",
    "レールガン", "ホーミングランチャー", "レーザーガン",
    "チェーンライトニングガン", "ブラックホールガン", "タイムリバースガン",
    "ポータルガン", "ウォーターガン", "フィジックスガン", "ディメンションガン",
)
WEAPONS = (
    "handgun", "sniper", "crossbow", "shotgun", "smg", "assault", "revolver",
    "grenade", "rocket", "flame", "rail", "homing", "laser", "chain", "black_hole",
    "rewind", "portal", "water", "physics", "dimension",
)
DIMENSIONS = ("overworld", "the_nether", "the_end")


def js(path, value):
    FILES[path] = json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def fn(path, *commands):
    FILES[f"data/qgun/function/{path}.mcfunction"] = "\n".join(c.replace("  ", " ") for c in commands) + "\n"


def sel(number):
    return f"if items entity @s weapon.mainhand minecraft:carrot_on_a_stick[minecraft:custom_data~{{qgun:{number}}}]"


def obj(name):
    return f"qg.{name}"


def score(target, name, value):
    return f"scoreboard players set {target} {obj(name)} {value}"


def temp(name):
    return f"qgun.{name}"


def new(entity, tags, position="~ ~ ~", extra=""):
    tag_list = ",".join(f'"{temp(tag)}"' for tag in tags.split())
    return f"summon minecraft:{entity} {position} {{Tags:[{tag_list}]{extra}}}"


def entity(tag, options=""):
    return f"@e[tag={temp(tag)}{(',' + options) if options else ''}]"


js("pack.mcmeta", {"pack": {"description": "QGun — 20 Minecraft weapons", "min_format": [121, 0], "max_format": [121, 0]}})
for hook in ("load", "tick"):
    js(f"data/minecraft/tags/function/{hook}.json", {"values": [f"qgun:{hook}"]})
js("data/qgun/tags/block/pass.json", {"values": ["#minecraft:air", "minecraft:water", "minecraft:lava",
    "minecraft:short_grass", "minecraft:tall_grass", "minecraft:vine", "#minecraft:flowers",
    "minecraft:fire", "minecraft:soul_fire", "minecraft:snow"]})
OBJECTIVES = """click cd held weapon mode burst chamber c0 c1 c2 c3 c4 c5
id sys v age kind owner x y z dx dy dz n hp warm gate burn pulse slot""".split()
fn("load",
   *[f"scoreboard objectives add {obj(s)} " + ("minecraft.used:minecraft.carrot_on_a_stick" if s == "click" else "dummy") for s in OBJECTIVES],
   "scoreboard objectives add qg.control trigger",
   "scoreboard players add #id qg.sys 0", "scoreboard players add #time qg.sys 0",
   score("#100", "sys", 100), score("#2", "sys", 2), score("#3", "sys", 3),
   score("#105", "sys", 105))
fn("tick",
   "scoreboard players add #time qg.sys 1",
   "execute if score #time qg.sys matches 60.. run scoreboard players set #time qg.sys 0",
   "scoreboard players enable @a qg.control",
   "execute as @a at @s run function qgun:input/player",
   *[f"execute in minecraft:{d} run function qgun:world/tick" for d in DIMENSIONS])
fn("input/player",
   "execute unless score @s qg.id matches 1.. run function qgun:input/id",
   "function qgun:portal/player_motion",
   "execute if score @s qg.cd matches 1.. run scoreboard players remove @s qg.cd 1",
   "execute if score @s qg.held matches 1.. run scoreboard players remove @s qg.held 1",
   "scoreboard players add @s qg.mode 0", "scoreboard players add @s qg.burst 0",
   "scoreboard players operation #previous qg.sys = @s qg.weapon",
   score("@s", "weapon", 0),
   *[f"execute {sel(i)} run {score('@s', 'weapon', i)}" for i in range(1,21)],
   "execute unless score #previous qg.sys = @s qg.weapon run function qgun:input/reset",
   "execute if score @s qg.control matches 1..2 run function qgun:input/control",
   "execute if score @s qg.click matches 1.. if score @s qg.weapon matches 1.. run function qgun:input/click",
   score("@s", "click", 0), score("@s", "control", 0),
   "execute if score @s qg.burst matches 1.. unless score @s qg.cd matches 1.. run function qgun:input/burst",
   *[f"execute if score @s qg.weapon matches {i} {mode} if score @s qg.held matches 1.. unless score @s qg.cd matches 1.. run function qgun:input/fire"
     for i, mode in [(5, ""), (6, "if score @s qg.mode matches 2"), (10, ""), (13, ""), (18, "")]])
fn("input/id", "scoreboard players add #id qg.sys 1", "scoreboard players operation @s qg.id = #id qg.sys")
fn("input/reset", score("@s", "burst", 0), score("@s", "held", 0))
fn("input/control",
   "execute if score @s qg.control matches 1 if score @s qg.weapon matches 6 run scoreboard players add @s qg.mode 1",
   "execute if score @s qg.mode matches 3.. run scoreboard players set @s qg.mode 0",
   *[f'execute if score @s qg.control matches 1 if score @s qg.weapon matches 6 if score @s qg.mode matches {i} run title @s actionbar {{text:"{name}"}}'
     for i,name in enumerate(("セミオート", "3点バースト", "フルオート"))],
   "execute if score @s qg.control matches 2 if score @s qg.weapon matches 7 run function qgun:input/reload")
fn("input/reload", *[score("@s", f"c{i}", 1) for i in range(6)], score("@s", "chamber", 0),
   'title @s actionbar {text:"リロード 6 / 6"}')
fn("input/click",
   *[f"execute if score @s qg.weapon matches {i} {mode} run return run {score('@s', 'held', 5)}"
     for i, mode in [(5, ""), (6, "if score @s qg.mode matches 2"), (10, ""), (13, ""), (18, "")]],
   "execute if score @s qg.held matches 1.. run return run scoreboard players set @s qg.held 5",
   score("@s", "held", 5),
   "execute if score @s qg.cd matches 1.. run return 0",
   "execute if score @s qg.weapon matches 6 if score @s qg.mode matches 1 run return run scoreboard players set @s qg.burst 3",
   "function qgun:input/fire")
fn("input/burst", "scoreboard players remove @s qg.burst 1", "function qgun:input/fire")
fn("input/fire",
   "tag @s add qgun.shooter",
   "scoreboard players operation #owner qg.sys = @s qg.id",
   *[f"execute if score @s qg.weapon matches {i} run function qgun:fire/{key}" for i,key in enumerate(WEAPONS,1)],
   "tag @s remove qgun.shooter")
for i, (key, name) in enumerate(zip(WEAPONS, NAMES), 1):
    fn(f"give/{key}", f'give @s minecraft:carrot_on_a_stick[minecraft:custom_data={{qgun:{i}}},minecraft:custom_name={{text:"{name}",italic:false}},minecraft:unbreakable={{}}]')
fn("give/all", *[f"function qgun:give/{key}" for key in WEAPONS])

# All the entry points that cast an instantaneous ray share one bounded traversal.
# #hit is assigned only while a ray runs. Nested callbacks leave it in place.
def ray_start(path, kind, steps, damage, cooldown, particle="crit"):
    fn(path, score("@s", "cd", cooldown),
       f"playsound minecraft:entity.arrow.shoot player @a[distance=..24] ~ ~ ~ 0.6 1.5",
       score("#kind", "sys", kind), score("#range", "sys", steps),
       score("#damage", "sys", damage),
       "data modify storage qgun:args ray set value {particle:\"" + particle + "\"}",
       "execute anchored eyes positioned ^ ^ ^0.4 anchored feet run function qgun:ray/start")

fn("ray/start", "scoreboard players operation #left qg.sys = #range qg.sys",
   "tag @e[tag=qgun.ray_seen,distance=0..] remove qgun.ray_seen",
   score("#solid", "sys", 0), score("#bounce", "sys", 0),
   "function qgun:ray/step",
   "tag @e[tag=qgun.ray_seen,distance=0..] remove qgun.ray_seen")
HITBOX = "@e[tag=!qgun.ray_seen,tag=!qgun.shooter,type=!minecraft:armor_stand,gamemode=!spectator,dx=0,dy=0,dz=0]"
# The gamemode argument would restrict this selector to players. Filter spectators separately.
HITBOX = HITBOX.replace(",gamemode=!spectator", "")
fn("ray/step",
   "scoreboard players remove #left qg.sys 1",
   "execute unless score #left qg.sys matches 0.. run return 0",
   "execute unless loaded ~ ~ ~ run return 0",
   "execute unless block ~ ~ ~ #qgun:pass run return run function qgun:ray/wall",
   score("#solid", "sys", 0),
   "execute if score #left qg.sys matches 0 run function qgun:ray/end",
   "execute if score #left qg.sys matches 0 run return 0",
   "function qgun:ray/particle with storage qgun:args ray",
   "tag @e[tag=qgun.hit,distance=0..] remove qgun.hit",
   f"execute positioned ~-0.49 ~-0.49 ~-0.49 as {HITBOX} if data entity @s HurtTime unless entity @s[gamemode=spectator] run tag @s add qgun.hit",
   "execute if entity @e[tag=qgun.hit,distance=..3] run function qgun:ray/hit",
   "execute if score #left qg.sys matches 1.. positioned ^ ^ ^0.5 run function qgun:ray/step")
fn("ray/particle", "$particle minecraft:$(particle) ~ ~ ~ 0 0 0 0 1 normal @a[distance=..64]")
fn("ray/wall",
   "execute if score #kind qg.sys matches 11 run return run function qgun:ray/penetrate",
   "execute if score #kind qg.sys matches 13 if score #bounce qg.sys matches ..2 run return run function qgun:reflect/check",
   "execute if score #kind qg.sys matches 17 run function qgun:portal/place",
   "execute if score #kind qg.sys matches 19 run function qgun:physics/lift",
   "execute if score #kind qg.sys matches 20 positioned ^ ^ ^-0.7 run function qgun:dimension/open",
   "execute if score #kind qg.sys matches 15 positioned ^ ^ ^-0.7 run function qgun:field/create",
   "execute if score #kind qg.sys matches 18 positioned ^ ^ ^-0.7 run function qgun:water/create")
fn("ray/end",
   "execute if score #kind qg.sys matches 15 run function qgun:field/create",
   "execute if score #kind qg.sys matches 18 run function qgun:water/create",
   "execute if score #kind qg.sys matches 20 run function qgun:dimension/open")
fn("ray/penetrate", "scoreboard players add #solid qg.sys 1",
   "particle minecraft:electric_spark ~ ~ ~ 0.12 0.12 0.12 0.01 2",
   "execute if score #solid qg.sys matches ..8 positioned ^ ^ ^0.5 run function qgun:ray/step")
fn("ray/hit",
   "execute if score #kind qg.sys matches 16 run function qgun:history/restore",
   "execute if score #kind qg.sys matches 14 run function qgun:chain/start",
   "execute if score #kind qg.sys matches 10 as @e[tag=qgun.hit,distance=..3] run scoreboard players set @s qg.burn 50",
   "execute if score #kind qg.sys matches 15 run function qgun:field/create",
   "execute if score #kind qg.sys matches 18 run function qgun:water/create",
   "execute if score #damage qg.sys matches 1.. store result storage qgun:args damage.points int 1 run scoreboard players get #damage qg.sys",
   "execute if score #damage qg.sys matches 1.. run function qgun:ray/damage with storage qgun:args damage",
   "tag @e[tag=qgun.hit,distance=..3] add qgun.ray_seen",
   "tag @e[tag=qgun.hit,distance=..3] remove qgun.hit",
   "execute unless score #kind qg.sys matches 10..11 unless score #kind qg.sys matches 13 run scoreboard players set #left qg.sys 0")
fn("ray/damage",
   "$execute if entity @a[tag=qgun.shooter,limit=1] as @e[tag=qgun.hit,distance=..3] run damage @s $(points) qgun:shot by @a[tag=qgun.shooter,limit=1]",
   "$execute unless entity @a[tag=qgun.shooter,limit=1] as @e[tag=qgun.hit,distance=..3] run damage @s $(points) qgun:shot")
ray_start("fire/handgun", 1, 97, 7, 7)
ray_start("fire/smg", 5, 73, 4, 3)
ray_start("fire/assault", 6, 125, 6, 4)
ray_start("fire/rail", 11, 157, 17, 34, "electric_spark")
ray_start("fire/laser", 13, 97, 3, 3, "end_rod")
ray_start("fire/chain", 14, 81, 0, 20, "electric_spark")
ray_start("fire/black_hole", 15, 49, 0, 100, "reverse_portal")
ray_start("fire/rewind", 16, 81, 0, 36, "enchant")
ray_start("fire/portal", 17, 97, 0, 12, "portal")
ray_start("fire/physics", 19, 33, 0, 15, "poof")
ray_start("fire/dimension", 20, 65, 0, 50, "reverse_portal")
ray_start("fire/water", 18, 21, 0, 7, "splash")
ray_start("ray/pellet", 4, 49, 3, 21)
ray_start("ray/flame", 10, 17, 0, 4, "small_flame")
fn("fire/shotgun",
   *["function qgun:ray/spread"] * 7)
fn("ray/spread",
   "execute store result storage qgun:args spread.yaw int 1 run random value -9..9",
   "execute store result storage qgun:args spread.pitch int 1 run random value -7..7",
   "function qgun:ray/spread_macro with storage qgun:args spread")
fn("ray/spread_macro", "$execute rotated ~$(yaw) ~$(pitch) run function qgun:ray/pellet")
fn("fire/flame", *[f"execute rotated ~{a} ~ run function qgun:ray/flame" for a in (-20,-10,0,10,20)])
ray_start("ray/revolver", 7, 105, 10, 9)
fn("fire/revolver",
   "execute unless score @s qg.chamber matches 0..5 run function qgun:input/reload",
   *[f"execute if score @s qg.chamber matches {i} if score @s qg.c{i} matches 1 run function qgun:ray/revolver" for i in range(6)],
   'execute unless score @s qg.cd matches 1.. run playsound minecraft:block.lever.click player @s ~ ~ ~ 1 0.7',
   *[f"execute if score @s qg.chamber matches {i} run {score('@s', f'c{i}', 0)}" for i in range(6)],
   "scoreboard players add @s qg.chamber 1",
   "execute if score @s qg.chamber matches 6.. run scoreboard players set @s qg.chamber 0",
   score("#rounds", "sys", 0),
   *[f"scoreboard players operation #rounds qg.sys += @s qg.c{i}" for i in range(6)],
   'title @s actionbar [{text:"残弾 "},{score:{name:"#rounds",objective:"qg.sys"}},{text:" / 6"}]')


for mod in ("projectiles", "fields", "advanced", "dimension", "hmf"):
    source = ROOT / "src" / f"{mod}.py"
    exec(compile(source.read_text(encoding="utf-8"), str(source), "exec"))

for path, content in FILES.items():
    if path.endswith(".mcfunction"):
        for ref in re.findall(r"\bfunction qgun:([a-z0-9_/]+)", content):
            assert f"data/qgun/function/{ref}.mcfunction" in FILES, (path, ref)
    elif path.endswith((".json", ".mcmeta")):
        json.loads(content)

with zipfile.ZipFile(ROOT / "qgun-26.3.zip", "w", zipfile.ZIP_DEFLATED) as pack:
    for name, data in sorted(FILES.items()):
        pack.writestr(name, data)
        editable = ROOT / "datapack" / name
        editable.parent.mkdir(parents=True, exist_ok=True)
        editable.write_text(data, encoding="utf-8", newline="\n")
print(f"{len(FILES)} resources (20 weapons)")








