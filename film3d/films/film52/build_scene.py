# GLOAMRUN 3D Film 57 "Under the Roof" (VERTICAL short, 27.0 s, LOOP). ROOK'S LOG - NIGHT 8. Dew in every film (CANON 12-27).
# New place: BIRCH HALT - a tiny snowy station among white birches: an icy platform, a short wooden roof over its far half, a lamp post.
# NEW OPENER (DATA RULE 4 test): frame 0 = the Hush's lit face, close, eyes into the lens, no burned hook; the moving seat POV comes at 1.0 s.
# ONE THING TO GET BACK (a sleeping girl's red toy horse, thrown out by the brake jolt, slides down the icy platform) + FACE ON EVERY LINE
# + STEPS (5) + NOBODY THANKS HIM (she sleeps through the hand-back; only Dew and you saw) + DEW's beats + HONEST KEY + LONELY CALL.
# Clever move (new): "It can't see under a roof." - the Hush looks down from above, so under the halt roof Rook's blinks cost no step
# (two blinks under the roof, no boom). The toy lies 1.6 m past the roof's end: the halt lamp dies - step 4 at the roof's edge -
# Dew's peep -> wing-tip: "...Don't move." He dashes out, grabs it under its face, runs back under the roof (blink, no step), out -
# blink - step 5 lands on the platform right behind him; the car is already going, past it, frozen in the halt light.
# Run INSIDE Blender on hush_lookdev.blend.
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film52"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 649; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
F = lambda s: int(round(s * FPS)) + 1
LOOP_T = 26.0
END_T = (END - 1) / FPS                                                             # 27.0
def M(name): return bpy.data.materials[name]
def newM(name, col, emit=0.0, rough=0.6, metal=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF"); b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit; return m
def mk(name, bm, mat, loc=(0, 0, 0), rot=(0, 0, 0), scl=(1, 1, 1), parent=None, smooth=False):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); me.materials.append(mat)
    o.location = loc; o.rotation_euler = rot; o.scale = scl
    if parent: o.parent = parent
    return o
def cyl(r1, r2, d, seg=16):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r1, radius2=r2, depth=d); return bm
def sph(r, u=12, v=8):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r); return bm
def empty(name, loc=(0, 0, 0), parent=None):
    e = O.get(name) or bpy.data.objects.new(name, None)
    if e.name not in sc.collection.objects: sc.collection.objects.link(e)
    e.location = loc; e.parent = parent; return e
def key(o, path, frame, val, idx=-1):
    if idx >= 0:
        getattr(o, path)[idx] = val; o.keyframe_insert(path, index=idx, frame=frame)
    else:
        setattr(o, path, val); o.keyframe_insert(path, frame=frame)
def fcurves_of(idb):
    ad = idb.animation_data
    if not ad or not ad.action: return []
    try:
        return list(ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves)
    except Exception:
        return list(getattr(ad.action, "fcurves", []))
def interp(idb, mode="LINEAR"):
    for fc in fcurves_of(idb):
        for kp in fc.keyframe_points: kp.interpolation = mode
lin = lambda o: interp(o, "LINEAR")
def light(name, typ, energy, col, loc, parent=None, size=1.0, shadow=False):
    d = bpy.data.lights.new(name, typ); d.energy = energy; d.color = col
    if typ == "AREA": d.size = size
    if typ == "SPOT": d.spot_size = math.radians(55)
    try: d.use_shadow = shadow
    except Exception: pass
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc; o.parent = parent; return o
def keyE(lt, ks, mode="LINEAR"):
    for t, e in ks: lt.data.energy = e; lt.data.keyframe_insert("energy", frame=F(t))
    interp(lt.data, mode)
def keyval(sock, idb, ks, mode="LINEAR"):
    for t, v in ks: sock.default_value = v; sock.keyframe_insert("default_value", frame=F(t))
    interp(idb, mode)
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rot in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[0], 3, "X") @ Matrix.Rotation(rot[1], 3, "Z"), verts=g)
        bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)


# ---------------- clean previous build ----------------
for o in list(bpy.data.objects):
    if o.name.startswith(("S_", "L_", "Cam_", "T_", "V_", "Peek", "LF_")): bpy.data.objects.remove(o, do_unlink=True)
for o in list(sc.collection.all_objects):
    if o.animation_data: o.animation_data_clear()
sc.timeline_markers.clear()
for n in ("HCam", "MoonDisc", "MaskLight", "WarmRim", "SignalGlow"):
    if n in O: bpy.data.objects.remove(O[n], do_unlink=True)
for o in list(bpy.data.objects):                                                    # hide the toy train + rails of the base file
    if o.name.startswith(("Rail", "GroundLetter", "Car", "Cab", "Wheel", "Boiler", "Stack", "Lamp")) and not o.name.startswith("CarI"):
        o.hide_render = True; o.hide_viewport = True
rr = random.Random(5757)

# ---------------- timing ----------------
TB, TS = 0.9, 2.2                                                                   # brakes on -> stopped at the halt
V0 = 6.0; ADEC = V0 / (TS - TB)
JOLT = 1.6; LAND = 2.1; SLID = 3.5                                                  # the toy horse flies out of her lap, slides down the icy platform
STEP1, STEP2, STEP3 = 1.0, 2.2, 5.7
DARK0, DARK1 = 9.6, 10.0                                                            # the halt lamp dies: black
STEP4 = 9.8
STEP5 = 13.6
GO = 14.5; A2 = 5.0
ALLSTEP = [STEP1, STEP2, STEP3, STEP4, STEP5]
BLINKSTEP = [STEP1, STEP2, STEP3, STEP5]
NOSTEP = [8.1, 13.0]                                                                # blinks UNDER THE ROOF: it cannot see them - no step
BL = 0.15
GRAB = 12.0; RET0, RET1 = 17.9, 18.3
TURN0, TURN1 = 18.45, 18.95                                                         # she turns over in her sleep, never knows
TICKS = [22.10, 22.22, 22.34]                                                       # HONEST KEY (same as Films 48-56)
SOFTTICK = 19.3; SLOWTICK = 25.9
def rem(t):
    if t < TB: return V0 * (TB - t) + V0 * V0 / (2 * ADEC)
    if t < TS: v = V0 - ADEC * (t - TB); return v * v / (2 * ADEC)
    return 0.0
def W(t):                                                                           # world offset along y (the world slides -y while the car moves +y)
    if t >= LOOP_T: return rem(t - END_T - 1.0 / FPS)                               # tail = the moving approach of frame 0 (seamless loop)
    if t < TS: return rem(t)
    if t < GO: return 0.0
    u = t - GO
    return -(0.5 * A2 * u * u if u < 3.0 else 0.5 * A2 * 9 + A2 * 3 * (u - 3.0))
def in_bl(t, starts):
    for s in starts:
        if s - BL <= t < s: return True
    return False
EXTRA = sorted({0.0, END_T, LOOP_T, DARK0, STEP4, DARK1, 11.0, GO} | {s - BL for s in BLINKSTEP + NOSTEP} | {s for s in BLINKSTEP + NOSTEP})
def ksF(e0, fn):
    return [(t, e0 * fn(t)) for t in EXTRA if 0.0 <= t <= END_T]
def world_f(t):
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if in_bl(t, BLINKSTEP): return 0.5
    if DARK1 <= t < 11.0: return 0.55
    return 1.0
def lamp_f(t):
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.15
    return 0.35 if in_bl(t, BLINKSTEP) else 1.0
def halt_f(t):                                                                      # the halt's lamp post + roof lamp
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < 11.0: return 0.35
    return 0.45 if in_bl(t, BLINKSTEP) else 1.0
def face_f(t):
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if in_bl(t, BLINKSTEP): return 0.06
    if DARK1 <= t < 11.0: return 0.45
    return 1.0
def hl(t):
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if in_bl(t, BLINKSTEP): return 0.4
    return 1.0

# ---------------- the open summer car (floor z=0, front y=+3) ----------------
CW, CL_, RZ = 1.3, 3.0, 2.5
wood = newM("S_Wood", (0.26, 0.1, 0.05), rough=0.6); woodD = newM("S_WoodDark", (0.09, 0.04, 0.02), rough=0.6)
paint = newM("S_CarRed", (0.32, 0.05, 0.04), rough=0.5); brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9)
iron = newM("S_Iron", (0.04, 0.04, 0.045), rough=0.5, metal=0.6); roofM = newM("S_Roof", (0.16, 0.2, 0.12), rough=0.8)
pboxes("S_Floor", woodD, [((0, 0, -0.06), (2 * CW, 2 * CL_, 0.12), (0, 0))])
pboxes("S_Sides", paint, [((sx * CW, 0, 0.28), (0.08, 2 * CL_, 0.56), (0, 0)) for sx in (-1, 1)] + [((0, -CL_, 0.28), (2 * CW, 0.08, 0.56), (0, 0))])
pboxes("S_Rails", brass, [((sx * CW, 0, 1.0), (0.05, 2 * CL_, 0.05), (0, 0)) for sx in (-1, 1)] + [((0, CL_, 1.0), (2 * CW, 0.05, 0.05), (0, 0))])
pboxes("S_FrontLow", paint, [((0, CL_, 0.5), (2 * CW, 0.08, 0.1), (0, 0))])
pboxes("S_Posts", woodD, [((sx * (CW - 0.02), sy, RZ / 2), (0.09, 0.09, RZ), (0, 0)) for sx in (-1, 1) for sy in (-2.9, -0.5, 1.5, 2.9)] +
       [((sx * CW, yy, 0.78), (0.04, 0.04, 0.44), (0, 0)) for sx in (-1, 1) for yy in (-2.2, -1.5, -0.8, 0.2, 0.9, 2.2)])
pboxes("S_Roof", roofM, [((0, 0, RZ + 0.05), (2 * CW + 0.4, 2 * CL_ + 0.4, 0.1), (0, 0))])
pboxes("S_RoofTrim", brass, [((0, sy * (CL_ + 0.2), RZ - 0.02), (2 * CW + 0.4, 0.04, 0.06), (0, 0)) for sy in (-1, 1)])
pboxes("S_Deck", wood, [((0, 2.4, 0.22), (2 * CW - 0.1, 1.2, 0.44), (0, 0))])
BENCH = []
for yb in (0.75, -0.95, -2.45):
    for sx in (-1, 1):
        cx = sx * 0.66
        BENCH += [((cx, yb, 0.44), (0.95, 0.42, 0.06), (0, 0)), ((cx, yb - 0.22, 0.75), (0.95, 0.05, 0.6), (0, 0)), ((cx, yb, 0.2), (0.9, 0.35, 0.4), (0, 0))]
pboxes("S_Benches", wood, BENCH)
pboxes("S_Bogies", iron, [((0, sy, -0.45), (1.6, 1.4, 0.5), (0, 0)) for sy in (-1.9, 1.9)])
for sy in (-2.4, -1.4, 1.4, 2.4):
    for sx in (-0.72, 0.72):
        bm_ = cyl(0.42, 0.42, 0.1, 16); bmesh.ops.rotate(bm_, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, "Y"), verts=bm_.verts)
        mk("S_Wheel_%d_%d" % (int(sy * 10), int(sx * 10)), bm_, iron, (sx, sy, -0.55))
bulbM = newM("S_Bulb", (1.0, 0.72, 0.35), emit=9.0); bulbM.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.1, 0.08, 0.05, 1)
LANP = []; LANL = []
for i, (x, y, z) in enumerate(((-0.95, 1.95, RZ), (0.8, -1.6, RZ))):
    pv = empty("S_LanPivot%d" % i, (x, y, z))
    mk("S_LanRod%d" % i, cyl(0.012, 0.012, 0.3, 6), brass, (0, 0, -0.15), parent=pv)
    mk("S_LanCap%d" % i, cyl(0.02, 0.12, 0.1, 12), brass, (0, 0, -0.33), parent=pv)
    mk("S_LanGlass%d" % i, cyl(0.09, 0.09, 0.2, 12), bulbM, (0, 0, -0.48), parent=pv)
    mk("S_LanBase%d" % i, cyl(0.11, 0.11, 0.04, 12), brass, (0, 0, -0.6), parent=pv)
    LANL.append(light("S_LanL%d" % i, "POINT", 70, (1.0, 0.7, 0.4), (0, 0, -0.5), pv)); LANP.append(pv)

# ---------------- passengers: the girl ASLEEP (front row left, platform side) + a boy watching the other window ----------------
skinM = newM("S_GirlSkin", (0.85, 0.62, 0.5), rough=0.6); eyeM = newM("S_GirlEye", (0.01, 0.01, 0.01), rough=0.3)
blanketM = newM("S_Blanket", (0.2, 0.32, 0.55), rough=0.9)
def passenger(nm, x, y, coat, hat, scarf, asleep):
    P = empty("S_" + nm, (x, y, 0.47))
    cM = newM("S_%sCoat" % nm, coat, rough=0.8); hM = newM("S_%sHat" % nm, hat, rough=0.9); sM = newM("S_%sScarf" % nm, scarf, rough=0.9)
    mk("S_%sBody" % nm, sph(0.27), cM, (0, 0, 0.27), scl=(1.0, 0.9, 1.15), parent=P, smooth=True)
    mk("S_%sLegs" % nm, sph(0.12), cM, (0, 0.28, 0.08), scl=(1.6, 1.6, 0.8), parent=P, smooth=True)
    mk("S_%sHead" % nm, sph(0.2), skinM, (0, 0.02, 0.68), parent=P, smooth=True)
    mk("S_%sHatM" % nm, sph(0.215), hM, (0, 0.0, 0.74), scl=(1, 1, 0.75), parent=P, smooth=True)
    mk("S_%sPom" % nm, sph(0.07), sM, (0, -0.02, 0.92), parent=P, smooth=True)
    bm_ = bmesh.new(); bmesh.ops.create_cone(bm_, cap_ends=True, segments=16, radius1=0.2, radius2=0.19, depth=0.1); mk("S_%sScarfM" % nm, bm_, sM, (0, 0.01, 0.5), parent=P, smooth=True)
    for sx in (-1, 1):
        mk("S_%sEye%d" % (nm, sx), sph(0.025, 8, 6), eyeM, (sx * 0.07, 0.19, 0.66 if asleep else 0.68), scl=(1.3, 1, 0.22) if asleep else (1, 1, 1), parent=P, smooth=True)
        mk("S_%sArm%d" % (nm, sx), sph(0.08), cM, (sx * 0.16, 0.2, 0.32), scl=(0.9, 1.9, 0.9), parent=P, smooth=True)
    return P
GX, GY = -0.72, 0.78
GIRL = passenger("Girl", GX, GY, (0.36, 0.2, 0.09), (0.1, 0.42, 0.16), (0.85, 0.15, 0.1), True)
mk("S_GirlBlanket", sph(0.3), blanketM, (0, 0.18, 0.12), scl=(1.15, 0.9, 0.45), parent=GIRL, smooth=True)
BOY = passenger("Boy", 0.66, 0.78, (0.12, 0.22, 0.3), (0.5, 0.35, 0.1), (0.9, 0.8, 0.3), False)
key(BOY, "rotation_euler", 1, math.radians(-75), 2)                                 # the boy watches the far window the whole time
for t, a, b in ((0, 0, 12), (TURN0, 0, 12), (TURN1, 38, -10), (LOOP_T - 0.01, 38, -10), (LOOP_T, 0, 12)):
    key(GIRL, "rotation_euler", F(t), math.radians(a), 2); key(GIRL, "rotation_euler", F(t), math.radians(b), 1)   # asleep, head leaned; turns over
interp(GIRL, "BEZIER")
LAP = Vector((0.0, 0.3, 0.3))
def girl_rot(t):
    if t < TURN0 or t >= LOOP_T: return 0.0
    if t >= TURN1: return 38.0
    u = (t - TURN0) / (TURN1 - TURN0); u = u * u * (3 - 2 * u); return 38.0 * u
def lap_w(t):
    return Vector((GX, GY, 0.47)) + Matrix.Rotation(math.radians(girl_rot(t)), 3, "Z") @ LAP

# ---------------- outside: the WORLD (snow, rails, the BIRCH HALT: platform, roof, lamp post; birches, footprints, puffs) ----------------
WORLD = empty("S_World", (0, 0, 0))
GZ = -1.0
G = O["Ground"]; G.location = (0, 0, GZ); G.scale = (G.scale[0] * 8, G.scale[1] * 8, 0.1)
snowM = newM("S_Snow", (0.72, 0.78, 0.92), rough=0.9); G.data.materials.clear(); G.data.materials.append(snowM)
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
pboxes("S_TrackRails", railM, [((sx * 0.72, 20, GZ + 0.07), (0.07, 320, 0.06), (0, 0)) for sx in (-1, 1)], parent=WORLD)
pboxes("S_Sleepers", sleepM, [((0, -140.0 + k * 0.9, GZ + 0.03), (2.1, 0.24, 0.05), (0, 0)) for k in range(356)], parent=WORLD)
stoneM = newM("S_PlatStone", (0.3, 0.29, 0.31), rough=0.85); edgeM = newM("S_PlatEdge", (0.75, 0.62, 0.2), rough=0.6)
platSnow = newM("S_PlatSnow", (0.74, 0.8, 0.94), rough=0.35)                        # icy, slick: the toy slides
pboxes("S_Platform", stoneM, [((-3.3, 5.0, GZ / 2), (3.6, 22.0, -GZ), (0, 0))], parent=WORLD)          # x -1.5..-5.1, y -6..16, top z = 0
pboxes("S_PlatTop", platSnow, [((-3.35, 5.0, 0.005), (3.3, 22.0, 0.02), (0, 0))], parent=WORLD)
pboxes("S_PlatEdge", edgeM, [((-1.62, 5.0, 0.012), (0.12, 22.0, 0.03), (0, 0))], parent=WORLD)
# the ROOF (canopy) over the far half of the platform: y 4.0 .. 9.4 - the clever move ("It can't see under a roof.")
canM = newM("S_Canopy", (0.2, 0.08, 0.05), rough=0.7); canSnow = newM("S_CanSnow", (0.82, 0.86, 0.96), rough=0.9)
pboxes("S_CanRoof", canM, [((-3.25, 6.7, 2.45), (3.3, 5.4, 0.12), (0, 0))], parent=WORLD)
pboxes("S_CanSnowTop", canSnow, [((-3.25, 6.7, 2.58), (3.2, 5.3, 0.16), (0, 0))], parent=WORLD)
pboxes("S_CanPosts", woodD, [((-4.75, yy, 1.2), (0.12, 0.12, 2.4), (0, 0)) for yy in (4.2, 6.7, 9.2)] +
       [((-4.0, yy, 2.2), (1.5, 0.08, 0.08), (math.radians(-18), 0)) for yy in (4.2, 6.7, 9.2)], parent=WORLD)
pboxes("S_CanTrim", brass, [((-1.6, 6.7, 2.38), (0.05, 5.4, 0.06), (0, 0))], parent=WORLD)
pboxes("S_PlatBench", wood, [((-4.3, 5.6, 0.42), (0.45, 1.4, 0.06), (0, 0)), ((-4.5, 5.6, 0.7), (0.05, 1.4, 0.5), (0, 0)), ((-4.3, 5.6, 0.2), (0.4, 1.3, 0.4), (0, 0))], parent=WORLD)
pboxes("S_NameBoard", woodD, [((-4.9, 2.2, 1.4), (0.06, 1.6, 0.45), (0, 0)), ((-4.9, 1.6, 0.6), (0.06, 0.06, 1.2), (0, 0)), ((-4.9, 2.8, 0.6), (0.06, 0.06, 1.2), (0, 0))], parent=WORLD)
pboxes("S_LampPost", iron, [((-4.6, 10.2, 1.5), (0.1, 0.1, 3.0), (0, 0)), ((-4.35, 10.2, 3.0), (0.5, 0.06, 0.06), (0, 0))], parent=WORLD)
haltGlass = newM("S_HaltGlass", (1.0, 0.75, 0.4), emit=8.0)
mk("S_HaltLampGlass", cyl(0.12, 0.09, 0.26, 12), haltGlass, (-4.1, 10.2, 2.82), parent=WORLD)
HALTL = light("S_HaltLampL", "POINT", 160, (1.0, 0.72, 0.42), (-4.1, 10.2, 2.6), WORLD)
ROOFL = light("S_RoofLampL", "POINT", 55, (1.0, 0.7, 0.42), (-3.0, 6.7, 2.2), WORLD)
mk("S_RoofLampGlass", cyl(0.08, 0.08, 0.14, 10), haltGlass, (-3.0, 6.7, 2.3), parent=WORLD)
# birches (white trunks, dark marks) - clear of the Hush's path (x -4 .. -9, y 0 .. 34)
birchM = newM("S_Birch", (0.78, 0.78, 0.74), rough=0.8); markM = newM("S_BirchMark", (0.03, 0.03, 0.03), rough=0.9)
bmB = bmesh.new(); bmM = bmesh.new()
for k in range(150):
    x = rr.uniform(-70, 70); yv = rr.uniform(-140, 190); h = rr.uniform(5, 12)
    if abs(x) < 7: x += 12 * (1 if x >= 0 else -1)
    if -12 < x < -3 and -8 < yv < 38: x = rr.uniform(-40, -14)
    rr_ = rr.uniform(0.1, 0.2)
    g = bmesh.ops.create_cone(bmB, cap_ends=True, segments=7, radius1=rr_, radius2=rr_ * 0.6, depth=h)["verts"]
    bmesh.ops.translate(bmB, vec=(x, yv, GZ + h / 2), verts=g)
    for j in range(4):
        z = GZ + rr.uniform(0.5, h * 0.8)
        g = bmesh.ops.create_cone(bmM, cap_ends=True, segments=7, radius1=rr_ * 1.04, radius2=rr_ * 1.04, depth=rr.uniform(0.05, 0.14))["verts"]
        bmesh.ops.translate(bmM, vec=(x, yv, z), verts=g)
mk("S_Birches", bmB, birchM).parent = WORLD; mk("S_BirchMarks", bmM, markM).parent = WORLD
pineM = newM("S_Pine", (0.02, 0.045, 0.035), rough=1)
bm = bmesh.new()
for k in range(70):
    x = rr.uniform(-80, 80); yv = rr.uniform(40, 200); h = rr.uniform(5, 11)
    if abs(x) < 9: x += 14 * (1 if x >= 0 else -1)
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, yv, GZ + h * (0.25 + lv * 0.22)), verts=g)
mk("S_Pines", bm, pineM).parent = WORLD
fpM = newM("S_FootPrint", (0.01, 0.015, 0.04), rough=1.0)
puffM = newM("S_Puff", (0.8, 0.85, 0.95), emit=0.2, rough=0.9)
#     foot world (x, y, z, rot): 1 beside the platform end, 2 closer, 3 in front of the roof, 4 at the roof's end, 5 on the platform by the car
FP = [(-7.5, 22.5, GZ + 0.1, 12), (-7.8, 17.5, GZ + 0.1, -4), (-6.9, 12.6, GZ + 0.1, 8), (-5.9, 11.6, GZ + 0.1, 20), (-3.6, -0.5, 0.03, 30)]
for i, (fx, fy, fz, fr) in enumerate(FP):
    bm = bmesh.new()
    g = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=6, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(1.0, 1.8, 0.05), verts=g)
    for tx in (-0.45, 0.0, 0.45):
        g = bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=5, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(0.24, 0.33, 0.05), verts=g)
        bmesh.ops.translate(bm, vec=(tx * 1.25, 2.05, 0), verts=g)
    sc_ = 0.75 if i == 4 else 1.0
    o = mk("S_Foot%d" % i, bm, fpM, (fx, fy, fz), (0, 0, math.radians(180 + fr)), (sc_, sc_, 1), parent=WORLD, smooth=True)
    t_on = ALLSTEP[i]; s0 = o.scale.copy()
    for t, s in ((0, 0.001), (t_on - 0.01, 0.001), (t_on, 1.0), (LOOP_T - 0.01, 1.0), (LOOP_T, 0.001)):
        key(o, "scale", F(t), Vector((s0.x * s, s0.y * s, s0.z * s)))
    interp(o, "CONSTANT")
    for k in range(8):
        a = k / 8 * 2 * math.pi + rr.uniform(-0.3, 0.3); r0 = rr.uniform(1.4, 2.3); hz = rr.uniform(0.8, 1.8); z = fz - 0.08
        c_ = mk("S_Puff%d_%d" % (i, k), sph(rr.uniform(0.2, 0.38), 8, 5), puffM, (fx, fy, z), parent=WORLD, smooth=True)
        p0 = Vector((fx + math.cos(a) * 0.6, fy + math.sin(a) * 0.6, z + 0.1)); p1 = Vector((fx + math.cos(a) * r0, fy + math.sin(a) * r0, z + hz))
        p2 = Vector((fx + math.cos(a) * r0 * 1.3, fy + math.sin(a) * r0 * 1.3, z + 0.2))
        for t, p, s in ((0, p0, 0.001), (t_on - 0.01, p0, 0.001), (t_on, p0, 1.0), (t_on + 0.3, p1, 1.2), (t_on + 0.9, p2, 0.6), (t_on + 1.2, p2, 0.001), (END_T, p0, 0.001)):
            key(c_, "location", F(t), p); key(c_, "scale", F(t), Vector((s, s, s)))
        lin(c_)
# roof snow shakes down at step 4 (right beside the roof's end) - a white curtain in the black
flakeM = newM("S_Flake", (0.85, 0.9, 1.0), emit=0.35, rough=0.9)
for k in range(26):
    x0 = rr.uniform(-4.6, -1.7); y0 = rr.uniform(8.2, 9.4)
    c_ = mk("S_Fall%d" % k, sph(rr.uniform(0.05, 0.12), 6, 4), flakeM, (x0, y0, 2.6), parent=WORLD, smooth=True)
    d0 = rr.uniform(0.0, 0.25); z1 = rr.uniform(-0.05, 0.3)
    for t, z, s in ((0, 2.6, 0.001), (STEP4 + d0 - 0.01, 2.6, 0.001), (STEP4 + d0, 2.55, 1.0), (STEP4 + d0 + 1.1, z1, 1.0), (STEP4 + d0 + 1.6, z1, 0.001), (END_T, 2.6, 0.001)):
        key(c_, "location", F(t), Vector((x0, y0, z))); key(c_, "scale", F(t), Vector((s, s, s)))
    interp(c_, "LINEAR")
for f in range(1, END + 1):
    key(WORLD, "location", f, W((f - 1) / FPS), 1)
interp(WORLD, "CONSTANT")
# LANTERNFOLD egg (new place): on the snowy front corner of the halt roof (11.1-14.5 s)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (-1.85, 4.3, 2.72), size=0.22)
    EGG.parent = WORLD
except Exception as e:
    print("egg failed", e)

# ---------------- sky / moon ----------------
EL = math.radians(26.0); AZ = math.radians(120)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.12, 0.14, 0.29, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.2; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass

# ---------------- ROOK ----------------
O["Rook"].parent = None
R = O["Rook"]
DECK = Vector((0.35, 2.5, 0.44))
def lerp(a, b, u): u = max(0.0, min(1.0, u)); return a + (b - a) * u
def hop(a, b, u, h): p = lerp(a, b, u); p.z += h * 4 * u * (1 - u); return p
P0 = Vector((-1.0, 2.2, 0.44)); P1 = Vector((-2.2, 3.0, 0.0)); P2 = Vector((-3.0, 7.8, 0.0)); P3 = Vector((-3.0, 9.2, 0.0))
TOYP = Vector((-3.0, 11.0, 0.03)); PT = Vector((-3.0, 10.75, 0.0)); P1b = Vector((-2.2, 3.2, 0.0))
P4 = Vector((-0.6, 1.95, 0.44)); P5 = Vector((-0.3, 2.4, 0.44)); P6 = Vector((-0.6, 2.75, 0.44))
def rbase(t):
    if t >= LOOP_T or t < 4.1: return DECK.copy()
    if t < 5.2: return P0.copy()
    if t < 5.45: return hop(P0, P1, (t - 5.2) / 0.25, 0.4)
    if t < 6.9: return lerp(P1, P2, (t - 5.45) / 1.45)
    if t < 8.3: return P2.copy()
    if t < 9.3: return lerp(P2, P3, (t - 8.3) / 1.0)
    if t < 11.5: return P3.copy()
    if t < 11.85: return lerp(P3, PT, (t - 11.5) / 0.35)
    if t < 12.2: return PT.copy()
    if t < 13.35: return lerp(PT, P1b, (t - 12.2) / 1.15)
    if t < 13.62: return P1b.copy()
    if t < 13.9: return hop(P1b, P0, (t - 13.62) / 0.28, 0.5)
    if t < 17.6: return P0.copy()
    if t < 20.7: return P4.copy()
    if t < 23.75: return P5.copy()
    return P6.copy()
def rpos(t):
    p = rbase(t)
    walking = (8.3 <= t < 9.3); running = (5.45 <= t < 6.9) or (11.5 <= t < 11.85) or (12.2 <= t < 13.35)
    if walking: p.z += 0.04 * abs(math.sin(t * math.pi * 6))
    if running: p.z += 0.08 * abs(math.sin(t * math.pi * 8))
    for s in ALLSTEP:
        if 0 <= t - s < 0.12 and (t < GO or t >= LOOP_T): p.z += 0.05
    if (t < TS or t >= LOOP_T) and int(t * 12) % 2: p.z += 0.01
    return p
for f in range(1, END + 1): key(R, "location", f, rpos((f - 1) / FPS))
interp(R, "LINEAR")
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
DEW = None
try:
    dsrc = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/dew_model.py",
                                                         headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(dsrc, globals())
    DEW = add_dew(R, sc)
    for t_ in (1.05, 3.1, 5.0, 7.3, 14.9, 21.0, 26.3): dew_blink(DEW, t_)             # (a) blinks at the footprint - does not flinch
    dew_peep(DEW, 10.0, hold=0.9)                                                    # (b) opens its beak to peep -> Rook's wing-tip shushes it
    dew_bob(DEW, TICKS)                                                              # (c) bobs on the three honest-key ticks
    dew_peep(DEW, 23.65)                                                             # (c) + one tiny peep after "...Not a word."
    dew_peep(DEW, 25.6)                                                              # (d) WISH: the only answer from the dark
    dew_look(DEW, [(0, 0, 0), (1.7, -30, 10), (2.6, 0, 0), (10.0, 0, -15), (11.2, 0, 0), (17.6, 0, 12), (18.9, 0, 0), (19.0, 0, 22), (20.0, 0, 22), (20.4, 0, 0),
                   (24.2, 20, -10), (25.6, 0, 8), (LOOP_T, 0, 0)])                    # 19.0-20.0: Dew's head tilt at the sleeping girl (only Dew and you saw)
except Exception as e:
    print("DEW failed", e)
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None; FILL = O["Fill"]; FILL.location = (0.9, -1.4, 2.2); FILL.data.energy = 25
YAW = [(0, 0), (4.1, 9), (5.2, 196), (6.9, 20), (8.3, 196), (9.3, 16), (11.5, 196), (12.2, 8), (13.62, 0), (14.45, 0), (20.7, 100), (23.75, 200), (LOOP_T, 0)]
for t, a in YAW: key(R, "rotation_euler", F(t), math.radians(a), 2)
interp(R, "CONSTANT")
HY = [(0, 0), (1.0, -25), (1.6, -25), (1.75, -60), (2.5, -60), (2.6, 0), (4.1, 0), (4.6, 0), (4.75, 20), (5.2, 0), (9.9, 0), (10.05, 25), (11.1, 25), (11.2, 0),
      (18.8, -22), (19.45, -22), (19.5, 0), (19.72, 0), (19.77, -22), (19.82, 0),
      (20.7, -35), (21.9, -35), (22.0, 70), (22.6, 70), (22.72, -62), (23.6, -62), (23.75, 0), (25.9, 0), (LOOP_T, 0)]
HPt = [(0, -6), (2.6, -4), (3.55, -4), (4.1, 0), (4.9, 0), (5.0, 14), (5.15, 0), (6.9, 0), (7.0, 10), (7.9, 10), (8.3, 0), (9.3, 0), (10.0, 10), (11.1, 10), (11.2, -6), (12.0, -6),
       (17.6, 0), (18.0, 14), (18.7, 14), (18.8, -2), (20.7, -28), (21.9, -28), (22.0, 2), (22.6, 2), (22.72, -4), (23.75, -10), (25.85, -10), (25.95, 6), (LOOP_T, -6)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
def key_rot(t):
    spin = min(1.0, max(0.0, (t - 22.05) / 0.40)) if t < LOOP_T else 0.0
    return -0.5 * t - 4 * math.pi * spin - 0.35 * sum(1 for s in TICKS if TICKS[0] <= t < LOOP_T and t >= s)
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1): key(o, "rotation_euler", f, key_rot((f - 1) / FPS), 0)
    lin(o)
for n_ in ("R_Hat", "R_Band", "R_Brim", "R_Badge"):                                 # cap bobs on the 3 ticks, tiny shrug + soft tick after the hand-back, dips on the slow tick
    o = O[n_]; z0 = o.location.z
    key(o, "location", 1, z0, 2)
    for s in TICKS + [18.5, SOFTTICK]: key(o, "location", F(s) - 1, z0, 2); key(o, "location", F(s), z0 + 0.035, 2); key(o, "location", F(s) + 2, z0, 2)
    key(o, "location", F(SLOWTICK) - 1, z0, 2); key(o, "location", F(SLOWTICK) + 2, z0 - 0.03, 2); key(o, "location", F(LOOP_T) - 1, z0 - 0.03, 2); key(o, "location", F(LOOP_T), z0, 2)
    key(o, "location", END, z0, 2); lin(o)
WR = O["R_Wing-1"]; WL_ = O["R_Wing1"]
W0 = {-1: (WR.location.copy(), WR.rotation_euler.copy()), 1: (WL_.location.copy(), WL_.rotation_euler.copy())}
def rest(sd): return W0[sd][0], Vector(W0[sd][1])
def reach(sd): return W0[sd][0] + Vector((0, -0.18, 0.1)), Vector(W0[sd][1]) + Vector((math.radians(-60), 0, 0))
def clamp(sd): return W0[sd][0] + Vector((sd * 0.05, 0.16, 0.06)), Vector(W0[sd][1]) + Vector((math.radians(55), sd * -0.4, 0))
def tuck(sd): return W0[sd][0] + Vector((0, 0.02, 0.05)), Vector(W0[sd][1]) + Vector((math.radians(20), 0, 0))
def cross(sd): return W0[sd][0] + Vector((sd * 0.07, -0.14, 0.02)), Vector(W0[sd][1]) + Vector((math.radians(-35), sd * -0.5, 0))
def shush(sd): return W0[sd][0] + Vector((-sd * 0.13, -0.2, 0.1)), Vector(W0[sd][1]) + Vector((math.radians(-65), sd * -0.7, 0))
def up(sd): return W0[sd][0] + Vector((0, -0.05, 0.25)), Vector(W0[sd][1]) + Vector((math.radians(-80), 0, 0))
def shrug(sd): return W0[sd][0] + Vector((0, 0, 0.06)), Vector(W0[sd][1]) + Vector((math.radians(-12), 0, 0))
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    if sd < 0:
        wkey(sd, 4.5, rest(sd)); wkey(sd, 4.65, up(sd)); wkey(sd, 4.95, up(sd)); wkey(sd, 5.1, rest(sd))        # MEET AGAIN (a): tilts the lantern onto the sleeping girl
        wkey(sd, 11.8, rest(sd)); wkey(sd, 11.92, reach(sd)); wkey(sd, 12.08, reach(sd)); wkey(sd, 12.2, tuck(sd))   # grabs the toy horse
        wkey(sd, 17.6, tuck(sd)); wkey(sd, 17.9, reach(sd)); wkey(sd, 18.4, reach(sd)); wkey(sd, 18.6, rest(sd))   # tucks it into her hands
        wkey(sd, 19.2, rest(sd)); wkey(sd, 19.3, shrug(sd)); wkey(sd, 19.45, rest(sd))                          # tiny shrug
        wkey(sd, 22.38, rest(sd)); wkey(sd, 22.5, clamp(sd)); wkey(sd, 23.55, clamp(sd)); wkey(sd, 23.7, rest(sd))
        wkey(sd, 24.0, rest(sd)); wkey(sd, 24.2, up(sd)); wkey(sd, 25.6, up(sd)); wkey(sd, 25.85, rest(sd))
    else:
        wkey(sd, 10.0, rest(sd)); wkey(sd, 10.12, shush(sd)); wkey(sd, 11.0, shush(sd)); wkey(sd, 11.15, rest(sd))             # DEW SHUSH
        wkey(sd, 19.2, rest(sd)); wkey(sd, 19.3, shrug(sd)); wkey(sd, 19.45, rest(sd))
        wkey(sd, 20.7, cross(sd)); wkey(sd, 21.95, cross(sd)); wkey(sd, 22.1, rest(sd))
    wkey(sd, LOOP_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]
for t, a in ((0, 0), (21.0, 0), (21.12, -35), (21.3, 0), (LOOP_T, 0)):
    key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)
for t, a, b in ((0, 0, 0), (TB, 0, 0), (1.35, 0.26, 0), (1.8, -0.15, 0), (2.3, 0.08, 0), (2.9, 0, 0), (4.7, 0, 0), (4.9, -0.28, -0.25), (LOOP_T - 0.01, -0.28, -0.25), (LOOP_T, 0, 0)):
    key(LANP[0], "rotation_euler", F(t), a, 0); key(LANP[0], "rotation_euler", F(t), b, 1)
interp(LANP[0], "BEZIER")
for t, a in ((0, 0), (TB, 0), (1.35, 0.2), (1.8, -0.12), (2.3, 0.06), (2.9, 0)):
    key(LANP[1], "rotation_euler", F(t), a, 0)
interp(LANP[1], "BEZIER")
# the TOY HORSE (small, red, wooden, on rockers): in her lap -> flies out on the brake jolt -> slides down the icy platform -> Rook -> back in her hands
toyM = newM("S_ToyRed", (0.7, 0.06, 0.04), emit=0.2, rough=0.5); toyW = newM("S_ToyMane", (0.95, 0.85, 0.6), rough=0.7)
toy = pboxes("S_ToyHorse", toyM, [((0, 0, 0.07), (0.07, 0.15, 0.06), (0, 0)), ((0, 0.085, 0.13), (0.05, 0.05, 0.09), (math.radians(-20), 0)),
                                  ((0, 0.105, 0.16), (0.045, 0.07, 0.04), (0, 0))] +
             [((sx * 0.025, sy * 0.05, 0.03), (0.018, 0.018, 0.05), (0, 0)) for sx in (-1, 1) for sy in (-1, 1)])
pboxes("S_ToyRocker", toyW, [((sx * 0.025, 0, 0.004), (0.012, 0.2, 0.012), (0, 0)) for sx in (-1, 1)] + [((0, 0.07, 0.17), (0.012, 0.05, 0.03), (0, 0))], parent=toy)
def yawv(a, v): return Matrix.Rotation(math.radians(a), 3, "Z") @ v
def ryaw(t):
    cur = YAW[0][1]
    for tt, a in YAW:
        if t + 1e-6 >= tt: cur = a
    return cur
LANDP = Vector((-2.0, 4.0, 0.03))
def tpos(t):
    if t < JOLT or t >= LOOP_T: return lap_w(0.0)
    if t < LAND:
        u = (t - JOLT) / (LAND - JOLT); tgt = LANDP + Vector((0, W(t), 0)); p = lerp(lap_w(0.0), tgt, u); p.z += 1.2 * 4 * u * (1 - u); return p
    if t < SLID:
        u = (t - LAND) / (SLID - LAND); u = 1 - (1 - u) ** 2; return lerp(LANDP, TOYP, u) + Vector((0, W(t), 0))
    if t < GRAB: return TOYP + Vector((0, W(t), 0))
    held = rpos(t) + yawv(ryaw(t), Vector((-0.05, -0.32, 0.5)))
    if t < RET0: return held
    if t < RET1: return lerp(held, lap_w(t), (t - RET0) / (RET1 - RET0))
    return lap_w(t)
def trot(t):
    if t < JOLT or t >= LOOP_T: return girl_rot(0)
    if t < LAND: return t * 500
    if t < SLID: return 20 + 40 * (t - LAND)
    if t < GRAB: return 75
    if t >= RET1: return girl_rot(t)
    return 0
for f in range(1, END + 1):
    t = (f - 1) / FPS; key(toy, "location", f, tpos(t)); key(toy, "rotation_euler", f, Euler((0, 0, math.radians(trot(t)))))
interp(toy, "LINEAR")
TOYL = light("T_ToyGlow", "POINT", 0, (1.0, 0.8, 0.6), (0, 0, 0.5), toy)

# ---------------- the Hush (approved model; only place / lean / yaw / finger / eye glow animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
S0 = ((-6.0, 28.0, 9.6), 16, 4, 0)                                                   # frame 0 (and the loop tail): far end of the halt, looking into the lens
HK = [(STEP1, (-7.5, 23.5, 10.0), 20, 10, 0),           # 1: beside the platform end
      (STEP2, (-7.8, 18.6, 10.8), 26, 14, 0),           # 2: big
      (STEP3, (-7.0, 13.8, 10.0), 30, 22, 0),           # 3: finger at its mouth, in front of the roof
      (STEP4, (-5.6, 11.2, 6.6), 50, 30, -6),           # 4 (in the black): over the roof's end, looking down at the edge
      (STEP5, (-5.4, 0.8, 8.0), 36, 40, 0)]             # 5: on the platform by the car - too late, the car is going
def hstate(t):
    if t >= LOOP_T or t < STEP1: return (0.0,) + S0
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    mw = Vector(k[1]) + Vector((0, W(t), 0))
    key(H, "location", f, base_for(mw, k[2], k[3], k[4])); key(H, "rotation_euler", f, Euler((math.radians(k[2]), math.radians(k[4]), math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
for n_ in ("H_Finger", "H_Hand"):
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEP3 - 0.01, -1.3), (STEP3, 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
def track(lt, tgt="H_Mask"):
    c = lt.constraints.new("TRACK_TO"); c.target = O[tgt]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    c = lt.constraints.new("COPY_LOCATION"); c.target = O[tgt]; c.use_offset = True
mask_spot = light("T_MaskLight", "SPOT", 260, (1.0, 0.72, 0.42), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30); track(mask_spot)
mask_spot.location = (0.3, -8.5, -6.0)
rim = light("T_HushRim", "SPOT", 1800, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40); track(rim); rim.location = (5.0, 9.0, 8.0)
moonF = light("T_MoonFace", "SPOT", 520, (0.7, 0.82, 1.0), (0, 0, 0)); moonF.data.spot_size = math.radians(30); track(moonF); moonF.location = (-4.0, -2.5, 3.0)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))

# ---------------- lights ----------------
for i in range(2): keyE(LANL[i], ksF(70, lamp_f), "CONSTANT")
qb = bulbM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(qb, bulbM.node_tree, ksF(9.0, lamp_f), "CONSTANT")
keyE(HALTL, ksF(160, halt_f), "CONSTANT"); keyE(ROOFL, ksF(55, halt_f), "CONSTANT")
hg = haltGlass.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(hg, haltGlass.node_tree, ksF(8.0, halt_f), "CONSTANT")
keyE(TOYL, [(0, 0), (SLID, 0), (SLID + 0.01, 1.0), (GRAB, 1.0), (GRAB + 0.01, 0), (END_T, 0)], "CONSTANT")
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]   # his lamp-eye: 60 = 1.0, 96 = 1.6, 0 blink, 21 = 0.35, 48 = 0.8
def eye_f(t):
    if t >= LOOP_T: return 60
    if in_bl(t, BLINKSTEP + NOSTEP) or DARK0 <= t < DARK1: return 0
    if 9.3 <= t < 11.5: return 21                                                   # at the roof's end, right under it: turned low
    if 18.8 <= t < 20.7: return 48                                                  # after the hand-back: soft (1.0 -> 0.8)
    if 2.6 <= t < 4.1: return 96                                                    # the goal line: it flares
    return 60
EXTRA2 = sorted(set(EXTRA) | {2.6, 4.1, 9.3, 11.5, 18.8, 20.7})
SE = [(t, eye_f(t)) for t in EXTRA2 if 0 <= t <= END_T]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
keyE(mask_spot, ksF(260, face_f), "CONSTANT")
keyE(rim, ksF(1800, lambda t: 0.0 if DARK0 <= t < DARK1 else (0.3 if in_bl(t, BLINKSTEP) else 1.0)), "CONSTANT")
keyE(moonF, ksF(520, lambda t: 0.0 if DARK0 <= t < DARK1 else (0.3 if in_bl(t, BLINKSTEP) else 1.0)), "CONSTANT")
keyE(FILL, ksF(25, lamp_f), "CONSTANT")
keyE(MK, ksF(3.2, world_f), "CONSTANT")
keyval(BGS, w.node_tree, ksF(1.0, world_f), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, ksF(6, world_f), "CONSTANT")
pq_ = puffM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(pq_, puffM.node_tree, ksF(0.2, world_f), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, ksF(lo.data.energy, world_f), "CONSTANT")
def green_f(t):
    if DARK0 <= t < DARK1: return 16 if t >= STEP4 else 0.0
    return 14
GR = ksF(1, green_f)
keyE(greenL, [(t, e * (1.5 if DARK0 <= t < DARK1 else 11.5)) for t, e in GR], "CONSTANT")
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(gm, M("H_Green").node_tree, GR, "CONSTANT")
for mn in ("H_Bone", "H_Pale"):
    bs = M(mn).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e0 = bs.default_value * (0.55 if mn == "H_Bone" else 1.0)
    keyval(bs, M(mn).node_tree, ksF(e0, hl), "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, ksF(e0, hl), "CONSTANT")
if EGG is not None:
    pq = M("LF_Paper").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(pq, M("LF_Paper").node_tree, ksF(3.0, lambda t: 0.0 if DARK0 <= t < DARK1 else 1.0), "CONSTANT")

# ---------------- shake: steps, brake jolt, rolling rumble ----------------
RIG = empty("Cam_Rig", (0, 0, 0))
for f in range(1, END + 1):
    t = (f - 1) / FPS
    sh = 0.0; sx = 0.0
    for s in ALLSTEP:
        if 0 <= t - s < 1.6:
            u = t - s; sh += 0.025 * math.exp(-u * 9) * math.sin(u * 70)
    if 0 <= t - JOLT < 1.0: u = t - JOLT; sx += 0.05 * math.exp(-u * 6) * math.sin(u * 30)
    if t < TS or t >= LOOP_T: sh += 0.004 * math.sin(t * 2 * math.pi * 5.0)
    if GO <= t < LOOP_T: u = t - GO; sh += 0.03 * math.exp(-u * 5) * math.sin(u * 40) + 0.004 * math.sin(u * 2 * math.pi * min(5.0, 1.5 + u))
    key(RIG, "location", f, Vector((0, sx, sh)))
lin(RIG)
WRIG = empty("Cam_WRig", (0, 0, 0), WORLD)                                          # world-fixed cameras shake on the steps too
for f in range(1, END + 1):
    t = (f - 1) / FPS; sh = 0.0
    for s in ALLSTEP:
        if 0 <= t - s < 1.6: u = t - s; sh += 0.03 * math.exp(-u * 9) * math.sin(u * 70)
    key(WRIG, "location", f, Vector((0, 0, sh)))
lin(WRIG)

# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers) - NEW ORDER: face first ----------------
def cam(name, start_s, loc, look, lens=28, parent=None):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.02; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc; c.parent = parent or RIG
    tgt = bpy.data.objects.new("Cam_T_" + name, None); sc.collection.objects.link(tgt); tgt.location = look; tgt.parent = parent or RIG
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
C1o = cam("Cam_01", 0, (-3.9, 11.5, 3.2), (-6.0, 28.0, 9.0), 42, WRIG)              # FRAME 0: the Hush's lit face, close, eyes into the lens (no text)
cam("Cam_02", STEP1, (0.0, -1.0, 1.2), (-2.6, 12.0, 4.6), 19)                       # seat POV, moving into the halt: step 1 lands beside the platform end; the toy flies
cam("Cam_03", STEP2, (0.6, 3.2, 0.8), (-7.8, 18.6, 10.2), 45)                        # money shot: the mask big (step 2)
cam("Cam_04", 2.6, (0.2, -1.5, 1.0), (0.0, 0.0, 1.0), 28, R)                          # FACE: "Her toy fell out. Back I go."
cam("Cam_05", 3.6, (-2.55, 9.9, 0.32), (-3.0, 11.0, 0.08), 30, WRIG)                  # insert: the red toy horse on the icy platform, its legs behind
cam("Cam_06", 4.1, (0.45, -1.25, 1.0), (0.0, 0.0, 1.15), 24, R)                       # FACE: MEET AGAIN (a) he tilts the lantern onto the sleeping girl + a nod
cam("Cam_07", 5.2, (-2.3, -1.6, 0.55), (-4.2, 12.0, 4.0), 17, WRIG)                   # low behind him: he runs for the roof; step 3 in front of it
cam("Cam_08", 6.9, (0.35, -1.3, 0.85), (0.0, 0.0, 1.25), 24, R)                       # FACE under the roof: "It can't see under a roof." - he blinks: NO step
cam("Cam_09", 8.3, (0.3, 7.0, 0.25), (-4.2, 10.0, 4.2), 16, WRIG)                     # side, from the track: small Rook under the long roof, the giant leaning over it
cam("Cam_10", DARK0, (-0.35, -1.25, 0.95), (0.0, 0.0, 1.35), 28, R)                   # black: step 4 at the roof's end -> EYE macro + Dew shush "...Don't move."
cam("Cam_11", 11.1, (-3.5, 7.2, 0.45), (-3.8, 11.2, 2.8), 16, WRIG)                    # behind him under the roof: he dashes out, grabs the toy under its face
cam("Cam_12", 12.2, (-0.5, 2.9, 1.3), (-3.0, 9.0, 1.9), 18)                           # from the deck: he runs back under the roof (blink - no step), out - blink - STEP 5
cam("Cam_12b", 13.35, (-3.2, 8.0, 0.6), (-3.5, 1.5, 3.2), 17, WRIG)                  # from under the roof: he is out - blink - STEP 5 lands behind him by the car
cam("Cam_13", GO, (-1.45, 2.0, 0.55), (-5.0, -3.0, 5.0), 16)                             # GO: the car rolls past it, frozen in the halt's light
cam("Cam_14", 16.6, (0.5, -2.8, 1.35), (-5.5, -8.0, 5.0), 16)                          # looking back: small, finger at its mouth
cam("Cam_15", 17.6, (0.3, 1.6, 1.25), (-0.72, 0.95, 0.85), 22)                        # RETURN: over her shoulder - he tucks the horse into her hands; she turns over asleep
cam("Cam_16", 18.8, (0.1, -1.25, 1.02), (0.0, 0.0, 0.98), 30, R)                       # FACE (2 s): nobody saw - only Dew and you; side-glance; "...Don't tell her."
cam("Cam_17", 20.7, (0.77, 0.9, 1.4), (-0.3, 2.4, 1.5), 28)                            # HONEST KEY (same as Films 48-56)
cam("Cam_18", 23.75, (-1.7, 3.9, 1.6), (-0.6, 2.75, 1.45), 30)                         # WISH: "...Any train out there?" - Dew's peep - one slow tick
m = sc.timeline_markers.new("Cam_19", frame=F(LOOP_T)); m.camera = C1o                 # LOOP: the face close again = frame 0
sc.camera = C1o
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film52.blend"))
print("film52 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "egg", EGG is not None, "dew", DEW is not None)
