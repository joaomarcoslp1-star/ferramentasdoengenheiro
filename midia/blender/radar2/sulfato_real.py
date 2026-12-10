# Ferramentas do Engenheiro - Radar #2: planta de remoção de sulfato (representação didática genérica, não é a planta real)
# No PC: DIR=r'C:\Users\User\Downloads\blender-fde'; MODOS=['planta']; exec(open(DIR + r'\sulfato_real.py', encoding='utf-8').read())
# Modos: 'planta' (vista aérea no fim de tarde: tomada d'água, trens de membranas, tanques, casa de bombas e adutora para o deserto;
#        ANIM = giro lento da câmera), 'bomba' (bomba centrífuga em corte com a água azul; ANIM = rotor girando)
# ANIM renderiza quadro a quadro num laço (sem handler), em PASTA/<modo>_0001.png ...
import os
DIR = globals().get('DIR', os.path.join(os.path.expanduser('~'), 'Downloads', 'blender-fde'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
MODOS = globals().get('MODOS', ['planta', 'bomba'])
PASTA = globals().get('PASTA', os.path.join(DIR, 'sulfato'))
ANIM = globals().get('ANIM', False); QUADROS = globals().get('QUADROS', 150)
random.seed(7)

def suave(f):
    t = (f - 1) / max(1, QUADROS - 1); return t * t * (3 - 2 * t)

def laco(nome, passo):
    os.makedirs(PASTA, exist_ok=True); sc.render.image_settings.file_format = 'PNG'
    for f in range(1, QUADROS + 1):
        passo(suave(f), f); bpy.context.view_layer.update()
        sc.render.filepath = os.path.join(PASTA, '%s_%04d.png' % (nome, f)); bpy.ops.render.render(write_still=True)
    print('ok clipe', nome, round(time.time() - T0), 's')

for modo in MODOS:
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    M = dict(
        mar=agua('golfo', (0.02, 0.10, 0.12), 0.04, onda=0.5),
        areia=mat('areia', (0.62, 0.47, 0.30), 0.9, 0, ruido=0.05, bump=0.3),
        concreto=mat('concreto', (0.55, 0.54, 0.50), 0.8, 0, ruido=2, bump=0.05),
        branco=mat('vaso', (0.86, 0.87, 0.88), 0.35, 0.1, ruido=3),
        azul=mat('azul_tubo', (0.05, 0.25, 0.65), 0.35, 0.3, ruido=5),
        aco=mat('aco', (0.55, 0.56, 0.58), 0.3, 1.0, ruido=20),
        galpao=mat('galpao', (0.75, 0.76, 0.74), 0.5, 0.5, ruido=1),
        tanque=mat('tanque', (0.80, 0.80, 0.78), 0.45, 0.3, ruido=1),
        ciano=mat('ciano', (0.0, 0.64, 0.78), 0.4, 0.1),
        agua_viva=mat('agua_viva', (0.1, 0.6, 1.0), 0.1, 0, emis=(0.1, 0.55, 1.0), es=2.5, alpha=0.85),
        vidro=mat('vidro', (0.7, 0.8, 0.85), 0.05, 0.0, transm=0.9, alpha=0.25),
        rotor=mat('rotor', (0.70, 0.55, 0.30), 0.25, 1.0, ruido=30),
        escuro=mat('escuro', (0.03, 0.03, 0.035), 0.7, 0),
    )
    if modo == 'planta':
        ceu(9, 250, forca=0.45, expo=-2.2, sol_energia=5.0)
        bpy.ops.mesh.primitive_plane_add(size=30000, location=(0, 0, 0)); bpy.context.object.data.materials.append(M['areia'])
        bpy.ops.mesh.primitive_plane_add(size=1, location=(-7700, 0, 0.6)); o = bpy.context.object; o.scale = (15000, 30000, 1); o.data.materials.append(M['mar'])
        # tomada d'água: píer e tubo até a planta
        caixa((180, 14, 3), (-290, -60, 2), M['concreto'], nome='pier')
        cil((-380, -60, 1.5), (-75, -60, 1.5), 2.2, M['azul'], v=24)
        # galpões dos trens de membranas (2 fileiras), com vasos brancos aparecendo pelas laterais abertas
        for gy in (-30, 40):
            caixa((260, 44, 1.0), (60, gy, 0.5), M['concreto'], nome='base')
            for k in range(9):
                x0 = -60 + k * 30
                for c in range(4):
                    for z in (3, 5.2, 7.4):
                        cil((x0 - 11, gy - 15 + c * 10, z), (x0 + 11, gy - 15 + c * 10, z), 0.9, M['branco'], v=16)
                cil((x0 - 12, gy - 20, 2), (x0 - 12, gy + 20, 2), 0.7, M['azul'], v=12)
            # cobertura leve sobre treliça
            caixa((262, 46, 0.6), (60, gy, 12.5), M['galpao'], nome='telhado')
            for k in range(10):
                for s in (-1, 1): cil((-70 + k * 29, gy + s * 22, 1), (-70 + k * 29, gy + s * 22, 12.3), 0.4, M['aco'], v=8)
        # tanques de água tratada
        for i, (x, y) in enumerate(((260, -60), (260, 10), (260, 80), (330, -25), (330, 45))):
            cil((x, y, 0), (x, y, 16), 24, M['tanque'], v=64, nome='tanque')
            cil((x, y, 16), (x, y, 16.6), 24.6, M['ciano'], v=64)
        # casa de bombas e adutora para o deserto
        caixa((60, 34, 14), (420, 10, 7), M['galpao'], nome='casa_bombas', bevel=0.4)
        for k in range(3):
            cil((450, -6 + k * 16, 1.6), (2600, -6 + k * 16 + 600, 1.6), 1.6, M['azul'], v=20, nome='adutora')
        for k in range(30):
            x = 520 + k * 70; y = 10 + (x - 450) * 600 / 2150
            caixa((3, 60, 1.2), (x, y, 0.6), M['concreto'], rot=(0, 0, math.atan2(600, 2150)), nome='berco')
        cam = camera((20, -360, 120), (90, 20, 0), 30)
        def passo(t, f):
            a = -0.22 + 0.30 * t
            p = Vector((90, 0, 0)) + Matrix.Rotation(a, 4, 'Z') @ Vector((-60, -340, 125 - 30 * t)); mira(cam, p, (110, 20, 0))
        if ANIM: laco('planta', passo)
        else: passo(0.5, 1); render(PASTA, 'planta')
    if modo == 'bomba':
        ceu(30, 200, forca=0.25, expo=-2.6, sol_energia=2.0)
        bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -1.6)); bpy.context.object.data.materials.append(M['escuro'])
        # voluta em corte: toro achatado de vidro e meia carcaça de aço
        bpy.ops.mesh.primitive_torus_add(major_radius=1.15, minor_radius=0.35, location=(0, 0, 0), rotation=(math.pi / 2, 0, 0)); v = bpy.context.object
        v.data.materials.append(M['vidro'])
        bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=1.55, depth=0.9, location=(0, 0.25, 0), rotation=(math.pi / 2, 0, 0)); cs = bpy.context.object; cs.data.materials.append(M['aco'])
        bpy.ops.mesh.primitive_cube_add(size=4, location=(0, -2, 0)); cut = bpy.context.object
        bo = cs.modifiers.new('c', 'BOOLEAN'); bo.object = cut; bo.operation = 'DIFFERENCE'; cut.hide_render = True; cut.hide_viewport = True
        # bocal de sucção (eixo Y) e recalque (tangente, para cima)
        cil((0, -0.2, 0), (0, -2.6, 0), 0.42, M['vidro'], v=32)
        cil((1.15, 0, 0.2), (1.15, 0, 2.8), 0.36, M['vidro'], v=32)
        # água: fio luminoso entrando pelo centro e saindo pelo recalque
        tubo([(0, -2.6, 0), (0, -0.4, 0)], 0.2, M['agua_viva'])
        tubo([(0.0, 0, 0), (0.6, 0, -0.9), (1.15, 0, -0.6), (1.4, 0, 0.0), (1.15, 0, 0.6), (1.15, 0, 2.8)], 0.12, M['agua_viva'])
        # rotor fechado com 6 pás curvas
        rot = bpy.data.objects.new('rotor', None); link(rot)
        cil((0, -0.12, 0), (0, 0.12, 0), 0.95, M['rotor'], v=64).parent = rot
        for i in range(6):
            a = i * math.pi / 3
            pts = [(math.cos(a + 0.9 * s) * (0.2 + 0.7 * s), -0.16, math.sin(a + 0.9 * s) * (0.2 + 0.7 * s)) for s in (0, 0.33, 0.66, 1)]
            tubo(pts, 0.05, M['rotor']).parent = rot
        cil((0, 0.2, 0), (0, 3.2, 0), 0.12, M['aco'], v=24)   # eixo para o motor
        caixa((1.2, 1.6, 1.2), (0, 3.6, 0), M['ciano'], bevel=0.08, nome='motor')
        bpy.ops.object.light_add(type='AREA', location=(-3, -4, 3)); a = bpy.context.object; a.data.energy = 600; a.data.size = 4
        a.rotation_euler = (math.radians(55), 0, math.radians(-35))
        bpy.ops.object.light_add(type='AREA', location=(3, -2, -1)); a = bpy.context.object; a.data.energy = 250; a.data.size = 3; a.data.color = (0.4, 0.6, 1)
        a.rotation_euler = (math.radians(100), 0, math.radians(55))
        cam = camera((-5.0, -4.2, 2.0), (0.3, 0, 0.3), 45)
        def passo(t, f):
            rot.rotation_euler = (0, -t * math.pi * 6, 0)
            mira(cam, Vector((-5.0 + 0.9 * t, -4.2 + 0.4 * t, 2.0 - 0.6 * t)), (0.3, 0, 0.3))
        if ANIM: laco('bomba', passo)
        else: passo(0.3, 1); render(PASTA, 'bomba')
