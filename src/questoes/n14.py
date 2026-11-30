# -*- coding: utf-8 -*-
# Lote 14 (30/11/2026): Dinâmica, 30 questões (MEC-D01 a MEC-D30).
import math
from nbase import num, con, br

M = "Dinâmica"
g = 10.0

num("MEC-D01", M, "Movimento uniformemente variado",
    "Um carrinho parte do repouso com aceleração constante de 2 m/s². A distância percorrida em 5 s, em m, é",
    25.0, [10.0, 50.0, 12.5, 100.0], d=0,
    res="s = v₀t + at²/2 = 0 + 2 × 25/2 = <b>25 m</b>. Esquecer o ½ dá 50 m.")

num("MEC-D02", M, "Queda livre",
    "Uma peça cai do repouso de uma altura de 20 m. Desprezando o ar, a velocidade ao tocar o chão, em m/s, é (g = 10 m/s²)",
    20.0, [200.0, 14.1, 40.0, 10.0], d=0,
    res="v = √(2gh) = √(2 × 10 × 20) = √400 = <b>20 m/s</b>.")

num("MEC-D03", M, "Lançamento horizontal",
    "Uma bola é lançada horizontalmente a 10 m/s do alto de uma plataforma de 5 m. A distância horizontal até tocar o chão, em m, é (g = 10 m/s²)",
    10.0, [5.0, 20.0, 14.1, 50.0], d=0,
    res="Tempo de queda: h = gt²/2 → t = √(2 × 5/10) = 1 s. Alcance = v<sub>x</sub> × t = 10 × 1 = <b>10 m</b>. O movimento horizontal é uniforme e independente da queda.")

num("MEC-D04", M, "Alcance de lançamento oblíquo",
    "Um projétil é lançado do solo a 20 m/s, com ângulo de 45°. Desprezando o ar, o alcance horizontal, em m, é (g = 10 m/s²)",
    40.0, [20.0, 28.3, 80.0, 10.0], d=0,
    res="R = v² sen(2θ)/g = 400 × sen 90°/10 = <b>40 m</b>. 45° dá o alcance máximo em terreno plano.")

num("MEC-D05", M, "Aceleração centrípeta",
    "Um ponto percorre uma circunferência de raio 5 m com velocidade escalar constante de 10 m/s. A aceleração, em m/s², é",
    20.0, [2.0, 50.0, 0.0, 500.0], d=0,
    res="Velocidade constante em módulo, mas a direção muda: a<sub>c</sub> = v²/r = 100/5 = <b>20 m/s²</b>, apontando para o centro. Marcar zero é a pegadinha.")

w = 1200 * 2 * math.pi / 60
num("MEC-D06", M, "Rotação em rad/s",
    "Um eixo gira a 1.200 rpm. A velocidade angular, em rad/s, é, aproximadamente,",
    w, [20.0, 7540.0, 62.8, 188.5], d=1,
    res=f"ω = 2πn/60 = 2π × 1.200/60 = 40π ≈ <b>{br(w,1)} rad/s</b>. 20 é a rotação em rotações por segundo (Hz), sem o 2π.")

v = w * 0.25
num("MEC-D07", M, "Velocidade periférica",
    "Um disco de 0,5 m de diâmetro gira a 1.200 rpm. A velocidade na borda, em m/s, é, aproximadamente,",
    v, [62.8, 10.0, 15.7, 600.0], d=1,
    res=f"v = ωr = 125,7 × 0,25 = <b>{br(v,1)} m/s</b>. Usar o diâmetro no lugar do raio dobra o resultado (62,8 m/s).")

num("MEC-D08", M, "Segunda lei com atrito",
    "Um bloco de 10 kg é puxado sobre um piso horizontal por uma força horizontal de 50 N. O coeficiente de atrito cinético é 0,2. A aceleração do bloco, em m/s², é (g = 10 m/s²)",
    3.0, [5.0, 7.0, 2.0, 4.8], d=1,
    res="Atrito = μN = 0,2 × 10 × 10 = 20 N. a = (50 − 20)/10 = <b>3,0 m/s²</b>. Sem o atrito daria 5,0.")

num("MEC-D09", M, "Plano inclinado sem atrito",
    "Um bloco desliza sem atrito por um plano inclinado de 30°. A aceleração ao longo do plano, em m/s², é (g = 10 m/s²)",
    5.0, [8.66, 10.0, 2.5, 5.77], d=1,
    res="Só a componente do peso paralela ao plano acelera: a = g sen θ = 10 × 0,5 = <b>5,0 m/s²</b>. g cos θ (8,66) é a componente normal.")

v10 = math.sqrt(2000 * 0.1 ** 2 / 0.5)
num("MEC-D10", M, "Mola e energia",
    "Uma mola de rigidez 2.000 N/m, comprimida 10 cm, lança um bloco de 0,5 kg numa superfície lisa. A velocidade do bloco ao deixar a mola, em m/s, é, aproximadamente,",
    v10, [20.0, 40.0, 2.0, 4.47], d=2,
    res=f"½kx² = ½mv² → v = x√(k/m) = 0,1 × √(2.000/0,5) = 0,1 × 63,2 = <b>{br(v10,2)} m/s</b>. A compressão entra em metro e ao quadrado na energia.")

num("MEC-D11", M, "Força de frenagem",
    "Um carro de 1.000 kg a 20 m/s freia até parar em 40 m. A força média de frenagem, em N, é",
    5000.0, [500.0, 10000.0, 2500.0, 200000.0], d=0,
    res="Teorema trabalho-energia: F × d = ½mv² → F = ½ × 1.000 × 400/40 = <b>5.000 N</b>. Os 200.000 J são a energia cinética que os freios transformam em calor.")

num("MEC-D12", M, "Impulso e força média",
    "Uma bola de 0,5 kg chega a uma parede a 10 m/s e volta a 10 m/s, na mesma direção e sentido oposto. O contato dura 0,01 s. A força média da parede sobre a bola, em N, é",
    1000.0, [500.0, 0.0, 100.0, 2000.0], d=0,
    res="Δp = m(v<sub>f</sub> − v<sub>i</sub>) = 0,5 × [10 − (−10)] = 10 kg·m/s. F = Δp/Δt = 10/0,01 = <b>1.000 N</b>. Quem esquece a inversão do sentido calcula Δv = 10 e acha 500 N.")

num("MEC-D13", M, "Colisão perfeitamente inelástica",
    "Um carrinho de 2 kg a 6 m/s bate num carrinho de 1 kg parado e os dois seguem juntos. A velocidade após o choque, em m/s, é",
    4.0, [3.0, 6.0, 2.0, 4.9], d=1,
    res="Conservação da quantidade de movimento: 2 × 6 = (2 + 1)v → v = <b>4,0 m/s</b>. Em colisões, a quantidade de movimento se conserva mesmo quando a energia cinética não se conserva.")

num("MEC-D14", M, "Energia perdida na colisão",
    "Na colisão da questão anterior (2 kg a 6 m/s contra 1 kg parado, seguindo juntos a 4 m/s), a energia cinética dissipada, em J, é",
    12.0, [0.0, 24.0, 36.0, 6.0], d=0,
    res="Antes: ½ × 2 × 36 = 36 J. Depois: ½ × 3 × 16 = 24 J. Dissipado: <b>12 J</b> (vira calor, som e deformação).")

con("MEC-D15", M, "Coeficiente de restituição",
    "Numa colisão frontal, o coeficiente de restituição e",
    "vale 1 na colisão perfeitamente elástica e 0 na perfeitamente inelástica, em que os corpos seguem juntos",
    ["vale 0 na colisão perfeitamente elástica",
     "é a razão entre as massas dos corpos",
     "pode ser maior que 1 em colisões sem fontes de energia",
     "é a razão entre as energias cinéticas antes e depois"],
    res="e = (velocidade relativa de afastamento)/(velocidade relativa de aproximação). <b>e = 1</b>: elástica (conserva energia cinética); <b>e = 0</b>: os corpos saem grudados.")

num("MEC-D16", M, "Momento de inércia do disco",
    "O momento de inércia de um disco maciço de 10 kg e raio 0,2 m em relação ao seu eixo central, em kg·m², é",
    0.2, [0.4, 0.1, 2.0, 0.16], d=2,
    res="Disco maciço: I = mr²/2 = 10 × 0,04/2 = <b>0,20 kg·m²</b>. mr² (0,40) vale para um anel fino, com toda a massa na borda.")

w17 = 300 * 2 * math.pi / 60
t17 = w17 / (2 / 0.2)
num("MEC-D17", M, "Partida de um volante",
    "Um motor aplica torque constante de 2 N·m a um volante de momento de inércia 0,2 kg·m², partindo do repouso. O tempo para chegar a 300 rpm, em s, é, aproximadamente,",
    t17, [30.0, 0.3, 15.0, 1.57], d=2,
    res=f"α = T/I = 2/0,2 = 10 rad/s². ω = 300 rpm = 31,4 rad/s. t = ω/α = <b>{br(t17,2)} s</b>. Usar 300 direto (sem converter) dá 30 s.")

e18 = 0.5 * 2 * (600 * 2 * math.pi / 60) ** 2 / 1000
num("MEC-D18", M, "Energia de um volante",
    "Um volante com momento de inércia de 2 kg·m² gira a 600 rpm. A energia cinética armazenada, em kJ, é, aproximadamente,",
    e18, [360.0, 0.6, 7.9, 1.97], d=2,
    res=f"ω = 600 × 2π/60 = 62,8 rad/s. E = Iω²/2 = 2 × 62,8²/2 = 3.948 J ≈ <b>{br(e18,2)} kJ</b>. Com rpm no lugar de rad/s sairia 360 kJ, absurdo.")

v19 = math.sqrt(4 * g * 3 / 3)
num("MEC-D19", M, "Cilindro rolando",
    "Um cilindro maciço desce rolando, sem deslizar, uma rampa de 3 m de desnível, partindo do repouso. A velocidade do centro no fim da rampa, em m/s, é, aproximadamente, (g = 10 m/s²)",
    v19, [math.sqrt(60), 5.48, 4.47, 10.0], d=2,
    res=f"mgh = ½mv² + ½Iω², com I = mr²/2 e ω = v/r: mgh = ¾mv² → v = √(4gh/3) = √40 = <b>{br(v19,2)} m/s</b>. √(2gh) = 7,75 m/s seria um bloco deslizando sem atrito: parte da energia do cilindro vai para a rotação.")

T20 = 2 * math.pi * math.sqrt(1 / g)
num("MEC-D20", M, "Período do pêndulo",
    "O período de pequenas oscilações de um pêndulo simples de 1 m de comprimento é, aproximadamente, (g = 10 m/s²)",
    T20, [0.32, 3.16, 6.28, 1.0], d=2, fmt=lambda v: br(v, 2) + " s",
    res=f"T = 2π√(L/g) = 2π√0,1 = <b>{br(T20,2)} s</b>. Não depende da massa nem da amplitude (para ângulos pequenos).")

num("MEC-D21", M, "Força centrípeta numa curva",
    "Um carro de 1.000 kg faz uma curva plana de raio 100 m a 20 m/s. A força de atrito lateral necessária, em N, é",
    4000.0, [200.0, 400.0, 2000.0, 10000.0], d=0,
    res="F = mv²/r = 1.000 × 400/100 = <b>4.000 N</b>. É o atrito entre pneus e pista que fornece a força centrípeta.")

v22 = math.sqrt(0.5 * g * 50)
num("MEC-D22", M, "Velocidade máxima na curva",
    "Numa curva plana de raio 50 m, com coeficiente de atrito pneu-pista de 0,5, a velocidade máxima sem derrapar, em m/s, é, aproximadamente, (g = 10 m/s²)",
    v22, [250.0, 25.0, 11.2, 22.4], d=1,
    res=f"μmg = mv²/r → v = √(μgr) = √(0,5 × 10 × 50) = √250 = <b>{br(v22,1)} m/s</b> (cerca de 57 km/h). Não depende da massa do carro.")

num("MEC-D23", M, "Potência de elevação",
    "Um guincho ergue uma carga de 500 kg com velocidade constante de 2 m/s. Desprezando perdas, a potência necessária, em kW, é (g = 10 m/s²)",
    10.0, [1.0, 2.5, 5.0, 100.0], d=1,
    res="P = F × v = mg × v = 500 × 10 × 2 = 10.000 W = <b>10 kW</b>. Com velocidade constante, a força é igual ao peso.")

con("MEC-D24", M, "Mecanismo biela-manivela",
    "No mecanismo biela-manivela de um motor, com a manivela girando a rotação constante, a velocidade do pistão",
    "é nula nos pontos mortos superior e inferior e máxima perto do meio do curso",
    ["é constante ao longo do curso",
     "é máxima nos pontos mortos",
     "é nula no meio do curso",
     "não depende do comprimento da biela"],
    res="Nos <b>pontos mortos</b> o pistão inverte o sentido, então sua velocidade é zero (e a aceleração é máxima). A velocidade máxima ocorre perto de 90° de manivela, um pouco deslocada pelo efeito da biela.")

con("MEC-D25", M, "Aceleração de Coriolis",
    "A aceleração de Coriolis aparece quando",
    "um ponto se move em relação a um referencial que gira, valendo 2ω × v<sub>rel</sub>",
    ["o referencial está parado",
     "um corpo cai em linha reta num referencial inercial",
     "o movimento é circular uniforme num referencial fixo",
     "o corpo tem massa variável"],
    res="Num corpo deslizando ao longo de uma barra que gira, a aceleração absoluta inclui o termo de Coriolis <b>2ω × v<sub>rel</sub></b>, perpendicular à velocidade relativa. É ele que desvia ventos e correntes na Terra.")

num("MEC-D26", M, "Roda rolando sem deslizar",
    "Uma roda rola sem deslizar com o centro a 10 m/s. A velocidade do ponto mais alto da roda, em m/s, é",
    20.0, [10.0, 0.0, 14.1, 5.0], d=0,
    res="O ponto de contato com o chão é o <b>centro instantâneo de rotação</b> (velocidade zero). O topo está ao dobro da distância do centro: v<sub>topo</sub> = 2v<sub>centro</sub> = <b>20 m/s</b>.")

num("MEC-D27", M, "Conservação do momento angular",
    "Uma patinadora gira a 2 rotações por segundo com os braços abertos. Ao fechar os braços, seu momento de inércia cai à metade. A nova rotação, em rotações por segundo, é",
    4.0, [1.0, 2.0, 2.83, 8.0], d=0,
    res="Sem torque externo, Iω se conserva: I × 2 = (I/2) × ω → ω = <b>4 rot/s</b>. A energia cinética de rotação aumenta: vem do trabalho dos músculos ao puxar os braços.")

con("MEC-D28", M, "Princípio de d'Alembert",
    "O princípio de d'Alembert permite resolver problemas de dinâmica como se fossem de estática ao",
    "incluir a força de inércia −m·a no diagrama de corpo livre e impor o equilíbrio",
    ["desprezar a massa dos corpos",
     "considerar a aceleração nula",
     "trocar forças por momentos",
     "usar apenas a conservação de energia"],
    res="F − ma = 0: somando a <b>força de inércia</b> (−ma) às forças reais, o corpo fica em \"equilíbrio dinâmico\" e valem as equações da estática (ΣF = 0, ΣM = 0).")

num("MEC-D29", M, "Elevador acelerando",
    "Uma pessoa de 70 kg está num elevador que acelera para cima a 2 m/s². A força normal do piso sobre ela, em N, é (g = 10 m/s²)",
    840.0, [700.0, 560.0, 140.0, 980.0], d=0,
    res="N − mg = ma → N = m(g + a) = 70 × 12 = <b>840 N</b>. A balança marcaria 84 kg. Descendo com a mesma aceleração, marcaria 56 kg (560 N).")

num("MEC-D30", M, "Mobilidade de um mecanismo",
    "Pelo critério de Grübler (Kutzbach), o número de graus de liberdade de um mecanismo plano de quatro barras (4 elos, incluindo a base, e 4 juntas de rotação) é",
    1.0, [0.0, 2.0, 3.0, 4.0], d=0,
    res="GDL = 3(n − 1) − 2j<sub>1</sub> − j<sub>2</sub> = 3 × 3 − 2 × 4 = <b>1</b>. Basta um motor (uma entrada) para definir a posição de todo o mecanismo.")
