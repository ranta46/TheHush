# GLOAMRUN 3D Film 35 "The Wrong Cave" (VERTICAL short, 26 s, pattern P6 WRONG SAFE PLACE + COUNT task, LOOP) - run INSIDE Blender on hush_lookdev.blend.
# Frame 0: its lit face fills the back of a rock cave; Rook: "...Don't move. Count its blinks." Then: the line lamps go out (nearest the cave first,
# a clue) and Rook hides the train in the dark cave ("In here. Lights off. We're safe."). Two eyes open at the back: "...Caves don't have eyes."
# The back of the cave is the Hush (sting). Rook's move: "Move only when it blinks." - the train dashes backwards only while its eyes are shut
# (4 blinks, plus one at 2.8 s so people argue 4 or 5). Out of the mouth: "...We're out. Did you count?" -> cut back to shot 1 (loop).
import bpy, bmesh, math, random, os
from mathutils import Vector
OUT = r"C:\Users\81803\TremenFilm\hush\film30"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 624; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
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
def sph(r=1.0, s=16, v=10):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=s, v_segments=v, radius=r); return bm
def empty(name, loc=(0, 0, 0), parent=None):
    e = O.get(name) or bpy.data.objects.new(name, None)
    if e.name not in sc.collection.objects: sc.collection.objects.link(e)
    e.location = loc; e.parent = parent; return e
def key(o, path, frame, val, idx=-1):
    if idx >= 0:
        getattr(o, path)[idx] = val; o.keyframe_insert(path, index=idx, frame=frame)
    else:
        setattr(o, path, val); o.keyframe_insert(path, frame=frame)
def lin(o):
    ad = o.animation_data
    if not ad or not ad.action: return
    try:
        fcs = ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves
    except Exception:
        fcs = getattr(ad.action, "fcurves", [])
    for fc in fcs:
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"


# ---------------- clean previous build ----------------

# ---------------- clean previous build ----------------
for o in list(bpy.data.objects):
    if o.name.startswith(("S_", "L_", "Cam_", "T_", "V_", "Peek")): bpy.data.objects.remove(o, do_unlink=True)
for o in list(sc.collection.all_objects):
    if o.animation_data: o.animation_data_clear()
sc.timeline_markers.clear()
for n in ("HCam", "MoonDisc", "MaskLight", "WarmRim", "SignalGlow"):
    if n in O: bpy.data.objects.remove(O[n], do_unlink=True)
for o in list(bpy.data.objects):
    if o.name.startswith("Rail"): o.hide_render = True; o.hide_viewport = True
# ---------------- world: night moor, a line of lamps, a big rock hill with a deep cave; the back of the cave is the Hush ----------------
from mathutils import Matrix
rr = random.Random(3535)
def ss(a, b, v):
    if b < a: return 1.0 - ss(b, a, v)
    u = min(1.0, max(0.0, (v - a) / (b - a))); return u * u * (3 - 2 * u)
CR, CZ, CX0, CX1 = 8.0, 1.0, 0.0, 47.0                                       # cave: inner radius, arch centre z, mouth x, back x
def gh(x, y):
    ay = abs(y); n = 0.2 + 0.25 * math.sin(x * 0.07 + y * 0.05) + 0.15 * math.sin(x * 0.17 - y * 0.11 + 1.3)
    n *= ss(2.2, 6.0, ay)                                                    # flat bed for the line
    m = 19.0 * math.exp(-((x - 30.0) / 36.0) ** 2 - (y / 40.0) ** 2) + 4.0 * math.sin(x * 0.09 + y * 0.07) * math.exp(-((x - 30) / 40.0) ** 2)
    m *= ss(-16.0, -1.0, x)                                                  # cliff face at the cave mouth
    if x < CX1 - 0.5: m *= ss(9.8, 12.5, ay)                                  # corridor under the arch
    else: m *= max(ss(9.8, 12.5, ay), ss(CX1 - 0.5, CX1 + 2.5, x))           # back wall behind the Hush
    z = n + max(m, 0)
    z += 7.0 * ss(150, 300, abs(x - 30) + ay * 0.6) * (0.6 + 0.4 * math.sin(x * 0.02 + y * 0.03))   # far hills
    return z
GA = O["Ground"]; GA.location = (0, 0, -60.0); GA.scale = (1400, 1000, 1)
rockM = newM("S_Rock", (0.075, 0.075, 0.085), rough=1)
grassM = newM("S_Moor", (0.06, 0.07, 0.055), rough=1)
GA.data.materials.clear(); GA.data.materials.append(grassM)
def axis(a, b, step):
    out = []; v = a
    while v <= b + 1e-6: out.append(v); v += step
    return out
xs = axis(-420, -142, 8) + axis(-140, -32, 2.0) + axis(-31, 60, 1.0) + axis(62, 130, 2.0) + axis(136, 500, 8)
ys = axis(-500, -102, 8) + axis(-100, -14, 2.0) + axis(-13.5, 13.5, 0.5) + axis(14, 100, 2.0) + axis(106, 500, 8)
bm = bmesh.new(); vv = [[bm.verts.new((x, y, gh(x, y))) for y in ys] for x in xs]
for i in range(len(xs) - 1):
    for j in range(len(ys) - 1):
        bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1]))
GO = mk("S_Ground", bm, grassM, smooth=True); GO.data.materials.append(rockM)
for p in GO.data.polygons:
    if p.center.z > 2.5 and p.center.x > -20: p.material_index = 1
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rot in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        if isinstance(rot, tuple):
            bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[0], 3, "X") @ Matrix.Rotation(rot[1], 3, "Z"), verts=g)
        else:
            bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot, 3, "X"), verts=g)
        bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)
# cave arch: rough rock blocks on a half circle, the whole length of the cave
items = []; NS = 18
for xa in axis(CX0 - 1.0, CX1 + 1.0, 4.0):
    for k in range(NS + 1):
        th = math.pi * k / NS; jit = rr.uniform(-0.35, 0.35)
        r = CR + 1.6 + jit; yy = r * math.cos(th); zz = CZ + r * math.sin(th)
        w = 2 * (CR + 1.6) * math.sin(math.pi / NS / 2) + 0.9
        items.append(((xa + rr.uniform(-0.3, 0.3), yy, zz), (4.6 + rr.uniform(0, 0.8), 3.4 + rr.uniform(0, 0.6), w), th + rr.uniform(-0.12, 0.12)))
    for sd in (-1, 1): items.append(((xa, sd * (CR + 1.4), CZ - 1.2), (4.6, 3.0, 3.0), 0))
for i in range(26):                                                            # boulders on the cave floor edges
    xa = rr.uniform(CX0 + 2, CX1 - 6); sd = rr.choice((-1, 1)); s = rr.uniform(0.8, 2.0)
    items.append(((xa, sd * rr.uniform(5.2, 7.2), s * 0.35), (s, s * 0.9, s * 0.8), (rr.uniform(-0.3, 0.3), rr.uniform(0, 3))))
pboxes("S_Cave", rockM, items)
items = []                                                                     # rough lip around the mouth
for k in range(NS + 1):
    th = math.pi * k / NS; r = CR + 3.2 + rr.uniform(-0.6, 0.6)
    items.append(((CX0 - 2.2 + rr.uniform(-0.4, 0.4), r * math.cos(th), CZ + r * math.sin(th)), (2.2, 3.6, 3.6), th - math.pi / 2 + rr.uniform(-0.3, 0.3)))
pboxes("S_CaveLip", rockM, items)
railM = newM("S_RailM", (0.2, 0.2, 0.22), rough=0.4, metal=0.8); tie = newM("S_Tie", (0.05, 0.04, 0.035), rough=1)
postM = newM("S_Post", (0.02, 0.02, 0.025), rough=0.5)
X0, X1 = -300.0, CX1 - 9.0                                                     # the line ends inside the cave (old cave siding)
pboxes("S_Rails", railM, [(((X0 + X1) / 2, sd * 0.53, 0.03), (X1 - X0, 0.08, 0.06), 0) for sd in (-1, 1)])
pboxes("S_Ties", tie, [((x, 0, -0.02), (0.25, 1.4, 0.06), 0) for x in axis(X0, X1, 2.0)])
pboxes("S_Buffer", newM("S_BufM", (0.25, 0.03, 0.02), rough=0.6), [((X1 + 0.3, 0, 0.5), (0.4, 1.8, 0.35), 0), ((X1 + 0.6, 0, 0.25), (0.3, 0.3, 0.5), 0)])
for i in range(70):                                                            # dark stones and heather on the moor
    x = rr.uniform(-200, -12); y = rr.choice((-1, 1)) * rr.uniform(16, 70); s = rr.uniform(0.3, 1.4)
    mk("S_Stone", sph(s, 8, 6), rockM, (x, y, gh(x, y) + s * 0.2), (0, 0, rr.uniform(0, 3)), (1.3, 1, 0.6))
def light(name, typ, energy, col, loc, parent=None, size=1.0, shadow=False):
    d = bpy.data.lights.new(name, typ); d.energy = energy; d.color = col
    if typ == "AREA": d.size = size
    if typ == "SPOT": d.spot_size = math.radians(55)
    try: d.use_shadow = shadow
    except Exception: pass
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc; o.parent = parent; return o
RLAMP = []
def lamp(tag, x, y, td, e=90):
    z = gh(x, y)
    mk("S_Post", cyl(0.06, 0.08, 3.4, 8), postM, (x, y, z + 1.7))
    hm = newM(f"L_{tag}", (1, 0.62, 0.25), emit=10); mk(f"L_{tag}", sph(0.22, 12, 8), hm, (x, y, z + 3.45))
    lo = light(f"L_{tag}L", "POINT", e, (1, 0.6, 0.3), (x, y, z + 3.2)); RLAMP.append((hm, lo, td)); return hm, lo
LAMPX = [-8, -22, -36, -50, -64, -78, -92, -106]
LAMPT = [3.5, 3.9, 4.3, 4.7, 5.1, 5.5, 999, 999]                              # nearest the cave first (a clue: it is in there)
for i, (x, td) in enumerate(zip(LAMPX, LAMPT)): lamp(f"M{i}", x, -2.4, td)
cave_fill = light("L_CaveFill", "POINT", 90, (0.5, 0.6, 0.9), (7, 0, 6.0))   # faint cool light so the walls read
# ---------------- train group ----------------
T = empty("Train")
for n in ("Car", "CarTrim", "Cab", "CabWin", "Boiler", "Stack", "Lamp", "Rook") + tuple(o.name for o in sc.collection.all_objects if o.name.startswith("Wheel")):
    o = O[n]; o.parent = T
HL = light("T_HeadBeam", "SPOT", 1100, (1, 0.85, 0.6), (5.1, 0, 0.9), T); HL.rotation_euler = (0, math.radians(90 + 6), 0)
O["Fill"].parent = T; O["Fill"].location = (1.6, -2.4, 2.4); O["Fill"].data.energy = 45
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (0.7, -0.5, 1.7), T)
OURS = light("T_OurLamp", "POINT", 60, (1, 0.75, 0.4), (5.3, 0, 1.0), T)
R = O["Rook"]; R.location = (0.6, 0, 0.62); R.rotation_euler = (0, 0, math.radians(58))
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
for n in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n]; key(o, "rotation_euler", 1, 0.0, 0); key(o, "rotation_euler", END, math.radians(-360 * 40), 0); lin(o)
# ---------------- sky / moon ----------------
EL = math.radians(16.0); AZ = math.radians(8)              # moon behind the hill: no moonlight into the cave mouth
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(34, 34, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.06, 0.075, 0.16, 1)
MK = O["MoonKey"]; MK.data.energy = 3.4; MK.data.color = (0.75, 0.82, 1.0); MK.rotation_euler = (0, EL - math.pi / 2, AZ)
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass
FIREM = newM("T_FireM", (1, 0.35, 0.08), emit=12)
mk("T_Fire", box(), FIREM, (2.45, 0, 0.55), scl=(0.06, 0.5, 0.3), parent=T)
FIRE = light("T_FireGlow", "POINT", 25, (1, 0.45, 0.15), (2.2, 0, 0.7), T)
# ---------------- timing ----------------
BL = [20.2, 21.6, 23.0, 24.3]                                                  # its four blinks while we back out (plus one at 2.8 s: people argue 4 or 5)
TK = [(0, -95), (6.4, -20), (8.6, 0), (10.4, 16), (11.0, 20.2), (11.6, 22), (BL[0], 22), (BL[0] + 0.5, 14), (BL[1], 14), (BL[1] + 0.5, 6),
      (BL[2], 6), (BL[2] + 0.5, -2), (BL[3], -2), (BL[3] + 0.5, -14), (26.0, -14)]
def ip(K, t):
    for (ta, sa), (tb, sb) in zip(K, K[1:]):
        if ta <= t <= tb:
            u = (t - ta) / (tb - ta) if tb > ta else 0
            if sb < sa: u = u * u * (3 - 2 * u)                                 # backing dashes ease in and out
            return sa + (sb - sa) * u
    return K[-1][1] if t > K[0][0] else K[0][1]
def tpos(t): return Vector((ip(TK, t), 0, 0))
# ---------------- the Hush (approved model; only its place / look / eye glow are animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS); MASKH = 9.0 * HS
def zb(mask_z): return mask_z - MASKH
HX = 44.0; H.location = (HX, 0, zb(5.6))
mask_spot = light("T_MaskLight", "SPOT", 2600, (0.7, 0.85, 1.0), (0, 0, 0)); mask_spot.data.spot_size = math.radians(22)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
mask_spot.location = (HX - 16, -4.0, 2.5)
rim = light("T_HushRim", "SPOT", 2200, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40)
c = rim.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
rim.location = (HX - 6, 6.0, 8.5)
greenL = light("T_EyeGlow", "POINT", 0, (0.5, 1.0, 0.6), (HX - 3.5, 0, 5.4))    # green glow of its eyes on the cave walls
HT = empty("V_HushLook"); hv = None
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = tpos(t)
    key(T, "location", f, p)
    want = Vector((max(p.x, -4) + 3.0, 0, 0)) if t > 11.0 else Vector((0, -1.5, 0))
    hv = Vector(want) if hv is None else hv + (want - hv) * 0.2
    key(HT, "location", f, hv)
lin(T); lin(HT)
d1 = H.constraints.new("LOCKED_TRACK"); d1.target = HT; d1.track_axis = "TRACK_NEGATIVE_Y"; d1.lock_axis = "LOCK_Z"
def fade(mat, lt, td):
    s = mat.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e1 = s.default_value
    for t, e in ((0, e1), (td - 0.01, e1), (td + 0.15, 0)): s.default_value = e; s.keyframe_insert("default_value", frame=F(max(t, 0)))
    e0 = lt.data.energy
    for t, e in ((0, e0), (td - 0.01, e0), (td + 0.15, 0)): lt.data.energy = e; lt.data.keyframe_insert("energy", frame=F(max(t, 0)))
for hm, lt, td in RLAMP:
    if td < 150: fade(hm, lt, td)
def keyE(lt, ks):
    for t, e in ks: lt.data.energy = e; lt.data.keyframe_insert("energy", frame=F(t))
keyE(mask_spot, [(0, 2600), (2.7, 2600), (3.0, 0), (16.2, 0), (16.5, 2600), (25.45, 2600), (25.5, 2600), (26, 2600)])
keyE(rim, [(0, 2200), (2.7, 2200), (3.0, 0), (16.2, 0), (16.5, 2200), (26, 2200)])
keyE(HL, [(0, 1100), (8.3, 1100), (8.5, 0), (26, 0)])                          # "Lights off."
keyE(OURS, [(0, 60), (8.3, 60), (8.5, 0), (26, 0)])
keyE(FIRE, [(0, 25), (8.3, 25), (8.6, 6), (26, 6)])
keyE(cave_fill, [(0, 90), (26, 90)])
# eyes: open in shot 1, blink at 2.8, dark until 12.6 (they open in the dark), sting at 16.3, four blinks while we back out
EYE = [(0, 1), (2.75, 1), (2.85, 0), (12.5, 0), (12.9, 0.45), (16.2, 0.45), (16.35, 1)]
for b in BL: EYE += [(b - 0.06, 1), (b + 0.04, 0), (b + 0.42, 0), (b + 0.52, 1)]
EYE += [(26.0, 1)]
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, k in EYE: gm.default_value = 14 * k; gm.keyframe_insert("default_value", frame=F(t))
for t, k in EYE: greenL.data.energy = (220 * k if (t < 2.9 or t >= 16.3) else 0); greenL.data.keyframe_insert("energy", frame=F(t))
for n in ("H_Pupil-1", "H_Pupil1"):
    pu = O[n]; s0 = pu.scale[2]
    for t, k in EYE: key(pu, "scale", F(t), s0 * max(k, 0.04), 2)
# while it hides (3.0-16.3 s) its bone mask, small eyes and smoke rim do not glow: the back of the cave looks like rock in the dark
def keyS(sock, ks):
    for t, v in ks: sock.default_value = v; sock.keyframe_insert("default_value", frame=F(t))
HID = lambda v0, v1: [(0, v0), (2.85, v0), (3.0, v1), (16.2, v1), (16.4, v0), (26, v0)]
keyS(M("H_Bone").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], HID(0.7, 0.0))
keyS(M("H_Pale").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], HID(6.0, 0.0))
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION": keyS(nd.inputs["Strength"], HID(nd.inputs["Strength"].default_value, nd.inputs["Strength"].default_value * 0.06))
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, e in ((0, 60), (8.3, 60), (8.6, 21), (100, 21)): se.default_value = e; se.keyframe_insert("default_value", frame=F(t))   # hides: eye down to 0.35
keyE(SIGL, [(0, 4), (8.3, 4), (8.6, 1.4), (26, 1.4)])
# Rook head (30 ahead, 120 left, -150 back, -60 right). The cave and the Hush are ahead (+x); the lamps are on the right.
for t, rz_ in ((0, 30), (3.2, -40), (5.4, -40), (6.2, 30), (9.6, 30), (10.6, 75), (11.8, 30), (13.0, 30), (16.2, 30), (16.5, 15),
               (17.6, 75), (19.8, 75), (20.1, 30), (24.4, -120), (25.2, 75), (26.0, 75)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
for sd in (-1, 1):
    wg = O[f"R_Wing{sd}"]; ks = [(0, 0)]
    ks += [(3.6, 0), (3.8, 1.1), (5.4, 1.0), (5.7, 0)]                          # Hide!
    ks += [(7.6, 0), (7.8, 0.4), (9.2, 0.4), (9.4, 0)]                          # lights off (hand down)
    ks += [(16.3, 0), (16.45, 1.5), (17.2, 1.4), (17.6, 0.2)]                   # sting: flinch
    ks += [(18.2, 0.2), (18.4, 0.6), (19.6, 0.6), (19.8, 0.2)]                  # shh, only when it blinks
    ks += [(24.6, 0.2), (24.9, 0.8), (26.0, 0.8)]                               # did you count?
    for t, a in sorted(ks): key(wg, "rotation_euler", F(t), math.radians(sd * 12) + sd * a * 0.6, 1)
for f in range(1, END, 12):
    if F(16.2) <= f <= F(16.9): continue
    key(R, "location", f, 0.62 + (0.02 if (f // 12) % 2 and f < F(11.6) else 0.0), 2)
for t, z in ((16.3, 0.62), (16.45, 0.78), (16.7, 0.6), (16.9, 0.62)): key(R, "location", F(t), z, 2)
# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None, world_look=False, free=False):
    if parent is None and not free: loc = (loc[0], loc[1], max(loc[2], gh(loc[0], loc[1]) + 1.2))
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.05; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc
    if parent: c.parent = parent
    if isinstance(look, str): tgt = O[look]
    else:
        tgt = bpy.data.objects.new(name + "_T", None); sc.collection.objects.link(tgt); tgt.location = look; tgt.name = "Cam_T_" + name
        if parent and not world_look: tgt.parent = parent
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
sc.frame_set(1); bpy.context.view_layer.update()
MW = O["H_Mask"].matrix_world.translation.copy()
C1 = (MW.x - 21.0, -3.0, 4.2); L1 = (MW.x, MW.y, MW.z - 1.6)
cam("Cam_01", 0, C1, L1, 40, free=True)                                         # money shot: its lit face fills the back of the cave
cam("Cam_02", 3.0, (-18, 4.5, 2.6), (-75, -1.5, 1.4), 26)                        # at the mouth, looking back: the lamps go out toward us
cam("Cam_03", 6.4, (-40, 7.5, 2.6), (6, 0, 4.5), 24)                            # the train runs into the dark cave mouth
cam("Cam_04", 9.6, (2.4, -1.9, 1.3), (0.6, 0, 1.35), 30, T)                     # Rook in the dark: lights off, we're safe
cam("Cam_05", 11.6, (-1.8, 0.9, 2.0), (HX - 1.5, 0, 5.2), 26, T, world_look=True)  # over Rook to the back of the cave: two eyes open
cam("Cam_06", 16.3, (17.0, -3.4, 0.9), tuple(MW), 20, free=True)                 # sting: low behind the loco, its face fills the cave
cam("Cam_07", 17.5, (2.0, 1.6, 1.15), (0.6, 0, 1.4), 36, T)                     # Rook whispers: move only when it blinks
cam("Cam_08", 19.95, (-5.0, -5.2, 1.5), (30, 0.5, 3.6), 20, free=True)          # from the mouth, looking in: we dash back on each blink
cam("Cam_09", 24.0, (-34, -5.0, 1.8), (16, 0, 4.0), 32)                         # outside: we back out of the mouth, its eyes in the dark
cam("Cam_10", 25.5, C1, L1, 40, free=True)                                       # LOOP: back to shot 1
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film30.blend"))
print("film30 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "mask", tuple(round(v, 1) for v in MW))
