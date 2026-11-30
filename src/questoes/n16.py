# -*- coding: utf-8 -*-
# Lote 16 (30/11/2026): Eletrotécnica, 30 questões (MEC-L01 a MEC-L30).
import math
from nbase import num, con, br

M = "Eletrotécnica"
r3 = math.sqrt(3)

num("MEC-L01", M, "Lei de Ohm",
    "Um resistor de 10 Ω é ligado a 220 V. A corrente, em A, é",
    22.0, [2200.0, 4.5, 11.0, 44.0], d=0,
    res="I = V/R = 220/10 = <b>22 A</b>.")

num("MEC-L02", M, "Associação de resistores",
    "Dois resistores de 10 Ω e 15 Ω em paralelo estão em série com um resistor de 4 Ω. A resistência equivalente, em Ω, é",
    10.0, [29.0, 6.0, 2.4, 14.0], d=1,
    res="Paralelo: (10 × 15)/(10 + 15) = 6 Ω. Em série com 4 Ω: <b>10 Ω</b>.")

num("MEC-L03", M, "Resistência de um chuveiro",
    "Um chuveiro de 2.200 W opera em 220 V. A resistência do elemento aquecedor, em Ω, é",
    22.0, [10.0, 2.2, 100.0, 11.0], d=0,
    res="P = V²/R → R = V²/P = 48.400/2.200 = <b>22 Ω</b>. A corrente é 10 A.")

num("MEC-L04", M, "Consumo de energia",
    "Um aparelho de 2 kW funciona 30 minutos por dia durante 30 dias. O consumo, em kWh, é",
    30.0, [60.0, 1800.0, 15.0, 120.0], d=0,
    res="E = P × t = 2 kW × 0,5 h × 30 = <b>30 kWh</b>. Usar 30 minutos como 30 horas é o erro clássico.")

p5 = r3 * 380 * 10 * 0.8 / 1000
num("MEC-L05", M, "Potência trifásica",
    "Uma carga trifásica equilibrada opera com 380 V de linha, 10 A de corrente de linha e fator de potência 0,8. A potência ativa, em kW, é, aproximadamente,",
    p5, [3.04, 6.58, 9.12, 4.39], d=2,
    res=f"P = √3 × V<sub>L</sub> × I<sub>L</sub> × cos φ = 1,732 × 380 × 10 × 0,8 = <b>{br(p5,2)} kW</b>. Sem o √3 sairia 3,04 kW; sem o cos φ, 6,58 kVA (potência aparente).")

num("MEC-L06", M, "Triângulo de potências",
    "Uma instalação consome 8 kW com potência aparente de 10 kVA. A potência reativa, em kvar, é",
    6.0, [2.0, 18.0, 12.8, 0.8], d=1,
    res="Q = √(S² − P²) = √(100 − 64) = <b>6 kvar</b>. O fator de potência é 0,8. Subtrair direto (10 − 8 = 2) é a pegadinha.")

q1 = 100 * math.tan(math.acos(0.6)); q2 = 100 * math.tan(math.acos(0.92))
num("MEC-L07", M, "Correção do fator de potência",
    "Uma indústria consome 100 kW com fator de potência 0,6. Para elevá-lo a 0,92, a potência do banco de capacitores, em kvar, é, aproximadamente,",
    q1 - q2, [q1, 32.0, 133.3 - 100.0, 42.6], d=0,
    res=f"Q₁ = 100 × tg(arccos 0,6) = 133,3 kvar; Q₂ = 100 × tg(arccos 0,92) = 42,6 kvar. Q<sub>c</sub> = Q₁ − Q₂ ≈ <b>{br(q1-q2,0)} kvar</b>. A potência ativa (100 kW) não muda; só a reativa cai.")

num("MEC-L08", M, "Rotação síncrona",
    "Um motor de indução trifásico de 4 polos é alimentado em 60 Hz. A rotação síncrona, em rpm, é",
    1800.0, [3600.0, 900.0, 1200.0, 1750.0], d=0,
    res="n<sub>s</sub> = 120f/p = 120 × 60/4 = <b>1.800 rpm</b>. O rotor gira um pouco abaixo disso (por exemplo, 1.750 rpm) por causa do escorregamento.")

num("MEC-L09", M, "Escorregamento",
    "Um motor de indução com rotação síncrona de 1.800 rpm gira a 1.746 rpm em carga. O escorregamento é",
    3.0, [54.0, 97.0, 3.1, 0.3], d=1, fmt=lambda v: br(v, 1) + "%",
    res="s = (n<sub>s</sub> − n)/n<sub>s</sub> = (1.800 − 1.746)/1.800 = 0,03 = <b>3,0%</b>. Dividir pela rotação do rotor dá 3,1%.")

i10 = 15000 / (r3 * 380 * 0.9 * 0.85)
num("MEC-L10", M, "Corrente de um motor trifásico",
    "Um motor trifásico de 15 kW (potência no eixo), 380 V, com rendimento de 90% e fator de potência 0,85, absorve uma corrente de linha de, aproximadamente,",
    i10, [22.8, 26.8, 51.6, 39.5], d=1, fmt=lambda v: br(v, 1) + " A",
    res=f"I = P<sub>eixo</sub>/(√3 × V × η × cos φ) = 15.000/(1,732 × 380 × 0,9 × 0,85) ≈ <b>{br(i10,1)} A</b>. A potência de placa é a mecânica, no eixo: a elétrica absorvida é maior.")

i11 = 10 * 13800 / 380
num("MEC-L11", M, "Relação de transformação",
    "Um transformador ideal de 13.800 V/380 V tem corrente de 10 A no primário. A corrente no secundário, em A, é, aproximadamente,",
    i11, [36.3, 10.0, 210.0, 629.0], d=0,
    res=f"Potência se conserva: V₁I₁ = V₂I₂ → I₂ = 10 × 13.800/380 ≈ <b>{br(i11,0)} A</b>. Abaixa a tensão, aumenta a corrente na mesma proporção.")

num("MEC-L12", M, "Ligação em estrela",
    "Numa ligação em estrela equilibrada com tensão de fase de 220 V, a tensão de linha é, aproximadamente,",
    381.0, [220.0, 127.0, 440.0, 660.0], d=0, fmt=lambda v: br(v, 0) + " V",
    res="Na estrela: V<sub>L</sub> = √3 × V<sub>F</sub> = 1,732 × 220 ≈ <b>381 V</b> (o famoso 380/220 V). No triângulo, tensão de linha = tensão de fase, e é a corrente que muda de √3.")

con("MEC-L13", M, "Partida estrela-triângulo",
    "Na partida estrela-triângulo de um motor de indução, em relação à partida direta em triângulo,",
    "a corrente de partida e o torque de partida caem para cerca de 1/3",
    ["a corrente cai para 1/3 e o torque se mantém",
     "a corrente cai para 1/√3 e o torque para 1/3",
     "a corrente e o torque dobram",
     "só a tensão muda; corrente e torque são iguais"],
    res="Em estrela, cada bobina recebe V/√3. Corrente de linha e torque (∝ V²) caem para <b>1/3</b>. Por isso o método só serve para cargas que partem leves (bombas centrífugas com válvula fechada, ventiladores).")

t14 = 15000 / (1750 * 2 * math.pi / 60)
num("MEC-L14", M, "Torque nominal do motor",
    "Um motor de 15 kW gira a 1.750 rpm na condição nominal. O torque no eixo, em N·m, é, aproximadamente,",
    t14, [8.57, 514.0, 26.2, 163.7], d=1,
    res=f"T = P/ω = 15.000/(1.750 × 2π/60) = 15.000/183,3 = <b>{br(t14,1)} N·m</b>.")

xl = 2 * math.pi * 60 * 0.1
num("MEC-L15", M, "Reatância indutiva",
    "Um indutor de 0,1 H é ligado a uma rede de 60 Hz. A reatância indutiva, em Ω, é, aproximadamente,",
    xl, [6.0, 0.027, 377.0, 26.5], d=1,
    res=f"X<sub>L</sub> = 2πfL = 2π × 60 × 0,1 = <b>{br(xl,1)} Ω</b>. Esquecer o 2π dá 6 Ω.")

dv = 2 * 0.0172 * 50 * 20 / 4
num("MEC-L16", M, "Queda de tensão em circuito monofásico",
    "Um circuito monofásico de 50 m (ida) com cabo de cobre de 4 mm² (ρ = 0,0172 Ω·mm²/m) alimenta uma carga de 20 A. A queda de tensão, em V, é, aproximadamente,",
    dv, [4.3, 17.2, 7.4, 2.15], d=1,
    res=f"ΔV = 2ρLI/S = 2 × 0,0172 × 50 × 20/4 = <b>{br(dv,1)} V</b> (3,9% em 220 V). O fator 2 conta a ida e a volta; no trifásico, usa-se √3.")

con("MEC-L17", M, "Dispositivo DR",
    "O dispositivo diferencial residual (DR) de alta sensibilidade (30 mA) tem como função principal",
    "proteger pessoas contra choque elétrico, desligando o circuito quando há fuga de corrente para a terra",
    ["proteger os condutores contra sobrecarga",
     "proteger contra curto-circuito entre fase e neutro",
     "corrigir o fator de potência",
     "limitar a tensão em surtos de raio"],
    res="O DR compara a corrente que vai e a que volta. Se a diferença (fuga) passa de 30 mA, desliga em milissegundos. Sobrecarga e curto são função do <b>disjuntor</b>; surtos, do DPS.")

con("MEC-L18", M, "Coordenação do disjuntor",
    "Para proteger um circuito contra sobrecarga, a corrente nominal do disjuntor (I<sub>n</sub>) deve atender a",
    "I<sub>B</sub> ≤ I<sub>n</sub> ≤ I<sub>Z</sub>, em que I<sub>B</sub> é a corrente de projeto e I<sub>Z</sub> é a capacidade de condução do cabo",
    ["I<sub>n</sub> ≥ I<sub>Z</sub>, para o disjuntor nunca desarmar",
     "I<sub>n</sub> ≤ I<sub>B</sub>, para proteger a carga",
     "I<sub>n</sub> igual à corrente de curto-circuito",
     "I<sub>n</sub> = 2 × I<sub>Z</sub>"],
    res="O disjuntor precisa deixar passar a corrente normal da carga (≥ I<sub>B</sub>) e desarmar antes de o cabo aquecer demais (≤ I<sub>Z</sub>). Disjuntor maior que o cabo suporta = cabo derretendo sem desarme.")

con("MEC-L19", M, "Esquema de aterramento TN-S",
    "No esquema de aterramento TN-S,",
    "o neutro e o condutor de proteção (PE) são condutores separados ao longo de toda a instalação",
    ["o neutro e o PE são um único condutor (PEN) em toda a instalação",
     "as massas são aterradas num eletrodo independente do neutro da fonte",
     "não existe condutor de proteção",
     "a fonte é isolada da terra"],
    res="T: fonte aterrada. N: massas ligadas ao neutro da fonte. <b>S</b>: neutro e proteção <b>separados</b>. No TN-C eles são um só (PEN); no TT, as massas têm aterramento próprio; no IT, a fonte é isolada ou aterrada por impedância.")

num("MEC-L20", M, "Potência aparente monofásica",
    "Um equipamento monofásico absorve 5 A em 220 V. A potência aparente, em VA, é",
    1100.0, [44.0, 1905.0, 550.0, 2200.0], d=0,
    res="S = V × I = 220 × 5 = <b>1.100 VA</b>. A potência ativa (W) depende do fator de potência.")

p21 = 10 / 0.9 - 10
num("MEC-L21", M, "Perdas no motor",
    "Um motor entrega 10 kW no eixo com rendimento de 90%. As perdas, em kW, são, aproximadamente,",
    p21, [1.0, 9.0, 0.9, 11.1], d=2,
    res=f"Potência absorvida = 10/0,9 = 11,11 kW. Perdas = 11,11 − 10 = <b>{br(p21,2)} kW</b>. Calcular 10% de 10 kW (1 kW) usa a base errada.")

con("MEC-L22", M, "Inversor de frequência",
    "O inversor de frequência controla a velocidade de um motor de indução",
    "variando a frequência da tensão aplicada, normalmente mantendo constante a relação V/f para preservar o fluxo e o torque",
    ["variando apenas a tensão, com frequência fixa",
     "mudando o número de polos do motor",
     "inserindo resistores no rotor de gaiola",
     "variando a corrente de campo do rotor"],
    res="Como n<sub>s</sub> = 120f/p, mudar f muda a rotação. Mantendo <b>V/f constante</b> o fluxo magnético fica estável. Em bombas e ventiladores, reduzir a rotação economiza muita energia (P ∝ n³).")

num("MEC-L23", M, "Polos do gerador",
    "Um gerador síncrono de usina hidrelétrica tem 12 polos e gera em 60 Hz. A rotação da turbina, em rpm, é",
    600.0, [7200.0, 300.0, 1200.0, 720.0], d=0,
    res="n = 120f/p = 120 × 60/12 = <b>600 rpm</b>. Turbinas hidráulicas são lentas e precisam de muitos polos; turbinas a vapor giram a 3.600 rpm com 2 polos.")

con("MEC-L24", M, "Capacitor em corrente contínua",
    "Um capacitor ideal ligado a uma fonte de corrente contínua, em regime permanente,",
    "não conduz corrente: comporta-se como circuito aberto depois de carregado",
    ["comporta-se como curto-circuito",
     "conduz corrente proporcional à capacitância",
     "dissipa potência ativa continuamente",
     "inverte a polaridade da fonte"],
    res="Carregado, o capacitor tem tensão igual à da fonte e a corrente cai a zero: <b>circuito aberto</b> em CC. Em CA, ele conduz com reatância X<sub>C</sub> = 1/(2πfC).")

num("MEC-L25", M, "Divisor de tensão",
    "Uma fonte de 12 V alimenta dois resistores em série, de 4 kΩ e 8 kΩ. A tensão sobre o resistor de 8 kΩ, em V, é",
    8.0, [4.0, 6.0, 12.0, 24.0], d=1,
    res="V = 12 × 8/(4 + 8) = <b>8 V</b>. Em série, a tensão se divide na proporção das resistências.")

con("MEC-L26", M, "Classe de isolamento",
    "A classe de isolamento F de um motor elétrico indica",
    "a temperatura máxima suportada pelo sistema de isolamento, de 155 °C",
    ["a tensão máxima de 155 V",
     "o grau de proteção contra água",
     "a eficiência mínima do motor",
     "a temperatura ambiente máxima de 155 °C"],
    res="Classes térmicas usuais: B (130 °C), <b>F (155 °C)</b> e H (180 °C). Cada 10 °C acima do limite reduzem aproximadamente à metade a vida do isolamento.")

con("MEC-L27", M, "Grau de proteção IP",
    "Um motor com grau de proteção IP65 é",
    "totalmente protegido contra poeira e protegido contra jatos de água",
    ["protegido contra objetos de 6 mm e imersão temporária",
     "protegido apenas contra gotejamento vertical",
     "à prova de explosão",
     "protegido contra imersão contínua"],
    res="1.º dígito (sólidos): <b>6</b> = totalmente protegido contra poeira. 2.º dígito (água): <b>5</b> = jatos de água; 7 = imersão temporária; 8 = imersão contínua. IP não trata de atmosfera explosiva.")

In = 500000 / (r3 * 380)
icc = In / 0.05 / 1000
num("MEC-L28", M, "Corrente de curto-circuito",
    "Um transformador de 500 kVA, 380 V no secundário, tem impedância percentual de 5%. A corrente de curto-circuito trifásico nos terminais do secundário, desprezando a impedância da rede, é, aproximadamente,",
    icc, [0.76, 26.3, 38.0, 1.52], d=1, fmt=lambda v: br(v, 1 if v < 100 else 0) + " kA",
    res=f"I<sub>n</sub> = 500.000/(√3 × 380) ≈ 760 A. I<sub>cc</sub> = I<sub>n</sub>/Z% = 760/0,05 ≈ <b>{br(icc,1)} kA</b>. Os disjuntores do quadro geral precisam ter capacidade de interrupção acima disso.")

con("MEC-L29", M, "Motores e potência reativa",
    "Motores de indução operando com carga baixa prejudicam o fator de potência da instalação porque",
    "continuam consumindo praticamente a mesma potência reativa de magnetização, enquanto a potência ativa cai",
    ["fornecem potência reativa à rede",
     "consomem mais potência ativa em vazio",
     "passam a funcionar como capacitores",
     "a corrente de magnetização desaparece em vazio"],
    res="A corrente de magnetização (reativa) quase não depende da carga. Com pouca potência ativa, cos φ despenca. Por isso motores <b>superdimensionados</b> pioram o fator de potência.")

num("MEC-L30", M, "Energia no capacitor",
    "Um capacitor de 1.000 µF está carregado com 100 V. A energia armazenada, em J, é",
    5.0, [0.1, 10.0, 50.0, 5000.0], d=1,
    res="E = CV²/2 = 1.000 × 10⁻⁶ × 10.000/2 = <b>5 J</b>.")
