# -*- coding: utf-8 -*-
# Lote 13 (30/11/2026): Motores de Combustão, 30 questões (MEC-O01 a MEC-O30).
import math
from nbase import num, con, br

M = "Motores de Combustão"
pct = lambda v: br(v, 1 if abs(v - round(v)) > 0.04 else 0) + "%"

vd = math.pi / 4 * 0.08 ** 2 * 0.09 * 4 * 1000
num("MEC-O01", M, "Cilindrada",
    "Um motor de 4 cilindros tem diâmetro do cilindro de 80 mm e curso de 90 mm. A cilindrada total, em litros, é, aproximadamente,",
    vd, [vd / 4, vd * 4, 2.04, 7.24], d=2,
    res=f"V<sub>d</sub> = (π D²/4) × curso × n.º de cilindros = (π × 0,08²/4) × 0,09 × 4 = 1,81 × 10⁻³ m³ ≈ <b>{br(vd,2)} L</b>. Errar o número de cilindros é a pegadinha (0,45 L é a cilindrada unitária).")

num("MEC-O02", M, "Taxa de compressão",
    "Um cilindro tem volume deslocado de 450 cm³ e volume da câmara de combustão de 50 cm³. A taxa de compressão é",
    10.0, [9.0, 8.0, 11.0, 0.9], d=0, fmt=lambda v: br(v, 1 if v % 1 else 0) + ":1",
    res="r = (V<sub>d</sub> + V<sub>c</sub>)/V<sub>c</sub> = (450 + 50)/50 = <b>10:1</b>. Quem divide 450/50 marca 9:1, esquecendo que o volume total inclui a câmara.")

p = 200 * 2 * math.pi * 3000 / 60 / 1000
num("MEC-O03", M, "Potência a partir do torque",
    "Um motor desenvolve torque de 200 N·m a 3.000 rpm. A potência efetiva, em kW, é, aproximadamente,",
    p, [600.0, 10.0, 31.4, 125.7], d=1,
    res=f"P = T·ω = 200 × (2π × 3.000/60) = 200 × 314,2 = 62.832 W ≈ <b>{br(p,1)} kW</b>. A rotação precisa estar em rad/s.")

num("MEC-O04", M, "Velocidade média do pistão",
    "Um motor com curso de 90 mm gira a 3.000 rpm. A velocidade média do pistão, em m/s, é",
    9.0, [4.5, 14.1, 270.0, 18.0], d=1,
    res="v<sub>p</sub> = 2 × curso × n = 2 × 0,09 × 3.000/60 = <b>9,0 m/s</b>. A cada volta o pistão sobe e desce: anda duas vezes o curso.")

num("MEC-O05", M, "Consumo específico",
    "Um motor consome 18 kg/h de combustível entregando 60 kW. O consumo específico de combustível, em g/kWh, é",
    300.0, [3.33, 1080.0, 333.0, 30.0], d=0,
    res="CEC = ṁ/P = 18.000 g/h / 60 kW = <b>300 g/kWh</b>. Diesel moderno de caminhão fica perto de 190 a 210 g/kWh; motores a gasolina, 250 a 350.")

eta = 3600 / (0.25 * 42000) * 100
num("MEC-O06", M, "Rendimento pelo consumo específico",
    "Um motor diesel tem consumo específico de 250 g/kWh, com combustível de poder calorífico inferior 42 MJ/kg. O rendimento térmico efetivo é, aproximadamente,",
    eta, [25.0, 42.0, 29.2, 10.5], d=1, alvo=3, fmt=lambda v: br(v, 1) + "%",
    res=f"η = 3.600/(CEC × PCI) = 3.600 kJ/kWh / (0,25 kg/kWh × 42.000 kJ/kg) = 3.600/10.500 = <b>{br(eta,1)}%</b>.")

con("MEC-O07", M, "Ciclo de quatro tempos",
    "Num motor de quatro tempos, cada cilindro realiza um tempo de expansão (combustão) a cada",
    "duas voltas do virabrequim (720°)",
    ["uma volta do virabrequim (360°)",
     "meia volta do virabrequim (180°)",
     "quatro voltas do virabrequim",
     "volta do eixo de comando de válvulas, que gira ao dobro da rotação do virabrequim"],
    res="Admissão, compressão, expansão e escape ocupam 4 cursos = <b>2 voltas</b> do virabrequim. O comando de válvulas gira à <b>metade</b> da rotação do virabrequim. No 2 tempos há uma expansão por volta.")

num("MEC-O08", M, "Potência pela pressão média efetiva",
    "Um motor de quatro tempos com cilindrada de 2,0 L opera a 3.000 rpm com pressão média efetiva de 1,0 MPa. A potência efetiva, em kW, é",
    50.0, [100.0, 25.0, 6000.0, 5.0], d=0,
    res="Quatro tempos: um ciclo a cada 2 voltas. P = PME × V<sub>d</sub> × n/2 = 1 × 10⁶ × 0,002 × (3.000/60)/2 = <b>50 kW</b>. Esquecer o \"÷ 2\" do quatro tempos dá 100 kW.")

con("MEC-O09", M, "Ignição por compressão",
    "No motor diesel, a combustão se inicia",
    "pela autoignição do combustível injetado no ar aquecido pela compressão, sem centelha",
    ["por uma vela de ignição, como no motor a gasolina",
     "pela vela aquecedora em qualquer regime de operação",
     "pela compressão da mistura ar-combustível já formada no coletor",
     "pela detonação controlada da mistura homogênea"],
    res="O diesel comprime <b>só ar</b> (taxas de 14 a 22), que passa de 500 °C. O combustível é injetado no fim da compressão e entra em autoignição. A vela aquecedora só ajuda a partida a frio.")

con("MEC-O10", M, "Detonação",
    "A detonação (\"batida de pino\") em motores de ignição por centelha é",
    "a autoignição da mistura ainda não queimada à frente da chama, favorecida por alta taxa de compressão, avanço excessivo e combustível de baixa octanagem",
    ["a queima normal da mistura iniciada pela vela",
     "uma falha de ignição por vela desgastada",
     "favorecida por combustível de alta octanagem",
     "um fenômeno típico de motores diesel, causado por cetano alto"],
    res="A frente de chama comprime e aquece o \"gás final\", que pode explodir sozinho antes da chama chegar. A <b>octanagem</b> mede a resistência à detonação: quanto maior, melhor. Avanço excessivo e taxa alta favorecem a batida.")

con("MEC-O11", M, "Número de cetano",
    "O número de cetano de um óleo diesel indica",
    "a facilidade de autoignição: cetano alto significa atraso de ignição menor e funcionamento mais suave",
    ["a resistência à detonação, como a octanagem",
     "o poder calorífico do combustível",
     "o teor de enxofre",
     "a viscosidade a 40 °C"],
    res="Diesel quer que o combustível <b>queime fácil</b>: cetano alto → atraso de ignição curto → menos combustível acumulado antes de queimar → menos ruído (\"batida diesel\"). É o oposto da octanagem da gasolina.")

con("MEC-O12", M, "Fator lambda",
    "Um motor a gasolina (relação ar-combustível estequiométrica 14,7) opera com 16,17 kg de ar por kg de combustível. O fator lambda e o tipo de mistura são",
    "λ = 1,10, mistura pobre",
    ["λ = 0,91, mistura rica", "λ = 1,10, mistura rica", "λ = 1,00, mistura estequiométrica", "λ = 0,91, mistura pobre"],
    res="λ = (A/C)<sub>real</sub>/(A/C)<sub>esteq</sub> = 16,17/14,7 = <b>1,10</b>: há 10% a mais de ar que o necessário → <b>mistura pobre</b>. λ &lt; 1 é mistura rica.")

num("MEC-O13", M, "Vazão de ar",
    "Um motor consome 10 kg/h de gasolina operando na relação estequiométrica (14,7:1). A vazão de ar admitida, em kg/h, é",
    147.0, [14.7, 0.68, 24.7, 1470.0], d=0,
    res="ṁ<sub>ar</sub> = (A/C) × ṁ<sub>comb</sub> = 14,7 × 10 = <b>147 kg/h</b>. Quase 15 kg de ar para cada kg de gasolina.")

ideal = 1.2 * 0.002 * (3000 / 60) / 2
num("MEC-O14", M, "Rendimento volumétrico",
    "Um motor de quatro tempos de 2,0 L a 3.000 rpm admite 0,051 kg/s de ar. Com massa específica do ar de 1,2 kg/m³, o rendimento volumétrico é",
    0.051 / ideal * 100, [42.5, 100.0, 117.6, 60.0], d=0, fmt=lambda v: br(v, 1 if abs(v - round(v)) > 0.04 else 0) + "%",
    res=f"Massa teórica = ρ × V<sub>d</sub> × n/2 = 1,2 × 0,002 × 25 = {br(ideal,3)} kg/s. η<sub>v</sub> = 0,051/0,060 = <b>85%</b>. Sem o ÷ 2 do quatro tempos, a conta dá 42,5%.")

con("MEC-O15", M, "Turbocompressor e intercooler",
    "O turbocompressor aumenta a potência do motor porque",
    "usa a energia dos gases de escape para comprimir o ar de admissão, aumentando a massa de ar por ciclo; o intercooler resfria esse ar para aumentar ainda mais a densidade",
    ["aumenta a cilindrada do motor",
     "aumenta a taxa de compressão geométrica",
     "é acionado diretamente pelo virabrequim, sem consumir energia",
     "resfria os gases de escape para reduzir a contrapressão"],
    res="Mais massa de ar → dá para queimar mais combustível por ciclo → mais potência na mesma cilindrada. O turbo usa a energia do <b>escape</b> (o compressor mecânico, \"supercharger\", é que é acionado pelo virabrequim).")

eta = (1 - 10 ** -0.4) * 100
num("MEC-O16", M, "Rendimento Otto e taxa de compressão",
    "Um motor a gasolina tem taxa de compressão 10:1. Pelo ciclo Otto padrão a ar (k = 1,4), o rendimento teórico é, aproximadamente,",
    eta, [90.0, 40.0, 47.5, 75.0], d=1, alvo=2, fmt=lambda v: br(v, 1) + "%",
    res=f"η = 1 − r<sup>1−k</sup> = 1 − 10<sup>−0,4</sup> = 1 − 0,398 = <b>{br(eta,1)}%</b>. O motor real fica bem abaixo (cerca de 30% a 35%), por perdas de calor, atrito, bombeamento e combustão não instantânea.")

con("MEC-O17", M, "Catalisador de três vias",
    "O catalisador de três vias reduz simultaneamente CO, HC e NOx com boa eficiência apenas quando",
    "o motor opera muito perto da mistura estequiométrica (λ ≈ 1), controlada pela sonda lambda",
    ["a mistura é muito pobre (λ ≈ 1,5)",
     "a mistura é muito rica (λ ≈ 0,7)",
     "o motor é diesel",
     "o catalisador está frio, abaixo de 100 °C"],
    res="O CO e o HC precisam de oxigênio para oxidar; o NOx precisa de ambiente sem excesso de O₂ para ser reduzido. Só numa janela estreita em torno de <b>λ = 1</b> as três reações funcionam juntas. Por isso existe a sonda lambda.")

con("MEC-O18", M, "Formação de NOx",
    "A formação de óxidos de nitrogênio (NOx) num motor é favorecida principalmente por",
    "altas temperaturas de combustão com oxigênio disponível",
    ["baixas temperaturas de combustão",
     "mistura muito rica",
     "combustível com enxofre",
     "baixa taxa de compressão"],
    res="O NOx vem do <b>nitrogênio do ar</b>, que reage com o oxigênio acima de cerca de 1.800 K. Por isso a recirculação de gases de escape (EGR) e o retardo da injeção, que baixam a temperatura de pico, reduzem o NOx.")

con("MEC-O19", M, "Motor de dois tempos",
    "Em relação ao motor de quatro tempos de mesma cilindrada e rotação, o motor de dois tempos de pequeno porte, com lavagem pelo cárter,",
    "produz uma expansão por volta, tendo maior potência específica, mas maior consumo e emissões pela perda de mistura no escape",
    ["produz uma expansão a cada duas voltas",
     "tem válvulas de admissão e escape acionadas por comando",
     "tem consumo e emissões menores",
     "não precisa de lubrificação"],
    res="Uma <b>expansão por volta</b> → mais potência por litro. Mas parte da mistura fresca escapa junto com os gases queimados durante a lavagem, e o óleo vai misturado ao combustível: consumo e emissões maiores.")

con("MEC-O20", M, "Cruzamento de válvulas",
    "O cruzamento (overlap) de válvulas é o intervalo em que",
    "as válvulas de admissão e de escape ficam abertas ao mesmo tempo, perto do PMS no fim do escape",
    ["as duas válvulas ficam fechadas durante a combustão",
     "a válvula de escape abre antes do PMI na expansão",
     "a válvula de admissão fecha depois do PMI",
     "a ignição ocorre antes do PMS"],
    res="Com as duas abertas perto do <b>PMS</b>, a inércia dos gases de escape ajuda a puxar mistura nova (melhor enchimento em alta rotação). Avanço de abertura do escape e atraso no fechamento da admissão são outros ajustes de distribuição.")

t = 100000 / (2 * math.pi * 4000 / 60)
num("MEC-O21", M, "Torque a partir da potência",
    "Um motor entrega 100 kW a 4.000 rpm. O torque nessa rotação, em N·m, é, aproximadamente,",
    t, [25.0, 1432.0, 400.0, 0.24], d=0,
    res=f"T = P/ω = 100.000/(2π × 4.000/60) = 100.000/418,9 = <b>{br(t,0)} N·m</b>.")

num("MEC-O22", M, "Rendimento mecânico",
    "A potência indicada de um motor é 80 kW e a efetiva (no eixo) é 68 kW. O rendimento mecânico é",
    85.0, [15.0, 72.0, 68.0, 80.0], d=0, alvo=4, fmt=lambda v: br(v, 1 if abs(v - round(v)) > 0.04 else 0) + "%",
    res="η<sub>m</sub> = P<sub>efetiva</sub>/P<sub>indicada</sub> = 68/80 = <b>85%</b>. Os 12 kW de diferença são a potência de atrito (pistões, mancais, bombas e acessórios).")

num("MEC-O23", M, "Potência de atrito",
    "No motor da questão anterior (indicada 80 kW, efetiva 68 kW), a potência de atrito, em kW, é",
    12.0, [148.0, 68.0, 6.8, 20.0], d=0,
    res="P<sub>atrito</sub> = P<sub>indicada</sub> − P<sub>efetiva</sub> = 80 − 68 = <b>12 kW</b>.")

q = 20 * 42000 / 3600
num("MEC-O24", M, "Potência química do combustível",
    "Um motor consome 20 kg/h de combustível com PCI de 42 MJ/kg. A potência fornecida pelo combustível, em kW, é, aproximadamente,",
    q, [840.0, 840000.0, 2.1, 70.0], d=0,
    res=f"Q̇ = ṁ × PCI = (20/3.600 kg/s) × 42.000 kJ/kg = <b>{br(q,0)} kW</b>. Se o motor entrega 70 kW, o rendimento é 30%.")

con("MEC-O25", M, "Motor superquadrado",
    "Um motor é chamado de superquadrado (oversquare) quando",
    "o diâmetro do cilindro é maior que o curso do pistão, o que favorece rotações mais altas",
    ["o curso é maior que o diâmetro, favorecendo torque em baixa",
     "o diâmetro é igual ao curso",
     "tem quatro cilindros em quadrado",
     "a taxa de compressão é maior que 12"],
    res="Diâmetro &gt; curso → curso curto → velocidade média do pistão menor para a mesma rotação, permitindo <b>girar mais alto</b> (motores esportivos). Curso &gt; diâmetro (subquadrado) é comum em diesel de torque alto em baixa.")

num("MEC-O26", M, "Intervalo de ignição",
    "Num motor de seis cilindros em linha, quatro tempos, com ignições igualmente espaçadas, o intervalo angular do virabrequim entre duas ignições é",
    120.0, [60.0, 180.0, 90.0, 240.0], d=0, fmt=lambda v: br(v, 0) + "°",
    res="O ciclo completo do quatro tempos ocupa 720°. Com 6 cilindros: 720/6 = <b>120°</b>. Usar 360° (ciclo de dois tempos) dá 60°.")

con("MEC-O27", M, "Válvula termostática",
    "No sistema de arrefecimento de um motor, a válvula termostática",
    "mantém o líquido circulando só pelo motor enquanto ele está frio e abre a passagem para o radiador ao atingir a temperatura de trabalho",
    ["impede que o líquido chegue ao motor quando ele está quente",
     "controla a pressão do óleo lubrificante",
     "desliga a bomba d'água em alta rotação",
     "fica sempre aberta, servindo só como filtro"],
    res="Motor frio gasta mais combustível e desgasta mais. O termostato <b>fechado</b> acelera o aquecimento; aberto, manda o líquido ao radiador. Termostato travado fechado = superaquecimento.")

con("MEC-O28", M, "Efeito da altitude",
    "Um motor naturalmente aspirado operando em grande altitude perde potência principalmente porque",
    "a massa específica do ar é menor, entrando menos massa de ar (e de oxigênio) por ciclo",
    ["a temperatura do ar é maior",
     "a gravidade é menor",
     "a taxa de compressão geométrica diminui",
     "o combustível evapora menos"],
    res="Menos densidade do ar → menos oxigênio por ciclo → menos combustível pode ser queimado. A perda é de cerca de 1% a cada 100 m. Motores turboalimentados compensam boa parte disso.")

con("MEC-O29", M, "Injeção common rail",
    "No sistema de injeção diesel common rail,",
    "uma bomba mantém o combustível em pressão muito alta num tubo comum e injetores eletrônicos controlam o momento e a quantidade de cada injeção, podendo fazer várias por ciclo",
    ["cada cilindro tem uma bomba mecânica que gera a pressão no momento da injeção",
     "o combustível é misturado ao ar no coletor de admissão",
     "a pressão de injeção varia com a rotação, sendo baixa em marcha lenta",
     "não há controle eletrônico, só mecânico"],
    res="A pressão fica disponível o tempo todo no <b>rail</b> (acima de 1.500 bar), independente da rotação. A central eletrônica comanda os injetores e permite pré-injeção, injeção principal e pós-injeção: menos ruído, consumo e emissões.")

con("MEC-O30", M, "Taxa de compressão típica",
    "Em relação aos motores de ignição por centelha, os motores diesel usam taxas de compressão",
    "maiores, tipicamente de 14:1 a 22:1, pois precisam aquecer o ar acima da temperatura de autoignição do combustível",
    ["menores, tipicamente de 6:1 a 8:1, para evitar a detonação",
     "iguais, por volta de 10:1",
     "maiores, mas limitadas pela octanagem do diesel",
     "menores, porque o diesel tem mais energia por litro"],
    res="No diesel não há mistura pronta para detonar durante a compressão (só ar), então a taxa pode ser alta. E <b>precisa</b> ser: o ar comprimido tem de ultrapassar a temperatura de autoignição do óleo diesel.")
