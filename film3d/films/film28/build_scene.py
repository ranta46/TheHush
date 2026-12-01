# GLOAMRUN 3D Film 33 "Three Green Lights" (VERTICAL short, 26 s, pattern P7 PART 2 of Film 30, CLIFFHANGER) - run INSIDE Blender on hush_lookdev.blend.
# Answers Film 30's end ("The next signal is red too."): frame 0 = its lit face peeking over the next red signal. It shuts its eyes and hides.
# The signal turns green ("Green! The signal says go.") -> two MORE green lights open higher up ("...Wait. Three green lights?").
# Rook's new move: "Signals don't blink. Watch." -> the two high ones blink, the low one stays = the real signal -> full steam under it
# -> it bends down (sting) and strides after us over the last car -> close on its face: its small third eye lights green ("...Now count again.").
import bpy, bmesh, math, random, os
from mathutils import Vector
OUT = r"C:\Users\81803\TremenFilm\hush\film28"; os.makedirs(OUT, exist_ok=True)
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
GA = O["Ground"]; GA.scale = (1200, 1000, 1); GA.location = (150, 100, -0.5)
for o in list(bpy.data.objects):
    if o.name.startswith("Rail"): o.hide_render = True; o.hide_viewport = True

# ---------------- train group ----------------
T = empty("Train")
for n in ("Car", "CarTrim", "Cab", "CabWin", "Boiler", "Stack", "Lamp", "Rook") + tuple(o.name for o in sc.collection.all_objects if o.name.startswith("Wheel")):
    o = O[n]; o.parent = T
def light(name, typ, energy, col, loc, parent=None, size=1.0, shadow=False):
    d = bpy.data.lights.new(name, typ); d.energy = energy; d.color = col
    if typ == "AREA": d.size = size
    if typ == "SPOT": d.spot_size = math.radians(55)
    try: d.use_shadow = shadow
    except Exception: pass
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc; o.parent = parent; return o
HL = light("T_HeadBeam", "SPOT", 900, (1, 0.85, 0.6), (5.1, 0, 0.9), T); HL.rotation_euler = (0, math.radians(90 + 6), 0)
O["Fill"].parent = T; O["Fill"].location = (1.6, -2.4, 2.4); O["Fill"].data.energy = 45
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (0.7, -0.5, 1.7), T)
R = O["Rook"]; R.location = (0.6, 0, 0.62); R.rotation_euler = (0, 0, math.radians(58))
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
for n in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n]; key(o, "rotation_euler", 1, 0.0, 0); key(o, "rotation_euler", END, math.radians(-360 * 40), 0); lin(o)
# ---------------- world: the marsh line with old signal posts (pools, reeds, dead trees), low hills far away ----------------
from mathutils import Matrix
rr = random.Random(3333)
def ss(a, b, v):
    if b < a: return 1.0 - ss(b, a, v)
    u = min(1.0, max(0.0, (v - a) / (b - a))); return u * u * (3 - 2 * u)
POOLS = [(rr.uniform(-120, 380), rr.choice((-1, 1)) * rr.uniform(9, 70), rr.uniform(5, 16)) for _ in range(46)]
def gh(x, y):
    ay = abs(y); n = 0.18 + 0.22 * math.sin(x * 0.07 + y * 0.05) + 0.15 * math.sin(x * 0.17 - y * 0.11 + 1.3)
    z = n
    for px, py, pr in POOLS:
        d = math.hypot(x - px, y - py)
        if d < pr + 3: z -= 0.75 * ss(pr + 3, pr * 0.6, d)
    if y > 0: z += 7.0 * ss(110, 260, y) * (0.6 + 0.4 * math.sin(x * 0.017))
    else: z += 11.0 * ss(-160, -330, y) * (0.6 + 0.4 * math.sin(x * 0.013 + 2))
    if ay < 2.6: z = max(-0.06, min(z, 0.05))
    return z
GA = O["Ground"]; GA.location = (0, 0, -30.0); GA.scale = (1400, 1000, 1)
grassM = newM("S_Marsh", (0.05, 0.058, 0.04), rough=1)
GA.data.materials.clear(); GA.data.materials.append(grassM)
def axis(a, b, step):
    out = []; v = a
    while v <= b + 1e-6: out.append(v); v += step
    return out
xs = axis(-300, -82, 8) + axis(-80, 300, 2.0) + axis(304, 700, 8)
ys = axis(-500, -82, 8) + axis(-80, -8, 2.0) + axis(-7.5, 7.5, 0.5) + axis(8, 80, 2.0) + axis(86, 320, 8)
bm = bmesh.new(); vv = [[bm.verts.new((x, y, gh(x, y))) for y in ys] for x in xs]
for i in range(len(xs) - 1):
    for j in range(len(ys) - 1):
        bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1]))
GO = mk("S_Ground", bm, grassM, smooth=True)
waterM = newM("S_Pool", (0.025, 0.035, 0.07), rough=0.06)
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5); bmesh.ops.scale(bm, vec=(1000, 700, 1), verts=bm.verts)
mk("S_Water", bm, waterM, (200, 0, -0.18))
railM = newM("S_RailM", (0.2, 0.2, 0.22), rough=0.4, metal=0.8); tie = newM("S_Tie", (0.05, 0.04, 0.035), rough=1)
postM = newM("S_Post", (0.02, 0.02, 0.025), rough=0.5)
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rzz in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rzz, 3, "Z"), verts=g); bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)
X0, X1 = -200.0, 600.0
pboxes("S_Rails", railM, [(((X0 + X1) / 2, sd * 0.53, 0.03), (X1 - X0, 0.08, 0.06), 0) for sd in (-1, 1)])
pboxes("S_Ties", tie, [((x, 0, -0.02), (0.25, 1.4, 0.06), 0) for x in axis(X0, X1, 2.0)])
reedM = newM("S_Reed", (0.07, 0.065, 0.035), rough=1)
bm = bmesh.new()
for i in range(420):
    px, py, pr = rr.choice(POOLS); a = rr.uniform(0, 6.28); x = px + math.cos(a) * pr * rr.uniform(0.8, 1.15); y = py + math.sin(a) * pr * rr.uniform(0.8, 1.15)
    if abs(y) < 3.5: continue
    hh = rr.uniform(0.8, 2.0)
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=4, radius1=0.1, radius2=0.01, depth=hh)["verts"]
    bmesh.ops.translate(bm, vec=(x, y, gh(x, y) + hh / 2), verts=g)
mk("S_Reeds", bm, reedM)
treeM = newM("S_DeadTree", (0.03, 0.028, 0.026), rough=1)
bm = bmesh.new()
for i in range(70):
    x = rr.uniform(-150, 400); y = rr.choice((-1, 1)) * rr.uniform(14, 120)
    if abs(x - 26) < 20 and -30 < y < 2: continue
    hh = rr.uniform(4, 9); z0 = gh(x, y)
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=0.28, radius2=0.05, depth=hh)["verts"]
    bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rr.uniform(-0.12, 0.12), 3, "X"), verts=g)
    bmesh.ops.translate(bm, vec=(x, y, z0 + hh / 2), verts=g)
    for b in range(3):
        bl = rr.uniform(1.2, 2.8); g = bmesh.ops.create_cone(bm, cap_ends=True, segments=5, radius1=0.09, radius2=0.02, depth=bl)["verts"]
        bmesh.ops.translate(bm, vec=(0, 0, bl / 2), verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rr.uniform(0.6, 1.1), 3, "X"), verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rr.uniform(0, 6.28), 3, "Z"), verts=g)
        bmesh.ops.translate(bm, vec=(x, y, z0 + hh * rr.uniform(0.5, 0.85)), verts=g)
mk("S_Trees", bm, treeM)
RLAMP = []
def lamp(tag, x, y, td, e=55, z=None):
    z = gh(x, y) if z is None else z; mk("S_Post", cyl(0.06, 0.08, 3.4, 8), postM, (x, y, z + 1.7))
    hm = newM(f"L_{tag}", (1, 0.62, 0.25), emit=8); mk(f"L_{tag}", sph(0.2, 12, 8), hm, (x, y, z + 3.45))
    lo = light(f"L_{tag}L", "POINT", e, (1, 0.6, 0.3), (x, y, z + 3.2)); RLAMP.append((hm, lo, td)); return hm, lo
# ---------------- timing ----------------
TK = [(0, 0), (3.0, 3.2), (16.3, 3.2), (17.3, 6.0), (21.8, 70), (24.0, 104), (26.0, 116)]   # creep to the red signal, wait, full steam
def ip(K, t):
    for (ta, sa), (tb, sb) in zip(K, K[1:]):
        if ta <= t <= tb:
            u = (t - ta) / (tb - ta) if tb > ta else 0; return sa + (sb - sa) * u
    return K[-1][1] if t > K[0][0] else K[0][1]
def tpos(t): return Vector((ip(TK, t), 0, 0))
SX0, SY = 14.0, -2.3                                                     # the signal (red, then green)
HX0, HY = 27.0, -10.5                                                    # the Hush crouches right behind it, face just over the signal
HS = 2.2; DZ0 = -12.0
sigM = newM("S_SigBody", (0.03, 0.03, 0.035), rough=0.6)
z0 = gh(SX0, SY)
mk("S_SigPost0", cyl(0.09, 0.12, 6.0, 10), sigM, (SX0, SY, z0 + 3.0))
mk("S_SigHead0", box(), sigM, (SX0, SY, z0 + 5.6), scl=(0.45, 0.35, 1.3))
REDM = newM("L_SigRed0", (1, 0.06, 0.03), emit=14); REDM.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.08, 0.005, 0.004, 1); mk("L_SigRed0", sph(0.17, 12, 8), REDM, (SX0 - 0.2, SY, z0 + 5.95))
GRNM = newM("L_SigGreen0", (0.15, 1, 0.3), emit=14); mk("L_SigGreen0", sph(0.17, 12, 8), GRNM, (SX0 - 0.2, SY, z0 + 5.3))
REDL = light("L_SigRedL0", "POINT", 40, (1, 0.08, 0.04), (SX0 - 0.6, SY, z0 + 5.9))
GRNL = light("L_SigGreenL0", "POINT", 40, (0.2, 1, 0.35), (SX0 - 0.6, SY, z0 + 5.3))
for i, x in enumerate((-14, -4)): lamp(f"B{i}", x, 3.2, 999)
for i, x in enumerate((20, 30, 38)): lamp(f"A{i}", x, 3.2, 4.0 + i * 0.8)        # die near it at 4-6 s
for i, x in enumerate((60, 75, 90, 110, 125)): lamp(f"C{i}", x, 3.2, 999)
EL = math.radians(13.0); AZ = math.radians(-24)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(34, 34, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((80 + 900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.05, 0.065, 0.14, 1)
MK = O["MoonKey"]; MK.data.energy = 3.2; MK.data.color = (0.75, 0.82, 1.0); MK.rotation_euler = (0, EL - math.pi / 2, AZ)
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass
FIREM = newM("T_FireM", (1, 0.35, 0.08), emit=12)
mk("T_Fire", box(), FIREM, (2.45, 0, 0.55), scl=(0.06, 0.5, 0.3), parent=T)
FIRE = light("T_FireGlow", "POINT", 25, (1, 0.45, 0.15), (2.2, 0, 0.7), T)
# ---------------- the Hush (approved model; only its pose / place / eye glow are animated) ----------------
H = O["Hush"]; H.scale = (HS, HS, HS)
mask_spot = light("T_MaskLight", "SPOT", 9000, (0.7, 0.85, 1.0), (0, 0, 0)); mask_spot.data.spot_size = math.radians(18)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
mask_spot.parent = H; mask_spot.location = (2.0, -14, 4.0)
rim = light("T_HushRim", "SPOT", 7000, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40)
c = rim.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
rim.parent = H; rim.location = (-6, 10, 9)
redrim = light("T_RedUnder", "POINT", 2500, (1, 0.1, 0.05), (0, 0, 0)); redrim.parent = H; redrim.location = (0, -2.6, 4.6)   # the red signal light on its mask (from below)
HP_ = [(0, HX0, HY, DZ0), (15.9, HX0, HY, DZ0), (16.5, ip(TK, 16.5) + 9.0, -6.5, -9), (17.5, ip(TK, 17.5) + 6.0, -6.5, -9),
       (19.0, 20, -9, -3), (20.5, ip(TK, 20.5) - 26, -10, 0), (21.8, ip(TK, 21.8) - 13, -6, -8)]
for t in (22.2, 22.6, 23.0, 23.4, 23.8, 24.2, 24.6, 25.0, 25.4, 25.8, 26.0):        # bent over the last car, stays with us
    HP_.append((t, ip(TK, t) - 10.0, -5.0, -10.0))
HT = empty("V_HushLook"); hv = None
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = tpos(t)
    key(T, "location", f, p)
    want = p + Vector((2.0, 0, 0))
    hv = Vector(want) if hv is None else hv + (Vector(want) - hv) * 0.25
    key(HT, "location", f, hv)
lin(T); lin(HT)
def fade(mat, lt, td):
    s = mat.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e1 = s.default_value
    for t, e in ((0, e1), (td - 0.01, e1), (td + 0.15, 0)): s.default_value = e; s.keyframe_insert("default_value", frame=F(max(t, 0)))
    e0 = lt.data.energy
    for t, e in ((0, e0), (td - 0.01, e0), (td + 0.15, 0)): lt.data.energy = e; lt.data.keyframe_insert("energy", frame=F(max(t, 0)))
def keyemit(mat, lt, ks, le):
    s = mat.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for t, e in ks:
        s.default_value = e; s.keyframe_insert("default_value", frame=F(t))
        if lt: lt.data.energy = le * e / 14.0; lt.data.keyframe_insert("energy", frame=F(t))
for hm, lt, td in RLAMP:
    if td < 150: fade(hm, lt, td)
keyemit(REDM, REDL, [(0, 14), (6.45, 14), (6.6, 0), (26, 0)], 40)                    # red goes out...
keyemit(GRNM, GRNL, [(0, 0), (6.5, 0), (6.65, 7), (26, 7)], 80)                   # ...the low green comes on (the real signal)
rs = redrim.data
for t, e in ((0, 2500), (6.45, 2500), (6.6, 0), (26, 0)): rs.energy = e; rs.keyframe_insert("energy", frame=F(t))
for t, x, y, dz in HP_:
    key(H, "location", F(t), Vector((x, y, gh(x, y) + dz))); key(H, "scale", F(t), Vector((HS, HS, HS)))
d1 = H.constraints.new("LOCKED_TRACK"); d1.target = HT; d1.track_axis = "TRACK_NEGATIVE_Y"; d1.lock_axis = "LOCK_Z"
# eyes: two pupils shut (scale z) while it hides, open = "two more green lights", blink once, stay open
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, e in [(0, 6), (2.95, 6), (3.1, 0), (9.5, 0), (9.7, 14), (15.85, 14), (15.95, 0), (16.15, 0), (16.3, 16), (17.6, 16), (18.0, 10), (21.8, 10), (22.2, 13), (26.0, 13)]:
    gm.default_value = e; gm.keyframe_insert("default_value", frame=F(t))
for n in ("H_Pupil-1", "H_Pupil1"):
    pu = O[n]; s0 = pu.scale[2]
    for t, k in [(0, 1), (2.9, 1), (3.1, 0.04), (9.5, 0.04), (9.7, 1), (15.85, 1), (15.95, 0.04), (16.15, 0.04), (16.25, 1), (26, 1)]:
        key(pu, "scale", F(t), s0 * k, 2)
# the small third eye gets its own copy of the same green (same look), dark until the last shot
g3 = M("H_Green").copy(); g3.name = "H_Green3"
if g3.animation_data: g3.animation_data_clear()
if g3.node_tree.animation_data: g3.node_tree.animation_data_clear()
O["H_Third"].material_slots[0].material = g3
g3e = g3.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, e in [(0, 0), (24.5, 0), (24.75, 18), (26.0, 18)]:
    g3e.default_value = e; g3e.keyframe_insert("default_value", frame=F(t))
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, e in ((0, 60), (100, 60)): se.default_value = e; se.keyframe_insert("default_value", frame=F(t))
# Rook head (30 ahead, 120 left, -150 back, -60 right). The signal and the Hush are ahead-right.
for t, rz_ in ((0, -15), (6.4, -15), (9.4, -5), (12.4, -5), (12.8, 0), (15.6, -10), (16.4, -45), (17.2, 30), (21.6, -150), (23.6, -150), (26.0, -150)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
for sd in (-1, 1):
    wg = O[f"R_Wing{sd}"]; ks = [(0, 0)]
    ks += [(6.6, 0), (6.75, 0.6), (7.6, 0.5), (8.0, 0)]                          # green!
    ks += [(9.7, 0), (9.85, 1.0), (10.9, 0.9), (11.3, 0)]                         # three?
    ks += [(16.3, 0), (16.45, 1.5), (17.0, 1.4), (18.6, 1.4), (18.9, 0)]          # sting + full steam
    ks += [(22.0, 0), (22.3, -0.6), (26.0, -0.6)]                                 # small under it
    for t, a in sorted(ks): key(wg, "rotation_euler", F(t), math.radians(sd * 12) + sd * a * 0.6, 1)
for f in range(1, END, 12):
    if F(16.2) <= f <= F(16.9) or f >= F(22.0): continue
    key(R, "location", f, 0.62 + (0.02 if (f // 12) % 2 else 0.0), 2)
for t, z in ((16.3, 0.62), (16.45, 0.78), (16.7, 0.6), (16.9, 0.62)): key(R, "location", F(t), z, 2)
# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None, world_look=False, free=False):
    if parent is None and not free: loc = (loc[0], loc[1], max(loc[2], gh(loc[0], loc[1]) + 2.0))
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
SG = Vector((SX0 - 0.2, SY, z0 + 5.6))
dv = (Vector((3.0, 0.6, MW.z - 2.0)) - MW).normalized()
C1 = MW + dv * 14.0                                                       # money shot: its lit face fills the phone, red signal lamp under it
cam("Cam_01", 0, tuple(C1), (MW.x, MW.y, MW.z - 1.2), 38, free=True)
cam("Cam_02", 3.0, (-8, 13, 3.5), (18, -6, 6), 18)                                    # side wide: we wait at the red signal, lamps near it die
cam("Cam_03", 6.4, (2.4, -1.9, 1.3), (0.6, 0, 1.35), 30, T)                         # Rook: green!
cam("Cam_04", 9.4, (-1.8, 1.3, 2.0), (SX0 + 6, SY - 4, 7.4), 22, T, world_look=True)  # over Rook: the low green + two high green
cam("Cam_05", 12.6, (2.0, -1.5, 1.1), (0.6, 0, 1.4), 38, T)                         # Rook close: signals don't blink
cam("Cam_06", 15.3, tuple(MW + dv * 22.0 + Vector((0, 0, 2.5))), (MW.x, MW.y, MW.z - 3.6), 28, free=True)   # its face + the low green: it blinks
cam("Cam_07", 16.3, (-6.0, 4.0, 0.8), "H_Mask", 16, T)                              # low behind-left: it bends down over the engine
cam("Cam_08", 18.9, (62, 9, 3), (36, -5, 9), 20)                                  # front: full steam, it strides after us
cam("Cam_09", 21.8, (-4.2, 2.2, 0.7), "H_Mask", 14, T)                             # low at the last car: it is over us
cam("Cam_10", 23.6, (-3.0, 2.6, 0.9), "H_Third", 36, T)                             # close up at its face: the third eye lights
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film28.blend"))
print("film28 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "mask", tuple(round(v, 1) for v in MW))
