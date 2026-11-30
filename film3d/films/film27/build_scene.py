# GLOAMRUN 3D Film 32 "The Stone Field" (VERTICAL short, 26 s, pattern P2 SPOT IT, LOOP) - run INSIDE Blender on hush_lookdev.blend.
# Frame 0: the Hush's lit mask among pale egg-shaped stones ("One stone has a face. Find it."). Its eyes go dark: it is one more stone.
# The train creeps past the stone field ("Can you find it?") - Rook: look for the finger (stones have no fingers) -> its eyes open,
# it STANDS UP out of the stones (sting) -> full steam, it strides after us -> it sinks back into the stones ahead -> cut to the same
# close-up as frame 0 in the next stone field = seamless loop.
import bpy, bmesh, math, random, os
from mathutils import Vector
OUT = r"C:\Users\81803\TremenFilm\hush\film27"; os.makedirs(OUT, exist_ok=True)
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
# ---------------- world: the stone field - a moor full of pale, upright, egg-shaped stones (the size of its mask) ----------------
from mathutils import Matrix
rr = random.Random(3232)
def ss(a, b, v):
    if b < a: return 1.0 - ss(b, a, v)
    u = min(1.0, max(0.0, (v - a) / (b - a))); return u * u * (3 - 2 * u)
def gh(x, y):                                                     # near the line the ground depends on y only (field A and B look the same)
    ay = abs(y); z = 0.3 * math.sin(y * 0.21 + 0.7) * ss(3, 10, ay)
    z += 16.0 * ss(-80, -200, y)                                     # a long low ridge behind the stone field
    if y > 0: z += 8.0 * ss(50, 180, y) * (0.6 + 0.4 * math.sin(x * 0.015))
    if ay < 2.6: z = max(-0.06, min(z, 0.05))
    return z
GA = O["Ground"]; GA.location = (0, 0, -30.0); GA.scale = (1400, 1000, 1)
grassM = newM("S_Moor", (0.06, 0.065, 0.05), rough=1)
GA.data.materials.clear(); GA.data.materials.append(grassM)
def axis(a, b, step):
    out = []; v = a
    while v <= b + 1e-6: out.append(v); v += step
    return out
xs = axis(-300, -82, 8) + axis(-80, 340, 2.5) + axis(344, 700, 8)
ys = axis(-400, -72, 8) + axis(-70, -8, 2.0) + axis(-7.5, 7.5, 0.5) + axis(8, 60, 2.5) + axis(66, 320, 8)
bm = bmesh.new(); vv = [[bm.verts.new((x, y, gh(x, y))) for y in ys] for x in xs]
for i in range(len(xs) - 1):
    for j in range(len(ys) - 1):
        bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1]))
GO = mk("S_Ground", bm, grassM, smooth=True)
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
stoneM = newM("S_PaleStone", (0.62, 0.62, 0.58), rough=0.85)
HXA, HXB, HY = 60.0, 262.0, -14.0                                   # where it hides (field A), and again at the loop (field B)
def field(tag, cx, seed):
    r = random.Random(seed); bm = bmesh.new(); n = 0
    spots = [(cx - 2.5, HY + 1.2, 1.1, 1.35), (cx + 2.6, HY + 0.9, 1.15, 1.3)]   # two stones beside its face (the close-up)
    tries = 0
    while len(spots) < 95 and tries < 4000:
        tries += 1
        x = cx + r.uniform(-24, 30); y = r.uniform(-40, -5.5); rad = r.uniform(0.9, 1.7); hf = r.uniform(1.1, 1.6)
        if abs(x - cx) < 3.2 and -17.5 < y < -10.5: continue            # its own place
        if abs(x - cx) < 2.6 and y > -10.5: continue
        if HXA - 16 < x < HXA - 6 and y > -9.0 and cx == HXA: continue          # the reveal camera                     # the close-up camera
        if any((x - a) ** 2 + (y - b) ** 2 < (rad + c + 0.3) ** 2 for a, b, c, d in spots): continue
        spots.append((x, y, rad, hf))
    for x, y, rad, hf in spots:
        g = bmesh.ops.create_uvsphere(bm, u_segments=14, v_segments=10, radius=1.0)["verts"]
        bmesh.ops.scale(bm, vec=(rad * 0.85, rad * 0.7, rad * hf), verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(r.uniform(-0.12, 0.12), 3, "X") @ Matrix.Rotation(math.atan2(-y, cx - x) * 0 + r.uniform(-0.5, 0.5), 3, "Z"), verts=g)
        bmesh.ops.translate(bm, vec=(x, y, gh(x, y) + rad * hf * 0.78), verts=g); n += 1
    o = mk(tag, bm, stoneM, smooth=True); return n
nS = field("S_FieldA", HXA, 77) + field("S_FieldB", HXB, 77)
RLAMP = []
def lamp(tag, x, y, td, e=55):
    z = gh(x, y); mk("S_Post", cyl(0.06, 0.08, 3.4, 8), postM, (x, y, z + 1.7))
    hm = newM(f"L_{tag}", (1, 0.62, 0.25), emit=8 if td > 0.05 else 0); mk(f"L_{tag}", sph(0.2, 12, 8), hm, (x, y, z + 3.45))
    lo = light(f"L_{tag}L", "POINT", e if td > 0.05 else 0, (1, 0.6, 0.3), (x, y, z + 3.2)); RLAMP.append((hm, lo, td)); return hm, lo
# ---------------- timing ----------------
TK = [(0, 0), (15.6, 47), (16.6, 54), (24.0, 200), (26.0, 212)]        # creep (3 m/s, quiet), full steam, ease
def ip(K, t):
    for (ta, sa), (tb, sb) in zip(K, K[1:]):
        if ta <= t <= tb:
            u = (t - ta) / (tb - ta) if tb > ta else 0; return sa + (sb - sa) * u
    return K[-1][1] if t > K[0][0] else K[0][1]
def tpos(t): return Vector((ip(TK, t), 0, 0))
LOOP = 24.8
HS = 1.2; MZ = 9.0 * HS; HIDE = 2.4 - MZ                             # hidden: only the mask (and the finger) above the ground, 2.4 m up
HP_ = [(0, HXA, HY, HIDE), (15.9, HXA, HY, HIDE), (17.4, HXA + 2, HY + 2, 0.0), (19.0, ip(TK, 19.0) - 12, -8, 0.0),
       (21.6, ip(TK, 21.6) - 25, -10, 0.0), (22.3, ip(TK, 21.6) - 27, -12, -40), (22.35, HXB, HY, -40), (24.6, HXB, HY, HIDE), (26.0, HXB, HY, HIDE)]
def hxt(t): return ip([(a, b) for a, b, c, d in HP_], t)
# lamps: by the stone field they are already dead; behind us they live; ahead they die when it passes
for i, x in enumerate(axis(-40, 240, 14)):
    if x < 30: td = 999
    elif x <= 110: td = 0
    else: td = next((k / 10 for k in range(159, 222) if hxt(k / 10) >= x - 1.0), 999)
    lamp(f"A{i}", x, 3.2, td)
# the moon low behind the field (seen in the wide shot, not in the close-up), cold key from it
EL = math.radians(15.0); AZ = math.radians(-48)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(36, 36, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((60 + 900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.05, 0.065, 0.14, 1)
MK = O["MoonKey"]; MK.data.energy = 3.0; MK.data.color = (0.75, 0.82, 1.0); MK.rotation_euler = (0, EL - math.pi / 2, AZ)
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass
FIREM = newM("T_FireM", (1, 0.35, 0.08), emit=12)
mk("T_Fire", box(), FIREM, (2.45, 0, 0.55), scl=(0.06, 0.5, 0.3), parent=T)
FIRE = light("T_FireGlow", "POINT", 25, (1, 0.45, 0.15), (2.2, 0, 0.7), T)
# ---------------- the Hush ----------------
H = O["Hush"]; H.scale = (HS, HS, HS)
mask_spot = light("T_MaskLight", "SPOT", 500, (0.7, 0.85, 1.0), (0, 0, 0)); mask_spot.data.spot_size = math.radians(20)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
mask_spot.parent = H; mask_spot.location = (1.0, -4.5, 9.6)
rim = light("T_HushRim", "SPOT", 3000, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40)
c = rim.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
rim.parent = H; rim.location = (-5, 8, 11)
for t, e in ((0, 500), (2.5, 500), (2.7, 110), (15.6, 110), (15.8, 650), (24.5, 650), (24.6, 500), (26.0, 500)):
    mask_spot.data.energy = e; mask_spot.data.keyframe_insert("energy", frame=F(t))
for t, e in ((0, 3000), (2.5, 3000), (2.7, 700), (15.6, 700), (15.8, 3000), (26.0, 3000)):
    rim.data.energy = e; rim.data.keyframe_insert("energy", frame=F(t))
# ---------------- animation ----------------
HT = empty("V_HushLook"); hv = None
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = tpos(t)
    key(T, "location", f, p)
    if t < 15.9: want = Vector((HXA, 0, 0))
    elif t < 22.3: want = p + Vector((4, 0, 0))
    else: want = Vector((HXB, 0, 0))
    hv = Vector(want) if (hv is None or t < 15.9 or t >= 22.3) else hv + (Vector(want) - hv) * 0.3
    key(HT, "location", f, hv)
lin(T); lin(HT)
for hm, lt, td in RLAMP:
    if td > 150 or td <= 0.05: continue
    s = hm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for t, e in ((0, 8), (td - 0.01, 8), (td + 0.15, 0)): s.default_value = e; s.keyframe_insert("default_value", frame=F(max(t, 0)))
    e0 = lt.data.energy
    for t, e in ((0, e0), (td - 0.01, e0), (td + 0.15, 0)): lt.data.energy = e; lt.data.keyframe_insert("energy", frame=F(max(t, 0)))
for t, x, y, dz in HP_:
    key(H, "location", F(t), Vector((x, y, gh(x, y) + dz))); key(H, "scale", F(t), Vector((HS, HS, HS)))
d1 = H.constraints.new("LOCKED_TRACK"); d1.target = HT; d1.track_axis = "TRACK_NEGATIVE_Y"; d1.lock_axis = "LOCK_Z"
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
gk = [(0, 70), (2.5, 70), (2.7, 0), (15.7, 0), (15.85, 190), (21.6, 190), (22.2, 0), (24.5, 0), (24.6, 70), (26.0, 70)]
for t, e in gk: gm.default_value = e; gm.keyframe_insert("default_value", frame=F(t))
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, e in ((0, 60), (100, 60)): se.default_value = e; se.keyframe_insert("default_value", frame=F(t))
# Rook head (rz = local direction + 30: 30 ahead, 120 left, -150 back, -60 right). The stone field is on the right (-y).
for t, rz_ in ((0, -60), (8.0, -60), (9.0, -75), (13.6, -75), (14.6, -50), (15.7, -50), (16.2, 30), (21.6, 30), (22.4, -110), (26.0, -110)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
for t, rx_ in ((0, 0), (13.6, 0), (14.0, 8), (15.6, 8), (15.8, -6), (16.4, 0), (26.0, 0)):
    key(HP, "rotation_euler", F(t), math.radians(rx_), 0)
for sd in (-1, 1):
    wg = O[f"R_Wing{sd}"]; ks = [(0, 0)]
    ks += [(3.0, 0), (3.2, -0.5), (6.0, -0.5), (6.3, 0)]                    # wings in, quiet
    ks += [(15.7, 0), (15.85, 1.5), (17.0, 1.3), (17.4, 1.0), (20.8, 1.0), (21.2, 0)]   # flinch, full steam, hold the bar
    for t, a in sorted(ks): key(wg, "rotation_euler", F(t), math.radians(sd * 12) + sd * a * 0.6, 1)
for f in range(1, END, 12):
    if F(15.6) <= f <= F(16.2): continue
    key(R, "location", f, 0.62 + (0.02 if (f // 12) % 2 else 0.0), 2)
for t, z in ((15.6, 0.62), (15.85, 0.78), (16.0, 0.6), (16.2, 0.62)): key(R, "location", F(t), z, 2)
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
def closeup(cx):                                                     # the money shot: its lit mask, low and close, stones on both sides
    return (cx + 0.5, HY + 7.5, gh(cx, HY + 7.5) + 1.7), (cx, HY, gh(cx, HY) + 2.5)
RK_LOC, RK_LOOK = (2.4, -1.9, 1.3), (0.6, 0, 1.35)
a, b = closeup(HXA); cam("Cam_01", 0, a, b, 30, free=True)                    # its face among the stones (frame 0)
cam("Cam_02", 2.6, RK_LOC, RK_LOOK, 30, T)                                    # Rook peers at the field: slow now
cam("Cam_03", 4.4, (HXA - 24, 8.0, 9.0), (HXA + 3, -17, 0.5), 26)             # WIDE: the stone field (Can you find it?)
C4 = cam("Cam_04", 10.0, (HXA - 14, -1.0, 5.5), (HXA + 1, -15, 2.0), 30)     # slow push along the stones: look for the finger
C4.keyframe_insert("location", frame=F(10.0)); C4.location = (HXA - 8, -2.0, 4.6); C4.keyframe_insert("location", frame=F(13.6)); lin(C4)
cam("Cam_05", 13.6, (2.0, -1.6, 1.25), (0.6, 0, 1.4), 34, T)                 # Rook close: he sees it (silence, heartbeat)
cam("Cam_06", 15.6, (HXA - 11, -2.0, 2.6), "H_Mask", 20)                     # its eyes open, it STANDS UP out of the stones (sting)
cam("Cam_07", 18.0, (-4.0, 2.2, 0.8), "H_Mask", 14, T)                        # low at the last car: it strides after us
cam("Cam_08", 21.6, RK_LOC, RK_LOOK, 30, T)                                   # Rook: gone. back in the stones.
a, b = closeup(HXB); cam("Cam_09", LOOP, a, b, 30, free=True)                 # = Cam_01 (the loop)
sc.camera = O["Cam_01"]; sc.frame_set(1)
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film27.blend"))
print("film27 built", len(sc.collection.all_objects), "objects; stones", nS, "; markers", len(sc.timeline_markers))
