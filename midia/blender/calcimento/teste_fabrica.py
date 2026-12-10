import os, numpy as np
DIR = '/home/claude/ferramentasdoengenheiro/midia/blender/radar2'; B = '/home/claude/ferramentasdoengenheiro/midia/blender/calcimento/'
MOTOR='CYCLES'; SPP=16; ESCALA=0.5
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read()); exec(open(os.path.join(DIR, 'pecas.py'), encoding='utf-8').read())
for f in ('caminhao.py', 'filtro.py', 'fabrica.py'): exec(open(B + f, encoding='utf-8').read())
ceu(22, 120, forca=0.6, expo=-3.4, sol_energia=4.5, sol_cor=(1,0.9,0.8))
M = _mats_fabrica()
solo = mat('solo', (0.48, 0.45, 0.40), 0.95, 0, ruido=0.3, bump=0.2)
bpy.ops.mesh.primitive_plane_add(size=1200); bpy.context.object.data.materials.append(solo)
torre_ciclones2((0, 0, 0), M)
forno_rotativo((25.0, 11.0, 7.5), comprimento=66.0)
tel = mat_telha('telha_padrao', (0.62, 0.64, 0.66))
tel2 = mat_telha('telha_azul', (0.25, 0.36, 0.48))
predio_industrial((100, 11, 0), 26, 22, 20, M, tel, nome='resfriador')
predio_industrial((-15, 50, 0), 28, 24, 38, M, tel2, nome='moinho_cru')
estoque_longitudinal((-200, 70, 0), M, L=170, W=46)
galpao((40, 60, 0), 60, 30, 14, M, tel, nome='ensacadeira')
# vias
via = mat('asfalto', (0.08, 0.08, 0.085), 0.85, 0, ruido=2, bump=0.1)
for (p, t) in (((-40, -20, 0.02), (360, 12, 0.04)), ((-110, 20, 0.02), (12, 120, 0.04))):
    caixa(t, p, via, nome='via')
for i in range(4): silo((10 + i * 21, -48, 0), M=M)
britador_primario((-150, 30, 0), M)
torre_transferencia((-70, 30, 0), M)
correia((-135, 30, 1.5), (-70, 30, 14.5), M); cavaletes((-135, 30, 1.5), (-70, 30, 14.5), M)
correia((-70, 30, 14.5), (-25, 30, 22.0), M); cavaletes((-70, 30, 14.5), (-25, 30, 22.0), M)
filtro_mangas((-62, 42, 0), corte=False)
ventilador((-48, 48, 1.6))
cil((-46.5, 48.0, 3.0), (-46.5, 48.0, 28), 0.65, M['ch'], v=40, nome='chamine')
duto((-67, 31.5, 11.2), (-67, 40.0, 11.2), 0.5, M)
V = {'panorama': ((-260, -190, 95), (-30, 20, 15), 32), 'pan_fab': ((120, -110, 30), (15, 10, 32), 32)}
for k,(cl,ca,ln) in V.items():
    camera(cl, ca, ln); sc.render.filepath=f'/home/claude/calcimento/{k}.png'; bpy.ops.render.render(write_still=True)
print('ok', time.time()-T0)
