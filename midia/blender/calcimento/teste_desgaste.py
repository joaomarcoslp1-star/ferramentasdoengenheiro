import os, numpy as np
DIR = '/home/claude/ferramentasdoengenheiro/midia/blender/radar2'; B = '/home/claude/ferramentasdoengenheiro/midia/blender/calcimento/'
MOTOR='CYCLES'; SPP=16; ESCALA=0.5
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read()); exec(open(os.path.join(DIR, 'pecas.py'), encoding='utf-8').read())
for f in ('caminhao.py', 'filtro.py', 'fabrica.py', 'desgaste.py'): exec(open(B + f, encoding='utf-8').read())
ceu(26, 140, forca=0.6, expo=-4.4, sol_energia=4.0, sol_cor=(1,0.88,0.76))
solo = mat_solo_variado()
bpy.ops.mesh.primitive_plane_add(size=400); bpy.context.object.data.materials.append(solo)
f = filtro_mangas((0, 0, 0), corte=False)
sistema_exaustao(f, _mats_fab())
desgastar_tudo()
camera(globals().get('CL',(24, -6, 6)), globals().get('CA',(11, 9, 4)), 32)
sc.render.filepath='/home/claude/calcimento/filtro_acessos.png'; bpy.ops.render.render(write_still=True); print('ok', time.time()-T0)
