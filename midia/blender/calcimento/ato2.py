# Ato 2 — Britagem. Planos: 'basculamento' (6 s) e 'correia' (8 s). 30 fps.
import os
DIR = globals().get('DIR', '/home/claude/ferramentasdoengenheiro/midia/blender/radar2')
CAL = globals().get('CAL', os.path.join(os.path.dirname(DIR), 'calcimento') if os.path.isdir(os.path.join(os.path.dirname(DIR), 'calcimento')) else os.path.join(DIR, 'calcimento'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
exec(open(os.path.join(DIR, 'pecas.py'), encoding='utf-8').read())
for f in ('caminhao.py', 'filtro.py', 'fabrica.py', 'anim.py', 'po.py', 'desgaste.py', 'cenario.py'): exec(open(os.path.join(CAL, f), encoding='utf-8').read())
SHOT = globals().get('SHOT', 'basculamento'); PASTA = globals().get('PASTA', '/home/claude/calcimento/r_' + SHOT)
QUADROS = globals().get('QUADROS', None); os.makedirs(PASTA, exist_ok=True)
M = _mats_fabrica()
ceu(18, 110, forca=0.6, expo=-4.0, sol_energia=5.0, sol_cor=(1.0, 0.80, 0.62))
solo = mat_solo_variado()
bpy.ops.mesh.primitive_plane_add(size=3000); bpy.context.object.data.materials.append(solo)

if SHOT == 'basculamento':
    N = 180; sc.frame_start, sc.frame_end = 0, N - 1
    britador_primario((0, 0, 0), M)
    correia((24.5, 0, 1.5), (80, 0, 16), M); cavaletes((24.5, 0, 1.5), (80, 0, 16), M)
    cam = caminhao('cam', (-9.0, 0, 7.0), math.pi, carga=1.0)
    Mc = _mats(False)
    for fq in range(N):
        t = fq / 30.0
        x = interp(t, [(0, -10.5), (1.6, -4.3)])
        bas = interp(t, [(1.9, 0.0), (4.6, 0.92)])
        pose_caminhao(cam, loc=(x, 0, 7.0), bascula=bas, giro=-(x + 10.5) / R_PNEU, f=fq)
        cg = bpy.data.objects[cam['carga']]; cg.location.x = interp(t, [(3.2, 0.0), (5.2, -7.5)]); cg.keyframe_insert('location', frame=fq, index=0)
        cg.hide_render = t > 5.1; cg.keyframe_insert('hide_render', frame=fq)
    # a carga desliza da caçamba para a moega
    pedras_caindo(lambda: (-0.2, 0.0, 9.8), (4.5, 0.0, 3.0), f0=95, n=140, dur=16, M=Mc)
    pedras_caindo(lambda: (-0.2, 0.0, 9.2), (5.5, 0.0, 2.5), f0=115, n=120, dur=16, seed=9, M=Mc)
    camera_anim([(0, (12.0, -24.0, 19.0), (0.0, 0.0, 7.0)), (N - 1, (14.0, -19.0, 17.0), (2.5, 0.0, 5.5))], lente=32)

elif SHOT == 'correia':
    N = 240; sc.frame_start, sc.frame_end = 0, N - 1
    L = 60.0; incl = math.radians(12)
    p1 = Vector((0, 0, 2.0)); p2 = p1 + Vector((L * math.cos(incl), 0, L * math.sin(incl)))
    correia(tuple(p1), tuple(p2), M, galeria=False); cavaletes(tuple(p1), tuple(p2), M, passo=12)
    # retira o material contínuo e usa pedras britadas que andam a 2,5 m/s
    for o in [o for o in bpy.data.objects if o.name.startswith('material_correia')]: bpy.data.objects.remove(o, do_unlink=True)
    rng = np.random.default_rng(5); n = 5000; v = 2.5
    s0 = rng.random(n) * L; yy = rng.normal(0, 0.16, n); hh = rng.random(n)
    lc = 1.2 * 0.38
    po = nuvem('brita', n, 0.075, M['br'], subdiv=1)
    t_dir = (p2 - p1).normalized(); nz = Vector((-math.sin(incl), 0, math.cos(incl)))
    esc = rng.uniform(0.5, 1.6, n)
    def h(scene, *a):
        t = scene.frame_current / 30.0
        s = (s0 + v * t) % L
        z_calha = 0.07 + np.clip(np.abs(yy) - lc / 2, 0, None) * math.tan(math.radians(35))
        z = z_calha + 0.07 + hh * 0.22 * np.clip(1 - np.abs(yy) / 0.45, 0, 1)
        P = np.array(p1)[None, :] + s[:, None] * np.array(t_dir)[None, :] + yy[:, None] * np.array([0, 1.0, 0])[None, :] + z[:, None] * np.array(nz)[None, :]
        atualizar(po, P, esc)
    bpy.app.handlers.frame_change_pre.append(h)
    a = lambda s, dy, dz: tuple(p1 + t_dir * s + Vector((0, dy, 0)) + nz * dz)
    camera_anim([(0, a(8, -3.2, 1.6), a(14, 0, 0.3)), (N - 1, a(22, -2.8, 1.4), a(28, 0, 0.3))], lente=30)
    sc.camera.data.dof.use_dof = True; sc.camera.data.dof.focus_distance = 5.0; sc.camera.data.dof.aperture_fstop = 2.8

C = mats_cen()
if SHOT == 'basculamento':
    piso_concreto(-16, -11, 0, 11, C, z=7.0)                       # pavimento da plataforma de basculamento
    leira([(-16, -10.5, 7.0), (-2, -10.5, 7.0)], C, h=1.0, larg_base=2.0); leira([(-16, 10.5, 7.0), (-2, 10.5, 7.0)], C, h=1.0, larg_base=2.0)
    _extrudar_perfil('rampa_acesso', [(-60, 0), (-16, 0), (-16, 7.0)], -7, 7, C['conc'], None)
    via((-120, -30), (60, -30), 8.0, C)
    poste_iluminacao((-6, -12, 7.0), math.pi / 2, M=C, duplo=True); poste_iluminacao((26, -12, 0), math.pi / 2, M=C)
    placa((-3.5, -9.5, 7.0), 0.0, 'pare', C); placa((-3.5, 9.5, 7.0), math.pi, 'atencao', C)
    picape((40, -24, 0), 0.2, 'branco', C, bandeira=True); sala_eletrica((32, 16, 0), math.pi / 2, C)
    barreira((10, -14, 0), 0.0, C, n=4)
else:
    piso_concreto(-5, -12, 70, 12, C)
    for x in (0, 20, 40): poste_iluminacao((x, -9, 0), math.pi / 2, M=C)
    eletrocalha((0, 2.4, 2.2), (55, 2.4, 13.6), C)
bases_de_colunas()
desgastar_tudo(); entorno()

def renderiza():
    if globals().get('VIDEO', False):
        r = sc.render
        try: r.image_settings.media_type = 'VIDEO'
        except Exception as e: print('media_type', e)
        r.image_settings.file_format = 'FFMPEG'
        try:
            r.ffmpeg.format = 'MPEG4'; r.ffmpeg.codec = 'H264'; r.ffmpeg.constant_rate_factor = 'HIGH'; r.ffmpeg.ffmpeg_preset = 'GOOD'
        except Exception as e: print('ffmpeg cfg', e)
        r.filepath = os.path.join(PASTA, SHOT + '_'); bpy.ops.render.render(animation=True); return
    fs = QUADROS if QUADROS is not None else range(sc.frame_start, sc.frame_end + 1)
    for fq in fs:
        sc.frame_set(fq); sc.render.image_settings.file_format = 'JPEG' if globals().get('JPG') else 'PNG'
        if globals().get('JPG'): sc.render.image_settings.quality = 95
        sc.render.filepath = os.path.join(PASTA, f'q{fq:04d}' + ('.jpg' if globals().get('JPG') else '.png')); bpy.ops.render.render(write_still=True)
        print('quadro', fq, round(time.time() - T0, 1), flush=True)
renderiza(); print('ok', time.time() - T0)
