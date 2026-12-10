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


def mat_grade():
    if 'grade_piso' in bpy.data.materials: return bpy.data.materials['grade_piso']
    m = bpy.data.materials.new('grade_piso'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.34, 0.35, 0.36, 1); b.inputs['Metallic'].default_value = 0.8; b.inputs['Roughness'].default_value = 0.55
    tc = t.nodes.new('ShaderNodeTexCoord'); mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (33.0, 10.0, 1.0)
    t.links.new(tc.outputs['Object'], mp.inputs['Vector'])
    br = t.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.0; br.inputs['Mortar Size'].default_value = 0.08
    br.offset = 0.0; br.squash = 1.0; br.inputs['Brick Width'].default_value = 1.0; br.inputs['Row Height'].default_value = 1.0
    br.inputs['Color1'].default_value = (0.02, 0.02, 0.02, 1); br.inputs['Color2'].default_value = (0.02, 0.02, 0.02, 1); br.inputs['Mortar'].default_value = (1, 1, 1, 1)
    t.links.new(mp.outputs['Vector'], br.inputs['Vector'])
    # vãos da grade: fundo escuro (o que está embaixo aparece como sombra)
    mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['A'].default_value = (0.03, 0.03, 0.03, 1); mx.inputs['B'].default_value = (0.36, 0.37, 0.38, 1)
    t.links.new(br.outputs['Fac'], mx.inputs['Factor']); t.links.new(mx.outputs['Result'], b.inputs['Base Color'])
    bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.8; t.links.new(br.outputs['Fac'], bu.inputs['Height']); t.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    return m

def mat_xadrez():
    if 'chapa_xadrez' in bpy.data.materials: return bpy.data.materials['chapa_xadrez']
    m = bpy.data.materials.new('chapa_xadrez'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.40, 0.42, 0.43, 1); b.inputs['Metallic'].default_value = 0.85; b.inputs['Roughness'].default_value = 0.45
    tc = t.nodes.new('ShaderNodeTexCoord'); soma = None
    for ang in (0.785, -0.785):
        mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, ang); mp.inputs['Scale'].default_value = (28, 28, 28)
        t.links.new(tc.outputs['Object'], mp.inputs['Vector'])
        wv = t.nodes.new('ShaderNodeTexWave'); wv.wave_type = 'BANDS'; wv.inputs['Scale'].default_value = 1.0; t.links.new(mp.outputs['Vector'], wv.inputs['Vector'])
        if soma is None: soma = wv.outputs['Fac']
        else:
            mu = t.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; t.links.new(soma, mu.inputs[0]); t.links.new(wv.outputs['Fac'], mu.inputs[1]); soma = mu.outputs[0]
    bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.6; t.links.new(soma, bu.inputs['Height']); t.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    return m

def plataforma(x0, y0, x1, y1, z, M, lados='', pai=None, piso='grade', vigas=True):
    """Piso (grade ou chapa xadrez) com perfil de borda, rodapé e guarda-corpo nos lados indicados ('S','N','O','L' = y0, y1, x0, x1)."""
    mp = mat_grade() if piso == 'grade' else mat_xadrez()
    o = caixa((x1 - x0, y1 - y0, 0.04), ((x0 + x1) / 2, (y0 + y1) / 2, z - 0.02), mp, nome='piso'); o.parent = pai
    cantos = {'S': ((x0, y0), (x1, y0)), 'N': ((x1, y1), (x0, y1)), 'O': ((x0, y1), (x0, y0)), 'L': ((x1, y0), (x1, y1))}
    for k, (a, b2) in cantos.items():
        # perfil U de borda
        c = caixa((abs(b2[0] - a[0]) + 0.01 if a[1] == b2[1] else 0.08, abs(b2[1] - a[1]) + 0.01 if a[0] == b2[0] else 0.08, 0.15),
                  ((a[0] + b2[0]) / 2, (a[1] + b2[1]) / 2, z - 0.09), M['es'], nome='perfil_borda'); c.parent = pai
    for k in lados:
        a, b2 = cantos[k]
        guarda_corpo([(a[0], a[1], z), (b2[0], b2[1], z)], M, pai)
        rd = caixa((abs(b2[0] - a[0]) if a[1] == b2[1] else 0.01, abs(b2[1] - a[1]) if a[0] == b2[0] else 0.01, 0.2),
                   ((a[0] + b2[0]) / 2, (a[1] + b2[1]) / 2, z + 0.1), M['am'], nome='rodape'); rd.parent = pai
    if vigas:
        n = max(1, int((x1 - x0) / 1.2))
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            v = caixa((0.06, y1 - y0, 0.12), (x, (y0 + y1) / 2, z - 0.1), M['es'], nome='travessa_piso'); v.parent = pai
    return o

def lance_escada(p0, p1, larg, M, pai=None):
    """Lance reto de escada de 45° com banzos em U, degraus de grade e corrimão dos dois lados. p0 embaixo, p1 em cima (centro da largura)."""
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; hz = Vector((d.x, d.y, 0)); Lh = hz.length; t = hz.normalized()
    lat = Vector((-t.y, t.x, 0)); n = max(2, int(round(d.z / 0.18)))
    for s in (-1, 1):
        a = p0 + lat * (s * larg / 2); b2 = p1 + lat * (s * larg / 2)
        perfil_I(a - Vector((0, 0, 0.12)), b2 - Vector((0, 0, 0.12)), 0.20, 0.07, 0.008, 0.012, M['es'], pai, rot_alma=0.0)
        tubo([tuple(a + Vector((0, 0, 0.95))), tuple(b2 + Vector((0, 0, 0.95)))], 0.022, M['am'], nome='corrimao_esc').parent = pai
        tubo([tuple(a + Vector((0, 0, 0.5))), tuple(b2 + Vector((0, 0, 0.5)))], 0.018, M['am'], nome='intermed_esc').parent = pai
        for u in (0.05, 0.5, 0.95):
            q = a.lerp(b2, u); c = cil(q, q + Vector((0, 0, 0.95)), 0.02, M['am'], v=8, nome='pe_corrimao'); c.parent = pai
    mg = mat_grade()
    for i in range(1, n):
        q = p0.lerp(p1, i / n)
        dg = caixa((0.26, larg - 0.05, 0.03), (q.x, q.y, q.z - 0.03), mg, rot=(0, 0, math.atan2(t.y, t.x)), nome='degrau'); dg.parent = pai
        bd = caixa((0.03, larg - 0.05, 0.03), (q.x + t.x * 0.12, q.y + t.y * 0.12, q.z - 0.03), M['am'], rot=(0, 0, math.atan2(t.y, t.x)), nome='bocel'); bd.parent = pai

def torre_escada(x0, y0, niveis, M, pai=None, larg=0.85):
    """Escada em lances alternados (ida e volta ao longo de Y) com patamares em cada nível, sustentada por 4 colunas."""
    L_pat = 1.2; W = 2 * larg + 0.3
    for (x, y) in ((x0, y0), (x0 + W, y0), (x0, y0 + 5.2), (x0 + W, y0 + 5.2)):
        perfil_I((x, y, 0), (x, y, niveis[-1] + 1.1), 0.2, 0.2, 0.008, 0.012, M['es'], pai)
    for k, (za, zb) in enumerate(zip(niveis[:-1], niveis[1:])):
        sobe_y = (k % 2 == 0); xc = x0 + larg / 2 + 0.1 if sobe_y else x0 + W - larg / 2 - 0.1
        ya, yb = (y0 + L_pat, y0 + 5.2 - L_pat) if sobe_y else (y0 + 5.2 - L_pat, y0 + L_pat)
        # comprimento horizontal de 45° limitado: ajusta inclinação
        lance_escada((xc, ya, za), (xc, yb, zb), larg, M, pai)
        yp = (y0 + 5.2 - L_pat, y0 + 5.2) if sobe_y else (y0, y0 + L_pat)
        plataforma(x0, yp[0], x0 + W, yp[1], zb, M, lados=('N' if sobe_y else 'S') + 'L', pai=pai)
    plataforma(x0, y0, x0 + W, y0 + L_pat, niveis[0] + 0.001, M, lados='', pai=pai, vigas=False) if niveis[0] > 0.1 else None
    # contraventamento da torre
    for (a, b2) in (((x0, y0, 0.3), (x0, y0 + 5.2, niveis[-1] * 0.5)), ((x0 + W, y0, 0.3), (x0 + W, y0 + 5.2, niveis[-1] * 0.5)),
                    ((x0, y0 + 5.2, niveis[-1] * 0.5), (x0, y0, niveis[-1])), ((x0 + W, y0 + 5.2, niveis[-1] * 0.5), (x0 + W, y0, niveis[-1]))):
        c = cil(a, b2, 0.04, M['es'], v=8, nome='contrav_esc'); c.parent = pai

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
    # ---- acessos: passarela de grade em volta do teto, plataforma das válvulas rotativas e torre de escada com patamares ----
    plataforma(-1.1, -1.25, LX + 0.0, 0.0, Z_TETO, M, lados='SO', pai=raiz)            # frente (lado do tanque de ar)
    plataforma(-1.1, LY, LX + 0.0, LY + 1.0, Z_TETO, M, lados='NO', pai=raiz)           # fundo
    plataforma(-1.1, 0.0, 0.0, LY, Z_TETO, M, lados='O', pai=raiz)                       # lateral oeste
    plataforma(0.0, 0.0, LX, LY, Z_TETO + 0.012, M, lados='', pai=raiz, piso='xadrez', vigas=False)   # teto em chapa xadrez
    for x in [i * 1.5 for i in range(int(LX / 1.5) + 1)]:                                 # mãos-francesas da passarela
        for (y, s_) in ((0.0, -1), (LY, 1)):
            mf = cil((x, y, Z_TETO - 0.9), (x, y + s_ * 1.0, Z_TETO - 0.12), 0.035, M['es'], v=8, nome='mao_francesa'); mf.parent = raiz
    plataforma(-0.6, -1.6, LX + 0.0, -0.2, Z_TOP_PERNA - 0.35, M, lados='SO', pai=raiz)  # plataforma das válvulas rotativas
    for x in (0.0, LX / 2, LX):
        pp = perfil_I((x, -1.6, 0), (x, -1.6, Z_TOP_PERNA - 0.45), 0.2, 0.2, 0.008, 0.012, M['es'], raiz)
    XE = LX + 0.15
    torre_escada(XE, -1.25, [0.0, Z_TOP_PERNA - 0.35, (Z_TOP_PERNA + Z_TETO) / 2 - 0.6, Z_TETO - 3.6, Z_TETO], M, pai=raiz)
    plataforma(LX, -1.25, XE, LY + 1.0, Z_TETO, M, lados='', pai=raiz, vigas=False)       # liga a torre à passarela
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


def motor_inducao(M, pai=None, nome='motor', L_corpo=0.95, R=0.30, H_eixo=0.0):
    """Motor de indução trifásico fechado (TEFC), carcaça IEC 280S (75 kW, 4 polos). Eixo ao longo de +Y local; ponta de eixo (LA) em y=0.
    Carcaça aletada de fundição, tampas com mancais, defletor com grade no lado oposto, caixa de ligação com prensa-cabo, olhais e pés furados."""
    raiz = bpy.data.objects.new(nome, None); link(raiz); raiz.parent = pai
    y0 = 0.18; y1 = y0 + L_corpo
    # ponta de eixo com chaveta
    ex = cil((0, -0.02, 0), (0, y0 + 0.05, 0), 0.04, M['aco'], v=24, nome='ponta_eixo'); ex.parent = raiz
    ch = caixa((0.022, 0.12, 0.014), (0, 0.05, 0.042), M['aco'], nome='chaveta'); ch.parent = raiz
    # tampa dianteira (LA) abaulada com tampa do rolamento e parafusos
    tl = torno('tampa_la', [(0.0, y0 - 0.02), (0.09, y0 - 0.02), (0.11, y0 - 0.06), (0.16, y0 - 0.06), (0.20, y0 - 0.02), (R - 0.01, y0), (R - 0.01, y0 + 0.05), (0.0, y0 + 0.05)], M['mo'], seg=64)
    tl.rotation_euler = (-math.pi / 2, 0, 0); tl.parent = raiz
    for k in range(8):
        a = 2 * math.pi * k / 8 + 0.2
        pf = cil((0.13 * math.cos(a), y0 - 0.075, 0.13 * math.sin(a)), (0.13 * math.cos(a), y0 - 0.05, 0.13 * math.sin(a)), 0.009, M['aco'], v=6, nome='paraf_tampa'); pf.parent = raiz
        pf2 = cil(((R - 0.03) * math.cos(a), y0 - 0.01, (R - 0.03) * math.sin(a)), ((R - 0.03) * math.cos(a), y0 + 0.01, (R - 0.03) * math.sin(a)), 0.012, M['aco'], v=6, nome='paraf_flange'); pf2.parent = raiz
    # carcaça: núcleo cilíndrico + aletas axiais (exceto na região dos pés e da caixa de ligação)
    nc = cil((0, y0 + 0.04, 0), (0, y1, 0), R - 0.035, M['mo'], v=64, nome='carcaca'); nc.parent = raiz
    for k in range(44):
        a = 2 * math.pi * k / 44
        if -2.55 < a - math.pi < -2.15 or abs(a - math.pi * 1.5) < 0.35 or abs(a - (2 * math.pi - 0.75)) < 0.2: pass
        if 1.2 < a < 1.95: continue                      # topo: caixa de ligação
        if 4.25 < a < 5.15: continue                     # embaixo: pés
        r1 = R - 0.035; r2 = R + 0.02
        al = caixa((0.012, L_corpo - 0.06, r2 - r1), ((r1 + r2) / 2 * math.cos(a), (y0 + y1) / 2 + 0.02, (r1 + r2) / 2 * math.sin(a)), M['mo'],
                   rot=(0, -a + math.pi / 2, 0), nome='aleta'); al.parent = raiz
    # pés com furos (oblongos simulados) e nervuras
    for s in (-1, 1):
        pe = caixa((0.14, L_corpo * 0.85, 0.05), (s * (R - 0.02), (y0 + y1) / 2, -R + 0.005), M['mo'], nome='pe', bevel=0.008); pe.parent = raiz
        nv = caixa((0.04, L_corpo * 0.8, 0.12), (s * (R - 0.09), (y0 + y1) / 2, -R + 0.07), M['mo'], nome='nervura_pe'); nv.parent = raiz
        for yy in (y0 + 0.12, y1 - 0.12):
            fu = cil((s * (R + 0.02), yy, -R - 0.025), (s * (R + 0.02), yy, -R + 0.04), 0.016, M['aco'], v=6, nome='chumbador'); fu.parent = raiz
            pc = cil((s * (R + 0.02), yy, -R + 0.03), (s * (R + 0.02), yy, -R + 0.05), 0.028, M['aco'], v=6, nome='porca_pe'); pc.parent = raiz
    # caixa de ligação no topo com tampa parafusada e prensa-cabo; eletroduto descendo
    cx_ = caixa((0.26, 0.30, 0.16), (0, y0 + 0.38, R + 0.06), M['mo'], nome='caixa_lig', bevel=0.012); cx_.parent = raiz
    tp = caixa((0.28, 0.32, 0.025), (0, y0 + 0.38, R + 0.15), M['mo'], nome='tampa_cx', bevel=0.006); tp.parent = raiz
    for (dx, dy) in ((-0.12, -0.14), (0.12, -0.14), (-0.12, 0.14), (0.12, 0.14)):
        pf = cil((dx, y0 + 0.38 + dy, R + 0.16), (dx, y0 + 0.38 + dy, R + 0.175), 0.008, M['aco'], v=6, nome='paraf_cx'); pf.parent = raiz
    pg = cil((0.13, y0 + 0.38, R + 0.05), (0.19, y0 + 0.38, R + 0.05), 0.028, M['aco'], v=6, nome='prensa_cabo'); pg.parent = raiz
    cabo = tubo([(0.19, y0 + 0.38, R + 0.05), (0.32, y0 + 0.38, R + 0.02), (0.40, y0 + 0.38, -0.1), (0.42, y0 + 0.38, -R - 0.05)], 0.022, M['pr'] if 'pr' in M else M['gr'], nome='cabo')
    cabo.parent = raiz
    # olhais de içamento
    for yy in (y0 + 0.15, y1 - 0.12):
        ol = torno('olhal', [(0.025, -0.008), (0.045, -0.008), (0.045, 0.008), (0.025, 0.008), (0.025, -0.008)], M['aco'], seg=24)
        ol.rotation_euler = (0, math.pi / 2, 0); ol.location = (0, yy, R + 0.09); ol.parent = raiz
        bs = cil((0, yy, R - 0.01), (0, yy, R + 0.045), 0.02, M['aco'], v=8, nome='base_olhal'); bs.parent = raiz
    # placa de identificação
    pl = caixa((0.005, 0.16, 0.09), (R + 0.022, y0 + 0.55, 0.12), M['aco'], rot=(0, 0, 0), nome='placa'); pl.parent = raiz
    # tampa traseira (LOA) e defletor do ventilador com grade de aletas
    tt = cil((0, y1, 0), (0, y1 + 0.04, 0), R - 0.01, M['mo'], v=64, nome='tampa_loa'); tt.parent = raiz
    df = torno('defletor', [(R - 0.005, y1 + 0.03), (R + 0.005, y1 + 0.03), (R + 0.005, y1 + 0.30), (R - 0.03, y1 + 0.34), (R - 0.04, y1 + 0.34), (R - 0.015, y1 + 0.30), (R - 0.015, y1 + 0.03)], M['mo'], seg=64)
    df.rotation_euler = (-math.pi / 2, 0, 0); df.parent = raiz
    for r in (0.07, 0.12, 0.17, 0.22, 0.26):
        an = torno('grade_anel', [(r - 0.008, y1 + 0.33), (r + 0.008, y1 + 0.33), (r + 0.008, y1 + 0.345), (r - 0.008, y1 + 0.345), (r - 0.008, y1 + 0.33)], M['mo'], seg=48)
        an.rotation_euler = (-math.pi / 2, 0, 0); an.parent = raiz
    for k in range(16):
        a = 2 * math.pi * k / 16
        rb = caixa((0.012, 0.018, R - 0.09), ((R - 0.03) / 2 * math.cos(a), y1 + 0.337, (R - 0.03) / 2 * math.sin(a)), M['mo'], rot=(0, -a + math.pi / 2, 0), nome='raio_grade'); rb.parent = raiz
    cub = cil((0, y1 + 0.32, 0), (0, y1 + 0.35, 0), 0.05, M['mo'], v=24, nome='cubo_grade'); cub.parent = raiz
    ventoinha = cil((0, y1 + 0.12, 0), (0, y1 + 0.16, 0), R - 0.06, M['gr'], v=32, nome='ventoinha'); ventoinha.parent = raiz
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
    mot = motor_inducao(M, raiz); mot.location = (0, b / 2 + 1.55, 0)
    base = caixa((2.2, 3.6, 0.25), (0, b / 2 + 0.9, -R * 1.5), M['es'], nome='base'); base.parent = raiz
    calco = caixa((0.85, 1.05, R * 1.5 - 0.42), (0, b / 2 + 2.15, -R * 1.5 + (R * 1.5 - 0.42) / 2 + 0.12), M['es'], nome='base_motor'); calco.parent = raiz
    for (x, y) in ((-0.32, b / 2 + 1.75), (0.32, b / 2 + 1.75), (-0.32, b / 2 + 2.55), (0.32, b / 2 + 2.55)):
        pr_ = cil((x, y, -R * 1.5 + 0.12), (x, y, -R * 1.5 + 0.2), 0.03, M['aco'], v=6, nome='chumbador_base'); pr_.parent = raiz
    raiz.location = loc; raiz.rotation_euler = (0, 0, rot_z)
    return raiz

def junta_expansao(p, eixo, r, M, pai=None, L=0.35):
    """Junta de expansão de tecido entre dois flanges (fole de 3 ondas)."""
    p = Vector(p); e = Vector(eixo).normalized()
    if 'tecido' not in bpy.data.materials: mat('tecido', (0.08, 0.08, 0.08), 0.85, 0.0, ruido=30, bump=0.2)
    perf = [(r + 0.02, -L / 2)]
    for k in range(7):
        perf.append((r + (0.10 if k % 2 else 0.04), -L / 2 + L * (k + 0.5) / 7))
    perf += [(r + 0.02, L / 2), (r, L / 2), (r, -L / 2), (r + 0.02, -L / 2)]
    o = torno('junta', perf, bpy.data.materials['tecido'], seg=48)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = e.to_track_quat('Z', 'Y'); o.location = p
    if pai: o.parent = pai
    for s in (-1, 1):
        f = cil(p + e * (s * L / 2 - 0.03), p + e * (s * L / 2 + 0.03), r + 0.12, M['ch'], v=48, nome='flange_junta')
        if pai: f.parent = pai
    return o

def transicao_ret_circ(c_ret, a, b, c_circ, r, M, pai=None, seg=32):
    """Peça de transição de boca retangular (a x b, no plano XY em c_ret) para circular (raio r em c_circ, mais alto)."""
    bm = bmesh.new(); c1 = Vector(c_ret); c2 = Vector(c_circ)
    ret = []
    for k in range(seg):
        th = 2 * math.pi * k / seg; x, y = math.cos(th), math.sin(th)
        m_ = max(abs(x) / (a / 2), abs(y) / (b / 2)); ret.append(bm.verts.new(c1 + Vector((x / m_, y / m_, 0))))
    cir = [bm.verts.new(c2 + Vector((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), 0))) for k in range(seg)]
    for k in range(seg): bm.faces.new((ret[k], ret[(k + 1) % seg], cir[(k + 1) % seg], cir[k]))
    me = bpy.data.meshes.new('transicao'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('transicao', me); link(o); o.data.materials.append(M['ch'])
    sd = o.modifiers.new('e', 'SOLIDIFY'); sd.thickness = 0.008
    if pai: o.parent = pai
    return o

def sistema_exaustao(filtro, M, dx=5.0, dy=6.5, h_chamine=32.0):
    """Liga o coletor de ar limpo do filtro ao ventilador e à chaminé, com curvas gomadas, junta de expansão, suporte e transição.
    Devolve (ventilador, chaminé). O ventilador fica ao lado do filtro (+X), com a boca de entrada voltada para -Y."""
    LX, LY, ZT = filtro['dims']; o = filtro.location
    Zc = 13.9 + 0.7; yc = LY + 1.5; r = 0.5
    xf = LX + dx; yf = yc + dy; zf = 1.6 + 0.05
    P = lambda x, y, z: (o.x + x, o.y + y, o.z + z)
    Rc = 1.4
    duto(P(LX + 0.3, yc, Zc), P(xf - Rc, yc, Zc), r, M, passo_fl=4)                              # continuação do coletor
    curva_gomada(P(xf - Rc, yc, Zc - Rc), r, Rc, math.pi / 2, 0.0, None, (0, 0, 1), (1, 0, 0), M)  # desce
    duto(P(xf, yc, Zc - Rc), P(xf, yc, zf + Rc), r, M, passo_fl=4)
    curva_gomada(P(xf, yc + Rc, zf + Rc), r, Rc, math.pi, math.pi * 1.5, None, (0, 1, 0), (0, 0, 1), M)   # vira para +Y
    y_ent = yf - 0.275 - 0.45                                                                       # boca do bocal do ventilador
    duto(P(xf, yc + Rc, zf), P(xf, y_ent - 0.75, zf), r, M, passo_fl=10)
    dp = caixa((1.25, 0.22, 1.25), P(xf, y_ent - 0.95, zf), M['ch'], nome='damper_ventilador')
    al = cil(P(xf + 0.62, y_ent - 0.95, zf), P(xf + 0.62, y_ent - 0.95, zf + 0.5), 0.03, M['am'], v=8, nome='atuador')
    junta_expansao(P(xf, y_ent - 0.42, zf), (0, 1, 0), r, M)
    # suportes da descida (pórtico) e da horizontal
    for z in (4.5, 9.0, 13.0):
        perfil_I(P(xf + 0.7, yc, 0), P(xf + 0.7, yc, z), 0.25, 0.25, 0.01, 0.014, M['es']) if z == 13.0 else None
        br = caixa((1.4, 0.12, 0.12), P(xf + 0.0, yc, z), M['es'], nome='abraçadeira')
    v = ventilador(P(xf, yf, zf), rot_z=0.0)
    # transição da boca de saída (retangular) para a chaminé circular e chaminé estaiada
    R_rot = 0.8; r0 = R_rot * 1.18; rmax = r0 * math.exp(0.075 * 2 * math.pi); Hs = R_rot * 1.95; b = 0.55
    xs = xf + (rmax + r0) / 2
    transicao_ret_circ(P((rmax + r0) / 2 + xf - xf, yf, zf + Hs), rmax - r0, b, P((rmax + r0) / 2, yf, zf + Hs + 1.6), 0.65, M) if False else None
    transicao_ret_circ((o.x + xs, o.y + yf, o.z + zf + Hs + 0.03), rmax - r0, b, (o.x + xs, o.y + yf, o.z + zf + Hs + 1.6), 0.65, M)
    ch = cil(P(xs, yf, zf + Hs + 1.6), P(xs, yf, h_chamine), 0.65, M['ch'], v=48, nome='chamine')
    for z in [zf + Hs + 1.6 + 3.0 * k for k in range(int((h_chamine - zf - Hs - 1.6) / 3.0) + 1)]:
        f = cil(P(xs, yf, z - 0.03), P(xs, yf, z + 0.03), 0.72, M['ch'], v=48, nome='flange_chamine')
    # plataforma de amostragem (isocinética) a 2/3 da altura e escada
    zs = h_chamine * 0.62
    an = torno('plat_chamine', [(0.7, -0.03), (1.9, -0.03), (1.9, 0.03), (0.7, 0.03), (0.7, -0.03)], mat_grade(), seg=48); an.location = P(xs, yf, zs)
    for k in range(16):
        a = 2 * math.pi * k / 16
        c = cil(P(xs + 1.85 * math.cos(a), yf + 1.85 * math.sin(a), zs), P(xs + 1.85 * math.cos(a), yf + 1.85 * math.sin(a), zs + 1.1), 0.02, M['am'], v=6, nome='gc_ch')
    for z in (zs + 0.55, zs + 1.1):
        rg = torno('gc_anel', [(1.83, z - zs - 0.02), (1.87, z - zs - 0.02), (1.87, z - zs + 0.02), (1.83, z - zs + 0.02), (1.83, z - zs - 0.02)], M['am'], seg=48); rg.location = P(xs, yf, zs)
    for y in (yf - 0.95, yf - 0.55):
        c = cil(P(xs, y, zf + Hs + 1.6), P(xs, y, zs + 1.1), 0.025, M['am'], v=8, nome='escada_ch')
    for z in [zf + Hs + 1.9 + 0.3 * k for k in range(int((zs - zf - Hs - 1.9) / 0.3))]:
        c = cil(P(xs, yf - 0.95, z), P(xs, yf - 0.55, z), 0.014, M['am'], v=6, nome='degrau_ch')
    for (a, z) in ((0.8, h_chamine - 2), (2.9, h_chamine - 2), (5.0, h_chamine - 2)):
        c = cil(P(xs + 0.65 * math.cos(a), yf + 0.65 * math.sin(a), z), P(xs + 14 * math.cos(a), yf + 14 * math.sin(a), 0.3), 0.012, M['aco'], v=6, nome='estai')
    return v, ch
