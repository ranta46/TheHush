# LANTERNFOLD hidden easter egg for 3D films (decided 2026-12-07) - run INSIDE Blender, from build_scene.py:
#   src = <fetch film3d/lantern_egg.py with the GitHub API like the other repo files>;  exec(src, globals())
#   add_lantern_egg(sc, (x, y, z), size=0.35)     # size = height in metres; keep it small (fans should have to look)
# One tiny folded-paper lantern (8 pleats, warm glow) hidden somewhere NEW in every film: on a roof, a window sill, under
# the platform, in the loco cab... it must be on screen >= 1.5 s but never the subject. Write its place in film.json "egg".
# GPU safety: emission only (no light object, no volumetrics), 8 segments, ~60 faces.
import bpy, bmesh

def add_lantern_egg(sc, loc, size=0.35, name="LF_Egg"):
    old = bpy.data.objects.get(name)
    if old: bpy.data.objects.remove(old, do_unlink=True)
    def mat(n, col, emit):
        m = bpy.data.materials.get(n) or bpy.data.materials.new(n); m.use_nodes = True
        b = m.node_tree.nodes.get("Principled BSDF"); b.inputs["Base Color"].default_value = (*col, 1)
        b.inputs["Roughness"].default_value = 0.7
        b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit; return m
    paper, cap = mat("LF_Paper", (1.0, 0.62, 0.22), 3.0), mat("LF_Cap", (0.16, 0.12, 0.2), 0.0)
    h = size; bm = bmesh.new()
    # folded body: bottom cone (narrow -> wide) + top cone (wide -> narrow), 8 flat pleats (no smoothing = paper folds)
    bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.18 * h, radius2=0.30 * h, depth=0.36 * h,
                          matrix=__import__("mathutils").Matrix.Translation((0, 0, 0.26 * h)))
    bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.30 * h, radius2=0.18 * h, depth=0.36 * h,
                          matrix=__import__("mathutils").Matrix.Translation((0, 0, 0.62 * h)))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(paper)
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.location = loc
    for i, z in enumerate((0.04 * h, 0.84 * h)):
        b2 = bmesh.new(); bmesh.ops.create_cone(b2, cap_ends=True, segments=8, radius1=0.2 * h, radius2=0.2 * h, depth=0.08 * h)
        m2 = bpy.data.meshes.new(f"{name}_cap{i}"); b2.to_mesh(m2); b2.free(); m2.materials.append(cap)
        c = bpy.data.objects.new(f"{name}_cap{i}", m2); sc.collection.objects.link(c); c.parent = o; c.location = (0, 0, z)
    return o
