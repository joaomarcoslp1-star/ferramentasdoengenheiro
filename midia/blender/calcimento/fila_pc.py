# Fila de render no PC: roda os planos um depois do outro, cada um num Blender em segundo plano, e registra o andamento.
# No console do Blender:  import subprocess, sys; subprocess.Popen([bpy.app.binary_path, '-b', '--python', P2 + r'\calcimento\fila_pc.py', '--', 'ventilador', 'carga', ...])
import sys, os, subprocess, time, bpy
AQUI = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
PLANOS = args or ['abertura', 'carga', 'rampa', 'basculamento', 'correia', 'visao', 'transferencia', 'duto', 'filtro', 'ventilador', 'final']
LOG = os.path.join(AQUI, 'saida', 'fila_log.txt'); os.makedirs(os.path.dirname(LOG), exist_ok=True)
def log(msg):
    with open(LOG, 'a', encoding='utf-8') as f: f.write(time.strftime('%H:%M:%S ') + msg + '\n')
log('início: ' + ' '.join(PLANOS))
for p in PLANOS:
    t0 = time.time(); log('plano ' + p)
    with open(os.path.join(AQUI, 'saida', p + '_log.txt'), 'w', encoding='utf-8') as lf:
        r = subprocess.run([bpy.app.binary_path, '-b', '--python', os.path.join(AQUI, 'render_pc.py'), '--', p, 'EEVEE', '1.0', '48'],
                           stdout=lf, stderr=subprocess.STDOUT)
    log(f'fim {p}: código {r.returncode}, {time.time() - t0:.0f} s')
log('fila concluída')
