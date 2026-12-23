# GLOAMRUN 3D Film 52 "The Tunnel" - NIGHT 1 of 2 (VERTICAL short, 23.5 s). FIRST FRAME = THE STEP LANDING + COUNT ITS STEPS (CANON blink rule)
# + SMALL YOU, GIANT ABOVE + SIGNATURE EYE + ROOK'S HONEST KEY (same 2 s as Films 48-51) + TWO NIGHTS sting (no loop). Run INSIDE Blender on hush_lookdev.blend.
# The last train is creeping into a tunnel through a snowy cliff; only the last car is still outside, with Rook on its lit back platform.
# Every time his clockwork eye blinks (he can't stop it) the Hush takes one step. Clever move (new): Rook doesn't race in the open - he squeezes the
# train into a tunnel too small for a giant ("Hold the bar. Ten more feet."). When his lamp is gone inside, it steps - its face slams the arch,
# too big to follow (7 steps). Out the far end, "Seven steps. Did you get seven?" -> HONEST KEY -> NIGHT 1 sting: the train stops, the lamp
# settles, and in the dark window of the last car's door ONE pale eye opens outside the glass + boom. "...Tomorrow. It knows our door."
import bpy, bmesh, math, random, os, urllib.request
from mathutils import Vector, Matrix, Euler
OUT = r"C:\Users\81803\TremenFilm\hush\film47"; os.makedirs(OUT, exist_ok=True)
sc = bpy.data.scenes["HUSH"]; bpy.context.window.scene = sc; O = bpy.data.objects
FPS = 24; END = 566; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = END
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
rr = random.Random(5252)

# ---------------- timing ----------------
END_T = (END - 1) / FPS                                                             # 23.54 s, no loop: NIGHT 1 ends on the cliffhanger sting
BLINKS = [(0.12, 0.27), (0.85, 1.00), (3.45, 3.60), (5.00, 5.15), (6.30, 6.45)]     # his eye blinks (he can't stop it); lit again = one STEP closer
DARK0, DARK1 = 7.0, 7.6                                                             # black; step 6 in the black at 7.3
STEPD = 7.3
RELIT = 9.2                                                                         # embers end, lamps up: the platform slides into the tunnel
STEP7 = 10.5                                                                        # his lamp is gone inside -> it steps: its face slams the arch, too big
GONE = 12.35                                                                        # it is not seen again until the sting
STING0 = 21.9                                                                       # the lamp settles, all dark
EYEOPEN = 22.5                                                                      # one pale eye opens in the dark door window (outside the glass)
STEPS = [b for a, b in BLINKS] + [STEPD, STEP7]                                     # 7 steps
EMB = 0.06
def base_f(t):                                                                      # warm lamps: 1 lit, 0 dark, EMB embers
    if t >= STING0: return 0.0
    for a, b in BLINKS:
        if a <= t < b: return 0.0
    if DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < RELIT: return EMB
    return 1.0
def world_f(t):
    if t >= STING0: return 0.6
    for a, b in BLINKS:
        if a <= t < b: return 0.0
    if DARK0 <= t < DARK1: return 0.0
    if DARK1 <= t < RELIT: return 0.15
    return 1.0
def hush_f(t):                                                                      # its face lights
    if t >= STING0: return 0.6 if t >= EYEOPEN else 0.0
    if t < BLINKS[1][1] or t >= GONE: return 0.0
    w = world_f(t)
    if w == 0.0: return 0.0
    if DARK1 <= t < RELIT: return 0.35
    return 1.0
EXTRA = (DARK0, DARK1, RELIT, STEP7, GONE, STING0, EYEOPEN, 9.4, 10.2, 12.4)
def ksF(e0, fn, extra=()):
    pts = sorted({0.0, END_T} | {a for a, b in BLINKS} | {b for a, b in BLINKS} | set(EXTRA) | set(extra))
    return [(t, e0 * fn(t)) for t in pts]
TX0 = 28.7                                                                          # train origin x at frame 0 (back platform at x 0..0.9; the rest is in the tunnel)
_X1 = TX0 + 0.2 * 10.3 + 0.06 * 10.3 ** 2; _V1 = 0.2 + 0.12 * 10.3
_X2 = _X1 + _V1 * 3.7 + 1.2 * 3.7 ** 2; _V2 = _V1 + 2.4 * 3.7
_X3 = _X2 + _V2 * 3.0; _X4 = _X3 + _V2 * 4.0 / 2
def front_x(t):                                                                     # creeps into the tunnel, races out, slows to a stop
    if t <= 10.3: return TX0 + 0.2 * t + 0.06 * t * t
    if t <= 14.0: u = t - 10.3; return _X1 + _V1 * u + 1.2 * u * u
    if t <= 17.0: return _X2 + _V2 * (t - 14.0)
    if t <= 21.0: w_ = t - 17.0; return _X3 + _V2 * w_ - _V2 / 8.0 * w_ * w_
    return _X4

# ---------------- the snowy line + the cliff with the tunnel (portal at x 7.7, exit at x 47.7) ----------------
CZ = 0.6; BW = 4.5; PX0, PX1 = 7.7, 47.7; TW = 2.2; TH = CZ + 4.2; CTOP = 24.0
O["Ground"].hide_render = True; O["Ground"].hide_viewport = True
snowM = newM("S_Snow", (0.62, 0.68, 0.82), rough=0.85)
pboxes("S_SnowPlane", snowM, [((30, 0, -0.05), (1400, 1400, 0.1), (0, 0))])
bankM = newM("S_Bank", (0.66, 0.71, 0.85), rough=0.9)
bm = bmesh.new()
for x0 in range(-60, 220, 20):
    g = bmesh.ops.create_cube(bm, size=1.0)["verts"]
    for v in g:
        v.co.x = x0 + (v.co.x + 0.5) * 20.0; v.co.z = (v.co.z + 0.5) * CZ; v.co.y = v.co.y * (2 * BW if v.co.z > 0.01 else 14.0)
mk("S_SnowBank", bm, bankM)
ballM = newM("S_Ballast", (0.12, 0.11, 0.11), rough=0.95)
pboxes("S_Ballast", ballM, [((80, 0, CZ + 0.02), (300, 2.6, 0.05), (0, 0))])
railM = newM("S_Rail", (0.25, 0.25, 0.28), rough=0.35, metal=0.8); sleepM = newM("S_Sleeper", (0.06, 0.035, 0.025), rough=0.9)
pboxes("S_Rails", railM, [((80, sy * 0.72, CZ + 0.1), (300, 0.07, 0.06), (0, 0)) for sy in (-1, 1)])
pboxes("S_Sleepers", sleepM, [((-60 + k * 0.9, 0, CZ + 0.06), (0.24, 2.1, 0.05), (0, 0)) for k in range(320)])
rockM = newM("S_Rock", (0.1, 0.1, 0.12), rough=0.9)
cliffM = newM("S_Cliff", (0.07, 0.075, 0.1), rough=0.95); capM = newM("S_CliffSnow", (0.55, 0.6, 0.75), rough=0.9)
CL = [((27.7, -(TW + 22.0) / 2 - 11.0 + 11.0 - 11.5, CTOP / 2), (40.0, 23.0, CTOP), (0, 0)),          # left of the tunnel (y -25.2..-2.2)
      ((27.7, (TW + 23.0) / 2 - 0.0 + 0.0, CTOP / 2), (40.0, 23.0, CTOP), (0, 0)),                     # right of the tunnel (y 2.2..25.2)
      ((27.7, 0, (TH + CTOP) / 2), (40.0, 2 * TW + 0.2, CTOP - TH), (0, 0))]                          # over the tunnel
CL[0] = ((27.7, -(TW + 11.5), CTOP / 2), (40.0, 23.0, CTOP), (0, 0)); CL[1] = ((27.7, TW + 11.5, CTOP / 2), (40.0, 23.0, CTOP), (0, 0))
CL += [((24.0, -27.0, 9.0), (34.0, 14.0, 18.0), (0, 0.25)), ((31.0, 26.0, 8.0), (36.0, 12.0, 16.0), (0, -0.2)),   # lower shoulders
       ((27.7, 0, CTOP + 4.0), (24.0, 30.0, 8.0), (0, 0.1))]                                          # a crag on top
pboxes("S_Cliff", cliffM, CL)
pboxes("S_CliffSnow", capM, [((27.7, 0, CTOP + 0.15), (40.6, 50.6, 0.3), (0, 0)), ((27.7, 0, CTOP + 8.1), (24.4, 30.4, 0.3), (0, 0.1)),
                              ((24.0, -27.0, 18.1), (34.4, 14.4, 0.3), (0, 0.25)), ((31.0, 26.0, 16.1), (36.4, 12.4, 0.3), (0, -0.2)),
                              ((PX0 - 0.6, 0, CTOP - 3.0), (1.4, 50.0, 0.25), (0, 0)), ((PX0 - 0.4, 0, CTOP - 11.0), (1.0, 50.0, 0.25), (0, 0))])   # snow ledges on the face
stoneM = newM("S_ArchStone", (0.2, 0.19, 0.2), rough=0.9)
ARCH = []
for xa, sx in ((PX0 - 0.2, 1), (PX1 + 0.2, -1)):                                     # stone portals at both ends
    ARCH += [((xa, -TW - 0.3, CZ + 2.3), (0.5, 0.6, 4.6), (0, 0)), ((xa, TW + 0.3, CZ + 2.3), (0.5, 0.6, 4.6), (0, 0)),
             ((xa, 0, TH + 0.35), (0.55, 2 * TW + 1.4, 0.7), (0, 0)), ((xa - sx * 0.05, 0, TH + 0.75), (0.6, 0.8, 0.5), (0, 0))]
pboxes("S_Arch", stoneM, ARCH)
icM = newM("S_Icicle", (0.75, 0.85, 1.0), emit=0.15, rough=0.2)
bm = bmesh.new()
for k in range(14):                                                                 # icicles under the front arch (scale)
    yk = -TW + 0.2 + k * (2 * TW - 0.4) / 13 + rr.uniform(-0.08, 0.08); L = rr.uniform(0.25, 0.8)
    g = bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=0.0, radius2=0.05, depth=L)["verts"]
    bmesh.ops.translate(bm, vec=(PX0 - 0.45, yk, TH - L / 2 + 0.02), verts=g)
mk("S_Icicles", bm, icM)
ROCKS = []
for k in range(40):
    x = rr.uniform(-40, 120); y = rr.choice((1, -1)) * rr.uniform(8.5, 45)
    if (-8 < x < 8 and 3 < y < 12) or (PX0 - 2 < x < PX1 + 2 and abs(y) < 27): continue
    s = rr.uniform(0.4, 1.6); ROCKS.append(((x, y, s * 0.2), (s * 1.3, s, s * 0.7), (rr.uniform(-0.2, 0.2), rr.uniform(0, 3))))
pboxes("S_Rocks", rockM, ROCKS)
poleM = newM("S_Pole", (0.12, 0.06, 0.03), rough=0.8)
PX = [x for x in range(-50, 200, 14) if not (PX0 - 1 < x < PX1 + 1)]
pboxes("S_Poles", poleM, [((x, -3.6, CZ + 2.4), (0.14, 0.14, 4.8), (0, 0)) for x in PX] + [((x, -3.6, CZ + 4.4), (0.08, 1.0, 0.08), (0, 0)) for x in PX])
pineM = newM("S_Pine", (0.02, 0.045, 0.035), rough=1); pineS = newM("S_PineSnow", (0.6, 0.66, 0.8), rough=0.9)
bm = bmesh.new(); bm2 = bmesh.new()
for k in range(170):
    x = rr.uniform(-120, 200); y = rr.choice((1, -1)) * rr.uniform(14, 140)
    if PX0 - 4 < x < PX1 + 4 and abs(y) < 30: continue
    h = rr.uniform(5, 12); zb = -0.4 - 0.05 * (abs(y) - 14)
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

# ---------------- the last train (engine + 3 cars); the last car has a real door window (for the NIGHT 1 sting) ----------------
TR = empty("S_Train", (front_x(0), 0, CZ))
for f in range(1, END + 1):
    TR.location[0] = front_x((f - 1) / FPS); TR.keyframe_insert("location", index=0, frame=f)
lin(TR)
carM = newM("S_CarBody", (0.08, 0.16, 0.3), rough=0.5, metal=0.2); roofM = newM("S_CarRoof", (0.5, 0.55, 0.65), rough=0.8)
engM = newM("S_Engine", (0.04, 0.05, 0.06), rough=0.4, metal=0.6)
winM = newM("S_CarWin", (1.0, 0.72, 0.4), emit=5.0)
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
for c in range(3):
    xc = -5.6 - 0.6 - 3.4 - c * 7.4
    if c < 2: CARS.append(((xc, 0, 1.6), (6.8, 2.6, 2.4), (0, 0)))
    CR.append(((xc, 0, 2.9), (6.9, 2.4, 0.3), (0, 0)))
    for k in range(7):
        for sy in (-1, 1): CW.append(((xc - 2.76 + k * 0.92, sy * 1.31, 1.9), (0.55, 0.02, 0.6), (0, 0)))
REAR = -27.8                                                                        # rear wall of the last car (local x)
XL = -24.4                                                                          # last car centre
DY, DZ0, DZ1 = 0.3, 1.35, 2.15                                                      # the door window hole (local y +-DY, z DZ0..DZ1)
LASTCAR = [((XL, 0, 0.45), (6.8, 2.6, 0.1), (0, 0)), ((XL, -1.25, 1.6), (6.8, 0.1, 2.4), (0, 0)), ((XL, 1.25, 1.6), (6.8, 0.1, 2.4), (0, 0)),
           ((-21.05, 0, 1.6), (0.1, 2.6, 2.4), (0, 0)), ((XL, 0, 2.78), (6.8, 2.6, 0.06), (0, 0)),
           ((REAR + 0.05, -(1.3 + DY) / 2, 1.6), (0.1, 1.3 - DY, 2.4), (0, 0)), ((REAR + 0.05, (1.3 + DY) / 2, 1.6), (0.1, 1.3 - DY, 2.4), (0, 0)),
           ((REAR + 0.05, 0, (0.4 + DZ0) / 2), (0.1, 2 * DY, DZ0 - 0.4), (0, 0)), ((REAR + 0.05, 0, (DZ1 + 2.8) / 2), (0.1, 2 * DY, 2.8 - DZ1), (0, 0))]
pboxes("S_Cars", carM, CARS + LASTCAR, parent=TR); pboxes("S_CarRoofs", roofM, CR, parent=TR); pboxes("S_CarWins", winM, CW, parent=TR)
pboxes("S_RoofSnow", snowM, [((-5.6 - 0.6 - 3.4 - c * 7.4, 0, 3.08), (6.6, 2.0, 0.08), (0, 0)) for c in range(3)], parent=TR)
pboxes("S_Seats", seatM, [((XL + dx, sy * 0.8, 0.75), (0.5, 0.8, 0.5), (0, 0)) for dx in (-2.0, -0.6, 0.8, 2.2) for sy in (-1, 1)] +
       [((XL + dx - 0.22, sy * 0.8, 1.15), (0.08, 0.8, 0.8), (0, 0)) for dx in (-2.0, -0.6, 0.8, 2.2) for sy in (-1, 1)], parent=TR)
pboxes("S_DoorWinFrame", wood, [((REAR + 0.11, sy * (DY + 0.03), (DZ0 + DZ1) / 2), (0.04, 0.06, DZ1 - DZ0 + 0.12), (0, 0)) for sy in (-1, 1)] +
       [((REAR + 0.11, 0, z), (0.04, 2 * DY + 0.12, 0.06), (0, 0)) for z in (DZ0 - 0.03, DZ1 + 0.03)], parent=TR)
PLX = REAR - 0.45
pboxes("S_Platform", wood, [((PLX, 0, 0.4), (0.9, 2.5, 0.1), (0, 0)), ((REAR - 1.05, 0, 0.2), (0.3, 1.0, 0.06), (0, 0))], parent=TR)
pboxes("S_PlatRail", iron, [((REAR - 0.88, sy * 1.2, 0.95), (0.04, 0.04, 1.0), (0, 0)) for sy in (-1, 1)] +
       [((REAR - 0.88, sy * 0.85, 1.42), (0.04, 0.75, 0.04), (0, 0)) for sy in (-1, 1)] +
       [((PLX, sy * 1.22, 1.42), (0.9, 0.04, 0.04), (0, 0)) for sy in (-1, 1)], parent=TR)
pboxes("S_PlatRoof", roofM, [((PLX - 0.05, 0, 3.0), (1.0, 2.5, 0.12), (0, 0))], parent=TR)
doorM = newM("S_DoorGlow", (1.0, 0.72, 0.42), emit=4.0)
DW = 0.425                                                                          # the glowing door panel, with the window left open
pboxes("S_Door", doorM, [((REAR - 0.005, -(DW + DY) / 2, 1.45), (0.02, DW - DY, 1.9), (0, 0)), ((REAR - 0.005, (DW + DY) / 2, 1.45), (0.02, DW - DY, 1.9), (0, 0)),
                         ((REAR - 0.005, 0, (0.5 + DZ0) / 2), (0.02, 2 * DY, DZ0 - 0.5), (0, 0)), ((REAR - 0.005, 0, (DZ1 + 2.4) / 2), (0.02, 2 * DY, 2.4 - DZ1), (0, 0))], parent=TR)
pboxes("S_DoorFrame", wood, [((REAR - 0.02, sy * 0.48, 1.45), (0.05, 0.1, 2.0), (0, 0)) for sy in (-1, 1)] + [((REAR - 0.02, 0, 2.45), (0.05, 1.05, 0.1), (0, 0))], parent=TR)
DOORL = light("S_DoorL", "POINT", 60, (1.0, 0.7, 0.4), (REAR - 0.5, 0, 1.6), TR)
INL = light("S_CarInside", "POINT", 3, (1.0, 0.55, 0.3), (XL + 1.5, -0.4, 2.3), TR)  # the sting: one ember inside the dark car
lampM = newM("S_Bulb", (1.0, 0.7, 0.35), emit=7.0)
LPV = empty("S_LampPiv", (PLX - 0.2, 0.0, 2.95), TR)
mk("S_LampCord", cyl(0.008, 0.008, 0.35, 6), iron, (0, 0, -0.17), parent=LPV)
mk("S_LampShade", cyl(0.06, 0.15, 0.12, 14), brass, (0, 0, -0.4), parent=LPV)
mk("S_BulbO", sph(0.05, 10, 6), lampM, (0, 0, -0.48), parent=LPV, smooth=True)
LAMPL = light("S_LampL", "POINT", 45, (1.0, 0.7, 0.4), (0, 0, -0.6), LPV)
for f in range(1, END + 1):
    t = (f - 1) / FPS; a = 0.0
    for s in STEPS + [EYEOPEN]:
        if 0 <= t - s < 3.0: a += 0.25 * math.exp(-(t - s) * 1.6) * math.sin((t - s) * 7.0)
    if 10.3 <= t < 21.0: a += 0.12 * math.sin((t - 10.3) * 3.0) * min(1.0, (t - 10.3), (21.0 - t))
    key(LPV, "rotation_euler", f, a, 1)
lin(LPV)
TRAINL = light("S_TrainGlow", "POINT", 600, (1.0, 0.65, 0.35), (-12.0, -2.0, 2.0), TR)
TRAINL2 = light("S_TrainGlow2", "POINT", 400, (1.0, 0.65, 0.35), (-20.0, 2.5, 2.0), TR)
PLW = lambda t: Vector((front_x(t) + PLX, 0.0, CZ + 0.45))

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

# ---------------- sky / moon (from the north, high: the cliff's shadow falls away from the line) ----------------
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

# ---------------- ROOK (on the back platform; inside the car, out of sight, for the sting) ----------------
O["Rook"].parent = None
R = O["Rook"]
sm = lambda u: u * u * (3 - 2 * u)
def rpos(t):
    if t >= STING0 - 0.05: return Vector((front_x(t) + XL + 2.6, -0.7, CZ + 0.5))
    return PLW(t)
for f in range(1, END + 1):
    t = (f - 1) / FPS; p = rpos(t).copy()
    for s in STEPS:
        if 0 <= t - s < 0.12: p.z += 0.05
    key(R, "location", f, p)
interp(R, "LINEAR")
# yaw: 180 faces +y (where it comes from), 270 faces -x (back at the tunnel mouth), 360 faces -y (the camera of the end shots)
RZ = [(0, 180), (9.3, 180), (9.45, 270), (14.3, 270), (14.45, 240), (16.2, 240), (16.4, 360), (18.3, 360), (18.5, 390), (END_T, 390)]
for t, a in RZ: key(R, "rotation_euler", F(t), math.radians(a), 2)
interp(R, "LINEAR")
HP = empty("R_HeadPivot", (0, -0.02, 0.98), R)
for n_ in ("R_Head", "R_Beak", "R_EyeL", "R_PupL", "R_EyeR", "R_Ring", "R_Hat", "R_Band", "R_Brim", "R_Badge"):
    o = O[n_]; o.parent = HP; o.location = o.location - Vector((0, -0.02, 0.98))
SIGL = light("T_SignalGlow", "POINT", 4, (1, 0.08, 0.04), (-0.11, -0.45, 1.04), R)
O["Fill"].parent = None
FILL = O["Fill"]
for t in range(0, 23):
    tt_ = float(t); p = rpos(tt_) + Vector((1.2, -1.4, 1.7))
    key(FILL, "location", F(tt_), p)
key(FILL, "location", END, rpos(END_T) + Vector((1.2, -1.4, 1.7)))
lin(FILL)
HY = [(0, 0), (1.0, 0), (1.15, -25), (2.8, -25), (2.95, 0), (3.1, 30), (3.95, 30), (4.1, 0), (10.9, 0), (11.05, 12), (12.2, 12), (12.35, 0),
      (16.4, -18), (18.2, -18), (18.35, 0), (20.35, 0), (20.5, -85), (21.7, -85), (21.85, 0), (END_T, 0)]
HPt = [(0, -4), (1.0, -4), (1.15, -22), (2.8, -22), (2.95, -6), (6.6, -6), (6.75, -26), (7.6, -26), (7.7, -4), (10.4, -4), (10.55, -24), (12.3, -24),
       (12.45, -6), (16.2, -6), (16.4, -4), (18.4, -4), (18.55, -28), (20.3, -28), (20.45, -6), (21.85, -6), (END_T, -4)]
for t, a in HY: key(HP, "rotation_euler", F(t), math.radians(a), 2)
for t, a in HPt: key(HP, "rotation_euler", F(t), math.radians(a), 0)
interp(HP, "BEZIER")
# HONEST KEY (same as Films 48-51): at 19.75-20.15 the key SPINS (two turns) with three FAST ticks 0.12 s apart + three tiny cap bobs
TICKS = [19.80, 19.92, 20.04]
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
def wkey(sd, t, lr):
    wg = WR if sd < 0 else WL_
    key(wg, "location", F(t), Vector(lr[0])); key(wg, "rotation_euler", F(t), Euler(tuple(lr[1]), "XYZ"))
for sd in (-1, 1):
    wkey(sd, 0, rest(sd))
    if sd < 0:
        wkey(sd, 3.1, rest(sd)); wkey(sd, 3.3, flick(sd)); wkey(sd, 3.9, flick(sd)); wkey(sd, 4.05, rest(sd))       # "Hold the bar." (waves them on)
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
PUPL = Vector((-0.42, -1.3, 9.25)) * HS                                             # its right-hand eye (the one in the door window)
def yaw_to(src, dst):
    v = dst - src; return math.degrees(math.atan2(v.x, -v.y))
def fwd(yaw): a = math.radians(yaw); return Vector((math.sin(a), -math.cos(a), 0))
def rot(lean, yaw): return Euler((math.radians(lean), 0, math.radians(yaw)), "XYZ").to_matrix()
def base_for(target, local, lean, yaw): return Vector(target) - rot(lean, yaw) @ local
EYE_P = lambda t: PLW(t) + Vector((0, 0, 1.05))
def stepkey(t, dx, y, lean):                                                        # beside the line, looking at Rook's lamp
    px = PLW(t).x; b = Vector((px + dx, y, 0.0)); return (t, b, lean, yaw_to(b, EYE_P(t)))
HK = [(0.0, Vector((-30.0, 60.0, -60.0)), 0, 0),
      stepkey(STEPS[1], -2.4, 9.8, 20),                                             # step 2: leaning over the last car
      stepkey(STEPS[2], -1.8, 9.0, 18),
      stepkey(STEPS[3], -1.4, 8.2, 22),
      stepkey(STEPS[4], -1.4, 7.4, 26),                                             # step 5: finger at its mouth
      stepkey(STEPD, -2.0, 6.6, 34)]                                                # step 6 in the black, right over him
B7 = base_for((PX0 - 1.6, 0.0, TH + 1.0), MASKL, 26, 90)                            # step 7: its face slams over the arch - too big to follow
HK.append((STEP7, B7, 26, 90))
HK.append((GONE, Vector((-30.0, 60.0, -60.0)), 0, 0))
XD = _X4 + REAR                                                                     # the stopped last car's door (world x)
B8 = base_for((XD - 3.2, 0.0, CZ + (DZ0 + DZ1) / 2 + 0.03), PUPL, 16, 90)         # the sting: one eye in the door window, outside the glass
HK.append((STING0, B8, 16, 90))
def hstate(t):
    cur = HK[0]
    for k in HK:
        if t + 1e-6 >= k[0]: cur = k
    return cur
for f in range(1, END + 1):
    t = (f - 1) / FPS; k = hstate(t)
    loc = k[1].copy() + (Vector((0, 0, -60.0)) if t < STEPS[1] else Vector((0, 0, 0)))
    key(H, "location", f, loc); key(H, "rotation_euler", f, Euler((math.radians(k[2]), 0, math.radians(k[3])), "XYZ"))
interp(H, "CONSTANT")
FOOT1 = (-2.2, 2.6)
FOOTS = [footprint(0, FOOT1, yaw_to(Vector((FOOT1[0], FOOT1[1], 0)), EYE_P(0)), STEPS[0], size=1.15)]
for i, (t, base, lean, yaw) in enumerate(HK[1:6]):
    p = base + fwd(yaw) * 2.9
    FOOTS.append(footprint(i + 1, (p.x, p.y), yaw, t, size=1.0))
FOOTS.append(footprint(6, (PX0 - 3.2, 0.9), 90, STEP7, size=1.1, z=CZ + 0.07))      # step 7: on the line at the tunnel mouth
for n_ in ("H_Finger", "H_Hand"):                                                   # finger at its mouth from step 5 on (shh)
    o = O[n_]; z0 = o.location.z
    for t, dz in ((0, -1.3), (STEPS[4] - 0.01, -1.3), (STEPS[4], 0.0), (END_T, 0.0)):
        key(o, "location", F(t), z0 + dz, 2)
    interp(o, "CONSTANT")
# eyes = beats inside the steps; the sting: shut until 22.5, then the eye OPENS
EYEK = [(0.0, 1.0, 1.0), (STEPS[1], 1.2, 1.1), (STEPS[2], 0.5, 1.05), (STEPS[3], 1.0, 1.0), (STEPS[4], 1.3, 1.3),
        (STEPD, 1.0, 1.0), (STEP7, 1.35, 1.25), (STING0, 0.04, 1.0), (EYEOPEN, 0.5, 1.15), (EYEOPEN + 0.12, 1.3, 1.25), (END_T, 1.3, 1.25)]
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
faceX = light("T_FaceX", "SPOT", 900, (1.0, 0.7, 0.45), (0, 0, 0)); faceX.data.spot_size = math.radians(35); track(faceX)   # from the tunnel / door side (+x)
for lt, a in ((mask_spot, (-1.0, -8.5, -3.0)), (rim, (5.0, 9.0, 8.0)), (moonF, (-4.0, -3.0, 3.0)), (warmF, (2.0, -5.0, -2.0)), (faceX, (7.0, 1.0, -1.0))):
    lt.location = Vector(a)
greenL = light("T_EyeGlow", "POINT", 160, (0.5, 1.0, 0.6), (0, -2.5, -0.5))
greenL.parent = O["H_Mask"]; greenL.location = Vector((0, -1.6, -0.2))
beam = light("T_Beam", "SPOT", 2000, (1.0, 0.1, 0.05), (0, 0, 0)); beam.data.spot_size = math.radians(9); beam.data.spot_blend = 0.4
beam.parent = HP; beam.location = (-0.11, -0.3, 0.06)
c = beam.constraints.new("TRACK_TO"); c.target = O["H_Mask"]; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"

# LANTERNFOLD egg (new place): on the snowy ledge of the stone arch over the tunnel mouth, left side (shots 1, 4, 8)
EGG = None
try:
    src = urllib.request.urlopen(urllib.request.Request("https://api.github.com/repos/ranta46/TheHush/contents/film3d/lantern_egg.py",
                                                        headers={"Accept": "application/vnd.github.raw"}), timeout=20).read().decode()
    exec(src, globals())
    EGG = add_lantern_egg(sc, (PX0 - 0.35, -TW - 0.15, TH + 0.7), size=0.3)
except Exception as e:
    print("egg failed", e)

# ---------------- lights ----------------
lit = lambda t: 1.0 if base_f(t) > 0.5 else 0.0
keyE(mask_spot, ksF(260, hush_f), "CONSTANT"); keyE(rim, ksF(1900, lambda t: hush_f(t) * (0.3 if t >= STING0 else 1.0)), "CONSTANT")
keyE(moonF, ksF(550, hush_f), "CONSTANT")
keyE(warmF, ksF(600, lambda t: lit(t) * (1.0 if hush_f(t) > 0 else 0.0)), "CONSTANT")
keyE(faceX, ksF(900, lambda t: (1.0 if (9.2 <= t < GONE and hush_f(t) > 0) else (0.35 if t >= EYEOPEN else 0.0))), "CONSTANT")
beam_on = lambda t: 1.0 if (lit(t) and hush_f(t) > 0 and (1.0 <= t < 2.9 or 4.4 <= t < 7.0)) else 0.0
keyE(beam, ksF(2000, beam_on, (2.9, 4.4)), "CONSTANT")
keyE(LAMPL, ksF(45, base_f), "CONSTANT"); keyE(DOORL, ksF(60, base_f), "CONSTANT")
keyE(INL, ksF(3, lambda t: 1.0 if t >= STING0 else 0.0), "CONSTANT")
lq = lampM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(lq, lampM.node_tree, ksF(7.0, base_f), "CONSTANT")
dq = doorM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(dq, doorM.node_tree, ksF(4.0, base_f), "CONSTANT")
trn = lambda t: 0.0 if t >= STING0 else (max(base_f(t), 0.3) if base_f(t) > 0 else (0.15 if world_f(t) > 0 else 0.05))
keyE(TRAINL, ksF(600, trn), "CONSTANT"); keyE(TRAINL2, ksF(400, trn), "CONSTANT")
wq = winM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(wq, winM.node_tree, ksF(5.0, lambda t: trn(t) if t < STING0 else 0.08), "CONSTANT")
keyE(HEAD, ksF(3000, lambda t: max(base_f(t), 0.2)), "CONSTANT")
keyE(FILL, ksF(30, lambda t: max(base_f(t), 0.5 * world_f(t)) if t < STING0 else 0.0), "CONSTANT")
keyE(MK, ksF(3.4, world_f), "CONSTANT")
keyval(BGS, w.node_tree, ksF(1.0, world_f), "CONSTANT")
me_ = moonM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(me_, moonM.node_tree, ksF(6, lambda t: 1.0 if world_f(t) > 0 else 0.0), "CONSTANT")
pq_ = puffM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(pq_, puffM.node_tree, ksF(0.2, world_f), "CONSTANT")
iq = icM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; keyval(iq, icM.node_tree, ksF(0.15, world_f), "CONSTANT")
for lo in [o for o in bpy.data.objects if o.type == "LIGHT" and not o.name.startswith(("T_", "S_")) and o.name not in ("Fill", "MoonKey")]:
    keyE(lo, ksF(lo.data.energy, world_f), "CONSTANT")
se = M("H_Signal").node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]    # his signal lamp: 96 = 1.6, 60 = 1.0, 0 dark, 21 = 0.35
def eye_f(t):
    if t >= STING0: return 21
    if base_f(t) == 0.0: return 0
    if DARK1 <= t < RELIT: return 21
    if t >= 16.4: return 60
    return 96
SE = [(t, eye_f(t)) for t, _ in ksF(1, base_f)]
keyE(SIGL, [(t, e / 15.0) for t, e in SE], "CONSTANT"); keyval(se, M("H_Signal").node_tree, SE, "CONSTANT")
def green_f(t):
    if t >= STING0: return 18 if t >= EYEOPEN else 0.0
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
    for s in STEPS + [EYEOPEN]:
        if 0 <= t - s < 1.2:
            u = t - s; sh += 0.035 * math.exp(-u * 9) * math.sin(u * 70)
    key(RIG, "location", f, Vector((0, 0, sh)))
lin(RIG)
TRIG = empty("Cam_TrainRig", (0, 0, 0), TR)
for f in range(1, END + 1):
    t = (f - 1) / FPS; sh = 0.0
    if 2.0 <= t < 21.0: sh += 0.004 * math.sin(t * 2 * math.pi / 0.11) * min(1.0, (front_x(t + 0.05) - front_x(t)) / 0.25)
    for s in (STEP7, EYEOPEN):
        if 0 <= t - s < 1.0: u = t - s; sh += 0.03 * math.exp(-u * 9) * math.sin(u * 70)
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
def mask_w(i, dz=0.0):
    t, base, lean, yaw = HK[i]
    return base + rot(lean, yaw) @ MASKL + Vector((0, 0, dz))
PL = Vector((PLX, 0.0, 0.45))
cam("Cam_01", 0, (-4.6, 7.2, 1.0), (1.0, 0.0, 2.2), 22)                              # Rook small on the lit platform, the train half in the tunnel; 0.27 FOOTPRINT
cam("Cam_02", STEPS[1], (-1.0, -4.6, 1.0), tuple(Vector((0.6, 0.0, 1.2)).lerp(mask_w(1), 0.55)), 15)   # step 2: the mask leans over the last car
cam("Cam_03", 2.9, tuple(PL + Vector((0.3, 2.2, 1.75))), tuple(PL + Vector((0, 0, 1.1))), 24, TRIG)   # Rook: "Hold the bar. Ten more feet."
cam("Cam_04", 4.2, (-16.0, -13.0, 2.6), (4.0, 5.0, 7.5), 16)                         # wide: the cliff, the tiny last car in the tunnel mouth, the giant in the snow
cam("Cam_05", 5.65, (0.6, -4.2, 1.3), (3.0, 6.0, 9.0), 13)                           # low beside the line: step 5, finger at its mouth
cam("Cam_06", 6.6, (3.6, -1.3, 1.05), tuple(mask_w(4)), 12)                          # SMALL YOU, GIANT ABOVE
cam("Cam_07", DARK1, (-0.3, -1.1, -0.02), (-0.11, -0.2, 0.3), 30, HP)              # SIGNATURE EYE macro (0.35) "...Don't move."
cam("Cam_08", 9.2, (1.5, -10.5, 2.2), (7.2, 1.5, 4.6), 15)                           # wide side: the platform slides into the tunnel under the frozen giant
cam("Cam_09", 10.2, tuple(PL + Vector((0.32, 0.6, 0.75))), tuple(PL + Vector((-12.0, -0.3, 2.6))), 16, TRIG)   # from the platform: its face slams the arch - too big
cam("Cam_10", 12.4, (66.0, -15.0, 3.2), (46.0, 0.0, 3.0), 18)                        # the far end: the train bursts out under the moon
cam("Cam_11", 14.6, tuple(PL + Vector((0.3, -0.75, 1.0))), tuple(PL + Vector((-14.0, 0.6, 1.6))), 18, TRIG)  # over his shoulder: the tunnel mouth gets small
cam("Cam_13", 16.4, tuple(PL + Vector((0.08, -0.95, 0.85))), tuple(PL + Vector((0, 0, 1.05))), 18, TRIG)     # Rook to us: "Seven steps. Did you get seven?"
cam("Cam_14", 18.3, tuple(PL + Vector((-1.45, -1.0, 1.05))), tuple(PL + Vector((0, 0.05, 0.85))), 26, TRIG)  # HONEST KEY: hmph, key spins, wing, glance
cam("Cam_15", STING0, (REAR + 1.9, 0.04, 1.74), (REAR, 0.0, (DZ0 + DZ1) / 2 + 0.03), 24, TRIG)              # NIGHT 1 sting: the dark door window - one eye opens
sc.camera = O["Cam_01"]
sc.render.resolution_x = 720; sc.render.resolution_y = 1280; sc.render.resolution_percentage = 100
sc.eevee.taa_render_samples = 24
try: sc.eevee.use_raytracing = False
except Exception: pass
sc.render.use_compositing = False; sc.render.use_sequencer = False
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGB"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "hush_film47.blend"))
print("film47 built", len(sc.collection.all_objects), "objects; markers", len(sc.timeline_markers), "egg", EGG is not None, "XD", round(XD, 2), "B7", tuple(round(v, 2) for v in B7), "B8", tuple(round(v, 2) for v in B8))
