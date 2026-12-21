# GLOAMRUN 3D Film 49 "The Crossing" (VERTICAL short, 22.5 s). PLACE + RULE LINE hook ("On this line, it steps in the dark.") + COUNT ITS STEPS
# (IT MOVES WHEN THE LAMP BLINKS, CANON) + ROOK'S HONEST KEY (same 2 s as Film 48) + SIGNATURE EYE + SMALL YOU, GIANT ABOVE, seamless LOOP.
# Run INSIDE Blender on hush_lookdev.blend. A crossing keeper's hut on iron legs beside a snowy level crossing in a pine forest at night;
# a snowman stands by the crossing; the last train waits far down the line (headlamp).
# Frame 0: the lit mask fills hut window 2, eyes SHUT; 0.12-0.27 blink -> one step closer, eyes OPEN (step 1). Step 2: it bends over the crossing.
# Clever move (new): Rook's eye can't stop blinking - so he finds a friend who never blinks. He takes the hut's hand lantern down the ladder,
# asks the snowman "You. Watch it for me." (steps 4-5 outside, step 6 in the black, eye macro 0.35 "...Don't move."), hangs the LIT lantern on
# the snowman's stick arm, its coal eyes on the Hush. His own eye blinks once more - and it does NOT step. The last train rushes over the crossing
# between them. "Six steps. My friend never blinks." -> HONEST KEY: "Hmph. Too slow." 0.3 s -> key SPINS + three FAST ticks -> wing -> "...Not a word." -> loop.
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film44"; os.makedirs(OUT, exist_ok=True)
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
for o in list(bpy.data.objects):                                                    # hide the lookdev toy train + rails (we build our own)
    if o.name.startswith(("Rail", "GroundLetter", "Car", "Cab", "Wheel", "Boiler", "Stack", "Lamp")) and not o.name.startswith("CarI"):
        o.hide_render = True; o.hide_viewport = True
rr = random.Random(4949)
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rot in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[0], 3, "X") @ Matrix.Rotation(rot[1], 3, "Z"), verts=g)
        bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)
def sph(r, u=16, v=10):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r); return bm

# ---------------- timing ----------------
LOOP_T = 22.0
BLINKS = [(0.12, 0.27), (2.45, 2.60), (4.85, 5.00), (7.25, 7.40), (9.65, 9.80)]     # his lamp-eye blinks dark; lit again = one STEP closer
DARK0, DARK1 = 11.0, 12.0                                                           # long dark; step 6 in the black at 11.5
STEPD = 11.5
LANT = 14.2                                                                         # the lantern on the snowman is lit
TEST = (14.85, 15.0)                                                                # his eye blinks once more -> NO step (the snowman watches)
OUTS = 6.0                                                                          # cut: Rook outside at the bottom of the ladder
EMB = 0.06
STEPS = [b for a, b in BLINKS] + [STEPD]                                            # 6 steps
def base_f(t):                                                                      # 1 = lit, 0 = blink dark, EMB = embers (peak)
    if t >= LANT: return 1.0
    for a, b in BLINKS:
        if a <= t < b: return 0.0
    if DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < LANT: return EMB
    return 1.0
def ksF(e0, fn, extra=()):
    pts = sorted({0.0, LOOP_T} | {a for a, b in BLINKS} | {b for a, b in BLINKS} | {DARK0, DARK1, LANT, TEST[0], TEST[1]} | set(extra))
    return [(t, e0 * fn(t)) for t in pts]
def front_x(t):                                                                     # the last train: waits far down the line, then rushes over the crossing
    return -40.0 if (t < 14.0 or t >= LOOP_T) else -40.0 + 18.0 * (t - 14.0)

# ---------------- the CROSSING KEEPER'S HUT on iron legs (floor z=0, window side y=+W, along x) ----------------
W = 1.0; CL = 2.6; CH = 2.4
WZ0, WZ1, WWD = 0.8, 2.0, 0.9
WX = [-1.5, 0.0, 1.5]                                                               # 3 windows on the crossing side, 2 = east
WZC = (WZ0 + WZ1) / 2
GZ = -4.5
wood = newM("S_Wood", (0.16, 0.09, 0.05), rough=0.8); woodD = newM("S_WoodD", (0.07, 0.04, 0.025), rough=0.85)
iron = newM("S_Iron", (0.05, 0.07, 0.08), rough=0.5, metal=0.6); ironD = newM("S_IronD", (0.02, 0.025, 0.03), rough=0.6, metal=0.5)
ceilM = newM("S_Ceil", (0.1, 0.08, 0.06), rough=0.8)
brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9)
frost = newM("S_Frost", (0.75, 0.85, 0.95), emit=0.25, rough=0.9)
pboxes("S_Floor", wood, [((0, 0, -0.05), (2 * CL + 0.2, 2 * W + 0.2, 0.1), (0, 0))])
pboxes("S_Planks", woodD, [((x, 0, 0.002), (0.015, 2 * W, 0.01), (0, 0)) for x in [-2.5 + 0.25 * i for i in range(21)]])
pboxes("S_Roof", ceilM, [((0, 0, CH + 0.05), (2 * CL + 0.5, 2 * W + 0.6, 0.1), (0, 0))])
snowR = newM("S_SnowRoof", (0.68, 0.74, 0.88), rough=0.9)
pboxes("S_RoofSnow", snowR, [((0, 0, CH + 0.16), (2 * CL + 0.45, 2 * W + 0.55, 0.12), (0, 0))])
pboxes("S_Beams", woodD, [((x, 0, CH - 0.05), (0.1, 2 * W, 0.1), (0, 0)) for x in (-2.2, -0.75, 0.75, 2.2)])
pboxes("S_EndWalls", wood, [((sx * CL, 0, CH / 2), (0.1, 2 * W + 0.2, CH + 0.1), (0, 0)) for sx in (1,)] +
       [((-CL, sy * 0.75, CH / 2), (0.1, 0.5, CH + 0.1), (0, 0)) for sy in (-1, 1)] + [((-CL, 0, 2.2), (0.1, 1.0, 0.5), (0, 0))] +
       [((0, -W - 0.05, CH / 2), (2 * CL, 0.1, CH + 0.1), (0, 0))])
pboxes("S_Door", woodD, [((-CL - 0.02, 0.0, 0.98), (0.06, 0.95, 1.95), (0, 0))])
y = W + 0.05
WALL = [((0, y, WZ0 / 2), (2 * CL, 0.1, WZ0), (0, 0)), ((0, y, (WZ1 + CH) / 2), (2 * CL, 0.1, CH - WZ1), (0, 0))]
edges = [-CL] + sum([[x - WWD / 2, x + WWD / 2] for x in WX], []) + [CL]
for k in range(0, len(edges), 2):
    a, b = edges[k], edges[k + 1]
    if b - a > 0.01: WALL.append((((a + b) / 2, y, WZC), (b - a, 0.1, WZ1 - WZ0), (0, 0)))
pboxes("S_Walls", wood, WALL)
pboxes("S_WallPlanks", woodD, [((x, W - 0.005, 0.4), (0.012, 0.02, 0.8), (0, 0)) for x in [-2.5 + 0.2 * i for i in range(26)]])
FR = []
for x in WX:
    FR += [((x, W, WZ0 - 0.03), (WWD + 0.1, 0.3, 0.06), (0, 0)), ((x, W, WZ1 + 0.03), (WWD + 0.1, 0.14, 0.06), (0, 0)),
           ((x - WWD / 2, W, WZC), (0.07, 0.14, WZ1 - WZ0), (0, 0)), ((x + WWD / 2, W, WZC), (0.07, 0.14, WZ1 - WZ0), (0, 0)),
           ((x, W + 0.02, WZC), (0.03, 0.05, WZ1 - WZ0), (0, 0))]
pboxes("S_Frames", woodD, FR)
FRO = []
for x in WX:
    for cx in (x - WWD / 2, x + WWD / 2):
        for cz in (WZ0, WZ1):
            for k in range(5):
                u = rr.uniform(0, 0.2); v = rr.uniform(0, 0.2 - u); sx = 1 if cx < x else -1; sz = 1 if cz == WZ0 else -1
                FRO.append(((cx + sx * (0.03 + u), W - 0.02, cz + sz * (0.03 + v)), (rr.uniform(0.04, 0.09), 0.01, rr.uniform(0.04, 0.09)), (0, rr.uniform(0, 3))))
pboxes("S_FrostBits", frost, FRO)
# keeper's things: a bench, a flag rack, the hand-lantern hook on the back wall
pboxes("S_Bench", woodD, [((1.2, -W + 0.3, 0.45), (1.4, 0.45, 0.06), (0, 0))] + [((1.2 + dx, -W + 0.3, 0.22), (0.06, 0.4, 0.44), (0, 0)) for dx in (-0.6, 0.6)])
flagR = newM("S_FlagR", (0.7, 0.06, 0.04), rough=0.7); flagG = newM("S_FlagG", (0.05, 0.4, 0.12), rough=0.7)
pboxes("S_FlagRed", flagR, [((2.45, -0.5, 1.5), (0.02, 0.3, 0.22), (0, 0))]); pboxes("S_FlagGreen", flagG, [((2.45, -0.15, 1.5), (0.02, 0.3, 0.22), (0, 0))])
pboxes("S_FlagSticks", woodD, [((2.47, dy, 1.25), (0.02, 0.02, 0.8), (0, 0)) for dy in (-0.63, -0.28)])
HOOK = Vector((-0.9, -W + 0.16, 1.32))
pboxes("S_Hook", iron, [((HOOK.x, -W + 0.08, HOOK.z + 0.17), (0.03, 0.14, 0.03), (0, 0))])
# two hanging lamps (warm) - they swing on each step
lampM = newM("S_Bulb", (1.0, 0.7, 0.35), emit=7.0)
LAMPS = []; LAMPL = []
for i, lx in enumerate((-1.2, 1.2)):
    pv = empty("S_LampPiv%d" % i, (lx, 0.0, CH - 0.02))
    mk("S_LampCord%d" % i, cyl(0.008, 0.008, 0.4, 6), ironD, (0, 0, -0.2), parent=pv)
    mk("S_LampShade%d" % i, cyl(0.06, 0.15, 0.12, 14), brass, (0, 0, -0.45), parent=pv)
    mk("S_BulbO%d" % i, sph(0.05, 10, 6), lampM, (0, 0, -0.53), parent=pv, smooth=True)
    LAMPL.append(light("S_LampL%d" % i, "POINT", 45, (1.0, 0.7, 0.4), (0, 0, -0.65), pv)); LAMPS.append(pv)
for pv in LAMPS:
    for f in range(1, END + 1):
        t = (f - 1) / FPS; a = 0.0
        for s in STEPS[:3]:
            if 0 <= t - s < 3.0: a += 0.22 * math.exp(-(t - s) * 1.6) * math.sin((t - s) * 7.0)
        key(pv, "rotation_euler", f, a, 1)
    lin(pv)
# legs, landing and ladder (west end)
pboxes("S_HutLegs", iron, [((x, sy, GZ / 2), (0.18, 0.18, -GZ), (0, 0)) for x in (-2.4, 2.4) for sy in (-0.85, 0.85)] +
       [((x, 0, GZ * 0.55), (0.06, 1.7, 0.06), (math.radians(68), 0)) for x in (-2.4, 2.4)])
pboxes("S_Landing", woodD, [((-CL - 0.45, 0, -0.05), (0.8, 1.0, 0.08), (0, 0))])
pboxes("S_Ladder", iron, [((-CL - 0.65, sy, GZ / 2), (0.04, 0.04, -GZ), (0, 0)) for sy in (-0.25, 0.25)] +
       [((-CL - 0.65, 0, GZ + 0.3 * k), (0.03, 0.5, 0.03), (0, 0)) for k in range(1, 15)])

# ---------------- outside: snowy level crossing in a pine forest ----------------
G = O["Ground"]; G.location = (0, 0, GZ); G.scale = (G.scale[0] * 20, G.scale[1] * 20, G.scale[2])
snowM = newM("S_Snow", (0.7, 0.76, 0.9), rough=0.9); G.data.materials.clear(); G.data.materials.append(snowM)
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
TY = 4.6; CX = 6.0
pboxes("S_Rails", railM, [((0, TY + sy * 0.72, GZ + 0.05), (220, 0.07, 0.06), (0, 0)) for sy in (-1, 1)])
pboxes("S_Sleepers", sleepM, [((-80 + k * 0.9, TY, GZ + 0.02), (0.24, 2.1, 0.05), (0, 0)) for k in range(190) if abs(-80 + k * 0.9 - CX) > 1.6])
roadM = newM("S_Road", (0.32, 0.3, 0.3), rough=0.9)
pboxes("S_CrossPlanks", woodD, [((CX + dx, TY, GZ + 0.06), (0.28, 2.4, 0.05), (0, 0)) for dx in (-1.35, -1.05, -0.75, -0.45, -0.15, 0.15, 0.45, 0.75, 1.05, 1.35)])
pboxes("S_RoadTrack", roadM, [((CX, -6.0, GZ + 0.01), (2.6, 18.0, 0.02), (0, 0)), ((CX, 15.6, GZ + 0.01), (2.6, 18.0, 0.02), (0, 0))])
xbuck = newM("S_Crossbuck", (0.85, 0.82, 0.75), rough=0.6)
redM = newM("S_XRed", (1.0, 0.08, 0.04), emit=6.0)
XL = []
for px, py in ((CX - 1.9, TY - 1.6), (CX + 1.9, TY + 1.6)):
    pboxes("S_XPole%d" % len(XL), iron, [((px, py, GZ + 1.6), (0.1, 0.1, 3.2), (0, 0)), ((px, py, GZ + 2.35), (0.7, 0.08, 0.08), (0, 0))])
    for sgn in (-1, 1):
        o = pboxes("S_XBoard%d%d" % (len(XL), sgn + 1), xbuck, [((0, 0, 0), (1.1, 0.03, 0.16), (0, 0))]); o.location = (px, py - 0.06, GZ + 2.95); o.rotation_euler = (0, sgn * math.radians(35), 0)
    pboxes("S_XLamps%d" % len(XL), redM, [((px + dx, py - 0.08, GZ + 2.35), (0.16, 0.05, 0.16), (0, 0)) for dx in (-0.35, 0.35)])
    XL.append(light("S_XL%d" % len(XL), "POINT", 40, (1.0, 0.1, 0.05), (px, py - 0.4, GZ + 2.35)))
pineM = newM("S_Pine", (0.02, 0.045, 0.035), rough=1); pineS = newM("S_PineSnow", (0.6, 0.66, 0.8), rough=0.9)
bm = bmesh.new(); bm2 = bmesh.new()
for k in range(170):
    x = rr.uniform(-90, 90); yv = rr.choice((rr.uniform(14, 110), rr.uniform(-110, -9)))
    if abs(x - CX) < 3.5: continue
    h = rr.uniform(6, 13)
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, yv, GZ - 0.4 + h * (0.25 + lv * 0.22)), verts=g)
    g = bmesh.ops.create_cone(bm2, cap_ends=True, segments=7, radius1=h * 0.1, radius2=0.0, depth=h * 0.18)["verts"]
    bmesh.ops.translate(bm2, vec=(x, yv, GZ - 0.4 + h * 0.9), verts=g)
mk("S_Pines", bm, pineM); mk("S_PineTops", bm2, pineS)
pboxes("S_Drifts", snowR, [((rr.uniform(-6, 9), rr.uniform(-3, 2.2), GZ + 0.03), (rr.uniform(0.6, 1.6), rr.uniform(0.4, 0.9), 0.08), (0, rr.uniform(0, 3))) for _ in range(10)])
# the SNOWMAN (made by someone earlier, faces the line = +y)
SN = Vector((2.3, 3.1, GZ))
snowB = newM("S_SnowBall", (0.8, 0.84, 0.95), rough=0.85); coal = newM("S_Coal", (0.01, 0.01, 0.012), rough=0.4)
carrot = newM("S_Carrot", (0.9, 0.35, 0.05), rough=0.6); stick = newM("S_Stick", (0.12, 0.07, 0.04), rough=0.9)
mk("S_SnowB0", sph(0.48), snowB, SN + Vector((0, 0, 0.4)), smooth=True); mk("S_SnowB1", sph(0.34), snowB, SN + Vector((0, 0, 1.03)), smooth=True)
mk("S_SnowB2", sph(0.25), snowB, SN + Vector((0, 0, 1.52)), smooth=True)
mk("S_SnowEyes", sph(0.035, 8, 6), coal, SN + Vector((-0.08, 0.215, 1.58)), smooth=True); mk("S_SnowEyes2", sph(0.035, 8, 6), coal, SN + Vector((0.08, 0.215, 1.58)), smooth=True)
mk("S_SnowNose", cyl(0.035, 0.0, 0.2, 8), carrot, SN + Vector((0, 0.32, 1.52)), (math.radians(-90), 0, 0))
pboxes("S_SnowButtons", coal, [((SN.x, SN.y + 0.33, SN.z + 1.03 + dz), (0.05, 0.03, 0.05), (0, 0)) for dz in (-0.12, 0.02, 0.15)])
ARM = SN + Vector((0.62, 0.02, 1.2))                                               # tip of its right stick arm (lantern hangs here)
for nm, a0, a1 in (("S_ArmR", SN + Vector((0.28, 0, 1.05)), ARM), ("S_ArmL", SN + Vector((-0.28, 0, 1.05)), SN + Vector((-0.6, 0.0, 1.28)))):
    d = a1 - a0; o = mk(nm, cyl(0.018, 0.012, d.length, 6), stick, (a0 + a1) / 2)
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
pboxes("S_SnowHatBrim", coal, [((SN.x, SN.y, SN.z + 1.72), (0.36, 0.36, 0.03), (0, 0))]); mk("S_SnowHat", cyl(0.14, 0.14, 0.24, 14), coal, SN + Vector((0, 0, 1.85)))
# the hand lantern (unlit on the hook; Rook carries it; LIT on the snowman's arm from 14.2)
lantG = newM("S_LantGlass", (1.0, 0.75, 0.4), emit=0.0)
LN = empty("S_Lantern", HOOK)
mk("S_LantBody", cyl(0.07, 0.07, 0.03, 12), brass, (0, 0, -0.1), parent=LN); mk("S_LantTop", cyl(0.08, 0.02, 0.07, 12), brass, (0, 0, 0.1), parent=LN)
mk("S_LantGlassO", cyl(0.055, 0.055, 0.15, 12), lantG, (0, 0, 0.0), parent=LN)
mk("S_LantRing", cyl(0.012, 0.012, 0.12, 6), brass, (0, 0, 0.18), (math.pi / 2, 0, 0), parent=LN)
LANTL = light("S_LantLight", "POINT", 0, (1.0, 0.7, 0.4), (0, 0, 0.0), LN)
# the last train (engine + 3 cars), runs +x along y = TY
TR = empty("S_Train", (front_x(0), TY, GZ))
for f in range(1, END + 1):
    TR.location[0] = front_x((f - 1) / FPS); TR.keyframe_insert("location", index=0, frame=f)
lin(TR)
carM = newM("S_CarBody", (0.08, 0.16, 0.3), rough=0.5, metal=0.2); roofM = newM("S_CarRoof", (0.5, 0.55, 0.65), rough=0.8)
engM = newM("S_Engine", (0.04, 0.05, 0.06), rough=0.4, metal=0.6)
winM = newM("S_CarWin", (1.0, 0.72, 0.4), emit=5.0)
pboxes("S_EngBody", engM, [((-2.9, 0, 1.0), (5.4, 2.2, 0.9), (0, 0)), ((-4.8, 0, 2.0), (1.6, 2.4, 2.2), (0, 0))], parent=TR)
o = mk("S_EngBoiler", cyl(0.85, 0.85, 3.6, 20), engM, (-1.9, 0, 2.0), (0, math.pi / 2, 0), parent=TR)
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
TRAINL = light("S_TrainGlow", "POINT", 600, (1.0, 0.65, 0.35), (-12.0, -2.0, 2.0), TR)
# LANTERNFOLD egg (new place): in the snow by the near crossing post, behind Rook (shots 16.4-22.0 s)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (3.55, 3.55, GZ + 0.12), size=0.15)
except Exception as e:
    print("egg failed", e)

# ---------------- sky / moon ----------------
EL = math.radians(24.0); AZ = math.radians(75)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.11, 0.13, 0.27, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.0; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass

# ---------------- ROOK ----------------
O["Rook"].parent = None
R = O["Rook"]
RPE = Vector((0.85, W - 0.65, 0.0)); RHOOK = Vector((-0.9, -0.38, 0.0)); RDOOR = Vector((-2.15, 0.0, 0.0))
RO0 = Vector((-2.6, 0.9, GZ)); RO1 = Vector((2.95, 2.75, GZ))
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None
FILL = O["Fill"]
for t, p in ((0, (1.0, -0.6, 2.0)), (OUTS - 0.01, (-0.6, -0.6, 2.0)), (OUTS, (RO1.x + 0.8, RO1.y - 1.6, GZ + 1.7)),
             (LOOP_T - 0.01, (RO1.x + 0.8, RO1.y - 1.6, GZ + 1.7)), (LOOP_T, (1.0, -0.6, 2.0))):
    key(FILL, "location", F(t), Vector(p))
interp(FILL, "CONSTANT")
sm = lambda u: u * u * (3 - 2 * u)
def rpos(t):
    if t >= LOOP_T or t < 4.2: return RPE
    if t < 4.6: return RPE.lerp(RHOOK, sm((t - 4.2) / 0.4))
    if t < 4.8: return RHOOK
    if t < 5.9: return RHOOK.lerp(RDOOR, sm((t - 4.8) / 1.1))
    if t < OUTS: return RDOOR
    if t < 7.9: return RO0.lerp(RO1, sm((t - OUTS) / 1.9))
    return RO1
WALKB = lambda t: 0.03 * abs(math.sin(t * 13)) if (4.2 <= t < 4.6 or 4.8 <= t < 5.9 or OUTS <= t < 7.9) else 0.0
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = rpos(t).copy(); p.z += WALKB(t)
    for s in STEPS:
        if 0 <= t - s < 0.12: p.z += 0.05
    key(R, "location", f, p)
interp(R, "LINEAR")
RZ = [(0, 180), (4.15, 180), (4.3, 245), (4.55, 245), (4.65, 360), (4.8, 360), (4.95, 270), (5.95, 270), (OUTS, 113), (7.8, 113), (7.95, 180), (8.1, 180),
      (8.25, 245), (9.4, 245), (9.55, 180), (13.7, 180), (13.85, 205), (14.3, 205), (14.45, 180), (16.2, 180), (16.4, 360), (18.3, 360), (18.5, 330),
      (LOOP_T - 0.05, 330), (LOOP_T, 180)]
for t, a in RZ: key(R, "rotation_euler", F(t), math.radians(a), 2)
interp(R, "LINEAR")
# head: yaw / pitch (beak up = negative pitch); the honest-key segment = Film 48 timing, glance yaw set to this camera
HY = [(0, 0), (1.0, 0), (1.15, 30), (2.4, 30), (2.6, 0), (3.2, 0), (3.35, 40), (4.1, 40), (4.3, 0), (9.5, 0), (9.65, 0),
      (16.4, 18), (18.2, 18), (18.35, 0), (20.35, 0), (20.5, 85), (21.7, 85), (21.85, 0), (LOOP_T - 0.01, 0), (LOOP_T, 0)]
HPt = [(0, -4), (1.0, -4), (2.6, -4), (OUTS, -4), (7.95, -10), (8.2, -4), (9.5, -4), (9.7, -18), (11.0, -18), (12.0, -4), (13.6, -4), (13.8, 4), (14.3, 4), (14.5, -12),
       (16.2, -12), (16.4, -4), (18.4, -4), (18.55, -28), (20.3, -28), (20.45, -6), (21.85, -6), (LOOP_T - 0.01, -4), (LOOP_T, -4)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
# HONEST KEY (same as Film 48): at 19.75-20.15 the key SPINS (two turns) with three FAST ticks 0.12 s apart + three tiny cap bobs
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
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    if sd < 0:
        wkey(sd, 4.55, rest(sd)); wkey(sd, 4.65, flick(sd)); wkey(sd, 4.75, rest(sd))                                 # takes the lantern off the hook
        wkey(sd, 8.15, rest(sd)); wkey(sd, 8.35, flick(sd)); wkey(sd, 9.2, flick(sd)); wkey(sd, 9.4, rest(sd))        # "You. Watch it for me."
        wkey(sd, 13.75, rest(sd)); wkey(sd, 13.9, flick(sd)); wkey(sd, 14.3, flick(sd)); wkey(sd, 14.45, rest(sd))    # hangs the lantern on its arm
        wkey(sd, 20.2, rest(sd)); wkey(sd, 20.32, clamp(sd)); wkey(sd, 21.75, clamp(sd)); wkey(sd, 21.9, rest(sd))    # one wing CLAMPS the key
    else:
        wkey(sd, 18.4, rest(sd)); wkey(sd, 18.55, tuck(sd)); wkey(sd, 20.2, tuck(sd)); wkey(sd, 20.35, rest(sd))
    wkey(sd, 12.0, rest(sd)); wkey(sd, 12.2, tuck(sd)); wkey(sd, 13.55, tuck(sd)); wkey(sd, 13.7, rest(sd))
    wkey(sd, LOOP_T - 0.01, rest(sd)); wkey(sd, LOOP_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]                                        # hmph foot kick
for t, a in ((0, 0), (18.9, 0), (19.02, -35), (19.2, 0), (LOOP_T, 0)): key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)
# the lantern's path: hook -> carried at his side -> hung on the snowman's arm
def ryaw(t):
    a = RZ[0][1]
    for k in range(len(RZ) - 1):
        t0, a0 = RZ[k]; t1, a1 = RZ[k + 1]
        if t0 <= t < t1: return math.radians(a0 + (a1 - a0) * (t - t0) / max(1e-6, t1 - t0))
    return math.radians(RZ[-1][1])
HANG = ARM + Vector((0, 0, -0.2))
for f in range(1, END + 1):
    t = (f - 1) / FPS
    if t < 4.65 or t >= LOOP_T: p = HOOK
    else:
        a = ryaw(t); side = Vector((-math.cos(a), -math.sin(a), 0)) * 0.3                # at his right side
        carry = rpos(t) + side + Vector((0, 0, 0.42 + WALKB(t)))
        if t < 13.9: p = carry
        elif t < 14.15: p = carry.lerp(HANG, sm((t - 13.9) / 0.25))
        else: p = HANG
    key(LN, "location", f, p)
interp(LN, "LINEAR")

# ---------------- the Hush (approved model; only place / lean / yaw / pupils / finger animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
def yaw_to(src, dst):
    v = dst - src; return math.degrees(math.atan2(v.x, -v.y))
def wm(i, d, z, dx=0.0): return Vector((WX[i] + dx, W + d, z))
EYE_E = Vector((RPE.x, RPE.y, 1.05)); EYE_H = Vector((RHOOK.x, RHOOK.y, 1.05)); EYE_O = Vector((RO1.x, RO1.y, GZ + 1.05))
MS = [wm(2, 4.6, 2.2), wm(2, 3.3, 1.95), wm(2, 4.3, 0.2, 2.6), wm(1, 3.0, 1.85),
      Vector((2.0, 9.0, GZ + 7.2)), Vector((2.5, 7.6, GZ + 6.0)), Vector((2.8, 6.7, GZ + 4.9))]
HK = [(0.0, MS[0], 8, yaw_to(MS[0], EYE_E)), (STEPS[0], MS[1], 10, yaw_to(MS[1], EYE_E)), (STEPS[1], MS[2], 34, yaw_to(MS[2], Vector((-30.0, TY, GZ)))),
      (STEPS[2], MS[3], 14, yaw_to(MS[3], EYE_H)), (STEPS[3], MS[4], 16, yaw_to(MS[4], EYE_O)), (STEPS[4], MS[5], 26, yaw_to(MS[5], EYE_O)),
      (STEPD, MS[6], 36, yaw_to(MS[6], EYE_O)), (LOOP_T, MS[0], 8, yaw_to(MS[0], EYE_E))]
def hstate(t):
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    key(H, "location", f, base_for(k[1], k[2], k[3])); key(H, "rotation_euler", f, Euler((math.radians(k[2]), 0, math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
for n_ in ("H_Finger", "H_Hand"):                                                   # finger at its mouth from step 5 on (shh)
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEPS[4] - 0.01, -1.3), (STEPS[4], 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
# eyes = beats inside the steps: shut at frame 0, OPEN on the lamp at step 1, narrow on the line at step 2, wide pupils at the lens at step 5,
# and after the lantern: fixed on the snowman (narrow) - it can't step
EYEK = [(0.0, 0.0, 0.06, 1.0), (STEPS[0], 0.0, 1.0, 1.0), (STEPS[1], 0.0, 0.4, 1.1), (STEPS[2], 0.0, 1.0, 1.0), (STEPS[4], 0.0, 1.3, 1.3),
        (STEPD, 0.0, 1.0, 1.0), (LANT, 0.0, 0.55, 1.05), (LOOP_T, 0.0, 0.06, 1.0)]
for n_ in ("H_Pupil-1", "H_Pupil1"):
    o = O[n_]; x0 = o.location.x; s0 = o.scale.copy()
    for t, dx, sz, sx in EYEK:
        key(o, "location", F(t), x0 + dx, 0); key(o, "scale", F(t), Vector((s0.x * sx, s0.y, s0.z * sz)))
    interp(o, "CONSTANT")
def track(lt, tgt="H_Mask"):
    c = lt.constraints.new("TRACK_TO"); c.target = O[tgt]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    c = lt.constraints.new("COPY_LOCATION"); c.target = O[tgt]; c.use_offset = True
mask_spot = light("T_MaskLight", "SPOT", 230, (1.0, 0.75, 0.45), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30); track(mask_spot)
rim = light("T_HushRim", "SPOT", 1800, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40); track(rim)
moonF = light("T_MoonFace", "SPOT", 500, (0.7, 0.82, 1.0), (0, 0, 0)); moonF.data.spot_size = math.radians(30); track(moonF)
warmF = light("T_WarmFace", "SPOT", 600, (1.0, 0.55, 0.25), (0, 0, 0)); warmF.data.spot_size = math.radians(30); track(warmF)
for lt, a in ((mask_spot, (-1.0, -8.5, -3.0)), (rim, (5.0, 9.0, 8.0)), (moonF, (-4.0, -3.0, 3.0)), (warmF, (2.0, -5.0, -2.0))):
    lt.location = Vector(a)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))
beam = light("T_Beam", "SPOT", 2000, (1.0, 0.1, 0.05), (0, 0, 0)); beam.data.spot_size = math.radians(9); beam.data.spot_blend = 0.4
beam.parent = HP; beam.location = (-0.11, -0.3, 0.06)
c = beam.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

# ---------------- lights ----------------
lit = lambda t: 1.0 if base_f(t) > 0.5 else 0.0
mask_f = lambda t: 0.35 if DARK1 <= t < LANT else base_f(t)                        # its face stays readable (dim) at the peak
keyE(mask_spot, ksF(230, mask_f), "CONSTANT"); keyE(rim, ksF(1800, mask_f), "CONSTANT"); keyE(moonF, ksF(500, mask_f), "CONSTANT")
keyE(warmF, ksF(600, lit), "CONSTANT")
inTest = lambda t: TEST[0] <= t < TEST[1]
keyE(beam, ksF(2000, lambda t: lit(t) * (0.0 if (3.2 <= t < 6.0 or 16.2 <= t or inTest(t)) else 1.0), (3.2, 6.0, 16.2)), "CONSTANT")
for L_ in LAMPL: keyE(L_, ksF(45, base_f), "CONSTANT")
lq = lampM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(lq, lampM.node_tree, ksF(7.0, base_f), "CONSTANT")
for L_ in XL: keyE(L_, ksF(40, base_f), "CONSTANT")
xq = redM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(xq, redM.node_tree, ksF(6.0, base_f), "CONSTANT")
keyE(LANTL, [(0, 0), (LANT - 0.01, 0), (LANT, 55), (LOOP_T - 0.01, 55), (LOOP_T, 0)], "CONSTANT")
gq = lantG.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(gq, lantG.node_tree, [(0, 0), (LANT - 0.01, 0), (LANT, 9.0), (LOOP_T - 0.01, 9.0), (LOOP_T, 0)], "CONSTANT")
keyE(TRAINL, ksF(600, lambda t: max(base_f(t), 0.3) if base_f(t) > 0 else 0.15), "CONSTANT")
wq = winM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(wq, winM.node_tree, ksF(5.0, lambda t: max(base_f(t), 0.3) if base_f(t) > 0 else 0.15), "CONSTANT")
keyE(HEAD, ksF(3000, lambda t: max(base_f(t), 0.2)), "CONSTANT")
keyE(FILL, ksF(30, base_f), "CONSTANT"); keyE(MK, ksF(3.0, lambda t: max(base_f(t), 0.1 if base_f(t) > 0 else 0.0)), "CONSTANT")
keyval(BGS, w.node_tree, ksF(1.0, lambda t: max(base_f(t), 0.15) if base_f(t) > 0 else 0.0), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, ksF(6, lambda t: 1.0 if base_f(t) > 0 else 0.0), "CONSTANT")
fr_ = frost.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(fr_, frost.node_tree, ksF(0.25, base_f), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, ksF(lo.data.energy, base_f), "CONSTANT")
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]    # his signal lamp: 96 = 1.6, 60 = 1.0, 0 dark, 21 = 0.35
def eye_f(t):
    if base_f(t) == 0.0 or inTest(t): return 0
    if DARK1 <= t < LANT: return 21
    if t >= 16.4: return 60
    return 96
SE = [(t, eye_f(t)) for t, _ in ksF(1, base_f, (16.4,))]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
def green_f(t):
    if t < STEPS[0]: return 0.0
    if DARK0 <= t < DARK1: return 16
    return 14
GR = [(t, green_f(t)) for t in sorted({0.0, STEPS[0], DARK0, DARK1, LOOP_T})]
keyE(greenL, [(t, e * 11.5) for t, e in GR], "CONSTANT")
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(gm, M("H_Green").node_tree, GR, "CONSTANT")
for mn in ("H_Bone", "H_Pale"):
    bs = M(mn).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e0 = bs.default_value * (0.55 if mn == "H_Bone" else 1.0)
    keyval(bs, M(mn).node_tree, ksF(e0, lit), "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, ksF(e0, lit), "CONSTANT")
if EGG is not None:
    pq = M("LF_Paper").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(pq, M("LF_Paper").node_tree, ksF(3.0, lit), "CONSTANT")

# ---------------- each step shakes the camera; the passing train rumbles ----------------
RIG = empty("Cam_Rig", (0, 0, 0))
for f in range(1, END + 1):
    t = (f - 1) / FPS; sh = 0.0
    for s in STEPS:
        if 0 <= t - s < 1.2:
            u = t - s; sh += 0.03 * math.exp(-u * 9) * math.sin(u * 70)
    if 16.2 <= t < 18.2: sh += 0.006 * math.sin(t * 2 * math.pi / 0.11)
    key(RIG, "location", f, Vector((0, 0, sh)))
lin(RIG)

# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers; all on the shaking rig) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.02; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc; c.parent = parent or RIG
    if isinstance(look, str): tgt = O[look]
    else:
        tgt = bpy.data.objects.new(name + "_T", None); sc.collection.objects.link(tgt); tgt.location = look; tgt.name = "Cam_T_" + name; tgt.parent = parent or RIG
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
def win_cam(i, m, back, frac=0.5, dz=-0.3):                                          # inside, through window i, at the mask m
    wc = Vector((WX[i], W, WZC + 0.2)); d = (wc - m).normalized(); p = wc + d * back
    p.y = min(p.y, W - 0.25); p.z = max(min(p.z, CH - 0.2), 0.3)
    dist = (m - p).length; lens = 12.0 / ((3.7 / frac) / dist / 2.0)
    return tuple(p), tuple(m + Vector((0, 0, dz))), lens
def look_cam(p, m, frac):
    dist = (Vector(m) - Vector(p)).length; return 12.0 / ((3.7 / frac) / dist / 2.0)
p, l, ln = win_cam(2, MS[0], 1.2, 0.58); cam("Cam_01", 0, p, l, ln)                # frame 0: mask fills window 2, eyes SHUT -> 0.27 step 1, eyes OPEN
cam("Cam_02", 1.0, (RPE.x + 0.55, RPE.y - 1.0, 1.25), (WX[2] - 0.1, W + 3.0, 1.55), 17)   # over his shoulder: the mask in the window
cam("Cam_03", 2.45, (WX[2] - 0.2, W - 0.45, 1.95), (4.8, 5.2, GZ + 1.0), 13)       # blink -> it bends over the crossing (the line runs out of frame)
cam("Cam_04", 3.2, (RPE.x - 0.85, RPE.y + 0.3, 1.05), (RPE.x, RPE.y, 1.05), 22)    # Rook: "The last train crosses here."
cam("Cam_05", 4.2, (2.35, -0.7, 1.35), (-1.0, 0.25, 0.95), 14)                     # inside: he takes the hand lantern, heads for the door; step 3 in window 1
cam("Cam_06", OUTS, (0.3, 0.2, GZ + 0.5), (-1.8, 1.4, GZ + 0.6), 16)              # outside: he hurries from the ladder through the snow
CP = (4.7, -1.6, GZ + 1.0); cam("Cam_07", 7.25, CP, (2.0, 5.2, GZ + 3.4), 14)      # wide: hut, snowman, crossing; step 4 - it is outside now, huge
cam("Cam_08", 8.1, (1.75, 1.8, GZ + 0.9), (2.62, 2.95, GZ + 0.95), 19)            # "You. Watch it for me." (to the snowman)
p9 = Vector((3.05, 3.2, GZ + 1.5)); l9 = MS[5] + Vector((0, 0, -0.3)); cam("Cam_09", 9.65, tuple(p9), tuple(l9), look_cam(p9, l9, 0.6))   # step 5: pupils wide, finger up
cam("Cam_10", 10.4, (3.45, 1.55, GZ + 0.62), (2.75, 6.5, GZ + 4.4), 13)            # SMALL YOU, GIANT ABOVE: Rook + snowman tiny, the mask leaning over them
cam("Cam_11", DARK1, (-0.3, -1.1, -0.02), (-0.11, -0.2, 0.3), 30, HP)              # SIGNATURE EYE macro (0.35) "...Don't move."
cam("Cam_12", 13.75, (3.95, 3.4, GZ + 1.1), (2.6, 3.0, GZ + 1.0), 20)           # he hangs the lantern on the snowman's arm - LIGHT
cam("Cam_13", 14.5, (3.45, 1.9, GZ + 1.2), (2.6, 6.0, GZ + 3.0), 15)              # his eye blinks... and it does NOT step
cam("Cam_14", 15.6, (6.8, 1.3, GZ + 0.7), (1.5, 5.8, GZ + 2.4), 14)                # the last train rushes over the crossing between them
cam("Cam_15", 16.4, (RO1.x + 0.08, RO1.y - 0.95, GZ + 0.85), (RO1.x, RO1.y, GZ + 1.05), 18)   # Rook to us: "Six steps. My friend never blinks."
cam("Cam_16", 18.3, (RO1.x + 1.45, RO1.y - 1.0, GZ + 1.05), (RO1.x, RO1.y + 0.05, GZ + 0.85), 26)   # HONEST KEY: hmph, key spins, wing, glance
p, l, ln = win_cam(2, MS[0], 1.2, 0.58); cam("Cam_17", LOOP_T, p, l, ln)           # LOOP: back to shot 1 (eyes shut)
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film44.blend"))
print("film44 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "egg", EGG is not None)
