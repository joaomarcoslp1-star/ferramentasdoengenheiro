# Cenografia industrial (set dressing): pavimento, bases, veículos, objetos de pátio, sinalização, iluminação, cercas,
# sala elétrica, eletrocalhas, chaminé com escada de gaiola, leiras e torre de iluminação da mina. Metros; Z para cima.
import random
from mathutils import Vector

def _m(nome, cor, rug=0.6, met=0.0, **kw):
    return bpy.data.materials[nome] if nome in bpy.data.materials else mat(nome, cor, rug, met, **kw)

def mats_cen():
    return dict(
        asf=_m('cen_asfalto', (0.07, 0.07, 0.075), 0.9, 0, ruido=3, bump=0.2),
        conc=_m('cen_concreto', (0.50, 0.49, 0.46), 0.85, 0, ruido=2, bump=0.15),
        faixa_am=_m('cen_faixa_am', (0.85, 0.62, 0.05), 0.6), faixa_br=_m('cen_faixa_br', (0.85, 0.85, 0.82), 0.6),
        branco=_m('cen_branco', (0.82, 0.82, 0.80), 0.35, 0.2), prata=_m('cen_prata', (0.55, 0.56, 0.58), 0.3, 0.8),
        preto=_m('cen_preto', (0.03, 0.03, 0.03), 0.5), pneu=_m('cen_pneu', (0.03, 0.03, 0.03), 0.85),
        vidro=_m('cen_vidro', (0.02, 0.03, 0.04), 0.05, 0.0), azul=_m('cen_azul', (0.05, 0.18, 0.42), 0.45, 0.3),
        verm=_m('cen_vermelho', (0.45, 0.04, 0.03), 0.45, 0.2), verde=_m('cen_verde', (0.08, 0.25, 0.12), 0.5, 0.2),
        laranja=_m('cen_laranja', (0.85, 0.28, 0.03), 0.5), amarelo=_m('cen_amarelo', (0.85, 0.62, 0.05), 0.45, 0.2),
        galv=_m('cen_galv', (0.55, 0.57, 0.58), 0.4, 0.9), madeira=_m('cen_madeira', (0.40, 0.28, 0.15), 0.85, 0, ruido=20, bump=0.2),
        luz=_m('cen_luz', (1, 0.9, 0.7), 0.3, 0, emis=(1, 0.85, 0.6), es=0.0), ibc=_m('cen_ibc', (0.85, 0.85, 0.82), 0.3, 0.0),
        terra=_m('cen_leira', (0.45, 0.40, 0.33), 0.95, 0, ruido=3, bump=0.6), agua=_m('cen_agua', (0.6, 0.7, 0.8), 0.1, 0.0),
    )

def _ccx(t, p, m, rot=(0, 0, 0), nome='p', bevel=0.0, pai=None):
    o = caixa(t, p, m, rot=rot, nome=nome, bevel=bevel)
    if pai: o.parent = pai
    return o

def _ccl(a, b, r, m, v=16, nome='c', pai=None):
    o = cil(a, b, r, m, v=v, nome=nome)
    if pai: o.parent = pai
    return o

def _grupo(nome, loc=(0, 0, 0), rot_z=0.0):
    e = bpy.data.objects.new(nome, None); link(e); e.location = loc; e.rotation_euler = (0, 0, rot_z); return e

# ---------------- pavimento ----------------
def via(p0, p1, larg, M, faixa_central=True, meio_fio=True, nome='via'):
    """Via de asfalto reta com bordas brancas, eixo amarelo tracejado e meio-fio de concreto."""
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length; ang = math.atan2(d.y, d.x); c = (p0 + p1) / 2
    g = _grupo(nome, (c.x, c.y, 0.0), ang)
    _ccx((L, larg, 0.06), (0, 0, 0.03), M['asf'], nome='asfalto', pai=g)
    for s in (-1, 1):
        _ccx((L, 0.12, 0.005), (0, s * (larg / 2 - 0.25), 0.062), M['faixa_br'], nome='borda', pai=g)
        if meio_fio: _ccx((L, 0.15, 0.18), (0, s * (larg / 2 + 0.075), 0.09), M['conc'], nome='meio_fio', bevel=0.02, pai=g)
    if faixa_central:
        n = int(L / 7.0)
        for i in range(n):
            _ccx((3.0, 0.12, 0.005), (-L / 2 + 2 + i * 7.0, 0, 0.062), M['faixa_am'], nome='eixo', pai=g)
    return g

def piso_concreto(x0, y0, x1, y1, M, junta=4.0, nome='piso_conc', z=0.0):
    """Laje de concreto com juntas serradas (placas) e leve variação de tom por placa."""
    g = _grupo(nome)
    nx, ny = max(1, int((x1 - x0) / junta)), max(1, int((y1 - y0) / junta))
    dx, dy = (x1 - x0) / nx, (y1 - y0) / ny
    random.seed(int(x0 * 7 + y0 * 13))
    for i in range(nx):
        for j in range(ny):
            m = M['conc']
            o = _ccx((dx - 0.012, dy - 0.012, 0.12), (x0 + (i + 0.5) * dx, y0 + (j + 0.5) * dy, z + 0.06 + random.uniform(-0.004, 0.004)), m, nome='placa', pai=g)
    return g

def canaleta(p0, p1, M, larg=0.4):
    p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length; ang = math.atan2(d.y, d.x); c = (p0 + p1) / 2
    g = _grupo('canaleta', (c.x, c.y, 0), ang)
    for s in (-1, 1): _ccx((L, 0.08, 0.3), (0, s * (larg / 2 + 0.04), 0.0), M['conc'], nome='parede_can', pai=g)
    n = int(L / 1.0)
    for i in range(n): _ccx((0.96, larg, 0.03), (-L / 2 + 0.5 + i, 0, 0.13), M['galv'], nome='grelha', pai=g)
    return g

def estacionamento(x0, y0, n, M, rot_z=0.0, vagas_largura=2.5, prof=5.0):
    g = _grupo('estacionamento', (x0, y0, 0), rot_z)
    _ccx((n * vagas_largura + 1, prof + 6, 0.06), (n * vagas_largura / 2, prof / 2 + 2, 0.03), M['asf'], nome='asf_est', pai=g)
    for i in range(n + 1):
        _ccx((0.1, prof, 0.005), (i * vagas_largura, prof / 2, 0.062), M['faixa_br'], nome='vaga', pai=g)
    for i in range(n): _ccx((1.6, 0.15, 0.12), (i * vagas_largura + vagas_largura / 2, 0.3, 0.06), M['conc'], nome='batente_roda', bevel=0.02, pai=g)
    return g

# ---------------- bases ----------------
def base_coluna(x, y, M, lado=0.7, chapa=0.45, topo=0.15):
    """Pedestal de concreto (topo a 0,15 m) + graute + placa de base com 4 chumbadores e porcas; a coluna nasce de dentro dele."""
    _ccx((lado, lado, 0.5), (x, y, topo - 0.25), M['conc'], nome='pedestal', bevel=0.02)
    _ccx((chapa + 0.05, chapa + 0.05, 0.03), (x, y, topo + 0.015), M['conc'], nome='graute')
    _ccx((chapa, chapa, 0.025), (x, y, topo + 0.04), M['galv'], nome='placa_base')
    for (dx, dy) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        q = (x + dx * chapa * 0.36, y + dy * chapa * 0.36)
        _ccl((q[0], q[1], topo + 0.04), (q[0], q[1], topo + 0.13), 0.014, M['galv'], v=6, nome='chumbador')
        _ccl((q[0], q[1], topo + 0.05), (q[0], q[1], topo + 0.08), 0.028, M['galv'], v=6, nome='porca')

def bases_de_colunas(tol=0.05):
    """Põe pedestal sob cada perfil I vertical que nasce no chão."""
    M = mats_cen(); feitos = set()
    for o in list(bpy.data.objects):
        if not o.name.startswith('perfil') or o.type != 'MESH': continue
        mw = o.matrix_world; p = mw.translation
        if abs(p.z) > tol: continue
        eixo = (mw.to_3x3() @ Vector((0, 0, 1))).normalized()
        if eixo.z < 0.95: continue
        k = (round(p.x, 1), round(p.y, 1))
        if k in feitos: continue
        feitos.add(k); base_coluna(p.x, p.y, M)

# ---------------- veículos ----------------
def picape(loc, rot_z=0.0, cor='branco', M=None, bandeira=False):
    """Picape cabine dupla genérica (5,3 m), com caçamba, rodas, vidros, faróis, para-choques e santo-antônio."""
    M = M or mats_cen(); g = _grupo('picape', loc, rot_z); cm = M[cor]
    # chassi/carroceria (perfil lateral extrudado)
    perf = [(-2.65, 0.45), (2.65, 0.45), (2.68, 0.85), (2.45, 1.05), (1.15, 1.10), (0.95, 1.15), (0.4, 1.78), (-0.95, 1.80), (-1.10, 1.20),
            (-2.65, 1.20)]
    _extrudar_perfil('carroceria', perf, -0.92, 0.92, cm, g, bevel=0.05)
    # caçamba aberta (paredes)
    _ccx((1.5, 1.72, 0.05), (-1.9, 0, 1.18), M['preto'], nome='fundo_cacamba', pai=g)
    # vidros (para-brisa, laterais, traseiro)
    _extrudar_perfil('parabrisa', [(0.95, 1.16), (0.97, 1.16), (0.42, 1.74), (0.40, 1.74)], -0.80, 0.80, M['vidro'], g)
    for s in (-1, 1):
        _extrudar_perfil('janelas', [(-0.95, 1.22), (0.85, 1.22), (0.40, 1.72), (-0.90, 1.72)], s * 0.925, s * 0.93, M['vidro'], g)
        _ccx((0.02, 0.01, 0.55), (-0.05, s * 0.931, 1.47), cm, nome='coluna_b', pai=g)
        for xr in (-1.75, 1.6):
            p = torno('pneu', [(0.20, -0.13), (0.37, -0.13), (0.39, -0.06), (0.39, 0.06), (0.37, 0.13), (0.20, 0.13), (0.20, -0.13)], M['pneu'], seg=32)
            p.rotation_euler = (math.pi / 2, 0, 0); p.location = (xr, s * 0.85, 0.39); p.parent = g
            a = _ccl((xr, s * 0.93, 0.39), (xr, s * 0.99, 0.39), 0.21, M['prata'], v=20, nome='roda', pai=g)
        _ccx((0.18, 0.04, 0.08), (1.05, s * 0.96, 1.25), M['preto'], nome='retrovisor', pai=g)
        _ccx((0.08, 0.30, 0.12), (2.66, s * 0.62, 0.92), M['luz'], nome='farol', pai=g)
        _ccx((0.05, 0.12, 0.25), (-2.66, s * 0.80, 1.0), M['verm'], nome='lanterna', pai=g)
    _ccx((0.25, 1.9, 0.22), (2.72, 0, 0.55), M['preto'], nome='parachoque', bevel=0.03, pai=g)
    _ccx((0.2, 1.9, 0.2), (-2.7, 0, 0.55), M['preto'], nome='parachoque_t', bevel=0.03, pai=g)
    _ccx((0.05, 1.2, 0.35), (2.70, 0, 0.88), M['preto'], nome='grade', pai=g)
    # santo-antônio e giroflex
    for s in (-1, 1): _ccl((-1.2, s * 0.85, 1.2), (-1.2, s * 0.85, 1.95), 0.03, M['preto'], v=8, nome='santo_antonio', pai=g)
    _ccl((-1.2, -0.85, 1.95), (-1.2, 0.85, 1.95), 0.03, M['preto'], v=8, nome='santo_antonio', pai=g)
    _ccx((0.2, 0.9, 0.1), (-0.3, 0, 1.86), M['laranja'], nome='giroflex', pai=g)
    if bandeira:   # antena com bandeira (obrigatória em mina)
        _ccl((-2.5, 0.8, 1.2), (-2.5, 0.8, 4.2), 0.012, M['laranja'], v=6, nome='antena', pai=g)
        _ccx((0.02, 0.45, 0.3), (-2.5, 0.58, 4.0), M['laranja'], nome='bandeira', pai=g)
    return g

def van(loc, rot_z=0.0, M=None):
    M = M or mats_cen(); g = _grupo('van', loc, rot_z)
    _extrudar_perfil('carroceria', [(-2.7, 0.45), (2.6, 0.45), (2.65, 1.0), (2.2, 1.35), (1.6, 2.3), (-2.7, 2.35)], -1.0, 1.0, M['branco'], g, bevel=0.06)
    _extrudar_perfil('parabrisa', [(2.18, 1.37), (2.2, 1.37), (1.62, 2.25), (1.6, 2.25)], -0.9, 0.9, M['vidro'], g)
    for s in (-1, 1):
        _extrudar_perfil('janelas', [(-2.3, 1.4), (1.5, 1.4), (1.5, 2.0), (-2.3, 2.0)], s * 1.0, s * 1.005, M['vidro'], g)
        for xr in (-1.8, 1.7):
            p = torno('pneu', [(0.18, -0.11), (0.33, -0.11), (0.35, 0), (0.33, 0.11), (0.18, 0.11), (0.18, -0.11)], M['pneu'], seg=32)
            p.rotation_euler = (math.pi / 2, 0, 0); p.location = (xr, s * 0.9, 0.35); p.parent = g
    return g

def caminhao_pipa(loc, rot_z=0.0, M=None, molhando=True):
    """Caminhão-pipa de mina (tanque elíptico sobre chassi 6x4) com barra de aspersão traseira."""
    M = M or mats_cen(); g = _grupo('pipa', loc, rot_z)
    _extrudar_perfil('cabine', [(2.6, 0.9), (4.4, 0.9), (4.5, 1.8), (4.3, 3.2), (2.6, 3.2)], -1.25, 1.25, M['branco'], g, bevel=0.06)
    _extrudar_perfil('parabrisa', [(4.32, 2.15), (4.34, 2.15), (4.22, 3.05), (4.2, 3.05)], -1.1, 1.1, M['vidro'], g)
    _ccx((7.0, 1.0, 0.3), (0.6, 0, 1.0), M['preto'], nome='chassi', pai=g)
    tq = _ccl((-3.2, 0, 2.15), (2.4, 0, 2.15), 1.15, M['amarelo'], v=40, nome='tanque', pai=g); tq.scale = (1, 1.05, 0.85)
    for xr, sg in ((3.6, 1), (-1.4, 1), (-2.8, 1)):
        for s in (-1, 1):
            p = torno('pneu', [(0.3, -0.17), (0.55, -0.17), (0.58, 0), (0.55, 0.17), (0.3, 0.17), (0.3, -0.17)], M['pneu'], seg=32)
            p.rotation_euler = (math.pi / 2, 0, 0); p.location = (xr, s * 1.05, 0.58); p.parent = g
    _ccl((-3.35, -1.2, 0.9), (-3.35, 1.2, 0.9), 0.05, M['galv'], v=8, nome='barra_aspersao', pai=g)
    if molhando:
        for k in range(7):
            y = -1.1 + k * 0.37
            leque = _ccx((0.9, 0.25, 0.02), (-3.75, y, 0.55), M['agua'], rot=(0, 0.6, 0), nome='jato_agua', pai=g)
    return g

# ---------------- objetos de pátio ----------------
def conteiner(loc, rot_z=0.0, cor='azul', M=None):
    M = M or mats_cen(); g = _grupo('conteiner', loc, rot_z); m = M[cor]
    _ccx((6.06, 2.44, 2.59), (0, 0, 1.295), m, nome='caixa', pai=g)
    for i in range(40):   # corrugação lateral
        x = -2.95 + i * 0.15
        for s in (-1, 1): _ccx((0.06, 0.03, 2.3), (x, s * 1.23, 1.3), m, nome='onda', pai=g)
    for (x, y) in ((-3.0, -1.2), (3.0, -1.2), (-3.0, 1.2), (3.0, 1.2)):
        for z in (0.06, 2.53): _ccx((0.17, 0.17, 0.12), (x, y, z), M['preto'], nome='canto', pai=g)
    for y in (-0.6, 0.6): _ccx((0.03, 1.15, 2.4), (3.04, y, 1.3), m, nome='porta', pai=g)
    for y in (-0.3, 0.3): _ccl((3.06, y, 0.2), (3.06, y, 2.4), 0.02, M['galv'], v=6, nome='tranca', pai=g)
    return g

def palete_tambores(loc, rot_z=0.0, M=None, cores=('azul', 'verm', 'azul', 'verde')):
    M = M or mats_cen(); g = _grupo('palete', loc, rot_z)
    for x in (-0.5, 0, 0.5): _ccx((0.1, 1.2, 0.1), (x, 0, 0.05), M['madeira'], nome='barrote', pai=g)
    for y in [-0.55 + 0.157 * k for k in range(8)]: _ccx((1.2, 0.1, 0.02), (0, y, 0.11), M['madeira'], nome='tabua', pai=g)
    for i, (x, y) in enumerate(((-0.29, -0.29), (0.29, -0.29), (-0.29, 0.29), (0.29, 0.29))):
        t = _ccl((x, y, 0.12), (x, y, 1.0), 0.29, M[cores[i % len(cores)]], v=24, nome='tambor', pai=g)
        for z in (0.40, 0.70): _ccl((x, y, z), (x, y, z + 0.02), 0.295, M[cores[i % len(cores)]], v=24, nome='aro', pai=g)
    return g

def ibc(loc, rot_z=0.0, M=None):
    M = M or mats_cen(); g = _grupo('ibc', loc, rot_z)
    _ccx((1.2, 1.0, 0.15), (0, 0, 0.075), M['galv'], nome='base_ibc', pai=g)
    _ccx((1.12, 0.92, 0.9), (0, 0, 0.62), M['ibc'], nome='tanque_ibc', bevel=0.06, pai=g)
    for x in [-0.56 + 0.28 * k for k in range(5)]:
        for y in (-0.47, 0.47): _ccl((x, y, 0.15), (x, y, 1.1), 0.012, M['galv'], v=6, nome='gaiola', pai=g)
    for z in (0.5, 0.8, 1.1):
        for s in (-1, 1): _ccl((-0.56, s * 0.47, z), (0.56, s * 0.47, z), 0.012, M['galv'], v=6, nome='gaiola', pai=g)
    return g

def cone(loc, M=None):
    M = M or mats_cen(); x, y = loc[0], loc[1]
    o = torno('cone', [(0.0, 0.0), (0.2, 0.0), (0.2, 0.03), (0.15, 0.03), (0.03, 0.72), (0.0, 0.72)], M['laranja'], seg=20); o.location = (x, y, 0.0)
    f = torno('faixa_cone', [(0.105, 0.38), (0.087, 0.48), (0.088, 0.48), (0.106, 0.38)], M['faixa_br'], seg=20); f.location = (x, y, 0.0)

def barreira(loc, rot_z=0.0, M=None, n=1):
    M = M or mats_cen(); g = _grupo('barreiras', loc, rot_z)
    for i in range(n):
        _extrudar_yz('new_jersey', [(-0.3, 0), (0.3, 0), (0.25, 0.08), (0.10, 0.3), (0.08, 0.81), (-0.08, 0.81), (-0.10, 0.3), (-0.25, 0.08)],
                     i * 3.05 - 1.5, i * 3.05 + 1.5, M['conc'], g)
    return g

def placa(loc, rot_z=0.0, tipo='epi', M=None, h=2.2):
    """Placa de sinalização em poste: 'epi' (azul circular), 'vel' (velocidade, círculo vermelho), 'pare' (octógono), 'atencao' (amarela)."""
    M = M or mats_cen(); g = _grupo('placa', loc, rot_z)
    _ccl((0, 0, 0), (0, 0, h), 0.03, M['galv'], v=8, nome='poste_placa', pai=g)
    if tipo in ('epi', 'vel'):
        d = torno('disco', [(0.0, -0.01), (0.3, -0.01), (0.3, 0.01), (0.0, 0.01)], M['azul'] if tipo == 'epi' else M['faixa_br'], seg=32)
        d.rotation_euler = (math.pi / 2, 0, 0); d.location = (0, -0.04, h - 0.1); d.parent = g
        if tipo == 'vel':
            a = torno('aro_vel', [(0.24, -0.012), (0.3, -0.012), (0.3, 0.012), (0.24, 0.012)], M['verm'], seg=32)
            a.rotation_euler = (math.pi / 2, 0, 0); a.location = (0, -0.045, h - 0.1); a.parent = g
    elif tipo == 'atencao':
        _extrudar_yz('placa_at', [(-0.32, h - 0.42), (0.32, h - 0.42), (0.0, h + 0.15)], -0.06, -0.04, M['amarelo'], g)
    else:
        _ccx((0.02, 0.55, 0.55), (0, -0.05, h - 0.1), M['verm'], rot=(math.pi / 8, 0, 0), nome='pare', pai=g)
    return g

def poste_iluminacao(loc, rot_z=0.0, h=9.0, M=None, duplo=False):
    M = M or mats_cen(); g = _grupo('poste', loc, rot_z)
    _ccx((0.5, 0.5, 0.4), (0, 0, 0.2), M['conc'], nome='base_poste', bevel=0.03, pai=g)
    o = torno('fuste', [(0.0, 0.4), (0.10, 0.4), (0.06, h), (0.0, h)], M['galv'], seg=16); o.parent = g
    for s in ((1,) if not duplo else (1, -1)):
        tubo([(0, 0, h - 0.4), (s * 0.6, 0, h + 0.05), (s * 1.4, 0, h + 0.15)], 0.04, M['galv'], nome='braco').parent = g
        _ccx((0.6, 0.28, 0.1), (s * 1.6, 0, h + 0.1), M['cen_preto'] if 'cen_preto' in M else M['preto'], nome='luminaria', bevel=0.02, pai=g)
        _ccx((0.5, 0.22, 0.01), (s * 1.6, 0, h + 0.045), M['luz'], nome='lente', pai=g)
    return g

def alambrado(pts, M=None, h=2.2):
    """Cerca de tela (alambrado) com mourões de concreto e três fios de arame no topo."""
    M = M or mats_cen()
    if 'cen_tela' not in bpy.data.materials:
        tm = bpy.data.materials.new('cen_tela'); tm.use_nodes = True; t = tm.node_tree; b = t.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = (0.6, 0.62, 0.63, 1); b.inputs['Metallic'].default_value = 0.8; b.inputs['Roughness'].default_value = 0.5
        tc = t.nodes.new('ShaderNodeTexCoord'); br = t.nodes.new('ShaderNodeTexBrick'); br.inputs['Scale'].default_value = 1.0
        mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (14, 14, 14); mp.inputs['Rotation'].default_value = (0.785, 0, 0)
        t.links.new(tc.outputs['UV'], mp.inputs['Vector']); t.links.new(mp.outputs['Vector'], br.inputs['Vector'])
        br.inputs['Mortar Size'].default_value = 0.08; br.offset = 0.0
        br.inputs['Color1'].default_value = (0, 0, 0, 1); br.inputs['Color2'].default_value = (0, 0, 0, 1); br.inputs['Mortar'].default_value = (1, 1, 1, 1)
        mx = t.nodes.new('ShaderNodeMixShader'); tr = t.nodes.new('ShaderNodeBsdfTransparent')
        out = t.nodes['Material Output']; t.links.new(br.outputs['Fac'], mx.inputs['Fac']); t.links.new(tr.outputs[0], mx.inputs[1]); t.links.new(b.outputs[0], mx.inputs[2])
        t.links.new(mx.outputs[0], out.inputs['Surface'])
        try: tm.blend_method = 'HASHED'
        except Exception: pass
    tela = bpy.data.materials['cen_tela']
    for (a, b2) in zip(pts[:-1], pts[1:]):
        a, b2 = Vector((a[0], a[1], 0)), Vector((b2[0], b2[1], 0)); d = b2 - a; L = d.length; n = max(1, int(L / 2.5))
        for i in range(n + 1):
            q = a + d * (i / n); _ccx((0.12, 0.12, h + 0.3), (q.x, q.y, (h + 0.3) / 2 - 0.15), M['conc'], nome='mourao')
        c = (a + b2) / 2
        bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.object; o.name = 'tela'
        o.scale = (L, h - 0.1, 1); o.rotation_euler = (math.pi / 2, 0, math.atan2(d.y, d.x)); o.location = (c.x, c.y, h / 2 + 0.05)
        bpy.ops.object.transform_apply(scale=True); o.data.materials.append(tela)
        for z in (h + 0.05, h + 0.15, h + 0.25): _ccl((a.x, a.y, z), (b2.x, b2.y, z), 0.006, M['galv'], v=4, nome='arame')

def sala_eletrica(loc, rot_z=0.0, M=None, L=9.0, W=3.4, H=3.2):
    """Sala elétrica/subestação pré-fabricada sobre base elevada, com escada, porta dupla, splits de ar-condicionado e entrada de cabos."""
    M = M or mats_cen(); g = _grupo('sala_eletrica', loc, rot_z)
    _ccx((L + 0.4, W + 0.4, 0.6), (0, 0, 0.3), M['conc'], nome='base_sala', bevel=0.02, pai=g)
    _ccx((L, W, H), (0, 0, 0.6 + H / 2), M['branco'], nome='casco_sala', bevel=0.03, pai=g)
    _ccx((L + 0.3, W + 0.3, 0.12), (0, 0, 0.6 + H + 0.06), M['galv'], nome='teto_sala', pai=g)
    for i in range(int(L / 0.6)):
        _ccx((0.04, 0.02, H - 0.2), (-L / 2 + 0.3 + i * 0.6, -W / 2 - 0.01, 0.6 + H / 2), M['branco'], nome='nervura_sala', pai=g)
    _ccx((1.6, 0.05, 2.2), (-L / 2 + 1.5, -W / 2 - 0.03, 0.6 + 1.1), M['azul'], nome='porta_sala', pai=g)
    for x in (L / 2 - 1.2, L / 2 - 2.6):
        _ccx((0.9, 0.35, 0.7), (x, -W / 2 - 0.25, 1.2), M['branco'], nome='condensadora', bevel=0.03, pai=g)
        _ccl((x, -W / 2 - 0.43, 1.2), (x, -W / 2 - 0.44, 1.2), 0.26, M['preto'], v=24, nome='grade_cond', pai=g)
    for k in range(4): _ccx((0.3, 1.2, 0.18), (-L / 2 + 0.5 + k * 0.35, -W / 2 - 0.6, 0.18 + k * 0.17), M['galv'], nome='degrau_sala', pai=g)
    _ccx((0.08, 0.6, 2.5), (L / 2 + 0.05, 0, 0.6 + H - 1.25), M['galv'], nome='eletrocalha_vert', pai=g)
    _ccx((0.5, 0.6, 0.4), (L / 2 - 0.5, -W / 2 - 0.25, 0.6 + H - 0.4), M['branco'], nome='placa_risco', pai=g)
    return g

def eletrocalha(p0, p1, M=None, larg=0.6, h=0.1):
    M = M or mats_cen(); p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; L = d.length
    ang = math.atan2(d.y, d.x); c = (p0 + p1) / 2
    g = _grupo('eletrocalha', (c.x, c.y, c.z), ang)
    for s in (-1, 1): _ccx((L, 0.01, h), (0, s * larg / 2, 0), M['galv'], nome='aba', pai=g)
    _ccx((L, larg, 0.005), (0, 0, -h / 2), M['galv'], nome='fundo', pai=g)
    random.seed(int(L * 10))
    for k in range(6):
        y = -larg / 2 + 0.06 + k * (larg - 0.12) / 5
        _ccl((-L / 2, y, -h / 2 + 0.03), (L / 2, y, -h / 2 + 0.03), random.uniform(0.015, 0.03), M['preto'], v=8, nome='cabo', pai=g)
    return g

# ---------------- chaminé com escada de gaiola, plataformas de descanso e topo ----------------
def chamine_equipada(base, R, H, M=None, M_fab=None, z0=0.0):
    """Acessórios sobre uma chaminé de raio R e topo H: escada marinheiro com gaiola, plataformas de descanso a cada ~9 m em mãos-francesas,
    plataforma de topo com guarda-corpo, para-raios e luz de balizamento."""
    M = M or mats_cen(); Mf = M_fab or _mats_fab(); x, y = base[0], base[1]
    ang = -math.pi / 2; ex = Vector((math.cos(ang), math.sin(ang), 0))
    trilho = lambda off: Vector((x, y, 0)) + ex * (R + 0.25) + Vector((-ex.y, ex.x, 0)) * off
    zs = [z0 + 9.0 * k for k in range(1, int((H - z0) / 9.0) + 1)]
    for off in (-0.22, 0.22):
        a = trilho(off); _ccl((a.x, a.y, z0 + 0.3), (a.x, a.y, H + 1.1), 0.022, Mf['am'], v=8, nome='banzo_esc')
    z = z0 + 0.5
    while z < H:
        a, b2 = trilho(-0.22), trilho(0.22); _ccl((a.x, a.y, z), (b2.x, b2.y, z), 0.013, Mf['am'], v=6, nome='degrau_esc'); z += 0.3
    # gaiola a partir de 2,5 m: arcos a cada 1 m + 5 barras verticais
    z = z0 + 2.5
    while z < H:
        c = trilho(0) + ex * 0.4
        arco = torno('arco_gaiola', [(0.34, -0.012), (0.37, -0.012), (0.37, 0.012), (0.34, 0.012)], Mf['am'], seg=24)
        arco.location = (c.x, c.y, z); arco.scale = (1, 1, 1); z += 1.0
    for k in range(5):
        t = math.radians(-60 + k * 30); c = trilho(0) + ex * 0.4
        q = c + Vector((math.cos(ang + t), math.sin(ang + t), 0)) * 0.355
        _ccl((q.x, q.y, z0 + 2.5), (q.x, q.y, H), 0.01, Mf['am'], v=6, nome='barra_gaiola')
    # plataformas de descanso (alternam o lado da escada) com mãos-francesas
    for i, zp in enumerate(zs[:-1]):
        s = 1 if i % 2 == 0 else -1
        c = trilho(s * 0.9) + ex * 0.55
        _ccx((1.1, 1.2, 0.05), (c.x, c.y, zp), mat_grade(), rot=(0, 0, ang + math.pi / 2), nome='plat_descanso')
        guarda_corpo([(c.x - 0.55, c.y + 0.6 * s, zp), (c.x + 0.55, c.y + 0.6 * s, zp)], Mf)
        for dx in (-0.45, 0.45):
            _ccl((c.x + dx, c.y - 0.6, zp - 0.9), (c.x + dx, c.y + 0.2, zp - 0.03), 0.03, Mf['es'], v=8, nome='mao_francesa_ch')
    # plataforma de topo circular com guarda-corpo e mãos-francesas radiais
    zt = H - 1.6
    an = torno('plat_topo', [(R, -0.03), (R + 1.3, -0.03), (R + 1.3, 0.03), (R, 0.03), (R, -0.03)], mat_grade(), seg=64); an.location = (x, y, zt)
    for k in range(20):
        a = 2 * math.pi * k / 20; u = Vector((math.cos(a), math.sin(a), 0))
        p0 = Vector((x, y, zt - 1.2)) + u * R; p1 = Vector((x, y, zt - 0.04)) + u * (R + 1.25)
        _ccl(p0, p1, 0.035, Mf['es'], v=8, nome='mao_francesa_topo')
        q = Vector((x, y, zt)) + u * (R + 1.25); _ccl(q, q + Vector((0, 0, 1.1)), 0.02, Mf['am'], v=6, nome='montante_topo')
    for zz in (0.55, 1.1):
        rg = torno('gc_topo', [(R + 1.23, zz - 0.02), (R + 1.27, zz - 0.02), (R + 1.27, zz + 0.02), (R + 1.23, zz + 0.02), (R + 1.23, zz - 0.02)], Mf['am'], seg=64)
        rg.location = (x, y, zt)
    for k in range(4):
        a = 2 * math.pi * k / 4 + 0.3; q = Vector((x + R * 0.9 * math.cos(a), y + R * 0.9 * math.sin(a), H))
        _ccl(q, q + Vector((0, 0, 2.0)), 0.012, M['galv'], v=6, nome='para_raios')
    _ccx((0.15, 0.15, 0.18), (x + R + 0.1, y, H - 0.4), M['verm'], nome='luz_balizamento')
    _ccx((0.15, 0.15, 0.18), (x - R - 0.1, y, H - 0.4), M['verm'], nome='luz_balizamento')

# ---------------- mina ----------------
def leira(pts, M=None, h=1.6, larg_base=4.0):
    """Leira de segurança (berma de material) ao longo de uma polilinha: seção trapezoidal com ruído."""
    M = M or mats_cen()
    for (a, b2) in zip(pts[:-1], pts[1:]):
        a, b2 = Vector(a), Vector(b2); d = b2 - a; L = d.length; ang = math.atan2(d.y, d.x); c = (a + b2) / 2
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=max(4, int(L * 1.5)), y_subdivisions=10, size=1)
        o = bpy.context.object; o.name = 'leira'; o.data.materials.append(M['terra'])
        o.scale = (L, larg_base, 1); bpy.ops.object.transform_apply(scale=True)
        random.seed(int(L * 31))
        for v in o.data.vertices:
            w = abs(v.co.y) / (larg_base / 2); v.co.z = h * max(0.0, 1 - w ** 1.6) * (1 + 0.12 * math.sin(v.co.x * 1.3 + random.random()))
        bpy.ops.object.shade_smooth()
        tx = bpy.data.textures.get('leira_tx') or bpy.data.textures.new('leira_tx', 'VORONOI'); tx.noise_scale = 0.4
        dm = o.modifiers.new('d', 'DISPLACE'); dm.texture = tx; dm.strength = 0.25
        o.rotation_euler = (math.atan2(d.z, math.hypot(d.x, d.y)) * 0, -math.atan2(d.z, math.hypot(d.x, d.y)), ang); o.location = (c.x, c.y, c.z)

def torre_iluminacao(loc, rot_z=0.0, M=None):
    """Torre de iluminação móvel (reboque com gerador e mastro telescópico com 4 refletores)."""
    M = M or mats_cen(); g = _grupo('torre_luz', loc, rot_z)
    _ccx((3.2, 1.5, 1.4), (0, 0, 1.15), M['amarelo'], nome='gerador', bevel=0.05, pai=g)
    for s in (-1, 1):
        p = torno('pneu', [(0.15, -0.1), (0.32, -0.1), (0.34, 0), (0.32, 0.1), (0.15, 0.1), (0.15, -0.1)], M['pneu'], seg=24)
        p.rotation_euler = (math.pi / 2, 0, 0); p.location = (-0.3, s * 0.85, 0.34); p.parent = g
    _ccl((1.6, 0, 0.45), (2.8, 0, 0.35), 0.04, M['preto'], v=8, nome='lanca_reboque', pai=g)
    for (dx, dy) in ((-1.6, -1.3), (1.6, -1.3), (-1.6, 1.3), (1.6, 1.3)):
        _ccl((0, 0, 0.6), (dx, dy, 0.05), 0.04, M['amarelo'], v=8, nome='estabilizador', pai=g)
    _ccl((-1.2, 0, 1.8), (-1.2, 0, 8.5), 0.09, M['galv'], v=12, nome='mastro', pai=g)
    for (dx, dz) in ((-0.35, 8.9), (0.35, 8.9), (-0.35, 8.4), (0.35, 8.4)):
        _ccx((0.45, 0.25, 0.4), (-1.2 + dx, -0.1, dz), M['preto'], nome='refletor', bevel=0.02, pai=g)
        _ccx((0.38, 0.01, 0.32), (-1.2 + dx, -0.23, dz), M['luz'], nome='lente', pai=g)
    return g
