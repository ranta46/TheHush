# GLOAMRUN 3D Film 37 "Not One Tick" (VERTICAL short, 28 s, pattern P4 ONE DEADLY RULE + SIGNATURE EYE CLOSE-UP, COUNT task, LOOP)
# Run INSIDE Blender on hush_lookdev.blend.
# Frame 0: its bone mask bends down over the gliding train on a stone causeway across a black lake; its eyes are still dark, its hum
# comes first, then the green eyes open (sound before sight). Rook whispers the rule: "...Lights out? Not one sound."
# The lake lamps die one by one, Rook turns off the train's lamps and fire and lets it glide (steam off = silent). The Hush wades in,
# bends down by the last car and listens. But Rook's back key always ticks ("Uh oh. My key ticks!"). Its face turns to the tick and
# comes down right behind him. Rook grabs his own key with both wings ("...Not one tick.") - the ticking stops. EYE CLOSE-UP: his red
# signal eye fills the phone and dims 1.0 -> 0.35, its face looming right behind him. Silence... it straightens, finger at its mouth,
# and wades away; the lamps come back. Rook to us: "So quiet! Ride with me tomorrow?" -> cut back to shot 1 (loop).
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film32"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 672; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
F = lambda s: int(round(s * FPS)) + 1
LOOP_T = 27.2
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
# ---------------- world: a black still lake, a long low stone causeway with lamp posts, far dark hills ----------------
rr = random.Random(3737)
WZ = -0.55                                                                     # water surface
GA = O["Ground"]; GA.location = (0, 0, -60.0); GA.scale = (1400, 1000, 1)
waterM = newM("S_Water", (0.02, 0.03, 0.06), rough=0.12, metal=0.0)
stoneM = newM("S_CauseStone", (0.19, 0.18, 0.165), rough=0.95)
rockM = newM("S_Rock", (0.06, 0.06, 0.07), rough=1)
reedM = newM("S_Reed", (0.09, 0.085, 0.05), rough=1)
hillM = newM("S_Hill", (0.03, 0.035, 0.04), rough=1)
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=1200)
mk("S_Water", bm, waterM, (0, 0, WZ))
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rot in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[0], 3, "X") @ Matrix.Rotation(rot[1], 3, "Z"), verts=g)
        bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)
def axis(a, b, step):
    out = []; v = a
    while v <= b + 1e-6: out.append(v); v += step
    return out
X0, X1 = -260.0, 260.0
items = [(((X0 + X1) / 2, 0, -1.3), (X1 - X0, 4.2, 2.5), (0, 0))]               # causeway body (top at -0.05)
for x in axis(X0, X1, 1.6):                                                     # rough edge stones
    for sd in (-1, 1):
        s = rr.uniform(0.7, 1.1)
        items.append(((x + rr.uniform(-0.2, 0.2), sd * (2.15 + rr.uniform(-0.1, 0.15)), -0.45 + rr.uniform(-0.12, 0.05)),
                      (1.5, 0.7 * s, 0.9 * s), (rr.uniform(-0.08, 0.08), rr.uniform(-0.1, 0.1))))
pboxes("S_Causeway", stoneM, items)
railM = newM("S_RailM", (0.2, 0.2, 0.22), rough=0.4, metal=0.8); tie = newM("S_Tie", (0.05, 0.04, 0.035), rough=1)
pboxes("S_Rails", railM, [(((X0 + X1) / 2, sd * 0.53, 0.03), (X1 - X0, 0.08, 0.06), (0, 0)) for sd in (-1, 1)])
pboxes("S_Ties", tie, [((x, 0, -0.02), (0.25, 1.4, 0.06), (0, 0)) for x in axis(X0, X1, 2.0)])
items = []                                                                       # reeds in the shallows (scale + texture)
for i in range(420):
    x = rr.uniform(-120, 140); y = rr.choice((-1, 1)) * rr.uniform(2.6, 9.0) * (1 if rr.random() < 0.7 else 2.5)
    h = rr.uniform(0.6, 1.6)
    items.append(((x, y, WZ + h / 2), (0.04, 0.04, h), (rr.uniform(-0.2, 0.2), rr.uniform(0, 3))))
pboxes("S_Reeds", reedM, items)
for i in range(26):                                                              # rocks breaking the water
    x = rr.uniform(-100, 140); y = rr.choice((-1, 1)) * rr.uniform(6, 60); s = rr.uniform(0.5, 2.2)
    mk("S_Stone", sph(s, 8, 6), rockM, (x, y, WZ - s * 0.3), (0, 0, rr.uniform(0, 3)), (1.4, 1, 0.55))
for i in range(22):                                                              # far dark hills around the lake
    a = rr.uniform(0, 2 * math.pi); d = rr.uniform(380, 560); s = rr.uniform(70, 150)
    mk("S_Hill", sph(1, 24, 12), hillM, (d * math.cos(a) + 40, d * math.sin(a), WZ - s * 0.15), (0, 0, rr.uniform(0, 3)), (s * 1.8, s, s * 0.32), smooth=True)
def light(name, typ, energy, col, loc, parent=None, size=1.0, shadow=False):
    d = bpy.data.lights.new(name, typ); d.energy = energy; d.color = col
    if typ == "AREA": d.size = size
    if typ == "SPOT": d.spot_size = math.radians(55)
    try: d.use_shadow = shadow
    except Exception: pass
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc; o.parent = parent; return o
# lamp posts on the left (-y) side of the causeway, one material + one small light each so they can die one by one
postM = newM("S_Post", (0.05, 0.05, 0.055), rough=0.6, metal=0.6)
LX = axis(-76, 84, 10.0); LAMPS = []
for i, x in enumerate(LX):
    mk("S_Post", cyl(0.07, 0.06, 3.2, 8), postM, (x, -1.75, 1.55))
    mk("S_PostArm", box(), postM, (x, -1.45, 3.1), scl=(0.08, 0.7, 0.08))
    bm_ = newM(f"S_Bulb{i}", (1.0, 0.72, 0.38), emit=14)
    mk(f"S_Bulb{i}", sph(0.16, 10, 8), bm_, (x, -1.15, 2.95))
    pl = light(f"L_Lamp{i}", "POINT", 55, (1, 0.72, 0.4), (x, -1.15, 2.8))
    LAMPS.append((x, bm_, pl))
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
FIREM = newM("T_FireM", (1, 0.35, 0.08), emit=12)
mk("T_Fire", box(), FIREM, (2.45, 0, 0.55), scl=(0.06, 0.5, 0.3), parent=T)
FIRE = light("T_FireGlow", "POINT", 25, (1, 0.45, 0.15), (2.2, 0, 0.7), T)
# ---------------- sky / moon (behind the Hush, +y side: rim on it) ----------------
EL = math.radians(22.0); AZ = math.radians(100)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.07, 0.09, 0.19, 1)
MK = O["MoonKey"]; MK.data.energy = 3.6; MK.data.color = (0.75, 0.82, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass
# ---------------- timing: the train glides silently (steam off) ----------------
def tx(t): return -12.0 + 1.4 * t
# ---------------- the Hush (approved model; only its place / lean / yaw / eye glow are animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw):
    R3 = Euler((math.radians(lean), 0, math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
# keys: t, mask (x relative to the train, y, z), lean deg, yaw deg
P0 = ((2.2, 3.7, 5.6), 50, -8)                                                   # shot 1 / loop pose: it bends down over the train
HK = [(0, *P0), (2.99, *P0),
      (3.0, (42, 36, 11.6), 6, -40), (6.4, (15, 17, 11.4), 8, -35), (7.8, (2, 9.5, 8.6), 28, -15),
      (9.6, (-4.2, 5.2, 5.6), 48, 10), (12.6, (-3.4, 5.3, 5.8), 46, 14), (14.8, (1.4, 4.1, 4.6), 52, -4),
      (17.6, (0.7, 2.9, 4.9), 56, -4), (18.6, (0.7, 2.6, 5.5), 58, -4), (21.0, (0.7, 2.6, 5.5), 58, -4), (22.6, (2.5, 8.5, 10.2), 14, 30),
      (24.4, (12, 24, 11.6), 6, 150), (27.19, (22, 40, 11.6), 6, 165),
      (LOOP_T, *P0), (28.1, *P0)]
def hpose(t):
    for a, b in zip(HK, HK[1:]):
        if a[0] <= t <= b[0]:
            u = (t - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0; u = u * u * (3 - 2 * u)
            m = Vector(a[1]).lerp(Vector(b[1]), u); return m, a[2] + (b[2] - a[2]) * u, a[3] + (b[3] - a[3]) * u
    return Vector(HK[-1][1]), HK[-1][2], HK[-1][3]
for f in range(1, END + 1):
    t = (f - 1) / FPS
    key(T, "location", f, Vector((tx(t), 0, 0)))
    m, ln, yw = hpose(t)
    m = m + Vector((tx(t), 0, 0))
    if t < 3.0 or t >= LOOP_T: m = m + Vector((0, 0, -0.18 * math.sin(t * 1.4)))   # it breathes down at us
    if 17.8 <= t <= 21.0: m = m + Vector((0, 0, -0.12 * math.sin((t - 17.8) * 1.1)))  # it sinks closer, listening
    key(H, "location", f, base_for(m, ln, yw)); key(H, "rotation_euler", f, Euler((math.radians(ln), 0, math.radians(yw)), "XYZ"))
lin(T); lin(H)
mask_spot = light("T_MaskLight", "SPOT", 2400, (0.7, 0.85, 1.0), (0, 0, 0)); mask_spot.data.spot_size = math.radians(24)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = mask_spot.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
mask_spot.location = (-5.0, -12.0, -3.0)                                           # low, in front: a cold moon-glow on the face
rim = light("T_HushRim", "SPOT", 2600, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40)
c = rim.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = rim.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
rim.location = (4.0, 9.0, 8.0)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))
def keyE(lt, ks, mode="LINEAR"):
    for t, e in ks: lt.data.energy = e; lt.data.keyframe_insert("energy", frame=F(t))
    interp(lt.data, mode)
# its eyes: dark at frame 0, they OPEN at 0.8 s (after the hum); the loop shot repeats that
EYES = [(0, 0), (0.7, 0), (1.0, 14), (19.4, 14), (19.7, 22), (21.0, 14), (LOOP_T - 0.01, 14), (LOOP_T, 0), (LOOP_T + 0.7, 0), (28.1, 14)]
keyE(greenL, [(t, e * 11.5) for t, e in EYES])
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, k in EYES: gm.default_value = k; gm.keyframe_insert("default_value", frame=F(t))
interp(M("H_Green").node_tree)
# Rook's signal eye: 1.0 (60) normally; at the peak it dims to 0.35 (21) on the ticks of his held key; back at the end
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
SE = [(0, 60), (18.9, 60), (19.25, 44), (19.6, 44), (19.95, 30), (20.3, 30), (20.65, 21), (22.4, 21), (23.0, 60), (28.1, 60)]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT")
# the close-up is exposed for the lamp glass (16 reads as full 1.0 red that close; same steps down to 0.35)
SEC = [(0, 60), (18.39, 60), (18.4, 16), (18.9, 16), (19.25, 12), (19.6, 12), (19.95, 8.5), (20.3, 8.5), (20.65, 5.6), (21.59, 5.6), (21.6, 21), (22.4, 21), (23.0, 60), (28.1, 60)]
for t, e in SEC: se.default_value = e; se.keyframe_insert("default_value", frame=F(t))
interp(M("H_Signal").node_tree, "CONSTANT")
# train lights: on at frame 0 (loop), Rook puts them out after "Steam off", back on when it has gone
keyE(HL, [(0, 1100), (5.6, 1100), (5.7, 0), (22.8, 0), (23.2, 1100), (28.1, 1100)])
keyE(OURS, [(0, 70), (5.6, 70), (5.7, 0), (22.8, 0), (23.2, 70), (28.1, 70)])
keyE(FIRE, [(0, 25), (5.4, 25), (5.9, 2), (22.8, 2), (23.4, 25), (28.1, 25)])
fe = FIREM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, e in ((0, 12), (5.4, 12), (5.9, 0.6), (22.8, 0.6), (23.4, 12), (28.1, 12)): fe.default_value = e; fe.keyframe_insert("default_value", frame=F(t))
lm = M("H_Lamp") if "H_Lamp" in bpy.data.materials else None
# lake lamps: lit at frame 0; die one by one from the far end (+x) toward and past the train 3.2-6.2 s; relight from the train outward
for i, (x, bm_, pl) in enumerate(LAMPS):
    k = len(LAMPS) - 1 - i
    t_off = 3.2 + 0.2 * k
    t_on = 22.7 + 0.06 * abs(x - tx(22.7))
    be = bm_.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for t, e in ((0, 14), (t_off, 0.05), (t_on, 14), (LOOP_T, 14)):
        be.default_value = e; be.keyframe_insert("default_value", frame=F(t))
    interp(bm_.node_tree, "CONSTANT")
    keyE(pl, [(0, 55), (t_off, 0), (t_on, 55), (LOOP_T, 55)], "CONSTANT")
# Rook's back key: it ALWAYS ticks (one step every 0.75 s) - except while he holds it 15.8-22.4 s
TICKS = [round(0.4 + 0.75 * k, 2) for k in range(40)]
TICKS = [t for t in TICKS if t < 27.9 and not (15.8 <= t < 22.4)]
for n in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n]; a = 0.0; key(o, "rotation_euler", 1, a, 0)
    for t in TICKS:
        a -= math.radians(30); key(o, "rotation_euler", F(t), a, 0)
    interp(o, "CONSTANT")
# Rook head (30 ahead, 110 left/Hush side, 150 back at his key, -58 straight at -y = the eye-shot camera, -16 at the end camera)
for t, rz_ in ((0, 30), (3.2, 30), (3.6, 110), (5.2, 110), (5.6, 30), (9.6, 30), (10.2, 150), (11.6, 150), (12.2, 110), (14.8, 110),
               (15.4, 30), (15.6, -20), (18.4, -58), (22.0, -58), (22.6, 110), (24.2, 110), (24.6, -16), (LOOP_T, -16), (LOOP_T + 0.01, 30), (28.1, 30)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
interp(HP)
# head bow (shh, tiny) while holding the key
for t, rx in ((0, 0), (15.6, 0), (16.0, 10), (22.0, 10), (22.4, 0), (28.1, 0)): key(HP, "rotation_euler", F(t), math.radians(rx), 0)
for sd in (-1, 1):
    wg = O[f"R_Wing{sd}"]
    # index 1 = spread (out), index 0 = swing back (both wings reach behind to hold the key)
    ks = [(0, 0), (5.0, 0), (5.2, 0.5), (5.8, 0.5), (6.0, 0)]                 # steam off: a small "down" gesture
    ks += [(10.4, 0), (10.6, 0.9), (11.8, 0.9), (12.0, 0)]                     # uh oh!
    ks += [(24.8, 0), (25.0, 1.0), (25.4, 0.6), (25.8, 1.0), (26.2, 0.6), (LOOP_T, 0.6), (LOOP_T + 0.01, 0), (28.1, 0)]   # wave to us
    for t, a in ks: key(wg, "rotation_euler", F(t), math.radians(sd * 12) + sd * a * 0.6, 1)
    for t, b in ((0, 0), (15.5, 0), (15.8, 80), (22.2, 80), (22.6, 0), (28.1, 0)):    # wings wrap back around his key
        key(wg, "rotation_euler", F(t), math.radians(b), 0)
    for t, b in ((0, 0), (15.5, 0), (15.8, -sd * 28), (22.2, -sd * 28), (22.6, 0), (28.1, 0)):
        key(wg, "rotation_euler", F(t), math.radians(b), 2)
    L0 = wg.location.copy()
    for t, l in ((0, L0), (15.5, L0), (15.8, Vector((sd * 0.2, 0.3, 0.52))), (22.2, Vector((sd * 0.2, 0.3, 0.52))), (22.6, L0), (28.1, L0)):
        key(wg, "location", F(t), l)
    lin(wg)
for f in range(1, END, 12):
    key(R, "location", f, 0.62 + (0.012 if (f // 12) % 2 else 0.0), 2)
for t, z in ((15.7, 0.62), (15.8, 0.68), (15.95, 0.6), (16.1, 0.62)): key(R, "location", F(t), z, 2)   # the grab: a little hop
# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None, world_look=False):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.02; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc
    if parent: c.parent = parent
    if isinstance(look, str): tgt = O[look]
    else:
        tgt = bpy.data.objects.new(name + "_T", None); sc.collection.objects.link(tgt); tgt.location = look; tgt.name = "Cam_T_" + name
        if parent and not world_look: tgt.parent = parent
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
C1 = (5.2, -4.2, 0.8); L1 = (2.0, 3.4, 4.6)
cam("Cam_01", 0, C1, L1, 17, T)                                                   # money shot: low by the loco, its mask bending down over us
cam("Cam_02", 3.0, (tx(4.7) - 8, -19, 1.6), (tx(4.7) + 13, 15, 8.0), 20)         # wide over the black water: lamps die toward the train, it wades in
cam("Cam_03", 6.4, (-10.5, -1.9, 0.9), (-1.5, 5.0, 4.2), 18, T)                   # low behind the last car: it bends down by the cars and listens
cam("Cam_04", 9.6, (-0.9, -1.75, 1.35), (0.55, 0.12, 1.05), 30, T)                  # Rook side-on, his key ticking: "Uh oh. My key ticks!"
cam("Cam_05", 12.6, (6.8, -2.2, 0.55), (0.8, 3.6, 4.4), 17, T)                    # low ahead: its face turns to the tick and comes down over the loco
cam("Cam_06", 15.4, (-0.6, -2.0, 1.45), (0.6, 0.15, 1.1), 28, T)                  # Rook grabs his key with both wings: "...Not one tick."
# EYE CLOSE-UP: on the line from (just under) its mask through Rook's red eye, so its face looms right behind the eye
sc.frame_set(F(19.6)); bpy.context.view_layer.update()
EYE = O["R_EyeR"].matrix_world.translation.copy(); MASKW = O["H_Mask"].matrix_world.translation.copy(); TW = T.matrix_world.translation.copy()
CE = EYE + Vector((-0.08, -0.36, -0.11))                                           # wide lens, very close, low: the eye fills the bottom,
AIM = CE + Vector((0, math.cos(math.radians(34)), math.sin(math.radians(34))))      # its face looms down from the top
cam("Cam_07", 18.4, tuple(CE - TW), tuple(AIM - TW), 26, T)
cam("Cam_08", 21.6, (tx(23) - 26, -14, 2.6), (tx(23) + 12, 22, 7.5), 20)         # wide: it straightens and wades away, the lamps come back
cam("Cam_09", 24.4, (2.5, -1.75, 1.25), (0.6, 0, 1.4), 32, T)                     # Rook to us: "So quiet! Ride with me tomorrow?"
cam("Cam_10", LOOP_T, C1, L1, 17, T)                                              # LOOP: back to shot 1
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film32.blend"))
print("film32 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "eye", tuple(round(v, 2) for v in EYE), "mask", tuple(round(v, 1) for v in MASKW))
