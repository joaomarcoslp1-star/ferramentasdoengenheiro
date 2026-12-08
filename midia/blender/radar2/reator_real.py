# Ferramentas do Engenheiro - Radar #2: microrreator num contêiner ao lado de uma vila ribeirinha (Amazônia), fim de tarde
# Representação didática genérica (não é o projeto real da Radiant).
# No PC: DIR=r'C:\Users\User\Downloads\blender-fde'; MODOS=['vila']; exec(open(DIR + r'\reator_real.py', encoding='utf-8').read())
# Modos: 'vila' (contêiner ao lado das palafitas), 'corte' (contêiner aberto: núcleo de grafite + circuito de hélio), 'diesel' (gerador e tambores)
import os
DIR = globals().get('DIR', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
MODOS = globals().get('MODOS', ['vila', 'corte'])
PASTA = globals().get('PASTA', os.path.join(DIR, 'reator'))
ANIM = globals().get('ANIM', False); QUADROS = globals().get('QUADROS', 150)
random.seed(3)

sol = ceu(7, 250, forca=0.5, expo=-2.0, sol_energia=5.5)
M = dict(
    terra=mat('barranco', (0.30, 0.20, 0.12), 0.95, 0, ruido=0.8, bump=0.5),
    capim=mat('capim', (0.18, 0.22, 0.08), 0.95, 0, ruido=3, bump=0.4),
    madeira=mat('madeira', (0.36, 0.22, 0.12), 0.8, 0, ruido=6, bump=0.3),
    madeira2=mat('madeira_pintada', (0.20, 0.42, 0.45), 0.7, 0, ruido=5, bump=0.2),
    madeira3=mat('madeira_amarela', (0.70, 0.55, 0.20), 0.7, 0, ruido=5, bump=0.2),
    zinco=mat('telha_zinco', (0.55, 0.55, 0.56), 0.35, 0.9, ruido=2, bump=0.3),
    mata=mat('mata', (0.025, 0.07, 0.02), 0.9, 0, ruido=1.5, bump=0.6),
    mata2=mat('mata2', (0.045, 0.09, 0.03), 0.9, 0, ruido=1.2, bump=0.6),
    agua=agua('rio', (0.10, 0.08, 0.04), 0.05),
    conteiner=mat('conteiner', (0.80, 0.81, 0.82), 0.45, 0.3, ruido=1, bump=0.05),
    conc=mat('concreto', (0.45, 0.44, 0.42), 0.85, 0, ruido=4, bump=0.2),
    grafite=mat('grafite', (0.06, 0.06, 0.065), 0.5, 0.2, ruido=8, bump=0.1),
    vaso=mat('vaso_aco', (0.55, 0.56, 0.58), 0.3, 1.0, ruido=20),
    quente=mat('helio_quente', (1.0, 0.35, 0.05), 0.3, 0.6, emis=(1.0, 0.35, 0.05), es=5.0),
    frio=mat('helio_frio', (0.0, 0.45, 1.0), 0.3, 0.6, emis=(0.0, 0.45, 1.0), es=4.0),
    tambor=mat('tambor', (0.45, 0.10, 0.06), 0.6, 0.5, ruido=10, bump=0.3),
    preto=mat('fumaca_cano', (0.03, 0.03, 0.03), 0.7, 0.2),
    poste=mat('poste', (0.30, 0.25, 0.20), 0.9, 0),
    fio=mat('fio', (0.02, 0.02, 0.02), 0.5, 0),
    lampada=mat('lampada', (1, 0.8, 0.5), 0.5, 0, emis=(1.0, 0.75, 0.45), es=25.0),
)

# rio e margens
caixa((3000, 3000, 1), (0, 0, -0.5), M['agua'], nome='rio')
verts, faces = [], []
for j, (y, z) in enumerate(((-2, -1.0), (4, 0.8), (14, 2.0), (200, 3.0))):
    for i in range(41): verts.append((-200 + 10 * i, y + random.uniform(-1.5, 1.5) * (j > 0), z))
for j in range(3):
    for i in range(40): faces.append((j * 41 + i, j * 41 + i + 1, (j + 1) * 41 + i + 1, (j + 1) * 41 + i))
barr = malha('margem', verts, faces, M['terra'])
caixa((400, 190, 0.3), (0, 110, 2.95), M['capim'], nome='capinzal')
def arvore(x, y, s=1.0, m=None):
    cil((x, y, 2), (x, y, 2 + 9 * s), 0.35 * s, M['madeira'], v=8)
    for k in range(3):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=random.uniform(3, 5) * s,
                                              location=(x + random.uniform(-2, 2) * s, y + random.uniform(-2, 2) * s, 2 + (9 + random.uniform(0, 4)) * s))
        o = bpy.context.object; o.scale.z = 0.7; o.data.materials.append(m or random.choice((M['mata'], M['mata2'])))
        bpy.ops.object.shade_smooth()
for i in range(110): arvore(random.uniform(-200, 200), random.uniform(45, 160), random.uniform(0.9, 1.8))
for i in range(25): arvore(random.uniform(-60, 80), random.uniform(22, 45), random.uniform(0.7, 1.1))
# margem oposta (floresta contínua no horizonte)
for i in range(160):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=random.uniform(10, 18), location=(random.uniform(-900, 900), random.uniform(-620, -520), random.uniform(4, 14)))
    o = bpy.context.object; o.scale.z = 0.8; o.data.materials.append(random.choice((M['mata'], M['mata2'])))

# palafitas
def casa(x, y, rot, mpar):
    g = bpy.data.objects.new('casa', None); link(g); g.location = (x, y, 0); g.rotation_euler.z = rot
    pecas = []
    for sx in (-2.6, 0, 2.6):
        for sy in (-2.2, 2.2): pecas.append(cil((sx, sy, -1.5), (sx, sy, 2.2), 0.13, M['madeira'], v=6))
    pecas.append(caixa((6, 5, 0.2), (0, 0, 2.2), M['madeira']))
    pecas.append(caixa((5.6, 4.6, 2.6), (0, 0, 3.6), mpar, bevel=0.03))
    for s in (-1, 1):
        pecas.append(caixa((6.4, 3.0, 0.08), (0, s * 1.3, 5.55), M['zinco'], rot=(s * math.radians(-28), 0, 0)))
    pecas.append(caixa((0.9, 0.06, 1.0), (1.2, -2.31, 3.7), M['lampada']))  # janela acesa
    pecas.append(caixa((6, 1.8, 0.12), (0, -3.4, 2.2), M['madeira']))       # varanda
    for p in pecas: p.parent = g
    return g
for k, (x, y) in enumerate(((-38, 3), (-28, 4.5), (-18, 3.5), (-7, 5), (4, 4))):
    casa(x, y, random.uniform(-0.08, 0.08), random.choice((M['madeira'], M['madeira2'], M['madeira3'])))
caixa((60, 1.6, 0.15), (-14, -1.2, 2.0), M['madeira'], nome='passarela')
for i in range(12): cil((-43 + i * 5, -1.2, -1.5), (-43 + i * 5, -1.2, 2.0), 0.1, M['madeira'], v=6)
# canoas
for (x, y, r) in ((-30, -6, 0.2), (-12, -8, -0.3), (2, -5, 0.1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(x, y, 0.05)); c = bpy.context.object
    c.scale = (3.5, 0.55, 0.35); c.rotation_euler.z = r; c.data.materials.append(M['madeira']); bpy.ops.object.shade_smooth()

# gerador a diesel e tambores (o que o reator substituiria)
caixa((5, 3.5, 2.6), (12, 9, 3.3), M['zinco'], nome='casa_gerador', bevel=0.05)
cil((13.5, 9, 4.5), (13.5, 9, 8.5), 0.18, M['preto'], v=12)
for i in range(9):
    x, y = 16 + (i % 3) * 0.7, 7 + (i // 3) * 0.7
    cil((x, y, 2.0), (x, y, 2.9), 0.29, M['tambor'], v=20)

# contêiner de 40 pés (12,19 x 2,44 x 2,59 m) com o reator dentro
CX, CY, CZ = 30, 12, 2.0
caixa((16, 6, 0.4), (CX, CY, CZ + 0.2), M['conc'], nome='base')
cont = bpy.data.objects.new('CONTEINER', None); link(cont); cont.location = (CX, CY, CZ + 0.4)
def parede(tam, loc, nome):
    o = caixa(tam, loc, M['conteiner'], nome=nome); o.parent = cont
    w = o.modifiers.new('ond', 'WAVE') if False else None
    return o
parede((12.19, 0.06, 2.59), (0, 1.19, 1.295), 'p_tras')
FRENTE = parede((12.19, 0.06, 2.59), (0, -1.19, 1.295), 'p_frente')
parede((0.06, 2.44, 2.59), (6.07, 0, 1.295), 'p_dir'); parede((0.06, 2.44, 2.59), (-6.07, 0, 1.295), 'p_esq')
parede((12.19, 2.44, 0.06), (0, 0, 2.56), 'teto'); parede((12.19, 2.44, 0.1), (0, 0, 0.05), 'piso')
for i in range(30):  # ondulação do aço corten
    xx = -5.8 + i * 0.4
    for yy in (1.23, -1.23):
        o = caixa((0.12, 0.05, 2.4), (xx, yy, 1.3), M['conteiner']); o.parent = cont
# interior: vaso do reator (horizontal) com blocos de grafite prismáticos, trocador e turbina
INTER = []
def inter(o): o.parent = cont; INTER.append(o); return o
vaso = inter(cil((-5.2, 0, 1.25), (-1.2, 0, 1.25), 1.0, M['vaso'], v=48, nome='vaso'))
sd = vaso.modifiers.new('esp', 'SOLIDIFY'); sd.thickness = 0.08
CORTA = caixa((5, 1.2, 3), (CX - 3.2, CY - 0.6, CZ + 0.4 + 1.25), M['vaso'], nome='corta_vaso'); CORTA.hide_render = True; CORTA.hide_viewport = True
bo = vaso.modifiers.new('corte', 'BOOLEAN'); bo.operation = 'DIFFERENCE'; bo.object = CORTA; bo.solver = 'EXACT'
VASO_BOOL = bo; bo.show_render = False
for k in range(19):  # blocos hexagonais de grafite (vistos na parte cortada)
    a = k * 2 * math.pi / 6
    rr = 0 if k == 0 else (0.42 if k < 7 else 0.78)
    aa = (k - 1) * 2 * math.pi / 6 if k < 7 else (k - 7) * 2 * math.pi / 12
    y0, z0 = rr * math.cos(aa), 1.25 + rr * math.sin(aa)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.21, depth=3.6, location=(-3.2, y0, z0), rotation=(0, math.pi / 2, 0))
    o = bpy.context.object; o.data.materials.append(M['grafite']); inter(o)
inter(cil((-1.2, 0, 1.6), (2.0, 0, 1.6), 0.16, M['quente'], v=24, nome='helio_saida'))
inter(cil((2.0, 0.5, 0.25), (2.0, 0.5, 2.3), 0.55, M['vaso'], v=32, nome='trocador'))
inter(cil((3.2, 0, 1.2), (5.6, 0, 1.2), 0.6, M['vaso'], v=40, nome='turbina_gerador'))
inter(cil((2.0, -0.4, 0.7), (-1.2, -0.4, 0.7), 0.13, M['frio'], v=24, nome='helio_retorno'))
for i in range(14):
    inter(caixa((0.03, 1.8, 1.6), (2.7 + i * 0.03 * 0, -0.9 + 0, 1.25), M['vaso']) if False else caixa((0.04, 0.9, 1.4), (5.95 - i * 0.0, 0, 1.2), M['vaso']))
    break

# linha de energia do contêiner até a vila
POSTES = [(26, 6), (14, 2.5), (2, 1.5), (-12, 1.0), (-26, 1.5)]
for (x, y) in POSTES:
    cil((x, y, 1.5), (x, y, 9.5), 0.14, M['poste'], v=8)
    caixa((1.6, 0.12, 0.12), (x, y, 9.2), M['poste'])
for a, b in zip(POSTES[:-1], POSTES[1:]):
    for dx in (-0.7, 0.7):
        meio = ((a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2, 8.4)
        tubo([(a[0] + dx, a[1], 9.2), meio, (b[0] + dx, b[1], 9.2)], 0.02, M['fio'])

for modo in MODOS:
    if modo == 'vila':
        cam = camera((52, -16, 6), (18, 10, 3.5), 28 if not VERTICAL else 20)
        if ANIM:
            sc.frame_start, sc.frame_end = 1, QUADROS
            for f, loc in ((1, (52, -16, 6)), (QUADROS, (46, -12, 5.2))):
                sc.frame_set(f); mira(cam, loc, (18, 10, 3.5)); cam.keyframe_insert('location'); cam.keyframe_insert('rotation_euler')
        render(PASTA, 'vila', ANIM)
    elif modo == 'corte':
        FRENTE.hide_render = True
        for o in cont.children:
            if o.location.y < -1.2 and o is not FRENTE: o.hide_render = True
        VASO_BOOL.show_render = True; VASO_BOOL.show_viewport = True
        for nome in ('mata', 'mata2', 'barranco', 'capim'):
            b = bpy.data.materials[nome].node_tree.nodes['Principled BSDF']; c0 = b.inputs['Base Color'].default_value
            b.inputs['Base Color'].default_value = (c0[0] * 0.4, c0[1] * 0.4, c0[2] * 0.4, 1)
        cam = camera((CX - 6.0, CY - 6.0, CZ + 2.2), (CX - 2.0, CY, CZ + 1.6), 26 if not VERTICAL else 17)
        cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 7.3; cam.data.dof.aperture_fstop = 2.0
        render(PASTA, 'corte', False)
    elif modo == 'diesel':
        camera((6, -4, 4), (14, 8, 3.5), 30 if not VERTICAL else 20)
        render(PASTA, 'diesel', False)
print('fim', round(time.time() - T0), 's')
