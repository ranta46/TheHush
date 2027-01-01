# GLOAMRUN 3D Film 55 "The Red Mitten" (VERTICAL short, 27.0 s, LOOP). New place: the OPEN SUMMER CAR (roof on posts, open sides) at night in snow.
# FACE ON EVERY LINE + ONE THING TO GET BACK + MEET AGAIN + STEPS (6) + HONEST KEY + ROOK'S LONELY CALL ("...Any train out there?").
# 0.00 seat POV, the train is MOVING; 0.10 Rook's lamp-eye blinks -> 0.25 a GIANT FOOTPRINT lands ahead-left = step 1; brakes; the jolt throws a small
# passenger's RED MITTEN out onto the snow. 2.0 step 2 (mask big). 2.6 face close-up: "Her mitten fell out. I'll get it." + 0.5 s insert of the mitten.
# 4.1 (MEET AGAIN a) before he goes he tilts the car lantern onto the girl + tiny nod. On the snow each blink = a step; step 3 lands between him and the mitten.
# Clever move (new): he dives INTO ITS OWN FOOTPRINT - "Its own footprint. It never looks in." Step 4 (finger at its mouth), step 5 in the black above him,
# eye macro "...Don't move." He grabs the mitten, runs back, the train rolls past its frozen legs; one blink later, step 6 lands on the track behind (too late).
# 17.6 (MEET AGAIN c / goal return) close-up: he puts the mitten back on her bare hand, one soft tick. "Six steps. Did you get six?" HONEST KEY (same 2 s).
# 23.8 WISH: face close-up at the front rail "...Any train out there?" - no answer - one slow tick. 26.0 back to the moving seat POV (loop into frame 0).
# Run INSIDE Blender on hush_lookdev.blend.
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film50"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 649; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
F = lambda s: int(round(s * FPS)) + 1
LOOP_T = 26.0
END_T = (END - 1) / FPS                                                             # 27.0
def M(name): return bpy.data.materials[name]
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
def cyl(r1, r2, d, seg=16):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r1, radius2=r2, depth=d); return bm
def sph(r, u=12, v=8):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r); return bm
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
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rot in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[0], 3, "X") @ Matrix.Rotation(rot[1], 3, "Z"), verts=g)
        bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)

# ---------------- clean previous build ----------------
for o in list(bpy.data.objects):
    if o.name.startswith(("S_", "L_", "Cam_", "T_", "V_", "Peek", "LF_")): bpy.data.objects.remove(o, do_unlink=True)
for o in list(sc.collection.all_objects):
    if o.animation_data: o.animation_data_clear()
sc.timeline_markers.clear()
for n in ("HCam", "MoonDisc", "MaskLight", "WarmRim", "SignalGlow"):
    if n in O: bpy.data.objects.remove(O[n], do_unlink=True)
for o in list(bpy.data.objects):                                                    # hide the toy train + rails of the base file
    if o.name.startswith(("Rail", "GroundLetter", "Car", "Cab", "Wheel", "Boiler", "Stack", "Lamp")) and not o.name.startswith("CarI"):
        o.hide_render = True; o.hide_viewport = True
rr = random.Random(5555)

# ---------------- timing ----------------
FOOT1 = 0.25
TB, TS = 0.35, 1.6                                                                  # brakes on -> stopped
V0 = 10.0; ADEC = V0 / (TS - TB)
JOLT = 1.15                                                                         # the mitten flies out
LAND = 1.55
STEP2 = 2.0
STEP3, STEP4 = 6.6, 8.2
DARK0, DARK1 = 9.6, 10.0                                                            # the moon goes behind a cloud: black
STEP5 = 9.8
GO = 14.5; A2 = 5.0                                                                 # whistle: the train rolls on past its frozen legs
STEP6 = 17.1                                                                        # one blink later: on the track behind - too late
ALLSTEP = [FOOT1, STEP2, STEP3, STEP4, STEP5, STEP6]
BLINKSTEP = [FOOT1, STEP2, STEP3, STEP4, STEP6]
BL = 0.15
GRAB = 12.7; RET0, RET1 = 17.9, 18.3                                                # grab the mitten; put it back on her hand
TICKS = [22.10, 22.22, 22.34]                                                       # HONEST KEY (= Film 54 + 3.0 s)
SLOWTICK = 25.9
def rem(t):                                                                         # metres still to roll before the stop
    if t < TB: return V0 * (TB - t) + V0 * V0 / (2 * ADEC)
    if t < TS: v = V0 - ADEC * (t - TB); return v * v / (2 * ADEC)
    return 0.0
def W(t):                                                                           # world offset along y (the world slides -y while we move +y)
    if t >= LOOP_T: return rem(t - END_T - 1.0 / FPS)                               # tail = the moving approach to frame 0 (seamless loop)
    if t < TS: return rem(t)
    if t < GO: return 0.0
    u = t - GO
    return -(0.5 * A2 * u * u if u < 3.0 else 0.5 * A2 * 9 + A2 * 3 * (u - 3.0))
def in_bl(t, starts):
    for s in starts:
        if s - BL <= t < s: return True
    return False
EXTRA = sorted({0.0, END_T, LOOP_T, DARK0, STEP5, DARK1, 11.0, GO} | {s - BL for s in BLINKSTEP} | {s for s in BLINKSTEP})
def ksF(e0, fn):
    return [(t, e0 * fn(t)) for t in EXTRA if 0.0 <= t <= END_T]
def world_f(t):
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if in_bl(t, BLINKSTEP): return 0.5
    if DARK1 <= t < 11.0: return 0.55
    return 1.0
def lamp_f(t):                                                                      # the car's two hanging lanterns
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.15
    return 0.35 if in_bl(t, BLINKSTEP) else 1.0
def face_f(t):
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if in_bl(t, BLINKSTEP): return 0.06
    if DARK1 <= t < 11.0: return 0.45
    return 1.0
def hl(t):
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if in_bl(t, BLINKSTEP): return 0.4
    return 1.0

# ---------------- the open summer car (floor z=0, front y=+3) ----------------
CW, CL_, RZ = 1.3, 3.0, 2.5
wood = newM("S_Wood", (0.26, 0.1, 0.05), rough=0.6); woodD = newM("S_WoodDark", (0.09, 0.04, 0.02), rough=0.6)
paint = newM("S_CarRed", (0.32, 0.05, 0.04), rough=0.5); brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9)
iron = newM("S_Iron", (0.04, 0.04, 0.045), rough=0.5, metal=0.6); roofM = newM("S_Roof", (0.16, 0.2, 0.12), rough=0.8)
pboxes("S_Floor", woodD, [((0, 0, -0.06), (2 * CW, 2 * CL_, 0.12), (0, 0))])
pboxes("S_Sides", paint, [((sx * CW, 0, 0.28), (0.08, 2 * CL_, 0.56), (0, 0)) for sx in (-1, 1)] + [((0, -CL_, 0.28), (2 * CW, 0.08, 0.56), (0, 0))])
pboxes("S_Rails", brass, [((sx * CW, 0, 1.0), (0.05, 2 * CL_, 0.05), (0, 0)) for sx in (-1, 1)] + [((0, CL_, 1.0), (2 * CW, 0.05, 0.05), (0, 0))])
pboxes("S_FrontLow", paint, [((0, CL_, 0.5), (2 * CW, 0.08, 0.1), (0, 0))])
pboxes("S_Posts", woodD, [((sx * (CW - 0.02), sy, RZ / 2), (0.09, 0.09, RZ), (0, 0)) for sx in (-1, 1) for sy in (-2.9, -0.5, 1.5, 2.9)] +
       [((sx * CW, yy, 0.78), (0.04, 0.04, 0.44), (0, 0)) for sx in (-1, 1) for yy in (-2.2, -1.5, -0.8, 0.2, 0.9, 2.2)])
pboxes("S_Roof", roofM, [((0, 0, RZ + 0.05), (2 * CW + 0.4, 2 * CL_ + 0.4, 0.1), (0, 0))])
pboxes("S_RoofTrim", brass, [((0, sy * (CL_ + 0.2), RZ - 0.02), (2 * CW + 0.4, 0.04, 0.06), (0, 0)) for sy in (-1, 1)])
pboxes("S_Deck", wood, [((0, 2.4, 0.22), (2 * CW - 0.1, 1.2, 0.44), (0, 0))])                  # the raised front deck Rook stands on
BENCH = []
for yb in (0.75, -0.95, -2.45):
    for sx in (-1, 1):
        cx = sx * 0.66
        BENCH += [((cx, yb, 0.44), (0.95, 0.42, 0.06), (0, 0)), ((cx, yb - 0.22, 0.75), (0.95, 0.05, 0.6), (0, 0)), ((cx, yb, 0.2), (0.9, 0.35, 0.4), (0, 0))]
pboxes("S_Benches", wood, BENCH)
pboxes("S_Bogies", iron, [((0, sy, -0.45), (1.6, 1.4, 0.5), (0, 0)) for sy in (-1.9, 1.9)])
WH = []
for sy in (-2.4, -1.4, 1.4, 2.4):
    for sx in (-0.72, 0.72):
        bm_ = cyl(0.42, 0.42, 0.1, 16); bmesh.ops.rotate(bm_, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, "Y"), verts=bm_.verts)
        mk("S_Wheel_%d_%d" % (int(sy * 10), int(sx * 10)), bm_, iron, (sx, sy, -0.55))
# two hanging lanterns (the front one Rook tilts onto the girl)
bulbM = newM("S_Bulb", (1.0, 0.72, 0.35), emit=9.0); bulbM.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.1, 0.08, 0.05, 1)
LANP = []; LANL = []
for i, (x, y, z) in enumerate(((-0.95, 1.95, RZ), (0.8, -1.6, RZ))):
    pv = empty("S_LanPivot%d" % i, (x, y, z))
    mk("S_LanRod%d" % i, cyl(0.012, 0.012, 0.3, 6), brass, (0, 0, -0.15), parent=pv)
    mk("S_LanCap%d" % i, cyl(0.02, 0.12, 0.1, 12), brass, (0, 0, -0.33), parent=pv)
    mk("S_LanGlass%d" % i, cyl(0.09, 0.09, 0.2, 12), bulbM, (0, 0, -0.48), parent=pv)
    mk("S_LanBase%d" % i, cyl(0.11, 0.11, 0.04, 12), brass, (0, 0, -0.6), parent=pv)
    LANL.append(light("S_LanL%d" % i, "POINT", 70, (1.0, 0.7, 0.4), (0, 0, -0.5), pv)); LANP.append(pv)

# ---------------- the girl (small passenger, front row left, facing +y) ----------------
coatM = newM("S_GirlCoat", (0.1, 0.22, 0.5), rough=0.8); skinM = newM("S_GirlSkin", (0.85, 0.62, 0.5), rough=0.6)
hatM = newM("S_GirlHat", (0.75, 0.35, 0.08), rough=0.9); scarfM = newM("S_GirlScarf", (0.9, 0.75, 0.2), rough=0.9)
eyeM = newM("S_GirlEye", (0.01, 0.01, 0.01), rough=0.3); mitM = newM("S_Mitten", (0.8, 0.04, 0.04), rough=0.8, emit=0.15)
GX, GY = -0.72, 0.78
GIRL = empty("S_Girl", (GX, GY, 0.47))
o = mk("S_GirlBody", sph(0.27), coatM, (0, 0, 0.27), scl=(1.0, 0.9, 1.15), parent=GIRL, smooth=True)
mk("S_GirlLegs", sph(0.12), coatM, (0, 0.28, 0.08), scl=(1.6, 1.6, 0.8), parent=GIRL, smooth=True)
mk("S_GirlHead", sph(0.2), skinM, (0, 0.02, 0.68), parent=GIRL, smooth=True)
mk("S_GirlHat", sph(0.215), hatM, (0, 0.0, 0.74), scl=(1, 1, 0.75), parent=GIRL, smooth=True)
mk("S_GirlPom", sph(0.07), scarfM, (0, -0.02, 0.92), parent=GIRL, smooth=True)
bm_ = bmesh.new(); bmesh.ops.create_cone(bm_, cap_ends=True, segments=16, radius1=0.2, radius2=0.19, depth=0.1); mk("S_GirlScarf", bm_, scarfM, (0, 0.01, 0.5), parent=GIRL, smooth=True)
for sx in (-1, 1): mk("S_GirlEye%d" % sx, sph(0.025, 8, 6), eyeM, (sx * 0.07, 0.19, 0.68), parent=GIRL, smooth=True)
for sx in (-1, 1): mk("S_GirlArm%d" % sx, sph(0.08), coatM, (sx * 0.16, 0.2, 0.32), scl=(0.9, 1.9, 0.9), parent=GIRL, smooth=True)
mk("S_GirlMitL", sph(0.075), mitM, (0.13, 0.36, 0.3), scl=(1, 1.2, 1), parent=GIRL, smooth=True)           # her left mitten stays on
HANDR = Vector((GX - 0.13, GY + 0.36, 0.47 + 0.3))                                                          # her right hand (world)
mk("S_GirlHandR", sph(0.06), skinM, (-0.13, 0.36, 0.3), parent=GIRL, smooth=True)                          # bare under the red mitten
for t, a in ((0, 0), (1.0, 0), (1.25, 25), (2.4, 25), (2.6, 0), (RET0, 0), (RET1, -18), (19.2, -18), (19.6, 0)):
    key(GIRL, "rotation_euler", F(t), math.radians(a), 2)                                                   # she turns to look after it; looks up at Rook on the return
interp(GIRL, "BEZIER")

# ---------------- outside: the WORLD (snow, rails, sleepers, pines, footprints, puffs, the mitten's spot) ----------------
WORLD = empty("S_World", (0, 0, 0))
GZ = -1.0
G = O["Ground"]; G.location = (0, 0, GZ); G.scale = (G.scale[0] * 8, G.scale[1] * 8, 0.1)             # flat snow at z = -1 (the base mesh has 1 m dunes)
snowM = newM("S_Snow", (0.72, 0.78, 0.92), rough=0.9); G.data.materials.clear(); G.data.materials.append(snowM)
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
pboxes("S_TrackRails", railM, [((sx * 0.72, 20, GZ + 0.07), (0.07, 320, 0.06), (0, 0)) for sx in (-1, 1)], parent=WORLD)
pboxes("S_Sleepers", sleepM, [((0, -140.0 + k * 0.9, GZ + 0.03), (2.1, 0.24, 0.05), (0, 0)) for k in range(356)], parent=WORLD)
pineM = newM("S_Pine", (0.02, 0.045, 0.035), rough=1)
bm = bmesh.new()
for k in range(190):
    x = rr.uniform(-70, 70); yv = rr.uniform(-140, 180); h = rr.uniform(4, 10)
    if abs(x) < 9: x += 14 * (1 if x >= 0 else -1)
    if -14 < x < -6 and -2 < yv < 16: x -= 12                                        # keep the mitten field clear
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, yv, GZ + h * (0.25 + lv * 0.22)), verts=g)
pn = mk("S_Pines", bm, pineM); pn.parent = WORLD
fpM = newM("S_FootPrint", (0.01, 0.015, 0.04), rough=1.0)
puffM = newM("S_Puff", (0.8, 0.85, 0.95), emit=0.2, rough=0.9)
rimM = newM("S_SnowRim", (0.78, 0.83, 0.95), rough=0.9)
FP = [(-8.5, 30.5, 14), (-3.3, 15.0, -6), (-2.4, 7.6, 4), (-4.7, 11.8, -10), (-5.2, 8.2, 12), (0.2, 2.0, 180)]
for i, (fx, fy, fr) in enumerate(FP):
    bm = bmesh.new()
    g = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=6, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(1.0, 1.8, 0.05), verts=g)
    for tx in (-0.45, 0.0, 0.45):
        g = bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=5, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(0.24, 0.33, 0.05), verts=g)
        bmesh.ops.translate(bm, vec=(tx * 1.25, 2.05, 0), verts=g)
    o = mk("S_Foot%d" % i, bm, fpM, (fx, fy, GZ + 0.015), (0, 0, math.radians(180 + fr)), parent=WORLD, smooth=True)
    parts = [o]
    if i == 2:                                                                      # the print Rook hides in: a raised snow rim around it
        bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=False, segments=28, radius=1.0)
        r_ = mk("S_FootRim%d" % i, bm, rimM, (fx, fy, GZ), (0, 0, math.radians(180 + fr)), (1.25, 2.15, 1.0), parent=WORLD)
        mod = r_.modifiers.new("skin", "SKIN"); sk = r_.modifiers.new("sub", "SUBSURF"); sk.levels = 1
        for v in r_.data.skin_vertices[0].data: v.radius = (0.35, 0.3)
        parts.append(r_)
    t_on = ALLSTEP[i]
    for p_ in parts:
        s0 = p_.scale.copy()
        for t, s in ((0, 0.001), (t_on - 0.01, 0.001), (t_on, 1.0), (LOOP_T - 0.01, 1.0), (LOOP_T, 0.001)):
            key(p_, "scale", F(t), Vector((s0.x * s, s0.y * s, s0.z * s)))
        interp(p_, "CONSTANT")
    for k in range(8):
        a = k / 8 * 2 * math.pi + rr.uniform(-0.3, 0.3); r0 = rr.uniform(1.4, 2.3); hz = rr.uniform(0.8, 1.8); z = GZ + 0.02
        c_ = mk("S_Puff%d_%d" % (i, k), sph(rr.uniform(0.2, 0.38), 8, 5), puffM, (fx, fy, z), parent=WORLD, smooth=True)
        p0 = Vector((fx + math.cos(a) * 0.6, fy + math.sin(a) * 0.6, z + 0.1)); p1 = Vector((fx + math.cos(a) * r0, fy + math.sin(a) * r0, z + hz))
        p2 = Vector((fx + math.cos(a) * r0 * 1.3, fy + math.sin(a) * r0 * 1.3, z + 0.2))
        for t, p, s in ((0, p0, 0.001), (t_on - 0.01, p0, 0.001), (t_on, p0, 1.0), (t_on + 0.3, p1, 1.2), (t_on + 0.9, p2, 0.6), (t_on + 1.2, p2, 0.001), (END_T, p0, 0.001)):
            key(c_, "location", F(t), p); key(c_, "scale", F(t), Vector((s, s, s)))
        lin(c_)
for f in range(1, END + 1):
    key(WORLD, "location", f, W((f - 1) / FPS), 1)
interp(WORLD, "CONSTANT")
# LANTERNFOLD egg (new place): on the front deck's right corner of the open car (0-1.6 s + 26-27 s + the count shot)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (1.0, 2.85, 0.44), size=0.18)
except Exception as e:
    print("egg failed", e)

# ---------------- sky / moon ----------------
EL = math.radians(26.0); AZ = math.radians(120)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.12, 0.14, 0.29, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.2; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass

# ---------------- ROOK ----------------
O["Rook"].parent = None
R = O["Rook"]
DECK = Vector((-0.35, 2.5, 0.44))
HOLE = Vector((-2.4, 7.6, GZ - 0.45)); TOE = Vector((-2.45, 9.0, GZ - 0.45))
MIT = Vector((-2.55, 9.85, GZ + 0.05))
def lerp(a, b, u): u = max(0.0, min(1.0, u)); return a + (b - a) * u
def hop(a, b, u, h): p = lerp(a, b, u); p.z += h * 4 * u * (1 - u); return p
PTS = [Vector((-1.0, 2.2, 0.44)), Vector((-1.9, 3.6, GZ)), Vector((-2.2, 6.0, GZ)), Vector((-2.45, 9.3, GZ)), Vector((-0.6, 1.95, 0.44)), Vector((-0.3, 2.4, 0.44)), Vector((-0.6, 2.75, 0.44))]
def rbase(t):
    if t >= LOOP_T or t < 4.1: return DECK.copy()
    if t < 5.2: return PTS[0].copy()
    if t < 5.6: return hop(PTS[0], PTS[1], (t - 5.2) / 0.4, 0.5)
    if t < 6.6: return lerp(PTS[1], PTS[2], (t - 5.6) / 1.0)
    if t < 7.5: return PTS[2].copy()
    if t < 7.85: return lerp(PTS[2], Vector((HOLE.x, HOLE.y, GZ)), (t - 7.5) / 0.35)
    if t < 8.0: return hop(Vector((HOLE.x, HOLE.y, GZ)), HOLE, (t - 7.85) / 0.15, 0.25)
    if t < 12.0: return HOLE.copy()
    if t < 12.5: return lerp(HOLE, TOE, (t - 12.0) / 0.5)
    if t < 12.7: return TOE.copy()
    if t < 12.95: return hop(TOE, PTS[3], (t - 12.7) / 0.25, 0.35)
    if t < 14.2: return lerp(PTS[3], PTS[1], (t - 12.95) / 1.25)
    if t < 14.45: return hop(PTS[1], PTS[0], (t - 14.2) / 0.25, 0.6)
    if t < 17.6: return PTS[0].copy()
    if t < 19.2: return PTS[4].copy()
    if t < 23.75: return PTS[5].copy()
    return PTS[6].copy()
def rpos(t):
    p = rbase(t)
    walking = (5.6 <= t < 6.6); running = (7.5 <= t < 7.85) or (12.95 <= t < 14.2)
    if walking: p.z += 0.04 * abs(math.sin(t * math.pi * 6))
    if running: p.z += 0.08 * abs(math.sin(t * math.pi * 8))
    for s in ALLSTEP:
        if 0 <= t - s < 0.12 and (t < GO or t >= LOOP_T): p.z += 0.05
    if (t < TS or t >= LOOP_T) and int(t * 12) % 2: p.z += 0.01                        # the moving car's rumble
    return p
for f in range(1, END + 1): key(R, "location", f, rpos((f - 1) / FPS))
interp(R, "LINEAR")
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None; FILL = O["Fill"]; FILL.location = (0.9, -1.4, 2.2); FILL.data.energy = 25
# body yaw: 180 = faces forward (+y); 0 = faces back (-y, to the seats / camera)
YAW = [(0, 180), (2.5, 0), (4.1, 9), (5.2, 185), (7.5, 188), (8.0, 0), (12.0, 180), (12.95, 10), (14.45, 0), (20.7, 100), (23.75, 200), (LOOP_T, 180)]
for t, a in YAW: key(R, "rotation_euler", F(t), math.radians(a), 2)
interp(R, "CONSTANT")
HY = [(0, 0), (1.15, 0), (1.3, -70), (2.4, -70), (2.5, 0), (4.1, 0), (4.6, 0), (4.75, 20), (5.2, 0), (9.9, 0), (11.1, 0), (11.2, 30), (12.0, 0),
      (20.7, -35), (21.9, -35), (22.0, 70), (22.6, 70), (22.72, -62), (23.6, -62), (23.75, 0), (25.9, 0), (LOOP_T, 0)]
HPt = [(0, -6), (2.5, -4), (3.55, -4), (4.1, 0), (4.9, 0), (5.0, 14), (5.15, 0), (8.0, 0), (9.9, -30), (11.1, -30), (11.2, -8), (12.0, -6),
       (17.6, 0), (18.0, 14), (18.6, 14), (18.8, 0), (20.7, -28), (21.9, -28), (22.0, 2), (22.6, 2), (22.72, -4), (23.75, -10), (25.85, -10), (25.95, 6), (LOOP_T, -6)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
def key_rot(t):                                                                     # back key: always turning; spins + 3 fast ticks after the hmph
    spin = min(1.0, max(0.0, (t - 22.05) / 0.40)) if t < LOOP_T else 0.0
    return -0.5 * t - 4 * math.pi * spin - 0.35 * sum(1 for s in TICKS if TICKS[0] <= t < LOOP_T and t >= s)
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1): key(o, "rotation_euler", f, key_rot((f - 1) / FPS), 0)
    lin(o)
for n_ in ("R_Hat", "R_Band", "R_Brim", "R_Badge"):                                 # cap bobs on the three ticks, tips on the return, dips on the slow tick
    o = O[n_]; z0 = o.location.z
    key(o, "location", 1, z0, 2)
    for s in TICKS + [18.5]: key(o, "location", F(s) - 1, z0, 2); key(o, "location", F(s), z0 + 0.035, 2); key(o, "location", F(s) + 2, z0, 2)
    key(o, "location", F(SLOWTICK) - 1, z0, 2); key(o, "location", F(SLOWTICK) + 2, z0 - 0.03, 2); key(o, "location", F(LOOP_T) - 1, z0 - 0.03, 2); key(o, "location", F(LOOP_T), z0, 2)
    key(o, "location", END, z0, 2); lin(o)
WR = O["R_Wing-1"]; WL_ = O["R_Wing1"]
W0 = {-1: (WR.location.copy(), WR.rotation_euler.copy()), 1: (WL_.location.copy(), WL_.rotation_euler.copy())}
def rest(sd): return W0[sd][0], Vector(W0[sd][1])
def flick(sd): return W0[sd][0] + Vector((-sd * 0.06, -0.04, 0.12)), Vector(W0[sd][1]) + Vector((0, sd * 0.9, 0))
def reach(sd): return W0[sd][0] + Vector((0, -0.18, 0.1)), Vector(W0[sd][1]) + Vector((math.radians(-60), 0, 0))
def clamp(sd): return W0[sd][0] + Vector((sd * 0.05, 0.16, 0.06)), Vector(W0[sd][1]) + Vector((math.radians(55), sd * -0.4, 0))
def tuck(sd): return W0[sd][0] + Vector((0, 0.02, 0.05)), Vector(W0[sd][1]) + Vector((math.radians(20), 0, 0))
def cross(sd): return W0[sd][0] + Vector((sd * 0.07, -0.14, 0.02)), Vector(W0[sd][1]) + Vector((math.radians(-35), sd * -0.5, 0))
def up(sd): return W0[sd][0] + Vector((0, -0.05, 0.25)), Vector(W0[sd][1]) + Vector((math.radians(-80), 0, 0))
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    wkey(sd, 8.0, rest(sd)); wkey(sd, 8.15, tuck(sd)); wkey(sd, 9.9, tuck(sd)); wkey(sd, 11.1, tuck(sd)); wkey(sd, 11.25, rest(sd))   # hides his glow in the print
    if sd < 0:
        wkey(sd, 4.5, rest(sd)); wkey(sd, 4.65, up(sd)); wkey(sd, 4.95, up(sd)); wkey(sd, 5.1, rest(sd))        # MEET AGAIN (a): tilts the lantern onto her
        wkey(sd, 12.5, rest(sd)); wkey(sd, 12.62, reach(sd)); wkey(sd, 12.8, reach(sd)); wkey(sd, 12.95, tuck(sd))   # grabs the mitten
        wkey(sd, 14.2, tuck(sd)); wkey(sd, 17.6, tuck(sd)); wkey(sd, 17.9, reach(sd)); wkey(sd, 18.4, reach(sd)); wkey(sd, 18.6, rest(sd))   # puts it back on her hand
        wkey(sd, 22.38, rest(sd)); wkey(sd, 22.5, clamp(sd)); wkey(sd, 23.55, clamp(sd)); wkey(sd, 23.7, rest(sd))  # one wing CLAMPS the key
        wkey(sd, 24.0, rest(sd)); wkey(sd, 24.2, up(sd)); wkey(sd, 25.6, up(sd)); wkey(sd, 25.85, rest(sd))          # WISH: lamp-wing raised to the dark
    else:
        wkey(sd, 20.7, cross(sd)); wkey(sd, 21.95, cross(sd)); wkey(sd, 22.1, rest(sd))                          # hmph: wing across
    wkey(sd, LOOP_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]
for t, a in ((0, 0), (21.0, 0), (21.12, -35), (21.3, 0), (LOOP_T, 0)):
    key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)
# the front lantern: swings on the brake, Rook tilts it onto the girl (MEET AGAIN a) and it stays on her
for t, a, b in ((0, 0, 0), (TB, 0, 0), (0.8, 0.32, 0), (1.3, -0.18, 0), (1.9, 0.1, 0), (2.6, 0, 0), (4.7, 0, 0), (4.9, -0.28, -0.25), (LOOP_T - 0.01, -0.28, -0.25), (LOOP_T, 0, 0)):
    key(LANP[0], "rotation_euler", F(t), a, 0); key(LANP[0], "rotation_euler", F(t), b, 1)
interp(LANP[0], "BEZIER")
for t, a in ((0, 0), (TB, 0), (0.8, 0.25), (1.3, -0.14), (1.9, 0.07), (2.6, 0)):
    key(LANP[1], "rotation_euler", F(t), a, 0)
interp(LANP[1], "BEZIER")
# the RED MITTEN: on her hand -> thrown out by the jolt -> on the snow -> in Rook's wing -> back on her hand
mit = mk("S_MittenLost", sph(0.075), mitM, (0, 0, 0), scl=(1, 1.25, 1), smooth=True)
mk("S_MittenThumb", sph(0.035), mitM, (0.06, 0.03, 0.0), parent=mit, smooth=True)
def yawv(a, v): return Matrix.Rotation(math.radians(a), 3, "Z") @ v
def ryaw(t):
    cur = YAW[0][1]
    for tt, a in YAW:
        if t + 1e-6 >= tt: cur = a
    return cur
def mpos(t):
    if t < JOLT or t >= RET1: return HANDR.copy()
    if t < LAND:
        u = (t - JOLT) / (LAND - JOLT); tgt = MIT + Vector((0, W(t), 0)); p = lerp(HANDR, tgt, u); p.z += 1.4 * 4 * u * (1 - u); return p
    if t < GRAB: return MIT + Vector((0, W(t), 0))
    held = rpos(t) + yawv(ryaw(t), Vector((-0.05, -0.32, 0.5)))
    if t < RET0: return held
    return lerp(held, HANDR, (t - RET0) / (RET1 - RET0))
for f in range(1, END + 1):
    t = (f - 1) / FPS; key(mit, "location", f, mpos(t)); key(mit, "rotation_euler", f, Euler((0, 0, math.radians(0 if t < JOLT or t >= RET1 else (t * 400 if t < LAND else 30)))))
interp(mit, "LINEAR")

# ---------------- the Hush (approved model; only place / lean / yaw / finger / eye glow animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
HIDE = Vector((0, 0, -400))
HK = [(FOOT1, (-11.0, 34.0, 8.5), 20, 14, 0),          # 1: lands ahead-left of the moving train
      (STEP2, (-4.6, 17.5, 11.5), 28, 10, 0),          # 2: head down, big
      (STEP3, (-3.4, 11.8, 10.0), 32, -8, 0),          # 3: between Rook and the mitten
      (STEP4, (-3.6, 12.6, 9.2), 32, -20, 0),          # 4: finger at its mouth, over the mitten
      (STEP5, (-2.6, 10.9, 5.4), 55, 28, 4),           # 5 (in the black): right above the print - looking at the CAR, not down in its own print
      (STEP6, (0.0, 5.8, 11.0), 25, 180, 0)]           # 6: on the track behind the train - too late
def hstate(t):
    if t < FOOT1 or t >= LOOP_T: return None
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    if k is None:
        key(H, "location", f, HIDE); key(H, "rotation_euler", f, Euler((0, 0, 0))); continue
    mw = Vector(k[1]) + Vector((0, W(t), 0))
    key(H, "location", f, base_for(mw, k[2], k[3], k[4])); key(H, "rotation_euler", f, Euler((math.radians(k[2]), math.radians(k[4]), math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
for n_ in ("H_Finger", "H_Hand"):
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEP4 - 0.01, -1.3), (STEP4, 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
def track(lt, tgt="H_Mask"):
    c = lt.constraints.new("TRACK_TO"); c.target = O[tgt]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    c = lt.constraints.new("COPY_LOCATION"); c.target = O[tgt]; c.use_offset = True
mask_spot = light("T_MaskLight", "SPOT", 260, (1.0, 0.72, 0.42), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30); track(mask_spot)
mask_spot.location = (0.3, -8.5, -6.0)
rim = light("T_HushRim", "SPOT", 1800, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40); track(rim); rim.location = (5.0, 9.0, 8.0)
moonF = light("T_MoonFace", "SPOT", 520, (0.7, 0.82, 1.0), (0, 0, 0)); moonF.data.spot_size = math.radians(30); track(moonF); moonF.location = (-4.0, -2.5, 3.0)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))
MITL = light("T_MittenGlow", "POINT", 0, (1.0, 0.85, 0.7), (0, 0, 0.7), mit)          # a small key on the mitten while it lies in the snow (insert readable)

# ---------------- lights ----------------
for i in range(2): keyE(LANL[i], ksF(70, lamp_f), "CONSTANT")
qb = bulbM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(qb, bulbM.node_tree, ksF(9.0, lamp_f), "CONSTANT")
keyE(MITL, [(0, 0), (LAND, 0), (LAND + 0.01, 1.2), (GRAB, 1.2), (GRAB + 0.01, 0), (END_T, 0)], "CONSTANT")
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]   # his lamp-eye: 60 = 1.0, 96 = 1.6, 0 blink, 21 = 0.35, 48 = 0.8
def eye_f(t):
    if t >= LOOP_T: return 60
    if in_bl(t, BLINKSTEP) or DARK0 <= t < DARK1: return 0
    if 8.0 <= t < 12.7: return 21                                                   # hiding in the print: turned low
    if RET0 <= t < 19.2: return 48                                                  # the return: soft (1.0 -> 0.8)
    if 2.5 <= t < 4.1: return 96                                                    # the goal line: it flares
    return 60
EXTRA2 = sorted(set(EXTRA) | {2.5, 4.1, 8.0, 12.7, RET0, 19.2})
SE = [(t, eye_f(t)) for t in EXTRA2 if 0 <= t <= END_T]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
keyE(mask_spot, ksF(260, face_f), "CONSTANT")
keyE(rim, ksF(1800, lambda t: 0.0 if DARK0 <= t < DARK1 else (0.3 if in_bl(t, BLINKSTEP) else 1.0)), "CONSTANT")
keyE(moonF, ksF(520, lambda t: 0.0 if DARK0 <= t < DARK1 else (0.3 if in_bl(t, BLINKSTEP) else 1.0)), "CONSTANT")
keyE(FILL, ksF(25, lamp_f), "CONSTANT")
keyE(MK, ksF(3.2, world_f), "CONSTANT")
keyval(BGS, w.node_tree, ksF(1.0, world_f), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, ksF(6, world_f), "CONSTANT")
pq_ = puffM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(pq_, puffM.node_tree, ksF(0.2, world_f), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, ksF(lo.data.energy, world_f), "CONSTANT")
def green_f(t):
    if DARK0 <= t < DARK1: return 16 if t >= STEP5 else 0.0
    return 14
GR = ksF(1, green_f)
keyE(greenL, [(t, e * (1.5 if DARK0 <= t < DARK1 else 11.5)) for t, e in GR], "CONSTANT")
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(gm, M("H_Green").node_tree, GR, "CONSTANT")
for mn in ("H_Bone", "H_Pale"):
    bs = M(mn).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e0 = bs.default_value * (0.55 if mn == "H_Bone" else 1.0)
    keyval(bs, M(mn).node_tree, ksF(e0, hl), "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, ksF(e0, hl), "CONSTANT")
if EGG is not None:
    pq = M("LF_Paper").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(pq, M("LF_Paper").node_tree, ksF(3.0, lambda t: 0.0 if DARK0 <= t < DARK1 else 1.0), "CONSTANT")

# ---------------- shake: steps, brake jolt, rolling rumble ----------------
RIG = empty("Cam_Rig", (0, 0, 0))
for f in range(1, END + 1):
    t = (f - 1) / FPS
    sh = 0.0; sx = 0.0
    for s in ALLSTEP:
        g_ = 0.35 if s == STEP6 else 1.0
        if 0 <= t - s < 1.6:
            u = t - s; sh += g_ * 0.025 * math.exp(-u * 9) * math.sin(u * 70)
    if 0 <= t - JOLT < 1.0: u = t - JOLT; sx += 0.05 * math.exp(-u * 6) * math.sin(u * 30)
    if t < TS or t >= LOOP_T: sh += 0.004 * math.sin(t * 2 * math.pi * 5.0)
    if GO <= t < LOOP_T: u = t - GO; sh += 0.03 * math.exp(-u * 5) * math.sin(u * 40) + 0.004 * math.sin(u * 2 * math.pi * min(5.0, 1.5 + u))
    key(RIG, "location", f, Vector((0, sx, sh)))
lin(RIG)

# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.02; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc; c.parent = parent or RIG
    tgt = bpy.data.objects.new("Cam_T_" + name, None); sc.collection.objects.link(tgt); tgt.location = look; tgt.parent = parent or RIG
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
C1o = cam("Cam_01", 0, (0.0, -1.0, 1.35), (-1.0, 12.0, 2.6), 19)                    # seat POV: moving; step 1 lands ahead-left; brakes; the mitten flies out
cam("Cam_02", 1.6, (-0.9, 2.9, 1.0), (-4.6, 17.5, 11.2), 55)                          # money shot: the lit mask big (step 2)
cam("Cam_03", 2.5, (0.2, -1.5, 1.0), (0.0, 0.0, 1.0), 28, R)                         # FACE: "Her mitten fell out. I'll get it."
cam("Cam_04", 3.6, (-2.15, 8.75, GZ + 0.3), (-2.6, 10.2, GZ + 0.35), 30)             # insert: the red mitten in the snow, its smoke behind
cam("Cam_05", 4.1, (0.45, -1.25, 1.0), (0.0, 0.0, 1.15), 24, R)                        # FACE: MEET AGAIN (a) he tilts the lantern onto her + a nod
cam("Cam_06", 5.6, (-1.75, 0.6, GZ + 0.6), (-2.9, 10.0, 3.6), 17)                     # behind him, low: small Rook, the giant above; step 3 lands in his way
cam("Cam_07", 7.4, (-1.5, 3.8, GZ + 0.45), (-3.0, 10.5, 3.0), 16)                       # side, snow level: he dives into its print; step 4 beside the mitten
cam("Cam_08", DARK0, (-0.35, -1.25, 0.95), (0.0, 0.0, 1.35), 28, R)                # black: step 5 above him -> EYE macro "...Don't move."
cam("Cam_09", 11.1, (0.45, -0.9, 0.8), (0.0, 0.0, 1.7), 22, R)                      # FACE in the print: "Its own footprint. It never looks in."
cam("Cam_10", 12.5, (-0.5, 2.6, 1.3), (-2.4, 8.5, 2.5), 18)                          # from the car: he grabs it and runs back under the frozen giant
cam("Cam_11", 14.45, (1.0, -0.4, 1.2), (-3.4, 10.0, 4.0), 16)                         # GO: the car rolls past its frozen legs
cam("Cam_12", 16.1, (0.5, -2.8, 1.35), (-1.2, -18.0, 5.0), 17)                         # looking back: one blink - step 6 on the track behind, too late
cam("Cam_13", 17.6, (-0.38, 0.62, 1.3), (-0.72, 1.6, 1.15), 20)                          # RETURN (MEET AGAIN c): over her shoulder, he puts it back on her hand
cam("Cam_14", 19.2, (0.1, -1.3, 1.0), (0.0, 0.0, 0.95), 28, R)                         # FACE to us: "Six steps. Did you get six?"
cam("Cam_15", 20.7, (0.77, 0.9, 1.4), (-0.3, 2.4, 1.5), 28)                            # HONEST KEY (same as Films 48-54)
cam("Cam_16", 23.75, (-1.7, 3.9, 1.6), (-0.6, 2.75, 1.45), 30)                          # WISH: "...Any train out there?" - no answer - one slow tick
m = sc.timeline_markers.new("Cam_17", frame=F(LOOP_T)); m.camera = C1o                 # LOOP: the moving seat POV into frame 0
sc.camera = C1o
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film50.blend"))
print("film50 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "egg", EGG is not None, "R scale", tuple(R.scale))
