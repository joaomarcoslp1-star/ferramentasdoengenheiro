# Render no PC (GPU): um plano por execução do Blender, em segundo plano.
#   blender -b -P render_pc.py -- <plano> [EEVEE|CYCLES] [escala] [spp]
# Saída: <blender-fde>\calcimento\saida\<plano>\<plano>_0000-NNNN.mp4
import sys, os, bpy
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
PLANO = args[0] if args else 'carga'
AQUI = os.path.dirname(os.path.abspath(__file__))
g = dict(DIR=os.path.dirname(AQUI), CAL=AQUI, SHOT=PLANO, VIDEO=True,
         MOTOR=args[1] if len(args) > 1 else 'EEVEE', ESCALA=float(args[2]) if len(args) > 2 else 1.0,
         SPP=int(args[3]) if len(args) > 3 else 64, DISPOSITIVO='GPU', PASTA=os.path.join(AQUI, 'saida', PLANO))
ATO = {'abertura': 'ato1.py', 'carga': 'ato1.py', 'rampa': 'ato1.py', 'basculamento': 'ato2.py', 'correia': 'ato2.py',
       'visao': 'ato3.py', 'transferencia': 'ato3.py', 'duto': 'ato3.py', 'filtro': 'ato3.py', 'ventilador': 'ato3.py', 'final': 'ato3.py'}[PLANO]
if g['MOTOR'] == 'CYCLES':
    try:
        pr = bpy.context.preferences.addons['cycles'].preferences
        for tipo in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI', 'METAL'):
            try: pr.compute_device_type = tipo; pr.get_devices(); break
            except Exception: pass
        for d in pr.devices: d.use = True
    except Exception as e: print('gpu', e)
exec(open(os.path.join(AQUI, ATO), encoding='utf-8').read(), g)
print('FIM', PLANO)
