# Ato 1 — Mina. Planos: 'abertura' (5 s), 'carga' (7 s), 'rampa' (9 s). 30 fps.
# Local: python3 -c "SHOT='carga'; QUADROS=[0,80]; exec(open('.../ato1.py').read())"
# PC: DIR=r'C:\...\blender-fde'; SHOT='carga'; MOTOR='EEVEE'; exec(open(DIR + r'\calcimento\ato1.py').read())  (sem QUADROS = anima tudo)
import os
DIR = globals().get('DIR', '/home/claude/ferramentasdoengenheiro/midia/blender/radar2')
CAL = globals().get('CAL', os.path.join(os.path.dirname(DIR), 'calcimento') if os.path.isdir(os.path.join(os.path.dirname(DIR), 'calcimento')) else os.path.join(DIR, 'calcimento'))
exec(open(os.path.join(DIR, 'comum.py'), encoding='utf-8').read())
exec(open(os.path.join(DIR, 'pecas.py'), encoding='utf-8').read())
for f in ('caminhao.py', 'carregadeira.py', 'mina.py', 'anim.py', 'desgaste.py', 'filtro.py', 'cenario.py'): exec(open(os.path.join(CAL, f), encoding='utf-8').read())
SHOT = globals().get('SHOT', 'carga'); PASTA = globals().get('PASTA', '/home/claude/calcimento/r_' + SHOT)
QUADROS = globals().get('QUADROS', None)
os.makedirs(PASTA, exist_ok=True)

sol = ceu(globals().get('SOL_EL', 9) if SHOT != 'rampa' else 14, 75 if SHOT != 'rampa' else 150, forca=0.55, expo=-2.2 if SHOT != 'rampa' else -3.1, sol_energia=5.5, sol_cor=(1.0, 0.70, 0.45))
Mm = dict(calc=mat_solo_variado('solo_mina', 'mina'), face=mat_face())
terreno_mina(Mm, passo=globals().get('PASSO', 0.5)); faces_rocha(Mm)
pilha_desmonte(Mm, -38, 0.0)
arvores_cerrado((-160, 240), (62, 80), 6 * H_BANC, n=90)
bpy.ops.mesh.primitive_cube_add(size=1, location=(-20, -20, 10)); v = bpy.context.object; v.scale = (300, 140, 20); v.name = 'nevoa'
vm = bpy.data.materials.new('nevoa'); vm.use_nodes = True; nt = vm.node_tree; nt.nodes.remove(nt.nodes['Principled BSDF'])
pv = nt.nodes.new('ShaderNodeVolumePrincipled'); pv.inputs['Density'].default_value = 0.0012; pv.inputs['Color'].default_value = (0.95, 0.85, 0.75, 1)
nt.links.new(pv.outputs['Volume'], nt.nodes['Material Output'].inputs['Volume']); v.data.materials.append(vm)
if MOTOR == 'CYCLES': sc.cycles.volume_bounces = 0; sc.cycles.volume_step_rate = 4
TY = -27.0

if SHOT == 'carga':
    N = 210; sc.frame_start, sc.frame_end = 0, N - 1
    cam = caminhao('cam', (-40.0, TY, 0), 0.0, carga=1.0)
    M = _mats(False)
    pa = carregadeira('pa', (-38.5, TY + 10.0, 0), -math.pi / 2, levante=1.0, inclina=0.25)
    for f in range(N):
        t = f / 30.0
        y = interp(t, [(0, TY + 11.3), (2.0, TY + 7.3), (4.6, TY + 7.3), (7.0, TY + 12.3)])
        lev = interp(t, [(0, 0.95), (2.0, 1.28), (4.6, 1.28), (6.5, 0.35)])
        inc = interp(t, [(0, 0.25), (2.0, 0.25), (3.2, -0.95), (3.9, -0.95), (4.6, 0.25)])
        art = interp(t, [(0, 0.06), (2.0, 0.0), (4.6, 0.0), (7.0, -0.10)])
        pa.location = (-38.5, y, 0)
        dist = (TY + 10.5) - y
        pose_pa(pa, lev, inc, art, giro=(y - (TY + 11.3)) / R_CARR)
        chave_pa(pa, f)
        pose_caminhao(cam, carga_dz=interp(t, [(0, -0.35), (2.5, -0.35), (3.6, 0.0)]), f=f)
    # blocos caindo da borda da caçamba (posição aproximada da borda no despejo)
    pedras_caindo(lambda: (-38.5, TY + 7.3 - 5.8, 6.3), (-40.0, TY, 4.6), f0=78, n=45, dur=13, M=M)
    camera_anim([(0, (-71.0, -36.0, 3.0), (-38.0, -20.5, 4.6)), (N - 1, (-66.0, -39.5, 3.6), (-38.5, -21.5, 4.4))], lente=35)

elif SHOT == 'rampa':
    N = 270; sc.frame_start, sc.frame_end = 0, N - 1
    cam = caminhao('cam', (20.0, -6.0, 2.0), 0.0, carga=1.0)
    v_ms = 12 / 3.6; pitch = -math.atan(0.10)
    for f in range(N):
        t = f / 30.0; x = 20.0 + v_ms * t
        pose_caminhao(cam, loc=(x, -6.0, 0.10 * x + 0.05), rot=(0, pitch, 0), giro=(x - 20.0) / R_PNEU, f=f)
    camera_anim([(0, (14.0, -27.0, 3.5), (22.0, -6.0, 4.2)), (N - 1, (48.0, -25.0, 6.8), (50.0, -6.0, 7.6))], lente=40)

elif SHOT == 'abertura':
    N = 150; sc.frame_start, sc.frame_end = 0, N - 1
    caminhao('cam', (-40.0, TY, 0), 0.0, carga=0.6)
    carregadeira('pa', (-38.5, TY + 7.3, 0), -math.pi / 2, levante=1.28, inclina=0.25)
    c2 = caminhao('cam2', (55.0, -6.0, 5.55), 0.0, carga=1.0); c2.rotation_euler = (0, -math.atan(0.1), 0)
    camera_anim([(0, (-150.0, -120.0, 70.0), (-30.0, 0.0, 8.0)), (N - 1, (-125.0, -105.0, 55.0), (-35.0, -5.0, 6.0))], lente=30)

C = mats_cen()
# leiras de segurança: borda externa da rampa e crista da 1ª bancada; leira no pé da praça de carga
leira([(0, -12.0, 0.2), (50, -12.0, 5.2), (100, -12.0, 10.2)], C)
leira([(-90, -1.0, 10.2), (-10, -1.0, 10.2)], C, h=1.3, larg_base=3.0)
torre_iluminacao((-55, -34, 0), 0.6, C); torre_iluminacao((-20, -45, 0), -0.4, C)
picape((-62, -42, 0), 0.3, 'branco', C, bandeira=True)
caminhao_pipa((-10, -40, 0), 0.0, C)
placa((-3, -14.5, 0), math.pi, 'vel', C); placa((2, -14.5, 0), math.pi, 'atencao', C)
for k in range(5): cone((-48 + k * 1.5, -40.0), C)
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
renderiza()
print('ok', time.time() - T0)
