# GLOAMRUN 3D Film 51 "First Light" (VERTICAL short, 22.5 s). FIRST FRAME = THE STEP LANDING + COUNT ITS STEPS (CANON blink rule) + SMALL YOU, GIANT ABOVE
# + SIGNATURE EYE + ROOK'S HONEST KEY (same 2 s as Films 48-50), LOOP. Run INSIDE Blender on hush_lookdev.blend.
# The last train has stopped on the snowy summit of the pass just before dawn. Rook stands on the lit back platform. Every time his clockwork eye
# blinks (he cannot stop it) the Hush takes one step. Clever move (new): instead of running down into the dark valley, Rook stopped the train on the
# summit, because the sun reaches the top first - he holds on, blink by blink (6 steps), until the sun breaks over the peaks; the first ray hits the
# Hush's face and it sinks into the snow (CANON: sinks in sunlight, not defeated). "Good morning." -> "Six steps. Then the sun." -> HONEST KEY -> loop.
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film46"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 540; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
F = lambda s: int(round(s * FPS)) + 1
def M(name):
    return bpy.data.materials[name]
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
def sph(r, u=16, v=10):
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
for o in list(bpy.data.objects):                                                    # hide the lookdev toy train + rails (we build our own)
    if o.name.startswith(("Rail", "GroundLetter", "Car", "Cab", "Wheel", "Boiler", "Stack", "Lamp")) and not o.name.startswith("CarI"):
        o.hide_render = True; o.hide_viewport = True
rr = random.Random(5151)

# ---------------- timing ----------------
LOOP_T = 22.0
BLINKS = [(0.12, 0.27), (0.85, 1.00), (3.45, 3.60), (5.00, 5.15), (6.30, 6.45)]     # his eye blinks (he can't stop it); lit again = one STEP closer
DARK0, DARK1 = 7.0, 7.6                                                             # black; step 6 in the black at 7.3
STEPD = 7.3
SUNUP = 9.4                                                                         # cut: the sky turns, the sun's rim breaks over the peaks
SUNRAY = 9.9                                                                        # the first ray reaches the Hush's face
SINK0, SINK1 = 10.2, 13.2                                                           # it sinks into the snow (CANON: sinks in sunlight; not defeated)
STEPS = [b for a, b in BLINKS] + [STEPD]                                            # 6 steps
EMB = 0.06
def base_f(t):                                                                      # warm lamps: 1 lit, 0 dark, EMB embers
    if t >= LOOP_T: return 1.0
    for a, b in BLINKS:
        if a <= t < b: return 0.0
    if DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < SUNUP: return EMB
    return 1.0
def world_f(t):                                                                     # sky / moon: off in blinks and the black, low in embers
    if t >= LOOP_T: return 1.0
    for a, b in BLINKS:
        if a <= t < b: return 0.0
    if DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < SUNUP: return 0.15
    return 1.0
def day_f(t): return 1.0 if SUNUP <= t < LOOP_T else 0.0                           # dawn on
def ray_f(t): return 1.0 if SUNRAY <= t < LOOP_T else 0.0                          # sunlight on
def hush_f(t):                                                                      # its face lights (0 before step 2 and after it sank)
    if t < BLINKS[1][1] or t >= LOOP_T or t >= SINK1 + 0.2: return 0.0
    w = world_f(t)
    if w == 0.0: return 0.0
    if DARK1 <= t < SUNUP: return 0.35
    return 1.0
EXTRA = (DARK0, DARK1, SUNUP, SUNRAY, SINK1 + 0.2, 16.4)
def ksF(e0, fn, extra=()):
    pts = sorted({0.0, LOOP_T} | {a for a, b in BLINKS} | {b for a, b in BLINKS} | set(EXTRA) | set(extra))
    return [(t, e0 * fn(t)) for t in pts]
TX0 = 28.7                                                                          # train origin x at rest (back platform at x 0..0.9)
def front_x(t):                                                                     # stopped on the summit; goes on from 11.0
    if t < 11.0 or t >= LOOP_T: return TX0
    return TX0 + 0.8 * (t - 11.0) ** 2

# ---------------- the snowy summit of the pass: a wide snow bank with the line on it (top z = CZ) ----------------
CZ = 0.6; BW = 4.5
O["Ground"].hide_render = True; O["Ground"].hide_viewport = True
snowM = newM("S_Snow", (0.62, 0.68, 0.82), rough=0.85)
pboxes("S_SnowPlane", snowM, [((30, 0, -0.05), (1400, 1400, 0.1), (0, 0))])
bankM = newM("S_Bank", (0.66, 0.71, 0.85), rough=0.9)
bm = bmesh.new()
for x0 in range(-60, 200, 20):                                                      # snow bank: 9 m top, 14 m at the foot
    g = bmesh.ops.create_cube(bm, size=1.0)["verts"]
    for v in g:
        v.co.x = x0 + (v.co.x + 0.5) * 20.0; v.co.z = (v.co.z + 0.5) * CZ; v.co.y = v.co.y * (2 * BW if v.co.z > 0.01 else 14.0)
mk("S_SnowBank", bm, bankM)
ballM = newM("S_Ballast", (0.12, 0.11, 0.11), rough=0.95)
pboxes("S_Ballast", ballM, [((60, 0, CZ + 0.02), (260, 2.6, 0.05), (0, 0))])
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
pboxes("S_Rails", railM, [((60, sy * 0.72, CZ + 0.1), (260, 0.07, 0.06), (0, 0)) for sy in (-1, 1)])
pboxes("S_Sleepers", sleepM, [((-60 + k * 0.9, 0, CZ + 0.06), (0.24, 2.1, 0.05), (0, 0)) for k in range(290)])
rockM = newM("S_Rock", (0.1, 0.1, 0.12), rough=0.9)
ROCKS = []
for k in range(40):                                                                 # dark rocks poking out of the snow (scale)
    x = rr.uniform(-40, 60); y = rr.choice((1, -1)) * rr.uniform(8.5, 45)
    if -6 < x < 6 and 3 < y < 12: continue                                          # keep its path clear
    s = rr.uniform(0.4, 1.6); ROCKS.append(((x, y, s * 0.2), (s * 1.3, s, s * 0.7), (rr.uniform(-0.2, 0.2), rr.uniform(0, 3))))
pboxes("S_Rocks", rockM, ROCKS)
poleM = newM("S_Pole", (0.12, 0.06, 0.03), rough=0.8)                              # telegraph poles along the line (scale)
pboxes("S_Poles", poleM, [((-50 + k * 14, -3.6, CZ + 2.4), (0.14, 0.14, 4.8), (0, 0)) for k in range(16)] +
       [((-50 + k * 14, -3.6, CZ + 4.4), (0.08, 1.0, 0.08), (0, 0)) for k in range(16)])
pineM = newM("S_Pine", (0.02, 0.045, 0.035), rough=1); pineS = newM("S_PineSnow", (0.6, 0.66, 0.8), rough=0.9)
bm = bmesh.new(); bm2 = bmesh.new()
for k in range(160):                                                                # pines down the slopes (north and south)
    x = rr.uniform(-120, 160); y = rr.choice((1, -1)) * rr.uniform(22, 140)
    h = rr.uniform(5, 12); zb = -0.4 - 0.08 * (abs(y) - 22)                        # the slopes fall away from the summit
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, y, zb + h * (0.25 + lv * 0.22)), verts=g)
    g = bmesh.ops.create_cone(bm2, cap_ends=True, segments=7, radius1=h * 0.1, radius2=0.0, depth=h * 0.18)["verts"]
    bmesh.ops.translate(bm2, vec=(x, y, zb + h * 0.9), verts=g)
mk("S_Pines", bm, pineM); mk("S_PineTops", bm2, pineS)
mtnM = newM("S_Mtn", (0.05, 0.06, 0.1), rough=1); mtnS = newM("S_MtnSnow", (0.45, 0.5, 0.66), rough=0.9)
bm = bmesh.new(); bm2 = bmesh.new()
for k in range(46):                                                                 # far peaks all round, low in the south where the sun comes up
    a = k / 46 * 2 * math.pi + rr.uniform(-0.05, 0.05); d = rr.uniform(520, 760)
    x = 30 + math.sin(a) * d; y = -math.cos(a) * d
    south = math.cos(a) > 0.97                                                      # the notch the sun comes through
    h = rr.uniform(25, 40) if south else rr.uniform(55, 120); r = h * rr.uniform(1.3, 2.0)
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=9, radius1=r, radius2=0.0, depth=h)["verts"]
    bmesh.ops.translate(bm, vec=(x, y, h / 2 - 2), verts=g)
    g = bmesh.ops.create_cone(bm2, cap_ends=True, segments=9, radius1=r * 0.32, radius2=0.0, depth=h * 0.32)["verts"]
    bmesh.ops.translate(bm2, vec=(x, y, h - h * 0.16 - 1.8), verts=g)
mk("S_Peaks", bm, mtnM); mk("S_PeakSnow", bm2, mtnS)

# ---------------- the dawn: a glow band behind the south peaks + the sun disc ----------------
dawnLo = newM("S_DawnLo", (1.0, 0.55, 0.3), emit=0.5); dawnHi = newM("S_DawnHi", (0.85, 0.45, 0.6), emit=0.25)
pboxes("S_DawnBandLo", dawnLo, [((30, -1300, 25), (3400, 1, 70), (0, 0))])
pboxes("S_DawnBandHi", dawnHi, [((30, -1310, 110), (3400, 1, 110), (0, 0))])
sunM = newM("S_SunDisc", (1.0, 0.82, 0.5), emit=0.0)
SUN = mk("S_SunDisc", cyl(34, 34, 0.5, 48), sunM, (-15, -1200, -10), (math.pi / 2, 0, 0))
for t, z in ((0, -40), (SUNUP - 0.01, -40), (SUNUP, 2), (SUNRAY, 30), (LOOP_T - 0.01, 52), (LOOP_T, -40)):
    key(SUN, "location", F(t), Vector((-15, -1200, z)))
lin(SUN)

# ---------------- the last train (engine + 3 cars); the last car has a lit back platform at x 0..0.9 ----------------
TR = empty("S_Train", (front_x(0), 0, CZ))
for f in range(1, END + 1):
    TR.location[0] = front_x((f - 1) / FPS); TR.keyframe_insert("location", index=0, frame=f)
lin(TR)
carM = newM("S_CarBody", (0.08, 0.16, 0.3), rough=0.5, metal=0.2); roofM = newM("S_CarRoof", (0.5, 0.55, 0.65), rough=0.8)
engM = newM("S_Engine", (0.04, 0.05, 0.06), rough=0.4, metal=0.6)
winM = newM("S_CarWin", (1.0, 0.72, 0.4), emit=5.0)
wood = newM("S_Wood", (0.16, 0.09, 0.05), rough=0.8); iron = newM("S_Iron", (0.05, 0.07, 0.08), rough=0.5, metal=0.6)
brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9)
pboxes("S_EngBody", engM, [((-2.9, 0, 1.0), (5.4, 2.2, 0.9), (0, 0)), ((-4.8, 0, 2.0), (1.6, 2.4, 2.2), (0, 0))], parent=TR)
mk("S_EngBoiler", cyl(0.85, 0.85, 3.6, 20), engM, (-1.9, 0, 2.0), (0, math.pi / 2, 0), parent=TR)
mk("S_EngStack", cyl(0.25, 0.35, 0.9, 12), engM, (-0.6, 0, 3.1), parent=TR)
pboxes("S_EngCabWin", winM, [((-4.8, sy * 1.21, 2.4), (0.8, 0.02, 0.6), (0, 0)) for sy in (-1, 1)], parent=TR)
headM = newM("S_Headlamp", (1.0, 0.9, 0.7), emit=12.0)
pboxes("S_EngLamp", headM, [((0.0, 0, 2.0), (0.06, 0.4, 0.4), (0, 0))], parent=TR)
HEAD = light("S_HeadL", "SPOT", 3000, (1.0, 0.9, 0.7), (0.2, 0, 2.0), TR); HEAD.rotation_euler = (0, -math.pi / 2, 0); HEAD.data.spot_size = math.radians(40)
CARS = []; CW = []; CR = []
for c in range(3):
    xc = -5.6 - 0.6 - 3.4 - c * 7.4
    CARS.append(((xc, 0, 1.6), (6.8, 2.6, 2.4), (0, 0))); CR.append(((xc, 0, 2.9), (6.9, 2.4, 0.3), (0, 0)))
    for k in range(7):
        for sy in (-1, 1): CW.append(((xc - 2.76 + k * 0.92, sy * 1.31, 1.9), (0.55, 0.02, 0.6), (0, 0)))
pboxes("S_Cars", carM, CARS, parent=TR); pboxes("S_CarRoofs", roofM, CR, parent=TR); pboxes("S_CarWins", winM, CW, parent=TR)
pboxes("S_RoofSnow", snowM, [((-5.6 - 0.6 - 3.4 - c * 7.4, 0, 3.08), (6.6, 2.0, 0.08), (0, 0)) for c in range(3)], parent=TR)
REAR = -27.8                                                                        # rear wall of the last car (local x)
PLX = REAR - 0.45                                                                   # back platform centre (local x); floor top local z 0.45
pboxes("S_Platform", wood, [((PLX, 0, 0.4), (0.9, 2.5, 0.1), (0, 0)), ((REAR - 1.05, 0, 0.2), (0.3, 1.0, 0.06), (0, 0))], parent=TR)
pboxes("S_PlatRail", iron, [((REAR - 0.88, sy * 1.2, 0.95), (0.04, 0.04, 1.0), (0, 0)) for sy in (-1, 1)] +
       [((REAR - 0.88, sy * 0.85, 1.42), (0.04, 0.75, 0.04), (0, 0)) for sy in (-1, 1)] +
       [((PLX, sy * 1.22, 1.42), (0.9, 0.04, 0.04), (0, 0)) for sy in (-1, 1)], parent=TR)
pboxes("S_PlatRoof", roofM, [((PLX - 0.05, 0, 3.0), (1.0, 2.5, 0.12), (0, 0))], parent=TR)
doorM = newM("S_DoorGlow", (1.0, 0.72, 0.42), emit=4.0)
pboxes("S_Door", doorM, [((REAR - 0.005, 0, 1.45), (0.02, 0.85, 1.9), (0, 0))], parent=TR)
pboxes("S_DoorFrame", wood, [((REAR - 0.02, sy * 0.48, 1.45), (0.05, 0.1, 2.0), (0, 0)) for sy in (-1, 1)] + [((REAR - 0.02, 0, 2.45), (0.05, 1.05, 0.1), (0, 0))], parent=TR)
DOORL = light("S_DoorL", "POINT", 60, (1.0, 0.7, 0.4), (REAR - 0.5, 0, 1.6), TR)
lampM = newM("S_Bulb", (1.0, 0.7, 0.35), emit=7.0)
LPV = empty("S_LampPiv", (PLX - 0.2, 0.0, 2.95), TR)                                # platform lamp: swings on every step
mk("S_LampCord", cyl(0.008, 0.008, 0.35, 6), iron, (0, 0, -0.17), parent=LPV)
mk("S_LampShade", cyl(0.06, 0.15, 0.12, 14), brass, (0, 0, -0.4), parent=LPV)
mk("S_BulbO", sph(0.05, 10, 6), lampM, (0, 0, -0.48), parent=LPV, smooth=True)
LAMPL = light("S_LampL", "POINT", 45, (1.0, 0.7, 0.4), (0, 0, -0.6), LPV)
for f in range(1, END + 1):
    t = (f - 1) / FPS; a = 0.0
    for s in STEPS:
        if 0 <= t - s < 3.0: a += 0.25 * math.exp(-(t - s) * 1.6) * math.sin((t - s) * 7.0)
    if t >= 11.0: a += 0.12 * math.sin((t - 11.0) * 3.0) * min(1.0, (t - 11.0))
    key(LPV, "rotation_euler", f, a, 1)
lin(LPV)
TRAINL = light("S_TrainGlow", "POINT", 600, (1.0, 0.65, 0.35), (-12.0, -2.0, 2.0), TR)
TRAINL2 = light("S_TrainGlow2", "POINT", 400, (1.0, 0.65, 0.35), (-22.0, 2.5, 2.0), TR)
PLW = lambda t: Vector((front_x(t) + PLX, 0.0, CZ + 0.45))                         # Rook's spot on the platform (world)

# ---------------- footprints + snow puffs (one per step) ----------------
fpM = newM("S_FootPrint", (0.01, 0.015, 0.04), rough=1.0)
puffM = newM("S_Puff", (0.8, 0.85, 0.95), emit=0.2, rough=0.9)
def snow_z(y):
    y = abs(y)
    if y < BW: return CZ + 0.012
    if y > 7.0: return 0.006
    return CZ * (7.0 - y) / (7.0 - BW) + 0.02
def footprint(i, pos, yaw_deg, t_on, size=1.0):
    z = snow_z(pos[1])
    bm = bmesh.new()
    g = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=6, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(1.1, 1.9, 0.05), verts=g)
    for tx in (-0.45, 0.0, 0.45):
        g = bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=5, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(0.26, 0.36, 0.05), verts=g)
        bmesh.ops.translate(bm, vec=(tx * 1.3, 2.15, 0), verts=g)
    o = mk("S_Foot%d" % i, bm, fpM, (pos[0], pos[1], z), (0, 0, math.radians(yaw_deg + 180)), smooth=True)
    for t, s in ((0, 0.001), (t_on - 0.01, 0.001), (t_on, size), (LOOP_T - 0.01, size), (LOOP_T, 0.001)):
        key(o, "scale", F(t), Vector((s, s, s)))
    interp(o, "CONSTANT")
    for k in range(9):                                                              # the puff: snow chunks fly up and out, then vanish
        a = k / 9 * 2 * math.pi + rr.uniform(-0.3, 0.3); r0 = rr.uniform(1.4, 2.2) * size; hz = rr.uniform(0.8, 1.8) * size
        c = mk("S_Puff%d_%d" % (i, k), sph(rr.uniform(0.18, 0.35) * size, 8, 5), puffM, (pos[0], pos[1], z), smooth=True)
        p0 = Vector((pos[0] + math.cos(a) * 0.6, pos[1] + math.sin(a) * 0.6, z + 0.1)); p1 = Vector((pos[0] + math.cos(a) * r0, pos[1] + math.sin(a) * r0, z + hz))
        p2 = Vector((pos[0] + math.cos(a) * r0 * 1.3, pos[1] + math.sin(a) * r0 * 1.3, z + 0.2))
        for t, p, s in ((0, p0, 0.001), (t_on - 0.01, p0, 0.001), (t_on, p0, 1.0), (t_on + 0.3, p1, 1.2), (t_on + 0.9, p2, 0.6), (t_on + 1.2, p2, 0.001), (LOOP_T, p0, 0.001)):
            key(c, "location", F(t), p); key(c, "scale", F(t), Vector((s, s, s)))
        lin(c)
    return o

# ---------------- sky / moon / sun ----------------
EL = math.radians(26.0); AZ = math.radians(60)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.12, 0.14, 0.29, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.2; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass
sd_ = bpy.data.lights.new("S_SunKey", "SUN"); sd_.energy = 0.0; sd_.color = (1.0, 0.7, 0.42)
try: sd_.use_shadow = True; sd_.angle = math.radians(1.0)
except Exception: pass
SUNK = bpy.data.objects.new("S_SunKey", sd_); sc.collection.objects.link(SUNK)
SUNK.rotation_euler = Vector((0.02, 1.0, -0.06)).to_track_quat("-Z", "Y").to_euler()   # low light from the south

# ---------------- ROOK (stays on the back platform: he holds on, blink by blink) ----------------
O["Rook"].parent = None
R = O["Rook"]
sm = lambda u: u * u * (3 - 2 * u)
def rpos(t): return PLW(t)
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = rpos(t).copy()
    for s in STEPS:
        if 0 <= t - s < 0.12: p.z += 0.05
    if 10.05 <= t < 10.35: p.z += 0.06 * math.sin((t - 10.05) / 0.3 * math.pi)  # a little hop: "Good morning."
    key(R, "location", f, p)
interp(R, "LINEAR")
# yaw: 180 faces +y (where it comes from), 270 faces -x (back down the line), 360 faces -y (the camera of the end shots)
RZ = [(0, 180), (12.3, 180), (12.45, 240), (16.2, 240), (16.4, 360), (18.3, 360), (18.5, 390), (LOOP_T - 0.05, 390), (LOOP_T, 180)]
for t, a in RZ: key(R, "rotation_euler", F(t), math.radians(a), 2)
interp(R, "LINEAR")
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None
FILL = O["Fill"]
for t in range(0, 23):
    tt_ = min(float(t), LOOP_T - 0.01); p = rpos(tt_) + Vector((1.2, -1.4, 1.7))
    key(FILL, "location", F(tt_), p)
key(FILL, "location", F(LOOP_T), rpos(0.0) + Vector((1.2, -1.4, 1.7)))
lin(FILL)
# head: yaw / pitch (beak up = negative pitch). Honest-key segment = Film 48/49/50 timing.
HY = [(0, 0), (1.0, 0), (1.15, -25), (2.8, -25), (2.95, 0), (3.1, 55), (3.95, 55), (4.1, 0), (9.45, 0), (9.6, 40), (9.95, 40), (10.05, 0),
      (16.4, -18), (18.2, -18), (18.35, 0), (20.35, 0), (20.5, -85), (21.7, -85), (21.85, 0), (LOOP_T - 0.01, 0), (LOOP_T, 0)]
HPt = [(0, -4), (1.0, -4), (1.15, -22), (2.8, -22), (2.95, -6), (6.6, -6), (6.75, -26), (7.6, -26), (7.7, -4), (9.95, -4), (10.05, -22), (11.0, -22),
       (11.2, -6), (12.3, -4), (12.45, -14), (16.2, -14), (16.4, -4), (18.4, -4), (18.55, -28), (20.3, -28), (20.45, -6), (21.85, -6), (LOOP_T - 0.01, -4), (LOOP_T, -4)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
# HONEST KEY (same as Films 48-50): at 19.75-20.15 the key SPINS (two turns) with three FAST ticks 0.12 s apart + three tiny cap bobs
TICKS = [19.80, 19.92, 20.04]
def key_rot(t):
    spin = min(1.0, max(0.0, (t - 19.75) / 0.40)) if t < LOOP_T else 0.0
    return -0.5 * t - 4 * math.pi * spin - 0.35 * sum(1 for s in TICKS if t >= s and t < LOOP_T)
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1): key(o, "rotation_euler", f, key_rot((f - 1) / FPS), 0)
    lin(o)
for n_ in ("R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; z0 = o.location.z
    key(o, "location", 1, z0, 2)
    for s in TICKS: key(o, "location", F(s) - 1, z0, 2); key(o, "location", F(s), z0 + 0.035, 2); key(o, "location", F(s) + 2, z0, 2)
    key(o, "location", END, z0, 2); lin(o)
WR = O["R_Wing-1"]; WL_ = O["R_Wing1"]
W0 = {-1: (WR.location.copy(), WR.rotation_euler.copy()), 1: (WL_.location.copy(), WL_.rotation_euler.copy())}
def rest(sd): return W0[sd][0], Vector(W0[sd][1])
def flick(sd): return W0[sd][0] + Vector((-sd * 0.06, -0.04, 0.12)), Vector(W0[sd][1]) + Vector((0, sd * 0.9, 0))
def clamp(sd): return W0[sd][0] + Vector((sd * 0.05, 0.16, 0.06)), Vector(W0[sd][1]) + Vector((math.radians(55), sd * -0.4, 0))
def tuck(sd): return W0[sd][0] + Vector((0, 0.02, 0.05)), Vector(W0[sd][1]) + Vector((math.radians(20), 0, 0))
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    if sd < 0:
        wkey(sd, 3.1, rest(sd)); wkey(sd, 3.3, flick(sd)); wkey(sd, 3.9, flick(sd)); wkey(sd, 4.05, rest(sd))       # "Sun's up soon." (points at the sky)
        wkey(sd, 10.0, rest(sd)); wkey(sd, 10.15, flick(sd)); wkey(sd, 10.6, flick(sd)); wkey(sd, 10.75, rest(sd))  # "Good morning." (a wave)
        wkey(sd, 20.2, rest(sd)); wkey(sd, 20.32, clamp(sd)); wkey(sd, 21.75, clamp(sd)); wkey(sd, 21.9, rest(sd))   # one wing CLAMPS the key
    else:
        wkey(sd, 7.6, rest(sd)); wkey(sd, 7.8, tuck(sd)); wkey(sd, 9.2, tuck(sd)); wkey(sd, 9.35, rest(sd))
        wkey(sd, 18.4, rest(sd)); wkey(sd, 18.55, tuck(sd)); wkey(sd, 20.2, tuck(sd)); wkey(sd, 20.35, rest(sd))
    wkey(sd, LOOP_T - 0.01, rest(sd)); wkey(sd, LOOP_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]                                        # hmph foot kick
for t, a in ((0, 0), (18.9, 0), (19.02, -35), (19.2, 0), (LOOP_T, 0)): key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)

# ---------------- the Hush (approved model; only place / lean / yaw / sink / pupils / finger animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def yaw_to(src, dst):
    v = dst - src; return math.degrees(math.atan2(v.x, -v.y))
def fwd(yaw): a = math.radians(yaw); return Vector((math.sin(a), -math.cos(a), 0))
EYE_P = PLW(0) + Vector((0, 0, 1.05))
# (time, base xy, lean, look-at point)
HB = [(0.0, (-30.0, 60.0), 0, EYE_P),                                                # hidden far away (frame 0 shows only the step)
      (STEPS[1], (-1.4, 9.8), 20, EYE_P),                                             # step 2: leaning over the last car
      (STEPS[2], (-0.8, 9.0), 18, EYE_P),
      (STEPS[3], (-0.2, 8.2), 22, EYE_P),
      (STEPS[4], (0.3, 7.4), 26, EYE_P),                                              # step 5: finger at its mouth
      (STEPD, (0.5, 6.5), 34, EYE_P),                                                 # step 6 in the black, right over him
      (LOOP_T, (-30.0, 60.0), 0, EYE_P)]
FOOT1 = (-1.7, 4.0)                                                                  # step 1 lands beside the train (it is not seen yet)
HK = []
for t, b, lean, look in HB:
    base = Vector((b[0], b[1], 0.0)); HK.append((t, base, lean, yaw_to(base, look)))
def hstate(t):
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
def sink(t):                                                                         # in the sun it sinks into the snow (eyes last)
    if t < SINK0 or t >= LOOP_T: return 0.0
    return -17.5 * sm(min(1.0, (t - SINK0) / (SINK1 - SINK0)))
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    loc = k[1].copy() + (Vector((0, 0, -60.0)) if (t < STEPS[1] or t >= LOOP_T or t >= SINK1 + 0.2) else Vector((0, 0, sink(t))))
    lean = k[2] - (10.0 * min(1.0, (t - SUNRAY) / 0.3) if SUNRAY <= t < LOOP_T else 0.0)   # it rears back from the first ray
    key(H, "location", f, loc); key(H, "rotation_euler", f, Euler((math.radians(lean), 0, math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
FOOTS = [footprint(0, FOOT1, yaw_to(Vector((FOOT1[0], FOOT1[1], 0)), EYE_P), STEPS[0], size=1.15)]
for i, (t, base, lean, yaw) in enumerate(HK[1:-1]):
    p = base + fwd(yaw) * 2.9
    FOOTS.append(footprint(i + 1, (p.x, p.y), yaw, t, size=1.0))
for n_ in ("H_Finger", "H_Hand"):                                                   # finger at its mouth from step 5 on (shh)
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEPS[4] - 0.01, -1.3), (STEPS[4], 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
# eyes = beats inside the steps: OPEN on his lamp at step 2, narrow at step 3, wide at the lens at step 5, squeezed thin in the first ray
EYEK = [(0.0, 0.0, 1.0, 1.0), (STEPS[1], 0.0, 1.2, 1.1), (STEPS[2], 0.0, 0.5, 1.05), (STEPS[3], 0.0, 1.0, 1.0), (STEPS[4], 0.0, 1.3, 1.3),
        (STEPD, 0.0, 1.0, 1.0), (SUNRAY, 0.0, 0.3, 1.2), (LOOP_T, 0.0, 1.0, 1.0)]
for n_ in ("H_Pupil-1", "H_Pupil1"):
    o = O[n_]; x0 = o.location.x; s0 = o.scale.copy()
    for t, dx, sz, sx in EYEK:
        key(o, "location", F(t), x0 + dx, 0); key(o, "scale", F(t), Vector((s0.x * sx, s0.y, s0.z * sz)))
    interp(o, "CONSTANT")
def track(lt, tgt="H_Mask"):
    c = lt.constraints.new("TRACK_TO"); c.target = O[tgt]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    c = lt.constraints.new("COPY_LOCATION"); c.target = O[tgt]; c.use_offset = True
mask_spot = light("T_MaskLight", "SPOT", 260, (1.0, 0.75, 0.45), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30); track(mask_spot)
rim = light("T_HushRim", "SPOT", 1900, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40); track(rim)
moonF = light("T_MoonFace", "SPOT", 550, (0.7, 0.82, 1.0), (0, 0, 0)); moonF.data.spot_size = math.radians(30); track(moonF)
warmF = light("T_WarmFace", "SPOT", 600, (1.0, 0.55, 0.25), (0, 0, 0)); warmF.data.spot_size = math.radians(30); track(warmF)
sunF = light("T_SunFace", "SPOT", 3200, (1.0, 0.72, 0.4), (0, 0, 0)); sunF.data.spot_size = math.radians(35); track(sunF)   # the first ray on its face
for lt, a in ((mask_spot, (-1.0, -8.5, -3.0)), (rim, (5.0, 9.0, 8.0)), (moonF, (-4.0, -3.0, 3.0)), (warmF, (2.0, -5.0, -2.0)), (sunF, (0.3, -10.0, -1.0))):
    lt.location = Vector(a)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))
beam = light("T_Beam", "SPOT", 2000, (1.0, 0.1, 0.05), (0, 0, 0)); beam.data.spot_size = math.radians(9); beam.data.spot_blend = 0.4
beam.parent = HP; beam.location = (-0.11, -0.3, 0.06)
c = beam.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

# LANTERNFOLD egg (new place): on the snowy roof of the last car, by the back edge (shots 1, 4, 5)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (front_x(0) + REAR + 0.7, 0.75, CZ + 3.12), size=0.17)
    try:
        EGG.parent = TR; EGG.matrix_parent_inverse = Matrix.Translation(Vector(TR.location)).inverted()
    except Exception as e:
        print("egg parent", e)
except Exception as e:
    print("egg failed", e)

# ---------------- lights ----------------
lit = lambda t: 1.0 if base_f(t) > 0.5 else 0.0
keyE(mask_spot, ksF(260, hush_f), "CONSTANT"); keyE(rim, ksF(1900, hush_f), "CONSTANT"); keyE(moonF, ksF(550, lambda t: hush_f(t) * (0.4 if ray_f(t) else 1.0)), "CONSTANT")
keyE(warmF, ksF(600, lambda t: lit(t) * (1.0 if hush_f(t) > 0 else 0.0)), "CONSTANT")
keyE(sunF, ksF(3200, lambda t: ray_f(t) * (1.0 if hush_f(t) > 0 else 0.0)), "CONSTANT")
beam_on = lambda t: 1.0 if (lit(t) and hush_f(t) > 0 and (1.0 <= t < 2.9 or 4.4 <= t < 7.0)) else 0.0
keyE(beam, ksF(2000, beam_on, (2.9, 4.4)), "CONSTANT")
keyE(LAMPL, ksF(45, base_f), "CONSTANT"); keyE(DOORL, ksF(60, base_f), "CONSTANT")
lq = lampM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(lq, lampM.node_tree, ksF(7.0, base_f), "CONSTANT")
dq = doorM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(dq, doorM.node_tree, ksF(4.0, base_f), "CONSTANT")
trn = lambda t: max(base_f(t), 0.3) if base_f(t) > 0 else (0.15 if world_f(t) > 0 else 0.05)
keyE(TRAINL, ksF(600, trn), "CONSTANT"); keyE(TRAINL2, ksF(400, trn), "CONSTANT")
wq = winM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(wq, winM.node_tree, ksF(5.0, trn), "CONSTANT")
keyE(HEAD, ksF(3000, lambda t: max(base_f(t), 0.2)), "CONSTANT")
keyE(FILL, ksF(30, lambda t: max(base_f(t), 0.5 * world_f(t))), "CONSTANT")
keyE(MK, ksF(3.2, lambda t: world_f(t) * (0.45 if day_f(t) else 1.0)), "CONSTANT")
keyE(SUNK, ksF(3.6, lambda t: ray_f(t) + 0.35 * (day_f(t) - ray_f(t))), "CONSTANT")
# sky: night blue -> dawn (a step on the 9.4 cut); its strength follows the blinks
BGC = [(0, (0.12, 0.14, 0.29, 1)), (SUNUP - 0.01, (0.12, 0.14, 0.29, 1)), (SUNUP, (0.36, 0.34, 0.52, 1)), (LOOP_T - 0.01, (0.4, 0.42, 0.6, 1)), (LOOP_T, (0.12, 0.14, 0.29, 1))]
for t, v in BGC: BG.default_value = v; BG.keyframe_insert("default_value", frame=F(t))
keyval(BGS, w.node_tree, ksF(1.0, world_f), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, ksF(6, lambda t: (0.3 if day_f(t) else 1.0) if world_f(t) > 0 else 0.0), "CONSTANT")
pq_ = puffM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(pq_, puffM.node_tree, ksF(0.2, world_f), "CONSTANT")
dl = dawnLo.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(dl, dawnLo.node_tree, ksF(0.5, lambda t: world_f(t) * (5.0 if day_f(t) else 1.0)), "CONSTANT")
dh = dawnHi.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(dh, dawnHi.node_tree, ksF(0.25, lambda t: world_f(t) * (5.0 if day_f(t) else 1.0)), "CONSTANT")
su = sunM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(su, sunM.node_tree, ksF(14.0, day_f), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, ksF(lo.data.energy, world_f), "CONSTANT")
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]    # his signal lamp: 96 = 1.6, 60 = 1.0, 0 dark, 21 = 0.35
def eye_f(t):
    if base_f(t) == 0.0: return 0
    if DARK1 <= t < SUNUP: return 21
    if t >= 16.4: return 60
    return 96
SE = [(t, eye_f(t)) for t, _ in ksF(1, base_f)]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
def green_f(t):
    if hush_f(t) == 0.0 and not (DARK0 <= t < DARK1 and t >= STEPD): return 0.0
    if DARK0 <= t < DARK1: return 16
    return 14
GR = [(t, green_f(t)) for t, _ in ksF(1, base_f, (STEPD,))]
keyE(greenL, [(t, e * 11.5) for t, e in GR], "CONSTANT")
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(gm, M("H_Green").node_tree, GR, "CONSTANT")
hl = lambda t: 1.0 if hush_f(t) >= 0.6 else (0.5 if hush_f(t) > 0 else 0.0)
for mn in ("H_Bone", "H_Pale"):
    bs = M(mn).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e0 = bs.default_value * (0.55 if mn == "H_Bone" else 1.0)
    keyval(bs, M(mn).node_tree, ksF(e0, hl), "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, ksF(e0, hl), "CONSTANT")
if EGG is not None:
    pq = M("LF_Paper").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(pq, M("LF_Paper").node_tree, ksF(3.0, world_f), "CONSTANT")

# ---------------- each step shakes the camera; the moving train rumbles ----------------
RIG = empty("Cam_Rig", (0, 0, 0))
for f in range(1, END + 1):
    t = (f - 1) / FPS; sh = 0.0
    for s in STEPS:
        if 0 <= t - s < 1.2:
            u = t - s; sh += 0.035 * math.exp(-u * 9) * math.sin(u * 70)
    if SINK0 <= t < SINK1: sh += 0.008 * math.sin(t * 50)                          # the snow shudders as it sinks
    key(RIG, "location", f, Vector((0, 0, sh)))
lin(RIG)
TRIG = empty("Cam_TrainRig", (0, 0, 0), TR)                                           # cameras riding the train (small rumble)
for f in range(1, END + 1):
    t = (f - 1) / FPS; sh = 0.004 * math.sin(t * 2 * math.pi / 0.11) if t >= 11.0 else 0.0
    key(TRIG, "location", f, Vector((0, 0, sh)))
lin(TRIG)

# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None, tparent="same"):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.02; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc; c.parent = parent or RIG
    if isinstance(look, str): tgt = O[look]
    else:
        tgt = bpy.data.objects.new("Cam_T_" + name, None); sc.collection.objects.link(tgt); tgt.location = look
        tgt.parent = (parent or RIG) if tparent == "same" else tparent
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
def mask_w(i, dz=0.0):                                                               # mask world position at Hush key i
    t, base, lean, yaw = HK[i]
    return base + Euler((math.radians(lean), 0, math.radians(yaw)), "XYZ").to_matrix() @ MASKL + Vector((0, 0, dz))
PL = Vector((PLX, 0.0, 0.45))                                                        # platform spot (train-local)
P0 = PLW(0)
C1 = ((-4.8, 8.2, 0.75), (0.1, 0.3, 1.6), 19)
cam("Cam_01", 0, *C1)                                                                # Rook small in the lit door, dawn line behind; 0.27 the FOOTPRINT slams down
m2 = mask_w(1); cam("Cam_02", STEPS[1], (-1.6, -4.6, 1.0), tuple(Vector((0.0, 0.0, 1.2)).lerp(m2, 0.55)), 15)   # step 2: the mask leans over the last car
cam("Cam_03", 2.9, tuple(PL + Vector((0.3, 2.2, 1.75))), tuple(PL + Vector((0, 0, 1.1))), 24, TRIG)                  # Rook: "Sun's up soon. Hold on."
cam("Cam_04", 4.2, (10.0, 4.5, 1.6), (-0.5, 5.0, 5.5), 14)                           # wide along the line: tiny train end, giant in the snow (steps 3-4)
cam("Cam_05", 5.65, (-0.9, -2.6, 1.5), (0.6, 6.0, 6.5), 14)                          # behind him low: his eye blinks again (step 5, finger)
cam("Cam_06", 6.6, (-0.6, -1.0, 1.1), tuple(Vector((P0.x, 0.0, 1.6)).lerp(mask_w(4), 0.8)), 12)   # SMALL YOU, GIANT ABOVE
cam("Cam_07", DARK1, (-0.3, -1.1, -0.02), (-0.11, -0.2, 0.3), 30, HP)              # SIGNATURE EYE macro (0.35) "...Don't move."
cam("Cam_08", SUNUP, (P0.x + 0.2, 2.6, 1.35), (P0.x - 0.6, -40.0, 3.2), 20)        # the sun's rim breaks over the peaks behind him
cam("Cam_09", SUNRAY + 0.1, (2.4, -2.2, 1.4), tuple(Vector((P0.x, 0, 1.6)).lerp(mask_w(5), 0.92)), 15)   # gold on its face: "Good morning." - it sinks
cam("Cam_10", 11.0, (9.0, -15.0, 3.0), (0.0, 5.0, 4.0), 16)                          # wide in the dawn: it sinks into the snow, the train goes on
cam("Cam_11", 12.4, tuple(PL + Vector((0.2, -1.6, 1.0))), (mask_w(5).x, 6.2, 1.0), 18, TRIG, RIG)   # over his shoulder: its eyes go under the snow
cam("Cam_12", 14.6, (-8.0, 26.0, 6.0), (6.0, 0.0, 2.0), 16)                          # wide from the north: the train away into the sunrise, six footprints
cam("Cam_13", 16.4, tuple(PL + Vector((0.08, -0.95, 0.85))), tuple(PL + Vector((0, 0, 1.05))), 18, TRIG)   # Rook to us: "Six steps. Then the sun."
cam("Cam_14", 18.3, tuple(PL + Vector((-1.45, -1.0, 1.05))), tuple(PL + Vector((0, 0.05, 0.85))), 26, TRIG)  # HONEST KEY: hmph, key spins, wing, glance
cam("Cam_15", LOOP_T, *C1)                                                           # LOOP: back to shot 1
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film46.blend"))
print("film46 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "egg", EGG is not None)
