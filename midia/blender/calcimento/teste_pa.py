import os
DIR = '/home/claude/ferramentasdoengenheiro/midia/blender/radar2'
MOTOR='CYCLES'; SPP=12; ESCALA=0.5
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
exec(open(os.path.join(DIR, 'pecas.py'), encoding='utf-8').read())
B='/home/claude/ferramentasdoengenheiro/midia/blender/calcimento/'
exec(open(B+'caminhao.py', encoding='utf-8').read()); exec(open(B+'carregadeira.py', encoding='utf-8').read())
ceu(35, 210, forca=0.9, expo=-2.7, sol_energia=4.0, sol_cor=(1,0.95,0.9))
solo = mat('solo', (0.5, 0.5, 0.5), 0.95, 0)
bpy.ops.mesh.primitive_plane_add(size=400); bpy.context.object.data.materials.append(solo)
carregadeira('pa1', (0, 0, 0), 0.0, levante=0.0, inclina=0.15, argila=True)
carregadeira('pa2', (0, 16, 0), 0.0, levante=1.25, inclina=-0.85, argila=True)
bpy.context.view_layer.update()
V = {'pa_34': ((14, -12, 6), (0.5, 0, 2.5), 40), 'pa_lado': ((0, -26, 3), (0.5, 0, 3.0), 40), 'pa_alto': ((10, 30, 7), (0.5, 16, 4.0), 40)}
for k, (cl, ca, ln) in V.items():
    camera(cl, ca, ln); sc.render.filepath = f'/home/claude/calcimento/argila_{k}.png'; bpy.ops.render.render(write_still=True)
print('ok', time.time() - T0)
