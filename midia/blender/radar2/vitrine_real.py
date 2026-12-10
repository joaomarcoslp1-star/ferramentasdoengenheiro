# Radar #2: vitrine de abertura/fechamento — 5 miniaturas (estádio, microrreator, tuneladora, bomba, FPSO) em pedestais
# No PC: DIR=r'C:\Users\User\Downloads\blender-fde\radar2'; ANIM=True; exec(open(DIR + r'\vitrine_real.py', encoding='utf-8').read())
# ANIM renderiza quadro a quadro (laço), em PASTA/vitrine_0001.png ...
import os
DIR = globals().get('DIR', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
PASTA = globals().get('PASTA', os.path.join(DIR, 'vitrine'))
ANIM = globals().get('ANIM', False); QUADROS = globals().get('QUADROS', 150)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
wd = bpy.data.worlds.new('estudio'); sc.world = wd; wd.use_nodes = True
wd.node_tree.nodes['Background'].inputs['Color'].default_value = (0.004, 0.006, 0.014, 1)
wd.node_tree.nodes['Background'].inputs['Strength'].default_value = 1
sc.view_settings.exposure = 0.0
CORES = [(0.0, 0.565, 1.0), (0.94, 0.35, 0.49), (0.84, 0.25, 0.62), (0.0, 0.64, 0.78), (0.9, 0.28, 0.3)]  # Fluidos, Ciclos, Dinâmica, Máq. Fluxo, Termo
M = dict(
    chao=mat('chao', (0.02, 0.025, 0.04), 0.25, 0.0),
    ped=mat('ped', (0.06, 0.07, 0.09), 0.35, 0.6),
    conc=mat('conc', (0.62, 0.6, 0.55), 0.7, 0, ruido=3),
    aco=mat('aco', (0.6, 0.62, 0.65), 0.25, 1.0, ruido=30),
    branco=mat('branco', (0.85, 0.86, 0.87), 0.4, 0.1),
    verde=mat('verde', (0.08, 0.35, 0.18), 0.4, 0.4),
    laranja=mat('laranja', (1.0, 0.45, 0.08), 0.3, 0, emis=(1.0, 0.4, 0.05), es=3),
    azul=mat('azul', (0.1, 0.55, 1.0), 0.15, 0, emis=(0.1, 0.5, 1.0), es=2),
    casco=mat('casco', (0.08, 0.09, 0.12), 0.5, 0.3),
    amarelo=mat('amarelo', (0.95, 0.75, 0.15), 0.4, 0.5),
    vermelho=mat('vermelho', (0.75, 0.12, 0.08), 0.45, 0.3),
)
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0)); bpy.context.object.data.materials.append(M['chao'])
raizes = []
def raiz(i):
    a = math.radians(-50 + 25 * i); p = Vector((7 * math.sin(a), 7 * math.cos(a) - 4, 0))
    cil((p.x, p.y, 0), (p.x, p.y, 1.2), 1.15, M['ped'], v=64)
    anel = mat('anel%d' % i, CORES[i], 0.3, 0, emis=CORES[i], es=1.2)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.15, minor_radius=0.04, location=(p.x, p.y, 1.2)); bpy.context.object.data.materials.append(anel)
    r = bpy.data.objects.new('raiz%d' % i, None); link(r); r.location = (p.x, p.y, 1.24); r.scale = (1.7, 1.7, 1.7); raizes.append(r)
    bpy.ops.object.light_add(type='SPOT', location=(p.x, p.y - 2.5, 5)); L = bpy.context.object
    L.data.energy = 900; L.data.spot_size = math.radians(40); L.data.color = CORES[i]
    L.rotation_euler = (Vector((p.x, p.y, 1.8)) - L.location).to_track_quat('-Z', 'Y').to_euler()
    return r
# 1 estádio: anel de concreto + teto suspenso em 6 torres
r = raiz(0)
bpy.ops.mesh.primitive_torus_add(major_radius=0.8, minor_radius=0.12, location=(0, 0, 0)); o = bpy.context.object; o.scale.z = 1.8; o.data.materials.append(M['conc']); o.parent = r
c = cil((0, 0, 0.55), (0, 0, 0.6), 0.62, M['branco'], v=48); c.parent = r
for k in range(6):
    a = k * math.pi / 3; t = cil((0.45 * math.cos(a), 0.45 * math.sin(a), 0.0), (0.45 * math.cos(a), 0.45 * math.sin(a), 0.55), 0.03, M['vermelho'], v=8); t.parent = r
m = cil((-0.8, 0, 0.1), (-0.2, 0, 1.4), 0.07, M['conc'], v=12); m.parent = r
# 2 microrreator: contêiner com o núcleo laranja aparecendo
r = raiz(1)
o = caixa((1.4, 0.55, 0.6), (0, 0, 0.3), M['branco'], bevel=0.02); o.parent = r
o = cil((0, -0.29, 0.3), (0, -0.25, 0.3), 0.2, M['laranja'], v=32); o.parent = r
# 3 tuneladora: escudo verde com cabeça de corte
r = raiz(2)
o = cil((0, -0.6, 0.55), (0, 0.6, 0.55), 0.5, M['verde'], v=48); o.parent = r
cab = cil((0, -0.66, 0.55), (0, -0.6, 0.55), 0.52, M['aco'], v=48); cab.parent = r
for k in range(6):
    a = k * math.pi / 3; b = cil((0, -0.68, 0.55), (0.48 * math.cos(a), -0.68, 0.55 + 0.48 * math.sin(a)), 0.035, M['amarelo'], v=8); b.parent = r
# 4 bomba centrífuga
r = raiz(3)
o = cil((0, -0.15, 0.5), (0, 0.15, 0.5), 0.45, M['aco'], v=48); o.parent = r
o = cil((0, -0.15, 0.5), (0, -0.7, 0.5), 0.16, M['azul'], v=24); o.parent = r
o = cil((0.4, 0, 0.5), (0.4, 0, 1.2), 0.13, M['azul'], v=24); o.parent = r
o = caixa((0.4, 0.5, 0.4), (0, 0.5, 0.5), M['amarelo'], bevel=0.03); o.parent = r
# 5 FPSO: casco + módulos + tocha
r = raiz(4)
o = caixa((1.6, 0.36, 0.25), (0, 0, 0.13), M['casco'], bevel=0.04); o.parent = r
for k in range(5):
    o = caixa((0.22, 0.28, 0.16 + 0.04 * (k % 2)), (-0.55 + 0.27 * k, 0, 0.35), M['amarelo'] if k % 2 else M['aco']); o.parent = r
o = cil((-0.75, 0, 0.25), (-0.75, 0, 1.0), 0.03, M['aco'], v=8); o.parent = r
o = cil((-0.75, 0, 1.0), (-0.75, 0, 1.08), 0.05, M['laranja'], v=12); o.parent = r
bpy.ops.object.light_add(type='AREA', location=(0, -12, 7)); a = bpy.context.object; a.data.energy = 1500; a.data.size = 10
a.rotation_euler = (Vector((0, 0, 1)) - a.location).to_track_quat('-Z', 'Y').to_euler()
cam = camera((0, -17, 5), (0, 0.8, 1.9), 36)
def passo(t, f):
    for i, r in enumerate(raizes): r.rotation_euler = (0, 0, 0.6 + t * math.pi * 0.8 + i * 0.4)
    mira(cam, Vector((-1.5 + 3 * t, -17 + 2.0 * t, 5.0 - 0.6 * t)), (0, 0.8, 1.9))
if ANIM:
    os.makedirs(PASTA, exist_ok=True); sc.render.image_settings.file_format = 'PNG'
    for f in range(1, QUADROS + 1):
        t = (f - 1) / max(1, QUADROS - 1); t = t * t * (3 - 2 * t); passo(t, f); bpy.context.view_layer.update()
        sc.render.filepath = os.path.join(PASTA, 'vitrine_%04d.png' % f); bpy.ops.render.render(write_still=True)
    print('ok clipe vitrine', round(time.time() - T0), 's')
else:
    passo(0.5, 1); render(PASTA, 'vitrine')
