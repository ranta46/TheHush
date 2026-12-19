# GLOAMRUN 3D Film 47 "Four Looks" (VERTICAL short, 24.5 s). THE HUSH ACTS WITH ITS EYES ONLY + IT MOVES WHEN THE LAMP BLINKS (CANON)
# + LIVE COUNT ("Count its looks.") + SMALL YOU, GIANT ABOVE peak + ROOK'S HMPH + THREE TICKS + SIGNATURE EYE, seamless LOOP.
# Run INSIDE Blender on hush_lookdev.blend. A LOCOMOTIVE CAB stopped at a snowy forest water crane at night: 3 side windows.
# Frame 0: the mask in the far window, eyes SHUT; 0.25 s they OPEN (look 1). Each blink of his clockwork lamp-eye = black + boom, lit again =
# one window closer + a new look (2.7 narrow, 5.3 pupils wide at the lens). Rook cannot stop blinking - so he swings the drivers brass mirror
# out at it: it is lit and WATCHED - by itself. Look 4 (8.45): its pupils lock into slits on its own face. It cannot step.
# He pulls the regulator; the jolt swings the mirror back -> black, one step, it leans in at his window. Eye macro 0.35 "...Don't move."
# He pushes the mirror out again: frozen, and the train rolls away from it. "Hmph. Too slow." + three loud key ticks + cap bobs -> loop.
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film42"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 588; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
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
rr = random.Random(4747)
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rot in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[0], 3, "X") @ Matrix.Rotation(rot[1], 3, "Z"), verts=g)
        bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)


# ---------------- timing ----------------
LOOP_T = 24.0
BLINKS = [(0.15, 0.25), (2.45, 2.70), (5.05, 5.30)]                                  # Rook's lamp-eye blinks dark; when lit again = one LOOK (+ a step)
LOOK4 = 8.45                                                                        # in the mirror: its pupils lock into slits (look 4)
MIR_OUT = (7.75, 7.95)                                                              # Rook swings the cab mirror out at it
DARK0, DARK1 = 11.20, 12.20                                                         # the regulator jolt swings the mirror back: every light out, black; step at 11.7
STEPD = 11.7
RELIT = 14.0                                                                        # he pushes the mirror out again: lit, frozen, the train goes
GO = 14.2
EMB = 0.06
def base_f(t):                                                                      # 1 = lit, 0 = blink dark, EMB = after the dark peak
    for a, b in BLINKS:
        if a <= t < b: return 0.0
    if DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < RELIT: return EMB
    return 1.0
def ksF(e0, fn, extra=()):                                                          # constant keys at every change of fn
    pts = sorted({0.0, LOOP_T} | {a for a, b in BLINKS} | {b for a, b in BLINKS} | {DARK0, DARK1, RELIT} | set(extra))
    return [(t, e0 * fn(t)) for t in pts]
def drive(t):                                                                       # metres the train has pulled away (scenery moves -x)
    return 0.0 if (t < GO or t >= LOOP_T) else 0.9 * (t - GO) ** 2

# ---------------- the LOCOMOTIVE CAB at a snowy forest halt (floor z=0, window side y=+W, firebox wall x=+CL) ----------------
W = 1.3; CL = 1.6; CH = 2.4
WZ0, WZ1, WWD = 0.85, 1.95, 0.75
WX = [-1.05, 0.0, 1.05]                                                             # 3 side windows, 0 = nearest Rook
WZC = (WZ0 + WZ1) / 2
steel = newM("S_CabSteel", (0.05, 0.1, 0.09), rough=0.55, metal=0.3); steelD = newM("S_CabDark", (0.025, 0.03, 0.03), rough=0.6, metal=0.4)
woodF = newM("S_Floor", (0.1, 0.06, 0.035), rough=0.75); ceilM = newM("S_Ceil", (0.12, 0.14, 0.12), rough=0.8)
brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9); iron = newM("S_Iron", (0.04, 0.04, 0.045), rough=0.5, metal=0.6)
copper = newM("S_Copper", (0.55, 0.22, 0.1), rough=0.35, metal=0.9)
frost = newM("S_Frost", (0.75, 0.85, 0.95), emit=0.25, rough=0.9)
pboxes("S_Floor", woodF, [((0, 0, -0.05), (2 * CL, 2 * W + 0.3, 0.1), (0, 0))])
pboxes("S_Roof", ceilM, [((0, 0, CH + 0.05), (2 * CL + 0.4, 2 * W + 0.6, 0.1), (0, 0))])
pboxes("S_RoofRibs", steelD, [((x, 0, CH - 0.04), (0.08, 2 * W, 0.08), (0, 0)) for x in (-1.0, 0.0, 1.0)])
pboxes("S_EndWalls", steel, [((sx * CL, 0, CH / 2), (0.1, 2 * W + 0.3, CH + 0.1), (0, 0)) for sx in (-1, 1)] + [((0, -W - 0.05, CH / 2), (2 * CL, 0.1, CH + 0.1), (0, 0))])
y = W + 0.05
WALL = [((0, y, WZ0 / 2), (2 * CL, 0.1, WZ0), (0, 0)), ((0, y, (WZ1 + CH) / 2), (2 * CL, 0.1, CH - WZ1), (0, 0))]
edges = [-CL] + sum([[x - WWD / 2, x + WWD / 2] for x in WX], []) + [CL]
for k in range(0, len(edges), 2):
    a, b = edges[k], edges[k + 1]
    if b - a > 0.01: WALL.append((((a + b) / 2, y, WZC), (b - a, 0.1, WZ1 - WZ0), (0, 0)))
pboxes("S_Walls", steel, WALL)
pboxes("S_Rivets", brass, [((x, W - 0.005, z), (0.03, 0.02, 0.03), (0, 0)) for x in [-1.5 + 0.25 * i for i in range(13)] for z in (0.1, 0.8, 2.05, 2.3)])
FR = []
for x in WX:
    FR += [((x, W, WZ0 - 0.03), (WWD + 0.1, 0.3, 0.06), (0, 0)), ((x, W, WZ1 + 0.03), (WWD + 0.1, 0.14, 0.06), (0, 0)),
           ((x - WWD / 2, W, WZC), (0.07, 0.14, WZ1 - WZ0), (0, 0)), ((x + WWD / 2, W, WZC), (0.07, 0.14, WZ1 - WZ0), (0, 0))]
pboxes("S_Frames", brass, FR)
FRO = []
for x in WX:
    for cx in (x - WWD / 2, x + WWD / 2):
        for cz in (WZ0, WZ1):
            for k in range(5):
                u = rr.uniform(0, 0.22); v = rr.uniform(0, 0.22 - u); sx = 1 if cx < x else -1; sz = 1 if cz == WZ0 else -1
                FRO.append(((cx + sx * (0.03 + u), W - 0.02, cz + sz * (0.03 + v)), (rr.uniform(0.04, 0.09), 0.01, rr.uniform(0.04, 0.09)), (0, rr.uniform(0, 3))))
pboxes("S_FrostBits", frost, FRO)
# the BACKHEAD (firebox wall, +x): boiler face, firebox door glowing, gauges, regulator, water glass
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=28, radius1=1.0, radius2=1.0, depth=0.12)
mk("S_BoilerFace", bm, steelD, (CL - 0.1, 0.0, 1.35), (0, math.pi / 2, 0))
fireM = newM("S_FireDoor", (1.0, 0.38, 0.08), emit=6.0)
pboxes("S_FireBox", iron, [((CL - 0.2, 0.0, 0.55), (0.12, 0.75, 0.6), (0, 0))])
pboxes("S_FireMouth", fireM, [((CL - 0.27, 0.0, 0.55), (0.02, 0.42, 0.3), (0, 0))])
FIREL = light("S_FireL", "POINT", 90, (1.0, 0.45, 0.15), (CL - 0.6, 0.0, 0.6))
dialM = newM("S_Dial", (0.92, 0.88, 0.75), emit=0.7)
for k, (yy, zz, r) in enumerate(((-0.45, 1.75, 0.14), (0.0, 1.95, 0.18), (0.45, 1.75, 0.14), (-0.7, 1.3, 0.1), (0.7, 1.3, 0.1))):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=18, radius1=r, radius2=r, depth=0.05)
    mk("S_Gauge%d" % k, bm, brass, (CL - 0.2, yy, zz), (0, math.pi / 2, 0))
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=18, radius1=r * 0.8, radius2=r * 0.8, depth=0.01)
    mk("S_GaugeFace%d" % k, bm, dialM, (CL - 0.23, yy, zz), (0, math.pi / 2, 0))
pboxes("S_Pipes", copper, [((CL - 0.2, yy, 1.0), (0.05, 0.05, 1.6), (0, 0)) for yy in (-0.95, 0.95)] + [((CL - 0.2, 0.0, 2.22), (0.05, 1.9, 0.05), (0, 0))])
REG = empty("S_RegPivot", (CL - 0.35, -0.35, 1.45)); REG.rotation_euler = (0, math.radians(-25), 0)
mk("S_Regulator", cyl(0.025, 0.025, 0.6, 8), brass, (0, 0, -0.3), parent=REG)
mk("S_RegGrip", cyl(0.04, 0.04, 0.12, 8), iron, (0, 0, -0.6), parent=REG)
for t, a in ((0, -25), (11.05, -25), (11.18, 25), (LOOP_T - 0.01, 25), (LOOP_T, -25)): key(REG, "rotation_euler", F(t), math.radians(a), 1)
interp(REG, "LINEAR")
# the cab lamp (warm) on the roof + coal in the tender opening (-x) + a shovel
lampM = newM("S_CabBulb", (1.0, 0.7, 0.35), emit=7.0)
mk("S_CabShade", cyl(0.07, 0.15, 0.12, 14), brass, (-0.2, -0.3, CH - 0.12))
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=6, radius=0.05); mk("S_CabBulbO", bm, lampM, (-0.2, -0.3, CH - 0.2), smooth=True)
CABL = light("S_CabL", "POINT", 60, (1.0, 0.7, 0.4), (-0.2, -0.35, CH - 0.35))
coalM = newM("S_Coal", (0.02, 0.02, 0.025), rough=0.4, metal=0.2)
pboxes("S_Coal", coalM, [((-CL + 0.35 + rr.uniform(-0.25, 0.25), rr.uniform(-1.0, 0.6), rr.uniform(0.05, 0.45)), (rr.uniform(0.12, 0.25),) * 3, (rr.uniform(0, 3), rr.uniform(0, 3))) for _ in range(40)])
pboxes("S_CoalBin", iron, [((-CL + 0.35, -0.2, 0.25), (0.6, 2.0, 0.08), (0, 0))])
pboxes("S_Shovel", iron, [((-CL + 0.75, -0.9, 0.6), (0.05, 0.05, 1.1), (0.35, 0.0)), ((-CL + 0.75, -0.72, 0.1), (0.22, 0.03, 0.25), (0.35, 0.0))])

# ---------------- THE MIRROR: the driver's round brass mirror on an arm outside window 0 ----------------
MPIV = empty("S_MirPivot", (WX[0] - WWD / 2 - 0.07, W + 0.07, 1.55))
mk("S_MirArm", cyl(0.02, 0.02, 0.45, 8), brass, (0.225, 0, 0), (0, math.pi / 2, 0), parent=MPIV)
mirM = newM("S_MirGlass", (0.8, 0.85, 0.9), emit=0.15, rough=0.04, metal=1.0)
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=28, radius1=0.2, radius2=0.2, depth=0.025)
mk("S_MirDisc", bm, mirM, (0.47, 0, 0), (0, math.pi / 2, 0), parent=MPIV)
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=28, radius1=0.225, radius2=0.225, depth=0.02)
mk("S_MirBack", bm, brass, (0.455, 0, 0), (0, math.pi / 2, 0), parent=MPIV)
for t, a in ((0, 180), (MIR_OUT[0], 180), (MIR_OUT[1], 90), (11.12, 90), (11.26, 185), (13.82, 185), (13.98, 95), (LOOP_T - 0.01, 95), (LOOP_T, 180)):
    key(MPIV, "rotation_euler", F(t), math.radians(a), 2)
interp(MPIV, "BEZIER")

# ---------------- outside: snowy forest halt; everything outside rides on S_World (moves -x when the train goes) ----------------
WORLD = empty("S_World", (0, 0, 0))
for f in range(1, END + 1):
    key(WORLD, "location", f, -drive((f - 1) / FPS), 0)
interp(WORLD, "LINEAR")
GZ = -1.1
G = O["Ground"]; G.location = (0, 0, GZ - 0.5); G.scale = (G.scale[0] * 8, G.scale[1] * 8, G.scale[2])
snowM = newM("S_Snow", (0.7, 0.76, 0.9), rough=0.9); G.data.materials.clear(); G.data.materials.append(snowM)
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
RA = []; SL = []
for ty in (4.2,):
    RA += [((0, ty + sy * 0.72, GZ + 0.05), (400, 0.07, 0.06), (0, 0)) for sy in (-1, 1)]
    SL += [((-150 + k * 0.9, ty, GZ + 0.02), (0.24, 2.1, 0.05), (0, 0)) for k in range(334)]
pboxes("S_Rails", railM, RA, parent=WORLD); pboxes("S_Sleepers", sleepM, SL, parent=WORLD)
pboxes("S_Poles", iron, [((-60 + k * 9.0, 7.5, GZ + 3.0), (0.14, 0.14, 6.0), (0, 0)) for k in range(30)] +
       [((-60 + k * 9.0, 7.5, GZ + 5.6), (1.0, 0.1, 0.1), (0, 0)) for k in range(30)], parent=WORLD)
pineM = newM("S_Pine", (0.02, 0.045, 0.035), rough=1); pineS = newM("S_PineSnow", (0.6, 0.66, 0.8), rough=0.9)
bm = bmesh.new(); bm2 = bmesh.new()
for k in range(170):
    x = rr.uniform(-120, 160); yv = rr.uniform(14, 120); h = rr.uniform(6, 13)
    if abs(yv - 4.2) < 3: continue
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, yv, GZ - 0.4 + h * (0.25 + lv * 0.22)), verts=g)
    g = bmesh.ops.create_cone(bm2, cap_ends=True, segments=7, radius1=h * 0.1, radius2=0.0, depth=h * 0.18)["verts"]
    bmesh.ops.translate(bm2, vec=(x, yv, GZ - 0.4 + h * 0.9), verts=g)
mk("S_Pines", bm, pineM, parent=WORLD); mk("S_PineTops", bm2, pineS, parent=WORLD)
crM = newM("S_Crane", (0.06, 0.06, 0.07), rough=0.5, metal=0.5)                    # the water crane we stopped at
pboxes("S_WaterCrane", crM, [((-4.5, 2.6, GZ + 2.0), (0.3, 0.3, 4.0), (0, 0)), ((-3.3, 2.6, GZ + 3.9), (2.4, 0.2, 0.2), (0, 0)),
                              ((-2.2, 2.6, GZ + 3.3), (0.16, 0.16, 1.2), (0, 0))], parent=WORLD)
# LANTERNFOLD egg (new place): on the brass sill of cab window 0, behind Rook (Rook-to-camera shots 6.3-7.6 s and 20.5-24 s)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (-1.27, W - 0.06, WZ0), size=0.16)
except Exception as e:
    print("egg failed", e)

# ---------------- sky / moon ----------------
EL = math.radians(22.0); AZ = math.radians(70)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.11, 0.13, 0.27, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.0; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass

# ---------------- ROOK in the cab, in front of window 0 ----------------
O["Rook"].parent = None
R = O["Rook"]; RP = Vector((WX[0] + 0.3, W - 1.0, 0.0)); R.location = RP; R.rotation_euler = (0, 0, math.radians(180))
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None; O["Fill"].location = (-0.3, -1.1, 2.0); O["Fill"].data.energy = 30

# ---------------- the Hush OUTSIDE (approved model; only place / lean / yaw / pupils animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
CS = Vector((-1.5, -1.15, 1.2))                                                     # the SWEEP camera: back corner by the coal, looking along the 3 windows
def wcen(i): return Vector((WX[i], W, (1.75, 1.75, 1.42)[i]))
def mpos(i, d):                                                                     # on the ray CS -> window i (upper part), d metres past the glass
    ray = (wcen(i) - CS).normalized(); s = (W + d - CS.y) / ray.y; return CS + ray * s
def yaw_to(src, dst):
    v = dst - src; return math.degrees(math.atan2(v.x, -v.y))
MW = {2: mpos(2, 7.0), 1: mpos(1, 4.5), 0: mpos(0, 3.0)}
PEAK = Vector((WX[0] - 0.05, W + 4.4, 3.0))
HK = [(0.0, MW[2], 8, yaw_to(MW[2], CS)), (BLINKS[1][1] - 0.13, MW[1], 10, yaw_to(MW[1], CS)), (BLINKS[2][1] - 0.13, MW[0], 14, yaw_to(MW[0], CS)),
      (STEPD, PEAK, 38, yaw_to(PEAK, RP + Vector((0, 0, 1.0)))), (LOOP_T, MW[2], 8, yaw_to(MW[2], CS))]
def hstate(t):
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    key(H, "location", f, base_for(k[1], k[2], k[3]) - Vector((drive(t), 0, 0))); key(H, "rotation_euler", f, Euler((math.radians(k[2]), 0, math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
for n_ in ("H_Finger", "H_Hand"):                                                   # finger at its mouth from the peak on (shh)
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEPD - 0.01, -1.3), (STEPD, 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
# THE HUSH ACTS WITH ITS EYES ONLY - 4 looks: (1) 0.25 eyes OPEN, (2) 2.7 NARROW toward Rook, (3) 5.3 pupils WIDE at the lens,
# (4) 8.45 in the mirror: pupils shrink to thin upright SLITS, locked on its own face
EYEK = [(0.0, 0.0, 0.06, 1.0), (0.25, 0.0, 1.0, 1.0), (2.70, -0.09, 0.32, 1.15), (5.30, 0.0, 1.25, 1.25), (LOOK4, 0.03, 1.3, 0.3), (STEPD, 0.0, 1.0, 1.0), (LOOP_T, 0.0, 0.06, 1.0)]
for n_ in ("H_Pupil-1", "H_Pupil1"):
    o = O[n_]; x0 = o.location.x; s0 = o.scale.copy()
    for t, dx, sz, sx in EYEK:
        key(o, "location", F(t), x0 + dx, 0); key(o, "scale", F(t), Vector((s0.x * sx, s0.y, s0.z * sz)))
    interp(o, "CONSTANT")
def track(lt, tgt="H_Mask"):
    c = lt.constraints.new("TRACK_TO"); c.target = O[tgt]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    c = lt.constraints.new("COPY_LOCATION"); c.target = O[tgt]; c.use_offset = True
mask_spot = light("T_MaskLight", "SPOT", 230, (1.0, 0.75, 0.45), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30); track(mask_spot); mask_spot.location = (-1.0, -8.5, -3.0)
rim = light("T_HushRim", "SPOT", 1800, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40); track(rim); rim.location = (5.0, 9.0, 8.0)
moonF = light("T_MoonFace", "SPOT", 500, (0.7, 0.82, 1.0), (0, 0, 0)); moonF.data.spot_size = math.radians(30); track(moonF); moonF.location = (-4.0, -3.0, 3.0)
fireF = light("T_FireFace", "SPOT", 700, (1.0, 0.5, 0.2), (0, 0, 0)); fireF.data.spot_size = math.radians(30); track(fireF); fireF.location = (2.0, -5.0, -1.5)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))
BT = empty("T_BeamTarget", MW[2])                                                  # Rook's red lamp beam on it
for t, p in ((0, MW[2]), (BLINKS[1][1] - 0.13, MW[1]), (BLINKS[2][1] - 0.13, MW[0]), (STEPD, PEAK), (LOOP_T, MW[2])):
    key(BT, "location", F(t), p)
interp(BT, "CONSTANT")
beam = light("T_Beam", "SPOT", 2000, (1.0, 0.1, 0.05), (0, 0, 0)); beam.data.spot_size = math.radians(9); beam.data.spot_blend = 0.4
beam.parent = HP; beam.location = (-0.11, -0.3, 0.06)
c = beam.constraints.new("TRACK_TO"); c.target = BT; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

# ---------------- lights ----------------
mask_f = lambda t: 0.35 if DARK1 <= t < RELIT else base_f(t)                       # its face stays readable (dim) at the peak
keyE(mask_spot, ksF(230, mask_f), "CONSTANT"); keyE(rim, ksF(1800, mask_f), "CONSTANT"); keyE(moonF, ksF(500, mask_f), "CONSTANT")
keyE(fireF, ksF(700, lambda t: 1.0 if base_f(t) > 0.5 else 0.0), "CONSTANT")
keyE(beam, ksF(2000, lambda t: (1.0 if base_f(t) > 0.5 else 0.0) * (0.0 if 6.3 <= t < 7.7 or t >= 15.5 else 1.0), (6.3, 7.7, 15.5)), "CONSTANT")
keyE(CABL, ksF(60, base_f), "CONSTANT")
lq = lampM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(lq, lampM.node_tree, ksF(7.0, base_f), "CONSTANT")
keyE(FIREL, ksF(90, lambda t: max(base_f(t), 0.25)), "CONSTANT")
fq = fireM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(fq, fireM.node_tree, ksF(6.0, lambda t: max(base_f(t), 0.25)), "CONSTANT")
keyE(O["Fill"], ksF(30, base_f), "CONSTANT"); keyE(MK, ksF(3.0, lambda t: max(base_f(t), 0.1 if base_f(t) > 0 else 0.0)), "CONSTANT")
keyval(BGS, w.node_tree, ksF(1.0, lambda t: max(base_f(t), 0.15) if base_f(t) > 0 else 0.0), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, ksF(6, lambda t: 1.0 if base_f(t) > 0 else 0.0), "CONSTANT")
fr_ = frost.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(fr_, frost.node_tree, ksF(0.25, base_f), "CONSTANT")
dq = dialM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(dq, dialM.node_tree, ksF(0.7, base_f), "CONSTANT")
mq = mirM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(mq, mirM.node_tree, ksF(0.15, base_f), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, ksF(lo.data.energy, base_f), "CONSTANT")
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]    # his signal lamp: 96 = 1.6, 60 = 1.0, 0 dark, 21 = 0.35
def eye_f(t):
    if base_f(t) == 0.0: return 0
    if DARK1 <= t < RELIT: return 21
    if t < 7.9: return 96
    return 60
SE = [(t, eye_f(t)) for t, _ in ksF(1, base_f, (7.9,))]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
def green_f(t):
    if t < 0.25: return 0.0
    if DARK0 <= t < DARK1: return 16
    return 14
GR = [(t, green_f(t)) for t in sorted({0.0, 0.25, DARK0, DARK1, LOOP_T})]
keyE(greenL, [(t, e * 11.5) for t, e in GR], "CONSTANT")
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(gm, M("H_Green").node_tree, GR, "CONSTANT")
for mn in ("H_Bone", "H_Pale"):
    bs = M(mn).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e0 = bs.default_value * (0.55 if mn == "H_Bone" else 1.0)
    keyval(bs, M(mn).node_tree, ksF(e0, lambda t: 1.0 if base_f(t) > 0.5 else 0.0), "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, ksF(e0, lambda t: 1.0 if base_f(t) > 0.5 else 0.0), "CONSTANT")
if EGG is not None:
    pq = M("LF_Paper").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(pq, M("LF_Paper").node_tree, ksF(3.0, lambda t: 1.0 if base_f(t) > 0.5 else 0.0), "CONSTANT")

# ---------------- each step shakes the cab; the jolt; the train rolls ----------------
RIG = empty("Cam_Rig", (0, 0, 0))
ALLSTEP = [BLINKS[1][1] - 0.1, BLINKS[2][1] - 0.1, STEPD]
for f in range(1, END + 1):
    t = (f - 1) / FPS; sh = 0.0
    for s in ALLSTEP:
        if 0 <= t - s < 1.2:
            u = t - s; sh += 0.03 * math.exp(-u * 9) * math.sin(u * 70)
    if 0 <= t - 11.15 < 0.6: sh += 0.025 * math.exp(-(t - 11.15) * 7) * math.sin((t - 11.15) * 55)
    if GO <= t < LOOP_T: sh += 0.004 * math.sin(t * 2 * math.pi / max(0.12, 0.5 - 0.04 * (t - GO)))
    key(RIG, "location", f, Vector((0, 0, sh)))
lin(RIG)

# ---------------- ROOK ----------------
TICKS = [18.5, 18.75, 19.0]                                                         # HMPH + THREE TICKS: his back key, loud, + 3 cap bobs
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1):
        t = (f - 1) / FPS; key(o, "rotation_euler", f, -0.5 * t - 0.45 * sum(1 for s in TICKS if t >= s), 0)
    lin(o)
for n_ in ("R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; z0 = o.location.z
    key(o, "location", 1, z0, 2)
    for s in TICKS: key(o, "location", F(s) - 1, z0, 2); key(o, "location", F(s), z0 + 0.035, 2); key(o, "location", F(s) + 3, z0, 2)
    key(o, "location", END, z0, 2); lin(o)
WR = O["R_Wing-1"]; WL_ = O["R_Wing1"]
W0 = {-1: (WR.location.copy(), WR.rotation_euler.copy()), 1: (WL_.location.copy(), WL_.rotation_euler.copy())}
def rest(sd): return W0[sd][0], Vector(W0[sd][1])
def flick(sd): return W0[sd][0] + Vector((-sd * 0.06, -0.04, 0.12)), Vector(W0[sd][1]) + Vector((0, sd * 0.9, 0))
def reach(sd): return W0[sd][0] + Vector((-sd * 0.02, -0.12, 0.08)), Vector(W0[sd][1]) + Vector((math.radians(-70), sd * 0.3, 0))
def cross(sd): return W0[sd][0] + Vector((sd * 0.07, -0.14, 0.02)), Vector(W0[sd][1]) + Vector((math.radians(-35), sd * -0.5, 0))
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    wkey(sd, 7.55, rest(sd)); wkey(sd, 7.72, reach(sd)); wkey(sd, 8.05, reach(sd)); wkey(sd, 8.25, rest(sd))      # swings the mirror out
    wkey(sd, 10.85, rest(sd)); wkey(sd, 11.0, reach(sd)); wkey(sd, 11.15, reach(sd)); wkey(sd, 11.3, rest(sd))   # the regulator - jolt
    if sd < 0:
        wkey(sd, 6.6, rest(sd)); wkey(sd, 6.85, flick(sd)); wkey(sd, 7.4, flick(sd)); wkey(sd, 7.55, rest(sd))   # "Fine. Let it watch itself."
        wkey(sd, 13.7, rest(sd)); wkey(sd, 13.85, reach(sd)); wkey(sd, 14.05, reach(sd)); wkey(sd, 14.2, rest(sd))   # pushes the mirror out again
    wkey(sd, 16.6, rest(sd)); wkey(sd, 16.85, cross(sd)); wkey(sd, 19.3, cross(sd)); wkey(sd, 19.55, rest(sd))
    wkey(sd, LOOP_T - 0.01, rest(sd)); wkey(sd, LOOP_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]                                        # hmph foot kick
for t, a in ((0, 0), (17.0, 0), (17.12, -35), (17.3, 0), (LOOP_T, 0)): key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)
for t, rz_ in ((0, 180), (6.2, 180), (6.4, 0), (7.45, 0), (7.6, 180), (16.5, 180), (16.7, 100), (20.3, 100), (20.6, 0), (LOOP_T - 0.01, 0), (LOOP_T, 180)):
    key(R, "rotation_euler", F(t), math.radians(rz_), 2)
interp(R, "BEZIER")
HY = [(0, 25), (3.6, 25), (3.75, 120), (5.0, 120), (5.1, 0), (8.3, 0), (8.4, -30), (10.6, -30), (10.75, 0), (11.7, 0), (11.9, 178), (13.6, 178), (13.75, 0),
      (16.7, -35), (19.3, -35), (19.5, 0), (LOOP_T - 0.01, 0), (LOOP_T, 25)]
HPt = [(0, -4), (3.6, -4), (3.75, 0), (5.0, 0), (5.1, -4), (6.4, -4), (7.5, -4), (7.6, 4), (11.1, 4), (11.3, -6), (11.9, -6), (13.8, -6),
       (16.6, -6), (16.75, -28), (19.3, -28), (19.5, -6), (21.0, 0), (LOOP_T - 0.01, 0), (LOOP_T, -4)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
for f in range(1, END, 12):
    key(R, "location", f, RP.z + (0.012 if (f // 12) % 2 else 0.0), 2)
for s in ALLSTEP + [11.15]:
    key(R, "location", F(s), RP.z + 0.05, 2); key(R, "location", F(s) + 3, RP.z, 2)

# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers; all on the shaking rig) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.02; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc; c.parent = parent or RIG
    if isinstance(look, str): tgt = O[look]
    else:
        tgt = bpy.data.objects.new(name + "_T", None); sc.collection.objects.link(tgt); tgt.location = look; tgt.name = "Cam_T_" + name; tgt.parent = parent or RIG
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
def close_cam(i, back, frac=0.5):                                                    # on the same ray as the sweep cam -> sees the mask through window i
    m = MW[i]; d = (wcen(i) - m).normalized(); p = wcen(i) + d * back
    dist = (m - p).length; lens = 12.0 / ((3.7 / frac) / dist / 2.0)
    return tuple(p), tuple(m + Vector((0, 0, -0.3))), lens
SWEEP_LOOK = (0.9, W + 0.5, 1.7)
p, l, ln = close_cam(2, 1.3, 0.5); cam("Cam_01", 0, p, l, ln)                     # frame 0: its mask in the far window, eyes SHUT -> 0.25 s OPEN (look 1)
cam("Cam_02", 1.0, tuple(CS), SWEEP_LOOK, 13)                                      # the cab: Rook at window 0, the mask far in window 2, his red beam on it
p, l, ln = close_cam(1, 1.1, 0.55); cam("Cam_03", 3.1, p, l, ln)                   # look 2: eyes narrow toward Rook
cam("Cam_04", 3.6, (RP.x + 0.85, RP.y - 0.45, 1.05), (RP.x - 0.05, RP.y + 0.25, 1.0), 20)   # Rook side-on: "I can't stop blinking. Clockwork."
cam("Cam_05", 5.05, tuple(CS), (-0.6, W + 0.5, 1.6), 13)                           # blink... lit: one window closer
p, l, ln = close_cam(0, 0.9, 0.6); cam("Cam_06", 5.7, p, l, ln)                    # look 3: pupils wide, straight at you
cam("Cam_07", 6.3, (RP.x + 0.05, -1.05, 1.05), (RP.x, RP.y, 1.2), 30)              # Rook to us: "Fine. Let it watch itself."
cam("Cam_08", 7.6, (RP.x + 1.0, RP.y - 0.35, 1.25), (WX[0] - 0.45, W + 0.35, 1.45), 18)   # he swings the brass mirror out at it
MC = MPIV.location + Vector((0.0, 0.47 + 0.06, 0.0))                               # MIRROR POV (open state): the mask framed in the brass rim
cam("Cam_09", 8.3, tuple(MC), "H_Mask", 14, parent=None)
rimM = newM("S_MirRim", (0.75, 0.55, 0.2), rough=0.3, metal=0.9)
cm = O["Cam_09"]; RIMP = []
for k in range(72):                                                                 # brass annulus in front of the lens = the mirror's rim
    a = 2 * math.pi * k / 72; RIMP.append(((0.1 * math.cos(a), 0.1 * math.sin(a), -0.12), (0.1, 0.015, 0.003), (0, a)))
rimO = pboxes("S_MirRimV", rimM, RIMP, parent=cm)
cam("Cam_10", 10.0, (RP.x + 0.3, RP.y - 0.55, 1.3), (WX[0] - 0.1, W + 2.5, 2.0), 16)  # over his shoulder: the mirror out, the mask frozen staring into it
cam("Cam_11", 10.7, (RP.x + 0.85, RP.y - 0.8, 1.2), (RP.x + 0.2, RP.y + 0.3, 0.95), 22)   # he pulls the regulator... jolt, the mirror swings back -> black
cam("Cam_12", DARK1, (-0.3, -1.1, -0.02), (-0.11, -0.2, 0.3), 30, HP)              # SIGNATURE EYE macro (0.35): it leans in at his window
cam("Cam_13", RELIT, tuple(CS), (-0.2, W + 0.5, 1.5), 13)                          # mirror out again: frozen, and the train rolls away from it
cam("Cam_14", 16.6, (RP.x + 0.95, RP.y - 0.7, 0.95), (RP.x, RP.y, 1.05), 26)       # "Hmph. Too slow." + three ticks
cam("Cam_15", 20.5, (RP.x + 0.05, -1.05, 1.05), (RP.x, RP.y, 1.2), 30)             # Rook to us: "Four looks. Did you get four?"
p, l, ln = close_cam(2, 1.3, 0.5); cam("Cam_16", LOOP_T, p, l, ln)                 # LOOP: back to shot 1 (eyes shut)
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film42.blend"))
print("film42 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "MW", {k: tuple(round(x, 1) for x in v) for k, v in MW.items()}, "egg", EGG is not None)
