HEADER = """namespace qgun;

struct RayArgs { resource particle; }
struct DamageArgs { int points; }
struct SpreadArgs { int yaw; int pitch; }
struct VectorArgs { double x; double y; double z; }
struct RotationArgs { double yaw; double pitch; }
struct ChainArgs { int damage; }
struct HealthArgs { double amount; }
struct RigidArgs { resource id; double x; double y; double z; }
struct Origin { int x; int y; int z; }
struct Origins { Origin overworld; Origin the_nether; Origin the_end; }
struct Sample { resource id; }

storage qgun:args {
    RayArgs ray;
    DamageArgs damage;
    SpreadArgs spread;
    VectorArgs move;
    VectorArgs drift;
    RotationArgs reflect;
    RotationArgs teleport;
    ChainArgs chain;
    HealthArgs health;
    RigidArgs rigid;
    Origins origins;
    Sample sample;
}

function qgun:ray/particle { resource particle; }
function qgun:ray/damage { int points; }
function qgun:ray/spread_macro { int yaw; int pitch; }
function qgun:projectile/move { double x; double y; double z; }
function qgun:projectile/bounce { double x; double y; double z; }
function qgun:reflect/turn { double yaw; double pitch; }
function qgun:portal/teleport { double yaw; double pitch; }
function qgun:portal/drift { double x; double y; double z; }
function qgun:chain/damage { int damage; }
function qgun:history/damage { double amount; }
function qgun:physics/move { double x; double y; double z; }
function qgun:physics/place { resource id; }
function qgun:physics/item { resource id; }
function qgun:dimension/update { resource id; }

entity minecraft:marker where tag = "qgun.snapshot_new" {
    compound data;
}
"""
for dimension in DIMENSIONS:
    HEADER += f"function qgun:dimension/origin/{dimension} {{ int x; int y; int z; }}\n"
for objective in OBJECTIVES + ["control"]:
    HEADER += f"scoreboard qg.{objective}: int;\n"
FILES["data/qgun/header/runtime.hmf"] = HEADER

