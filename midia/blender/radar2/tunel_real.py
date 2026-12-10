# Ferramentas do Engenheiro - Radar #2: tuneladora de 14 m (Túnel de Kowloon Bay, Hong Kong) - representação didática
# No PC: DIR=r'C:\Users\User\Downloads\blender-fde'; MODOS=['corte']; exec(open(DIR + r'\tunel_real.py', encoding='utf-8').read())
# Modos: 'corte' (terreno em corte com a tuneladora cavando; ANIM gira a cabeça de corte), 'tunel' (túnel pronto, à noite, com carro)
import os
DIR = globals().get('DIR', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
MODOS = globals().get('MODOS', ['corte', 'tunel'])
PASTA = globals().get('PASTA', os.path.join(DIR, 'tunel'))
ANIM = globals().get('ANIM', False); QUADROS = globals().get('QUADROS', 150)
random.seed(5)
R = 7.0  # raio de escavação (14 m)

def estratos():
    m = bpy.data.materials.new('estratos'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.95
    tc = t.nodes.new('ShaderNodeTexCoord'); sep = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Object'], sep.inputs[0])
    nz = t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 0.08; nz.inputs['Detail'].default_value = 6
    t.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    ad = t.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 6.0
    t.links.new(nz.outputs['Fac'], ad.inputs[0]); t.links.new(sep.outputs['Z'], ad.inputs[2])
    mp = t.nodes.new('ShaderNodeMapRange'); mp.inputs['From Min'].default_value = -30; mp.inputs['From Max'].default_value = 24
    t.links.new(ad.outputs[0], mp.inputs['Value'])
    rp = t.nodes.new('ShaderNodeValToRGB'); el = rp.color_ramp.elements
    el[0].position = 0.0; el[0].color = (0.16, 0.15, 0.15, 1); el[1].position = 1.0; el[1].color = (0.40, 0.27, 0.15, 1)
    for pos, c in ((0.35, (0.22, 0.21, 0.20, 1)), (0.55, (0.30, 0.22, 0.14, 1)), (0.7, (0.45, 0.33, 0.20, 1)), (0.85, (0.33, 0.24, 0.15, 1))):
        e = el.new(pos); e.color = c
    rp.color_ramp.interpolation = 'CONSTANT'
    t.links.new(mp.outputs['Result'], rp.inputs['Fac']); t.links.new(rp.outputs['Color'], b.inputs['Base Color'])
    n2 = t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 3; n2.inputs['Detail'].default_value = 12
    bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.6
    t.links.new(n2.outputs['Fac'], bu.inputs['Height']); t.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    return m

M = dict(
    solo=mat('solo', (0.36, 0.27, 0.18), 0.95, 0, ruido=0.6, bump=0.6),
    rocha=mat('rocha', (0.30, 0.28, 0.26), 0.9, 0, ruido=1.5, bump=0.8),
    seg=mat('segmento', (0.42, 0.41, 0.40), 0.8, 0, ruido=3, bump=0.15),
    junta=mat('junta', (0.15, 0.15, 0.15), 0.9, 0),
    escudo=mat('escudo', (0.10, 0.32, 0.18), 0.4, 0.6, ruido=8, bump=0.1),
    cabeca=mat('cabeca_corte', (0.75, 0.50, 0.08), 0.45, 0.5, ruido=10, bump=0.1),
    aco=mat('aco', (0.6, 0.6, 0.62), 0.25, 1.0, ruido=30),
    asfalto=mat('asfalto', (0.05, 0.05, 0.055), 0.6, 0, ruido=20, bump=0.1),
    faixa=mat('faixa', (0.9, 0.9, 0.85), 0.5, 0, emis=(1, 1, 0.9), es=0.3),
    luz=mat('luminaria', (1, 0.95, 0.85), 0.4, 0, emis=(1.0, 0.92, 0.8), es=30),
    farol=mat('farol', (1, 1, 1), 0.2, 0, emis=(1, 0.97, 0.9), es=60),
    lanterna=mat('lanterna', (1, 0.05, 0.02), 0.2, 0, emis=(1, 0.05, 0.02), es=40),
    carro=mat('carro', (0.55, 0.02, 0.02), 0.25, 0.6),
    vidro=mat('vidro', (0.02, 0.03, 0.04), 0.05, 0.5),
    agua=agua('baia', (0.03, 0.06, 0.07), 0.06),
    predio=mat('predio', (0.62, 0.62, 0.64), 0.5, 0.3, ruido=1, bump=0.05),
    janela=mat('janela', (0.1, 0.12, 0.15), 0.1, 0.6, emis=(1.0, 0.8, 0.55), es=2.0),
)

def anel(x0, comp=2.0, r_in=R - 0.45, r_out=R, nseg=7, m=None):
    # anel de segmentos pré-moldados (tubo curto com juntas)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=r_out, depth=comp - 0.04, location=(x0 + comp / 2, 0, 0), rotation=(0, math.pi / 2, 0))
    o = bpy.context.object; o.data.materials.append(m or M['seg'])
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=r_in, depth=comp + 0.2, location=(x0 + comp / 2, 0, 0), rotation=(0, math.pi / 2, 0))
    furo = bpy.context.object; furo.hide_render = True; furo.hide_viewport = True
    b = o.modifiers.new('furo', 'BOOLEAN'); b.object = furo; b.operation = 'DIFFERENCE'; b.solver = 'MANIFOLD' if 'MANIFOLD' in [e.identifier for e in b.bl_rna.properties['solver'].enum_items] else 'FAST'
    bpy.ops.object.shade_smooth()
    for k in range(nseg):  # juntas longitudinais dos segmentos
        a = 2 * math.pi * (k + 0.5 * (int(x0 / comp) % 2)) / nseg
        caixa((comp, 0.06, 0.06), (x0 + comp / 2, (r_in + 0.02) * math.cos(a), (r_in + 0.02) * math.sin(a)), M['junta'])
    return o

def cabeca_corte():
    g = bpy.data.objects.new('CABECA', None); link(g); g.location = (0, 0, 0)
    pecas = [cil((0, 0, 0), (0.9, 0, 0), R - 0.05, M['cabeca'], v=96, nome='disco')]
    pecas.append(cil((0.9, 0, 0), (1.5, 0, 0), 1.6, M['aco'], v=48))
    for k in range(8):  # raios (braços)
        a = 2 * math.pi * k / 8
        pecas.append(caixa((0.6, 0.9, 2 * R - 0.6), (1.15, 0, 0), M['cabeca'], rot=(a, 0, 0)))
    for k in range(70):  # cortadores de disco
        rr = 1.6 + (R - 2.0) * ((k * 0.618) % 1); a = k * 2.39996
        pecas.append(cil((1.45, rr * math.cos(a), rr * math.sin(a)), (1.75, rr * math.cos(a), rr * math.sin(a)), 0.22, M['aco'], v=16))
    for p in pecas: p.parent = g
    return g

for modo in MODOS:
    for o in list(sc.objects): bpy.data.objects.remove(o, do_unlink=True)
    if modo == 'corte':
        sol = ceu(10, 300, forca=0.45, expo=-2.3, sol_energia=5.0)
        # bloco de terreno em corte (metade com y<0 removida para ver a tuneladora)
        verts, faces = [], []
        bpy.ops.mesh.primitive_cube_add(size=1, location=(-25, 25, -4)); t = bpy.context.object; t.scale = (140, 50, 48)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); t.data.materials.append(estratos())
        bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=R, depth=161.5, location=(-79.25, 0, 0), rotation=(0, math.pi / 2, 0)); furo = bpy.context.object
        furo.hide_render = True; furo.hide_viewport = True
        b = t.modifiers.new('furo', 'BOOLEAN'); b.object = furo; b.operation = 'DIFFERENCE'; b.solver = 'EXACT'
        caixa((140, 0.3, 4), (-25, 0.15, 20), M['solo'])  # faixa de solo mais claro no topo
        # mar e cidade ao fundo (Hong Kong)
        caixa((3000, 3000, 1), (0, 0, 19.2), M['agua'], nome='mar') if False else None
        caixa((400, 400, 1), (-25, 260, 19.5), M['agua'], nome='baia')
        for i in range(70):
            x, y = random.uniform(-250, 200), random.uniform(90, 300); h = random.uniform(40, 160)
            o = caixa((random.uniform(15, 30), random.uniform(15, 30), h), (x, y, 20 + h / 2), M['predio'], nome='torre')
            o.data.materials.append(M['janela'])
            for p in o.data.polygons:
                if abs(p.normal.z) < 0.5 and random.random() < 0.6: p.material_index = 1
        # túnel revestido atrás da máquina + escudo + cabeça de corte na frente
        for k in range(30): anel(-14 - 2 * (k + 1))
        cil((-14, 0, 0), (0, 0, 0), R - 0.02, M['escudo'], v=96, nome='escudo')
        cab = cabeca_corte(); cab.location = (-0.9, 0, 0)
        for k in range(12):  # carro de backup com trilhos/vagões
            caixa((4.5, 3, 2.6), (-20 - k * 5.2, 0, -R + 2.2), M['escudo'] if k % 2 else M['aco'], bevel=0.1)
        cam = camera((34, -38, 5), (-6, 0, -1), 30 if not VERTICAL else 20)
        cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 50; cam.data.dof.aperture_fstop = 4
        if ANIM:
            sc.frame_start, sc.frame_end = 1, QUADROS
            sc.frame_set(1); cab.rotation_euler = (0, 0, 0); cab.keyframe_insert('rotation_euler')
            sc.frame_set(QUADROS); cab.rotation_euler = (math.radians(120), 0, 0); cab.keyframe_insert('rotation_euler')
            for fc in cab.animation_data.action.fcurves if hasattr(cab.animation_data.action, 'fcurves') else []:
                for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
        render(PASTA, 'corte', ANIM)
    elif modo == 'tunel':
        wd = bpy.data.worlds.new('escuro'); sc.world = wd; wd.use_nodes = True
        wd.node_tree.nodes['Background'].inputs['Color'].default_value = (0.01, 0.012, 0.016, 1); sc.view_settings.exposure = -0.3
        for k in range(90): anel(-2 * k + 8)
        caixa((200, 11, 0.5), (-80, 0, -R + 2.3), M['asfalto'], nome='pista')
        for k in range(45):
            caixa((3, 0.15, 0.01), (-4 - k * 4, 0, -R + 2.56), M['faixa'])
            for s in (-1, 1):
                a = math.radians(55) * s
                caixa((2.5, 0.25, 0.12), (-2 - k * 4, (R - 0.6) * math.sin(a), (R - 0.6) * math.cos(a)), M['luz'], rot=(-a, 0, 0))
        # luz real das luminárias (em EEVEE a emissão sozinha não ilumina as paredes)
        for k in range(0, 45, 2):
            for s in (-1, 1):
                a = math.radians(55) * s
                bpy.ops.object.light_add(type='AREA', location=(-2 - k * 4, (R - 0.9) * math.sin(a), (R - 0.9) * math.cos(a)))
                L = bpy.context.object; L.data.shape = 'RECTANGLE'; L.data.size, L.data.size_y = 2.5, 0.3
                L.data.energy = 600; L.data.color = (1.0, 0.9, 0.75); L.rotation_euler = (-a, 0, 0)
        for s in (-1, 1): caixa((120, 0.4, 1.0), (-60, s * 5.3, -R + 3.0), M['seg'])  # barreiras
        # carro vindo na direção da câmera
        cg = bpy.data.objects.new('CARRO', None); link(cg); cg.location = (-40, -2.3, -R + 2.55)
        for p in (caixa((4.4, 1.8, 0.8), (0, 0, 0.6), M['carro'], bevel=0.15), caixa((2.4, 1.6, 0.6), (-0.3, 0, 1.25), M['vidro'], bevel=0.15),
                  caixa((0.05, 0.35, 0.15), (2.21, 0.6, 0.75), M['farol']), caixa((0.05, 0.35, 0.15), (2.21, -0.6, 0.75), M['farol'])):
            p.parent = cg
        for s in (-1, 1):
            bpy.ops.object.light_add(type='SPOT', location=(2.3, s * 0.6, 0.75)); L = bpy.context.object; L.parent = cg
            L.data.energy = 3000; L.data.spot_size = math.radians(50); L.rotation_euler = (0, math.radians(-90), 0)
        cam = camera((-4, 2.8, -R + 4.2), (-50, -0.5, -R + 3.2), 24 if not VERTICAL else 16)
        if ANIM:
            sc.frame_start, sc.frame_end = 1, QUADROS
            sc.frame_set(1); cg.location.x = -110; cg.keyframe_insert('location')
            sc.frame_set(QUADROS); cg.location.x = -12; cg.keyframe_insert('location')
        render(PASTA, 'tunel', ANIM)
print('fim', round(time.time() - T0), 's')
