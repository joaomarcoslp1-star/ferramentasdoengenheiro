# Ato 3 — Despoeiramento. Planos: 'duto' (7 s), 'filtro' (9 s: captura + pulso de limpeza), 'ventilador' (4 s). 30 fps.
import os
DIR = globals().get('DIR', '/home/claude/ferramentasdoengenheiro/midia/blender/radar2')
CAL = globals().get('CAL', os.path.join(os.path.dirname(DIR), 'calcimento') if os.path.isdir(os.path.join(os.path.dirname(DIR), 'calcimento')) else os.path.join(DIR, 'calcimento'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
exec(open(os.path.join(DIR, 'pecas.py'), encoding='utf-8').read())
for f in ('caminhao.py', 'filtro.py', 'fabrica.py', 'anim.py', 'po.py', 'desgaste.py', 'cenario.py'): exec(open(os.path.join(CAL, f), encoding='utf-8').read())
SHOT = globals().get('SHOT', 'duto'); PASTA = globals().get('PASTA', '/home/claude/calcimento/r_' + SHOT)
QUADROS = globals().get('QUADROS', None); os.makedirs(PASTA, exist_ok=True)
M = _mats_fabrica()
ceu(24, 130, forca=0.6, expo=-4.2, sol_energia=4.5, sol_cor=(1.0, 0.86, 0.72))
solo = mat_solo_variado()
bpy.ops.mesh.primitive_plane_add(size=3000); bpy.context.object.data.materials.append(solo)

def duto_cortado(p1, p2, R, a_corte=(math.radians(-110), math.radians(35)), M=M):
    """Duto com uma janela de corte voltada para -Y (câmera): casca de a_corte[1] até a_corte[0]+2π, bordas azuis."""
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1; L = d.length; t = d.normalized()
    ref = Vector((0, 0, 1)) if abs(t.z) < 0.9 else Vector((1, 0, 0)); n1 = t.cross(ref).normalized(); n2 = t.cross(n1)
    bm = bmesh.new(); a0, a1 = a_corte[1], a_corte[0] + 2 * math.pi; seg = 48
    an = [[bm.verts.new(p + R * (math.cos(a0 + (a1 - a0) * k / seg) * n1 + math.sin(a0 + (a1 - a0) * k / seg) * n2)) for k in range(seg + 1)] for p in (p1, p2)]
    for k in range(seg): bm.faces.new((an[0][k], an[0][k + 1], an[1][k + 1], an[1][k]))
    me = bpy.data.meshes.new('duto_corte'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('duto_corte', me); link(o); o.data.materials.append(M['ch']); me.shade_smooth()
    sd = o.modifiers.new('e', 'SOLIDIFY'); sd.thickness = 0.008
    for a in (a0, a1):
        q = R * (math.cos(a) * n1 + math.sin(a) * n2)
        cil(p1 + q, p2 + q, 0.02, M['co'], v=8, nome='borda_corte')
    return o, n1, n2

if SHOT == 'duto':
    N = 210; sc.frame_start, sc.frame_end = 0, N - 1
    R = 0.5; Z = 12.0
    pts = [(-30, 0, Z), (0, 0, Z), (6, 0, Z)]
    duto((-60, 0, Z), (-30, 0, Z), R, M)
    o, n1, n2 = duto_cortado((-30, 0, Z), (0, 0, Z), R)
    for x in (-30, -24, -18, -12, -6, 0):
        fl = torno('flange', [(R + 0.005, -0.03), (R + 0.07, -0.03), (R + 0.07, 0.03), (R + 0.005, 0.03), (R + 0.005, -0.03)], M['ch'], seg=48)
        fl.rotation_euler = (0, math.pi / 2, 0); fl.location = (x, 0, Z)
    curva_gomada((0, 0, Z - 2.0), R, 2.0, math.pi / 2, 0.0, None, (0, 0, 1), (1, 0, 0), M)
    duto((2.0, 0, Z - 2.0), (2.0, 0, 0.5), R, M)
    # pipe rack: pórticos a cada 6 m
    for x in (-54, -42, -30, -18, -6):
        for s in (-1.2, 1.2): perfil_I((x, s, 0), (x, s, Z - R - 0.3), 0.3, 0.3, 0.012, 0.018, M['es'])
        perfil_I((x, -1.4, Z - R - 0.3), (x, 1.4, Z - R - 0.3), 0.3, 0.2, 0.01, 0.016, M['es'], rot_alma=0)
        sela = caixa((0.3, 0.9, 0.25), (x, 0, Z - R - 0.12), M['es'], nome='sela')
    # torre de ciclones e filtro ao fundo (fora de foco)
    filtro_mangas((14, 16, 0), corte=False); torre_ciclones2((40, 70, 0), M); forno_rotativo((64, 81, 7.5), comprimento=66.0)
    cam_po = Caminho([(-60, 0, Z), (0, 0, Z)])
    fpo = escoamento_duto(cam_po, 2600, R, v_max=3.0, seed=4)
    po = nuvem('po', 2600, 0.016, mat_po(cor=(0.55, 0.50, 0.42)))
    def h(scene, *a):
        atualizar(po, fpo(scene.frame_current / 30.0))
    bpy.app.handlers.frame_change_pre.append(h)
    camera_anim([(0, (-26.0, -2.4, Z + 0.35), (-14.0, 0.0, Z)), (N - 1, (-15.0, -2.0, Z + 0.3), (-3.0, 0.0, Z))], lente=28)
    sc.camera.data.dof.use_dof = True; sc.camera.data.dof.focus_distance = 6.0; sc.camera.data.dof.aperture_fstop = 4.0

elif SHOT == 'filtro':
    N = 270; sc.frame_start, sc.frame_end = 0, N - 1
    f = filtro_mangas((0, 0, 0), corte=True)
    LX, LY, ZT = f['dims']; NX, NY, P, LMOD = 7, 12, 0.25, 7 * 0.25 + 0.15
    Z_ESP, Z_MOE = 13.9, 7.4
    rng = np.random.default_rng(2)
    # mangas visíveis: módulos 2 e 3 (i = 1, 2)
    alvos = []
    for i in (1, 2):
        for a in range(NX):
            for b in range(NY):
                alvos.append((i * LMOD + 0.075 + P / 2 + a * P, 0.125 + P / 2 + b * P, i, a))
    alvos = np.array(alvos)
    n = 7000
    ia = rng.integers(0, len(alvos), n)
    bag = alvos[ia]
    ang = rng.random(n) * 2 * np.pi; zb = Z_ESP - 0.3 - rng.random(n) * 5.6
    p2 = np.stack([bag[:, 0] + 0.085 * np.cos(ang), bag[:, 1] + 0.085 * np.sin(ang), zb], 1)
    xin = np.where(bag[:, 2] == 1, 1.5 * LMOD, 2.5 * LMOD)
    p0 = np.stack([xin + rng.normal(0, 0.15, n), np.full(n, LY + 0.2), Z_MOE + 0.6 + rng.normal(0, 0.15, n)], 1)
    p1 = np.stack([bag[:, 0] + rng.normal(0, 0.5, n), rng.uniform(0.3, LY - 0.3, n), rng.uniform(Z_MOE - 1.0, Z_MOE + 1.5, n)], 1)
    t0 = rng.random(n) * 5.0; dur = rng.uniform(0.9, 1.6, n)
    linha_pulso = (bag[:, 2] == 1) & (bag[:, 3] == 3); T_PULSO = 6.4
    queda_v = rng.uniform(-0.3, 0.3, (n, 2))
    po = nuvem('po', n, 0.026, mat_po(cor=(0.40, 0.35, 0.28)))
    def pos(t):
        u = np.clip((t - t0) / dur, 0, 1)[:, None]
        q = (1 - u) ** 2 * p0 + 2 * (1 - u) * u * p1 + u ** 2 * p2
        esc = np.where((t >= t0), 1.0, 0.0)
        if t > T_PULSO:
            tt = t - T_PULSO; cai = linha_pulso & (t0 + dur < T_PULSO)
            d = np.zeros_like(q); d[:, 2] = -4.9 * tt ** 2; d[:, 0] = queda_v[:, 0] * tt; d[:, 1] = queda_v[:, 1] * tt
            q = np.where(cai[:, None], q + d, q)
            q[:, 2] = np.where(cai, np.maximum(q[:, 2], Z_MOE - 2.0), q[:, 2])
        return q, esc
    def h(scene, *a):
        q, e = pos(scene.frame_current / 30.0); atualizar(po, q, e)
    bpy.app.handlers.frame_change_pre.append(h)
    # torta de pó: mangas escurecem com o tempo; a fileira pulsada volta a clarear
    def mat_torta(nome, chaves):
        m = M['mg'].copy(); m.name = nome; t = m.node_tree; b = t.nodes['Principled BSDF']
        src = b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else None
        mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['B'].default_value = (0.36, 0.31, 0.25, 1)
        if src: t.links.new(src, mx.inputs['A'])
        else: mx.inputs['A'].default_value = b.inputs['Base Color'].default_value
        t.links.new(mx.outputs['Result'], b.inputs['Base Color'])
        for (tt, v) in chaves:
            mx.inputs['Factor'].default_value = v; mx.inputs['Factor'].keyframe_insert('default_value', frame=int(tt * 30))
        return m
    m_suja = mat_torta('manga_suja', [(0.5, 0.0), (6.0, 0.8)])
    m_pulso = mat_torta('manga_pulso', [(0.5, 0.0), (6.0, 0.8), (T_PULSO + 0.05, 0.8), (T_PULSO + 0.4, 0.1)])
    # pulso: mangas da fileira inflam por 0,15 s e jato de ar no tubo de sopro
    for o in [o for o in f.children if o.name.startswith('manga')]:
        o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m_suja
        x = o.location.x; i = int(x // LMOD); a = int(round((x - i * LMOD - 0.075 - P / 2) / P))
        if i == 1 and a == 3:
            o.material_slots[0].material = m_pulso
            for (tt, s) in ((T_PULSO - 0.05, 1.0), (T_PULSO + 0.05, 1.22), (T_PULSO + 0.2, 1.0)):
                o.scale = (s, s, 1.0); o.keyframe_insert('scale', frame=int(tt * 30))
    jato = mat('jato', (0.5, 0.8, 1.0), 0.5, 0, emis=(0.5, 0.8, 1.0), es=3.0)
    xj = LMOD + 0.075 + P / 2 + 3 * P
    for b in range(NY):
        c = bpy.data.objects.new('jato', bpy.data.meshes.new('j')); link(c)
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=0.0, radius2=0.07, depth=0.6); bm.to_mesh(c.data); bm.free()
        c.data.materials.append(jato); c.location = (xj, 0.125 + P / 2 + b * P, Z_ESP + 0.75)
        c.hide_render = True; c.keyframe_insert('hide_render', frame=int(T_PULSO * 30) - 1)
        c.hide_render = False; c.keyframe_insert('hide_render', frame=int(T_PULSO * 30))
        c.hide_render = True; c.keyframe_insert('hide_render', frame=int(T_PULSO * 30) + 5)
    camera_anim([(0, (6.8, -10.5, 6.2), (3.9, 1.6, 9.6)), (int(T_PULSO * 30) - 25, (5.8, -9.0, 10.5), (3.9, 1.6, 11.4)),
                 (N - 1, (5.2, -7.0, 13.2), (3.4, 1.6, 13.4))], lente=26)

elif SHOT == 'ventilador':
    N = 120; sc.frame_start, sc.frame_end = 0, N - 1
    fm = filtro_mangas((-12.75, -11.25, 0), corte=False); v, chm = sistema_exaustao(fm, M)    # ventilador cai em (0, 0, 1.65)
    eixo = bpy.data.objects.new('giro', None); link(eixo); eixo.location = (0, 0.275 + 1.45, 1.65)
    for k in range(8):
        a = 2 * math.pi * k / 8
        pf = cil((0.11 * math.cos(a), -0.12, 0.11 * math.sin(a)), (0.11 * math.cos(a), 0.12, 0.11 * math.sin(a)), 0.018, M['aco'], v=6, nome='parafuso_acopl'); pf.parent = eixo
    marca = caixa((0.04, 0.22, 0.05), (0, 0, 0.17), M['am'], nome='marca'); marca.parent = eixo
    for (fr, a) in ((0, 0.0), (N - 1, (N - 1) / 30.0 * 2 * math.pi * 1780 / 60 / 40)):     # 1780 rpm em câmera lenta 1:40
        eixo.rotation_euler = (0, a, 0); eixo.keyframe_insert('rotation_euler', frame=fr, index=1)
    for fc in eixo.animation_data.action.fcurves if eixo.animation_data and hasattr(eixo.animation_data.action, 'fcurves') else []:
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    camera_anim([(0, (5.5, -5.5, 3.2), (0.0, 0.6, 1.9)), (N - 1, (6.0, 5.8, 2.6), (0.0, 2.2, 1.6))], lente=30)


if SHOT in ('visao', 'final'):
    # fábrica completa (mesmo leiaute da prévia) — 'visao' abre o Ato 3; 'final' recua da chaminé até a mina ao fundo
    N = 180 if SHOT == 'visao' else 360; sc.frame_start, sc.frame_end = 0, N - 1
    tel = mat_telha('telha_padrao', (0.62, 0.64, 0.66)); tel2 = mat_telha('telha_azul', (0.25, 0.36, 0.48))
    torre_ciclones2((0, 0, 0), M); forno_rotativo((25.0, 11.0, 7.5), comprimento=66.0)
    predio_industrial((100, 11, 0), 26, 22, 20, M, tel, nome='resfriador')
    predio_industrial((-15, 50, 0), 28, 24, 38, M, tel2, nome='moinho_cru')
    estoque_longitudinal((-200, 70, 0), M, L=170, W=46); galpao((40, 60, 0), 60, 30, 14, M, tel, nome='ensacadeira')
    for i in range(4): silo((10 + i * 21, -48, 0), M=M)
    britador_primario((-150, 30, 0), M); torre_transferencia((-70, 30, 0), M)
    correia((-135, 30, 1.5), (-70, 30, 14.5), M); cavaletes((-135, 30, 1.5), (-70, 30, 14.5), M)
    correia((-70, 30, 14.5), (-25, 30, 22.0), M); cavaletes((-70, 30, 14.5), (-25, 30, 22.0), M)
    fm = filtro_mangas((-62, 36, 0), corte=False); vent, chm = sistema_exaustao(fm, M)
    if SHOT == 'final':
        # a mina ao fundo (cava em bancadas), deslocada para nordeste
        exec(open(os.path.join(CAL, 'mina.py'), encoding='utf-8').read())
        antes = set(bpy.data.objects)
        Mm = dict(calc=mat_calcario(), face=mat_face()); terreno_mina(Mm, passo=1.5); faces_rocha(Mm, dx=0.8, dz=0.5)
        arvores_cerrado((-160, 240), (62, 80), 6 * H_BANC, n=60)
        for o in set(bpy.data.objects) - antes:
            if o.parent is None: o.location += Vector((-150, 520, -55)); o.rotation_euler[2] += 0.0
        for o in bpy.data.objects:
            if o.name.startswith('Plane'): o.scale = (1, 1, 1)
        XS = -62 + 7.75 + 5.0 + 1.05; YS = 36 + 3.25 + 1.5 + 6.5
        camera_anim([(0, (XS + 4.0, YS - 10.0, 31.0), (XS, YS, 29.0)), (120, (-20.0, -10.0, 45.0), (XS, YS, 25.0)),
                     (N - 1, (120.0, -260.0, 120.0), (-80.0, 150.0, 20.0))], lente=28)
    else:
        camera_anim([(0, (150.0, -140.0, 55.0), (20.0, 5.0, 30.0)), (N - 1, (120.0, -110.0, 40.0), (20.0, 5.0, 35.0))], lente=30)

elif SHOT == 'transferencia':
    N = 120; sc.frame_start, sc.frame_end = 0, N - 1
    torre_transferencia((0, 0, 0), M)
    correia((-45, 0, 4.5), (0, 0, 14.6), M, galeria=False); correia((-1.0, 0, 9.55), (40, 0, 15.5), M, galeria=False)
    duto((3.0, 0, 11.4), (3.0, 0, 16.5), 0.3, M); duto((3.0, 0, 16.5), (3.0, 14, 16.5), 0.3, M)
    # nuvem de pó saindo da queda do chute, parte captada pela coifa
    rng = np.random.default_rng(8); n = 12000
    t0 = rng.random(n) * 4.0; ang = rng.random(n) * 2 * np.pi; vr = rng.uniform(0.2, 1.2, n); cap = rng.random(n) < 0.85
    po = nuvem('po', n, 0.018, mat_po(cor=(0.70, 0.66, 0.58)))
    base = np.array([0.8, 0.0, 10.1])
    def pos(t):
        u = np.clip(t - t0, 0, None)
        p = base[None, :] + np.stack([vr * np.cos(ang) * np.minimum(u, 0.6), vr * np.sin(ang) * np.minimum(u, 0.6) * 0.5, 0.4 * np.minimum(u, 0.6)], 1)
        alvo = np.array([3.0, 0.0, 11.4]); k = np.clip((u - 0.5) / 0.6, 0, 1)[:, None]
        p = np.where(cap[:, None], p * (1 - k) + (alvo + np.stack([np.zeros(n), np.zeros(n), (u - 1.1).clip(0) * 3.0], 1)) * k, p + np.stack([np.zeros(n), np.zeros(n), 0.2 * u], 1))
        esc = np.where(t >= t0, 1.0, 0.0) * np.where(cap & (u > 1.6), 0.0, 1.0)
        return p, esc
    def h(scene, *a):
        q, e = pos(scene.frame_current / 30.0); atualizar(po, q, e)
    bpy.app.handlers.frame_change_pre.append(h)
    camera_anim([(0, (9.0, -9.0, 12.5), (1.5, 0.0, 10.0)), (N - 1, (7.0, -8.0, 13.5), (2.0, 0.0, 10.8))], lente=30)

C = mats_cen()
if SHOT in ('visao', 'final'):
    # malha viária, pátios, estacionamento, cerca, iluminação e objetos
    via((-260, -28), (240, -28), 9.0, C); via((-110, -28), (-110, 140), 8.0, C, faixa_central=False); via((60, -28), (60, 120), 8.0, C, faixa_central=False)
    estacionamento(120, -60, 14, C)
    random.seed(4)
    for i in range(14):
        if random.random() < 0.75:
            (picape if random.random() < 0.6 else van)((120 + 1.25 + i * 2.5, -57.5, 0), math.pi / 2, M=C) if True else None
    piso_concreto(-66, 30, -30, 64, C); piso_concreto(-6, -8, 38, 32, C); piso_concreto(-2, -60, 98, -36, C)
    for x in range(-240, 230, 35): poste_iluminacao((x, -33.5, 0), math.pi / 2, M=C)
    alambrado([(-280, -70), (260, -70), (260, 170), (-280, 170), (-280, -70)], C)
    sala_eletrica((-40, 72, 0), 0.0, C); sala_eletrica((48, 40, 0), math.pi / 2, C)
    conteiner((70, 10, 0), 0.0, 'azul', C); conteiner((70, 13, 0), 0.0, 'verm', C); conteiner((70, 10, 2.6), 0.0, 'verde', C)
    for k in range(4): palete_tambores((76 + k * 1.4, 4, 0), 0.1 * k, C)
    ibc((82, 4, 0), 0, C); ibc((83.4, 4, 0), 0.1, C)
    picape((-30, -24.5, 0), 0.0, 'branco', C, bandeira=False); picape((20, -31.5, 0), math.pi, 'prata', C)
    caminhao_pipa((-80, -24.5, 0), 0.0, C, molhando=True)
    XS = -62 + 7.75 + 5.0 + 1.05; YS = 36 + 3.25 + 1.5 + 6.5
    chamine_equipada((XS, YS), 0.65, 32.0, C, M, z0=4.0)
elif SHOT == 'ventilador':
    piso_concreto(-16, -16, 8, 8, C); chamine_equipada((1.05, 0.0), 0.65, 32.0, C, M, z0=4.0)
    sala_eletrica((7.5, -6.0, 0), math.pi / 2, C); eletrocalha((7.5, -3.0, 0.35), (7.5, 2.5, 0.35), C)
    palete_tambores((4.5, 4.5, 0), 0.3, C); cone((3.0, -3.0), C); cone((3.6, -3.3), C)
    poste_iluminacao((-3.5, -9, 0), 0.0, M=C)
elif SHOT in ('transferencia', 'duto', 'filtro'):
    piso_concreto(-20, -12, 20, 12, C)
    if SHOT == 'duto':
        sala_eletrica((-20, 9, 0), 0.0, C); picape((-8, -7, 0), 0.4, 'branco', C)
        eletrocalha((-60, 0.9, 11.4), (-4, 0.9, 11.4), C)
bases_de_colunas()
desgastar_tudo(); entorno()

def renderiza():
    if globals().get('VIDEO', False):
        r = sc.render
        try: r.image_settings.media_type = 'VIDEO'
        except Exception as e: print('media_type', e)
        r.image_settings.file_format = 'FFMPEG'
        try:
            r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'; r.ffmpeg.ffmpeg_preset = 'GOOD'
        except Exception as e: print('ffmpeg cfg', e)
        r.filepath = os.path.join(PASTA, SHOT + '_'); bpy.ops.render.render(animation=True); return
    fs = QUADROS if QUADROS is not None else range(sc.frame_start, sc.frame_end + 1)
    for fq in fs:
        sc.frame_set(fq); sc.render.image_settings.file_format = 'JPEG' if globals().get('JPG') else 'PNG'
        if globals().get('JPG'): sc.render.image_settings.quality = 95
        sc.render.filepath = os.path.join(PASTA, f'q{fq:04d}' + ('.jpg' if globals().get('JPG') else '.png')); bpy.ops.render.render(write_still=True)
        print('quadro', fq, round(time.time() - T0, 1), flush=True)
renderiza(); print('ok', time.time() - T0)
