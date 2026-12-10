# Filtro de mangas pulso-jato (60.000 m³/h, 336 mangas Ø160 x 6000 em 4 módulos de 7 x 12), dutos e ventilador.
# Medidas em metros. Origem no canto do filtro no piso; X ao longo dos módulos, Y na largura, Z para cima.
import bmesh
from mathutils import Vector, Matrix

def _mats_fab():
    g = bpy.data.materials
    if 'fab_chapa' not in g:
        mat('fab_chapa', (0.42, 0.46, 0.48), 0.45, 0.6, ruido=4, bump=0.03)       # chapa pintada cinza-azulado
        mat('fab_estr', (0.10, 0.22, 0.38), 0.5, 0.4)                              # estrutura azul
        mat('fab_amarelo', (0.85, 0.62, 0.05), 0.45, 0.2)                          # guarda-corpo
        mat('fab_manga', (0.86, 0.82, 0.70), 0.95, 0.0, ruido=40, bump=0.15)        # feltro de poliéster
        mat('fab_aco', (0.55, 0.55, 0.57), 0.3, 0.95)
        mat('fab_corte', (0.0, 0.56, 1.0), 0.5, 0.0, emis=(0.0, 0.56, 1.0), es=0.4)  # faces de corte: azul de Mecânica dos Fluidos
        mat('fab_motor', (0.12, 0.30, 0.22), 0.45, 0.3)
        mat('fab_grade', (0.15, 0.15, 0.15), 0.6, 0.6)
    return dict(ch=g['fab_chapa'], es=g['fab_estr'], am=g['fab_amarelo'], mg=g['fab_manga'], aco=g['fab_aco'], co=g['fab_corte'],
                mo=g['fab_motor'], gr=g['fab_grade'])

def perfil_I(p1, p2, h, b, tw, tf, m, pai=None, rot_alma=0.0):
    """Viga/coluna em perfil I de p1 a p2 (alma no plano que contém o eixo e a direção 'cima' do perfil)."""
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1; L = d.length
    sec = [(-b / 2, -h / 2), (b / 2, -h / 2), (b / 2, -h / 2 + tf), (tw / 2, -h / 2 + tf), (tw / 2, h / 2 - tf), (b / 2, h / 2 - tf),
           (b / 2, h / 2), (-b / 2, h / 2), (-b / 2, h / 2 - tf), (-tw / 2, h / 2 - tf), (-tw / 2, -h / 2 + tf), (-b / 2, -h / 2 + tf)]
    bm = bmesh.new()
    a = [bm.verts.new((x, y, 0)) for x, y in sec]; c = [bm.verts.new((x, y, L)) for x, y in sec]
    bm.faces.new(list(reversed(a))); bm.faces.new(c)
    n = len(sec)
    for k in range(n): bm.faces.new((a[k], a[(k + 1) % n], c[(k + 1) % n], c[k]))
    me = bpy.data.meshes.new('perfil'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('perfil', me); link(o); o.data.materials.append(m)
    q = d.to_track_quat('Z', 'Y'); o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = q @ Matrix.Rotation(rot_alma, 4, 'Z').to_quaternion(); o.location = p1
    if pai: o.parent = pai
    return o

def guarda_corpo(pts, M, pai=None, h=1.1):
    """Corrimão + travessa intermediária + rodapé ao longo de uma polilinha horizontal."""
    for z in (h, h / 2):
        tubo([(x, y, zz + z) for x, y, zz in pts], 0.022, M['am'], nome='gc').parent = pai
    for (a, b) in zip(pts[:-1], pts[1:]):
        a, b = Vector(a), Vector(b); n = max(1, int((b - a).length / 1.5))
        for i in range(n + 1):
            p = a.lerp(b, i / n); c = cil(p, p + Vector((0, 0, h)), 0.02, M['am'], v=8, nome='montante'); c.parent = pai

def curva_gomada(c, r_tubo, R, a0, a1, eixo_rot, plano_u, plano_v, M, gomos=5, pai=None, flange=True):
    """Curva segmentada (gomos) como as de duto de despoeiramento. Centro de curvatura c, raio R; arco no plano (u, v)."""
    c = Vector(c); u = Vector(plano_u).normalized(); v = Vector(plano_v).normalized()
    bm = bmesh.new(); seg = 32; aneis = []
    for i in range(gomos + 1):
        a = a0 + (a1 - a0) * i / gomos
        centro = c + R * (math.cos(a) * u + math.sin(a) * v)
        tang = (-math.sin(a) * u + math.cos(a) * v).normalized()
        n1 = (centro - c).normalized(); n2 = tang.cross(n1)
        aneis.append([bm.verts.new(centro + r_tubo * (math.cos(2 * math.pi * k / seg) * n1 + math.sin(2 * math.pi * k / seg) * n2)) for k in range(seg)])
    for A, Bn in zip(aneis[:-1], aneis[1:]):
        for k in range(seg): bm.faces.new((A[k], A[(k + 1) % seg], Bn[(k + 1) % seg], Bn[k]))
    me = bpy.data.meshes.new('curva'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new('curva', me); link(o); o.data.materials.append(M['ch'])
    sd = o.modifiers.new('e', 'SOLIDIFY'); sd.thickness = 0.006
    if pai: o.parent = pai
    # costuras dos gomos (anéis finos) e flanges nas pontas
    for i in range(gomos + 1):
        a = a0 + (a1 - a0) * i / gomos
        centro = c + R * (math.cos(a) * u + math.sin(a) * v); tang = (-math.sin(a) * u + math.cos(a) * v).normalized()
        rr = r_tubo + (0.06 if (flange and i in (0, gomos)) else 0.012); w = 0.05 if i in (0, gomos) else 0.02
        f = cil(centro - tang * w / 2, centro + tang * w / 2, rr, M['ch'], v=32, nome='anel'); f.parent = pai
    return o

def duto(p1, p2, r, M, pai=None, flanges=True, passo_fl=3.0):
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1; L = d.length; t = d.normalized()
    o = cil(p1, p2, r, M['ch'], v=40, nome='duto'); o.parent = pai
    if flanges:
        n = max(1, int(L / passo_fl))
        for i in range(n + 1):
            p = p1 + t * (L * i / n)
            f = cil(p - t * 0.025, p + t * 0.025, r + 0.06, M['ch'], v=40, nome='flange'); f.parent = pai
    return o

def filtro_mangas(loc=(0, 0, 0), corte=True, nome='filtro'):
    M = _mats_fab()
    raiz = bpy.data.objects.new(nome, None); link(raiz)
    NX, NMOD, NY = 7, 4, 12; P = 0.25; RM = 0.08; LM = 6.0
    LMOD = NX * P + 0.15; LX = NMOD * LMOD; LY = NY * P + 0.25
    Z_TOP_PERNA, Z_MOEGA, Z_ESPELHO, Z_TETO = 4.4, 7.4, 13.9, 15.3
    # ---- estrutura de suporte (colunas I + vigas + contraventamento em X) ----
    cols = [(x, y) for x in (0, LX / 2, LX) for y in (0, LY)]
    for (x, y) in cols:
        perfil_I((x, y, 0), (x, y, Z_MOEGA), 0.30, 0.30, 0.012, 0.018, M['es'], raiz)
    for y in (0, LY):
        perfil_I((0, y, Z_TOP_PERNA), (LX, y, Z_TOP_PERNA), 0.35, 0.18, 0.01, 0.016, M['es'], raiz, rot_alma=math.pi / 2)
        for xa, xb in ((0, LX / 2), (LX / 2, LX)):
            for (a, b) in (((xa, y, 0.3), (xb, y, Z_TOP_PERNA - 0.2)), ((xb, y, 0.3), (xa, y, Z_TOP_PERNA - 0.2))):
                o = cil(a, b, 0.05, M['es'], v=8, nome='contrav'); o.parent = raiz
    for x in (0, LX / 2, LX):
        perfil_I((x, 0, Z_TOP_PERNA), (x, LY, Z_TOP_PERNA), 0.35, 0.18, 0.01, 0.016, M['es'], raiz, rot_alma=math.pi / 2)
    # ---- moegas piramidais (uma por módulo) com válvula rotativa e rosca transportadora ----
    for i in range(NMOD):
        x0 = i * LMOD; xc = x0 + LMOD / 2; yc = LY / 2
        bm = bmesh.new()
        topo = [bm.verts.new(p) for p in ((x0, 0, Z_MOEGA), (x0 + LMOD, 0, Z_MOEGA), (x0 + LMOD, LY, Z_MOEGA), (x0, LY, Z_MOEGA))]
        fundo = [bm.verts.new(p) for p in ((xc - 0.2, yc - 0.2, Z_TOP_PERNA + 0.3), (xc + 0.2, yc - 0.2, Z_TOP_PERNA + 0.3),
                                           (xc + 0.2, yc + 0.2, Z_TOP_PERNA + 0.3), (xc - 0.2, yc + 0.2, Z_TOP_PERNA + 0.3))]
        for k in range(4):
            if corte and k == 0 and i in (1, 2): continue       # parede frontal das moegas 2 e 3 cortada
            bm.faces.new((topo[k], topo[(k + 1) % 4], fundo[(k + 1) % 4], fundo[k]))
        me = bpy.data.meshes.new('moega'); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new('moega', me); link(o); o.data.materials.append(M['ch']); o.parent = raiz
        sd = o.modifiers.new('e', 'SOLIDIFY'); sd.thickness = 0.008
        cx = caixa((0.5, 0.5, 0.55), (xc, yc, Z_TOP_PERNA), M['ch'], nome='valvula_rot'); cx.parent = raiz
        mt = cil((xc + 0.25, yc, Z_TOP_PERNA), (xc + 0.75, yc, Z_TOP_PERNA), 0.16, M['mo'], nome='motor_valv'); mt.parent = raiz
    rosca = cil((-0.6, LY / 2, Z_TOP_PERNA - 0.65), (LX + 0.6, LY / 2, Z_TOP_PERNA - 0.65), 0.2, M['ch'], v=24, nome='rosca'); rosca.parent = raiz
    # ---- carcaça: paredes de chapa com enrijecedores; frente cortada nos módulos 2 e 3 ----
    def parede(p0, p1, z0, z1, nome='parede'):
        p0, p1 = Vector(p0), Vector(p1)
        bm = bmesh.new(); vs = [bm.verts.new((p0.x, p0.y, z0)), bm.verts.new((p1.x, p1.y, z0)), bm.verts.new((p1.x, p1.y, z1)), bm.verts.new((p0.x, p0.y, z1))]
        bm.faces.new(vs); me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
        o = bpy.data.objects.new(nome, me); link(o); o.data.materials.append(M['ch']); o.parent = raiz
        sd = o.modifiers.new('e', 'SOLIDIFY'); sd.thickness = 0.008
        # enrijecedores verticais (cantoneiras)
        d = p1 - p0; n = max(1, int(d.length / 0.9))
        nrm = Vector((d.y, -d.x)).normalized()
        for k in range(1, n):
            q = p0 + d * (k / n) - nrm * 0.03 * (1 if nome != 'parede_tras' else -1)
            e = caixa((0.06 if abs(d.x) > 0.1 else 0.06, 0.06, z1 - z0), (q.x, q.y, (z0 + z1) / 2), M['ch'], nome='enrij'); e.parent = raiz
        return o
    xc0, xc1 = LMOD, 3 * LMOD
    if corte:
        parede((0, 0), (xc0, 0), Z_MOEGA, Z_TETO, 'parede_fr'); parede((xc1, 0), (LX, 0), Z_MOEGA, Z_TETO, 'parede_fr')
        # faces de corte (bordas destacadas)
        for x in (xc0, xc1):
            c = caixa((0.03, 0.03, Z_TETO - Z_MOEGA), (x, -0.005, (Z_MOEGA + Z_TETO) / 2), M['co'], nome='borda_corte'); c.parent = raiz
        c = caixa((xc1 - xc0, 0.03, 0.03), ((xc0 + xc1) / 2, -0.005, Z_MOEGA), M['co'], nome='borda_corte'); c.parent = raiz
        c = caixa((xc1 - xc0, 0.03, 0.03), ((xc0 + xc1) / 2, -0.005, Z_TETO), M['co'], nome='borda_corte'); c.parent = raiz
    else:
        parede((0, 0), (LX, 0), Z_MOEGA, Z_TETO, 'parede_fr')
    parede((LX, LY), (0, LY), Z_MOEGA, Z_TETO, 'parede_tras')
    parede((0, LY), (0, 0), Z_MOEGA, Z_TETO, 'parede_lat'); parede((LX, 0), (LX, LY), Z_MOEGA, Z_TETO, 'parede_lat')
    # divisórias entre módulos (até o espelho)
    for i in range(1, NMOD):
        if corte and i == 2: continue
        o = caixa((0.008, LY, Z_ESPELHO - Z_MOEGA), (i * LMOD, LY / 2, (Z_MOEGA + Z_ESPELHO) / 2), M['ch'], nome='divisoria'); o.parent = raiz
    # espelho (tubesheet) e teto com portas de acesso
    esp = caixa((LX, LY, 0.012), (LX / 2, LY / 2, Z_ESPELHO), M['ch'], nome='espelho'); esp.parent = raiz
    teto = caixa((LX + 0.1, LY + 0.1, 0.012), (LX / 2, LY / 2, Z_TETO), M['ch'], nome='teto'); teto.parent = raiz
    for i in range(NMOD):
        for j in range(2):
            p = caixa((LMOD * 0.8, LY * 0.42, 0.08), (i * LMOD + LMOD / 2, LY * (0.27 + 0.46 * j), Z_TETO + 0.04), M['ch'], nome='porta', bevel=0.01); p.parent = raiz
    # ---- mangas com gaiola (instâncias), colarinho no espelho ----
    me_m = bpy.data.meshes.new('manga')
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=RM, radius2=RM, depth=LM)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, -LM / 2)); bm.to_mesh(me_m); bm.free()
    for p in me_m.polygons: p.use_smooth = True
    me_m.materials.append(M['mg'])
    me_g = bpy.data.meshes.new('colarinho')
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=RM + 0.012, radius2=RM + 0.012, depth=0.08); bm.to_mesh(me_g); bm.free()
    me_g.materials.append(M['aco'])
    for i in range(NMOD):
        for a in range(NX):
            for b in range(NY):
                x = i * LMOD + 0.075 + P / 2 + a * P; y = 0.125 + P / 2 + b * P
                o = bpy.data.objects.new('manga', me_m); link(o); o.location = (x, y, Z_ESPELHO); o.parent = raiz
                g = bpy.data.objects.new('colar', me_g); link(g); g.location = (x, y, Z_ESPELHO + 0.03); g.parent = raiz
    # ---- tubos de sopro sobre cada fileira (no plenum limpo) e tanque de ar com válvulas diafragma ----
    tanque = cil((-0.2, -0.75, Z_ESPELHO + 0.6), (LX + 0.2, -0.75, Z_ESPELHO + 0.6), 0.2, M['aco'], v=32, nome='tanque_ar'); tanque.parent = raiz
    for i in range(NMOD):
        for a in range(NX):
            x = i * LMOD + 0.075 + P / 2 + a * P
            sp = cil((x, -0.75, Z_ESPELHO + 0.82), (x, -0.75, Z_ESPELHO + 1.0), 0.045, M['aco'], v=12, nome='valv_diafr'); sp.parent = raiz
            vd = cil((x, -0.75, Z_ESPELHO + 1.0), (x, -0.75, Z_ESPELHO + 1.12), 0.085, M['ch'], v=16, nome='valv_corpo'); vd.parent = raiz
            bp = cil((x, -0.75, Z_ESPELHO + 1.06), (x, LY - 0.05, Z_ESPELHO + 1.06), 0.03, M['aco'], v=10, nome='tubo_sopro'); bp.parent = raiz
            bp2 = cil((x, -0.75, Z_ESPELHO + 0.8), (x, -0.75, Z_ESPELHO + 0.6), 0.02, M['aco'], v=8, nome='lig'); bp2.parent = raiz
    # ---- passarela no teto e escada de marinheiro com gaiola ----
    guarda_corpo([(-0.9, -1.0, Z_TETO), (LX + 0.6, -1.0, Z_TETO), (LX + 0.6, LY + 0.6, Z_TETO), (-0.9, LY + 0.6, Z_TETO), (-0.9, -1.0, Z_TETO)], M, raiz)
    pis = caixa((LX + 1.5, 1.0, 0.05), (LX / 2 - 0.15, -0.5, Z_TETO), M['gr'], nome='piso_grade'); pis.parent = raiz
    for z in np.arange(0.3, Z_TETO, 0.3) if 'np' in globals() else [0.3 * k for k in range(1, int(Z_TETO / 0.3))]:
        d = cil((LX + 0.35, -0.2, z), (LX + 0.35, 0.3, z), 0.015, M['am'], v=6, nome='degrau'); d.parent = raiz
    for y in (-0.2, 0.3):
        t = cil((LX + 0.35, y, 0), (LX + 0.35, y, Z_TETO + 1.1), 0.025, M['am'], v=8, nome='banzo'); t.parent = raiz
    # ---- coletores: entrada suja (lateral, na altura das moegas) e saída limpa (plenum) ----
    for i in range(NMOD):
        xc = i * LMOD + LMOD / 2
        b = duto((xc, LY + 1.5, Z_MOEGA + 0.6), (xc, LY, Z_MOEGA + 0.6), 0.32, M, raiz, passo_fl=10);
        s = duto((xc, LY, Z_ESPELHO + 0.7), (xc, LY + 1.5, Z_ESPELHO + 0.7), 0.30, M, raiz, passo_fl=10)
        dp = caixa((0.5, 0.25, 0.5), (xc, LY + 1.0, Z_ESPELHO + 0.7), M['ch'], nome='damper'); dp.parent = raiz
    col_e = duto((-0.2, LY + 1.5, Z_MOEGA + 0.6), (LX + 0.3, LY + 1.5, Z_MOEGA + 0.6), 0.52, M, raiz)
    col_s = duto((-0.2, LY + 1.5, Z_ESPELHO + 0.7), (LX + 0.3, LY + 1.5, Z_ESPELHO + 0.7), 0.50, M, raiz)
    raiz.location = loc
    raiz['dims'] = (LX, LY, Z_TETO)
    return raiz

def ventilador(loc, rot_z=0.0, D_rotor=1.6, nome='ventilador'):
    """Ventilador centrífugo (rotor de pás curvadas para trás) com voluta, acoplamento e motor sobre base."""
    M = _mats_fab()
    raiz = bpy.data.objects.new(nome, None); link(raiz)
    R = D_rotor / 2; b = 0.55
    # voluta: espiral logarítmica r(θ) = 1,18R·e^(0,075θ) (expansão ~1,6 em uma volta), lingueta em 30°, boca tangente para cima
    k = 0.075; r0 = R * 1.18; H = R * 1.95
    esp = [(r0 * math.exp(k * th) * math.cos(th), r0 * math.exp(k * th) * math.sin(th)) for th in [math.radians(t) for t in range(30, 361, 6)]]
    rmax = r0 * math.exp(k * 2 * math.pi)
    poli = [(r0, H)] + esp + [(rmax, H)]
    _extrudar_perfil('voluta', list(reversed(poli)), -b / 2, b / 2, M['ch'], raiz, bevel=0.01)
    # reforços em barra chata contornando as faces laterais da voluta
    for y in (-b / 2 - 0.01, b / 2 + 0.01):
        for i in range(len(poli)):
            p0 = poli[i]; p1 = poli[(i + 1) % len(poli)]
            c = cil((p0[0], y, p0[1]), (p1[0], y, p1[1]), 0.03, M['ch'], v=6, nome='reforco_voluta'); c.parent = raiz
    for th in (0.6, 1.6, 2.6, 3.6, 4.6, 5.6):
        r = r0 * math.exp(k * th); c = caixa((0.08, b + 0.04, 0.08), (r * math.cos(th), 0, r * math.sin(th)), M['ch'], rot=(0, -th, 0), nome='nervura'); c.parent = raiz
    # flange de saída e porta de inspeção
    fl = caixa((rmax - r0 + 0.2, b + 0.2, 0.06), ((rmax + r0) / 2, 0, H), M['ch'], nome='flange_saida'); fl.parent = raiz
    pt = caixa((0.5, 0.04, 0.4), (r0 * 1.3 * math.cos(3.9), -b / 2 - 0.03, r0 * 1.3 * math.sin(3.9)), M['ch'], nome='porta_insp', bevel=0.01); pt.parent = raiz
    for (dx, dz) in ((-0.2, -0.15), (0.2, -0.15), (-0.2, 0.15), (0.2, 0.15)):
        pf = cil((r0 * 1.3 * math.cos(3.9) + dx, -b / 2 - 0.08, r0 * 1.3 * math.sin(3.9) + dz), (r0 * 1.3 * math.cos(3.9) + dx, -b / 2 - 0.03, r0 * 1.3 * math.sin(3.9) + dz), 0.02, M['aco'], v=6, nome='manipulo'); pf.parent = raiz
    # caixa de entrada com flange e bocal
    bo = cil((0, -b / 2 - 0.45, 0), (0, -b / 2, 0), R * 0.62, M['ch'], v=48, nome='bocal'); bo.parent = raiz
    fe = torno('flange_entrada', [(R * 0.62, -0.03), (R * 0.62 + 0.1, -0.03), (R * 0.62 + 0.1, 0.03), (R * 0.62, 0.03), (R * 0.62, -0.03)], M['ch'], seg=48)
    fe.rotation_euler = (math.pi / 2, 0, 0); fe.location = (0, -b / 2 - 0.45, 0); fe.parent = raiz
    # eixo, mancais com pedestal, acoplamento com proteção em grade e motor
    ex = cil((0, b / 2, 0), (0, b / 2 + 1.4, 0), 0.07, M['aco'], v=16, nome='eixo'); ex.parent = raiz
    for y in (b / 2 + 0.35, b / 2 + 0.95):
        mc = torno('mancal', [(0.07, -0.12), (0.2, -0.12), (0.22, 0), (0.2, 0.12), (0.07, 0.12), (0.07, -0.12)], M['ch'], seg=32)
        mc.rotation_euler = (math.pi / 2, 0, 0); mc.location = (0, y, 0); mc.parent = raiz
        pd = caixa((0.5, 0.22, R * 1.5 - 0.15), (0, y, -(R * 1.5) / 2 - 0.05), M['ch'], nome='pedestal'); pd.parent = raiz
        for xx in (-0.2, 0.2):
            pf = cil((xx, y, -0.12), (xx, y, 0.0), 0.02, M['aco'], v=6, nome='paraf_mancal'); pf.parent = raiz
    ac = cil((0, b / 2 + 1.35, 0), (0, b / 2 + 1.55, 0), 0.16, M['aco'], v=24, nome='acopl'); ac.parent = raiz
    gd = caixa((0.5, 0.45, 0.5), (0, b / 2 + 1.45, 0.02), M['am'], nome='protecao_acopl'); gd.parent = raiz
    bm = bmesh.new(); bm.from_mesh(gd.data); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=8, use_grid_fill=True); bm.to_mesh(gd.data); bm.free()
    wf = gd.modifiers.new('grade', 'WIREFRAME'); wf.thickness = 0.01
    mo = cil((0, b / 2 + 1.55, 0), (0, b / 2 + 2.55, 0), 0.34, M['mo'], v=32, nome='motor'); mo.parent = raiz
    for kk in range(12):
        aa = 2 * math.pi * kk / 12
        al = caixa((0.03, 0.9, 0.06), (0.35 * math.cos(aa), b / 2 + 2.05, 0.35 * math.sin(aa)), M['mo'], rot=(0, -aa, 0), nome='aleta_m'); al.parent = raiz
    cxl = caixa((0.25, 0.3, 0.22), (0, b / 2 + 1.9, 0.42), M['mo'], nome='caixa_ligacao'); cxl.parent = raiz
    base = caixa((2.2, 3.6, 0.25), (0, b / 2 + 0.9, -R * 1.5), M['es'], nome='base'); base.parent = raiz
    for (x, y) in ((-0.3, b / 2 + 2.05), (0.3, b / 2 + 2.05)):
        pe = caixa((0.12, 0.6, R * 1.5 - 0.34), (x, y, -R * 1.5 + (R * 1.5 - 0.34) / 2), M['es'], nome='pe_motor'); pe.parent = raiz
    raiz.location = loc; raiz.rotation_euler = (0, 0, rot_z)
    return raiz
