# GLOAMRUN 3D Film 43 "Seven Steps" (VERTICAL short, 27.5 s, P4 THE RULE + MONSTER-MOVIE BREACH OPENING + IT MOVES WHEN THE LAMP
# BLINKS + ROOK'S HMPH + SIGNATURE EYE, LOOP). Run INSIDE Blender on hush_lookdev.blend.
# INSIDE the warm lit passenger car (the safe room). Frame 0: its low hum; its lit bone mask fills a frosted window from OUTSIDE, Rook
# small in the aisle in front of it. Rule: the Hush NEVER moves while Rook's red signal lamp is lit. 0.8 s the lamp stutters dark for
# 0.15 s - lit again, the mask is closer + one footstep boom (step 1). Blink 2: head already tipped down. Blink 3: finger already at its
# mouth. Rook puts the car lamps out (steps 4-6, blinks faster). Peak: the lamp stays dark - silence - step 7 boom in the black; light:
# eye macro 0.35, the mask right at the glass behind him, "...Don't move." One last blink: the window is empty. "Hmph. Too slow."
# "...Was it too slow?" Lamps back on. "Seven steps. Did you get seven?" -> cut back to shot 1 (loop seam = the 0.8 s blink).
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film38"; os.makedirs(OUT, exist_ok=True)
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
def keyE(lt, ks, mode="LINEAR"):
    for t, e in ks: lt.data.energy = e; lt.data.keyframe_insert("energy", frame=F(t))
    interp(lt.data, mode)
def keyval(sock, idb, ks, mode="LINEAR"):
    for t, v in ks: sock.default_value = v; sock.keyframe_insert("default_value", frame=F(t))
    interp(idb, mode)

# ---------------- clean previous build ----------------
for o in list(bpy.data.objects):
    if o.name.startswith(("S_", "L_", "Cam_", "T_", "V_", "Peek", "LF_")): bpy.data.objects.remove(o, do_unlink=True)
for o in list(sc.collection.all_objects):
    if o.animation_data: o.animation_data_clear()
sc.timeline_markers.clear()
for n in ("HCam", "MoonDisc", "MaskLight", "WarmRim", "SignalGlow"):
    if n in O: bpy.data.objects.remove(O[n], do_unlink=True)
for o in list(bpy.data.objects):                                                    # we are INSIDE a car: hide the toy train outside + rails
    if o.name.startswith(("Rail", "GroundLetter", "Car", "Cab", "Wheel", "Boiler", "Stack", "Lamp")) and not o.name.startswith("CarI"):
        o.hide_render = True; o.hide_viewport = True
rr = random.Random(4343)
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rot in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[0], 3, "X") @ Matrix.Rotation(rot[1], 3, "Z"), verts=g)
        bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)

# ---------------- timing ----------------
STEPS = [0.8, 2.0, 3.0, 6.6, 8.0, 9.2]                                              # each = a blink of his lamp; lit again, it is closer + boom
STEP7 = 10.6                                                                        # in the black
LOFF = [5.0, 7.2, 8.6]                                                              # Rook puts the 3 car lamps out
DARK0, DARK1 = 9.9, 11.0                                                            # his lamp stays dark: silence; step 7 boom at 10.6
GONE = 14.2                                                                         # one last blink: the window is empty
RELIT = 20.0                                                                        # car lamps back on
BL = 0.15                                                                           # blink length
BLINKS = STEPS + [GONE, LOOP_T + 0.8]

# ---------------- the car interior (Rook-sized passenger car: floor z=0, window wall y=+W) ----------------
W = 1.6; CL = 7.5; CH = 3.4                                                          # half width, half length, height
WX = [-4.8, -2.4, 0.0, 2.4, 4.8]; WZ0, WZ1 = 0.8, 2.8; WW = 1.5                     # windows on BOTH walls
wood = newM("S_Wood", (0.2, 0.08, 0.04), rough=0.55); woodD = newM("S_WoodDark", (0.09, 0.04, 0.02), rough=0.6)
floorM = newM("S_Floor", (0.13, 0.07, 0.04), rough=0.7); ceilM = newM("S_Ceil", (0.42, 0.33, 0.2), rough=0.8)
velvet = newM("S_Velvet", (0.05, 0.16, 0.1), rough=0.95); brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9)
frost = newM("S_Frost", (0.75, 0.85, 0.95), emit=0.25, rough=0.9)
pboxes("S_Floor", floorM, [((0, 0, -0.05), (2 * CL, 2 * W + 0.4, 0.1), (0, 0))])
pboxes("S_Ceiling", ceilM, [((0, 0, CH + 0.05), (2 * CL, 2 * W + 0.4, 0.1), (0, 0))])
pboxes("S_Ribs", woodD, [((x, 0, CH - 0.04), (0.12, 2 * W, 0.1), (0, 0)) for x in (-6, -3.6, -1.2, 1.2, 3.6, 6)])
pboxes("S_Ends", wood, [((sx * CL, 0, CH / 2), (0.1, 2 * W + 0.4, CH + 0.2), (0, 0)) for sx in (-1, 1)])
WALL = []
for sy in (-1, 1):
    y = sy * (W + 0.05)
    WALL.append(((0, y, WZ0 / 2), (2 * CL, 0.1, WZ0), (0, 0)))                      # below the windows
    WALL.append(((0, y, (WZ1 + CH) / 2), (2 * CL, 0.1, CH - WZ1), (0, 0)))           # above
    xs = [-CL] + sum([[x - WW / 2, x + WW / 2] for x in WX], []) + [CL]
    for a, b in zip(xs[0::2], xs[1::2]):
        WALL.append((((a + b) / 2, y, (WZ0 + WZ1) / 2), (b - a, 0.1, WZ1 - WZ0), (0, 0)))
pboxes("S_Walls", wood, WALL)
FR = []
for sy in (-1, 1):
    y = sy * (W - 0.0)
    for x in WX:
        FR += [((x, y, WZ0 - 0.03), (WW + 0.16, 0.14, 0.08), (0, 0)), ((x, y, WZ1 + 0.03), (WW + 0.16, 0.14, 0.08), (0, 0)),
               ((x - WW / 2 - 0.04, y, (WZ0 + WZ1) / 2), (0.08, 0.14, WZ1 - WZ0), (0, 0)), ((x + WW / 2 + 0.04, y, (WZ0 + WZ1) / 2), (0.08, 0.14, WZ1 - WZ0), (0, 0)),
               ((x, y, WZ0 + (WZ1 - WZ0) * 0.62), (WW, 0.06, 0.05), (0, 0))]          # a thin glazing bar
pboxes("S_Frames", brass, FR)
FRO = []                                                                            # frost in the window corners (small pale crystals)
for sy in (-1, 1):
    for x in WX:
        for cx, cz in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            for k in range(6):
                u = rr.uniform(0, 0.28); v = rr.uniform(0, 0.28 - u)
                FRO.append(((x + cx * (WW / 2 - 0.02 - u), sy * (W - 0.03), (WZ0 + 0.02 + v) if cz < 0 else (WZ1 - 0.02 - v)),
                            (rr.uniform(0.04, 0.12), 0.01, rr.uniform(0.04, 0.12)), (0, rr.uniform(0, 3))))
pboxes("S_FrostBits", frost, FRO)
SEATS = []
for sy in (-1, 1):
    for x in (-6.0, -3.6, -1.2, 1.2, 3.6, 6.0):
        SEATS += [((x, sy * (W - 0.45), 0.25), (0.9, 0.8, 0.5), (0, 0)), ((x + 0.38, sy * (W - 0.45), 0.85), (0.14, 0.8, 1.1), (0, 0))]
pboxes("S_Seats", velvet, SEATS)
pboxes("S_SeatWood", woodD, [((x, sy * (W - 0.45), 0.02), (0.95, 0.85, 0.06), (0, 0)) for sy in (-1, 1) for x in (-6.0, -3.6, -1.2, 1.2, 3.6, 6.0)])
pboxes("S_Racks", brass, [((0, sy * (W - 0.3), 2.95), (2 * CL - 0.4, 0.04, 0.04), (0, 0)) for sy in (-1, 1)] +
                         [((0, sy * (W - 0.12), 2.95), (2 * CL - 0.4, 0.04, 0.04), (0, 0)) for sy in (-1, 1)])
pboxes("S_RackShelf", woodD, [((0, sy * (W - 0.21), 2.93), (2 * CL - 0.4, 0.22, 0.02), (0, 0)) for sy in (-1, 1)])
pboxes("S_Runner", newM("S_RunnerM", (0.32, 0.06, 0.05), rough=0.95), [((0, 0, 0.005), (2 * CL - 0.3, 0.9, 0.01), (0, 0))])
# 3 hanging lamps (swing on each step); they go out one by one, back on at RELIT
bulbM = [newM("S_Bulb%d" % i, (1.0, 0.7, 0.35), emit=9.0) for i in range(3)]
for m_ in bulbM: m_.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.1, 0.08, 0.05, 1)
LAMPS = []; LPV = []
for i, x in enumerate((-3.6, 0.0, 3.6)):
    pv = empty("S_LampPivot%d" % i, (x, 0, CH))
    mk("S_LampRod%d" % i, cyl(0.015, 0.015, 0.7, 6), brass, (0, 0, -0.35), parent=pv)
    mk("S_LampShade%d" % i, cyl(0.08, 0.26, 0.2, 16), brass, (0, 0, -0.78), parent=pv)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=0.1)
    mk("S_LampBulb%d" % i, bm, bulbM[i], (0, 0, -0.9), parent=pv, smooth=True)
    LAMPS.append(light("S_LampL%d" % i, "POINT", 90, (1.0, 0.7, 0.4), (0, 0, -1.0), pv)); LPV.append(pv)
# outside: snowfield, dark pines, moon
G = O["Ground"]; G.location = (0, 0, -0.6); G.scale = (G.scale[0] * 6, G.scale[1] * 6, G.scale[2])
snowM = newM("S_Snow", (0.4, 0.44, 0.55), rough=0.9); G.data.materials.clear(); G.data.materials.append(snowM)
pineM = newM("S_Pine", (0.02, 0.04, 0.035), rough=1)
bm = bmesh.new()
for k in range(70):
    x = rr.uniform(-60, 60); y = rr.choice((1, -1)) * rr.uniform(12, 70); h = rr.uniform(4, 9)
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, y, -0.6 + h * (0.25 + lv * 0.22)), verts=g)
mk("S_Pines", bm, pineM)
# LANTERNFOLD egg (new place): on the luggage rack at the far end of the car (wide shot 3.6-6.4 s, small)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (-6.4, -(W - 0.21), 2.95), size=0.3)
except Exception as e:
    print("egg failed", e)

# ---------------- sky / moon ----------------
EL = math.radians(30.0); AZ = math.radians(80)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.1, 0.12, 0.25, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 2.5; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass

# ---------------- ROOK in the aisle, in front of the middle window ----------------
for n_ in ("Rook",):
    O[n_].parent = None
R = O["Rook"]; RP = Vector((-0.32, 0.95, 0.0)); R.location = RP; R.rotation_euler = (0, 0, math.radians(180))   # faces the window (+y)
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None; O["Fill"].location = (0.8, -1.2, 2.2); O["Fill"].data.energy = 25

# ---------------- the Hush OUTSIDE the middle window (approved model; only place / lean / yaw / eye glow animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
C1 = Vector((0.55, -1.55, 0.42)); WC = Vector((0.0, W, 1.8))                         # shot-1 camera and window centre
def mpos(d, dx=0.0, dz=0.0):                                                        # on the camera ray through the window, d metres past the glass
    ray = (WC - C1).normalized(); s = (W + d - C1.y) / ray.y; p = C1 + ray * s; return Vector((p.x + dx, p.y, p.z + dz))
FAR = (Vector((30.0, 60.0, -14.0)), 10, 0, 0)                                       # gone (out of every window)
HK = [(0.0, mpos(10.0), 18, 0, 0),                                                   # frame 0: in the window, lit
      (STEPS[0], mpos(7.8), 20, 0, 0), (STEPS[1], mpos(6.4), 34, -4, 0), (STEPS[2], mpos(5.4), 35, -4, 0),   # 2: head down, 3: finger
      (STEPS[3], mpos(4.5), 36, -4, 0), (STEPS[4], mpos(3.7), 37, -4, 0), (STEPS[5], mpos(3.0), 38, -4, 0),
      (STEP7, mpos(2.2, 0.1, -0.1), 40, -6, 4),                                  # right at the glass
      (GONE, FAR[0], FAR[1], FAR[2], FAR[3]), (LOOP_T, mpos(10.0), 18, 0, 0), (LOOP_T + 0.8, mpos(7.8), 20, 0, 0)]
def hstate(t):                                                                      # it NEVER moves while his lamp is lit: jumps inside the blinks
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS
    k = hstate(t); m = Vector(k[1])
    if k[0] < GONE: m = m + Vector((0, 0, -0.03 * math.sin(t * 1.3)))               # it breathes, barely
    key(H, "location", f, base_for(m, k[2], k[3], k[4])); key(H, "rotation_euler", f, Euler((math.radians(k[2]), math.radians(k[4]), math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
for n_ in ("H_Finger", "H_Hand"):
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEPS[2] - 0.01, -1.3), (STEPS[2], 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
mask_spot = light("T_MaskLight", "SPOT", 260, (1.0, 0.75, 0.45), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30)   # warm car light on its face
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
mask_spot.location = (0.2, 0.4, 2.0)
rim = light("T_HushRim", "SPOT", 1800, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40)
c = rim.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = rim.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
rim.location = (5.0, 9.0, 8.0)
moonF = light("T_MoonFace", "SPOT", 500, (0.7, 0.82, 1.0), (0, 0, 0)); moonF.data.spot_size = math.radians(30)
c = moonF.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = moonF.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
moonF.location = (-4.0, -2.5, 3.0)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))

# ---------------- lights: the blink (his lamp + every car light stutters), the lamps going out, the black, relit ----------------
def lampk(i):                                                                       # per-lamp factor keys (0..1)
    ks = [(0, 1.0)]
    for b in STEPS:
        if b < LOFF[i]: ks += [(b - BL, 1.0), (b - BL + 0.01, 0.12), (b, 1.0)]
    ks += [(LOFF[i] - 0.12, 1.0), (LOFF[i] - 0.08, 0.3), (LOFF[i] - 0.04, 0.8), (LOFF[i], 0.0),
           (RELIT + 0.2 * i, 0.0), (RELIT + 0.2 * i + 0.08, 0.6), (RELIT + 0.2 * i + 0.16, 1.0)]
    ks += [(LOOP_T - 0.01, 1.0), (LOOP_T + 0.8 - BL, 1.0), (LOOP_T + 0.8 - BL + 0.01, 0.12), (LOOP_T + 0.8, 1.0)]
    return ks
for i in range(3):
    ks = lampk(i)
    keyE(LAMPS[i], [(t, 90 * k) for t, k in ks], "CONSTANT")
    q = bulbM[i].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(q, bulbM[i].node_tree, [(t, 9.0 * k) for t, k in ks], "CONSTANT")
# his signal lamp (eye): 60 lit; 0 inside every blink; DARK; 0.35 (21) in the macro; 60 after the last blink settles
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
SE = [(0, 60)]
for b in STEPS: SE += [(b - BL, 60), (b - BL + 0.01, 0), (b, 60)]
SE += [(DARK0, 0), (DARK1, 21), (GONE - BL, 21), (GONE - BL + 0.01, 0), (GONE, 60), (LOOP_T - 0.01, 60),
       (LOOP_T + 0.8 - BL, 60), (LOOP_T + 0.8 - BL + 0.01, 0), (LOOP_T + 0.8, 60)]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
# warm light on its face follows the car lamps (dim as they go out); the black kills everything
def allk(e0, low=0.12, dark=0.0, after=1.0):
    ks = [(0, e0)]
    for b in STEPS: ks += [(b - BL, e0), (b - BL + 0.01, e0 * low), (b, e0)]
    ks += [(DARK0, e0 * dark), (DARK1, e0 * after), (LOOP_T - 0.01, e0 * after), (LOOP_T, e0),
           (LOOP_T + 0.8 - BL, e0), (LOOP_T + 0.8 - BL + 0.01, e0 * low), (LOOP_T + 0.8, e0)]
    return ks
FACE = [(0, 260)]
for b in STEPS: FACE += [(b - BL, 260 * (1 - sum(1 for x in LOFF if x < b) / 3.0) + 40), (b - BL + 0.01, 20), (b, 260 * (1 - sum(1 for x in LOFF if x < b) / 3.0) + 40)]
FACE += [(LOFF[0], 190), (LOFF[1], 110), (LOFF[2], 40), (DARK0, 0), (DARK1, 40), (RELIT, 260), (LOOP_T, 260),
         (LOOP_T + 0.8 - BL, 260), (LOOP_T + 0.8 - BL + 0.01, 20), (LOOP_T + 0.8, 260)]
keyE(mask_spot, sorted(FACE), "CONSTANT")
keyE(rim, allk(1800, low=0.3, after=0.8), "CONSTANT"); keyE(moonF, allk(500, low=0.3, after=0.8), "CONSTANT")
keyE(O["Fill"], allk(25, after=0.5), "CONSTANT"); keyE(MK, allk(2.5, low=0.5, after=1.0), "CONSTANT")
keyval(BGS, w.node_tree, allk(1.0, low=0.5, after=0.9), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, allk(6, low=0.5), "CONSTANT")
fr_ = frost.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(fr_, frost.node_tree, allk(0.25, after=0.6), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, allk(lo.data.energy), "CONSTANT")
# its eyes: open (lit) from 0.4 s; shut in the black; open again at the glass
EYES = [(0, 6), (0.4, 14), (DARK0, 0), (DARK1, 16), (GONE, 16), (LOOP_T, 6), (LOOP_T + 0.4, 14)]
keyE(greenL, [(t, e * 11.5) for t, e in EYES], "CONSTANT")
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(gm, M("H_Green").node_tree, EYES, "CONSTANT")
for mn in ("H_Bone", "H_Pale"):
    bs = M(mn).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e0 = bs.default_value * (0.55 if mn == "H_Bone" else 1.0)   # less glow inside the warm car: the face keeps its shape
    keyval(bs, M(mn).node_tree, allk(e0, low=0.4), "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, allk(e0, low=0.4), "CONSTANT")
if EGG is not None:
    pq = M("LF_Paper").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(pq, M("LF_Paper").node_tree, [(0, 3.0), (DARK0, 0.0), (RELIT, 3.0)], "CONSTANT")

# ---------------- footsteps: the lamps swing, the camera rig shakes ----------------
ALLSTEP = STEPS + [STEP7]
RIG = empty("Cam_Rig", (0, 0, 0))
for f in range(1, END + 1):
    t = (f - 1) / FPS; tt = t if t < LOOP_T else t - LOOP_T
    sh = 0.0; sw = 0.0
    for s in ALLSTEP + [LOOP_T + 0.8]:
        if 0 <= t - s < 1.6:
            u = t - s; sh += 0.025 * math.exp(-u * 9) * math.sin(u * 70); sw += 0.18 * math.exp(-u * 2.2) * math.sin(u * 7.5)
    key(RIG, "location", f, Vector((0, 0, sh)))
    for i, pv in enumerate(LPV): key(pv, "rotation_euler", f, sw * (1.0 - 0.2 * i), 0)
lin(RIG)
for pv in LPV: lin(pv)

# ---------------- ROOK ----------------
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1, 2): key(o, "rotation_euler", f, -0.5 * (f - 1) / FPS, 0)
    lin(o)
WR = O["R_Wing-1"]; WL_ = O["R_Wing1"]
W0 = {-1: (WR.location.copy(), WR.rotation_euler.copy()), 1: (WL_.location.copy(), WL_.rotation_euler.copy())}
def rest(sd): return W0[sd][0], Vector(W0[sd][1])
def flick(sd): return W0[sd][0] + Vector((-sd * 0.06, -0.04, 0.12)), Vector(W0[sd][1]) + Vector((0, sd * 0.9, 0))          # pulls the lamp cord
def cross(sd): return W0[sd][0] + Vector((sd * 0.07, -0.14, 0.02)), Vector(W0[sd][1]) + Vector((math.radians(-35), sd * -0.5, 0))   # wings crossed in front
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    for i, t0 in enumerate(LOFF):
        if (sd < 0) == (i % 2 == 0):
            wkey(sd, t0 - 0.3, rest(sd)); wkey(sd, t0 - 0.05, flick(sd)); wkey(sd, t0 + 0.2, rest(sd))
    wkey(sd, 15.3, rest(sd)); wkey(sd, 15.55, cross(sd)); wkey(sd, 17.6, cross(sd)); wkey(sd, 17.9, rest(sd))
    if sd < 0: wkey(sd, RELIT - 0.3, rest(sd)); wkey(sd, RELIT - 0.05, flick(sd)); wkey(sd, RELIT + 0.3, rest(sd))
    wkey(sd, 27.6, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]                                        # one small foot kick on "Hmph"
for t, a in ((0, 0), (15.6, 0), (15.72, -35), (15.9, 0), (27.6, 0)): key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)
# body yaw: 180 = faces the window; 0 = faces us (camera side); 150 = hmph (turned away, side-on to us)
for t, rz_ in ((0, 180), (12.95, 180), (13.1, 180), (15.2, 180), (15.35, 100), (20.8, 100), (21.0, 0),
               (LOOP_T - 0.01, 0), (LOOP_T, 180), (27.6, 180)):
    key(R, "rotation_euler", F(t), math.radians(rz_), 2)
interp(R, "BEZIER")
# head: yaw (deg, + = his left); pitch (+ = down, - = up)
HY = [(0, 0), (1.2, 0), (1.45, 120), (2.9, 120), (3.1, 0), (3.6, 0), (4.0, 60), (5.8, 60), (6.0, 0), (6.5, 0), (6.7, 140), (8.0, 140), (8.2, 0),
      (11.0, 0), (11.2, 178), (12.9, 178), (13.1, 0), (15.3, 0), (15.5, -35), (17.7, -35), (17.9, 80), (19.8, 80), (20.0, 0),
      (LOOP_T - 0.01, 0), (LOOP_T, 0), (27.6, 0)]
HPt = [(0, -10), (1.2, -10), (1.45, 0), (2.9, 0), (3.1, -10), (5.6, -10), (5.8, -25), (6.4, 0), (11.0, 0), (11.2, -6), (12.9, -6), (13.1, -12),
       (15.3, -12), (15.5, -28), (17.7, -28), (17.9, 4), (19.8, 4), (20.0, -6), (21.0, 0), (LOOP_T - 0.01, 0), (LOOP_T, -10), (27.6, -10)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
for f in range(1, END, 12):
    key(R, "location", f, RP.z + (0.012 if (f // 12) % 2 else 0.0), 2)
for s in ALLSTEP:                                                                   # he flinches a little on each boom
    key(R, "location", F(s), RP.z + 0.05, 2); key(R, "location", F(s) + 3, RP.z, 2)

# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers; all on the shaking rig) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.02; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc; c.parent = parent or RIG
    if isinstance(look, str): tgt = O[look]
    else:
        tgt = bpy.data.objects.new(name + "_T", None); sc.collection.objects.link(tgt); tgt.location = look; tgt.name = "Cam_T_" + name; tgt.parent = parent or RIG
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
L1 = (-0.05, 1.6, 2.0)
cam("Cam_01", 0, tuple(C1), L1, 22)                                                 # money shot: the mask fills the window; Rook small in front
cam("Cam_02", 3.6, (7.1, -0.15, 1.75), (-2.0, 0.7, 1.35), 18)                          # wide down the warm car: lamps, windows, it at the glass; egg far end
cam("Cam_03", 6.4, (-0.05, -0.95, 1.05), (-0.36, 1.2, 1.55), 26)                        # Rook side-on, the window + it behind: "My eye keeps blinking!"
cam("Cam_04", 8.0, (0.95, -1.5, 0.95), (-0.45, 3.5, 2.55), 30)                          # from the aisle: it closer, last lamp out
cam("Cam_05", DARK1, (-0.3, -1.25, -0.02), (-0.11, -0.2, 0.3), 32, HP)                     # SIGNATURE EYE: over his lamp-eye (0.35) - the mask at the glass
cam("Cam_06", 13.1, tuple(C1), L1, 24)                                              # the window: one last blink -> empty
cam("Cam_07", 15.2, (0.75, -0.6, 0.95), (-0.32, 0.95, 1.05), 28)                       # Rook: "Hmph. Too slow." ... "Was it too slow?"
cam("Cam_08", 21.0, (-0.32, -0.7, 1.1), (-0.32, 0.95, 1.2), 32)                     # Rook to us, lamps on: "Seven steps. Did you get seven?"
cam("Cam_09", LOOP_T, tuple(C1), L1, 24)                                            # LOOP: back to shot 1
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film38.blend"))
print("film38 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "mask0", tuple(round(v, 2) for v in mpos(4.0)), "egg", EGG is not None)
