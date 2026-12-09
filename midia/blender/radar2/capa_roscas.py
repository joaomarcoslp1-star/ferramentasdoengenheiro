# Capa 1200x630 da calculadora de furo para macho e roscas: bloco de aço furado, macho entrando, parafuso e porca
import os
DIR = globals().get('DIR', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
PASTA = globals().get('PASTA', DIR)
sc.render.resolution_x, sc.render.resolution_y = int(1200 * ESCALA), int(630 * ESCALA)
wd = bpy.data.worlds.new('fundo'); sc.world = wd; wd.use_nodes = True
wd.node_tree.nodes['Background'].inputs['Color'].default_value = (0.006, 0.012, 0.04, 1); wd.node_tree.nodes['Background'].inputs['Strength'].default_value = 1
sc.view_settings.exposure = 0.0
# bancada azul-índigo escura com grade
m = bpy.data.materials.new('grade'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
b.inputs['Roughness'].default_value = 0.55
br = t.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.0
br.inputs['Color1'].default_value = (0.01, 0.015, 0.05, 1); br.inputs['Color2'].default_value = (0.01, 0.015, 0.05, 1)
br.inputs['Mortar'].default_value = (0.08, 0.12, 0.38, 1); br.inputs['Mortar Size'].default_value = 0.008; br.offset = 0; br.inputs['Brick Width'].default_value = 0.25; br.inputs['Row Height'].default_value = 0.25
tc = t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'], br.inputs['Vector'])
t.links.new(br.outputs['Color'], b.inputs['Base Color'])
bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, 0)); bpy.context.object.data.materials.append(m)
M = dict(
    aco=mat('aco', (0.62, 0.63, 0.66), 0.22, 1.0, ruido=60, bump=0.01),
    hss=mat('hss', (0.30, 0.31, 0.34), 0.18, 1.0, ruido=60, bump=0.01),
    zinc=mat('zinc', (0.78, 0.74, 0.55), 0.25, 1.0, ruido=40, bump=0.01),
    laranja=mat('laranja', (0.95, 0.45, 0.07), 0.35, 0.2),
    oleo=mat('oleo', (1.0, 0.5, 0.1), 0.2, 0, emis=(1.0, 0.45, 0.08), es=1.2),
)

def rosca(loc, r, P, L, m, eixo='Z', nome='rosca'):
    # filete de 60° gerado pelo modificador Screw a partir do perfil triangular
    h = 0.6 * P
    me = bpy.data.meshes.new(nome); me.from_pydata([(r - h, 0, 0), (r, 0, P * 0.42), (r - h, 0, P * 0.84)], [(0, 1), (1, 2)], [])
    o = bpy.data.objects.new(nome, me); link(o); o.data.materials.append(m)
    sw = o.modifiers.new('sw', 'SCREW'); sw.axis = 'Z'; sw.screw_offset = P; sw.iterations = max(1, int(L / P)); sw.steps = 48; sw.render_steps = 48
    sw.use_smooth_shade = True
    nucleo = cil((0, 0, 0), (0, 0, int(L / P) * P + P * 0.84), r - h + 0.002, m, v=48, nome=nome + '_n')
    nucleo.parent = o
    o.location = loc
    if eixo == 'X': o.rotation_euler = (0, math.radians(90), 0)
    return o

# bloco de aço com dois furos roscados e um furo liso (broca)
bl = caixa((2.6, 1.6, 0.9), (0.9, 0.2, 0.45), M['aco'], bevel=0.04, nome='bloco')
for (x, y, r) in ((0.3, 0.2, 0.36), (1.5, 0.2, 0.36)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=r, depth=2, location=(x, y, 0.9)); f = bpy.context.object
    bo = bl.modifiers.new('f', 'BOOLEAN'); bo.object = f; bo.operation = 'DIFFERENCE'; f.hide_render = True; f.hide_viewport = True
# macho entrando no furo da direita: haste, rosca com canais e quadrado de arraste
mx, my = 1.5, 0.2
tap = rosca((mx, my, 0.75), 0.42, 0.16, 1.3, M['hss'], nome='macho')
cil((mx, my, 2.1), (mx, my, 3.2), 0.3, M['hss'], v=48)
caixa((0.42, 0.42, 0.5), (mx, my, 3.45), M['hss'], bevel=0.03)
# desandador (barra) atravessando o quadrado
cil((mx - 1.2, my, 3.45), (mx + 1.2, my, 3.45), 0.09, M['aco'], v=24)
for s in (-1, 1): cil((mx + s * 1.2, my, 3.45), (mx + s * 1.7, my, 3.45), 0.13, M['laranja'], v=24)
# cavacos espirais (fitas curtas) e gota de óleo
for k in range(5):
    a = k * 1.25; tubo([(mx + 0.55 * math.cos(a + i * 0.35), my + 0.55 * math.sin(a + i * 0.35), 0.92 + i * 0.03) for i in range(8)], 0.025, M['aco'])
# parafuso M deitado e porca
pf = rosca((-1.6, -1.2, 0.36), 0.36, 0.14, 2.2, M['zinc'], eixo='X', nome='parafuso')
bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.62, depth=0.42, location=(-1.82, -1.2, 0.36), rotation=(0, math.radians(90), 0)); hx = bpy.context.object; hx.data.materials.append(M['zinc'])
bv = hx.modifiers.new('bv', 'BEVEL'); bv.width = 0.04; bv.segments = 2
bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.6, depth=0.5, location=(-0.6, -2.4, 0.25)); nt_ = bpy.context.object; nt_.data.materials.append(M['zinc'])
bo = nt_.modifiers.new('f', 'BOOLEAN'); bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.36, depth=2, location=(-0.6, -2.4, 0.25)); f = bpy.context.object
bo.object = f; bo.operation = 'DIFFERENCE'; f.hide_render = True; f.hide_viewport = True
# luzes de estúdio
bpy.ops.object.light_add(type='AREA', location=(1, -4, 5)); a = bpy.context.object; a.data.energy = 900; a.data.size = 5; a.rotation_euler = (math.radians(40), 0, 0)
bpy.ops.object.light_add(type='AREA', location=(4, 3, 3)); a = bpy.context.object; a.data.energy = 500; a.data.size = 3; a.data.color = (1, 0.6, 0.3); a.rotation_euler = (math.radians(-60), math.radians(50), 0)
bpy.ops.object.light_add(type='AREA', location=(-4, 2, 3.5)); a = bpy.context.object; a.data.energy = 450; a.data.size = 4; a.data.color = (0.45, 0.55, 1.0); a.rotation_euler = (math.radians(-50), math.radians(-40), 0)
cam = camera((2.2, -12.5, 6.0), (0.8, -0.4, 1.7), 40)
cam.data.shift_x = -0.2
render(PASTA, 'capa-furo-macho-roscas')
