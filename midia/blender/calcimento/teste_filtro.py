import os, numpy as np
DIR = '/home/claude/ferramentasdoengenheiro/midia/blender/radar2'; B = '/home/claude/ferramentasdoengenheiro/midia/blender/calcimento/'
MOTOR='CYCLES'; SPP=16; ESCALA=0.5
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
for f in ('caminhao.py', 'filtro.py'): exec(open(B + f, encoding='utf-8').read())
ceu(30, 140, forca=0.8, expo=-2.4, sol_energia=4.0, sol_cor=(1,0.93,0.85))
solo = mat('solo', (0.45, 0.44, 0.42), 0.95, 0)
bpy.ops.mesh.primitive_plane_add(size=400); bpy.context.object.data.materials.append(solo)
f = filtro_mangas((0, 0, 0), corte=True)
v = ventilador((14.0, 6.0, 1.6), rot_z=0.0)
M = _mats_fab()
# saída do coletor limpo -> ventilador -> chaminé
duto((7.9, 4.75, 14.6), (11.0, 4.75, 14.6), 0.5, M); curva_gomada((11.0, 4.75, 12.6), 0.5, 2.0, math.pi/2, 0, None, (0,0,1), (1,0,0), M)
duto((13.0, 4.75, 12.6), (13.0, 4.75, 4.5), 0.5, M)
cil((14.0, 6.0, 1.6+1.56), (14.0, 6.0, 30), 0.65, M['ch'], v=40, nome='chamine')
V = {'f_34': ((-12, -16, 9), (4.5, 2, 8.5), 35), 'f_corte': ((4.0, -9.5, 11.5), (4.0, 1.6, 10.5), 28)}
for k,(cl,ca,ln) in V.items():
    camera(cl, ca, ln); sc.render.filepath=f'/home/claude/calcimento/{k}.png'; bpy.ops.render.render(write_still=True)
print('ok', time.time()-T0)
