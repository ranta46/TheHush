# GLOAMRUN 3D Film 31 "Don't Turn Around" (VERTICAL short, 26 s, pattern P3 POV, LOOP) - run INSIDE Blender on hush_lookdev.blend.
# The camera is YOU, a passenger in the open car. Through the white birch woods the Hush walks bent right behind the train.
# Rook faces you: "Don't turn around." It remembers faces - so you only look at Rook. Its green light grows on your back,
# it leans in over you (sting), full steam, it falls behind among the trunks. "...I think it's gone. Look now."
# You turn around -> its face is right there = frame 0 (seamless loop).
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix
OUT = r"C:\Users\81803\TremenFilm\hush\film26"; os.makedirs(OUT, exist_ok=True)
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
FACE = light("T_FaceFill", "SPOT", 60, (1, 0.8, 0.6), (-0.2, -0.5, 2.0), T); FACE.data.spot_size = math.radians(35)
ck = FACE.constraints.new("TRACK_TO"); ck.target = O["R_Head"]; ck.track_axis = "TRACK_NEGATIVE_Z"; ck.up_axis = "UP_Y"          # warm fill on Rook's face (he faces you)
GLOW = light("T_HushGlow", "POINT", 25, (0.3, 1.0, 0.5), (-0.9, 0, 2.0), T)          # its green light on your back
R = O["Rook"]; R.location = (1.5, 0, 0.62); R.rotation_euler = (0, 0, math.radians(-90))   # Rook faces the passenger (-x)
SIGL.location = (1.3, -0.15, 1.65)
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
for n in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n]; key(o, "rotation_euler", 1, 0.0, 0); key(o, "rotation_euler", END, math.radians(-360 * 40), 0); lin(o)
# ---------------- world: the white birch woods (pale trunks in moonlight, dark leaf floor), lamps along the line ----------------
rr = random.Random(3131)
def ss(a, b, v):
    if b < a: return 1.0 - ss(b, a, v)
    u = min(1.0, max(0.0, (v - a) / (b - a))); return u * u * (3 - 2 * u)
def gh(x, y):
    ay = abs(y); z = 0.25 * math.sin(x * 0.06 + y * 0.09) + 0.2 * math.sin(x * 0.15 - y * 0.12 + 1.1) + 0.4 * ss(6, 40, ay)
    z += 6.0 * ss(70, 160, ay) * (0.6 + 0.4 * math.sin(x * 0.02))
    if ay < 2.6: z = max(-0.06, min(z, 0.05))
    return z
GA = O["Ground"]; GA.location = (0, 0, -30.0); GA.scale = (1400, 1000, 1)
floorM = newM("S_LeafFloor", (0.07, 0.05, 0.035), rough=1)
GA.data.materials.clear(); GA.data.materials.append(floorM)
def axis(a, b, step):
    out = []; v = a
    while v <= b + 1e-6: out.append(v); v += step
    return out
xs = axis(-260, -102, 8) + axis(-100, 340, 2.0) + axis(344, 640, 8)
ys = axis(-300, -62, 8) + axis(-60, -8, 2.0) + axis(-7.5, 7.5, 0.5) + axis(8, 60, 2.0) + axis(66, 300, 8)
bm = bmesh.new(); vv = [[bm.verts.new((x, y, gh(x, y))) for y in ys] for x in xs]
for i in range(len(xs) - 1):
    for j in range(len(ys) - 1):
        bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1]))
mk("S_Ground", bm, floorM, smooth=True)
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
birchM = newM("S_Birch", (0.78, 0.77, 0.72), rough=0.85); markM = newM("S_BirchMark", (0.03, 0.03, 0.03), rough=1)
leafM = newM("S_BirchLeaf", (0.55, 0.38, 0.08), rough=1)
CLEAR = [(34, 62, -20, -3)]                                                      # the wide shot's view
bm = bmesh.new(); bmm = bmesh.new(); bml = bmesh.new(); nT = 0
for i in range(1500):
    x = rr.uniform(-110, 330); y = rr.choice((-1, 1)) * (3.6 + rr.expovariate(1 / 14.0))
    if abs(y) > 70 or any(a < x < b and c < y < d for a, b, c, d in CLEAR): continue
    hh = rr.uniform(11, 19); r0 = rr.uniform(0.14, 0.28); z0 = gh(x, y); tx, ty = rr.uniform(-0.05, 0.05), rr.uniform(-0.05, 0.05)
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=r0, radius2=r0 * 0.35, depth=hh)["verts"]
    bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(tx, 3, "X") @ Matrix.Rotation(ty, 3, "Y"), verts=g)
    bmesh.ops.translate(bm, vec=(x, y, z0 + hh / 2 - 0.3), verts=g)
    for k in range(3):                                                           # the black birch marks
        zz = rr.uniform(0.6, hh * 0.6); g = bmesh.ops.create_cube(bmm, size=1.0)["verts"]
        bmesh.ops.scale(bmm, vec=(r0 * 2.05, r0 * 2.05, rr.uniform(0.05, 0.14)), verts=g)
        bmesh.ops.translate(bmm, vec=(x + tx * 0 + ty * zz, y - tx * zz, z0 + zz), verts=g)
    if False:                                       # a few last yellow leaves high up
        g = bmesh.ops.create_icosphere(bml, subdivisions=1, radius=rr.uniform(1.2, 2.2))["verts"]
        bmesh.ops.scale(bml, vec=(1, 1, 0.6), verts=g); bmesh.ops.translate(bml, vec=(x, y, z0 + hh * rr.uniform(0.8, 0.95)), verts=g)
    nT += 1
mk("S_Birches", bm, birchM); mk("S_BirchMarks", bmm, markM); mk("S_BirchLeaves", bml, leafM)
# ---------------- timing ----------------
TK = [(0, 0), (14.0, 84), (15.0, 96), (19.0, 152), (22.0, 185), (26.0, 215)]   # 6 m/s through the woods, full steam, ease
def ip(K, t):
    for (ta, sa), (tb, sb) in zip(K, K[1:]):
        if ta <= t <= tb:
            u = (t - ta) / (tb - ta) if tb > ta else 0; return sa + (sb - sa) * u
    return K[-1][1] if t > K[0][0] else K[0][1]
def tpos(t): return Vector((ip(TK, t), 0, 0))
LOOP = 24.8
HS = 1.6; MZ = 9.0 * HS                                                         # mask height above the Hush origin
# the Hush right behind the train: (t, dx from the train, y, mask height)
HK = [(0, -11, 0, 3.4), (3.0, -11, 0, 3.4), (6.4, -10.5, -1.0, 5.6), (9.4, -10, 0, 4.0), (12.2, -8.5, 0, 3.4),
      (12.6, -6.0, 0, 2.8), (13.9, -6.0, 0, 2.8), (15.0, -9.5, 0, 6.0), (16.5, -18, -1.0, 9.0), (18.0, -30, -1.5, 12.0),
      (19.4, -42, -2.0, 14.4), (20.58, -50, -2.0, 14.4), (20.62, -11, 0, 3.4), (26.0, -11, 0, 3.4)]
def hx(t): return ip([(a, b) for a, b, c, d in HK], t) + ip(TK, t)
RLAMP = []
def lamp(tag, x, y, td, e=55):
    z = gh(x, y); mk("S_Post", cyl(0.06, 0.08, 3.4, 8), postM, (x, y, z + 1.7))
    hm = newM(f"L_{tag}", (1, 0.62, 0.25), emit=8 if td > 0.05 else 0); mk(f"L_{tag}", sph(0.2, 12, 8), hm, (x, y, z + 3.45))
    lo = light(f"L_{tag}L", "POINT", e if td > 0.05 else 0, (1, 0.6, 0.3), (x, y, z + 3.2)); RLAMP.append((hm, lo, td)); return hm, lo
for i, x in enumerate(axis(-36, 300, 14)):                                       # a lamp dies the moment it passes the lamp
    td = next((k / 10 for k in range(0, 261) if hx(k / 10) >= x - 1.0), 999)
    lamp(f"A{i}", x, 3.2 if i % 2 == 0 else -3.2, td)
# the moon low behind the Hush (behind you), cold rim from it
EL = math.radians(14.0); AZ = math.radians(195)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.05, 0.065, 0.14, 1)
MK = O["MoonKey"]; MK.data.energy = 2.6; MK.data.color = (0.75, 0.82, 1.0); MK.rotation_euler = (0, EL - math.pi / 2, AZ + math.pi)
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass
# ---------------- the Hush ----------------
H = O["Hush"]; H.scale = (HS, HS, HS)
mask_spot = light("T_MaskLight", "SPOT", 700, (0.7, 0.85, 1.0), (0, 0, 0)); mask_spot.data.spot_size = math.radians(22)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
mask_spot.parent = H; mask_spot.location = (1.2, -5.0, 8.4)
rim = light("T_HushRim", "SPOT", 6000, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40)
c = rim.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
rim.parent = H; rim.location = (-6, 10, 9)
# ---------------- animation ----------------
HT = empty("V_HushLook")
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = tpos(t)
    key(T, "location", f, p); key(HT, "location", f, p + Vector((2.0, 0, 0)))
lin(T); lin(HT)
def fade(mat, lt, td):
    s = mat.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e1 = s.default_value
    for t, e in ((0, e1), (td - 0.01, e1), (td + 0.15, 0)): s.default_value = e; s.keyframe_insert("default_value", frame=F(max(t, 0)))
    e0 = lt.data.energy
    for t, e in ((0, e0), (td - 0.01, e0), (td + 0.15, 0)): lt.data.energy = e; lt.data.keyframe_insert("energy", frame=F(max(t, 0)))
for hm, lt, td in RLAMP:
    if 0.05 < td < 150: fade(hm, lt, td)
for f in list(range(1, END + 1, 6)) + [F(20.58), F(20.62)]:
    t = (f - 1) / FPS; x = hx(t); y = ip([(a, c_) for a, b, c_, d in HK], t); mz = ip([(a, d) for a, b, c_, d in HK], t)
    key(H, "location", f, Vector((x, y, mz - MZ))); key(H, "scale", f, Vector((HS, HS, HS)))
lin(H)
d1 = H.constraints.new("LOCKED_TRACK"); d1.target = HT; d1.track_axis = "TRACK_NEGATIVE_Y"; d1.lock_axis = "LOCK_Z"
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
gk = [(0, 60), (9.4, 60), (11.5, 110), (12.5, 160), (14.0, 160), (15.0, 90), (20.5, 90), (20.6, 60), (26.0, 60)]
for t, e in gk: gm.default_value = e; gm.keyframe_insert("default_value", frame=F(t))
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, e in ((0, 60), (100, 60)): se.default_value = e; se.keyframe_insert("default_value", frame=F(t))
for t, e in ((0, 25), (9.4, 25), (11.5, 500), (12.6, 900), (13.9, 900), (15.5, 60), (18.0, 0), (23.6, 0), (24.6, 25), (26.0, 25)):
    GLOW.data.energy = e; GLOW.data.keyframe_insert("energy", frame=F(t))
# Rook: faces you all film (head 0 = toward you). Small looks past your shoulder at it, then back to you.
for t, rz_ in ((0, 0), (3.0, 0), (5.9, 0), (6.2, 18), (6.9, 18), (7.2, 0), (9.4, 0), (11.0, -14), (12.4, -14), (12.6, 0),
               (14.0, 0), (17.4, 0), (20.6, 0), (22.2, 0), (22.6, 12), (26.0, 12)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
for t, rx_ in ((0, 0), (9.4, 0), (10.0, -8), (12.4, -8), (12.6, 6), (14.0, 0), (26.0, 0)):
    key(HP, "rotation_euler", F(t), math.radians(rx_), 0)
for sd in (-1, 1):
    wg = O[f"R_Wing{sd}"]; ks = [(0, 0)]
    ks += [(3.3, 0), (3.5, 0.5), (5.6, 0.5), (5.9, 0)]                         # look at me
    ks += [(12.5, 0), (12.65, 1.5), (13.6, 1.3), (14.2, 1.0), (16.6, 1.0), (17.0, 0)]   # sting + hold the bar
    ks += [(9.6, 0), (9.9, -0.6), (12.3, -0.6)]
    ks += [(21.0, 0), (21.3, 0.4), (23.0, 0.4), (23.3, 0)]
    for t, a in sorted(ks): key(wg, "rotation_euler", F(t), math.radians(sd * 12) + sd * a * 0.6, 1)
for f in range(1, END, 12):
    if F(12.5) <= f <= F(13.2): continue
    key(R, "location", f, 0.62 + (0.02 if (f // 12) % 2 else 0.0), 2)
for t, z in ((12.5, 0.62), (12.65, 0.8), (12.9, 0.6), (13.2, 0.62)): key(R, "location", F(t), z, 2)
# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None, world_look=False, free=False):
    if parent is None and not free: loc = (loc[0], loc[1], max(loc[2], gh(loc[0], loc[1]) + 2.0))
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.05; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc
    if parent: c.parent = parent
    if look is None: m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
    if isinstance(look, str): tgt = O[look]
    else:
        tgt = bpy.data.objects.new(name + "_T", None); sc.collection.objects.link(tgt); tgt.location = look; tgt.name = "Cam_T_" + name
        if parent and not world_look: tgt.parent = parent
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
EYE = (-0.4, 0.0, 1.05); ROOKF = (1.5, 0, 1.3)
cam("Cam_01", 0, EYE, "H_Mask", 28, T)                                            # YOU look back: its face right behind the car
cam("Cam_02", 3.0, EYE, ROOKF, 20, T)                                             # you look at Rook: look at me
cam("Cam_03", 6.4, (9.0, -2.6, 2.4), (-4.0, 0, 2.6), 24, T)                             # from ahead: the train in front, it walks bent right behind us in the birches
cam("Cam_04", 9.4, (-0.3, 0.05, 1.1), (1.5, 0, 1.5), 28, T)                    # Rook close: its green light on your back
cam("Cam_05", 12.4, (3.4, -2.4, 0.7), "H_Mask", 18, T)                             # low outside: it leans in right over your seat (sting)
cam("Cam_06", 14.0, (-0.45, 0.0, 1.2), (2.5, 0, 1.4), 18, T)                       # you: Rook, the engine, trunks flying by
cam("Cam_07", 17.4, (2.6, 2.4, 2.6), "H_Mask", 26, T)                              # from the front: it falls back among the trunks
cam("Cam_08", 20.6, EYE, ROOKF, 22, T)                                            # Rook: I think it's gone. Look now.
C9 = cam("Cam_09", 23.6, EYE, None, 28, T)                                        # you turn around (over the left shoulder)
cam("Cam_10", LOOP, EYE, "H_Mask", 28, T)                                         # = Cam_01 (the loop)
sc.frame_set(F(23.6)); eye0 = T.matrix_world @ Vector(EYE); e0 = ((T.matrix_world @ Vector(ROOKF)) - eye0).to_track_quat("-Z", "Y").to_euler()
sc.frame_set(F(LOOP)); eye1 = T.matrix_world @ Vector(EYE); e1 = (O["H_Mask"].matrix_world.translation - eye1).to_track_quat("-Z", "Y").to_euler()
while e0.z > 0: e0.z -= 2 * math.pi
while e0.z < -math.pi: e0.z += 2 * math.pi                                     # about -90 (ahead)
while e1.z < 0: e1.z += 2 * math.pi                                            # about +90 (behind), turning through +y (left)
C9.rotation_euler = e0; C9.keyframe_insert("rotation_euler", frame=F(23.6)); C9.keyframe_insert("rotation_euler", frame=F(23.75))
C9.rotation_euler = e1; C9.keyframe_insert("rotation_euler", frame=F(LOOP) - 1)
sc.camera = O["Cam_01"]; sc.frame_set(1)
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film26.blend"))
print("film26 built", len(sc.collection.all_objects), "objects; trees", nT, "; markers", len(sc.timeline_markers), "; e0", tuple(round(math.degrees(a)) for a in e0), "e1", tuple(round(math.degrees(a)) for a in e1))
