# GLOAMRUN 3D Film 50 "Follow My Lamp" (VERTICAL short, 22.5 s). FIRST FRAME = THE STEP LANDING (USE NEXT 2) + THE CALL AND THE ANSWER - ROOK'S
# LAMP LURE (USE NEXT 3, Dune: Part Three sandworm dance) + COUNT ITS STEPS (CANON blink rule) + SIGNATURE EYE + ROOK'S HONEST KEY (same 2 s as Films 48/49), LOOP.
# Run INSIDE Blender on hush_lookdev.blend. The last train is stopped on a stone causeway across a frozen lake at night (reeds, snow on the ice,
# pines on the far shore). Rook stands on the lit back platform of the last car.
# Frame 0: Rook small in the lit doorway, lamp lit, NO Hush. 0.12-0.27 blink -> a GIANT FOOTPRINT slams into the ice beside the train (boom + snow
# puff + platform lamp swings + rattle) = step 1. 0.85-1.0 blink -> the lit mask is there, already leaning over the last car (step 2).
# Clever move (new): the Hush comes to lamps, not to the train - so Rook steps off and walks AWAY along the causeway, blinking his lamp on purpose
# (lit 0.5 s / dark 0.15 s, x3); on each dark beat it takes one step after HIS lamp, away from the passengers (steps 3-5, footprints going the other
# way). Step 6 in the black, right over him; eye macro 0.35 "...Don't move.". Then he claps his wing over his lamp and RUNS back in the moonlight:
# step 7 slams down exactly where his lamp was (he is gone). The train pulls away, he hops on the back platform and lets his lamp shine back -
# lit and watched, it can't step. "Seven steps. It followed my lamp." -> HONEST KEY: "Hmph. Too slow." 0.3 s -> key SPINS + 3 FAST ticks -> wing -> "...Not a word." -> loop.
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film45"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 540; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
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
def cyl(r1, r2, d, seg=16):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r1, radius2=r2, depth=d); return bm
def sph(r, u=16, v=10):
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
for o in list(bpy.data.objects):                                                    # hide the lookdev toy train + rails (we build our own)
    if o.name.startswith(("Rail", "GroundLetter", "Car", "Cab", "Wheel", "Boiler", "Stack", "Lamp")) and not o.name.startswith("CarI"):
        o.hide_render = True; o.hide_viewport = True
rr = random.Random(5050)

# ---------------- timing ----------------
LOOP_T = 22.0
BLINKS = [(0.12, 0.27), (0.85, 1.00), (5.00, 5.15), (5.65, 5.80), (6.30, 6.45)]     # lamp dark; lit again = one STEP closer (3 lure blinks 0.5 s lit apart)
DARK0, DARK1 = 7.0, 7.6                                                             # black; step 6 in the black at 7.3
STEPD = 7.3
COVER = 9.4                                                                         # he claps his wing over his lamp -> moonlight only
STEP7 = 10.4                                                                        # it steps onto the spot where his lamp was
UNCOV = 12.4                                                                        # on the moving back platform he lets his lamp shine back
STEPS = [b for a, b in BLINKS] + [STEPD, STEP7]                                     # 7 steps
EMB = 0.06
def base_f(t):                                                                      # warm lamps: 1 lit, 0 dark, EMB embers, 0 while he hides his lamp
    if t >= LOOP_T: return 1.0
    for a, b in BLINKS:
        if a <= t < b: return 0.0
    if DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < COVER: return EMB
    if COVER <= t < UNCOV: return 0.0
    return 1.0
def world_f(t):                                                                     # moon / sky: off in blinks and the black, low in embers, ON in the moonlight run
    if t >= LOOP_T: return 1.0
    for a, b in BLINKS:
        if a <= t < b: return 0.0
    if DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < COVER: return 0.15
    return 1.0
def hush_f(t):                                                                      # its face lights (0 before it is seen at step 2)
    if t < BLINKS[1][1] or t >= LOOP_T: return 0.0
    w = world_f(t)
    if w == 0.0: return 0.0
    if DARK1 <= t < COVER: return 0.35
    if COVER <= t < UNCOV: return 0.6
    return 1.0
EXTRA = (DARK0, DARK1, COVER, UNCOV, STEP7, 16.4)
def ksF(e0, fn, extra=()):
    pts = sorted({0.0, LOOP_T} | {a for a, b in BLINKS} | {b for a, b in BLINKS} | set(EXTRA) | set(extra))
    return [(t, e0 * fn(t)) for t in pts]
TX0 = 28.7                                                                          # train origin x at rest (back platform at x 0..0.9)
def front_x(t):                                                                     # stopped; pulls away from 11.0
    if t < 11.0 or t >= LOOP_T: return TX0
    return TX0 + 0.8 * (t - 11.0) ** 2
def disp(t): return front_x(t) - TX0

# ---------------- the frozen lake + the stone causeway (along x, top z = CZ) ----------------
CZ = 0.6
O["Ground"].hide_render = True; O["Ground"].hide_viewport = True                  # the lookdev ground has hills: use a flat lake instead
iceM = newM("S_Ice", (0.22, 0.3, 0.42), rough=0.18, metal=0.0)
pboxes("S_IcePlane", iceM, [((30, 0, -0.05), (1400, 1400, 0.1), (0, 0))])
snowM = newM("S_Snow", (0.7, 0.76, 0.9), rough=0.9)
stoneM = newM("S_Stone", (0.16, 0.16, 0.18), rough=0.85); ballM = newM("S_Ballast", (0.12, 0.11, 0.11), rough=0.95)
bm = bmesh.new()
for x0 in range(-60, 200, 20):                                                      # causeway: trapezoid, 4 m top, 6.4 m at the ice
    g = bmesh.ops.create_cube(bm, size=1.0)["verts"]
    for v in g:
        v.co.x = x0 + (v.co.x + 0.5) * 20.0; v.co.z = (v.co.z + 0.5) * CZ; v.co.y = v.co.y * (4.0 if v.co.z > 0.01 else 6.4)
mk("S_Causeway", bm, stoneM)
pboxes("S_CauseSnow", snowM, [((60, sy * 2.6, 0.32), (260, 0.9, 0.04), (math.radians(-sy * 28), 0)) for sy in (-1, 1)])
pboxes("S_Ballast", ballM, [((60, 0, CZ + 0.02), (260, 2.6, 0.05), (0, 0))])
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
pboxes("S_Rails", railM, [((60, sy * 0.72, CZ + 0.1), (260, 0.07, 0.06), (0, 0)) for sy in (-1, 1)])
pboxes("S_Sleepers", sleepM, [((-60 + k * 0.9, 0, CZ + 0.06), (0.24, 2.1, 0.05), (0, 0)) for k in range(290)])
pboxes("S_IceSnow", snowM, [((rr.uniform(-40, 60), rr.choice((1, -1)) * rr.uniform(4.5, 40), 0.01), (rr.uniform(1.5, 6), rr.uniform(0.8, 3), 0.02), (0, rr.uniform(0, 3)))
                            for _ in range(70)])
crackM = newM("S_Crack", (0.6, 0.75, 0.95), emit=0.15, rough=0.3)
pboxes("S_IceCracks", crackM, [((rr.uniform(-30, 40), rr.choice((1, -1)) * rr.uniform(4, 30), 0.006), (rr.uniform(1.0, 4.0), 0.025, 0.01), (0, rr.uniform(0, 3.14)))
                               for _ in range(60)])
reedM = newM("S_Reed", (0.2, 0.15, 0.07), rough=0.9)
REEDS = []
for k in range(26):
    cx = rr.uniform(-25, 30); cy = rr.choice((1, -1)) * rr.uniform(3.3, 4.6)
    if -2.5 < cx < 2.5 and cy > 0: continue                                         # keep the first footprint clear
    for j in range(9):
        h = rr.uniform(0.6, 1.4)
        REEDS.append(((cx + rr.uniform(-0.5, 0.5), cy + rr.uniform(-0.3, 0.3), h / 2), (0.025, 0.025, h), (rr.uniform(-0.15, 0.15), rr.uniform(0, 3))))
pboxes("S_Reeds", reedM, REEDS)
pineM = newM("S_Pine", (0.02, 0.045, 0.035), rough=1); pineS = newM("S_PineSnow", (0.6, 0.66, 0.8), rough=0.9)
bm = bmesh.new(); bm2 = bmesh.new()
for k in range(200):                                                                # far shores
    a = rr.uniform(0, 2 * math.pi); d = rr.uniform(70, 140); x = 30 + math.cos(a) * d * 1.6; yv = math.sin(a) * d
    h = rr.uniform(7, 15)
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, yv, -0.4 + h * (0.25 + lv * 0.22)), verts=g)
    g = bmesh.ops.create_cone(bm2, cap_ends=True, segments=7, radius1=h * 0.1, radius2=0.0, depth=h * 0.18)["verts"]
    bmesh.ops.translate(bm2, vec=(x, yv, -0.4 + h * 0.9), verts=g)
mk("S_Pines", bm, pineM); mk("S_PineTops", bm2, pineS)
# a little island with two pines and a dark signal post (background, lake side)
mk("S_Island", sph(6, 16, 8), snowM, (-22, 38, -4.2), scl=(1.4, 1.0, 1.0), smooth=True)

# ---------------- the last train (engine + 3 cars); the last car has a lit back platform at x 0..0.9 ----------------
TR = empty("S_Train", (front_x(0), 0, CZ))
for f in range(1, END + 1):
    TR.location[0] = front_x((f - 1) / FPS); TR.keyframe_insert("location", index=0, frame=f)
lin(TR)
carM = newM("S_CarBody", (0.08, 0.16, 0.3), rough=0.5, metal=0.2); roofM = newM("S_CarRoof", (0.5, 0.55, 0.65), rough=0.8)
engM = newM("S_Engine", (0.04, 0.05, 0.06), rough=0.4, metal=0.6)
winM = newM("S_CarWin", (1.0, 0.72, 0.4), emit=5.0)
wood = newM("S_Wood", (0.16, 0.09, 0.05), rough=0.8); iron = newM("S_Iron", (0.05, 0.07, 0.08), rough=0.5, metal=0.6)
brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9)
pboxes("S_EngBody", engM, [((-2.9, 0, 1.0), (5.4, 2.2, 0.9), (0, 0)), ((-4.8, 0, 2.0), (1.6, 2.4, 2.2), (0, 0))], parent=TR)
mk("S_EngBoiler", cyl(0.85, 0.85, 3.6, 20), engM, (-1.9, 0, 2.0), (0, math.pi / 2, 0), parent=TR)
mk("S_EngStack", cyl(0.25, 0.35, 0.9, 12), engM, (-0.6, 0, 3.1), parent=TR)
pboxes("S_EngCabWin", winM, [((-4.8, sy * 1.21, 2.4), (0.8, 0.02, 0.6), (0, 0)) for sy in (-1, 1)], parent=TR)
headM = newM("S_Headlamp", (1.0, 0.9, 0.7), emit=12.0)
pboxes("S_EngLamp", headM, [((0.0, 0, 2.0), (0.06, 0.4, 0.4), (0, 0))], parent=TR)
HEAD = light("S_HeadL", "SPOT", 3000, (1.0, 0.9, 0.7), (0.2, 0, 2.0), TR); HEAD.rotation_euler = (0, -math.pi / 2, 0); HEAD.data.spot_size = math.radians(40)
CARS = []; CW = []; CR = []
for c in range(3):
    xc = -5.6 - 0.6 - 3.4 - c * 7.4
    CARS.append(((xc, 0, 1.6), (6.8, 2.6, 2.4), (0, 0))); CR.append(((xc, 0, 2.9), (6.9, 2.4, 0.3), (0, 0)))
    for k in range(7):
        for sy in (-1, 1): CW.append(((xc - 2.76 + k * 0.92, sy * 1.31, 1.9), (0.55, 0.02, 0.6), (0, 0)))
pboxes("S_Cars", carM, CARS, parent=TR); pboxes("S_CarRoofs", roofM, CR, parent=TR); pboxes("S_CarWins", winM, CW, parent=TR)
REAR = -27.8                                                                        # rear wall of the last car (local x)
PLX = REAR - 0.45                                                                   # back platform centre (local x); floor top local z 0.45
pboxes("S_Platform", wood, [((PLX, 0, 0.4), (0.9, 2.5, 0.1), (0, 0)), ((REAR - 1.05, 0, 0.2), (0.3, 1.0, 0.06), (0, 0))], parent=TR)   # floor + step
pboxes("S_PlatRail", iron, [((REAR - 0.88, sy * 1.2, 0.95), (0.04, 0.04, 1.0), (0, 0)) for sy in (-1, 1)] +
       [((REAR - 0.88, sy * 0.85, 1.42), (0.04, 0.75, 0.04), (0, 0)) for sy in (-1, 1)] +
       [((PLX, sy * 1.22, 1.42), (0.9, 0.04, 0.04), (0, 0)) for sy in (-1, 1)], parent=TR)
pboxes("S_PlatRoof", roofM, [((PLX - 0.05, 0, 3.0), (1.0, 2.5, 0.12), (0, 0))], parent=TR)
doorM = newM("S_DoorGlow", (1.0, 0.72, 0.42), emit=4.0)
pboxes("S_Door", doorM, [((REAR - 0.005, 0, 1.45), (0.02, 0.85, 1.9), (0, 0))], parent=TR)
pboxes("S_DoorFrame", wood, [((REAR - 0.02, sy * 0.48, 1.45), (0.05, 0.1, 2.0), (0, 0)) for sy in (-1, 1)] + [((REAR - 0.02, 0, 2.45), (0.05, 1.05, 0.1), (0, 0))], parent=TR)
DOORL = light("S_DoorL", "POINT", 60, (1.0, 0.7, 0.4), (REAR - 0.5, 0, 1.6), TR)
lampM = newM("S_Bulb", (1.0, 0.7, 0.35), emit=7.0)
LPV = empty("S_LampPiv", (PLX - 0.2, 0.0, 2.95), TR)                                # platform lamp: swings on every step
mk("S_LampCord", cyl(0.008, 0.008, 0.35, 6), iron, (0, 0, -0.17), parent=LPV)
mk("S_LampShade", cyl(0.06, 0.15, 0.12, 14), brass, (0, 0, -0.4), parent=LPV)
mk("S_BulbO", sph(0.05, 10, 6), lampM, (0, 0, -0.48), parent=LPV, smooth=True)
LAMPL = light("S_LampL", "POINT", 45, (1.0, 0.7, 0.4), (0, 0, -0.6), LPV)
for f in range(1, END + 1):
    t = (f - 1) / FPS; a = 0.0
    for s in STEPS:
        if 0 <= t - s < 3.0: a += 0.25 * math.exp(-(t - s) * 1.6) * math.sin((t - s) * 7.0)
    if t >= 11.0: a += 0.12 * math.sin((t - 11.0) * 3.0) * min(1.0, (t - 11.0))
    key(LPV, "rotation_euler", f, a, 1)
lin(LPV)
TRAINL = light("S_TrainGlow", "POINT", 600, (1.0, 0.65, 0.35), (-12.0, -2.0, 2.0), TR)
TRAINL2 = light("S_TrainGlow2", "POINT", 400, (1.0, 0.65, 0.35), (-22.0, 2.5, 2.0), TR)
PLW = lambda t: Vector((front_x(t) + PLX, 0.0, CZ + 0.45))                         # Rook's spot on the platform (world)

# ---------------- footprints + snow puffs (one per step) ----------------
fpM = newM("S_FootPrint", (0.01, 0.015, 0.04), rough=1.0)
puffM = newM("S_Puff", (0.8, 0.85, 0.95), emit=0.2, rough=0.9)
def footprint(i, pos, yaw_deg, t_on, z=0.006, size=1.0):
    bm = bmesh.new()
    g = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=6, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(1.1, 1.9, 0.05), verts=g)
    for tx in (-0.45, 0.0, 0.45):
        g = bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=5, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(0.26, 0.36, 0.05), verts=g)
        bmesh.ops.translate(bm, vec=(tx * 1.3, 2.15, 0), verts=g)
    o = mk("S_Foot%d" % i, bm, fpM, (pos[0], pos[1], z), (0, 0, math.radians(yaw_deg + 180)), smooth=True)
    for t, s in ((0, 0.001), (t_on - 0.01, 0.001), (t_on, size), (LOOP_T - 0.01, size), (LOOP_T, 0.001)):
        key(o, "scale", F(t), Vector((s, s, s)))
    interp(o, "CONSTANT")
    for k in range(9):                                                              # the puff: snow chunks fly up and out, then vanish
        a = k / 9 * 2 * math.pi + rr.uniform(-0.3, 0.3); r0 = rr.uniform(1.4, 2.2) * size; hz = rr.uniform(0.8, 1.8) * size
        c = mk("S_Puff%d_%d" % (i, k), sph(rr.uniform(0.18, 0.35) * size, 8, 5), puffM, (pos[0], pos[1], z), smooth=True)
        p0 = Vector((pos[0] + math.cos(a) * 0.6, pos[1] + math.sin(a) * 0.6, z + 0.1)); p1 = Vector((pos[0] + math.cos(a) * r0, pos[1] + math.sin(a) * r0, z + hz))
        p2 = Vector((pos[0] + math.cos(a) * r0 * 1.3, pos[1] + math.sin(a) * r0 * 1.3, z + 0.2))
        for t, p, s in ((0, p0, 0.001), (t_on - 0.01, p0, 0.001), (t_on, p0, 1.0), (t_on + 0.3, p1, 1.2), (t_on + 0.9, p2, 0.6), (t_on + 1.2, p2, 0.001), (LOOP_T, p0, 0.001)):
            key(c, "location", F(t), p); key(c, "scale", F(t), Vector((s, s, s)))
        lin(c)
    return o

# ---------------- sky / moon ----------------
EL = math.radians(26.0); AZ = math.radians(60)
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
sm = lambda u: u * u * (3 - 2 * u)
XS = -5.6                                                                           # where he stops (his lamp's last place)
def rpos(t):
    if t < 3.9 or t >= LOOP_T: return PLW(t)
    if t < 4.15: return PLW(t).lerp(Vector((-0.55, 0.0, CZ + 0.2)), sm((t - 3.9) / 0.25))            # down the step
    if t < 4.4: return Vector((-0.55, 0.0, CZ + 0.2)).lerp(Vector((-0.9, 0.0, CZ + 0.06)), sm((t - 4.15) / 0.25))
    if t < 6.7: return Vector((-0.9 + (XS + 0.9) * (t - 4.4) / 2.3, 0.0, CZ + 0.06))                # walks AWAY along the track
    if t < 9.55: return Vector((XS, 0.0, CZ + 0.06))
    if t < 12.0:                                                                                    # runs back in the moonlight
        u = (t - 9.55) / 2.45; tgt = Vector((front_x(12.0) + REAR - 1.15, 0.0, CZ + 0.06))
        return Vector((XS, 0.0, CZ + 0.06)).lerp(tgt, u)
    if t < 12.25:                                                                                   # hops onto the moving platform
        u = (t - 12.0) / 0.25; a = Vector((front_x(t) + REAR - 1.15 + 0.0, 0, CZ + 0.06)); b = PLW(t)
        p = a.lerp(b, sm(u)); p.z += 0.35 * math.sin(u * math.pi); return p
    return PLW(t)
WALKB = lambda t: (0.03 * abs(math.sin(t * 13)) if 4.4 <= t < 6.7 else (0.05 * abs(math.sin(t * 20)) if 9.55 <= t < 12.0 else 0.0))
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = rpos(t).copy(); p.z += WALKB(t)
    for s in STEPS:
        if 0 <= t - s < 0.12: p.z += 0.05
    key(R, "location", f, p)
interp(R, "LINEAR")
# yaw: 180 faces +y (the lake), 270 faces -x (down the causeway), 90 faces +x (to the train), 360 faces -y
RZ = [(0, 180), (2.85, 180), (2.95, 180), (3.85, 180), (4.0, 270), (9.3, 270), (9.55, 90), (12.3, 90), (12.45, 270), (16.2, 270), (16.4, 360), (18.3, 360),
      (18.5, 390), (LOOP_T - 0.05, 390), (LOOP_T, 180)]
for t, a in RZ: key(R, "rotation_euler", F(t), math.radians(a), 2)
interp(R, "LINEAR")
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None
FILL = O["Fill"]
for t in range(0, 23):
    tt_ = min(float(t), LOOP_T - 0.01); p = rpos(tt_) + Vector((1.2, -1.4, 1.7))
    key(FILL, "location", F(tt_), p)
key(FILL, "location", F(LOOP_T), rpos(0.0) + Vector((1.2, -1.4, 1.7)))
lin(FILL)
# head: yaw / pitch (beak up = negative pitch). Before the lure he looks up at it; the honest-key segment = Film 48/49 timing,
# glance yaw mirrored for this camera side (-85)
HY = [(0, 0), (1.0, 0), (1.15, -25), (2.8, -25), (2.95, 0), (5.0, 0), (5.1, 35), (6.6, 35), (6.75, 0), (9.5, 0), (12.4, 0), (12.5, 0),
      (16.4, -18), (18.2, -18), (18.35, 0), (20.35, 0), (20.5, -85), (21.7, -85), (21.85, 0), (LOOP_T - 0.01, 0), (LOOP_T, 0)]
HPt = [(0, -4), (1.0, -4), (1.15, -22), (2.8, -22), (2.95, -6), (4.4, -6), (6.6, -6), (6.75, -24), (7.6, -24), (7.7, -4), (9.4, -4), (12.3, -4), (12.45, -14),
       (16.2, -14), (16.4, -4), (18.4, -4), (18.55, -28), (20.3, -28), (20.45, -6), (21.85, -6), (LOOP_T - 0.01, -4), (LOOP_T, -4)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
# HONEST KEY (same as Films 48/49): at 19.75-20.15 the key SPINS (two turns) with three FAST ticks 0.12 s apart + three tiny cap bobs
TICKS = [19.80, 19.92, 20.04]
def key_rot(t):
    spin = min(1.0, max(0.0, (t - 19.75) / 0.40)) if t < LOOP_T else 0.0
    return -0.5 * t - 4 * math.pi * spin - 0.35 * sum(1 for s in TICKS if t >= s and t < LOOP_T)
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1): key(o, "rotation_euler", f, key_rot((f - 1) / FPS), 0)
    lin(o)
for n_ in ("R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; z0 = o.location.z
    key(o, "location", 1, z0, 2)
    for s in TICKS: key(o, "location", F(s) - 1, z0, 2); key(o, "location", F(s), z0 + 0.035, 2); key(o, "location", F(s) + 2, z0, 2)
    key(o, "location", END, z0, 2); lin(o)
WR = O["R_Wing-1"]; WL_ = O["R_Wing1"]
W0 = {-1: (WR.location.copy(), WR.rotation_euler.copy()), 1: (WL_.location.copy(), WL_.rotation_euler.copy())}
def rest(sd): return W0[sd][0], Vector(W0[sd][1])
def flick(sd): return W0[sd][0] + Vector((-sd * 0.06, -0.04, 0.12)), Vector(W0[sd][1]) + Vector((0, sd * 0.9, 0))
def clamp(sd): return W0[sd][0] + Vector((sd * 0.05, 0.16, 0.06)), Vector(W0[sd][1]) + Vector((math.radians(55), sd * -0.4, 0))
def tuck(sd): return W0[sd][0] + Vector((0, 0.02, 0.05)), Vector(W0[sd][1]) + Vector((math.radians(20), 0, 0))
def cover(sd): return W0[sd][0] + Vector((sd * 0.02, -0.18, 0.42)), Vector(W0[sd][1]) + Vector((math.radians(-70), sd * 0.5, 0))   # wing over his lamp-eye
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    if sd < 0:
        wkey(sd, 3.1, rest(sd)); wkey(sd, 3.3, flick(sd)); wkey(sd, 3.9, flick(sd)); wkey(sd, 4.05, rest(sd))       # "Follow my lamp." (points down the line)
        wkey(sd, 9.3, rest(sd)); wkey(sd, 9.45, cover(sd)); wkey(sd, 12.3, cover(sd)); wkey(sd, 12.45, rest(sd))   # wing over his lamp, runs
        wkey(sd, 20.2, rest(sd)); wkey(sd, 20.32, clamp(sd)); wkey(sd, 21.75, clamp(sd)); wkey(sd, 21.9, rest(sd))   # one wing CLAMPS the key
    else:
        wkey(sd, 18.4, rest(sd)); wkey(sd, 18.55, tuck(sd)); wkey(sd, 20.2, tuck(sd)); wkey(sd, 20.35, rest(sd))
        wkey(sd, 7.6, rest(sd)); wkey(sd, 7.8, tuck(sd)); wkey(sd, 9.2, tuck(sd)); wkey(sd, 9.35, rest(sd))
    wkey(sd, LOOP_T - 0.01, rest(sd)); wkey(sd, LOOP_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]                                        # hmph foot kick
for t, a in ((0, 0), (18.9, 0), (19.02, -35), (19.2, 0), (LOOP_T, 0)): key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)

# ---------------- the Hush (approved model; only place / lean / yaw / pupils / finger animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def yaw_to(src, dst):
    v = dst - src; return math.degrees(math.atan2(v.x, -v.y))
def fwd(yaw): a = math.radians(yaw); return Vector((math.sin(a), -math.cos(a), 0))
EYE_P = PLW(0) + Vector((0, 0, 1.05))
def eye_at(t): return rpos(t) + Vector((0, 0, 1.05))
# (time, base xy, lean, look-at point, footprint xy or None)
HB = [(0.0, (-30.0, 60.0), 0, EYE_P),                                                # hidden far away (frame 0 shows only the step)
      (STEPS[1], (-1.2, 9.6), 20, EYE_P),                                             # step 2: leaning over the last car
      (STEPS[2], (-2.6, 8.4), 14, eye_at(STEPS[2])),                                  # lure steps after HIS lamp, along -x
      (STEPS[3], (-4.0, 7.8), 18, eye_at(STEPS[3])),
      (STEPS[4], (-5.4, 7.2), 24, eye_at(STEPS[4])),
      (STEPD, (-6.2, 5.6), 34, eye_at(STEPD)),                                        # step 6 in the black, right over him
      (STEP7, (-6.4, 3.6), 22, Vector((XS, 0.0, CZ + 1.0))),                         # step 7: onto the spot where his lamp was
      (LOOP_T, (-30.0, 60.0), 0, EYE_P)]
FOOT1 = (-1.7, 4.3)                                                                  # step 1 lands beside the train (it is not seen yet)
HK = []
for t, b, lean, look in HB:
    base = Vector((b[0], b[1], 0.0)); yaw = yaw_to(base + Euler((0, 0, 0)).to_matrix() @ Vector((0, 0, 0)), look)
    HK.append((t, base, lean, yaw))
def hstate(t):
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    loc = k[1].copy() + (Vector((0, 0, -60.0)) if (t < STEPS[1] or t >= LOOP_T) else Vector((0, 0, 0)))
    key(H, "location", f, loc); key(H, "rotation_euler", f, Euler((math.radians(k[2]), 0, math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
FOOTS = [footprint(0, FOOT1, yaw_to(Vector((FOOT1[0], FOOT1[1], 0)), EYE_P), STEPS[0], size=1.15)]
for i, (t, base, lean, yaw) in enumerate(HK[1:-1]):
    p = base + fwd(yaw) * 2.9
    if t == STEP7: p = Vector((XS, 0.15, 0.0))
    z = CZ + 0.075 if abs(p.y) < 2.0 else (0.006 if abs(p.y) > 3.2 else 0.32)
    FOOTS.append(footprint(i + 1, (p.x, p.y), yaw, t, z=z, size=1.0))
for n_ in ("H_Finger", "H_Hand"):                                                   # finger at its mouth from step 5 on (shh)
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEPS[4] - 0.01, -1.3), (STEPS[4], 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
# eyes = beats inside the steps: OPEN on his lamp at step 2, narrow at step 3, wide at the lens at step 5, narrow searching at step 7,
# fixed on his lamp again (can't step) after he uncovers it
EYEK = [(0.0, 0.0, 1.0, 1.0), (STEPS[1], 0.0, 1.2, 1.1), (STEPS[2], 0.0, 0.5, 1.05), (STEPS[3], 0.0, 1.0, 1.0), (STEPS[4], 0.0, 1.3, 1.3),
        (STEPD, 0.0, 1.0, 1.0), (STEP7, 0.0, 0.4, 1.1), (UNCOV, 0.0, 1.0, 1.0), (LOOP_T, 0.0, 1.0, 1.0)]
for n_ in ("H_Pupil-1", "H_Pupil1"):
    o = O[n_]; x0 = o.location.x; s0 = o.scale.copy()
    for t, dx, sz, sx in EYEK:
        key(o, "location", F(t), x0 + dx, 0); key(o, "scale", F(t), Vector((s0.x * sx, s0.y, s0.z * sz)))
    interp(o, "CONSTANT")
def track(lt, tgt="H_Mask"):
    c = lt.constraints.new("TRACK_TO"); c.target = O[tgt]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    c = lt.constraints.new("COPY_LOCATION"); c.target = O[tgt]; c.use_offset = True
mask_spot = light("T_MaskLight", "SPOT", 260, (1.0, 0.75, 0.45), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30); track(mask_spot)
rim = light("T_HushRim", "SPOT", 1900, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40); track(rim)
moonF = light("T_MoonFace", "SPOT", 550, (0.7, 0.82, 1.0), (0, 0, 0)); moonF.data.spot_size = math.radians(30); track(moonF)
warmF = light("T_WarmFace", "SPOT", 600, (1.0, 0.55, 0.25), (0, 0, 0)); warmF.data.spot_size = math.radians(30); track(warmF)
for lt, a in ((mask_spot, (-1.0, -8.5, -3.0)), (rim, (5.0, 9.0, 8.0)), (moonF, (-4.0, -3.0, 3.0)), (warmF, (2.0, -5.0, -2.0))):
    lt.location = Vector(a)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))
beam = light("T_Beam", "SPOT", 2000, (1.0, 0.1, 0.05), (0, 0, 0)); beam.data.spot_size = math.radians(9); beam.data.spot_blend = 0.4
beam.parent = HP; beam.location = (-0.11, -0.3, 0.06)
c = beam.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

# LANTERNFOLD egg (new place): on the ice at the foot of the causeway, by the back of the last car (0-1.0 s, 4.2-5.6 s, loop)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (1.6, 3.5, 0.12), size=0.18)
except Exception as e:
    print("egg failed", e)

# ---------------- lights ----------------
lit = lambda t: 1.0 if base_f(t) > 0.5 else 0.0
keyE(mask_spot, ksF(260, hush_f), "CONSTANT"); keyE(rim, ksF(1900, hush_f), "CONSTANT"); keyE(moonF, ksF(550, hush_f), "CONSTANT")
keyE(warmF, ksF(600, lambda t: lit(t) * (1.0 if hush_f(t) > 0 else 0.0)), "CONSTANT")
beam_on = lambda t: 1.0 if (lit(t) and hush_f(t) > 0 and (1.0 <= t < 2.9 or 4.4 <= t < 7.0 or UNCOV <= t < 16.2)) else 0.0
keyE(beam, ksF(2000, beam_on, (2.9, 4.4, 16.2)), "CONSTANT")
keyE(LAMPL, ksF(45, base_f), "CONSTANT"); keyE(DOORL, ksF(60, base_f), "CONSTANT")
lq = lampM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(lq, lampM.node_tree, ksF(7.0, base_f), "CONSTANT")
dq = doorM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(dq, doorM.node_tree, ksF(4.0, base_f), "CONSTANT")
trn = lambda t: max(base_f(t), 0.3) if base_f(t) > 0 else (0.15 if world_f(t) > 0 else 0.05)
keyE(TRAINL, ksF(600, trn), "CONSTANT"); keyE(TRAINL2, ksF(400, trn), "CONSTANT")
wq = winM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(wq, winM.node_tree, ksF(5.0, trn), "CONSTANT")
keyE(HEAD, ksF(3000, lambda t: max(base_f(t), 0.2)), "CONSTANT")
keyE(FILL, ksF(30, lambda t: max(base_f(t), 0.5 * world_f(t))), "CONSTANT"); keyE(MK, ksF(3.2, world_f), "CONSTANT")
keyval(BGS, w.node_tree, ksF(1.0, lambda t: max(world_f(t), 0.0)), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, ksF(6, lambda t: 1.0 if world_f(t) > 0 else 0.0), "CONSTANT")
cq = crackM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(cq, crackM.node_tree, ksF(0.15, world_f), "CONSTANT")
pq_ = puffM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(pq_, puffM.node_tree, ksF(0.2, world_f), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, ksF(lo.data.energy, world_f), "CONSTANT")
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]    # his signal lamp: 96 = 1.6, 60 = 1.0, 0 dark, 21 = 0.35
def eye_f(t):
    if base_f(t) == 0.0: return 0
    if DARK1 <= t < COVER: return 21
    if t >= 16.4: return 60
    return 96
SE = [(t, eye_f(t)) for t, _ in ksF(1, base_f)]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
def green_f(t):
    if hush_f(t) == 0.0 and not (DARK0 <= t < DARK1 and t >= STEPD): return 0.0
    if DARK0 <= t < DARK1: return 16
    return 14
GR = [(t, green_f(t)) for t, _ in ksF(1, base_f, (STEPD,))]
keyE(greenL, [(t, e * 11.5) for t, e in GR], "CONSTANT")
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(gm, M("H_Green").node_tree, GR, "CONSTANT")
hl = lambda t: 1.0 if hush_f(t) >= 0.6 else (0.5 if hush_f(t) > 0 else 0.0)
for mn in ("H_Bone", "H_Pale"):
    bs = M(mn).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e0 = bs.default_value * (0.55 if mn == "H_Bone" else 1.0)
    keyval(bs, M(mn).node_tree, ksF(e0, hl), "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, ksF(e0, hl), "CONSTANT")
if EGG is not None:
    pq = M("LF_Paper").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(pq, M("LF_Paper").node_tree, ksF(3.0, world_f), "CONSTANT")

# ---------------- each step shakes the camera; the moving train rumbles ----------------
RIG = empty("Cam_Rig", (0, 0, 0))
for f in range(1, END + 1):
    t = (f - 1) / FPS; sh = 0.0
    for s in STEPS:
        if 0 <= t - s < 1.2:
            u = t - s; sh += 0.035 * math.exp(-u * 9) * math.sin(u * 70)
    key(RIG, "location", f, Vector((0, 0, sh)))
lin(RIG)
TRIG = empty("Cam_TrainRig", (0, 0, 0), TR)                                           # cameras riding the train (small rumble)
for f in range(1, END + 1):
    t = (f - 1) / FPS; sh = 0.004 * math.sin(t * 2 * math.pi / 0.11) if t >= 11.0 else 0.0
    key(TRIG, "location", f, Vector((0, 0, sh)))
lin(TRIG)

# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None, tparent="same"):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.02; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc; c.parent = parent or RIG
    if isinstance(look, str): tgt = O[look]
    else:
        tgt = bpy.data.objects.new("Cam_T_" + name, None); sc.collection.objects.link(tgt); tgt.location = look
        tgt.parent = (parent or RIG) if tparent == "same" else tparent
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
def mask_w(i):                                                                       # mask world position at Hush key i
    t, base, lean, yaw = HK[i]
    return base + Euler((math.radians(lean), 0, math.radians(yaw)), "XYZ").to_matrix() @ MASKL
PL = Vector((PLX, 0.0, 0.45))                                                        # platform spot (train-local)
C1 = ((-4.8, 8.2, 0.45), (0.1, 0.3, 1.6), 19)
cam("Cam_01", 0, *C1)                                                                # Rook small in the lit door; 0.27 the FOOTPRINT slams down by the train
m2 = mask_w(1); cam("Cam_02", STEPS[1], (-1.6, -4.6, 1.0), tuple(Vector((0.0, 0.0, 1.2)).lerp(m2, 0.55)), 15)   # step 2: the mask leans over the last car
cam("Cam_03", 2.9, tuple(PL + Vector((0.15, 2.1, 1.0))), tuple(PL + Vector((0, 0, 1.05))), 24, TRIG)                  # Rook: "Not the train. Follow my lamp."  (camera on the train)
cam("Cam_04", 4.2, (-3.0, -12.0, 1.3), (-3.0, 3.0, 5.0), 14)                         # wide from the ice: he walks away, lure steps 3-4, footprints going left
cam("Cam_05", 5.65, (0.8, -1.2, CZ + 0.5), (-5.0, 3.5, 5.2), 14)                        # behind him low: his lamp blinks, it follows (step 5)
cam("Cam_06", 6.6, (XS - 1.6, -1.6, CZ + 0.25), (XS + 0.3, 1.5, 6.0), 12)          # SMALL YOU, GIANT ABOVE: tiny Rook, the mask leaning over
cam("Cam_07", DARK1, (-0.3, -1.1, -0.02), (-0.11, -0.2, 0.3), 30, HP)              # SIGNATURE EYE macro (0.35) "...Don't move."
cam("Cam_08", COVER, (2.5, -7.5, 1.3), (XS + 1.5, 0.5, 3.0), 18)                   # moonlight: wing over his lamp, he runs; step 7 lands where he stood
cam("Cam_09", 10.9, (3.0, -4.0, 1.0), (-1.5, 0.0, 1.0), 20)            # the train starts, he runs and hops on the back platform
cam("Cam_10", UNCOV, tuple(PL + Vector((0.35, 0.55, 1.1))), tuple(mask_w(6) + Vector((0, 0, -2.5))), 18, TRIG, RIG)   # over his shoulder: his lamp shines back - it can't step
cam("Cam_11", 14.6, (4.0, -30.0, 7.0), (3.0, 0.0, 3.0), 16)                          # wide over the ice: the train away, the Hush left behind, the footprint trail
cam("Cam_12", 16.4, tuple(PL + Vector((0.08, -0.95, 0.85))), tuple(PL + Vector((0, 0, 1.05))), 18, TRIG)   # Rook to us: "Seven steps. It followed my lamp."
cam("Cam_13", 18.3, tuple(PL + Vector((-1.45, -1.0, 1.05))), tuple(PL + Vector((0, 0.05, 0.85))), 26, TRIG)  # HONEST KEY: hmph, key spins, wing, glance
cam("Cam_14", LOOP_T, *C1)                                                           # LOOP: back to shot 1
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film45.blend"))
print("film45 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "egg", EGG is not None)
