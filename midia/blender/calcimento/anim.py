# Utilidades de animação: pose por quadro com keyframes (funciona em Cycles e EEVEE, local ou no PC).
def chave(obj, prop, f, idx=-1):
    obj.keyframe_insert(data_path=prop, frame=f, index=idx)

def suave(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)

def interp(t, pontos):
    """pontos: [(t0, v0), (t1, v1), ...] com suavização entre eles."""
    if t <= pontos[0][0]: return pontos[0][1]
    for (ta, va), (tb, vb) in zip(pontos[:-1], pontos[1:]):
        if ta <= t <= tb:
            u = suave((t - ta) / (tb - ta))
            if isinstance(va, (tuple, list)): return tuple(a + (b - a) * u for a, b in zip(va, vb))
            return va + (vb - va) * u
    return pontos[-1][1]

def pose_caminhao(raiz, loc=None, rot=None, bascula=None, giro=None, carga_dz=None, f=None):
    O = bpy.data.objects
    if loc is not None: raiz.location = loc; chave(raiz, 'location', f)
    if rot is not None: raiz.rotation_euler = rot; chave(raiz, 'rotation_euler', f)
    if bascula is not None:
        p = O[raiz['pino']]; p.rotation_euler = (0, -bascula, 0); chave(p, 'rotation_euler', f)
    if giro is not None:
        for n in raiz['rodas']: O[n].rotation_euler[1] = giro; chave(O[n], 'rotation_euler', f, 1)
    if carga_dz is not None and raiz['carga']:
        c = O[raiz['carga']]; c.location.z = carga_dz; chave(c, 'location', f, 2)

def chave_pa(raiz, f):
    O = bpy.data.objects
    for k in ('piv', 'cac', 'alav', 'fr'): chave(O[raiz[k]], 'rotation_euler', f)
    for n in raiz['rodas']: chave(O[n], 'rotation_euler', f, 1)
    chave(raiz, 'location', f); chave(raiz, 'rotation_euler', f)

def camera_anim(chaves, lente=35):
    """chaves: [(f, loc, alvo)]; cria câmera com keyframes de posição e orientação."""
    cd = bpy.data.cameras.new('cam_anim'); cd.lens = lente; cd.clip_end = 6000; cd.clip_start = 0.1
    c = bpy.data.objects.new('cam_anim', cd); link(c); sc.camera = c
    for (f, loc, alvo) in chaves:
        c.location = loc; c.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        chave(c, 'location', f); chave(c, 'rotation_euler', f)
    return c

def pedras_caindo(origem_fn, destino, f0, n=40, dur=14, seed=3, M=None):
    """Blocos que saem da borda da caçamba e caem na carroceria (balística simples)."""
    random.seed(seed)
    base = bpy.data.meshes.new('pedra')
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0); bm.to_mesh(base); bm.free()
    base.materials.append(M['ca'])
    for i in range(n):
        o = bpy.data.objects.new('pedra', base); link(o)
        s = random.uniform(0.15, 0.45); o.scale = (s, s * 0.8, s * 0.7)
        fi = f0 + random.randint(0, 10)
        p0 = Vector(origem_fn()) + Vector((random.uniform(-0.3, 0.3), random.uniform(-2.2, 2.2), 0))
        p1 = Vector(destino) + Vector((random.uniform(-2.5, 2.5), random.uniform(-2.0, 2.0), random.uniform(-0.3, 0.4)))
        o.hide_render = True; o.keyframe_insert('hide_render', frame=fi - 1)
        o.hide_render = False; o.keyframe_insert('hide_render', frame=fi)
        for k in range(dur + 1):
            u = k / dur
            q = p0.lerp(p1, u); q.z = p0.z + (p1.z - p0.z) * u * u   # queda acelerada
            o.location = q; o.keyframe_insert('location', frame=fi + k)
            o.rotation_euler = (u * 4 + i, u * 3, u * 2); o.keyframe_insert('rotation_euler', frame=fi + k)
        o.hide_render = True; o.keyframe_insert('hide_render', frame=fi + dur + 1)
