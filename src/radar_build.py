# -*- coding: utf-8 -*-
"""Radar da Engenharia (desde 04/12/2026): /radar/ e uma página por edição, com o vídeo do YouTube."""

EDICOES = [{
 "slug": "2026-12-04-guindaste-14000-t-brenner-data-center-flutuante", "data": "2026-12-04", "data_br": "04/12/2026", "n": 1,
 "titulo": "Radar #1: guindaste de 14.000 t, túnel a 1 km e data center que flutua",
 "desc": "As notícias de engenharia da semana explicadas com a conta: guindaste em anel de 14.000 t da XCMG, fim da escavação do Brenner, data center flutuante da Samsung Heavy, FPSO Errea Wittu e Sandvik compra a Del Rey (MG).",
 "yt": "iin0A4uDtiQ", "img": "radar-01.jpg",
 "itens": [
  {"cor": "#8E4EC6", "mat": "Resistência dos Materiais", "slug": "questoes-de-resistencia-dos-materiais", "t": "1:22",
   "tit": "O maior guindaste em anel já construído levanta 14.000 t",
   "oque": "A XCMG apresentou na China um guindaste em anel, feito com a Sinopec, formado por duas unidades de 7.000 t que trabalham juntas. O recordista anterior, o Big Carl, levanta 5.000 t. O momento máximo de carga é de 700.000 t·m.",
   "porque": "Módulos de plataforma, reatores e torres de refinaria ficam cada vez maiores. Quanto maior a peça içada inteira, menos solda e montagem no campo.",
   "conta": "M = F · d → d = 700.000 t·m ÷ 14.000 t = <b>50 m</b>: na carga máxima, a peça pode ficar a até 50 m do centro de giro.",
   "fontes": [("Equipment World", "https://www.equipmentworld.com/"), ("NEI Magazine", "https://www.neimagazine.com/news/china-rolls-out-mega-crane/"), ("XCMG / PR Newswire", "https://www.prnewswire.com/news-releases/xcmg-unveils-worlds-first-14-000-ton-ring-crane-redefining-ultra-heavy-lifting-302862635.html")]},
  {"cor": "#3E63DD", "mat": "Elementos de Máquinas", "slug": "questoes-de-elementos-de-maquinas", "t": "1:19",
   "tit": "A tuneladora Olga termina a escavação do Túnel de Base do Brenner",
   "oque": "Em 24/11/2026, a tuneladora Olga chegou ao fim do trecho austríaco e encerrou a escavação mecânica do Brenner, entre a Áustria e a Itália, que será o túnel ferroviário mais longo do mundo (64 km). A máquina, da Herrenknecht, tem cerca de 180 m, 2.700 t e cabeça de corte de 10,37 m. Ela escavou 7,67 km a mais de 1.000 m de profundidade.",
   "porque": "",
   "conta": "P = T · ω → ω = 4.550 kW ÷ 26.400 kN·m = 0,172 rad/s ≈ <b>1,6 rpm</b> no torque máximo: devagar e com força enorme, como se corta rocha.",
   "fontes": [("International Railway Journal", "https://www.railjournal.com/infrastructure/final-tbm-breaks-through-on-brenner-base-tunnel/"), ("ingenieur.de", "https://www.ingenieur.de/"), ("BBT SE", "https://www.bbt-se.com/en/project-progress/tunnel-boring-machines/tbm-olga/")]},
  {"cor": "#F76B15", "mat": "Transferência de Calor", "slug": "questoes-de-transferencia-de-calor", "t": "2:27",
   "tit": "Samsung Heavy quer levar data centers para a água",
   "oque": "A Samsung Heavy Industries, estaleiro coreano, prepara um data center flutuante de grande porte num rio do Texas (EUA): duas unidades de 50 MW, ligadas à rede elétrica e resfriadas com a água do rio. O projeto ainda não existe fisicamente; a empresa mostrou uma maquete numa feira.",
   "porque": "Temos muitos rios e muita demanda nova por data centers. A conta da vazão de resfriamento vale aqui também.",
   "conta": "Q = ṁ · c · ΔT → ṁ = 100.000 kW ÷ (4,186 kJ/kg·K × 5 K) ≈ <b>4.800 kg/s ≈ 4,8 m³/s</b>. O ΔT de 5 °C é suposição nossa; com 10 °C, a vazão cai para ≈ 2,4 m³/s.",
   "fontes": [("Interesting Engineering", "https://interestingengineering.com/innovation/worlds-first-floating-data-center"), ("Samsung Heavy Industries", "https://www.samsungshi.com/En/Notice_news.aspx")]},
  {"cor": "#0090FF", "mat": "Mecânica dos Fluidos", "slug": "questoes-de-mecanica-dos-fluidos", "t": "3:32",
   "tit": "FPSO Errea Wittu começa a produzir na Guiana",
   "oque": "A ExxonMobil começou a produzir no campo de Uaru, na Guiana, pelo FPSO Errea Wittu, construído pela MODEC: é o 5.º do bloco Stabroek. A meta é chegar a 250.000 barris por dia no início de 2027; o navio guarda 2 milhões de barris e está numa lâmina d'água de 1.690 m.",
   "porque": "O casco é da mesma série do FPSO Bacalhau, que opera no pré-sal: é a engenharia em que a Petrobras trabalha.",
   "conta": "250.000 bbl/d × 0,159 m³ ÷ 86.400 s ≈ <b>0,46 m³/s</b> · 2.000.000 ÷ 250.000 = <b>8 dias</b> de armazenamento · p = ρgh = 1.025 × 9,81 × 1.690 ≈ <b>170 bar</b> no fundo.",
   "fontes": [("MODEC", "https://www.modec.com/news/2026/20261117_pr_Uaru-FirstOil.html"), ("World Oil", "https://www.worldoil.com/"), ("Baird Maritime", "https://www.bairdmaritime.com/")]},
  {"cor": "#00A2C7", "mat": "Máquinas de Fluxo", "slug": "questoes-de-maquinas-de-fluxo", "t": "4:37",
   "tit": "Sandvik compra a Del Rey Minerals, de Itabirito (MG)",
   "oque": "A sueca Sandvik assinou acordo, em 25/11/2026, para comprar a Del Rey Minerals, de Itabirito (MG), que tem cerca de 500 funcionários e fabrica peças de desgaste para mineração: partes de bombas de polpa, hidrociclones, válvulas e tubos. A conclusão está prevista para o início de 2027.",
   "porque": "",
   "conta": "P = ρ · g · Q · H ÷ η, com Q = 0,5 m³/s, H = 30 m e η = 70% (suposições nossas): água ≈ <b>210 kW</b>; polpa de 1.500 kg/m³ ≈ <b>315 kW</b>, 50% a mais, e com areia desgastando o rotor.",
   "fontes": [("Sandvik", "https://www.home.sandvik/en/news-and-media/news/2026/11/sandvik-to-acquire-brazilian-mining-wear-and-spare-parts-manufacturer-del-rey-minerals/"), ("Mining Technology", "https://www.mining-technology.com/")]},
 ]}]

CSS = """<style>
.rd-v{position:relative;padding-top:56.25%;border-radius:14px;overflow:hidden;background:#0b1a33;margin:14px 0 6px}
.rd-v iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.rd-it{border-left:6px solid var(--c);padding:2px 0 4px 16px;margin:26px 0}
.rd-it h2{margin:0 0 6px}.rd-chip{display:inline-block;background:var(--c);color:#fff;font-weight:700;font-size:.8rem;border-radius:999px;padding:3px 10px;margin-bottom:6px}
.rd-conta{background:#f4f7fb;border:1px solid #dde3ea;border-radius:10px;padding:10px 14px;margin:8px 0}
.rd-f{font-size:.85rem;color:#5a6575}.rd-card{display:flex;gap:16px;align-items:center;border:1px solid #dde3ea;border-radius:14px;padding:12px;text-decoration:none;color:#0f2742;margin:12px 0}
.rd-card img{width:220px;border-radius:10px}@media(max-width:640px){.rd-card{flex-direction:column;align-items:flex-start}.rd-card img{width:100%}}
</style>"""


def pagina(B, e):
    path = f"/radar/{e['slug']}/"
    its = []
    for it in e["itens"]:
        bras = f"<p><b>Por que importa no Brasil:</b> {it['porque']}</p>" if it["porque"] else ""
        fts = " · ".join(f'<a href="{u}" rel="nofollow noopener" target="_blank">{n}</a>' for n, u in it["fontes"])
        its.append(f'<section class="rd-it" style="--c:{it["cor"]}"><span class="rd-chip">{it["mat"]}</span><h2>{it["tit"]}</h2>'
                   f'<p>{it["oque"]}</p>{bras}<div class="rd-conta"><b>A conta:</b> {it["conta"]}</div>'
                   f'<p><b>Cai na prova?</b> Cai. Treine com as <a href="/simulados/{it["slug"]}/">questões de {it["mat"]} com resolução</a>.</p>'
                   f'<p class="rd-f">Fontes: {fts}</p></section>')
    body = f"""{CSS}<div class="wrap"><nav class="crumb"><a href="/">Início</a> › <a href="/radar/">Radar da Engenharia</a></nav>
<h1>{e['titulo']}</h1>
<p><b>Radar da Engenharia #{e['n']}</b> · {e['data_br']}. As notícias de engenharia do mundo explicadas com a conta, e no fim de cada uma: cai na prova?</p>
<div class="rd-v"><iframe src="https://www.youtube-nocookie.com/embed/{e['yt']}" title="{e['titulo']}" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>
<p class="rd-f">Fotos no vídeo: divulgação de XCMG, BBT SE, Samsung Heavy Industries e MODEC. Diagramas e animações próprios. Valores marcados como suposição não vêm das fontes.</p>
{''.join(its)}
<p>Quer receber o próximo Radar? Inscreva-se no canal <a href="https://www.youtube.com/@ferramentasdoengenheiro" rel="noopener" target="_blank">Ferramentas do Engenheiro no YouTube</a>.</p></div>"""
    ld = [{"@context": "https://schema.org", "@type": "VideoObject", "name": e["titulo"], "description": e["desc"],
           "thumbnailUrl": f"{B.DOMAIN}/img/{e['img']}", "uploadDate": e["data"] + "T14:45:00-03:00",
           "contentUrl": f"https://www.youtube.com/watch?v={e['yt']}", "embedUrl": f"https://www.youtube.com/embed/{e['yt']}"},
          {"@context": "https://schema.org", "@type": "NewsArticle", "headline": e["titulo"], "datePublished": e["data"],
           "image": [f"{B.DOMAIN}/img/{e['img']}"], "author": {"@type": "Person", "name": "João Marcos"},
           "publisher": {"@type": "Organization", "name": "Ferramentas do Engenheiro"}}]
    B.write(path, B.layout(path=path, title=e["titulo"], desc=e["desc"], body=body, img=e["img"], active="/radar/", jsonld=ld))
    return path


def build(B):
    urls = []
    cards = []
    for e in EDICOES:
        p = pagina(B, e); urls.append((p, e["data"]))
        cards.append(f'<a class="rd-card" href="{p}"><img src="/img/{e["img"]}" alt="{e["titulo"]}" loading="lazy"><div><b>{e["titulo"]}</b><br><span class="rd-f">{e["data_br"]} · {e["desc"]}</span></div></a>')
    body = f"""{CSS}<div class="wrap"><h1>Radar da Engenharia</h1>
<p>Toda semana, as notícias de engenharia do mundo trazidas para o Brasil e explicadas com a conta: guindastes, túneis, plataformas, usinas e fábricas. No fim de cada notícia, a matéria de concurso que ela cobra e as questões para treinar.</p>
{''.join(cards)}
<p>Os vídeos ficam no canal <a href="https://www.youtube.com/@ferramentasdoengenheiro" rel="noopener" target="_blank">Ferramentas do Engenheiro</a>, na playlist Radar da Engenharia.</p></div>"""
    B.write("/radar/", B.layout(path="/radar/", title="Radar da Engenharia: notícias de engenharia explicadas com a conta",
            desc="Toda semana, as notícias de engenharia do mundo explicadas com a conta e ligadas às matérias de concurso de Engenharia Mecânica.",
            body=body, img=EDICOES[0]["img"], active="/radar/"))
    urls.append(("/radar/", EDICOES[0]["data"]))
    return urls
