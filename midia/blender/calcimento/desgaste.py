# Desgaste procedural para materiais Principled: poeira nas faces de cima, sujeira nas cavidades,
# ferrugem escorrida (manchas alongadas em Z), tinta descascada (revela primer e aço) e variação de cor.
# Funciona em Cycles e EEVEE (usa coordenadas de objeto/mundo e AO quando disponível).

def _n(t, tipo, **kw):
    n = t.nodes.new(tipo)
    for k, v in kw.items():
        if k in n.inputs: n.inputs[k].default_value = v
        else: setattr(n, k, v)
    return n

def desgaste(m, poeira=0.6, ferrugem=0.35, descasca=0.3, sujeira=0.5, cor_poeira=(0.62, 0.57, 0.49), escala=1.0, metalico=True, lama=0.0, lama_h=1.6):
    if m is None or not m.use_nodes or m.get('desgaste'): return m
    t = m.node_tree; L = t.links; b = t.nodes.get('Principled BSDF')
    if b is None: return m
    m['desgaste'] = True
    # cor base atual (valor ou nó ligado)
    src = b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else None
    base_rgb = _n(t, 'ShaderNodeRGB'); base_rgb.outputs[0].default_value = b.inputs['Base Color'].default_value
    cor = src if src else base_rgb.outputs[0]
    rug0 = b.inputs['Roughness'].default_value; met0 = b.inputs['Metallic'].default_value
    geo = _n(t, 'ShaderNodeNewGeometry'); tc = _n(t, 'ShaderNodeTexCoord')
    # ---- variação de tom (manchas grandes) ----
    nv = _n(t, 'ShaderNodeTexNoise', Scale=0.35 / escala, Detail=4.0); L.new(tc.outputs['Object'], nv.inputs['Vector'])
    hsv = _n(t, 'ShaderNodeHueSaturation'); L.new(cor, hsv.inputs['Color'])
    mr = _n(t, 'ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.82; mr.inputs['To Max'].default_value = 1.12
    L.new(nv.outputs['Fac'], mr.inputs['Value']); L.new(mr.outputs['Result'], hsv.inputs['Value'])
    c = hsv.outputs['Color']
    # ---- tinta descascada: máscara de ruído com borda nítida, mais forte nas arestas (Pointiness em Cycles) ----
    nd = _n(t, 'ShaderNodeTexNoise', Scale=3.5 / escala, Detail=12.0, Roughness=0.65); L.new(tc.outputs['Object'], nd.inputs['Vector'])
    nd2 = _n(t, 'ShaderNodeTexNoise', Scale=14.0 / escala, Detail=6.0); L.new(tc.outputs['Object'], nd2.inputs['Vector'])
    soma = _n(t, 'ShaderNodeMath', operation='MULTIPLY_ADD'); soma.inputs[1].default_value = 0.25
    L.new(nd2.outputs['Fac'], soma.inputs[0]); L.new(nd.outputs['Fac'], soma.inputs[2])      # bordas recortadas
    rd = _n(t, 'ShaderNodeValToRGB'); e = rd.color_ramp.elements; e[0].position = 0.86 - 0.16 * descasca; e[1].position = e[0].position + 0.015
    e[0].color = (0, 0, 0, 1); e[1].color = (1, 1, 1, 1)
    L.new(soma.outputs[0], rd.inputs['Fac'])
    mx_d = _n(t, 'ShaderNodeMix', data_type='RGBA'); mx_d.inputs['B'].default_value = (0.36, 0.33, 0.30, 1) if metalico else (0.5, 0.48, 0.45, 1)
    L.new(c, mx_d.inputs['A']); L.new(rd.outputs['Color'], mx_d.inputs['Factor']); c = mx_d.outputs['Result']
    # ---- ferrugem escorrida: ruído esticado em Z, preso a juntas (ruído de alta frequência) ----
    mp = _n(t, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (7.0 / escala, 7.0 / escala, 0.45 / escala)
    L.new(tc.outputs['Object'], mp.inputs['Vector'])
    nf = _n(t, 'ShaderNodeTexNoise', Detail=10.0, Roughness=0.7); L.new(mp.outputs['Vector'], nf.inputs['Vector'])
    nf2 = _n(t, 'ShaderNodeTexNoise', Scale=1.2 / escala, Detail=3.0); L.new(tc.outputs['Object'], nf2.inputs['Vector'])
    mul = _n(t, 'ShaderNodeMath', operation='MULTIPLY'); L.new(nf.outputs['Fac'], mul.inputs[0]); L.new(nf2.outputs['Fac'], mul.inputs[1])
    rf = _n(t, 'ShaderNodeValToRGB'); e = rf.color_ramp.elements; e[0].position = 0.36 - 0.14 * ferrugem; e[1].position = e[0].position + 0.08
    L.new(mul.outputs[0], rf.inputs['Fac'])
    ferr = _n(t, 'ShaderNodeMix', data_type='RGBA'); ferr.inputs['A'].default_value = (0.30, 0.12, 0.04, 1); ferr.inputs['B'].default_value = (0.16, 0.06, 0.02, 1)
    L.new(nf.outputs['Fac'], ferr.inputs['Factor'])
    mx_f = _n(t, 'ShaderNodeMix', data_type='RGBA'); L.new(c, mx_f.inputs['A']); L.new(ferr.outputs['Result'], mx_f.inputs['B'])
    fk = _n(t, 'ShaderNodeMath', operation='MULTIPLY'); fk.inputs[1].default_value = min(1.0, ferrugem * 1.6)
    L.new(rf.outputs['Color'], fk.inputs[0]); L.new(fk.outputs[0], mx_f.inputs['Factor']); c = mx_f.outputs['Result']
    # ---- sujeira nas cavidades (AO) e embaixo ----
    try:
        ao = _n(t, 'ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value = 0.35 * escala; ao.samples = 8
        inv = _n(t, 'ShaderNodeMath', operation='SUBTRACT'); inv.inputs[0].default_value = 1.0; L.new(ao.outputs['AO'], inv.inputs[1])
        sj = _n(t, 'ShaderNodeMath', operation='MULTIPLY'); sj.inputs[1].default_value = sujeira * 1.3; L.new(inv.outputs[0], sj.inputs[0])
        mx_s = _n(t, 'ShaderNodeMix', data_type='RGBA'); mx_s.inputs['B'].default_value = (0.10, 0.085, 0.07, 1)
        L.new(c, mx_s.inputs['A']); L.new(sj.outputs[0], mx_s.inputs['Factor']); c = mx_s.outputs['Result']
    except Exception: pass
    # ---- poeira nas faces voltadas para cima (normal Z) quebrada por ruído ----
    sep = _n(t, 'ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], sep.inputs[0])
    np_ = _n(t, 'ShaderNodeTexNoise', Scale=2.2 / escala, Detail=8.0); L.new(tc.outputs['Object'], np_.inputs['Vector'])
    ad = _n(t, 'ShaderNodeMath', operation='MULTIPLY_ADD'); ad.inputs[1].default_value = 0.6
    L.new(np_.outputs['Fac'], ad.inputs[0]); L.new(sep.outputs['Z'], ad.inputs[2])
    rp = _n(t, 'ShaderNodeMapRange'); rp.inputs['From Min'].default_value = 0.85; rp.inputs['From Max'].default_value = 1.25
    rp.inputs['To Max'].default_value = poeira; L.new(ad.outputs[0], rp.inputs['Value'])
    mx_p = _n(t, 'ShaderNodeMix', data_type='RGBA'); mx_p.inputs['B'].default_value = (*cor_poeira, 1)
    L.new(c, mx_p.inputs['A']); L.new(rp.outputs['Result'], mx_p.inputs['Factor']); c = mx_p.outputs['Result']
    # ---- lama/poeira grossa de baixo para cima (altura no mundo), com borda irregular ----
    if lama > 0:
        sp2 = _n(t, 'ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'], sp2.inputs[0])
        nl = _n(t, 'ShaderNodeTexNoise', Scale=1.5, Detail=10.0); L.new(geo.outputs['Position'], nl.inputs['Vector'])
        al = _n(t, 'ShaderNodeMath', operation='MULTIPLY_ADD'); al.inputs[1].default_value = 0.9
        L.new(nl.outputs['Fac'], al.inputs[0]); L.new(sp2.outputs['Z'], al.inputs[2])
        rl = _n(t, 'ShaderNodeMapRange'); rl.inputs['From Min'].default_value = lama_h + 0.45; rl.inputs['From Max'].default_value = lama_h - 0.35
        rl.inputs['To Max'].default_value = lama; L.new(al.outputs[0], rl.inputs['Value'])
        cl = _n(t, 'ShaderNodeMix', data_type='RGBA'); cl.inputs['A'].default_value = (0.36, 0.30, 0.23, 1); cl.inputs['B'].default_value = (0.22, 0.17, 0.12, 1)
        L.new(nl.outputs['Fac'], cl.inputs['Factor'])
        mx_l = _n(t, 'ShaderNodeMix', data_type='RGBA'); L.new(c, mx_l.inputs['A']); L.new(cl.outputs['Result'], mx_l.inputs['B'])
        L.new(rl.outputs['Result'], mx_l.inputs['Factor']); c = mx_l.outputs['Result']
    L.new(c, b.inputs['Base Color'])
    # rugosidade/metal: poeira e ferrugem deixam fosco; descascado expõe metal
    rg = _n(t, 'ShaderNodeMapRange'); rg.inputs['To Min'].default_value = rug0; rg.inputs['To Max'].default_value = 0.95
    mx_r = _n(t, 'ShaderNodeMath', operation='MAXIMUM'); L.new(rp.outputs['Result'], mx_r.inputs[0]); L.new(fk.outputs[0], mx_r.inputs[1])
    L.new(mx_r.outputs[0], rg.inputs['Value']); L.new(rg.outputs['Result'], b.inputs['Roughness'])
    if metalico:
        mt = _n(t, 'ShaderNodeMapRange'); mt.inputs['To Min'].default_value = met0; mt.inputs['To Max'].default_value = 0.9
        L.new(rd.outputs['Color'], mt.inputs['Value']); L.new(mt.outputs['Result'], b.inputs['Metallic'])
    # relevo da tinta descascada (degrau)
    bu = _n(t, 'ShaderNodeBump', Strength=0.25, Distance=0.002)
    if b.inputs['Normal'].links:
        L.new(b.inputs['Normal'].links[0].from_socket, bu.inputs['Normal'])
    L.new(rd.outputs['Color'], bu.inputs['Height']); L.new(bu.outputs['Normal'], b.inputs['Normal'])
    return m

def desgastar_tudo(excluir=('argila', 'nevoa', 'jato', 'po', 'vidro', 'farol', 'cam_vidro', 'fab_corte', 'manga'), **kw):
    for m in bpy.data.materials:
        if any(m.name.startswith(x) for x in excluir): continue
        if m.name.startswith(('calc', 'face_calc', 'solo', 'asfalto', 'folha', 'tronco', 'brita', 'cam_carga', 'calc_britado', 'concreto', 'cam_borracha', 'correia')):
            continue
        metal = m.name.startswith(('fab_', 'cam_', 'telha', 'anel', 'casco'))
        perfil = dict(poeira=0.55, ferrugem=0.30, descasca=0.28, sujeira=0.5)
        if m.name.startswith(('cam_amarelo', 'cam_aro')): perfil = dict(poeira=0.45, ferrugem=0.15, descasca=0.4, sujeira=0.7, lama=0.85, lama_h=1.9)
        if m.name.startswith(('fab_estr', 'fab_chapa')): perfil = dict(poeira=0.5, ferrugem=0.32, descasca=0.3, sujeira=0.6, lama=0.5, lama_h=0.9)
        if m.name.startswith(('fab_amarelo',)): perfil = dict(poeira=0.4, ferrugem=0.25, descasca=0.45, sujeira=0.4)
        if m.name.startswith(('fab_motor',)): perfil = dict(poeira=0.5, ferrugem=0.12, descasca=0.15, sujeira=0.6)
        perfil.update(kw)
        desgaste(m, metalico=metal, **perfil)
    # concreto: só sujeira e poeira, sem descascar metal
    for m in bpy.data.materials:
        if m.name.startswith('concreto'): desgaste(m, poeira=0.5, ferrugem=0.15, descasca=0.0, sujeira=0.6, metalico=False)
        if m.name.startswith('cam_borracha'): desgaste(m, poeira=0.8, ferrugem=0.0, descasca=0.0, sujeira=0.3, metalico=False, cor_poeira=(0.55, 0.5, 0.44), lama=0.9, lama_h=2.2)

def mat_solo_variado(nome='solo_var', base='fabrica'):
    """Solo com manchas de terra vermelha (latossolo), areia, cascalho de calcário e brita; marcas de pneu; relevo fino.
    base='fabrica' (mais cascalho/brita) ou 'mina' (mais pó de calcário)."""
    m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; L = t.links; b = t.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.95
    geo = _n(t, 'ShaderNodeNewGeometry'); P = geo.outputs['Position']
    cores = dict(terra=(0.36, 0.16, 0.08), areia=(0.62, 0.52, 0.38), calc=(0.58, 0.56, 0.52), brita=(0.40, 0.39, 0.37), escura=(0.20, 0.16, 0.12))
    if base == 'mina': cores.update(terra=(0.42, 0.24, 0.13), calc=(0.64, 0.61, 0.56))
    def ruido(esc, det=6.0, dist=0.0):
        n = _n(t, 'ShaderNodeTexNoise', Scale=esc, Detail=det, Distortion=dist); L.new(P, n.inputs['Vector']); return n.outputs['Fac']
    def rampa(fac, a, b2, c1, c2):
        r = _n(t, 'ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = a; e[1].position = b2; e[0].color = (*c1, 1); e[1].color = (*c2, 1)
        L.new(fac, r.inputs['Fac']); return r.outputs['Color']
    c = rampa(ruido(0.012, 4), 0.42, 0.62, cores['calc'], cores['areia'])                    # grandes zonas: calcário × areia
    def mistura(c, fac_, cor, a, b2):
        k = rampa(fac_, a, b2, (0, 0, 0), (1, 1, 1)); mx = _n(t, 'ShaderNodeMix', data_type='RGBA'); mx.inputs['B'].default_value = (*cor, 1)
        L.new(c, mx.inputs['A']); L.new(k, mx.inputs['Factor']); return mx.outputs['Result'], k
    c, _ = mistura(c, ruido(0.03, 6, 0.6), cores['terra'], 0.50, 0.60)                     # manchas de terra vermelha
    c, kb = mistura(c, ruido(0.07, 8), cores['brita'], 0.56, 0.62)
    c, _ = mistura(c, ruido(0.045, 5, 0.3), (0.40, 0.36, 0.20), 0.60, 0.68)           # capim seco                          # áreas de brita
    c, _ = mistura(c, ruido(0.11, 3), cores['escura'], 0.64, 0.74)                          # manchas úmidas / óleo
    # grão fino (cascalho) por Voronoi
    vo = _n(t, 'ShaderNodeTexVoronoi', Scale=9.0); L.new(P, vo.inputs['Vector'])
    gr = rampa(vo.outputs['Distance'], 0.0, 0.6, (0.75, 0.75, 0.75), (1.1, 1.1, 1.1))
    mu = _n(t, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); mu.inputs['Factor'].default_value = 0.6
    L.new(c, mu.inputs['A']); L.new(gr, mu.inputs['B']); c = mu.outputs['Result']
    # marcas de pneu: faixas ao longo de X com leve ondulação, só em algumas áreas
    mp = _n(t, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = (0.05, 1.0, 1.0); L.new(P, mp.inputs['Vector'])
    wv = _n(t, 'ShaderNodeTexWave', Scale=0.9, Distortion=1.5, Detail=2.0); wv.wave_type = 'BANDS'; wv.bands_direction = 'Y'
    L.new(mp.outputs['Vector'], wv.inputs['Vector'])
    trilha = rampa(wv.outputs['Fac'], 0.82, 0.9, (0, 0, 0), (1, 1, 1))
    zona = rampa(ruido(0.02, 2), 0.5, 0.6, (0, 0, 0), (1, 1, 1))
    mk = _n(t, 'ShaderNodeMix', data_type='RGBA', blend_type='MULTIPLY'); mk.inputs['Factor'].default_value = 1.0
    L.new(trilha, mk.inputs['A']); L.new(zona, mk.inputs['B'])
    mt = _n(t, 'ShaderNodeMix', data_type='RGBA'); mt.inputs['B'].default_value = (0.26, 0.22, 0.18, 1)
    sx = _n(t, 'ShaderNodeSeparateColor'); L.new(mk.outputs['Result'], sx.inputs[0])
    m2 = _n(t, 'ShaderNodeMath', operation='MULTIPLY'); m2.inputs[1].default_value = 0.0; L.new(sx.outputs[0], m2.inputs[0])
    L.new(c, mt.inputs['A']); L.new(m2.outputs[0], mt.inputs['Factor']); c = mt.outputs['Result']
    L.new(c, b.inputs['Base Color'])
    # relevo: cascalho + ondulação + sulco das trilhas
    soma = _n(t, 'ShaderNodeMath', operation='ADD'); L.new(vo.outputs['Distance'], soma.inputs[0]); L.new(ruido(0.8, 10), soma.inputs[1])
    bu = _n(t, 'ShaderNodeBump', Strength=0.45, Distance=0.05); L.new(soma.outputs[0], bu.inputs['Height']); L.new(bu.outputs['Normal'], b.inputs['Normal'])
    return m

def entorno(raio_int=900.0, raio_ext=6000.0, alt=180.0, seed=3):
    """Morros baixos de cerrado em anel ao redor da cena (esconde a borda do piso)."""
    import numpy as np
    rng = np.random.default_rng(seed)
    na, nr = 360, 40
    ang = np.linspace(0, 2 * np.pi, na, endpoint=False); rr = np.linspace(raio_int, raio_ext, nr)
    A, Rr = np.meshgrid(ang, rr, indexing='xy')
    ph = rng.uniform(0, 6.28, 8)
    h = np.zeros_like(A)
    for k in range(8): h += np.sin(A * (k + 2) + ph[k]) / (k + 1)
    u = (Rr - raio_int) / (raio_ext - raio_int)
    Z = (0.25 + 0.75 * (h - h.min()) / (h.max() - h.min())) * alt * np.sin(np.clip(u * 1.6, 0, np.pi / 2)) - 2.0
    X = Rr * np.cos(A); Y = Rr * np.sin(A)
    verts = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1).astype(np.float32)
    ii = np.arange(na * nr).reshape(nr, na)
    q = np.stack([ii[:-1, :].ravel(), np.roll(ii[:-1, :], -1, axis=1).ravel(), np.roll(ii[1:, :], -1, axis=1).ravel(), ii[1:, :].ravel()], 1)
    me = bpy.data.meshes.new('entorno'); me.vertices.add(len(verts)); me.vertices.foreach_set('co', verts.ravel())
    me.loops.add(q.size); me.loops.foreach_set('vertex_index', q.ravel().astype(np.int32))
    me.polygons.add(len(q)); me.polygons.foreach_set('loop_start', np.arange(0, q.size, 4, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(len(q), 4, dtype=np.int32))
    me.update(calc_edges=True); me.shade_smooth()
    o = bpy.data.objects.new('entorno', me); link(o)
    m = bpy.data.materials.new('cerrado'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = 1.0
    geo = _n(t, 'ShaderNodeNewGeometry'); nz = _n(t, 'ShaderNodeTexNoise', Scale=0.004, Detail=8.0); t.links.new(geo.outputs['Position'], nz.inputs['Vector'])
    r = _n(t, 'ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].color = (0.17, 0.19, 0.08, 1); e[1].color = (0.40, 0.33, 0.18, 1)
    t.links.new(nz.outputs['Fac'], r.inputs['Fac']); t.links.new(r.outputs['Color'], b.inputs['Base Color'])
    o.data.materials.append(m)
    return o
