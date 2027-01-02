# GLOAMRUN 3D Film 58 "The Lever" (VERTICAL short, 27.0 s, LOOP). ROOK'S LOG - NIGHT 9. Dew in every film.
# New place: CROW'S JUNCTION - a snowy night junction among pines: the main line runs straight into the Hush, a branch turns right,
# a red points lever too heavy for a crow, a signal box on stilts, a signal that is red for the branch.
# Opener (differs from Film 57's face-first): low seat POV, moving; step 1 lands ON our line ahead inside 8 frames.
# ONE THING TO GET BACK (sleeping grandpa's glasses fly out by the lever) + NOBODY THANKS HIM (he sleeps through it) + FACE ON EVERY LINE
# + STEPS (5) + DEW + HONEST KEY + LONELY CALL. Clever move (new): the giant's own foot throws the points - Rook stands on the lever
# ("Its foot can pull this."), it won't budge for him; he hops off and blinks LONG on purpose: in the black, step 4 comes down on
# the lever - clang - the blades swing over, the signal turns green for the branch; step 5 lands behind him as he runs back;
# the car takes the branch, past it, and leaves it standing on the old line.
# Run INSIDE Blender on hush_lookdev.blend.
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film53"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 649; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
F = lambda s: int(round(s * FPS)) + 1
LOOP_T = 26.0
END_T = (END - 1) / FPS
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
for o in list(bpy.data.objects):
    if o.name.startswith(("Rail", "GroundLetter", "Car", "Cab", "Wheel", "Boiler", "Stack", "Lamp")) and not o.name.startswith("CarI"):
        o.hide_render = True; o.hide_viewport = True
rr = random.Random(5858)

# ---------------- timing ----------------
TB, TS = 0.3, 1.6
V0 = 8.0; ADEC = V0 / (TS - TB)
JOLT = 1.0; LAND = 1.55                                                             # grandpa's glasses fly out of the window and land by the points lever
STEP1, STEP2, STEP3 = 0.25, 2.0, 5.7
DARK0, DARK1 = 9.6, 10.0                                                            # Rook blinks ON PURPOSE, long, standing off the lever: black
STEP4 = 9.8                                                                         # the giant's foot comes down ON THE LEVER - the points switch
STEP5 = 13.6
GO = 14.5; A2 = 5.0
ALLSTEP = [STEP1, STEP2, STEP3, STEP4, STEP5]
BLINKSTEP = [STEP1, STEP2, STEP3, STEP5]
BL = 0.15
GRAB = 7.0; RET0, RET1 = 17.9, 18.3
TICKS = [22.10, 22.22, 22.34]
SOFTTICK = 19.3; SLOWTICK = 25.9
BRANCH_A = math.radians(12.0); JUNC = 5.0                                           # the branch leaves the main line 5 m ahead of the car's front
def rem(t):
    if t < TB: return V0 * (TB - t) + V0 * V0 / (2 * ADEC)
    if t < TS: v = V0 - ADEC * (t - TB); return v * v / (2 * ADEC)
    return 0.0
def W(t):
    if t >= LOOP_T: return rem(t - END_T - 1.0 / FPS)
    if t < TS: return rem(t)
    if t < GO: return 0.0
    u = t - GO
    return -(0.5 * A2 * u * u if u < 3.0 else 0.5 * A2 * 9 + A2 * 3 * (u - 3.0))
def WX(t):                                                                          # after the junction the car drifts right onto the branch -> world slides left
    if t < GO or t >= LOOP_T: return 0.0
    return -max(0.0, -W(t) - JUNC) * math.sin(BRANCH_A)
def in_bl(t, starts):
    for s in starts:
        if s - BL <= t < s: return True
    return False
EXTRA = sorted({0.0, END_T, LOOP_T, DARK0, STEP4, DARK1, 11.0, GO} | {s - BL for s in BLINKSTEP} | {s for s in BLINKSTEP})
def ksF(e0, fn):
    return [(t, e0 * fn(t)) for t in EXTRA if 0.0 <= t <= END_T]
def world_f(t):
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.0
    if in_bl(t, BLINKSTEP): return 0.5
    if DARK1 <= t < 11.0: return 0.55
    return 1.0
def lamp_f(t):
    if t >= LOOP_T: return 1.0
    if DARK0 <= t < DARK1: return 0.15
    return 0.35 if in_bl(t, BLINKSTEP) else 1.0
halt_f = world_f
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
pboxes("S_Deck", wood, [((0, 2.4, 0.22), (2 * CW - 0.1, 1.2, 0.44), (0, 0))])
BENCH = []
for yb in (0.75, -0.95, -2.45):
    for sx in (-1, 1):
        cx = sx * 0.66
        BENCH += [((cx, yb, 0.44), (0.95, 0.42, 0.06), (0, 0)), ((cx, yb - 0.22, 0.75), (0.95, 0.05, 0.6), (0, 0)), ((cx, yb, 0.2), (0.9, 0.35, 0.4), (0, 0))]
pboxes("S_Benches", wood, BENCH)
pboxes("S_Bogies", iron, [((0, sy, -0.45), (1.6, 1.4, 0.5), (0, 0)) for sy in (-1.9, 1.9)])
for sy in (-2.4, -1.4, 1.4, 2.4):
    for sx in (-0.72, 0.72):
        bm_ = cyl(0.42, 0.42, 0.1, 16); bmesh.ops.rotate(bm_, cent=(0, 0, 0), matrix=Matrix.Rotation(math.pi / 2, 3, "Y"), verts=bm_.verts)
        mk("S_Wheel_%d_%d" % (int(sy * 10), int(sx * 10)), bm_, iron, (sx, sy, -0.55))
bulbM = newM("S_Bulb", (1.0, 0.72, 0.35), emit=9.0); bulbM.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.1, 0.08, 0.05, 1)
LANP = []; LANL = []
for i, (x, y, z) in enumerate(((-0.95, 1.95, RZ), (0.8, -1.6, RZ))):
    pv = empty("S_LanPivot%d" % i, (x, y, z))
    mk("S_LanRod%d" % i, cyl(0.012, 0.012, 0.3, 6), brass, (0, 0, -0.15), parent=pv)
    mk("S_LanCap%d" % i, cyl(0.02, 0.12, 0.1, 12), brass, (0, 0, -0.33), parent=pv)
    mk("S_LanGlass%d" % i, cyl(0.09, 0.09, 0.2, 12), bulbM, (0, 0, -0.48), parent=pv)
    mk("S_LanBase%d" % i, cyl(0.11, 0.11, 0.04, 12), brass, (0, 0, -0.6), parent=pv)
    LANL.append(light("S_LanL%d" % i, "POINT", 70, (1.0, 0.7, 0.4), (0, 0, -0.5), pv)); LANP.append(pv)


# ---------------- passengers: GRANDPA ASLEEP (front row left) + a girl watching the right window ----------------
skinM = newM("S_GirlSkin", (0.85, 0.62, 0.5), rough=0.6); eyeM = newM("S_GirlEye", (0.01, 0.01, 0.01), rough=0.3)
blanketM = newM("S_Blanket", (0.45, 0.2, 0.12), rough=0.9); beardM = newM("S_Beard", (0.9, 0.9, 0.88), rough=0.9)
def passenger(nm, x, y, coat, hat, scarf, asleep, big=1.0):
    P = empty("S_" + nm, (x, y, 0.47)); P.scale = (big, big, big)
    cM = newM("S_%sCoat" % nm, coat, rough=0.8); hM = newM("S_%sHat" % nm, hat, rough=0.9); sM = newM("S_%sScarf" % nm, scarf, rough=0.9)
    mk("S_%sBody" % nm, sph(0.27), cM, (0, 0, 0.27), scl=(1.0, 0.9, 1.15), parent=P, smooth=True)
    mk("S_%sLegs" % nm, sph(0.12), cM, (0, 0.28, 0.08), scl=(1.6, 1.6, 0.8), parent=P, smooth=True)
    mk("S_%sHead" % nm, sph(0.2), skinM, (0, 0.02, 0.68), parent=P, smooth=True)
    mk("S_%sHatM" % nm, sph(0.215), hM, (0, 0.0, 0.74), scl=(1, 1, 0.75), parent=P, smooth=True)
    bm_ = bmesh.new(); bmesh.ops.create_cone(bm_, cap_ends=True, segments=16, radius1=0.2, radius2=0.19, depth=0.1); mk("S_%sScarfM" % nm, bm_, sM, (0, 0.01, 0.5), parent=P, smooth=True)
    for sx in (-1, 1):
        mk("S_%sEye%d" % (nm, sx), sph(0.025, 8, 6), eyeM, (sx * 0.07, 0.19, 0.66 if asleep else 0.68), scl=(1.3, 1, 0.22) if asleep else (1, 1, 1), parent=P, smooth=True)
        mk("S_%sArm%d" % (nm, sx), sph(0.08), cM, (sx * 0.16, 0.2, 0.32), scl=(0.9, 1.9, 0.9), parent=P, smooth=True)
    return P
GX, GY = -0.72, 0.78
GRAN = passenger("Gran", GX, GY, (0.28, 0.28, 0.3), (0.12, 0.1, 0.09), (0.3, 0.45, 0.3), True, 1.12)
mk("S_GranBeard", sph(0.16), beardM, (0, 0.13, 0.56), scl=(1.0, 0.7, 1.1), parent=GRAN, smooth=True)
mk("S_GranBlanket", sph(0.3), blanketM, (0, 0.18, 0.12), scl=(1.15, 0.9, 0.45), parent=GRAN, smooth=True)
GIRL = passenger("Girl", 0.66, 0.78, (0.36, 0.2, 0.09), (0.1, 0.42, 0.16), (0.85, 0.15, 0.1), False)
key(GIRL, "rotation_euler", 1, math.radians(-75), 2)                                # the girl watches the right window the whole time
for t, a in ((0, 14), (18.35, 14), (18.5, 20), (18.9, 10), (19.6, 18), (20.4, 12), (LOOP_T, 14)):   # grandpa nods in his sleep, never wakes
    key(GRAN, "rotation_euler", F(t), math.radians(a), 0)
interp(GRAN, "BEZIER")
NOSE = Vector((GX, GY + 0.235 * 1.12, 0.47 + 0.7 * 1.12))

# ---------------- outside: the WORLD (snow, main line + branch, CROW'S JUNCTION: points lever, signal box, signal; pines, footprints) ----------------
WORLD = empty("S_World", (0, 0, 0))
GZ = -1.0
G = O["Ground"]; G.location = (0, 0, GZ); G.scale = (G.scale[0] * 8, G.scale[1] * 8, 0.1)
snowM = newM("S_Snow", (0.72, 0.78, 0.92), rough=0.9); G.data.materials.clear(); G.data.materials.append(snowM)
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
pboxes("S_TrackRails", railM, [((sx * 0.72, 20, GZ + 0.07), (0.07, 320, 0.06), (0, 0)) for sx in (-1, 1)], parent=WORLD)
pboxes("S_Sleepers", sleepM, [((0, -140.0 + k * 0.9, GZ + 0.03), (2.1, 0.24, 0.05), (0, 0)) for k in range(356)], parent=WORLD)
J0 = 3.0 + JUNC
sa, ca = math.sin(BRANCH_A), math.cos(BRANCH_A); LB = 160.0
BR = [((sx * 0.72 + (LB / 2) * sa, J0 + (LB / 2) * ca, GZ + 0.07), (0.07, LB, 0.06), (0, -BRANCH_A)) for sx in (-1, 1)]
pboxes("S_BranchRails", railM, BR, parent=WORLD)
pboxes("S_BranchSleepers", sleepM, [((0.0 + (2.5 + k * 0.9) * sa, J0 + (2.5 + k * 0.9) * ca, GZ + 0.025), (2.1, 0.24, 0.05), (0, -BRANCH_A)) for k in range(170)], parent=WORLD)
BLADE = empty("S_BladePivot", (0.72, J0 - 3.0, GZ + 0.07), WORLD)                  # the switch blades (they swing over when the lever is thrown)
pboxes("S_Blades", newM("S_BladeSteel", (0.55, 0.55, 0.6), rough=0.25, metal=0.9), [((-0.08, 1.5, 0.0), (0.06, 3.0, 0.07), (0, 0)), ((-1.52, 1.5, 0.0), (0.06, 3.0, 0.07), (0, 0))], parent=BLADE)
for t, a in ((0, 0.0), (STEP4 - 0.01, 0.0), (STEP4 + 0.08, -3.2), (LOOP_T - 0.01, -3.2), (LOOP_T, 0.0)):
    key(BLADE, "rotation_euler", F(t), math.radians(a), 2)
interp(BLADE, "LINEAR")
# the POINTS LEVER (too heavy for a crow): a box with a long arm
leverM = newM("S_LeverRed", (0.55, 0.06, 0.04), rough=0.5); leverW = newM("S_LeverWhite", (0.85, 0.85, 0.82), rough=0.5)
LVX, LVY = -1.95, 8.2
pboxes("S_LeverBox", woodD if False else newM("S_LeverBase", (0.12, 0.09, 0.07), rough=0.8), [((LVX, LVY, GZ + 0.17), (0.55, 0.9, 0.34), (0, 0))], parent=WORLD)
LEV = empty("S_LeverPivot", (LVX, LVY, GZ + 0.34), WORLD)
pboxes("S_LeverArm", leverM, [((0, 0, 0.6), (0.07, 0.07, 1.2), (0, 0))], parent=LEV)
pboxes("S_LeverBands", leverW, [((0, 0, zz), (0.08, 0.08, 0.08), (0, 0)) for zz in (0.35, 0.75, 1.1)], parent=LEV)
for t, a in ((0, -32), (STEP4 - 0.01, -32), (STEP4 + 0.06, 34), (LOOP_T - 0.01, 34), (LOOP_T, -32)):
    key(LEV, "rotation_euler", F(t), math.radians(a), 0)
interp(LEV, "LINEAR")
lanM = newM("S_LeverLampGlass", (1.0, 0.75, 0.4), emit=7.0)
pboxes("S_LeverLampPost", iron, [((LVX - 0.45, LVY + 0.5, GZ + 0.8), (0.06, 0.06, 1.6), (0, 0))], parent=WORLD)
mk("S_LeverLampGlass", cyl(0.08, 0.07, 0.16, 10), lanM, (LVX - 0.45, LVY + 0.5, GZ + 1.66), parent=WORLD)
LEVL = light("S_LeverLampL", "POINT", 45, (1.0, 0.72, 0.42), (LVX - 0.3, LVY + 0.4, GZ + 1.5), WORLD)
# the SIGNAL BOX on stilts (warm window) + a signal that turns GREEN for the branch once the points are over
boxM = newM("S_SBox", (0.18, 0.1, 0.06), rough=0.8); winM = newM("S_SBoxWin", (1.0, 0.72, 0.38), emit=5.0)
pboxes("S_SBoxBody", boxM, [((4.6, 13.5, GZ + 2.4), (2.4, 2.6, 2.0), (0, 0))] + [((4.6 + sx, 13.5 + sy, GZ + 0.7), (0.15, 0.15, 1.4), (0, 0)) for sx in (-1.0, 1.0) for sy in (-1.1, 1.1)], parent=WORLD)
pboxes("S_SBoxRoof", roofM, [((4.6, 13.5, GZ + 3.55), (2.9, 3.1, 0.2), (0, 0))], parent=WORLD)
pboxes("S_SBoxSnow", newM("S_SBoxSnowM", (0.82, 0.86, 0.96), rough=0.9), [((4.6, 13.5, GZ + 3.72), (2.8, 3.0, 0.16), (0, 0))], parent=WORLD)
pboxes("S_SBoxWin", winM, [((3.38, 13.5, GZ + 2.5), (0.04, 1.8, 0.8), (0, 0)), ((4.6, 12.18, GZ + 2.5), (1.6, 0.04, 0.8), (0, 0))], parent=WORLD)
SBL = light("S_SBoxL", "POINT", 140, (1.0, 0.72, 0.42), (3.0, 13.2, GZ + 2.4), WORLD)
pboxes("S_SignalPost", iron, [((2.0, 15.8, GZ + 2.2), (0.12, 0.12, 4.4), (0, 0)), ((2.0, 15.7, GZ + 4.3), (0.45, 0.1, 0.9), (0, 0))], parent=WORLD)
redM = newM("S_SigRed", (1.0, 0.08, 0.04), emit=9.0); grnM = newM("S_SigGreen", (0.2, 1.0, 0.35), emit=9.0)
SR_ = mk("S_SigRedLamp", sph(0.13, 10, 8), redM, (2.0, 15.62, GZ + 4.55), parent=WORLD, smooth=True)
SG_ = mk("S_SigGreenLamp", sph(0.13, 10, 8), grnM, (2.0, 15.62, GZ + 4.15), parent=WORLD, smooth=True)
SIGG = 11.2
for t, r_, g_ in ((0, 1, 0.001), (SIGG - 0.01, 1, 0.001), (SIGG, 0.001, 1), (LOOP_T - 0.01, 0.001, 1), (LOOP_T, 1, 0.001)):
    key(SR_, "scale", F(t), Vector((r_, r_, r_))); key(SG_, "scale", F(t), Vector((g_, g_, g_)))
interp(SR_, "CONSTANT"); interp(SG_, "CONSTANT")
pineM = newM("S_Pine", (0.02, 0.045, 0.035), rough=1)
bm = bmesh.new()
for k in range(200):
    x = rr.uniform(-75, 75); yv = rr.uniform(-140, 190); h = rr.uniform(4, 10)
    if abs(x) < 9: x += 14 * (1 if x >= 0 else -1)
    if -14 < x < 4 and -6 < yv < 42: x = rr.uniform(-60, -16)                        # the Hush's corridor + the junction stay clear
    if 2 < x < 30 and yv > 8 and abs(x - (yv - J0) * math.tan(BRANCH_A)) < 6: x += 14  # keep the branch clear
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, yv, GZ + h * (0.25 + lv * 0.22)), verts=g)
mk("S_Pines", bm, pineM).parent = WORLD
fpM = newM("S_FootPrint", (0.01, 0.015, 0.04), rough=1.0)
puffM = newM("S_Puff", (0.8, 0.85, 0.95), emit=0.2, rough=0.9)
FP = [(-1.2, 31.0, GZ + 0.1, 0), (-1.8, 21.2, GZ + 0.1, -6), (-3.4, 15.6, GZ + 0.1, 10), (LVX - 0.4, LVY + 1.2, GZ + 0.1, 22), (-3.0, 5.2, GZ + 0.1, 30)]
for i, (fx, fy, fz, fr) in enumerate(FP):
    bm = bmesh.new()
    g = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=6, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(1.0, 1.8, 0.05), verts=g)
    for tx in (-0.45, 0.0, 0.45):
        g = bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=5, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(0.24, 0.33, 0.05), verts=g)
        bmesh.ops.translate(bm, vec=(tx * 1.25, 2.05, 0), verts=g)
    o = mk("S_Foot%d" % i, bm, fpM, (fx, fy, fz), (0, 0, math.radians(180 + fr)), parent=WORLD, smooth=True)
    t_on = ALLSTEP[i]; s0 = o.scale.copy()
    for t, s in ((0, 0.001), (t_on - 0.01, 0.001), (t_on, 1.0), (LOOP_T - 0.01, 1.0), (LOOP_T, 0.001)):
        key(o, "scale", F(t), Vector((s0.x * s, s0.y * s, s0.z * s)))
    interp(o, "CONSTANT")
    for k in range(8):
        a = k / 8 * 2 * math.pi + rr.uniform(-0.3, 0.3); r0 = rr.uniform(1.4, 2.3); hz = rr.uniform(0.8, 1.8); z = fz - 0.08
        c_ = mk("S_Puff%d_%d" % (i, k), sph(rr.uniform(0.2, 0.38), 8, 5), puffM, (fx, fy, z), parent=WORLD, smooth=True)
        p0 = Vector((fx + math.cos(a) * 0.6, fy + math.sin(a) * 0.6, z + 0.1)); p1 = Vector((fx + math.cos(a) * r0, fy + math.sin(a) * r0, z + hz))
        p2 = Vector((fx + math.cos(a) * r0 * 1.3, fy + math.sin(a) * r0 * 1.3, z + 0.2))
        for t, p, s in ((0, p0, 0.001), (t_on - 0.01, p0, 0.001), (t_on, p0, 1.0), (t_on + 0.3, p1, 1.2), (t_on + 0.9, p2, 0.6), (t_on + 1.2, p2, 0.001), (END_T, p0, 0.001)):
            key(c_, "location", F(t), p); key(c_, "scale", F(t), Vector((s, s, s)))
        lin(c_)
for f in range(1, END + 1):
    t = (f - 1) / FPS; key(WORLD, "location", f, Vector((WX(t), W(t), 0)))
interp(WORLD, "CONSTANT")
EGG = None                                                                          # LANTERNFOLD egg (new place): on the signal box's window sill
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (3.3, 12.6, GZ + 2.05), size=0.24)
    EGG.parent = WORLD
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
DECK = Vector((0.35, 2.5, 0.44))
def lerp(a, b, u): u = max(0.0, min(1.0, u)); return a + (b - a) * u
def hop(a, b, u, h): p = lerp(a, b, u); p.z += h * 4 * u * (1 - u); return p
GZR = GZ + 0.09
P0 = Vector((-1.0, 2.2, 0.44)); P1 = Vector((-1.9, 3.6, GZR)); PG = Vector((-2.05, 7.35, GZR))
PL = Vector((LVX, LVY - 0.1, GZ + 0.35)); PS = Vector((-1.05, 8.6, GZR)); P1b = Vector((-1.75, 3.5, GZR))
P4 = Vector((-0.1, 1.4, 0.44)); P5 = Vector((-0.3, 2.4, 0.44)); P6 = Vector((-0.6, 2.75, 0.44))
def rbase(t):
    if t >= LOOP_T or t < 4.1: return DECK.copy()
    if t < 5.2: return P0.copy()
    if t < 5.5: return hop(P0, P1, (t - 5.2) / 0.3, 0.35)
    if t < 6.8: return lerp(P1, PG, (t - 5.5) / 1.3)
    if t < 7.15: return PG.copy()
    if t < 7.45: return hop(PG, PL, (t - 7.15) / 0.3, 0.35)
    if t < 9.5: return PL.copy()
    if t < 9.62: return hop(PL, PS, (t - 9.5) / 0.12, 0.2)                          # hops OFF the lever and blinks long, on purpose
    if t < 12.4: return PS.copy()
    if t < 13.45: return lerp(PS, P1b, (t - 12.4) / 1.05)
    if t < 13.62: return P1b.copy()
    if t < 13.95: return hop(P1b, P0, (t - 13.62) / 0.33, 0.55)
    if t < 17.6: return P0.copy()
    if t < 20.7: return P4.copy()
    if t < 23.75: return P5.copy()
    return P6.copy()
def rpos(t):
    p = rbase(t)
    running = (5.5 <= t < 6.8) or (12.4 <= t < 13.45)
    if running: p.z += 0.08 * abs(math.sin(t * math.pi * 8))
    if 8.6 <= t < 9.25: p.y += 0.03 * math.sin((t - 8.6) * 30)                       # straining at the lever
    for s in ALLSTEP:
        if 0 <= t - s < 0.12 and (t < GO or t >= LOOP_T): p.z += 0.05
    if (t < TS or t >= LOOP_T) and int(t * 12) % 2: p.z += 0.01
    return p
for f in range(1, END + 1): key(R, "location", f, rpos((f - 1) / FPS))
interp(R, "LINEAR")
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
DEW = None
try:
    dsrc = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/dew_model.py",
                                                         headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(dsrc, globals())
    DEW = add_dew(R, sc)
    for t_ in (0.3, 3.1, 5.0, 7.9, 14.9, 21.0, 26.3): dew_blink(DEW, t_)
    dew_peep(DEW, 10.0, hold=0.9)
    dew_bob(DEW, TICKS)
    dew_peep(DEW, 23.65)
    dew_peep(DEW, 25.6)
    dew_look(DEW, [(0, 0, 0), (1.0, 30, 10), (2.6, 0, 0), (8.6, 0, 18), (9.3, 0, 0), (10.0, 0, -15), (11.2, 0, 0), (17.6, 0, 12), (18.9, 0, 0), (19.0, 0, 22), (20.0, 0, 22), (20.4, 0, 0),
                   (24.2, 20, -10), (25.6, 0, 8), (LOOP_T, 0, 0)])
except Exception as e:
    print("DEW failed", e)
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None; FILL = O["Fill"]; FILL.location = (0.9, -1.4, 2.2); FILL.data.energy = 25
YAW = [(0, 0), (4.1, 9), (5.2, 196), (7.45, 20), (8.5, 185), (9.5, 30), (12.4, 8), (13.62, 0), (14.45, 0), (17.6, -47), (18.8, 0), (20.7, 100), (23.75, 200), (LOOP_T, 0)]
for t, a in YAW: key(R, "rotation_euler", F(t), math.radians(a), 2)
interp(R, "CONSTANT")
HY = [(0, 0), (0.25, 25), (0.95, 25), (1.1, -55), (2.5, -55), (2.6, 0), (4.1, 0), (4.6, 0), (4.75, 20), (5.2, 0), (9.9, 0), (10.05, 25), (11.1, 25), (11.2, 0),
      (18.8, -22), (19.45, -22), (19.5, 0), (19.72, 0), (19.77, -22), (19.82, 0),
      (20.7, -35), (21.9, -35), (22.0, 70), (22.6, 70), (22.72, -62), (23.6, -62), (23.75, 0), (25.9, 0), (LOOP_T, 0)]
HPt = [(0, -6), (2.6, -4), (3.55, -4), (4.1, 0), (4.9, 0), (5.0, 14), (5.15, 0), (7.45, 0), (7.55, 12), (8.5, 12), (8.6, -8), (9.3, -8), (10.0, 12), (11.1, 12), (11.2, 20), (12.3, 20), (12.4, -6),
       (17.6, 0), (18.0, 14), (18.7, 14), (18.8, -2), (20.7, -28), (21.9, -28), (22.0, 2), (22.6, 2), (22.72, -4), (23.75, -10), (25.85, -10), (25.95, 6), (LOOP_T, -6)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
def key_rot(t):
    spin = min(1.0, max(0.0, (t - 22.05) / 0.40)) if t < LOOP_T else 0.0
    return -0.5 * t - 4 * math.pi * spin - 0.35 * sum(1 for s in TICKS if TICKS[0] <= t < LOOP_T and t >= s)
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1): key(o, "rotation_euler", f, key_rot((f - 1) / FPS), 0)
    lin(o)
for n_ in ("R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; z0 = o.location.z
    key(o, "location", 1, z0, 2)
    for s in TICKS + [18.5, SOFTTICK]: key(o, "location", F(s) - 1, z0, 2); key(o, "location", F(s), z0 + 0.035, 2); key(o, "location", F(s) + 2, z0, 2)
    key(o, "location", F(SLOWTICK) - 1, z0, 2); key(o, "location", F(SLOWTICK) + 2, z0 - 0.03, 2); key(o, "location", F(LOOP_T) - 1, z0 - 0.03, 2); key(o, "location", F(LOOP_T), z0, 2)
    key(o, "location", END, z0, 2); lin(o)
WR = O["R_Wing-1"]; WL_ = O["R_Wing1"]
W0 = {-1: (WR.location.copy(), WR.rotation_euler.copy()), 1: (WL_.location.copy(), WL_.rotation_euler.copy())}
def rest(sd): return W0[sd][0], Vector(W0[sd][1])
def reach(sd): return W0[sd][0] + Vector((0, -0.18, 0.1)), Vector(W0[sd][1]) + Vector((math.radians(-60), 0, 0))
def clamp(sd): return W0[sd][0] + Vector((sd * 0.05, 0.16, 0.06)), Vector(W0[sd][1]) + Vector((math.radians(55), sd * -0.4, 0))
def tuck(sd): return W0[sd][0] + Vector((0, 0.02, 0.05)), Vector(W0[sd][1]) + Vector((math.radians(20), 0, 0))
def cross(sd): return W0[sd][0] + Vector((sd * 0.07, -0.14, 0.02)), Vector(W0[sd][1]) + Vector((math.radians(-35), sd * -0.5, 0))
def shush(sd): return W0[sd][0] + Vector((-sd * 0.13, -0.2, 0.1)), Vector(W0[sd][1]) + Vector((math.radians(-65), sd * -0.7, 0))
def up(sd): return W0[sd][0] + Vector((0, -0.05, 0.25)), Vector(W0[sd][1]) + Vector((math.radians(-80), 0, 0))
def shrug(sd): return W0[sd][0] + Vector((0, 0, 0.06)), Vector(W0[sd][1]) + Vector((math.radians(-12), 0, 0))
def push(sd): return W0[sd][0] + Vector((0, -0.22, 0.2)), Vector(W0[sd][1]) + Vector((math.radians(-90), 0, 0))
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    if sd < 0:
        wkey(sd, 4.5, rest(sd)); wkey(sd, 4.65, up(sd)); wkey(sd, 4.95, up(sd)); wkey(sd, 5.1, rest(sd))        # MEET AGAIN (a): tilts the lantern onto sleeping grandpa
        wkey(sd, 6.8, rest(sd)); wkey(sd, 6.92, reach(sd)); wkey(sd, 7.05, reach(sd)); wkey(sd, 7.15, tuck(sd))   # picks up the glasses
        wkey(sd, 17.6, tuck(sd)); wkey(sd, 17.9, reach(sd)); wkey(sd, 18.4, reach(sd)); wkey(sd, 18.6, rest(sd))   # sets them on grandpa's nose
        wkey(sd, 19.2, rest(sd)); wkey(sd, 19.3, shrug(sd)); wkey(sd, 19.45, rest(sd))
        wkey(sd, 22.38, rest(sd)); wkey(sd, 22.5, clamp(sd)); wkey(sd, 23.55, clamp(sd)); wkey(sd, 23.7, rest(sd))
        wkey(sd, 24.0, rest(sd)); wkey(sd, 24.2, up(sd)); wkey(sd, 25.6, up(sd)); wkey(sd, 25.85, rest(sd))
    else:
        wkey(sd, 8.6, rest(sd)); wkey(sd, 8.7, push(sd)); wkey(sd, 9.2, push(sd)); wkey(sd, 9.3, rest(sd))      # pushes the lever: it won't budge
        wkey(sd, 10.0, rest(sd)); wkey(sd, 10.12, shush(sd)); wkey(sd, 11.0, shush(sd)); wkey(sd, 11.15, rest(sd))
        wkey(sd, 19.2, rest(sd)); wkey(sd, 19.3, shrug(sd)); wkey(sd, 19.45, rest(sd))
        wkey(sd, 20.7, cross(sd)); wkey(sd, 21.95, cross(sd)); wkey(sd, 22.1, rest(sd))
    wkey(sd, LOOP_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]
for t, a in ((0, 0), (21.0, 0), (21.12, -35), (21.3, 0), (LOOP_T, 0)):
    key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)
for t, a, b in ((0, 0, 0), (TB, 0, 0), (0.75, 0.3, 0), (1.25, -0.17, 0), (1.8, 0.09, 0), (2.4, 0, 0), (4.7, 0, 0), (4.9, -0.28, -0.25), (LOOP_T - 0.01, -0.28, -0.25), (LOOP_T, 0, 0)):
    key(LANP[0], "rotation_euler", F(t), a, 0); key(LANP[0], "rotation_euler", F(t), b, 1)
interp(LANP[0], "BEZIER")
for t, a in ((0, 0), (TB, 0), (0.75, 0.24), (1.25, -0.13), (1.8, 0.07), (2.4, 0)):
    key(LANP[1], "rotation_euler", F(t), a, 0)
interp(LANP[1], "BEZIER")
# GRANDPA'S GLASSES: on his nose -> fly out on the jolt -> in the snow by the lever -> Rook -> back on his nose (he sleeps on)
rimG = newM("S_GlassRim", (0.75, 0.55, 0.2), rough=0.3, metal=0.9); lensG = newM("S_GlassLens", (0.6, 0.8, 1.0), emit=0.6, rough=0.05)
gl = pboxes("S_Glasses", rimG, [((sx * 0.06, 0, 0), (0.1, 0.012, 0.075), (0, 0)) for sx in (-1, 1)] + [((0, 0, 0.02), (0.03, 0.01, 0.01), (0, 0))] +
            [((sx * 0.11, 0.06, 0.0), (0.008, 0.12, 0.008), (0, 0)) for sx in (-1, 1)])
pboxes("S_GlassLenses", lensG, [((sx * 0.06, -0.004, 0), (0.085, 0.006, 0.06), (0, 0)) for sx in (-1, 1)], parent=gl)
gl.scale = (1.5, 1.5, 1.5)
def yawv(a, v): return Matrix.Rotation(math.radians(a), 3, "Z") @ v
def ryaw(t):
    cur = YAW[0][1]
    for tt, a in YAW:
        if t + 1e-6 >= tt: cur = a
    return cur
GSPOT = Vector((-2.15, 7.55, GZ + 0.06))
def gpos(t):
    if t < JOLT or t >= RET1 or t >= LOOP_T: return NOSE.copy()
    if t < LAND:
        u = (t - JOLT) / (LAND - JOLT); tgt = GSPOT + Vector((WX(t), W(t), 0)); p = lerp(NOSE, tgt, u); p.z += 1.3 * 4 * u * (1 - u); return p
    if t < GRAB: return GSPOT + Vector((WX(t), W(t), 0))
    held = rpos(t) + yawv(ryaw(t), Vector((-0.05, -0.32, 0.5)))
    if t < RET0: return held
    return lerp(held, NOSE, (t - RET0) / (RET1 - RET0))
def grot(t):
    if t < JOLT or t >= RET1 or t >= LOOP_T: return Euler((0, 0, math.pi))                # arms back over his ears
    if t < LAND: return Euler((t * 9, 0, t * 6))
    if t < GRAB: return Euler((math.radians(90), 0, math.radians(35)))
    return Euler((0, 0, math.radians(ryaw(t) + 180)))
for f in range(1, END + 1):
    t = (f - 1) / FPS; key(gl, "location", f, gpos(t)); key(gl, "rotation_euler", f, grot(t))
interp(gl, "LINEAR")
GLL = light("T_GlassGlow", "POINT", 0, (1.0, 0.9, 0.7), (0, 0, 0.35), gl)

# ---------------- the Hush (approved model; only place / lean / yaw / finger / eye glow animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
HIDE = Vector((0, 0, -400))
HK = [(STEP1, (-1.6, 36.0, 10.2), 16, 2, 0),            # 1: lands ON our line, far ahead
      (STEP2, (-2.0, 25.0, 10.8), 24, 5, 0),            # 2: big, on the line
      (STEP3, (-3.8, 19.0, 10.2), 28, 14, 0),           # 3: finger at its mouth
      (STEP4, (-3.3, 12.0, 7.0), 46, 24, -6),           # 4 (in the black): its foot on the lever, face right over Rook
      (STEP5, (-3.9, 7.2, 8.2), 36, 34, 0)]             # 5: behind him, by the car - too late
def hstate(t):
    if t < STEP1 or t >= LOOP_T: return None
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    if k is None:
        key(H, "location", f, HIDE); key(H, "rotation_euler", f, Euler((0, 0, 0))); continue
    mw = Vector(k[1]) + Vector((WX(t), W(t), 0))
    key(H, "location", f, base_for(mw, k[2], k[3], k[4])); key(H, "rotation_euler", f, Euler((math.radians(k[2]), math.radians(k[4]), math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
for n_ in ("H_Finger", "H_Hand"):
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEP3 - 0.01, -1.3), (STEP3, 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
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

# ---------------- lights ----------------
for i in range(2): keyE(LANL[i], ksF(70, lamp_f), "CONSTANT")
qb = bulbM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(qb, bulbM.node_tree, ksF(9.0, lamp_f), "CONSTANT")
keyE(LEVL, ksF(45, halt_f), "CONSTANT"); keyE(SBL, ksF(140, halt_f), "CONSTANT")
lg = lanM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(lg, lanM.node_tree, ksF(7.0, halt_f), "CONSTANT")
keyE(GLL, [(0, 0), (LAND, 0), (LAND + 0.01, 0.8), (GRAB, 0.8), (GRAB + 0.01, 0), (END_T, 0)], "CONSTANT")
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
def eye_f(t):
    if t >= LOOP_T: return 60
    if in_bl(t, BLINKSTEP) or DARK0 <= t < DARK1: return 0
    if DARK1 <= t < 11.1: return 21
    if 18.8 <= t < 20.7: return 48
    if 2.6 <= t < 4.1: return 96
    return 60
EXTRA2 = sorted(set(EXTRA) | {2.6, 4.1, 11.1, 18.8, 20.7})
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
    if DARK0 <= t < DARK1: return 16 if t >= STEP4 else 0.0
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

# ---------------- shake ----------------
RIG = empty("Cam_Rig", (0, 0, 0))
for f in range(1, END + 1):
    t = (f - 1) / FPS
    sh = 0.0; sx = 0.0
    for s in ALLSTEP:
        if 0 <= t - s < 1.6:
            u = t - s; sh += 0.025 * math.exp(-u * 9) * math.sin(u * 70)
    if 0 <= t - JOLT < 1.0: u = t - JOLT; sx += 0.05 * math.exp(-u * 6) * math.sin(u * 30)
    if t < TS or t >= LOOP_T: sh += 0.004 * math.sin(t * 2 * math.pi * 5.0)
    if GO <= t < LOOP_T: u = t - GO; sh += 0.03 * math.exp(-u * 5) * math.sin(u * 40) + 0.004 * math.sin(u * 2 * math.pi * min(5.0, 1.5 + u))
    key(RIG, "location", f, Vector((0, sx, sh)))
lin(RIG)
WRIG = empty("Cam_WRig", (0, 0, 0), WORLD)
for f in range(1, END + 1):
    t = (f - 1) / FPS; sh = 0.0
    for s in ALLSTEP:
        if 0 <= t - s < 1.6: u = t - s; sh += 0.03 * math.exp(-u * 9) * math.sin(u * 70)
    key(WRIG, "location", f, Vector((0, 0, sh)))
lin(WRIG)

# ---------------- cameras (VERTICAL 720x1280) - order differs from Films 56/57 ----------------
def cam(name, start_s, loc, look, lens=28, parent=None):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 3000; cd.clip_start = 0.02; cd.sensor_fit = "VERTICAL"
    c = bpy.data.objects.new(name, cd); sc.collection.objects.link(c); c.location = loc; c.parent = parent or RIG
    tgt = bpy.data.objects.new("Cam_T_" + name, None); sc.collection.objects.link(tgt); tgt.location = look; tgt.parent = parent or RIG
    k = c.constraints.new("TRACK_TO"); k.target = tgt; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"
    m = sc.timeline_markers.new(name, frame=F(start_s)); m.camera = c; return c
C1o = cam("Cam_01", 0, (0.0, -1.2, 1.05), (-0.7, 14.0, 4.4), 18)                     # low seat POV, right: Rook + Dew face us; step 1 lands ON our line ahead
cam("Cam_02", 1.0, (-1.0, 1.6, 1.15), (-1.9, 6.0, GZ + 0.6), 22)                       # over grandpa: his glasses fly out of the window into the snow
cam("Cam_03", STEP2, (0.6, 3.15, 0.75), (-2.0, 25.0, 10.4), 42)                       # money shot: the mask big on our line (step 2)
cam("Cam_04", 2.6, (0.2, -1.5, 1.0), (0.0, 0.0, 1.0), 28, R)                           # FACE: "Grandpa's glasses! Back I go."
cam("Cam_05", 3.6, (-1.55, 6.75, GZ + 0.4), (-2.15, 7.55, GZ + 0.1), 30, WRIG)        # insert: the glasses in the snow by the red lever
cam("Cam_06", 4.1, (0.45, -1.25, 1.0), (0.0, 0.0, 1.15), 24, R)                        # FACE: MEET AGAIN (a) lantern onto sleeping grandpa + a nod
cam("Cam_07", 5.2, (3.2, 5.5, 2.6), (-2.4, 11.0, 2.6), 17, WRIG)                       # high, from the signal box side: he drops down and runs; step 3 behind
cam("Cam_08", 7.45, (0.35, -1.3, 0.85), (0.0, 0.0, 1.25), 24, R)                       # FACE on the lever: "Its foot can pull this."
cam("Cam_09", 8.5, (-0.6, 5.6, GZ + 0.3), (-2.6, 10.5, 4.5), 14, WRIG)                  # low: he pushes the lever - it won't budge; the giant above
cam("Cam_10", DARK0, (-0.35, -1.25, 0.95), (0.0, 0.0, 1.35), 28, R)                    # black (his long blink): step 4 - EYE macro + Dew shush "...Don't move."
cam("Cam_11", 11.1, (1.7, 5.0, GZ + 0.5), (-2.4, 9.8, 3.2), 14, WRIG)                   # reveal: its foot on the lever, the points thrown, signal GREEN, Rook small
cam("Cam_12", 12.4, (-0.55, 2.9, 1.25), (-2.6, 7.5, 2.6), 16)                          # from the deck: he runs back - blink - STEP 5 right behind him
cam("Cam_13", GO, (-1.45, 2.0, 0.55), (-4.5, 4.5, 6.8), 16)                           # GO: the car takes the branch, past it, frozen in the lamp light
cam("Cam_14", 16.6, (0.5, -2.8, 1.35), (-5.5, -8.0, 5.0), 16)                          # looking back: on the old line, finger at its mouth
cam("Cam_15", 17.6, (-0.72, 2.35, 1.35), (-0.55, 0.9, 1.0), 20)                          # RETURN: the glasses back on grandpa's nose; he sleeps on, the girl watches the window
cam("Cam_16", 18.8, (0.1, -1.25, 1.02), (0.0, 0.0, 0.98), 30, R)                       # FACE (2 s): nobody saw; side-glance; "...Don't tell him."
cam("Cam_17", 20.7, (0.77, 0.9, 1.4), (-0.3, 2.4, 1.5), 28)                            # HONEST KEY
cam("Cam_18", 23.75, (-1.7, 3.9, 1.6), (-0.6, 2.75, 1.45), 30)                         # WISH
m = sc.timeline_markers.new("Cam_19", frame=F(LOOP_T)); m.camera = C1o                 # LOOP: the moving seat POV into frame 0
sc.camera = C1o
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film53.blend"))
print("film53 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "egg", EGG is not None, "dew", DEW is not None)
