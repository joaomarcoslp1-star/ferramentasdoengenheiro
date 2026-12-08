# Capa 1200x630 da calculadora de cilindro hidráulico: cilindro realista sobre fundo azul do site, objeto à direita
import os
DIR = globals().get('DIR', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
PASTA = globals().get('PASTA', DIR)
sc.render.resolution_x, sc.render.resolution_y = int(1200 * ESCALA), int(630 * ESCALA)
wd = bpy.data.worlds.new('fundo'); sc.world = wd; wd.use_nodes = True
wd.node_tree.nodes['Background'].inputs['Color'].default_value = (0.006, 0.02, 0.05, 1); wd.node_tree.nodes['Background'].inputs['Strength'].default_value = 1
sc.view_settings.exposure = 0.0
# piso azul com grade de planta
m = bpy.data.materials.new('grade'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
b.inputs['Roughness'].default_value = 0.6
br = t.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.0
br.inputs['Color1'].default_value = (0.008, 0.025, 0.06, 1); br.inputs['Color2'].default_value = (0.008, 0.025, 0.06, 1)
br.inputs['Mortar'].default_value = (0.05, 0.16, 0.33, 1); br.inputs['Mortar Size'].default_value = 0.008; br.offset = 0; br.inputs['Brick Width'].default_value = 0.25; br.inputs['Row Height'].default_value = 0.25
tc = t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'], br.inputs['Vector'])
t.links.new(br.outputs['Color'], b.inputs['Base Color'])
bpy.ops.mesh.primitive_plane_add(size=600, location=(0, 0, 0)); bpy.context.object.data.materials.append(m)
M = dict(
    camisa=mat('camisa', (0.03, 0.12, 0.30), 0.3, 0.4, ruido=30, bump=0.02),
    cromo=mat('cromo', (0.92, 0.93, 0.95), 0.06, 1.0),
    aco=mat('aco', (0.55, 0.56, 0.58), 0.3, 1.0, ruido=40),
    laranja=mat('laranja', (0.95, 0.45, 0.07), 0.35, 0.2),
    preto=mat('borracha', (0.02, 0.02, 0.02), 0.6, 0),
    oleo=mat('oleo', (1.0, 0.5, 0.1), 0.2, 0, emis=(1.0, 0.45, 0.08), es=2.5),
)
# cilindro deitado na diagonal: camisa, cabeçotes, tirantes, haste cromada, olhal, portas laranja e mangueiras
Y = 0.62
cil((-2.2, 0, Y), (1.2, 0, Y), 0.48, M['camisa'], v=64)
for x in (-2.35, 1.25):
    caixa((0.32, 1.12, 1.12), (x, 0, Y), M['aco'], bevel=0.06)
for sy in (-0.44, 0.44):
    for sz in (-0.44, 0.44): cil((-2.5, sy, Y + sz), (1.4, sy, Y + sz), 0.045, M['aco'], v=12)
cil((1.4, 0, Y), (2.5, 0, Y), 0.2, M['cromo'], v=48)
caixa((0.5, 0.42, 0.62), (2.65, 0, Y), M['aco'], bevel=0.08)
cil((2.75, -0.3, Y), (2.75, 0.3, Y), 0.13, M['preto'], v=24)
cil((-2.75, -0.25, Y), (-2.75, 0.25, Y), 0.16, M['aco'], v=24)
caixa((0.35, 0.4, 0.5), (-2.6, 0, Y), M['aco'], bevel=0.05)
for x in (-2.35, 1.25):
    cil((x, 0, Y + 0.56), (x, 0, Y + 0.72), 0.11, M['laranja'], v=24)
    tubo([(x, 0, Y + 0.72), (x, 0, Y + 1.2), (x - 0.4, -0.3, Y + 1.7), (x - 1.0, -1.4, Y + 1.9)], 0.07, M['preto'])
# luzes de estúdio
bpy.ops.object.light_add(type='AREA', location=(1, -4, 4)); a = bpy.context.object; a.data.energy = 900; a.data.size = 5; a.rotation_euler = (math.radians(45), 0, 0)
bpy.ops.object.light_add(type='AREA', location=(4, 3, 2.5)); a = bpy.context.object; a.data.energy = 500; a.data.size = 3; a.data.color = (1, 0.6, 0.3); a.rotation_euler = (math.radians(-60), math.radians(50), 0)
bpy.ops.object.light_add(type='AREA', location=(-4, 2, 3)); a = bpy.context.object; a.data.energy = 400; a.data.size = 4; a.data.color = (0.4, 0.6, 1.0); a.rotation_euler = (math.radians(-50), math.radians(-40), 0)
cam = camera((2.4, -8.6, 3.6), (1.0, 0, 0.6), 40)
cam.data.shift_x = -0.27   # empurra o objeto para a direita (espaço do título à esquerda)
render(PASTA, 'capa-cilindro-hidraulico')
