# GLOAMRUN 3D Film 46 "Six Windows" (VERTICAL short, 24.5 s). THE BEAM SWEEP + THE HUSH ACTS WITH ITS EYES ONLY + IT MOVES WHEN
# THE LAMP BLINKS (CANON) + LIVE COUNT ("Count its looks.") + SMALL YOU, GIANT ABOVE (peak) + ROOK'S HMPH + SIGNATURE EYE, seamless LOOP.
# Run INSIDE Blender on hush_lookdev.blend.
# A SIGNAL BOX on stilts over a snowy junction at night: a row of 6 windows, a lever frame, the last train is due.
# Rook sweeps his red lamp-eye beam along the windows. Frame 0: the Hush's mask in the far window, eyes SHUT; 0.25 s they OPEN (look 1).
# Each blink of his lamp = black + boom, and when it is lit again the mask is frozen one window closer with a new LOOK:
# 2.7 s eyes narrowed, slid toward Rook (look 2); 5.3 s pupils wide, straight at the lens (look 3).
# Clever move: it can't move while it is lit and watched - so Rook hauls the big lever and lights all FIFTY red signal lamps in the
# yard: fifty red eyes on it. It can't take a step while the last train slides under the box. His wings slip, the lever snaps back:
# black, one step - it leans down over his window. Eye macro 0.35, "...Don't move." He kicks the lever back on: fifty eyes again,
# the last car is through. "Hmph. Too slow." "Three looks. Did you get three?" -> loop to shot 1 (eyes shut).
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film41"; os.makedirs(OUT, exist_ok=True)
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
rr = random.Random(4646)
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
DARK0, DARK1 = 11.20, 12.20                                                         # the lever slips: every light out, black + silence; step at 11.7
STEPD = 11.7
RELIT = 14.0                                                                        # Rook kicks the lever back: all signals on again
SIG_ON = [(7.9, 11.15), (RELIT, LOOP_T)]                                            # the 50 yard signals (red "eyes") are lit
PULL = 7.8
EMB = 0.06
def is_on(t, spans):
    return any(a <= t < b for a, b in spans)
def base_f(t):                                                                      # 1 = lit, 0 = blink dark, EMB = after the dark peak
    for a, b in BLINKS:
        if a <= t < b: return 0.0
    if DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < RELIT: return EMB
    return 1.0
def ksF(e0, fn, extra=()):                                                          # constant keys at every change of fn
    pts = sorted({0.0, LOOP_T} | {a for a, b in BLINKS} | {b for a, b in BLINKS} | {DARK0, DARK1, RELIT, PULL, 7.9, 11.15} | set(extra))
    return [(t, e0 * fn(t)) for t in pts]

# ---------------- the SIGNAL BOX on stilts over a snowy junction (floor z=0, window wall y=+W, yard ground z=-4) ----------------
W = 1.6; CL = 4.1; CH = 3.1
WZ0, WZ1, WWD = 0.9, 2.7, 1.15
WX = [-3.375 + 1.35 * i for i in range(6)]                                          # 6 windows, 0 = nearest Rook (left)
WZC = (WZ0 + WZ1) / 2
wood = newM("S_Wood", (0.16, 0.07, 0.04), rough=0.6); woodD = newM("S_WoodDark", (0.07, 0.03, 0.02), rough=0.6)
paint = newM("S_Paint", (0.12, 0.2, 0.16), rough=0.7)
floorM = newM("S_Floor", (0.1, 0.06, 0.035), rough=0.7); ceilM = newM("S_Ceil", (0.3, 0.27, 0.2), rough=0.8)
brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9); iron = newM("S_Iron", (0.04, 0.04, 0.045), rough=0.5, metal=0.6)
frost = newM("S_Frost", (0.75, 0.85, 0.95), emit=0.25, rough=0.9)
levR = newM("S_LeverRed", (0.6, 0.05, 0.03), rough=0.4); levW = newM("S_LeverWhite", (0.8, 0.78, 0.7), rough=0.4)
pboxes("S_Floor", floorM, [((0, 0, -0.05), (2 * CL, 2 * W + 0.4, 0.1), (0, 0))])
pboxes("S_Ceiling", ceilM, [((0, 0, CH + 0.05), (2 * CL, 2 * W + 0.4, 0.1), (0, 0))])
pboxes("S_Beams", woodD, [((x, 0, CH - 0.05), (0.14, 2 * W, 0.12), (0, 0)) for x in (-2.7, -0.9, 0.9, 2.7)])
pboxes("S_SideWalls", paint, [((sx * CL, 0, CH / 2), (0.1, 2 * W + 0.4, CH + 0.2), (0, 0)) for sx in (-1, 1)] + [((0, -W - 0.05, CH / 2), (2 * CL, 0.1, CH + 0.2), (0, 0))])
y = W + 0.05
WALL = [((0, y, WZ0 / 2), (2 * CL, 0.1, WZ0), (0, 0)), ((0, y, (WZ1 + CH) / 2), (2 * CL, 0.1, CH - WZ1), (0, 0))]
edges = [-CL] + sum([[x - WWD / 2, x + WWD / 2] for x in WX], []) + [CL]
for k in range(0, len(edges), 2):
    a, b = edges[k], edges[k + 1]
    if b - a > 0.01: WALL.append((((a + b) / 2, y, WZC), (b - a, 0.1, WZ1 - WZ0), (0, 0)))
pboxes("S_Walls", paint, WALL)
FR = []
for x in WX:
    FR += [((x, W, WZ0 - 0.03), (WWD + 0.1, 0.3, 0.06), (0, 0)), ((x, W, WZ1 + 0.03), (WWD + 0.1, 0.14, 0.06), (0, 0)),
           ((x - WWD / 2, W, WZC), (0.07, 0.14, WZ1 - WZ0), (0, 0)), ((x + WWD / 2, W, WZC), (0.07, 0.14, WZ1 - WZ0), (0, 0)),
           ((x, W + 0.02, WZC + 0.3), (WWD, 0.04, 0.04), (0, 0))]                    # one glazing bar
pboxes("S_Frames", woodD, FR)
FRO = []
for x in WX:
    for cx in (x - WWD / 2, x + WWD / 2):
        for cz in (WZ0, WZ1):
            for k in range(5):
                u = rr.uniform(0, 0.25); v = rr.uniform(0, 0.25 - u); sx = 1 if cx < x else -1; sz = 1 if cz == WZ0 else -1
                FRO.append(((cx + sx * (0.03 + u), W - 0.02, cz + sz * (0.03 + v)), (rr.uniform(0.04, 0.1), 0.01, rr.uniform(0.04, 0.1)), (0, rr.uniform(0, 3))))
pboxes("S_FrostBits", frost, FRO)
# the LEVER FRAME along the window wall (12 levers); lever 0 = the big "ALL SIGNALS" lever by Rook
pboxes("S_LeverBed", iron, [((0, W - 0.4, 0.12), (2 * CL - 0.4, 0.5, 0.24), (0, 0))])
pboxes("S_Shelf", woodD, [((0, W - 0.2, 1.2), (2 * CL - 0.3, 0.32, 0.05), (0, 0))])
INST = []
for k in range(9):
    x = -2.4 + k * 0.75
    INST += [((x, W - 0.2, 1.38), (0.28, 0.2, 0.32), (0, 0))]
pboxes("S_Instruments", woodD, INST)
dialM = newM("S_Dial", (0.9, 0.85, 0.7), emit=0.6)
pboxes("S_Dials", dialM, [((-2.4 + k * 0.75, W - 0.31, 1.42), (0.16, 0.01, 0.16), (0, 0)) for k in range(9)])
LEVERS = []
for k in range(12):
    x = -2.75 + k * 0.55
    pv = empty("S_LevPivot%d" % k, (x, W - 0.4, 0.22))
    pv.rotation_euler = (math.radians(-18), 0, 0)
    mk("S_Lever%d" % k, cyl(0.025, 0.025, 1.0, 8), levR if k % 3 else levW, (0, 0, 0.5), parent=pv)
    mk("S_LevGrip%d" % k, cyl(0.035, 0.035, 0.14, 8), brass, (0, 0, 0.98), parent=pv)
    LEVERS.append(pv)
BIG = empty("S_BigPivot", (WX[0] + 0.3 - 0.45, W - 0.7, 0.0))                     # the master lever, at Rook's left
mk("S_BigLever", cyl(0.04, 0.04, 1.25, 10), levR, (0, 0, 0.62), parent=BIG)
mk("S_BigGrip", cyl(0.06, 0.06, 0.18, 10), brass, (0, 0, 1.22), parent=BIG)
BIGLAB = newM("S_Label", (0.85, 0.8, 0.6), emit=0.4)
pboxes("S_BigPlate", BIGLAB, [((WX[0] - 0.15, W - 0.57, 0.3), (0.22, 0.02, 0.12), (0, 0))])
for t, a in ((0, -20), (PULL, -20), (7.9, 28), (11.1, 28), (11.15, -20), (RELIT - 0.1, -20), (RELIT, 28), (LOOP_T - 0.01, 28), (LOOP_T, -20)):
    key(BIG, "rotation_euler", F(t), math.radians(a), 0)
interp(BIG, "CONSTANT")
# a small desk lamp on the shelf (the box's only warm light) + the block bell
deskM = newM("S_DeskBulb", (1.0, 0.7, 0.35), emit=7.0)
mk("S_DeskShade", cyl(0.06, 0.16, 0.14, 14), brass, (1.2, W - 0.25, 1.62))
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=6, radius=0.05); mk("S_DeskBulbO", bm, deskM, (1.2, W - 0.25, 1.53), smooth=True)
DESK = light("S_DeskL", "POINT", 80, (1.0, 0.7, 0.4), (1.2, W - 0.45, 1.5))
mk("S_Bell", cyl(0.12, 0.04, 0.12, 14), brass, (-1.6, W - 0.2, 1.62))
pboxes("S_Stool", wood, [((0.4, 0.2, 0.55), (0.4, 0.4, 0.05), (0, 0))] + [((0.4 + dx, 0.2 + dy, 0.27), (0.04, 0.04, 0.55), (0, 0)) for dx in (-0.16, 0.16) for dy in (-0.16, 0.16)])
pboxes("S_Stove", iron, [((3.5, -1.0, 0.4), (0.5, 0.5, 0.8), (0, 0))]); mk("S_StovePipe", cyl(0.07, 0.07, 2.3, 10), iron, (3.5, -1.0, 1.9))
stoveM = newM("S_StoveFire", (1.0, 0.35, 0.08), emit=4.0); pboxes("S_StoveDoor", stoveM, [((3.5, -0.74, 0.35), (0.22, 0.03, 0.15), (0, 0))])
STOVEL = light("S_StoveL", "POINT", 18, (1.0, 0.45, 0.15), (3.5, -0.4, 0.5))

# ---------------- the junction outside: ground far below, many tracks, FIFTY signal posts with red lamps ----------------
GZ = -4.0
G = O["Ground"]; G.location = (0, 0, GZ - 0.6); G.scale = (G.scale[0] * 8, G.scale[1] * 8, G.scale[2])
snowM = newM("S_Snow", (0.7, 0.76, 0.9), rough=0.9); G.data.materials.clear(); G.data.materials.append(snowM)
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
TRACKY = [4.2, 8.0, 13.5, 20.0, 28.0, 38.0]
RA = []; SL = []
for ty in TRACKY:
    RA += [((0, ty + sy * 0.72, GZ + 0.05), (300, 0.07, 0.06), (0, 0)) for sy in (-1, 1)]
    SL += [((-120 + k * 0.9, ty, GZ + 0.02), (0.24, 2.1, 0.05), (0, 0)) for k in range(267)]
pboxes("S_Rails", railM, RA); pboxes("S_Sleepers", sleepM, SL)
sigRed = newM("S_SigRed", (1.0, 0.06, 0.03), emit=0.0)
sigRed.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.08, 0.01, 0.01, 1)
POSTS = []; HEADS = []; LENS = []
SIGP = []
while len(SIGP) < 50:
    x = rr.uniform(-30, 45); yv = rr.choice(TRACKY) + rr.choice((-2.0, 2.0)) + rr.uniform(-0.3, 0.3); h = rr.uniform(4.5, 8.0)
    if yv < 3.0: continue
    if any((x - a) ** 2 + (yv - b) ** 2 < 4.0 for a, b, _ in SIGP): continue
    SIGP.append((x, yv, h))
bmP = bmesh.new(); bmH = bmesh.new(); bmL = bmesh.new()
for x, yv, h in SIGP:
    g = bmesh.ops.create_cone(bmP, cap_ends=True, segments=6, radius1=0.08, radius2=0.08, depth=h)["verts"]; bmesh.ops.translate(bmP, vec=(x, yv, GZ + h / 2), verts=g)
    g = bmesh.ops.create_cube(bmH, size=1.0)["verts"]; bmesh.ops.scale(bmH, vec=(0.45, 0.3, 0.7), verts=g); bmesh.ops.translate(bmH, vec=(x, yv, GZ + h + 0.2), verts=g)
    g = bmesh.ops.create_uvsphere(bmL, u_segments=10, v_segments=6, radius=0.17)["verts"]; bmesh.ops.translate(bmL, vec=(x, yv - 0.17, GZ + h + 0.35), verts=g)
mk("S_SigPosts", bmP, iron); mk("S_SigHeads", bmH, iron); mk("S_SigLens", bmL, sigRed, smooth=True)
pineM = newM("S_Pine", (0.02, 0.04, 0.035), rough=1)
bm = bmesh.new()
for k in range(140):
    x = rr.uniform(-90, 110); yv = rr.uniform(45, 160); h = rr.uniform(5, 11)
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, yv, GZ - 0.6 + h * (0.25 + lv * 0.22)), verts=g)
mk("S_Pines", bm, pineM)
# the LAST TRAIN passes under the box on track 0 while the Hush is held (dark body, warm windows)
TRAIN = empty("S_Train", (-500, 0, 0))
carM = newM("S_TrainBody", (0.05, 0.08, 0.14), rough=0.5); winM = newM("S_TrainWin", (1.0, 0.72, 0.4), emit=5.0)
TB = []; TW = []
for c in range(5):
    x0 = -c * 6.4
    TB += [((x0 - 3.0, TRACKY[0], GZ + 1.7), (6.0, 2.6, 2.8), (0, 0))]
    TW += [((x0 - 3.0 + dx, TRACKY[0] - 1.31, GZ + 2.1), (0.7, 0.02, 0.6), (0, 0)) for dx in (-2.1, -1.05, 0.0, 1.05, 2.1)]
pboxes("S_TrainCars", carM, TB, parent=TRAIN); pboxes("S_TrainWins", winM, TW, parent=TRAIN)
tailM = newM("S_TailLamp", (1.0, 0.1, 0.05), emit=12.0)
pboxes("S_TailLampO", tailM, [((-4 * 6.4 - 6.05, TRACKY[0], GZ + 1.2), (0.1, 0.3, 0.3), (0, 0))], parent=TRAIN)
def train_x(t):
    return 15.0 + 10.0 * (t - 10.3) if 8.2 <= t < 19.5 else -500.0
for f in range(1, END + 1):
    key(TRAIN, "location", f, train_x((f - 1) / FPS), 0)
interp(TRAIN, "CONSTANT")
# LANTERNFOLD egg (new place): on the instrument shelf at the far left, behind Rook (Rook shots 3.6-5.0 s, 6.3-7.7 s, 20.5-24 s)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (-3.55, W - 0.2, 1.24), size=0.2)
except Exception as e:
    print("egg failed", e)

# ---------------- sky / moon ----------------
EL = math.radians(20.0); AZ = math.radians(60)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.11, 0.13, 0.27, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.0; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass

# ---------------- ROOK at the lever frame, in front of window 0 ----------------
O["Rook"].parent = None
R = O["Rook"]; RP = Vector((WX[0] + 0.3, W - 1.0, 0.0)); R.location = RP; R.rotation_euler = (0, 0, math.radians(180))
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None; O["Fill"].location = (-1.0, -1.3, 2.4); O["Fill"].data.energy = 40

# ---------------- the Hush OUTSIDE (approved model; only place / lean / yaw / pupils animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
CS = Vector((-3.85, -1.45, 1.35))                                                   # the SWEEP camera: back-left corner, looking along the 6 windows
def wcen(i): return Vector((WX[i], W, WZC))
def mpos(i, d):                                                                     # on the ray CS -> window i, d metres past the glass
    ray = (wcen(i) - CS).normalized(); s = (W + d - CS.y) / ray.y; return CS + ray * s
def yaw_to(src, dst):
    v = dst - src; return math.degrees(math.atan2(v.x, -v.y))
MW = {5: mpos(5, 4.0), 3: mpos(3, 4.0), 1: mpos(1, 3.5)}
PEAK = Vector((WX[0] + 0.25, W + 2.3, 3.0))
FAR = Vector((0.0, 120.0, -80.0))
HK = [(0.0, MW[5], 8, yaw_to(MW[5], CS)), (BLINKS[1][1] - 0.13, MW[3], 10, yaw_to(MW[3], CS)), (BLINKS[2][1] - 0.13, MW[1], 14, yaw_to(MW[1], CS)),
      (STEPD, PEAK, 40, yaw_to(PEAK, RP + Vector((0, 0, 1.0)))), (LOOP_T, MW[5], 8, yaw_to(MW[5], CS))]
def hstate(t):
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    key(H, "location", f, base_for(k[1], k[2], k[3])); key(H, "rotation_euler", f, Euler((math.radians(k[2]), 0, math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
# finger at its mouth from the peak on (shh)
for n_ in ("H_Finger", "H_Hand"):
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEPD - 0.01, -1.3), (STEPD, 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
# THE HUSH ACTS WITH ITS EYES ONLY - 3 looks, each revealed when the lamp comes back on:
# look 1 (0.25 s) eyes OPEN; look 2 (2.7 s) eyes NARROW, slid toward Rook; look 3 (5.3 s) pupils wide, straight at the lens
EYEK = [(0.0, 0.0, 0.06, 1.0), (0.25, 0.0, 1.0, 1.0), (2.70, -0.09, 0.32, 1.15), (5.30, 0.0, 1.25, 1.25), (STEPD, 0.0, 1.0, 1.0), (LOOP_T, 0.0, 0.06, 1.0)]
for n_ in ("H_Pupil-1", "H_Pupil1"):
    o = O[n_]; x0 = o.location.x; s0 = o.scale.copy()
    for t, dx, sz, sx in EYEK:
        key(o, "location", F(t), x0 + dx, 0); key(o, "scale", F(t), Vector((s0.x * sx, s0.y, s0.z * sz)))
    interp(o, "CONSTANT")
mask_spot = light("T_MaskLight", "SPOT", 230, (1.0, 0.75, 0.45), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = mask_spot.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
mask_spot.location = (-1.0, -8.5, -3.0)
rim = light("T_HushRim", "SPOT", 1800, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40)
c = rim.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = rim.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
rim.location = (5.0, 9.0, 8.0)
moonF = light("T_MoonFace", "SPOT", 500, (0.7, 0.82, 1.0), (0, 0, 0)); moonF.data.spot_size = math.radians(30)
c = moonF.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = moonF.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
moonF.location = (-4.0, -3.0, 3.0)
redF = light("T_FiftyEyes", "SPOT", 0, (1.0, 0.12, 0.06), (0, 0, 0)); redF.data.spot_size = math.radians(35)   # the yard's red lamps on its face
c = redF.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = redF.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
redF.location = (6.0, -6.0, -2.0)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))
# Rook's red BEAM (his signal eye) sweeping the windows: a spot from his head onto a moving target
BT = empty("T_BeamTarget", MW[5])
for t, p in ((0, MW[5]), (BLINKS[1][1] - 0.13, MW[3]), (BLINKS[2][1] - 0.13, MW[1]), (STEPD, PEAK), (LOOP_T, MW[5])):
    key(BT, "location", F(t), p)
interp(BT, "CONSTANT")
beam = light("T_Beam", "SPOT", 2600, (1.0, 0.1, 0.05), (0, 0, 0)); beam.data.spot_size = math.radians(9); beam.data.spot_blend = 0.4
beam.parent = HP; beam.location = (-0.11, -0.3, 0.06)
c = beam.constraints.new("TRACK_TO"); c.target = BT; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
redIn = light("T_RedSpill", "AREA", 0, (1.0, 0.15, 0.08), (0.0, W + 1.2, 1.6), size=8.0)   # red glow coming in through the windows
redIn.rotation_euler = (math.radians(90), 0, 0)

# ---------------- lights ----------------
sig_f = lambda t: (1.0 if is_on(t, SIG_ON) else 0.0)
keyE(mask_spot, ksF(230, base_f), "CONSTANT"); keyE(rim, ksF(1800, base_f), "CONSTANT"); keyE(moonF, ksF(500, base_f), "CONSTANT")
keyE(redF, ksF(2600, lambda t: sig_f(t) * (1 if base_f(t) > 0.5 else 0)), "CONSTANT")
keyE(redIn, ksF(260, lambda t: sig_f(t) * (1 if base_f(t) > 0.5 else 0)), "CONSTANT")
sq_ = sigRed.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(sq_, sigRed.node_tree, ksF(14.0, lambda t: sig_f(t) * (1 if base_f(t) > 0.5 else 0)), "CONSTANT")
keyE(beam, ksF(2600, lambda t: (1.0 if base_f(t) > 0.5 else 0.0) * (0.0 if 6.3 <= t < 7.7 or 16.5 <= t < LOOP_T else 1.0), (6.3, 7.7, 16.5)), "CONSTANT")
keyE(DESK, ksF(80, base_f), "CONSTANT")
dq = deskM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(dq, deskM.node_tree, ksF(7.0, base_f), "CONSTANT")
keyE(STOVEL, ksF(18, lambda t: max(base_f(t), 0.3)), "CONSTANT")
stq = stoveM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(stq, stoveM.node_tree, ksF(4.0, lambda t: max(base_f(t), 0.3)), "CONSTANT")
keyE(O["Fill"], ksF(40, base_f), "CONSTANT"); keyE(MK, ksF(3.0, lambda t: max(base_f(t), 0.1 if base_f(t) > 0 else 0.0)), "CONSTANT")
keyval(BGS, w.node_tree, ksF(1.0, lambda t: max(base_f(t), 0.15) if base_f(t) > 0 else 0.0), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, ksF(6, lambda t: 1.0 if base_f(t) > 0 else 0.0), "CONSTANT")
fr_ = frost.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(fr_, frost.node_tree, ksF(0.25, base_f), "CONSTANT")
tq = winM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(tq, winM.node_tree, ksF(5.0, lambda t: 1.0 if base_f(t) > 0.5 else 0.0), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, ksF(lo.data.energy, base_f), "CONSTANT")
# his signal lamp (eye): 96 = 1.6 (danger), 60 = 1.0, 0 in a blink / the black, 21 = 0.35 in the macro
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
def eye_f(t):
    if base_f(t) == 0.0: return 0
    if DARK1 <= t < RELIT: return 21
    if t < 7.9: return 96
    return 60
SE = [(t, eye_f(t)) for t, _ in ksF(1, base_f)]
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
    keyval(bs, M(mn).node_tree, ksF(e0, lambda t: max(base_f(t), 0.0) if base_f(t) > 0.5 else 0.0), "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, ksF(e0, lambda t: 1.0 if base_f(t) > 0.5 else 0.0), "CONSTANT")
if EGG is not None:
    pq = M("LF_Paper").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(pq, M("LF_Paper").node_tree, ksF(3.0, lambda t: 1.0 if base_f(t) > 0.5 else 0.0), "CONSTANT")

# ---------------- each step shakes the box (on stilts); the train rumbles under it ----------------
RIG = empty("Cam_Rig", (0, 0, 0))
ALLSTEP = [BLINKS[1][1] - 0.1, BLINKS[2][1] - 0.1, STEPD]
for f in range(1, END + 1):
    t = (f - 1) / FPS; sh = 0.0
    for s in ALLSTEP:
        if 0 <= t - s < 1.2:
            u = t - s; sh += 0.03 * math.exp(-u * 9) * math.sin(u * 70)
    if 9.6 <= t < 17.5:
        sh += 0.004 * math.sin(t * 2 * math.pi / 0.21)
    if 0.2 <= t - PULL < 0.5: sh += 0.01 * math.sin((t - PULL) * 90)
    key(RIG, "location", f, Vector((0, 0, sh)))
lin(RIG)

# ---------------- ROOK ----------------
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1, 2): key(o, "rotation_euler", f, -0.5 * (f - 1) / FPS, 0)
    lin(o)
WR = O["R_Wing-1"]; WL_ = O["R_Wing1"]
W0 = {-1: (WR.location.copy(), WR.rotation_euler.copy()), 1: (WL_.location.copy(), WL_.rotation_euler.copy())}
def rest(sd): return W0[sd][0], Vector(W0[sd][1])
def flick(sd): return W0[sd][0] + Vector((-sd * 0.06, -0.04, 0.12)), Vector(W0[sd][1]) + Vector((0, sd * 0.9, 0))
def reach(sd): return W0[sd][0] + Vector((-sd * 0.02, -0.12, 0.08)), Vector(W0[sd][1]) + Vector((math.radians(-70), sd * 0.3, 0))   # wing forward on the lever
def cross(sd): return W0[sd][0] + Vector((sd * 0.07, -0.14, 0.02)), Vector(W0[sd][1]) + Vector((math.radians(-35), sd * -0.5, 0))
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    wkey(sd, 7.55, rest(sd)); wkey(sd, 7.75, reach(sd)); wkey(sd, 11.05, reach(sd)); wkey(sd, 11.2, rest(sd))   # both wings haul the big lever
    if sd < 0:
        wkey(sd, 6.6, rest(sd)); wkey(sd, 6.85, flick(sd)); wkey(sd, 7.4, flick(sd)); wkey(sd, 7.55, rest(sd))   # "Then let's give it eyes." (points out)
    wkey(sd, 16.6, rest(sd)); wkey(sd, 16.85, cross(sd)); wkey(sd, 18.6, cross(sd)); wkey(sd, 18.9, rest(sd))
    wkey(sd, LOOP_T - 0.01, rest(sd)); wkey(sd, LOOP_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]                                        # foot kicks the lever back on (14.0) + hmph kick (17.0)
for t, a in ((0, 0), (13.8, 0), (13.92, -40), (14.1, 0), (17.0, 0), (17.12, -35), (17.3, 0), (LOOP_T, 0)): key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)
# body yaw: 180 = faces the windows; 0 = faces us; 100 = hmph (turned away)
for t, rz_ in ((0, 180), (6.2, 180), (6.4, 0), (7.45, 0), (7.6, 180), (16.5, 180), (16.7, 100), (20.4, 100), (20.7, 0), (LOOP_T - 0.01, 0), (LOOP_T, 180)):
    key(R, "rotation_euler", F(t), math.radians(rz_), 2)
interp(R, "BEZIER")
HY = [(0, 0), (3.6, 0), (3.75, 120), (5.0, 120), (5.1, 0), (11.7, 0), (11.9, 178), (13.8, 178), (13.95, 0),
      (16.7, -35), (18.7, -35), (18.9, 70), (20.2, 70), (20.4, 0), (LOOP_T - 0.01, 0), (LOOP_T, 0)]
HPt = [(0, -4), (3.6, -4), (3.75, 0), (5.0, 0), (5.1, -4), (6.4, -4), (7.5, -4), (7.6, 4), (11.1, 4), (11.3, -6), (11.9, -6), (13.8, -6), (13.95, -6),
       (16.6, -6), (16.75, -28), (18.7, -28), (18.9, 2), (20.2, 2), (20.4, -6), (21.0, 0), (LOOP_T - 0.01, 0), (LOOP_T, -4)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
for f in range(1, END, 12):
    key(R, "location", f, RP.z + (0.012 if (f // 12) % 2 else 0.0), 2)
for s in ALLSTEP:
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
SWEEP_LOOK = (1.2, W + 0.5, 1.75)
p, l, ln = close_cam(5, 1.6, 0.5); cam("Cam_01", 0, p, l, ln)                     # frame 0: its mask in the far window, eyes SHUT -> 0.25 s they OPEN (look 1)
cam("Cam_02", 1.0, tuple(CS), SWEEP_LOOK, 14)                                      # the SWEEP: Rook at the levers, 6 windows, his red beam on the far one
p, l, ln = close_cam(3, 1.4, 0.55); cam("Cam_03", 3.1, p, l, ln)                   # look 2: eyes narrow, slid toward Rook
cam("Cam_04", 3.6, (RP.x + 0.9, RP.y - 0.5, 1.1), (RP.x - 0.1, RP.y + 0.6, 1.2), 22)         # Rook side-on: "It only steps in the dark."
cam("Cam_05", 5.05, tuple(CS), (-0.2, W + 0.5, 1.75), 14)                                     # blink... lit: one window closer
p, l, ln = close_cam(1, 1.0, 0.6); cam("Cam_06", 5.7, p, l, ln)                    # look 3: pupils wide, straight at you
cam("Cam_07", 6.3, (RP.x + 0.05, -0.85, 1.1), (RP.x, RP.y, 1.3), 30)               # Rook to us: "Then let's give it eyes."
cam("Cam_08", 7.6, (RP.x + 0.6, RP.y - 0.9, 0.75), (RP.x - 0.3, RP.y + 0.6, 1.2), 18)  # he hauls the big lever - the yard lights up red behind
cam("Cam_09", 8.3, (0.6, -0.9, 1.5), tuple(MW[1] + Vector((0, 0, -1.0))), 16)                             # FIFTY RED EYES around it: it can't step
cam("Cam_10", 10.0, (WX[2] + 0.3, W - 0.12, 2.3), (WX[2] + 3.0, W + 4.0, -3.6), 18)  # the last train slides under the box
cam("Cam_11", 10.7, (RP.x + 0.9, RP.y - 0.9, 1.25), (RP.x, RP.y + 0.3, 0.9), 24)   # his wings slip... the lever snaps back -> black
cam("Cam_12", DARK1, (-0.3, -1.25, -0.02), (-0.11, -0.2, 0.3), 30, HP)             # SIGNATURE EYE macro (0.35): it leans down over the window
cam("Cam_13", RELIT, tuple(CS), (1.0, W + 0.5, 1.4), 14)                           # foot kicks the lever: red eyes again, last car passes
cam("Cam_14", 16.6, (RP.x + 1.0, RP.y - 0.75, 0.95), (RP.x, RP.y, 1.05), 26)       # "Hmph. Too slow."
cam("Cam_15", 20.5, (RP.x + 0.05, -0.85, 1.1), (RP.x, RP.y, 1.25), 30)             # Rook to us: "Three looks. Did you get three?"
p, l, ln = close_cam(5, 1.6, 0.5); cam("Cam_16", LOOP_T, p, l, ln)                 # LOOP: back to shot 1 (eyes shut)
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film41.blend"))
print("film41 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "MW", {k: tuple(round(x, 1) for x in v) for k, v in MW.items()}, "egg", EGG is not None)
