# Gera preview.html (corpo da página no formato dos exercícios) sem tocar no site.
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__)); EXD = os.path.join(D, '..', '..', 'exer')
sys.path.insert(0, EXD); sys.path.insert(0, D)
src = open(os.path.join(EXD, 'gen_ex.py')).read().split('\nfor e in EX:')[0]
g = {'__file__': os.path.join(EXD, 'gen_ex.py')}; exec(src, g)
from fig_oleo import oleo
g['FIGS']['oleo'] = oleo
g['TOOLN']['/simulados/questoes-de-mecanica-dos-fluidos/'] = 'lista de questões de Mecânica dos Fluidos'
e = json.load(open(os.path.join(D, 'exercicio.json')))
body = g['post'](e)
open(os.path.join(D, 'preview.html'), 'w').write(f'<!doctype html><meta charset=utf-8><title>{e["seo_titulo"]}</title><body style="margin:20px"><h1 style="font-family:system-ui;max-width:860px;margin:0 auto 10px">{e["seo_titulo"]}</h1>{body}</body>')
print('ok')
