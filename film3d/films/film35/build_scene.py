# GLOAMRUN 3D Film 40 "Not One Note" (VERTICAL short, 27.5 s, pattern P4 THE RULE (as a command to you) + ROOK'S BRAVE HUM, LOOP)
# Run INSIDE Blender on hush_lookdev.blend.
# Frame 0: its hum, then its lit bone mask bending down over a sea of giant sleeping sunflowers (heads bowed) and the little
# train creeping through them. Rook whispers the rule to YOU: "...Don't hum. Not one note." + ROOK'S MOTIF (two key ticks + cap tap
# on D-F-A). Wide: the train creeps down the flower corridor, steam off; far across the field the Hush walks. Rook, scared, hums his
# bell notes very softly to keep brave - D (8.9), F (9.35: the Hush's low hum joins), A (9.8) is CUT OFF mid-sound: picture and
# sound go black/silent ~1 s (the Hush eats sound). Lights back: its face is right above. Rook, beak shut, wings wrapped over his
# ticking key: "...Not one note." It searches the field. Rook's new move: sunflowers sleep with their heads down - so he bows his
# head and lowers the train's lamp like one more sleeping flower ("Heads down. Be a flower."). Signal-eye macro dims 1.0 -> 0.35.
# It walks past along the line and on. The train glides out of the field, lamps back on. Rook to us: "You didn't hum! Ride again
# tomorrow?" + the motif, and - the joke - he hums the missing A at last -> cut back to shot 1 (the loop finishes his song).
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film35"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 660; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
F = lambda s: int(round(s * FPS)) + 1
LOOP_T = 26.6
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

# ---------------- clean previous build ----------------
for o in list(bpy.data.objects):
    if o.name.startswith(("S_", "L_", "Cam_", "T_", "V_", "Peek", "LF_")): bpy.data.objects.remove(o, do_unlink=True)
for o in list(sc.collection.all_objects):
    if o.animation_data: o.animation_data_clear()
sc.timeline_markers.clear()
for n in ("HCam", "MoonDisc", "MaskLight", "WarmRim", "SignalGlow"):
    if n in O: bpy.data.objects.remove(O[n], do_unlink=True)
for o in list(bpy.data.objects):
    if o.name.startswith(("Rail", "GroundLetter")): o.hide_render = True; o.hide_viewport = True
rr = random.Random(4040)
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

# ---------------- timing ----------------
HUM = [8.9, 9.35, 9.8]                                                              # Rook's brave hum: D, F, (A - cut off)
DARK0, DARK1 = 9.95, 11.0                                                           # the Hush eats the A: ~1 s black + silence
BOW0, BOW1 = 15.3, 21.6                                                             # heads down - be a flower
def vel(t):
    if t < DARK0: return 1.1                                                        # creeping, steam off
    if t < 21.6: return 0.6                                                         # gliding, lamp down
    return 0.6 + 2.6 * min(1.0, (t - 21.6) / 1.2)                                   # out of the field
XS = [0.0]; DT = 1.0 / FPS / 4
for i in range(int(28.0 / DT) + 2): XS.append(XS[-1] + vel(i * DT) * DT)
def tx(t):
    if t >= LOOP_T: return 0.0
    i = min(len(XS) - 1, max(0, int(t / DT))); return XS[i]
FIELD_END = 24.0                                                                    # the sunflowers stop here; open moor beyond

# ---------------- world: a sea of giant sleeping sunflowers (heads bowed) ----------------
G = O["Ground"]; G.location = (0, 0, -0.02); G.scale = (G.scale[0] * 9, G.scale[1] * 9, G.scale[2])
soilM = newM("S_Soil", (0.07, 0.06, 0.045), rough=1.0)
G.data.materials.clear(); G.data.materials.append(soilM)
railM = newM("S_RailM", (0.25, 0.25, 0.27), rough=0.4, metal=0.8); tie = newM("S_Tie", (0.06, 0.05, 0.045), rough=1)
X0, X1 = -140.0, 170.0
pboxes("S_Rails", railM, [(((X0 + X1) / 2, sd * 0.5, 0.05), (X1 - X0, 0.08, 0.06), (0, 0)) for sd in (-1, 1)])
pboxes("S_Ties", tie, [((x, 0, 0.0), (0.25, 1.4, 0.06), (0, 0)) for x in axis(X0, X1, 1.6)])
stemM = newM("S_Stem", (0.06, 0.11, 0.035), rough=0.8)
petalM = newM("S_Petal", (0.75, 0.52, 0.07), rough=0.7)
seedM = newM("S_Seed", (0.07, 0.04, 0.02), rough=0.9)
bmS, bmH, bmP = bmesh.new(), bmesh.new(), bmesh.new()
def flower(x, y, h, hr, lean_to=None):
    top = Vector((x, y, h))
    if lean_to is not None: top = top + Vector((0, lean_to, -0.1))
    base = Vector((x, y, 0))
    d = top - base; L = d.length
    g = bmesh.ops.create_cone(bmS, cap_ends=False, segments=5, radius1=0.05, radius2=0.035, depth=L)["verts"]
    q = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix()
    bmesh.ops.transform(bmS, matrix=Matrix.Translation((base + top) / 2) @ q.to_4x4(), verts=g)
    a = rr.uniform(0, 2 * math.pi) if lean_to is None else (math.pi / 2 if lean_to > 0 else -math.pi / 2) + rr.uniform(-0.6, 0.6)
    hd = Vector((math.cos(a), math.sin(a), 0))
    nrm = (hd * 0.45 + Vector((0, 0, -0.9))).normalized()                          # asleep: the face hangs down
    c = top + hd * (hr * 0.55) + Vector((0, 0, -hr * 0.35))
    R4 = Vector((0, 0, 1)).rotation_difference(nrm).to_matrix().to_4x4()
    g = bmesh.ops.create_cone(bmH, cap_ends=True, segments=10, radius1=hr * 0.55, radius2=hr * 0.45, depth=hr * 0.18)["verts"]
    bmesh.ops.transform(bmH, matrix=Matrix.Translation(c) @ R4, verts=g)
    g = bmesh.ops.create_cone(bmP, cap_ends=False, segments=12, radius1=hr * 1.05, radius2=hr * 0.5, depth=hr * 0.12)["verts"]
    bmesh.ops.transform(bmP, matrix=Matrix.Translation(c - nrm * hr * 0.02) @ R4, verts=g)
NF = 0
for x in axis(-46.0, FIELD_END, 1.25):
    for sd in (-1, 1):
        for y in axis(3.2, 14.0, 1.25):
            jx, jy = rr.uniform(-0.45, 0.45), rr.uniform(-0.4, 0.4)
            if x + jx > FIELD_END: continue
            near = y < 4.6
            flower(x + jx, sd * (y + jy * (0.3 if near else 1)), rr.uniform(2.7, 3.6), rr.uniform(0.32, 0.46), (-sd * 0.4) if near else None); NF += 1
for x in axis(-60.0, FIELD_END, 2.3):
    for sd in (-1, 1):
        for y in axis(15.0, 46.0, 2.3):
            if x > FIELD_END - 1: continue
            flower(x + rr.uniform(-0.9, 0.9), sd * (y + rr.uniform(-0.9, 0.9)), rr.uniform(2.8, 3.8), rr.uniform(0.35, 0.5)); NF += 1
mk("S_Stems", bmS, stemM); mk("S_Heads", bmH, seedM); mk("S_Petals", bmP, petalM)
hillM = newM("S_Hill", (0.035, 0.04, 0.06), rough=1)
for i, (hx, hy, s, hz) in enumerate(((-120, 180, 90, 22), (10, 230, 120, 30), (150, 190, 80, 20), (90, -200, 110, 26), (-60, -220, 90, 22))):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=1.0)
    mk("S_Hill%d" % i, bm, hillM, (hx, hy, -hz * 0.3), scl=(s, s * 0.6, hz), smooth=True)
# a few line lamps on the open moor past the field (they come on as the train leaves)
lampM = newM("S_LineLamp", (1.0, 0.72, 0.38), emit=0.0, rough=0.5)
postM = newM("S_Post", (0.08, 0.07, 0.06), rough=0.8)
LAMPX = [30.0, 40.0, 50.0]
pboxes("S_LampPosts", postM, [((lx, -1.6, 1.4), (0.12, 0.12, 2.8), (0, 0)) for lx in LAMPX])
pboxes("S_LampHeads", lampM, [((lx, -1.6, 2.9), (0.3, 0.3, 0.3), (0, 0)) for lx in LAMPX])

# ---------------- train group ----------------
T = empty("Train")
for n_ in ("Car", "CarTrim", "Cab", "CabWin", "Boiler", "Stack", "Lamp", "Rook") + tuple(o.name for o in sc.collection.all_objects if o.name.startswith("Wheel")):
    o = O[n_]; o.parent = T
HL = light("T_HeadBeam", "SPOT", 1100, (1, 0.85, 0.6), (5.1, 0, 0.9), T); HL.rotation_euler = (0, math.radians(90 + 6), 0)
O["Fill"].parent = T; O["Fill"].location = (1.6, -2.4, 2.4); O["Fill"].data.energy = 45
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (0.7, -0.5, 1.7), T)
OURS = light("T_OurLamp", "POINT", 70, (1, 0.75, 0.4), (5.3, 0, 1.0), T)
R = O["Rook"]; R.location = (0.6, 0, 0.62); R.rotation_euler = (0, 0, math.radians(58))
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
FIREM = newM("T_FireM", (1, 0.35, 0.08), emit=12)
mk("T_Fire", box(), FIREM, (2.45, 0, 0.55), scl=(0.06, 0.5, 0.3), parent=T)
FIRE = light("T_FireGlow", "POINT", 25, (1, 0.45, 0.15), (2.2, 0, 0.7), T)
# LANTERNFOLD egg (new place): on the back corner of Rook's car, behind him in the Rook shots
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (-0.38, 0.36, 0.66), size=0.2); EGG.parent = T
except Exception as e:
    print("egg failed", e)

# ---------------- sky / moon (behind the Hush on the +y side) ----------------
EL = math.radians(24.0); AZ = math.radians(100)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.09, 0.11, 0.23, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.6; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass

# ---------------- the Hush (approved model; only its place / lean / yaw / tilt / eye glow are animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
P0 = ((2.4, 3.6, 5.4), 50, -8, 0)                                                  # shot 1 / loop pose: bends down over the loco
XA = tx(18.6)
HK = [(0, *P0), (2.99, *P0),
      (3.0, (-26.0, 30.0, 13.6), 6, 35, 0), (HUM[0], (-12.0, 22.0, 13.6), 8, 25, 0),        # far across the field, walking
      (HUM[1], (-10.0, 20.0, 13.2), 12, 10, 0),                                              # it hears the hum - its head turns
      (DARK0, (tx(DARK0) - 1.0, 9.0, 9.5), 30, -5, 0),
      (DARK1, (tx(DARK1) + 1.7, 4.2, 5.8), 48, -6, 0), (12.9, (tx(12.9) + 1.8, 4.0, 5.6), 50, -6, 0),   # right above
      (14.0, (tx(14.0) + 4.5, 5.5, 6.6), 40, -30, 0), (15.0, (tx(15.0) - 0.5, 5.0, 6.2), 42, 20, 0),      # searching the flowers
      (16.9, (tx(16.9) + 1.5, 4.2, 5.6), 50, -8, 6), (18.6, (XA + 1.5, 4.2, 5.6), 50, -8, 6),
      (21.6, (XA - 10.0, 8.0, 12.5), 12, 60, 0), (LOOP_T - 0.01, (XA - 22.0, 14.0, 13.6), 6, 80, 0),      # it walks on
      (LOOP_T, *P0), (27.6, *P0)]
def hpose(t):
    for a, b in zip(HK, HK[1:]):
        if a[0] <= t <= b[0]:
            u = (t - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0; u = u * u * (3 - 2 * u)
            m = Vector(a[1]).lerp(Vector(b[1]), u); return m, a[2] + (b[2] - a[2]) * u, a[3] + (b[3] - a[3]) * u, a[4] + (b[4] - a[4]) * u
    return Vector(HK[-1][1]), HK[-1][2], HK[-1][3], HK[-1][4]
STEPS = [3.4 + 1.3 * k for k in range(5)] + [18.9 + 1.3 * k for k in range(6)]
for f in range(1, END + 1):
    t = (f - 1) / FPS
    key(T, "location", f, Vector((tx(t), 0, 0)))
    m, ln, yw, rl = hpose(t)
    if t < 3.0 or t >= LOOP_T or DARK1 <= t < 18.6: m = m + Vector((0, 0, -0.18 * math.sin(t * 1.4)))   # it breathes down at us
    for tk in STEPS: m = m + Vector((0, 0, -0.4 * math.exp(-((t - tk) / 0.22) ** 2)))
    key(H, "location", f, base_for(m, ln, yw, rl)); key(H, "rotation_euler", f, Euler((math.radians(ln), math.radians(rl), math.radians(yw)), "XYZ"))
lin(T); lin(H)
mask_spot = light("T_MaskLight", "SPOT", 2400, (0.7, 0.85, 1.0), (0, 0, 0)); mask_spot.data.spot_size = math.radians(24)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = mask_spot.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
mask_spot.location = (-5.0, -12.0, -3.0)
rim = light("T_HushRim", "SPOT", 2600, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40)
c = rim.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = rim.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
rim.location = (4.0, 9.0, 8.0)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))
def keyE(lt, ks, mode="LINEAR"):
    for t, e in ks: lt.data.energy = e; lt.data.keyframe_insert("energy", frame=F(t))
    interp(lt.data, mode)
def keyval(sock, idb, ks, mode="LINEAR"):
    for t, v in ks: sock.default_value = v; sock.keyframe_insert("default_value", frame=F(t))
    interp(idb, mode)
# its eyes: dark at frame 0, OPEN at 0.8 s (after the hum); flare when it hears the hum; shut in the black, open with the lights
EYES = [(0, 0), (0.7, 0), (1.0, 14), (HUM[1] - 0.05, 14), (HUM[1] + 0.2, 20), (DARK0 - 0.04, 20), (DARK0, 0), (DARK1 - 0.042, 0), (DARK1, 16),
        (LOOP_T - 0.042, 14), (LOOP_T, 0), (LOOP_T + 0.7, 0), (27.6, 14)]
keyE(greenL, [(t, e * 11.5) for t, e in EYES])
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, k in EYES: gm.default_value = k; gm.keyframe_insert("default_value", frame=F(t))
interp(M("H_Green").node_tree)
# world light: everything black for the swallowed second, moonlight back after
keyval(BGS, w.node_tree, [(0, 1.0), (DARK0, 0.0), (DARK1, 1.0), (27.6, 1.0)], "CONSTANT")
keyE(MK, [(0, 3.6), (DARK0, 0.0), (DARK1, 3.6), (27.6, 3.6)], "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(me_, moonM.node_tree, [(0, 6), (DARK0, 0), (DARK1, 6), (27.6, 6)], "CONSTANT")
for lt, e in ((mask_spot, 2400), (rim, 2600)):
    keyE(lt, [(0, e), (DARK0, 0), (DARK1, e), (27.6, e)], "CONSTANT")
keyE(O["Fill"], [(0, 45), (DARK0, 0), (DARK1, 30), (22.0, 45), (27.6, 45)], "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith("T_") and o.name not in ("Fill", "MoonKey")]:
    e0 = lo.data.energy
    keyE(lo, [(0, e0), (DARK0, 0.0), (DARK1, e0), (27.6, e0)], "CONSTANT")
for mn in ("H_Bone", "H_Pale"):
    bs = M(mn).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e0 = bs.default_value
    keyval(bs, M(mn).node_tree, [(0, e0), (DARK0, 0.0), (DARK1, e0), (27.6, e0)], "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, [(0, e0), (DARK0, 0.0), (DARK1, e0), (27.6, e0)], "CONSTANT")
# line lamps past the field: dark until the train comes out, then on (loop: dark again)
keyval(lampM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], lampM.node_tree, [(0, 0.0), (22.0, 0.0), (22.3, 5.0), (LOOP_T, 0.0), (27.6, 0.0)], "CONSTANT")
# train lights: on at frame 0 (loop); they die with the swallowed note; lamp kept DOWN (off) while it bows; back on at 22.0
FLK = [(0, 1), (HUM[2], 1), (HUM[2] + 0.08, 0.3), (DARK0, 0), (22.0, 0), (22.3, 1), (27.6, 1)]
keyE(HL, [(t, 1100 * k) for t, k in FLK]); keyE(OURS, [(t, 70 * k) for t, k in FLK]); keyE(FIRE, [(t, 25 * max(k, 0.12)) for t, k in FLK])
fe = FIREM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(fe, FIREM.node_tree, [(t, 12 * max(k, 0.1)) for t, k in FLK])
# Rook's signal eye: 1.0 (60); goes out in the black; back at 1.6 (96) - danger; the macro dims it 1.0 -> 0.35 (21); back on at 22.0
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
SE = [(0, 60), (DARK0 - 0.04, 60), (DARK0, 0), (DARK1, 96), (16.9, 96), (17.2, 60), (18.2, 21), (22.0, 21), (22.3, 60), (27.6, 60)]
keyE(SIGL, [(t, e / 15.0) for t, e in SE])
keyval(se, M("H_Signal").node_tree, SE)

# ---------------- ROOK: motif, hum, key wrap, bow ----------------
MOTIF = [1.25, LOOP_T - 1.0]
TICK = sorted([m for m0 in MOTIF for m in (m0, m0 + 0.25)])
def key_angle(t):
    return -0.5 * t - math.radians(32) * sum(1 for tk in TICK if tk <= t)
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1): key(o, "rotation_euler", f, key_angle((f - 1) / FPS), 0)
    interp(o, "CONSTANT")
WR = O["R_Wing-1"]; WL = O["R_Wing1"]                                               # Rook faces -y: his right wing is -x
W0 = {-1: (WR.location.copy(), WR.rotation_euler.copy()), 1: (WL.location.copy(), WL.rotation_euler.copy())}
TAP_LOC = Vector((-0.35, 0.02, 1.0)); TAP_ROT = Vector((0.1, 0.5, 0.0))
def wrap(sd): return Vector((sd * 0.2, 0.3, 0.52)), Vector((math.radians(80), W0[sd][1][1], -sd * math.radians(28)))
def wkey(sd, t, loc, rot):
    wg = WR if sd < 0 else WL
    key(wg, "location", F(t), Vector(loc)); key(wg, "rotation_euler", F(t), Euler(tuple(rot), "XYZ"))
for sd in (-1, 1):
    L0, R0 = W0[sd][0], Vector(W0[sd][1])
    wkey(sd, 0, L0, R0)
    if sd < 0:                                                                       # motif 1: cap tap with the right wing
        a = MOTIF[0] + 0.42
        for t, up, dip in ((a, 0, 0), (a + 0.12, 1, 0), (a + 0.2, 1, 1), (a + 0.28, 1, 0), (a + 0.36, 1, 1), (a + 0.5, 1, 0), (a + 0.64, 0, 0)):
            wkey(sd, t, L0.lerp(TAP_LOC, up) + Vector((0, 0, -0.04 * dip)), R0.lerp(TAP_ROT, up))
    wl, wr_ = wrap(sd)                                                               # wings wrap back over his ticking key
    wkey(sd, DARK1 - 0.01, L0, R0); wkey(sd, DARK1 + 0.25, wl, wr_)
    wkey(sd, BOW1, wl, wr_); wkey(sd, BOW1 + 0.4, L0, R0)
    yes = R0 + Vector((0, sd * 0.55, 0))                                            # a small "yes!" on "You didn't hum!"
    for t, rot in ((23.55, R0), (23.75, yes), (24.3, yes), (24.5, R0)): wkey(sd, t, L0, rot)
    if sd < 0:                                                                       # motif 2 (loop seam)
        a = MOTIF[1] + 0.42
        for t, up, dip in ((a, 0, 0), (a + 0.12, 1, 0), (a + 0.2, 1, 1), (a + 0.28, 1, 0), (a + 0.36, 1, 1), (a + 0.5, 1, 0), (a + 0.64, 0, 0)):
            wkey(sd, t, L0.lerp(TAP_LOC, up) + Vector((0, 0, -0.04 * dip)), R0.lerp(TAP_ROT, up))
    wkey(sd, 27.6, L0, R0)
lin(WR); lin(WL)
# beak: a tiny open-close on each hum note (shut tight on the cut-off A) and on the final A; shut tight while it is near
BK = O["R_Beak"]; BR0 = BK.rotation_euler[0]
bk = [(0, 0)]
for t in HUM[:2] + [LOOP_T - 0.35]:
    bk += [(t - 0.02, 0), (t + 0.08, 1), (t + 0.3, 0.6), (t + 0.36, 0)]
bk += [(HUM[2] - 0.02, 0), (HUM[2] + 0.06, 1), (HUM[2] + 0.13, 0), (27.6, 0)]
bk.sort()
for t, k in bk: key(BK, "rotation_euler", F(t), BR0 - math.radians(8) * k, 0)
lin(BK)
# head: -10 = shot-1 camera (us), 110 = the Hush side, -17 = Rook cameras, 105 = up at its face, -11 = end camera
for t, rz_ in ((0, -10), (2.9, -10), (3.2, 110), (5.9, 110), (6.1, -17), (DARK1 - 0.01, -17), (DARK1, -15), (12.8, -15), (13.0, 105),
               (15.0, 105), (15.2, -17), (BOW1, -17), (BOW1 + 0.4, 60), (23.2, 60), (23.4, -11), (LOOP_T - 0.042, -11), (LOOP_T, -10), (27.6, -10)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
for t, rx in ((0, 0), (8.7, 0), (8.85, 6), (DARK0, 6), (DARK1, -4), (12.8, -4), (13.0, -16), (15.0, -16), (15.2, 0), (BOW0, 0), (BOW0 + 0.6, 40),   # bows like a flower
              (BOW1, 40), (BOW1 + 0.4, 0), (27.6, 0)):
    key(HP, "rotation_euler", F(t), math.radians(rx), 0)
interp(HP)
for f in range(1, END, 12):
    key(R, "location", f, 0.62 + (0.012 if (f // 12) % 2 else 0.0), 2)
for t, z in ((23.5, 0.62), (23.65, 0.7), (23.8, 0.6), (23.95, 0.62)): key(R, "location", F(t), z, 2)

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
C1 = (1.55, -2.6, 0.7); L1 = (1.35, 1.6, 3.3)
cam("Cam_01", 0, C1, L1, 17, T)                                                    # money shot: its mask over the sleeping sunflowers
cam("Cam_02", 3.0, (9.0, -9.0, 4.2), (-4.0, 10.0, 3.6), 18)                      # wide: the flower sea, the train creeping, it walks far off
cam("Cam_03", 6.0, (2.3, -1.8, 1.35), (0.5, 0.3, 1.35), 30, T)                     # Rook: "Slow... and quiet now."
cam("Cam_04", 8.6, (1.75, -1.3, 1.3), (0.6, 0.0, 1.55), 40, T)                     # close: the brave hum D-F-(A)
cam("Cam_05", DARK0, (1.3, -1.7, 0.85), (1.0, 1.2, 3.0), 18, T)                    # black... lights: its face right above, "...Not one note."
cam("Cam_06", 12.9, (-3.0, -2.45, 0.5), (2.5, 5.0, 6.0), 16, T)                    # low in the flowers: it searches the field
cam("Cam_07", 15.0, (2.0, -1.7, 1.2), (0.6, 0.0, 1.25), 32, T)                     # Rook bows: "Heads down. Be a flower."
EYEC = cam("Cam_08", 16.9, (-0.35, -1.25, 0.1), (-0.11, -0.2, 0.08), 40, HP)         # SIGNATURE EYE macro: 1.0 -> 0.35
cam("Cam_09", 18.6, (XA + 12.0, -16.0, 7.0), (XA - 2.0, 4.0, 4.0), 18)             # wide high: it walks past the bowed train and on
cam("Cam_10", 21.6, (31.0, -3.4, 1.0), (16.0, 1.0, 2.2), 20)                       # ahead: the train glides out of the flowers, lamps on
cam("Cam_11", 23.4, (2.5, -1.75, 1.25), (0.6, 0, 1.4), 32, T)                      # Rook to us + motif + the missing A
cam("Cam_12", LOOP_T, C1, L1, 17, T)                                                # LOOP: back to shot 1
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film35.blend"))
print("film35 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "flowers", NF, "x(18.6)", round(XA, 1), "x(26)", round(tx(26), 1))
