# GLOAMRUN 3D Film 38 "Don't Make a Sound" (VERTICAL short, 27.5 s, pattern P3 POV + THE RULE AS A COMMAND TO YOU, LOOP)
# Run INSIDE Blender on hush_lookdev.blend.
# Frame 0: its lit bone mask bends down through white birch trunks over the little train; its hum first, the green eyes open at 0.8 s.
# Rook looks at YOU and whispers the rule: "...Don't make a sound." - then ROOK'S MOTIF (two ticks of his back key + one wing tap on
# his cap brim, on the bell's D-F-A). The forest floor is dry leaves: every wheel crackles. The Hush walks beside the line, and the
# only sound it makes is its own footstep. Rook's new move: "Move only when it steps." - the train creeps forward ONLY on each thump,
# so the crackle hides inside its step. Then it stops stepping and bends down over the loco. Lights die: ~1.2 s of black and silence,
# only Rook's dimmed red eye (0.35). Light comes back - it has passed OVER the train and its face is right behind Rook on the other
# side. Rook whispers to us: "...Did you breathe?" It straightens, finger at its mouth, and walks away; on its steps the train goes,
# lamps back on, Rook to us: "You did it! Ride with me tomorrow?" + the motif again -> cut back to shot 1 (loop seam = the motif).
import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film33"; os.makedirs(OUT, exist_ok=True)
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
    if o.name.startswith(("Rail", "GroundLetter")): o.hide_render = True; o.hide_viewport = True
rr = random.Random(3838)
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
# ---------------- timing: the train rolls, brakes, then moves ONLY on its footsteps ----------------
STEPS1 = [3.4 + 1.4 * k for k in range(7)]                                        # 3.4 ... 11.8 (it walks beside the line)
STEPS2 = [21.0, 22.4, 23.8]                                                       # it walks away
MOVE_ON = [t for t in STEPS1 if t > 7.0] + [21.0, 22.4]                           # the train creeps only on these thumps
def vel(t):
    v = 0.0
    if t < 5.6: v = 1.0
    elif t < 6.4: v = 1.0 * (6.4 - t) / 0.8
    for tk in MOVE_ON:
        if tk <= t < tk + 0.6: v += 2.6 * math.sin(math.pi * (t - tk) / 0.6) * 0.8   # ~1.3 m per step
    if t >= 23.4: v = 2.2 * min(1.0, (t - 23.4) / 1.2)
    return v
XS = [-11.0]; DT = 1.0 / FPS / 4
for i in range(int(28.0 / DT) + 2): XS.append(XS[-1] + vel(i * DT) * DT)
def tx(t):
    i = min(len(XS) - 1, max(0, int(t / DT))); return XS[i]
TOTAL = tx(27.6) - tx(0)
# ---------------- world: a birch forest at night, dry leaves on the floor ----------------
G = O["Ground"]; G.location = (0, 0, -0.5); G.scale = (G.scale[0] * 9, G.scale[1] * 9, G.scale[2])
floorM = newM("S_Floor", (0.075, 0.05, 0.03), rough=1)
G.data.materials.clear(); G.data.materials.append(floorM)
barkM = newM("S_Birch", (0.78, 0.76, 0.7), rough=0.85)
markM = newM("S_BirchMark", (0.02, 0.02, 0.02), rough=1)
leafA = newM("S_LeafA", (0.42, 0.2, 0.05), rough=0.9); leafB = newM("S_LeafB", (0.3, 0.17, 0.06), rough=0.9)
railM = newM("S_RailM", (0.2, 0.2, 0.22), rough=0.4, metal=0.8); tie = newM("S_Tie", (0.05, 0.04, 0.035), rough=1)
X0, X1 = -140.0, 170.0
pboxes("S_Rails", railM, [(((X0 + X1) / 2, sd * 0.5, 0.05), (X1 - X0, 0.08, 0.06), (0, 0)) for sd in (-1, 1)])
pboxes("S_Ties", tie, [((x, 0, 0.0), (0.25, 1.4, 0.06), (0, 0)) for x in axis(X0, X1, 1.6)])
def hush_lane(x, y):
    """keep lanes open for the Hush (walk on +y, exit on -y) and the cameras"""
    if abs(y) < 3.4: return True
    for cx, cy, cr in CLEAR:
        if (x - cx) ** 2 + (y - cy) ** 2 < cr * cr: return True
    if -30 < x < 30 and 7.5 < y < 16.5: return True                                # walk lane beside the line
    if -6 < x < 40 and -34 < y < -1.5 and (y < -1.5 - 0.0 * x): return True           # exit lane / the other side
    return False
CAM2 = (tx(4.8) - 6, -16.0, 1.4); CAM7 = (tx(22) - 6, 15.5, 2.0)
CLEAR = [(CAM2[0], CAM2[1], 4.5), (CAM2[0] + 1.5, CAM2[1] + 5, 3.5), (CAM2[0] + 3, CAM2[1] + 10, 3.0), (CAM7[0], CAM7[1], 4.5), (CAM7[0] + 3, CAM7[1] - 5, 3.5)]
bmT = bmesh.new(); MARKS = []
n = 0
while n < 1100:
    x = rr.uniform(X0 + 20, X1 - 20); y = rr.uniform(-160, 160)
    if abs(y) > 60 and rr.random() < 0.55: continue                                 # denser near the line
    if hush_lane(x, y): continue
    r = rr.uniform(0.14, 0.38); h = rr.uniform(16, 30)
    g = bmesh.ops.create_cone(bmT, cap_ends=True, cap_tris=False, segments=8, radius1=r, radius2=r * 0.55, depth=h)["verts"]
    bmesh.ops.rotate(bmT, cent=(0, 0, 0), matrix=Matrix.Rotation(rr.uniform(-0.05, 0.05), 3, "X") @ Matrix.Rotation(rr.uniform(-0.05, 0.05), 3, "Y"), verts=g)
    bmesh.ops.translate(bmT, vec=(x, y, h / 2 - 0.3), verts=g)
    if abs(y) < 45 and -60 < x < 90:
        for k in range(5):
            z = rr.uniform(0.3, 9.0); a = rr.uniform(0, 6.28)
            MARKS.append(((x + r * 0.95 * math.cos(a), y + r * 0.95 * math.sin(a), z), (r * 0.9, r * 0.9, rr.uniform(0.05, 0.16)), (0, a)))
    n += 1
mk("S_Trunks", bmT, barkM)
pboxes("S_Marks", markM, MARKS)
for mat, nm in ((leafA, "S_LeavesA"), (leafB, "S_LeavesB")):                     # the dry leaves (they crackle)
    items = []
    for i in range(2600):
        x = rr.uniform(-40, 70); y = rr.uniform(-14, 14) if rr.random() < 0.8 else rr.uniform(-1.2, 1.2)
        items.append(((x, y, rr.uniform(0.0, 0.07) + (0.06 if abs(y) < 0.8 else 0)), (rr.uniform(0.12, 0.22), rr.uniform(0.08, 0.14), 0.012), (rr.uniform(-0.2, 0.2), rr.uniform(0, 3.14))))
    pboxes(nm, mat, items)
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
# ---------------- sky / moon (behind the Hush on the +y side: rim on it, white trunks catch it) ----------------
EL = math.radians(24.0); AZ = math.radians(95)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.07, 0.09, 0.19, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.4; MK.data.color = (0.75, 0.82, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass
# ---------------- the Hush (approved model; only its place / lean / yaw / eye glow are animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw):
    R3 = Euler((math.radians(lean), 0, math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
P0 = ((2.4, 3.6, 5.4), 50, -8)                                                    # shot 1 / loop pose: it bends down over the loco
HK = [(0, *P0), (2.99, *P0),
      (3.0, (-7, 12.5, 11.4), 6, -15), (6.6, (-5, 11.5, 11.4), 8, -15), (13.0, (0.5, 6.5, 9.4), 24, -8),
      (14.6, (1.8, 4.0, 5.3), 52, -5), (16.03, (1.6, 3.6, 4.9), 55, -5),
      (16.04, (1.0, -3.1, 4.8), 55, 180), (20.4, (1.0, -3.1, 4.8), 55, 180),        # in the dark it passed OVER us: now on the other side
      (22.0, (3.5, -9.5, 10.6), 12, 150), (LOOP_T - 0.01, (15, -30, 11.4), 6, 110),
      (LOOP_T, *P0), (27.6, *P0)]
def hpose(t):
    for a, b in zip(HK, HK[1:]):
        if a[0] <= t <= b[0]:
            u = (t - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 0; u = u * u * (3 - 2 * u)
            m = Vector(a[1]).lerp(Vector(b[1]), u); return m, a[2] + (b[2] - a[2]) * u, a[3] + (b[3] - a[3]) * u
    return Vector(HK[-1][1]), HK[-1][2], HK[-1][3]
STEPS = STEPS1 + STEPS2
for f in range(1, END + 1):
    t = (f - 1) / FPS
    key(T, "location", f, Vector((tx(t), 0, 0)))
    m, ln, yw = hpose(t)
    m = m + Vector((tx(t), 0, 0))
    if t < 3.0 or t >= LOOP_T: m = m + Vector((0, 0, -0.18 * math.sin(t * 1.4)))   # it breathes down at us
    if 3.0 <= t < 13.4 or 20.6 <= t < LOOP_T:                                      # each footstep: its body dips
        for tk in STEPS: m = m + Vector((0, 0, -0.4 * math.exp(-((t - tk) / 0.22) ** 2)))
    if 17.2 <= t <= 20.4: m = m + Vector((0, 0, -0.12 * math.sin((t - 17.2) * 1.0)))  # it sinks closer, listening
    key(H, "location", f, base_for(m, ln, yw)); key(H, "rotation_euler", f, Euler((math.radians(ln), 0, math.radians(yw)), "XYZ"))
lin(T); lin(H)
mask_spot = light("T_MaskLight", "SPOT", 2400, (0.7, 0.85, 1.0), (0, 0, 0)); mask_spot.data.spot_size = math.radians(24)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
c = mask_spot.constraints.new("COPY_LOCATION"); c.target = O["H_Mask"]; c.use_offset = True
for t, l in ((0, (-5.0, -12.0, -3.0)), (16.0, (-5.0, -12.0, -3.0)), (16.05, (-4.0, 12.0, -3.0)), (LOOP_T - 0.042, (-4.0, 12.0, -3.0)), (LOOP_T, (-5.0, -12.0, -3.0))):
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
DARK0, DARK1 = 16.0, 17.2                                                          # ~1.2 s of black + silence (it passes over)
# its eyes: dark at frame 0, OPEN at 0.8 s (after the hum); shut in the black; snap open behind Rook at 17.2; loop repeats shot 1
EYES = [(0, 0), (0.7, 0), (1.0, 14), (15.8, 14), (DARK0, 0), (DARK1 - 0.042, 0), (DARK1, 20), (18.4, 14), (LOOP_T - 0.042, 14), (LOOP_T, 0), (LOOP_T + 0.7, 0), (27.6, 14)]
keyE(greenL, [(t, e * 11.5) for t, e in EYES])
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
for t, k in EYES: gm.default_value = k; gm.keyframe_insert("default_value", frame=F(t))
interp(M("H_Green").node_tree)
# world light: moon + sky go to black for the pass, moon only after (train lamps stay off until it has gone)
def keyval(sock, idb, ks, mode="LINEAR"):
    for t, v in ks: sock.default_value = v; sock.keyframe_insert("default_value", frame=F(t))
    interp(idb, mode)
keyval(BGS, w.node_tree, [(0, 1.0), (DARK0, 0.0), (DARK1, 0.8), (22.8, 1.0), (27.6, 1.0)], "CONSTANT")
keyE(MK, [(0, 3.4), (DARK0, 0.0), (DARK1, 3.0), (22.8, 3.4), (27.6, 3.4)], "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(me_, moonM.node_tree, [(0, 6), (DARK0, 0), (DARK1, 6), (27.6, 6)], "CONSTANT")
for lt, e in ((mask_spot, 2400), (rim, 2600)):
    keyE(lt, [(0, e), (DARK0, 0), (DARK1, e), (27.6, e)], "CONSTANT")
keyE(O["Fill"], [(0, 45), (DARK0, 0), (DARK1, 30), (22.8, 45), (27.6, 45)], "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith("T_") and o.name not in ("Fill", "MoonKey")]:
    e0 = lo.data.energy                                                            # the base file's other lights go black too
    keyE(lo, [(0, e0), (DARK0, 0.0), (DARK1, e0), (27.6, e0)], "CONSTANT")
for mn in ("H_Bone", "H_Pale"):                                                   # its own faint glow goes out in the black too
    bs = M(mn).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e0 = bs.default_value
    keyval(bs, M(mn).node_tree, [(0, e0), (DARK0, 0.0), (DARK1, e0), (27.6, e0)], "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, [(0, e0), (DARK0, 0.0), (DARK1, e0), (27.6, e0)], "CONSTANT")
# train lights: on at frame 0 (loop); they flicker and die as it bends over (15.0-16.0); back on when it has gone (22.8)
FLK = [(0, 1), (15.0, 1), (15.2, 0.3), (15.35, 1), (15.55, 0.15), (15.7, 0.7), (DARK0, 0), (22.8, 0), (23.2, 1), (27.6, 1)]
keyE(HL, [(t, 1100 * k) for t, k in FLK]); keyE(OURS, [(t, 70 * k) for t, k in FLK]); keyE(FIRE, [(t, 25 * max(k, 0.0)) for t, k in FLK])
fe = FIREM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(fe, FIREM.node_tree, [(t, 12 * k + 0.0) for t, k in FLK])
# Rook's signal eye: 1.0 (60) normally; in the black and while its face is behind him he dims it to 0.35 (21) to hide; back at the end
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
SE = [(0, 60), (15.6, 60), (15.9, 21), (21.4, 21), (21.8, 60), (27.6, 60)]
keyE(SIGL, [(t, e / 15.0) for t, e in SE])
keyval(se, M("H_Signal").node_tree, SE)
# ---------------- ROOK'S MOTIF (same 1 s every time): two ticks of his back key + one wing tap on his cap brim (D-F-A) ----------------
MOTIF = [1.25, LOOP_T - 1.0]                                                       # his first moment (under the hook) + the loop seam
TICK = sorted([m for m0 in MOTIF for m in (m0, m0 + 0.25)])
def key_angle(t):
    return -0.5 * t - math.radians(32) * sum(1 for tk in TICK if tk <= t)       # always turning slowly (silent) + the two ticks
for n_ in ("R_KeyLoop-1", "R_KeyLoop1"):
    o = O[n_]
    for f in range(1, END + 1): key(o, "rotation_euler", f, key_angle((f - 1) / FPS), 0)
    interp(o, "CONSTANT")
WR = O["R_Wing-1"]; WL = O["R_Wing1"]                                               # Rook faces -y: his right wing is -x
WR0 = WR.location.copy(); WRr = WR.rotation_euler.copy()
TAP_LOC = Vector((-0.35, 0.02, 1.0)); TAP_ROT = Euler((0.1, 0.5, 0.0), "XYZ")
for m0 in MOTIF:
    a = m0 + 0.42                                                                  # after the two ticks: up - tap - tap - down
    for t, up, dip in ((a, 0, 0), (a + 0.12, 1, 0), (a + 0.2, 1, 1), (a + 0.28, 1, 0), (a + 0.36, 1, 1), (a + 0.5, 1, 0), (a + 0.64, 0, 0)):
        loc = WR0.lerp(TAP_LOC, up) + Vector((0, 0, -0.04 * dip))
        rot = Vector(WRr).lerp(Vector(TAP_ROT), up)
        key(WR, "location", F(t), loc); key(WR, "rotation_euler", F(t), Euler(rot, "XYZ"))
# a small "go" gesture with both wings on "You did it!" (spread)
for sd, wg in ((-1, WR), (1, WL)):
    r0 = wg.rotation_euler.copy()
    for t, a in ((23.85, 0), (24.05, 0.9), (24.6, 0.9), (24.8, 0)):
        key(wg, "rotation_euler", F(t), Euler((r0[0], r0[1] + sd * a * 0.6, r0[2]), "XYZ"))
lin(WR); lin(WL)
# Rook head: -10 = to the shot-1 camera (us), 110 = the Hush side (+y), 108 = to the +y close camera, -58 = the -y side, -11 = end camera
for t, rz_ in ((0, -10), (2.9, -10), (3.2, 110), (6.6, 110), (6.7, -17), (8.4, -17), (8.8, 110), (13.0, 110), (13.6, 95),
               (15.9, 95), (16.0, 108), (20.4, 108), (21.0, -58), (23.6, -58), (23.8, -11), (LOOP_T - 0.042, -11), (LOOP_T, -10), (27.6, -10)):
    key(HP, "rotation_euler", F(t), math.radians(rz_), 2)
for t, rx in ((0, 0), (13.6, 0), (14.0, -14), (15.9, -14), (16.0, 8), (20.4, 8), (20.8, 0), (27.6, 0)):   # looks up at its face / bows in the dark
    key(HP, "rotation_euler", F(t), math.radians(rx), 0)
interp(HP)
for f in range(1, END, 12):
    key(R, "location", f, 0.62 + (0.012 if (f // 12) % 2 else 0.0), 2)
for t, z in ((23.8, 0.62), (23.95, 0.7), (24.1, 0.6), (24.25, 0.62)): key(R, "location", F(t), z, 2)   # "You did it!": a little hop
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
cam("Cam_01", 0, C1, L1, 17, T)                                                    # money shot: low by the car, Rook small in front, its mask bending down
cam("Cam_02", 3.0, CAM2, (tx(4.8) - 1, 10, 6.0), 15)          # wide through the white trunks: the train on dry leaves, it walks beside
cam("Cam_03", 6.6, (2.3, -1.8, 1.35), (0.5, 0.3, 1.35), 30, T)                     # Rook ahead-side: "Move only when it steps."
cam("Cam_04", 10.0, (-9.5, -1.9, 0.8), (-1.0, 6.0, 5.0), 18, T)                    # low behind the car: it steps beside us, the train creeps on each step
cam("Cam_05", 13.0, (6.8, -2.2, 0.55), (1.0, 3.4, 4.2), 17, T)                     # low ahead: it stops stepping and its face comes down over the loco
cam("Cam_06", DARK0, (1.15, 1.65, 1.5), (0.5, -0.6, 2.05), 22, T)                  # black... then its face right behind Rook on the OTHER side
cam("Cam_07", 20.4, CAM7, (tx(22) + 6, -14, 6.5), 20)         # wide from the far side: it walks away, the train goes on its steps
cam("Cam_08", 23.8, (2.5, -1.75, 1.25), (0.6, 0, 1.4), 32, T)                      # Rook to us: "You did it! Ride with me tomorrow?" + the motif
cam("Cam_09", LOOP_T, C1, L1, 17, T)                                               # LOOP: back to shot 1
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film33.blend"))
print("film33 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "train travel", round(TOTAL, 1), "x0", round(tx(0), 1), "x(27)", round(tx(27), 1))
