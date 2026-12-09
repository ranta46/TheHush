# GLOAMRUN 3D Film 41 "Not One Flame" (VERTICAL short, 27.5 s, P4 THE RULE (statement + find task) + THE SMALL THING HE PROTECTS
# + THE WARNING YOU MISSED + SIGNATURE EYE, LOOP). Run INSIDE Blender on hush_lookdev.blend.
# Frame 0: its low hum, then its lit bone mask bending over an old bare apple orchard and the little train. Behind it, ONE far
# lantern blinks out at 0.45 s - nobody reacts (the warning). Hook "Lights out? Not one flame." / ask "Spot the first warning."
# Wide: hanging orchard lanterns die row by row, far -> near, as the Hush walks in. Rook carries a tiny candle for the passengers
# ("One small flame. For you."). The head lamp dies; he cups the flame under both wings - black and silent ~1 s. Light: its face
# right above. "...That was the warning." It searches the trees for light; wings shut ("Wings shut. Not one flame."); signal-eye
# macro dims 1.0 -> 0.35. It walks on. He opens his wings: the flame is still alive - the lamps are relit from it. "Still lit!
# Ride again tomorrow?" -> cut back to shot 1, where the far lantern blinks out again (the rewatch finds the warning).
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film36"; os.makedirs(OUT, exist_ok=True)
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
rr = random.Random(4141)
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
WARN = 0.45                                                                         # THE WARNING YOU MISSED: one far lantern blinks out
LGRP = [4.4, 5.6, 6.8, 8.0, 9.0]                                                    # orchard lanterns die row by row, far -> near
LAMP_OUT = 9.35                                                                     # the head lamp + fire die; only Rook's tiny flame is left
CUP = 9.6                                                                           # Rook cups the flame under both wings
DARK0, DARK1 = 9.95, 11.0                                                           # ~1 s black + silence (it passes over)
OPEN = 21.8                                                                         # wings open: the flame is still alive
RELIT = 22.7                                                                        # lamps relit from the little flame
def vel(t):
    if t < DARK0: return 1.1                                                        # creeping, steam off
    if t < RELIT: return 0.4                                                        # gliding dark
    return 0.4 + 2.6 * min(1.0, (t - RELIT) / 1.2)                                  # away, lamps on
XS = [0.0]; DT = 1.0 / FPS / 4
for i in range(int(28.0 / DT) + 2): XS.append(XS[-1] + vel(i * DT) * DT)
def tx(t):
    if t >= LOOP_T: return 0.0
    i = min(len(XS) - 1, max(0, int(t / DT))); return XS[i]

# ---------------- world: an old bare apple orchard with hanging lanterns ----------------
G = O["Ground"]; G.location = (0, 0, -0.02); G.scale = (G.scale[0] * 9, G.scale[1] * 9, G.scale[2])
grassM = newM("S_Grass", (0.05, 0.065, 0.045), rough=1.0)
G.data.materials.clear(); G.data.materials.append(grassM)
railM = newM("S_RailM", (0.25, 0.25, 0.27), rough=0.4, metal=0.8); tie = newM("S_Tie", (0.06, 0.05, 0.045), rough=1)
X0, X1 = -140.0, 170.0
pboxes("S_Rails", railM, [(((X0 + X1) / 2, sd * 0.5, 0.05), (X1 - X0, 0.08, 0.06), (0, 0)) for sd in (-1, 1)])
pboxes("S_Ties", tie, [((x, 0, 0.0), (0.25, 1.4, 0.06), (0, 0)) for x in axis(X0, X1, 1.6)])
barkM = newM("S_Bark", (0.075, 0.06, 0.05), rough=0.95)
appleM = newM("S_Apple", (0.42, 0.06, 0.04), rough=0.6)
bmT, bmA = bmesh.new(), bmesh.new()
def limb(a, b, r1, r2):
    d = b - a; L = d.length
    g = bmesh.ops.create_cone(bmT, cap_ends=False, segments=5, radius1=r1, radius2=r2, depth=L)["verts"]
    q = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
    bmesh.ops.transform(bmT, matrix=Matrix.Translation((a + b) / 2) @ q, verts=g)
HANG = []                                                                           # (world point, row distance) where lanterns hang
def tree(x, y, s, hang=False):
    base = Vector((x, y, 0)); top = base + Vector((rr.uniform(-0.3, 0.3), rr.uniform(-0.3, 0.3), 1.5 * s))
    limb(base, top, 0.2 * s, 0.13 * s)
    for k in range(5):
        a = k * 2 * math.pi / 5 + rr.uniform(-0.4, 0.4)
        tip = top + Vector((math.cos(a) * 1.6 * s, math.sin(a) * 1.6 * s, rr.uniform(0.9, 1.7) * s))
        limb(top, tip, 0.1 * s, 0.03 * s)
        for j in range(2):
            mid = top.lerp(tip, 0.55 + 0.25 * j)
            tw = mid + Vector((rr.uniform(-0.8, 0.8) * s, rr.uniform(-0.8, 0.8) * s, rr.uniform(0.3, 0.9) * s))
            limb(mid, tw, 0.035 * s, 0.01 * s)
            if rr.random() < 0.25:
                g = bmesh.ops.create_icosphere(bmA, subdivisions=1, radius=0.07 * s)["verts"]
                bmesh.ops.translate(bmA, vec=tw - Vector((0, 0, 0.08)), verts=g)
        if hang and k == 0:
            HANG.append(top.lerp(tip, 0.7) - Vector((0, 0, 0.5)))
NT = 0
for x in axis(-56.0, 70.0, 4.6):
    for sd in (-1, 1):
        for row, y in enumerate(axis(4.6, 40.0, 4.4)):
            if (sd < 0 and y < 13.0) or (sd > 0 and y < 7.0): continue                                        # keep the camera side of the line open (wide cameras stand there)
            tree(x + rr.uniform(-0.6, 0.6), sd * (y + rr.uniform(-0.5, 0.5)), rr.uniform(1.15, 1.5), hang=(sd > 0 and row < 6 and rr.random() < 0.85)); NT += 1
mk("S_Trees", bmT, barkM); mk("S_Apples", bmA, appleM)
hillM = newM("S_Hill", (0.035, 0.04, 0.06), rough=1)
for i, (hx, hy, s, hz) in enumerate(((-120, 180, 90, 22), (10, 230, 120, 30), (150, 190, 80, 20), (90, -200, 110, 26), (-60, -220, 90, 22))):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=1.0)
    mk("S_Hill%d" % i, bm, hillM, (hx, hy, -hz * 0.3), scl=(s, s * 0.6, hz), smooth=True)
# hanging orchard lanterns (emission only - no light objects): 5 groups die row by row; ONE far lantern is the warning
LGM = [newM("S_Lant%d" % g, (1.0, 0.7, 0.32), emit=6.0, rough=0.5) for g in range(5)]
WARNM = newM("S_LantWarn", (1.0, 0.7, 0.32), emit=9.0, rough=0.5)
for m_ in LGM + [WARNM]:
    m_.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.2, 0.13, 0.06, 1)   # a dead lantern is dark paper
capM = newM("S_LantCap", (0.08, 0.07, 0.06), rough=0.8)
groups = [[] for _ in range(5)]
HV = sorted([p for p in HANG if -20 < p.x < 44], key=lambda p: -p.y)
for i, p in enumerate(HV): groups[min(4, i * 5 // max(1, len(HV)))].append(p)   # far rows first
for g, pts in enumerate(groups):
    if pts:
        pboxes("S_Lanterns%d" % g, LGM[g], [((p.x, p.y, p.z), (0.42, 0.42, 0.56), (0, 0)) for p in pts])
        pboxes("S_LantCaps%d" % g, capM, [((p.x, p.y, p.z + 0.35), (0.48, 0.48, 0.1), (0, 0)) for p in pts])
WL = Vector((-3.2, 13.0, 3.2))                                                      # the warning lantern (visible in shot 1 and shot 2)
pboxes("S_LantWarn", WARNM, [((WL.x, WL.y, WL.z), (0.36, 0.36, 0.5), (0, 0))])
pboxes("S_LantWarnCap", capM, [((WL.x, WL.y, WL.z + 0.32), (0.42, 0.42, 0.1), (0, 0)), ((WL.x, WL.y, WL.z + 1.6), (0.04, 0.04, 2.6), (0, 0))])
bmT, bmA = bmesh.new(), bmesh.new(); tree(WL.x - 1.4, WL.y + 0.3, 1.6); mk("S_WarnTree", bmT, barkM); bmA.free()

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
# the small thing he protects: a tiny candle stub on a brass dish, held in front of his chest (a PROP, not part of his model)
brassM = newM("T_CandleDish", (0.75, 0.55, 0.2), rough=0.35, metal=0.9)
waxM = newM("T_Wax", (0.92, 0.88, 0.78), emit=0.4, rough=0.6)
FLM = newM("T_Flame", (1.0, 0.62, 0.2), emit=40)
CP = Vector((0, -0.33, 0.40))
mk("T_CandleDish", cyl(0.07, 0.06, 0.015, 16), brassM, CP, parent=R)
mk("T_Candle", cyl(0.022, 0.022, 0.08, 12), waxM, CP + Vector((0, 0, 0.045)), parent=R)
bmF = bmesh.new(); bmesh.ops.create_uvsphere(bmF, u_segments=10, v_segments=6, radius=0.02)
FLO = mk("T_FlameO", bmF, FLM, CP + Vector((0, 0, 0.11)), scl=(1, 1, 1.9), parent=R, smooth=True)
CANDL = light("T_CandleGlow", "POINT", 5, (1.0, 0.6, 0.25), CP + Vector((0, 0.0, 0.16)), R)
CANDL.data.shadow_soft_size = 0.03
# LANTERNFOLD egg (new place): tucked in an apple crate on the far front corner of Rook's car
crateM = newM("S_Crate", (0.32, 0.22, 0.12), rough=0.9)
mk("T_Crate", box(), crateM, (1.45, 0.34, 0.72), scl=(0.3, 0.24, 0.16), parent=T)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (1.45, 0.34, 0.72), size=0.17); EGG.parent = T
except Exception as e:
    print("egg failed", e)

# ---------------- sky / moon ----------------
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

# ---------------- the Hush (approved model; only place / lean / yaw / tilt / eye glow are animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
P0 = ((2.6, 3.8, 5.5), 50, -8, 0)                                                  # shot 1 / loop pose: bends down over the train
XA = tx(18.6)
HK = [(0, *P0), (2.99, *P0),
      (3.0, (-30.0, 34.0, 13.6), 6, 30, 0), (LGRP[2], (-18.0, 26.0, 13.6), 8, 25, 0),        # far across the orchard, walking in
      (LAMP_OUT, (tx(LAMP_OUT) - 6.0, 14.0, 12.0), 18, 10, 0),
      (DARK0, (tx(DARK0) - 1.0, 8.0, 9.0), 32, -5, 0),
      (DARK1, (tx(DARK1) + 1.7, 4.2, 5.8), 48, -6, 0), (12.9, (tx(12.9) + 1.8, 4.0, 5.6), 50, -6, 0),   # right above
      (14.0, (tx(14.0) + 4.5, 5.5, 6.6), 40, -30, 0), (15.0, (tx(15.0) - 0.5, 5.0, 6.2), 42, 20, 0),      # searching for light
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
# its eyes: dark at frame 0, OPEN at 0.8 s (after the hum); shut in the black, open with the light
EYES = [(0, 0), (0.7, 0), (1.0, 14), (DARK0 - 0.04, 16), (DARK0, 0), (DARK1 - 0.042, 0), (DARK1, 16),
        (LOOP_T - 0.042, 14), (LOOP_T, 0), (LOOP_T + 0.7, 0), (27.6, 14)]
keyE(greenL, [(t, e * 11.5) for t, e in EYES])
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, k in EYES: gm.default_value = k; gm.keyframe_insert("default_value", frame=F(t))
interp(M("H_Green").node_tree)
# world light: everything black for the second it passes over, moonlight back after
keyval(BGS, w.node_tree, [(0, 1.0), (DARK0, 0.0), (DARK1, 1.0), (27.6, 1.0)], "CONSTANT")
keyE(MK, [(0, 3.6), (DARK0, 0.0), (DARK1, 3.6), (27.6, 3.6)], "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(me_, moonM.node_tree, [(0, 6), (DARK0, 0), (DARK1, 6), (27.6, 6)], "CONSTANT")
for lt, e in ((mask_spot, 2400), (rim, 2600)):
    keyE(lt, [(0, e), (DARK0, 0), (DARK1, e), (27.6, e)], "CONSTANT")
keyE(O["Fill"], [(0, 45), (DARK0, 0), (DARK1, 30), (RELIT, 45), (27.6, 45)], "CONSTANT")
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
# the warning: one far lantern blinks out at 0.45 s and nobody reacts (same at the loop seam, so the rewatch finds it)
wq = WARNM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(wq, WARNM.node_tree, [(0, 9.0), (WARN, 9.0), (WARN + 0.08, 2.0), (WARN + 0.16, 6.0), (WARN + 0.25, 0.0),
                             (LOOP_T - 0.01, 0.0), (LOOP_T, 9.0), (LOOP_T + WARN, 9.0), (LOOP_T + WARN + 0.08, 2.0), (LOOP_T + WARN + 0.16, 6.0), (LOOP_T + WARN + 0.25, 0.0)], "CONSTANT")
# the orchard lanterns die row by row, far -> near (lit again at the loop seam = frame 0)
for g, t0 in enumerate(LGRP):
    q = LGM[g].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(q, LGM[g].node_tree, [(0, 6.0), (t0, 6.0), (t0 + 0.07, 1.5), (t0 + 0.14, 4.0), (t0 + 0.22, 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, 6.0), (27.6, 6.0)], "CONSTANT")
if EGG is not None:
    pq = M("LF_Paper").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(pq, M("LF_Paper").node_tree, [(0, 3.0), (LAMP_OUT, 3.0), (LAMP_OUT + 0.05, 0.0), (RELIT, 0.0), (RELIT + 0.05, 3.0), (27.6, 3.0)], "CONSTANT")
# train lights: on at frame 0; flicker and die at 9.35; relit from his little flame at 22.7
FLK = [(0, 1), (LAMP_OUT - 0.25, 1), (LAMP_OUT - 0.17, 0.3), (LAMP_OUT - 0.1, 0.8), (LAMP_OUT, 0), (RELIT, 0), (RELIT + 0.12, 0.5), (RELIT + 0.3, 1), (27.6, 1)]
keyE(HL, [(t, 1100 * k) for t, k in FLK]); keyE(OURS, [(t, 70 * k) for t, k in FLK]); keyE(FIRE, [(t, 25 * max(k, 0.05)) for t, k in FLK])
fe = FIREM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(fe, FIREM.node_tree, [(t, 12 * max(k, 0.05)) for t, k in FLK])
# the little flame: lit; hidden inside his wings from CUP (a faint glow between the feathers after the black); alive again at OPEN
CF = [(0, 5.0), (CUP, 5.0), (CUP + 0.3, 0.6), (DARK0, 0.0), (DARK1, 0.25), (OPEN, 0.25), (OPEN + 0.3, 6.0), (27.6, 5.0)]
keyE(CANDL, CF)
fq = FLM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(fq, FLM.node_tree, [(t, e * 8) for t, e in CF])
for f in range(1, END + 1, 3):                                                      # the flame flickers a little
    t = (f - 1) / FPS
    key(FLO, "scale", f, 1.6 + 0.35 * math.sin(t * 17.0) * math.sin(t * 5.3), 2)
# Rook's signal eye: 1.0 (60); out in the black; back at 1.6 (96) - danger; the macro dims it 1.0 -> 0.35 (21); back on at RELIT
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
SE = [(0, 60), (DARK0 - 0.04, 60), (DARK0, 0), (DARK1, 96), (16.9, 96), (17.2, 60), (18.2, 21), (RELIT, 21), (RELIT + 0.2, 60), (27.6, 60)]
keyE(SIGL, [(t, e / 15.0) for t, e in SE])
keyval(se, M("H_Signal").node_tree, SE)

# ---------------- ROOK: holds the flame, cups it under both wings, opens them ----------------
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1, 2): key(o, "rotation_euler", f, -0.5 * (f - 1) / FPS, 0)
    lin(o)
WR = O["R_Wing-1"]; WL_ = O["R_Wing1"]                                              # Rook faces -y: his right wing is -x
W0 = {-1: (WR.location.copy(), WR.rotation_euler.copy()), 1: (WL_.location.copy(), WL_.rotation_euler.copy())}
def hold(sd): return W0[sd][0] + Vector((-sd * 0.04, -0.1, 0.0)), Vector(W0[sd][1])                       # wings a little forward, round the dish
def cup(sd): return Vector((sd * 0.11, -0.47, 0.48)), Vector((W0[sd][1][0], W0[sd][1][1], -sd * math.radians(72)))   # a closed shell in front of the flame
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, hold(sd)); wkey(sd, CUP, hold(sd)); wkey(sd, CUP + 0.3, cup(sd))
    wkey(sd, OPEN, cup(sd)); wkey(sd, OPEN + 0.4, hold(sd))
    yes = (hold(sd)[0], hold(sd)[1] + Vector((0, sd * 0.5, 0)))                    # a small "yes!" on "Still lit!"
    for t, lr in ((23.5, hold(sd)), (23.7, yes), (24.2, yes), (24.4, hold(sd))): wkey(sd, t, lr)
    wkey(sd, 27.6, hold(sd))
lin(WR); lin(WL_)
BK = O["R_Beak"]; BR0 = BK.rotation_euler[0]
for t, k in ((0, 0), (27.6, 0)): key(BK, "rotation_euler", F(t), BR0 - math.radians(8) * k, 0)
# head yaw: -10 = shot-1 camera (us), 110 = the Hush side, -17 = Rook cameras, 105 = up at its face, -11 = end camera
for t, rz_ in ((0, -10), (2.9, -10), (3.2, 110), (5.9, 110), (6.1, -17), (DARK1 - 0.01, -17), (DARK1, -15), (12.8, -15), (13.0, 105),
               (15.0, 105), (15.2, -17), (23.2, -17), (23.4, -11), (LOOP_T - 0.042, -11), (LOOP_T, -10), (27.6, -10)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
# head pitch: looks down at the flame he hides; up at its face; down again into his wings
for t, rx in ((0, 0), (6.1, 0), (6.4, 18), (8.4, 18), (8.6, 0), (DARK1, -4), (12.8, -4), (13.0, -16), (15.0, -16), (15.2, 22),
              (16.8, 22), (16.9, 0), (18.6, 0), (18.7, 22), (OPEN + 0.5, 22), (23.2, 0), (27.6, 0)):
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
C1 = (1.55, -2.6, 0.7); L1 = (1.1, 1.6, 3.3)
cam("Cam_01", 0, C1, L1, 17, T)                                                    # money shot: its mask over the orchard; far lantern blinks out
cam("Cam_02", 3.0, (8.0, -4.0, 3.6), (-4.0, 12.0, 4.2), 18)                      # wide: the orchard lanterns, the train creeping, it walks far off
cam("Cam_03", 6.0, (2.1, -2.0, 1.3), (0.6, 0.1, 1.15), 28, T)                     # Rook with his tiny flame: "One small flame. For you."
cam("Cam_04", 8.6, (1.95, -1.65, 1.3), (0.6, 0.0, 1.12), 30, T)                    # close: last lanterns die, the head lamp dies, he cups the flame
cam("Cam_05", DARK0, (1.3, -1.7, 0.85), (1.0, 1.2, 3.0), 18, T)                    # black... light: its face right above, "...That was the warning."
cam("Cam_06", 12.9, (-3.0, -2.45, 0.5), (2.5, 5.0, 6.0), 16, T)                    # low under the trees: it searches for light
cam("Cam_07", 15.0, (2.0, -1.75, 1.25), (0.6, 0.0, 1.12), 28, T)                      # Rook, wings shut round the flame: "Wings shut. Not one flame."
EYEC = cam("Cam_08", 16.9, (-0.35, -1.25, 0.1), (-0.11, -0.2, 0.08), 40, HP)         # SIGNATURE EYE macro: 1.0 -> 0.35
cam("Cam_09", 18.6, (XA + 11.0, -8.0, 7.5), (XA - 2.0, 5.0, 4.0), 18)             # wide high: it walks past the dark train and on
cam("Cam_10", 21.6, (2.0, -1.75, 1.25), (0.6, 0.0, 1.1), 28, T)                   # wings open: the flame is alive; lamps relit
cam("Cam_11", 23.4, (2.5, -1.75, 1.25), (0.6, 0, 1.25), 32, T)                     # Rook to us: "Still lit! Ride again tomorrow?"
cam("Cam_12", LOOP_T, C1, L1, 17, T)                                                # LOOP: back to shot 1 (the warning again)
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film36.blend"))
print("film36 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "trees", NT, "lantern groups", [len(g) for g in groups], "x(18.6)", round(XA, 1), "x(26)", round(tx(26), 1))
