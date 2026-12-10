# Cava de calcário em bancadas (metros). Piso da bancada de trabalho em z=0, frente de lavra em u=y=0 (parede cresce em +Y).
# Bancadas: altura 10 m, face ~75° (2,7 m na horizontal), berma 8 m. Rampa de 10 % encostada na 1ª face, de x=0 a x=100.
import numpy as np

H_BANC, FACE, BERMA = 10.0, 2.7, 8.0

def _bancadas(u, x):
    z = np.zeros_like(u)
    passo = FACE + BERMA
    for k in range(6):
        u0 = k * passo
        t = np.clip((u - u0) / FACE, 0, 1)
        t = t * t * (3 - 2 * t) * 0.35 + t * 0.65            # face quase plana com crista e pé levemente arredondados
        z += H_BANC * t
    return z

def _ruido(x, y, esc, seed):
    rng = np.random.default_rng(seed)
    fx, fy, ph = rng.uniform(0.5, 1.5, 6), rng.uniform(0.5, 1.5, 6), rng.uniform(0, 6.28, 6)
    r = np.zeros_like(x)
    for i in range(6):
        f = (i + 1) ** 1.3 / esc
        r += np.sin(x * f * fx[i] + ph[i]) * np.cos(y * f * fy[i] + ph[i] * 0.7) / (i + 1) ** 1.2
    return r

CAVA = dict(cx=0.0, cy=-40.0, hx=125.0, hy=40.0, r=32.0)     # fundo da cava (retângulo arredondado); parede norte em y=0

def dist_cava(X, Y):
    c = CAVA; qx = np.abs(X - c['cx']) - (c['hx'] - c['r']); qy = np.abs(Y - c['cy']) - (c['hy'] - c['r'])
    return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - c['r']

def terreno_mina(M, x0=-270, x1=270, y0=-230, y1=150, passo=0.6):
    xs = np.arange(x0, x1 + 1e-6, passo); ys = np.arange(y0, y1 + 1e-6, passo)
    X, Y = np.meshgrid(xs, ys, indexing='xy')
    U = dist_cava(X, Y)
    Z = _bancadas(U + 0.6 * _ruido(X, Y, 25, 1), X)
    # rampa de 10 %: faixa de 12 m em frente à 1ª face
    rampa = np.clip(0.10 * X, 0, H_BANC)
    na_faixa = (Y >= -12.5) & (Y < 0.2)
    talude = rampa - (-12.5 - Y) * 1.3                          # talude externo da rampa (~52°)
    Zr = np.where(na_faixa, rampa, np.where(Y < -12.5, talude, -1e9))
    Z = np.maximum(Z, Zr)
    Z = np.where((X > 100) & (Y > -12.5) & (Y < 0.2), np.maximum(Z, H_BANC), Z)
    # irregularidade: faces mais rugosas, pisos quase lisos
    face = np.abs(np.gradient(Z, passo, axis=0)) > 1.0
    Z = Z + np.where(face, 0.18 * _ruido(X * 1.7, Y * 1.7, 5, 2), 0.04 * _ruido(X, Y, 3, 3))
    nx, ny = len(xs), len(ys)
    me = bpy.data.meshes.new('mina')
    verts = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1).astype(np.float32)
    ii = np.arange(nx * ny).reshape(ny, nx)
    q = np.stack([ii[:-1, :-1].ravel(), ii[:-1, 1:].ravel(), ii[1:, 1:].ravel(), ii[1:, :-1].ravel()], 1)
    me.vertices.add(len(verts)); me.vertices.foreach_set('co', verts.ravel())
    me.loops.add(q.size); me.loops.foreach_set('vertex_index', q.ravel().astype(np.int32))
    me.polygons.add(len(q)); me.polygons.foreach_set('loop_start', np.arange(0, q.size, 4, dtype=np.int32))
    me.polygons.foreach_set('loop_total', np.full(len(q), 4, dtype=np.int32))
    me.update(calc_edges=True); me.validate()
    me.shade_smooth()
    o = bpy.data.objects.new('mina', me); link(o); o.data.materials.append(M['calc'])
    return o

def z_mina(x, y):
    """Altura do terreno (sem ruído) para posicionar máquinas."""
    xa, ya = np.array([float(x)]), np.array([float(y)])
    z = float(_bancadas(dist_cava(xa, ya), xa)[0])
    if -12.5 <= y < 0.2: z = max(z, min(max(0.1 * x, 0), H_BANC))
    return z

def mat_calcario():
    m = bpy.data.materials.new('calcario'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.92
    geo = t.nodes.new('ShaderNodeNewGeometry'); sep = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(geo.outputs['Position'], sep.inputs[0])
    # estratos horizontais (camadas de calcário) + variação
    nz = t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 0.15; nz.inputs['Detail'].default_value = 6
    t.links.new(geo.outputs['Position'], nz.inputs['Vector'])
    ad = t.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 2.0
    t.links.new(nz.outputs['Fac'], ad.inputs[0]); t.links.new(sep.outputs['Z'], ad.inputs[2])
    wv = t.nodes.new('ShaderNodeMath'); wv.operation = 'SINE'
    mul = t.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = 2.3
    t.links.new(ad.outputs[0], mul.inputs[0]); t.links.new(mul.outputs[0], wv.inputs[0])
    rp = t.nodes.new('ShaderNodeValToRGB'); el = rp.color_ramp.elements
    el[0].position = 0.0; el[0].color = (0.30, 0.30, 0.29, 1); el[1].position = 1.0; el[1].color = (0.45, 0.44, 0.42, 1)
    mr = t.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -1; t.links.new(wv.outputs[0], mr.inputs['Value'])
    t.links.new(mr.outputs['Result'], rp.inputs['Fac'])
    # piso empoeirado (normal para cima) mais claro e quente
    sepn = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(geo.outputs['Normal'], sepn.inputs[0])
    mrn = t.nodes.new('ShaderNodeMapRange'); mrn.inputs['From Min'].default_value = 0.75; mrn.inputs['From Max'].default_value = 0.95
    t.links.new(sepn.outputs['Z'], mrn.inputs['Value'])
    mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['B'].default_value = (0.50, 0.47, 0.42, 1)
    t.links.new(rp.outputs['Color'], mx.inputs['A']); t.links.new(mrn.outputs['Result'], mx.inputs['Factor'])
    t.links.new(mx.outputs['Result'], b.inputs['Base Color'])
    n2 = t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 2.5; n2.inputs['Detail'].default_value = 12
    t.links.new(geo.outputs['Position'], n2.inputs['Vector'])
    bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.5
    t.links.new(n2.outputs['Fac'], bu.inputs['Height']); t.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    return m

def pilha_desmonte(M, cx, cy, larg=30.0, prof=14.0, alt=6.5, n_blocos=160, seed=7):
    """Pilha de rocha desmontada encostada na face (cy = pé da face). Monte + blocos."""
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=120, y_subdivisions=60, size=1)
    g = bpy.context.object; g.name = 'pilha'; g.data.materials.append(M['calc'])
    g.scale = (larg, prof, 1); bpy.ops.object.transform_apply(scale=True)
    for v in g.data.vertices:
        u = v.co.x / (larg / 2); w = (v.co.y + prof / 2) / prof        # w: 0 na frente, 1 encostado na face
        perfil = min(1.0, w * 1.6) ** 1.1
        lat = max(0.0, 1 - abs(u) ** 2.5)
        v.co.z = alt * perfil * lat
    g.location = (cx, cy - prof / 2 + 0.5, 0)
    tx = bpy.data.textures.new('bl', 'VORONOI'); tx.noise_scale = 0.9
    d = g.modifiers.new('d', 'DISPLACE'); d.texture = tx; d.strength = 0.8; d.mid_level = 0.5
    bpy.ops.object.shade_smooth()
    random.seed(seed)
    # blocos angulosos: icosfera deformada por planos de fratura (cada variante diferente)
    bases = []
    for vi in range(8):
        base = bpy.data.meshes.new('bloco')
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
        rnd = random.Random(seed * 31 + vi)
        planos = [(Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))).normalized(), rnd.uniform(0.45, 0.8)) for _ in range(7)]
        for v in bm.verts:
            p = v.co.copy()
            for (n, d) in planos:
                e = p.dot(n) - d
                if e > 0: p -= n * e
            v.co = p * (1 + 0.03 * rnd.uniform(-1, 1))
        bm.to_mesh(base); bm.free(); base.materials.append(M['calc']); bases.append(base)
    for i in range(n_blocos):
        o = bpy.data.objects.new('bloco', bases[i % 8]); link(o)
        u = random.uniform(-1, 1); w = random.random() ** 0.7
        x = cx + u * larg * 0.5; y = cy - prof + w * prof
        zt = alt * min(1.0, w * 1.6) ** 1.1 * max(0.0, 1 - abs(u) ** 2.5)
        s = random.uniform(0.25, 0.9)
        o.location = (x, y, zt + s * 0.2); o.scale = (s * random.uniform(0.8, 1.4), s * random.uniform(0.7, 1.2), s * random.uniform(0.5, 0.9))
        o.rotation_euler = (random.random() * 3, random.random() * 3, random.random() * 3)
    return g

def arvores_cerrado(xs, ys, z, n=120, seed=11):
    random.seed(seed)
    tronco = mat('tronco', (0.18, 0.12, 0.08), 0.9, 0); folha = mat('folha', (0.16, 0.22, 0.08), 0.8, 0, ruido=4, bump=0.3)
    me_c = bpy.data.meshes.new('copa'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0); bm.to_mesh(me_c); bm.free()
    me_c.materials.append(folha)
    for i in range(n):
        x = random.uniform(*xs); y = random.uniform(*ys); h = random.uniform(3, 7)
        t = cil((x, y, z), (x, y, z + h * 0.6), 0.15, tronco, v=6)
        for j in range(random.randint(1, 3)):
            c = bpy.data.objects.new('copa', me_c); link(c)
            r = random.uniform(1.2, 2.6)
            c.location = (x + random.uniform(-1, 1), y + random.uniform(-1, 1), z + h * 0.6 + r * 0.4)
            c.scale = (r, r * random.uniform(0.8, 1.2), r * 0.55)

def _hash2(a, b, s=0):
    h = (a * 374761393 + b * 668265263 + s * 2147483647) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return (h & 0xFFFF) / 65535.0

def contorno_cava(d, passo):
    """Pontos e normais (para fora) do contorno da cava afastado d do fundo, amostrados a cada 'passo' m (sentido anti-horário a partir do canto NO)."""
    c = CAVA; a, b, R = c['hx'] - c['r'], c['hy'] - c['r'], c['r'] + d
    segs = []   # (tipo, dados)
    segs.append(('reta', (-a, b + R), (a, b + R), (0, 1)))
    segs.append(('arco', (a, b), 90, 0))
    segs.append(('reta', (a + R, b), (a + R, -b), (1, 0)))
    segs.append(('arco', (a, -b), 0, -90))
    segs.append(('reta', (a, -b - R), (-a, -b - R), (0, -1)))
    segs.append(('arco', (-a, -b), -90, -180))
    segs.append(('reta', (-a - R, -b), (-a - R, b), (-1, 0)))
    segs.append(('arco', (-a, b), 180, 90))
    P, N = [], []
    for sg in segs:
        if sg[0] == 'reta':
            p0, p1, n = np.array(sg[1]), np.array(sg[2]), np.array(sg[3], float); L = np.linalg.norm(p1 - p0); k = max(1, int(L / passo))
            for i in range(k): P.append(p0 + (p1 - p0) * i / k); N.append(n)
        else:
            cc, t0, t1 = np.array(sg[1]), math.radians(sg[2]), math.radians(sg[3]); L = abs(t1 - t0) * R; k = max(1, int(L / passo))
            for i in range(k):
                t = t0 + (t1 - t0) * i / k; n = np.array([math.cos(t), math.sin(t)]); P.append(cc + R * n); N.append(n)
    P = np.array(P) + np.array([c['cx'], c['cy']]); N = np.array(N)
    P = np.vstack([P, P[:1]]); N = np.vstack([N, N[:1]])     # fecha o anel
    return P, N

def faces_rocha(M, nb=6, dx=0.3, dz=0.2, seed=5):
    """Faces de rocha das bancadas ao longo de todo o contorno da cava: acamamento (camadas de espessura variável),
    juntas inclinadas e blocos salientes; a malha segue o contorno arredondado."""
    passo_b = FACE + BERMA
    rng = np.random.default_rng(seed)
    objs = []
    for k in range(nb):
        u0 = k * passo_b; zb = k * H_BANC
        zs = [-0.4]
        while zs[-1] < H_BANC + 0.4: zs.append(zs[-1] + (rng.uniform(0.35, 1.0) if rng.random() < 0.7 else rng.uniform(1.4, 2.4)))
        zs = np.array(zs); rec_cam = rng.uniform(0.0, 0.35, len(zs))
        P, Nn = contorno_cava(u0, dx)
        sarc = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
        zz = np.arange(-0.3, H_BANC + 0.35, dz)
        S, Z = np.meshgrid(sarc, zz, indexing='xy')
        X = S                                                     # coordenada ao longo da face
        cam = np.searchsorted(zs, Z) - 1
        desl = rng.uniform(0, 3, len(zs)); esp = rng.uniform(1.5, 4.5, len(zs)); incj = rng.uniform(-0.35, 0.35, len(zs))
        Xj = X + desl[cam] + incj[cam] * (Z - zs[cam]) + 0.4 * np.sin(Z * 1.3 + X * 0.05)
        jc = np.floor(Xj / esp[cam]).astype(np.int64)
        hv = np.vectorize(_hash2)(jc, cam.astype(np.int64), k + seed)
        hv2 = np.vectorize(_hash2)(jc, cam.astype(np.int64), k + seed + 99)
        fx = (Xj / esp[cam]) % 1.0
        prot = 0.55 * hv + rec_cam[cam] + 0.25 * (hv2 - 0.5) * (fx - 0.5)
        prot += 0.6 * (_ruido(X, Z, 9, 40 + k) + 1) * 0.5
        zl = (Z - zs[cam]) / (zs[cam + 1] - zs[cam])
        borda = np.minimum(np.minimum(fx, 1 - fx) * esp[cam], np.minimum(zl, 1 - zl) * (zs[cam + 1] - zs[cam]))
        prot = prot - np.clip(0.12 - borda, 0, 0.12) * 1.5
        prot += 0.04 * np.sin(X * 3.1 + Z * 1.7) * np.cos(Z * 4.3 - X * 0.7)
        off = FACE * np.clip(Z / H_BANC, 0, 1) - 0.25 - np.clip(prot, 0, None)     # afastamento ao longo da normal (para fora = parede)
        PX = P[None, :, 0] + Nn[None, :, 0] * off; PY = P[None, :, 1] + Nn[None, :, 1] * off
        verts = np.stack([PX.ravel(), PY.ravel(), (Z + zb).ravel()], 1).astype(np.float32)
        nz_, nx_ = Z.shape
        ii = np.arange(nx_ * nz_).reshape(nz_, nx_)
        q = np.stack([ii[:-1, :-1].ravel(), ii[1:, :-1].ravel(), ii[1:, 1:].ravel(), ii[:-1, 1:].ravel()], 1)
        me = bpy.data.meshes.new(f'face{k}')
        me.vertices.add(len(verts)); me.vertices.foreach_set('co', verts.ravel())
        me.loops.add(q.size); me.loops.foreach_set('vertex_index', q.ravel().astype(np.int32))
        me.polygons.add(len(q)); me.polygons.foreach_set('loop_start', np.arange(0, q.size, 4, dtype=np.int32))
        me.polygons.foreach_set('loop_total', np.full(len(q), 4, dtype=np.int32))
        me.update(calc_edges=True)
        o = bpy.data.objects.new(f'face{k}', me); link(o); o.data.materials.append(M['face'])
        objs.append(o)
    return objs

def mat_face():
    m = bpy.data.materials.new('face_calc'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = 0.9
    geo = t.nodes.new('ShaderNodeNewGeometry')
    vo = t.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 0.9
    t.links.new(geo.outputs['Position'], vo.inputs['Vector'])
    rp = t.nodes.new('ShaderNodeValToRGB'); el = rp.color_ramp.elements
    el[0].color = (0.30, 0.30, 0.30, 1); el[1].color = (0.52, 0.51, 0.49, 1)
    t.links.new(vo.outputs['Distance'], rp.inputs['Fac'])
    # topo dos blocos (normal para cima) recebe pó claro
    sepn = t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(geo.outputs['Normal'], sepn.inputs[0])
    mrn = t.nodes.new('ShaderNodeMapRange'); mrn.inputs['From Min'].default_value = 0.55; mrn.inputs['From Max'].default_value = 0.9
    t.links.new(sepn.outputs['Z'], mrn.inputs['Value'])
    mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['B'].default_value = (0.60, 0.56, 0.50, 1)
    t.links.new(rp.outputs['Color'], mx.inputs['A']); t.links.new(mrn.outputs['Result'], mx.inputs['Factor'])
    t.links.new(mx.outputs['Result'], b.inputs['Base Color'])
    n2 = t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 6; n2.inputs['Detail'].default_value = 12
    t.links.new(geo.outputs['Position'], n2.inputs['Vector'])
    bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.35
    t.links.new(n2.outputs['Fac'], bu.inputs['Height']); t.links.new(bu.outputs['Normal'], b.inputs['Normal'])
    return m
