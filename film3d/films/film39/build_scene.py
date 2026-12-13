# GLOAMRUN 3D Film 44 "Six Steps" (VERTICAL short, 24.5 s, SEEN ONLY BY ITS EFFECTS FIRST + IT MOVES WHEN THE LAMP BLINKS (CANON)
# + LIVE COUNT + ROOK'S HMPH + SIGNATURE EYE, seamless LOOP). Run INSIDE Blender on hush_lookdev.blend.
# A snowbound station LAMP ROOM (shelves of spare lanterns, a stove, one big frosted window onto the snow) = the safe room.
# 0-2.5 s its face is NOT shown: 0.6 s one huge footprint sinks into the snow outside with the boom (count 1); 1.2 s the hanging lamps
# lean toward the window; Rook freezes, eye 1.6. 2.5 s first blink of his lamp -> the lit mask is THERE (count 2). Blink 3: head down;
# blink 4: finger at its mouth; blink 5 (6.3 s) closer. Rook's clever move: he lights the 3 sill lanterns and turns them ON its face,
# so it stays lit and watched even when his own eye blinks. Every light gutters (black, silence) - step 6 in the black - light: eye
# macro 0.35, the mask at the glass, "...Don't move." He turns the lanterns up full: his eye blinks twice - it can NOT move.
# "Blink all I want. It's stuck." "Hmph. Too slow." "...Was it too slow?" "Six steps. Did you get six?" -> loop to shot 1.
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film39"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 588; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
F = lambda s: int(round(s * FPS)) + 1
LOOP_T = 24.0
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
rr = random.Random(4444)
def pboxes(name, mat, items, parent=None):
    bm = bmesh.new()
    for loc, scl, rot in items:
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]; bmesh.ops.scale(bm, vec=scl, verts=g)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(rot[0], 3, "X") @ Matrix.Rotation(rot[1], 3, "Z"), verts=g)
        bmesh.ops.translate(bm, vec=loc, verts=g)
    return mk(name, bm, mat, parent=parent)

# ---------------- timing ----------------
FOOT1 = 0.6                                                                         # unseen: a footprint sinks into the snow (count 1)
STEPS = [2.5, 3.5, 4.4, 6.3]                                                        # each = a blink of his lamp; lit again, it is closer + boom
STEP6 = 10.4                                                                        # in the black
ALLSTEP = [FOOT1] + STEPS + [STEP6]
LANT = [6.8, 8.2, 9.2]                                                              # Rook lights the 3 sill lanterns and turns them on it
DARK0, DARK1 = 9.7, 10.9                                                            # every light gutters: black + silence; step 6 boom at 10.4
FLARE = 13.6                                                                        # he turns all 3 lanterns up full on its face
PROOF = [14.1, 14.7]                                                                # his eye blinks - lanterns hold - it can NOT move
BL = 0.15

# ---------------- the lamp room (Rook-sized station lamp room: floor z=0, window wall y=+W) ----------------
W = 1.6; CL = 3.6; CH = 3.0
WZ0, WZ1, WW = 0.5, 2.6, 2.8
wood = newM("S_Wood", (0.22, 0.1, 0.045), rough=0.6); woodD = newM("S_WoodDark", (0.09, 0.04, 0.02), rough=0.6)
floorM = newM("S_Floor", (0.12, 0.065, 0.035), rough=0.7); ceilM = newM("S_Ceil", (0.36, 0.27, 0.16), rough=0.8)
brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9); iron = newM("S_Iron", (0.04, 0.04, 0.045), rough=0.5, metal=0.6)
frost = newM("S_Frost", (0.75, 0.85, 0.95), emit=0.25, rough=0.9); glassD = newM("S_GlassDark", (0.18, 0.14, 0.08), emit=0.15, rough=0.3)
pboxes("S_Floor", floorM, [((0, 0, -0.05), (2 * CL, 2 * W + 0.4, 0.1), (0, 0))])
pboxes("S_Ceiling", ceilM, [((0, 0, CH + 0.05), (2 * CL, 2 * W + 0.4, 0.1), (0, 0))])
pboxes("S_Beams", woodD, [((x, 0, CH - 0.05), (0.14, 2 * W, 0.12), (0, 0)) for x in (-2.4, 0.0, 2.4)])
pboxes("S_SideWalls", wood, [((sx * CL, 0, CH / 2), (0.1, 2 * W + 0.4, CH + 0.2), (0, 0)) for sx in (-1, 1)] + [((0, -W - 0.05, CH / 2), (2 * CL, 0.1, CH + 0.2), (0, 0))])
y = W + 0.05
pboxes("S_Walls", wood, [((0, y, WZ0 / 2), (2 * CL, 0.1, WZ0), (0, 0)), ((0, y, (WZ1 + CH) / 2), (2 * CL, 0.1, CH - WZ1), (0, 0)),
                         ((-(CL + WW / 2) / 2, y, (WZ0 + WZ1) / 2), (CL - WW / 2, 0.1, WZ1 - WZ0), (0, 0)),
                         (((CL + WW / 2) / 2, y, (WZ0 + WZ1) / 2), (CL - WW / 2, 0.1, WZ1 - WZ0), (0, 0))])
pboxes("S_Planks", woodD, [((x, W, CH / 2), (0.03, 0.04, CH), (0, 0)) for x in (-3.2, -2.6, -2.0, 2.0, 2.6, 3.2)])
FR = [((0, W, WZ0 - 0.04), (WW + 0.2, 0.34, 0.08), (0, 0)),                          # deep sill board (lanterns stand on it)
      ((0, W, WZ1 + 0.03), (WW + 0.2, 0.14, 0.08), (0, 0)),
      ((-WW / 2 - 0.05, W, (WZ0 + WZ1) / 2), (0.1, 0.14, WZ1 - WZ0), (0, 0)), ((WW / 2 + 0.05, W, (WZ0 + WZ1) / 2), (0.1, 0.14, WZ1 - WZ0), (0, 0)),
      ((-0.95, W + 0.02, (WZ0 + WZ1) / 2), (0.05, 0.06, WZ1 - WZ0), (0, 0)), ((0.95, W + 0.02, (WZ0 + WZ1) / 2), (0.05, 0.06, WZ1 - WZ0), (0, 0)),
      ((0, W + 0.02, WZ0 + (WZ1 - WZ0) * 0.84), (WW, 0.06, 0.05), (0, 0))]
pboxes("S_Frames", woodD, FR)
FRO = []
for x0, x1 in ((-WW / 2, -0.95), (-0.95, 0.95), (0.95, WW / 2)):
    for cx in (x0, x1):
        for cz in (WZ0, WZ1):
            for k in range(7):
                u = rr.uniform(0, 0.3); v = rr.uniform(0, 0.3 - u); sx = 1 if cx == x0 else -1; sz = 1 if cz == WZ0 else -1
                FRO.append(((cx + sx * (0.03 + u), W - 0.02, cz + sz * (0.03 + v)), (rr.uniform(0.04, 0.12), 0.01, rr.uniform(0.04, 0.12)), (0, rr.uniform(0, 3))))
pboxes("S_FrostBits", frost, FRO)
# wall shelves full of spare (unlit) station lanterns = it is the LAMP ROOM
SH = []; LB = []; LG = []
for sx in (-1, 1):
    for z in (0.9, 1.6, 2.3):
        SH.append(((sx * (CL - 0.18), -0.2, z), (0.36, 2.6, 0.04), (0, 0)))
        for k in range(7):
            yy = -1.3 + k * 0.37 + rr.uniform(-0.04, 0.04)
            if sx > 0 and yy < -0.4 and z < 1.0: continue
            LB += [((sx * (CL - 0.2), yy, z + 0.03), (0.14, 0.14, 0.04), (0, 0)), ((sx * (CL - 0.2), yy, z + 0.27), (0.12, 0.12, 0.05), (0, 0)),
                   ((sx * (CL - 0.2), yy, z + 0.32), (0.04, 0.04, 0.06), (0, 0))]
            LG.append(((sx * (CL - 0.2), yy, z + 0.15), (0.1, 0.1, 0.2), (0, 0)))
pboxes("S_Shelves", woodD, SH); pboxes("S_SpareLampBrass", brass, LB); pboxes("S_SpareLampGlass", glassD, LG)
pboxes("S_Door", woodD, [((CL - 0.04, -0.95, 1.1), (0.06, 0.9, 2.2), (0, 0))]); pboxes("S_DoorKnob", brass, [((CL - 0.1, -0.6, 1.05), (0.06, 0.06, 0.06), (0, 0))])
pboxes("S_Bench", wood, [((-2.3, -W + 0.3, 0.42), (1.4, 0.45, 0.06), (0, 0)), ((-2.9, -W + 0.3, 0.2), (0.08, 0.4, 0.4), (0, 0)), ((-1.7, -W + 0.3, 0.2), (0.08, 0.4, 0.4), (0, 0))])
pboxes("S_OilCans", newM("S_CanRed", (0.35, 0.05, 0.03), rough=0.5, metal=0.3), [((2.9, 1.15, 0.18), (0.25, 0.25, 0.36), (0, 0.2)), ((3.1, 0.8, 0.14), (0.2, 0.2, 0.28), (0, 0.5))])
mk("S_Stove", cyl(0.32, 0.32, 0.8, 16), iron, (2.85, -0.85, 0.4)); mk("S_StovePipe", cyl(0.07, 0.07, 2.2, 10), iron, (2.85, -0.85, 1.9))
stoveM = newM("S_StoveFire", (1.0, 0.35, 0.08), emit=6.0); pboxes("S_StoveDoor", stoveM, [((2.85, -0.52, 0.35), (0.22, 0.03, 0.16), (0, 0))])
STOVEL = light("S_StoveL", "POINT", 25, (1.0, 0.45, 0.15), (2.85, -0.3, 0.5))
# 2 hanging lamps (lean toward the window when it comes; swing on each step)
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
# 3 lanterns on the sill (unlit at first); each has a spot that Rook turns onto the Hush's face
SILL = [(-1.0, 0), (0.42, 1), (-1.3, 2)]
LGM = []; LSP = []
for x, i in SILL:
    p = Vector((x, W - 0.06, WZ0))
    pboxes("S_SillLampB%d" % i, brass, [((p.x, p.y, p.z + 0.02), (0.16, 0.16, 0.04), (0, 0)), ((p.x, p.y, p.z + 0.29), (0.14, 0.14, 0.05), (0, 0)),
                                         ((p.x, p.y, p.z + 0.35), (0.05, 0.05, 0.07), (0, 0))])
    gm_ = newM("S_SillGlass%d" % i, (1.0, 0.72, 0.3), emit=0.0, rough=0.3); LGM.append(gm_)
    pboxes("S_SillLampG%d" % i, gm_, [((p.x, p.y, p.z + 0.16), (0.12, 0.12, 0.22), (0, 0))])
    sp = light("T_LanternSpot%d" % i, "SPOT", 0, (1.0, 0.72, 0.38), (p.x, p.y - 0.12, p.z + 0.18)); sp.data.spot_size = math.radians(24)
    LSP.append(sp)
# outside: snowy platform field, dark pines, moon
G = O["Ground"]; G.location = (0, 0, -0.6); G.scale = (G.scale[0] * 6, G.scale[1] * 6, G.scale[2])
snowM = newM("S_Snow", (0.72, 0.78, 0.92), rough=0.9); G.data.materials.clear(); G.data.materials.append(snowM)
pineM = newM("S_Pine", (0.02, 0.04, 0.035), rough=1)
bm = bmesh.new()
for k in range(70):
    x = rr.uniform(-60, 60); yv = rr.uniform(26, 80) if rr.random() < 0.8 else -rr.uniform(12, 60); h = rr.uniform(4, 9)
    if abs(x) < 6 and yv > 0: x += 12 * (1 if x >= 0 else -1)
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, yv, -0.6 + h * (0.25 + lv * 0.22)), verts=g)
mk("S_Pines", bm, pineM)
# the FOOTPRINTS (huge, sink into the snow one per step, walking toward the window)
fpM = newM("S_FootPrint", (0.01, 0.015, 0.04), rough=1.0)
FP_POS = [(0.9, 11.0), (-0.4, 9.4), (0.7, 8.0), (-0.3, 6.8), (0.6, 5.7), (-0.15, 4.7)]
FPS_ = []
for i, (fx, fy) in enumerate(FP_POS):
    bm = bmesh.new()
    g = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=6, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(0.55, 1.0, 0.05), verts=g)
    for tx in (-0.45, 0.0, 0.45):
        g = bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=5, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(0.16, 0.22, 0.05), verts=g)
        bmesh.ops.translate(bm, vec=(tx * 0.8, 1.3, 0), verts=g)
    o = mk("S_Foot%d" % i, bm, fpM, (fx, fy, -0.585), (0, 0, math.radians(rr.uniform(-8, 8))), smooth=True)
    FPS_.append(o)
    t_on = ALLSTEP[i]
    for t, s in ((0, 0.001), (t_on - 0.01, 0.001), (t_on, 1.0), (LOOP_T - 0.01, 1.0), (LOOP_T, 0.001)):
        key(o, "scale", F(t), Vector((s, s, s)))
    interp(o, "CONSTANT")
# LANTERNFOLD egg (new place): on the top lamp shelf among the spare lanterns, left wall (wide shot 6.6-9.2 s, small)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (-(CL - 0.2), 0.85, 2.34), size=0.26)
except Exception as e:
    print("egg failed", e)

# ---------------- sky / moon ----------------
EL = math.radians(26.0); AZ = math.radians(70)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.11, 0.13, 0.27, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.0; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass

# ---------------- ROOK in the room, in front of the window ----------------
O["Rook"].parent = None
R = O["Rook"]; RP = Vector((-0.32, 0.9, 0.0)); R.location = RP; R.rotation_euler = (0, 0, math.radians(180))   # faces the window (+y)
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None; O["Fill"].location = (0.8, -1.2, 2.2); O["Fill"].data.energy = 25

# ---------------- the Hush OUTSIDE the window (approved model; only place / lean / yaw / eye glow animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
def base_for(mask_w, lean, yaw, roll=0.0):
    R3 = Euler((math.radians(lean), math.radians(roll), math.radians(yaw)), "XYZ").to_matrix(); return Vector(mask_w) - R3 @ MASKL
C1 = Vector((1.2, -1.35, 2.2))                                                      # shot 1 (effects): high, looks down through the window at the snow
C2 = Vector((0.55, -1.45, 0.42)); WC = Vector((0.0, W, 1.6))                         # money-shot camera and window centre
def mpos(d, dx=0.0, dz=0.0):
    ray = (WC - C2).normalized(); s = (W + d - C2.y) / ray.y; p = C2 + ray * s; return Vector((p.x + dx, p.y, p.z + dz))
FAR = (Vector((0.0, 90.0, -60.0)) + MASKL, 0, 0, 0)                                  # not there (under the ground, far)
HK = [(0.0, FAR[0], 0, 0, 0),
      (STEPS[0], mpos(9.0), 20, 0, 0), (STEPS[1], mpos(7.4), 34, -4, 0), (STEPS[2], mpos(6.2), 35, -4, 0),   # 2: head down, 3: finger
      (STEPS[3], mpos(4.8), 37, -4, 0),
      (STEP6, mpos(2.2, 0.1, -0.1), 40, -6, 4),                                      # right at the glass - and it stays (held by the lanterns)
      (LOOP_T, FAR[0], 0, 0, 0)]
def hstate(t):
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    key(H, "location", f, base_for(Vector(k[1]), k[2], k[3], k[4])); key(H, "rotation_euler", f, Euler((math.radians(k[2]), math.radians(k[4]), math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
for n_ in ("H_Finger", "H_Hand"):
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEPS[2] - 0.01, -1.3), (STEPS[2], 0.0), (LOOP_T - 0.01, 0.0), (LOOP_T, -1.3)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
mask_spot = light("T_MaskLight", "SPOT", 230, (1.0, 0.75, 0.45), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30)
c = mask_spot.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
mask_spot.location = (0.2, 0.4, 2.0)
for sp in LSP:
    c = sp.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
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

# ---------------- lights ----------------
def allk(e0, low=0.12, dark=0.0, ember=0.05, after=1.0):
    ks = [(0, e0)]
    for b in STEPS: ks += [(b - BL, e0), (b - BL + 0.01, e0 * low), (b, e0)]
    ks += [(DARK0 - 0.2, e0), (DARK0 - 0.14, e0 * 0.4), (DARK0 - 0.08, e0 * 0.8), (DARK0, e0 * dark), (DARK1, e0 * ember),
           (FLARE, e0 * after), (LOOP_T, e0)]
    return ks
for i in range(2):
    keyE(LAMPS[i], allk(110), "CONSTANT")
    q = bulbM[i].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(q, bulbM[i].node_tree, allk(9.0), "CONSTANT")
keyE(STOVEL, allk(25, low=0.5, ember=0.3), "CONSTANT")
sq = stoveM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(sq, stoveM.node_tree, allk(6.0, low=0.5, ember=0.4), "CONSTANT")
# the sill lanterns: off -> lit one by one (aimed at it) -> gutter in the black (embers) -> FLARE full -> they HOLD through his blinks -> off at the loop
for i, t_on in enumerate(LANT):
    ks = [(0, 0.0), (t_on, 0.6), (t_on + 0.12, 1.0), (DARK0 - 0.2, 1.0), (DARK0, 0.0), (DARK1, 0.08), (FLARE, 1.6), (LOOP_T, 0.0)]
    keyE(LSP[i], [(t, 260 * k) for t, k in ks], "CONSTANT")
    q = LGM[i].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(q, LGM[i].node_tree, [(t, 8.0 * k) for t, k in ks], "CONSTANT")
# his signal lamp (eye): 60 = 1.0; 96 = 1.6 (frozen, danger); 0 in a blink; 21 = 0.35 in the macro
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
SE = [(0, 60), (1.4, 96)]
for b in STEPS: v = 96 if b == STEPS[0] else 60; SE += [(b - BL, v), (b - BL + 0.01, 0), (b, 60)]
SE += [(DARK0, 0), (DARK1, 21), (13.1, 60)]
for b in PROOF: SE += [(b - BL, 60), (b - BL + 0.01, 0), (b, 60)]
SE += [(LOOP_T, 60)]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
FACE = [(0, 230), (DARK0, 0), (DARK1, 20), (FLARE, 230), (LOOP_T, 230)]
for b in STEPS: FACE += [(b - BL, 230), (b - BL + 0.01, 20), (b, 230)]
keyE(mask_spot, sorted(FACE), "CONSTANT")
keyE(rim, allk(1800, low=0.3, ember=0.0, after=0.8), "CONSTANT"); keyE(moonF, allk(500, low=0.3, ember=0.0, after=0.8), "CONSTANT")
keyE(O["Fill"], allk(25, after=0.7), "CONSTANT"); keyE(MK, allk(3.0, low=0.5, ember=0.1, after=1.0), "CONSTANT")
keyval(BGS, w.node_tree, allk(1.0, low=0.5, ember=0.15, after=0.9), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, allk(6, low=0.5, ember=0.2), "CONSTANT")
fr_ = frost.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(fr_, frost.node_tree, allk(0.25, ember=0.1, after=0.6), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, allk(lo.data.energy), "CONSTANT")
EYES = [(0, 14), (DARK0, 0), (DARK1, 16), (LOOP_T, 14)]
keyE(greenL, [(t, e * 11.5) for t, e in EYES], "CONSTANT")
gm = M("H_Green").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
keyval(gm, M("H_Green").node_tree, EYES, "CONSTANT")
for mn in ("H_Bone", "H_Pale"):
    bs = M(mn).node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; e0 = bs.default_value * (0.55 if mn == "H_Bone" else 1.0)
    keyval(bs, M(mn).node_tree, allk(e0, low=0.4, ember=0.0), "CONSTANT")
for nd in M("H_Smoke").node_tree.nodes:
    if nd.type == "EMISSION":
        e0 = nd.inputs["Strength"].default_value
        keyval(nd.inputs["Strength"], M("H_Smoke").node_tree, allk(e0, low=0.4, ember=0.0), "CONSTANT")
if EGG is not None:
    pq = M("LF_Paper").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keyval(pq, M("LF_Paper").node_tree, [(0, 3.0), (DARK0, 0.0), (FLARE, 3.0)], "CONSTANT")

# ---------------- footsteps: the lamps lean toward it and swing, the camera rig shakes ----------------
RIG = empty("Cam_Rig", (0, 0, 0))
for f in range(1, END + 1):
    t = (f - 1) / FPS
    sh = 0.0; sw = 0.0
    for s in ALLSTEP:
        if 0 <= t - s < 1.6:
            u = t - s; sh += 0.025 * math.exp(-u * 9) * math.sin(u * 70); sw += 0.16 * math.exp(-u * 2.2) * math.sin(u * 7.5)
    lean = 0.0                                                                      # 1.4 s: the lamps lean TOWARD the window (pulled by it)
    if 1.2 <= t < LOOP_T: lean = 0.22 * min(1.0, (t - 1.2) / 0.5) * (0.6 if t > FLARE else 1.0)
    key(RIG, "location", f, Vector((0, 0, sh)))
    for i, pv in enumerate(LPV): key(pv, "rotation_euler", f, lean + sw * (1.0 - 0.2 * i), 0)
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
def flick(sd): return W0[sd][0] + Vector((-sd * 0.06, -0.04, 0.12)), Vector(W0[sd][1]) + Vector((0, sd * 0.9, 0))          # turns a lantern up
def cross(sd): return W0[sd][0] + Vector((sd * 0.07, -0.14, 0.02)), Vector(W0[sd][1]) + Vector((math.radians(-35), sd * -0.5, 0))   # wings crossed in front
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    for i, t0 in enumerate(LANT):
        if (sd > 0) == (i % 2 == 0):
            wkey(sd, t0 - 0.3, rest(sd)); wkey(sd, t0 - 0.02, flick(sd)); wkey(sd, t0 + 0.25, rest(sd))
    wkey(sd, FLARE - 0.35, rest(sd)); wkey(sd, FLARE - 0.02, flick(sd)); wkey(sd, FLARE + 0.3, rest(sd))
    wkey(sd, 15.6, rest(sd)); wkey(sd, 15.85, cross(sd)); wkey(sd, 17.7, cross(sd)); wkey(sd, 18.0, rest(sd))
    wkey(sd, LOOP_T - 0.01, rest(sd)); wkey(sd, LOOP_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]                                        # one small foot kick on "Hmph"
for t, a in ((0, 0), (15.9, 0), (16.02, -35), (16.2, 0), (LOOP_T, 0)): key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)
# body yaw: 180 = faces the window; 0 = faces us; 100 = hmph (turned away, side-on)
for t, rz_ in ((0, 180), (15.45, 180), (15.6, 100), (20.4, 100), (20.7, 0), (LOOP_T - 0.01, 0), (LOOP_T, 180)):
    key(R, "rotation_euler", F(t), math.radians(rz_), 2)
interp(R, "BEZIER")
# head: yaw (deg, + = his left); pitch (+ = down, - = up). 0-2.5 s FROZEN, looking out at the snow.
HY = [(0, 0), (4.8, 0), (5.0, 120), (6.2, 120), (6.3, 0), (6.5, 0), (6.6, -40), (9.4, -40), (9.6, 0),
      (10.9, 0), (11.1, 178), (12.9, 178), (13.1, 0), (14.2, 0), (14.35, 120), (15.4, 120), (15.6, 0),
      (15.65, -35), (17.8, -35), (18.0, 80), (19.8, 80), (20.0, 0), (LOOP_T - 0.01, 0), (LOOP_T, 0)]
HPt = [(0, -6), (4.8, -6), (5.0, 0), (6.2, 0), (6.5, -6), (6.6, 22), (9.4, 22), (9.6, -10), (10.9, -10), (11.1, -6), (12.9, -6), (13.1, -10),
       (15.6, -10), (15.75, -28), (17.8, -28), (18.0, 4), (19.8, 4), (20.0, -6), (21.0, 0), (LOOP_T - 0.01, 0), (LOOP_T, -6)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
for f in range(1, END, 12):
    tt = (f - 1) / FPS
    if not (0.6 <= tt < 2.6): key(R, "location", f, RP.z + (0.012 if (f // 12) % 2 else 0.0), 2)   # frozen stiff 0.6-2.5 s
for s in ALLSTEP:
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
L1 = (-0.2, 1.6, 0.75); L2 = (-0.05, 1.6, 2.0)
cam("Cam_01", 0, tuple(C1), L1, 18)                                                 # EFFECTS ONLY: warm room, Rook, the window, the snow - a footprint sinks
cam("Cam_02", STEPS[0], tuple(C2), L2, 22)                                          # first blink: the lit mask is THERE (money shot)
cam("Cam_03", 4.9, (-0.05, -0.95, 1.05), (-0.36, 1.2, 1.55), 26)                    # Rook side-on + it behind: "It steps when my eye blinks."
cam("Cam_04", 6.6, (2.9, -1.2, 1.8), (-1.2, 1.0, 1.25), 18)                         # wide lamp room: shelves of lanterns (egg), Rook lights the sill lanterns, it in the window
cam("Cam_05", 9.2, (0.95, -1.4, 0.95), (-0.45, 3.5, 2.45), 30)                      # from the floor: it closer, lanterns on it -> black, step 6 boom
cam("Cam_06", DARK1, (-0.3, -1.25, -0.02), (-0.11, -0.2, 0.3), 32, HP)              # SIGNATURE EYE macro (0.35) - the mask at the glass behind
cam("Cam_07", 13.1, tuple(C2), L2, 24)                                              # FLARE: all 3 lanterns on its face; his eye blinks - it can't move
cam("Cam_08", 15.6, (0.75, -0.6, 0.95), (-0.32, 0.9, 1.05), 28)                     # "Hmph. Too slow." ... "Was it too slow?" (it, frozen, behind)
cam("Cam_09", 20.5, (-0.32, -0.75, 1.1), (-0.32, 0.9, 1.25), 30)                    # Rook to us, it frozen in the lanterns behind: "Six steps. Did you get six?"
cam("Cam_10", LOOP_T, tuple(C1), L1, 18)                                            # LOOP: back to shot 1 (seam = before footprint 1)
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film39.blend"))
print("film39 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "mask_glass", tuple(round(v, 2) for v in mpos(2.2)), "egg", EGG is not None)
