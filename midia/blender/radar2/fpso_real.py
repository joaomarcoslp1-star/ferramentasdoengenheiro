# Ferramentas do Engenheiro - Radar #2: FPSO P-80 (representação didática genérica de um FPSO do pré-sal), pôr do sol
# No PC: DIR=r'C:\Users\User\Downloads\blender-fde'; MODOS=['mar']; exec(open(DIR + r'\fpso_real.py', encoding='utf-8').read())
# Modos: 'mar' (drone ao pôr do sol; ANIM = giro lento), 'compressor' (raio-X do cilindro de compressão de gás; ANIM = pistão comprimindo)
import os
DIR = globals().get('DIR', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
MODOS = globals().get('MODOS', ['mar', 'compressor'])
PASTA = globals().get('PASTA', os.path.join(DIR, 'fpso'))
ANIM = globals().get('ANIM', False); QUADROS = globals().get('QUADROS', 150)
random.seed(11)
L, B, D, CAL = 330, 58, 31, 21   # comprimento, boca, pontal, calado (m) - valores de ordem de grandeza

M = dict(
    mar=agua('oceano', (0.01, 0.035, 0.06), 0.03, onda=0.9),
    casco=mat('casco', (0.08, 0.10, 0.12), 0.5, 0.3, ruido=0.2, bump=0.1),
    linha_agua=mat('fundo_vermelho', (0.40, 0.05, 0.03), 0.6, 0.2, ruido=1),
    convés=mat('conves', (0.25, 0.30, 0.22), 0.7, 0.2, ruido=2),
    modulo=mat('modulo', (0.70, 0.70, 0.68), 0.5, 0.6, ruido=3),
    amarelo=mat('amarelo', (0.85, 0.60, 0.05), 0.45, 0.2, ruido=4),
    branco=mat('branco', (0.85, 0.86, 0.87), 0.5, 0.1, ruido=2),
    tubo=mat('tubulacao', (0.55, 0.56, 0.58), 0.3, 1.0, ruido=20),
    laranja=mat('laranja', (0.9, 0.35, 0.05), 0.5, 0.1),
    chama=mat('chama', (1, 0.4, 0.05), 0.5, 0, emis=(1.0, 0.35, 0.05), es=12, alpha=0.9),
    luz=mat('luz_conves', (1, 0.85, 0.6), 0.5, 0, emis=(1.0, 0.82, 0.55), es=15),
    heli=mat('heliponto', (0.10, 0.35, 0.15), 0.6, 0),
    vidro=mat('vidro', (0.2, 0.3, 0.35), 0.05, 0.3, transm=0.7, alpha=0.6),
    gas=mat('gas', (1.0, 0.25, 0.12), 0.3, 0, emis=(1.0, 0.25, 0.12), es=3.0),
    pistao=mat('pistao', (0.6, 0.62, 0.65), 0.2, 1.0, ruido=40),
    escuro=mat('escuro', (0.02, 0.02, 0.025), 0.8, 0),
)

def casco():
    # casco com proa arredondada e popa reta
    n = 40; verts = []; faces = []
    perfil = []
    for i in range(n + 1):
        x = -L / 2 + L * i / n
        meia = B / 2
        if x > L / 2 - 40: meia = B / 2 * math.sqrt(max(0.05, 1 - ((x - (L / 2 - 40)) / 40) ** 2))
        perfil.append((x, meia))
    for (x, m) in perfil:
        for (y, z) in ((-m, D - CAL), (-m * 0.97, -CAL), (m * 0.97, -CAL), (m, D - CAL)):
            verts.append((x, y, z))
    for i in range(n):
        for k in range(4):
            a, b = i * 4 + k, i * 4 + (k + 1) % 4
            faces.append((a, b, b + 4, a + 4))
    faces.append((0, 1, 2, 3)); faces.append(tuple(range(4 * n, 4 * n + 4))[::-1])
    o = malha('casco', verts, faces, M['casco'], suave=False)
    o.data.materials.append(M['linha_agua'])
    for p in o.data.polygons:
        if p.center.z < -CAL + 3: p.material_index = 1
    return o

for modo in MODOS:
    for o in list(sc.objects): bpy.data.objects.remove(o, do_unlink=True)
    if modo == 'mar':
        ceu(3, 280, forca=0.55, expo=-1.8, sol_energia=4.5, sol_cor=(1.0, 0.55, 0.3))
        bpy.ops.mesh.primitive_plane_add(size=8000, location=(0, 0, 0)); mar = bpy.context.object; mar.data.materials.append(M['mar'])
        casco()
        Z = D - CAL
        caixa((L - 30, B - 2, 1), (-5, 0, Z + 0.5), M['convés'], nome='conves')
        # módulos de processo (topsides) com tubulação
        for i in range(13):
            x = -L / 2 + 62 + i * 18.5
            for s in (-1, 1):
                h = random.choice((12, 16, 20, 24))
                caixa((16.5, 22, h), (x, s * 13, Z + 4 + h / 2), random.choice((M['modulo'], M['modulo'], M['amarelo'])), bevel=0.2)
                for k in range(int(h / 4)):
                    caixa((16.8, 22.3, 0.35), (x, s * 13, Z + 4 + k * 4), M['amarelo'])
                for k in range(3):
                    cil((x - 10, s * 13 + random.uniform(-9, 9), Z + 6 + k * 5), (x + 10, s * 13 + random.uniform(-9, 9), Z + 6 + k * 5), 0.5, M['tubo'], v=10)
                caixa((20, 22, 0.4), (x, s * 13, Z + 4), M['amarelo'])
            if i % 2 == 0: cil((x - 6, 0, Z + 4), (x - 6, 0, Z + 32), 2.0, M['tubo'], v=20)  # vasos/colunas verticais
            caixa((18.5, 3, 0.6), (x, 0, Z + 10), M['tubo'])  # rack central
        # acomodação + heliponto na popa
        caixa((26, 44, 24), (-L / 2 + 22, 0, Z + 12), M['branco'], bevel=0.3)
        for k in range(5):
            caixa((26.2, 44.2, 0.6), (-L / 2 + 22, 0, Z + 4 + k * 4.5), M['luz'])
        cil((-L / 2 + 10, 0, Z + 25), (-L / 2 + 10, 0, Z + 26), 14, M['heli'], v=48)
        # tocha inclinada na proa
        cil((L / 2 - 35, 0, Z + 2), (L / 2 + 5, 0, Z + 95), 1.6, M['tubo'], v=12)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=3, location=(L / 2 + 6, 0, Z + 100)); f = bpy.context.object
        f.scale = (0.7, 0.7, 1.6); f.data.materials.append(M['chama'])
        bpy.ops.object.light_add(type='POINT', location=(L / 2 + 6, 0, Z + 100)); pl = bpy.context.object; pl.data.energy = 8e5; pl.data.color = (1, 0.5, 0.15)
        # guindastes
        for (x, s) in ((-60, 1), (60, -1)):
            cil((x, s * 27, Z), (x, s * 27, Z + 18), 1.5, M['amarelo'], v=12)
            cil((x, s * 27, Z + 18), (x + 35, s * 27, Z + 40), 0.8, M['amarelo'], v=6)
        # risers saindo do bordo (balcão) e entrando no mar
        for k in range(10):
            x = -40 + k * 9
            tubo([(x, B / 2 + 2, Z - 2), (x + 2, B / 2 + 6, -2), (x + 6, B / 2 + 18, -40)], 0.4, M['amarelo'])
        caixa((100, 4, 3), (0, B / 2 + 2, Z - 1), M['amarelo'], nome='balcao_risers')
        for k in range(14):  # luzes do convés
            bpy.ops.object.light_add(type='POINT', location=(-L / 2 + 40 + k * 20, random.choice((-1, 1)) * 20, Z + 30)); lp = bpy.context.object
            lp.data.energy = 30000; lp.data.color = (1, 0.8, 0.55)
        cam = camera((190, -170, 38), (-10, 0, 22), 30 if not VERTICAL else 20)
        if ANIM:
            sc.frame_start, sc.frame_end = 1, QUADROS
            for f_, ang in ((1, -0.12), (QUADROS, 0.12)):
                sc.frame_set(f_); p = Matrix.Rotation(ang, 4, 'Z') @ Vector((190, -170, 38)); mira(cam, p, (-10, 0, 22))
                cam.keyframe_insert('location'); cam.keyframe_insert('rotation_euler')
        render(PASTA, 'mar', ANIM)
    elif modo == 'compressor':
        wd = bpy.data.worlds.new('estudio'); sc.world = wd; wd.use_nodes = True
        wd.node_tree.nodes['Background'].inputs['Color'].default_value = (0.004, 0.005, 0.008, 1); sc.view_settings.exposure = -0.5
        caixa((40, 40, 1), (0, 0, -2.5), M['escuro'])
        cil((-4, 0, 0), (4, 0, 0), 1.55, M['vidro'], v=96, nome='camisa')
        gas = cil((-3.9, 0, 0), (0.0, 0, 0), 1.45, M['gas'], v=64, nome='gas')
        pis = cil((0.0, 0, 0), (0.6, 0, 0), 1.48, M['pistao'], v=64, nome='pistao')
        haste = cil((0.6, 0, 0), (7.0, 0, 0), 0.35, M['pistao'], v=32, nome='haste')
        for x in (-4.1, 4.1): cil((x - 0.15, 0, 0), (x + 0.15, 0, 0), 1.9, M['tubo'], v=64)
        bpy.ops.object.light_add(type='AREA', location=(0, -6, 6)); a = bpy.context.object; a.data.energy = 3000; a.data.size = 8
        a.rotation_euler = (math.radians(45), 0, 0)
        bpy.ops.object.light_add(type='AREA', location=(-6, 5, 3)); a2 = bpy.context.object; a2.data.energy = 1500; a2.data.size = 5
        a2.data.color = (0.4, 0.6, 1.0); a2.rotation_euler = (math.radians(-60), math.radians(-40), 0)
        cam = camera((1.5, -13, 4.0), (0.5, 0, 0), 35 if not VERTICAL else 24)
        if ANIM:  # pistão avança e o gás se comprime (escala didática, não 1:250)
            sc.frame_start, sc.frame_end = 1, QUADROS
            for f_, xp in ((1, 0.0), (QUADROS, -3.2)):
                sc.frame_set(f_)
                pis.location.x = xp + 0.3; pis.keyframe_insert('location')
                haste.location.x = xp + 3.8; haste.keyframe_insert('location')
                comp = (xp + 3.9); gas.scale.z = max(0.05, comp / 3.9); gas.location.x = -3.9 + comp / 2; gas.keyframe_insert('scale'); gas.keyframe_insert('location')
        render(PASTA, 'compressor', ANIM)
print('fim', round(time.time() - T0), 's')
