# GLOAMRUN 3D Film 34 "The Lamp Bridge" (VERTICAL short, 26 s, pattern P4 THE RULE + COUNT task) - run INSIDE Blender on hush_lookdev.blend.
# Frame 0: its lit face peeks over the edge of a high trestle bridge; hook "Seven lamps. Count them with me." Rule: "Never stop on the bridge."
# The lamps go out one by one, far end first (people count). "It wants us to stop. We won't." Rook's move (his own belief): "Moving lights
# don't go out. Go!" - full steam through the dark; it rises beside the bridge (sting), leans in and misses the moving train lamp.
# Last shot: seven lamps dark, our lamp still on ("...Seven out. Ours is still on.").
import bpy, bmesh, math, random, os
from mathutils import Vector
OUT = r"C:\Users\81803\TremenFilm\hush\film29"; os.makedirs(OUT, exist_ok=True)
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
# ---------------- world: a deep black gorge with a long trestle bridge, seven lamps on it ----------------
from mathutils import Matrix
rr = random.Random(3434)
def ss(a, b, v):
    if b < a: return 1.0 - ss(b, a, v)
    u = min(1.0, max(0.0, (v - a) / (b - a))); return u * u * (3 - 2 * u)
GD = 20.0                                                                    # gorge depth under the bridge
def gx0(y): return -4.0 + 5.0 * math.sin(y * 0.045 + 0.7)
def gx1(y): return 156.0 + 6.0 * math.sin(y * 0.038 + 2.1)
def gh(x, y):
    ay = abs(y); n = 0.25 + 0.3 * math.sin(x * 0.06 + y * 0.05) + 0.2 * math.sin(x * 0.15 - y * 0.09 + 1.3)
    z = n + 9.0 * ss(110, 240, ay) * (0.6 + 0.4 * math.sin(x * 0.02 + (1 if y > 0 else 3)))
    g = ss(gx0(y), gx0(y) + 7.0, x) * ss(gx1(y), gx1(y) - 7.0, x)              # steep walls
    floor = -GD + 0.6 * math.sin(x * 0.11) + 0.4 * math.sin(y * 0.2)
    if g <= 0.001 and ay < 2.6: z = max(-0.06, min(z, 0.05))
    return z * (1 - g) + floor * g
GA = O["Ground"]; GA.location = (0, 0, -60.0); GA.scale = (1400, 1000, 1)
rockM = newM("S_Rock", (0.07, 0.072, 0.08), rough=1)
GA.data.materials.clear(); GA.data.materials.append(rockM)
def axis(a, b, step):
    out = []; v = a
    while v <= b + 1e-6: out.append(v); v += step
    return out
xs = axis(-320, -62, 8) + axis(-60, 220, 2.0) + axis(224, 600, 8)
ys = axis(-500, -102, 8) + axis(-100, -8, 2.0) + axis(-7.5, 7.5, 0.5) + axis(8, 100, 2.0) + axis(106, 400, 8)
bm = bmesh.new(); vv = [[bm.verts.new((x, y, gh(x, y))) for y in ys] for x in xs]
for i in range(len(xs) - 1):
    for j in range(len(ys) - 1):
        bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1]))
GO = mk("S_Ground", bm, rockM, smooth=True)
waterM = newM("S_River", (0.03, 0.045, 0.08), rough=0.05)
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5); bmesh.ops.scale(bm, vec=(150, 1000, 1), verts=bm.verts)
mk("S_Water", bm, waterM, (76, 0, -GD + 0.25))
railM = newM("S_RailM", (0.2, 0.2, 0.22), rough=0.4, metal=0.8); tie = newM("S_Tie", (0.05, 0.04, 0.035), rough=1)
postM = newM("S_Post", (0.02, 0.02, 0.025), rough=0.5)
woodM = newM("S_Trestle", (0.075, 0.06, 0.05), rough=0.9)
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rzz in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rzz, 3, "Y"), verts=g); bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)
X0, X1 = -200.0, 400.0
pboxes("S_Rails", railM, [(((X0 + X1) / 2, sd * 0.53, 0.03), (X1 - X0, 0.08, 0.06), 0) for sd in (-1, 1)])
pboxes("S_Ties", tie, [((x, 0, -0.02), (0.25, 1.4, 0.06), 0) for x in axis(X0, X1, 2.0)])
B0, B1 = -8.0, 160.0                                                         # the bridge
items = [(((B0 + B1) / 2, 0, -0.32), (B1 - B0, 3.0, 0.5), 0)]
for sd in (-1, 1):
    items.append((((B0 + B1) / 2, sd * 1.55, 0.62), (B1 - B0, 0.08, 0.08), 0))          # low hand rail
    for x in axis(B0, B1, 4.0): items.append(((x, sd * 1.55, 0.3), (0.08, 0.08, 0.6), 0))
PX = axis(0, 152, 16)
for x in PX:
    for sd in (-1, 1):
        items.append(((x, sd * 1.3, -GD / 2 - 0.3), (0.7, 0.7, GD), 0))                   # piers
    for zz in (-6.5, -13.0):
        items.append(((x, 0, zz), (0.4, 3.2, 0.4), 0))
for x0, x1 in zip(PX, PX[1:]):
    for sd in (-1, 1):
        for za, zb in ((-0.6, -6.5), (-6.5, -13.0), (-13.0, -19.5)):
            dx = x1 - x0; dz = zb - za; L = math.hypot(dx, dz); ang = math.atan2(-dz, dx)
            items.append((((x0 + x1) / 2, sd * 1.3, (za + zb) / 2), (L, 0.22, 0.22), ang))
        items.append((((x0 + x1) / 2, sd * 1.3, -6.5), (x1 - x0, 0.25, 0.3), 0))
pboxes("S_Bridge", woodM, items)
def light(name, typ, energy, col, loc, parent=None, size=1.0, shadow=False):
    d = bpy.data.lights.new(name, typ); d.energy = energy; d.color = col
    if typ == "AREA": d.size = size
    if typ == "SPOT": d.spot_size = math.radians(55)
    try: d.use_shadow = shadow
    except Exception: pass
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc; o.parent = parent; return o
RLAMP = []
def lamp(tag, x, y, td, e=90, z=0.0):
    mk("S_Post", cyl(0.06, 0.08, 3.4, 8), postM, (x, y, z + 1.7))
    hm = newM(f"L_{tag}", (1, 0.62, 0.25), emit=10); mk(f"L_{tag}", sph(0.22, 12, 8), hm, (x, y, z + 3.45))
    lo = light(f"L_{tag}L", "POINT", e, (1, 0.6, 0.3), (x, y, z + 3.2)); RLAMP.append((hm, lo, td)); return hm, lo
LAMPX = [20, 40, 60, 80, 100, 120, 140]
LAMPT = [16.7, 16.35, 13.6, 12.9, 8.5, 7.7, 6.9]                              # far end first: 1-2-3 ... 4-5 ... 6-7 at the sting
for i, (x, td) in enumerate(zip(LAMPX, LAMPT)): lamp(f"B{i}", x, -1.85, td)
for i, x in enumerate((-40, -20)): lamp(f"W{i}", x, -2.4, 999, 60, gh(x, -2.4))
for i, x in enumerate((180, 200)): lamp(f"E{i}", x, -2.4, 999, 60, gh(x, -2.4))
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
EL = math.radians(14.0); AZ = math.radians(-30)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(34, 34, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((80 + 900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.055, 0.07, 0.15, 1)
MK = O["MoonKey"]; MK.data.energy = 3.4; MK.data.color = (0.75, 0.82, 1.0); MK.rotation_euler = (0, EL - math.pi / 2, AZ)
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass
FIREM = newM("T_FireM", (1, 0.35, 0.08), emit=12)
mk("T_Fire", box(), FIREM, (2.45, 0, 0.55), scl=(0.06, 0.5, 0.3), parent=T)
FIRE = light("T_FireGlow", "POINT", 25, (1, 0.45, 0.15), (2.2, 0, 0.7), T)
# ---------------- timing ----------------
TK = [(0, -22), (15.8, 30), (17.0, 36), (21.8, 110), (26.0, 172)]           # slow onto the bridge, then full steam (never stop)
def ip(K, t):
    for (ta, sa), (tb, sb) in zip(K, K[1:]):
        if ta <= t <= tb:
            u = (t - ta) / (tb - ta) if tb > ta else 0; return sa + (sb - sa) * u
    return K[-1][1] if t > K[0][0] else K[0][1]
def tpos(t): return Vector((ip(TK, t), 0, 0))
# ---------------- the Hush (approved model; only its pose / place / eye glow are animated) ----------------
H = O["Hush"]; HS = 2.6; H.scale = (HS, HS, HS); MASKH = 9.0 * HS
mask_spot = light("T_MaskLight", "SPOT", 9000, (0.7, 0.85, 1.0), (0, 0, 0)); mask_spot.data.spot_size = math.radians(18)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
mask_spot.parent = H; mask_spot.location = (2.0, -14, 4.0)
rim = light("T_HushRim", "SPOT", 7000, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40)
c = rim.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
rim.parent = H; rim.location = (-6, 10, 9)
warm = light("T_LampOnFace", "POINT", 1800, (1, 0.6, 0.3), (0, 0, 0)); warm.parent = H; warm.location = (1.2, 1.5, 9.6)   # bridge lamp light on its head
def zb(mask_z): return mask_z - MASKH                                       # base z for a wanted mask height
DCAM = Vector((-10.0, -5.5, 0)).normalized()                                 # shot 1: it faces this way (toward the camera)
HP_ = [(0, 80, -9.0, zb(2.2)), (2.75, 80, -9.0, zb(2.2)), (3.6, 78, -9.5, zb(-11)),          # peeks over the bridge, sinks
       (15.9, 50, -11.0, zb(-11)), (16.3, 47, -11.0, zb(-8)), (16.9, 46, -10.0, zb(3.6)),     # rises beside the bridge (sting)
       (17.5, 46, -7.5, zb(3.0)), (18.2, 47, -7.5, zb(3.2)),                                   # leans in: the close call
       (19.5, 62, -9.0, zb(3.4)), (21.8, 92, -8.5, zb(3.4)), (24.0, 118, -8.5, zb(3.6)), (26.0, 138, -8.0, zb(3.8))]  # strides after us in the gorge
HT = empty("V_HushLook"); hv = None
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = tpos(t)
    key(T, "location", f, p)
    if t < 3.3: want = Vector((80, -9, 0)) + DCAM * 60
    elif t < 15.9: want = Vector((70, 0, 0))
    else: want = p + Vector((2.0, 0, 0))
    hv = Vector(want) if (hv is None or t < 3.3) else hv + (Vector(want) - hv) * 0.25
    key(HT, "location", f, hv)
lin(T); lin(HT)
for t, x, y, z in HP_:
    key(H, "location", F(t), Vector((x, y, z))); key(H, "scale", F(t), Vector((HS, HS, HS)))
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
keyE(warm, [(0, 700), (2.7, 700), (3.3, 0), (26, 0)])
keyE(mask_spot, [(0, 4500), (3.0, 4500), (3.6, 0), (16.1, 0), (16.6, 9000), (26, 9000)])
keyE(rim, [(0, 7000), (3.0, 7000), (3.6, 0), (16.1, 0), (16.6, 7000), (26, 7000)])
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, e in [(0, 9), (2.8, 9), (3.0, 0), (16.2, 0), (16.4, 16), (18.0, 16), (18.4, 11), (26.0, 11)]:
    gm.default_value = e; gm.keyframe_insert("default_value", frame=F(t))
for n in ("H_Pupil-1", "H_Pupil1"):
    pu = O[n]; s0 = pu.scale[2]
    for t, k in [(0, 1), (2.8, 1), (3.0, 0.04), (16.2, 0.04), (16.4, 1), (26, 1)]:
        key(pu, "scale", F(t), s0 * k, 2)
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, e in ((0, 60), (100, 60)): se.default_value = e; se.keyframe_insert("default_value", frame=F(t))
# Rook head (30 ahead, 120 left, -150 back, -60 right). Lamps and the Hush are on the right (-y).
for t, rz_ in ((0, -15), (3.2, 10), (6.6, 15), (9.3, 0), (9.8, -30), (12.4, -30), (13.4, 5), (16.2, 5), (16.5, -70), (18.0, -110), (19.5, -150), (23.8, -150), (24.3, 20), (26.0, 20)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
for sd in (-1, 1):
    wg = O[f"R_Wing{sd}"]; ks = [(0, 0)]
    ks += [(7.0, 0), (7.2, 0.5), (9.0, 0.5), (9.3, 0)]                          # counting
    ks += [(14.6, 0), (14.8, 1.2), (15.8, 1.1), (16.1, 0)]                      # Go!
    ks += [(16.3, 0), (16.45, 1.5), (17.0, 1.4), (18.6, 1.4), (18.9, 0)]        # sting
    ks += [(24.3, 0), (24.6, 0.7), (26.0, 0.7)]                                 # ours is still on
    for t, a in sorted(ks): key(wg, "rotation_euler", F(t), math.radians(sd * 12) + sd * a * 0.6, 1)
for f in range(1, END, 12):
    if F(16.2) <= f <= F(16.9): continue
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
C1 = MW + DCAM * 26.0 + Vector((0, 0, 0.8))
cam("Cam_01", 0, tuple(C1), (MW.x + 1.0, MW.y, MW.z - 1.4), 38, free=True)          # money shot: its face over the bridge edge, lamps behind
cam("Cam_02", 3.0, (-21, 3.8, 4.2), (80, -2.5, 0.0), 24)                       # down the bridge: seven lamps, we roll on
cam("Cam_03", 6.4, (-1.8, 0.9, 2.0), (140, -1.85, 2.5), 22, T, world_look=True)  # over Rook: the far lamps go out
cam("Cam_04", 9.6, (2.4, -1.9, 1.3), (0.6, 0, 1.35), 30, T)                     # Rook: it wants us to stop
cam("Cam_05", 13.4, (2.0, 1.6, 1.15), (0.6, 0, 1.4), 36, T)                     # Rook: moving lights don't go out. Go!
cam("Cam_06", 16.3, (33, -4.0, 2.5), (46, -9, 3.5), 20, free=True)              # over the gorge: it rises, face to the train: it rises beside the bridge (sting)
cam("Cam_07", 18.9, (-6.0, 4.0, 0.8), "H_Mask", 16, T)                          # low behind-left: it strides after us
cam("Cam_08", 21.8, (-4.2, 2.2, 0.7), "H_Mask", 14, T)                          # low at the last car: it is right behind
cam("Cam_09", 24.0, (186, 4.0, 2.2), (152, -3.0, 4.0), 30)                      # past the bridge: dark bridge, its face, our lamp still on
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film29.blend"))
print("film29 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "mask", tuple(round(v, 1) for v in MW))
