# Fora de estrada genérico classe 90 t — geometria em escala real (metros). X para frente, Y para a esquerda, Z para cima, solo em z=0.
# Referências de proporção da classe: entre-eixos 4,57 m; pneu 27.00R49 (Ø ~2,7 m); largura ~6,1 m; altura no protetor ~5,1 m.
# Uso: exec depois de comum.py e pecas.py.  caminhao(nome, loc, rot_z, carga, bascula, giro) -> empty raiz
import bmesh
from mathutils import Vector, Matrix

R_PNEU = 1.355
X_DIANT = 4.57
PIVO = Vector((-2.35, 0.0, 2.05))      # pino de basculamento da caçamba

# ---------------- materiais ----------------
def _mats(argila=False):
    if argila:
        if 'argila' not in bpy.data.materials:
            mat('argila', (0.62, 0.60, 0.57), 0.6, 0); mat('argila_esc', (0.12, 0.12, 0.12), 0.7, 0); mat('argila_vid', (0.05, 0.06, 0.07), 0.1, 0)
        a, e, v = bpy.data.materials['argila'], bpy.data.materials['argila_esc'], bpy.data.materials['argila_vid']
        return dict(am=a, bo=e, aro=a, pr=e, aco=a, vi=v, fa=v, ca=a)
    if 'cam_amarelo' not in bpy.data.materials:
        mat('cam_amarelo', (0.78, 0.50, 0.04), 0.42, 0.15)
        mat('cam_borracha', (0.025, 0.024, 0.023), 0.85, 0)
        mat('cam_aro', (0.55, 0.40, 0.06), 0.5, 0.3)
        mat('cam_preto', (0.04, 0.04, 0.045), 0.55, 0.4)
        mat('cam_aco', (0.45, 0.45, 0.47), 0.35, 0.9)
        mat('cam_vidro', (0.03, 0.05, 0.06), 0.05, 0.0)
        mat('cam_farol', (1, 0.95, 0.85), 0.2, 0, emis=(1, 0.93, 0.8), es=0.0)
        mat('cam_carga', (0.42, 0.40, 0.36), 0.9, 0, ruido=2.5, bump=0.9)
    g = bpy.data.materials
    return dict(am=g['cam_amarelo'], bo=g['cam_borracha'], aro=g['cam_aro'], pr=g['cam_preto'], aco=g['cam_aco'],
                vi=g['cam_vidro'], fa=g['cam_farol'], ca=g['cam_carga'])

# ---------------- utilidades de malha ----------------
def _obj_bm(nome, bm, m, pai=None, liso_ang=None):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nome, me); link(o)
    if isinstance(m, (list, tuple)):
        for mm in m: o.data.materials.append(mm)
    else: o.data.materials.append(m)
    if liso_ang is not None:
        me.shade_smooth()
        try: me.set_sharp_from_angle(angle=math.radians(liso_ang))
        except Exception: pass
    if pai: o.parent = pai
    return o

def _extrudar_perfil(nome, pts_xz, y0, y1, m, pai=None, bevel=0.0):
    """Prisma: polígono no plano XZ extrudado de y0 a y1."""
    bm = bmesh.new()
    a = [bm.verts.new((x, y0, z)) for x, z in pts_xz]; b = [bm.verts.new((x, y1, z)) for x, z in pts_xz]
    n = len(pts_xz)
    bm.faces.new(a); bm.faces.new(list(reversed(b)))
    for k in range(n):
        bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
    o = _obj_bm(nome, bm, m, pai)
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bevel; bv.segments = 2; bv.limit_method = 'ANGLE'
    return o

def _extrudar_yz(nome, pts_yz, x0, x1, m, pai=None, bevel=0.0):
    bm = bmesh.new()
    a = [bm.verts.new((x0, y, z)) for y, z in pts_yz]; b = [bm.verts.new((x1, y, z)) for y, z in pts_yz]
    n = len(pts_yz)
    bm.faces.new(a); bm.faces.new(list(reversed(b)))
    for k in range(n):
        bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
    o = _obj_bm(nome, bm, m, pai)
    if bevel:
        bv = o.modifiers.new('bv', 'BEVEL'); bv.width = bevel; bv.segments = 2; bv.limit_method = 'ANGLE'
    return o

def _cx(tam, loc, m, pai, bevel=0.0, rot=(0, 0, 0), nome='p'):
    o = caixa(tam, loc, m, rot=rot, nome=nome, bevel=bevel); o.parent = pai; return o

def _cl(p1, p2, r, m, pai, v=20, nome='c'):
    o = cil(p1, p2, r, m, v=v, nome=nome); o.parent = pai; return o

def _tubo(pts, r, m, pai, nome='t'):
    o = tubo(pts, r, m, nome=nome); o.parent = pai; return o

# ---------------- pneu 27.00R49 e aro ----------------
# meio-perfil da carcaça (r, z) do talão até o centro da banda; espelhado em z
_CARC = [(0.640, 0.300), (0.680, 0.345), (0.760, 0.372), (0.880, 0.388), (1.000, 0.392), (1.110, 0.386), (1.200, 0.368),
         (1.255, 0.340), (1.283, 0.300), (1.295, 0.240), (1.300, 0.150), (1.302, 0.000)]

def _perfil_completo():
    meia = _CARC
    return meia + [(r, -z) for (r, z) in reversed(meia[:-1])]

def _garras(nome, M, pai, n=34, prof=0.07, larg=0.115, ang=0.38, lado=1, fase=0.0):
    """Garras de rocha (padrão E-4) de um lado da banda, seguindo a curva do ombro. Ângulo em chevron."""
    # trecho do perfil: do centro (z~0.03) descendo o ombro até r~1.19
    trecho = [p for p in reversed(_CARC) if p[0] >= 1.19]          # de z=0 para fora
    pts = []
    for (r, z) in trecho:
        if z < 0.035: z = 0.035
        pts.append((r, z))
    # normais 2D (para fora) por diferença
    nrm = []
    for i, (r, z) in enumerate(pts):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, len(pts) - 1)]
        dr, dz = b[0] - a[0], b[1] - a[1]
        nr, nz = dz, -dr
        L = math.hypot(nr, nz) or 1; nr, nz = nr / L, nz / L
        if nr < 0: nr, nz = -nr, -nz
        nrm.append((nr, nz))
    bm = bmesh.new()
    for k in range(n):
        a0 = 2 * math.pi * (k + fase) / n
        secoes = []
        for i, ((r, z), (nr, nz)) in enumerate(zip(pts, nrm)):
            s = i / (len(pts) - 1)
            d = prof * (1.0 if s < 0.75 else 1.0 - (s - 0.75) / 0.25 * 0.6)
            a = a0 + ang * (z / R_PNEU)                       # inclinação da garra
            w = larg / r * (1.0 + 0.25 * s)                   # alarga no ombro
            ri, zi = r - 0.01 * nr, z - 0.01 * nz
            ro, zo = r + d * nr, z + d * nz
            q = []
            for (rr, zz, da) in ((ri, zi, -w / 2), (ri, zi, w / 2), (ro, zo, w / 2 * 0.85), (ro, zo, -w / 2 * 0.85)):
                q.append(bm.verts.new((rr * math.cos(a + da), rr * math.sin(a + da), lado * zz)))
            secoes.append(q)
        bm.faces.new(secoes[0]); bm.faces.new(list(reversed(secoes[-1])))
        for q1, q2 in zip(secoes[:-1], secoes[1:]):
            for j in range(4):
                bm.faces.new((q1[j], q1[(j + 1) % 4], q2[(j + 1) % 4], q2[j]))
    o = _obj_bm(nome, bm, M['bo'], pai)
    bv = o.modifiers.new('bv', 'BEVEL'); bv.width = 0.012; bv.segments = 1; bv.limit_method = 'ANGLE'
    return o

def _roda(nome, M, externa=True):
    """Pneu + aro de 5 peças + cubo. Eixo de rotação = Z local (girar o objeto para alinhar com Y)."""
    p = torno(nome, _perfil_completo(), M['bo'], seg=120, suave_ang=40)
    _garras(nome + '_g1', M, p, lado=1, fase=0.0)
    _garras(nome + '_g2', M, p, lado=-1, fase=0.5)
    # aro (base, flanges, anel de trava) — lado de fora em +z
    aro = torno(nome + '_aro', [(0.560, -0.335), (0.625, -0.335), (0.625, -0.300), (0.690, -0.318), (0.690, -0.345), (0.600, -0.36),
                                (0.600, 0.36), (0.690, 0.345), (0.690, 0.318), (0.625, 0.300), (0.625, 0.335), (0.560, 0.335), (0.560, -0.335)],
                M['aro'], seg=96)
    aro.parent = p
    # disco da roda (para dentro do aro), com furos de alívio simulados por ressaltos
    zd = 0.05 if externa else -0.05
    disco = torno(nome + '_disco', [(0.0, zd - 0.03), (0.560, zd - 0.03), (0.560, zd + 0.03), (0.0, zd + 0.03)], M['aro'], seg=64)
    disco.parent = p
    s = 1 if externa else -1
    # comando final (planetário) saliente no lado de fora
    cubo = torno(nome + '_cubo', [(0.0, s * 0.42), (0.20, s * 0.42), (0.30, s * 0.38), (0.36, s * 0.30), (0.40, s * 0.12), (0.40, zd), (0.0, zd)],
                 M['am'], seg=48)
    cubo.parent = p
    for k in range(24):                                     # porcas da roda
        a = 2 * math.pi * k / 24
        c = _cl((0.47 * math.cos(a), 0.47 * math.sin(a), zd + s * 0.03), (0.47 * math.cos(a), 0.47 * math.sin(a), zd + s * 0.08), 0.022, M['aco'], p, v=6)
    for k in range(12):                                     # parafusos da tampa do planetário
        a = 2 * math.pi * k / 12
        _cl((0.33 * math.cos(a), 0.33 * math.sin(a), s * 0.33), (0.33 * math.cos(a), 0.33 * math.sin(a), s * 0.37), 0.018, M['aco'], p, v=6)
    return p

# ---------------- caçamba de fundo duplo ----------------
def _secao(zc, meia_l=2.62, topo=4.15, lab=0.10):
    """Meia seção interna (y>=0): fundo em V raso + chanfro + parede lateral levemente aberta."""
    return [(0.0, zc), (1.25, zc + 0.13), (2.45, zc + 0.40), (meia_l, zc + 0.68), (meia_l + lab, topo)]

EST = [(-3.60, 3.22, 3.70), (-2.85, 2.42, 4.15), (-1.5, 2.18, 4.15), (1.0, 2.15, 4.15), (3.70, 2.25, 4.15)]  # (x, z fundo centro, z topo lateral)

def _zc(x):
    for (xa, za, _), (xb, zb, _) in zip(EST[:-1], EST[1:]):
        if xa <= x <= xb: return za + (zb - za) * (x - xa) / (xb - xa)
    return EST[0][1] if x < EST[0][0] else EST[-1][1]

def _loft_x(nome, secoes, m, pai):
    """secoes: lista de (x, [(y,z),...]) fechadas; liga em sequência e tampa as pontas."""
    bm = bmesh.new(); an = []
    for x, pts in secoes: an.append([bm.verts.new((x, y, z)) for y, z in pts])
    n = len(an[0]); bm.faces.new(an[0]); bm.faces.new(list(reversed(an[-1])))
    for a, b in zip(an[:-1], an[1:]):
        for k in range(n): bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
    return _obj_bm(nome, bm, m, pai)

def _cacamba(M, pai, carga):
    bm = bmesh.new(); aneis = []
    for x, zc, tp in EST:
        meia = _secao(zc, topo=tp)
        cheia = [(-y, z) for (y, z) in reversed(meia[1:])] + meia
        aneis.append([bm.verts.new((x, y, z)) for (y, z) in cheia])
    for a, b in zip(aneis[:-1], aneis[1:]):
        for k in range(len(a) - 1):
            bm.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
    # parede frontal: inclina para a frente e sobe acima das laterais
    fr = aneis[-1]
    topo_f = [bm.verts.new((3.98, y, 4.62)) for y in (-2.78, 2.78)]
    bm.faces.new(list(reversed(fr)) + [topo_f[0], topo_f[1]][::1])
    # bochechas laterais entre a parede lateral (4.15) e o topo da frontal (4.62)
    for s, i_lat, tf in ((1, -1, topo_f[1]), (-1, 0, topo_f[0])):
        v1 = fr[i_lat]; v0 = bm.verts.new((3.10, s * 2.72, 4.15))
        bm.faces.new((v0, v1, tf) if s > 0 else (v1, v0, tf))
    # protetor da cabine (canopy) com abas laterais
    c = [bm.verts.new(p) for p in ((3.98, -2.95, 4.62), (3.98, 2.95, 4.62), (6.78, 3.0, 5.12), (6.78, -3.0, 5.12))]
    bm.faces.new(c)
    for s in (-1, 1):
        a = bm.verts.new((3.98, s * 2.95, 4.62)); b = bm.verts.new((6.78, s * 3.0, 5.12))
        b2 = bm.verts.new((6.78, s * 3.0, 4.88)); a2 = bm.verts.new((4.3, s * 2.95, 4.40))
        bm.faces.new((a, b, b2, a2))
    a = bm.verts.new((6.78, -3.0, 5.12)); b = bm.verts.new((6.78, 3.0, 5.12)); bm.faces.new((a, b, bm.verts.new((6.78, 3.0, 4.95)), bm.verts.new((6.78, -3.0, 4.95))))
    o = _obj_bm('cacamba', bm, M['am'], pai)
    sd = o.modifiers.new('esp', 'SOLIDIFY'); sd.thickness = 0.08; sd.offset = 0
    bv = o.modifiers.new('bv', 'BEVEL'); bv.width = 0.025; bv.segments = 2; bv.limit_method = 'ANGLE'
    # trilho superior (viga caixão) e nervuras verticais externas
    for s in (-1, 1):
        tr = lambda zt: [(s * 2.68, zt - 0.13), (s * 2.95, zt - 0.10), (s * 2.95, zt + 0.09), (s * 2.70, zt + 0.09)]
        _loft_x('trilho', [(-3.55, tr(3.70)), (-2.85, tr(4.15)), (3.15, tr(4.15))], M['am'], o)
        for x in (-2.45, -1.05, 0.35, 1.75, 3.10):
            zb = _zc(x) + 0.62
            _extrudar_perfil('nerv', [(x - 0.09, zb), (x + 0.09, zb), (x + 0.11, 4.05), (x - 0.11, 4.05)],
                             s * (2.70 + 0.02), s * (2.95 + 0.02) if s > 0 else s * 2.97, M['am'], o, bevel=0.015)
        # aba de canto inferior (chanfro) com reforço longitudinal
        rf = lambda zc: [(s * 2.46, zc + 0.30), (s * 2.70, zc + 0.60), (s * 2.79, zc + 0.53), (s * 2.55, zc + 0.22)]
        _loft_x('reforco', [(x, rf(_zc(x))) for x in (-3.55, -2.85, -1.5, 1.0, 3.70)], M['am'], o)
    # vigas longitudinais sob o fundo (apoiam no chassi) e travessas
    for s in (-1, 1):
        _extrudar_yz('viga_fundo', [(s * 0.45, 2.10), (s * 0.80, 2.14), (s * 0.80, 1.86), (s * 0.45, 1.86)], -2.6, 3.6, M['am'], o)
    for x in (-2.2, -1.0, 0.3, 1.6, 2.9):
        _extrudar_perfil('travessa_fundo', [(x - 0.12, 2.12), (x + 0.12, 2.12), (x + 0.12, 1.90), (x - 0.12, 1.90)], -2.4, 2.4, M['am'], o)
    # orelhas do pino de basculamento
    for s in (-1, 1):
        _extrudar_perfil('orelha', [(-2.75, 2.25), (-2.0, 2.15), (-2.15, 1.80), (-2.55, 1.75)], s * 0.55, s * 0.80, M['am'], o)
    # carga: monte de calcário britado acompanhando o interior
    if carga > 0:
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=90, y_subdivisions=60, size=1)
        g = bpy.context.object; g.name = 'carga'; g.data.materials.append(M['ca'])
        x0, x1 = -3.3, 3.55
        g.scale = (x1 - x0, 5.1, 1); bpy.ops.object.transform_apply(scale=True); g.location = ((x0 + x1) / 2, 0, 0)
        bpy.ops.object.transform_apply(location=True)
        for v in g.data.vertices:
            x, y = v.co.x, v.co.y
            u = (x - (x0 + 0.4 * (x1 - x0))) / ((x1 - x0) * 0.55); w = y / 2.55
            cume = max(0.0, 1 - min(1, abs(u)) ** 2.2) * max(0.0, 1 - min(1, abs(w)) ** 2.0)
            zt = 4.05 * min(1, carga) + 1.25 * carga * cume - 0.25 * (1 - min(1, carga))
            talude = _zc(x) + 0.15 + (x + 3.25) * 0.75            # ângulo de repouso na cauda (~37°)
            v.co.z = max(_zc(x) + 0.05, min(zt, talude))
        tx = bpy.data.textures.new('rochas', 'VORONOI'); tx.noise_scale = 0.28
        d = g.modifiers.new('rochas', 'DISPLACE'); d.texture = tx; d.strength = 0.3; d.mid_level = 0.6
        g.parent = o
    return o

# ---------------- chassi, eixos, frente e cabine ----------------
def caminhao(nome='caminhao', loc=(0, 0, 0), rot_z=0.0, carga=1.0, bascula=0.0, giro=0.0, argila=False):
    M = _mats(argila)
    raiz = bpy.data.objects.new(nome, None); link(raiz)
    R = R_PNEU
    # longarinas (perfil lateral: baixa no meio, sobe atrás até o pino e na frente até o radiador)
    perfil = [(-2.55, 1.80), (-1.6, 1.45), (0.8, 1.25), (3.6, 1.25), (6.35, 1.20), (6.35, 2.05), (3.6, 2.05), (0.8, 1.95), (-1.6, 2.15), (-2.55, 2.30)]
    for s in (-1, 1):
        _extrudar_perfil('longarina', perfil, s * 0.40, s * 0.72, M['am'], raiz, bevel=0.02)
    for x in (-2.3, 0.9, 3.2, 6.0):
        _extrudar_yz('travessa', [(-0.4, 1.4), (0.4, 1.4), (0.4, 1.9), (-0.4, 1.9)], x - 0.18, x + 0.18, M['am'], raiz)
    # eixo traseiro (carcaça banjo) e braço em A
    _cl((0, -1.55, R), (0, 1.55, R), 0.36, M['am'], raiz, v=32, nome='eixo')
    banjo = torno('banjo', [(0, -0.55), (0.62, -0.55), (0.75, -0.2), (0.75, 0.2), (0.62, 0.55), (0, 0.55)], M['am'], seg=48)
    banjo.rotation_euler = (math.pi / 2, 0, 0); banjo.location = (0, 0, R); banjo.parent = raiz
    for s in (-1, 1):
        _cl((0.3, s * 0.9, R + 0.1), (2.8, s * 0.15, 1.45), 0.13, M['am'], raiz, nome='braco_A')
        _cl((-0.25, s * 1.15, R + 0.35), (-0.55, s * 0.80, 2.35), 0.17, M['aco'], raiz, nome='susp_tras')     # cilindros de suspensão
        _cl((-0.25, s * 1.15, R + 0.35), (-0.40, s * 0.97, 1.95), 0.21, M['pr'], raiz, nome='susp_tras_c')
    # rodas: traseiras duplas, dianteiras simples
    rodas = []
    for (x, y, ext) in ((0, 1.62, False), (0, 2.45, True), (0, -1.62, False), (0, -2.45, True), (X_DIANT, 2.08, True), (X_DIANT, -2.08, True)):
        lado = 1 if y > 0 else -1
        p = _roda('roda', M, externa=ext)
        p.rotation_euler = (-math.pi / 2 * lado, 0, 0)
        p.rotation_mode = 'XYZ'
        p.location = (x, y, R); p.parent = raiz; rodas.append(p)
    # suspensão dianteira (cilindros quase verticais) e manga de eixo
    for s in (-1, 1):
        _cl((X_DIANT, s * 1.55, R - 0.1), (X_DIANT - 0.1, s * 1.35, 3.30), 0.20, M['aco'], raiz, nome='susp_diant')
        _cl((X_DIANT - 0.03, s * 1.50, 2.2), (X_DIANT - 0.1, s * 1.35, 3.30), 0.27, M['am'], raiz, nome='susp_diant_c')
        _cl((X_DIANT, s * 1.40, R), (X_DIANT, s * 1.80, R), 0.32, M['am'], raiz, nome='manga')
    # caixa do radiador entre as rodas dianteiras, grade recuada
    _extrudar_yz('radiador', [(-1.05, 1.55), (1.05, 1.55), (1.15, 1.85), (1.15, 3.32), (-1.15, 3.32), (-1.15, 1.85)], 5.35, 6.42, M['am'], raiz, bevel=0.03)
    _cx((0.06, 1.85, 1.30), (6.42, 0, 2.58), M['pr'], raiz, nome='grade')
    for k in range(10):
        _cx((0.05, 1.85, 0.035), (6.45, 0, 1.98 + k * 0.13), M['am'], raiz, nome='aleta')
    for y in (-0.62, 0, 0.62):
        _cx((0.06, 0.05, 1.30), (6.46, y, 2.58), M['am'], raiz, nome='montante_grade')
    # capô/motor sob o deck
    _cx((1.9, 2.0, 1.55), (4.45, 0, 2.55), M['am'], raiz, bevel=0.05, nome='motor')
    # para-choque dianteiro largo com faróis e ganchos
    _extrudar_yz('parachoque', [(-2.05, 1.05), (2.05, 1.05), (2.05, 1.62), (1.9, 1.75), (-1.9, 1.75), (-2.05, 1.62)], 6.30, 6.85, M['am'], raiz, bevel=0.03)
    for y in (-1.55, -1.1, 1.1, 1.55):
        _cx((0.05, 0.28, 0.20), (6.87, y, 1.42), M['fa'], raiz, nome='farol')
    for y in (-0.55, 0.55):
        _cx((0.16, 0.14, 0.26), (6.93, y, 1.25), M['pr'], raiz, nome='gancho')
    # deck superior, largura total, avançando sobre os pneus dianteiros
    _extrudar_yz('deck', [(-3.02, 3.30), (3.02, 3.30), (3.02, 3.42), (-3.02, 3.42)], 3.75, 6.62, M['am'], raiz)
    _extrudar_yz('saia_deck', [(-3.02, 3.05), (3.02, 3.05), (3.02, 3.30), (-3.02, 3.30)], 6.52, 6.62, M['am'], raiz)
    for s in (-1, 1):   # para-lamas traseiros das rodas dianteiras
        _extrudar_perfil('paralama', [(3.30, 3.30), (3.75, 3.30), (3.75, 1.95), (3.55, 1.75), (3.30, 1.75)], s * 1.55, s * 2.85, M['am'], raiz)
    # escada diagonal na frente da grade (da esquerda embaixo à direita em cima)
    p0 = Vector((6.95, 1.85, 1.75)); p1 = Vector((6.95, -0.35, 3.42))
    for k in range(9):
        t = (k + 0.5) / 9; q = p0.lerp(p1, t)
        _cx((0.42, 0.24, 0.03), (q.x - 0.21, q.y, q.z), M['pr'], raiz, nome='degrau')
    for dx in (0.0, -0.42):
        _cl(p0 + Vector((dx, 0, 0)), p1 + Vector((dx, 0, 0)), 0.03, M['am'], raiz, v=8, nome='banzo')
    _tubo([tuple(p0 + Vector((0.02, 0, 0.95))), tuple(p1 + Vector((0.02, 0, 0.95)))], 0.025, M['am'], raiz, nome='corrimao_esc')
    for t in (0.0, 0.5, 1.0):
        q = p0.lerp(p1, t); _cl(q + Vector((0.02, 0, 0)), q + Vector((0.02, 0, 0.95)), 0.022, M['am'], raiz, v=8, nome='pe_corrimao')
    # corrimãos do deck
    for pts in ([(3.85, 3.0, 4.40), (6.58, 3.0, 4.40), (6.58, 0.9, 4.40)], [(6.58, -0.35, 4.40), (6.58, -3.0, 4.40), (3.85, -3.0, 4.40)]):
        _tubo(pts, 0.025, M['am'], raiz, nome='corrimao')
        for p in pts:
            _cl((p[0], p[1], 3.42), p, 0.022, M['am'], raiz, v=8, nome='pe')
    # cabine (lado esquerdo do deck): perfil com para-brisa inclinado
    cab = [(3.95, 3.42), (5.95, 3.42), (5.95, 4.30), (5.78, 5.38), (4.02, 5.38), (3.95, 5.10)]
    _extrudar_perfil('cabine', cab, 0.95, 2.80, M['am'], raiz, bevel=0.04)
    _extrudar_perfil('teto', [(3.90, 5.36), (5.86, 5.36), (5.86, 5.46), (3.90, 5.46)], 0.90, 2.85, M['am'], raiz, bevel=0.02)
    _extrudar_perfil('parabrisa', [(5.955, 4.36), (5.97, 4.36), (5.81, 5.30), (5.795, 5.30)], 1.05, 2.70, M['vi'], raiz)
    for s, y in ((1, 2.805), (-1, 0.945)):
        _extrudar_perfil('janela', [(4.15, 4.25), (5.75, 4.25), (5.75, 4.40), (5.62, 5.25), (4.15, 5.25)], y, y + s * 0.012, M['vi'], raiz)
    _extrudar_perfil('porta', [(4.10, 3.48), (4.95, 3.48), (4.95, 5.30), (4.10, 5.30)], 2.80, 2.815, M['pr'], raiz)  # vinco da porta
    _cx((0.04, 0.02, 1.82), (4.95, 2.816, 4.38), M['am'], raiz, nome='batente')
    # lado direito do deck: filtros de ar (horizontais), silencioso e escapamento
    for y in (-1.25, -2.15):
        _cl((4.55, y, 3.85), (5.95, y, 3.85), 0.34, M['am'], raiz, v=32, nome='filtro_ar')
        _cl((5.95, y, 3.85), (6.05, y, 3.85), 0.26, M['pr'], raiz, v=32, nome='tampa_filtro')
    _cl((4.1, -0.55, 3.42), (4.1, -0.55, 4.55), 0.14, M['pr'], raiz, nome='escape')
    _cx((0.5, 0.6, 0.55), (4.25, -2.6, 3.70), M['am'], raiz, bevel=0.03, nome='caixa_eletrica')
    # tanques laterais atrás das rodas dianteiras
    _extrudar_perfil('tanque_comb', [(2.20, 1.45), (3.55, 1.45), (3.65, 1.60), (3.65, 2.75), (2.20, 2.75)], 0.75, 1.45, M['am'], raiz, bevel=0.06)
    _extrudar_perfil('tanque_hidr', [(2.20, 1.55), (3.55, 1.55), (3.65, 1.70), (3.65, 2.75), (2.20, 2.75)], -0.75, -1.45, M['am'], raiz, bevel=0.06)
    # caçamba no pino de basculamento
    pino = bpy.data.objects.new('pino', None); link(pino); pino.parent = raiz; pino.location = PIVO
    corpo = bpy.data.objects.new('corpo', None); link(corpo); corpo.parent = pino; corpo.location = -PIVO
    _cacamba(M, corpo, carga)
    pino.rotation_euler = (0, -bascula, 0)
    # cilindros de basculamento (telescópicos): do chassi à viga do fundo
    rot = Matrix.Rotation(-bascula, 3, 'Y')
    for s in (-1, 1):
        base = Vector((1.15, s * 0.95, 1.55)); fixo = Vector((-0.20, s * 0.95, 1.92))
        topo = PIVO + rot @ (fixo - PIVO)
        d = topo - base; L = d.length
        _cl(base, base + d * min(1, 1.75 / L), 0.17, M['am'], raiz, nome='hoist1')
        if L > 1.9: _cl(base + d * (1.6 / L), base + d * min(1, 3.2 / L), 0.13, M['aco'], raiz, nome='hoist2')
        if L > 3.3: _cl(base + d * (3.1 / L), topo, 0.10, M['aco'], raiz, nome='hoist3')
        else: _cl(base + d * (1.6 / L), topo, 0.13, M['aco'], raiz, nome='hoist2b')
    for r in rodas: r.rotation_euler[1] = giro
    raiz.location = loc; raiz.rotation_euler = (0, 0, rot_z)
    raiz['pino'] = pino.name; raiz['rodas'] = [r.name for r in rodas]
    cg = [o for o in corpo.children_recursive if o.name.startswith('carga')]
    raiz['carga'] = cg[0].name if cg else ''
    return raiz
