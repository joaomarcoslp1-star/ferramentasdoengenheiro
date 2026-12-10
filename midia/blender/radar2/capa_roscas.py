# Capa 1200x630 da calculadora de furo para macho e roscas (v2, geometria real em mm):
# bloco de aço cortado ao meio mostrando o furo roscado M12 × 1,75 com o perfil ISO, macho de 4 canais engrenado no furo,
# parafuso sextavado M12 e porca M12 com chanfros de 30° e roscas pelo perfil básico.
import os
DIR = globals().get('DIR', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
exec(open(os.path.join(DIR, 'pecas.py'), encoding='utf-8').read())
PASTA = globals().get('PASTA', DIR)
sc.render.resolution_x, sc.render.resolution_y = int(1200 * ESCALA), int(630 * ESCALA)
wd = bpy.data.worlds.new('fundo'); sc.world = wd; wd.use_nodes = True
wd.node_tree.nodes['Background'].inputs['Color'].default_value = (0.03, 0.045, 0.10, 1); wd.node_tree.nodes['Background'].inputs['Strength'].default_value = 1
sc.view_settings.exposure = 0.0
m = bpy.data.materials.new('grade'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
b.inputs['Roughness'].default_value = 0.55
br = t.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.0
for c in ('Color1', 'Color2'): br.inputs[c].default_value = (0.01, 0.015, 0.05, 1)
br.inputs['Mortar'].default_value = (0.08, 0.12, 0.38, 1); br.inputs['Mortar Size'].default_value = 0.008; br.offset = 0
br.inputs['Brick Width'].default_value = 0.25; br.inputs['Row Height'].default_value = 0.25
tc = t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'], br.inputs['Vector']); t.links.new(br.outputs['Color'], b.inputs['Base Color'])
bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, 0)); bpy.context.object.data.materials.append(m)

M = dict(
    bloco=mat('bloco', (0.58, 0.59, 0.62), 0.32, 1.0, ruido=60, bump=0.01),
    corte=mat('corte', (0.80, 0.81, 0.83), 0.14, 1.0, ruido=400, bump=0.003),
    hss=mat('hss', (0.42, 0.43, 0.46), 0.18, 1.0, ruido=200, bump=0.004),
    zinc=mat('zinco', (0.80, 0.77, 0.62), 0.22, 1.0, ruido=60, bump=0.006),
)

def conjunto(objs, loc, rot, nome='conj'):
    e = bpy.data.objects.new(nome, None); link(e); e.location = loc; e.rotation_euler = rot; e.scale = (0.1, 0.1, 0.1)
    for o in objs:
        o.parent = e
        for md in o.modifiers:   # cortadores das booleanas vão junto, senão o corte sai no lugar errado
            if md.type == 'BOOLEAN' and md.object: md.object.parent = e
    return e

def juntar(objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); return bpy.context.object

D, P = 12.0, 1.75
# ---------------- bloco cortado ao meio (material em y < 0), furo roscado M12 passante ----------------
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, -14, 18)); bl = bpy.context.object; bl.scale = (64, 28, 36)
bl.data.materials.append(M['bloco']); bl.data.materials.append(M['corte'])
furo = torno('cort_furo', [(0, -5), (6.0, -5), (6.0, 35.2), (6.8, 36.0), (8.0, 37.2), (0, 37.2)], M['bloco'])
diferenca(bl, furo)
# a face do corte (y = 0) com acabamento de usinagem
bv = bl.modifiers.new('bv', 'BEVEL'); bv.width = 0.6; bv.segments = 3; bv.limit_method = 'ANGLE'
fio_b, rm_b, rM_b = rosca('rosca_furo', D, P, 0.0, 36.0, M['bloco'], interna=True, meia=True, seg=128)
# tampas do perfil no plano do corte (θ = 0 e θ = π)
caps = []
for th, sx in ((0.0, 1), (math.pi, -1)):
    pts, rM = perfil_corte(D, P, 0.0, 36.0, th, interna=True)
    vs = [(sx * r, 0.0, z) for (r, z) in pts] + [(sx * rM, 0.0, 36.0), (sx * rM, 0.0, 0.0)]
    me = bpy.data.meshes.new('tampa'); me.from_pydata(vs, [], [list(range(len(vs)))]); me.update()
    o = bpy.data.objects.new('tampa', me); link(o); o.data.materials.append(M['corte']); caps.append(o)

# ---------------- macho M12 × 1,75, 4 canais, entrada cônica, engrenado no furo ----------------
zt0 = 12.0                       # ponta do macho dentro do furo
canais = [(math.radians(a), 0.30) for a in (45, 135, 225, 315)]
nuc = torno('macho', [(0, zt0 + 1.0), (3.6, zt0), (4.9, zt0 + 3.5), (4.9, zt0 + 30.0), (4.5, zt0 + 31.0), (4.5, zt0 + 33.0),
                      (4.5, zt0 + 56.0), (4.0, zt0 + 57.0), (0, zt0 + 57.0)], M['hss'])
for c, w in canais:
    cx, cy = 6.6 * math.cos(c), 6.6 * math.sin(c)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=3.0, depth=36, location=(cx, cy, zt0 + 14.0)); ccut = bpy.context.object
    diferenca(nuc, ccut)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, zt0 + 62.0)); qd = bpy.context.object; qd.scale = (7.0, 7.0, 10.0); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); qd.data.materials.append(M['hss'])
bvq = qd.modifiers.new('bv', 'BEVEL'); bvq.width = 0.5; bvq.segments = 2
fio_m, _, _ = rosca('rosca_macho', D, P, zt0, zt0 + 30.0, M['hss'], seg=128, ponta=0.22, faixas=canais)

# ---------------- parafuso M12 × 50 sextavado (chave 18, cabeça 7,5) ----------------
def sextavado(nome, s, h, z0, m, dupla=False):
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=s / (2 * math.cos(math.pi / 6)), depth=h, location=(0, 0, z0 + h / 2)); o = bpy.context.object
    o.name = nome; o.data.materials.append(m)
    e = s / (2 * math.cos(math.pi / 6)); c = (e - s / 2) + 0.4
    perf = [(0, z0), (s / 2 + 0.2, z0), (e + 0.5, z0 + c * math.tan(math.radians(30)) + 0.6)]
    perf += [(e + 0.5, z0 + h - (c * math.tan(math.radians(30)) + 0.6)), (s / 2 + 0.2, z0 + h)] if dupla else [(e + 0.5, z0 + h + 0.1)]
    perf += [(0, z0 + h + 0.1)] if not dupla else [(0, z0 + h)]
    lim = torno(nome + '_ch', perf, m)
    bo = o.modifiers.new('ch', 'BOOLEAN'); bo.object = lim; bo.operation = 'INTERSECT'; lim.hide_render = True; lim.hide_viewport = True
    return o
cab = sextavado('cabeca', 18.0, 7.5, 50.0, M['zinc'])
corpo = torno('parafuso', [(0, 0), (4.6, 0), (5.1, 0.6), (5.1, 30.0), (5.6, 31.5), (6.0, 33.0), (6.0, 49.6), (6.6, 50.0), (0, 50.0)], M['zinc'])
fio_p, _, _ = rosca('rosca_paraf', D, P, 0.0, 30.0, M['zinc'], seg=128)
# ---------------- porca M12 (chave 18, altura 10,8) ----------------
porca = sextavado('porca', 18.0, 10.8, 0.0, M['zinc'], dupla=True)
fp = torno('furo_porca', [(0, -2), (6.0, -2), (6.0, 13), (0, 13)], M['zinc']); diferenca(porca, fp)
fio_n, _, _ = rosca('rosca_porca', D, P, 0.0, 10.8, M['zinc'], interna=True, seg=128)

conjunto([bl, fio_b] + caps + [nuc, qd, fio_m], globals().get('BLOCO_LOC', (1.5, 1.0, 0.0)), (0, 0, math.radians(globals().get('BLOCO_ROT', 180))), 'conj_bloco')
conjunto([cab, corpo, fio_p], globals().get('PARAF_LOC', (0.0, -2.5, 0.9)), (0, math.radians(90), math.radians(globals().get('PARAF_ROT', 20))), 'conj_paraf')
conjunto([porca, fio_n], globals().get('PORCA_LOC', (4.0, -3.0, 0.0)), (0, 0, math.radians(15)), 'conj_porca')

# luzes de estúdio
bpy.ops.object.light_add(type='AREA', location=(1, -6, 6)); a = bpy.context.object; a.data.energy = 1400; a.data.size = 6; a.rotation_euler = (math.radians(40), 0, 0)
bpy.ops.object.light_add(type='AREA', location=(6, 3, 4)); a = bpy.context.object; a.data.energy = 900; a.data.size = 3; a.data.color = (1, 0.6, 0.3); a.rotation_euler = (math.radians(-60), math.radians(50), 0)
bpy.ops.object.light_add(type='AREA', location=(-5, 2, 5)); a = bpy.context.object; a.data.energy = 800; a.data.size = 4; a.data.color = (0.45, 0.55, 1.0); a.rotation_euler = (math.radians(-50), math.radians(-40), 0)
bpy.ops.object.light_add(type='AREA', location=(4, -10, 9)); a = bpy.context.object; a.data.energy = 2500; a.data.size = 8
a.rotation_euler = (Vector((1.5, 0, 2)) - a.location).to_track_quat('-Z', 'Y').to_euler()
cam = camera(globals().get('CAM_LOC', (5.0, -16.0, 7.5)), globals().get('CAM_ALVO', (1.6, 0.0, 2.6)), globals().get('LENTE', 50))
cam.data.shift_x = globals().get('SHIFT', -0.25)
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (Vector(cam.location) - Vector(globals().get('CAM_ALVO', (1.6, 0.0, 2.6)))).length; cam.data.dof.aperture_fstop = 8
render(PASTA, globals().get('NOME', 'capa-furo-macho-roscas'))
