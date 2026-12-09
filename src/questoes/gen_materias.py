# -*- coding: utf-8 -*-
import sys, io, contextlib
with contextlib.redirect_stderr(io.StringIO()):
    import build
from build import Q, page
from materias import MATERIAS, res_slug, VIDEOS
try:
    from materias import AULAS
except ImportError:
    AULAS = {}
import datetime as _dt
OUT = "/home/claude/site_src/posts"
import os; os.makedirs(OUT, exist_ok=True)
FULL = "/simulados/engenharia-mecanica-petrobras/"
meta = []
def aula_html(mat):
    a = AULAS.get(mat)
    if not a or _dt.datetime.now(_dt.timezone.utc) < _dt.datetime.fromisoformat(a["quando"]):
        return ""
    return (f'<h2 id="aula">{a["titulo"]}</h2><p>{a["resumo"]} Aula grátis em vídeo ({a["dur"]}).</p>'
            f'<div style="position:relative;aspect-ratio:16/9;margin:10px 0 16px;border-radius:12px;overflow:hidden;background:#0f2742">'
            f'<iframe src="https://www.youtube-nocookie.com/embed/{a["yt"]}" title="{a["titulo"]}" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe></div>')
for mat, m in MATERIAS.items():
    sub = [x for x in Q if x["mat"] == mat]
    n = len(sub)
    rs = res_slug(m["slug"])
    outros = " · ".join(f'<a href="/simulados/{o["slug"]}/">{k}</a>' for k, o in MATERIAS.items() if k != mat)
    top = f"""<div style="font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;line-height:1.65;color:#1c2430;max-width:860px;margin:0 auto">
<p>Treine <b>{mat}</b> com <b>{n} questões inéditas</b> no estilo da Cesgranrio (Petrobras e Transpetro), com resolução comentada. Modo estudo ou cronometrado, sem cadastro.</p>
<p style="display:flex;flex-wrap:wrap;gap:8px;margin:14px 0"><a href="#qbox" style="display:inline-block;background:#f28c28;color:#1c2430;font-weight:800;text-decoration:none;padding:12px 18px;border-radius:10px">▶ Começar as questões</a><a href="/resumos/{rs}/" style="display:inline-block;background:#0f2742;color:#fff;font-weight:700;text-decoration:none;padding:12px 18px;border-radius:10px">Resumo com fórmulas e figuras</a><a href="#o-que-cai" style="display:inline-block;border:1px solid #c4ccd8;color:#0f2742;font-weight:700;text-decoration:none;padding:11px 16px;border-radius:10px">O que mais cai</a></p>
<p style="font-size:.8rem;color:#5a6575;margin:0 0 14px">Questões inéditas, elaboradas pelo Ferramentas do Engenheiro para treino. Não são oficiais e não têm vínculo com a Cesgranrio, a Petrobras ou a Transpetro.</p>
<form action="/busca/" method="get" style="display:flex;gap:8px;margin:0 0 14px"><input name="q" type="search" placeholder="Procurar um assunto em todas as questões (ex.: NPSH, Mohr)" style="flex:1;padding:10px 12px;border:1px solid #c9d1db;border-radius:10px;font-size:.95rem"><button style="padding:10px 14px;border:0;border-radius:10px;background:#0f2742;color:#fff;font-weight:700">Buscar</button></form>
{aula_html(mat)}<h2>{n} questões de {mat} com resolução</h2>
"""
    vids = ""
    if VIDEOS.get(mat):
        vids = (f'<h2 id="videos">Vídeos de {mat}</h2><p>A teoria por trás das questões, em vídeos curtos com uma questão de prova no final.</p>'
                '<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px;margin:10px 0 6px">'
                + "".join(f'<figure style="margin:0"><video controls preload="none" playsinline poster="/videos/{v}.jpg" style="width:100%;aspect-ratio:4/5;border-radius:12px;background:#0f2742;display:block"><source src="/videos/{v}.mp4" type="video/mp4"></video>'
                          f'<figcaption style="font-size:.85rem;font-weight:700;color:#0f2742;margin-top:6px">{t}</figcaption></figure>' for v, t in VIDEOS[mat])
                + '</div>')
    bottom = f"""
{vids}
<h2 id="o-que-cai">O que mais cai de {mat}</h2>
{m["resumo"]}
<p><a href="/resumos/{rs}/"><b>Veja o resumo de {mat} com fórmulas e figuras →</b></a></p>
<h2>Continue treinando</h2>
<p>Quer o simulado completo, com as 70 questões de todas as matérias e o tempo de prova? Faça o <a href="{FULL}"><b>simulado de Engenharia Mecânica Petrobras e Transpetro</b></a>. Seu desempenho é somado entre todas as páginas de questões do site.</p>
<p><b>Outras matérias:</b> {outros}.</p>
</div>"""
    open(f"{OUT}/materia-{m['slug']}.html", "w").write(top + page(sub) + bottom)
    meta.append(dict(date=m.get("date", "2026-11-26"), mat=mat, slug=m["slug"], res=res_slug(m["slug"]), n=n, cover=(m["cover"][0], f"{n} questões comentadas")))
import json; json.dump(meta, open(f"{OUT}/materias.json", "w"), ensure_ascii=False, indent=1)
import re as _re
def _txt(h): return _re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", " ", h)).strip()
_idx = [dict(i=x["id"], m=x["mat"], a=_txt(x.get("ass", "")), e=_txt(x["en"])[:220], u=f'/simulados/{MATERIAS[x["mat"]]["slug"]}/#{x["id"]}') for x in Q if x["mat"] in MATERIAS]
json.dump(_idx, open(f"{OUT}/busca.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(meta), sum(x["n"] for x in meta))
