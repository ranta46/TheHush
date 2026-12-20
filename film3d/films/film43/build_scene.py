# GLOAMRUN 3D Film 48 "Six Steps Away" (VERTICAL short, 22.5 s). COUNT ITS STEPS (IT MOVES WHEN THE LAMP BLINKS, CANON) + ROOK'S HONEST KEY (CANON 12-20)
# + SIGNATURE EYE + SMALL YOU, GIANT ABOVE, seamless LOOP.
# Run INSIDE Blender on hush_lookdev.blend. A covered iron WALKWAY high over a snowy station yard at night; the last train waits below, windows lit.
# Frame 0: the mask in window 4, eyes SHUT; 0.12-0.27 blink -> lit: one step closer, eyes OPEN (step 1). Step 2: it bends over the passenger train.
# Clever move (new): Rook can't stop blinking - so he makes his blinks BAIT. He walks to the far end of the walkway and blinks on purpose:
# each blink it steps toward HIS lamp (steps 3-5, one window along each time), away from the train. Step 6 in the black at the last window;
# eye macro 0.35 "...Don't move." He drops under the sill and runs back in the dark; whistle; the last car pulls out, his lamp holds it frozen.
# "Six steps. Not one on the train." -> HONEST KEY: "Hmph. Too slow." 0.3 s -> key SPINS + three FAST ticks -> wing clamps key -> "...Not a word." -> loop.
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film43"; os.makedirs(OUT, exist_ok=True)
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
def box():
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); return bm
def cyl(r1, r2, d, seg=16):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r1, radius2=r2, depth=d); return bm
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

# ---------------- clean previous build ----------------
for o in list(bpy.data.objects):
    if o.name.startswith(("S_", "L_", "Cam_", "T_", "V_", "Peek", "LF_")): bpy.data.objects.remove(o, do_unlink=True)
for o in list(sc.collection.all_objects):
    if o.animation_data: o.animation_data_clear()
sc.timeline_markers.clear()
for n in ("HCam", "MoonDisc", "MaskLight", "WarmRim", "SignalGlow"):
    if n in O: bpy.data.objects.remove(O[n], do_unlink=True)
for o in list(bpy.data.objects):                                                    # we are INSIDE a car: hide the toy train outside + rails
    if o.name.startswith(("Rail", "GroundLetter", "Car", "Cab", "Wheel", "Boiler", "Stack", "Lamp")) and not o.name.startswith("CarI"):
        o.hide_render = True; o.hide_viewport = True
rr = random.Random(4848)
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rot in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[0], 3, "X") @ Matrix.Rotation(rot[1], 3, "Z"), verts=g)
        bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)


# ---------------- timing ----------------
LOOP_T = 22.0
BLINKS = [(0.12, 0.27), (2.45, 2.60), (4.85, 5.00), (7.25, 7.40), (9.65, 9.80)]     # his lamp-eye blinks dark; lit again = one STEP closer
DARK0, DARK1 = 11.0, 12.0                                                           # long dark at the last window; step 6 in the black at 11.5
STEPD = 11.5
RUN0, RUN1 = 13.8, 15.5                                                             # he drops under the sill and runs back in the dark (eye 0.35)
PLAT = 15.6                                                                         # cut: the last car's back platform, train pulling out
GO = 15.0
EMB = 0.06
STEPS = [b for a, b in BLINKS] + [STEPD]                                            # 6 steps
def base_f(t):                                                                      # 1 = lit, 0 = blink dark, EMB = embers (peak / run)
    if t >= PLAT: return 1.0
    for a, b in BLINKS:
        if a <= t < b: return 0.0
    if DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < PLAT: return EMB
    return 1.0
def ksF(e0, fn, extra=()):
    pts = sorted({0.0, LOOP_T} | {a for a, b in BLINKS} | {b for a, b in BLINKS} | {DARK0, DARK1, PLAT} | set(extra))
    return [(t, e0 * fn(t)) for t in pts]
def drive(t):                                                                       # metres the last car has pulled away (platform scenery moves -y)
    return 0.0 if (t < GO or t >= LOOP_T) else 0.45 * (t - GO) ** 2

# ---------------- the WALKWAY (floor z=0, window side y=+W, along x) ----------------
W = 1.0; CL = 3.2; CH = 2.5
WZ0, WZ1, WWD = 0.8, 2.0, 0.8
WX = [-2.4, -1.2, 0.0, 1.2, 2.4]                                                    # 5 windows, 0 = far (west) end, 4 = over the train cars
WZC = (WZ0 + WZ1) / 2
iron = newM("S_Iron", (0.05, 0.07, 0.08), rough=0.5, metal=0.6); ironD = newM("S_IronD", (0.02, 0.025, 0.03), rough=0.6, metal=0.5)
boards = newM("S_Boards", (0.12, 0.075, 0.045), rough=0.8); ceilM = newM("S_Ceil", (0.1, 0.11, 0.12), rough=0.8)
brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9)
frost = newM("S_Frost", (0.75, 0.85, 0.95), emit=0.25, rough=0.9)
pboxes("S_Floor", boards, [((0, 0, -0.05), (2 * CL + 0.2, 2 * W + 0.2, 0.1), (0, 0))])
pboxes("S_Planks", ironD, [((x, 0, 0.002), (0.015, 2 * W, 0.01), (0, 0)) for x in [-3.1 + 0.25 * i for i in range(25)]])
pboxes("S_Roof", ceilM, [((0, 0, CH + 0.05), (2 * CL + 0.4, 2 * W + 0.5, 0.1), (0, 0))])
pboxes("S_RoofRibs", ironD, [((x, 0, CH - 0.05), (0.08, 2 * W, 0.1), (0, 0)) for x in (-3.0, -1.8, -0.6, 0.6, 1.8, 3.0)])
pboxes("S_EndWalls", iron, [((sx * CL, 0, CH / 2), (0.1, 2 * W + 0.2, CH + 0.1), (0, 0)) for sx in (-1, 1)] + [((0, -W - 0.05, CH / 2), (2 * CL, 0.1, CH + 0.1), (0, 0))])
y = W + 0.05
WALL = [((0, y, WZ0 / 2), (2 * CL, 0.1, WZ0), (0, 0)), ((0, y, (WZ1 + CH) / 2), (2 * CL, 0.1, CH - WZ1), (0, 0))]
edges = [-CL] + sum([[x - WWD / 2, x + WWD / 2] for x in WX], []) + [CL]
for k in range(0, len(edges), 2):
    a, b = edges[k], edges[k + 1]
    if b - a > 0.01: WALL.append((((a + b) / 2, y, WZC), (b - a, 0.1, WZ1 - WZ0), (0, 0)))
pboxes("S_Walls", iron, WALL)
LAT = []                                                                            # iron lattice X-braces between the windows (inside face)
for k in range(0, len(edges), 2):
    a, b = edges[k], edges[k + 1]
    if b - a > 0.3:
        L = math.hypot(b - a, WZ1 - WZ0)
        for sgn in (-1, 1):
            LAT.append((((a + b) / 2, W - 0.01, WZC), (0.04, 0.02, L), (sgn * math.atan2(b - a, WZ1 - WZ0), 0)))
for i, (l, s, r) in enumerate(LAT):
    o = pboxes("S_Brace%d" % i, ironD, [((0, 0, 0), s, (0, 0))]); o.location = l; o.rotation_euler = (0, r[0], 0)
pboxes("S_Rivets", brass, [((x, W - 0.02, z), (0.03, 0.02, 0.03), (0, 0)) for x in [-3.0 + 0.3 * i for i in range(21)] for z in (0.1, 0.7, 2.1, 2.4)])
FR = []
for x in WX:
    FR += [((x, W, WZ0 - 0.03), (WWD + 0.1, 0.3, 0.06), (0, 0)), ((x, W, WZ1 + 0.03), (WWD + 0.1, 0.14, 0.06), (0, 0)),
           ((x - WWD / 2, W, WZC), (0.07, 0.14, WZ1 - WZ0), (0, 0)), ((x + WWD / 2, W, WZC), (0.07, 0.14, WZ1 - WZ0), (0, 0)),
           ((x, W, WZC), (0.03, 0.06, WZ1 - WZ0), (0, 0))]
pboxes("S_Frames", brass, FR)
FRO = []
for x in WX:
    for cx in (x - WWD / 2, x + WWD / 2):
        for cz in (WZ0, WZ1):
            for k in range(5):
                u = rr.uniform(0, 0.2); v = rr.uniform(0, 0.2 - u); sx = 1 if cx < x else -1; sz = 1 if cz == WZ0 else -1
                FRO.append(((cx + sx * (0.03 + u), W - 0.02, cz + sz * (0.03 + v)), (rr.uniform(0.04, 0.09), 0.01, rr.uniform(0.04, 0.09)), (0, rr.uniform(0, 3))))
pboxes("S_FrostBits", frost, FRO)
snowIn = newM("S_SnowIn", (0.65, 0.7, 0.82), rough=0.9)
pboxes("S_SnowDrift", snowIn, [((rr.uniform(-3, 3), W - 0.12, 0.02), (rr.uniform(0.2, 0.5), 0.18, 0.04), (0, rr.uniform(0, 3))) for _ in range(14)])
signM = newM("S_Sign", (0.85, 0.8, 0.6), emit=0.6)
pboxes("S_SignBoard", ironD, [((CL - 0.06, 0, 2.05), (0.03, 0.9, 0.28), (0, 0))])
# three hanging lamps (warm) - they swing on each step
lampM = newM("S_Bulb", (1.0, 0.7, 0.35), emit=7.0)
LAMPS = []; LAMPL = []
for i, lx in enumerate((-2.0, 0.0, 2.0)):
    pv = empty("S_LampPiv%d" % i, (lx, 0.0, CH - 0.02))
    mk("S_LampCord%d" % i, cyl(0.008, 0.008, 0.4, 6), ironD, (0, 0, -0.2), parent=pv)
    mk("S_LampShade%d" % i, cyl(0.06, 0.15, 0.12, 14), brass, (0, 0, -0.45), parent=pv)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=6, radius=0.05); mk("S_BulbO%d" % i, bm, lampM, (0, 0, -0.53), parent=pv, smooth=True)
    LAMPL.append(light("S_LampL%d" % i, "POINT", 45, (1.0, 0.7, 0.4), (0, 0, -0.65), pv)); LAMPS.append(pv)
for pv in LAMPS:
    for f in range(1, END + 1):
        t = (f - 1) / FPS; a = 0.0
        for s in STEPS:
            if 0 <= t - s < 3.0: a += 0.22 * math.exp(-(t - s) * 1.6) * math.sin((t - s) * 7.0)
        key(pv, "rotation_euler", f, a, 1)
    lin(pv)

# ---------------- outside: the snowy station yard far below + the last train (warm windows) ----------------
GZ = -6.0
G = O["Ground"]; G.location = (0, 0, GZ); G.scale = (G.scale[0] * 20, G.scale[1] * 20, G.scale[2])
snowM = newM("S_Snow", (0.7, 0.76, 0.9), rough=0.9); G.data.materials.clear(); G.data.materials.append(snowM)
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
RA = []; SL = []
for ty in (4.6, 8.2, 11.8):
    RA += [((0, ty + sy * 0.72, GZ + 0.05), (200, 0.07, 0.06), (0, 0)) for sy in (-1, 1)]
    SL += [((-60 + k * 0.9, ty, GZ + 0.02), (0.24, 2.1, 0.05), (0, 0)) for k in range(134)]
pboxes("S_Rails", railM, RA); pboxes("S_Sleepers", sleepM, SL)
pboxes("S_WalkLegs", iron, [((x, sy, GZ / 2), (0.25, 0.25, -GZ), (0, 0)) for x in (-3.0, 3.0) for sy in (-0.9, 0.9)])
carM = newM("S_CarBody", (0.08, 0.16, 0.3), rough=0.5, metal=0.2); roofM = newM("S_CarRoof", (0.5, 0.55, 0.65), rough=0.8)
winM = newM("S_CarWin", (1.0, 0.72, 0.4), emit=5.0)
CARS = []; CW = []; CR = []
for c in range(3):
    x0 = 1.0 + c * 7.4
    CARS.append(((x0 + 3.4, 4.6, GZ + 1.6), (6.8, 2.6, 2.4), (0, 0))); CR.append(((x0 + 3.4, 4.6, GZ + 2.9), (6.9, 2.4, 0.3), (0, 0)))
    for k in range(7):
        CW.append(((x0 + 0.5 + k * 0.92, 4.6 - 1.31, GZ + 1.9), (0.55, 0.02, 0.6), (0, 0)))
        CW.append(((x0 + 0.5 + k * 0.92, 4.6 + 1.31, GZ + 1.9), (0.55, 0.02, 0.6), (0, 0)))
pboxes("S_Cars", carM, CARS); pboxes("S_CarRoofs", roofM, CR); pboxes("S_CarWins", winM, CW)
TRAINL = light("S_TrainGlow", "POINT", 900, (1.0, 0.65, 0.35), (8.0, 2.8, GZ + 2.5))
pboxes("S_YardPoles", iron, [((-20 + k * 8.0, 15.0, GZ + 3.0), (0.14, 0.14, 6.0), (0, 0)) for k in range(7)])
pineM = newM("S_Pine", (0.02, 0.045, 0.035), rough=1); pineS = newM("S_PineSnow", (0.6, 0.66, 0.8), rough=0.9)
bm = bmesh.new(); bm2 = bmesh.new()
for k in range(140):
    x = rr.uniform(-90, 90); yv = rr.uniform(22, 110); h = rr.uniform(6, 13)
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, yv, GZ - 0.4 + h * (0.25 + lv * 0.22)), verts=g)
    g = bmesh.ops.create_cone(bm2, cap_ends=True, segments=7, radius1=h * 0.1, radius2=0.0, depth=h * 0.18)["verts"]
    bmesh.ops.translate(bm2, vec=(x, yv, GZ - 0.4 + h * 0.9), verts=g)
mk("S_Pines", bm, pineM); mk("S_PineTops", bm2, pineS)

# ---------------- the LAST CAR's back platform (a separate set at P0, facing -y; the yard + walkway recede behind it) ----------------
P0 = Vector((0.0, -60.0, GZ + 1.3))
BW = empty("S_BackWorld", (0, 0, 0))
for f in range(1, END + 1):
    BW.location[1] = -drive((f - 1) / FPS); BW.keyframe_insert("location", index=1, frame=f)
lin(BW)
endM = newM("S_CarEnd", (0.08, 0.16, 0.3), rough=0.5, metal=0.2); plateM = newM("S_Plate", (0.04, 0.04, 0.05), rough=0.5, metal=0.6)
endWin = newM("S_EndWin", (1.0, 0.72, 0.4), emit=4.0)
pboxes("S_PlatFloor", plateM, [((P0.x, P0.y - 0.1, P0.z - 0.05), (2.6, 1.6, 0.1), (0, 0))])
pboxes("S_PlatEnd", endM, [((P0.x - 0.85, P0.y + 0.75, P0.z + 1.2), (0.9, 0.1, 2.4), (0, 0)), ((P0.x + 0.85, P0.y + 0.75, P0.z + 1.2), (0.9, 0.1, 2.4), (0, 0)),
                           ((P0.x, P0.y + 0.75, P0.z + 2.2), (0.8, 0.1, 0.4), (0, 0)), ((P0.x, P0.y + 0.8, P0.z + 2.5), (2.8, 0.4, 0.2), (0, 0))])
pboxes("S_PlatDoor", endM, [((P0.x, P0.y + 0.78, P0.z + 0.55), (0.8, 0.06, 1.1), (0, 0))])
pboxes("S_PlatDoorWin", endWin, [((P0.x, P0.y + 0.73, P0.z + 1.45), (0.55, 0.02, 0.6), (0, 0)), ((P0.x - 0.85, P0.y + 0.69, P0.z + 1.5), (0.5, 0.02, 0.55), (0, 0)),
                                 ((P0.x + 0.85, P0.y + 0.69, P0.z + 1.5), (0.5, 0.02, 0.55), (0, 0))])
pboxes("S_PlatRail", brass, [((P0.x, P0.y - 0.85, P0.z + 0.95), (2.5, 0.04, 0.04), (0, 0)), ((P0.x, P0.y - 0.85, P0.z + 0.5), (2.5, 0.03, 0.03), (0, 0))] +
       [((P0.x + dx, P0.y - 0.85, P0.z + 0.48), (0.04, 0.04, 0.95), (0, 0)) for dx in (-1.2, -0.6, 0.0, 0.6, 1.2)] +
       [((P0.x + sx * 1.25, P0.y - 0.1, P0.z + 0.95), (0.04, 1.5, 0.04), (0, 0)) for sx in (-1, 1)])
PLAMP = light("S_PlatLamp", "POINT", 0, (1.0, 0.7, 0.4), (P0.x - 0.9, P0.y + 0.4, P0.z + 2.0))
pboxes("S_PlatLampBox", brass, [((P0.x - 0.9, P0.y + 0.62, P0.z + 2.0), (0.14, 0.14, 0.2), (0, 0))])
pboxes("S_PlatLampGlass", lampM, [((P0.x - 0.9, P0.y + 0.54, P0.z + 2.0), (0.09, 0.02, 0.13), (0, 0))])
RB = []; SB = []
RB += [((P0.x + sx * 0.72, P0.y - 100, GZ + 0.05), (0.07, 200, 0.06), (0, 0)) for sx in (-1, 1)]
SB += [((P0.x, P0.y - 1.0 - k * 0.9, GZ + 0.02), (2.1, 0.24, 0.05), (0, 0)) for k in range(130)]
pboxes("S_BackRails", railM, RB, parent=BW); pboxes("S_BackSleepers", sleepM, SB, parent=BW)
WALKY = P0.y - 20.0                                                                 # the walkway seen from the platform (a lit silhouette)
walkWin = newM("S_WalkWin", (1.0, 0.72, 0.4), emit=3.5)
pboxes("S_FarWalk", iron, [((P0.x, WALKY, GZ + 7.3), (14.0, 2.2, 2.6), (0, 0))] + [((P0.x + x, WALKY, GZ + 3.0), (0.3, 0.3, 6.0), (0, 0)) for x in (-6.5, 6.5)], parent=BW)
pboxes("S_FarWalkWins", walkWin, [((P0.x + x, WALKY + 1.12, GZ + 7.4), (0.8, 0.02, 1.0), (0, 0)) for x in (-4.8, -2.4, 0.0, 2.4, 4.8)], parent=BW)
pboxes("S_BackPoles", iron, [((P0.x + sx * 4.0, P0.y - 8 - k * 9.0, GZ + 3.0), (0.14, 0.14, 6.0), (0, 0)) for k in range(12) for sx in (-1, 1)], parent=BW)
bm = bmesh.new()
for k in range(80):
    x = P0.x + rr.choice((-1, 1)) * rr.uniform(9, 60); yv = P0.y - rr.uniform(5, 140); h = rr.uniform(6, 12)
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, yv, GZ - 0.4 + h * (0.25 + lv * 0.22)), verts=g)
mk("S_BackPines", bm, pineM, parent=BW)
# LANTERNFOLD egg (new place): on the last car's back window sill, behind Rook (platform shots 16.4-22.0 s)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (P0.x + 1.0, P0.y + 0.66, P0.z + 1.2), size=0.15)
except Exception as e:
    print("egg failed", e)

# ---------------- sky / moon ----------------
EL = math.radians(24.0); AZ = math.radians(75)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.11, 0.13, 0.27, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.0; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass

# ---------------- ROOK ----------------
O["Rook"].parent = None
R = O["Rook"]; RPE = Vector((2.0, W - 0.65, 0.0)); RPW = Vector((-2.2, W - 0.65, 0.0)); RPP = Vector((P0.x + 0.15, P0.y - 0.15, P0.z))
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None
FILL = O["Fill"]
for t, p in ((0, (1.6, -0.6, 2.0)), (4.2, (1.6, -0.6, 2.0)), (4.21, (0.0, -0.6, 2.0)), (7.0, (-1.8, -0.6, 2.0)), (PLAT - 0.01, (-1.8, -0.6, 2.0)),
             (PLAT, (P0.x + 0.6, P0.y - 1.4, P0.z + 1.6)), (LOOP_T - 0.01, (P0.x + 0.6, P0.y - 1.4, P0.z + 1.6)), (LOOP_T, (1.6, -0.6, 2.0))):
    key(FILL, "location", F(t), Vector(p))
interp(FILL, "CONSTANT")
def rpos(t):
    if t >= LOOP_T or t < 4.2: return RPE
    if t < 7.0: u = (t - 4.2) / 2.8; u = u * u * (3 - 2 * u); return RPE.lerp(RPW, u)
    if t < RUN0: return RPW
    if t < RUN1:
        u = (t - RUN0) / (RUN1 - RUN0); return RPW.lerp(Vector((3.0, W - 0.9, 0.0)), u)
    if t < PLAT: return Vector((3.0, W - 0.9, 0.0))
    return RPP
WALKB = lambda t: (0.03 * abs(math.sin(t * 11)) if 4.2 <= t < 7.0 else 0.0) + (0.04 * abs(math.sin(t * 15)) if RUN0 <= t < RUN1 else 0.0)
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = rpos(t).copy(); p.z += WALKB(t)
    for s in STEPS:
        if 0 <= t - s < 0.12: p.z += 0.05
    key(R, "location", f, p)
interp(R, "LINEAR")
RZ = [(0, 180), (4.15, 180), (4.35, 270), (5.3, 270), (5.45, 215), (6.6, 215), (6.8, 270), (6.95, 180), (11.85, 180), (12.0, 360), (RUN0 - 0.05, 360), (RUN0 + 0.1, 450), (RUN1, 450),
      (PLAT - 0.01, 450), (PLAT, 0), (18.3, 0), (18.5, 180), (LOOP_T - 0.01, 180), (LOOP_T, 180)]
for t, a in RZ: key(R, "rotation_euler", F(t), math.radians(a), 2)
interp(R, "BEZIER")
# head: yaw / pitch (beak up = negative pitch)
HY = [(0, 0), (1.0, 0), (1.15, 30), (2.4, 30), (2.6, 0), (3.2, 0), (3.35, 40), (4.1, 40), (4.3, 0), (8.1, 0), (8.25, 35), (9.4, 35), (9.55, 0),
      (16.4, 0), (16.5, 0), (18.3, 0), (20.35, 0), (20.5, -125), (21.7, -125), (21.85, 0), (LOOP_T - 0.01, 0), (LOOP_T, 0)]
HPt = [(0, -4), (1.0, -4), (2.6, -4), (5.4, -8), (6.5, -8), (10.4, -14), (11.0, -14), (12.0, -4), (13.6, -4), (13.8, 6), (RUN1, 6), (PLAT, -4),
       (18.4, -4), (18.55, -28), (20.3, -28), (20.45, -6), (21.85, -6), (LOOP_T - 0.01, -4), (LOOP_T, -4)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
# HONEST KEY: normal tick; at 19.75-20.15 the key SPINS (two turns) with three FAST ticks 0.12 s apart + three tiny cap bobs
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
def cross(sd): return W0[sd][0] + Vector((sd * 0.07, -0.14, 0.02)), Vector(W0[sd][1]) + Vector((math.radians(-35), sd * -0.5, 0))
def clamp(sd): return W0[sd][0] + Vector((sd * 0.05, 0.16, 0.06)), Vector(W0[sd][1]) + Vector((math.radians(55), sd * -0.4, 0))
def tuck(sd): return W0[sd][0] + Vector((0, 0.02, 0.05)), Vector(W0[sd][1]) + Vector((math.radians(20), 0, 0))
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    if sd < 0:
        wkey(sd, 5.35, rest(sd)); wkey(sd, 5.55, flick(sd)); wkey(sd, 6.4, flick(sd)); wkey(sd, 6.6, rest(sd))        # "Hey, big face! Over here!"
        wkey(sd, 8.15, rest(sd)); wkey(sd, 8.35, flick(sd)); wkey(sd, 9.2, flick(sd)); wkey(sd, 9.4, rest(sd))        # "Follow my blinks."
        wkey(sd, 20.2, rest(sd)); wkey(sd, 20.32, clamp(sd)); wkey(sd, 21.75, clamp(sd)); wkey(sd, 21.9, rest(sd))    # one wing CLAMPS the key
    else:
        wkey(sd, 18.4, rest(sd)); wkey(sd, 18.55, tuck(sd)); wkey(sd, 20.2, tuck(sd)); wkey(sd, 20.35, rest(sd))
    wkey(sd, 12.0, rest(sd)); wkey(sd, 12.2, tuck(sd)); wkey(sd, 13.7, tuck(sd)); wkey(sd, 13.85, rest(sd))
    wkey(sd, LOOP_T - 0.01, rest(sd)); wkey(sd, LOOP_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]                                        # hmph foot kick
for t, a in ((0, 0), (18.9, 0), (19.02, -35), (19.2, 0), (LOOP_T, 0)): key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)

# ---------------- the Hush (approved model; only place / lean / yaw / pupils / finger animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
def yaw_to(src, dst):
    v = dst - src; return math.degrees(math.atan2(v.x, -v.y))
def wm(i, d, z, dx=0.0): return Vector((WX[i] + dx, W + d, z))
EYE_E = Vector((RPE.x, RPE.y, 1.05)); EYE_W = Vector((RPW.x, RPW.y, 1.05))
MS = [wm(4, 7.5, 2.5), wm(4, 5.6, 2.2), wm(4, 4.4, 0.4, 1.6), wm(2, 4.2, 1.9), wm(1, 3.3, 1.8), wm(0, 2.5, 1.7), wm(0, 1.35, 2.25)]
MPL = Vector((P0.x + 1.5, WALKY - 4.0, GZ + 9.8))                                     # on the platform shots: frozen by the walkway (rides on BW)
HK = [(0.0, MS[0], 8, yaw_to(MS[0], EYE_E)), (STEPS[0], MS[1], 10, yaw_to(MS[1], EYE_E)), (STEPS[1], MS[2], 34, yaw_to(MS[2], Vector((6.0, 2.0, GZ)))),
      (STEPS[2], MS[3], 14, yaw_to(MS[3], EYE_W)), (STEPS[3], MS[4], 18, yaw_to(MS[4], EYE_W)), (STEPS[4], MS[5], 22, yaw_to(MS[5], EYE_W)),
      (STEPD, MS[6], 38, yaw_to(MS[6], EYE_W)), (PLAT, MPL, 4, 180.0), (LOOP_T, MS[0], 8, yaw_to(MS[0], EYE_E))]
def hstate(t):
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t); off = Vector((0, -drive(t), 0)) if PLAT <= t < LOOP_T else Vector((0, 0, 0))
    key(H, "location", f, base_for(k[1], k[2], k[3]) + off); key(H, "rotation_euler", f, Euler((math.radians(k[2]), 0, math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
for n_ in ("H_Finger", "H_Hand"):                                                   # finger at its mouth from step 5 on (shh)
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEPS[4] - 0.01, -1.3), (STEPS[4], 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
# eyes = beats inside the steps: shut at frame 0, OPEN on the lamp at step 1, narrow on the train at step 2, wide pupils at the lens at the last step
EYEK = [(0.0, 0.0, 0.06, 1.0), (STEPS[0], 0.0, 1.0, 1.0), (STEPS[1], 0.0, 0.4, 1.1), (STEPS[2], 0.0, 1.0, 1.0), (STEPS[4], 0.0, 1.3, 1.3),
        (STEPD, 0.0, 1.0, 1.0), (LOOP_T, 0.0, 0.06, 1.0)]
for n_ in ("H_Pupil-1", "H_Pupil1"):
    o = O[n_]; x0 = o.location.x; s0 = o.scale.copy()
    for t, dx, sz, sx in EYEK:
        key(o, "location", F(t), x0 + dx, 0); key(o, "scale", F(t), Vector((s0.x * sx, s0.y, s0.z * sz)))
    interp(o, "CONSTANT")
def track(lt, tgt="H_Mask"):
    c = lt.constraints.new("TRACK_TO"); c.target = O[tgt]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    c = lt.constraints.new("COPY_LOCATION"); c.target = O[tgt]; c.use_offset = True
mask_spot = light("T_MaskLight", "SPOT", 230, (1.0, 0.75, 0.45), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30); track(mask_spot)
rim = light("T_HushRim", "SPOT", 1800, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40); track(rim)
moonF = light("T_MoonFace", "SPOT", 500, (0.7, 0.82, 1.0), (0, 0, 0)); moonF.data.spot_size = math.radians(30); track(moonF)
warmF = light("T_WarmFace", "SPOT", 600, (1.0, 0.55, 0.25), (0, 0, 0)); warmF.data.spot_size = math.radians(30); track(warmF)
for lt, a, b in ((mask_spot, (-1.0, -8.5, -3.0), (1.0, 9.0, -3.0)), (rim, (5.0, 9.0, 8.0), (-6.0, -9.0, 8.0)), (moonF, (-4.0, -3.0, 3.0), (4.0, 6.0, 3.0)),
                 (warmF, (2.0, -5.0, -2.0), (-2.0, 8.0, -4.0))):
    for t, p in ((0, a), (PLAT - 0.01, a), (PLAT, b), (LOOP_T - 0.01, b), (LOOP_T, a)): key(lt, "location", F(t), Vector(p))
    interp(lt, "CONSTANT")
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))
BT = empty("T_BeamTarget", MS[0])                                                  # Rook's red lamp beam on its face
for t, p in [(0, MS[0])] + [(HK[i][0], HK[i][1]) for i in range(1, 7)] + [(LOOP_T, MS[0])]:
    key(BT, "location", F(t), p)
interp(BT, "CONSTANT")
c_ = BT.constraints.new("COPY_LOCATION"); c_.target = O["H_Mask"]                   # (on the platform it follows the mask exactly)
c_.influence = 0.0; c_.keyframe_insert("influence", frame=1)
c_.influence = 0.0; c_.keyframe_insert("influence", frame=F(PLAT) - 1); c_.influence = 1.0; c_.keyframe_insert("influence", frame=F(PLAT))
c_.influence = 1.0; c_.keyframe_insert("influence", frame=END - 12); c_.influence = 0.0; c_.keyframe_insert("influence", frame=F(LOOP_T))
interp(BT, "CONSTANT")
beam = light("T_Beam", "SPOT", 2000, (1.0, 0.1, 0.05), (0, 0, 0)); beam.data.spot_size = math.radians(9); beam.data.spot_blend = 0.4
beam.parent = HP; beam.location = (-0.11, -0.3, 0.06)
c = beam.constraints.new("TRACK_TO"); c.target = BT; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

# ---------------- lights ----------------
lit = lambda t: 1.0 if base_f(t) > 0.5 else 0.0
mask_f = lambda t: 0.35 if DARK1 <= t < PLAT else base_f(t)                        # its face stays readable (dim) at the peak
keyE(mask_spot, ksF(230, mask_f), "CONSTANT"); keyE(rim, ksF(1800, mask_f), "CONSTANT"); keyE(moonF, ksF(500, mask_f), "CONSTANT")
keyE(warmF, ksF(600, lit), "CONSTANT")
keyE(beam, ksF(2000, lambda t: lit(t) * (0.0 if (3.2 <= t < 4.2 or 16.4 <= t) else 1.0), (3.2, 4.2, 16.4)), "CONSTANT")
for L_ in LAMPL: keyE(L_, ksF(45, lambda t: base_f(t) * (0.0 if t >= PLAT else 1.0)), "CONSTANT")
lq = lampM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(lq, lampM.node_tree, ksF(7.0, base_f), "CONSTANT")
keyE(PLAMP, [(0, 0), (PLAT - 0.01, 0), (PLAT, 60), (LOOP_T - 0.01, 60), (LOOP_T, 0)], "CONSTANT")
keyE(TRAINL, ksF(900, lambda t: max(base_f(t), 0.3) if base_f(t) > 0 else 0.15), "CONSTANT")
wq = winM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(wq, winM.node_tree, ksF(5.0, lambda t: max(base_f(t), 0.3) if base_f(t) > 0 else 0.15), "CONSTANT")
keyE(FILL, ksF(30, base_f), "CONSTANT"); keyE(MK, ksF(3.0, lambda t: max(base_f(t), 0.1 if base_f(t) > 0 else 0.0)), "CONSTANT")
keyval(BGS, w.node_tree, ksF(1.0, lambda t: max(base_f(t), 0.15) if base_f(t) > 0 else 0.0), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, ksF(6, lambda t: 1.0 if base_f(t) > 0 else 0.0), "CONSTANT")
fr_ = frost.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(fr_, frost.node_tree, ksF(0.25, base_f), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, ksF(lo.data.energy, base_f), "CONSTANT")
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]    # his signal lamp: 96 = 1.6, 60 = 1.0, 0 dark, 21 = 0.35
def eye_f(t):
    if base_f(t) == 0.0: return 0
    if DARK1 <= t < PLAT: return 21
    if t >= 16.4: return 60
    return 96
SE = [(t, eye_f(t)) for t, _ in ksF(1, base_f, (16.4,))]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
def green_f(t):
    if t < STEPS[0]: return 0.0
    if DARK0 <= t < DARK1: return 16
    return 14
GR = [(t, green_f(t)) for t in sorted({0.0, STEPS[0], DARK0, DARK1, LOOP_T})]
keyE(greenL, [(t, e * 11.5) for t, e in GR], "CONSTANT")
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(gm, M("H_Green").node_tree, GR, "CONSTANT")
for mn in ("H_Bone", "H_Pale"):
    bs = M(mn).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e0 = bs.default_value * (0.55 if mn == "H_Bone" else 1.0)
    keyval(bs, M(mn).node_tree, ksF(e0, lit), "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, ksF(e0, lit), "CONSTANT")
if EGG is not None:
    pq = M("LF_Paper").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(pq, M("LF_Paper").node_tree, ksF(3.0, lit), "CONSTANT")

# ---------------- each step shakes the walkway; the platform rocks once the car rolls ----------------
RIG = empty("Cam_Rig", (0, 0, 0))
for f in range(1, END + 1):
    t = (f - 1) / FPS; sh = 0.0
    for s in STEPS:
        if 0 <= t - s < 1.2:
            u = t - s; sh += 0.03 * math.exp(-u * 9) * math.sin(u * 70)
    if PLAT <= t < LOOP_T: sh += 0.004 * math.sin(t * 2 * math.pi / max(0.14, 0.45 - 0.04 * (t - PLAT)))
    key(RIG, "location", f, Vector((0, 0, sh)))
lin(RIG)

# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers; all on the shaking rig) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.02; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc; c.parent = parent or RIG
    if isinstance(look, str): tgt = O[look]
    else:
        tgt = bpy.data.objects.new(name + "_T", None); sc.collection.objects.link(tgt); tgt.location = look; tgt.name = "Cam_T_" + name; tgt.parent = parent or RIG
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
def win_cam(i, m, back, frac=0.5, dz=-0.3):                                          # inside, through window i, at the mask m
    wc = Vector((WX[i], W, WZC + 0.2)); d = (wc - m).normalized(); p = wc + d * back
    p.y = min(p.y, W - 0.25); p.z = max(min(p.z, CH - 0.2), 0.3)
    dist = (m - p).length; lens = 12.0 / ((3.7 / frac) / dist / 2.0)
    return tuple(p), tuple(m + Vector((0, 0, dz))), lens
p, l, ln = win_cam(4, MS[1], 1.2, 0.5); cam("Cam_01", 0, p, l, ln)                 # frame 0: mask in window 4, eyes SHUT -> 0.27 step 1, eyes OPEN
cam("Cam_02", 1.0, (RPE.x - 0.9, RPE.y - 0.75, 1.2), (WX[4] + 0.6, W + 3.0, 1.9), 17)   # over his shoulder: "It steps when my lamp blinks."
cam("Cam_03", 2.45, (WX[4] - 0.2, W - 0.3, 1.9), (WX[4] + 2.0, W + 3.4, -1.4), 15)       # blink -> it bends over the lit train below
cam("Cam_04", 3.2, (RPE.x - 0.8, RPE.y - 0.55, 1.0), (RPE.x, RPE.y, 1.05), 22)    # Rook: "It wants the train. Not tonight."
cam("Cam_05", 4.2, (-3.0, -0.7, 1.35), (1.5, W + 0.3, 1.25), 14)                  # the walkway: he walks toward us, blinking on purpose (step 3)
p, l, ln = win_cam(2, MS[3], 1.0, 0.55); cam("Cam_06", 6.0, p, l, ln)              # its eyes on HIS lamp now
cam("Cam_07", 7.0, (3.0, -0.7, 1.35), (-1.6, W + 0.3, 1.3), 14)                   # from the far end: Rook small, the mask one window along (step 4)
cam("Cam_08", 8.1, (RPW.x + 0.85, RPW.y - 0.6, 1.05), (RPW.x, RPW.y, 1.05), 22)   # Rook: "That's it. Follow my blinks."
p, l, ln = win_cam(0, MS[5], 0.9, 0.62); cam("Cam_09", 9.65, p, l, ln)             # step 5: pupils wide at the lens, finger up
cam("Cam_10", 10.4, (RPW.x + 0.7, RPW.y - 0.9, 0.45), (WX[0] + 0.1, W + 1.5, 2.6), 14)   # SMALL YOU, GIANT ABOVE: the mask fills the glass over him
cam("Cam_11", DARK1, (-0.3, -1.1, -0.02), (-0.11, -0.2, 0.3), 30, HP)              # SIGNATURE EYE macro (0.35) "...Don't move."
cam("Cam_12", RUN0, (3.0, -0.75, 0.6), (-2.0, W - 0.3, 0.6), 16)                  # he runs back low in the dark, only his dim red eye
cam("Cam_13", PLAT, (RPP.x + 0.75, RPP.y + 0.55, P0.z + 1.25), (P0.x + 0.6, WALKY, GZ + 7.0), 24, parent=None)   # back platform: his beam holds it frozen
cam("Cam_14", 16.4, (RPP.x + 0.1, RPP.y - 1.05, P0.z + 1.05), (RPP.x, RPP.y, P0.z + 1.15), 28, parent=None)       # Rook to us: "Six steps. Not one on the train."
cam("Cam_15", 18.3, (RPP.x + 0.95, RPP.y - 0.85, P0.z + 1.0), (RPP.x, RPP.y + 0.05, P0.z + 0.95), 26, parent=None)   # HONEST KEY: hmph, key spins, wing, glance
p, l, ln = win_cam(4, MS[1], 1.2, 0.5); cam("Cam_16", LOOP_T, p, l, ln)            # LOOP: back to shot 1 (eyes shut)
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film43.blend"))
print("film43 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "egg", EGG is not None)
