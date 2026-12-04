# -*- coding: utf-8 -*-
"""Páginas "Resumo em 1 página" (/resumos/<matéria>/) e a listagem /resumos/. Chamado por build_site.py."""
import json, sys, html, subprocess, shutil, os

CSS = r"""
.sheet{--c:#1f6feb;--ct:#fff;border:1px solid var(--bo);border-radius:14px;overflow:hidden;background:#fff;margin:14px 0 26px;box-shadow:0 6px 24px rgba(15,39,66,.08)}
.sheet .sh{background:var(--c);color:var(--ct);padding:14px 20px}
.sheet .sh small{font-weight:800;letter-spacing:.8px;font-size:.72rem;opacity:.9}
.sheet .sh b{display:block;font-size:1.45rem;line-height:1.2}
.sheet .sh p{margin:4px 0 0;font-size:.92rem;opacity:.95}
.sheet .sb{display:grid;grid-template-columns:1.25fr 1fr;gap:4px 22px;padding:12px 20px 6px}
.sheet h3{font-size:.8rem;letter-spacing:.6px;text-transform:uppercase;color:var(--az);margin:10px 0 6px;border-bottom:2px solid var(--c);padding-bottom:3px}
.sheet ul{margin:0;padding-left:1.05em;font-size:.9rem;line-height:1.45}
.sheet li{margin:0 0 5px}
.sheet .fx li{list-style:none;margin-left:-1.05em;background:var(--bg);border-left:3px solid var(--c);border-radius:4px;padding:4px 8px}
.sheet .sf{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;border-top:1px solid var(--bo);padding:8px 20px;font-size:.78rem;color:var(--su)}
.rbtn{display:inline-block;background:var(--la);color:var(--tx);font-weight:700;text-decoration:none;padding:10px 16px;border-radius:10px;margin:4px 8px 4px 0;border:0;font:inherit;font-weight:700;cursor:pointer}
.rbtn.sec{background:#fff;border:1px solid var(--bo);color:var(--az)}
.rgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px;margin:14px 0}
.rgrid a{display:block;border:1px solid var(--bo);border-left:6px solid var(--c);border-radius:10px;padding:12px 14px;text-decoration:none;color:var(--az);font-weight:700;background:#fff}
.rgrid a span{display:block;font-weight:400;font-size:.82rem;color:var(--su)}
@media(max-width:700px){.sheet .sb{grid-template-columns:1fr}}
.sheet .hero2{display:block;width:100%;height:auto;aspect-ratio:12/5;object-fit:cover}
.sheet .sec2{padding:6px 20px 10px}
.fxg{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}
.fxc{border:1px solid var(--bo);border-top:4px solid var(--c);border-radius:10px;padding:10px 12px 9px;background:#fff;break-inside:avoid}
.fxc.wide{grid-column:span 2}@media(max-width:620px){.fxc.wide{grid-column:auto}.fxc.wide .f{font-size:.92rem}}
.fxc .n{font-weight:800;font-size:.8rem;color:var(--az)}
.fxc .f{font-size:1.2rem;text-align:center;padding:2px 0;overflow-x:auto;overflow-y:hidden}.fxc .f .katex-display{margin:.35em 0}
.fxc .o{font-size:.8rem;color:var(--su);line-height:1.35}
.fgg{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}
.fgg figure{margin:0;border:1px solid var(--bo);border-radius:10px;padding:10px;background:#fff;break-inside:avoid}
.fgg svg{display:block;width:100%;height:auto;max-height:260px}
.fgg figcaption{font-size:.84rem;color:var(--tx);margin-top:6px;line-height:1.4}
.sheet .sb3{display:grid;grid-template-columns:repeat(3,1fr);gap:4px 22px;padding:4px 20px 8px}
@media(max-width:800px){.sheet .sb3{grid-template-columns:1fr}}
@media print{
 @page{size:A4;margin:9mm}
 header.top,footer,.crumb,.noprint,.rel,ins.adsbygoogle{display:none!important}
 body{font-size:10pt}
 .wrap{max-width:none;padding:0}
 .sheet{box-shadow:none;border:0;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
 .sheet ul{font-size:10pt;line-height:1.32}
 .sheet li{margin:0 0 3px}
 .sheet .sb{grid-template-columns:1.25fr 1fr;padding:8px 4px 4px}
 .sheet .sh{padding:10px 14px}
 .sheet h3{margin:7px 0 4px}
 .sheet .hero2{display:none}
 .fxg{grid-template-columns:repeat(3,1fr);gap:6px}.fxc{padding:6px 8px}.fxc .f{font-size:1.05rem;padding:4px 0}
 .fgg{grid-template-columns:repeat(3,1fr);gap:6px}.fgg svg{max-height:200px}.fgg figcaption{font-size:8.5pt}
 .sheet .sb3{grid-template-columns:repeat(3,1fr)}
}
"""

KX = "/home/claude/katex"

def tex_batch(texs):
    texs = [(r"\begin{gathered}" + t.replace(r"\qquad", r"\\[4pt]") + r"\end{gathered}") if r"\qquad" in t and "gathered" not in t else t for t in texs]
    js = "const k=require('katex');let a=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(a.map(t=>k.renderToString(t,{throwOnError:true,strict:false,output:'html',displayMode:true}))))"
    r = subprocess.run(["node", "-e", js], input=json.dumps(texs), capture_output=True, text=True, cwd=KX, check=True)
    return json.loads(r.stdout)

def sheet_v2(r, v, mat, m, ct):
    fx = v["fx"]; htm = tex_batch([t for _, t, _ in fx])
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    cards = "".join(f'<div class="fxc{" wide" if n.startswith("*") else ""}"><div class="n">{n.lstrip("*")}</div><div class="f">{h}</div><div class="o">{o}</div></div>' for (n, _, o), h in zip(fx, htm))
    figs = "".join(f'<figure>{svg}<figcaption>{cap}</figcaption></figure>' for svg, cap in v["figs"])
    hero = f'<img class="hero2" src="/img/{v["hero"][0]}" alt="{v["hero"][1]}" width="1200" height="500">' if v.get("hero") else ""
    return (f'<div class="sheet" style="--c:{r["cor"]};--ct:{ct}">'
            f'<div class="sh"><small>RESUMO · CONCURSOS DE ENGENHARIA MECÂNICA</small><b>{mat}</b><p>{r["intro"]}</p></div>{hero}'
            f'<div class="sec2"><h3>Fórmulas para saber de cor</h3><div class="fxg">{cards}</div></div>'
            f'<div class="sec2"><h3>Em figuras</h3><div class="fgg">{figs}</div></div>'
            f'<div class="sb3"><div><h3>O que entender</h3><ul>{li(r["conceitos"])}</ul></div>'
            f'<div><h3>Pegadinhas da banca</h3><ul>{li(r["pegadinhas"])}</ul></div>'
            f'<div><h3>Valores de referência</h3><ul>{li(r["ref"])}</ul></div></div>'
            f'<div class="sf"><span>ferramentasdoengenheiro.com/resumos/{m["res"]}/</span><span>{m["n"]} questões de {mat} com resolução: ferramentasdoengenheiro.com/simulados/{m["slug"]}/</span></div></div>')

def build(B):
    sys.path.insert(0, f"{B.SRC}/questoes")
    from resumos import RESUMOS
    from resumos_v2 import RV2
    kd = B.OUT + "/assets/katex"
    if not os.path.exists(kd):
        os.makedirs(kd); shutil.copy(f"{KX}/node_modules/katex/dist/katex.min.css", kd)
        shutil.copytree(f"{KX}/node_modules/katex/dist/fonts", kd + "/fonts")
    mats = {m["mat"]: m for m in json.load(open(f"{B.SRC}/posts/materias.json", encoding="utf-8"))}
    open(B.OUT + "/assets/site.css", "a").write(CSS)
    urls, cards = [], []
    for mat, r in RESUMOS.items():
        m = mats[mat]
        path = f"/resumos/{m['res']}/"
        ct = "#1c2430" if r.get("escuro") else "#fff"
        li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
        if mat in RV2:
            sheet = '<link rel="stylesheet" href="/assets/katex/katex.min.css">' + sheet_v2(r, RV2[mat], mat, m, ct)
        else: sheet = (f'<div class="sheet" style="--c:{r["cor"]};--ct:{ct}">'
                 f'<div class="sh"><small>RESUMO EM 1 PÁGINA · CONCURSOS DE ENGENHARIA MECÂNICA</small><b>{mat}</b><p>{r["intro"]}</p></div>'
                 f'<div class="sb"><div><h3>Fórmulas para saber de cor</h3><ul class="fx">{li(r["formulas"])}</ul></div>'
                 f'<div><h3>O que entender</h3><ul>{li(r["conceitos"])}</ul>'
                 f'<h3>Pegadinhas da banca</h3><ul>{li(r["pegadinhas"])}</ul>'
                 f'<h3>Valores de referência</h3><ul>{li(r["ref"])}</ul></div></div>'
                 f'<div class="sf"><span>ferramentasdoengenheiro.com/resumos/{m["res"]}/</span><span>{m["n"]} questões de {mat} com resolução: ferramentasdoengenheiro.com/simulados/{m["slug"]}/</span></div></div>')
        title = f"Resumo de {mat} para Concursos (Fórmulas, Figuras e Pegadinhas)" if mat in RV2 else f"Resumo de {mat} para Concursos em 1 Página (Fórmulas e Pegadinhas)"
        desc = (f"Resumo de {mat} para concursos: fórmulas escritas como na prova, figuras explicativas, pegadinhas da banca e valores de referência" if mat in RV2 else f"Resumo de {mat} em 1 página para imprimir: fórmulas para decorar, conceitos, pegadinhas da banca e valores de referência") + " para concursos de Engenharia Mecânica (Petrobras, Transpetro)."
        body = (f'<div class="wrap"><nav class="crumb"><a href="/">Início</a> › <a href="/resumos/">Resumos</a></nav>'
                + (f'<h1>Resumo de {mat} para concursos</h1><p class="noprint">O essencial de {mat} para a prova: as fórmulas escritas como na prova, figuras que explicam cada ideia, pegadinhas e valores de referência. '
                   if mat in RV2 else f'<h1>Resumo de {mat} em 1 página</h1><p class="noprint">O essencial de {mat} para a prova numa folha só: fórmulas, conceitos, pegadinhas e valores de referência. ') +
                f'Imprima ou salve em PDF e, depois, treine com as <a href="/simulados/{m["slug"]}/">{m["n"]} questões comentadas</a>.</p>'
                f'<p class="noprint"><button class="rbtn" onclick="window.print()">Imprimir ou salvar em PDF</button>'
                f'<a class="rbtn sec" href="/simulados/{m["slug"]}/">Treinar {m["n"]} questões de {mat}</a></p>'
                f'{sheet}'
                f'<section class="rel noprint"><h2 class="sec-t">Outros resumos</h2><div class="rgrid">'
                + "".join(f'<a style="--c:{R2["cor"]}" href="/resumos/{mats[k]["res"]}/">{k}<span>{mats[k]["n"]} questões</span></a>' for k, R2 in RESUMOS.items() if k != mat)
                + '</div></section></div>')
        ld = [{"@context": "https://schema.org", "@type": "LearningResource", "name": title, "description": desc, "inLanguage": "pt-BR",
               "learningResourceType": "Resumo", "educationalLevel": "Graduação e concursos", "url": B.DOMAIN + path,
               "isAccessibleForFree": True, "publisher": {"@type": "Organization", "name": B.SITE, "url": B.DOMAIN}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Início", "item": B.DOMAIN + "/"},
                  {"@type": "ListItem", "position": 2, "name": "Resumos", "item": B.DOMAIN + "/resumos/"},
                  {"@type": "ListItem", "position": 3, "name": mat, "item": B.DOMAIN + path}]}]
        B.write(path, B.layout(path=path, title=title, desc=desc, body=body, img=f"{m['slug']}.jpg", active="/resumos/", jsonld=ld))
        urls.append((path, B.TODAY))
        cards.append(f'<a style="--c:{r["cor"]}" href="{path}">{mat}<span>{m["n"]} questões · fórmulas e figuras</span></a>')
    intro = (f"O essencial de cada matéria de Engenharia Mecânica: fórmulas escritas como na prova, figuras que explicam cada ideia, pegadinhas da banca e valores de referência. "
             f"São {len(RESUMOS)} resumos gratuitos para imprimir ou salvar em PDF, cada um ligado às questões comentadas da matéria.")
    body = (f'<div class="wrap"><nav class="crumb"><a href="/">Início</a></nav><h1>Resumos de Engenharia Mecânica para concursos</h1><p>{intro}</p>'
            f'<div class="rgrid">{"".join(cards)}</div>'
            f'<p class="note">Estudou o resumo? Teste na hora com as <a href="/simulados/">{B.NQ} questões comentadas</a>.</p></div>')
    B.write("/resumos/", B.layout(path="/resumos/", title="Resumos de Engenharia Mecânica para Concursos (Fórmulas e Figuras)", desc=intro, body=body, active="/resumos/"))
    urls.append(("/resumos/", B.TODAY))
    return urls
