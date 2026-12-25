# GLOAMRUN 3D Film 54 "Five Steps - Night 2" (VERTICAL short, 22.6 s, LOOP). Direct SEQUEL of Film 45 Five Steps (our best PC film).
# Same set, same light, same camera side: the GUARD'S VAN at the back of the stopped last train, the big rear window onto the snowy track.
# FRAME 0 = Film 45's last picture: the Hush small and frozen far back on the track. 0.10 s Rook's eye blinks -> 0.25 s a GIANT FOOTPRINT
# lands beside the rails (boom, snow puff, lamps swing, glass rattle) and the lit mask is suddenly close = step 1. Recap: "Five steps. It found us again."
# Count restarts: COUNT ITS STEPS (6). Steps 2-4 on his blinks (head down, finger at its mouth), the oil lamps gutter out, step 5 in the black,
# SIGNATURE EYE macro "...Don't move." Clever move (new): "My eye blinks. A fire doesn't." - Rook kicks the stove door open; the steady firelight
# holds it lit through his blinks (it can't step), the whistle, the van pulls away; far behind, out of the fire's reach, one blink = step 6 (too late).
# "Six steps. Did you get six?" HONEST KEY (same 2 s as Films 48-53). LOOP: the last shot = shot 1. Last 1.0 s = NIGHT 2 follow promise (post3d end_text).
# Run INSIDE Blender on hush_lookdev.blend.
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film49"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 544; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
F = lambda s: int(round(s * FPS)) + 1
LOOP_T = 21.5
END_T = (END - 1) / FPS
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
rr = random.Random(5454)
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rot in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[0], 3, "X") @ Matrix.Rotation(rot[1], 3, "Z"), verts=g)
        bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)


# ---------------- timing ----------------
FOOT1 = 0.25                                                                        # step 1: the footprint lands (eye blink 0.10-0.25)
BSTEPS = [2.6, 3.6, 5.4]                                                            # each = a blink of his lamp-eye; lit again, it is closer + boom
DARK0, DARK1 = 6.0, 7.1                                                             # the oil lamps gutter out: black + silence
STEP5 = 6.6                                                                         # step 5 in the black
FIRE = 10.2                                                                         # Rook kicks the stove door open: steady firelight
PROOF = [10.95, 11.55]                                                              # his eye blinks - the fire doesn't - it can NOT step
GO = 12.3                                                                           # whistle: the van pulls away
STEP6 = 15.3                                                                        # far behind, out of the fire's reach: one blink = step 6
ALLSTEP = [FOOT1] + BSTEPS + [STEP5, STEP6]
BLINKSTEP = [FOOT1] + BSTEPS + [STEP6]
BL = 0.15
SNAP1, SNAP2, SNAP3 = 8.6, 16.0, 17.7                                               # Rook: window -> stove (cut), stove -> window (cut), hmph (cut)
TICKS = [19.10, 19.22, 19.34]                                                       # HONEST KEY: three fast ticks
def DIST(t):                                                                        # how far the van has rolled away (m)
    if t < GO or t >= LOOP_T: return 0.0
    u = t - GO
    return 3.2 * u * u if u < 3.0 else 28.8 + 19.2 * (u - 3.0)
def in_bl(t, starts):
    for s in starts:
        if s - BL <= t < s: return True
    return False
def flick_(t):                                                                      # firelight flicker (deterministic)
    return 0.88 + 0.12 * math.sin(t * 23.0) * math.sin(t * 7.3 + 1.0) + 0.05 * math.sin(t * 41.0)
EXTRA = sorted({0.0, END_T, LOOP_T, DARK0 - 0.2, DARK0 - 0.14, DARK0 - 0.08, DARK0, STEP5, DARK1, FIRE, GO, SNAP1, SNAP2, SNAP3}
               | {s - BL for s in BLINKSTEP + PROOF} | {s for s in BLINKSTEP + PROOF})
def ksF(e0, fn, flick=False):
    pts = set(EXTRA)
    if flick: pts |= {FIRE + k / 12.0 for k in range(int((LOOP_T - FIRE) * 12))}
    return [(t, e0 * fn(t)) for t in sorted(pts) if 0.0 <= t <= END_T]
def lamp_f(t):                                                                      # the van's two oil lamps
    if t >= LOOP_T: return 1.0
    if t < DARK0 - 0.2: return 0.12 if in_bl(t, BLINKSTEP) else 1.0
    if t < DARK0: return 0.4 if t < DARK0 - 0.14 else (0.8 if t < DARK0 - 0.08 else 0.3)
    if t < DARK1: return 0.0
    return 0.05                                                                     # dead for the rest of the night (only embers)
def world_f(t):
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if in_bl(t, BLINKSTEP): return 0.5
    if DARK1 <= t < FIRE: return 0.15
    return 1.0
def stove_f(t):                                                                     # 1.0 = the closed stove's small glow
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if t >= FIRE: return 18.0 * flick_(t)
    if DARK1 <= t: return 0.6
    return 0.5 if in_bl(t, BLINKSTEP) else 1.0
def reach(t): return 1.0 / (1.0 + DIST(t) / 7.0)                                    # the fire's light on its face fades as the van pulls away
def face_f(t):                                                                      # warm key on the mask
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if in_bl(t, BLINKSTEP): return 0.06
    if DARK1 <= t < FIRE: return 0.12
    if t >= FIRE: return 1.5 * flick_(t) * max(0.12, reach(t))
    return 1.0
def cool_f(t):                                                                      # rim + moon on its face
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if in_bl(t, BLINKSTEP): return 0.3
    if DARK1 <= t < FIRE: return 0.15
    return 0.9 if t >= FIRE else 1.0
def hl(t):                                                                          # mask/smoke self-glow
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if in_bl(t, BLINKSTEP): return 0.4
    if DARK1 <= t < FIRE: return 0.3
    return 1.0

# ---------------- the guard's van (floor z=0, rear window wall y=+W) - SAME SET as Film 45 ----------------
W = 1.6; CL = 3.6; CH = 3.0
WZ0, WZ1, WW = 0.5, 2.6, 2.8
wood = newM("S_Wood", (0.2, 0.075, 0.04), rough=0.6); woodD = newM("S_WoodDark", (0.08, 0.035, 0.02), rough=0.6)
floorM = newM("S_Floor", (0.11, 0.06, 0.035), rough=0.7); ceilM = newM("S_Ceil", (0.32, 0.25, 0.17), rough=0.8)
brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9); iron = newM("S_Iron", (0.04, 0.04, 0.045), rough=0.5, metal=0.6)
frost = newM("S_Frost", (0.75, 0.85, 0.95), emit=0.25, rough=0.9)
redF = newM("S_FlagRed", (0.55, 0.04, 0.03), rough=0.8); grnF = newM("S_FlagGreen", (0.05, 0.3, 0.08), rough=0.8)
pboxes("S_Floor", floorM, [((0, 0, -0.05), (2 * CL, 2 * W + 0.4, 0.1), (0, 0))])
pboxes("S_Ceiling", ceilM, [((0, 0, CH + 0.05), (2 * CL, 2 * W + 0.4, 0.1), (0, 0))])
pboxes("S_Beams", woodD, [((x, 0, CH - 0.05), (0.14, 2 * W, 0.12), (0, 0)) for x in (-2.4, -0.8, 0.8, 2.4)])
pboxes("S_SideWalls", wood, [((sx * CL, 0, CH / 2), (0.1, 2 * W + 0.4, CH + 0.2), (0, 0)) for sx in (-1, 1)] + [((0, -W - 0.05, CH / 2), (2 * CL, 0.1, CH + 0.2), (0, 0))])
y = W + 0.05
pboxes("S_Walls", wood, [((0, y, WZ0 / 2), (2 * CL, 0.1, WZ0), (0, 0)), ((0, y, (WZ1 + CH) / 2), (2 * CL, 0.1, CH - WZ1), (0, 0)),
                         ((-(CL + WW / 2) / 2, y, (WZ0 + WZ1) / 2), (CL - WW / 2, 0.1, WZ1 - WZ0), (0, 0)),
                         (((CL + WW / 2) / 2, y, (WZ0 + WZ1) / 2), (CL - WW / 2, 0.1, WZ1 - WZ0), (0, 0))])
pboxes("S_Planks", woodD, [((x, W, CH / 2), (0.03, 0.04, CH), (0, 0)) for x in (-3.2, -2.7, -2.2, 2.2, 2.7, 3.2)] +
       [((sx * (CL - 0.02), yy, CH / 2), (0.04, 0.03, CH), (0, 0)) for sx in (-1, 1) for yy in (-1.2, -0.6, 0.0, 0.6, 1.2)])
FR = [((0, W, WZ0 - 0.04), (WW + 0.2, 0.3, 0.08), (0, 0)),
      ((0, W, WZ1 + 0.03), (WW + 0.2, 0.14, 0.08), (0, 0)),
      ((-WW / 2 - 0.05, W, (WZ0 + WZ1) / 2), (0.1, 0.14, WZ1 - WZ0), (0, 0)), ((WW / 2 + 0.05, W, (WZ0 + WZ1) / 2), (0.1, 0.14, WZ1 - WZ0), (0, 0)),
      ((0, W + 0.02, (WZ0 + WZ1) / 2), (0.06, 0.06, WZ1 - WZ0), (0, 0))]
pboxes("S_Frames", woodD, FR)
FRO = []
for x0, x1 in ((-WW / 2, 0.0), (0.0, WW / 2)):
    for cx in (x0, x1):
        for cz in (WZ0, WZ1):
            for k in range(8):
                u = rr.uniform(0, 0.32); v = rr.uniform(0, 0.32 - u); sx = 1 if cx == x0 else -1; sz = 1 if cz == WZ0 else -1
                FRO.append(((cx + sx * (0.03 + u), W - 0.02, cz + sz * (0.03 + v)), (rr.uniform(0.04, 0.12), 0.01, rr.uniform(0.04, 0.12)), (0, rr.uniform(0, 3))))
pboxes("S_FrostBits", frost, FRO)
BRX, BRY = 2.0, 1.05
mk("S_BrakePost", cyl(0.05, 0.05, 1.2, 10), iron, (BRX, BRY, 0.6))
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=False, segments=24, radius1=0.34, radius2=0.34, depth=0.05)
mk("S_BrakeWheel", bm, iron, (BRX, BRY, 1.22))
pboxes("S_BrakeSpokes", iron, [((BRX, BRY, 1.22), (0.66, 0.03, 0.03), (0, a)) for a in (0, math.pi / 3, 2 * math.pi / 3)])
pboxes("S_HookRail", woodD, [((-CL + 0.06, -0.2, 2.1), (0.05, 2.4, 0.1), (0, 0))])
pboxes("S_FlagR", redF, [((-CL + 0.12, -0.9, 1.75), (0.03, 0.45, 0.6), (0, 0))]); pboxes("S_FlagG", grnF, [((-CL + 0.12, -0.3, 1.75), (0.03, 0.45, 0.6), (0, 0))])
pboxes("S_FlagSticks", woodD, [((-CL + 0.12, yy, 1.9), (0.03, 0.03, 0.75), (0, 0)) for yy in (-0.65, -0.05)])
pboxes("S_Bench", wood, [((-2.3, W - 0.45, 0.42), (1.6, 0.45, 0.06), (0, 0)), ((-2.95, W - 0.45, 0.2), (0.08, 0.4, 0.4), (0, 0)), ((-1.65, W - 0.45, 0.2), (0.08, 0.4, 0.4), (0, 0))])
pboxes("S_Crates", woodD, [((2.9, -0.2, 0.25), (0.6, 0.6, 0.5), (0, 0.1)), ((2.8, 0.45, 0.2), (0.45, 0.45, 0.4), (0, 0.4))])
pboxes("S_Door", woodD, [((-CL + 0.04, 1.0, 1.1), (0.06, 0.8, 2.2), (0, 0))]); pboxes("S_DoorKnob", brass, [((-CL + 0.1, 0.7, 1.05), (0.06, 0.06, 0.06), (0, 0))])
# THE STOVE (the clever move): its iron door swings open at FIRE
SX, SY = 2.85, -1.0
mk("S_Stove", cyl(0.3, 0.3, 0.75, 16), iron, (SX, SY, 0.38)); mk("S_StovePipe", cyl(0.07, 0.07, 2.3, 10), iron, (SX, SY, 1.9))
stoveM = newM("S_StoveFire", (1.0, 0.35, 0.08), emit=6.0); pboxes("S_StoveDoor", stoveM, [((SX, SY + 0.31, 0.33), (0.2, 0.03, 0.15), (0, 0))])
HINGE = empty("S_StoveHinge", (SX + 0.12, SY + 0.345, 0.33))
pboxes("S_StovePlate", iron, [((-0.12, 0, 0), (0.24, 0.025, 0.19), (0, 0))], parent=HINGE)
pboxes("S_StoveKnob", brass, [((-0.2, 0.03, 0), (0.04, 0.04, 0.04), (0, 0))], parent=HINGE)
for t, a in ((0, 0), (FIRE - 0.01, 0), (FIRE + 0.08, -125), (FIRE + 0.2, -105), (LOOP_T - 0.01, -105), (LOOP_T, 0)):
    key(HINGE, "rotation_euler", F(t), math.radians(a), 2)
interp(HINGE, "LINEAR")
STOVEL = light("S_StoveL", "POINT", 25, (1.0, 0.45, 0.15), (SX, SY + 0.55, 0.5))
FIRESP = light("S_FireSpot", "SPOT", 0, (1.0, 0.5, 0.18), (SX - 0.1, SY + 0.6, 0.55)); FIRESP.data.spot_size = math.radians(75)
ft_ = bpy.data.objects.new("S_FireAim", None); sc.collection.objects.link(ft_); ft_.location = (-0.3, W, 1.7)
c = FIRESP.constraints.new("TRACK_TO"); c.target = ft_; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
# 2 hanging oil lamps (swing on each step; gutter out at 6.0)
bulbM = [newM("S_Bulb%d" % i, (1.0, 0.7, 0.35), emit=9.0) for i in range(2)]
for m_ in bulbM: m_.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.1, 0.08, 0.05, 1)
LAMPS = []; LPV = []
for i, x in enumerate((-1.5, 1.5)):
    pv = empty("S_LampPivot%d" % i, (x, 0, CH))
    mk("S_LampRod%d" % i, cyl(0.015, 0.015, 0.6, 6), brass, (0, 0, -0.3), parent=pv)
    mk("S_LampShade%d" % i, cyl(0.08, 0.26, 0.2, 16), brass, (0, 0, -0.68), parent=pv)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=0.1)
    mk("S_LampBulb%d" % i, bm, bulbM[i], (0, 0, -0.8), parent=pv, smooth=True)
    LAMPS.append(light("S_LampL%d" % i, "POINT", 110, (1.0, 0.7, 0.4), (0, 0, -0.9), pv)); LPV.append(pv)
# outside: the WORLD (rails, sleepers, footprints, puffs, pines) - rolls away (+y) when the van pulls out
WORLD = empty("S_World", (0, 0, 0))
G = O["Ground"]; G.location = (0, 0, -0.6); G.scale = (G.scale[0] * 6, G.scale[1] * 6, G.scale[2])
snowM = newM("S_Snow", (0.72, 0.78, 0.92), rough=0.9); G.data.materials.clear(); G.data.materials.append(snowM)
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
pboxes("S_Rails", railM, [((sx * 0.72, -20, -0.05), (0.07, 440, 0.06), (0, 0)) for sx in (-1, 1)], parent=WORLD)
pboxes("S_Sleepers", sleepM, [((0, -239.0 + k * 0.9, -0.08), (2.1, 0.24, 0.05), (0, 0)) for k in range(488)], parent=WORLD)
pineM = newM("S_Pine", (0.02, 0.04, 0.035), rough=1)
bm = bmesh.new()
for k in range(160):
    x = rr.uniform(-60, 60); yv = rr.uniform(-230, 200); h = rr.uniform(4, 9)
    if abs(x) < 7: x += 12 * (1 if x >= 0 else -1)
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, yv, -0.6 + h * (0.25 + lv * 0.22)), verts=g)
pn = mk("S_Pines", bm, pineM); pn.parent = WORLD
# FOOTPRINTS + snow puffs, one per step (6), walking up to the van; step 6 far behind after the van has gone
fpM = newM("S_FootPrint", (0.01, 0.015, 0.04), rough=1.0)
puffM = newM("S_Puff", (0.8, 0.85, 0.95), emit=0.2, rough=0.9)
FP_POS = [(1.9, 11.0), (-1.9, 9.2), (1.9, 7.6), (-1.7, 5.8), (1.3, 3.9), (-1.4, -1.2)]
def sph(r, u=8, v=5):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r); return bm
for i, (fx, fy) in enumerate(FP_POS):
    bm = bmesh.new()
    g = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=6, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(1.0, 1.8, 0.05), verts=g)
    for tx in (-0.45, 0.0, 0.45):
        g = bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=5, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(0.24, 0.33, 0.05), verts=g)
        bmesh.ops.translate(bm, vec=(tx * 1.25, 2.05, 0), verts=g)
    o = mk("S_Foot%d" % i, bm, fpM, (fx, fy, -0.085), (0, 0, math.radians(180 + rr.uniform(-8, 8))), parent=WORLD, smooth=True)
    t_on = ALLSTEP[i]
    for t, s in ((0, 0.001), (t_on - 0.01, 0.001), (t_on, 1.0), (LOOP_T - 0.01, 1.0), (LOOP_T, 0.001)):
        key(o, "scale", F(t), Vector((s, s, s)))
    interp(o, "CONSTANT")
    z = -0.08
    for k in range(9):
        a = k / 9 * 2 * math.pi + rr.uniform(-0.3, 0.3); r0 = rr.uniform(1.4, 2.2); hz = rr.uniform(0.8, 1.8)
        c_ = mk("S_Puff%d_%d" % (i, k), sph(rr.uniform(0.18, 0.35)), puffM, (fx, fy, z), parent=WORLD, smooth=True)
        p0 = Vector((fx + math.cos(a) * 0.6, fy + math.sin(a) * 0.6, z + 0.1)); p1 = Vector((fx + math.cos(a) * r0, fy + math.sin(a) * r0, z + hz))
        p2 = Vector((fx + math.cos(a) * r0 * 1.3, fy + math.sin(a) * r0 * 1.3, z + 0.2))
        for t, p, s in ((0, p0, 0.001), (t_on - 0.01, p0, 0.001), (t_on, p0, 1.0), (t_on + 0.3, p1, 1.2), (t_on + 0.9, p2, 0.6), (t_on + 1.2, p2, 0.001), (END_T, p0, 0.001)):
            key(c_, "location", F(t), p); key(c_, "scale", F(t), Vector((s, s, s)))
        lin(c_)
for f in range(1, END + 1):
    key(WORLD, "location", f, DIST((f - 1) / FPS), 1)
interp(WORLD, "CONSTANT")
# LANTERNFOLD egg (new place): on top of the crate beside the stove (stove shot 8.6-10.8 s)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (2.95, -0.1, 0.5), size=0.18)
except Exception as e:
    print("egg failed", e)

# ---------------- sky / moon (same as Film 45) ----------------
EL = math.radians(24.0); AZ = math.radians(105)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.12, 0.14, 0.29, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.0; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass

# ---------------- ROOK ----------------
O["Rook"].parent = None
R = O["Rook"]; RP = Vector((-0.32, 0.9, 0.0)); SP = Vector((2.3, -0.4, 0.0))
def rpos(t): return SP if SNAP1 <= t < SNAP2 else RP
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = rpos(t).copy()
    for s in ALLSTEP + [GO]:
        if 0 <= t - s < 0.12 and DIST(t) < 1.0: p.z += 0.05
    if not (FOOT1 <= t < 2.6) and (f // 12) % 2: p.z += 0.012
    key(R, "location", f, p)
interp(R, "LINEAR")
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None; FILL = O["Fill"]; FILL.location = (0.8, -1.2, 2.2); FILL.data.energy = 25
# body yaw: 180 = faces the window (+y); 0 = faces us (-y); 230 = at the stove, facing the camera; 150 = by the stove, watching the window; 100 = hmph (turned away)
for t, a in ((0, 180), (SNAP1, 230), (10.8, 150), (SNAP2, 0), (SNAP3, 100), (LOOP_T, 180)):
    key(R, "rotation_euler", F(t), math.radians(a), 2)
interp(R, "CONSTANT")
# head yaw (+ = his left) / pitch (+ down, - up)
HY = [(0, 0), (3.95, 0), (4.1, 120), (5.25, 120), (5.35, 0), (7.0, 0), (7.1, 178), (SNAP1 - 0.01, 178), (SNAP1, 0), (FIRE, 0),
      (12.3, 0), (12.45, -60), (13.5, -60), (13.65, 0), (SNAP2, 0), (SNAP3 - 0.05, 0), (SNAP3, -35), (18.9, -35), (19.0, 70), (19.6, 70), (19.72, -62), (20.8, -62), (20.95, 0), (LOOP_T, 0)]
HPt = [(0, -6), (3.95, -6), (4.1, 0), (5.25, 0), (5.35, -10), (7.0, -10), (7.1, -6), (SNAP1 - 0.01, -6), (SNAP1, 8), (9.9, 8), (10.0, 18), (10.5, 18), (10.6, -6),
       (SNAP2, -4), (SNAP3 - 0.05, -4), (SNAP3, -28), (18.9, -28), (19.0, 2), (19.6, 2), (19.72, -4), (20.95, -4), (LOOP_T, -6)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
def key_rot(t):                                                                     # back key: always turning; spins + 3 fast ticks after the hmph
    spin = min(1.0, max(0.0, (t - 19.05) / 0.40)) if t < LOOP_T else 0.0
    return -0.5 * t - 4 * math.pi * spin - 0.35 * sum(1 for s in TICKS if TICKS[0] <= t < LOOP_T and t >= s)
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
def cross(sd): return W0[sd][0] + Vector((sd * 0.07, -0.14, 0.02)), Vector(W0[sd][1]) + Vector((math.radians(-35), sd * -0.5, 0))
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    wkey(sd, 7.1, rest(sd)); wkey(sd, 7.25, tuck(sd)); wkey(sd, 8.5, tuck(sd)); wkey(sd, SNAP1, rest(sd))          # hides his eye-glow under both wings
    if sd < 0:
        wkey(sd, 9.0, rest(sd)); wkey(sd, 9.2, flick(sd)); wkey(sd, 9.9, flick(sd)); wkey(sd, 10.05, rest(sd))     # "A fire doesn't." (points at the stove)
        wkey(sd, 12.3, rest(sd)); wkey(sd, 12.45, flick(sd)); wkey(sd, 13.4, flick(sd)); wkey(sd, 13.6, rest(sd))  # "Full steam!"
        wkey(sd, 19.38, rest(sd)); wkey(sd, 19.5, clamp(sd)); wkey(sd, 21.2, clamp(sd)); wkey(sd, 21.4, rest(sd))  # one wing CLAMPS the key
    else:
        wkey(sd, SNAP3, cross(sd)); wkey(sd, 18.95, cross(sd)); wkey(sd, 19.1, rest(sd))                           # hmph: wing across
    wkey(sd, LOOP_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]
for t, a in ((0, 0), (10.05, 0), (10.15, -50), (10.35, 0), (18.0, 0), (18.12, -35), (18.3, 0), (LOOP_T, 0)):
    key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)                       # 10.15 kicks the stove door open; 18.1 hmph kick

# ---------------- the Hush OUTSIDE the window (approved model; only place / lean / yaw / finger / eye glow animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
C1 = Vector((0.9, -1.35, 1.4)); L1 = (0.1, 1.6, 1.3)                                 # shot 1 (same side as Film 45, a little lower)
C2 = Vector((0.55, -1.45, 0.42)); WC = Vector((0.0, W, 1.6))
def mpos(d, dx=0.0, dz=0.0):
    ray = (WC - C2).normalized(); s = (W + d - C2.y) / ray.y; p = C2 + ray * s; return Vector((p.x + dx, p.y, p.z + dz))
def c1pos(d, wx, wz):                                                               # on the ray from shot 1's camera through window point (wx, W, wz)
    P = Vector((wx, W, wz)); s = (W + d - C1.y) / (W - C1.y); return C1 + (P - C1) * s
FARM = c1pos(62.0, 0.8, 1.95)                                                       # frame 0 / loop: small, frozen, far back on the track (Film 45's end)
HK = [(0.0, FARM, 0, 0, 0),
      (FOOT1, c1pos(11.0, 0.3, 2.05), 30, 0, 0),                                    # 1: the footprint lands - it is suddenly close
      (BSTEPS[0], mpos(9.0), 22, 0, 0), (BSTEPS[1], mpos(7.2), 34, -4, 0), (BSTEPS[2], mpos(5.4), 36, -4, 0),   # 2 head down, 3 finger, 4
      (STEP5, mpos(2.2, 0.1, -0.1), 40, -6, 4),                                      # 5 (in the black): right at the glass
      (STEP6, mpos(2.2, 0.1, -0.1) - Vector((0, 5.0, 0)), 40, -6, 4),                # 6: far behind, out of the fire's reach - too late
      (LOOP_T, FARM, 0, 0, 0)]
def hstate(t):
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    mw = Vector(k[1]) + Vector((0, DIST(t), 0))
    key(H, "location", f, base_for(mw, k[2], k[3], k[4])); key(H, "rotation_euler", f, Euler((math.radians(k[2]), math.radians(k[4]), math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
for n_ in ("H_Finger", "H_Hand"):
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (BSTEPS[1] - 0.01, -1.3), (BSTEPS[1], 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
def track(lt, tgt="H_Mask"):
    c = lt.constraints.new("TRACK_TO"); c.target = O[tgt]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    c = lt.constraints.new("COPY_LOCATION"); c.target = O[tgt]; c.use_offset = True
mask_spot = light("T_MaskLight", "SPOT", 230, (1.0, 0.72, 0.42), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30); track(mask_spot)
mask_spot.location = (0.3, -8.5, -6.0)
rim = light("T_HushRim", "SPOT", 1800, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40); track(rim); rim.location = (5.0, 9.0, 8.0)
moonF = light("T_MoonFace", "SPOT", 500, (0.7, 0.82, 1.0), (0, 0, 0)); moonF.data.spot_size = math.radians(30); track(moonF); moonF.location = (-4.0, -2.5, 3.0)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))

# ---------------- lights ----------------
for i in range(2):
    keyE(LAMPS[i], ksF(110, lamp_f), "CONSTANT")
    q = bulbM[i].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(q, bulbM[i].node_tree, ksF(9.0, lamp_f), "CONSTANT")
keyE(STOVEL, ksF(25, stove_f, True), "CONSTANT")
sq = stoveM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(sq, stoveM.node_tree, ksF(6.0, lambda t: min(stove_f(t), 6.0), True), "CONSTANT")
keyE(FIRESP, ksF(900, lambda t: (flick_(t) if FIRE <= t < LOOP_T else 0.0), True), "CONSTANT")
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]   # his lamp-eye: 60 = 1.0, 96 = 1.6, 0 blink, 21 = 0.35
def eye_f(t):
    if t >= LOOP_T or t < FOOT1 - BL: return 60
    if in_bl(t, BLINKSTEP + PROOF) or DARK0 <= t < DARK1: return 0
    if DARK1 <= t < SNAP1: return 21
    if t >= SNAP2: return 60
    return 96
SE = ksF(1, eye_f)
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
keyE(mask_spot, ksF(230, face_f, True), "CONSTANT")
keyE(rim, ksF(1800, cool_f), "CONSTANT"); keyE(moonF, ksF(500, cool_f), "CONSTANT")
keyE(FILL, ksF(25, lambda t: (1.0 if t >= FIRE else lamp_f(t)) if not (DARK0 <= t < DARK1) else 0.0), "CONSTANT")
keyE(MK, ksF(3.0, world_f), "CONSTANT")
keyval(BGS, w.node_tree, ksF(1.0, world_f), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, ksF(6, world_f), "CONSTANT")
fr_ = frost.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(fr_, frost.node_tree, ksF(0.25, world_f), "CONSTANT")
pq_ = puffM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(pq_, puffM.node_tree, ksF(0.2, world_f), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, ksF(lo.data.energy, world_f), "CONSTANT")
def green_f(t):
    if DARK0 <= t < DARK1: return 16 if t >= STEP5 else 0.0
    if DARK1 <= t < FIRE: return 16
    return 14
GR = ksF(1, green_f)
keyE(greenL, [(t, e * (1.5 if DARK0 <= t < FIRE else 11.5)) for t, e in GR], "CONSTANT")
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
    keyval(pq, M("LF_Paper").node_tree, ksF(3.0, lambda t: 0.0 if DARK0 <= t < FIRE else 1.0), "CONSTANT")

# ---------------- footsteps shake the van; lamps lean to it and swing; the jolt + rhythm after GO ----------------
RIG = empty("Cam_Rig", (0, 0, 0))
for f in range(1, END + 1):
    t = (f - 1) / FPS
    sh = 0.0; sw = 0.0
    for s in ALLSTEP:
        g_ = 0.35 if s == STEP6 else 1.0
        if 0 <= t - s < 1.6:
            u = t - s; sh += g_ * 0.025 * math.exp(-u * 9) * math.sin(u * 70); sw += g_ * 0.16 * math.exp(-u * 2.2) * math.sin(u * 7.5)
    if GO <= t < LOOP_T:
        u = t - GO; sh += 0.03 * math.exp(-u * 5) * math.sin(u * 40) + 0.006 * math.sin(u * 2 * math.pi / max(0.18, 0.5 - 0.03 * u))
        sw += 0.2 * math.exp(-u * 1.5) * math.sin(u * 5.0)
    lean = 0.0
    if FOOT1 <= t < GO: lean = 0.22 * min(1.0, (t - FOOT1) / 0.5)
    elif GO <= t < LOOP_T: lean = 0.12
    key(RIG, "location", f, Vector((0, 0, sh)))
    for i, pv in enumerate(LPV): key(pv, "rotation_euler", f, lean + sw * (1.0 - 0.2 * i), 0)
lin(RIG)
for pv in LPV: lin(pv)

# ---------------- cameras (VERTICAL 720x1280; one per shot, bound to markers; all on the shaking rig) ----------------
def cam(name, start_s, loc, look, lens=28, parent=None):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.02; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc; c.parent = parent or RIG
    tgt = bpy.data.objects.new("Cam_T_" + name, None); sc.collection.objects.link(tgt); tgt.location = look; tgt.parent = parent or RIG
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
C1o = cam("Cam_01", 0, tuple(C1), L1, 18)                                           # Film 45's last picture: van, Rook, it far back on the track -> 0.25 the step lands
cam("Cam_02", 1.7, tuple(C2), (-0.05, 1.6, 2.0), 22)                                # money shot: the lit mask in the window (steps 2, 3)
cam("Cam_03", 3.9, (-0.05, -0.95, 1.05), (-0.36, 1.2, 1.55), 26)                    # Rook side-on + it behind: "The engine needs one more minute." (step 4)
cam("Cam_04", 5.65, (0.35, -1.3, 0.75), (-0.1, 1.6, 1.9), 24)                       # YOUR view: the lamps gutter out - black - step 5
cam("Cam_05", DARK1, (-0.3, -1.25, -0.02), (-0.11, -0.2, 0.3), 32, HP)              # SIGNATURE EYE macro (0.35), the mask at the glass behind: "...Don't move."
cam("Cam_06", SNAP1, (0.95, 0.65, 0.95), (2.5, -0.5, 0.65), 22)                     # at the stove: "My eye blinks. A fire doesn't." - kicks it open
cam("Cam_07", 10.8, (-1.3, -1.3, 0.85), (-0.3, 1.6, 1.8), 16)                       # firelight on the mask; his eye blinks twice - it can NOT step
cam("Cam_08", GO - 0.1, (1.1, -1.35, 1.2), (-0.4, 3.0, 2.0), 16)                    # whistle: the van pulls away; far behind, step 6 (too late)
cam("Cam_09", SNAP2, (-0.32, -0.75, 1.1), (-0.32, 0.9, 1.25), 30)                   # Rook to us: "Six steps. Did you get six?"
cam("Cam_10", SNAP3, (0.75, -0.6, 0.95), (-0.32, 0.9, 1.05), 28)                    # HONEST KEY
m = sc.timeline_markers.new("Cam_11", frame=F(LOOP_T)); m.camera = C1o              # LOOP: back to shot 1
sc.camera = C1o
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film49.blend"))
print("film49 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "egg", EGG is not None,
      "far", tuple(round(v, 1) for v in FARM), "step1", tuple(round(v, 1) for v in HK[1][1]))
