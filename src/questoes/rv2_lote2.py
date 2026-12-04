# -*- coding: utf-8 -*-
"""Resumos v2, lote 2: Ciclos de Potência, Máquinas de Fluxo, Elementos de Máquinas, Motores de Combustão."""
from figkit import *

AZ = "#4b6b9a"


def sub(s):
    return f"<tspan font-size='9' dy='3'>{s}</tspan><tspan dy='-3'></tspan>"


def num(x, y, n, c):
    return ci(x, y, 10, "#fff", c, 2) + tx(x, y + 4.5, str(n), "middle", True, c, 12)


# ---------------- Ciclos de Potência ----------------
CP = "#F0597E"


def cp_rankine():
    c = CP
    b = rc(30, 30, 90, 60, tint(c, .3), DK, 2, 6) + tx(75, 65, "caldeira", "middle", True, sz=12)
    b += pa("M230,40 L300,15 L300,95 L230,70 z", DK, 2, "#eef1f5") + tx(265, 60, "turbina", "middle", True, sz=11)
    b += rc(225, 150, 90, 48, "#e6eef8", DK, 2, 6) + tx(270, 179, "condensador", "middle", True, sz=11)
    b += ci(75, 175, 20, "#eef1f5", DK, 2) + tx(75, 214, "bomba", "middle", True, sz=12)
    b += ar(120, 55, 228, 55, c) + ar(270, 92, 270, 148, c) + ar(223, 175, 97, 175, c) + ar(75, 153, 75, 92, c)
    b += num(170, 55, 3, c) + num(270, 120, 4, c) + num(160, 175, 1, c) + num(75, 122, 2, c)
    b += ar(302, 55, 335, 55, None, 2.5) + tx(318, 46, "W" + sub("t"), "middle", True)
    b += ar(4, 60, 28, 60, None, 2.5) + tx(4, 22, "Q" + sub("entra"), b=True, sz=12)
    b += ar(317, 175, 340, 175, None, 2.5) + tx(340, 200, "Q" + sub("sai"), "end", True, sz=12)
    b += ar(30, 175, 53, 175, None, 2.5) + tx(28, 165, "W" + sub("b"), "end", True, sz=12)
    return S(345, 225, b, c)


def cp_ts():
    c = CP; b = eixos(40, 210, 290, 195, "s", "T")
    b += pa("M70,205 C 95,120 135,45 170,40 C 205,45 245,120 290,205", LG, 2, tint(c, .1))
    b += pa("M80,180 L84,170 L102,115 L247,115 C 258,95 264,78 270,60 L270,180 z", c, 3, tint(c, .25))
    for x, y, n, dx, dy in ((80, 180, 1, -4, 22), (84, 170, 2, -16, -4), (270, 60, 3, 16, 5), (270, 180, 4, 16, 5)):
        b += ci(x, y, 3.5, DK, DK, 1) + tx(x + dx, y + dy, str(n), "middle", True, c)
    b += tx(175, 108, "caldeira (p alta)", "middle", sz=12) + tx(175, 196, "condensador (p baixa)", "middle", sz=12)
    b += tx(278, 125, "turbina", sz=12)
    return S(340, 235, b, c)


def cp_brayton():
    c = CP
    b = pa("M40,60 L100,80 L100,140 L40,160 z", DK, 2, "#eef1f5") + tx(70, 182, "compressor", "middle", True, sz=12)
    b += pa("M220,80 L280,60 L280,160 L220,140 z", DK, 2, "#eef1f5") + tx(250, 182, "turbina", "middle", True, sz=12)
    b += rc(128, 22, 66, 36, tint(c, .35), DK, 2, 6) + tx(161, 45, "queima", "middle", True, sz=12)
    b += ln(100, 110, 220, 110, DK, 5) + ln(280, 110, 300, 110, DK, 5) + rc(300, 94, 36, 32, "#fff", DK, 2, 4) + tx(318, 115, "G", "middle", True)
    b += ar(5, 110, 38, 110, c) + pa("M100,80 L112,40 L126,40", c, 2.5) + ar(112, 40, 126, 40, c)
    b += pa("M194,40 L208,40 L220,80", c, 2.5) + ar(208, 40, 218, 76, c) + ar(282, 145, 320, 165, c)
    b += num(16, 95, 1, c) + num(108, 62, 2, c) + num(214, 60, 3, c) + num(300, 165, 4, c)
    b += tx(160, 104, "eixo comum", "middle", col=GR, sz=11)
    b += tx(160, 215, "parte do trabalho da turbina move o compressor", "middle", col=GR, sz=11.5)
    return S(340, 225, b, c)


def cp_otto():
    c = CP; b = eixos(40, 210, 290, 195, "v", "p")
    b += pa("M260,190 Q 130,182 90,120 L90,40 Q 140,128 260,150 z", c, 3, tint(c, .2))
    for x, y, n, dx, dy in ((260, 190, 1, 12, 14), (90, 120, 2, -12, 18), (90, 40, 3, 12, 2), (260, 150, 4, 14, -4)):
        b += ci(x, y, 3.5, DK, DK, 1) + tx(x + dx, y + dy, str(n), "middle", True, c)
    b += tx(76, 72, "calor", "end", True, sz=12) + tx(76, 86, "entra", "end", True, sz=12) + tx(76, 100, "(v cte)", "end", col=GR, sz=11)
    b += tx(268, 172, "calor sai", b=True, sz=12)
    b += tx(170, 112, "expansão", sz=12) + tx(170, 200, "compressão", "middle", sz=12)
    return S(340, 230, b, c)


# ---------------- Máquinas de Fluxo ----------------
MF = "#00A2C7"


def mf_ponto():
    c = MF; x0, y0 = 45, 205; b = eixos(x0, y0, 290, 190, "vazão Q", "H")
    bomba = [(x0 + d, 40 + 0.0022 * d * d) for d in range(0, 260, 5)]
    sist = [(x0 + d, 160 - 0.002 * d * d) for d in range(0, 260, 5)]
    b += pa(poly(bomba), c, 3) + pa(poly(sist), DK, 3)
    xi, yi = x0 + 169, 40 + 0.0022 * 169 * 169
    b += ln(xi, yi, xi, y0, GR, 1.5, "4 4") + ci(xi, yi, 6, c, DK, 2)
    b += tx(xi + 6, 196, "ponto de operação", b=True, sz=12)
    b += tx(x0 + 12, 32, "curva da bomba", b=True, col=c, sz=12) + tx(x0 + 12, 182, "curva do sistema", b=True, sz=12)
    b += tx(x0 - 6, 164, "H" + sub("est"), "end", col=GR, sz=12)
    return S(340, 230, b, c)


def mf_assoc():
    c = MF; x0, y0 = 45, 205; b = eixos(x0, y0, 290, 190, "Q", "H")
    um = [(x0 + d, y0 - 0.8 * (100 - 0.0015 * d * d)) for d in range(0, 259, 4)]
    se = [(x0 + d, y0 - 0.8 * 2 * (100 - 0.0015 * d * d)) for d in range(0, 259, 4)]
    pa_ = [(x0 + d, y0 - 0.8 * (100 - 0.0015 * (d / 2) ** 2)) for d in range(0, 285, 4)]
    b += pa(poly(um), GR, 2.5, dash="6 4") + pa(poly(se), c, 3) + pa(poly(pa_), DK, 3)
    lx = x0 + 135
    b += ln(lx, 30, lx + 22, 30, c, 3) + tx(lx + 28, 34, "série: soma as alturas", b=True, col=c, sz=12)
    b += ln(lx, 50, lx + 22, 50, DK, 3) + tx(lx + 28, 54, "paralelo: soma as vazões", b=True, sz=12)
    b += ln(lx, 70, lx + 22, 70, GR, 2.5, "6 4") + tx(lx + 28, 74, "uma bomba", col=GR, sz=12)
    return S(340, 230, b, c)


def mf_npsh():
    c = MF
    b = rc(25, 170, 140, 45, tint(c, .3), "none", 0) + pa("M25,150 L25,215 L165,215 L165,150", DK, 2.5) + ln(25, 170, 165, 170, c, 2)
    b += pa("M100,200 L100,90 L196,90", DK, 7) + pa("M100,200 L100,90 L196,90", "#fff", 3)
    b += ci(220, 90, 24, "#eef1f5", DK, 2.2) + ar(220, 66, 220, 50, None, 2.5)
    b += tx(250, 66, "bomba", b=True, sz=12)
    b += ar(290, 168, 290, 94, c, 2) + ar(290, 94, 290, 168, c, 2) + ln(170, 170, 300, 170, GR, 1, "3 3") + ln(246, 90, 300, 90, GR, 1, "3 3")
    b += tx(298, 136, "z" + sub("s"), b=True, col=c)
    b += tx(55, 162, "p" + sub("atm"), col=GR, sz=12)
    b += tx(20, 18, "bomba alta demais ou sucção longa:", b=True, sz=12) + tx(20, 34, "a pressão cai e a água ferve (cavitação)", col=GR, sz=12)
    return S(340, 225, b, c)


def mf_turbinas():
    c = MF; x0, y0 = 50, 200; b = eixos(x0, y0, 280, 185, "vazão Q", "H")
    for (x, y, rx, ry, nome, sub_) in ((115, 55, 55, 28, "Pelton", "queda alta"), (190, 115, 65, 30, "Francis", "queda média"),
                                     (268, 170, 55, 24, "Kaplan", "queda baixa")):
        b += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{tint(c, .25)}" stroke="{c}" stroke-width="2"/>'
        b += tx(x, y - 2, nome, "middle", True, sz=13) + tx(x, y + 13, sub_, "middle", col=GR, sz=10.5)
    return S(340, 225, b, c)


# ---------------- Elementos de Máquinas ----------------
EM = "#3E63DD"


def _eng(x, y, r, z, c):
    b = ""
    for i in range(z):
        a = 2 * math.pi * i / z
        b += ln(x + r * math.cos(a), y + r * math.sin(a), x + (r + 9) * math.cos(a), y + (r + 9) * math.sin(a), c, 7)
    return b + ci(x, y, r, tint(c, .2), c, 2.5) + ci(x, y, 7, "#fff", DK, 2)


def em_engrenagem():
    c = EM
    b = _eng(85, 105, 38, 12, c) + _eng(214, 105, 80, 24, DK)
    b += pa("M70,52 A 55 55 0 0 1 112,58", c, 2.5) + ar(105, 55, 113, 59, c, 2.5)
    b += tx(85, 178, "pinhão z" + sub("1"), "middle", True, sz=12) + tx(85, 194, "gira rápido, torque baixo", "middle", col=GR, sz=11)
    b += tx(214, 208, "coroa z" + sub("2"), "middle", True, sz=12) + tx(214, 224, "gira devagar, torque alto", "middle", col=GR, sz=11)
    return S(340, 235, b, c)


def em_correia():
    c = EM
    b = pa("M80,72 L250,42", DK, 4) + pa("M80,148 L250,178", DK, 4)
    b += ci(80, 110, 38, tint(c, .2), c, 2.5) + ci(250, 110, 68, tint(c, .2), c, 2.5) + ci(80, 110, 5, DK, DK, 1) + ci(250, 110, 5, DK, DK, 1)
    b += ar(50, 110, 110, 110, None, 1.5) + ar(110, 110, 50, 110, None, 1.5) + tx(80, 130, "d" + sub("1"), "middle", True)
    b += ar(186, 128, 314, 128, None, 1.5) + ar(314, 128, 186, 128, None, 1.5) + tx(250, 148, "d" + sub("2"), "middle", True)
    b += tx(170, 215, "n₁·d₁ = n₂·d₂: a polia menor gira mais rápido", "middle", b=True, col=c, sz=12)
    return S(340, 225, b, c)


def _mola(x, y1, y2, c, n=7, w=12):
    h = (y2 - y1) / (2 * n); pts = [(x, y1)]
    for i in range(2 * n): pts.append((x + (w if i % 2 == 0 else -w), y1 + h * (i + 0.5)))
    pts.append((x, y2)); return pa(poly(pts), c, 2.5)


def em_molas():
    c = EM
    b = rc(40, 20, 80, 8, DK, DK, 0) + _mola(80, 28, 90, c) + rc(66, 90, 28, 6, DK, DK, 0) + _mola(80, 96, 158, c) + rc(60, 158, 40, 14, "#fff", DK, 2)
    b += tx(80, 192, "série", "middle", True) + tx(80, 208, "1/k = 1/k₁ + 1/k₂", "middle", col=c, b=True, sz=12) + tx(80, 224, "fica mais mole", "middle", col=GR, sz=11)
    b += rc(200, 20, 110, 8, DK, DK, 0) + _mola(225, 28, 150, c) + _mola(285, 28, 150, c) + rc(205, 150, 100, 10, "#fff", DK, 2)
    b += tx(255, 192, "paralelo", "middle", True) + tx(255, 208, "k = k₁ + k₂", "middle", col=c, b=True, sz=12) + tx(255, 224, "fica mais dura", "middle", col=GR, sz=11)
    return S(340, 235, b, c)


def em_rolamento():
    c = EM; x0, y0 = 45, 205; b = eixos(x0, y0, 290, 190, "carga P", "L₁₀")
    pts = [(x0 + 80 * P, y0 - 150 / P ** 3) for P in [0.97 + 0.03 * i for i in range(70)] if 80 * P < 285]
    b += pa(poly(pts), c, 3)
    b += ln(x0 + 80, y0, x0 + 80, y0 - 150, GR, 1.5, "4 4") + ln(x0 + 160, y0, x0 + 160, y0 - 150 / 8, GR, 1.5, "4 4")
    b += ci(x0 + 80, y0 - 150, 5, c, DK, 1.5) + ci(x0 + 160, y0 - 150 / 8, 5, c, DK, 1.5)
    b += tx(x0 + 80, y0 + 18, "P", "middle", True) + tx(x0 + 160, y0 + 18, "2P", "middle", True)
    b += tx(x0 + 95, 58, "dobrou a carga:", b=True, sz=12) + tx(x0 + 95, 74, "a vida cai para 1/8", b=True, col=c, sz=12) + tx(x0 + 95, 90, "(rolamento de esferas)", col=GR, sz=11)
    return S(340, 230, b, c)


# ---------------- Motores de Combustão ----------------
MC = "#A3253B"


def mc_cilindro():
    c = MC; b = ""
    for x0, yp, nome in ((50, 70, "PMS"), (210, 160, "PMI")):
        b += rc(x0, 30, 80, 6, DK, DK, 0) + ln(x0, 30, x0, 200, DK, 3) + ln(x0 + 80, 30, x0 + 80, 200, DK, 3)
        b += rc(x0 + 2, 36, 76, yp - 36, tint(c, .3), "none", 0)
        b += rc(x0 + 3, yp, 74, 26, "#c9ced6", DK, 2, 2) + ln(x0 + 40, yp + 26, x0 + 40, yp + 50, DK, 4)
        b += tx(x0 + 40, 222, f"pistão no {nome}", "middle", True, sz=12)
    b += tx(90, 58, "V" + sub("c"), "middle", True, c)
    b += tx(250, 104, "V" + sub("c") + " + V" + sub("d"), "middle", True, c)
    b += ar(305, 70, 305, 158, None, 1.5) + ar(305, 158, 305, 70, None, 1.5) + tx(312, 118, "curso", sz=12)
    b += ln(200, 70, 312, 70, GR, 1, "3 3")
    b += ar(212, 22, 288, 22, None, 1.5) + ar(288, 22, 212, 22, None, 1.5) + tx(250, 16, "D", "middle", True)
    return S(340, 235, b, c)


def mc_tempos():
    c = MC; b = ""
    dados = (("admissão", 150, "↓", (1, 0), "#cfe3f7"), ("compressão", 60, "↑", (0, 0), "#cfe3f7"),
             ("expansão", 150, "↓", (0, 0), "#ffd2a8"), ("escape", 60, "↑", (0, 1), "#dcdcdc"))
    for i, (nome, yp, seta, (va, ve), cor) in enumerate(dados):
        x = 15 + i * 82
        b += ln(x, 40, x, 190, DK, 2.5) + ln(x + 60, 40, x + 60, 190, DK, 2.5)
        b += ln(x, 40, x + 12 if not va else x + 4, 40, DK, 2.5) + ln(x + 48 if not ve else x + 56, 40, x + 60, 40, DK, 2.5) + ln(x + 22, 40, x + 38, 40, DK, 2.5)
        b += ln(x + 16, 22, x + 16, 36 if not va else 46, DK, 2) + ln(x + 44, 22, x + 44, 36 if not ve else 46, DK, 2)
        b += rc(x + 2, 42, 56, yp - 42, cor, "none", 0) + rc(x + 3, yp, 54, 20, "#c9ced6", DK, 2, 2)
        b += tx(x + 30, yp + 48 if yp < 100 else yp - 14, seta, "middle", True, c, 20)
        if nome == "expansão": b += tx(x + 30, 58, "✷", "middle", True, c, 16)
        b += tx(x + 30, 212, f"{i + 1}. {nome}", "middle", True, sz=10.5)
    b += tx(170, 232, "4 tempos = 2 voltas do virabrequim", "middle", col=GR, sz=11.5)
    return S(345, 240, b, c)


def mc_lambda():
    c = MC
    b = '<defs><linearGradient id="lg" x1="0" x2="1"><stop offset="0" stop-color="#E5484D"/><stop offset=".5" stop-color="#30A46C"/><stop offset="1" stop-color="#0090FF"/></linearGradient></defs>'
    b += rc(30, 80, 280, 28, "url(#lg)", DK, 1.5, 6)
    for x, t in ((30, "0,8"), (170, "1,0"), (310, "1,2")):
        b += ln(x, 108, x, 118, DK, 2) + tx(x, 134, t, "middle", True)
    b += tx(170, 70, "λ = 1: mistura ideal (14,7:1 na gasolina)", "middle", True, sz=12)
    b += tx(30, 160, "λ &lt; 1: rica", b=True, col="#E5484D") + tx(30, 176, "sobra combustível", col=GR, sz=12)
    b += tx(310, 160, "λ &gt; 1: pobre", "end", True, "#0090FF") + tx(310, 176, "sobra ar", "end", col=GR, sz=12)
    b += tx(170, 206, "catalisador de 3 vias só funciona perto de λ = 1", "middle", col=GR, sz=11.5)
    return S(340, 220, b, c)


L2 = {
"Ciclos de Potência": dict(
 fx=[
  ("Rendimento de qualquer ciclo", r"\eta = \dfrac{w_{líq}}{q_{entra}} = 1 - \dfrac{q_{sai}}{q_{entra}}", "w_líq = trabalho líquido".replace("w_líq", "w<sub>líq</sub>")),
  ("Rankine: turbina e bomba", r"w_t = h_3 - h_4 \qquad w_b = v\,\Delta p", "estados numerados como na figura"),
  ("Rankine: calor na caldeira", r"q_{entra} = h_3 - h_2", "h = entalpia (tabela de vapor)"),
  ("Brayton (turbina a gás)", r"\eta = 1 - \dfrac{1}{r_p^{(k-1)/k}}", "r<sub>p</sub> = razão de pressões do compressor"),
  ("Otto (motor a gasolina)", r"\eta = 1 - \dfrac{1}{r^{\,k-1}}", "r = taxa de compressão"),
  ("Eficiência isentrópica", r"\eta_{turb} = \dfrac{\Delta h_{real}}{\Delta h_{s}} \qquad \eta_{comp} = \dfrac{\Delta h_{s}}{\Delta h_{real}}", "turbina: o real é menor; compressor: o real é maior"),
  ("Back work ratio", r"bwr = \dfrac{w_{comp}}{w_{turb}}", "alto no Brayton (40 a 80%), baixo no Rankine"),
  ("Ciclo combinado", r"\eta = \eta_g + \eta_v\,(1 - \eta_g)", "g = turbina a gás; v = ciclo a vapor"),
  ("Heat rate", r"HR = \dfrac{3.600}{\eta}\;\text{\small kJ/kWh}", "quanto menor, melhor"),
 ],
 figs=[
  (cp_rankine(), "Rankine: bomba (1→2), caldeira (2→3), turbina (3→4), condensador (4→1)."),
  (cp_ts(), "Rankine no T-s: a área dentro do ciclo é o trabalho líquido."),
  (cp_brayton(), "Brayton: compressor, câmara de combustão e turbina no mesmo eixo."),
  (cp_otto(), "Otto no p-v: duas adiabáticas e duas a volume constante."),
 ]),
"Máquinas de Fluxo": dict(
 fx=[
  ("Potência hidráulica", r"P_h = \rho\,g\,Q\,H", "H = altura manométrica"),
  ("Potência no eixo", r"P_{eixo} = \dfrac{\rho\,g\,Q\,H}{\eta}", "η = rendimento da bomba"),
  ("Altura do sistema", r"H = \Delta z + \dfrac{\Delta p}{\rho g} + h_f", "desnível + diferença de pressão + perdas"),
  ("NPSH disponível", r"\begin{aligned}NPSH_d &= \dfrac{p_{atm} - p_v}{\rho\,g}\\ &\quad - z_s - h_{f,s}\end{aligned}", "não cavita se NPSH<sub>d</sub> &gt; NPSH<sub>r</sub>"),
  ("Leis de afinidade (rotação)", r"\dfrac{Q_2}{Q_1} = \dfrac{n_2}{n_1} \qquad \dfrac{H_2}{H_1} = \left(\dfrac{n_2}{n_1}\right)^{2} \qquad \dfrac{P_2}{P_1} = \left(\dfrac{n_2}{n_1}\right)^{3}", "mesma bomba, rotação diferente"),
  ("Rotação específica", r"n_s = \dfrac{n\,\sqrt{Q}}{H^{3/4}}", "baixa: radial; alta: axial"),
  ("Equação de Euler", r"H = \dfrac{u_2\,c_{u2} - u_1\,c_{u1}}{g}", "u = velocidade da pá; c<sub>u</sub> = componente tangencial"),
 ],
 figs=[
  (mf_ponto(), "A bomba trabalha onde a curva dela cruza a curva do sistema."),
  (mf_assoc(), "Série dobra a altura; paralelo dobra a vazão (na curva da bomba, não no sistema)."),
  (mf_npsh(), "NPSH: quanto mais alta a bomba e maior a perda na sucção, menor a folga contra a cavitação."),
  (mf_turbinas(), "Escolha da turbina pela queda e pela vazão."),
 ]),
"Elementos de Máquinas": dict(
 fx=[
  ("Potência e torque", r"P = T\,\omega \qquad T = \dfrac{9.550\,P}{n}", "T em N·m, P em kW, n em rpm"),
  ("Relação de transmissão", r"i = \dfrac{z_2}{z_1} = \dfrac{n_1}{n_2}", "z = número de dentes"),
  ("Torque na saída do redutor", r"T_2 = T_1\,i\,\eta", "a rotação cai e o torque sobe"),
  ("Diâmetro primitivo", r"d = m\,z \qquad a = \dfrac{m\,(z_1 + z_2)}{2}", "m = módulo; a = distância entre centros"),
  ("Correias e polias", r"n_1\,d_1 = n_2\,d_2 \qquad v = \dfrac{\pi\,d\,n}{60}", "v em m/s com d em m e n em rpm"),
  ("Vida do rolamento", r"L_{10} = \left(\dfrac{C}{P}\right)^{p}", "milhões de voltas; p = 3 esferas, 10/3 rolos"),
  ("Torque de aperto", r"T = K\,F\,d", "K ≈ 0,2 (seco); F = força no parafuso"),
  ("Mola helicoidal", r"k = \dfrac{G\,d^{4}}{8\,D^{3}\,N}", "d = arame; D = diâmetro da mola; N = espiras ativas"),
  ("Chaveta (cisalhamento)", r"\tau = \dfrac{2\,T}{d\,b\,L}", "d = eixo; b = largura; L = comprimento da chaveta"),
 ],
 figs=[
  (em_engrenagem(), "Par de engrenagens: o pinhão gira mais rápido; a coroa entrega mais torque."),
  (em_correia(), "Correia: a velocidade da correia é a mesma nas duas polias."),
  (em_molas(), "Molas em série ficam mais moles; em paralelo, mais duras."),
  (em_rolamento(), "Vida do rolamento: cai com o cubo da carga."),
 ]),
"Motores de Combustão": dict(
 fx=[
  ("Cilindrada", r"V_d = \dfrac{\pi\,D^{2}}{4}\,s\,z", "D = diâmetro; s = curso; z = cilindros"),
  ("Taxa de compressão", r"r = \dfrac{V_d + V_c}{V_c}", "por cilindro; V<sub>c</sub> = câmara"),
  ("Potência", r"P = \dfrac{2\pi\,n\,T}{60}", "n em rpm; T = torque"),
  ("Potência pela PME", r"P = \dfrac{PME\cdot V_d\cdot n}{60\,x}", "x = 2 no 4 tempos, 1 no 2 tempos"),
  ("Velocidade média do pistão", r"v_p = \dfrac{2\,s\,n}{60}", "s = curso"),
  ("Rendimento térmico", r"\eta = \dfrac{3.600}{CEC\cdot PCI}", "CEC em kg/kWh; PCI em kJ/kg"),
  ("Rendimento mecânico", r"\eta_m = \dfrac{P_{efetiva}}{P_{indicada}}", "a diferença é a potência de atrito"),
  ("Lambda", r"\lambda = \dfrac{(A/C)_{real}}{(A/C)_{esteq}}", "λ &gt; 1 pobre; λ &lt; 1 rica"),
 ],
 figs=[
  (mc_cilindro(), "Cilindrada e câmara: a taxa de compressão compara o volume no PMI com o volume no PMS."),
  (mc_tempos(), "Os 4 tempos: só a expansão produz trabalho."),
  (mc_lambda(), "Lambda: rica, estequiométrica ou pobre."),
 ]),
}
