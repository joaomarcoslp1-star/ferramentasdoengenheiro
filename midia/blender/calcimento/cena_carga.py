# Ato 1, plano de carregamento: pá carregadeira despejando no fora de estrada ao pé da frente de lavra, amanhecer.
import os
DIR = '/home/claude/ferramentasdoengenheiro/midia/blender/radar2'; B = '/home/claude/ferramentasdoengenheiro/midia/blender/calcimento/'
MOTOR = 'CYCLES'; SPP = globals().get('SPP', 24); ESCALA = globals().get('ESCALA', 0.5)
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
exec(open(os.path.join(DIR, 'pecas.py'), encoding='utf-8').read())
for f in ('caminhao.py', 'carregadeira.py', 'mina.py'): exec(open(B + f, encoding='utf-8').read())
ARG = globals().get('ARGILA', False)
sol = ceu(9, 75, forca=0.55, expo=-2.2, sol_energia=5.5, sol_cor=(1.0, 0.70, 0.45))
Mm = dict(calc=mat_calcario() if not ARG else mat('arg_t', (0.6, 0.6, 0.6), 0.9, 0))
Mm['face'] = mat_face() if not ARG else Mm['calc']
terreno_mina(Mm, passo=globals().get('PASSO', 0.5))
faces_rocha(Mm)
pilha_desmonte(Mm, -38, 0.0)
arvores_cerrado((-160, 240), (62, 80), 6 * H_BANC, n=90)
TY = -27.0
caminhao('cam', (-40.0, TY, 0), 0.0, carga=0.55, argila=ARG)
carregadeira('pa', (-38.5, TY + 6.45, 0), -math.pi / 2, levante=1.28, inclina=-0.95, argila=ARG)
# poeira leve no ar (volume)
bpy.ops.mesh.primitive_cube_add(size=1, location=(-40, -20, 8)); v = bpy.context.object; v.scale = (120, 80, 16)
vm = bpy.data.materials.new('nevoa'); vm.use_nodes = True; nt = vm.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
pv = nt.nodes.new('ShaderNodeVolumePrincipled'); pv.inputs['Density'].default_value = 0.0012; pv.inputs['Color'].default_value = (0.95, 0.85, 0.75, 1)
nt.links.new(pv.outputs['Volume'], nt.nodes['Material Output'].inputs['Volume']); v.data.materials.append(vm)
sc.cycles.volume_bounces = 0; sc.cycles.volume_step_rate = 4
camera(globals().get('CL', (-71.0, -36.0, 3.0)), globals().get('CA', (-38.0, -20.0, 4.6)), globals().get('LENTE', 35))
sc.render.filepath = globals().get('OUT', '/home/claude/calcimento/k_carga.png')
bpy.ops.render.render(write_still=True); print('ok', time.time() - T0)
