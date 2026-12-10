# Pá carregadeira de rodas, classe caçamba 12 m³ (geometria em escala real, metros). Exec depois de caminhao.py (usa _roda, _mats etc.).
# carregadeira(nome, loc, rot_z, levante, inclina, articula, giro) -> raiz
#   levante: ângulo do braço (rad), 0 = caçamba no chão; ~1.25 = altura de despejo
#   inclina: rotação da caçamba relativa ao braço (rad); + recolhe, - despeja
R_CARR = 1.50

def _alinhar(o, alvo, eixo='TRACK_Z'):
    c = o.constraints.new('DAMPED_TRACK'); c.target = alvo; c.track_axis = eixo; return c

def _cil_local(nome, L, r, m, pai, v=20):
    """Cilindro com origem numa ponta, crescendo em +Z local."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=v, radius=r, depth=L, location=(0, 0, L / 2))
    o = bpy.context.object; o.name = nome; bpy.ops.object.shade_smooth()
    o.data.transform(Matrix.Translation((0, 0, L / 2))); o.location = (0, 0, 0)
    o.data.materials.append(m); o.parent = pai; return o

def _cilindro_hid(nome, base, ponta, L_cam, L_haste, r, M):
    """Cilindro hidráulico entre dois empties: camisa presa na base, haste presa na ponta, ambas apontando uma para a outra."""
    cam = _cil_local(nome + '_camisa', L_cam, r, M['am'], base); _alinhar(cam, ponta)
    hst = _cil_local(nome + '_haste', L_haste, r * 0.55, M['aco'], ponta); _alinhar(hst, base)
    olho = _cil_local(nome + '_olho', 0.1, r * 1.05, M['aco'], base); _alinhar(olho, ponta)
    return cam, hst

def _vazio(nome, pai, loc):
    e = bpy.data.objects.new(nome, None); link(e); e.parent = pai; e.location = loc; e.empty_display_size = 0.2; return e

def _cacamba_pa(M, pai):
    """Caçamba de 12 m³ (largura 5,1 m). Origem no pino inferior. Perfil no plano XZ, extrudado em Y."""
    W = 2.55
    casca = [(2.85, -0.55), (2.10, -0.78), (0.95, -0.98), (0.25, -0.86), (-0.22, -0.45), (-0.38, 0.20), (-0.30, 0.95), (-0.02, 1.38), (0.40, 1.58)]
    bm = bmesh.new()
    a = [bm.verts.new((x, -W, z)) for x, z in casca]; b = [bm.verts.new((x, W, z)) for x, z in casca]
    for k in range(len(casca) - 1): bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
    o = _obj_bm('cacamba_pa', bm, M['am'], pai, liso_ang=35)
    sd = o.modifiers.new('esp', 'SOLIDIFY'); sd.thickness = 0.07; sd.offset = 1
    # chapas laterais (fecham entre a casca e a linha borda-topo)
    lat = casca + [(1.4, 1.0)]
    for y in (-W - 0.035, W + 0.035):
        _extrudar_perfil('lateral', [(x, z) for x, z in lat], y - 0.035, y + 0.035, M['am'], o, bevel=0.01)
    # lâmina de corte e dentes
    _extrudar_yz('lamina', [(-W, -0.50), (W, -0.50), (W, -0.62), (-W, -0.62)], 2.55, 2.95, M['aco'], o)
    for k in range(9):
        y = -W + 0.3 + k * (2 * W - 0.6) / 8
        _extrudar_perfil('dente', [(2.85, -0.50), (3.30, -0.57), (3.38, -0.60), (2.85, -0.66)], y - 0.12, y + 0.12, M['aco'], o, bevel=0.01)
    # protetores de desgaste (segmentos entre dentes)
    for k in range(8):
        y = -W + 0.3 + (k + 0.5) * (2 * W - 0.6) / 8
        _extrudar_perfil('segmento', [(2.85, -0.52), (3.05, -0.56), (2.85, -0.64)], y - 0.15, y + 0.15, M['aco'], o)
    # reforços traseiros e orelhas dos pinos (inferiores e superior do link)
    for y in (-1.2, 1.2):
        _extrudar_perfil('orelha_inf', [(-0.55, 0.25), (0.25, 0.25), (0.25, -0.30), (-0.30, -0.35)], y - 0.12, y + 0.12, M['am'], o)
    _extrudar_perfil('orelha_sup', [(-0.70, 1.15), (-0.20, 1.15), (-0.25, 0.55), (-0.50, 0.65)], -0.22, 0.22, M['am'], o)
    for z in (-0.2, 0.5):
        _extrudar_yz('nervura_tras', [(-W + 0.1, z), (W - 0.1, z), (W - 0.1, z + 0.12), (-W + 0.1, z + 0.12)], -0.45, -0.32, M['am'], o)
    return o

def carregadeira(nome='pa', loc=(0, 0, 0), rot_z=0.0, levante=0.0, inclina=0.0, articula=0.0, giro=0.0, argila=False):
    M = _mats(argila)
    raiz = bpy.data.objects.new(nome, None); link(raiz)
    R = R_CARR; XE = 2.55            # eixos a ±2,55 m da articulação
    # ---------- chassi traseiro (motor, cabine) ----------
    tras = _vazio('tras', raiz, (0, 0, 0))
    for s in (-1, 1):
        _extrudar_perfil('long_tras', [(-5.1, 1.05), (-0.3, 1.05), (-0.3, 2.05), (-5.1, 2.05)], s * 0.55, s * 0.95, M['am'], tras, bevel=0.02)
    _cl((-XE, -1.6, R), (-XE, 1.6, R), 0.33, M['am'], tras, v=32, nome='eixo_tras')
    dif = torno('dif_t', [(0, -0.5), (0.6, -0.5), (0.68, 0), (0.6, 0.5), (0, 0.5)], M['am'], seg=40)
    dif.rotation_euler = (math.pi / 2, 0, 0); dif.location = (-XE, 0, R); dif.parent = tras
    # plataforma e para-lamas traseiros
    _extrudar_yz('plataforma', [(-2.35, 2.55), (2.35, 2.55), (2.35, 2.68), (-2.35, 2.68)], -4.6, -0.45, M['am'], tras)
    for s in (-1, 1):
        _extrudar_perfil('paralama_t', [(-4.25, 2.55), (-0.85, 2.55), (-0.85, 2.68), (-1.2, 3.05), (-3.9, 3.05), (-4.25, 2.68)], s * 1.70, s * 2.45, M['am'], tras, bevel=0.03)
    # capô do motor descendo para trás + radiador traseiro alto com grade
    _extrudar_yz('capo', [(-1.25, 2.68), (1.25, 2.68), (1.25, 3.55), (1.05, 3.75), (-1.05, 3.75), (-1.25, 3.55)], -4.55, -1.85, M['am'], tras, bevel=0.03)
    _extrudar_yz('radiador_t', [(-1.55, 1.05), (1.55, 1.05), (1.55, 3.95), (1.35, 4.15), (-1.35, 4.15), (-1.55, 3.95)], -5.25, -4.55, M['am'], tras, bevel=0.03)
    _cx((0.05, 2.7, 2.5), (-5.27, 0, 2.65), M['pr'], tras, nome='grade_t')
    for k in range(12):
        _cx((0.05, 2.7, 0.035), (-5.30, 0, 1.55 + k * 0.205), M['am'], tras, nome='aleta_t')
    _extrudar_yz('contrapeso', [(-1.65, 0.85), (1.65, 0.85), (1.65, 1.55), (-1.65, 1.55)], -5.55, -5.0, M['am'], tras, bevel=0.06)
    _cl((-2.6, 0.75, 3.75), (-2.6, 0.75, 4.55), 0.13, M['pr'], tras, nome='escape')
    for y in (-0.6,):
        _cl((-3.4, y, 3.75), (-3.4, y, 4.25), 0.32, M['pr'], tras, v=32, nome='filtro')
    # cabine sobre a plataforma, logo atrás da articulação
    cab = [(-1.85, 2.68), (-0.15, 2.68), (0.05, 3.60), (-0.05, 5.55), (-1.75, 5.55), (-1.95, 3.60)]
    _extrudar_perfil('cabine', cab, -1.05, 1.05, M['am'], tras, bevel=0.04)
    _extrudar_perfil('teto', [(-2.0, 5.53), (0.12, 5.53), (0.12, 5.66), (-2.0, 5.66)], -1.15, 1.15, M['am'], tras, bevel=0.02)
    _extrudar_perfil('parabrisa', [(0.06, 3.65), (0.08, 3.65), (-0.03, 5.45), (-0.05, 5.45)], -0.95, 0.95, M['vi'], tras)
    for y, s in ((1.055, 1), (-1.055, -1)):
        _extrudar_perfil('janela', [(-1.80, 3.75), (-0.05, 3.75), (-0.10, 5.45), (-1.70, 5.45)], y, y + s * 0.012, M['vi'], tras)
    _extrudar_perfil('vidro_tras', [(-1.97, 3.75), (-1.96, 3.75), (-1.86, 5.4), (-1.87, 5.4)], -0.9, 0.9, M['vi'], tras)
    # corrimãos da plataforma e escada traseira esquerda
    for s in (-1, 1):
        pts = [(-4.5, s * 2.33, 3.70), (-2.1, s * 2.33, 3.70), (-0.5, s * 2.33, 3.70)]
        _tubo(pts, 0.025, M['am'], tras, nome='corrimao')
        for p in pts: _cl((p[0], p[1], 3.05 if -4.2 < p[0] < -0.9 else 2.68), p, 0.022, M['am'], tras, v=8, nome='pe')
    for k in range(6):
        _cx((0.30, 0.55, 0.03), (-0.75, 2.05 + 0.0, 0.55 + k * 0.36), M['pr'], tras, nome='degrau')
    # ---------- chassi dianteiro (articulado) ----------
    fr = _vazio('frente', raiz, (0, 0, 0)); fr.rotation_euler = (0, 0, articula)
    for s in (-1, 1):
        _extrudar_perfil('long_fr', [(0.25, 1.0), (3.4, 1.0), (3.4, 1.85), (2.05, 3.55), (1.05, 3.55), (0.25, 2.1)], s * 0.62, s * 1.02, M['am'], fr, bevel=0.03)
    _extrudar_yz('torre', [(-0.62, 2.6), (0.62, 2.6), (0.62, 3.55), (-0.62, 3.55)], 1.05, 2.05, M['am'], fr)
    _cl((0.0, 0, 1.15), (0.0, 0, 2.15), 0.42, M['aco'], fr, nome='articulacao')
    _cl((XE, -1.6, R), (XE, 1.6, R), 0.33, M['am'], fr, v=32, nome='eixo_fr')
    dif2 = torno('dif_f', [(0, -0.5), (0.6, -0.5), (0.68, 0), (0.6, 0.5), (0, 0.5)], M['am'], seg=40)
    dif2.rotation_euler = (math.pi / 2, 0, 0); dif2.location = (XE, 0, R); dif2.parent = fr
    for s in (-1, 1):
        _extrudar_perfil('paralama_f', [(1.55, 3.0), (3.3, 3.0), (3.55, 2.55), (3.55, 2.45), (1.45, 2.45)], s * 1.70, s * 2.45, M['am'], fr, bevel=0.03)
    # pneus 45/65R45: pneu-base escalado
    rodas = []
    for (pai, x) in ((tras, -XE), (fr, XE)):
        for lado in (1, -1):
            p = _roda('pneu_pa', M, externa=True)
            p.scale = (1.107, 1.107, 1.47)
            p.rotation_euler = (-math.pi / 2 * lado, giro, 0)
            p.location = (x, lado * 2.12, R); p.parent = pai; rodas.append(p)
    # ---------- braços de levante, caçamba e articulação em Z ----------
    piv = _vazio('piv_braco', fr, (1.55, 0, 3.30)); piv.rotation_euler = (0, -levante, 0)
    # braço no estado "baixo": do pivô (0,0) ao pino da caçamba (4.25,-2.45)
    for s in (-1, 1):
        _extrudar_perfil('braco', [(-0.25, 0.30), (2.20, 0.05), (4.40, -2.20), (4.35, -2.70), (4.05, -2.75), (2.05, -0.55), (-0.25, -0.30)],
                         s * 1.08, s * 1.38, M['am'], piv, bevel=0.03)
    _cl((2.55, -1.32, -0.48), (2.55, 1.32, -0.48), 0.25, M['am'], piv, v=24, nome='tubo_transv')
    pino_cac = _vazio('pino_cac', piv, (4.25, 0, -2.38)); pino_cac.rotation_euler = (0, levante - inclina - 0.22, 0)   # inclina = ângulo da caçamba em relação ao solo (+ recolhe)
    cac = _cacamba_pa(M, pino_cac)
    # alavanca em Z (pivô no tubo transversal) e biela até a orelha superior da caçamba
    alav = _vazio('alavanca', piv, (2.55, 0, -0.48)); alav.rotation_euler = (0, -(levante - inclina) * 0.55, 0)
    _extrudar_perfil('alav', [(-0.25, 1.15), (0.05, 1.15), (0.25, -1.05), (-0.05, -1.05)], -0.22, 0.22, M['am'], alav, bevel=0.02)
    alav_baixo = _vazio('alav_b', alav, (0.10, 0, -1.0)); alav_cima = _vazio('alav_c', alav, (-0.10, 0, 1.10))
    orelha = _vazio('orelha_c', pino_cac, (-0.45, 0, 0.95))
    biela = _cil_local('biela', 1.0, 0.13, M['am'], alav_baixo); _alinhar(biela, orelha)
    st = biela.constraints.new('STRETCH_TO'); st.target = orelha; st.rest_length = 1.0; st.volume = 'NO_VOLUME'
    # cilindro de inclinação: torre -> topo da alavanca
    base_incl = _vazio('base_incl', fr, (2.0, 0, 3.4))
    _cilindro_hid('cil_incl', base_incl, alav_cima, 1.9, 1.9, 0.20, M)
    # cilindros de levante (2): chassi dianteiro embaixo -> braço
    for s in (-1, 1):
        b = _vazio('base_lev', fr, (2.55, s * 0.82, 1.30)); p = _vazio('ponta_lev', piv, (2.05, s * 0.82, -0.85))
        _cilindro_hid('cil_lev', b, p, 2.0, 2.0, 0.21, M)
    raiz.location = loc; raiz.rotation_euler = (0, 0, rot_z)
    raiz['piv'] = piv.name; raiz['cac'] = pino_cac.name; raiz['alav'] = alav.name; raiz['fr'] = fr.name
    raiz['rodas'] = [r.name for r in rodas]
    return raiz

def pose_pa(raiz, levante, inclina, articula=0.0, giro=None):
    O = bpy.data.objects
    O[raiz['piv']].rotation_euler = (0, -levante, 0)
    O[raiz['cac']].rotation_euler = (0, levante - inclina - 0.22, 0)
    O[raiz['alav']].rotation_euler = (0, -(levante - inclina) * 0.55, 0)
    O[raiz['fr']].rotation_euler = (0, 0, articula)
    if giro is not None:
        for n in raiz['rodas']: O[n].rotation_euler[1] = giro
