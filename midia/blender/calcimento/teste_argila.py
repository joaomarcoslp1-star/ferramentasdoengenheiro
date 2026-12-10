import os
DIR = '/home/claude/ferramentasdoengenheiro/midia/blender/radar2'
MOTOR='CYCLES'; SPP=globals().get('SPP',12); ESCALA=globals().get('ESCALA',0.5)
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
exec(open(os.path.join(DIR, 'pecas.py'), encoding='utf-8').read())
exec(open('/home/claude/ferramentasdoengenheiro/midia/blender/calcimento/caminhao.py', encoding='utf-8').read())
ceu(35, 210, forca=0.9, expo=-2.7, sol_energia=4.0, sol_cor=(1,0.95,0.9))
solo = mat('solo', (0.5, 0.5, 0.5), 0.95, 0)
bpy.ops.mesh.primitive_plane_add(size=400); bpy.context.object.data.materials.append(solo)
caminhao('c1', (0, 0, 0), 0.0, carga=globals().get('CARGA',1.0), bascula=globals().get('BASC',0.0), argila=True)
print('verts', sum(len(o.data.vertices) for o in sc.objects if o.type=='MESH'))
VISTAS = globals().get('VISTAS', {'34f': ((17, -13, 5.5), (2.0, 0, 2.6), 40), 'lado': ((1.6, -26, 2.6), (1.6, 0, 2.6), 40), '34t': ((-14, 12, 6.5), (1.0, 0, 2.4), 40)})
for k, (cl, ca, ln) in VISTAS.items():
    camera(cl, ca, ln)
    sc.render.filepath = f'/home/claude/calcimento/argila_{k}.png'; bpy.ops.render.render(write_still=True)
print('ok', time.time() - T0)
