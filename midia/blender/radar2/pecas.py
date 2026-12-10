# Peças mecânicas com geometria de verdade (medidas em mm): sólidos de revolução e roscas ISO pelo perfil básico.
# Uso: exec depois do comum.py.
import bmesh

def _obj(nome, bm, m, suave_ang=30):
    me = bpy.data.meshes.new(nome); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nome, me); link(o); o.data.materials.append(m)
    bpy.context.view_layer.objects.active = o
    for x in sc.objects: x.select_set(False)
    o.select_set(True)
    try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(suave_ang))
    except Exception:
        for p in me.polygons: p.use_smooth = True
    return o

def torno(nome, perfil, m, seg=160, suave_ang=30):
    """Sólido de revolução em torno de Z. perfil: lista (r, z) do contorno, de um ponto no eixo (r=0) até outro no eixo,
    ou contorno fechado sem tocar o eixo (anel); nesse caso repetir o primeiro ponto no fim."""
    bm = bmesh.new(); aneis = []
    for (r, z) in perfil:
        if r <= 1e-9:
            aneis.append([bm.verts.new((0, 0, z))] * seg)
        else:
            aneis.append([bm.verts.new((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), z)) for k in range(seg)])
    for a, b in zip(aneis[:-1], aneis[1:]):
        for k in range(seg):
            k2 = (k + 1) % seg
            vs = [a[k], a[k2], b[k2], b[k]]
            uniq = []
            for v in vs:
                if v not in uniq: uniq.append(v)
            if len(uniq) >= 3:
                try: bm.faces.new(uniq)
                except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return _obj(nome, bm, m, suave_ang)

def rosca(nome, d, P, z0, z1, m, interna=False, seg=96, chanfro=True, ponta=1.0, faixas=None, meia=False):
    """Superfície helicoidal da rosca métrica ISO (perfil básico, 60°) entre z0 e z1, eixo Z.
    Externa: crista em d/2, fundo em d3/2. Interna: mesma hélice (é a superfície que casa), normais para dentro."""
    H = 0.866025 * P
    rM = d / 2                                                            # crista do parafuso / fundo da porca
    rm = d / 2 - (17 / 24) * H if not interna else d / 2 - (5 / 8) * H   # fundo do parafuso (d3) ou crista da porca (D1)
    h = rM - rm; dz = h * math.tan(math.radians(30))
    fc = P / 8 if not interna else P / 4      # crista estreita no parafuso, larga na porca
    fr = P - fc - 2 * dz
    perf = [(rm, 0.0), (rm, fr), (rM, fr + dz), (rM, fr + dz + fc), (rm, P)]
    voltas = (z1 - z0) / P + 1
    n = int(voltas * seg)
    bm = bmesh.new(); linhas = []
    for k in range(n + 1):
        th = 2 * math.pi * k / seg; off = P * k / seg - P
        lin = []
        for (r, zp) in perf:
            z = z0 + zp + off
            z = min(max(z, z0), z1)
            if chanfro:
                if not interna:
                    r = min(r, rm + (z - z0) * ponta)  # chanfro na ponta (z0); ponta < 1 = entrada cônica de macho
                else:
                    r = max(r, rM - (z - z0) * 1.0, rM - (z1 - z) * 1.0)  # escareado nas duas faces
            lin.append(bm.verts.new((r * math.cos(th), r * math.sin(th), z)))
        linhas.append(lin)
    for k, (a, b) in enumerate(zip(linhas[:-1], linhas[1:])):
        th = (2 * math.pi * (k + 0.5) / seg) % (2 * math.pi)
        if meia and math.sin(th) > 0: continue
        if faixas and any(abs((th - c + math.pi) % (2 * math.pi) - math.pi) < w for c, w in faixas): continue
        for i in range(len(perf) - 1):
            try: bm.faces.new([a[i], a[i + 1], b[i + 1], b[i]])
            except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    if interna: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return _obj(nome, bm, m, suave_ang=35), rm, rM

def diferenca(alvo, cortador, esconder=True):
    bo = alvo.modifiers.new('dif', 'BOOLEAN'); bo.object = cortador; bo.operation = 'DIFFERENCE'
    try: bo.solver = 'EXACT'
    except Exception: pass
    if esconder: cortador.hide_render = True; cortador.hide_viewport = True
    return bo

def arco(cx, cz, R, a0, a1, n=10):
    return [(cx + R * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + R * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def perfil_corte(d, P, z0, z1, th, interna=True, n=400):
    """Contorno (r, z) da rosca no plano de ângulo th, para tampar o corte de uma peça cortada ao meio."""
    H = 0.866025 * P; rM = d / 2; rm = d / 2 - (5 / 8) * H if interna else d / 2 - (17 / 24) * H
    h = rM - rm; dz = h * math.tan(math.radians(30)); fc = P / 4 if interna else P / 8; fr = P - fc - 2 * dz
    def r_de(z):
        u = (z - z0 - P * th / (2 * math.pi)) % P
        if u < fr: r = rm
        elif u < fr + dz: r = rm + (u - fr) / dz * h
        elif u < fr + dz + fc: r = rM
        else: r = rM - (u - fr - dz - fc) / dz * h
        if interna: r = max(r, rM - (z - z0), rM - (z1 - z))
        return r
    return [(r_de(z0 + (z1 - z0) * i / n), z0 + (z1 - z0) * i / n) for i in range(n + 1)], rM
