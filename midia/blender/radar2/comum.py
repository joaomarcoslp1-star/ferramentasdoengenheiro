# Ferramentas do Engenheiro - base comum das cenas do Radar #2 (Blender 4.x/5.x)
# Cada cena faz: exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
import bpy, math, os, time, random
from mathutils import Vector, Matrix

MOTOR = globals().get('MOTOR', 'EEVEE')
ESCALA = globals().get('ESCALA', 1.0)
VERTICAL = globals().get('VERTICAL', False)
SPP = globals().get('SPP', 64)
T0 = time.time()

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.curves, bpy.data.lights, bpy.data.cameras, bpy.data.worlds):
    for b in list(coll):
        try: coll.remove(b)
        except Exception: pass
sc = bpy.context.scene
bpy.app.handlers.frame_change_pre.clear()
if MOTOR == 'EEVEE':
    eng = [e.identifier for e in sc.render.bl_rna.properties['engine'].enum_items]
    sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
    ee = sc.eevee; ee.taa_render_samples = SPP
    for nome in ('use_raytracing', 'use_gtao', 'use_shadows', 'use_volumetric_shadows', 'use_bloom'):
        if hasattr(ee, nome): setattr(ee, nome, True)
else:
    sc.render.engine = 'CYCLES'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.device = globals().get('DISPOSITIVO', 'CPU')
    sc.cycles.max_bounces = 6
W, H = (1080, 1920) if VERTICAL else (1920, 1080)
sc.render.resolution_x = int(W * ESCALA); sc.render.resolution_y = int(H * ESCALA); sc.render.fps = 30
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass

def ceu(elev_graus, azim_graus, forca=0.45, expo=-2.2, sol_energia=6.0, sol_cor=(1.0, 0.72, 0.48)):
    wd = bpy.data.worlds.new('ceu'); sc.world = wd; wd.use_nodes = True; nt = wd.node_tree; bg = nt.nodes['Background']
    elev, az = math.radians(elev_graus), math.radians(azim_graus)
    try:
        sky = nt.nodes.new('ShaderNodeTexSky')
        tipos = [e.identifier for e in sky.bl_rna.properties['sky_type'].enum_items]
        for t in ('MULTIPLE_SCATTERING', 'NISHITA', 'SINGLE_SCATTERING'):
            if t in tipos: sky.sky_type = t; break
        for nome, val in (('sun_elevation', elev), ('sun_rotation', az), ('altitude', 50.0), ('air_density', 1.2), ('dust_density', 2.5)):
            if hasattr(sky, nome): setattr(sky, nome, val)
        nt.links.new(sky.outputs['Color'], bg.inputs['Color'])
    except Exception as e:
        print('sem céu físico:', e); bg.inputs['Color'].default_value = (0.9, 0.55, 0.35, 1)
    bg.inputs['Strength'].default_value = forca; sc.view_settings.exposure = expo + (globals().get('AJUSTE_EEVEE', -0.9) if MOTOR == 'EEVEE' else 0)
    bpy.ops.object.light_add(type='SUN', location=(0, 0, 100)); s = bpy.context.object
    s.data.energy = sol_energia; s.data.color = sol_cor; s.data.angle = math.radians(0.8)
    s.rotation_euler = (math.pi / 2 - elev, 0, az + math.pi / 2)
    return s

def mat(nome, cor, rough=0.5, metal=0.0, ruido=None, bump=0.05, emis=None, es=0.0, alpha=1.0, transm=0.0):
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emis: b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = es
    if transm and 'Transmission Weight' in b.inputs: b.inputs['Transmission Weight'].default_value = transm
    if alpha < 1: b.inputs['Alpha'].default_value = alpha
    if ruido:
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = ruido; n.inputs['Detail'].default_value = 10
        cr = t.nodes.new('ShaderNodeMapRange'); cr.inputs['To Min'].default_value = rough * 0.75; cr.inputs['To Max'].default_value = min(1, rough * 1.3)
        t.links.new(n.outputs['Fac'], cr.inputs['Value']); t.links.new(cr.outputs['Result'], b.inputs['Roughness'])
        mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'
        mx.inputs['A'].default_value = (*cor, 1); mx.inputs['B'].default_value = (cor[0] * 0.7, cor[1] * 0.7, cor[2] * 0.68, 1)
        t.links.new(n.outputs['Fac'], mx.inputs['Factor']); t.links.new(mx.outputs['Result'], b.inputs['Base Color'])
        bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = bump
        t.links.new(n.outputs['Fac'], bu.inputs['Height']); t.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    return m

def agua(nome='agua', cor=(0.06, 0.09, 0.08), escala=0.08, onda=0.25):
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = 0.05; b.inputs['Metallic'].default_value = 0.0
    if 'Specular IOR Level' in b.inputs: b.inputs['Specular IOR Level'].default_value = 0.6
    n = t.nodes.new('ShaderNodeTexWave'); n.inputs['Scale'].default_value = escala; n.inputs['Distortion'].default_value = 6; n.inputs['Detail'].default_value = 8
    n2 = t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = escala * 30; n2.inputs['Detail'].default_value = 8
    tc = t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'], n.inputs['Vector']); t.links.new(tc.outputs['Object'], n2.inputs['Vector'])
    mm = t.nodes.new('ShaderNodeMath'); mm.operation = 'ADD'
    t.links.new(n.outputs['Fac'], mm.inputs[0]); t.links.new(n2.outputs['Fac'], mm.inputs[1])
    bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = onda
    if 'Distance' in bu.inputs: bu.inputs['Distance'].default_value = 4.0
    t.links.new(mm.outputs[0], bu.inputs['Height']); t.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    return m

def link(o):
    if o.name not in sc.collection.objects: sc.collection.objects.link(o)
    return o

def malha(nome, verts, faces, m, suave=True):
    me = bpy.data.meshes.new(nome); me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(nome, me); link(o); o.data.materials.append(m)
    if suave:
        for p in me.polygons: p.use_smooth = True
    return o

def caixa(tam, loc, m, rot=(0, 0, 0), nome='caixa', bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = nome
    o.scale = tam; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m)
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bevel; bv.segments = 2
    return o

def cil(p1, p2, r, m, v=16, nome='cil', liso=True):
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d.length, location=(p1 + p2) / 2)
    o = bpy.context.object; o.name = nome
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(m)
    if liso: bpy.ops.object.shade_smooth()
    return o

def tubo(pts, r, m, nome='tubo'):
    cv = bpy.data.curves.new(nome, 'CURVE'); cv.dimensions = '3D'; sp = cv.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts): sp.points[i].co = (*p, 1)
    cv.bevel_depth = r; cv.bevel_resolution = 4; cv.use_fill_caps = True
    o = bpy.data.objects.new(nome, cv); link(o); o.data.materials.append(m); return o

def camera(loc, alvo, lente):
    for o in [o for o in sc.objects if o.type == 'CAMERA']: bpy.data.objects.remove(o, do_unlink=True)
    cd = bpy.data.cameras.new('cam'); cd.lens = lente; cd.clip_end = 8000; cd.clip_start = 0.1
    c = bpy.data.objects.new('cam', cd); link(c); c.location = loc
    c.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.camera = c
    return c

def mira(c, loc, alvo):
    c.location = loc; c.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

def render(pasta, nome, anim=False):
    os.makedirs(pasta, exist_ok=True); sc.render.image_settings.file_format = 'PNG'
    if anim:
        sc.render.filepath = os.path.join(pasta, nome + '_'); bpy.ops.render.render(animation=True)
    else:
        sc.render.filepath = os.path.join(pasta, nome); bpy.ops.render.render(write_still=True)
    print('ok', nome, round(time.time() - T0), 's')
