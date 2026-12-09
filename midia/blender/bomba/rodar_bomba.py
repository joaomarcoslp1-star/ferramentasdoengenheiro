# Roda a cena da bomba em segundo plano (blender -b), sem travar a janela do Blender.
#   blender -b --python rodar_bomba.py -- teste          -> 3 quadros de teste (60, 330, 600)
#   blender -b --python rodar_bomba.py -- 0 269          -> renderiza a faixa de quadros 0..269 em anim/q_####.png
import sys, os
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
P = os.path.dirname(os.path.abspath(__file__))
g = dict(MOTOR='EEVEE', ESCALA=1.0, SPP=48, PASTA=P, ANIMAR=True, MODOS=[], __name__='__main__')
if args and args[0] == 'teste':
    g['QUADROS'] = [60, 330, 600]
elif len(args) >= 2:
    g['FAIXA'] = (int(args[0]), int(args[1]))
os.makedirs(os.path.join(P, 'anim'), exist_ok=True)
src = open(os.path.join(P, 'bomba_real.py'), encoding='utf-8').read()
exec(compile(src, 'bomba_real.py', 'exec'), g)
