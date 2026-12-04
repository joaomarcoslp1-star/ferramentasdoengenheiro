# -*- coding: utf-8 -*-
"""Resumos v2, lote 4: Corrosão, Eletrotécnica, Estatística, Segurança e NRs."""
from figkit import *

AZ = "#4b6b9a"


def sub(s):
    return f"<tspan font-size='9' dy='3'>{s}</tspan><tspan dy='-3'></tspan>"


# ---------------- Corrosão ----------------
CO = "#30A46C"


def co_pilha():
    c = CO
    b = rc(30, 90, 280, 110, tint(AZ, .2), DK, 2, 4) + tx(170, 190, "eletrólito (água, solo)", "middle", col=GR, sz=12)
    b += rc(70, 60, 30, 110, "#a7adb6", DK, 2) + rc(240, 60, 30, 110, "#d8a657", DK, 2)
    b += pa("M85,60 L85,30 L255,30 L255,60", DK, 2.5) + ar(130, 22, 210, 22, c, 2.5) + tx(170, 16, "elétrons", "middle", True, c, 12)
    for y in (110, 135, 158):
        b += pa(f"M100,{y} q 6,-5 12,0 t 12,0", c, 2) + tx(130, y + 4, "M⁺", b=True, col=c, sz=11)
    b += tx(85, 218, "ânodo: corrói", "middle", True, "#E5484D", 12) + tx(255, 218, "cátodo: protegido", "middle", True, c, 12)
    return S(345, 230, b, c)


def co_serie():
    c = CO
    metais = ("magnésio", "zinco", "alumínio", "aço carbono", "cobre", "inox passivo", "titânio")
    b = '<defs><linearGradient id="gs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E5484D"/><stop offset="1" stop-color="#30A46C"/></linearGradient></defs>'
    b += rc(40, 20, 14, 190, "url(#gs)", "none", 0, 7)
    for i, m in enumerate(metais):
        y = 34 + i * 28
        b += rc(70, y - 14, 130, 24, "#fff", DK, 1.5, 6) + tx(135, y + 3, m, "middle", True, sz=12)
    b += tx(215, 38, "mais ativo:", b=True, col="#E5484D", sz=12) + tx(215, 54, "vira ânodo e corrói", col=GR, sz=11.5)
    b += tx(215, 190, "mais nobre:", b=True, col=c, sz=12) + tx(215, 206, "vira cátodo", col=GR, sz=11.5)
    b += tx(215, 120, "(água do mar)", col=GR, sz=11.5)
    return S(345, 225, b, c)


def co_catodica():
    c = CO
    b = rc(10, 60, 325, 150, "#eadfcf", "none", 0) + ln(10, 60, 335, 60, "#8a7252", 2) + tx(20, 52, "solo", col=GR, sz=12)
    b += rc(40, 95, 260, 30, "#a7adb6", DK, 2, 14) + tx(170, 115, "tubulação (cátodo)", "middle", True, sz=12)
    b += rc(140, 170, 60, 26, "#c0c6cf", DK, 2, 4) + tx(170, 188, "Zn", "middle", True, sz=12)
    b += pa("M200,183 L250,183 L250,125", DK, 2)
    for x in (120, 220):
        b += ar(170 + (x - 170) * 0.3, 168, x, 128, c, 2.2)
    b += tx(335, 200, "o zinco corrói", "end", True, "#E5484D", 12) + tx(335, 214, "no lugar do tubo", "end", col=GR, sz=12)
    b += tx(330, 30, "ânodo de sacrifício", "end", True, c, 12)
    return S(345, 220, b, c)


def co_gota():
    c = CO
    b = rc(20, 150, 300, 30, "#a7adb6", DK, 2)
    b += pa("M50,150 C 70,70 270,70 290,150 z", AZ, 2, tint(AZ, .25))
    b += pa("M140,150 q 30,18 60,0", "#E5484D", 3, "#f3b6b8")
    b += tx(170, 126, "centro: menos O₂", "middle", True, "#E5484D", 12) + tx(170, 142, "ânodo, corrói", "middle", col="#E5484D", sz=11.5)
    b += tx(62, 84, "borda:", "end", True, c, 12) + tx(62, 100, "mais O₂", "end", col=c, sz=11.5)
    b += tx(170, 205, "mesma ideia nas frestas e sob depósitos", "middle", col=GR, sz=11.5)
    return S(345, 215, b, c)


# ---------------- Eletrotécnica ----------------
EL = "#E2B800"; ELT = "#8a6d00"


def el_triangulo():
    c = EL
    b = pa("M60,180 L270,180 L270,60 z", DK, 2.5, tint(c, .25))
    b += pa("M100,180 A 40 40 0 0 0 97,159", DK, 1.8) + tx(108, 172, "φ", b=True)
    b += tx(165, 200, "P (ativa, W)", "middle", True) + tx(280, 116, "Q", b=True, sz=13) + tx(280, 132, "(reativa, var)", col=GR, sz=11)
    b += tx(150, 108, "S (aparente, VA)", "end", True, ELT, 12)
    b += tx(20, 30, "fator de potência = cos φ = P / S", b=True, col=ELT, sz=12)
    return S(345, 215, b, c)


def _bob(x1, y1, x2, y2, c):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; nx, ny = -uy, ux
    pts = [(x1, y1), (x1 + ux * L * .3, y1 + uy * L * .3)]
    for i in range(6):
        t = .3 + .4 * (i + .5) / 6; s = 8 if i % 2 == 0 else -8
        pts.append((x1 + ux * L * t + nx * s, y1 + uy * L * t + ny * s))
    pts += [(x1 + ux * L * .7, y1 + uy * L * .7), (x2, y2)]
    return pa(poly(pts), c, 2.4)


def el_ligacoes():
    c = EL
    cx, cy = 85, 105; b = ""
    for a in (-90, 30, 150):
        r = math.radians(a); b += _bob(cx, cy, cx + 70 * math.cos(r), cy + 70 * math.sin(r), DK)
    b += ci(cx, cy, 4, DK, DK, 1)
    b += tx(cx, 200, "estrela (Y)", "middle", True) + tx(cx, 216, "V" + sub("L") + " = √3·V" + sub("F"), "middle", True, ELT, 11.5) + tx(cx, 232, "I" + sub("L") + " = I" + sub("F"), "middle", True, ELT, 11.5)
    P = [(255, 40), (315, 150), (195, 150)]
    for i in range(3): b += _bob(*P[i], *P[(i + 1) % 3], DK)
    b += tx(255, 200, "triângulo (Δ)", "middle", True) + tx(255, 216, "V" + sub("L") + " = V" + sub("F"), "middle", True, ELT, 11.5) + tx(255, 232, "I" + sub("L") + " = √3·I" + sub("F"), "middle", True, ELT, 11.5)
    return S(345, 242, b, c)


def el_trafo():
    c = EL
    b = rc(110, 40, 120, 140, "none", DK, 14) + rc(110, 40, 120, 140, "none", "#8b95a3", 10)
    for i in range(7): b += pa(f"M98,{62 + i * 14} q 14,-7 28,0", c, 3)
    for i in range(4): b += pa(f"M214,{78 + i * 20} q 14,-9 28,0", c, 3)
    b += ar(20, 70, 90, 70, None, 2) + tx(20, 60, "V" + sub("1") + ", I" + sub("1"), b=True, sz=12) + tx(60, 160, "N" + sub("1"), "middle", True, ELT)
    b += ar(250, 70, 325, 70, None, 2) + tx(325, 60, "V" + sub("2") + ", I" + sub("2"), "end", True, sz=12) + tx(290, 160, "N" + sub("2"), "middle", True, ELT)
    b += tx(170, 205, "menos espiras: a tensão cai e a corrente sobe", "middle", col=GR, sz=11.5)
    return S(345, 220, b, c)


# ---------------- Estatística ----------------
ES = "#7CB518"; EST = "#4f7a0a"


def es_normal():
    c = ES; x0, y0, sx, sy = 172, 190, 46, 150
    f = lambda z: math.exp(-z * z / 2)
    b = ""
    for k, op in ((3, .18), (2, .32), (1, .55)):
        pts = [(x0 - k * sx, y0)] + [(x0 + z * sx, y0 - sy * f(z)) for z in [i / 20 - k for i in range(0, 40 * k + 1)]] + [(x0 + k * sx, y0)]
        b += pa(poly(pts) + " z", "none", 0, c, op=op)
    b += pa(poly([(x0 + z * sx, y0 - sy * f(z)) for z in [i / 20 - 3.6 for i in range(145)]]), DK, 2.5)
    b += ln(10, y0, 335, y0, DK, 1.8)
    for k in (-3, -2, -1, 0, 1, 2, 3):
        b += tx(x0 + k * sx, y0 + 16, ("μ" if k == 0 else f"{k:+d}σ"), "middle", col=GR, sz=11)
    b += tx(x0, 120, "68%", "middle", True, sz=13) + tx(x0 + 1.5 * sx, 175, "95%", "middle", True, EST, 11) + tx(x0 + 2.55 * sx, 160, "99,7%", "middle", True, EST, 11)
    return S(345, 215, b, c)


def es_confiab():
    c = ES
    b = ""
    for i in range(3):
        x = 30 + i * 100; b += rc(x, 40, 60, 34, tint(c, .3), DK, 2, 4) + tx(x + 30, 62, f"R{i + 1}", "middle", True)
        if i < 2: b += ln(x + 60, 57, x + 100, 57, DK, 2)
    b += tx(170, 100, "série: R = R₁·R₂·R₃ (cai)", "middle", True, EST, 12)
    b += ln(60, 160, 120, 160, DK, 2) + ln(120, 140, 120, 180, DK, 2) + ln(220, 140, 220, 180, DK, 2) + ln(220, 160, 280, 160, DK, 2)
    for y, n in ((140, 1), (180, 2)):
        b += ln(120, y, 140, y, DK, 2) + rc(140, y - 15, 60, 30, tint(c, .3), DK, 2, 4) + tx(170, y + 5, f"R{n}", "middle", True) + ln(200, y, 220, y, DK, 2)
    b += tx(170, 218, "paralelo: R = 1 − (1 − R₁)(1 − R₂) (sobe)", "middle", True, EST, 12)
    return S(345, 230, b, c)


def es_banheira():
    c = ES; x0, y0 = 45, 200; b = eixos(x0, y0, 290, 185, "tempo", "λ(t)")
    b += pa(f"M{x0 + 5},40 C {x0 + 30},120 {x0 + 60},140 {x0 + 100},140 L{x0 + 190},140 C {x0 + 240},140 {x0 + 260},110 {x0 + 285},40", c, 3.2)
    b += ln(x0 + 100, 30, x0 + 100, y0, LG, 1, "4 4") + ln(x0 + 190, 30, x0 + 190, y0, LG, 1, "4 4")
    b += tx(x0 + 52, 168, "infância", "middle", True, sz=11.5) + tx(x0 + 52, 184, "β &lt; 1", "middle", True, EST, 11.5)
    b += tx(x0 + 145, 168, "aleatória", "middle", True, sz=11.5) + tx(x0 + 145, 184, "β = 1", "middle", True, EST, 11.5)
    b += tx(x0 + 238, 168, "desgaste", "middle", True, sz=11.5) + tx(x0 + 238, 184, "β &gt; 1", "middle", True, EST, 11.5)
    return S(345, 225, b, c)


def es_cpk():
    c = ES; y0 = 185; f = lambda z: math.exp(-z * z / 2)
    b = ln(10, y0, 335, y0, DK, 1.8)
    b += ln(60, 30, 60, y0, "#E5484D", 2.5) + ln(290, 30, 290, y0, "#E5484D", 2.5)
    b += tx(60, 24, "LIE", "middle", True, "#E5484D", 12) + tx(290, 24, "LSE", "middle", True, "#E5484D", 12)
    b += pa(poly([(175 + z * 30, y0 - 120 * f(z)) for z in [i / 10 - 3.5 for i in range(71)]]), GR, 2, dash="5 4")
    b += pa(poly([(225 + z * 30, y0 - 120 * f(z)) for z in [i / 10 - 3.5 for i in range(71)]]), c, 3)
    b += tx(175, 205, "centrado: Cpk = Cp", "middle", col=GR, sz=11.5)
    b += tx(70, 50, "deslocado:", b=True, col=EST, sz=12) + tx(70, 66, "Cp igual,", col=EST, sz=11.5) + tx(70, 82, "Cpk menor", b=True, col=EST, sz=12)
    return S(345, 215, b, c)


# ---------------- Segurança e NRs ----------------
SG = "#FF8C00"; SGT = "#a85a00"


def sg_hierarquia():
    c = SG
    niveis = ("eliminação", "substituição", "proteção coletiva (EPC)", "medidas administrativas", "EPI")
    b = ""
    for i, n in enumerate(niveis):
        w = 300 - i * 52; x = 172 - w / 2; y = 22 + i * 36
        b += rc(x, y, w, 30, tint(c, .85 - i * .15), "#fff", 2, 4) + tx(172, y + 20, n, "middle", True, "#fff" if i < 2 else DK, 12)
    b += ar(332, 30, 332, 190, None, 2) + tx(326, 210, "menos eficaz", "end", col=GR, sz=11)
    b += tx(20, 214, "mais eficaz em cima", col=GR, sz=11)
    return S(345, 222, b, c)


def sg_ruido():
    c = SG
    dados = ((85, 8, "8 h"), (90, 4, "4 h"), (95, 2, "2 h"), (100, 1, "1 h"), (105, 0.5, "30 min"), (110, 0.25, "15 min"))
    b = tx(20, 18, "NR-15: tempo máximo por dia", b=True, sz=12)
    for i, (db, h, lab) in enumerate(dados):
        y = 32 + i * 30; w = h * 28
        b += tx(70, y + 17, f"{db} dB(A)", "end", True, sz=12) + rc(80, y + 2, w, 22, c, "none", 0, 3) + tx(86 + w, y + 18, lab, b=True, col=SGT, sz=12)
    b += tx(20, 230, "cada +5 dB(A): o tempo cai pela metade", b=True, col=SGT, sz=12)
    return S(345, 240, b, c)


def sg_numeros():
    c = SG
    itens = (("NR-10", "alta tensão", "&gt; 1.000 V CA"), ("NR-35", "trabalho em altura", "&gt; 2 m"), ("NR-33", "O₂ seguro", "19,5% a 23%"),
             ("NR-20", "inflamável", "fulgor ≤ 60 °C"), ("NR-13", "caldeira A", "≥ 1.960 kPa"), ("NR-5", "mandato CIPA", "1 ano"))
    b = ""
    for i, (nr, o, v) in enumerate(itens):
        x = 12 + (i % 3) * 110; y = 12 + (i // 3) * 104
        b += rc(x, y, 102, 94, "#fff", c, 2, 8) + rc(x, y, 102, 24, c, c, 2, 8) + rc(x, y + 14, 102, 10, c, "none", 0)
        b += tx(x + 51, y + 17, nr, "middle", True, "#fff", 12) + tx(x + 51, y + 48, o, "middle", col=GR, sz=11)
        b += tx(x + 51, y + 74, v, "middle", True, SGT, 12.5)
    return S(345, 222, b, c)


L4 = {
"Corrosão": dict(
 fx=[
  ("Lei de Faraday", r"m = \dfrac{I\,t\,M}{n\,F}", "F = 96.485 C/mol; n = elétrons por átomo"),
  ("Taxa de corrosão (espessura)", r"\text{taxa} = \dfrac{\Delta m}{\rho\,A\,t}", "Δm = massa perdida; A = área exposta"),
  ("Vida remanescente", r"\text{vida} = \dfrac{e_{atual} - e_{mín}}{\text{taxa}}", "e = espessura"),
  ("Sobre-espessura de corrosão", r"e_{corr} = \text{taxa}\times\text{vida}", "vida de projeto; soma-se à espessura de cálculo"),
  ("Corrente de proteção catódica", r"I = A_{exposta}\times i", "i = densidade de corrente (mA/m²)"),
  ("Massa de ânodo", r"m = \dfrac{I\,t}{C\cdot u}", "C = capacidade (A·h/kg); u = fator de utilização"),
 ],
 figs=[
  (co_pilha(), "Pilha de corrosão: precisa de ânodo, cátodo, eletrólito e ligação elétrica."),
  (co_serie(), "Série galvânica: o metal de cima corrói quando ligado a um de baixo."),
  (co_catodica(), "Proteção catódica com ânodo de sacrifício."),
  (co_gota(), "Aeração diferencial: a parte com menos oxigênio é o ânodo."),
 ]),
"Eletrotécnica": dict(
 fx=[
  ("Lei de Ohm", r"V = R\,I", "V em volts, R em ohms, I em ampères"),
  ("Potência", r"P = V\,I = R\,I^{2} = \dfrac{V^{2}}{R}", "em W"),
  ("Resistores", r"R_{série} = \sum R_i \qquad \dfrac{1}{R_{paralelo}} = \sum \dfrac{1}{R_i}", "em paralelo, fica menor que o menor"),
  ("Potência trifásica", r"P = \sqrt{3}\,V_L\,I_L\cos\varphi", "valores de linha"),
  ("Triângulo de potências", r"S^{2} = P^{2} + Q^{2} \qquad \cos\varphi = \dfrac{P}{S}", "S em VA, Q em var"),
  ("Correção do fator de potência", r"Q_c = P\,(\text{tg}\,\varphi_1 - \text{tg}\,\varphi_2)", "potência do banco de capacitores"),
  ("Motor de indução", r"n_s = \dfrac{120\,f}{p} \qquad s = \dfrac{n_s - n}{n_s}", "p = número de polos; s = escorregamento"),
  ("Transformador", r"\dfrac{V_1}{V_2} = \dfrac{N_1}{N_2} = \dfrac{I_2}{I_1}", "a potência se conserva (ideal)"),
  ("Reatâncias", r"X_L = 2\pi f L \qquad X_C = \dfrac{1}{2\pi f C}", "indutor cresce com f; capacitor cai"),
 ],
 figs=[
  (el_triangulo(), "Triângulo de potências: capacitores reduzem Q e melhoram o fator de potência."),
  (el_ligacoes(), "Ligações estrela e triângulo."),
  (el_trafo(), "Transformador abaixador."),
 ]),
"Estatística": dict(
 fx=[
  ("Variância amostral", r"s^{2} = \dfrac{\sum (x - \bar x)^{2}}{n - 1} \qquad CV = \dfrac{s}{\bar x}", "divide por n − 1 na amostra"),
  ("Eventos independentes", r"P(A \cap B) = P(A)\,P(B)", "pelo menos um: 1 − Π(1 − p<sub>i</sub>)"),
  ("*Bayes", r"P(A|B) = \dfrac{P(B|A)\,P(A)}{P(B)}", "probabilidade “de trás para frente”"),
  ("*Binomial", r"P(X = k) = \binom{n}{k}\,p^{k}\,(1 - p)^{n-k}", "n tentativas, k sucessos"),
  ("Poisson", r"P(X = k) = \dfrac{\lambda^{k}\,e^{-\lambda}}{k!}", "λ = média de ocorrências no intervalo"),
  ("Normal padronizada", r"z = \dfrac{x - \mu}{\sigma}", "use a tabela de z"),
  ("Intervalo de confiança da média", r"\bar x \pm z\,\dfrac{\sigma}{\sqrt n}", "95%: z = 1,96"),
  ("*Confiabilidade", r"R_{série} = \prod R_i \qquad R_{paralelo} = 1 - \prod (1 - R_i)", "exponencial: R = e<sup>−λt</sup>, MTBF = 1/λ"),
  ("Disponibilidade", r"A = \dfrac{MTBF}{MTBF + MTTR}", "MTTR = tempo médio de reparo"),
  ("*Capacidade do processo", r"C_p = \dfrac{LSE - LIE}{6\sigma} \qquad C_{pk} = \dfrac{\min(LSE - \mu;\ \mu - LIE)}{3\sigma}", "C<sub>pk</sub> considera o deslocamento da média"),
 ],
 figs=[
  (es_normal(), "Regra 68-95-99,7 da distribuição normal."),
  (es_confiab(), "Série: basta um falhar. Paralelo: todos precisam falhar."),
  (es_banheira(), "Curva da banheira e o parâmetro β de Weibull."),
  (es_cpk(), "Cp mede a largura; Cpk também mede se o processo está centrado."),
 ]),
"Segurança e NRs": dict(
 fx=[
  ("Taxa de frequência", r"TF = \dfrac{N\times 10^{6}}{HHT}", "N = acidentes; HHT = horas-homem trabalhadas"),
  ("*Taxa de gravidade", r"TG = \dfrac{(\text{dias perdidos} + \text{debitados})\times 10^{6}}{HHT}", "NBR 14280"),
  ("Dose de ruído", r"D = \sum \dfrac{C_i}{T_i} \le 1", "C = tempo exposto; T = tempo permitido"),
  ("Tempo permitido (NR-15)", r"T = \dfrac{8}{2^{(L - 85)/5}}\;\text{\small horas}", "L em dB(A)"),
  ("*IBUTG sem carga solar", r"IBUTG = 0{,}7\,t_{bn} + 0{,}3\,t_g", "bn = bulbo úmido natural; g = globo"),
  ("*IBUTG com carga solar", r"IBUTG = 0{,}7\,t_{bn} + 0{,}1\,t_{bs} + 0{,}2\,t_g", "bs = bulbo seco"),
  ("NR-13: grupo do vaso", r"P\cdot V\;\text{\small (MPa·m³)}", "grupo 1 ≥ 100; 2 ≥ 30; 3 ≥ 2,5; 4 ≥ 1; 5 &lt; 1"),
 ],
 figs=[
  (sg_hierarquia(), "Hierarquia de controle: EPI é a última opção."),
  (sg_ruido(), "Limites de exposição ao ruído contínuo (NR-15, Anexo 1)."),
  (sg_numeros(), "Números que mais caem nas NRs."),
 ]),
}
