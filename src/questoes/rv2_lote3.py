# -*- coding: utf-8 -*-
"""Resumos v2, lote 3: Dinâmica, Vibrações, Materiais e Tratamentos Térmicos, Fabricação e Soldagem."""
from figkit import *

AZ = "#4b6b9a"


def sub(s):
    return f"<tspan font-size='9' dy='3'>{s}</tspan><tspan dy='-3'></tspan>"


# ---------------- Dinâmica ----------------
DI = "#D6409F"


def di_projetil():
    c = DI; x0, y0 = 40, 200; b = eixos(x0, y0, 295, 185, "x", "y")
    for th, col, w in ((30, GR, 2), (60, GR, 2), (45, c, 3.2)):
        t = math.radians(th); R = 250 * math.sin(2 * t); H = R * math.tan(t) / 4
        b += pa(f"M{x0},{y0} Q {x0 + R / 2:.1f},{y0 - 2 * H:.1f} {x0 + R:.1f},{y0}", col, w, dash=None if th == 45 else "6 4")
    b += tx(330, 96, "45°: alcance máximo", "end", True, c, 12)
    b += tx(x0 + 108, 98, "60°", "middle", True, GR, 12) + tx(x0 + 108, 162, "30°", "middle", True, GR, 12)
    b += tx(x0 + 290, 186, "R", "end", True)
    b += tx(330, 60, "30° e 60° caem", "end", col=GR, sz=11.5) + tx(330, 74, "no mesmo ponto", "end", col=GR, sz=11.5)
    return S(345, 225, b, c)


def di_inercias():
    c = DI; b = ""
    itens = (("disco", "mr²/2"), ("anel", "mr²"), ("barra (centro)", "mL²/12"), ("esfera", "2mr²/5"))
    for i, (nome, f) in enumerate(itens):
        x = 45 + i * 83; y = 80
        if nome == "disco": b += ci(x, y, 32, tint(c, .3), c, 2.5)
        elif nome == "anel": b += ci(x, y, 32, "none", c, 7)
        elif nome.startswith("barra"): b += rc(x - 34, y - 5, 68, 10, tint(c, .3), c, 2, 3)
        else:
            b += f'<defs><radialGradient id="esf" cx=".35" cy=".35"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="{tint(c, .6)}"/></radialGradient></defs>'
            b += ci(x, y, 32, "url(#esf)", c, 2.5)
        b += ln(x, y - 48, x, y + 48, DK, 1.5, "4 3")
        b += tx(x, 152, nome, "middle", True, sz=12) + tx(x, 176, f, "middle", True, c, 15)
    b += tx(170, 214, "eixo pelo centro (tracejado)", "middle", col=GR, sz=11.5)
    return S(345, 225, b, c)


def di_roda():
    c = DI; cx, cy, r = 130, 110, 70
    b = ln(20, cy + r, 330, cy + r, DK, 2.5) + ci(cx, cy, r, tint(c, .15), DK, 2.5) + ci(cx, cy, 4, DK, DK, 1)
    b += ar(cx, cy, cx + 50, cy, c, 3.5) + ar(cx, cy - r, cx + 120, cy - r, c, 3.5)
    b += pa(f"M{cx},{cy + r} L{cx + 120},{cy - r}", GR, 1.5, dash="4 4")
    b += ci(cx, cy + r, 5, "#fff", c, 3)
    b += tx(cx + 54, cy - 10, "v", b=True, col=c) + tx(cx + 128, cy - r + 5, "2v", b=True, col=c)
    b += tx(cx - 14, cy + r - 8, "contato: v = 0", "end", True, sz=12)
    b += tx(330, 214, "rolar sem deslizar: v = ω r", "end", col=GR, sz=12)
    return S(345, 225, b, c)


# ---------------- Vibrações ----------------
VB = "#12A594"


def vb_sistema():
    c = VB
    b = rc(40, 18, 200, 10, "#8b95a3", DK, 0)
    pts = [(90, 28)] + [(90 + (12 if i % 2 == 0 else -12), 40 + i * 9) for i in range(10)] + [(90, 130)]
    b += pa(poly(pts), DK, 2.5) + tx(70, 84, "k", "end", True, c, 16)
    b += ln(190, 28, 190, 70, DK, 2.5) + rc(176, 70, 28, 40, "#fff", DK, 2.5) + ln(182, 92, 198, 92, DK, 3) + ln(190, 92, 190, 130, DK, 2.5)
    b += tx(214, 96, "c", b=True, col=c, sz=16)
    b += rc(60, 130, 160, 56, tint(c, .3), DK, 2.5, 4) + tx(140, 164, "m", "middle", True, sz=18)
    b += ar(262, 140, 262, 196, c, 2.5) + tx(270, 174, "x(t)", b=True, col=c)
    b += tx(330, 40, "mola guarda energia", "end", col=GR, sz=11.5) + tx(330, 56, "amortecedor dissipa", "end", col=GR, sz=11.5)
    return S(345, 215, b, c)


def vb_livre():
    c = VB; x0, y0 = 40, 120; b = ar(x0, y0, x0 + 295, y0, w=1.8) + ar(x0, 205, x0, 20, w=1.8) + tx(x0 + 295, y0 + 18, "t", "end", col=GR, sz=12) + tx(x0 - 6, 28, "x", "end", col=GR, sz=12)
    def curva(f): return poly([(x0 + t, y0 - 80 * f(t / 40)) for t in range(0, 290, 2)])
    b += pa(curva(lambda t: math.exp(-0.25 * t) * math.cos(2.2 * t)), c, 3)
    b += pa(curva(lambda t: (1 + 1.0 * t) * math.exp(-1.0 * t)), DK, 2.5)
    b += pa(curva(lambda t: 1.25 * math.exp(-0.32 * t) - 0.25 * math.exp(-3.1 * t)), AZ, 2.5, dash="6 4")
    b += tx(330, 30, "ζ &lt; 1: oscila", "end", True, c, 12) + tx(330, 48, "ζ = 1: crítico (volta mais rápido)", "end", True, DK, 12)
    b += tx(330, 66, "ζ &gt; 1: volta devagar", "end", True, AZ, 12)
    return S(345, 215, b, c)


def vb_ampl():
    c = VB; x0, y0 = 45, 205; b = eixos(x0, y0, 290, 190, "r = ω/ωₙ", "X/Xₑₛₜ")
    sx = 90; sy = 34
    for z, col, w in ((0.1, c, 3), (0.25, DK, 2.3), (0.5, AZ, 2.3)):
        pts = []
        for i in range(0, 300):
            r = i / 100
            A = 1 / math.sqrt((1 - r * r) ** 2 + (2 * z * r) ** 2)
            pts.append((x0 + r * sx, y0 - min(A, 5.4) * sy))
        b += pa(poly(pts), col, w)
    b += ln(x0 + sx, y0, x0 + sx, 20, GR, 1.5, "4 4") + tx(x0 + sx, y0 + 18, "1", "middle", True)
    b += ln(x0, y0 - sy, x0 + 290, y0 - sy, LG, 1, "3 3") + tx(x0 - 6, y0 - sy + 4, "1", "end", col=GR, sz=11)
    b += tx(x0 + sx + 8, 30, "ressonância", b=True, sz=12)
    b += tx(330, 80, "ζ = 0,1", "end", True, c, 12) + tx(330, 96, "ζ = 0,25", "end", True, DK, 12) + tx(330, 112, "ζ = 0,5", "end", True, AZ, 12)
    return S(345, 230, b, c)


def vb_transm():
    c = VB; x0, y0 = 45, 205; b = eixos(x0, y0, 290, 190, "r = ω/ωₙ", "T")
    sx = 90; sy = 45; r2 = math.sqrt(2)
    b += rc(x0 + r2 * sx, 20, 290 - r2 * sx, y0 - 20, tint(c, .15), "none", 0)
    for z, col in ((0.15, c), (0.4, DK)):
        pts = []
        for i in range(0, 310):
            r = i / 100; num = 1 + (2 * z * r) ** 2
            T = math.sqrt(num / ((1 - r * r) ** 2 + (2 * z * r) ** 2))
            pts.append((x0 + r * sx, y0 - min(T, 4) * sy))
        b += pa(poly(pts), col, 2.6)
    b += ln(x0, y0 - sy, x0 + 290, y0 - sy, GR, 1.3, "4 4") + tx(x0 - 6, y0 - sy + 4, "1", "end", col=GR, sz=11)
    b += ln(x0 + r2 * sx, y0, x0 + r2 * sx, 20, GR, 1.3, "4 4") + tx(x0 + r2 * sx, y0 + 18, "√2", "middle", True, c)
    b += tx(330, 40, "isolamento:", "end", True, c, 12) + tx(330, 56, "T &lt; 1 só depois de √2", "end", True, c, 12)
    return S(345, 230, b, c)


# ---------------- Materiais ----------------
MT = "#FFB224"; MTT = "#9a6700"


def mt_fec():
    c = MT
    X = lambda C: 50 + C * 130; Y = lambda T: 210 - (T - 600) * 0.33
    b = eixos(50, 210, 290, 195, "% C", "T")
    b += pa(f"M{X(0)},{Y(1150)} L{X(0)},{Y(912)} L{X(0.76)},{Y(727)} L{X(2.0)},{Y(1130)} L{X(2.0)},{Y(1150)} z", "none", 0, tint(c, .25))
    b += pa(f"M{X(0)},{Y(912)} L{X(0.76)},{Y(727)} L{X(2.0)},{Y(1130)}", DK, 2.5)
    b += pa(f"M{X(0.022)},{Y(727)} L{X(2.0)},{Y(727)}", DK, 2.5)
    b += ci(X(0.76), Y(727), 5, c, DK, 2)
    b += tx(X(1.0), Y(1010), "austenita (γ)", "middle", True)
    b += tx(X(0.25), Y(790), "α + γ", "middle", sz=12)
    b += tx(X(0.38), Y(650), "ferrita + perlita", "middle", sz=11.5) + tx(X(1.4), Y(650), "perlita + cementita", "middle", sz=11.5)
    b += tx(X(0.76) + 14, Y(727) - 8, "eutetoide: 0,76% C e 727 °C", b=True, col=MTT, sz=11.5)
    b += tx(X(0) - 6, Y(727) + 4, "727", "end", col=GR, sz=11) + tx(X(0.76), 225, "0,76", "middle", col=GR, sz=11)
    return S(345, 235, b, c)


def mt_tensao():
    c = MT; x0, y0 = 45, 205; b = eixos(x0, y0, 290, 190, "ε", "σ")
    b += pa(f"M{x0},{y0} L85,95 C 100,80 130,58 180,55 C 230,58 260,82 290,118", DK, 3)
    b += ci(85, 95, 4.5, c, DK, 1.5) + ci(180, 55, 4.5, c, DK, 1.5) + pa("M286,112 l8,12 M294,112 l-8,12", DK, 2)
    b += tx(95, 102, "σ" + sub("e") + " escoamento", b=True, sz=12)
    b += tx(180, 42, "σ" + sub("u") + " (máxima)", "middle", True, sz=12)
    b += tx(300, 138, "ruptura", "end", True, sz=12)
    b += tx(72, 160, "E = inclinação", b=True, col=MTT, sz=12) + tx(72, 176, "(trecho elástico)", col=GR, sz=11)
    return S(345, 230, b, c)


def mt_resfr():
    c = MT; x0, y0 = 45, 205; b = eixos(x0, y0, 290, 190, "tempo (log)", "T")
    b += pa("M210,40 C 120,48 110,92 128,110 C 150,130 200,138 320,140", DK, 2.5)
    b += ln(x0, 165, 330, 165, AZ, 2, "6 4") + tx(330, 180, "M" + sub("i") + " (início da martensita)", "end", True, AZ, 11)
    b += pa(f"M{x0 + 5},30 C 60,100 70,160 85,200", "#E5484D", 3)
    b += pa(f"M{x0 + 5},30 C 150,40 250,95 330,115", c, 3)
    b += tx(92, 196, "água: têmpera → martensita", b=True, col="#E5484D", sz=11.5)
    b += tx(330, 68, "forno: recozimento", "end", True, MTT, 11.5) + tx(330, 82, "→ perlita grossa", "end", col=GR, sz=11)
    b += tx(140, 152, "curva em C: início da transformação", col=GR, sz=11)
    return S(345, 230, b, c)


# ---------------- Fabricação e Soldagem ----------------
FB = "#AD7F58"


def fb_torno():
    c = FB
    b = rc(30, 50, 32, 120, "#8b95a3", DK, 2, 3) + rc(62, 72, 190, 76, tint(c, .35), DK, 2)
    b += pa("M120,62 A 30 12 0 1 1 150,62", c, 2.5) + ar(146, 60, 152, 64, c, 2.5) + tx(112, 66, "n", "end", True, c)
    b += pa("M196,190 L214,150 L232,190 z", DK, 2, "#c9ced6") + rc(206, 190, 16, 30, "#c9ced6", DK, 2)
    b += ar(200, 210, 150, 210, c, 2.5) + tx(150, 202, "avanço f", "end", True, c, 12)
    b += ar(272, 72, 272, 148, None, 1.5) + ar(272, 148, 272, 72, None, 1.5) + tx(280, 114, "D", b=True)
    b += tx(330, 34, "V" + sub("c") + " = π D n / 1.000", "end", True, c, 12)
    b += tx(330, 186, "ferramenta", "end", col=GR, sz=12)
    return S(345, 230, b, c)


def fb_taylor():
    c = FB; x0, y0 = 45, 205; b = eixos(x0, y0, 290, 190, "vida T (log)", "V (log)")
    b += pa(f"M{x0 + 15},40 L{x0 + 280},180", c, 3.2)
    b += ci(x0 + 70, 69, 5, c, DK, 1.5) + ci(x0 + 210, 143, 5, c, DK, 1.5)
    b += tx(x0 + 80, 60, "V alta: dura pouco", b=True, sz=11.5)
    b += tx(x0 + 200, 162, "V baixa: dura mais", "end", b=True, sz=11.5)
    b += tx(x0 + 20, 196, "reta em escala log: V·Tⁿ = C", b=True, col=c, sz=12)
    return S(345, 230, b, c)


def fb_solda():
    c = FB
    b = rc(20, 100, 300, 60, "#dfe3e8", DK, 0)
    b += pa("M120,100 C 130,150 150,168 170,168 C 190,168 210,150 220,100 C 210,88 130,88 120,100 z", "none", 0, tint(c, .35))
    b += pa("M140,100 L162,160 L178,160 L200,100 C 190,86 150,86 140,100 z", DK, 2, tint(c, .85))
    b += pa("M20,100 L140,100 L162,160 L20,160 M320,100 L200,100 L178,160 L320,160", DK, 2)
    b += ar(170, 40, 170, 90, None, 1.5) + tx(170, 32, "metal de solda (fundiu)", "middle", True, sz=12)
    b += ar(250, 180, 216, 140, c, 1.8) + tx(330, 196, "ZTA: aquecida, sem fundir", "end", True, c, 12)
    b += tx(40, 188, "metal de base", b=True, col=GR, sz=12)
    return S(345, 215, b, c)


L3 = {
"Dinâmica": dict(
 fx=[
  ("Velocidade (MRUV)", r"v = v_0 + a\,t", "a = aceleração constante"),
  ("Posição (MRUV)", r"s = v_0\,t + \dfrac{a\,t^{2}}{2}", "s = deslocamento"),
  ("Torricelli", r"v^{2} = v_0^{2} + 2\,a\,\Delta s", "quando o tempo não é dado"),
  ("Alcance do projétil", r"R = \dfrac{v_0^{2}\,\text{sen}\,2\theta}{g}", "máximo em 45°"),
  ("Movimento circular", r"v = \omega\,r \qquad a_c = \dfrac{v^{2}}{r} = \omega^{2}\,r", "ω = 2πn/60 com n em rpm"),
  ("2.ª lei de Newton", r"\sum F = m\,a \qquad \sum M = I\,\alpha", "translação e rotação"),
  ("Energia cinética", r"T = \dfrac{m\,v^{2}}{2} + \dfrac{I\,\omega^{2}}{2}", "translação + rotação"),
  ("Impulso e choque", r"F\,\Delta t = m\,\Delta v \qquad e = \dfrac{v_{afast}}{v_{aprox}}", "e = 1 elástico; e = 0 plástico"),
  ("Teorema dos eixos paralelos", r"I = I_{cg} + m\,d^{2}", "d = distância entre os eixos"),
  ("Pêndulo simples", r"T = 2\pi\sqrt{\dfrac{L}{g}}", "não depende da massa"),
 ],
 figs=[
  (di_projetil(), "Projétil: 45° dá o maior alcance; ângulos complementares caem no mesmo ponto."),
  (di_inercias(), "Momentos de inércia em torno do centro."),
  (di_roda(), "Roda rolando sem deslizar: o ponto de contato está parado e o topo anda a 2v."),
 ]),
"Vibrações": dict(
 fx=[
  ("Frequência natural", r"\omega_n = \sqrt{\dfrac{k}{m}} \qquad f_n = \dfrac{\omega_n}{2\pi}", "ω em rad/s; f em Hz"),
  ("Pela deflexão estática", r"f_n = \dfrac{1}{2\pi}\sqrt{\dfrac{g}{\delta_{st}}}", "δ<sub>st</sub> = quanto a mola cede com o peso"),
  ("Amortecimento crítico", r"c_c = 2\sqrt{k\,m} \qquad \zeta = \dfrac{c}{c_c}", "ζ = fator de amortecimento"),
  ("Frequência amortecida", r"\omega_d = \omega_n\sqrt{1 - \zeta^{2}}", "um pouco menor que ωₙ"),
  ("Decremento logarítmico", r"\delta = \ln\dfrac{x_1}{x_2} \approx 2\pi\zeta", "dois picos seguidos"),
  ("*Fator de amplificação", r"\dfrac{X}{X_{st}} = \dfrac{1}{\sqrt{(1 - r^{2})^{2} + (2\zeta r)^{2}}}", "r = ω/ωₙ"),
  ("Rigidez de vigas", r"k = \dfrac{3EI}{L^{3}}\;\text{\small (balanço)} \qquad k = \dfrac{48EI}{L^{3}}\;\text{\small (biapoiada)}", "carga na ponta / no meio"),
  ("Força de desbalanceamento", r"F = m_e\,e\,\omega^{2}", "cresce com o quadrado da rotação"),
 ],
 figs=[
  (vb_sistema(), "Sistema de 1 grau de liberdade: massa, mola e amortecedor."),
  (vb_livre(), "Vibração livre conforme o amortecimento."),
  (vb_ampl(), "Forçada: o pico fica em r = 1 e é tanto maior quanto menor o amortecimento."),
  (vb_transm(), "Transmissibilidade: só isola acima de r = √2."),
 ]),
"Materiais e Tratamentos Térmicos": dict(
 fx=[
  ("Lei de Hooke", r"\sigma = E\,\varepsilon", "vale no trecho elástico"),
  ("Deformação", r"\varepsilon = \dfrac{\Delta L}{L_0}", "alongamento relativo"),
  ("Regra da alavanca", r"W_\beta = \dfrac{C_0 - C_\alpha}{C_\beta - C_\alpha}", "fração da fase β; a de α é 1 − W<sub>β</sub>"),
  ("Perlita num aço hipoeutetoide", r"W_p = \dfrac{C - 0{,}022}{0{,}76 - 0{,}022}", "C = % de carbono do aço"),
  ("Dureza e resistência (aço)", r"S_u \approx 3{,}45\cdot HB\;\text{\small MPa}", "HB = dureza Brinell"),
  ("*Pontos do diagrama Fe-C", r"\begin{gathered}\text{\small eutetoide: } 0{,}76\%\,C,\;727\,°C\\[4pt]\text{\small eutético: } 4{,}3\%\,C,\;1.148\,°C\end{gathered}", "aço até ~2,1% C; ferro fundido acima"),
  ("Fator de empacotamento", r"CCC = 0{,}68 \qquad CFC = HC = 0{,}74", "CFC e HC são os mais compactos"),
 ],
 figs=[
  (mt_fec(), "Parte do aço no diagrama Fe-C. Abaixo de 727 °C não existe austenita (em equilíbrio)."),
  (mt_tensao(), "Ensaio de tração: elástico até o escoamento, depois plástico até a ruptura."),
  (mt_resfr(), "Resfriamento rápido passa por fora da curva e forma martensita; lento forma perlita."),
 ]),
"Fabricação e Soldagem": dict(
 fx=[
  ("Velocidade de corte", r"V_c = \dfrac{\pi\,D\,n}{1.000}", "V<sub>c</sub> em m/min; D em mm; n em rpm"),
  ("Velocidade de avanço", r"V_f = f\,n \qquad V_f = f_z\,z\,n\;\text{\small (fresa)}", "f = avanço por volta; z = dentes"),
  ("Tempo de corte", r"t = \dfrac{L}{f\,n}", "L = comprimento usinado"),
  ("Vida da ferramenta (Taylor)", r"V\,T^{\,n} = C", "T = vida; n e C da ferramenta"),
  ("Aporte térmico", r"H = \dfrac{\eta\,U\,I\cdot 60}{v\cdot 1.000}", "kJ/mm com v em mm/min"),
  ("*Carbono equivalente (IIW)", r"CE = C + \dfrac{Mn}{6} + \dfrac{Cr + Mo + V}{5} + \dfrac{Ni + Cu}{15}", "acima de ~0,45: preaquecer"),
 ],
 figs=[
  (fb_torno(), "Torneamento: a peça gira (n) e a ferramenta avança (f)."),
  (fb_taylor(), "Taylor: mais velocidade de corte, menos vida da ferramenta."),
  (fb_solda(), "Junta soldada: metal de solda, zona termicamente afetada (ZTA) e metal de base."),
 ]),
}
