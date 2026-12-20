# -*- coding: utf-8 -*-
"""Gera o site estático Ferramentas do Engenheiro em /home/claude/site."""
import os, re, json, shutil, html, sys
from datetime import date

ROOT = "/home/claude"
OUT = f"{ROOT}/site"
SRC = f"{ROOT}/site_src"
DOMAIN = "https://ferramentasdoengenheiro.com"
SITE = "Ferramentas do Engenheiro"
SITE_EN = "Engineer's Tools"
IG = "https://www.instagram.com/ferramentasdoengenheiro/"
FB = "https://www.facebook.com/profile.php?id=61597677860262"
LI = "https://www.linkedin.com/company/145514713/"
YT = "https://www.youtube.com/@ferramentasdoengenheiro"
TODAY = date.today().isoformat()

LINKS = {
    "/2026/11/blog-post_26.html": "/calculadoras/perda-de-carga/",
    "/2026/11/blog-post.html": "/calculadoras/peso-de-perfis/",
    "/2026/11/calculadora-queda-de-tensao-nbr-5410.html": "/calculadoras/queda-de-tensao/",
    "/2026/11/calculadora-area-pintura-tinta.html": "/calculadoras/area-de-pintura/",
    "/p/contato.html": "/contato/",
    "/p/sobre.html": "/sobre/",
    "/p/politica-de-privacidade.html": "/privacidade/",
}

EN_PAIRS = {  # página PT -> página EN equivalente
    "calculadoras/vigas-cortante-e-momento-fletor": "en/calculators/beam-calculator",
    "calculadoras/momento-de-inercia": "en/calculators/moment-of-inertia-calculator",
    "calculadoras/torque-de-aperto-de-parafusos": "en/calculators/bolt-torque-calculator",
    "": "en",
    "calculadoras": "en/calculators",
    "sobre": "en/about",
    "privacidade": "en/privacy",
}

FIGS = {  # figuras cotadas inseridas nas páginas: (âncora, figura em site_src/figs, antes|depois)
    "calculadoras/torque-de-aperto-de-parafusos": [("<h2>Como calcular o torque de aperto</h2>", "torque", "depois")],
    "calculadoras/categoria-vaso-de-pressao-nr-13": [("<h2>Passo 1: o vaso entra na NR-13?</h2>", "nr13", "antes")],
    "calculadoras/vigas-cortante-e-momento-fletor": [("<h2>Como resolver uma viga isostática</h2>", "vigas", "depois")],
    "calculadoras/perda-de-carga": [("<h2>Como calcular a perda de carga</h2>", "perda", "depois")],
    "calculadoras/queda-de-tensao": [("<h2>Fórmula da queda de tensão</h2>", "queda", "depois")],
    "calculadoras/area-de-pintura": [("<h2>Como calcular a área de pintura de perfis metálicos</h2>", "pintura", "depois")],
}

AREAS = [
    ("Resistência dos materiais", ["Resistência dos materiais"]),
    ("Elementos de máquinas", ["Elementos de máquinas"]),
    ("Estruturas, caldeiraria e pintura", ["Estruturas metálicas", "Pintura industrial"]),
    ("Hidráulica", ["Hidráulica"]),
    ("Elétrica", ["Elétrica"]),
    ("Segurança e NRs", ["Segurança · NR-13"]),
]

PAGES = [
    dict(slug="calculadoras/area-de-pintura", kind="calc", src="post-calculadora-tinta-blogger.html", img="area-de-pintura.jpg",
         title="Calculadora de Área de Pintura e Consumo de Tinta (Perfis, Tubos e Chapas)", short="Área de pintura e litros de tinta",
         desc="Calcule grátis a área de pintura de perfis, tubos e chapas e os litros de tinta pelos sólidos por volume, espessura seca, demãos e perdas.",
         card="Área em m² de perfis, tubos e chapas e litros de tinta por demão, com perdas.", tag="Pintura industrial", date="2026-11-18"),
    dict(slug="calculadoras/queda-de-tensao", kind="calc", src="post-queda-tensao-blogger.html", img="queda-de-tensao.jpg",
         title="Calculadora de Queda de Tensão e Bitola de Cabo (NBR 5410)", short="Queda de tensão e bitola de cabo",
         desc="Calcule grátis a queda de tensão em circuitos mono e trifásicos e a bitola mínima do cabo pelos limites da NBR 5410.",
         card="Queda de tensão em V e % e seção mínima do cabo pelos limites da NBR 5410.", tag="Elétrica", date="2026-11-18"),
    dict(slug="calculadoras/peso-de-perfis", kind="calc", src="post-peso-perfis-blogger.html", img="peso-de-perfis.jpg",
         title="Calculadora de Peso de Perfis, Tubos e Chapas de Aço (Tabela de Chapa em kg/m²)", short="Peso de perfis, tubos e chapas",
         desc="Calcule grátis o peso de perfis, tubos e chapas de aço (kg/m² = espessura × 7,85): tabela de chapa de 1 mm a 1\", chapa 1/4\" = 49,85 kg/m², 2.300+ bitolas, inox, alumínio e custo.",
         card="Lista de peças com 2.300+ bitolas, aço, inox e alumínio, perda de compra e custo.", tag="Estruturas metálicas", date="2026-11-18"),
    dict(slug="calculadoras/perda-de-carga", kind="calc", src="post-perda-carga-blogger.html", img="perda-de-carga.jpg",
         title="Calculadora de Perda de Carga em Tubulações (Hazen-Williams)", short="Perda de carga em tubulações",
         desc="Calcule grátis a perda de carga em tubulações por Hazen-Williams ou Fair-Whipple-Hsiao, com conexões, válvulas, velocidade e altura manométrica.",
         card="Hazen-Williams e Fair-Whipple-Hsiao, conexões e válvulas, altura manométrica.", tag="Hidráulica", date="2026-11-26"),
    dict(slug="calculadoras/tabela-de-perfis-e-tubos", kind="calc", src="site_src/posts/post-tabelas.html", img="tabelas.jpg",
         title="Tabela de Perfis W, HP, VS, IPE, HEA, HEB e Tubos Schedule (ASME B36.10)", short="Tabelas de perfis e tubos",
         desc="Consulte grátis as tabelas de perfis W e HP (Gerdau), vigas soldadas VS, IPE, HEA e HEB e de tubos ASME B36.10 por schedule: peso, área, Ix, Wx e raio de giração. Ache o perfil mais leve para o seu Wx.",
         card="W, HP, VS, IPE, HEA, HEB e tubos schedule, com busca e o perfil mais leve para o seu Wx.", tag="Estruturas metálicas", date="2026-11-27"),
    dict(slug="calculadoras/momento-de-inercia", kind="calc", src="site_src/posts/post-inercia.html", img="inercia.jpg",
         title="Momento de Inércia: Calculadora para Tubo, Retângulo e Perfis I, T, L e U (com Centroide)", short="Momento de inércia e centroide",
         desc="Calcule grátis o momento de inércia, o centroide e o módulo resistente de tubo redondo e retangular, retângulo e perfis I, T, L e U. Fórmula do tubo π(D⁴−d⁴)/64 e passo a passo por Steiner.",
         card="Centroide, Ix, Iy, W e raio de giração de perfis e seções compostas, passo a passo.", tag="Resistência dos materiais", date="2026-11-27"),
    dict(slug="calculadoras/vigas-cortante-e-momento-fletor", kind="calc", src="site_src/posts/post-vigas.html", img="vigas.jpg",
         title="Calculadora de Vigas: Diagrama de Momento Fletor e Cortante (Biapoiada e Engastada)", short="Vigas: cortante e momento fletor",
         desc="Calcule grátis reações e diagramas de esforço cortante e momento fletor de vigas biapoiadas e engastadas (em balanço), com cargas pontuais e distribuídas, passo a passo e fórmulas PL/4, qL²/8 e PL.",
         card="Reações, diagramas de cortante e momento fletor e resolução passo a passo.", tag="Resistência dos materiais", date="2026-11-27"),
    dict(slug="calculadoras/categoria-vaso-de-pressao-nr-13", kind="calc", src="site_src/posts/post-nr13-vasos.html", img="nr13-vasos.jpg",
         title="Categoria de Vaso de Pressão NR-13: Calculadora, Tabela e Prazos de Inspeção", short="Categoria de vaso de pressão (NR-13)",
         desc="Descubra grátis se o vaso entra na NR-13, a classe do fluido, o grupo de risco P·V, a categoria (I a V) e os prazos de inspeção externa e interna, com e sem SPIE.",
         card="Enquadramento, P·V, grupo, categoria I a V e prazos de inspeção pela NR-13.", tag="Segurança · NR-13", date="2026-11-27"),
    dict(slug="calculadoras/torque-de-aperto-de-parafusos", kind="calc", src="site_src/posts/post-torque-parafusos.html", img="torque-parafusos.jpg",
         title="Torque de Aperto de Parafusos: Calculadora e Tabela M6, M8, M10, M12 (8.8, 10.9 e 12.9)", short="Torque de aperto de parafusos",
         desc="Torque e pré-carga de parafusos M3 a M48, classes 4.6 a 12.9. Ex.: M6 12.9 = 17,5 N·m; M10 8.8 = 50 N·m; M12 8.8 = 88 N·m (zincado). Calculadora grátis, com kgf·m.",
         card="Torque e pré-carga de parafusos M3 a M48, classes 4.6 a 12.9, com tabela pronta.", tag="Elementos de máquinas", date="2026-11-26"),
    dict(slug="calculadoras/cilindro-hidraulico", kind="calc", src="site_src/posts/post-cilindro-hidraulico.html", img="cilindro-hidraulico.jpg",
         title="Calculadora de Cilindro Hidráulico: Força, Velocidade, Vazão e Potência", short="Cilindro hidráulico",
         desc="Calcule grátis a força de avanço e de retorno de cilindros hidráulicos (kN e tf), a velocidade e o tempo de curso, a vazão da bomba, a potência do motor e o diâmetro de camisa necessário.",
         card="Força em kN e tf, velocidade, vazão da bomba, potência do motor e diâmetro de camisa.", tag="Hidráulica", date="2026-12-08"),
    dict(slug="calculadoras/furo-para-macho-e-roscas", kind="calc", src="site_src/posts/post-furo-macho-roscas.html", img="furo-macho-roscas.jpg",
         title="Broca para Macho: Calculadora e Tabela de Furo para Rosca (M, MF, UNC, BSP)", short="Furo para macho e roscas",
         desc="Descubra grátis a broca para macho de roscas métricas grossa e fina, UNC, UNF e BSP, para macho de corte e de laminação, com passo, diâmetros da norma, barra para cossinete e tabelas.",
         card="Broca para macho M, MF, UNC, UNF e BSP, passo, cossinete e identificação de rosca.", tag="Fabricação", date="2026-12-09"),
    dict(slug="calculadoras/tolerancias-e-ajustes-iso-286", kind="calc", src="site_src/posts/post-tolerancias-iso-286.html", img="tolerancias-iso-286.jpg",
         title="Tolerâncias e Ajustes ISO 286: Calculadora H7/g6, H7/p6 e Tabela IT", short="Tolerâncias e ajustes ISO 286",
         desc="Calcule grátis os afastamentos de furo e eixo (H7, g6, k6, p6...) pela ISO 286, as medidas mínima e máxima, a folga ou interferência e o tipo de ajuste, de 0 a 500 mm.",
         card="Afastamentos de furo e eixo, folga ou interferência e tipo de ajuste (H7/g6, H7/p6…).", tag="Elementos de máquinas", date="2026-12-10"),
    dict(slug="simulados/engenharia-mecanica-petrobras", kind="sim", src="post-simulado-mecanica-70.html", img="simulado-mecanica.jpg",
         title="Simulado de Engenharia Mecânica Petrobras e Transpetro: 70 Questões Inéditas Comentadas (Estilo Cesgranrio)", short="Engenharia Mecânica · Petrobras e Transpetro",
         desc="Simulado grátis com 70 questões inéditas de Engenharia Mecânica no estilo Cesgranrio (Petrobras e Transpetro), com resoluções comentadas e desempenho por matéria.",
         card="70 questões inéditas no estilo Cesgranrio, com resolução comentada, cronômetro e desempenho por matéria.", tag="Concursos", date="2026-11-26"),
]

MATS = json.load(open(f"{SRC}/posts/materias.json", encoding="utf-8"))
NQ = sum(int(m['n']) for m in MATS)
MAT_SEO = {  # título e descrição sob medida por matéria (rodadas de SEO)
    "questoes-de-mecanica-dos-fluidos": dict(
        title="Questões de Mecânica dos Fluidos Resolvidas: Reynolds, Perda de Carga e Bernoulli (100 Comentadas)",
        desc="100 questões de Mecânica dos Fluidos resolvidas no estilo Cesgranrio: escoamento em tubos, número de Reynolds, perda de carga (Darcy), Bernoulli, manometria e densidade relativa."),
}
for m in MATS:
    PAGES.append(dict(slug=f"simulados/{m['slug']}", kind="mat", src=f"site_src/posts/materia-{m['slug']}.html", img=f"{m['slug']}.jpg", n=int(m['n']),
        title=f"Questões de {m['mat']} para Concurso Petrobras e Transpetro ({m['n']} Questões Comentadas)", short=f"Questões de {m['mat']}",
        desc=f"{m['n']} questões inéditas de {m['mat']} no estilo Cesgranrio, com resumo do que mais cai, fórmulas, pegadinhas e resolução comentada.",
        card=f"{m['n']} questões inéditas, resumo de fórmulas e pegadinhas da banca.", tag="Concursos", date=m.get("date", "2026-11-26")))
    PAGES[-1].update(MAT_SEO.get(m["slug"], {}))

CSS = r"""
:root{--az:#0f2742;--az2:#163d6b;--azl:#1f6feb;--la:#f28c28;--la2:#f9a24b;--tx:#1c2430;--su:#5a6575;--bo:#dde3ec;--bg:#f6f8fb}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Ubuntu,sans-serif;color:var(--tx);background:#fff;line-height:1.65}
a{color:var(--azl)}
img{max-width:100%;height:auto}
.wrap{max-width:900px;margin:0 auto;padding:0 18px}
.top{background:var(--az);color:#fff;position:sticky;top:0;z-index:20;box-shadow:0 1px 0 rgba(255,255,255,.06)}
.top .wrap{display:flex;align-items:center;gap:14px;min-height:60px}
.brand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:800;letter-spacing:.2px}
.brand img{width:36px;height:36px;border-radius:50%}
.nav{margin-left:auto;display:flex;gap:2px;flex-wrap:nowrap}
.nav a{color:#dbe6f4;text-decoration:none;font-size:.9rem;padding:7px 8px;border-radius:8px;white-space:nowrap}
.nav a:hover,.nav a.on{background:rgba(255,255,255,.1);color:#fff}
.nav a.lang{border:1px solid rgba(255,255,255,.35);font-weight:700;font-size:.8rem;padding:6px 9px}
.crumb{font-size:.82rem;color:var(--su);margin:18px 0 4px}
.crumb a{color:var(--su);text-decoration:none}
h1{font-size:clamp(1.55rem,3.4vw,2.15rem);line-height:1.2;margin:6px 0 8px;color:var(--az)}
.meta{font-size:.85rem;color:var(--su);margin-bottom:14px}
.cover{border-radius:14px;display:block;margin:8px 0 22px;aspect-ratio:1200/630;width:100%;object-fit:cover;background:var(--bg)}
article h2{color:var(--az);margin-top:1.8em;line-height:1.25}
article h3{color:var(--az2)}
.hero{background:linear-gradient(90deg,#0f2742 0%,#0f2742 38%,rgba(15,39,66,.55) 62%,rgba(15,39,66,0) 85%),url(/img/hero-inicio.jpg) right center/auto 100% no-repeat,#0f2742;color:#fff;padding:70px 0 64px;min-height:400px}
@media(max-width:900px){.hero{background:linear-gradient(180deg,rgba(15,39,66,.92),rgba(15,39,66,.8)),url(/img/hero-inicio.jpg) center/cover no-repeat,#0f2742}}
.hero h1{color:#fff;font-size:clamp(1.8rem,4.2vw,2.6rem);margin:0 0 10px}
.hero h1 span{color:var(--la2)}
.hero p{color:#c9d6e6;font-size:1.08rem;max-width:520px;margin:0 0 18px}
.hero h1{max-width:560px}
.pill{display:inline-block;background:var(--la);color:var(--tx);font-weight:800;font-size:.78rem;padding:5px 12px;border-radius:99px;margin-bottom:14px;letter-spacing:.3px}
.btn{display:inline-block;background:var(--la);color:var(--tx);font-weight:700;text-decoration:none;padding:11px 18px;border-radius:10px;margin:4px 8px 4px 0}
.btn.sec{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.35)}
.sec-t{margin:34px 0 12px;font-size:1.35rem;color:var(--az)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px}
a.card{border:1px solid var(--bo);border-radius:14px;overflow:hidden;text-decoration:none;color:var(--tx);background:#fff;transition:transform .15s,box-shadow .15s;display:flex;flex-direction:column}
a.card:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(15,39,66,.12)}
a.card img{aspect-ratio:1200/630;object-fit:cover;width:100%;display:block}
a.card div{padding:12px 14px 16px}
a.card small{color:var(--la);font-weight:800;font-size:.72rem;text-transform:uppercase;letter-spacing:.5px}
a.card b{display:block;font-size:1.02rem;line-height:1.3;margin:3px 0 6px;color:var(--az)}
a.card p{margin:0;font-size:.88rem;color:var(--su);line-height:1.45}
.mats{display:grid;grid-template-columns:repeat(auto-fill,minmax(205px,1fr));gap:10px;margin:14px 0 8px}
.mats a{display:flex;align-items:center;gap:12px;border:1px solid var(--bo);border-radius:12px;padding:12px 14px;text-decoration:none;color:var(--az);background:#fff;font-weight:700;font-size:.95rem;line-height:1.25;transition:transform .15s,box-shadow .15s}
.mats a:hover{transform:translateY(-2px);box-shadow:0 8px 24px rgba(15,39,66,.12)}
.mats b{font-size:1.5rem;color:var(--la);min-width:40px}
@media(max-width:520px){.mats{grid-template-columns:1fr 1fr}.mats a{padding:10px;gap:8px;font-size:.85rem}.mats b{font-size:1.25rem;min-width:30px}}
.note{background:var(--bg);border-left:4px solid var(--la);border-radius:8px;padding:12px 16px;font-size:.92rem}
.rel{margin:40px 0 10px}
footer{background:var(--az);color:#c9d6e6;margin-top:50px;padding:28px 0;font-size:.88rem}
footer a{color:#fff;text-decoration:none;margin-right:14px;display:inline-block}
footer p{margin:8px 0}
body #fde-q .bar-top{top:68px}

.mt{display:none;margin-left:auto;background:transparent;border:1px solid rgba(255,255,255,.35);color:#fff;border-radius:8px;width:42px;height:38px;padding:0;font:inherit;font-weight:700;font-size:1.2rem;line-height:1;cursor:pointer;flex:none}
@media(max-width:640px){.top{position:static}body #fde-q .bar-top{top:0}.top .wrap{flex-wrap:wrap;gap:10px;padding-top:8px;padding-bottom:8px;min-height:56px}.brand{font-size:.95rem;gap:8px}.brand img{width:32px;height:32px}.mt{display:block}.nav{display:none;margin-left:0;width:100%;flex-direction:column;gap:2px;padding:4px 0 6px}.top.open .nav{display:flex}.nav a{padding:10px 10px;font-size:1rem}.nav a.lang{align-self:flex-start;margin-top:4px}
.grid.compact{gap:10px}.grid.compact a.card{display:grid;grid-template-columns:110px 1fr;align-items:stretch}.grid.compact a.card img{height:100%;aspect-ratio:auto;min-height:84px}.grid.compact a.card>div{padding:10px 12px}.grid.compact a.card p{display:none}.grid.compact a.card b{margin:2px 0 0;font-size:.95rem}
.cover.mat{display:none}}
"""

import json as _json
for _e in _json.load(open(ROOT + "/site_src/exer/exercicios.json", encoding="utf-8")):
    _c = _e["publico"] == "concurso"
    PAGES.append(dict(slug=f"exercicios/{_e['slug']}", kind="ex", pub=_e["publico"], src=f"site_src/posts/ex-{_e['id']}.html", img=f"ex-{_e['id']}.jpg",
        title=(("Questão de concurso: " if _c else "Exercício resolvido: ") + _e["titulo"]), short=_e["titulo"],
        desc=(f"{_e['titulo']}. Questão de {_e['materia']} no estilo das bancas, com alternativas, resolução comentada e vídeo." if _c else
              f"{_e['titulo']}. Exercício de {_e['materia']} resolvido passo a passo, com figura, vídeo e calculadora para conferir."),
        card=("Questão estilo banca com resolução comentada e a pegadinha." if _c else "Resolvido passo a passo, com vídeo de 40 segundos."),
        tag=("Concursos · " if _c else "Faculdade · ") + _e["materia"], date=_e.get("data", "2026-11-27")))
    if _e.get("seo_titulo"): PAGES[-1]["title"] = _e["seo_titulo"]
    if _e.get("seo_desc"): PAGES[-1]["desc"] = _e["seo_desc"]

ORDEM = ["Termodinâmica", "Mecânica dos Fluidos", "Resistência dos Materiais", "Transferência de Calor", "Máquinas de Fluxo", "Elementos de Máquinas",
         "Materiais e Tratamentos Térmicos", "Fabricação e Soldagem", "Ciclos de Potência", "Motores de Combustão", "Dinâmica", "Vibrações",
         "Corrosão", "Eletrotécnica", "Estatística", "Segurança e NRs"]

def banner_cnp(titulo, texto):
    """Chamada para o caderno Cai na Prova (só quando a página de vendas existe)."""
    if not os.path.exists(f"{SRC}/produto/config.json"):
        return ""
    return ('<a href="/cai-na-prova/" style="display:flex;gap:16px;align-items:center;background:#0f2742;color:#fff;border-radius:14px;padding:16px 20px;text-decoration:none;margin:18px 0">'
            '<img src="/img/cai-na-prova-600.jpg" alt="" width="80" height="80" style="border-radius:10px;flex:none">'
            f'<div><b style="font-size:1.05rem;color:#fff">{titulo}</b><br><span style="color:#c9d6e6">{texto}</span>'
            '<br><span style="color:#f9a24b;font-weight:700">Ver 5 questões de amostra →</span></div></a>')


def nav(active, lang="pt"):
    if lang == "en":
        items = [("/en/", "Home"), ("/en/calculators/", "Calculators"), ("/en/about/", "About")]
        return "".join(f'<a href="{u}"{" class=on" if active == u else ""}>{t}</a>' for u, t in items)
    items = [("/", "Início"), ("/calculadoras/", "Calculadoras"), ("/exercicios/", "Exercícios"), ("/simulados/", "Simulados"), ("/resumos/", "Resumos"), ("/radar/", "Radar"), ("/busca/", "Buscar")]
    return "".join(f'<a href="{u}"{" class=on" if active == u else ""}>{t}</a>' for u, t in items)

def layout(*, path, title, desc, body, img=None, active="", jsonld=None, page_title=None, noindex=False, lang="pt", alt=None, bodycls=""):
    url = DOMAIN + path
    og = DOMAIN + "/img/" + (img or "simulado-mecanica.jpg")
    ld = "".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in (jsonld or []))
    t = page_title or f"{title} | {SITE_EN if lang == 'en' else SITE}"
    if alt is None:
        k = path.strip("/")
        if lang == "pt" and k in EN_PAIRS: alt = "/" + EN_PAIRS[k] + "/"
        if lang == "en":
            inv = {v: k2 for k2, v in EN_PAIRS.items()}
            if k in inv: alt = "/" + inv[k] + ("/" if inv[k] else "")
    pt_url, en_url = (url, (DOMAIN + alt) if alt else None) if lang == "pt" else ((DOMAIN + alt) if alt else None, url)
    hl = ""
    if alt or lang == "en":
        if pt_url: hl += f'<link rel="alternate" hreflang="pt-BR" href="{pt_url}">\n<link rel="alternate" hreflang="x-default" href="{pt_url}">\n'
        hl += f'<link rel="alternate" hreflang="en" href="{en_url}">\n'
    sw = (f'<a class="lang" href="{alt}" hreflang="en" lang="en" title="English version">EN</a>' if lang == "pt" and alt else
          f'<a class="lang" href="{alt}" hreflang="pt-BR" lang="pt-BR" title="Versão em português">PT</a>' if lang == "en" and alt else "")
    brand = SITE_EN if lang == "en" else SITE
    home = "/en/" if lang == "en" else "/"
    if lang == "en":
        cols = [("Calculators", [("/en/calculators/", "All calculators"), ("/en/calculators/beam-calculator/", "Beam calculator"), ("/en/calculators/bolt-torque-calculator/", "Bolt torque")]),
                ("Site", [("/en/about/", "About"), ("/en/privacy/", "Privacy"), ("/", "Português")])]
        tag = "Free engineering calculators with open formulas and worked examples."
        disc = "These tools support study, estimating and preliminary design. They do not replace the design and responsibility of a licensed professional engineer."
    else:
        cols = [("Estudar", [("/simulados/", "Simulados"), ("/resumos/", "Resumos"), ("/exercicios/", "Exercícios"), ("/busca/", "Buscar questões")]),
                ("Ferramentas", [("/calculadoras/", "Calculadoras"), ("/radar/", "Radar"), ("/en/", "English")]),
                ("O site", [("/sobre/", "Sobre"), ("/contato/", "Contato"), ("/privacidade/", "Privacidade"), ("/termos/", "Termos de uso")]),
                ("Redes", [(IG, "Instagram"), (YT, "YouTube"), (LI, "LinkedIn"), (FB, "Facebook")])]
        tag = "Calculadoras e simulados gratuitos para engenheiros, técnicos e estudantes."
        disc = "As ferramentas apoiam estudos, orçamentos e pré-dimensionamentos e não substituem o projeto e a responsabilidade técnica de um profissional habilitado."
    def _li(u, t):
        ext = u.startswith("http")
        return f'<li><a href="{u}"' + (' rel="noopener" target="_blank"' if ext else '') + f'>{t}</a></li>'
    foot = (f'<div class="ft-top"><div><p class="ft-b"><img src="/img/logo-192.png" alt="" width="32" height="32" loading="lazy">{SITE_EN if lang == "en" else SITE}</p><p>{tag}</p></div>'
            + "".join(f'<div><h4>{h}</h4><ul>{"".join(_li(u, t) for u, t in links)}</ul></div>' for h, links in cols)
            + f'</div><div class="ft-bot"><p>{disc}</p><p>© {date.today().year} {SITE_EN if lang == "en" else SITE}</p></div>')
    return f"""<!DOCTYPE html>
<html lang="{'en' if lang == 'en' else 'pt-BR'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(t)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<meta property="og:type" content="{'article' if img else 'website'}">
<meta property="og:site_name" content="{brand}">
<meta property="og:locale" content="{'en_US' if lang == 'en' else 'pt_BR'}">
{hl}
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f2742">
<link rel="icon" type="image/png" sizes="48x48" href="/img/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="/img/logo-192.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/inter-tight-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>if("IntersectionObserver"in window)document.documentElement.classList.add("js")</script>
<link rel="stylesheet" href="/assets/site.css">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-W8RN8GHWNC"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-W8RN8GHWNC');</script>
<meta name="google-adsense-account" content="ca-pub-9800534934394753">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9800534934394753" crossorigin="anonymous"></script>
{ld}
</head>
<body{(' class="'+bodycls+'"') if bodycls else ''}>
<header class="top"><div class="wrap"><a class="brand" href="{home}"><img src="/img/logo-192.png" alt="" width="36" height="36">{brand}</a><button class="mt" type="button" aria-expanded="false" aria-controls="menu" onclick="var h=this.closest('.top');h.classList.toggle('open');this.setAttribute('aria-expanded',h.classList.contains('open'));this.textContent=h.classList.contains('open')?'✕':'☰'" aria-label="Menu">☰</button><nav id="menu" class="nav" aria-label="{'Main menu' if lang == 'en' else 'Menu principal'}">{nav(active, lang)}{sw}</nav></div></header>
<main>{body}</main>
<footer class="ft"><div class="ft-in">
{foot}
</div></footer>
<script>(function(){{var e=document.querySelectorAll("[data-rv]");if(!e.length||!("IntersectionObserver"in window))return;var o=new IntersectionObserver(function(a){{a.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add("in");o.unobserve(x.target)}}}})}},{{rootMargin:"0px 0px -12% 0px"}});e.forEach(function(x){{o.observe(x)}})}})()</script>
</body>
</html>
"""

def clean_post(raw):
    raw = re.sub(r"<!--.*?-->", "", raw, flags=re.S).strip()
    for a, b in LINKS.items():
        raw = raw.replace(f'href="{a}"', f'href="{b}"')
    raw = raw.replace("Use o formulário de contato do blog", "Use a página de <a href=\"/contato/\">Contato</a>")
    raw = raw.replace("neste blog", "neste site").replace("do blog", "do site")
    return raw

def fmt_date(d):
    y, m, dd = d.split("-")
    meses = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
    return f"{int(dd)} de {meses[int(m)-1]} de {y}"

def card(p):
    return (f'<a class="card" href="/{p["slug"]}/"><img src="/img/{p["img"]}" alt="" width="1200" height="630" loading="lazy">'
            f'<div><small>{p["tag"]}</small><b>{p["short"]}</b><p>{p["card"]}</p></div></a>')

def write(path, content):
    fp = OUT + path + ("index.html" if path.endswith("/") else "")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)

def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT + "/assets")
    shutil.copytree(SRC + "/img", OUT + "/img")
    open(OUT + "/assets/site.css", "w").write(CSS + open(f"{SRC}/v2.css", encoding="utf-8").read())
    shutil.copytree(SRC + "/fonts", OUT + "/assets/fonts")
    import importlib.util as _iu; _sp = _iu.spec_from_file_location("home_assets", f"{SRC}/home_assets.py"); _ha = _iu.module_from_spec(_sp); _sp.loader.exec_module(_ha); _ha.make(SRC, OUT)
    urls = []
    calcs = [p for p in PAGES if p["kind"] == "calc"]
    sims = [p for p in PAGES if p["kind"] == "sim"]
    mats_all = [p for p in PAGES if p["kind"] == "mat"]
    exs = [p for p in PAGES if p["kind"] == "ex"]

    # Páginas de conteúdo
    for p in PAGES:
        path = f'/{p["slug"]}/'
        sec = ("/calculadoras/", "Calculadoras") if p["kind"] == "calc" else ("/exercicios/", "Exercícios") if p["kind"] == "ex" else ("/simulados/", "Simulados")
        mats = [x for x in PAGES if x["kind"] == "mat"]
        body_post = clean_post(open(f'{ROOT}/{p["src"]}', encoding="utf-8").read())
        for anchor, fig, where in FIGS.get(p["slug"], []):
            figh = open(f"{ROOT}/site_src/figs/{fig}.html", encoding="utf-8").read()
            if anchor in body_post:
                body_post = body_post.replace(anchor, (anchor + figh) if where == "depois" else (figh + anchor), 1)
            else:
                print("AVISO: âncora não encontrada", p["slug"], fig)
        if p["kind"] == "mat":
            i = mats.index(p); rel = [x for x in PAGES if x["kind"] == "sim"] + [mats[(i+1) % len(mats)], mats[(i+2) % len(mats)]]
        elif p["kind"] == "sim":
            rel = mats[:3]
        elif p["kind"] == "ex":
            tool = next((x for x in PAGES if x["kind"] == "calc" and f'/{x["slug"]}/' in body_post), None)
            rel = ([tool] if tool else []) + [x for x in PAGES if x["kind"] == "ex" and x is not p and x["pub"] == p["pub"]][:2]
        else:
            rel = [x for x in PAGES if x is not p and x["kind"] != "mat"][:3]
        extra = ""
        if p["slug"] == "simulados/engenharia-mecanica-petrobras":
            body_post = banner_cnp("Terminou o simulado? Treine com 100 questões inéditas", "Caderno Cai na Prova: 100 questões no estilo Cesgranrio, cada uma com resolução e a pegadinha explicada. Nenhuma repete as do site.") + body_post
        if p["kind"] in ("sim", "mat", "ex") and os.path.exists(f"{SRC}/produto/config.json"):
            extra += ('<section class="rel"><a href="/cai-na-prova/" style="display:flex;gap:18px;align-items:center;background:#0f2742;color:#fff;border-radius:14px;padding:18px 22px;text-decoration:none">'
                      '<img src="/img/cai-na-prova-600.jpg" alt="" width="96" height="96" style="border-radius:10px;flex:none">'
                      '<div><b style="font-size:1.1rem;color:#fff">Quer mais 100 questões inéditas, resolvidas?</b><br><span style="color:#c9d6e6">Caderno Cai na Prova: Engenharia Mecânica no estilo Cesgranrio, com resolução e pegadinha de cada questão. Teste 5 questões grátis.</span>'
                      '<br><span style="color:#f9a24b;font-weight:700">Ver o caderno →</span></div></a></section>')
        if p["kind"] == "sim":
            extra += '<section class="rel"><h2 class="sec-t">Estude por matéria</h2><p>' + " · ".join(f'<a href="/{x["slug"]}/">{x["short"].replace("Questões de ","")}</a>' for x in mats) + '</p></section>'
        body = (f'<div class="wrap"><nav class="crumb" aria-label="Você está em"><a href="/">Início</a> › <a href="{sec[0]}">{sec[1]}</a></nav>'
                f'<article><h1>{p["title"]}</h1><div class="meta">Publicado em {fmt_date(p["date"])} · {p["tag"]}</div>'
                f'<img class="cover{" mat" if p["kind"] == "mat" else ""}" src="/img/{p["img"]}" alt="{html.escape(p["title"])}" width="1200" height="630" fetchpriority="high">'
                f'{body_post}</article>{extra}'
                f'<section class="rel"><h2 class="sec-t">Veja também</h2><div class="grid">{"".join(card(x) for x in rel)}</div></section></div>')
        ld = [
            {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "description": p["desc"],
             "image": f'{DOMAIN}/img/{p["img"]}', "datePublished": p["date"], "dateModified": TODAY, "inLanguage": "pt-BR",
             "author": {"@type": "Organization", "name": SITE, "url": DOMAIN},
             "publisher": {"@type": "Organization", "name": SITE, "logo": {"@type": "ImageObject", "url": f"{DOMAIN}/img/logo-512.png"}},
             "mainEntityOfPage": DOMAIN + path},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMAIN + "/"},
                {"@type": "ListItem", "position": 2, "name": sec[1], "item": DOMAIN + sec[0]},
                {"@type": "ListItem", "position": 3, "name": p["short"], "item": DOMAIN + path}]},
        ]
        if p["kind"] == "calc":
            ld.append({"@context": "https://schema.org", "@type": "WebApplication", "name": p["short"], "url": DOMAIN + path,
                       "applicationCategory": "EngineeringApplication", "operatingSystem": "Any", "inLanguage": "pt-BR",
                       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"}})
        write(path, layout(path=path, title=p["title"], desc=p["desc"], body=body, img=p["img"], active=sec[0], jsonld=ld))
        urls.append((path, p["date"]))

    # Listagens
    for path, h, intro, items in [
        ("/calculadoras/", "Calculadoras de engenharia", "Ferramentas gratuitas que funcionam direto no navegador, no computador ou no celular, sem cadastro. Cada uma traz a fórmula, a norma aplicável e um exemplo resolvido.", calcs),
        ("/simulados/", "Simulados para concursos de engenharia", f"{NQ} questões inéditas de Engenharia Mecânica no estilo das bancas, com resolução comentada, cronômetro e painel de desempenho por matéria. Seu progresso fica salvo no navegador, sem cadastro.", sims + mats_all)]:
        if path == "/calculadoras/":
            grupos = ""
            for area, tags in AREAS:
                its = [x for x in items if x["tag"] in tags]
                if its: grupos += f'<h2 class="sec-t">{area}</h2><div class="grid">{"".join(card(x) for x in its)}</div>'
            resto = [x for x in items if not any(x["tag"] in t for _, t in AREAS)]
            if resto: grupos += f'<h2 class="sec-t">Outras</h2><div class="grid">{"".join(card(x) for x in resto)}</div>'
            body = f'<div class="wrap"><nav class="crumb"><a href="/">Início</a></nav><h1>{h}</h1><p>{intro}</p>{grupos}</div>'
        else:
            body = f'<div class="wrap"><nav class="crumb"><a href="/">Início</a></nav><h1>{h}</h1><p>{intro}</p><div class="grid">{"".join(card(x) for x in items)}</div></div>'
        write(path, layout(path=path, title=h, desc=intro, body=body, active=path))
        urls.append((path, TODAY))

    intro = "Exercícios resolvidos passo a passo para quem está na faculdade e questões no estilo das bancas para quem estuda para concursos. Cada um tem figura, vídeo curto com a resolução narrada e a calculadora para conferir o resultado."
    body = (f'<div class="wrap"><nav class="crumb"><a href="/">Início</a></nav><h1>Exercícios resolvidos de engenharia</h1><p>{intro}</p>'
            f'<h2 class="sec-t">Para a faculdade</h2><div class="grid">{"".join(card(x) for x in exs if x["pub"] != "concurso")}</div>'
            f'<h2 class="sec-t">Cai na prova: concursos</h2><div class="grid">{"".join(card(x) for x in exs if x["pub"] == "concurso")}</div>'
            f'<p class="note">Novos exercícios toda semana. Siga o <a href="{IG}" target="_blank" rel="noopener">@ferramentasdoengenheiro</a> para receber os vídeos.</p></div>')
    write("/exercicios/", layout(path="/exercicios/", title="Exercícios resolvidos de engenharia", desc=intro, body=body, active="/exercicios/"))
    urls.append(("/exercicios/", TODAY))

    # Home
    def _mn(x): return x["short"].replace("Questões de ", "")
    mats_o = sorted(mats_all, key=lambda x: ORDEM.index(_mn(x)) if _mn(x) in ORDEM else 99)
    nmax = max(x["n"] for x in mats_o)
    hq = "".join(f'<a href="/{x["slug"]}/"><span class="ix mono">{i:02d}</span><span class="nm">{_mn(x)}</span>'
                 f'<span class="ct"><i style="--p:{x["n"]/nmax:.2f}"></i>{x["n"]} questões</span><span class="ar" aria-hidden="true">→</span></a>'
                 for i, x in enumerate(mats_o, 1))
    def hk(x, tag=None):
        return (f'<a href="/{x["slug"]}/"><div class="im"><img src="/img/{x["img"]}" alt="" width="1200" height="630" loading="lazy"></div>'
                f'<div class="tx"><span class="mono">{tag or x["tag"]}</span><b>{x["short"]}</b><p>{x["card"]}</p></div></a>')
    def _th(x):
        t = "home/" + x["img"].rsplit(".", 1)[0] + "-t.jpg"
        return t if os.path.exists(f"{OUT}/img/{t}") else x["img"]
    hc = "".join(f'<a href="/{x["slug"]}/"><img src="/img/{_th(x)}" alt="" width="88" height="56" loading="lazy"><span><small>{x["tag"]}</small><b>{x["short"]}</b></span></a>' for x in calcs)
    sim = sims[0]
    cnp = ""
    if os.path.exists(f"{SRC}/produto/config.json"):
        preco = json.load(open(f"{SRC}/produto/config.json")).get("preco", "")
        cnp = (f'<a class="pn d" href="/cai-na-prova/"><div class="cv"><img src="/img/cai-na-prova-600.jpg" alt="" width="104" height="104" loading="lazy">'
               f'<div><span class="mono">Caderno em PDF</span><h3 style="margin-top:8px">Cai na Prova</h3></div></div>'
               f'<div class="tx"><p>100 questões inéditas de Engenharia Mecânica, resolvidas passo a passo, organizadas pelo que mais cai na Cesgranrio.</p>'
               f'<ul class="bl"><li>PDF de 60 páginas, para ler no celular ou imprimir</li><li>Resolução passo a passo e a pegadinha de cada alternativa</li><li>Acesso imediato, com garantia de 7 dias da Hotmart</li></ul>'
               f'<div class="pr"><b>R$ {preco}</b><small>pagamento único</small></div>'
               f'<span class="go">Ver 5 questões de amostra <span aria-hidden="true">→</span></span></div></a>')
    body = f"""<section class="hx"><div class="hx-c"><div class="hx-g"><div>
<p class="hx-eb mono"><i></i>Engenharia mecânica · grátis · sem cadastro</p>
<h1>Calculadoras e simulados para <em>engenheiros</em></h1>
<div class="hx-dim" aria-hidden="true"><i></i><span class="mono">{NQ} questões · {len(calcs)} calculadoras</span><i></i></div>
<p class="hx-ld"><b>{NQ} questões de Engenharia Mecânica</b> com resolução comentada, no estilo das bancas de concurso, e calculadoras com fórmula aberta para o dia a dia de projeto, orçamento e obra.</p>
<div class="hx-ct"><a class="btn" href="/simulados/">Treinar {NQ} questões <span aria-hidden="true">→</span></a><a class="btn sec" href="/calculadoras/">Ver calculadoras</a></div>
</div>
<figure class="hx-art"><img src="/img/hero-inicio.jpg" alt="Ilustração isométrica de estrutura metálica, tubulação com bomba e válvulas, calculadora, paquímetro e desenhos técnicos" width="1376" height="768" fetchpriority="high"><span class="hx-k a mono">A1</span><span class="hx-k b mono">Folha 01/01</span></figure>
</div>
<div class="hx-st"><div><b>{NQ}</b><span class="mono">Questões resolvidas</span></div><div><b>{len(mats_o)}</b><span class="mono">Matérias</span></div><div><b>{len(calcs)}</b><span class="mono">Calculadoras</span></div><div><b>0</b><span class="mono">Cadastros</span></div></div>
</div></section>

<section class="hs"><div class="hx-c">
<div class="hs-h" data-rv><div><span class="mono">01 — Banco de questões</span><h2>Treine pela matéria que mais pesa na sua prova</h2></div>
<p>Cronômetro, painel de desempenho e resolução comentada em cada questão. Para revisar a teoria antes, veja os <a href="/resumos/">resumos com fórmulas e figuras <span aria-hidden="true">→</span></a></p></div>
<nav class="hq" data-rv aria-label="Questões por matéria">{hq}</nav>
</div></section>

<section class="hs"><div class="hx-c">
<div class="hs-h" data-rv><div><span class="mono">02 — Prova completa</span><h2>Simule o dia da prova</h2></div>
<p>As matérias misturadas, no ritmo e no estilo da Cesgranrio, com o resultado separado por assunto.</p></div>
<div class="hf" data-rv><a class="pn l" href="/{sim["slug"]}/"><div class="im"><img src="/img/home/simulado-mecanica-p.jpg" alt="" width="1200" height="560" loading="lazy"></div>
<div class="tx"><span class="mono">Simulado grátis</span><h3>{sim["short"]}</h3><p>{sim["card"]}</p><span class="go">Começar o simulado <span aria-hidden="true">→</span></span></div></a>{cnp}</div>
</div></section>

<section class="hs"><div class="hx-c">
<div class="hs-h" data-rv><div><span class="mono">03 — Exercícios resolvidos</span><h2>Do enunciado à resposta, passo a passo</h2></div>
<p>Cada exercício tem figura cotada, vídeo curto com a resolução e a calculadora para conferir.</p></div>
<div class="hk" data-rv>{hk(exs[0])}{hk(exs[5])}{hk(exs[2])}</div>
<a class="lk" href="/exercicios/">Ver todos os exercícios <span aria-hidden="true">→</span></a>
</div></section>

<section class="hs"><div class="hx-c">
<div class="hs-h" data-rv><div><span class="mono">04 — Calculadoras</span><h2>As contas do dia a dia, com a norma ao lado</h2></div>
<p>Pintura, elétrica, estruturas, hidráulica, elementos de máquinas e NR-13. Todas mostram o método e um exemplo resolvido.</p></div>
<nav class="hc" data-rv aria-label="Calculadoras">{hc}</nav>
</div></section>

<section class="hs"><div class="hx-c">
<div class="hs-h" data-rv><div><span class="mono">05 — Como trabalhamos</span><h2>Feito para conferir, não só para usar</h2></div></div>
<div class="hp" data-rv><div><span class="mono">Fórmula aberta</span><b>Você vê o método</b><p>Toda ferramenta mostra a equação, as unidades e um exemplo resolvido, para você conferir o resultado.</p></div>
<div><span class="mono">Norma citada</span><b>Com a fonte ao lado</b><p>NBR, NR, ASME e ISO indicadas onde se aplicam. As contas das questões são verificadas em código.</p></div>
<div><span class="mono">Privacidade</span><b>Seus dados ficam com você</b><p>Os valores digitados e o histórico dos simulados ficam só no seu navegador. Nada é enviado para nós.</p></div></div>
</div></section>
<div class="hend"></div>"""
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": DOMAIN + "/", "inLanguage": "pt-BR"},
          {"@context": "https://schema.org", "@type": "Organization", "name": SITE, "url": DOMAIN + "/", "logo": f"{DOMAIN}/img/logo-512.png", "sameAs": [IG, YT, LI, FB]}]
    write("/", layout(path="/", title=SITE, page_title=f"{SITE}: calculadoras e simulados de engenharia grátis",
                      desc=f"{NQ} questões grátis de Engenharia Mecânica com resolução comentada para concursos, e calculadoras gratuitas de engenharia (tinta, queda de tensão, peso de aço, perda de carga).",
                      body=body, active="/", jsonld=ld, bodycls="hm"))
    urls.append(("/", TODAY))

    # Páginas institucionais
    sobre = clean_post(open(f"{ROOT}/pg-sobre.html", encoding="utf-8").read())
    sobre += f"""<div style="max-width:860px;margin:0 auto">
<h2>Quem faz</h2>
<p>O Ferramentas do Engenheiro é feito por <b>João Marcos, engenheiro mecânico</b>. O site começou com as calculadoras do dia a dia e hoje reúne também {NQ} questões inéditas para concursos de Engenharia Mecânica, resumos com fórmulas e figuras e vídeos que explicam a teoria por trás das questões.</p>
<h2>Como as questões são feitas</h2>
<ul>
<li><b>Inéditas.</b> Todas as questões são escritas para o site, no estilo das provas da Cesgranrio. Nenhuma é cópia de prova oficial.</li>
<li><b>Contas conferidas.</b> Em toda questão numérica, a resposta é calculada em código, com as unidades, antes de entrar no site. As alternativas erradas vêm dos erros mais comuns (unidade trocada, raio no lugar do diâmetro, fórmula da situação errada).</li>
<li><b>Resolução comentada.</b> Cada questão explica o caminho e aponta a pegadinha.</li>
<li><b>Correções.</b> Se achar um erro, mande o código da questão pela página de <a href="/contato/">contato</a>. A correção entra assim que conferida.</li>
</ul></div>"""
    priv = clean_post(open(f"{ROOT}/pg-privacidade.html", encoding="utf-8").read())
    priv = (priv.replace("o blog Ferramentas do Engenheiro (ferramentasdoengenheiro.blogspot.com)", "o site Ferramentas do Engenheiro (ferramentasdoengenheiro.com)")
                .replace("coletados de forma automática pela plataforma Blogger e por ferramentas de estatística do Google", "coletados de forma automática pela hospedagem do site e por ferramentas de estatística do Google")
                .replace("Este blog é hospedado no Blogger, do Google, e pode exibir", "Este site pode exibir")
                .replace("Formulário de contato e comentários", "Mensagens de contato")
                .replace("ou um comentário", "")
                .replace("blog", "site"))
    priv = priv.replace("são processados apenas no seu navegador", "são processados apenas no seu navegador") + \
        '<div style="max-width:860px;margin:0 auto"><h2>Histórico dos simulados</h2><p>O desempenho nos simulados (questões respondidas, acertos e tempo) fica salvo apenas no armazenamento local do seu navegador (localStorage). Ele não é enviado para nós. Você pode apagá-lo a qualquer momento pelo botão "Zerar histórico" no simulado ou limpando os dados do navegador.</p></div>'
    contato = f"""<div style="max-width:860px;margin:0 auto">
<p>Quer sugerir uma nova calculadora, avisar sobre um erro ou falar sobre parcerias? Fale com a gente pelo <a href="{IG}" target="_blank" rel="noopener"><b>Instagram @ferramentasdoengenheiro</b></a>, por mensagem direta.</p>
<h2>Ao relatar um erro, informe</h2>
<ul><li>o link da ferramenta ou o código da questão (por exemplo, MEC-T01);</li><li>os valores que você digitou;</li><li>o resultado que apareceu e o que você esperava, com a fonte (norma, catálogo ou tabela), se tiver.</li></ul>
<p>Respondemos assim que possível, normalmente em alguns dias úteis.</p></div>"""
    termos = """<div style="max-width:860px;margin:0 auto">
<p>Ao usar o Ferramentas do Engenheiro (ferramentasdoengenheiro.com) você concorda com estes termos. Eles valem para as calculadoras, os simulados, as questões, os resumos e os vídeos do site.</p>
<h2>Uso do conteúdo</h2>
<p>O conteúdo é gratuito para estudo pessoal. Você pode compartilhar links das páginas à vontade. Não é permitido copiar as questões, as resoluções, os resumos ou as figuras para revender, nem publicá-los em outro site ou material sem autorização.</p>
<h2>Questões e simulados</h2>
<p>As questões são inéditas, elaboradas pelo Ferramentas do Engenheiro para treino, no estilo das provas da Cesgranrio. Elas não são oficiais e o site não tem vínculo com a Cesgranrio, a Petrobras, a Transpetro ou qualquer banca ou empresa. Nomes de concursos e empresas aparecem apenas para indicar o tipo de prova.</p>
<h2>Calculadoras e resultados</h2>
<p>As calculadoras e as resoluções são conferidas com cuidado, mas servem para estudo e estimativas. Em projetos reais, confira os resultados com as normas técnicas, os catálogos dos fabricantes e um profissional habilitado. O Ferramentas do Engenheiro não se responsabiliza por decisões tomadas apenas com base no site.</p>
<h2>Erros e correções</h2>
<p>Se encontrar um erro, avise pela página de <a href="/contato/">contato</a>, informando o código da questão ou o link da ferramenta. Corrigimos assim que possível.</p>
<h2>Produtos pagos</h2>
<p>Produtos digitais vendidos pelo site são processados pela Hotmart, que cuida do pagamento, do acesso e do reembolso, conforme as condições mostradas na página de compra.</p>
<h2>Publicidade e privacidade</h2>
<p>O site pode exibir anúncios do Google e usa ferramentas de estatística. Veja como tratamos dados e cookies na <a href="/privacidade/">Política de Privacidade</a>.</p>
<h2>Mudanças</h2>
<p>Estes termos podem ser atualizados. A versão em vigor é sempre a publicada nesta página.</p>
<p style="color:#5a6575;font-size:.9rem">Última atualização: 4 de dezembro de 2026.</p></div>"""
    busca = """<div style="max-width:860px;margin:0 auto">
<p>Procure entre todas as questões do site pelo assunto, por uma palavra do enunciado ou pelo código (por exemplo, NPSH, Mohr, Rankine, MEC-T01).</p>
<input id="q" type="search" placeholder="Digite um assunto: NPSH, flambagem, entropia..." autocomplete="off" style="width:100%;font-size:1.05rem;padding:14px 16px;border:2px solid #0f2742;border-radius:12px;margin:6px 0 4px">
<p id="info" style="color:#5a6575;font-size:.9rem;margin:6px 0 12px"></p>
<div id="res"></div></div>
<script>
(function(){var D=[],q=document.getElementById('q'),R=document.getElementById('res'),I=document.getElementById('info');
var n=function(s){return (s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()};
var e=function(s){return s.replace(/[&<>]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})};
function go(){var t=n(q.value).trim();if(t.length<2){R.innerHTML='';I.textContent=D.length?D.length+' questões para pesquisar.':'';return}
var ws=t.split(/\s+/),out=[];for(var k=0;k<D.length;k++){var x=D[k],h=x._h;var ok=true,sc=0;for(var j=0;j<ws.length;j++){var p=h.indexOf(ws[j]);if(p<0){ok=false;break}sc+=(x._a.indexOf(ws[j])>=0?3:0)+(x._i.indexOf(ws[j])>=0?5:0)+1}if(ok)out.push([sc,x])}
out.sort(function(a,b){return b[0]-a[0]});I.textContent=out.length+(out.length==1?' questão encontrada':' questões encontradas')+(out.length>40?' (mostrando 40)':'');
R.innerHTML=out.slice(0,40).map(function(o){var x=o[1];return '<a href="'+x.u+'" style="display:block;text-decoration:none;color:#1c2430;border:1px solid #dde3ea;border-radius:12px;padding:12px 14px;margin:0 0 10px"><b style="color:#0f2742">'+e(x.a||x.m)+'</b> <span style="color:#5a6575;font-size:.85rem">· '+e(x.m)+' · '+x.i+'</span><br><span style="font-size:.95rem">'+e(x.e)+(x.e.length>=220?'…':'')+'</span></a>'}).join('')}
fetch('/busca/index.json').then(function(r){return r.json()}).then(function(d){D=d;for(var k=0;k<D.length;k++){var x=D[k];x._a=n(x.a);x._i=n(x.i);x._h=n(x.a+' '+x.m+' '+x.e+' '+x.i)}var p=new URLSearchParams(location.search).get('q');if(p)q.value=p;go()});
q.addEventListener('input',go);})();
</script>"""
    os.makedirs(OUT + "/busca", exist_ok=True)
    shutil.copy(f"{SRC}/posts/busca.json", OUT + "/busca/index.json")
    for path, h, d, b in [("/sobre/", "Sobre o Ferramentas do Engenheiro", "Quem somos e como as calculadoras e os simulados do Ferramentas do Engenheiro são feitos.", sobre),
                          ("/contato/", "Contato", "Fale com o Ferramentas do Engenheiro: sugestões de calculadoras, correções e parcerias.", contato),
                          ("/privacidade/", "Política de Privacidade", "Como o Ferramentas do Engenheiro trata dados, cookies e publicidade, de acordo com a LGPD.", priv),
                          ("/termos/", "Termos de Uso", "Termos de uso do Ferramentas do Engenheiro: uso do conteúdo, questões inéditas, calculadoras e produtos.", termos),
                          ("/busca/", "Buscar questões", "Busque entre todas as questões de Engenharia Mecânica do site por assunto, palavra do enunciado ou código.", busca)]:
        write(path, layout(path=path, title=h, desc=d, body=f'<div class="wrap"><nav class="crumb"><a href="/">Início</a></nav><h1>{h}</h1>{b}</div>', active=path))
        urls.append((path, TODAY))

    import importlib.util
    spec = importlib.util.spec_from_file_location("build_en", f"{SRC}/en/build_en.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    urls += m.build_en(sys.modules[__name__])
    spec = importlib.util.spec_from_file_location("build_produto", f"{SRC}/produto/build_produto.py"); mp = importlib.util.module_from_spec(spec); spec.loader.exec_module(mp)
    urls += mp.build(sys.modules[__name__])
    spec = importlib.util.spec_from_file_location("resumos_build", f"{SRC}/resumos_build.py"); mr = importlib.util.module_from_spec(spec); spec.loader.exec_module(mr)
    urls += mr.build(sys.modules[__name__])
    spec = importlib.util.spec_from_file_location("revisao_build", f"{SRC}/revisao_build.py"); mv = importlib.util.module_from_spec(spec); spec.loader.exec_module(mv)
    urls += mv.build(sys.modules[__name__])
    spec = importlib.util.spec_from_file_location("resolucao_build", f"{SRC}/resolucao_build.py"); mres = importlib.util.module_from_spec(spec); spec.loader.exec_module(mres); urls += mres.build(sys.modules[__name__])
    spec = importlib.util.spec_from_file_location("radar_build", f"{SRC}/radar_build.py"); mrd = importlib.util.module_from_spec(spec); spec.loader.exec_module(mrd)
    urls += mrd.build(sys.modules[__name__])

    # 404, sitemap, robots, CNAME
    open(OUT + "/404.html", "w").write(layout(path="/404.html", title="Página não encontrada", desc="Página não encontrada.", noindex=True,
        body='<div class="wrap"><h1>Página não encontrada</h1><p>O endereço pode ter mudado. Veja as <a href="/calculadoras/">calculadoras</a> e os <a href="/simulados/">simulados</a>.</p></div>'))
    sm = "".join(f"<url><loc>{DOMAIN}{u}</loc><lastmod>{d}</lastmod></url>" for u, d in urls)
    open(OUT + "/sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    open(OUT + "/robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    open(OUT + "/ads.txt", "w").write("google.com, pub-9800534934394753, DIRECT, f08c47fec0942fa0\n")
    open(OUT + "/CNAME", "w").write("ferramentasdoengenheiro.com\n")
    open(OUT + "/.nojekyll", "w").write("")
    open(OUT + "/google8c5e0565b8eec656.html", "w").write("google-site-verification: google8c5e0565b8eec656.html")
    print(len(urls), "páginas")

if __name__ == "__main__":
    build()
