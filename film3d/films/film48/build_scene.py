# GLOAMRUN 3D Film 53 "The Door" - NIGHT 2 of 2 (VERTICAL short, 24.0 s, LOOP). Answers Film 52's cliffhanger in frame 0.
# FRAME 0 = Night 1's last picture: inside the dark last car, ONE pale eye open in the door window; 0.25 s Rook's eye blinks -> the step LANDS at the
# door (jolt, boom). Steps restart: COUNT ITS STEPS (7). New place: the snowy flat past the tunnel, a frozen lake beside the line.
# Clever move (new): Rook doesn't fight for the door - he moves everyone to the front ("Everyone, front car. Quietly."), pulls the coupling pin
# ("It wants this door? Keep it."), and the dark train rolls away silently. The left-behind car's loose lamp keeps blinking on its own, so the
# giant steps for THAT lamp. Step 7: its face slams the empty car's door window ("EMPTY"). Honest key (same 2 s as Films 48-52). LOOP: the last
# shot is the first shot (the eye at the empty car's door). Last 1.0 s = follow promise (post3d end_text). Run INSIDE Blender on hush_lookdev.blend.
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film48"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 577; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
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
rr = random.Random(5353)

# ---------------- timing ----------------
END_T = (END - 1) / FPS                                                             # 24.0 s, LOOP: the last shot = the first shot (the eye at the empty car's door)
SS = 0.25                                                                           # frame 0 = NIGHT 1's last picture: dark car, ember, one eye open in the door window
FINAL = 21.9                                                                        # the empty car goes dark again -> the same picture as frame 0 (seamless loop)
BLINKS = [(2.25, 2.40), (4.15, 4.30), (5.75, 5.90)]                                 # Rook's eye blinks (he can't stop it): all lamps go out, it steps
DARK0, DARK1 = 7.0, 7.6                                                             # black; step 5 in the black at 7.3
STEPD = 7.3
RELIT = 9.2                                                                         # lamps up: the pin is out, the dark train rolls away, the last car stays
DEPART = 9.4
LB = [(10.85, 11.0), (14.45, 14.6)]                                                 # the left-behind car's lamp blinks on its own -> it steps for THAT lamp
STEPS = [SS, 2.40, 4.30, 5.90, STEPD, 11.0, 14.6]                                   # 7 steps (1 = landing at the door inside 6 frames, 7 = its face slams the empty door)
EMB = 0.06
def sting(t): return t < SS or t >= FINAL
def in_bl(t, bl):
    for a, b in bl:
        if a <= t < b: return True
    return False
def train_f(t):                                                                     # engine + car 1 + car 2 lamps
    if sting(t): return 0.05
    if in_bl(t, BLINKS) or DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < RELIT: return EMB
    if t >= RELIT: return 0.03                                                      # the escaping train runs DARK
    return 1.0
def lc_f(t):                                                                        # the last car (platform lamp, door glow, its windows)
    if sting(t): return 0.0
    if in_bl(t, BLINKS) or DARK0 <= t < DARK1 or in_bl(t, LB): return 0.0
    if DARK1 <= t < RELIT: return EMB
    return 1.0
def world_f(t):
    if sting(t): return 0.6
    if in_bl(t, BLINKS) or DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < RELIT: return 0.15
    if in_bl(t, LB): return 0.55
    return 1.0
def hush_f(t):
    if sting(t): return 0.6
    if in_bl(t, BLINKS) or DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < RELIT: return 0.35
    if in_bl(t, LB): return 0.4
    return 1.0
EXTRA = (SS, FINAL, DARK0, DARK1, RELIT, DEPART, 16.4)
def ksF(e0, fn, extra=()):
    pts = sorted({0.0, END_T} | {a for a, b in BLINKS + LB} | {b for a, b in BLINKS + LB} | set(EXTRA) | set(extra))
    return [(t, e0 * fn(t)) for t in pts]
TX = 40.0                                                                           # the stopped train's front (world x)
def front_x(t):                                                                     # stopped; after the pin it rolls away silently (no lamps), up to 8 m/s
    if t <= DEPART: return TX
    u = t - DEPART
    if u <= 8.0: return TX + 0.5 * u * u
    return TX + 32.0 + 8.0 * (u - 8.0)

# ---------------- NEW PLACE: the snowy flat past the tunnel, a FROZEN LAKE beside the line, the tunnel cliff far behind ----------------
CZ = 0.6; BW = 4.5
O["Ground"].hide_render = True; O["Ground"].hide_viewport = True
snowM = newM("S_Snow", (0.62, 0.68, 0.82), rough=0.85)
pboxes("S_SnowPlane", snowM, [((30, 0, -0.05), (1400, 1400, 0.1), (0, 0))])
iceM = newM("S_Ice", (0.35, 0.5, 0.72), emit=0.25, rough=0.12, metal=0.1)
pboxes("S_Lake", iceM, [((40, 52, 0.01), (220, 80, 0.04), (0, 0))])                # the frozen lake on the +y side
crackM = newM("S_IceCrack", (0.75, 0.88, 1.0), emit=0.6, rough=0.2)
pboxes("S_IceCracks", crackM, [((rr.uniform(-40, 120), rr.uniform(16, 80), 0.035), (rr.uniform(3, 12), 0.05, 0.01), (0, rr.uniform(0, 3.1))) for k in range(40)])
bankM = newM("S_Bank", (0.66, 0.71, 0.85), rough=0.9)
bm = bmesh.new()
for x0 in range(-80, 240, 20):
    g = bmesh.ops.create_cube(bm, size=1.0)["verts"]
    for v in g:
        v.co.x = x0 + (v.co.x + 0.5) * 20.0; v.co.z = (v.co.z + 0.5) * CZ; v.co.y = v.co.y * (2 * BW if v.co.z > 0.01 else 14.0)
mk("S_SnowBank", bm, bankM)
ballM = newM("S_Ballast", (0.12, 0.11, 0.11), rough=0.95)
pboxes("S_Ballast", ballM, [((80, 0, CZ + 0.02), (320, 2.6, 0.05), (0, 0))])
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
pboxes("S_Rails", railM, [((80, sy * 0.72, CZ + 0.1), (320, 0.07, 0.06), (0, 0)) for sy in (-1, 1)])
pboxes("S_Sleepers", sleepM, [((-75 + k * 0.9, 0, CZ + 0.06), (0.24, 2.1, 0.05), (0, 0)) for k in range(345)])
rockM = newM("S_Rock", (0.1, 0.1, 0.12), rough=0.9)
cliffM = newM("S_Cliff", (0.07, 0.075, 0.1), rough=0.95); capM = newM("S_CliffSnow", (0.55, 0.6, 0.75), rough=0.9)
CX = -70.0                                                                          # last night's tunnel cliff, far behind the train
pboxes("S_Cliff", cliffM, [((CX, -15.2, 12), (30, 26, 24), (0, 0)), ((CX, 15.2, 12), (30, 26, 24), (0, 0)), ((CX, 0, 14.4), (30, 4.6, 19.2), (0, 0)),
                           ((CX - 4, -38, 9), (26, 22, 18), (0, 0.2)), ((CX - 2, 36, 8), (28, 20, 16), (0, -0.2))])
pboxes("S_CliffSnow", capM, [((CX, 0, 24.15), (30.6, 56.6, 0.3), (0, 0)), ((CX - 4, -38, 18.1), (26.4, 22.4, 0.3), (0, 0.2)), ((CX - 2, 36, 16.1), (28.4, 20.4, 0.3), (0, -0.2))])
stoneM = newM("S_ArchStone", (0.2, 0.19, 0.2), rough=0.9)
pboxes("S_Arch", stoneM, [((CX + 15.2, -2.5, CZ + 2.3), (0.5, 0.6, 4.6), (0, 0)), ((CX + 15.2, 2.5, CZ + 2.3), (0.5, 0.6, 4.6), (0, 0)), ((CX + 15.2, 0, 5.15), (0.55, 5.8, 0.7), (0, 0))])
ROCKS = []
for k in range(40):
    x = rr.uniform(-50, 150); y = rr.choice((1, -1)) * rr.uniform(8.5, 45)
    if y > 10: continue                                                             # no rocks on the lake
    s = rr.uniform(0.4, 1.6); ROCKS.append(((x, y, s * 0.2), (s * 1.3, s, s * 0.7), (rr.uniform(-0.2, 0.2), rr.uniform(0, 3))))
pboxes("S_Rocks", rockM, ROCKS)
poleM = newM("S_Pole", (0.12, 0.06, 0.03), rough=0.8)
PX = [x for x in range(-50, 220, 14) if not (14 < x < 66)]
pboxes("S_Poles", poleM, [((x, -3.6, CZ + 2.4), (0.14, 0.14, 4.8), (0, 0)) for x in PX] + [((x, -3.6, CZ + 4.4), (0.08, 1.0, 0.08), (0, 0)) for x in PX])
pineM = newM("S_Pine", (0.02, 0.045, 0.035), rough=1); pineS = newM("S_PineSnow", (0.6, 0.66, 0.8), rough=0.9)
bm = bmesh.new(); bm2 = bmesh.new()
for k in range(190):
    x = rr.uniform(-120, 220); y = rr.uniform(-150, 140)
    if -14 < y < 14 or (8 < y < 95 and -75 < x < 155): continue                    # keep the line and the lake clear
    h = rr.uniform(5, 12); zb = -0.4 - 0.03 * (abs(y) - 14)
    for lv in range(3):
        g = bmesh.ops.create_cone(bm, cap_ends=True, segments=7, radius1=h * (0.3 - lv * 0.07), radius2=0.0, depth=h * 0.5)["verts"]
        bmesh.ops.translate(bm, vec=(x, y, zb + h * (0.25 + lv * 0.22)), verts=g)
    g = bmesh.ops.create_cone(bm2, cap_ends=True, segments=7, radius1=h * 0.1, radius2=0.0, depth=h * 0.18)["verts"]
    bmesh.ops.translate(bm2, vec=(x, y, zb + h * 0.9), verts=g)
mk("S_Pines", bm, pineM); mk("S_PineTops", bm2, pineS)
mtnM = newM("S_Mtn", (0.05, 0.06, 0.1), rough=1); mtnS = newM("S_MtnSnow", (0.45, 0.5, 0.66), rough=0.9)
bm = bmesh.new(); bm2 = bmesh.new()
for k in range(46):
    a = k / 46 * 2 * math.pi + rr.uniform(-0.05, 0.05); d = rr.uniform(520, 760)
    x = 30 + math.sin(a) * d; y = -math.cos(a) * d
    h = rr.uniform(55, 120); r = h * rr.uniform(1.3, 2.0)
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=9, radius1=r, radius2=0.0, depth=h)["verts"]
    bmesh.ops.translate(bm, vec=(x, y, h / 2 - 2), verts=g)
    g = bmesh.ops.create_cone(bm2, cap_ends=True, segments=9, radius1=r * 0.32, radius2=0.0, depth=h * 0.32)["verts"]
    bmesh.ops.translate(bm2, vec=(x, y, h - h * 0.16 - 1.8), verts=g)
mk("S_Peaks", bm, mtnM); mk("S_PeakSnow", bm2, mtnS)

# ---------------- the train (engine + car 1 + car 2) and the LAST CAR on its own empty (uncoupled at 5.0, left behind at 9.4) ----------------
TR = empty("S_Train", (front_x(0), 0, CZ))
for f in range(1, END + 1):
    TR.location[0] = front_x((f - 1) / FPS); TR.keyframe_insert("location", index=0, frame=f)
lin(TR)
LC = empty("S_LastCar", (TX, 0, CZ))                                                # never moves
carM = newM("S_CarBody", (0.08, 0.16, 0.3), rough=0.5, metal=0.2); roofM = newM("S_CarRoof", (0.5, 0.55, 0.65), rough=0.8)
engM = newM("S_Engine", (0.04, 0.05, 0.06), rough=0.4, metal=0.6)
winM = newM("S_CarWin", (1.0, 0.72, 0.4), emit=5.0)
lcwinM = newM("S_LCWin", (1.0, 0.72, 0.4), emit=5.0)
wood = newM("S_Wood", (0.16, 0.09, 0.05), rough=0.8); iron = newM("S_Iron", (0.05, 0.07, 0.08), rough=0.5, metal=0.6)
brass = newM("S_Brass", (0.75, 0.55, 0.2), rough=0.3, metal=0.9)
seatM = newM("S_Seat", (0.25, 0.06, 0.05), rough=0.7)
pboxes("S_EngBody", engM, [((-2.9, 0, 1.0), (5.4, 2.2, 0.9), (0, 0)), ((-4.8, 0, 2.0), (1.6, 2.4, 2.2), (0, 0))], parent=TR)
mk("S_EngBoiler", cyl(0.85, 0.85, 3.6, 20), engM, (-1.9, 0, 2.0), (0, math.pi / 2, 0), parent=TR)
mk("S_EngStack", cyl(0.25, 0.35, 0.9, 12), engM, (-0.6, 0, 3.1), parent=TR)
pboxes("S_EngCabWin", winM, [((-4.8, sy * 1.21, 2.4), (0.8, 0.02, 0.6), (0, 0)) for sy in (-1, 1)], parent=TR)
headM = newM("S_Headlamp", (1.0, 0.9, 0.7), emit=12.0)
pboxes("S_EngLamp", headM, [((0.0, 0, 2.0), (0.06, 0.4, 0.4), (0, 0))], parent=TR)
HEAD = light("S_HeadL", "SPOT", 3000, (1.0, 0.9, 0.7), (0.2, 0, 2.0), TR); HEAD.rotation_euler = (0, -math.pi / 2, 0); HEAD.data.spot_size = math.radians(40)
CARS = []; CW = []; CR = []
for c in range(2):
    xc = -9.6 - c * 7.4
    CARS.append(((xc, 0, 1.6), (6.8, 2.6, 2.4), (0, 0))); CR.append(((xc, 0, 2.9), (6.9, 2.4, 0.3), (0, 0)))
    for k in range(7):
        for sy in (-1, 1): CW.append(((xc - 2.76 + k * 0.92, sy * 1.31, 1.9), (0.55, 0.02, 0.6), (0, 0)))
pboxes("S_Cars", carM, CARS, parent=TR); pboxes("S_CarRoofs", roofM, CR, parent=TR); pboxes("S_CarWins", winM, CW, parent=TR)
pboxes("S_RoofSnow", snowM, [((-9.6 - c * 7.4, 0, 3.08), (6.6, 2.0, 0.08), (0, 0)) for c in range(2)], parent=TR)
P1X = -20.85                                                                        # car 2's small rear platform (Rook pulls the pin from here)
pboxes("S_P1", wood, [((P1X, 0, 0.4), (0.9, 2.5, 0.1), (0, 0))], parent=TR)
pboxes("S_P1Rail", iron, [((P1X - 0.43, sy * 1.2, 0.95), (0.04, 0.04, 1.0), (0, 0)) for sy in (-1, 1)] +
       [((P1X, sy * 1.22, 1.42), (0.9, 0.04, 0.04), (0, 0)) for sy in (-1, 1)], parent=TR)
pboxes("S_P1Roof", roofM, [((P1X - 0.05, 0, 3.0), (1.0, 2.5, 0.12), (0, 0))], parent=TR)
REAR = -29.0; XL = -25.6; FRONT = -22.2                                             # the last car (LC local x)
DY, DZ0, DZ1 = 0.3, 1.35, 2.15                                                      # the door window hole
LASTCAR = [((XL, 0, 0.45), (6.8, 2.6, 0.1), (0, 0)), ((XL, -1.25, 1.6), (6.8, 0.1, 2.4), (0, 0)), ((XL, 1.25, 1.6), (6.8, 0.1, 2.4), (0, 0)),
           ((FRONT + 0.05, 0, 1.6), (0.1, 2.6, 2.4), (0, 0)), ((XL, 0, 2.78), (6.8, 2.6, 0.06), (0, 0)),
           ((REAR + 0.05, -(1.3 + DY) / 2, 1.6), (0.1, 1.3 - DY, 2.4), (0, 0)), ((REAR + 0.05, (1.3 + DY) / 2, 1.6), (0.1, 1.3 - DY, 2.4), (0, 0)),
           ((REAR + 0.05, 0, (0.4 + DZ0) / 2), (0.1, 2 * DY, DZ0 - 0.4), (0, 0)), ((REAR + 0.05, 0, (DZ1 + 2.8) / 2), (0.1, 2 * DY, 2.8 - DZ1), (0, 0))]
LCW = [((XL - 2.76 + k * 0.92, sy * 1.31, 1.9), (0.55, 0.02, 0.6), (0, 0)) for k in range(7) for sy in (-1, 1)]
pboxes("S_LCBody", carM, LASTCAR, parent=LC); pboxes("S_LCRoof", roofM, [((XL, 0, 2.9), (6.9, 2.4, 0.3), (0, 0))], parent=LC)
pboxes("S_LCWins", lcwinM, LCW, parent=LC)
pboxes("S_LCRoofSnow", snowM, [((XL, 0, 3.08), (6.6, 2.0, 0.08), (0, 0))], parent=LC)
pboxes("S_Seats", seatM, [((XL + dx, sy * 0.8, 0.75), (0.5, 0.8, 0.5), (0, 0)) for dx in (-2.0, -0.6, 0.8, 2.2) for sy in (-1, 1)] +
       [((XL + dx - 0.22, sy * 0.8, 1.15), (0.08, 0.8, 0.8), (0, 0)) for dx in (-2.0, -0.6, 0.8, 2.2) for sy in (-1, 1)], parent=LC)
pboxes("S_DoorWinFrame", wood, [((REAR + 0.11, sy * (DY + 0.03), (DZ0 + DZ1) / 2), (0.04, 0.06, DZ1 - DZ0 + 0.12), (0, 0)) for sy in (-1, 1)] +
       [((REAR + 0.11, 0, z), (0.04, 2 * DY + 0.12, 0.06), (0, 0)) for z in (DZ0 - 0.03, DZ1 + 0.03)], parent=LC)
PLX = REAR - 0.45
pboxes("S_Platform", wood, [((PLX, 0, 0.4), (0.9, 2.5, 0.1), (0, 0)), ((REAR - 1.05, 0, 0.2), (0.3, 1.0, 0.06), (0, 0))], parent=LC)
pboxes("S_PlatRail", iron, [((REAR - 0.88, sy * 1.2, 0.95), (0.04, 0.04, 1.0), (0, 0)) for sy in (-1, 1)] +
       [((REAR - 0.88, sy * 0.85, 1.42), (0.04, 0.75, 0.04), (0, 0)) for sy in (-1, 1)] +
       [((PLX, sy * 1.22, 1.42), (0.9, 0.04, 0.04), (0, 0)) for sy in (-1, 1)], parent=LC)
pboxes("S_PlatRoof", roofM, [((PLX - 0.05, 0, 3.0), (1.0, 2.5, 0.12), (0, 0))], parent=LC)
pboxes("S_Coupler", iron, [(((FRONT + P1X - 0.45) / 2, 0, 0.75), (FRONT - P1X + 0.45, 0.22, 0.16), (0, 0))], parent=LC)   # stays with the last car
PIN = mk("S_Pin", cyl(0.04, 0.04, 0.4, 8), brass, (FRONT + 0.25, 0, 0.95), parent=LC)
for t, z in ((0, 0.95), (4.95, 0.95), (5.1, 1.35), (END_T, 1.35)): key(PIN, "location", F(t), z, 2)
interp(PIN, "LINEAR")
doorM = newM("S_DoorGlow", (1.0, 0.72, 0.42), emit=4.0)
DW = 0.425
pboxes("S_Door", doorM, [((REAR - 0.005, -(DW + DY) / 2, 1.45), (0.02, DW - DY, 1.9), (0, 0)), ((REAR - 0.005, (DW + DY) / 2, 1.45), (0.02, DW - DY, 1.9), (0, 0)),
                         ((REAR - 0.005, 0, (0.5 + DZ0) / 2), (0.02, 2 * DY, DZ0 - 0.5), (0, 0)), ((REAR - 0.005, 0, (DZ1 + 2.4) / 2), (0.02, 2 * DY, 2.4 - DZ1), (0, 0))], parent=LC)
pboxes("S_DoorFrame", wood, [((REAR - 0.02, sy * 0.48, 1.45), (0.05, 0.1, 2.0), (0, 0)) for sy in (-1, 1)] + [((REAR - 0.02, 0, 2.45), (0.05, 1.05, 0.1), (0, 0))], parent=LC)
DOORL = light("S_DoorL", "POINT", 60, (1.0, 0.7, 0.4), (REAR - 0.5, 0, 1.6), LC)
INL = light("S_CarInside", "POINT", 3, (1.0, 0.55, 0.3), (XL + 1.5, -0.4, 2.3), LC)  # the ember inside the dark car (frame 0 / the loop)
LCIN = light("S_LCInLamp", "POINT", 40, (1.0, 0.65, 0.35), (XL - 1.0, 0.0, 2.4), LC) # the car's own lamp (lit after the first step)
lampM = newM("S_Bulb", (1.0, 0.7, 0.35), emit=7.0)
LPV = empty("S_LampPiv", (PLX - 0.2, 0.0, 2.95), LC)
mk("S_LampCord", cyl(0.008, 0.008, 0.35, 6), iron, (0, 0, -0.17), parent=LPV)
mk("S_LampShade", cyl(0.06, 0.15, 0.12, 14), brass, (0, 0, -0.4), parent=LPV)
mk("S_BulbO", sph(0.05, 10, 6), lampM, (0, 0, -0.48), parent=LPV, smooth=True)
LAMPL = light("S_LampL", "POINT", 45, (1.0, 0.7, 0.4), (0, 0, -0.6), LPV)
for f in range(1, END + 1):
    t = (f - 1) / FPS; a = 0.0
    for s in STEPS:
        if 0 <= t - s < 3.0: a += 0.25 * math.exp(-(t - s) * 1.6) * math.sin((t - s) * 7.0)
    if 9.4 <= t < FINAL: a += 0.06 * math.sin((t - 9.4) * 2.2)                       # the loose lamp keeps swinging (and blinking)
    key(LPV, "rotation_euler", f, a, 1)
lin(LPV)
TRAINL = light("S_TrainGlow", "POINT", 600, (1.0, 0.65, 0.35), (-12.0, -2.0, 2.0), TR)
TRAINL2 = light("S_TrainGlow2", "POINT", 300, (1.0, 0.65, 0.35), (-19.0, 2.5, 2.0), TR)
XD = TX + REAR                                                                      # the last car's door (world x) = 11.0
ZW = CZ + (DZ0 + DZ1) / 2 + 0.03                                                    # door window height (world z)

# ---------------- footprints + snow puffs (one per step) ----------------
fpM = newM("S_FootPrint", (0.01, 0.015, 0.04), rough=1.0)
puffM = newM("S_Puff", (0.8, 0.85, 0.95), emit=0.2, rough=0.9)
def snow_z(y):
    y = abs(y)
    if y < BW: return CZ + 0.012
    if y > 7.0: return 0.006
    return CZ * (7.0 - y) / (7.0 - BW) + 0.02
def footprint(i, pos, yaw_deg, t_on, size=1.0, z=None):
    z = snow_z(pos[1]) if z is None else z
    bm = bmesh.new()
    g = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=6, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(1.1, 1.9, 0.05), verts=g)
    for tx in (-0.45, 0.0, 0.45):
        g = bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=5, radius=1.0)["verts"]; bmesh.ops.scale(bm, vec=(0.26, 0.36, 0.05), verts=g)
        bmesh.ops.translate(bm, vec=(tx * 1.3, 2.15, 0), verts=g)
    o = mk("S_Foot%d" % i, bm, fpM, (pos[0], pos[1], z), (0, 0, math.radians(yaw_deg + 180)), smooth=True)
    for t, s in ((0, 0.001), (t_on - 0.01, 0.001), (t_on, size), (END_T, size)):
        key(o, "scale", F(t), Vector((s, s, s)))
    interp(o, "CONSTANT")
    for k in range(9):
        a = k / 9 * 2 * math.pi + rr.uniform(-0.3, 0.3); r0 = rr.uniform(1.4, 2.2) * size; hz = rr.uniform(0.8, 1.8) * size
        c = mk("S_Puff%d_%d" % (i, k), sph(rr.uniform(0.18, 0.35) * size, 8, 5), puffM, (pos[0], pos[1], z), smooth=True)
        p0 = Vector((pos[0] + math.cos(a) * 0.6, pos[1] + math.sin(a) * 0.6, z + 0.1)); p1 = Vector((pos[0] + math.cos(a) * r0, pos[1] + math.sin(a) * r0, z + hz))
        p2 = Vector((pos[0] + math.cos(a) * r0 * 1.3, pos[1] + math.sin(a) * r0 * 1.3, z + 0.2))
        for t, p, s in ((0, p0, 0.001), (t_on - 0.01, p0, 0.001), (t_on, p0, 1.0), (t_on + 0.3, p1, 1.2), (t_on + 0.9, p2, 0.6), (t_on + 1.2, p2, 0.001), (END_T, p0, 0.001)):
            key(c, "location", F(t), p); key(c, "scale", F(t), Vector((s, s, s)))
        lin(c)
    return o

# ---------------- sky / moon ----------------
EL = math.radians(32.0); AZ = math.radians(100)
moonM = newM("S_Moon", (0.95, 0.95, 0.9), emit=6)
MD = mk("S_Moon", cyl(30, 30, 0.2, 48), moonM, (0, 0, 0), (math.pi / 2, 0, math.pi / 2 + AZ))
MD.location = Vector((900 * math.cos(AZ), 900 * math.sin(AZ), 900 * math.tan(EL)))
w = sc.world; BG = w.node_tree.nodes["Background"].inputs[0]; BG.default_value = (0.13, 0.15, 0.31, 1)
BGS = w.node_tree.nodes["Background"].inputs[1]
MK = O["MoonKey"]; MK.data.energy = 3.4; MK.data.color = (0.78, 0.84, 1.0)
MK.rotation_euler = Euler((0, EL - math.pi / 2, AZ + math.pi), "XYZ")
try: MK.data.use_shadow = True; MK.data.angle = math.radians(0.6)
except Exception: pass

# ---------------- ROOK: inside the last car (0-2.2, the eye behind him), then on car 2's rear platform (pulls the pin, rides away) ----------------
O["Rook"].parent = None
R = O["Rook"]
def rpos(t):
    if t < 2.2: return Vector((TX + REAR + 1.5, -0.45, CZ + 0.5))
    return Vector((front_x(t) + P1X, 0.0, CZ + 0.45))
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = rpos(t).copy()
    for s in STEPS:
        if 0 <= t - s < 0.12 and t < DEPART: p.z += 0.05
    key(R, "location", f, p)
interp(R, "LINEAR")
# yaw: 90 faces +x (the camera inside the car), 270 faces -x (the last car / the giant), 360 faces -y (the end close-ups)
RZ = [(0, 90), (2.15, 90), (2.2, 270), (16.2, 270), (16.4, 360), (18.3, 360), (18.5, 390), (END_T, 390)]
for t, a in RZ: key(R, "rotation_euler", F(t), math.radians(a), 2)
interp(R, "CONSTANT")
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None
FILL = O["Fill"]
for t in range(0, 25):
    tt_ = min(float(t), END_T); p = rpos(tt_) + Vector((1.2, -1.4, 1.7))
    key(FILL, "location", F(tt_), p)
key(FILL, "location", F(2.15), rpos(2.15) + Vector((1.2, -1.4, 1.7))); key(FILL, "location", F(2.2), rpos(2.2) + Vector((1.2, -1.4, 1.7)))
lin(FILL)
HY = [(0, 0), (0.55, 0), (0.7, -35), (1.9, -35), (2.05, 0), (10.2, 0), (10.35, 28), (11.6, 28), (11.75, 0),
      (16.4, -18), (18.2, -18), (18.35, 0), (20.35, 0), (20.5, -85), (21.7, -85), (21.85, 0), (END_T, 0)]
HPt = [(0, -4), (2.2, -4), (2.35, -24), (4.0, -24), (4.15, -10), (6.6, -10), (6.75, -26), (7.6, -26), (7.7, -4),
       (16.2, -4), (16.4, -4), (18.4, -4), (18.55, -28), (20.3, -28), (20.45, -6), (21.85, -6), (END_T, -4)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
TICKS = [19.80, 19.92, 20.04]                                                       # HONEST KEY (same as Films 48-52)
def key_rot(t):
    spin = min(1.0, max(0.0, (t - 19.75) / 0.40))
    return -0.5 * t - 4 * math.pi * spin - 0.35 * sum(1 for s in TICKS if t >= s)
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
def pull(sd): return W0[sd][0] + Vector((0, 0.1, -0.08)), Vector(W0[sd][1]) + Vector((math.radians(-50), 0, 0))
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    if sd < 0:
        wkey(sd, 2.7, rest(sd)); wkey(sd, 2.9, flick(sd)); wkey(sd, 3.6, flick(sd)); wkey(sd, 3.75, rest(sd))       # "Everyone, front car." (waves them on)
        wkey(sd, 4.7, rest(sd)); wkey(sd, 4.85, pull(sd)); wkey(sd, 5.05, flick(sd)); wkey(sd, 5.4, rest(sd))       # pulls the pin
        wkey(sd, 20.2, rest(sd)); wkey(sd, 20.32, clamp(sd)); wkey(sd, 21.75, clamp(sd)); wkey(sd, 21.9, rest(sd))   # one wing CLAMPS the key
    else:
        wkey(sd, 7.6, rest(sd)); wkey(sd, 7.8, tuck(sd)); wkey(sd, 9.2, tuck(sd)); wkey(sd, 9.35, rest(sd))
        wkey(sd, 18.4, rest(sd)); wkey(sd, 18.55, tuck(sd)); wkey(sd, 20.2, tuck(sd)); wkey(sd, 20.35, rest(sd))
    wkey(sd, END_T, rest(sd))
interp(WR, "BEZIER"); interp(WL_, "BEZIER")
FT = O["R_Foot1"]; FT0 = FT.rotation_euler[0]                                        # hmph foot kick
for t, a in ((0, 0), (18.9, 0), (19.02, -35), (19.2, 0), (END_T, 0)): key(FT, "rotation_euler", F(t), FT0 + math.radians(a), 0)

# ---------------- the Hush (approved model; only place / lean / yaw / pupils / finger animated) ----------------
H = O["Hush"]; HS = 1.6; H.scale = (HS, HS, HS)
for c in list(H.constraints): H.constraints.remove(c)
MASKL = Vector((0, -0.95, 9.0)) * HS
PUPL = Vector((-0.42, -1.3, 9.25)) * HS
def yaw_to(src, dst):
    v = dst - src; return math.degrees(math.atan2(v.x, -v.y))
def fwd(yaw): a = math.radians(yaw); return Vector((math.sin(a), -math.cos(a), 0))
def rot(lean, yaw): return Euler((math.radians(lean), 0, math.radians(yaw)), "XYZ").to_matrix()
def base_for(target, local, lean, yaw): return Vector(target) - rot(lean, yaw) @ local
def mask_at(target, lean, look):                                                    # put its mask at target, facing `look`
    yaw = yaw_to(Vector((target[0], target[1], 0)), Vector((look[0], look[1], 0)))
    return base_for(target, MASKL, lean, yaw), lean, yaw
BDOOR = base_for((XD - 2.4, 0.0, ZW), PUPL, 16, 90)                                 # ONE EYE in the door window (frame 0 = the loop's last picture)
BDOOR1 = base_for((XD - 1.8, 0.0, ZW), PUPL, 16, 90)                                # step 1: landed at the door, closer
PW = lambda: Vector((TX + P1X, 0.0, CZ + 1.4))                                      # Rook on car 2's platform (before it leaves)
HK = [(0.0, BDOOR, 16, 90), (SS, BDOOR1, 16, 90)]
for t, tgt, lean, look in ((STEPS[1], (XD - 6.5, 3.4, 8.2), 18, (XD + 3.0, 0.0)),      # step 2: up behind the last car
                           (STEPS[2], (XD - 3.4, 2.6, 7.0), 28, (TX + P1X, 0.0)),      # step 3: leaning over it, finger at its mouth
                           (STEPS[3], (XD + 0.6, 2.0, 6.4), 34, (TX + P1X, 0.0)),      # step 4: over the roof, toward Rook
                           (STEPD, (XD + 3.6, 1.4, 6.0), 38, (TX + P1X, 0.0)),         # step 5 (in the black): right over the coupling
                           (STEPS[5], (XD - 2.6, 1.8, 5.6), 30, (XD - 0.4, 0.0))):     # step 6: turns back to the BLINKING lamp of the left car
    b, ln, yw = mask_at(tgt, lean, look); HK.append((t, b, ln, yw))
HK.append((STEPS[6], BDOOR, 16, 90))                                                # step 7: its face slams the empty car's door window (= frame 0)
def hstate(t):
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    key(H, "location", f, k[1].copy()); key(H, "rotation_euler", f, Euler((math.radians(k[2]), 0, math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
FOOTS = [footprint(0, (XD - 4.6, 1.0), 90, SS, size=1.0, z=CZ + 0.07)]
for i, (t, base, lean, yaw) in enumerate(HK[2:7]):
    p = base + fwd(yaw) * 2.9
    FOOTS.append(footprint(i + 1, (p.x, p.y), yaw, t, size=1.0))
FOOTS.append(footprint(6, (XD - 4.0, -1.0), 90, STEPS[6], size=1.1, z=CZ + 0.07))
for n_ in ("H_Finger", "H_Hand"):                                                   # finger at its mouth from step 3 on (shh)
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, 0.0), (SS, 0.0), (SS + 0.01, -1.3), (STEPS[2] - 0.01, -1.3), (STEPS[2], 0.0), (END_T, 0.0)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
EYEK = [(0.0, 1.3, 1.25), (SS, 1.35, 1.3), (STEPS[1], 1.2, 1.1), (STEPS[2], 0.5, 1.05), (STEPS[3], 1.0, 1.0), (STEPD, 1.3, 1.3),
        (STEPS[5], 1.0, 1.0), (STEPS[6], 1.3, 1.25), (END_T, 1.3, 1.25)]
for n_ in ("H_Pupil-1", "H_Pupil1"):
    o = O[n_]; s0 = o.scale.copy()
    for t, sz, sx in EYEK:
        key(o, "scale", F(t), Vector((s0.x * sx, s0.y, s0.z * sz)))
    interp(o, "CONSTANT")
def track(lt, tgt="H_Mask"):
    c = lt.constraints.new("TRACK_TO"); c.target = O[tgt]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    c = lt.constraints.new("COPY_LOCATION"); c.target = O[tgt]; c.use_offset = True
mask_spot = light("T_MaskLight", "SPOT", 260, (1.0, 0.75, 0.45), (0, 0, 0)); mask_spot.data.spot_size = math.radians(30); track(mask_spot)
rim = light("T_HushRim", "SPOT", 1900, (0.55, 0.7, 1.0), (0, 0, 0)); rim.data.spot_size = math.radians(40); track(rim)
moonF = light("T_MoonFace", "SPOT", 550, (0.7, 0.82, 1.0), (0, 0, 0)); moonF.data.spot_size = math.radians(30); track(moonF)
warmF = light("T_WarmFace", "SPOT", 600, (1.0, 0.55, 0.25), (0, 0, 0)); warmF.data.spot_size = math.radians(30); track(warmF)
faceX = light("T_FaceX", "SPOT", 900, (1.0, 0.7, 0.45), (0, 0, 0)); faceX.data.spot_size = math.radians(35); track(faceX)
for lt, a in ((mask_spot, (-1.0, -8.5, -3.0)), (rim, (-5.0, 9.0, 8.0)), (moonF, (-4.0, -3.0, 3.0)), (warmF, (4.0, -5.0, -2.0)), (faceX, (7.0, 1.0, -1.0))):
    lt.location = Vector(a)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))

# LANTERNFOLD egg (new place): on the frozen lake's edge, on a snow rock beside the line (shots 3, 7)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    pboxes("S_EggRock", rockM, [((XD + 4.0, 6.2, 0.25), (1.2, 1.0, 0.5), (0, 0.4))])
    EGG = add_lantern_egg(sc, (XD + 4.0, 6.2, 0.55), size=0.3)
except Exception as e:
    print("egg failed", e)

# ---------------- lights ----------------
litT = lambda t: 1.0 if train_f(t) > 0.5 else 0.0
litL = lambda t: 1.0 if lc_f(t) > 0.5 else 0.0
keyE(mask_spot, ksF(260, hush_f), "CONSTANT"); keyE(rim, ksF(1900, lambda t: hush_f(t) * (0.3 if sting(t) else 1.0)), "CONSTANT")
keyE(moonF, ksF(550, hush_f), "CONSTANT")
keyE(warmF, ksF(600, lambda t: max(litT(t), litL(t)) * (1.0 if hush_f(t) > 0 else 0.0)), "CONSTANT")
keyE(faceX, ksF(900, lambda t: 0.35 if sting(t) or (STEPS[6] <= t < FINAL) else (1.0 if (RELIT <= t and hush_f(t) > 0) else 0.0)), "CONSTANT")
keyE(LAMPL, ksF(45, lc_f), "CONSTANT"); keyE(DOORL, ksF(60, lc_f), "CONSTANT"); keyE(LCIN, ksF(40, lc_f), "CONSTANT")
keyE(INL, ksF(3, lambda t: 1.0 if sting(t) else 0.0), "CONSTANT")
lq = lampM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(lq, lampM.node_tree, ksF(7.0, lc_f), "CONSTANT")
dq = doorM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(dq, doorM.node_tree, ksF(4.0, lc_f), "CONSTANT")
lw = lcwinM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(lw, lcwinM.node_tree, ksF(5.0, lambda t: 0.06 if sting(t) else lc_f(t)), "CONSTANT")
keyE(TRAINL, ksF(600, train_f), "CONSTANT"); keyE(TRAINL2, ksF(300, train_f), "CONSTANT")
wq = winM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(wq, winM.node_tree, ksF(5.0, train_f), "CONSTANT")
hq = headM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(hq, headM.node_tree, ksF(12.0, train_f), "CONSTANT")
keyE(HEAD, ksF(3000, train_f), "CONSTANT")
keyE(FILL, ksF(30, lambda t: 0.0 if sting(t) else max(max(train_f(t), lc_f(t)), 0.5 * world_f(t))), "CONSTANT")
keyE(MK, ksF(3.4, world_f), "CONSTANT")
keyval(BGS, w.node_tree, ksF(1.0, world_f), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, ksF(6, lambda t: 1.0 if world_f(t) > 0 else 0.0), "CONSTANT")
pq_ = puffM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(pq_, puffM.node_tree, ksF(0.2, world_f), "CONSTANT")
iq = iceM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(iq, iceM.node_tree, ksF(0.25, world_f), "CONSTANT")
cq = crackM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(cq, crackM.node_tree, ksF(0.6, world_f), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, ksF(lo.data.energy, world_f), "CONSTANT")
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]    # his signal lamp: 96 = 1.6, 60 = 1.0, 0 dark, 21 = 0.35
def eye_f(t):
    if sting(t): return 21
    if in_bl(t, BLINKS) or DARK0 <= t < DARK1: return 0
    if DARK1 <= t < RELIT: return 21
    if t >= 16.4: return 60
    return 96
SE = [(t, eye_f(t)) for t, _ in ksF(1, lc_f)]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
def green_f(t):
    if sting(t): return 18
    if DARK0 <= t < DARK1: return 16 if t >= STEPD else 0.0
    if hush_f(t) == 0.0: return 0.0
    if STEPS[6] <= t: return 18
    return 14
GR = [(t, green_f(t)) for t, _ in ksF(1, lc_f, (STEPD,))]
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

# ---------------- each step shakes the camera; the last car jolts; the rolling train rumbles ----------------
def shake(t, steps, amp):
    sh = 0.0
    for s in steps:
        if 0 <= t - s < 1.2:
            u = t - s; sh += amp * math.exp(-u * 9) * math.sin(u * 70)
    return sh
RIG = empty("Cam_Rig", (0, 0, 0))
LCR = empty("Cam_LCRig", (0, 0, 0), LC)
TRIG = empty("Cam_TrainRig", (0, 0, 0), TR)
for f in range(1, END + 1):
    t = (f - 1) / FPS
    key(RIG, "location", f, Vector((0, 0, shake(t, STEPS, 0.035))))
    key(LCR, "location", f, Vector((0, 0, shake(t, STEPS, 0.03))))
    sh = shake(t, [s for s in STEPS if s < DEPART], 0.03)
    if t > DEPART: sh += 0.004 * math.sin(t * 2 * math.pi / 0.13) * min(1.0, (t - DEPART) / 2.0)
    key(TRIG, "location", f, Vector((0, 0, sh)))
lin(RIG); lin(LCR); lin(TRIG)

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
def mask_w(i, dz=0.0):
    t, base, lean, yaw = HK[i]
    return base + rot(lean, yaw) @ MASKL + Vector((0, 0, dz))
PL = Vector((P1X, 0.0, 0.45))
zl = (DZ0 + DZ1) / 2 + 0.03
C1 = cam("Cam_01", 0, (REAR + 1.9, 0.04, 1.74), (REAR, 0.0, zl), 24, LCR)           # inside the dark car: ONE EYE in the door window; 0.25 the step lands
cam("Cam_02", 0.55, (REAR + 3.0, 0.35, 1.6), (REAR + 1.0, -0.3, 1.45), 20, LCR)     # Rook, the eye in the window behind him: "It found our door last night."
cam("Cam_03", 2.2, (XD + 3.0, -16.0, 1.4), (XD - 0.5, 2.0, 5.6), 14)                 # wide low: the stopped train by the frozen lake, the giant behind the last car
cam("Cam_04", 3.9, (TX + P1X - 0.4, -6.2, 1.2), (TX + P1X - 3.2, 0.5, 4.3), 13)      # the coupling: Rook pulls the pin under the leaning giant
cam("Cam_05", 5.6, (TX + P1X + 1.3, -3.4, 0.95), tuple(Vector((TX + P1X, 0, 1.6)).lerp(mask_w(5), 0.6)), 12)               # SMALL YOU, GIANT ABOVE (step 4)
cam("Cam_06", DARK0, (-0.2, -0.72, -0.02), (-0.11, -0.2, 0.3), 30, HP)              # SIGNATURE EYE macro (black, step 5, embers) "...Don't move."
cam("Cam_07", RELIT, (XD + 8.0, -24.0, 7.0), (XD + 3.0, 2.0, 3.6), 17)              # wide high: the dark train rolls away, the lit last car stays with the giant
cam("Cam_08", 12.4, (TX + 17.0, -4.6, 1.8), (XD + 2.0, 0.5, 4.2), 26)               # ahead, looking back: the dark train coming, the giant far behind at the lit car
cam("Cam_09", 13.5, (REAR + 2.7, 0.35, 1.6), (REAR, 0.0, zl), 19, LCR)              # inside the EMPTY car: 14.6 its face slams the door window
cam("Cam_10", 16.4, tuple(PL + Vector((0.08, -0.95, 0.85))), tuple(PL + Vector((0, 0, 1.05))), 18, TRIG)     # Rook to us: "Seven steps. Did you get seven?"
cam("Cam_11", 18.3, tuple(PL + Vector((-1.45, -1.0, 1.05))), tuple(PL + Vector((0, 0.05, 0.85))), 26, TRIG)  # HONEST KEY
m = sc.timeline_markers.new("Cam_12", frame=F(FINAL)); m.camera = C1                 # LOOP: the same camera as frame 0
sc.camera = C1
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film48.blend"))
print("film48 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "egg", EGG is not None, "XD", XD,
      "masks", [tuple(round(v, 1) for v in mask_w(i)) for i in range(len(HK))], "bases z", [round(k[1].z, 1) for k in HK])
