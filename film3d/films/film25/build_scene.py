# GLOAMRUN 3D Film 30 "Two Green Lights" (VERTICAL short, 26 s, pattern P4 THE RULE, LOOP) - run INSIDE Blender on hush_lookdev.blend.
# Rule: red = stop, green = go. The train waits at a red signal on the marsh line; the Hush stands right behind the signal, lit.
# Two green lights come on high up ("Green! ...Wait. Two green lights?") -> it bends down to us (sting), the red signal dies ->
# Rook breaks the rule for the passengers: full steam past it -> it strides after us, over the last car -> "The next signal is red too."
# -> cut to the same shot as frame 0 (a new red signal ahead, the Hush behind it) = seamless loop.
import bpy, bmesh, math, random, os
from mathutils import Vector
OUT = r"C:\Users\81803\TremenFilm\hush\film25"; os.makedirs(OUT, exist_ok=True)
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
rr = random.Random(3030)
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
    if abs(x - 40) < 18 and -30 < y < 0: continue
    if abs(x - 164) < 18 and -30 < y < 0: continue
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
TK = [(0, 0), (3.0, 3.2), (13.6, 3.2), (14.6, 6.0), (19.0, 70), (22.4, 112), (24.8, 124), (26.0, 126.4)]   # creep to the red signal, wait, full steam, ease
def ip(K, t):
    for (ta, sa), (tb, sb) in zip(K, K[1:]):
        if ta <= t <= tb:
            u = (t - ta) / (tb - ta) if tb > ta else 0; return sa + (sb - sa) * u
    return K[-1][1] if t > K[0][0] else K[0][1]
def tpos(t): return Vector((ip(TK, t), 0, 0))
LOOP = 24.8; DX = ip(TK, LOOP) - ip(TK, 0)                            # everything ahead at the loop cut sits at the same place relative to us
SX0, SY = 14.0, -2.3; SX1 = SX0 + DX                                   # the red signals
HX0, HY = 40.0, -11.0; HX1 = HX0 + DX                                  # the Hush stands right behind the signal
HS = 2.2
# the signals: tall dark post, a head with a RED lamp (lit) and a dark green lens under it (never lit)
sigM = newM("S_SigBody", (0.03, 0.03, 0.035), rough=0.6); lensM = newM("S_GreenLens", (0.02, 0.06, 0.03), rough=0.2)
SIGS = []
for k, sx in enumerate((SX0, SX1)):
    z0 = gh(sx, SY)
    mk(f"S_SigPost{k}", cyl(0.09, 0.12, 6.0, 10), sigM, (sx, SY, z0 + 3.0))
    mk(f"S_SigHead{k}", box(), sigM, (sx, SY, z0 + 5.6), scl=(0.45, 0.35, 1.3))
    rm = newM(f"L_SigRed{k}", (1, 0.06, 0.03), emit=14); mk(f"L_SigRed{k}", sph(0.17, 12, 8), rm, (sx - 0.2, SY, z0 + 5.95))
    mk(f"S_SigGreen{k}", sph(0.17, 12, 8), lensM, (sx - 0.2, SY, z0 + 5.3))
    rl = light(f"L_SigRedL{k}", "POINT", 40, (1, 0.08, 0.04), (sx - 0.6, SY, z0 + 5.9)); SIGS.append((rm, rl))
# line lamps: behind us (live), near the Hush ahead (die at 4-6 s), far ahead (live); repeated at the loop place
for i, x in enumerate((-14, -4)): lamp(f"B{i}", x, 3.2, 999)
for i, x in enumerate((24, 31, 38)): lamp(f"A{i}", x, 3.2, 4.0 + i * 0.8)
for i, x in enumerate((60, 75, 90)): lamp(f"C{i}", x, 3.2, 999)
for i, x in enumerate((-14, -4, 24, 31, 38)): lamp(f"Z{i}", x + DX, 3.2, 999)
# the moon low beside it (shows its shape), a cold key from the moon
EL = math.radians(13.0); AZ = math.radians(-32)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(34, 34, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((80 + 900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.04, 0.05, 0.11, 1)
MK = O["MoonKey"]; MK.data.energy = 3.0; MK.data.color = (0.75, 0.82, 1.0); MK.rotation_euler = (0, EL - math.pi / 2, AZ)
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass
FIREM = newM("T_FireM", (1, 0.35, 0.08), emit=12)
mk("T_Fire", box(), FIREM, (2.45, 0, 0.55), scl=(0.06, 0.5, 0.3), parent=T)
FIRE = light("T_FireGlow", "POINT", 25, (1, 0.45, 0.15), (2.2, 0, 0.7), T)
# ---------------- the Hush ----------------
H = O["Hush"]; H.scale = (HS, HS, HS)
mask_spot = light("T_MaskLight", "SPOT", 9000, (0.7, 0.85, 1.0), (0, 0, 0)); mask_spot.data.spot_size = math.radians(18)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
mask_spot.parent = H; mask_spot.location = (2.0, -14, 4.0)
rim = light("T_HushRim", "SPOT", 7000, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40)
c = rim.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
rim.parent = H; rim.location = (-6, 10, 9)
HP_ = [(0, HX0, HY, 0), (12.9, HX0, HY, 0), (13.4, ip(TK, 13.4) + 9.5, -6.5, -9), (14.6, ip(TK, 13.4) + 9.5, -6.5, -9),
       (16.0, 18, -9, -3), (17.5, ip(TK, 17.5) - 26, -10, 0), (18.8, ip(TK, 18.8) - 13, -6, -8)]
for t in (19.2, 19.6, 20.0, 20.4, 20.8, 21.2, 21.6, 22.0, 22.3):           # bent over the last car
    HP_.append((t, ip(TK, t) - 10.0, -5.0, -10.0))
HP_ += [(22.5, ip(TK, 22.5) - 6, -14, -40), (24.4, HX1, HY, -40), (24.6, HX1, HY, 0), (26.0, HX1, HY, 0)]
# ---------------- animation ----------------
HT = empty("V_HushLook"); hv = None
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = tpos(t)
    key(T, "location", f, p)
    want = p + Vector((2.0, 0, 0))
    hv = Vector(want) if hv is None else hv + (Vector(want) - hv) * 0.25
    if t >= 24.2: hv = Vector(want)
    key(HT, "location", f, hv)
lin(T); lin(HT)
def fade(mat, lt, td):
    s = mat.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e1 = s.default_value
    for t, e in ((0, e1), (td - 0.01, e1), (td + 0.15, 0)): s.default_value = e; s.keyframe_insert("default_value", frame=F(max(t, 0)))
    e0 = lt.data.energy
    for t, e in ((0, e0), (td - 0.01, e0), (td + 0.15, 0)): lt.data.energy = e; lt.data.keyframe_insert("energy", frame=F(max(t, 0)))
for hm, lt, td in RLAMP:
    if td < 150: fade(hm, lt, td)
fade(SIGS[0][0], SIGS[0][1], 13.35)                                    # it bends down: the red signal dies
for t, x, y, dz in HP_:
    key(H, "location", F(t), Vector((x, y, gh(x, y) + dz))); key(H, "scale", F(t), Vector((HS, HS, HS)))
d1 = H.constraints.new("LOCKED_TRACK"); d1.target = HT; d1.track_axis = "TRACK_NEGATIVE_Y"; d1.lock_axis = "LOCK_Z"
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
gk = [(0, 60), (9.4, 60), (9.7, 200), (13.0, 200), (13.4, 230), (14.6, 230), (15.0, 120), (18.8, 120), (19.3, 190), (22.4, 190), (22.8, 0), (24.4, 0), (24.6, 60), (26.0, 60)]
for t, e in gk: gm.default_value = e; gm.keyframe_insert("default_value", frame=F(t))
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, e in ((0, 60), (100, 60)): se.default_value = e; se.keyframe_insert("default_value", frame=F(t))
# Rook head (rz = local direction + 30: 30 ahead, 120 left, -150 back, -60 right). The signal and the Hush are ahead-right.
for t, rz_ in ((0, -15), (6.4, -15), (9.2, -5), (13.1, -5), (13.4, -45), (14.2, 30), (18.6, -150), (22.4, 30), (23.2, -15), (26.0, -15)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
for sd in (-1, 1):
    wg = O[f"R_Wing{sd}"]; ks = [(0, 0)]
    ks += [(9.6, 0), (9.75, 1.0), (10.8, 0.9), (11.2, 0)]                       # two green lights
    ks += [(13.3, 0), (13.45, 1.5), (14.0, 1.4), (15.6, 1.4), (15.9, 0)]        # sting + full steam
    ks += [(19.0, 0), (19.3, -0.6), (22.2, -0.6), (22.5, 0)]                    # small under it
    for t, a in sorted(ks): key(wg, "rotation_euler", F(t), math.radians(sd * 12) + sd * a * 0.6, 1)
for f in range(1, END, 12):
    if F(13.2) <= f <= F(13.9) or F(19.0) <= f <= F(22.4): continue
    key(R, "location", f, 0.62 + (0.02 if (f // 12) % 2 else 0.0), 2)
for t, z in ((13.3, 0.62), (13.45, 0.78), (13.7, 0.6), (13.9, 0.62)): key(R, "location", F(t), z, 2)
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
A_LOC, A_LOOK, A_LENS = (-3.4, 1.6, 2.3), (HX0 - 8, HY + 4, 11.0), 22               # money shot: Rook + red signal below, the Hush lit above
cam("Cam_01", 0, A_LOC, A_LOOK, A_LENS, T, world_look=True)
cam("Cam_02", 3.2, (-10, 12, 4), (18, -5, 9), 18)                                     # side wide: we wait at the red signal, the lamps near it die
cam("Cam_03", 6.4, (2.4, -1.9, 1.3), (0.6, 0, 1.35), 30, T)                         # Rook: green means go
cam("Cam_04", 9.2, (-1.6, 1.0, 2.0), "H_Mask", 30, T)                              # over Rook: two green lights come on
cam("Cam_05", 13.2, (-6.0, 4.0, 0.8), "H_Mask", 16, T)                             # low behind-left: it bends down over the engine
cam("Cam_06", 16.0, (80, 12, 4), (50, -4, 8), 20)                                # front: full steam past it, it strides after us
cam("Cam_07", 18.8, (-4.2, 2.2, 0.7), "H_Mask", 14, T)                             # low at the last car: it is over us
cam("Cam_08", 22.4, (2.4, -1.9, 1.3), (0.6, 0, 1.35), 30, T)                        # Rook: the next signal is red too
cam("Cam_09", LOOP, A_LOC, (HX1 - 8, A_LOOK[1], A_LOOK[2]), A_LENS, T, world_look=True)   # = Cam_01 (the loop)
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film25.blend"))
print("film25 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers))
