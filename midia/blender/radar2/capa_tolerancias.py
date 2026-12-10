# Capa 1200x630 da calculadora de tolerâncias ISO 286 (v2, geometria real em mm):
# ponta de eixo Ø28 com assento Ø25 k5, rolamento 6205 montado, arruela de trava MB5 e porca KM5 (rosca M25×1,5 pelo perfil ISO),
# rasgo e chaveta 8×7, e um calibrador tampão passa/não passa Ø25 H7 na bancada.
import os
DIR = globals().get('DIR', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
exec(open(os.path.join(DIR, 'pecas.py'), encoding='utf-8').read())
PASTA = globals().get('PASTA', DIR)
sc.render.resolution_x, sc.render.resolution_y = int(1200 * ESCALA), int(630 * ESCALA)
wd = bpy.data.worlds.new('fundo'); sc.world = wd; wd.use_nodes = True
wd.node_tree.nodes['Background'].inputs['Color'].default_value = (0.03, 0.045, 0.10, 1); wd.node_tree.nodes['Background'].inputs['Strength'].default_value = 1
sc.view_settings.exposure = 0.0
# bancada com grade (1 unidade = 10 mm)
m = bpy.data.materials.new('grade'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
b.inputs['Roughness'].default_value = 0.55
br = t.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.0
for c in ('Color1', 'Color2'): br.inputs[c].default_value = (0.01, 0.015, 0.05, 1)
br.inputs['Mortar'].default_value = (0.08, 0.12, 0.38, 1); br.inputs['Mortar Size'].default_value = 0.008; br.offset = 0
br.inputs['Brick Width'].default_value = 0.25; br.inputs['Row Height'].default_value = 0.25
tc = t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'], br.inputs['Vector']); t.links.new(br.outputs['Color'], b.inputs['Base Color'])
bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, 0)); bpy.context.object.data.materials.append(m)

M = dict(
    retif=mat('retificado', (0.78, 0.79, 0.81), 0.13, 1.0, ruido=300, bump=0.004),
    torn=mat('torneado', (0.74, 0.75, 0.78), 0.16, 1.0, ruido=200, bump=0.004),
    rol=mat('rolamento', (0.82, 0.83, 0.85), 0.08, 1.0),
    esfera=mat('esfera', (0.9, 0.9, 0.92), 0.03, 1.0),
    gaiola=mat('gaiola', (0.55, 0.56, 0.58), 0.35, 1.0, ruido=80, bump=0.01),
    oxid=mat('oxidado', (0.10, 0.10, 0.11), 0.26, 0.9, ruido=90, bump=0.01),
    chav=mat('chaveta', (0.40, 0.41, 0.43), 0.35, 1.0, ruido=60, bump=0.01),
    preto=mat('cabo', (0.02, 0.02, 0.025), 0.55, 0.0, ruido=400, bump=0.2),
    verde=mat('verde', (0.10, 0.65, 0.30), 0.35, 0.1),
    verm=mat('vermelho', (0.85, 0.12, 0.12), 0.35, 0.1),
)

def conjunto(objs, loc, rot, nome='conj'):
    e = bpy.data.objects.new(nome, None); link(e); e.location = loc; e.rotation_euler = rot; e.scale = (0.1, 0.1, 0.1)
    for o in objs:
        o.parent = e
        for md in o.modifiers:   # cortadores das booleanas vão junto, senão o corte sai no lugar errado
            if md.type == 'BOOLEAN' and md.object: md.object.parent = e
    return e

# ---------------- ponta de eixo (eixo Z local, mm) ----------------
ch = lambda r, z, c: [(r - c, z), (r, z + c)]
perfil = [(0, 3.4), (2.5, 0.0), (10.9, 0), (11.6, 0.7), (11.6, 21.0), (11.2, 21.3), (11.2, 21.8), (12.0, 22.0), (12.5, 22.5)] + arco(13.5, 38.4, 1.0, 180, 90, 6) + [(15.0, 39.4), (15.5, 39.9), (15.5, 47.5), (15.0, 48.0),
          (14.0, 48.0), (14.0, 139.0), (13.3, 139.7), (0, 139.7)]
eixo = torno('eixo', perfil, M['retif'])
# rasgo de chaveta 8 × 4 (DIN 6885, eixo Ø28), com pontas arredondadas
cort = []
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 14.0, 85)); cx = bpy.context.object; cx.scale = (8, 8, 32); cort.append(cx)
for zz in (69, 101):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=4, depth=8, location=(0, 14.0, zz), rotation=(math.radians(90), 0, 0)); cort.append(bpy.context.object)
for c in cort: c.location.y = 14.0 - 4 + 4  # fundo do rasgo a 4 mm da superfície
for c in cort: c.location.y = 10.0 + 4  # centro do cortador 4 mm acima do fundo (fundo em y = 10)
bpy.ops.object.select_all(action='DESELECT')
for c in cort: c.select_set(True)
bpy.context.view_layer.objects.active = cort[0]; bpy.ops.object.join(); rasgo = bpy.context.object
diferenca(eixo, rasgo)
# chaveta 8 × 7 × 36 assentada no rasgo (3 mm para fora)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 13.5, 85)); kk = bpy.context.object; kk.scale = (8, 7, 28)
ks = [kk]
for zz in (71, 99):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=4, depth=7, location=(0, 13.5, zz), rotation=(math.radians(90), 0, 0)); ks.append(bpy.context.object)
bpy.ops.object.select_all(action='DESELECT')
for c in ks: c.select_set(True)
bpy.context.view_layer.objects.active = ks[0]; bpy.ops.object.join(); chav = bpy.context.object; chav.data.materials.append(M['chav'])
bv = chav.modifiers.new('bv', 'BEVEL'); bv.width = 0.4; bv.segments = 2
# rosca M25 × 1,5 na ponta
fio, rm, rM = rosca('rosca_eixo', 25, 1.5, 0.0, 20.8, M['torn'])

# ---------------- rolamento 6205 (d 25, D 52, B 15) em z 23,2 a 38,2 ----------------
z0, B = 23.2, 15.0; zc = z0 + B / 2; Rp = 19.25; rb = 3.97
anel_i = [(12.5, z0 + 0.6), (13.1, z0), (15.2, z0), (15.8, z0 + 0.6), (15.8, zc - 2.31)] + \
         [(Rp - (rb + 0.15) * math.cos(math.radians(a)), zc + (rb + 0.15) * math.sin(math.radians(a))) for a in range(-34, 35, 4)] + \
         [(15.8, zc + 2.31), (15.8, z0 + B - 0.6), (15.2, z0 + B), (13.1, z0 + B), (12.5, z0 + B - 0.6), (12.5, z0 + 0.6)]
ri = torno('anel_int', anel_i, M['rol'])
anel_e = [(26.0, z0 + 0.6), (25.4, z0), (23.6, z0), (23.0, z0 + 0.6), (23.0, zc - 2.31)] + \
         [(Rp + (rb + 0.15) * math.cos(math.radians(a)), zc + (rb + 0.15) * math.sin(math.radians(a))) for a in range(-34, 35, 4)] + \
         [(23.0, zc + 2.31), (23.0, z0 + B - 0.6), (23.6, z0 + B), (25.4, z0 + B), (26.0, z0 + B - 0.6), (26.0, z0 + 0.6)]
re_ = torno('anel_ext', anel_e, M['rol'])
esferas = []
for k in range(9):
    a = 2 * math.pi * k / 9
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=rb, location=(Rp * math.cos(a), Rp * math.sin(a), zc))
    s = bpy.context.object; bpy.ops.object.shade_smooth(); s.data.materials.append(M['esfera']); esferas.append(s)
# gaiola estampada: duas meias-gaiolas onduladas, só a face visível
gai = torno('gaiola', [(17.6, zc - 3.3), (21.0, zc - 3.3), (21.0, zc - 2.9), (17.6, zc - 2.9), (17.6, zc - 3.3)], M['gaiola'])
gai2 = torno('gaiola2', [(17.6, zc + 2.9), (21.0, zc + 2.9), (21.0, zc + 3.3), (17.6, zc + 3.3), (17.6, zc + 2.9)], M['gaiola'])
rebites = []
for k in range(9):
    a = 2 * math.pi * (k + 0.5) / 9
    for zz in (zc - 3.5, zc + 3.5):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=0.6, location=(Rp * math.cos(a), Rp * math.sin(a), zz))
        r_ = bpy.context.object; bpy.ops.object.shade_smooth(); r_.data.materials.append(M['gaiola']); rebites.append(r_)

# ---------------- arruela de trava MB5 (z 21,9 a 23,1) ----------------
arr = torno('arruela', [(12.6, 21.9), (20.6, 21.9), (20.6, 23.1), (12.6, 23.1), (12.6, 21.9)], M['oxid'])
abas = []
for k in range(13):   # 13 entalhes entre as abas externas
    a = 2 * math.pi * (k + 0.5) / 13
    bpy.ops.mesh.primitive_cube_add(size=1, location=(20.6 * math.cos(a), 20.6 * math.sin(a), 22.5))
    rc = bpy.context.object; rc.scale = (6.0, 2.4, 3.0); rc.rotation_euler = (0, 0, a); diferenca(arr, rc)
# uma aba dobrada para dentro do rasgo da porca
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 19.6, 19.3)); ab = bpy.context.object; ab.scale = (3.0, 1.2, 6.0); ab.data.materials.append(M['oxid']); abas.append(ab)

# ---------------- porca KM5 (Ø38 × 7, 4 rasgos 5 × 2) em z 14,8 a 21,8 ----------------
zp0, zp1 = 14.8, 21.8
porca = torno('porca', [(12.5, zp0), (18.4, zp0), (19.0, zp0 + 0.6), (19.0, zp1 - 0.6), (18.4, zp1), (12.5, zp1), (12.5, zp0)], M['oxid'])
for k in range(4):
    a = math.pi / 2 + 2 * math.pi * k / 4
    bpy.ops.mesh.primitive_cube_add(size=1, location=(19.0 * math.cos(a), 19.0 * math.sin(a), (zp0 + zp1) / 2))
    rc = bpy.context.object; rc.scale = (4.0, 5.0, 9.0); rc.rotation_euler = (0, 0, a); diferenca(porca, rc)
fio_p, _, _ = rosca('rosca_porca', 25, 1.5, zp0, zp1, M['oxid'], interna=True)

pecas = [eixo, chav, fio, ri, re_, gai, gai2, arr, porca, fio_p] + esferas + rebites + abas
conj = conjunto(pecas, globals().get('EIXO_LOC', (0.3, 0.8, 2.96)), (0, math.radians(96.4), math.radians(globals().get('EIXO_ROT', -28))))

# ---------------- calibrador tampão Ø25 H7 (passa 25,000 / não passa 25,021) ----------------
cal = torno('calibrador', [(0, 0), (11.8, 0), (12.5, 0.7), (12.5, 24.0), (11.0, 25.0), (7.0, 26.0), (7.0, 28.0), (6.5, 28.5)] +
            [(6.5, 29 + i) for i in range(0, 1)] + [(6.5, 86.0), (7.0, 86.5), (7.0, 88.0), (11.0, 89.0), (12.5, 90.0),
            (12.5, 99.3), (11.8, 100.0), (0, 100.0)], M['retif'])
cabo = torno('cabo', [(0, 30.0), (8.0, 30.0), (8.6, 31.0), (8.6, 84.0), (8.0, 85.0), (0, 85.0)], M['preto'])
anv = torno('anel_v', [(12.55, 21.0), (12.7, 21.2), (12.7, 23.0), (12.55, 23.2), (12.55, 21.0)], M['verde'])
anr = torno('anel_r', [(12.55, 91.2), (12.7, 91.4), (12.7, 93.2), (12.55, 93.4), (12.55, 91.2)], M['verm'])
conjunto([cal, cabo, anv, anr], globals().get('CAL_LOC', (-1.6, -2.3, 1.25)), (0, math.radians(90), math.radians(globals().get('CAL_ROT', 8))), 'conj_cal')

# luzes de estúdio
bpy.ops.object.light_add(type='AREA', location=(0, -4, 5)); a = bpy.context.object; a.data.energy = 900; a.data.size = 5; a.rotation_euler = (math.radians(40), 0, 0)
bpy.ops.object.light_add(type='AREA', location=(4, 3, 3)); a = bpy.context.object; a.data.energy = 500; a.data.size = 3; a.data.color = (1, 0.6, 0.3); a.rotation_euler = (math.radians(-60), math.radians(50), 0)
bpy.ops.object.light_add(type='AREA', location=(-4, 2, 3.5)); a = bpy.context.object; a.data.energy = 450; a.data.size = 4; a.data.color = (0.45, 0.55, 1.0); a.rotation_euler = (math.radians(-50), math.radians(-40), 0)
bpy.ops.object.light_add(type='AREA', location=(14, -12, 13)); a = bpy.context.object; a.data.energy = 4000; a.data.size = 9
a.rotation_euler = (Vector((3.5, 0, 1.5)) - a.location).to_track_quat('-Z', 'Y').to_euler()
bpy.ops.object.light_add(type='AREA', location=(2, 8, 9)); a = bpy.context.object; a.data.energy = 2500; a.data.size = 4; a.data.color = (0.85, 0.9, 1.0)
a.rotation_euler = (Vector((4.5, 0, 2.5)) - a.location).to_track_quat('-Z', 'Y').to_euler()
cam = camera(globals().get('CAM_LOC', (2.6, -9.0, 4.2)), globals().get('CAM_ALVO', (0.9, 0.0, 1.2)), globals().get('LENTE', 50))
cam.data.shift_x = globals().get('SHIFT', -0.18)
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (Vector(cam.location) - Vector((1.2, 0.4, 1.5))).length; cam.data.dof.aperture_fstop = 5.6
render(PASTA, globals().get('NOME', 'capa-tolerancias-iso-286'))
