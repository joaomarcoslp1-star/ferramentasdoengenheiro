# Ferramentas do Engenheiro - Radar #2: o teto de 3.350 t do Estádio Olímpico de Montreal subindo 55 m
# Representação didática (não é réplica exata): bacia oval com costelas de concreto, mastro inclinado,
# teto oval de aço de 150 x 60 m sobre 6 torres vermelhas de macacos hidráulicos (130 m x 30 m), fim de tarde.
# No PC (Blender > Scripting > console):
#   MODOS=['aereo']; ANIM=True; exec(open(r'C:\Users\User\Downloads\blender-fde\montreal_real.py', encoding='utf-8').read())
# Modos: 'aereo' (giro aéreo com o teto subindo), 'baixo' (do gramado para cima), 'raiox' (pistão na torre, para a conta)
import bpy, bmesh, math, os, time
from mathutils import Vector, Matrix

MODOS = globals().get('MODOS', ['aereo', 'baixo', 'raiox'])
MOTOR = globals().get('MOTOR', 'EEVEE')      # 'CYCLES' para teste na nuvem
ESCALA = globals().get('ESCALA', 1.0)        # 1.0 = 1920x1080; VERTICAL=True troca para 1080x1920
VERTICAL = globals().get('VERTICAL', False)
SPP = globals().get('SPP', 64)
ANIM = globals().get('ANIM', False)          # False = só o quadro-chave; True = clipe de 5 s (150 quadros)
QUADROS = globals().get('QUADROS', 150)
ALTURA = globals().get('ALTURA', 30.0)       # altura do teto no quadro-chave (m)
PASTA = globals().get('PASTA', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde', 'montreal'))
os.makedirs(PASTA, exist_ok=True)
T0 = time.time()

# ---------------- limpeza e render ----------------
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.curves, bpy.data.lights, bpy.data.cameras, bpy.data.worlds):
    for b in list(coll):
        try: coll.remove(b)
        except Exception: pass
sc = bpy.context.scene
if MOTOR == 'EEVEE':
    eng = [e.identifier for e in sc.render.bl_rna.properties['engine'].enum_items]
    sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
    ee = sc.eevee; ee.taa_render_samples = SPP
    for nome in ('use_raytracing', 'use_gtao', 'use_shadows', 'use_volumetric_shadows'):
        if hasattr(ee, nome): setattr(ee, nome, True)
    if hasattr(ee, 'volumetric_end'): ee.volumetric_end = 2000
else:
    sc.render.engine = 'CYCLES'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'
    sc.cycles.max_bounces = 6
W, H = (1080, 1920) if VERTICAL else (1920, 1080)
sc.render.resolution_x = int(W * ESCALA); sc.render.resolution_y = int(H * ESCALA)
sc.render.fps = 30
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass

# ---------------- céu de fim de tarde ----------------
wd = bpy.data.worlds.new('ceu'); sc.world = wd; wd.use_nodes = True; nt = wd.node_tree
bg = nt.nodes['Background']
SOL_ELEV, SOL_AZ = math.radians(9), math.radians(235)
try:
    sky = nt.nodes.new('ShaderNodeTexSky')
    tipos = [e.identifier for e in sky.bl_rna.properties['sky_type'].enum_items]
    for t in ('MULTIPLE_SCATTERING', 'NISHITA', 'SINGLE_SCATTERING'):
        if t in tipos: sky.sky_type = t; break
    for nome, val in (('sun_elevation', SOL_ELEV), ('sun_rotation', SOL_AZ), ('altitude', 50.0), ('air_density', 1.2), ('dust_density', 2.5)):
        if hasattr(sky, nome): setattr(sky, nome, val)
    nt.links.new(sky.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = globals().get('CEU', 0.45)
    sc.view_settings.exposure = globals().get('EXPO', -2.2) + (globals().get('AJUSTE_EEVEE', -0.9) if MOTOR == 'EEVEE' else 0)
except Exception as e:
    print('sem céu físico:', e); bg.inputs['Color'].default_value = (0.9, 0.55, 0.35, 1)

# sol
bpy.ops.object.light_add(type='SUN', location=(0, 0, 100)); sol = bpy.context.object
sol.data.energy = 6.0; sol.data.color = (1.0, 0.72, 0.48); sol.data.angle = math.radians(0.8)
sol.rotation_euler = (math.pi / 2 - SOL_ELEV, 0, SOL_AZ + math.pi / 2)
# névoa leve (perspectiva aérea)
NEVOA = globals().get('NEVOA', 0.00012)
if NEVOA:
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 400)); nv = bpy.context.object; nv.name = 'nevoa'
    nv.scale = (5000, 5000, 800); mv = bpy.data.materials.new('nevoa'); mv.use_nodes = True; tv = mv.node_tree
    tv.nodes.remove(tv.nodes['Principled BSDF']); pv = tv.nodes.new('ShaderNodeVolumePrincipled')
    pv.inputs['Density'].default_value = NEVOA; pv.inputs['Color'].default_value = (1.0, 0.85, 0.7, 1)
    tv.links.new(pv.outputs[0], tv.nodes['Material Output'].inputs['Volume']); nv.data.materials.append(mv)
    nv.visible_shadow = False

# ---------------- materiais ----------------
def mat(nome, cor, rough=0.5, metal=0.0, ruido=None, bump=0.05, emis=None, es=0.0, alpha=1.0, transm=0.0):
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emis: b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = es
    if transm and 'Transmission Weight' in b.inputs: b.inputs['Transmission Weight'].default_value = transm
    if alpha < 1: b.inputs['Alpha'].default_value = alpha
    if ruido:
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = ruido; n.inputs['Detail'].default_value = 10
        cr = t.nodes.new('ShaderNodeMapRange'); cr.inputs['To Min'].default_value = rough * 0.75; cr.inputs['To Max'].default_value = min(1, rough * 1.3)
        t.links.new(n.outputs['Fac'], cr.inputs['Value']); t.links.new(cr.outputs['Result'], b.inputs['Roughness'])
        mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['Factor'].default_value = 0.25
        mx.inputs['A'].default_value = (*cor, 1); mx.inputs['B'].default_value = (cor[0] * 0.7, cor[1] * 0.7, cor[2] * 0.68, 1)
        t.links.new(n.outputs['Fac'], mx.inputs['Factor']); t.links.new(mx.outputs['Result'], b.inputs['Base Color'])
        bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = bump
        t.links.new(n.outputs['Fac'], bu.inputs['Height']); t.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    return m

M = dict(
    concreto=mat('concreto', (0.46, 0.45, 0.43), 0.85, 0, ruido=4, bump=0.15),
    concreto_esc=mat('concreto_esc', (0.30, 0.30, 0.29), 0.9, 0, ruido=6, bump=0.2),
    arquib=mat('arquibancada', (0.28, 0.30, 0.34), 0.7, 0, ruido=30, bump=0.1),
    grama=mat('gramado_obra', (0.30, 0.29, 0.25), 0.95, 0, ruido=8, bump=0.3),
    chao=mat('asfalto', (0.16, 0.16, 0.17), 0.9, 0, ruido=12, bump=0.2),
    teto=mat('teto_aco', (0.80, 0.81, 0.83), 0.32, 0.85, ruido=3, bump=0.03),
    trelica=mat('trelica', (0.55, 0.56, 0.58), 0.4, 1.0, ruido=20),
    vidro=mat('vidro', (0.55, 0.70, 0.78), 0.05, 0.2, transm=0.6),
    vermelho=mat('mammoet_vermelho', (0.62, 0.04, 0.03), 0.38, 0.1, ruido=15, bump=0.05),
    cabo=mat('cabo', (0.12, 0.12, 0.13), 0.35, 1.0),
    predio=mat('predio', (0.55, 0.53, 0.50), 0.8, 0, ruido=2, bump=0.05),
    janela=mat('janela', (0.10, 0.12, 0.15), 0.15, 0.6, emis=(1.0, 0.75, 0.45), es=0.6),
    arvore=mat('arvore', (0.30, 0.22, 0.10), 0.9, 0, ruido=3, bump=0.3),
    azul=mat('hidraulico', (0.0, 0.56, 1.0), 0.2, 0.3, emis=(0.0, 0.56, 1.0), es=3.0, alpha=0.75),
    oleo=mat('oleo', (0.0, 0.35, 1.0), 0.1, 0, emis=(0.1, 0.5, 1.0), es=8.0),
    escuro=mat('escuro', (0.02, 0.02, 0.025), 0.8, 0),
    branco=mat('branco', (0.9, 0.9, 0.9), 0.5, 0),
)

def link(o):
    if o.name not in sc.collection.objects: sc.collection.objects.link(o)
    return o

def malha(nome, verts, faces, m, suave=True):
    me = bpy.data.meshes.new(nome); me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(nome, me); link(o); o.data.materials.append(m)
    if suave:
        for p in me.polygons: p.use_smooth = True
    return o

def caixa(tam, loc, m, rot=(0, 0, 0), nome='caixa', bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = nome
    o.scale = tam; bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m)
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bevel; bv.segments = 2
    return o

def cil(p1, p2, r, m, v=12, nome='cil'):
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=d.length, location=(p1 + p2) / 2)
    o = bpy.context.object; o.name = nome
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(m)
    return o

def elipse(a, b, ang): return a * math.cos(ang), b * math.sin(ang)

# ---------------- terreno e entorno ----------------
caixa((4000, 4000, 1), (0, 0, -0.5), M['chao'], nome='chao')
import random; random.seed(7)
verts = [(0, 0, 0.05)] + [(*elipse(520, 420, 2 * math.pi * i / 96), 0.05) for i in range(96)]
malha('parque', verts, [(0, i + 1, (i + 1) % 96 + 1) for i in range(96)], mat('parque', (0.33, 0.30, 0.20), 0.95, 0, ruido=0.6, bump=0.4))
CORES = [mat('predio%d' % k, c, 0.8, 0, ruido=2, bump=0.05) for k, c in enumerate(((0.55, 0.53, 0.50), (0.45, 0.30, 0.24), (0.62, 0.58, 0.52), (0.35, 0.36, 0.38), (0.52, 0.40, 0.30)))]
for i in range(260):  # quarteirões de Montreal ao redor (baixos, com janelas acesas)
    ang = random.uniform(0, 2 * math.pi); r = random.uniform(330, 1400)
    x, y = r * math.cos(ang), r * math.sin(ang)
    if abs(x) < 300 and abs(y) < 230: continue
    h = random.choice([8, 12, 15, 20, 26, 35, 48]) * (1.6 if r > 900 and random.random() < 0.15 else 1)
    o = caixa((random.uniform(18, 45), random.uniform(18, 45), h), (x, y, h / 2), random.choice(CORES), rot=(0, 0, random.uniform(-0.2, 0.2)), nome='predio')
    if random.random() < 0.5:
        o.data.materials.append(M['janela'])
        for p in o.data.polygons:
            if abs(p.normal.z) < 0.5 and random.random() < 0.5: p.material_index = 1
for i in range(320):  # árvores do parque (copas baixas, outono)
    ang = random.uniform(0, 2 * math.pi); r = random.uniform(240, 420)
    x, y = 1.25 * r * math.cos(ang), 0.95 * r * math.sin(ang)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(4, 7), location=(x, y, random.uniform(5, 8)))
    a = bpy.context.object; a.scale.z = 1.25; a.data.materials.append(M['arvore'])

# ---------------- bacia do estádio ----------------
AI, BI = 105, 70        # abertura (borda do anel técnico)
AA, BA = 128, 92        # borda interna da arquibancada (campo)
AE, BE = 205, 165       # pé externo das costelas
N = 128
# campo (gramado em obra, onde o teto foi montado)
verts = [(0, 0, 0.3)] + [(*elipse(AA, BA, 2 * math.pi * i / N), 0.3) for i in range(N)]
malha('campo', verts, [(0, i + 1, (i + 1) % N + 1) for i in range(N)], M['grama'])
# arquibancada em 3 lances
aneis = [(AA, BA, 0.3), (AA + 18, BA + 16, 14), (AA + 22, BA + 20, 16), (AA + 45, BA + 40, 36), (AA + 48, BA + 43, 38), (AA + 62, BA + 56, 50)]
verts, faces = [], []
for k, (a, b, z) in enumerate(aneis):
    for i in range(N): verts.append((*elipse(a, b, 2 * math.pi * i / N), z))
for k in range(len(aneis) - 1):
    for i in range(N): faces.append((k * N + i, k * N + (i + 1) % N, (k + 1) * N + (i + 1) % N, (k + 1) * N + i))
arq = malha('arquibancada', verts, faces, M['arquib'])
# casca externa: anel de concreto inclinado do topo da arquibancada até o chão
verts = [(*elipse(AA + 62, BA + 56, 2 * math.pi * i / N), 50) for i in range(N)] + [(*elipse(AE - 12, BE - 12, 2 * math.pi * i / N), 0) for i in range(N)]
malha('casca', verts, [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)], M['concreto_esc'])

# costelas (34 consoles curvos): sobem do pé externo e se debruçam sobre a abertura
def costela(ang):
    x0, y0 = elipse(AE, BE, ang); x1, y1 = elipse(AI + 6, BI + 6, ang)
    cv = bpy.data.curves.new('costela', 'CURVE'); cv.dimensions = '3D'
    sp = cv.splines.new('BEZIER'); sp.bezier_points.add(1)
    p0, p1 = sp.bezier_points
    p0.co = (x0, y0, 0); p0.handle_left = (x0, y0, -5); p0.handle_right = (x0 + (x1 - x0) * 0.12, y0 + (y1 - y0) * 0.12, 48)
    p1.co = (x1, y1, 58); p1.handle_left = (x1 + (x0 - x1) * 0.45, y1 + (y0 - y1) * 0.45, 66); p1.handle_right = (x1, y1, 58)
    cv.bevel_mode = 'PROFILE'; cv.bevel_depth = 3.2; cv.bevel_resolution = 0; cv.use_fill_caps = True
    o = bpy.data.objects.new('costela', cv); link(o); o.data.materials.append(M['concreto'])
    tg = o.modifiers.new('esp', 'SOLIDIFY')
    return o
for i in range(34): costela(2 * math.pi * (i + 0.5) / 34)
# anel técnico (aço) na borda da abertura
bpy.ops.curve.primitive_bezier_circle_add(radius=1, location=(0, 0, 58)); ring = bpy.context.object
ring.data.dimensions = '3D'; ring.scale = (AI + 6, BI + 6, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True, properties=False); ring.data.bevel_depth = 2.4; ring.data.materials.append(M['trelica']); ring.name = 'anel_tecnico'

# mastro inclinado (a torre de Montreal) na ponta do eixo maior
mb = (-AE - 10, 0, 0); ang_m = math.radians(45); Lm = 233
topo = (mb[0] + Lm * math.cos(ang_m), 0, Lm * math.sin(ang_m))
bm = bmesh.new()
for k, (s, t) in enumerate(((0.0, 1.0), (1.0, 0.35))):
    pass
mastro_pts = []
for s in (0.0, 0.25, 0.5, 0.75, 1.0):
    c = Vector(mb).lerp(Vector(topo), s); w = 28 * (1 - 0.55 * s); d = 16 * (1 - 0.5 * s)
    mastro_pts.append((c, w, d))
verts, faces = [], []
dirx = (Vector(topo) - Vector(mb)).normalized(); perp = Vector((-dirx.z, 0, dirx.x))
for k, (c, w, d) in enumerate(mastro_pts):
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        p = c + perp * (sx * d / 2) + Vector((0, sy * w / 2, 0)); verts.append(tuple(p))
for k in range(len(mastro_pts) - 1):
    for i in range(4): faces.append((k * 4 + i, k * 4 + (i + 1) % 4, (k + 1) * 4 + (i + 1) % 4, (k + 1) * 4 + i))
faces.append(tuple(range(len(verts) - 4, len(verts))))
mastro = malha('mastro', verts, faces, M['concreto'], suave=False)
bv = mastro.modifiers.new('bv', 'BEVEL'); bv.width = 1.5; bv.segments = 3
# observatório no topo
caixa((26, 30, 14), (topo[0] - 4, 0, topo[2] - 2), M['vidro'], rot=(0, -ang_m * 0.3, 0), nome='observatorio')

# ---------------- teto novo + torres ----------------
RA, RB = 75, 30   # 150 x 60 m
teto = bpy.data.objects.new('TETO', None); link(teto)
def peca(o):
    o.parent = teto; return o
# casca do teto: oval levemente abaulada, com anel de vidro na borda
NT, NR = 96, 10
verts, faces = [], []
for j in range(NR + 1):
    s = j / NR
    for i in range(NT):
        x, y = elipse(RA * s, RB * s, 2 * math.pi * i / NT); verts.append((x, y, 4.0 * (1 - s * s)))
for j in range(NR):
    for i in range(NT): faces.append((j * NT + i, j * NT + (i + 1) % NT, (j + 1) * NT + (i + 1) % NT, (j + 1) * NT + i))
casca = peca(malha('teto_casca', verts, faces, M['teto']))
sd = casca.modifiers.new('esp', 'SOLIDIFY'); sd.thickness = 0.6
# faixa de vidro em volta
verts = [(*elipse(RA, RB, 2 * math.pi * i / NT), 0) for i in range(NT)] + [(*elipse(RA + 6, RB + 6, 2 * math.pi * i / NT), -1.2) for i in range(NT)]
peca(malha('teto_vidro', verts, [(i, (i + 1) % NT, NT + (i + 1) % NT, NT + i) for i in range(NT)], M['vidro']))
# treliças radiais e anéis por baixo (o que se vê do gramado)
for i in range(32):
    a = 2 * math.pi * i / 32; x, y = elipse(RA + 5, RB + 5, a)
    peca(cil((0, 0, -0.5), (x, y, -2.5), 0.6, M['trelica'], nome='radial'))
    peca(cil((x * 0.5, y * 0.5, -1.5), (x, y, -3.8), 0.35, M['trelica'], nome='diag'))
for s in (0.35, 0.65, 0.95):
    bpy.ops.curve.primitive_bezier_circle_add(radius=1, location=(0, 0, -2.2)); c = bpy.context.object
    c.data.dimensions = '3D'; c.scale = ((RA + 5) * s, (RB + 5) * s, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True, properties=False); c.data.bevel_depth = 0.5; c.data.materials.append(M['trelica']); peca(c)

TORRES = [(x, y) for x in (-65, 0, 65) for y in (-15, 15)]
MOD = 3.0  # módulo da treliça (m)
def torre(x, y):
    # módulo de treliça vermelho (4 pernas + travamentos) repetido com Array até o teto
    tam = 4.0; meio = tam / 2; parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(cil((sx * meio, sy * meio, 0), (sx * meio, sy * meio, MOD), 0.28, M['vermelho'], v=8))
    for (a, b) in [((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))]:
        parts.append(cil((a[0] * meio, a[1] * meio, MOD), (b[0] * meio, b[1] * meio, MOD), 0.14, M['vermelho'], v=6))
        parts.append(cil((a[0] * meio, a[1] * meio, 0), (b[0] * meio, b[1] * meio, MOD), 0.1, M['vermelho'], v=6))
    for p in parts: p.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); o = bpy.context.object
    o.name = 'torre'; o.location = (x, y, 0.3)
    ar = o.modifiers.new('arr', 'ARRAY'); ar.use_relative_offset = False; ar.use_constant_offset = True
    ar.constant_offset_displace = (0, 0, MOD); ar.count = 2
    bpy.ops.object.select_all(action='DESELECT')
    # cabeça da torre (caixa de macacos) que acompanha o teto
    cab = caixa((6.5, 6.5, 3.0), (x, y, 0), M['vermelho'], nome='cabeca', bevel=0.15)
    base = caixa((9, 9, 1.2), (x, y, 0.9), M['concreto_esc'], nome='sapata')
    return o, cab
torres = [torre(x, y) for x, y in TORRES]

# cabos de estabilização (strand jacks diagonais) do teto até o chão
CABOS = []
for (x, y) in ((-80, -28), (80, -28), (-80, 28), (80, 28), (0, -38), (0, 38)):
    cv = bpy.data.curves.new('cabo', 'CURVE'); cv.dimensions = '3D'; sp = cv.splines.new('POLY'); sp.points.add(1)
    cv.bevel_depth = 0.12; o = bpy.data.objects.new('cabo', cv); link(o); o.data.materials.append(M['cabo'])
    CABOS.append((sp, (x, y)))
# guindastes de esteira na borda (escala)
def guindaste(x, y, rot):
    g = bpy.data.objects.new('guindaste', None); link(g); g.location = (x, y, 0.3); g.rotation_euler.z = rot
    for p in (caixa((14, 8, 4), (0, 0, 2.5), M['escuro']), caixa((9, 7, 6), (0, 0, 7.5), M['branco'])):
        p.parent = g
    lanca = cil((3, 0, 9), (3 + 48 * math.cos(math.radians(68)), 0, 9 + 48 * math.sin(math.radians(68))), 0.9, M['branco'], v=4)
    lanca.parent = g
guindaste(-150, -60, 0.4); guindaste(140, 70, 3.5)
# carretas no gramado (escala humana)
for (x, y) in ((-30, 50), (-20, 52), (40, -48)):
    caixa((12, 2.6, 3.2), (x, y, 1.9), M['branco'], nome='carreta', bevel=0.1)

def pos_teto(z):
    teto.location = (0, 0, z)
    for o, cab in torres:
        n = max(2, int((z - 3) / MOD)); o.modifiers['arr'].count = n
        cab.location.z = z - 1.8
    for sp, (x, y) in CABOS:
        sp.points[0].co = (x * 0.92, y * 0.92, z - 2, 1); sp.points[1].co = (x * 1.35, y * 1.35, 0.3, 1)

# ---------------- raio-X do pistão (cena da conta) ----------------
def raiox_pistao(x, y, z):
    cil((x, y, z - 9), (x, y, z - 2.5), 1.6, M['azul'], v=48, nome='camisa')
    cil((x, y, z - 8.6), (x, y, z - 5.0), 1.45, M['oleo'], v=48, nome='oleo')
    cil((x, y, z - 5.0), (x, y, z - 1.0), 0.9, M['trelica'], v=32, nome='haste')

# ---------------- câmeras e render ----------------
def camera(loc, alvo, lente):
    cd = bpy.data.cameras.new('cam'); cd.lens = lente; cd.clip_end = 6000; cd.clip_start = 0.5
    c = bpy.data.objects.new('cam', cd); link(c); c.location = loc
    c.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.camera = c
    return c

def render(nome):
    sc.render.filepath = os.path.join(PASTA, nome); sc.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True); print('ok', nome, round(time.time() - T0), 's')

for modo in MODOS:
    for o in [o for o in sc.objects if o.type == 'CAMERA']: bpy.data.objects.remove(o, do_unlink=True)
    if modo == 'aereo':
        pos_teto(globals().get('ALT_AEREO', 46.0))
        cam = camera((-250, -300, 150), (0, 0, 38), 40 if not VERTICAL else 26)
        if ANIM:
            # quadro a quadro, sem handler: a torre cresce junto e a cabeça fica sempre sob o teto
            sc.render.image_settings.file_format = 'PNG'
            for f in range(1, QUADROS + 1):
                t = (f - 1) / max(1, QUADROS - 1); t = t * t * (3 - 2 * t)
                z = 8 + (55 - 8) * t; ang = -0.15 + 0.30 * t
                pos_teto(z)
                p = Matrix.Rotation(ang, 4, 'Z') @ Vector((-250, -300, 150)); cam.location = p
                cam.rotation_euler = (Vector((0, 0, 38)) - p).to_track_quat('-Z', 'Y').to_euler()
                bpy.context.view_layer.update()
                sc.render.filepath = os.path.join(PASTA, 'aereo_%04d.png' % f)
                bpy.ops.render.render(write_still=True)
            print('ok clipe aereo', round(time.time() - T0), 's')
        else:
            render('aereo')
    elif modo == 'baixo':
        pos_teto(ALTURA)
        cam = camera((-40, -62, 1.7), (10, 0, ALTURA + 4), 16 if not VERTICAL else 12)
        if ANIM:
            # quadro a quadro: o teto sobe os últimos metros e a câmera avança devagar
            sc.render.image_settings.file_format = 'PNG'
            for f in range(1, QUADROS + 1):
                t = (f - 1) / max(1, QUADROS - 1); t = t * t * (3 - 2 * t)
                pos_teto(ALTURA - 6 + 6 * t)
                p = Vector((-40 + 8 * t, -62 + 6 * t, 1.7 + 0.6 * t)); cam.location = p
                cam.rotation_euler = (Vector((10, 0, ALTURA + 4)) - p).to_track_quat('-Z', 'Y').to_euler()
                bpy.context.view_layer.update()
                sc.render.filepath = os.path.join(PASTA, 'baixo_%04d.png' % f); bpy.ops.render.render(write_still=True)
            print('ok clipe baixo', round(time.time() - T0), 's')
        else:
            render('baixo')
    elif modo == 'raiox':
        pos_teto(ALTURA)
        x, y = TORRES[1]
        raiox_pistao(x, y, ALTURA)
        for o, cab in torres:
            if tuple(o.location[:2]) == (x, y): cab.hide_render = True
        for nome in ('concreto', 'concreto_esc', 'arquibancada', 'teto_aco', 'trelica', 'mammoet_vermelho'):
            b = bpy.data.materials[nome].node_tree.nodes['Principled BSDF']
            c0 = b.inputs['Base Color'].default_value; b.inputs['Base Color'].default_value = (c0[0] * 0.35, c0[1] * 0.35, c0[2] * 0.35, 1)
        sc.view_settings.exposure -= 0.6
        cam = camera((x - 12, y - 14, ALTURA - 7), (x, y, ALTURA - 5.5), 32 if not VERTICAL else 22)
        if ANIM:
            # quadro a quadro: órbita lenta em volta do pistão
            sc.render.image_settings.file_format = 'PNG'
            alvo = Vector((x, y, ALTURA - 5.5)); r0 = Vector((-12, -14, -1.5))
            for f in range(1, QUADROS + 1):
                t = (f - 1) / max(1, QUADROS - 1); t = t * t * (3 - 2 * t)
                p = alvo + Matrix.Rotation(-0.35 + 0.7 * t, 4, 'Z') @ r0; cam.location = p
                cam.rotation_euler = (alvo - p).to_track_quat('-Z', 'Y').to_euler()
                bpy.context.view_layer.update()
                sc.render.filepath = os.path.join(PASTA, 'raiox_%04d.png' % f); bpy.ops.render.render(write_still=True)
            print('ok clipe raiox', round(time.time() - T0), 's')
        else:
            render('raiox')
print('fim', round(time.time() - T0), 's')
