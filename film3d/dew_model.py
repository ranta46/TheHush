# DEW - the only correct Dew model (CANON 12-27 "DEW", RUNBOOK 12-27 model change; built 2027-01-01). Never redesign it.
# A palm-sized duckling ~1/4 of Rook's height: soft pale-yellow down (round body + head, stubby wings), flat orange beak and feet,
# two round black eyes with a white catchlight, half a cracked eggshell worn as a hat (jagged rim). Rides in Rook's coat chest
# pocket (pocket sized to Dew; no other change to Rook). Same house style / materials as Rook (simple shapes, soft plastic).
# Rig (all empties/objects, keyable): DEW_Root (in the pocket), DEW_HeadPivot (turn/tilt/bob: rotation + location z),
# DEW_BeakHinge (beak open: rotation x), DEW_EyeL/R (blink: scale z), DEW_Shell (eggshell wobble: rotation y).
# Use: exec this file inside Blender, then  D = add_dew(bpy.data.objects["Rook"], scene)  -> dict of handles.
#      dew_blink(D, t_sec, fps) / dew_peep(D, t_sec, fps) / dew_bob(D, [t...], fps) / dew_shush_pose(...) key the fixed beats.
import bpy, bmesh, math
from mathutils import Vector

def _mat(name, col, rough=0.8, emit=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF"); b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    return m

def _obj(sc, name, bm, mat, loc, parent, scl=(1, 1, 1), smooth=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); me.materials.append(mat)
    o.parent = parent; o.location = loc; o.scale = scl; return o

def _sph(r, u=16, v=10):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r); return bm

def _emp(sc, name, loc, parent):
    e = bpy.data.objects.new(name, None); sc.collection.objects.link(e); e.parent = parent; e.location = loc; return e

def add_dew(rook, sc):
    for o in list(bpy.data.objects):
        if o.name.startswith("DEW_"): bpy.data.objects.remove(o, do_unlink=True)
    down = _mat("DEW_Down", (1.0, 0.86, 0.42), 0.9, 0.05)
    beakM = _mat("DEW_Beak", (1.0, 0.45, 0.08), 0.5)
    eyeM = _mat("DEW_Eye", (0.01, 0.01, 0.01), 0.2)
    glint = _mat("DEW_Glint", (1.0, 1.0, 1.0), 0.2, 2.0)
    shellM = _mat("DEW_Shell", (0.95, 0.92, 0.82), 0.6)
    coat = bpy.data.materials.get("H_Coat") or _mat("DEW_Coat", (0.1, 0.15, 0.5))
    # the pocket (left chest of Rook's coat, sized to Dew)
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    pocket = _obj(sc, "DEW_Pocket", bm, coat, (0.2, -0.275, 0.66), rook, (0.17, 0.05, 0.13), smooth=False)
    root = _emp(sc, "DEW_Root", (0.2, -0.3, 0.7), rook)
    body = _obj(sc, "DEW_Body", _sph(0.075), down, (0, 0, 0.0), root, (1.0, 0.9, 1.0))
    for sx in (-1, 1):
        _obj(sc, "DEW_Wing%d" % sx, _sph(0.03, 10, 6), down, (sx * 0.068, -0.01, 0.02), root, (0.5, 1.0, 1.2))
    hp = _emp(sc, "DEW_HeadPivot", (0, 0, 0.06), root)
    _obj(sc, "DEW_Head", _sph(0.068), down, (0, -0.005, 0.055), hp)
    _obj(sc, "DEW_BeakTop", _sph(0.03, 12, 6), beakM, (0, -0.072, 0.05), hp, (1.35, 1.1, 0.33))
    bh = _emp(sc, "DEW_BeakHinge", (0, -0.05, 0.043), hp)
    _obj(sc, "DEW_BeakLow", _sph(0.026, 12, 6), beakM, (0, -0.02, -0.004), bh, (1.25, 1.0, 0.28))
    eyes = []
    for sx in (-1, 1):
        e = _obj(sc, "DEW_Eye%d" % sx, _sph(0.013, 10, 8), eyeM, (sx * 0.03, -0.058, 0.075), hp)
        _obj(sc, "DEW_Glint%d" % sx, _sph(0.0042, 6, 4), glint, (0.004, -0.011, 0.005), e)
        eyes.append(e)
    # half a cracked eggshell as a hat, jagged rim
    bm = _sph(0.066, 20, 12)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.004], context="VERTS")
    rim = sorted([v for v in bm.verts if v.co.z < 0.012], key=lambda v: math.atan2(v.co.y, v.co.x))
    for i, v in enumerate(rim): v.co.z += 0.014 if i % 2 else -0.004
    shp = _emp(sc, "DEW_ShellPivot", (0, 0, 0.1), hp)
    shell = _obj(sc, "DEW_Shell", bm, shellM, (0, 0.004, 0.0), shp, (1.0, 1.0, 0.9), smooth=False)
    sol = shell.modifiers.new("solid", "SOLIDIFY"); sol.thickness = 0.006
    shp.rotation_euler = (math.radians(-8), math.radians(10), 0)
    return {"root": root, "head": hp, "beak": bh, "eyes": eyes, "shell": shp, "pocket": pocket, "body": body}

def _k(o, path, f, val, idx):
    getattr(o, path)[idx] = val; o.keyframe_insert(path, index=idx, frame=f)

def dew_blink(D, t, fps=24):
    f = int(round(t * fps)) + 1
    for e in D["eyes"]:
        _k(e, "scale", f - 1, 1.0, 2); _k(e, "scale", f, 0.12, 2); _k(e, "scale", f + 2, 0.12, 2); _k(e, "scale", f + 3, 1.0, 2)

def dew_peep(D, t, fps=24, hold=0.12):
    f = int(round(t * fps)) + 1; g = int(round((t + hold) * fps)) + 1
    _k(D["beak"], "rotation_euler", f - 1, 0.0, 0); _k(D["beak"], "rotation_euler", f, math.radians(32), 0)
    _k(D["beak"], "rotation_euler", g, math.radians(32), 0); _k(D["beak"], "rotation_euler", g + 2, 0.0, 0)
    _k(D["shell"], "rotation_euler", f, math.radians(10), 1); _k(D["shell"], "rotation_euler", f + 2, math.radians(2), 1); _k(D["shell"], "rotation_euler", f + 5, math.radians(10), 1)

def dew_bob(D, times, fps=24):
    hp = D["head"]; z0 = hp.location.z
    for t in times:
        f = int(round(t * fps)) + 1
        _k(hp, "location", f - 1, z0, 2); _k(hp, "location", f, z0 - 0.022, 2); _k(hp, "location", f + 2, z0, 2)

def dew_look(D, keys, fps=24):                                                      # keys: [(t, yaw_deg, tilt_deg)]
    for t, yaw, tilt in keys:
        f = int(round(t * fps)) + 1
        _k(D["head"], "rotation_euler", f, math.radians(yaw), 2); _k(D["head"], "rotation_euler", f, math.radians(tilt), 1)
