# GLOAMRUN 3D Film 36 "The Stone Arches" (VERTICAL short, 26 s, pattern P5 CLOSE CALL + COUNTDOWN task, LOOP) - run INSIDE Blender on hush_lookdev.blend.
# Frame 0: under an old stone arch, its lit face bends down just outside and looks in; Rook: "...Under the stones. Don't look up."
# The line runs under a long ruined stone arcade on the moor; the Hush walks beside it and bends into every gap, but it can't reach
# under the stone (Rook's move: stay under the stones, run the gaps). The last gap is long: "One long gap. Full steam!" Its face comes
# down over the train while Rook counts "Three... two..." - "...One!" = the train shoots into the hill tunnel, its mask stops at the
# stone lip (sting). Rook turns to us: "You were brave. Ride again tomorrow?" -> cut back to shot 1 (loop).
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film31"; os.makedirs(OUT, exist_ok=True)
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
for o in list(bpy.data.objects):
    if o.name.startswith("Rail"): o.hide_render = True; o.hide_viewport = True
# ---------------- world: night moor, a long ruined stone arcade over the line, a long gap, then a hill tunnel ----------------
rr = random.Random(3636)
def ss(a, b, v):
    if b < a: return 1.0 - ss(b, a, v)
    u = min(1.0, max(0.0, (v - a) / (b - a))); return u * u * (3 - 2 * u)
TX0, TX1, TR = 100.0, 150.0, 3.0                                               # tunnel: portal x, inner end x, inner radius
def gh(x, y):
    ay = abs(y); n = 0.2 + 0.25 * math.sin(x * 0.07 + y * 0.05) + 0.15 * math.sin(x * 0.17 - y * 0.11 + 1.3)
    n *= ss(2.0, 7.0, ay)                                                    # flat bed for the line
    m = 16.0 * ss(TX0 - 14, TX0 + 2, x) * (0.8 + 0.2 * math.sin(y * 0.05 + x * 0.03)) * ss(-160, -60, -abs(y) * 0.8 - 20)
    m += 9.0 * ss(TX0, TX0 + 60, x) * math.exp(-(y / 70.0) ** 2)
    if x < TX1: m *= ss(5.0, 7.5, ay)                                       # corridor for the tunnel (roofed by blocks)
    z = n + max(m, 0)
    z += 6.0 * ss(140, 320, abs(x - 20) * 0.8 + ay) * (0.6 + 0.4 * math.sin(x * 0.02 + y * 0.03))   # far hills
    return z
GA = O["Ground"]; GA.location = (0, 0, -60.0); GA.scale = (1400, 1000, 1)
rockM = newM("S_Rock", (0.075, 0.075, 0.085), rough=1)
stoneM = newM("S_ArchStone", (0.2, 0.19, 0.17), rough=0.95)                  # paler old stone so the arches read at night
grassM = newM("S_Moor", (0.06, 0.07, 0.055), rough=1)
GA.data.materials.clear(); GA.data.materials.append(grassM)
def axis(a, b, step):
    out = []; v = a
    while v <= b + 1e-6: out.append(v); v += step
    return out
xs = axis(-460, -182, 8) + axis(-180, -42, 2.0) + axis(-41, 160, 1.0) + axis(162, 240, 2.0) + axis(246, 560, 8)
ys = axis(-500, -102, 8) + axis(-100, -16, 2.0) + axis(-15.5, 15.5, 0.5) + axis(16, 100, 2.0) + axis(106, 500, 8)
bm = bmesh.new(); vv = [[bm.verts.new((x, y, gh(x, y))) for y in ys] for x in xs]
for i in range(len(xs) - 1):
    for j in range(len(ys) - 1):
        bm.faces.new((vv[i][j], vv[i + 1][j], vv[i + 1][j + 1], vv[i][j + 1]))
GO = mk("S_Ground", bm, grassM, smooth=True); GO.data.materials.append(rockM)
for p in GO.data.polygons:
    if p.center.z > 2.5 and p.center.x > TX0 - 16: p.material_index = 1
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rot in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        if isinstance(rot, tuple):
            bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[0], 3, "X") @ Matrix.Rotation(rot[1], 3, "Z"), verts=g)
        else:
            bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot, 3, "Y"), verts=g)
        bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)
# arcade: pillars every 5 m on both sides, small arches between them along the line, a stone deck on top. Gap 1 (one bay fallen) and
# the long gap (arcade ends at x=20, nothing but stumps until the tunnel at x=100).
PY, PH, DZ = 3.0, 2.6, 3.7                                                    # pillar y, pillar height, deck bottom
PX = [x for x in axis(-140, 20, 5.0) if x not in (-20.0,)]                    # gap 1 = -25..-15
GAP1 = (-25.0, -15.0)
items = []; arch = []
for x in PX:
    for sd in (-1, 1):
        items.append(((x, sd * PY, PH / 2), (1.0 + rr.uniform(-0.05, 0.1), 1.0, PH), 0))
for xa, xb in zip(PX, PX[1:]):
    if xb - xa > 5.5: continue
    xc = (xa + xb) / 2
    for sd in (-1, 1):
        for k in range(1, 8):                                                   # arch stones on a half circle (radius 2.0) between the pillars
            th = math.pi * k / 8; r = 2.05
            arch.append(((xc + r * math.cos(th), sd * PY, PH + 0.1 + r * math.sin(th) * 0.55), (0.55, 1.0, 0.5), -th + math.pi / 2))
    if rr.random() < 0.88:                                                      # deck slab (a few missing stones)
        items.append(((xc, 0, DZ + 0.4), (5.05, 2 * PY + 1.2, 0.8), 0))
        for sd in (-1, 1): items.append(((xc, sd * (PY + 0.55), DZ + 0.95), (5.0, 0.35, 0.3), 0))
    else:
        for sd in (-1, 1): items.append(((xc, sd * (PY - 0.6), DZ + 0.4), (5.05, 2.4, 0.8), 0))
for sd in (-1, 1):                                                              # spandrel band on each side
    for xa, xb in zip(PX, PX[1:]):
        if xb - xa > 5.5: continue
        items.append((((xa + xb) / 2, sd * PY, (PH + DZ) / 2 + 0.25), (5.0, 0.9, DZ - PH - 0.3), 0))
for i in range(30):                                                             # fallen stones in the gaps
    xa = rr.choice([rr.uniform(*GAP1), rr.uniform(22, 92)]); sd = rr.choice((-1, 1)); s = rr.uniform(0.5, 1.3)
    items.append(((xa, sd * rr.uniform(2.6, 7.0), s * 0.3), (s * 1.4, s, s * 0.7), (rr.uniform(-0.3, 0.3), rr.uniform(0, 3))))
for x in (34, 52, 71, 88):                                                      # broken stumps in the long gap (scale)
    for sd in (-1, 1):
        if rr.random() < 0.7: items.append(((x + rr.uniform(-1, 1), sd * PY, 0.6), (1.0, 1.0, rr.uniform(0.6, 1.8)), 0))
pboxes("S_Arcade", stoneM, items); pboxes("S_ArcadeArch", stoneM, arch)
# tunnel portal + tube of rock blocks
items = []; NS = 14
for xa in axis(TX0, TX1, 3.0):
    for k in range(NS + 1):
        th = math.pi * k / NS; r = TR + 0.9 + rr.uniform(-0.15, 0.15)
        items.append(((xa + rr.uniform(-0.2, 0.2), r * math.cos(th), r * math.sin(th)), (3.2, 1.8, 2 * (TR + 0.9) * math.sin(math.pi / NS / 2) + 0.5), (th, 0)))
items.append((((TX0 + TX1) / 2 + 1, 0, TR + 4.5), (TX1 - TX0 + 4, 12, 6), 0))      # fill above the tube
items.append(((TX1 + 1.5, 0, 3), (2, 10, 7), 0))                                 # end wall inside
pboxes("S_Tunnel", rockM, items)
items = []
for k in range(NS + 1):                                                          # stone portal ring (pale, so the lip reads)
    th = math.pi * k / NS; r = TR + 0.55
    items.append(((TX0 - 0.6, r * math.cos(th), r * math.sin(th)), (1.0, 1.1, 1.2), (th, 0)))
items += [((TX0 - 0.2, -(TR + 7.5), 7), (1.4, 12, 14), 0), ((TX0 - 0.2, TR + 7.5, 7), (1.4, 12, 14), 0), ((TX0 - 0.2, 0, TR + 6.5), (1.4, 6, 9), 0)]
pboxes("S_Portal", stoneM, items)
railM = newM("S_RailM", (0.2, 0.2, 0.22), rough=0.4, metal=0.8); tie = newM("S_Tie", (0.05, 0.04, 0.035), rough=1)
X0, X1 = -300.0, TX1 - 2.0
pboxes("S_Rails", railM, [(((X0 + X1) / 2, sd * 0.53, 0.03), (X1 - X0, 0.08, 0.06), 0) for sd in (-1, 1)])
pboxes("S_Ties", tie, [((x, 0, -0.02), (0.25, 1.4, 0.06), 0) for x in axis(X0, X1, 2.0)])
for i in range(80):                                                             # dark stones and heather on the moor
    x = rr.uniform(-220, 95); y = rr.choice((-1, 1)) * rr.uniform(9, 70); s = rr.uniform(0.3, 1.4)
    mk("S_Stone", sph(s, 8, 6), rockM, (x, y, gh(x, y) + s * 0.2), (0, 0, rr.uniform(0, 3)), (1.3, 1, 0.6))
def light(name, typ, energy, col, loc, parent=None, size=1.0, shadow=False):
    d = bpy.data.lights.new(name, typ); d.energy = energy; d.color = col
    if typ == "AREA": d.size = size
    if typ == "SPOT": d.spot_size = math.radians(55)
    try: d.use_shadow = shadow
    except Exception: pass
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc; o.parent = parent; return o
# ---------------- train group ----------------
T = empty("Train")
for n in ("Car", "CarTrim", "Cab", "CabWin", "Boiler", "Stack", "Lamp", "Rook") + tuple(o.name for o in sc.collection.all_objects if o.name.startswith("Wheel")):
    o = O[n]; o.parent = T
HL = light("T_HeadBeam", "SPOT", 1100, (1, 0.85, 0.6), (5.1, 0, 0.9), T); HL.rotation_euler = (0, math.radians(90 + 6), 0)
O["Fill"].parent = T; O["Fill"].location = (1.6, -2.4, 2.4); O["Fill"].data.energy = 45
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (0.7, -0.5, 1.7), T)
OURS = light("T_OurLamp", "POINT", 70, (1, 0.75, 0.4), (5.3, 0, 1.0), T)
R = O["Rook"]; R.location = (0.6, 0, 0.62); R.rotation_euler = (0, 0, math.radians(58))
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
for n in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n]; key(o, "rotation_euler", 1, 0.0, 0); key(o, "rotation_euler", END, math.radians(-360 * 40), 0); lin(o)
FIREM = newM("T_FireM", (1, 0.35, 0.08), emit=12)
mk("T_Fire", box(), FIREM, (2.45, 0, 0.55), scl=(0.06, 0.5, 0.3), parent=T)
FIRE = light("T_FireGlow", "POINT", 25, (1, 0.45, 0.15), (2.2, 0, 0.7), T)
# ---------------- sky / moon ----------------
EL = math.radians(24.0); AZ = math.radians(118)                                  # moon high on the left (+y side, behind the Hush): rim on it
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.07, 0.09, 0.19, 1)
MK = O["MoonKey"]; MK.data.energy = 3.6; MK.data.color = (0.75, 0.82, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass
# ---------------- timing: train x (Rook at x+0.6, loco front x+5.5) ----------------
TK = [(0, -88.0), (12.0, 14.0), (19.0, 94.5), (21.5, 116.0), (23.4, 128.0), (26.0, 132.0)]
def tx(t):
    for (ta, xa), (tb, xb) in zip(TK, TK[1:]):
        if ta <= t <= tb: return xa + (xb - xa) * (t - ta) / (tb - ta)
    return TK[-1][1] if t > TK[0][0] else TK[0][1]
# ---------------- the Hush (approved model; only its place / lean / eye glow are animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw):
    R3 = Euler((math.radians(lean), 0, math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
P0 = (base_for((24.3, -0.5, 4.9), 52, -62), 52, -62)                            # shot 1 / loop pose: it stands on the line ahead and bends to look in under the last arch
# keys: t, base (x, y, z) or "P0", lean deg, yaw deg
HK = [(0, "P0"), (2.99, "P0"),
      (3.0, (-58, 13, 0), 6, 0), (6.4, (-30, 12.5, 0), 14, 0),
      (7.4, (-21.5, 11.6, -1.0), 47, -6), (8.5, (-20.5, 11.4, -2.0), 54, -2), (9.6, (-14, 12, -0.8), 22, 0),
      (12.6, (10, 12, 0), 10, 0), (15.0, (44, 11, -0.5), 26, 10), (18.4, (82, 10, -2.0), 50, 24),
      (19.0, (87.5, 9.5, -3.0), 58, 28), (19.7, (91.5, 9.3, -3.2), 60, 40), (25.59, (91.5, 9.3, -3.2), 60, 40),
      (25.6, "P0"), (26.0, "P0")]
def hpose(t):
    ks = [(k[0], P0) if k[1] == "P0" else (k[0], (Vector(k[1]), k[2], k[3])) for k in HK]
    for (ta, a), (tb, b) in zip(ks, ks[1:]):
        if ta <= t <= tb:
            u = (t - ta) / (tb - ta) if tb > ta else 0; u = u * u * (3 - 2 * u)
            return a[0].lerp(b[0], u), a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u
    return ks[-1][1]
for f in range(1, END + 1):
    t = (f - 1) / FPS
    key(T, "location", f, Vector((tx(t), 0, 0)))
    b, ln, yw = hpose(t)
    if t < 3.0 or t >= 25.6: b = b + Vector((0, 0, -0.25 * math.sin(t * 1.4)))   # it breathes down at us
    key(H, "location", f, b); key(H, "rotation_euler", f, Euler((math.radians(ln), 0, math.radians(yw)), "XYZ"))
lin(T); lin(H)
mask_spot = light("T_MaskLight", "SPOT", 2400, (0.7, 0.85, 1.0), (0, 0, 0)); mask_spot.data.spot_size = math.radians(24)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = mask_spot.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
mask_spot.location = (-6.0, -12.0, -3.0)                                           # offset from the mask: low, in front (a cold moon-glow on the face)
rim = light("T_HushRim", "SPOT", 2600, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40)
c = rim.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = rim.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
rim.location = (4.0, 9.0, 8.0)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]
greenL.location = Vector((0, -1.6, -0.2))
def keyE(lt, ks):
    for t, e in ks: lt.data.energy = e; lt.data.keyframe_insert("energy", frame=F(t))
keyE(greenL, [(0, 160), (18.6, 160), (19.0, 420), (20.5, 220), (26, 160)])
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, k in ((0, 14), (18.8, 14), (19.0, 26), (20.6, 16), (26, 14)): gm.default_value = k; gm.keyframe_insert("default_value", frame=F(t))
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, e in ((0, 60), (14.6, 60), (15.0, 80), (100, 80)): se.default_value = e; se.keyframe_insert("default_value", frame=F(t))
keyE(SIGL, [(0, 4), (14.6, 4), (15.0, 6), (26, 6)])
keyE(FIRE, [(0, 25), (12.0, 25), (12.3, 45), (26, 45)])                           # full steam
tun_fill = light("L_TunnelGlow", "POINT", 60, (1, 0.7, 0.4), (120, 0, 2.4))
# Rook head (30 ahead, 120 left/Hush side, -150 back, -60 right).
for t, rz_ in ((0, 30), (3.2, 30), (4.2, 110), (5.6, 30), (9.6, 30), (10.4, 30), (12.0, 30), (15.0, 30), (15.6, 150), (16.6, 150),
               (17.2, 30), (18.4, 30), (19.0, 30), (21.0, 30), (23.4, -16), (26.0, -16)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
for sd in (-1, 1):
    wg = O[f"R_Wing{sd}"]; ks = [(0, 0)]
    ks += [(3.4, 0), (3.6, 0.6), (5.4, 0.6), (5.7, 0)]                          # stay under it
    ks += [(10.0, 0), (10.2, 1.1), (11.6, 1.0), (11.9, 0)]                      # full steam!
    ks += [(14.6, 0), (14.8, 0.5), (18.2, 0.5), (18.4, 1.3), (19.4, 1.4), (19.9, 0.2)]   # countdown, ONE: flinch
    ks += [(23.4, 0.2), (23.7, 0.9), (26.0, 0.9)]                               # you were brave
    for t, a in sorted(ks): key(wg, "rotation_euler", F(t), math.radians(sd * 12) + sd * a * 0.6, 1)
for f in range(1, END, 12):
    if F(18.9) <= f <= F(19.5): continue
    key(R, "location", f, 0.62 + (0.02 if (f // 12) % 2 and f < F(21.5) else 0.0), 2)
for t, z in ((19.0, 0.62), (19.1, 0.78), (19.35, 0.6), (19.5, 0.62)): key(R, "location", F(t), z, 2)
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
C1 = (17.4, -1.3, 1.0); L1 = (MW.x, MW.y, MW.z - 0.9)
cam("Cam_01", 0, C1, L1, 22, free=True)                                         # money shot: under the last arch, its lit face bends down and looks in
cam("Cam_02", 3.0, (-28, -34, 6.0), (-47, 8, 7.5), 22)                           # wide: the train under the arcade, the Hush walking beside it
cam("Cam_03", 6.4, (-12, -9, 1.6), (-21, 2, 4.0), 22, free=True)                 # gap 1: it bends in, we are already under the next stones
cam("Cam_04", 9.6, (2.6, -1.6, 1.25), (0.6, 0, 1.35), 30, T)                     # Rook: one long gap, full steam
cam("Cam_05", 12.6, (5, -20, 6.0), (30, 10, 6.5), 20)                             # wide down the long gap to the tunnel, train shooting out
cam("Cam_06", 15.0, (3.6, -1.9, 0.75), (-0.3, 0.5, 5.0), 16, T)                 # low in front of Rook, looking up: its face coming down over him (countdown)
cam("Cam_07", 18.4, (TX0 - 10, -3.8, 1.2), (TX0 - 3, 1.5, 3.2), 18, free=True)   # ONE: its mask right over Rook as the train shoots into the tunnel
cam("Cam_08b", 19.25, (TX0 + 13, 1.9, 2.1), (TX0 - 2, -0.8, 3.0), 22, free=True)  # inside, by the wall: the train rushes past, its mask stuck at the lip
cam("Cam_08", 21.0, (TX0 + 40, 0.9, 1.8), (TX0 - 2, -1.0, 2.6), 30, free=True)  # deep inside, looking back: the train lamp, its face at the mouth
cam("Cam_09", 23.4, (2.5, -1.7, 1.25), (0.6, 0, 1.4), 32, T)                     # Rook looks at us: you were brave
cam("Cam_10", 25.6, C1, L1, 22, free=True)                                       # LOOP: back to shot 1
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film31.blend"))
print("film31 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "mask", tuple(round(v, 1) for v in MW))
