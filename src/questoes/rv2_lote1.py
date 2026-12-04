# -*- coding: utf-8 -*-
"""Resumos v2, lote 1: Termodinâmica, Mecânica dos Fluidos, Transferência de Calor."""
from figkit import *

# ---------------- Termodinâmica ----------------
TE = "#E5484D"


def te_ts():
    c = TE; b = eixos(40, 210, 290, 195, "s", "T")
    b += pa("M70,205 C 95,120 135,45 170,40 C 205,45 245,120 290,205", c, 2.5, tint(c, .18))
    b += pa("M78,204 L92,150 L258,150 C 280,118 300,90 318,62", DK, 2, dash="6 4")
    b += ci(170, 40, 4, c, c, 1) + tx(178, 34, "ponto crítico", sz=12, b=True)
    b += tx(58, 92, "líquido", b=True) + tx(170, 178, "mistura líquido + vapor", "middle", sz=12)
    b += tx(322, 146, "vapor", "end", True) + tx(318, 52, "p = cte", "end", col=GR, sz=12)
    b += tx(70, 176, "x = 0", "end", col=c, b=True, sz=12) + tx(284, 188, "x = 1", col=c, b=True, sz=12)
    return S(340, 235, b, c)


def te_motor():
    return S(340, 225, maquina(TE, 150, 10, "motor", ("Q<tspan font-size='9' dy='3'>H</tspan>", "W", "Q<tspan font-size='9' dy='3'>L</tspan>"))
             + tx(335, 125, "η = W / Q<tspan font-size='9' dy='3'>H</tspan>", "end", True, TE), TE)


def te_refrig():
    c = TE
    b = maquina(c, 150, 10, "refrig", ("Q<tspan font-size='9' dy='3'>H</tspan>", "W", "Q<tspan font-size='9' dy='3'>L</tspan>"))
    b += tx(250, 40, "geladeira:", sz=12, col=GR) + tx(250, 58, "COP = Q<tspan font-size='9' dy='3'>L</tspan><tspan dy='-3'> / W</tspan>", b=True, col=c, sz=12)
    b += tx(250, 160, "bomba de calor:", sz=12, col=GR) + tx(250, 178, "COP = Q<tspan font-size='9' dy='3'>H</tspan><tspan dy='-3'> / W</tspan>", b=True, col=c, sz=12)
    return S(360, 225, b, c)


def te_pv():
    c = TE; x0, y0 = 45, 205
    b = eixos(x0, y0, 285, 190, "v", "p")
    A = (100, 60); P0 = y0 - A[1]; v0 = A[0] - x0
    iso = [(x0 + v, y0 - P0 * v0 / v) for v in range(v0, 250, 5)]
    ise = [(x0 + v, y0 - P0 * (v0 / v) ** 1.4) for v in range(v0, 250, 5)]
    b += pa(poly(iso), "#4b6b9a", 2.5) + pa(poly(ise), c, 2.5)
    b += ln(A[0], A[1], A[0], 195, GR, 2, "5 4") + ln(A[0], A[1], 300, A[1], GR, 2, "5 4")
    b += ci(*A, 4.5, DK, DK, 1)
    b += tx(300, 54, "isobárico", "end", sz=12, col=GR) + tx(94, 150, "isocórico", "end", sz=12, col=GR)
    yb = y0 - P0 * v0 / 150; yr = y0 - P0 * (v0 / 150) ** 1.4
    b += tx(198, yb - 10, "isotérmico: pv = cte", b=True, col="#4b6b9a", sz=12)
    b += tx(112, 192, "isentrópico: pv<tspan font-size='9' dy='-5'>k</tspan><tspan dy='5'> = cte</tspan>", b=True, col=c, sz=12)
    return S(340, 230, b, c)


# ---------------- Mecânica dos Fluidos ----------------
FL = "#0090FF"


def fl_tanque():
    c = FL
    b = rc(40, 60, 150, 140, tint(c, .22), DK, 0) + pa("M40,30 L40,200 L190,200 L190,30", DK, 2.5)
    b += ln(40, 60, 190, 60, c, 2) + pa("M108,52 L122,52 L115,60 z", c, 1.5, c)
    for y in (80, 110, 140, 170, 196):
        b += ar(190, y, 190 + (y - 60) * 0.55, y, c, 2.5)
    b += pa(f"M190,60 L{190 + 136 * .55:.0f},196", c, 1.5, dash="3 3")
    b += ar(60, 64, 60, 196, None, 1.5) + ar(60, 196, 60, 64, None, 1.5) + tx(66, 134, "h", b=True)
    b += tx(118, 44, "p<tspan font-size='9' dy='3'>atm</tspan>", "middle", col=GR, sz=12)
    b += tx(275, 120, "a pressão cresce", sz=12) + tx(275, 136, "em linha reta", sz=12) + tx(275, 152, "com a profundidade", sz=12)
    return S(400, 220, b, c)


def fl_venturi():
    c = FL
    top = "M20,95 L110,95 L150,120 L190,120 L230,95 L330,95"; bot = "M20,215 L110,215 L150,190 L190,190 L230,215 L330,215"
    b = pa(top + " L330,215 L230,215 L190,190 L150,190 L110,215 L20,215 z", "none", 0, tint(c, .2))
    b += pa(top, DK, 2.5) + pa(bot, DK, 2.5)
    for x, ybase, lvl in ((65, 95, 22), (170, 120, 62)):
        b += rc(x - 6, 8, 12, ybase - 8, "#fff", DK, 1.6) + rc(x - 6, lvl, 12, ybase - lvl, tint(c, .55), "none", 0)
        b += ln(x - 6, lvl, x + 6, lvl, c, 2)
    b += ar(40, 155, 80, 155, c, 3) + ar(140, 155, 215, 155, c, 4)
    b += tx(80, 40, "V baixa", b=True, sz=12) + tx(80, 56, "p alta", b=True, col=c, sz=12)
    b += tx(185, 74, "V alta", b=True, sz=12) + tx(185, 90, "p baixa", b=True, col=c, sz=12)
    b += tx(330, 40, "o nível no tubo", "end", col=GR, sz=12) + tx(330, 56, "mostra a pressão", "end", col=GR, sz=12)
    return S(340, 225, b, c)


def fl_torricelli():
    c = FL
    b = rc(40, 60, 130, 130, tint(c, .22), DK, 0) + pa("M40,25 L40,190 L170,190 L170,25", DK, 2.5)
    b += ln(40, 60, 170, 60, c, 2) + pa("M98,52 L112,52 L105,60 z", c, 1.5, c)
    b += pa("M170,166 Q 240,166 285,222", c, 7) + rc(166, 160, 8, 12, "#fff", DK, 1.5)
    b += ar(60, 64, 60, 162, None, 1.5) + ar(60, 162, 60, 64, None, 1.5) + tx(68, 118, "h", b=True)
    b += ln(55, 166, 172, 166, GR, 1, "3 3")
    b += tx(205, 140, "V = √(2 g h)", b=True, col=c)
    b += tx(205, 100, "como queda livre", col=GR, sz=12) + tx(205, 116, "da altura h", col=GR, sz=12)
    return S(340, 230, b, c)


def fl_perfis():
    c = FL; b = ""
    for k, (x0, nome, sub, f) in enumerate(((30, "laminar", "Re &lt; 2.300", lambda s: 1 - s * s),
                                         (200, "turbulento", "Re &gt; 4.000", lambda s: (1 - abs(s)) ** (1 / 7)))):
        b += ln(x0, 40, x0 + 130, 40, DK, 3) + ln(x0, 180, x0 + 130, 180, DK, 3) + ln(x0 + 10, 40, x0 + 10, 180, GR, 1.2)
        pts = []
        for i in range(-10, 11):
            s = i / 10; y = 110 + s * 70; u = 95 * f(s); pts.append((x0 + 10 + u, y))
            if i % 3 == 0 and abs(s) < 1: b += ar(x0 + 10, y, x0 + 10 + u, y, c, 2)
        b += pa(poly(pts), c, 2.2)
        b += tx(x0 + 65, 210, nome, "middle", True) + tx(x0 + 65, 226, sub, "middle", col=c, b=True, sz=12)
    b += tx(170, 22, "perfil de velocidade no tubo", "middle", col=GR, sz=12)
    return S(350, 235, b, c)


def fl_empuxo():
    c = FL
    b = rc(20, 110, 300, 100, tint(c, .22), "none", 0) + ln(20, 110, 320, 110, c, 2)
    b += rc(120, 78, 100, 82, "#d9b27a", DK, 2, 3)
    b += ar(150, 205, 150, 164, c, 4) + tx(132, 196, "E", "end", True, c)
    b += ar(190, 40, 190, 76, None, 3) + tx(198, 52, "P (peso)", b=True)
    b += tx(330, 52, "E = ρ g V<tspan font-size='9' dy='3'>sub</tspan>", "end", True, c) + tx(330, 70, "V<tspan font-size='9' dy='3'>sub</tspan><tspan dy='-3'> = parte submersa</tspan>", "end", col=GR, sz=12)
    b += tx(20, 52, "flutua quando E = P", b=True, sz=12)
    return S(340, 220, b, c)


# ---------------- Transferência de Calor ----------------
TC = "#F76B15"


def tc_parede():
    c = TC
    b = rc(140, 30, 60, 120, tint(c, .3), DK, 2)
    b += pa("M40,42 C 100,44 125,60 140,68 L200,118 C 215,128 250,138 300,140", c, 3)
    b += tx(40, 32, "T<tspan font-size='9' dy='3'>∞1</tspan>", b=True) + tx(300, 160, "T<tspan font-size='9' dy='3'>∞2</tspan>", "end", True)
    b += tx(170, 25, "parede", "middle", col=GR, sz=12) + tx(60, 100, "fluido quente", col=GR, sz=12) + tx(300, 105, "fluido frio", "end", col=GR, sz=12)
    y = 200
    b += ln(20, y, 320, y, DK, 2)
    for x, lab in ((45, "1/(h<tspan font-size='9' dy='3'>1</tspan><tspan dy='-3'>A)</tspan>"), (140, "L/(kA)"), (235, "1/(h<tspan font-size='9' dy='3'>2</tspan><tspan dy='-3'>A)</tspan>")):
        b += rc(x, y - 11, 64, 22, "#fff", c, 2.5, 3) + tx(x + 32, y + 32, lab, "middle", True, sz=12)
    b += ci(20, y, 4, DK) + ci(320, y, 4, DK) + ar(150, 176, 200, 176, c, 2.5) + tx(212, 180, "q", b=True, col=c)
    return S(340, 245, b, c)


def tc_raio():
    c = TC; x0, y0 = 45, 200
    b = eixos(x0, y0, 280, 180, "raio do isolante r", "q")
    pts = [(x0 + 10 + t, y0 - 140 * (t / 90) * math.exp(1 - t / 90) - 20) for t in range(0, 271, 5)]
    b += pa(poly(pts), c, 3)
    xm = x0 + 10 + 90
    b += ln(xm, y0, xm, 40, GR, 1.5, "5 4") + tx(xm, y0 + 18, "r<tspan font-size='9' dy='3'>cr</tspan>", "middle", True, c)
    b += tx(xm - 8, 30, "perda máxima", "middle", True, sz=12)
    b += tx(152, 150, "isolar pouco", col=GR, sz=11.5) + tx(152, 164, "aumenta a perda", col=GR, sz=11.5)
    b += tx(325, 166, "isolar mais", "end", col=GR, sz=11.5) + tx(325, 180, "reduz a perda", "end", col=GR, sz=11.5)
    return S(340, 225, b, c)


def tc_trocador():
    c = TC; b = ""
    for k, (x0, nome) in enumerate(((35, "paralelo"), (205, "contracorrente"))):
        b += eixos(x0, 180, 130, 150, "", "T")
        b += pa(f"M{x0 + 5},50 C {x0 + 50},95 {x0 + 90},110 {x0 + 125},115", c, 3)
        if k == 0:
            b += pa(f"M{x0 + 5},170 C {x0 + 50},132 {x0 + 90},125 {x0 + 125},122", "#4b6b9a", 3)
            b += ar(x0 + 50, 26, x0 + 90, 26, None, 1.6) + ar(x0 + 50, 205, x0 + 90, 205, None, 1.6)
        else:
            b += pa(f"M{x0 + 5},90 C {x0 + 50},115 {x0 + 90},145 {x0 + 125},165", "#4b6b9a", 3)
            b += ar(x0 + 50, 26, x0 + 90, 26, None, 1.6) + ar(x0 + 90, 205, x0 + 50, 205, None, 1.6)
        b += tx(x0 + 65, 225, nome, "middle", True)
    b += tx(20, 14, "— fluido quente", b=True, col=c, sz=12) + tx(150, 14, "— fluido frio", b=True, col="#4b6b9a", sz=12)
    return S(350, 235, b, c)


L1 = {
"Termodinâmica": dict(
 fx=[
  ("1.ª lei (sistema fechado)", r"Q - W = \Delta U", "Q = calor recebido; W = trabalho feito pelo sistema"),
  ("1.ª lei (volume de controle)", r"\dot Q - \dot W = \dot m\,(h_2 - h_1)", "regime permanente, sem energia cinética e potencial"),
  ("Gás ideal", r"p\,v = R\,T", "T sempre em kelvin; v = volume específico"),
  ("Calores específicos", r"c_p - c_v = R \qquad k = \dfrac{c_p}{c_v}", "ar: R = 0,287 kJ/kg·K e k = 1,4"),
  ("Trabalho a pressão constante", r"W = p\,\Delta V", "W é a área sob a curva no diagrama p-v"),
  ("Trabalho a temperatura constante", r"W = m\,R\,T\,\ln\dfrac{V_2}{V_1}", "gás ideal, processo isotérmico"),
  ("Processo isentrópico (gás ideal)", r"\dfrac{T_2}{T_1} = \left(\dfrac{p_2}{p_1}\right)^{\frac{k-1}{k}}", "adiabático e reversível"),
  ("Entropia de sólido ou líquido", r"\Delta S = m\,c\,\ln\dfrac{T_2}{T_1}", "c = calor específico; T em kelvin"),
  ("Carnot (motor)", r"\eta = 1 - \dfrac{T_L}{T_H}", "o maior rendimento possível entre T<sub>H</sub> e T<sub>L</sub>"),
  ("Carnot (geladeira e bomba de calor)", r"\begin{gathered}COP_R = \dfrac{T_L}{T_H - T_L}\\[4pt] COP_{BC} = COP_R + 1\end{gathered}", "os dois COP diferem sempre de 1"),
  ("Título da mistura", r"x = \dfrac{h - h_f}{h_{fg}}", "x = 0 líquido saturado; x = 1 vapor saturado"),
 ],
 figs=[
  (te_ts(), "Diagrama T-s da água: à esquerda da cúpula é líquido, dentro é mistura, à direita é vapor."),
  (te_pv(), "Processos no diagrama p-v. A isentrópica é mais inclinada que a isotérmica."),
  (te_motor(), "Motor térmico: recebe calor do quente, entrega trabalho e rejeita calor no frio."),
  (te_refrig(), "Geladeira e bomba de calor: o mesmo ciclo ao contrário. Muda só o que se quer aproveitar."),
 ]),
"Mecânica dos Fluidos": dict(
 fx=[
  ("Pressão na profundidade", r"p = p_{atm} + \rho\,g\,h", "ρ = massa específica; h = profundidade"),
  ("Empuxo", r"E = \rho_{fluido}\,g\,V_{sub}", "V<sub>sub</sub> = volume submerso do corpo"),
  ("Força numa placa submersa", r"F = \rho\,g\,h_{cg}\,A", "h<sub>cg</sub> = profundidade do centro da placa"),
  ("Continuidade", r"Q = A_1V_1 = A_2V_2", "estreitou, a velocidade sobe"),
  ("Bernoulli", r"\dfrac{p}{\rho g} + \dfrac{V^{2}}{2g} + z = \text{cte}", "pressão + velocidade + altura: a soma não muda (sem perdas)"),
  ("Torricelli", r"V = \sqrt{2\,g\,h}", "velocidade de saída por um orifício"),
  ("Número de Reynolds", r"Re = \dfrac{V\,D}{\nu}", "ν = μ/ρ; laminar abaixo de 2.300"),
  ("Perda de carga (Darcy)", r"h_f = f\,\dfrac{L}{D}\,\dfrac{V^{2}}{2g}", "laminar: f = 64/Re"),
  ("Potência da bomba", r"P = \dfrac{\rho\,g\,Q\,H}{\eta}", "H = altura manométrica; η = rendimento"),
 ],
 figs=[
  (fl_tanque(), "Hidrostática: a pressão só depende da profundidade, não do formato do tanque."),
  (fl_venturi(), "Venturi: no estreitamento a velocidade sobe e a pressão cai."),
  (fl_torricelli(), "Torricelli: o jato sai com a velocidade de um corpo caindo da altura h."),
  (fl_perfis(), "Laminar tem perfil de parábola; turbulento é quase plano."),
  (fl_empuxo(), "Empuxo: o peso do fluido deslocado. Fração submersa = ρ<sub>corpo</sub> / ρ<sub>fluido</sub>."),
 ]),
"Transferência de Calor": dict(
 fx=[
  ("Condução (Fourier)", r"q = k\,A\,\dfrac{\Delta T}{L}", "k = condutividade; L = espessura"),
  ("Resistências térmicas", r"R_{cond} = \dfrac{L}{k\,A} \qquad R_{conv} = \dfrac{1}{h\,A}", "h = coeficiente de convecção"),
  ("Resistências em série", r"q = \dfrac{\Delta T_{total}}{\sum R}", "igual a um circuito elétrico"),
  ("Cilindro (tubo isolado)", r"R = \dfrac{\ln(r_2/r_1)}{2\pi\,k\,L}", "r₂ = raio externo; L = comprimento"),
  ("Raio crítico de isolamento", r"r_{cr} = \dfrac{k}{h}\;\text{\small (cilindro)} \qquad r_{cr} = \dfrac{2k}{h}\;\text{\small (esfera)}", "k do isolante; h do ar externo"),
  ("Radiação", r"q = \varepsilon\,\sigma\,A\,(T_s^{4} - T_{viz}^{4})", "T em kelvin; σ = 5,67 × 10⁻⁸ W/m²K⁴"),
  ("Trocador de calor", r"q = U\,A\,\Delta T_{ml} \qquad \Delta T_{ml} = \dfrac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1/\Delta T_2)}", "ΔT₁ e ΔT₂ = diferenças nas duas pontas"),
  ("Número de Biot", r"Bi = \dfrac{h\,L_c}{k} < 0{,}1", "abaixo de 0,1 o corpo esfria por igual (capacitância global)"),
  ("Resfriamento com Bi < 0,1", r"\dfrac{T - T_\infty}{T_i - T_\infty} = e^{-t/\tau} \qquad \tau = \dfrac{\rho\,c\,V}{h\,A}", "τ = constante de tempo"),
 ],
 figs=[
  (tc_parede(), "Parede com convecção dos dois lados: as resistências se somam como num circuito em série."),
  (tc_raio(), "Raio crítico: em tubo fino, isolar pouco aumenta a perda de calor."),
  (tc_trocador(), "Paralelo × contracorrente: na contracorrente o frio pode sair mais quente que a saída do quente."),
 ]),
}
