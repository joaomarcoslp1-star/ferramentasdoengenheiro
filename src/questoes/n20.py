# -*- coding: utf-8 -*-
# Lote 20 (para 05/12/2026, dia de Resistência dos Materiais): 30 questões (MEC-R76 a MEC-R105),
# ligadas aos vídeos #10 (torção), #11 (eixo vazado × maciço) e #12 (tensão de flexão).
import math
from nbase import num, con, br

M = "Resistência dos Materiais"

t76 = 16 * 1000 / (math.pi * 0.05 ** 3) / 1e6
num("MEC-R76", M, "Tensão máxima de torção em eixo maciço",
    "Um eixo maciço de 50 mm de diâmetro transmite um torque de 1 kN·m. A tensão de cisalhamento máxima, em MPa, é, aproximadamente,",
    t76, [8 * t76, 2 * t76, t76 / 2, 4 * t76], d=1,
    res=f"τ<sub>máx</sub> = 16T/(πd³) = 16 × 1.000 / (π × 0,05³) ≈ <b>{br(t76,1)} MPa</b>. Quem usa o raio no lugar do diâmetro nessa fórmula encontra um valor 8 vezes maior.")

J77 = math.pi * 0.04 ** 4 / 32; th77 = 500 * 1 / (80e9 * J77); g77 = math.degrees(th77)
num("MEC-R77", M, "Ângulo de torção",
    "Um eixo maciço de aço (G = 80 GPa), com 40 mm de diâmetro e 1 m de comprimento, recebe um torque de 500 N·m. O ângulo de torção, em graus, é, aproximadamente,",
    g77, [th77, 2 * g77, g77 / 2, 4 * g77], d=2,
    res=f"J = πd⁴/32 = {br(J77*1e8,2)} × 10⁻⁸ m⁴. θ = TL/(GJ) = 500 × 1/(80 × 10⁹ × J) = {br(th77,4)} rad = <b>{br(g77,2)}°</b>. A fórmula dá o ângulo em radianos; para graus, multiplique por 180/π.")

con("MEC-R78", M, "Eixo vazado × maciço com a mesma massa",
    "Dois eixos do mesmo material e com a mesma massa por metro, um maciço e outro vazado, transmitem o mesmo torque. É correto afirmar que",
    "o eixo vazado tem menor tensão máxima, porque seu material fica mais longe do centro e o momento polar de inércia é maior",
    ["o eixo maciço tem menor tensão máxima, porque tem mais material",
     "as tensões máximas são iguais, porque as áreas são iguais",
     "o eixo vazado tem maior tensão, porque a parede é fina",
     "a tensão não depende da forma da seção, apenas da área"],
    res="Na torção a tensão cresce com o raio e é nula no centro. O miolo do eixo maciço quase não trabalha. Levando esse material para fora (tubo), o diâmetro externo cresce, <b>J aumenta mais que o raio</b> e τ<sub>máx</sub> = T·r/J diminui.")

J79 = math.pi * (60 ** 4 - 40 ** 4) / 32 / 1e6
num("MEC-R79", M, "Momento polar de inércia de eixo vazado",
    "O momento polar de inércia de um eixo vazado com diâmetros externo de 60 mm e interno de 40 mm, em 10⁶ mm⁴, é, aproximadamente,",
    J79, [J79 / 2, math.pi * 60 ** 4 / 32 / 1e6, math.pi * 20 ** 4 / 32 / 1e6, 2 * J79], d=2,
    res=f"J = π(D⁴ − d⁴)/32 = π(60⁴ − 40⁴)/32 ≈ <b>{br(J79,2)} × 10⁶ mm⁴</b>. Subtraem-se as quartas potências, não os diâmetros antes de elevar.")

t80 = 2e6 * 30 / (J79 * 1e6)
num("MEC-R80", M, "Tensão de torção em eixo vazado",
    "O eixo vazado da questão anterior (D = 60 mm, d = 40 mm) transmite 2 kN·m. A tensão de cisalhamento máxima, em MPa, é, aproximadamente,",
    t80, [2e6 * 30 / (math.pi * 60 ** 4 / 32), 2e6 * 20 / (J79 * 1e6), 2 * t80, t80 / 2], d=1,
    res=f"τ<sub>máx</sub> = T·r<sub>ext</sub>/J = 2 × 10⁶ × 30 / ({br(J79,3)} × 10⁶) ≈ <b>{br(t80,1)} MPa</b>, na superfície externa. Na parede interna (r = 20 mm) a tensão é 2/3 disso.")

num("MEC-R81", M, "Efeito de L e d no ângulo de torção",
    "Um eixo maciço tem o comprimento e o diâmetro dobrados, mantendo o torque e o material. O novo ângulo de torção é o anterior multiplicado por",
    0.125, [0.5, 0.25, 1, 2], d=3,
    res="θ = TL/(GJ) com J ∝ d⁴. Dobrar L multiplica por 2; dobrar d divide por 2⁴ = 16. Resultado: 2/16 = <b>0,125</b>.")

T82 = 9550 * 30 / 1800
num("MEC-R82", M, "Torque a partir da potência",
    "Um motor de 30 kW gira a 1.800 rpm. O torque no eixo, em N·m, é, aproximadamente,",
    T82, [30000 / 1800, 2 * T82, T82 / 2, 30000 / 1800 * 60], d=1,
    res=f"T = P/ω, com ω = 2πn/60 = 188,5 rad/s. T = 30.000/188,5 ≈ <b>{br(T82,1)} N·m</b> (ou T = 9.550·P[kW]/n[rpm]). Dividir pela rotação em rpm é o erro clássico.")

d83 = (16 * 1000 / (math.pi * 50e6)) ** (1 / 3) * 1000
num("MEC-R83", M, "Diâmetro mínimo de eixo à torção",
    "Um eixo maciço deve transmitir 1 kN·m com tensão de cisalhamento admissível de 50 MPa. O diâmetro mínimo, em mm, é, aproximadamente,",
    d83, [(8 * 1000 / (math.pi * 50e6)) ** (1 / 3) * 1000, (32 * 1000 / (math.pi * 50e6)) ** (1 / 3) * 1000, d83 / 2, 2 * d83], d=1,
    res=f"d = [16T/(π·τ<sub>adm</sub>)]<sup>1/3</sup> = [16 × 1.000/(π × 50 × 10⁶)]<sup>1/3</sup> ≈ 0,0467 m = <b>{br(d83,1)} mm</b>. Na prática, arredonda-se para o diâmetro comercial acima.")

con("MEC-R84", M, "Distribuição da tensão na torção",
    "Num eixo maciço de seção circular sob torção, no regime elástico, a tensão de cisalhamento",
    "varia linearmente com o raio, sendo nula no centro e máxima na superfície",
    ["é uniforme em toda a seção", "é máxima no centro e nula na superfície",
     "varia com o quadrado do raio", "é máxima a 45° do eixo, no meio do raio"],
    res="τ = T·r/J: proporcional ao raio. <b>Zero no centro, máxima na superfície</b>. Por isso falhas de fadiga por torção nascem na superfície.")

con("MEC-R85", M, "Fratura por torção em material frágil",
    "Um giz ou uma barra de ferro fundido submetidos à torção rompem segundo uma superfície helicoidal a cerca de 45° do eixo. Isso ocorre porque",
    "a tensão normal de tração máxima atua a 45° na torção pura, e materiais frágeis falham por tração",
    ["a tensão de cisalhamento é máxima a 45°", "o material escoa antes de romper",
     "a torção provoca flambagem da barra", "há concentração de tensão no centro da seção"],
    res="Na torção pura, o círculo de Mohr mostra σ<sub>1</sub> = τ e σ<sub>2</sub> = −τ, nas direções a <b>45°</b>. O material frágil rompe pela tração σ<sub>1</sub>, formando a hélice. O dúctil rompe num plano reto, por cisalhamento.")

s86 = 2e6 / (50 * 100 ** 2 / 6)
num("MEC-R86", M, "Tensão de flexão em seção retangular",
    "Uma viga de seção retangular com 50 mm de base e 100 mm de altura (em pé) sofre momento fletor de 2 kN·m. A tensão normal máxima, em MPa, é",
    s86, [2 * s86, s86 / 2, 4 * s86, s86 / 4], d=0,
    res=f"W = bh²/6 = 50 × 100²/6 = 83.333 mm³. σ = M/W = 2 × 10⁶/83.333 = <b>{br(s86,0)} MPa</b>. Com a viga deitada (b e h trocados), W cai à metade e σ dobra.")

num("MEC-R87", M, "Viga em pé × deitada",
    "Uma viga retangular de 100 mm × 200 mm sofre o mesmo momento fletor ora em pé (200 mm na vertical), ora deitada. A tensão máxima na viga deitada é quantas vezes a da viga em pé?",
    2, [4, 8, 1, 0.5], d=1,
    res="σ = 6M/(bh²). Em pé: b·h² = 100 × 200². Deitada: 200 × 100². A razão é 200/100 = <b>2</b>. Já a inércia (bh³) muda 4 vezes, mas a tensão depende de W = I/c.")

M88 = 5 * 6 ** 2 / 8
num("MEC-R88", M, "Momento máximo com carga distribuída",
    "Uma viga biapoiada de 6 m recebe carga uniformemente distribuída de 5 kN/m. O momento fletor máximo, em kN·m, é",
    M88, [5 * 36 / 4, 5 * 36 / 2, 15, M88 / 2], d=1,
    res=f"M<sub>máx</sub> = qL²/8 = 5 × 6²/8 = <b>{br(M88,1)} kN·m</b>, no meio do vão. qL²/2 é o engaste de um balanço; PL/4 vale para carga concentrada no meio.")

num("MEC-R89", M, "Tensão numa fibra intermediária",
    "Numa viga de seção retangular com 100 mm de altura, a tensão máxima de flexão é 80 MPa. Numa fibra a 25 mm da linha neutra, a tensão é, em MPa,",
    40, [80, 20, 60, 10], d=0,
    res="σ = M·y/I varia linearmente com a distância à linha neutra. A borda está a 50 mm; a fibra, a 25 mm: metade. σ = 80 × 25/50 = <b>40 MPa</b>.")

s90 = 3e6 / (math.pi * 60 ** 3 / 32)
num("MEC-R90", M, "Flexão em seção circular",
    "Um eixo maciço de 60 mm de diâmetro sofre momento fletor de 3 kN·m. A tensão normal máxima de flexão, em MPa, é, aproximadamente,",
    s90, [s90 / 2, 2 * s90, s90 / 4, 4 * s90], d=1,
    res=f"Na flexão, W = πd³/32 = {br(math.pi*60**3/32,0)} mm³. σ = M/W ≈ <b>{br(s90,1)} MPa</b>. Cuidado: πd³/16 é o módulo polar, usado na torção.")

t91 = 1.5 * 12000 / (40 * 100)
num("MEC-R91", M, "Cisalhamento máximo em viga retangular",
    "Uma viga retangular de 40 mm × 100 mm está sujeita a esforço cortante de 12 kN. A tensão de cisalhamento máxima, em MPa, é",
    t91, [12000 / 4000, 2 * 12000 / 4000, 3 * t91 / 1.5 * 1, t91 / 3], d=1,
    res=f"Em seção retangular, τ<sub>máx</sub> = 1,5·V/A = 1,5 × 12.000/4.000 = <b>{br(t91,1)} MPa</b>, na linha neutra. V/A é só a média.")

Js = math.pi * 40 ** 4 / 32; Jh = math.pi * (50 ** 4 - 30 ** 4) / 32; r92 = (25 / Jh) / (20 / Js) * 100
num("MEC-R92", M, "Ganho do eixo vazado",
    "Um eixo maciço de 40 mm é substituído por um tubo de mesma área, com 50 mm de diâmetro externo e 30 mm de interno. Sob o mesmo torque, a tensão máxima do tubo, em porcentagem da do eixo maciço, é, aproximadamente,",
    r92, [100, 80, 125, 35], d=0, fmt=lambda v: br(v, 0) + "%",
    res=f"Mesma área: 50² − 30² = 40². J<sub>maciço</sub> = π·40⁴/32; J<sub>tubo</sub> = π(50⁴ − 30⁴)/32 ≈ 2,13 vezes maior. τ ∝ r/J: (25/J<sub>t</sub>)/(20/J<sub>m</sub>) ≈ <b>{br(r92,0)}%</b>. Mesma massa, cerca de 40% menos tensão.")

con("MEC-R93", M, "Rigidez torcional",
    "A rigidez torcional de um eixo (torque necessário para produzir um ângulo unitário de torção) é dada por",
    "GJ/L, crescendo com o módulo de cisalhamento e o momento polar de inércia e diminuindo com o comprimento",
    ["EI/L³", "GJ·L", "EA/L", "T/(GJ)"],
    res="De θ = TL/(GJ): T/θ = <b>GJ/L</b>. Por isso eixos longos e finos são flexíveis à torção, e o diâmetro pesa na quarta potência.")

s94 = 2e3 * 1.5 * 1e3 / (60 * 120 ** 2 / 6)
num("MEC-R94", M, "Flexão em viga em balanço",
    "Uma viga em balanço de 1,5 m recebe 2 kN na ponta. A seção é retangular, 60 mm de base por 120 mm de altura (em pé). A tensão máxima de flexão no engaste, em MPa, é, aproximadamente,",
    s94, [s94 / 4, s94 / 2, 2 * s94, s94 / 8], d=1,
    res=f"M = P·L = 2 × 1,5 = 3 kN·m (no engaste). W = bh²/6 = 60 × 120²/6 = 144.000 mm³. σ = 3 × 10⁶/144.000 ≈ <b>{br(s94,1)} MPa</b>. PL/4 seria de viga biapoiada.")

e95 = math.sqrt(50 ** 2 + 4 * 30 ** 2)
num("MEC-R95", M, "Tensão equivalente de Tresca",
    "Num ponto da superfície de um eixo atuam σ = 50 MPa (flexão) e τ = 30 MPa (torção). A tensão equivalente pelo critério de Tresca, em MPa, é, aproximadamente,",
    e95, [math.sqrt(50 ** 2 + 3 * 30 ** 2), 80, math.sqrt(50 ** 2 + 30 ** 2), e95 / 2], d=1,
    res=f"Tresca: σ<sub>eq</sub> = √(σ² + 4τ²) = √(2.500 + 3.600) ≈ <b>{br(e95,1)} MPa</b>. Von Mises daria √(σ² + 3τ²) ≈ 72,1 MPa: Tresca é mais conservador.")

num("MEC-R96", M, "Torque equivalente",
    "Um eixo maciço está sujeito a momento fletor de 3 kN·m e torque de 4 kN·m. Pelo critério de Tresca, o torque equivalente para dimensionamento, em kN·m, é",
    5, [7, 3.5, 6.25, 1], d=1,
    res="T<sub>eq</sub> = √(M² + T²) = √(9 + 16) = <b>5 kN·m</b>. Dimensiona-se como torção pura: d³ = 16·T<sub>eq</sub>/(π·τ<sub>adm</sub>).")

w97 = math.pi * 80 ** 3 / 16 / 1e3
num("MEC-R97", M, "Módulo de resistência polar",
    "O módulo de resistência à torção (W<sub>p</sub> = J/r) de um eixo maciço de 80 mm de diâmetro, em 10³ mm³, é, aproximadamente,",
    w97, [w97 / 2, 2 * w97, w97 / 4, 4 * w97], d=1,
    res=f"W<sub>p</sub> = πd³/16 = π × 80³/16 ≈ <b>{br(w97,1)} × 10³ mm³</b>. Na flexão, o módulo é a metade: πd³/32.")

con("MEC-R98", M, "Onde a tensão de flexão é máxima",
    "Numa viga sob flexão simples, a tensão normal é máxima",
    "nas fibras mais afastadas da linha neutra, na seção de maior momento fletor",
    ["na linha neutra, na seção de maior momento",
     "nos apoios, onde o cortante é máximo",
     "uniformemente em toda a altura da seção",
     "no centro de gravidade da seção"],
    res="σ = M·y/I: cresce com M e com a distância y à linha neutra. Na <b>linha neutra σ = 0</b> (lá é onde o cisalhamento é máximo).")

con("MEC-R99", M, "Por que o perfil I é eficiente",
    "O perfil I é eficiente na flexão porque",
    "concentra a maior parte do material nas mesas, longe da linha neutra, aumentando o momento de inércia por unidade de massa",
    ["tem a mesma inércia em todas as direções",
     "resiste melhor à torção que um tubo fechado",
     "concentra o material junto à linha neutra",
     "elimina o esforço cortante na alma"],
    res="I = ∫y²dA: material longe da linha neutra vale muito mais. As <b>mesas</b> levam o momento; a <b>alma</b> leva o cortante. A contrapartida: perfil aberto é fraco à torção.")

con("MEC-R100", M, "Tração e compressão na viga biapoiada",
    "Numa viga biapoiada horizontal com carga vertical para baixo no meio do vão, as fibras",
    "inferiores ficam tracionadas e as superiores, comprimidas",
    ["superiores ficam tracionadas e as inferiores, comprimidas",
     "ficam todas tracionadas",
     "ficam todas comprimidas",
     "não têm tensão normal, só cisalhamento"],
    res="A viga se curva com a concavidade para cima (\"sorriso\"): a face de baixo alonga (<b>tração</b>) e a de cima encurta (<b>compressão</b>). Em balanço, é o contrário no engaste.")

con("MEC-R101", M, "Torção em seção não circular",
    "A fórmula τ = T·r/J, com J = πd⁴/32, não se aplica diretamente a eixos de seção retangular porque",
    "seções não circulares empenam (deixam de ser planas) sob torção, e a distribuição de tensões muda",
    ["seções retangulares não resistem a torque",
     "o módulo de cisalhamento é diferente",
     "o momento polar de inércia do retângulo é sempre nulo",
     "a seção retangular sempre flamba antes"],
    res="Só a seção circular (maciça ou vazada) permanece plana na torção. Nas outras há <b>empenamento</b>; usam-se fórmulas próprias (τ<sub>máx</sub> no meio do lado maior). Curiosidade: nos cantos do retângulo τ = 0.")

G102 = 200 / (2 * 1.3)
num("MEC-R102", M, "Módulo de cisalhamento",
    "Um aço tem E = 200 GPa e coeficiente de Poisson ν = 0,3. O módulo de elasticidade transversal G, em GPa, é, aproximadamente,",
    G102, [100, 200 / 1.3, 200 / (2 * 0.7), 200 / 3], d=1,
    res=f"G = E/[2(1 + ν)] = 200/2,6 ≈ <b>{br(G102,1)} GPa</b>. Para aços, G ≈ 80 GPa é o valor de referência.")

T103 = 9550 * 10 / 300; t103 = 16 * T103 / (math.pi * 0.04 ** 3) / 1e6
num("MEC-R103", M, "Tensão a partir da potência transmitida",
    "Um eixo maciço de 40 mm transmite 10 kW a 300 rpm. A tensão de cisalhamento máxima, em MPa, é, aproximadamente,",
    t103, [16 * (10000 / 300) / (math.pi * 0.04 ** 3) / 1e6, 2 * t103, t103 / 2, 4 * t103], d=1,
    res=f"T = 9.550 × 10/300 ≈ {br(T103,1)} N·m. τ = 16T/(πd³) = 16 × {br(T103,1)}/(π × 0,04³) ≈ <b>{br(t103,1)} MPa</b>. Mesma potência a rotação menor exige mais torque.")

num("MEC-R104", M, "Momento de inércia em pé × deitado",
    "Para uma seção retangular de 100 mm × 200 mm, a razão entre o momento de inércia com a viga em pé (200 mm na vertical) e com ela deitada é",
    4, [2, 8, 16, 1], d=0, alvo=2,
    res="I = bh³/12. Em pé: 100 × 200³; deitada: 200 × 100³. Razão = (200/100)² = <b>4</b>. A tensão, que depende de W = bh²/6, muda só 2 vezes.")

con("MEC-R105", M, "Flexão pura",
    "Um trecho de viga está em flexão pura quando",
    "o momento fletor é constante e o esforço cortante é nulo nesse trecho",
    ["o esforço cortante é constante e o momento é nulo",
     "momento e cortante são máximos ao mesmo tempo",
     "há apenas esforço normal de tração",
     "a viga não tem apoios"],
    res="Como dM/dx = V, momento constante implica <b>V = 0</b>. Exemplo: o trecho central de uma viga em flexão em quatro pontos.")
