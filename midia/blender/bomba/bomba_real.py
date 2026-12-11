# Ferramentas do Engenheiro - portfólio "vídeo 3D técnico para empresas"
# Conjunto motobomba centrífuga (sucção axial, descarga tangencial) com geometria de engenharia:
#   rotor fechado com 6 pás curvadas para trás (espiral logarítmica, beta2 ~ 22 graus),
#   voluta em espiral com área crescendo linearmente, lingueta, bocal difusor, flanges com furação,
#   câmara de selagem com selo mecânico (mola, face de carbono, sede cerâmica), cavalete de mancais
#   com rolamentos de esferas, acoplamento de garras, motor aletado, base em perfil U.
# Corte em quadrante (Y>0, Z>0) na carcaça, no cavalete e na capa frontal do rotor.
# Uso no PC: exec(open(r'C:\Users\User\Downloads\blender-fde\bomba_real.py', encoding='utf-8').read())
# Na nuvem (teste):  python bomba_real.py  (com o módulo bpy)
import bpy, bmesh, math, os, time
from mathutils import Vector, Matrix

G = globals()
MODOS = G.get('MODOS', ['geral', 'corte', 'rotor', 'mancal'])
MOTOR = G.get('MOTOR', 'EEVEE')
ESCALA = G.get('ESCALA', 1.0)
SPP = G.get('SPP', 64)
LARG, ALT = G.get('LARG', 1920), G.get('ALT', 1080)
PASTA = G.get('PASTA', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde'))
ANIMAR = G.get('ANIMAR', False)
os.makedirs(PASTA, exist_ok=True)
T0 = time.time()
TAU = 2 * math.pi

# ---------------- limpeza (sem read_factory_settings: fecharia a interface) ----------------
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.curves, bpy.data.lights, bpy.data.cameras, bpy.data.worlds, bpy.data.images):
    for b in list(coll):
        try: coll.remove(b)
        except Exception: pass
sc = bpy.context.scene
if MOTOR == 'EEVEE':
    eng = [e.identifier for e in sc.render.bl_rna.properties['engine'].enum_items]
    sc.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in eng else 'BLENDER_EEVEE'
    ee = sc.eevee; ee.taa_render_samples = SPP
    for nome in ('use_raytracing', 'use_gtao', 'use_shadows'):
        if hasattr(ee, nome): setattr(ee, nome, True)
    if hasattr(ee, 'ray_tracing_options'):
        try: ee.ray_tracing_options.resolution_scale = '1'
        except Exception: pass
else:
    sc.render.engine = 'CYCLES'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'
sc.render.resolution_x = int(LARG * ESCALA); sc.render.resolution_y = int(ALT * ESCALA)
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass
sc.render.fps = 30
if MOTOR == 'EEVEE':
    sc.view_settings.exposure = G.get('AJUSTE_EEVEE', -0.8)   # EEVEE sai mais claro que o Cycles

# ---------------- mundo: estúdio escuro com faixas para o metal refletir ----------------
wd = bpy.data.worlds.new('estudio'); sc.world = wd; wd.use_nodes = True
nt = wd.node_tree; bg = nt.nodes['Background']; bg.inputs[0].default_value = (0.012, 0.014, 0.018, 1); bg.inputs[1].default_value = 1.0
tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); rmp = nt.nodes.new('ShaderNodeValToRGB')
el = rmp.color_ramp.elements
el[0].position = 0.0; el[0].color = (0.02, 0.02, 0.025, 1); el[1].position = 1.0; el[1].color = (0.05, 0.05, 0.06, 1)
for p, c in ((0.55, (0.03, 0.03, 0.035, 1)), (0.62, (1.6, 1.55, 1.5, 1)), (0.66, (0.03, 0.03, 0.035, 1)), (0.80, (0.03, 0.03, 0.035, 1)), (0.86, (0.9, 0.95, 1.1, 1)), (0.90, (0.04, 0.04, 0.05, 1))):
    e = el.new(p); e.color = c
nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], rmp.inputs['Fac'])
bg2 = nt.nodes.new('ShaderNodeBackground'); nt.links.new(rmp.outputs['Color'], bg2.inputs['Color']); bg2.inputs['Strength'].default_value = 0.6
lp = nt.nodes.new('ShaderNodeLightPath'); mx = nt.nodes.new('ShaderNodeMixShader')
nt.links.new(lp.outputs['Is Camera Ray'], mx.inputs['Fac']); nt.links.new(bg2.outputs[0], mx.inputs[1]); nt.links.new(bg.outputs[0], mx.inputs[2])
nt.links.new(mx.outputs[0], nt.nodes['World Output'].inputs['Surface'])

# ---------------- materiais (PBR simples; a qualidade vem da geometria) ----------------
def mat(name, base, rough=0.5, metal=0.0, noise=None, bump=0.03, coat=0.0, emis=None, es=0.0, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*base, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if coat and 'Coat Weight' in b.inputs: b.inputs['Coat Weight'].default_value = coat
    if emis: b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = es
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha
        if hasattr(m, 'surface_render_method'): m.surface_render_method = 'BLENDED'
    if noise:
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = noise; n.inputs['Detail'].default_value = 10
        r = t.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = rough * 0.75; r.inputs['To Max'].default_value = min(1, rough * 1.3)
        t.links.new(n.outputs['Fac'], r.inputs['Value']); t.links.new(r.outputs['Result'], b.inputs['Roughness'])
        if bump:
            bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = bump
            t.links.new(n.outputs['Fac'], bu.inputs['Height']); t.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    return m

M = dict(
    carcaca=mat('carcaca_pintada', (0.025, 0.085, 0.20), 0.42, 0.0, noise=40, bump=0.05, coat=0.25),
    interno=mat('ferro_fundido_interno', (0.20, 0.19, 0.18), 0.75, 0.6, noise=180, bump=0.25),
    corte=mat('face_de_corte', (0.85, 0.30, 0.06), 0.35, 0.85, noise=300, bump=0.02),
    bronze=mat('bronze_rotor', (0.80, 0.52, 0.28), 0.22, 1.0, noise=150, bump=0.01),
    aco=mat('aco_polido', (0.78, 0.78, 0.80), 0.12, 1.0, noise=200, bump=0.005),
    aco_esc=mat('aco_oxidado', (0.12, 0.12, 0.13), 0.35, 1.0, noise=80),
    rolam=mat('aco_rolamento', (0.85, 0.85, 0.87), 0.06, 1.0),
    latao=mat('gaiola_latao', (0.75, 0.58, 0.25), 0.3, 1.0),
    carbono=mat('carbono', (0.03, 0.03, 0.03), 0.25, 0.0),
    ceramica=mat('ceramica', (0.92, 0.91, 0.88), 0.18, 0.0),
    mola=mat('mola_inox', (0.70, 0.70, 0.72), 0.2, 1.0),
    motor=mat('motor_cinza', (0.10, 0.11, 0.12), 0.40, 0.0, noise=35, bump=0.04, coat=0.2),
    base=mat('base_pintada', (0.09, 0.09, 0.10), 0.5, 0.0, noise=25, bump=0.06),
    borracha=mat('borracha', (0.015, 0.015, 0.015), 0.85),
    aranha=mat('elastomero', (0.85, 0.42, 0.02), 0.55),
    parafuso=mat('parafuso_zincado', (0.62, 0.62, 0.58), 0.3, 1.0, noise=60),
    vidro=mat('visor_oleo', (0.9, 0.95, 1.0), 0.05, 0.0, alpha=0.25),
    oleo=mat('oleo', (0.55, 0.32, 0.03), 0.1, 0.0),
    piso=mat('piso_estudio', (0.012, 0.013, 0.015), 0.45, 0.0, noise=3, bump=0.0),
    fluxo=mat('fluxo', (0.03, 0.30, 1.0), 0.3, 0.0, emis=(0.02, 0.30, 1.0), es=1.3),
)

# ---------------- utilitários de malha ----------------
def objeto(nome, verts, faces, m, smooth=True, ang=40):
    me = bpy.data.meshes.new(nome); me.from_pydata([tuple(v) for v in verts], [], faces); me.validate(); me.update()
    o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o)
    o.data.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth = True
        if hasattr(me, 'set_sharp_from_angle'): me.set_sharp_from_angle(angle=math.radians(ang))
        else:
            try: me.use_auto_smooth = True; me.auto_smooth_angle = math.radians(ang)
            except Exception: pass
    return o

def normais_para_fora(o):
    """Sólidos fechados: normais para fora (o booleano EXACT depende disso)."""
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(o.data); bm.free(); o.data.update()

def P(x, r, phi):  # coordenadas cilíndricas do eixo X (eixo do conjunto)
    return Vector((x, r * math.cos(phi), r * math.sin(phi)))

def revolve(nome, perfil, m, n=128, a0=0.0, a1=TAU, fechado=True, smooth=True, ang=40, tampa=False):
    """perfil: lista (r, x) fechada (ou aberta) girada em torno do eixo X."""
    full = abs(a1 - a0 - TAU) < 1e-9
    k = len(perfil); steps = n if full else n + 1
    verts = []
    for i in range(steps):
        a = a0 + (a1 - a0) * i / n
        verts += [P(x, r, a) for r, x in perfil]
    faces = []
    segs = k if fechado else k - 1
    for i in range(n):
        i2 = (i + 1) % steps if full else i + 1
        for j in range(segs):
            j2 = (j + 1) % k
            faces.append((i * k + j, i * k + j2, i2 * k + j2, i2 * k + j))
    if tampa and not full:
        faces.append(tuple(range(k))[::-1]); faces.append(tuple(range(n * k, n * k + k)))
    o = objeto(nome, verts, faces, m, smooth, ang)
    if fechado and (full or tampa): normais_para_fora(o)
    return o

def anel(nome, ri, re, x0, x1, m, n=128, **kw):
    return revolve(nome, [(ri, x0), (re, x0), (re, x1), (ri, x1)], m, n, smooth=True, ang=30, **kw)

def cilindro_eixo(nome, r, x0, x1, m, n=96):
    return revolve(nome, [(0.0, x0), (r, x0), (r, x1), (0.0, x1)], m, n, ang=30)

def caixa(nome, c, s, m, bev=0.004, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c); o = bpy.context.object; o.name = nome
    o.scale = s; o.rotation_euler = rot
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bev:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bev; md.segments = 3; md.limit_method = 'ANGLE'
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    try: o.modifiers.new('wn', 'WEIGHTED_NORMAL').keep_sharp = True
    except Exception: pass
    return o

def cil(nome, r, h, c, m, eixo='Z', v=48, bev=0.002):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=h, location=c); o = bpy.context.object; o.name = nome
    if eixo == 'X': o.rotation_euler = (0, math.radians(90), 0)
    elif eixo == 'Y': o.rotation_euler = (math.radians(90), 0, 0)
    if bev:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bev; md.segments = 2; md.limit_method = 'ANGLE'
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    try: o.modifiers.new('wn', 'WEIGHTED_NORMAL').keep_sharp = True
    except Exception: pass
    return o

def porca_sextavada(nome, c, s, h, m, eixo='Z'):
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=s, depth=h, location=c); o = bpy.context.object; o.name = nome
    if eixo == 'X': o.rotation_euler = (0, math.radians(90), 0)
    elif eixo == 'Y': o.rotation_euler = (math.radians(90), 0, 0)
    md = o.modifiers.new('bev', 'BEVEL'); md.width = s * 0.12; md.segments = 2
    o.data.materials.append(m); return o

def flange(nome, x0, x1, ri, re, rfuros, nfuros, m, centro=(0, 0, 0), eixo='X', parafusos=True):
    """Flange com ressalto e furação; construída no eixo X e depois girada para o eixo pedido."""
    rf = (re + ri) / 2
    perfil = [(ri, x0), (re, x0), (re, x1 - 0.004), (re - 0.004, x1), (rf + 0.01, x1), (rf + 0.01, x1 + 0.002), (ri, x1 + 0.002)]
    o = revolve(nome, perfil, m, 128, ang=35)
    objs = [o]
    if parafusos:
        for k in range(nfuros):
            a = TAU * (k + 0.5) / nfuros
            if eixo == 'X' and centro == (0, 0, 0) and no_corte(a, x1): continue
            if eixo == 'Z' and math.sin(a) < -0.05: continue
            pc = P(x1 + 0.012, rfuros, a)
            b = porca_sextavada(nome + '_porca%d' % k, pc, 0.014, 0.014, M['parafuso'], 'X')
            pt = P(x1 + 0.024, rfuros, a); s = cil(nome + '_prisioneiro%d' % k, 0.007, 0.03, pt, M['parafuso'], 'X', 16, 0.001)
            pc2 = P(x0 - 0.008, rfuros, a); b2 = porca_sextavada(nome + '_porcab%d' % k, pc2, 0.014, 0.014, M['parafuso'], 'X')
            objs += [b, s, b2]
    # orienta
    R = Matrix.Identity(4)
    if eixo == 'Z': R = Matrix.Rotation(-math.pi / 2, 4, 'Y')
    T = Matrix.Translation(Vector(centro))
    for ob in objs: ob.matrix_world = T @ R @ ob.matrix_world
    return objs

PECAS = {}  # nome -> objeto (para o corte)
def no_corte(a, x=0.0):
    """True se o ângulo (em torno do eixo X) cai no quadrante removido (Y>0, Z>0) dentro do trecho cortado."""
    a = a % TAU
    return -0.52 < x < 0.50 and 0.0 < a < math.pi / 2
def reg(grupo, *objs):
    for o in objs:
        if isinstance(o, (list, tuple)): reg(grupo, *o)
        else: PECAS.setdefault(grupo, []).append(o)

# =====================================================================
# 1) ROTOR fechado
# =====================================================================
R1, R2 = 0.064, 0.160          # raio de entrada das pás e de saída do rotor [m]
B1, B2 = 0.044, 0.022          # largura da passagem na entrada e na saída
REYE = 0.060                   # raio do olho (bocal de entrada do rotor)
Z_PAS = 6
BETA1, BETA2 = math.radians(18), math.radians(24)
def b_de(r): return B1 + (B2 - B1) * (r - R1) / (R2 - R1)

# perfil interno da capa frontal (r, x): do olho até a saída, com o "pescoço" do anel de desgaste
capa_int = [(REYE, B1 + 0.030), (REYE + 0.002, B1 + 0.012), (REYE + 0.006, B1 + 0.004)]
for i in range(16):
    r = R1 + 0.006 + (R2 - R1 - 0.006) * i / 15
    capa_int.append((r, b_de(r)))
ESP_CAPA = 0.006
capa_ext = [(r + (0.006 if i < 3 else 0), x + ESP_CAPA) for i, (r, x) in enumerate(capa_int)]
perfil_capa = capa_int + [(R2, B2 + ESP_CAPA)] + capa_ext[::-1][1:]
capa_frontal = revolve('rotor_capa_frontal', perfil_capa, M['bronze'], 160, ang=45)

# capa traseira + cubo
perfil_tras = [(0.026, -0.040), (0.046, -0.040), (0.050, -0.020), (0.070, -0.009), (R2, -0.008), (R2, 0.0), (0.050, 0.0),
               (0.040, 0.020), (0.040, B1 + 0.010), (0.026, B1 + 0.010)]
capa_tras = revolve('rotor_capa_traseira', perfil_tras, M['bronze'], 160, ang=45)
# furos de balanceamento na capa traseira (aparecem como pequenos discos escuros)
for k in range(Z_PAS):
    a = TAU * (k + 0.5) / Z_PAS
    cil('rotor_furo_bal%d' % k, 0.0055, 0.0005, P(-0.0083, 0.085, a), M['aco_esc'], 'X', 20, 0)

# pás: espiral com ângulo variando de beta1 a beta2, espessura 5 mm, arredondada nas pontas
def pa(k):
    n = 40; esp = 0.005; verts = []; faces = []
    phi = TAU * k / Z_PAS; rs = [R1 + (R2 - R1) * (i / (n - 1)) ** 1.0 for i in range(n)]
    phis = [phi]
    for i in range(1, n):
        r0, r1 = rs[i - 1], rs[i]; beta = BETA1 + (BETA2 - BETA1) * (i / (n - 1))
        phis.append(phis[-1] + (r1 - r0) / (r1 * math.tan(beta)))  # curvada para trás (rotação no sentido de phi decrescente)
    for i, (r, ph) in enumerate(zip(rs, phis)):
        t = esp * (0.55 + 0.45 * math.sin(math.pi * min(1, i / (n - 1) * 1.15)))  # mais fina nas pontas
        d = t / (2 * r); x1 = b_de(r) + 0.0008
        verts += [P(-0.0005, r, ph - d), P(-0.0005, r, ph + d), P(x1, r, ph + d), P(x1, r, ph - d)]
    for i in range(n - 1):
        a, b = i * 4, (i + 1) * 4
        for j in range(4):
            faces.append((a + j, a + (j + 1) % 4, b + (j + 1) % 4, b + j))
    faces.append((3, 2, 1, 0)); faces.append(tuple((n - 1) * 4 + j for j in range(4)))
    o = objeto('rotor_pa%d' % k, verts, faces, M['bronze'], True, 50)
    md = o.modifiers.new('bev', 'BEVEL'); md.width = 0.0012; md.segments = 2; md.limit_method = 'ANGLE'
    return o
pas = [pa(k) for k in range(Z_PAS)]
porca_rotor = revolve('rotor_porca_cega', [(0.0, B1 + 0.010), (0.030, B1 + 0.010), (0.030, B1 + 0.024), (0.024, B1 + 0.034), (0.012, B1 + 0.040), (0.0, B1 + 0.042)], M['aco'], 6, ang=20)
porca_rotor.modifiers.new('bev', 'BEVEL').width = 0.002
rotor = [capa_frontal, capa_tras, porca_rotor] + pas + [o for o in bpy.data.objects if o.name.startswith('rotor_furo')]

# =====================================================================
# 2) VOLUTA (carcaça espiral), lingueta e bocal de descarga
# =====================================================================
R3 = 0.172                 # raio da base da voluta (folga radial ~ 7% de R2)
XM = 0.011                 # plano médio do canal
H = 0.030                  # meia-largura da garganta (entre as paredes laterais)
A0, A1 = 0.031, 0.072      # raio da seção da voluta: lingueta -> fim
ESPV = 0.013               # espessura de parede (ferro fundido)
NV, NA = 180, 44           # estações ao longo da espiral / pontos no arco da seção

def secao(a, rcen, esp=0.0):
    """Perfil 'buraco de fechadura' (r, x): garganta reta + círculo. esp>0 dá o contorno externo."""
    aa = a + esp; h = H + esp; r4 = R2 + 0.008 - (0 if esp == 0 else 0)
    al = math.asin(min(0.999, h / aa))
    ri = rcen - aa * math.cos(al)
    pts = [(r4, XM - h)]
    for i in range(NA):
        psi = math.pi + al + (TAU - 2 * al) * i / (NA - 1)
        pts.append((rcen + aa * math.cos(psi), XM + aa * math.sin(psi)))
    pts.append((r4, XM + h))
    return pts

def volute():
    vi, vo, faces = [], [], []
    k = NA + 2
    for i in range(NV + 1):
        s = i / NV; ph = math.pi - TAU * s
        a = A0 + (A1 - A0) * s; rc = R3 + a
        vi += [P(x, r, ph) for r, x in secao(a, rc)]
        vo += [P(x, r, ph) for r, x in secao(a, rc, ESPV)]
    verts = vi + vo; off = len(vi)
    for i in range(NV):
        for j in range(k - 1):
            a, b, c, d = i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j
            faces.append((a, d, c, b))                                  # superfície interna
            faces.append((off + a, off + b, off + c, off + d))          # externa
        # bordas abertas na garganta (ligam interna e externa ao longo da espiral)
        for j in (0, k - 1):
            a, d = i * k + j, (i + 1) * k + j
            faces.append((a, off + a, off + d, d) if j == 0 else (a, d, off + d, off + a))
    # tampa na lingueta (início)
    for j in range(k - 1):
        faces.append((j, j + 1, off + j + 1, off + j))
    return objeto('voluta', verts, faces, M['carcaca'], True, 35)
voluta = volute()
# o lado de dentro da voluta é ferro fundido cru: segundo material nas faces internas
voluta.data.materials.append(M['interno'])
nk = NA + 2
for p in voluta.data.polygons:
    if all(v < (NV + 1) * nk for v in p.vertices): p.material_index = 1

# paredes laterais (tampa de sucção e tampa traseira), coladas à garganta da voluta
RW = R2 + 0.008
tampa_succao = revolve('tampa_succao', [(0.073, XM + H), (RW, XM + H), (RW, XM + H + ESPV), (0.090, XM + H + ESPV), (0.088, XM + H + 0.030), (0.073, XM + H + 0.030)], M['carcaca'], 160, ang=35)
tampa_tras = revolve('tampa_traseira', [(0.052, XM - H), (RW, XM - H), (RW, XM - H - ESPV), (0.090, XM - H - ESPV), (0.090, -0.150), (0.075, -0.150), (0.075, -0.040), (0.052, -0.040)], M['carcaca'], 160, ang=35)
for o in (tampa_succao, tampa_tras):
    o.data.materials.append(M['interno'])

# bocal de sucção com redução e flange (DN 150 -> olho)
X_SUC0 = XM + H + 0.030
bocal_suc = revolve('bocal_succao', [(0.073, X_SUC0), (0.088, X_SUC0), (0.098, X_SUC0 + 0.10), (0.098, 0.30), (0.083, 0.30), (0.083, X_SUC0 + 0.10)], M['carcaca'], 160, ang=35)
bocal_suc.data.materials.append(M['interno'])
fl_suc = flange('flange_succao', 0.30, 0.326, 0.083, 0.150, 0.124, 8, M['carcaca'])

# bocal de descarga: tangente ao fim da espiral, sobe em +Z, cone difusor e flange DN 100
RC1 = R3 + A1
def bocal_desc():
    n_s, n_a = 24, 96; verts, faces = [], []
    for i in range(n_s + 1):
        t = i / n_s; z = 0.0 + 0.30 * t
        ri = A1 * (1 - t) + 0.066 * t; ro = ri + ESPV
        for a in range(n_a):
            q = TAU * a / n_a
            verts.append(Vector((XM + ro * math.sin(q), -RC1 + ro * math.cos(q), z)))
        for a in range(n_a):
            q = TAU * a / n_a
            verts.append(Vector((XM + ri * math.sin(q), -RC1 + ri * math.cos(q), z)))
    k = 2 * n_a
    for i in range(n_s):
        for a in range(n_a):
            a2 = (a + 1) % n_a
            faces.append((i * k + a, i * k + a2, (i + 1) * k + a2, (i + 1) * k + a))
            faces.append((i * k + n_a + a, (i + 1) * k + n_a + a, (i + 1) * k + n_a + a2, i * k + n_a + a2))
    return objeto('bocal_descarga', verts, faces, M['carcaca'], True, 35)
bocal_d = bocal_desc()
fl_desc = flange('flange_descarga', 0.30, 0.326, 0.066, 0.135, 0.108, 8, M['carcaca'], centro=(XM, -RC1, 0), eixo='Z')
# a flange foi construída no eixo X: depois da rotação ela fica em z = 0.30..0.326, centrada no bocal
for o in fl_desc:
    o.location.x += 0; o.location.z += 0

# pés da carcaça e nervuras
Z_BASE = -0.330
pe_carc = [caixa('pe_carcaca_%d' % i, (XM, y, -0.305), (0.10, 0.085, 0.050), M['carcaca'], 0.004) for i, y in enumerate((-0.17, 0.17))]
nerv = [caixa('nervura_%d' % i, (XM, y, -0.265), (0.018, 0.02, 0.10), M['carcaca'], 0.003) for i, y in enumerate((-0.17, 0.17))]
# bujão de dreno e de escorva
cil('bujao_dreno', 0.012, 0.03, (XM, 0, -(R3 + 2 * (A0 + (A1 - A0) * 0.75)) - 0.012), M['parafuso'], 'Z', 6, 0.001)

# parafusos da tampa traseira (unem tampa e voluta)
for k in range(12):
    a = TAU * (k + 0.5) / 12
    if no_corte(a): continue
    porca_sextavada('paraf_tampa%d' % k, P(XM - H - ESPV - 0.007, 0.205, a), 0.011, 0.012, M['parafuso'], 'X')

# =====================================================================
# 3) EIXO, SELO MECÂNICO, CAVALETE DE MANCAIS, ROLAMENTOS
# =====================================================================
eixo = revolve('eixo', [(0.0, -0.700), (0.019, -0.700), (0.019, -0.520), (0.024, -0.515), (0.024, -0.460), (0.027, -0.455),
                        (0.027, -0.150), (0.026, -0.040), (0.0, -0.040)], M['aco'], 96, ang=30)
chaveta = caixa('chaveta_acoplamento', (-0.62, 0, 0.019), (0.07, 0.010, 0.008), M['aco_esc'], 0.001)
bucha = anel('luva_do_eixo', 0.026, 0.031, -0.140, -0.035, M['aco'])

# selo mecânico (componente simples): sede cerâmica, face de carbono, mola, anel de arraste
anel('selo_sede_ceramica', 0.034, 0.050, -0.112, -0.100, M['ceramica'])
anel('selo_face_carbono', 0.032, 0.044, -0.100, -0.090, M['carbono'])
anel('selo_anel_arraste', 0.031, 0.045, -0.060, -0.048, M['aco'])
def mola(nome, rmed, rfio, x0, x1, voltas, m):
    cu = bpy.data.curves.new(nome, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = rfio; cu.bevel_resolution = 4
    sp = cu.splines.new('POLY'); n = int(voltas * 36)
    sp.points.add(n - 1)
    for i in range(n):
        t = i / (n - 1); a = TAU * voltas * t
        sp.points[i].co = (x0 + (x1 - x0) * t, rmed * math.cos(a), rmed * math.sin(a), 1)
    o = bpy.data.objects.new(nome, cu); sc.collection.objects.link(o); o.data.materials.append(m); return o
mola('selo_mola', 0.038, 0.0028, -0.088, -0.061, 5.5, M['mola'])
# sobreposta (gland) com 4 prisioneiros
sobrep = revolve('sobreposta_selo', [(0.034, -0.150), (0.105, -0.150), (0.105, -0.128), (0.060, -0.128), (0.060, -0.112), (0.034, -0.112)], M['carcaca'], 128, ang=35)
for k in range(4):
    a = TAU * (k + 0.5) / 4
    if no_corte(a): continue
    porca_sextavada('porca_sobrep%d' % k, P(-0.158, 0.088, a), 0.012, 0.014, M['parafuso'], 'X')

# cavalete de mancais: corpo com reservatório de óleo, tampas e aletas
X_CV0, X_CV1 = -0.165, -0.500
cav = revolve('cavalete', [(0.060, X_CV0), (0.115, X_CV0), (0.115, X_CV0 - 0.020), (0.095, X_CV0 - 0.040), (0.095, X_CV1 + 0.040),
                           (0.110, X_CV1 + 0.020), (0.110, X_CV1), (0.062, X_CV1), (0.062, X_CV1 + 0.030), (0.080, X_CV1 + 0.030),
                           (0.080, X_CV0 - 0.030), (0.060, X_CV0 - 0.030)], M['carcaca'], 160, ang=35)
cav.data.materials.append(M['interno'])
for k in range(10):
    xa = X_CV0 - 0.06 - k * 0.026
    anel('cavalete_aleta%d' % k, 0.094, 0.104, xa - 0.004, xa + 0.004, M['carcaca'], 128)
oleo = revolve('oleo_no_carter', [(0.0, X_CV0 - 0.031), (0.079, X_CV0 - 0.031), (0.079, X_CV1 + 0.031), (0.0, X_CV1 + 0.031)], M['oleo'], 96, a0=math.radians(200), a1=math.radians(340), tampa=True)
pe_cav = caixa('pe_cavalete', (-0.40, 0, -0.215), (0.16, 0.20, 0.23), M['carcaca'], 0.006)
caixa('pe_cavalete_sapata', (-0.40, 0, -0.318), (0.20, 0.30, 0.024), M['carcaca'], 0.004)
visor = cil('visor_oleo', 0.016, 0.012, (-0.33, -0.100, -0.045), M['vidro'], 'Y', 32, 0.001)
anel_visor = cil('visor_aro', 0.020, 0.008, (-0.33, -0.104, -0.045), M['parafuso'], 'Y', 32, 0.001)
respiro = cil('respiro', 0.010, 0.04, (-0.30, 0, 0.12), M['parafuso'], 'Z', 6, 0.001)

def rolamento(nome, x, ri, re, larg, nesf, carreiras=1):
    objs = []
    dm = (ri + re) / 2; resf = (re - ri) * 0.30
    perfil_int = [(ri, x - larg / 2), (dm - resf * 0.75, x - larg / 2), (dm - resf * 0.75, x + larg / 2), (ri, x + larg / 2)]
    perfil_ext = [(dm + resf * 0.75, x - larg / 2), (re, x - larg / 2), (re, x + larg / 2), (dm + resf * 0.75, x + larg / 2)]
    objs.append(revolve(nome + '_anel_int', perfil_int, M['rolam'], 128, ang=30))
    objs.append(revolve(nome + '_anel_ext', perfil_ext, M['rolam'], 128, ang=30))
    for c in range(carreiras):
        xc = x if carreiras == 1 else x + (c - 0.5) * larg * 0.5
        for k in range(nesf):
            a = TAU * k / nesf + (0.5 * TAU / nesf if c else 0)
            bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=resf, location=P(xc, dm, a))
            e = bpy.context.object; e.name = '%s_esfera%d_%d' % (nome, c, k); e.data.materials.append(M['rolam'])
            for p in e.data.polygons: p.use_smooth = True
            objs.append(e)
        objs.append(anel(nome + '_gaiola%d' % c, dm - resf * 0.35, dm + resf * 0.35, xc - resf * 0.25, xc + resf * 0.25, M['latao'], 96))
    return objs
rol1 = rolamento('rolamento_lado_bomba', -0.225, 0.027, 0.062, 0.022, 10)
rol2 = rolamento('rolamento_lado_motor', -0.465, 0.024, 0.060, 0.036, 11, 2)
anel('retentor_bomba', 0.027, 0.060, X_CV0 - 0.004, X_CV0 + 0.004, M['borracha'], 96)
anel('retentor_motor', 0.024, 0.062, X_CV1 - 0.004, X_CV1 + 0.004, M['borracha'], 96)

# =====================================================================
# 4) ACOPLAMENTO DE GARRAS + MOTOR
# =====================================================================
def cubo_garras(nome, x0, x1, lado):
    objs = [revolve(nome, [(0.019, x0), (0.058, x0), (0.058, x1), (0.019, x1)], M['aco_esc'], 96, ang=30)]
    for k in range(3):
        a = TAU * k / 3 + (math.pi / 3 if lado else 0)
        xm_ = x1 + 0.013 if not lado else x0 - 0.013
        objs.append(revolve(nome + '_garra%d' % k, [(0.028, xm_ - 0.013), (0.058, xm_ - 0.013), (0.058, xm_ + 0.013), (0.028, xm_ + 0.013)], M['aco_esc'], 32, a0=a - 0.42, a1=a + 0.42, tampa=True))
    return objs
cub_b = cubo_garras('acopl_cubo_bomba', -0.585, -0.540, 0)
cub_m = cubo_garras('acopl_cubo_motor', -0.680, -0.635, 1)
aranha = []
for k in range(6):
    a = TAU * k / 6 + math.pi / 6
    aranha.append(revolve('acopl_aranha%d' % k, [(0.030, -0.611), (0.056, -0.611), (0.056, -0.598), (0.030, -0.598)], M['aranha'], 24, a0=a - 0.20, a1=a + 0.20, tampa=True))
eixo_motor = revolve('eixo_motor', [(0.0, -0.720), (0.021, -0.720), (0.021, -0.640), (0.0, -0.640)], M['aco'], 64)

X_M0, X_M1 = -0.740, -1.240
corpo_m = revolve('motor_carcaca', [(0.0, X_M0 + 0.01), (0.140, X_M0 + 0.01), (0.152, X_M0 - 0.02), (0.152, X_M1 + 0.02), (0.140, X_M1 - 0.005), (0.0, X_M1 - 0.005)], M['motor'], 160, ang=35)
for k in range(40):  # aletas radiais
    a = TAU * k / 40
    if abs(math.sin(a) - 1) < 0.04: continue   # sem aleta sob a caixa de ligação
    f = revolve('motor_aleta%d' % k, [(0.150, X_M0 - 0.04), (0.178, X_M0 - 0.06), (0.178, X_M1 + 0.06), (0.150, X_M1 + 0.04)], M['motor'], 1, a0=a - 0.012, a1=a + 0.012, tampa=True, smooth=False)
tampa_m = revolve('motor_tampa_dianteira', [(0.021, X_M0 + 0.03), (0.050, X_M0 + 0.03), (0.090, X_M0 + 0.010), (0.145, X_M0 + 0.010), (0.145, X_M0 - 0.005), (0.021, X_M0 - 0.005)], M['motor'], 128, ang=35)
# tampa do ventilador com grade de ventilação (anéis concêntricos)
tv = revolve('motor_tampa_ventilador', [(0.152, X_M1 + 0.005), (0.160, X_M1 + 0.005), (0.160, X_M1 - 0.130), (0.130, X_M1 - 0.150), (0.120, X_M1 - 0.150), (0.150, X_M1 - 0.128), (0.152, X_M1 - 0.128)], M['motor'], 128, ang=35)
for k in range(6):
    r0 = 0.020 + k * 0.018
    anel('motor_grade%d' % k, r0, r0 + 0.008, X_M1 - 0.152, X_M1 - 0.146, M['motor'], 96)
for k in range(8):
    a = TAU * k / 8
    revolve('motor_grade_raio%d' % k, [(0.020, X_M1 - 0.152), (0.125, X_M1 - 0.152), (0.125, X_M1 - 0.146), (0.020, X_M1 - 0.146)], M['motor'], 1, a0=a - 0.03, a1=a + 0.03, tampa=True, smooth=False)
cx = caixa('motor_caixa_ligacao', (-0.94, 0, 0.205), (0.16, 0.15, 0.075), M['motor'], 0.008)
caixa('motor_caixa_tampa', (-0.94, 0, 0.247), (0.17, 0.16, 0.012), M['motor'], 0.004)
for i, (dx, dy) in enumerate(((-0.07, -0.065), (0.07, -0.065), (-0.07, 0.065), (0.07, 0.065))):
    cil('motor_caixa_paraf%d' % i, 0.006, 0.006, (-0.94 + dx, dy, 0.255), M['parafuso'], 'Z', 6, 0.0005)
cil('motor_prensa_cabo', 0.016, 0.04, (-0.94, -0.095, 0.205), M['parafuso'], 'Y', 6, 0.001)
olhal = bpy.ops.mesh.primitive_torus_add(major_radius=0.025, minor_radius=0.007, location=(-0.82, 0, 0.215), rotation=(math.radians(90), 0, 0))
o = bpy.context.object; o.name = 'motor_olhal'; o.data.materials.append(M['parafuso'])
caixa('motor_placa', (-1.02, -0.156, 0.03), (0.09, 0.002, 0.055), M['parafuso'], 0.001)
for i, x in enumerate((X_M0 - 0.08, X_M1 + 0.08)):
    caixa('motor_pe%d' % i, (x, 0, -0.230), (0.07, 0.30, 0.20), M['motor'], 0.006)
    caixa('motor_pe_sapata%d' % i, (x, 0, -0.318), (0.09, 0.34, 0.024), M['motor'], 0.004)

# =====================================================================
# 5) BASE (perfil U), chumbadores, piso de estúdio
# =====================================================================
for i, y in enumerate((-0.25, 0.25)):
    caixa('base_alma%d' % i, (-0.42, y, Z_BASE - 0.060), (1.80, 0.012, 0.12), M['base'], 0.003)
    caixa('base_aba_sup%d' % i, (-0.42, y - math.copysign(0.03, y) * -1, Z_BASE - 0.004), (1.80, 0.07, 0.010), M['base'], 0.002)
    caixa('base_aba_inf%d' % i, (-0.42, y - math.copysign(0.03, y) * -1, Z_BASE - 0.116), (1.80, 0.07, 0.010), M['base'], 0.002)
caixa('base_chapa', (-0.42, 0, Z_BASE - 0.006), (1.80, 0.45, 0.010), M['base'], 0.003)
for i, x in enumerate((0.40, -1.25)):
    caixa('base_travessa%d' % i, (x, 0, Z_BASE - 0.060), (0.012, 0.50, 0.12), M['base'], 0.002)
for i, (x, y) in enumerate(((XM, -0.17), (XM, 0.17), (-0.40, -0.12), (-0.40, 0.12), (X_M0 - 0.08, -0.14), (X_M0 - 0.08, 0.14), (X_M1 + 0.08, -0.14), (X_M1 + 0.08, 0.14))):
    porca_sextavada('base_porca%d' % i, (x, y, Z_BASE + 0.028 + (0.0 if i > 1 else 0.0)), 0.014, 0.014, M['parafuso'])
    cil('base_prisioneiro%d' % i, 0.008, 0.035, (x, y, Z_BASE + 0.040), M['parafuso'], 'Z', 16, 0.001)
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, Z_BASE - 0.122)); piso = bpy.context.object; piso.name = 'piso'; piso.data.materials.append(M['piso'])

def marcar_interno(nome, lim=-0.5):
    """Faces voltadas para o eixo (furos, bocais) ficam em ferro fundido cru (índice 1)."""
    o = bpy.data.objects[nome]; me = o.data
    if len(me.materials) < 2: me.materials.append(M['interno'])
    for p in me.polygons:
        c = p.center; rr = math.hypot(c.y, c.z)
        if rr < 1e-6: continue
        if (p.normal.y * c.y + p.normal.z * c.z) / rr < lim: p.material_index = 1
for nome in ('bocal_succao', 'tampa_succao', 'flange_succao', 'cavalete', 'tampa_traseira'):
    marcar_interno(nome)

# =====================================================================
# 6) CORTE EM QUADRANTE (Y>0, Z>0)
# =====================================================================
def cortador(nome, x0, x1):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0 + x1) / 2, 0.6, 0.6)); c = bpy.context.object; c.name = nome
    c.scale = (x1 - x0, 1.2, 1.2); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    c.data.materials.append(M['corte']); c.hide_render = True; c.display_type = 'WIRE'; return c
CORTE = cortador('cortador_carcaca', -0.52, 0.50)

def cortar(o, c):
    md = o.modifiers.new('corte', 'BOOLEAN'); md.operation = 'DIFFERENCE'; md.object = c
    try: md.solver = 'EXACT'
    except Exception: pass
    try: md.material_mode = 'TRANSFER'
    except Exception: pass
    # o booleano vem antes do bevel/normais
    while o.modifiers.find('corte') > 0:
        bpy.ops.object.modifier_move_up({'object': o}, modifier='corte') if False else o.modifiers.move(o.modifiers.find('corte'), 0)

ALVOS = ['voluta', 'tampa_succao', 'tampa_traseira', 'bocal_succao', 'flange_succao', 'cavalete', 'sobreposta_selo', 'luva_do_eixo',
         'rolamento_lado_bomba_anel_ext', 'rolamento_lado_motor_anel_ext', 'retentor_bomba', 'retentor_motor', 'oleo_no_carter']
ALVOS += [o.name for o in bpy.data.objects if o.name.startswith('cavalete_aleta')]
for nome in ALVOS:
    o = bpy.data.objects.get(nome)
    if o: cortar(o, CORTE)
bpy.ops.mesh.primitive_cube_add(size=1, location=(XM + 0.25, -RC1, 0.22)); CORTE_D = bpy.context.object; CORTE_D.name = 'cortador_descarga'
CORTE_D.scale = (0.5, 0.36, 0.40); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
CORTE_D.data.materials.append(M['corte']); CORTE_D.hide_render = True; CORTE_D.display_type = 'WIRE'
for nome in ['bocal_descarga', 'flange_descarga']:
    cortar(bpy.data.objects[nome], CORTE_D)
# capa frontal do rotor: corte em cunha que só pega a capa (as pás ficam inteiras)
cc_perfil = [(r, x - 0.0004) for r, x in capa_int] + [(R2 + 0.02, B2 - 0.0004), (R2 + 0.02, 0.25), (0.0, 0.25), (0.0, B1 + 0.031)]
cort_capa = revolve('cortador_capa', cc_perfil, M['corte'], 48, a0=math.radians(0), a1=math.radians(90), tampa=True, smooth=False)
cort_capa.hide_render = True; cort_capa.display_type = 'WIRE'
cortar(capa_frontal, cort_capa)

# rotor gira junto com eixo, acoplamento e motor (empty pai)
bpy.ops.object.empty_add(location=(0, 0, 0)); giro = bpy.context.object; giro.name = 'GIRO'
girantes = rotor + [eixo, chaveta, bpy.data.objects['luva_do_eixo'], bpy.data.objects['selo_anel_arraste'], bpy.data.objects['selo_mola'],
                    bpy.data.objects['selo_face_carbono'], eixo_motor] + cub_b + cub_m + aranha
girantes += [o for o in bpy.data.objects if '_anel_int' in o.name]
for o in girantes:
    mw = o.matrix_world.copy(); o.parent = giro; o.matrix_world = mw

# rolamentos: gaiola e esferas giram em volta do eixo na velocidade da gaiola
#   (anel interno girando, externo parado): w_gaiola = w_eixo/2 * (1 - Dw/Dpw)
GAIOLAS = []
for nome_r, ri_, re_ in (('rolamento_lado_bomba', 0.027, 0.062), ('rolamento_lado_motor', 0.024, 0.060)):
    dpw = ri_ + re_; dw = 2 * (re_ - ri_) * 0.30          # diâmetro primitivo e da esfera (mesma regra do modelo)
    fator = 0.5 * (1 - dw / dpw)
    bpy.ops.object.empty_add(location=(0, 0, 0)); gg = bpy.context.object; gg.name = 'GAIOLA_' + nome_r
    for o in [o for o in bpy.data.objects if o.name.startswith(nome_r + '_esfera') or o.name.startswith(nome_r + '_gaiola')]:
        mw = o.matrix_world.copy(); o.parent = gg; o.matrix_world = mw
    GAIOLAS.append((gg, fator))

# proteção fixa do acoplamento (NR-12): chapa perfurada amarela, presa à base por parafusos
def mat_perfurada(nome, cor):
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = 0.45; b.inputs['Metallic'].default_value = 0.2
    if 'Coat Weight' in b.inputs: b.inputs['Coat Weight'].default_value = 0.3
    tc_ = t.nodes.new('ShaderNodeTexCoord'); vo = t.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 110.0
    if 'Randomness' in vo.inputs: vo.inputs['Randomness'].default_value = 0.0
    lt = t.nodes.new('ShaderNodeMath'); lt.operation = 'GREATER_THAN'; lt.inputs[1].default_value = 0.30
    t.links.new(tc_.outputs['Object'], vo.inputs['Vector']); t.links.new(vo.outputs['Distance'], lt.inputs[0]); t.links.new(lt.outputs[0], b.inputs['Alpha'])
    if hasattr(m, 'surface_render_method'): m.surface_render_method = 'DITHERED'
    if hasattr(m, 'blend_method'):
        try: m.blend_method = 'CLIP'
        except Exception: pass
    return m
M['amarelo'] = mat_perfurada('protecao_amarela', (0.80, 0.50, 0.02))
M['amarelo_liso'] = mat('protecao_amarela_lisa', (0.80, 0.50, 0.02), 0.45, 0.2, coat=0.3)
XG0, XG1 = -0.705, -0.515; XGC = (XG0 + XG1) / 2; LG = XG1 - XG0
ZT, ZB = 0.125, Z_BASE + 0.006
bpy.ops.object.empty_add(location=(XGC, 0, 0)); GUARDA = bpy.context.object; GUARDA.name = 'GUARDA'
partes_g = [caixa('protecao_topo', (XGC, 0, ZT), (LG, 0.256, 0.003), M['amarelo'], 0.001)]
for i, y in enumerate((-0.127, 0.127)):
    partes_g.append(caixa('protecao_lateral%d' % i, (XGC, y, (ZT + ZB) / 2), (LG, 0.003, ZT - ZB), M['amarelo'], 0.001))
    partes_g.append(caixa('protecao_aba%d' % i, (XGC, y + math.copysign(0.017, y), ZB + 0.0015), (LG, 0.034, 0.003), M['amarelo_liso'], 0.001))
    for j, x in enumerate((XG0 + 0.012, XG1 - 0.012)):   # cantoneiras de reforço
        partes_g.append(caixa('protecao_canto%d_%d' % (i, j), (x, y, (ZT + ZB) / 2), (0.020, 0.006, ZT - ZB), M['amarelo_liso'], 0.001))
for o in partes_g:
    mw = o.matrix_world.copy(); o.parent = GUARDA; o.matrix_world = mw
PARAF_G = []
for i, (x, y) in enumerate(((XG0 + 0.035, -0.144), (XG1 - 0.035, -0.144), (XG0 + 0.035, 0.144), (XG1 - 0.035, 0.144))):
    cab = cil('protecao_parafuso%d' % i, 0.007, 0.006, (x, y, ZB + 0.006), M['parafuso'], 'Z', 6, 0.0005)
    PARAF_G.append(cab)

# =====================================================================
# 7) LUZES
# =====================================================================
def luz(nome, loc, alvo, energia, cor, tam):
    ld = bpy.data.lights.new(nome, 'AREA'); ld.energy = energia; ld.color = cor; ld.size = tam
    o = bpy.data.objects.new(nome, ld); sc.collection.objects.link(o); o.location = loc
    d = Vector(alvo) - Vector(loc); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); return o
luz('chave', (1.6, 2.2, 2.0), (0, 0, 0), 260, (1.0, 0.93, 0.85), 1.6)
luz('recorte', (-1.2, -2.0, 1.6), (-0.2, 0, 0), 320, (0.75, 0.85, 1.0), 1.2)
luz('preenchimento', (2.5, -1.0, 0.4), (0, 0, 0), 45, (1.0, 1.0, 1.0), 2.5)
luz('topo', (-0.4, 0.3, 2.6), (-0.4, 0, 0), 90, (1.0, 0.97, 0.92), 2.0)
luz('dentro', (0.55, 0.65, 0.55), (0.0, 0.0, 0.0), 14, (1.0, 0.85, 0.7), 0.3)

# =====================================================================
# 8) CÂMERAS E RENDER
# =====================================================================
def camera(loc, alvo, lens, fstop=None, foco=None):
    cd = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cd); sc.collection.objects.link(cam)
    cam.location = loc; d = Vector(alvo) - Vector(loc); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cd.lens = lens; cd.clip_start = 0.01; sc.camera = cam
    if fstop:
        cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop; cd.dof.focus_distance = foco or d.length
    return cam

feitos = []
def render(nome):
    sc.render.filepath = os.path.join(PASTA, 'bomba_%s.png' % nome)
    t = time.time(); bpy.ops.render.render(write_still=True); feitos.append('%s %.1fs' % (nome, time.time() - t))

VISTAS = {
    'geral':  ((1.15, 1.75, 0.95), (-0.42, 0.0, -0.05), 32, 5.6),
    'corte':  ((0.95, 0.80, 0.62), (0.02, 0.02, 0.02), 38, 4.0),
    'rotor':  ((0.62, 0.30, 0.30), (0.03, 0.07, 0.07), 50, 2.8),
    'mancal': ((-0.12, 0.55, 0.42), (-0.33, 0.02, 0.02), 50, 3.5),
}

# =====================================================================
# 9) ANIMAÇÃO: rotação, abertura do corte, partículas de fluxo e câmera
# =====================================================================
FPS = 30
OMEGA = -TAU * G.get('ROT_POR_S', 0.5)          # rad/s (sentido de phi decrescente: pás curvadas para trás)
TOMADAS = [  # (início, fim, posição inicial, alvo inicial, posição final, alvo final, lente)
    (0,   119, (1.15, 1.45, 0.72), (-0.35, 0.0, -0.06), (1.55, 0.60, 0.55), (-0.33, 0.0, -0.06), 30),
    (120, 239, (1.10, 1.05, 0.62), (0.00, 0.03, 0.0),  (0.95, 0.80, 0.55), (0.02, 0.03, 0.02), 36),
    (240, 389, (0.72, 0.34, 0.30), (0.04, 0.07, 0.08), (0.56, 0.24, 0.22), (0.03, 0.07, 0.07), 45),
    (390, 539, (0.75, 0.20, 0.55), (0.02, 0.0, 0.05),  (0.70, -0.55, 0.62), (0.02, -0.24, 0.16), 40),
    (540, 659, (0.05, 0.55, 0.38), (-0.10, 0.02, 0.0), (-0.30, 0.55, 0.40), (-0.42, 0.02, 0.0), 45),
    (660, 809, (1.05, 1.05, 0.48), (-0.10, 0.0, 0.0),  (1.35, 1.50, 0.75), (-0.36, 0.0, -0.05), 32),
    (810, 989, (-0.30, 0.95, 0.42), (-0.61, 0.0, -0.06), (-0.10, 1.25, 0.60), (-0.58, 0.0, -0.08), 40),
]
F_FIM = TOMADAS[-1][1]
ABRE0, ABRE1 = 140, 215          # o cortador entra nesses quadros
G0, G1, P0, P1 = 835, 895, 900, 940   # proteção desce (G0-G1) e parafusos entram (P0-P1)

def suave(u): u = max(0.0, min(1.0, u)); return u * u * (3 - 2 * u)

def montar_animacao():
    sc.frame_start, sc.frame_end = 0, F_FIM
    # cortadores começam fora da peça (sem corte) e entram durante a tomada 2
    for c, fora in ((CORTE, Vector((0, 1.3, 1.3))), (CORTE_D, Vector((0.6, 0, 0))), (cort_capa, Vector((0, 1.3, 1.3)))):
        dentro = c.location.copy()
        c.location = dentro + fora; c.keyframe_insert('location', frame=ABRE0)
        c.location = dentro; c.keyframe_insert('location', frame=ABRE1)
        c.location = dentro + fora; c.keyframe_insert('location', frame=0)
    # câmera única com alvo; corte seco entre tomadas
    cd = bpy.data.cameras.new('cam_anim'); cam = bpy.data.objects.new('cam_anim', cd); sc.collection.objects.link(cam); sc.camera = cam
    cd.clip_start = 0.01; cd.dof.use_dof = True; cd.dof.aperture_fstop = 4.0
    bpy.ops.object.empty_add(location=(0, 0, 0)); alvo = bpy.context.object; alvo.name = 'cam_alvo'
    tr = cam.constraints.new('TRACK_TO'); tr.target = alvo; tr.track_axis = 'TRACK_NEGATIVE_Z'; tr.up_axis = 'UP_Y'
    cd.dof.focus_object = alvo
    for (f0, f1, p0, a0, p1, a1, lens) in TOMADAS:
        cam.location = p0; alvo.location = a0; cd.lens = lens
        for ob in (cam, alvo): ob.keyframe_insert('location', frame=f0)
        cd.keyframe_insert('lens', frame=f0)
        cam.location = p1; alvo.location = a1
        for ob in (cam, alvo): ob.keyframe_insert('location', frame=f1)
        cd.keyframe_insert('lens', frame=f1)
    for ob in (cam, alvo, cd):
        ad = ob.animation_data
        if ad and ad.action:
            fcs = ad.action.fcurves if hasattr(ad.action, 'fcurves') else []
            for fc in fcs:
                for kp in fc.keyframe_points: kp.interpolation = 'SINE'
    # proteção do acoplamento: fica acima, fora de quadro, até a tomada 7; desce e assenta; depois os parafusos
    GUARDA.location = (XGC, 0, 1.6); GUARDA.keyframe_insert('location', frame=0); GUARDA.keyframe_insert('location', frame=G0)
    GUARDA.location = (XGC, 0, 0.0); GUARDA.keyframe_insert('location', frame=G1)
    for k_, pf in enumerate(PARAF_G):
        z_fim = pf.location.z; f0 = P0 + 8 * k_
        pf.location.z = z_fim + 0.10; pf.keyframe_insert('location', frame=0); pf.keyframe_insert('location', frame=f0)
        pf.location.z = z_fim; pf.keyframe_insert('location', frame=f0 + 14)
        pf.rotation_euler = (0, 0, 0); pf.keyframe_insert('rotation_euler', frame=f0)
        pf.rotation_euler = (0, 0, 4 * TAU); pf.keyframe_insert('rotation_euler', frame=f0 + 14)
        pf.scale = (0, 0, 0); pf.keyframe_insert('scale', frame=0); pf.keyframe_insert('scale', frame=f0 - 1)
        pf.scale = (1, 1, 1); pf.keyframe_insert('scale', frame=f0)
        ad_ = pf.animation_data
        for fc in (ad_.action.fcurves if hasattr(ad_.action, 'fcurves') else []):
            if fc.data_path == 'scale':
                for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'
    # rolamentos: gaiola com esferas gira mais devagar que o eixo
    for gg, fator in GAIOLAS:
        gg.rotation_mode = 'XYZ'
        d_ = gg.driver_add('rotation_euler', 0).driver
        d_.type = 'SCRIPTED'; d_.expression = '%.6f * frame / %d' % (OMEGA * fator, FPS)
    # rotor: rotação contínua (driver por expressão = sem chaves)
    giro.rotation_mode = 'XYZ'
    drv = giro.driver_add('rotation_euler', 0).driver
    drv.type = 'SCRIPTED'; drv.expression = '%.6f * frame / %d' % (OMEGA, FPS)

# ---------- partículas de fluxo (posição calculada por quadro) ----------
import random
random.seed(7)
NP = G.get('N_PARTICULAS', 150)
TA, TB, TC, VS, VZ = 1.1, 0.30, 0.75, 0.42, 0.40   # tempos de trecho [s], velocidade na voluta [1/s], na descarga [m/s]
LMAX = 6.5
def phi_pa(r):  # ângulo da linha média da pá em função do raio (mesma lei usada para modelar as pás)
    n = 40; ph = 0.0; r0 = R1
    if r <= R1: return 0.0
    for i in range(1, n + 1):
        r1 = R1 + (r - R1) * i / n; beta = BETA1 + (BETA2 - BETA1) * ((r1 - R1) / (R2 - R1))
        ph += (r1 - r0) / (r1 * math.tan(beta)); r0 = r1
    return ph
PARTS = [dict(t0=LMAX * i / NP, rin=0.018 + 0.040 * random.random(), k=random.randrange(Z_PAS),
              d=(random.random() - 0.5) * 0.55 * TAU / Z_PAS, xf=0.25 + 0.5 * random.random(),
              dz=(random.random() - 0.5) * 0.06, dy=(random.random() - 0.5) * 0.06) for i in range(NP)]
XE = B1 + 0.030
def pos_particula(p, t):
    """Posição absoluta no instante t (s). None = invisível."""
    n = math.floor((t - p['t0']) / LMAX); ts = p['t0'] + n * LMAX; a = t - ts
    te = ts + TA + TB                      # instante de entrada nas pás
    psi_e = OMEGA * te
    phk = TAU * p['k'] / Z_PAS + 0.5 * TAU / Z_PAS + p['d']
    th_in = phk + psi_e
    xr1 = b_de(R1) * p['xf']
    if a < TA:
        u = a / TA; x = 0.28 + (XE - 0.28) * u
        return P(x, p['rin'], th_in)
    a -= TA
    if a < TB:
        u = a / TB; w = math.sin(u * math.pi / 2)
        x = XE + (xr1 - XE) * w; r = p['rin'] + (R1 - p['rin']) * (1 - math.cos(u * math.pi / 2))
        return P(x, r, th_in)
    a -= TB
    if a < TC:
        u = a / TC; r = R1 + (R2 - R1) * u
        ph = phk + phi_pa(r) + OMEGA * (te + a)
        x = b_de(r) * p['xf']
        return P(x, r, ph)
    a -= TC
    tx = te + TC; ph_e = phk + phi_pa(R2) + OMEGA * tx
    s_e = ((math.pi - ph_e) / TAU) % 1.0
    s = s_e + VS * a
    xr2 = b_de(R2) * p['xf']
    if s < 1.0:
        ab = A0 + (A1 - A0) * s; rc = R3 + ab
        bl = suave(a / 0.35)
        r = R2 + (rc + p['dy'] * ab / A1 - R2) * bl
        x = xr2 + (XM + p['dz'] * ab / A1 - xr2) * bl
        return P(x, r, math.pi - TAU * s)
    a2 = (s - 1.0) / VS
    z = VZ * a2
    if z > 0.36: return None
    return Vector((XM + p['dz'], -RC1 + p['dy'] * 0.9, z))

def criar_particulas():
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=1.0)
    base = bpy.context.object; me = base.data; bpy.data.objects.remove(base, do_unlink=True)
    me.materials.append(M['fluxo'])
    for p in me.polygons: p.use_smooth = True
    objs = []
    for i in range(NP):
        o = bpy.data.objects.new('fluxo%03d' % i, me); sc.collection.objects.link(o); objs.append(o)
    return objs
FLUXO = criar_particulas()

def atualizar_fluxo(scene, *args):
    t = scene.frame_current / FPS
    vis = 1.0 if scene.frame_current >= ABRE1 - 10 else 0.0
    for p, o in zip(PARTS, FLUXO):
        q = pos_particula(p, t)
        if q is None or vis == 0.0:
            o.scale = (0, 0, 0); continue
        q2 = pos_particula(p, t + 0.02) or q
        d = q2 - q
        o.location = q
        if d.length > 1e-6:
            o.rotation_euler = d.to_track_quat('X', 'Z').to_euler()
        comp = min(0.011, 0.003 + d.length * 0.5)
        o.scale = (comp, 0.0021, 0.0021)

def fixar_handler():
    hs = bpy.app.handlers.frame_change_pre
    for h in list(hs):
        if getattr(h, '__name__', '') == 'atualizar_fluxo': hs.remove(h)
    hs.append(atualizar_fluxo)

if ANIMAR:
    montar_animacao(); fixar_handler()
    sc.frame_set(G.get('QUADRO_INICIAL', 0))
    sc.render.image_settings.file_format = 'PNG'
    sc.render.filepath = os.path.join(PASTA, 'anim', 'q_')
    FAIXA = G.get('FAIXA', None)       # (início, fim): renderiza esse trecho como sequência PNG
    if FAIXA:
        sc.frame_start, sc.frame_end = FAIXA; sc.render.filepath = os.path.join(PASTA, 'anim', 'q_')
        t = time.time(); bpy.ops.render.render(animation=True); feitos.append('faixa %s %.1fs' % (str(FAIXA), time.time() - t))
    QS = G.get('QUADROS', None)        # lista de quadros para teste; None = só monta a cena
    if QS:
        for f in QS:
            sc.frame_set(f); sc.render.filepath = os.path.join(PASTA, 'anim', 'q_%04d.png' % f)
            t = time.time(); bpy.ops.render.render(write_still=True); feitos.append('q%d %.1fs' % (f, time.time() - t))

if not ANIMAR:
    giro.rotation_euler = (math.radians(G.get('ANG_ROTOR', 12)), 0, 0)
    for m_ in MODOS:
        loc, alvo, lens, fs = VISTAS[m_]
        camera(loc, alvo, lens, fs); render(m_)
open(os.path.join(PASTA, 'bomba_tempo.txt'), 'w').write('motor=%s versao=%s total=%.1fs | %s\n' % (sc.render.engine, bpy.app.version_string, time.time() - T0, ' | '.join(feitos)))
print('PRONTO', time.time() - T0, feitos)
