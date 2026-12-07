# GLOAMRUN 3D Film 39 "Till It Strikes" (VERTICAL short, 27.5 s, pattern P4 THE RULE (as a command to you) + LOOK EXCHANGE, LOOP)
# Run INSIDE Blender on hush_lookdev.blend.
# Frame 0: its hum, then its lit bone mask bending down between steep roofs over the little train in a sleeping town square; the
# lit clock tower beside it (scale). Rook whispers the rule to YOU: "...Don't move till it strikes." + ROOK'S MOTIF (two key ticks +
# cap tap on D-F-A). The train stands still in the square at 11:59. The Hush walks round the square over the roofs and every window
# goes out where it passes. Rook's new move: the midnight bell is the loudest sound in town and the Hush eats sound - so on the
# strikes it will turn to the bell, and the wheels roll under the bell. It comes and bends over the loco: "...It's looking right at
# us." Lamps die -> ~1 s black + silence. LOOK EXCHANGE on three clock ticks (0.5 s each): Rook looks up (signal eye 0.35) / its lit
# face tilts, finger at its mouth / Rook copies it (head tilt + wing to beak): "...Shh. Yes. Got it." BONG - midnight: it turns to
# the tower and eats the bell (the clock face goes dark under its mask); on the strikes the train rolls away. Rook to us: "You
# didn't move! Same time tomorrow?" + the motif -> cut back to shot 1 (loop seam = the motif).
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film34"; os.makedirs(OUT, exist_ok=True)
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


# ---------------- clean previous build ----------------
for o in list(bpy.data.objects):
    if o.name.startswith(("S_", "L_", "Cam_", "T_", "V_", "Peek")): bpy.data.objects.remove(o, do_unlink=True)
for o in list(sc.collection.all_objects):
    if o.animation_data: o.animation_data_clear()
sc.timeline_markers.clear()
for n in ("HCam", "MoonDisc", "MaskLight", "WarmRim", "SignalGlow"):
    if n in O: bpy.data.objects.remove(O[n], do_unlink=True)
for o in list(bpy.data.objects):
    if o.name.startswith(("Rail", "GroundLetter")): o.hide_render = True; o.hide_viewport = True
rr = random.Random(3939)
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
def light(name, typ, energy, col, loc, parent=None, size=1.0, shadow=False):
    d = bpy.data.lights.new(name, typ); d.energy = energy; d.color = col
    if typ == "AREA": d.size = size
    if typ == "SPOT": d.spot_size = math.radians(55)
    try: d.use_shadow = shadow
    except Exception: pass
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc; o.parent = parent; return o
# ---------------- timing: the train stands still in the square; it moves only on the midnight strikes ----------------
STRIKES = [20.0, 21.0, 22.0, 23.0, 24.0, 25.0]                                    # the clock strikes twelve (first six on screen)
DARK0, DARK1 = 16.0, 17.0                                                          # ~1 s of black + silence (the rule test)
LX = [17.0, 17.5, 18.0]                                                            # LOOK EXCHANGE: three clock ticks
def vel(t):
    v = 0.0
    for tk in STRIKES[:3]:
        if tk <= t < tk + 0.6: v += 2.6 * math.sin(math.pi * (t - tk) / 0.6) * 0.8   # ~1.3 m per strike
    if t >= 22.6: v = 2.4 * min(1.0, (t - 22.6) / 1.2)
    return v
XS = [0.0]; DT = 1.0 / FPS / 4
for i in range(int(28.0 / DT) + 2): XS.append(XS[-1] + vel(i * DT) * DT)
def tx(t):
    if t >= LOOP_T: return 0.0
    i = min(len(XS) - 1, max(0, int(t / DT))); return XS[i]
# ---------------- world: a sleeping town square with steep roofs and a clock tower ----------------
G = O["Ground"]; G.location = (0, 0, -0.02); G.scale = (G.scale[0] * 9, G.scale[1] * 9, G.scale[2])
floorM = newM("S_Cobble", (0.13, 0.12, 0.11), rough=0.9)
G.data.materials.clear(); G.data.materials.append(floorM)
wallA = newM("S_WallA", (0.42, 0.36, 0.3), rough=0.9); wallB = newM("S_WallB", (0.3, 0.3, 0.33), rough=0.9)
roofM = newM("S_Roof", (0.07, 0.075, 0.1), rough=0.7); trimM = newM("S_Trim", (0.12, 0.09, 0.07), rough=1)
stoneM = newM("S_Stone", (0.36, 0.34, 0.32), rough=0.9)
railM = newM("S_RailM", (0.25, 0.25, 0.27), rough=0.4, metal=0.8); tie = newM("S_Tie", (0.06, 0.05, 0.045), rough=1)
X0, X1 = -140.0, 170.0
pboxes("S_Rails", railM, [(((X0 + X1) / 2, sd * 0.5, 0.05), (X1 - X0, 0.08, 0.06), (0, 0)) for sd in (-1, 1)])
pboxes("S_Ties", tie, [((x, 0, 0.0), (0.25, 1.4, 0.06), (0, 0)) for x in axis(X0, X1, 1.6)])
# windows: one material per 8 m band along x, so they go out band by band where the Hush passes (canon: lights die where it walks)
BANDS = list(range(-18, 19))                                                        # band k covers x in [4k-2, 4k+2)
WIN = {k: newM("S_Win%+d" % k, (1.0, 0.68, 0.32), emit=5.0, rough=0.5) for k in BANDS}
def band(x): return max(BANDS[0], min(BANDS[-1], int(math.floor((x + 2) / 4))))
HOUSES = []                                                                         # (cx, cy, w (x), d (y), h, facing -1/+1 = -y/+y facade)
def row(xa, xb, y0, facing, hmin=4.5, hmax=8.5):
    x = xa
    while x < xb:
        w = rr.uniform(3.6, 5.6)
        if x + w > xb: break
        d = rr.uniform(5.0, 7.0); h = rr.uniform(hmin, hmax)
        HOUSES.append((x + w / 2, y0 + (-facing) * d / 2, w, d, h, facing)); x += w + rr.uniform(0.0, 0.25)
row(-70, -16.5, 6.5, -1); row(16.5, 70, 6.5, -1)                                    # street rows on the +y side (facades face the line)
row(-70, -16.5, -6.5, 1); row(16.5, 70, -6.5, 1)                                    # street rows on the -y side
row(-34, 4.0, 19.5, -1, 5.5, 9.0); row(15.0, 40, 19.5, -1, 5.5, 9.0)                # back row behind the square (+y)
row(-36, 36, -20.0, 1, 5.0, 8.0)                                                    # far row behind the cameras (-y)
row(-30, -10, 29.0, -1, 7, 11); row(-6, 34, 29.0, -1, 7, 11)                        # a second roof line further back (silhouettes)
bmW = {"A": bmesh.new(), "B": bmesh.new()}; bmR = bmesh.new(); WITEMS = {k: [] for k in BANDS}; CHIM = []
for i, (cx, cy, w, d, h, fc) in enumerate(HOUSES):
    bmx = bmW["A" if i % 3 else "B"]
    g = bmesh.ops.create_cube(bmx, size=1.0)["verts"]; bmesh.ops.scale(bmx, vec=(w, d, h), verts=g); bmesh.ops.translate(bmx, vec=(cx, cy, h / 2), verts=g)
    rh = rr.uniform(2.6, 4.2)                                                       # steep roof, ridge along x
    v = [bmR.verts.new(p) for p in ((cx - w / 2 - 0.15, cy - d / 2 - 0.3, h), (cx + w / 2 + 0.15, cy - d / 2 - 0.3, h), (cx + w / 2 + 0.15, cy + d / 2 + 0.3, h),
                                     (cx - w / 2 - 0.15, cy + d / 2 + 0.3, h), (cx - w / 2 - 0.15, cy, h + rh), (cx + w / 2 + 0.15, cy, h + rh))]
    for f_ in ((v[0], v[1], v[5], v[4]), (v[2], v[3], v[4], v[5]), (v[0], v[4], v[3]), (v[1], v[2], v[5]), (v[0], v[3], v[2], v[1])): bmR.faces.new(f_)
    if rr.random() < 0.6: CHIM.append(((cx + rr.uniform(-w / 3, w / 3), cy + rr.uniform(-d / 4, d / 4), h + rh * 0.7), (0.5, 0.5, 1.6), (0, 0)))
    fy = cy + fc * d / 2 + fc * 0.03                                                # windows on the facade toward the line / square
    floors = max(1, int((h - 1.0) // 2.3))
    for fl in range(floors):
        z = 1.6 + fl * 2.3
        nw = max(1, int(w // 1.6))
        for k in range(nw):
            if rr.random() < 0.3: continue
            wx = cx - w / 2 + (k + 0.5) * w / nw
            WITEMS[band(wx)].append(((wx, fy, z), (0.62, 0.06, 0.95), (0, 0)))
mk("S_HousesA", bmW["A"], wallA); mk("S_HousesB", bmW["B"], wallB); mk("S_Roofs", bmR, roofM)
pboxes("S_Chimneys", stoneM, CHIM)
for k in BANDS:
    if WITEMS[k]: pboxes("S_Windows%+d" % k, WIN[k], WITEMS[k])
# the clock tower (rotated so the clock looks at the train)
TW = Vector((10.0, 13.0)); TROT = math.radians(-37)
NRM = Vector((math.sin(TROT), -math.cos(TROT), 0))                                  # clock face normal (toward the train)
TWR = empty("S_Tower", (TW.x, TW.y, 0)); TWR.rotation_euler = (0, 0, TROT)
mk("S_TowerBase", box(), stoneM, (0, 0, 9.0), scl=(3.2, 3.2, 18.0), parent=TWR)
mk("S_TowerTop", box(), stoneM, (0, 0, 18.6), scl=(3.6, 3.6, 1.2), parent=TWR)
mk("S_TowerBelfry", box(), trimM, (0, 0, 20.2), scl=(2.9, 2.9, 2.0), parent=TWR)
bmP = bmesh.new(); bmesh.ops.create_cone(bmP, cap_ends=True, cap_tris=False, segments=4, radius1=2.7, radius2=0.05, depth=6.0)
mk("S_TowerSpire", bmP, roofM, (0, 0, 24.2), rot=(0, 0, math.pi / 4), parent=TWR)
clockM = newM("S_ClockFace", (1.0, 0.9, 0.66), emit=3.0, rough=0.5)
CF = mk("S_ClockFace", cyl(1.25, 1.25, 0.08, 40), clockM, (0, -1.63, 16.0), rot=(math.pi / 2, 0, 0), parent=TWR)
mk("S_ClockRim", cyl(1.42, 1.42, 0.06, 40), trimM, (0, -1.61, 16.0), rot=(math.pi / 2, 0, 0), parent=TWR)
handM = newM("S_Hand", (0.02, 0.02, 0.02), rough=0.6)
PIV = empty("S_ClockPivot", (0, -1.7, 16.0), TWR)
MH = mk("S_MinHand", box(), handM, (0, 0, 0.5), scl=(0.07, 0.03, 1.0), parent=PIV)
HHp = empty("S_HourPivot", (0, -1.69, 16.0), TWR)
mk("S_HourHand", box(), handM, (0, 0, 0.33), scl=(0.1, 0.03, 0.66), parent=HHp); HHp.rotation_euler = (0, math.radians(-0.5), 0)
for t, a in ((0, -6), (STRIKES[0] - 0.05, -6), (STRIKES[0], 0), (LOOP_T - 0.042, 0), (LOOP_T, -6), (27.6, -6)):   # 11:59 -> 12:00 on the first strike
    key(PIV, "rotation_euler", F(t), math.radians(a), 1)
interp(PIV, "CONSTANT")
CLOCK_W = Vector((TW.x, TW.y, 0)) + NRM * 1.65 + Vector((0, 0, 16.0))
CLK = light("T_ClockGlow", "POINT", 220, (1.0, 0.85, 0.6), tuple(CLOCK_W + NRM * 1.2))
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
# ---------------- sky / moon (behind the Hush on the +y side) ----------------
EL = math.radians(24.0); AZ = math.radians(100)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.08, 0.1, 0.21, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.4; MK.data.color = (0.75, 0.82, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass
# ---------------- the Hush (approved model; only its place / lean / yaw / tilt / eye glow are animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
EAT = CLOCK_W + NRM * 2.0 + Vector((-NRM.y, NRM.x, 0)) * -2.5 + Vector((0, 0, -0.4))  # mask beside the clock face, in profile from the line
YAW_EAT = 58.0                                                                      # facing the clock face, turned a little toward the line
P0 = ((2.4, 3.6, 5.4), 50, -8, 0)                                                  # shot 1 / loop pose: bends down over the loco
HK = [(0, *P0), (2.99, *P0),
      (3.0, (-14.0, 13.0, 13.6), 6, -30, 0), (9.0, (-3.5, 12.0, 13.6), 8, -18, 0),   # walks round the back of the square
      (13.0, (0.2, 8.0, 10.6), 22, -10, 0), (14.8, (1.8, 4.0, 5.4), 52, -5, 0), (17.45, (1.7, 3.8, 5.1), 54, -5, 0),
      (17.7, (1.7, 3.8, 5.1), 54, -5, 10), (STRIKES[0], (1.7, 3.8, 5.1), 54, -5, 10),   # the tilt (LOOK EXCHANGE beat 2)
      (21.2, (4.6, 6.8, 12.0), 20, 70, 0), (22.6, tuple(EAT), 14, YAW_EAT, 0), (LOOP_T - 0.01, tuple(EAT + Vector((0, 0, -0.3))), 16, YAW_EAT, 0),
      (LOOP_T, *P0), (27.6, *P0)]
def hpose(t):
    for a, b in zip(HK, HK[1:]):
        if a[0] <= t <= b[0]:
            u = (t - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0; u = u * u * (3 - 2 * u)
            m = Vector(a[1]).lerp(Vector(b[1]), u); return m, a[2] + (b[2] - a[2]) * u, a[3] + (b[3] - a[3]) * u, a[4] + (b[4] - a[4]) * u
    return Vector(HK[-1][1]), HK[-1][2], HK[-1][3], HK[-1][4]
STEPS = [3.4 + 1.3 * k for k in range(8)]                                          # its footsteps round the square (3.4 ... 12.5)
HX = []
for f in range(1, END + 1):
    t = (f - 1) / FPS
    key(T, "location", f, Vector((tx(t), 0, 0)))
    m, ln, yw, rl = hpose(t); HX.append((t, m.x))
    if t < 3.0 or t >= LOOP_T: m = m + Vector((0, 0, -0.18 * math.sin(t * 1.4)))   # it breathes down at us
    if 3.0 <= t < 13.6:
        for tk in STEPS: m = m + Vector((0, 0, -0.4 * math.exp(-((t - tk) / 0.22) ** 2)))
    key(H, "location", f, base_for(m, ln, yw, rl)); key(H, "rotation_euler", f, Euler((math.radians(ln), math.radians(rl), math.radians(yw)), "XYZ"))
lin(T); lin(H)
mask_spot = light("T_MaskLight", "SPOT", 2400, (0.7, 0.85, 1.0), (0, 0, 0)); mask_spot.data.spot_size = math.radians(24)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = mask_spot.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
for t, l in ((0, (-5.0, -12.0, -3.0)), (21.0, (-5.0, -12.0, -3.0)), (21.05, (3.0, -2.0, -3.0)), (LOOP_T - 0.042, (3.0, -2.0, -3.0)), (LOOP_T, (-5.0, -12.0, -3.0))):
    key(mask_spot, "location", F(t), Vector(l))
interp(mask_spot, "CONSTANT")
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
# its eyes: dark at frame 0, OPEN at 0.8 s (after the hum); shut in the black; open again on the first look-exchange tick
EYES = [(0, 0), (0.7, 0), (1.0, 14), (15.8, 14), (DARK0, 0), (DARK1 - 0.042, 0), (DARK1, 14), (LOOP_T - 0.042, 14), (LOOP_T, 0), (LOOP_T + 0.7, 0), (27.6, 14)]
keyE(greenL, [(t, e * 11.5) for t, e in EYES])
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, k in EYES: gm.default_value = k; gm.keyframe_insert("default_value", frame=F(t))
interp(M("H_Green").node_tree)
# world light: everything black for the test second, moonlight back on the first tick
keyval(BGS, w.node_tree, [(0, 1.0), (DARK0, 0.0), (DARK1, 0.85), (STRIKES[0], 1.0), (27.6, 1.0)], "CONSTANT")
keyE(MK, [(0, 3.4), (DARK0, 0.0), (DARK1, 3.0), (STRIKES[0], 3.4), (27.6, 3.4)], "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(me_, moonM.node_tree, [(0, 6), (DARK0, 0), (DARK1, 6), (27.6, 6)], "CONSTANT")
for lt, e in ((mask_spot, 2400), (rim, 2600)):
    keyE(lt, [(0, e), (DARK0, 0), (DARK1, e), (27.6, e)], "CONSTANT")
keyE(O["Fill"], [(0, 45), (DARK0, 0), (DARK1, 25), (23.0, 45), (27.6, 45)], "CONSTANT")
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
# windows: each band goes out when the Hush comes within 7 m of it (from 3 s); bands near shot-1's pose are dark in shot 1 / the loop
def hx_at(t):
    return min(HX, key=lambda p: abs(p[0] - t))[1]
for k in BANDS:
    bx = k * 4.0; ks = [(0, 0.0 if abs(bx - 2.4) < 4.5 else 5.0), (3.0, 5.0)]
    off = None
    for t, x in HX:
        if t >= 3.4 and t < LOOP_T and abs(x - bx) < 4.5: off = t; break
    if off is None or off > DARK0:
        ks += [(DARK0, 0.0), (DARK1, 5.0)]
    if off is not None:
        ks += [(off, 5.0), (off + 0.08, 1.5), (off + 0.16, 4.0), (off + 0.3, 0.0)]
    ks += [(LOOP_T, ks[0][1]), (27.6, ks[0][1])]
    ks.sort(key=lambda p: p[0])
    keyval(WIN[k].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], WIN[k].node_tree, ks, "CONSTANT")
# the clock face: lit; black in the test second; it dims out under the Hush's mask while it eats the bell (21.6-23.0)
CK = [(0, 3.0), (DARK0, 0.0), (DARK1, 3.0), (21.6, 3.0), (22.2, 1.6), (22.6, 0.8), (23.0, 0.0), (LOOP_T, 3.0), (27.6, 3.0)]
keyval(clockM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], clockM.node_tree, CK)
keyE(CLK, [(t, 220 * v / 3.0) for t, v in CK])
# train lights: on at frame 0 (loop); they flicker and die as it bends over (15.0-16.0); back on as the train rolls away (23.0)
FLK = [(0, 1), (15.0, 1), (15.2, 0.3), (15.35, 1), (15.55, 0.15), (15.7, 0.7), (DARK0, 0), (23.0, 0), (23.3, 1), (27.6, 1)]
keyE(HL, [(t, 1100 * k) for t, k in FLK]); keyE(OURS, [(t, 70 * k) for t, k in FLK]); keyE(FIRE, [(t, 25 * max(k, 0.0)) for t, k in FLK])
fe = FIREM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(fe, FIREM.node_tree, [(t, 12 * k + 0.0) for t, k in FLK])
# Rook's signal eye: 1.0 (60) normally; dimmed to 0.35 (21) from the flicker through the look exchange; back on the strikes
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
SE = [(0, 60), (15.6, 60), (15.9, 21), (STRIKES[0] + 0.4, 21), (STRIKES[0] + 0.8, 60), (27.6, 60)]
keyE(SIGL, [(t, e / 15.0) for t, e in SE])
keyval(se, M("H_Signal").node_tree, SE)
# ---------------- ROOK'S MOTIF (same 1 s every time): two ticks of his back key + one wing tap on his cap brim (D-F-A) ----------------
MOTIF = [1.25, LOOP_T - 1.0]
TICK = sorted([m for m0 in MOTIF for m in (m0, m0 + 0.25)])
def key_angle(t):
    return -0.5 * t - math.radians(32) * sum(1 for tk in TICK if tk <= t)
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1): key(o, "rotation_euler", f, key_angle((f - 1) / FPS), 0)
    interp(o, "CONSTANT")
WR = O["R_Wing-1"]; WL = O["R_Wing1"]                                               # Rook faces -y: his right wing is -x
WR0 = WR.location.copy(); WRr = WR.rotation_euler.copy()
TAP_LOC = Vector((-0.35, 0.02, 1.0)); TAP_ROT = Euler((0.1, 0.5, 0.0), "XYZ")
SHH_LOC = Vector((-0.1, -0.3, 0.86)); SHH_ROT = Euler((0.55, 0.45, 0.0), "XYZ")    # LOOK EXCHANGE beat 3: wing to beak
def wing_key(t, loc, rot):
    key(WR, "location", F(t), loc); key(WR, "rotation_euler", F(t), Euler(rot, "XYZ"))
wing_key(0, WR0, Vector(WRr))
for m0 in MOTIF:
    a = m0 + 0.42
    for t, up, dip in ((a, 0, 0), (a + 0.12, 1, 0), (a + 0.2, 1, 1), (a + 0.28, 1, 0), (a + 0.36, 1, 1), (a + 0.5, 1, 0), (a + 0.64, 0, 0)):
        wing_key(t, WR0.lerp(TAP_LOC, up) + Vector((0, 0, -0.04 * dip)), Vector(WRr).lerp(Vector(TAP_ROT), up))
    if m0 == MOTIF[0]:
        wing_key(LX[2] - 0.02, WR0, Vector(WRr)); wing_key(LX[2] + 0.18, SHH_LOC, Vector(SHH_ROT))
        wing_key(STRIKES[0] - 0.1, SHH_LOC, Vector(SHH_ROT)); wing_key(STRIKES[0] + 0.3, WR0, Vector(WRr))
for sd, wg in ((-1, WR), (1, WL)):                                                  # a small "yes!" with both wings on "You didn't move!"
    r0 = wg.rotation_euler.copy() if wg is WL else Euler(WRr, "XYZ")
    for t, a in ((23.85, 0), (24.05, 0.9), (24.6, 0.9), (24.8, 0)):
        key(wg, "rotation_euler", F(t), Euler((r0[0], r0[1] + sd * a * 0.6, r0[2]), "XYZ"))
lin(WR); lin(WL)
# Rook's body turns to face the Hush for the look exchange (58 -> 168 deg), head straight then
for t, rz_ in ((0, 58), (15.7, 58), (16.0, 168), (STRIKES[0] + 0.3, 168), (STRIKES[0] + 0.7, 58), (27.6, 58)):
    key(R, "rotation_euler", F(t), math.radians(rz_), 2)
# head: -10 = to the shot-1 camera (us), 110 = the Hush side, -17 = Cam_03, 0 = straight (body faces the Hush), -11 = end camera
for t, rz_ in ((0, -10), (2.9, -10), (3.2, 110), (6.6, 110), (6.7, -17), (8.6, -17), (9.0, 60), (10.0, 110), (13.0, 110), (15.7, 105),
               (16.0, 0), (STRIKES[0] + 0.3, 0), (STRIKES[0] + 0.7, 60), (23.6, 60), (23.8, -11), (LOOP_T - 0.042, -11), (LOOP_T, -10), (27.6, -10)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
for t, rx in ((0, 0), (13.6, 0), (14.0, -14), (15.9, -14), (16.0, -20), (STRIKES[0] + 0.2, -20), (STRIKES[0] + 0.6, 0), (27.6, 0)):   # looks UP at its face
    key(HP, "rotation_euler", F(t), math.radians(rx), 0)
for t, ry in ((0, 0), (LX[2], 0), (LX[2] + 0.2, -11), (STRIKES[0] - 0.1, -11), (STRIKES[0] + 0.2, 0), (27.6, 0)):   # beat 3: he copies its tilt
    key(HP, "rotation_euler", F(t), math.radians(ry), 1)
interp(HP)
for f in range(1, END, 12):
    key(R, "location", f, 0.62 + (0.012 if (f // 12) % 2 else 0.0), 2)
for t, z in ((23.8, 0.62), (23.95, 0.7), (24.1, 0.6), (24.25, 0.62)): key(R, "location", F(t), z, 2)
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
cam("Cam_01", 0, C1, L1, 17, T)                                                    # money shot: its mask bending down between the roofs, clock lit
cam("Cam_02", 3.0, (6.0, -8.0, 1.3), (-8.0, 12.0, 8.0), 18)                      # wide: the train still in the square, it walks round over the roofs
cam("Cam_03", 6.6, (2.3, -1.8, 1.35), (0.5, 0.3, 1.35), 30, T)                     # Rook: "We roll under the bell."
cam("Cam_04", 10.0, (-9.5, -1.9, 0.8), (-1.0, 6.0, 5.0), 18, T)                    # low behind the car: it comes across the square
cam("Cam_05", 13.0, (6.8, -2.2, 0.55), (1.0, 3.4, 4.2), 17, T)                     # low ahead: its face comes down over the loco
cam("Cam_06", DARK0, (0.95, 1.45, 2.35), (0.6, 0.0, 1.55), 40, T)                  # black... tick 1: Rook looks up (signal eye 0.35)
cam("Cam_07", LX[1], (1.1, -0.5, 1.4), (1.7, 3.8, 5.1), 17, T)                     # tick 2: its lit face tilts, finger at its mouth
cam("Cam_08", LX[2], (0.95, 1.75, 2.05), (0.6, 0.0, 1.4), 32, T)                    # tick 3: Rook copies it - tilt + wing to beak
cam("Cam_09", STRIKES[0], (6.0, -9.0, 1.0), (6.5, 8.0, 9.5), 15)                    # BONG: it turns to the tower and eats the bell; the train rolls
cam("Cam_10", 23.8, (2.5, -1.75, 1.25), (0.6, 0, 1.4), 32, T)                       # Rook to us: "You didn't move! Same time tomorrow?" + motif
cam("Cam_11", LOOP_T, C1, L1, 17, T)                                                # LOOP: back to shot 1
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film34.blend"))
print("film34 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "houses", len(HOUSES), "x(26)", round(tx(26), 1))
