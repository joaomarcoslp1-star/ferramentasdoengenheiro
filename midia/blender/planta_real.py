# Ferramentas do Engenheiro - cena realista "Torção: por que o eixo quebra na superfície"
# Motor elétrico aletado + acoplamento de garras + eixo com chaveta + 2 mancais + polia, numa base de perfil U,
# numa planta industrial ao ar livre, no fim de tarde (o eixo leva o torque do motor para uma bomba centrífuga).
# Quadros verticais (1080x1920): planta, heroi, perto, raiox.
# No PC: Blender > Scripting > console:  exec(open(r'C:\Users\User\Downloads\blender-fde\torcao_real.py', encoding='utf-8').read())
import bpy, math, os, time, sys

MODOS = globals().get('MODOS', ['planta', 'heroi', 'perto', 'raiox'])
MOTOR = globals().get('MOTOR', 'EEVEE')        # 'EEVEE' no PC; 'CYCLES' para teste na nuvem
ESCALA = globals().get('ESCALA', 1.0)          # 0.5 = 540x960 para teste
SPP = globals().get('SPP', 64)
PASTA = globals().get('PASTA', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde'))
os.makedirs(PASTA, exist_ok=True)
T0 = time.time()

# ---------------- limpeza ----------------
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
    for nome in ('use_raytracing', 'use_gtao', 'use_shadows', 'use_volumetric_shadows'):
        if hasattr(ee, nome): setattr(ee, nome, True)
    if hasattr(ee, 'ray_tracing_options'):
        try: ee.ray_tracing_options.resolution_scale = '1'
        except Exception: pass
    if hasattr(ee, 'volumetric_tile_size'): ee.volumetric_tile_size = '4'
else:
    sc.render.engine = 'CYCLES'; sc.cycles.samples = SPP; sc.cycles.use_denoising = True
    sc.cycles.device = 'CPU'
sc.render.resolution_x = int(1080 * ESCALA); sc.render.resolution_y = int(1920 * ESCALA)
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception: pass

# céu/ambiente: fim de tarde dentro do galpão (fundo quente-escuro)
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True
bg = wd.node_tree.nodes['Background']; bg.inputs[1].default_value = 1.0
_n = wd.node_tree; _c = _n.nodes.new('ShaderNodeTexCoord'); _s = _n.nodes.new('ShaderNodeSeparateXYZ'); _r = _n.nodes.new('ShaderNodeValToRGB')
_e = _r.color_ramp.elements; _e[0].position = 0.0; _e[0].color = (1.0, 0.45, 0.15, 1); _e[1].position = 0.45; _e[1].color = (0.06, 0.12, 0.30, 1)
_m = _e.new(0.10); _m.color = (0.85, 0.50, 0.35, 1); _m2 = _e.new(0.22); _m2.color = (0.35, 0.33, 0.45, 1)
_n.links.new(_c.outputs['Generated'], _s.inputs[0]); print('ceu ok'); _n.links.new(_s.outputs['Z'], _r.inputs['Fac']); _n.links.new(_r.outputs['Color'], bg.inputs['Color'])
# reflexos: para raios que não são da câmera, um "estúdio" com faixa clara no alto (o aço precisa de algo para refletir)
_nt = wd.node_tree; _bg2 = _nt.nodes.new('ShaderNodeBackground'); _tc = _nt.nodes.new('ShaderNodeTexCoord')
_sep = _nt.nodes.new('ShaderNodeSeparateXYZ'); _rmp = _nt.nodes.new('ShaderNodeValToRGB')
_rmp.color_ramp.elements[0].position = 0.0; _rmp.color_ramp.elements[0].color = (0.10, 0.08, 0.06, 1)
_rmp.color_ramp.elements[1].position = 0.6; _rmp.color_ramp.elements[1].color = (1.3, 1.0, 0.8, 1)
_nt.links.new(_tc.outputs['Generated'], _sep.inputs[0]); _nt.links.new(_sep.outputs['Z'], _rmp.inputs['Fac'])
_nt.links.new(_rmp.outputs['Color'], _bg2.inputs['Color']); _bg2.inputs['Strength'].default_value = 0.35; _bg2.name = 'reflexo'
_lp = _nt.nodes.new('ShaderNodeLightPath'); _mix = _nt.nodes.new('ShaderNodeMixShader')
_nt.links.new(_lp.outputs['Is Camera Ray'], _mix.inputs['Fac']); _nt.links.new(_bg2.outputs[0], _mix.inputs[1]); _nt.links.new(bg.outputs[0], _mix.inputs[2])
_nt.links.new(_mix.outputs[0], _nt.nodes['World Output'].inputs['Surface'])

# ---------------- materiais ----------------
def mat(name, base, rough=0.5, metal=0.0, noise=None, bump=0.04, emis=None, es=0.0, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*base, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if coat and 'Coat Weight' in b.inputs: b.inputs['Coat Weight'].default_value = coat
    if emis: b.inputs['Emission Color'].default_value = (*emis, 1); b.inputs['Emission Strength'].default_value = es
    if noise:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = noise; n.inputs['Detail'].default_value = 12
        r = nt.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = rough * 0.7; r.inputs['To Max'].default_value = min(1, rough * 1.4)
        nt.links.new(n.outputs['Fac'], r.inputs['Value']); nt.links.new(r.outputs['Result'], b.inputs['Roughness'])
        bu = nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = bump
        nt.links.new(n.outputs['Fac'], bu.inputs['Height']); nt.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    m['base'] = base
    return m

M = dict(
    aco=mat('aco', (0.66, 0.66, 0.68), 0.18, 1.0, noise=120, bump=0.02),
    aco_esc=mat('aco_esc', (0.30, 0.30, 0.32), 0.32, 1.0, noise=60),
    zinc=mat('zincado', (0.72, 0.72, 0.70), 0.28, 1.0, noise=40),
    motor=mat('motor_azul', (0.03, 0.13, 0.34), 0.35, 0.0, noise=35, coat=0.3),
    mancal=mat('mancal_cinza', (0.18, 0.20, 0.22), 0.55, 0.3, noise=20, bump=0.12),
    amarelo=mat('base_amarela', (0.80, 0.52, 0.03), 0.42, 0.0, noise=18, bump=0.06),
    aranha=mat('aranha', (0.65, 0.05, 0.04), 0.55),
    borracha=mat('borracha', (0.02, 0.02, 0.02), 0.85),
    placa=mat('placa', (0.75, 0.75, 0.72), 0.35, 1.0),
    piso=mat('piso', (0.36, 0.34, 0.31), 0.85, 0.0, noise=6, bump=0.15),
    faixa=mat('faixa', (0.85, 0.62, 0.02), 0.6, 0.0, noise=30),
    parede=mat('parede', (0.13, 0.13, 0.13), 0.9, 0.0, noise=3, bump=0.2),
    pilar=mat('pilar', (0.55, 0.30, 0.05), 0.6, 0.2, noise=10),
    tanque=mat('tanque', (0.78, 0.78, 0.76), 0.45, 0.0, noise=8, bump=0.05),
    isol=mat('isolamento', (0.75, 0.76, 0.78), 0.3, 1.0, noise=25, bump=0.08),
    tubo_am=mat('tubo_amarelo', (0.85, 0.60, 0.05), 0.4, 0.0, noise=20),
    tubo_cz=mat('tubo_cinza', (0.40, 0.42, 0.44), 0.45, 0.3, noise=20),
    tubo_vd=mat('tubo_verde', (0.10, 0.35, 0.18), 0.45, 0.0, noise=20),
    vermelho=mat('volante', (0.70, 0.05, 0.03), 0.4),
    cascalho=mat('cascalho', (0.22, 0.20, 0.18), 0.95, 0.0, noise=40, bump=0.4),
    estrutura=mat('estrutura', (0.25, 0.27, 0.30), 0.5, 0.4, noise=15),
    bomba=mat('bomba', (0.10, 0.28, 0.55), 0.38, 0.0, noise=25, coat=0.2),
)
ROXO = (0.56, 0.31, 0.78)

def finish(o, m, bevel=0.0, seg=3, smooth=True):
    if bevel:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = seg; md.limit_method = 'ANGLE'; md.harden_normals = False
    o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
        try:
            md = o.modifiers.new('ws', 'WEIGHTED_NORMAL'); md.keep_sharp = True
        except Exception: pass
        if hasattr(o.data, 'set_sharp_from_angle'): o.data.set_sharp_from_angle(angle=math.radians(35))
    return o

def cyl(r, L, loc, m, axis='X', v=96, bevel=0.006, r2=None, name=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=L, location=loc)
    else: bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r2, depth=L, location=loc)
    o = bpy.context.object
    if axis == 'X': o.rotation_euler = (0, math.radians(90), 0)
    elif axis == 'Y': o.rotation_euler = (math.radians(90), 0, 0)
    if name: o.name = name
    return finish(o, m, bevel)

def box(s, loc, m, bevel=0.01, rot=(0, 0, 0), name=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.scale = s; o.rotation_euler = rot
    bpy.ops.object.transform_apply(scale=True)
    if name: o.name = name
    return finish(o, m, bevel, smooth=False)

def porca(loc, s=0.035, h=0.03, axis='Z'):
    cyl(s, h, loc, M['zinc'], axis=axis, v=6, bevel=0.003)
    d = {'Z': (0, 0, h * 0.5 + 0.004), 'X': (h * 0.5 + 0.004, 0, 0), 'Y': (0, h * 0.5 + 0.004, 0)}[axis]
    cyl(s * 0.45, 0.02, (loc[0] + d[0], loc[1] + d[1], loc[2] + d[2]), M['zinc'], axis=axis, v=24, bevel=0.002)
    arr = {'Z': (0, 0, -h * 0.5 - 0.003), 'X': (-h * 0.5 - 0.003, 0, 0), 'Y': (0, -h * 0.5 - 0.003, 0)}[axis]
    cyl(s * 1.25, 0.006, (loc[0] + arr[0], loc[1] + arr[1], loc[2] + arr[2]), M['zinc'], axis=axis, v=32, bevel=0.001)

Z0 = 0.62   # altura do eixo (centro) acima do topo da base
BASE_TOP = 0.32
ZE = BASE_TOP + Z0

# ---------------- planta (fundo) ----------------
def tubo(pts, r, m, name=None):
    """tubulação por uma lista de pontos, com curvas arredondadas (raio 3r) nos cantos"""
    import mathutils as mu
    P = [mu.Vector(p) for p in pts]; out = [P[0]]
    for i in range(1, len(P) - 1):
        a, b, c = P[i - 1], P[i], P[i + 1]; R_ = min(3 * r, (b - a).length / 2, (c - b).length / 2)
        u = (a - b).normalized(); w = (c - b).normalized(); p0 = b + u * R_; p1 = b + w * R_
        for k in range(9):
            s = k / 8; out.append((1 - s) ** 2 * p0 + 2 * (1 - s) * s * b + s ** 2 * p1)
    out.append(P[-1])
    cu = bpy.data.curves.new('tubo', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6; cu.use_fill_caps = True
    sp = cu.splines.new('POLY'); sp.points.add(len(out) - 1)
    for i, q in enumerate(out): sp.points[i].co = (q.x, q.y, q.z, 1)
    ob = bpy.data.objects.new(name or 'tubo', cu); sc.collection.objects.link(ob); ob.data.materials.append(m)
    return ob

def flange(loc, r, axis='X', m=None):
    cyl(r * 1.9, r * 0.5, loc, m or M['aco_esc'], axis=axis, v=48, bevel=0.004)

def perfil_I(c, h, s, m):  # coluna/viga simplificada
    box((s, s, h), c, m, 0.004)

# chão: pátio de concreto em volta do skid e cascalho no resto
bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, -0.01)); finish(bpy.context.object, M['cascalho'], smooth=False)
box((40, 22, 0.12), (0.5, -4.0, 0.0), M['piso'], 0.01)
box((16, 0.10, 0.002), (0.5, 2.0, 0.062), M['faixa'], 0)
box((16, 0.10, 0.002), (0.5, -2.2, 0.062), M['faixa'], 0)

# rack de tubulação ao fundo (y = -4,5)
RY = -4.6
for x in (-7.5, -2.5, 2.5, 7.5, 12.5):
    for y in (RY - 1.0, RY + 1.0):
        perfil_I((x, y, 2.75), 5.5, 0.22, M['estrutura'])
    box((0.18, 2.4, 0.22), (x, RY, 3.6), M['estrutura'], 0.004)
    box((0.18, 2.4, 0.22), (x, RY, 5.4), M['estrutura'], 0.004)
box((22, 0.16, 0.16), (2.5, RY - 1.0, 5.4), M['estrutura'], 0.003)
box((22, 0.16, 0.16), (2.5, RY + 1.0, 5.4), M['estrutura'], 0.003)
for i, (y, r, m) in enumerate([(-0.75, 0.16, M['tubo_cz']), (-0.30, 0.22, M['isol']), (0.15, 0.12, M['tubo_am']), (0.55, 0.18, M['tubo_vd'])]):
    tubo([(-12, RY + y, 3.71 + r), (16, RY + y, 3.71 + r)], r, m)
for i, (y, r, m) in enumerate([(-0.6, 0.25, M['isol']), (0.0, 0.14, M['tubo_cz']), (0.5, 0.10, M['tubo_am'])]):
    tubo([(-12, RY + y, 5.51 + r), (16, RY + y, 5.51 + r)], r, m)
box((22, 0.5, 0.06), (2.5, RY + 0.9, 6.0), M['zinc'], 0.002)  # eletrocalha

# tanques de armazenamento
def tanque(x, y, r, h):
    cyl(r, h, (x, y, h / 2), M['tanque'], axis='Z', v=64, bevel=0.0)
    cyl(r, r * 0.25, (x, y, h + r * 0.125), M['tanque'], axis='Z', v=64, bevel=0.0, r2=r * 0.15)
    bpy.ops.mesh.primitive_torus_add(major_radius=r + 0.08, minor_radius=0.025, major_segments=96, location=(x, y, h + 0.9)); finish(bpy.context.object, M['amarelo'])
    for k in range(24):
        a = 2 * math.pi * k / 24; cyl(0.02, 0.9, (x + (r + 0.08) * math.cos(a), y + (r + 0.08) * math.sin(a), h + 0.45), M['amarelo'], axis='Z', v=8, bevel=0)
    cu = bpy.data.curves.new('esc', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.03
    sp = cu.splines.new('POLY'); N = 80; sp.points.add(N - 1)
    for i in range(N):
        s = i / (N - 1); a = math.radians(200) + s * math.radians(160)
        sp.points[i].co = (x + (r + 0.5) * math.cos(a), y + (r + 0.5) * math.sin(a), 0.9 + s * (h - 0.0), 1)
    ob = bpy.data.objects.new('escada', cu); sc.collection.objects.link(ob); ob.data.materials.append(M['amarelo'])
tanque(-8.5, -13.5, 3.2, 8.0)
tanque(-0.5, -15.0, 3.8, 9.0)
tanque(-17, -20, 4.0, 10.0)

# coluna de destilação com plataformas e escada
CXc, CYc = 9.0, -11.0
cyl(1.1, 18, (CXc, CYc, 9), M['isol'], axis='Z', v=64, bevel=0)
cyl(1.1, 1.1, (CXc, CYc, 18.0), M['isol'], axis='Z', v=64, bevel=0, r2=0.3)
for z in (4, 8, 12, 16):
    cyl(1.9, 0.08, (CXc, CYc, z), M['estrutura'], axis='Z', v=48, bevel=0)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.9, minor_radius=0.03, major_segments=64, location=(CXc, CYc, z + 1.0)); finish(bpy.context.object, M['amarelo'])
for dx in (-0.25, 0.25):
    cyl(0.03, 17, (CXc + 1.25 + dx, CYc + 0.8, 8.5), M['amarelo'], axis='Z', v=8, bevel=0)
tubo([(CXc, CYc + 1.1, 17.0), (CXc, CYc + 2.4, 17.0), (CXc, CYc + 2.4, 6.0), (CXc, RY - 0.3, 6.0)], 0.2, M['isol'])

# trocador de calor casco-tubo sobre selas
cyl(0.65, 5.0, (-6.0, -7.8, 1.3), M['tubo_cz'], v=64, bevel=0.01)
for x in (-7.8, -4.2):
    cyl(0.9, 0.12, (x + (0.0 if x < -6 else 0.0), -7.8, 1.3), M['tubo_cz'], v=64, bevel=0.01)
    box((0.3, 1.2, 0.7), (x + 0.6 if x < -6 else x - 0.6, -7.8, 0.35), M['estrutura'], 0.01)
cyl(0.7, 0.7, (-8.85, -7.8, 1.3), M['tubo_cz'], v=64, bevel=0.02, r2=0.45)

# horizonte: mais tanques, torres e uma tocha (flare) ao longe
for (x, y, r, h) in [(-35, -60, 6, 12), (-20, -70, 7, 14), (15, -65, 5, 10), (30, -55, 6, 13), (45, -75, 8, 15)]:
    cyl(r, h, (x, y, h / 2), M['tanque'], axis='Z', v=48, bevel=0)
for (x, y, h) in [(5, -45, 28), (-8, -50, 22), (22, -48, 18)]:
    cyl(0.9, h, (x, y, h / 2), M['isol'], axis='Z', v=32, bevel=0)
cyl(0.35, 40, (-28, -40, 20), M['estrutura'], axis='Z', v=24, bevel=0)
mfl = mat('chama', (1, 0.5, 0.1), 0.5, emis=(1.0, 0.45, 0.08), es=40)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.2, location=(-28, -40, 41.0)); o = bpy.context.object; o.scale = (1, 1, 2.2); o.data.materials.append(mfl)

CENARIO = set(o.name for o in bpy.data.objects)
# ---------------- base (dois perfis U + chapa) ----------------
for y in (-0.42, 0.42):
    box((5.6, 0.16, 0.24), (0.2, y, 0.12), M['amarelo'], 0.008)
box((5.6, 1.0, 0.04), (0.2, 0, 0.26), M['amarelo'], 0.006)
box((5.6, 1.0, 0.04), (0.2, 0, BASE_TOP - 0.02), M['amarelo'], 0.006)
for x in (-2.4, -1.0, 0.6, 2.2):
    box((0.04, 0.84, 0.2), (x, 0, 0.14), M['amarelo'], 0.004)
# chumbadores no piso
for x in (-2.5, 2.9):
    for y in (-0.42, 0.42):
        porca((x, y + (0.13 if y > 0 else -0.13), 0.03), 0.03, 0.03)

# ---------------- motor elétrico (TEFC aletado) ----------------
MX = -2.35; ML = 1.25; MR = 0.40
cyl(MR, ML, (MX, 0, ZE), M['motor'], bevel=0.01, name='carcaca')
NF = 28
for i in range(NF):
    a = 2 * math.pi * i / NF
    if abs(math.sin(a) + 1) < 0.35: continue  # sem aletas embaixo (pés)
    r = MR + 0.035
    box((ML * 0.92, 0.014, 0.075), (MX, r * math.cos(a), ZE + r * math.sin(a)), M['motor'], 0.004, rot=(a + math.pi / 2, 0, 0))
# tampa dianteira e traseira
cyl(MR + 0.07, 0.10, (MX + ML / 2 + 0.05, 0, ZE), M['motor'], bevel=0.02)
cyl(MR * 0.55, 0.08, (MX + ML / 2 + 0.13, 0, ZE), M['motor'], bevel=0.015)
# tampa do ventilador com nervuras
cyl(MR + 0.075, 0.32, (MX - ML / 2 - 0.16, 0, ZE), M['motor'], bevel=0.03, r2=None)
cyl(MR + 0.03, 0.02, (MX - ML / 2 - 0.33, 0, ZE), M['aco_esc'], bevel=0.004)
for i in range(16):
    a = 2 * math.pi * i / 16
    box((0.02, 0.012, MR * 1.7), (MX - ML / 2 - 0.335, 0, ZE), M['motor'], 0.002, rot=(a, 0, 0))
# pés
for x in (MX - 0.42, MX + 0.42):
    box((0.18, 0.86, 0.06), (x, 0, BASE_TOP + 0.03), M['motor'], 0.008)
    box((0.14, 0.5, ZE - MR * 0.6 - BASE_TOP), (x, 0, (BASE_TOP + ZE - MR * 0.6) / 2 + 0.02), M['motor'], 0.01)
    for y in (-0.34, 0.34): porca((x, y, BASE_TOP + 0.075), 0.03, 0.028)
# caixa de ligação, olhal e placa
box((0.36, 0.30, 0.18), (MX + 0.15, 0, ZE + MR + 0.16), M['motor'], 0.02)
box((0.30, 0.26, 0.03), (MX + 0.15, 0, ZE + MR + 0.265), M['motor'], 0.008)
for dx in (-0.12, 0.12):
    for dy in (-0.1, 0.1):
        cyl(0.012, 0.012, (MX + 0.15 + dx, dy, ZE + MR + 0.285), M['zinc'], axis='Z', v=12, bevel=0.002)
cyl(0.03, 0.08, (MX + 0.15, 0.2, ZE + MR + 0.14), M['borracha'], axis='Y', v=24)  # prensa-cabo
bpy.ops.mesh.primitive_torus_add(major_radius=0.07, minor_radius=0.018, location=(MX - 0.35, 0, ZE + MR + 0.11)); o = bpy.context.object
o.rotation_euler = (math.radians(90), 0, 0); finish(o, M['zinc'])
cyl(0.02, 0.06, (MX - 0.35, 0, ZE + MR + 0.02), M['zinc'], axis='Z', v=16)
box((0.22, 0.004, 0.13), (MX - 0.05, MR + 0.075, ZE + 0.05), M['placa'], 0.002)

# ---------------- eixo com chaveta ----------------
EX0 = MX + ML / 2 + 0.17; EX1 = 2.85; ER = 0.075
eixo = cyl(ER, EX1 - EX0, ((EX0 + EX1) / 2, 0, ZE), M['aco'], v=128, bevel=0.003, name='eixo')
cyl(ER * 1.18, 0.05, (EX0 + 0.62, 0, ZE), M['aco'], v=96, bevel=0.004)  # ressalto
cyl(ER * 1.18, 0.05, (EX0 + 2.83, 0, ZE), M['aco'], v=96, bevel=0.004)
box((0.32, 0.026, 0.02), (EX1 - 0.22, 0, ZE + ER - 0.002), M['aco_esc'], 0.002)  # chaveta na ponta

# ---------------- acoplamento de garras (cubos + aranha vermelha) ----------------
CX = EX0 + 0.12
cyl(0.15, 0.13, (CX - 0.10, 0, ZE), M['aco'], bevel=0.012)
cyl(0.15, 0.13, (CX + 0.10, 0, ZE), M['aco'], bevel=0.012)
for i in range(6):
    a = 2 * math.pi * i / 6
    off = 0.06 if i % 2 == 0 else -0.06
    box((0.07, 0.07, 0.07), (CX + off * 0.5, 0.105 * math.cos(a), ZE + 0.105 * math.sin(a)), M['aco'], 0.012, rot=(a, 0, 0))
cyl(0.118, 0.06, (CX, 0, ZE), M['aranha'], bevel=0.01)
for dx in (-0.1, 0.1):
    cyl(0.012, 0.03, (CX + dx, 0, ZE + 0.15), M['aco_esc'], axis='Z', v=6)  # parafuso de fixação

# ---------------- mancais tipo UCP ----------------
def mancal(x):
    h = ZE - BASE_TOP
    box((0.20, 0.62, 0.07), (x, 0, BASE_TOP + 0.035), M['mancal'], 0.02)
    box((0.16, 0.30, h - 0.05), (x, 0, BASE_TOP + (h - 0.05) / 2 + 0.03), M['mancal'], 0.03)
    cyl(0.17, 0.20, (x, 0, ZE), M['mancal'], bevel=0.025)
    cyl(0.115, 0.215, (x, 0, ZE), M['aco'], bevel=0.008)  # anel interno do rolamento
    cyl(0.02, 0.05, (x, 0, ZE + 0.19), M['zinc'], axis='Z', v=6)  # graxeira
    cyl(0.012, 0.03, (x, 0, ZE + 0.225), M['zinc'], axis='Z', v=16)
    for y in (-0.24, 0.24): porca((x, y, BASE_TOP + 0.085), 0.035, 0.03)
mancal(EX0 + 0.85); mancal(EX0 + 2.6)

# ---------------- bomba centrífuga (carga) ----------------
PX = EX1 + 0.25   # centro da voluta
box((1.0, 0.9, 0.08), (PX, 0, BASE_TOP + 0.04), M['bomba'], 0.01)
box((0.30, 0.5, ZE - BASE_TOP - 0.35), (PX - 0.1, 0, BASE_TOP + (ZE - BASE_TOP - 0.35) / 2 + 0.06), M['bomba'], 0.02)
cyl(0.42, 0.30, (PX, 0, ZE), M['bomba'], bevel=0.04)                         # voluta
bpy.ops.mesh.primitive_torus_add(major_radius=0.40, minor_radius=0.12, major_segments=96, location=(PX, 0, ZE)); o = bpy.context.object
o.rotation_euler = (0, math.radians(90), 0); finish(o, M['bomba'])
cyl(0.16, 0.30, (PX - 0.28, 0, ZE), M['bomba'], bevel=0.02)                 # caixa de selagem
for k in range(10):
    a_ = 2 * math.pi * k / 10; cyl(0.016, 0.03, (PX - 0.16, 0.40 * math.cos(a_), ZE + 0.40 * math.sin(a_)), M['zinc'], v=6, bevel=0)
# sucção axial (+x) e recalque para cima, com flanges e válvula gaveta
cyl(0.11, 0.28, (PX + 0.29, 0, ZE), M['bomba'], bevel=0.01, r2=None)
flange((PX + 0.45, 0, ZE), 0.11)
tubo([(PX + 0.47, 0, ZE), (PX + 1.6, 0, ZE), (PX + 1.6, 0, 0.6), (PX + 1.6, -3.0, 0.6), (PX + 1.6, RY - 0.3, 3.71 + 0.22)], 0.11, M['tubo_vd'])
cyl(0.09, 0.30, (PX, 0, ZE + 0.62), M['bomba'], axis='Z', bevel=0.01)       # bocal de recalque
flange((PX, 0, ZE + 0.78), 0.09, axis='Z')
cyl(0.13, 0.36, (PX, 0, ZE + 1.0), M['aco_esc'], axis='Z', bevel=0.02)     # corpo da válvula
flange((PX, 0, ZE + 1.2), 0.09, axis='Z')
cyl(0.05, 0.6, (PX, 0.25, ZE + 1.0), M['aco_esc'], axis='Y', bevel=0.01)   # castelo
cyl(0.012, 0.4, (PX, 0.65, ZE + 1.0), M['aco'], axis='Y', v=16, bevel=0)  # haste
bpy.ops.mesh.primitive_torus_add(major_radius=0.18, minor_radius=0.018, major_segments=48, location=(PX, 0.82, ZE + 1.0)); o = bpy.context.object
o.rotation_euler = (math.radians(90), 0, 0); finish(o, M['vermelho'])
for k in range(3):
    box((0.36, 0.012, 0.012), (PX, 0.82, ZE + 1.0), M['vermelho'], 0, rot=(0, math.pi * k / 3, 0))
tubo([(PX, 0, ZE + 1.22), (PX, 0, 3.2), (PX, RY + 0.55, 3.2), (PX - 2.0, RY + 0.55, 3.2), (PX - 2.0, RY + 0.55, 3.71 + 0.18)], 0.09, M['tubo_vd'])
# manômetro no recalque
cyl(0.07, 0.03, (PX + 0.16, 0, ZE + 1.5), M['zinc'], axis='X', v=32, bevel=0.004)
mgv = mat('mostrador', (0.95, 0.95, 0.92), 0.3); cyl(0.06, 0.005, (PX + 0.178, 0, ZE + 1.5), mgv, axis='X', v=32, bevel=0)
cyl(0.012, 0.16, (PX + 0.08, 0, ZE + 1.5), M['zinc'], axis='X', v=12, bevel=0)

# ---------------- luz: fim de tarde entrando pela lateral + preenchimento ----------------
def luz(tipo, loc, rot, energy, color, size=1.0):
    bpy.ops.object.light_add(type=tipo, location=loc); L = bpy.context.object
    L.rotation_euler = [math.radians(r) for r in rot]; L.data.energy = energy; L.data.color = color
    if tipo == 'AREA': L.data.size = size
    if tipo == 'SUN': L.data.angle = math.radians(2.5)
    return L
sol = luz('SUN', (6, 6, 8), (74, 0, 215), 5.5, (1.0, 0.60, 0.30))   # sol baixo, atrás-esquerda: contraluz quente
luz('AREA', (-4.0, 5.0, 3.5), (-55, 0, 215), 200, (0.65, 0.78, 1.0), 6)   # céu azul preenchendo a frente

# poeira no ar (volume leve) só no EEVEE/Cycles se suportado
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 3)); vol = bpy.context.object; vol.scale = (120, 120, 30); vol.location = (0, -30, 12); vol.name = 'poeira'
mv = bpy.data.materials.new('poeira'); mv.use_nodes = True; nt = mv.node_tree
nt.nodes.remove(nt.nodes['Principled BSDF'])
pv = nt.nodes.new('ShaderNodeVolumePrincipled'); pv.inputs['Density'].default_value = 0.0018
pv.inputs['Color'].default_value = (1, 0.8, 0.6, 1)
nt.links.new(pv.outputs[0], nt.nodes['Material Output'].inputs['Volume']); vol.data.materials.append(mv)

# sonda de reflexo (EEVEE): captura o galpão em volta da máquina
if MOTOR == 'EEVEE':
    try:
        bpy.ops.object.lightprobe_add(type='SPHERE', location=(-0.5, 0, ZE + 0.3)); _pr = bpy.context.object
        _pr.data.influence_distance = 5.0
    except Exception as _e: print('sonda', _e)
# ---------------- raio-X ----------------
def raiox():
    """Tudo vira 'vidro' azulado com borda brilhante; o eixo fica sólido e um corte mostra a tensão
    crescendo do centro (zero) até a superfície (máxima), com hélices roxas brilhando."""
    vidro = bpy.data.materials.new('vidro'); vidro.use_nodes = True; nt = vidro.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL': nt.nodes.remove(n)
    out = nt.nodes['Material Output']
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs['Color'].default_value = (0.30, 0.60, 1.0, 1); em.inputs['Strength'].default_value = 0.7
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.12
    mx = nt.nodes.new('ShaderNodeMixShader'); add = nt.nodes.new('ShaderNodeAddShader')
    nt.links.new(lw.outputs['Facing'], mx.inputs['Fac']); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs['Surface'])
    if hasattr(vidro, 'surface_render_method'): vidro.surface_render_method = 'BLENDED'
    if hasattr(vidro, 'blend_method'):
        try: vidro.blend_method = 'BLEND'
        except Exception: pass
    keep = {'eixo'}
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.name not in keep and o.name != 'poeira' and o.name not in CENARIO:
            o.data.materials.clear(); o.data.materials.append(vidro)
    # piso e galpão escurecem
    M['piso'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.03, 0.035, 0.05, 1)
    for k in ('parede', 'pilar', 'faixa'):
        M[k].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.02, 0.02, 0.03, 1)
    bpy.data.objects['poeira'].hide_render = True
    for o in bpy.data.objects:
        if o.name in CENARIO and o.type in ('MESH', 'CURVE') and o.dimensions.x < 250: o.hide_render = True
    bg.inputs['Color'].default_value = (0, 0, 0, 1)
    for l in list(bg.inputs['Color'].links): wd.node_tree.links.remove(l)
    bg.inputs['Color'].default_value = (0.0, 0.0, 0.0, 1)
    sc.world.node_tree.nodes['Background'].inputs[1].default_value = 0.05
    if 'reflexo' in sc.world.node_tree.nodes: sc.world.node_tree.nodes['reflexo'].inputs['Strength'].default_value = 0.04
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.data.energy *= 0.25
    # eixo: aço escuro com emissão roxa na superfície (fresnel)
    e = bpy.data.objects['eixo']; me = bpy.data.materials.new('eixo_x'); me.use_nodes = True; nt = me.node_tree
    b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (0.12, 0.10, 0.16, 1); b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = 0.25
    b.inputs['Emission Color'].default_value = (*ROXO, 1)
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.35
    mr = nt.nodes.new('ShaderNodeMath'); mr.operation = 'MULTIPLY'; mr.inputs[1].default_value = 1.2
    nt.links.new(lw.outputs['Facing'], mr.inputs[0]); nt.links.new(mr.outputs[0], b.inputs['Emission Strength'])
    e.data.materials.clear(); e.data.materials.append(me)
    # disco de corte com gradiente radial (centro escuro -> borda roxa brilhante)
    xc = EX0 + 1.72
    bpy.ops.mesh.primitive_circle_add(vertices=128, radius=ER * 1.004, fill_type='NGON', location=(xc + 0.003, 0, ZE)); d = bpy.context.object
    d.rotation_euler = (0, math.radians(90), 0)
    md = bpy.data.materials.new('corte'); md.use_nodes = True; nt = md.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL': nt.nodes.remove(n)
    tc = nt.nodes.new('ShaderNodeTexCoord'); gr = nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type = 'SPHERICAL'
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / ER, 1 / ER, 1 / ER)
    inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    cr = nt.nodes.new('ShaderNodeValToRGB'); el = cr.color_ramp.elements
    el[0].color = (0.0, 0.0, 0.0, 1); el[1].position = 1.0; el[1].color = (0.85, 0.55, 1.0, 1)
    e2 = el.new(0.55); e2.color = (0.10, 0.03, 0.20, 1); e3 = el.new(0.85); e3.color = (0.45, 0.15, 0.85, 1)
    # anéis finos (curvas de nível da tensão)
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 2.2
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], gr.inputs['Vector'])
    nt.links.new(gr.outputs['Fac'], inv.inputs[1]); nt.links.new(inv.outputs[0], cr.inputs['Fac'])
    nt.links.new(cr.outputs['Color'], em.inputs['Color']); nt.links.new(em.outputs[0], nt.nodes['Material Output'].inputs['Surface'])
    d.data.materials.append(md)
    # parte do eixo depois do corte some (para o corte aparecer): esconder eixo e recriar só até o corte
    e.hide_render = True
    ea = cyl(ER, xc - EX0, ((EX0 + xc) / 2, 0, ZE), me, v=128, bevel=0.0, name='eixo_a')
    eb = cyl(ER, EX1 - xc, ((xc + EX1) / 2, 0, ZE), bpy.data.materials['vidro'], v=64, bevel=0.0, name='eixo_b'); eb.hide_render = True
    # hélices roxas brilhando na superfície (linhas que eram retas e torceram)
    mh = bpy.data.materials.new('helice'); mh.use_nodes = True; bh = mh.node_tree.nodes['Principled BSDF']
    bh.inputs['Base Color'].default_value = (*ROXO, 1); bh.inputs['Emission Color'].default_value = (0.70, 0.35, 1.0, 1); bh.inputs['Emission Strength'].default_value = 3
    for k in range(6):
        cu = bpy.data.curves.new('h%d' % k, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.004; cu.bevel_resolution = 3
        sp = cu.splines.new('POLY'); N = 160; x0 = EX0 + 0.2; x1 = xc; sp.points.add(N - 1)
        for i in range(N):
            t = i / (N - 1); x = x0 + (x1 - x0) * t; a = 2 * math.pi * k / 6 + 0.9 * t
            sp.points[i].co = (x, (ER + 0.003) * math.cos(a), ZE + (ER + 0.003) * math.sin(a), 1)
        ob = bpy.data.objects.new('h%d' % k, cu); sc.collection.objects.link(ob); ob.data.materials.append(mh)
    # setas de torque (anéis com ponta) nas duas pontas, azuis
    ma = bpy.data.materials.new('seta'); ma.use_nodes = True; ba = ma.node_tree.nodes['Principled BSDF']
    ba.inputs['Base Color'].default_value = (0.2, 0.6, 1, 1); ba.inputs['Emission Color'].default_value = (0.25, 0.65, 1, 1); ba.inputs['Emission Strength'].default_value = 5
    for xs, sgn in ((EX0 + 0.45, 1), (EX1 - 0.55, -1)):
        cu = bpy.data.curves.new('s', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.009
        sp = cu.splines.new('POLY'); N = 60; sp.points.add(N - 1)
        for i in range(N):
            a = sgn * (math.radians(20) + math.radians(260) * i / (N - 1)); r = 0.2
            sp.points[i].co = (xs, r * math.cos(a), ZE + r * math.sin(a), 1)
        ob = bpy.data.objects.new('seta', cu); sc.collection.objects.link(ob); ob.data.materials.append(ma)
        a = sgn * math.radians(280); r = 0.2
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.03, depth=0.07, location=(xs, r * math.cos(a), ZE + r * math.sin(a)))
        c = bpy.context.object; c.rotation_euler = (a + (math.pi if sgn > 0 else 0), 0, 0); c.data.materials.append(ma)
    return xc

# ---------------- câmeras e render ----------------
def camera(loc, alvo, lens, fstop=4.0):
    for o in [o for o in bpy.data.objects if o.type in ('CAMERA', 'EMPTY')]: bpy.data.objects.remove(o, do_unlink=True)
    bpy.ops.object.camera_add(location=loc); cam = bpy.context.object; sc.camera = cam; cam.data.lens = lens
    bpy.ops.object.empty_add(location=alvo); t = bpy.context.object
    c = cam.constraints.new('TRACK_TO'); c.target = t; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    cam.data.dof.use_dof = True; cam.data.dof.focus_object = t; cam.data.dof.aperture_fstop = fstop
    cam.data.clip_end = 200

feitos = []
def render(nome):
    sc.render.filepath = os.path.join(PASTA, 'planta_%s.png' % nome)
    t = time.time(); bpy.ops.render.render(write_still=True); feitos.append('%s %.1fs' % (nome, time.time() - t))

for modo in MODOS:
    if modo == 'planta':
        camera((-9.5, 9.0, 5.2), (0.5, -5.0, 3.0), 24, 11); render('planta')
    elif modo == 'heroi':
        camera(globals().get('CAM_H', (-5.6, 3.6, 1.5)), globals().get('ALVO_H', (-0.8, -0.6, 1.25)), 26, 6.3); render('heroi')
    elif modo == 'perto':
        camera((CX + 0.45, 0.95, ZE + 0.28), (CX + 0.05, 0, ZE), 55, 3.2); render('perto')
    elif modo == 'raiox':
        xc = raiox()
        camera(globals().get('CAM_X', (xc + 1.35, 1.15, ZE + 0.5)), (xc - 0.3, 0, ZE - 0.02), 40, 8.0); render('raiox')

open(os.path.join(PASTA, 'planta_tempo.txt'), 'w').write('motor=%s versao=%s total=%.1fs | %s\n' % (sc.render.engine, bpy.app.version_string, time.time() - T0, ' | '.join(feitos)))
print('ok', feitos)
