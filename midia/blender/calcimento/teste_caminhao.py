import os
DIR = '/home/claude/ferramentasdoengenheiro/midia/blender/radar2'
MOTOR='CYCLES'; SPP=globals().get('SPP',16); ESCALA=globals().get('ESCALA',0.5)
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
exec(open(os.path.join(DIR, 'pecas.py'), encoding='utf-8').read())
exec(open('/home/claude/ferramentasdoengenheiro/midia/blender/calcimento/caminhao.py', encoding='utf-8').read())
ceu(14, 200, forca=0.5, expo=-1.8, sol_energia=5.0)
solo = mat('solo', (0.42, 0.34, 0.25), 0.95, 0, ruido=0.8, bump=0.5)
bpy.ops.mesh.primitive_plane_add(size=400); bpy.context.object.data.materials.append(solo)
caminhao('c1', (0, 0, 0), 0.0, carga=1.0, bascula=globals().get('BASC',0.0))
camera(globals().get('CL',(17, -13, 5.5)), globals().get('CA',(2.0, 0, 2.6)), 40)
sc.render.filepath = globals().get('OUT','/home/claude/calcimento/teste_caminhao.png'); bpy.ops.render.render(write_still=True)
print('ok', time.time() - T0)
