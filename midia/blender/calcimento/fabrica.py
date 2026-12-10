# Fábrica de cimento: forno rotativo, torre de ciclones, silos, britador, correias e torre de transferência. Metros.
# Exec depois de comum.py, caminhao.py (perfis/extrusões) e filtro.py (perfil_I, duto, curva_gomada, guarda_corpo, materiais).

def _mats_fabrica():
    g = bpy.data.materials
    if 'concreto' not in g:
        mat('concreto', (0.52, 0.51, 0.49), 0.85, 0, ruido=3, bump=0.1)
        mat('casco_forno', (0.20, 0.19, 0.18), 0.6, 0.7, ruido=5, bump=0.05)
        mat('anel_forno', (0.32, 0.31, 0.30), 0.35, 0.95)
        mat('correia', (0.03, 0.03, 0.03), 0.8, 0)
        mat('telha', (0.60, 0.63, 0.66), 0.4, 0.8)
        mat('calc_britado', (0.55, 0.53, 0.50), 0.9, 0, ruido=8, bump=0.6)
    M = _mats_fab()
    M.update(conc=g['concreto'], forno=g['casco_forno'], anel=g['anel_forno'], cor=g['correia'], te=g['telha'], br=g['calc_britado'])
    return M

def forno_rotativo(p_entrada, comprimento=66.0, D=4.4, incl=0.035, rot_z=0.0, nome='forno'):
    """Forno com 3 anéis de rodagem sobre pares de roletes em pilares, coroa dentada e acionamento. p_entrada: centro da boca de entrada (lado da torre)."""
    M = _mats_fabrica(); raiz = bpy.data.objects.new(nome, None); link(raiz)
    R = D / 2; ang = math.atan(incl)
    # o forno desce no sentido +X local
    casco = bpy.data.objects.new('casco_piv', None); link(casco); casco.parent = raiz; casco.rotation_euler = (0, ang, 0)
    c = cil((0, 0, 0), (comprimento, 0, 0), R, M['forno'], v=64, nome='casco'); c.parent = casco
    for x in (12.0, 34.0, 56.0):
        # anel de rodagem (pneu) e base de apoio
        a = torno('anel', [(R + 0.05, -0.45), (R + 0.42, -0.45), (R + 0.42, 0.45), (R + 0.05, 0.45), (R + 0.05, -0.45)], M['anel'], seg=96)
        a.rotation_euler = (0, math.pi / 2, 0); a.location = (x, 0, 0); a.parent = casco
        for s in (-1, 1):
            # roletes a ±30° da vertical
            th = math.radians(30); yc = s * (R + 0.42 + 0.6) * math.sin(th); zc = -(R + 0.42 + 0.6) * math.cos(th)
            ro = cil((x - 0.5, yc, zc), (x + 0.5, yc, zc), 0.6, M['anel'], v=40, nome='rolete'); ro.parent = casco
            mc = caixa((2.2, 0.8, 0.7), (x, yc * 1.12, zc - 0.55), M['ch'], nome='mancal_rolete'); mc.parent = casco
        pil = caixa((4.0, 6.5, 1.0), (x, 0, -R - 2.2), M['conc'], nome='base_rolete'); pil.parent = casco
    # coroa dentada e pinhão + redutor + motor
    xg = 28.0
    cg = torno('coroa', [(R + 0.1, -0.3), (R + 0.75, -0.3), (R + 0.75, 0.3), (R + 0.1, 0.3), (R + 0.1, -0.3)], M['anel'], seg=128)
    cg.rotation_euler = (0, math.pi / 2, 0); cg.location = (xg, 0, 0); cg.parent = casco
    for k in range(96):
        a = 2 * math.pi * k / 96
        d = caixa((0.5, 0.09, 0.12), (xg, (R + 0.8) * math.cos(a), (R + 0.8) * math.sin(a)), M['anel'], rot=(a, 0, 0), nome='dente'); d.parent = casco
    pin = cil((xg - 0.35, R + 1.45, -1.0), (xg + 0.35, R + 1.45, -1.0), 0.55, M['anel'], v=32, nome='pinhao'); pin.parent = casco
    red = caixa((2.0, 2.2, 1.8), (xg, R + 3.6, -1.6), M['es'], nome='redutor', bevel=0.05); red.parent = casco
    mot = cil((xg, R + 4.8, -1.4), (xg, R + 6.6, -1.4), 0.6, M['mo'], v=32, nome='motor_forno'); mot.parent = casco
    # pilares de concreto sob as bases
    for x in (12.0, 34.0, 56.0):
        zb = -R - 2.7 - x * incl
        h = 8.0 + x * incl
        p = caixa((3.5, 5.5, h), (x, 0, -R - 2.7 - h / 2), M['conc'], nome='pilar'); p.parent = raiz
    # capota de saída (lado de queima) com maçarico
    cap = caixa((5.0, 7.5, 9.0), (comprimento * math.cos(ang) + 2.0, 0, -comprimento * math.sin(ang) + 0.5), M['ch'], nome='capota', bevel=0.1); cap.parent = raiz
    queim = cil((comprimento + 6.5, 0.0, -comprimento * incl + 0.3), (comprimento - 1.0, 0.0, -comprimento * incl + 0.3), 0.25, M['aco'], v=16, nome='macarico'); queim.parent = raiz
    raiz.location = p_entrada; raiz.rotation_euler = (0, 0, rot_z)
    return raiz

def ciclone(loc, D=6.0, h_cil=6.0, h_cone=8.0, rot_entrada=0.0, M=None, pai=None):
    """Ciclone: corpo cilíndrico + cone + tubo de imersão + entrada tangencial retangular + bota de saída."""
    R = D / 2; x, y, z = loc
    perf = [(0.45, -h_cone - 1.5), (0.6, -h_cone - 0.2), (R, 0), (R, h_cil), (R * 0.55, h_cil + 1.2), (R * 0.55, h_cil + 1.3)]
    o = torno('ciclone', [(0.0, -h_cone - 1.5)] + perf + [(0.0, h_cil + 1.3)], M['ch'], seg=64)
    o.location = (x, y, z); o.rotation_euler = (0, 0, rot_entrada)
    if pai: o.parent = pai
    # tubo de saída (gás) no topo
    t = cil((0, 0, h_cil + 1.3), (0, 0, h_cil + 4.0), R * 0.5, M['ch'], v=48, nome='saida_gas'); t.parent = o
    # entrada tangencial (duto retangular chegando pela lateral)
    e = caixa((D * 0.9, D * 0.32, h_cil * 0.55), (-D * 0.15, R - D * 0.16, h_cil * 0.68), M['ch'], nome='entrada', bevel=0.05); e.parent = o
    # anéis de reforço
    for zz in (0.3, h_cil * 0.5, h_cil - 0.3):
        a = cil((0, 0, zz - 0.06), (0, 0, zz + 0.06), R + 0.05, M['ch'], v=64, nome='reforco'); a.parent = o
    return o

def torre_ciclones(loc, M=None, nome='torre'):
    """Torre de pré-aquecedor de 4 estágios: estrutura de concreto com pavimentos, ciclones e dutos de subida."""
    M = M or _mats_fabrica(); raiz = bpy.data.objects.new(nome, None); link(raiz)
    L, W = 20.0, 18.0; pisos = [0, 14, 28, 44, 60, 76]
    for (x, y) in ((0, 0), (L, 0), (0, W), (L, W), (L / 2, 0), (L / 2, W)):
        p = caixa((1.2, 1.2, pisos[-1]), (x, y, pisos[-1] / 2), M['conc'], nome='coluna_t'); p.parent = raiz
    for z in pisos[1:]:
        lj = caixa((L + 1.2, W + 1.2, 0.4), (L / 2, W / 2, z), M['conc'], nome='laje'); lj.parent = raiz
        for (a, b) in (((-0.6, -0.6), (L + 0.6, -0.6)), ((L + 0.6, -0.6), (L + 0.6, W + 0.6))):
            pass
        guarda_corpo([(-0.6, -0.6, z + 0.2), (L + 0.6, -0.6, z + 0.2)], M, raiz)
    # ciclones: estágio 1 (topo, duplo), 2, 3, 4 alternando lados
    est = [((5.5, W / 2, 66.0), 5.0), ((14.5, W / 2, 66.0), 5.0), ((6.0, W / 2, 49.0), 6.6), ((14.0, W / 2, 33.0), 6.6), ((6.0, W / 2, 17.0), 6.6)]
    for (p, D) in est:
        ciclone(p, D=D, h_cil=D, h_cone=D * 1.3, M=M, pai=raiz)
    # dutos de subida (risers) entre estágios
    for (a, b) in (((14.0, W / 2 + 4.5, 10.0), (14.0, W / 2 + 4.5, 40.0)), ((6.0, W / 2 + 4.5, 26.0), (6.0, W / 2 + 4.5, 57.0)), ((14.0, W / 2 + 4.5, 42.0), (14.0, W / 2 + 4.5, 72.0))):
        duto(a, b, 1.6, M, raiz, passo_fl=8)
    # caixa de fumos na base (liga ao forno)
    cf = caixa((7.0, 7.0, 9.0), (10.0, W / 2, 4.5), M['ch'], nome='caixa_fumos', bevel=0.1); cf.parent = raiz
    raiz.location = loc
    return raiz

def silo(loc, D=18.0, H=45.0, M=None):
    M = M or _mats_fabrica(); x, y, z = loc
    s = cil((x, y, z), (x, y, z + H), D / 2, M['conc'], v=96, nome='silo')
    top = caixa((D * 0.35, D * 0.5, 4.0), (x, y, z + H + 2.0), M['te'], nome='casa_silo')
    for k in range(int(H / 3)):
        a = cil((x, y, z + 1.5 + k * 3), (x, y, z + 1.56 + k * 3), D / 2 + 0.03, M['conc'], v=96, nome='junta_forma')
    return s

def correia(p1, p2, M, larg=1.2, coberta=True, galeria=True, nome='correia'):
    """Transportador de correia com roletes em calha (3 rolos, 35°) a cada 1,2 m, longarinas e, opcionalmente, galeria treliçada coberta."""
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1; L = d.length; t = d.normalized()
    raiz = bpy.data.objects.new(nome, None); link(raiz)
    ang = math.atan2(d.z, math.hypot(d.x, d.y)); rz = math.atan2(d.y, d.x)
    raiz.location = p1; raiz.rotation_euler = (0, -ang, rz)
    # local: X ao longo da correia, Y lateral, Z para cima
    lc = larg * 0.38; th = math.radians(35)
    for i in range(int(L / 1.2) + 1):
        x = i * 1.2
        ro = cil((x, -lc / 2, 0), (x, lc / 2, 0), 0.065, M['aco'], v=12, nome='rolo'); ro.parent = raiz
        for sg in (-1, 1):
            ro = cil((x, sg * (lc / 2 + 0.03), 0.02), (x, sg * (lc / 2 + lc * math.cos(th)), lc * math.sin(th)), 0.065, M['aco'], v=12, nome='rolo'); ro.parent = raiz
        sp = caixa((0.08, larg + 0.5, 0.06), (x, 0, -0.12), M['es'], nome='suporte_rolo'); sp.parent = raiz
    # correia em calha (superfície)
    bm = bmesh.new(); sec = [(-(lc / 2 + lc * math.cos(th)), lc * math.sin(th) + 0.07), (-lc / 2, 0.07), (lc / 2, 0.07), ((lc / 2 + lc * math.cos(th)), lc * math.sin(th) + 0.07)]
    A = [bm.verts.new((0, y, z)) for y, z in sec]; Bv = [bm.verts.new((L, y, z)) for y, z in sec]
    for k in range(3): bm.faces.new((A[k], A[k + 1], Bv[k + 1], Bv[k]))
    me = bpy.data.meshes.new('lona'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('lona', me); link(o); o.data.materials.append(M['cor']); o.parent = raiz
    # material sobre a correia (calcário britado)
    bm = bmesh.new(); sec = [(-lc * 1.1, lc * 0.45), (0, lc * 0.75), (lc * 1.1, lc * 0.45)]
    A = [bm.verts.new((0, y, z)) for y, z in sec]; Bv = [bm.verts.new((L, y, z)) for y, z in sec]
    for k in range(2): bm.faces.new((A[k], A[k + 1], Bv[k + 1], Bv[k]))
    me = bpy.data.meshes.new('material'); bm.to_mesh(me); bm.free(); mm = bpy.data.objects.new('material_correia', me); link(mm); mm.data.materials.append(M['br']); mm.parent = raiz
    tx = bpy.data.textures.new('brit', 'VORONOI'); tx.noise_scale = 0.08
    sub = mm.modifiers.new('s', 'SUBSURF'); sub.levels = 0; sub.render_levels = 0
    for s in (-1, 1):
        lg = perfil_I((0, s * (larg / 2 + 0.3), -0.25), (L, s * (larg / 2 + 0.3), -0.25), 0.25, 0.1, 0.008, 0.012, M['es'], raiz, rot_alma=math.pi / 2)
    if galeria:
        # treliça lateral (banzos + diagonais) e cobertura em arco de telha
        Hg = 2.6; Wg = larg + 2.6
        for s in (-1, 1):
            for z in (-0.5, Hg):
                b = cil((0, s * Wg / 2, z), (L, s * Wg / 2, z), 0.08, M['es'], v=8, nome='banzo'); b.parent = raiz
            n = int(L / 3.0)
            for i in range(n):
                x0, x1 = i * L / n, (i + 1) * L / n
                v1 = cil((x0, s * Wg / 2, -0.5), (x0, s * Wg / 2, Hg), 0.06, M['es'], v=8, nome='montante'); v1.parent = raiz
                dg = cil((x0, s * Wg / 2, -0.5), (x1, s * Wg / 2, Hg), 0.05, M['es'], v=8, nome='diagonal'); dg.parent = raiz
        piso = caixa((L, Wg, 0.05), (L / 2, 0, -0.5), M['gr'], nome='piso_gal'); piso.parent = raiz
        if coberta:
            bm = bmesh.new(); arco = [(Wg / 2 * math.cos(a), Hg + 0.9 * math.sin(a)) for a in [math.pi * k / 12 for k in range(13)]]
            arco = [(y, z) for (y, z) in arco]
            A = [bm.verts.new((0, y, z)) for y, z in arco]; Bv = [bm.verts.new((L, y, z)) for y, z in arco]
            for k in range(len(arco) - 1): bm.faces.new((A[k], A[k + 1], Bv[k + 1], Bv[k]))
            me = bpy.data.meshes.new('cobertura'); bm.to_mesh(me); bm.free(); cb = bpy.data.objects.new('cobertura', me); link(cb); cb.data.materials.append(M['te']); cb.parent = raiz
            sd = cb.modifiers.new('e', 'SOLIDIFY'); sd.thickness = 0.01
    return raiz

def cavaletes(p1, p2, M, passo=18.0):
    """Pilares treliçados que sustentam uma galeria de correia."""
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1; L = math.hypot(d.x, d.y); n = max(1, int(L / passo))
    for i in range(1, n + 1):
        q = p1 + d * (i / (n + 0.5))
        if q.z < 2.0: continue
        for s in (-1.4, 1.4):
            nrm = Vector((-d.y, d.x, 0)).normalized()
            base = q + nrm * s; base.z = 0
            perfil_I(base, (base.x, base.y, q.z - 0.6), 0.3, 0.3, 0.012, 0.018, M['es'])
        topo = caixa((0.3, 3.2, 0.3), (q.x, q.y, q.z - 0.6), M['es'], rot=(0, 0, math.atan2(d.y, d.x)), nome='travessa_cav')

def britador_primario(loc, M=None, nome='britador'):
    """Moega de recebimento (muros de concreto, rampa de acesso do caminhão) + prédio do britador + alimentador."""
    M = M or _mats_fabrica(); raiz = bpy.data.objects.new(nome, None); link(raiz)
    # plataforma de basculamento elevada a 7 m, com muro de proteção (batente de roda)
    pl = caixa((16, 22, 7.0), (-8, 0, 3.5), M['conc'], nome='plataforma'); pl.parent = raiz
    bt = caixa((0.8, 14, 1.2), (-0.4, 0, 7.6), M['conc'], nome='batente'); bt.parent = raiz
    # moega: tronco de pirâmide em concreto/aço abaixo do nível
    bm = bmesh.new()
    top = [bm.verts.new(p) for p in ((0, -6, 7.0), (9, -6, 7.0), (9, 6, 7.0), (0, 6, 7.0))]
    bot = [bm.verts.new(p) for p in ((3, -2, 1.5), (6, -2, 1.5), (6, 2, 1.5), (3, 2, 1.5))]
    for k in range(4): bm.faces.new((top[k], top[(k + 1) % 4], bot[(k + 1) % 4], bot[k]))
    me = bpy.data.meshes.new('moega_brit'); bm.to_mesh(me); bm.free(); mo = bpy.data.objects.new('moega_brit', me); link(mo); mo.data.materials.append(M['aco']); mo.parent = raiz
    sd = mo.modifiers.new('e', 'SOLIDIFY'); sd.thickness = 0.05
    for (p, t) in (((4.5, -6.5, 4.0), (10, 1.0, 8.0)), ((4.5, 6.5, 4.0), (10, 1.0, 8.0)), ((9.5, 0, 4.0), (1.0, 14, 8.0))):
        w = caixa(t, p, M['conc'], nome='muro'); w.parent = raiz
    # prédio do britador (estrutura metálica fechada com telha)
    pr = caixa((14, 16, 14), (17, 0, 7), M['te'], nome='predio_brit', bevel=0.05); pr.parent = raiz
    tl = caixa((14.6, 16.6, 0.4), (17, 0, 14.2), M['te'], nome='telhado'); tl.parent = raiz
    for x in (10, 13.5, 17, 20.5, 24):
        for y in (-8, 8):
            c = perfil_I((x, y, 0), (x, y, 14), 0.35, 0.3, 0.012, 0.018, M['es'], raiz)
    raiz.location = loc
    return raiz

def torre_transferencia(loc, M=None, h=14.0, nome='transferencia'):
    """Torre de transferência entre duas correias, com chute, guias de saia e coifa de captação ligada a duto."""
    M = M or _mats_fabrica(); raiz = bpy.data.objects.new(nome, None); link(raiz)
    for (x, y) in ((-3, -3), (3, -3), (-3, 3), (3, 3)):
        perfil_I((x, y, 0), (x, y, h + 4), 0.3, 0.3, 0.012, 0.018, M['es'], raiz)
    for z in (h - 0.3, h + 4):
        lj = caixa((6.6, 6.6, 0.15), (0, 0, z), M['gr'], nome='piso_tt'); lj.parent = raiz
        guarda_corpo([(-3.3, -3.3, z), (3.3, -3.3, z), (3.3, 3.3, z), (-3.3, 3.3, z), (-3.3, -3.3, z)], M, raiz)
    # chute de transferência (seção trapezoidal afunilando) com porta de inspeção
    bm = bmesh.new()
    top = [bm.verts.new(p) for p in ((-0.9, -0.9, h + 0.2), (0.9, -0.9, h + 0.2), (0.9, 0.9, h + 0.2), (-0.9, 0.9, h + 0.2))]
    bot = [bm.verts.new(p) for p in ((0.2, -0.45, h - 3.9), (1.2, -0.45, h - 3.9), (1.2, 0.45, h - 3.9), (0.2, 0.45, h - 3.9))]
    for k in range(4): bm.faces.new((top[k], top[(k + 1) % 4], bot[(k + 1) % 4], bot[k]))
    me = bpy.data.meshes.new('chute'); bm.to_mesh(me); bm.free(); chu = bpy.data.objects.new('chute', me); link(chu); chu.data.materials.append(M['ch']); chu.parent = raiz
    sd = chu.modifiers.new('e', 'SOLIDIFY'); sd.thickness = 0.01
    pi = caixa((0.04, 0.6, 0.5), (-0.55, -0.0, h - 1.4), M['ch'], nome='porta_insp'); pi.parent = raiz
    # guias de saia (chapas laterais com borracha) sobre a correia de baixo
    for s in (-1, 1):
        g = caixa((5.0, 0.03, 0.55), (2.6, s * 0.40, h - 4.1), M['ch'], nome='guia_saia'); g.parent = raiz
        bo = caixa((5.0, 0.04, 0.08), (2.6, s * 0.40, h - 4.4), M['cor'], nome='borracha'); bo.parent = raiz
    tampa = caixa((5.0, 0.83, 0.03), (2.6, 0, h - 3.83), M['ch'], nome='tampa_saia'); tampa.parent = raiz
    # coifa de captação: tronco de pirâmide sobre a saia, afunilando para o duto Ø0,6
    bm = bmesh.new()
    base_ = [bm.verts.new(p) for p in ((2.4, -0.42, h - 3.82), (3.6, -0.42, h - 3.82), (3.6, 0.42, h - 3.82), (2.4, 0.42, h - 3.82))]
    topo = [bm.verts.new(p) for p in ((2.75, -0.25, h - 2.6), (3.25, -0.25, h - 2.6), (3.25, 0.25, h - 2.6), (2.75, 0.25, h - 2.6))]
    for k in range(4): bm.faces.new((base_[k], base_[(k + 1) % 4], topo[(k + 1) % 4], topo[k]))
    me = bpy.data.meshes.new('coifa'); bm.to_mesh(me); bm.free(); cf = bpy.data.objects.new('coifa', me); link(cf); cf.data.materials.append(M['ch']); cf.parent = raiz
    sd = cf.modifiers.new('e', 'SOLIDIFY'); sd.thickness = 0.008
    dm = caixa((0.7, 0.7, 0.18), (3.0, 0, h - 2.0), M['ch'], nome='damper_coifa'); dm.parent = raiz
    al = caixa((0.04, 0.4, 0.04), (3.4, 0, h - 2.0), M['am'], nome='alavanca_damper'); al.parent = raiz
    raiz.location = loc
    return raiz

def mat_telha(nome='telha_ond', cor=(0.62, 0.64, 0.66), escala=6.0, vertical=True):
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*cor, 1); b.inputs['Roughness'].default_value = 0.45; b.inputs['Metallic'].default_value = 0.7
    tc = t.nodes.new('ShaderNodeTexCoord'); wv = t.nodes.new('ShaderNodeTexWave')
    wv.wave_type = 'BANDS'; wv.bands_direction = 'X' if vertical else 'Z'; wv.inputs['Scale'].default_value = escala
    t.links.new(tc.outputs['Object'], wv.inputs['Vector'])
    bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.5
    t.links.new(wv.outputs['Fac'], bu.inputs['Height']); t.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    nz = t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 0.4
    t.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['A'].default_value = (*cor, 1); mx.inputs['B'].default_value = (cor[0] * 0.75, cor[1] * 0.72, cor[2] * 0.68, 1)
    t.links.new(nz.outputs['Fac'], mx.inputs['Factor']); t.links.new(mx.outputs['Result'], b.inputs['Base Color'])
    return m

def galpao(loc, L, W, H, M, telha, rot_z=0.0, inclinacao=0.25, nome='galpao', aberto=False):
    """Galpão com tesouras: paredes de telha ondulada, cobertura em duas águas com lanternim, pilares aparentes."""
    raiz = bpy.data.objects.new(nome, None); link(raiz)
    hc = H + W / 2 * inclinacao
    if not aberto:
        for s in (-1, 1):
            w = caixa((L, 0.15, H), (L / 2, s * W / 2, H / 2), telha, nome='parede'); w.parent = raiz
        for x in (0, L):
            _extrudar_yz('oitao', [(-W / 2, 0), (W / 2, 0), (W / 2, H), (0, hc), (-W / 2, H)], x - 0.075, x + 0.075, telha, raiz)
    for s in (-1, 1):
        bm = bmesh.new(); vs = [bm.verts.new(p) for p in ((0, s * (W / 2 + 0.6), H - 0.15), (L, s * (W / 2 + 0.6), H - 0.15), (L, s * 1.2, hc), (0, s * 1.2, hc))]
        bm.faces.new(vs); me = bpy.data.meshes.new('cob'); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new('cobertura', me); link(o); o.data.materials.append(telha); o.parent = raiz
        sd = o.modifiers.new('e', 'SOLIDIFY'); sd.thickness = 0.08
    lan = caixa((L, 2.8, 1.4), (L / 2, 0, hc + 0.5), telha, nome='lanternim'); lan.parent = raiz
    for x in [6.0 * k for k in range(int(L / 6) + 1)]:
        for s in (-1, 1):
            perfil_I((x, s * (W / 2 + 0.2), 0), (x, s * (W / 2 + 0.2), H), 0.5, 0.25, 0.012, 0.018, M['es'], raiz)
    raiz.location = loc; raiz.rotation_euler = (0, 0, rot_z)
    return raiz

def estoque_longitudinal(loc, M, L=180.0, W=48.0, rot_z=0.0):
    """Galpão de pré-homogeneização aberto nas pontas, com pilha de calcário em chevron e empilhadeira sobre trilho."""
    telha = mat_telha('telha_estoque', (0.70, 0.71, 0.72))
    g = galpao(loc, L, W, 9.0, M, telha, rot_z=rot_z, inclinacao=0.55, nome='estoque', aberto=False)
    # pilha (seção triangular com ângulo de repouso ~37°)
    hp = 15.0; bp = hp / math.tan(math.radians(37))
    _extrudar_yz('pilha_estoque', [(-bp, 0), (bp, 0), (0, hp)], 8.0, L - 8.0, M['br'], g)
    return g

def predio_industrial(loc, sx, sy, sz, M, telha, nome='predio', faixas=True):
    """Prédio de estrutura metálica fechado em telha, com faixas de janelas e platibanda."""
    raiz = bpy.data.objects.new(nome, None); link(raiz)
    c = caixa((sx, sy, sz), (0, 0, sz / 2), telha, nome='casco'); c.parent = raiz
    pl = caixa((sx + 0.3, sy + 0.3, 0.6), (0, 0, sz + 0.3), M['ch'], nome='platibanda'); pl.parent = raiz
    if faixas:
        for z in [sz * f for f in (0.35, 0.7)]:
            for s in (-1, 1):
                j = caixa((sx * 0.92, 0.05, 1.0), (0, s * (sy / 2 + 0.03), z), M['vi'] if 'vi' in M else M['gr'], nome='janelas'); j.parent = raiz
    raiz.location = loc
    return raiz

def torre_ciclones2(loc, M=None, nome='torre'):
    """Torre de pré-aquecedor mais fiel: estrutura 3x3 com vigas e contraventamentos, ciclones grandes, calcinador, risers, escada enclausurada."""
    M = M or _mats_fabrica(); raiz = bpy.data.objects.new(nome, None); link(raiz)
    L, W = 24.0, 22.0; pisos = [0, 13, 26, 40, 55, 70, 84]
    xs, ys = (0, L / 2, L), (0, W / 2, W)
    for x in xs:
        for y in ys:
            p = caixa((1.4, 1.4, pisos[-1]), (x, y, pisos[-1] / 2), M['conc'], nome='coluna_t'); p.parent = raiz
    for z in pisos[1:]:
        for x in xs:
            v = caixa((1.0, W, 1.4), (x, W / 2, z - 0.7), M['conc'], nome='viga'); v.parent = raiz
        for y in ys:
            v = caixa((L, 1.0, 1.4), (L / 2, y, z - 0.7), M['conc'], nome='viga'); v.parent = raiz
        lj = caixa((L * 0.5, W + 1.4, 0.3), (L * 0.25, W / 2, z), M['gr'], nome='laje'); lj.parent = raiz
        guarda_corpo([(-0.7, -0.7, z), (L + 0.7, -0.7, z)], M, raiz)
    # escada enclausurada na lateral
    ec = caixa((6.0, 6.0, pisos[-1] + 4), (-4.0, 3.5, (pisos[-1] + 4) / 2), mat_telha('telha_escada', (0.55, 0.58, 0.62)), nome='escada'); ec.parent = raiz
    # ciclones (4 estágios; estágio 1 duplo no topo) ocupando a estrutura
    est = [((7.0, W / 2, pisos[5] + 1.0), 6.0), ((17.0, W / 2, pisos[5] + 1.0), 6.0), ((7.0, W / 2, pisos[4] - 10.0), 8.0),
           ((17.0, W / 2, pisos[3] - 10.0), 8.0), ((7.0, W / 2, pisos[2] - 12.0), 8.0)]
    for (p, D) in est:
        ciclone(p, D=D, h_cil=D * 0.9, h_cone=D * 1.2, M=M, pai=raiz)
    # calcinador (vaso vertical) e risers
    cal = cil((19.5, W / 2 + 5.0, 6.0), (19.5, W / 2 + 5.0, 46.0), 3.2, M['ch'], v=64, nome='calcinador'); cal.parent = raiz
    for (a, b, r) in (((19.5, W / 2 + 5.0, 46.0), (19.5, W / 2 + 5.0, 52.0), 2.2), ((3.5, W / 2 - 6.0, 20.0), (3.5, W / 2 - 6.0, 60.0), 2.0),
                      ((20.5, W / 2 - 6.0, 36.0), (20.5, W / 2 - 6.0, 76.0), 2.0)):
        duto(a, b, r, M, raiz, passo_fl=6)
    # duto de gases do topo descendo para o ventilador de tiragem
    duto((12.0, W / 2, pisos[6] + 3.0), (12.0, W + 8.0, pisos[6] + 3.0), 2.2, M, raiz, passo_fl=6)
    duto((12.0, W + 10.0, pisos[6] + 1.0), (12.0, W + 10.0, 12.0), 2.2, M, raiz, passo_fl=6)
    cf = caixa((9.0, 9.0, 10.0), (12.0, W / 2, 5.0), M['ch'], nome='caixa_fumos', bevel=0.1); cf.parent = raiz
    raiz.location = loc
    return raiz
