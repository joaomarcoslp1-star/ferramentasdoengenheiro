# -*- coding: utf-8 -*-
"""Resumos versão 2 (04/12/2026): fórmulas escritas como na prova (KaTeX), uma por cartão,
com o significado de cada letra, e figuras explicativas (SVG) por matéria.
Piloto: Resistência dos Materiais. Matérias sem entrada aqui continuam no formato antigo (resumos.py).

fx:   (nome, fórmula em LaTeX, "onde ..." curto)
figs: (svg, legenda)
hero: imagem realista do topo (em /img/)
"""

C = "#8E4EC6"
T = 'font-family="Inter,Arial,sans-serif"'


def _svg(w, h, body):
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" {T} font-size="13" fill="#1c2430">'
            f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{C}"/></marker>'
            f'<marker id="ak" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="#1c2430"/></marker></defs>{body}</svg>')


def _torcao():
    cx, cy, r = 105, 115, 80
    b = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f1ecf8" stroke="#1c2430" stroke-width="2"/>'
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx + r}" y2="{cy}" stroke="#1c2430" stroke-width="1.5" stroke-dasharray="4 3"/>'
    for k in range(1, 5):
        x = cx + k * r / 4; L = 13 * k
        b += f'<line x1="{x:.0f}" y1="{cy}" x2="{x:.0f}" y2="{cy - L}" stroke="{C}" stroke-width="2.5" marker-end="url(#ah)"/>'
    b += f'<line x1="{cx}" y1="{cy}" x2="{cx + r}" y2="{cy - 52}" stroke="{C}" stroke-width="1.5" stroke-dasharray="3 3"/>'
    b += f'<circle cx="{cx}" cy="{cy}" r="4" fill="#1c2430"/>'
    b += f'<path d="M{cx - 30},{cy + 55} A 62 62 0 0 0 {cx + 30},{cy + 55}" fill="none" stroke="#1c2430" stroke-width="2" marker-end="url(#ak)"/>'
    b += f'<text x="{cx}" y="{cy + 108}" text-anchor="middle" font-weight="700">torque T</text>'
    b += f'<text x="205" y="62" font-weight="800" fill="{C}">τ máxima</text><text x="205" y="80">na superfície</text>'
    b += f'<text x="205" y="128" font-weight="800">τ = 0</text><text x="205" y="146">no centro</text>'
    b += f'<text x="205" y="190" font-size="12" fill="#5b6675">cresce em linha reta</text><text x="205" y="206" font-size="12" fill="#5b6675">com o raio</text>'
    return _svg(330, 235, b)


def _flexao():
    b = '<rect x="30" y="40" width="70" height="150" fill="#f1ecf8" stroke="#1c2430" stroke-width="2"/>'
    b += '<line x1="20" y1="115" x2="300" y2="115" stroke="#1c2430" stroke-width="1.5" stroke-dasharray="5 4"/>'
    b += '<text x="65" y="215" text-anchor="middle" font-size="12" fill="#5b6675">seção da viga</text>'
    b += '<line x1="190" y1="40" x2="190" y2="190" stroke="#1c2430" stroke-width="2"/>'
    b += f'<path d="M190,40 L130,40 L250,190 L190,190" fill="{C}" fill-opacity=".15" stroke="{C}" stroke-width="2"/>'
    for y in (52, 72, 92):
        L = (115 - y) * 60 / 75
        b += f'<line x1="190" y1="{y}" x2="{190 - L:.0f}" y2="{y}" stroke="{C}" stroke-width="2.5" marker-end="url(#ah)"/>'
    for y in (138, 158, 178):
        L = (y - 115) * 60 / 75
        b += f'<line x1="190" y1="{y}" x2="{190 + L:.0f}" y2="{y}" stroke="{C}" stroke-width="2.5" marker-end="url(#ah)"/>'
    b += '<text x="258" y="50" font-weight="800">compressão</text>'
    b += '<text x="258" y="186" font-weight="800">tração</text>'
    b += '<text x="200" y="110" font-size="12">linha neutra: σ = 0</text>'
    b += f'<text x="128" y="30" font-weight="800" fill="{C}">σ máx nas bordas</text>'
    return _svg(350, 225, b)


def _viga():
    b = '<line x1="40" y1="60" x2="300" y2="60" stroke="#1c2430" stroke-width="6" stroke-linecap="round"/>'
    for x in (40, 300):
        b += f'<path d="M{x},64 L{x - 12},84 L{x + 12},84 z" fill="#fff" stroke="#1c2430" stroke-width="2"/>'
    b += f'<line x1="170" y1="12" x2="170" y2="54" stroke="{C}" stroke-width="3" marker-end="url(#ah)"/>'
    b += f'<text x="180" y="24" font-weight="800" fill="{C}">P</text>'
    b += '<text x="170" y="92" text-anchor="middle" font-size="12" fill="#5b6675">L</text>'
    b += '<line x1="40" y1="98" x2="300" y2="98" stroke="#5b6675" stroke-width="1"/>'
    b += '<line x1="40" y1="130" x2="300" y2="130" stroke="#1c2430" stroke-width="1.5"/>'
    b += f'<path d="M40,130 L170,200 L300,130 z" fill="{C}" fill-opacity=".18" stroke="{C}" stroke-width="2"/>'
    b += f'<text x="170" y="222" text-anchor="middle" font-weight="800" fill="{C}">M máx = PL/4 (no meio)</text>'
    b += '<text x="40" y="124" font-size="12" fill="#5b6675">momento fletor</text>'
    return _svg(340, 235, b)


def _flambagem():
    casos = [("articulada|articulada", "1,0 L", "M0,0 Q 34,80 0,160", "p", "p"),
             ("engaste|livre", "2,0 L", "M0,160 Q 0,60 30,0", "f", "n"),
             ("engaste|articulada", "0,7 L", "M0,160 Q 2,110 16,80 Q 26,30 0,0", "f", "p"),
             ("engaste|engaste", "0,5 L", "M0,160 Q 0,120 13,80 Q 0,40 0,0", "f", "f")]
    b = ""
    for i, (nome, le, curva, base, topo) in enumerate(casos):
        x = 45 + i * 88; y0 = 30
        b += f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y0 + 160}" stroke="#b8c0cc" stroke-width="2" stroke-dasharray="4 3"/>'
        b += f'<path d="{curva}" transform="translate({x},{y0})" fill="none" stroke="{C}" stroke-width="4" stroke-linecap="round"/>'
        xo = x + (30 if nome == "engaste|livre" else 0)
        b += f'<line x1="{xo}" y1="{y0 - 22}" x2="{xo}" y2="{y0 - 4}" stroke="#1c2430" stroke-width="2.5" marker-end="url(#ak)"/>'
        def apoio(tipo, y, cima):
            if tipo == "p":
                d = -1 if cima else 1
                return f'<path d="M{x},{y} L{x - 10},{y + 16 * d} L{x + 10},{y + 16 * d} z" fill="#fff" stroke="#1c2430" stroke-width="2"/>'
            if tipo == "f":
                yy = y - 6 if cima else y
                return f'<rect x="{x - 16}" y="{yy}" width="32" height="7" fill="#1c2430"/>'
            return ""
        b += apoio(base, y0 + 160, False)
        if topo == "p":
            b += f'<circle cx="{x}" cy="{y0}" r="4" fill="#fff" stroke="#1c2430" stroke-width="2"/>'
        elif topo == "f":
            b += f'<rect x="{x - 16}" y="{y0 - 3}" width="32" height="6" fill="#1c2430" opacity=".9"/>'
        n1, n2 = nome.split("|")
        b += f'<text x="{x}" y="{y0 + 190}" text-anchor="middle" font-size="11">{n1}</text><text x="{x}" y="{y0 + 204}" text-anchor="middle" font-size="11">{n2}</text>'
        b += f'<text x="{x}" y="{y0 + 224}" text-anchor="middle" font-weight="800" fill="{C}">L<tspan font-size="9" dy="3">e</tspan><tspan dy="-3"> = {le}</tspan></text>'
    return _svg(355, 262, b)


def _vaso():
    b = '<rect x="50" y="60" width="200" height="100" fill="#f1ecf8" stroke="#1c2430" stroke-width="2"/>'
    b += '<ellipse cx="50" cy="110" rx="18" ry="50" fill="#e6dcf3" stroke="#1c2430" stroke-width="2"/>'
    b += '<ellipse cx="250" cy="110" rx="18" ry="50" fill="#f1ecf8" stroke="#1c2430" stroke-width="2"/>'
    b += '<rect x="135" y="92" width="36" height="36" fill="#fff" stroke="#1c2430" stroke-width="2"/>'
    b += f'<line x1="153" y1="90" x2="153" y2="38" stroke="{C}" stroke-width="5" marker-end="url(#ah)"/>'
    b += f'<line x1="153" y1="130" x2="153" y2="182" stroke="{C}" stroke-width="5" marker-end="url(#ah)"/>'
    b += f'<line x1="173" y1="110" x2="203" y2="110" stroke="{C}" stroke-width="2.5" marker-end="url(#ah)"/>'
    b += f'<line x1="133" y1="110" x2="103" y2="110" stroke="{C}" stroke-width="2.5" marker-end="url(#ah)"/>'
    b += f'<text x="165" y="34" font-weight="800" fill="{C}">σ circunferencial = pD/2t</text>'
    b += f'<text x="276" y="114" font-weight="800" fill="{C}" font-size="12">σ long = pD/4t</text>'
    b += '<text x="150" y="208" text-anchor="middle" font-weight="800">a circunferencial é o dobro</text>'
    b += '<text x="150" y="226" text-anchor="middle" font-size="12" fill="#5b6675">por isso o vaso rompe ao longo do comprimento</text>'
    return _svg(380, 240, b)


RV2 = {
"Resistência dos Materiais": dict(
 hero=("resumo-resistencia.jpg", "Eixo de aço sob torção entre dois mancais, acoplado a um motor elétrico"),
 fx=[
  ("Tensão normal", r"\sigma = \dfrac{F}{A}", "F = força; A = área da seção"),
  ("Alongamento", r"\delta = \dfrac{F\,L}{E\,A}", "L = comprimento; E = módulo de elasticidade"),
  ("Torção: tensão máxima (eixo maciço)", r"\tau_{\text{máx}} = \dfrac{16\,T}{\pi\,d^{3}}", "T = torque; d = diâmetro"),
  ("Torção: ângulo", r"\theta = \dfrac{T\,L}{G\,J}\qquad J = \dfrac{\pi\,d^{4}}{32}", "G = módulo de cisalhamento; θ em radianos"),
  ("Flexão", r"\sigma = \dfrac{M\,c}{I}", "M = momento fletor; c = distância da linha neutra à borda"),
  ("Inércia do retângulo", r"I = \dfrac{b\,h^{3}}{12}", "h = altura (na direção da carga); b = base"),
  ("Momento máximo em vigas", r"\begin{gathered}\text{\small carga no meio: } M = \dfrac{P\,L}{4}\\[4pt] \text{\small distribuída: } M = \dfrac{q\,L^{2}}{8}\end{gathered}", "viga biapoiada. Em balanço com P na ponta: M = PL"),
  ("Flambagem (Euler)", r"P_{cr} = \dfrac{\pi^{2}\,E\,I}{L_e^{2}}", "use o menor I da seção; Lₑ depende dos apoios (figura)"),
  ("Vaso de parede fina", r"\begin{gathered}\sigma_{\text{circ}} = \dfrac{p\,D}{2\,t}\\[4pt] \sigma_{\text{long}} = \dfrac{p\,D}{4\,t}\end{gathered}", "p = pressão; D = diâmetro; t = espessura"),
 ],
 figs=[
  (_torcao(), "Torção: a tensão é zero no centro e máxima na superfície. Por isso o eixo vazado aproveita melhor o material."),
  (_flexao(), "Flexão: compressão de um lado, tração do outro, zero na linha neutra."),
  (_viga(), "Viga biapoiada com carga no meio: o momento é máximo embaixo da carga."),
  (_flambagem(), "Flambagem: o comprimento efetivo Lₑ muda com os apoios. Quanto maior Lₑ, menor a carga crítica."),
  (_vaso(), "Vaso de pressão: a tensão circunferencial é o dobro da longitudinal."),
 ]),
}

from rv2_lote1 import L1
RV2.update(L1)
from rv2_lote2 import L2
RV2.update(L2)
from rv2_lote3 import L3
RV2.update(L3)
from rv2_lote4 import L4
RV2.update(L4)
