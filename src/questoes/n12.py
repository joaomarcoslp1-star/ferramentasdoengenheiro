# -*- coding: utf-8 -*-
# Lote 12 (30/11/2026): Ciclos de Potência, 30 questões (MEC-K01 a MEC-K30).
import math
from nbase import num, con, br

M = "Ciclos de Potência"
pct = lambda v: br(v, 1) + "%"

num("MEC-K01", M, "Rendimento do ciclo Rankine",
    "Num ciclo Rankine simples, a água sai do condensador com h₁ = 192 kJ/kg e a bomba consome 8 kJ/kg. Na saída da caldeira, h₃ = 3.400 kJ/kg; na saída da turbina, h₄ = 2.400 kJ/kg. O rendimento térmico do ciclo é",
    (1000 - 8) / (3400 - 200) * 100, [1000 / 3400 * 100, 1000 / 3200 * 100, 70.6, 25.0], d=1, fmt=pct,
    res="h₂ = 192 + 8 = 200 kJ/kg. Trabalho da turbina: 3.400 − 2.400 = 1.000 kJ/kg; líquido: 1.000 − 8 = 992 kJ/kg. Calor na caldeira: 3.400 − 200 = 3.200 kJ/kg. η = 992/3.200 = <b>31,0%</b>. Erro comum: dividir pelo h₃ inteiro (29,4%).")

num("MEC-K02", M, "Razão de trabalho reverso",
    "Num ciclo Brayton, o compressor consome 300 kJ/kg e a turbina produz 750 kJ/kg. A razão de trabalho reverso (back work ratio) é",
    40.0, [250.0, 60.0, 30.0, 70.0], d=0, fmt=lambda v: br(v, 0) + "%",
    res="bwr = w<sub>comp</sub>/w<sub>turb</sub> = 300/750 = <b>40%</b>. Nas turbinas a gás o compressor \"come\" de 40% a 80% do trabalho da turbina; no Rankine, a bomba consome só cerca de 1%, porque comprime líquido.")

eta = 1 - 8 ** (-0.4 / 1.4)
num("MEC-K03", M, "Rendimento do Brayton ideal",
    "Um ciclo Brayton ideal opera com razão de pressões 8 e ar com k = 1,4. O rendimento térmico é, aproximadamente,",
    eta * 100, [56.5, 87.5, 12.5, 35.0], d=1, fmt=pct,
    res=f"η = 1 − 1/r<sub>p</sub><sup>(k−1)/k</sup> = 1 − 1/8<sup>0,286</sup> = 1 − 1/1,811 ≈ <b>{br(eta*100,1)}%</b>. Usar o expoente k − 1 = 0,4 (fórmula do Otto) dá 56,5%, a pegadinha.")

eta = 1 - 9 ** -0.4
num("MEC-K04", M, "Rendimento do Otto ideal",
    "Um ciclo Otto padrão a ar (k = 1,4) tem taxa de compressão 9. O rendimento térmico é, aproximadamente,",
    eta * 100, [46.6, 88.9, 40.0, 70.0], d=1, fmt=pct,
    res=f"η = 1 − 1/r<sup>k−1</sup> = 1 − 9<sup>−0,4</sup> = 1 − 0,415 = <b>{br(eta*100,1)}%</b>. No Otto ideal, o rendimento depende só da taxa de compressão e de k.")

num("MEC-K05", M, "Trabalho da bomba",
    "A bomba de um ciclo Rankine eleva a pressão da água (v = 0,001 m³/kg) de 10 kPa para 5 MPa. O trabalho ideal da bomba, em kJ/kg, é",
    4.99, [5000.0, 0.5, 49.9, 10.0], d=2,
    res="Bomba de líquido incompressível: w = v·Δp = 0,001 × (5.000 − 10) = <b>4,99 kJ/kg</b>. Com kPa e m³/kg o resultado já sai em kJ/kg.")

h4 = 3400 - 0.85 * 1100
num("MEC-K06", M, "Eficiência isentrópica da turbina",
    "Na entrada de uma turbina a vapor, h = 3.400 kJ/kg. Na saída, a entalpia isentrópica seria 2.300 kJ/kg. Com eficiência isentrópica de 85%, a entalpia real na saída, em kJ/kg, é",
    h4, [2300.0, 3400 - 1100 / 0.85, 2400.0, 2890.0], d=0,
    res=f"η<sub>t</sub> = (h₃ − h₄)/(h₃ − h₄s) → h₄ = 3.400 − 0,85 × 1.100 = <b>{br(h4,0)} kJ/kg</b>. A turbina real extrai menos trabalho que a ideal, então a saída fica com entalpia maior que a isentrópica.")

num("MEC-K07", M, "Vazão de vapor da usina",
    "Uma usina a vapor entrega 50 MW líquidos. O trabalho líquido do ciclo é 1.000 kJ/kg. A vazão de vapor, em t/h, é",
    180.0, [50.0, 18.0, 1800.0, 3.6], d=0,
    res="ṁ = Ẇ/w = 50.000 kW / 1.000 kJ/kg = 50 kg/s = 50 × 3,6 = <b>180 t/h</b>. A resposta pedia t/h: quem para em 50 kg/s marca a alternativa errada.")

num("MEC-K08", M, "Heat rate",
    "Uma termelétrica tem rendimento global de 40%. O seu heat rate (consumo específico de calor), em kJ/kWh, é",
    9000.0, [1440.0, 3600.0, 2500.0, 14400.0], d=0,
    res="1 kWh = 3.600 kJ. Heat rate = 3.600/η = 3.600/0,40 = <b>9.000 kJ/kWh</b>. Quanto menor o heat rate, mais eficiente a usina.")

con("MEC-K09", M, "Otto × Diesel",
    "Comparando os ciclos ideais Otto e Diesel com a MESMA taxa de compressão, é correto afirmar que",
    "o Otto tem rendimento maior; o Diesel só é mais eficiente na prática porque opera com taxas de compressão bem mais altas",
    ["o Diesel tem rendimento maior, pois o calor é fornecido a pressão constante",
     "os dois têm o mesmo rendimento, pois dependem só da taxa de compressão",
     "o Diesel tem rendimento maior, pois não tem centelha",
     "o rendimento do Otto não depende da taxa de compressão"],
    res="Com o mesmo r, o fator (r<sub>c</sub><sup>k</sup> − 1)/[k(r<sub>c</sub> − 1)] é maior que 1 e reduz o rendimento do Diesel. Mas o Diesel trabalha com r de 14 a 22 (sem risco de detonação), enquanto o Otto fica entre 8 e 12: por isso, <b>na prática</b>, o Diesel é mais eficiente.")

con("MEC-K10", M, "Reaquecimento no Rankine",
    "O principal objetivo do reaquecimento no ciclo Rankine é",
    "permitir pressões de caldeira mais altas sem excesso de umidade no fim da expansão na turbina",
    ["reduzir o trabalho da bomba",
     "eliminar a necessidade do condensador",
     "reduzir a temperatura máxima do ciclo",
     "aumentar a umidade na saída da turbina para resfriar as palhetas"],
    res="Subir a pressão da caldeira aumenta o rendimento, mas deixa o vapor úmido demais no fim da turbina (gotas erodem as palhetas). O <b>reaquecimento</b> leva o vapor de volta à caldeira no meio da expansão, e o título na saída sobe. O ganho de rendimento é modesto.")

con("MEC-K11", M, "Regeneração no Rankine",
    "A regeneração com aquecedores de água de alimentação (extração de vapor da turbina) aumenta o rendimento do Rankine porque",
    "eleva a temperatura média em que o calor é recebido na caldeira",
    ["aumenta o trabalho específico da turbina",
     "reduz a pressão do condensador",
     "elimina as irreversibilidades da bomba",
     "aumenta a vazão de vapor no condensador"],
    res="A água entra mais quente na caldeira, então o calor é fornecido a uma <b>temperatura média maior</b>, aproximando o ciclo do Carnot. O trabalho por kg de vapor gerado até cai um pouco (parte do vapor sai antes), mas o rendimento sobe.")

con("MEC-K12", M, "Regenerador no Brayton",
    "O regenerador em uma turbina a gás (Brayton) só é vantajoso quando",
    "a temperatura dos gases na saída da turbina é maior que a do ar na saída do compressor, o que ocorre em razões de pressão baixas",
    ["a razão de pressões é muito alta",
     "o compressor tem rendimento isentrópico de 100%",
     "o ciclo opera fechado com hélio",
     "a temperatura de entrada da turbina é baixa"],
    res="O regenerador passa calor dos gases de exaustão para o ar comprimido. Se a razão de pressões for alta, o ar já sai do compressor mais quente que a exaustão e o regenerador <b>pioraria</b> o ciclo.")

eta = 0.35 + 0.30 * 0.65
num("MEC-K13", M, "Ciclo combinado",
    "Num ciclo combinado, a turbina a gás tem rendimento de 35% e o ciclo a vapor, que aproveita os gases de exaustão, tem rendimento de 30%. Desprezando perdas na caldeira de recuperação, o rendimento global é",
    eta * 100, [65.0, 10.5, 32.5, 50.0], d=1, fmt=pct,
    res=f"O vapor aproveita o calor que a turbina a gás rejeitou: η = η<sub>g</sub> + η<sub>v</sub>(1 − η<sub>g</sub>) = 0,35 + 0,30 × 0,65 = <b>{br(eta*100,1)}%</b>. Somar direto (65%) conta o mesmo calor duas vezes.")

con("MEC-K14", M, "Limite de Carnot",
    "Um inventor afirma que seu motor térmico, operando entre 600 K e 300 K, tem rendimento de 60%. A afirmação",
    "é impossível, porque viola a segunda lei: o máximo entre essas temperaturas é 50%",
    ["é possível, desde que o motor seja reversível",
     "é possível, pois só viola a primeira lei",
     "é impossível, porque viola a primeira lei",
     "é possível, pois o limite de Carnot é 1 − 300/600 = 0,5 apenas para gases"],
    res="Carnot: η<sub>máx</sub> = 1 − T<sub>L</sub>/T<sub>H</sub> = 1 − 300/600 = <b>50%</b>. Nenhum motor, nem o reversível, passa disso. A primeira lei não é violada (energia se conserva), mas a segunda sim.")

x = (2300 - 192) / 2392
num("MEC-K15", M, "Título na saída da turbina",
    "Na saída de uma turbina, a mistura de líquido e vapor tem h = 2.300 kJ/kg, à pressão em que h<sub>f</sub> = 192 kJ/kg e h<sub>fg</sub> = 2.392 kJ/kg. O título é, aproximadamente,",
    x * 100, [96.2, 11.9, 80.0, 84.5], d=1, fmt=pct, alvo=3,
    res=f"x = (h − h<sub>f</sub>)/h<sub>fg</sub> = (2.300 − 192)/2.392 = <b>{br(x*100,1)}%</b>. Ou seja, quase 12% da massa já é líquido; turbinas costumam limitar a umidade a cerca de 10% a 12%.")

q = 10 * (2300 - 192) / 1000
num("MEC-K16", M, "Calor rejeitado no condensador",
    "Um condensador recebe 10 kg/s de vapor úmido com h = 2.300 kJ/kg e o entrega como líquido saturado com h = 192 kJ/kg. O calor rejeitado, em MW, é",
    q, [23.0, 1.92, 210.8, 2.1], d=1,
    res=f"Q̇ = ṁ(h<sub>entra</sub> − h<sub>sai</sub>) = 10 × (2.300 − 192) = 21.080 kW ≈ <b>{br(q,1)} MW</b>. Numa usina a vapor, o condensador rejeita mais calor do que a turbina produz de trabalho.")

T2 = 300 * 8 ** (0.4 / 1.4)
num("MEC-K17", M, "Temperatura na saída do compressor",
    "Ar a 300 K é comprimido isentropicamente com razão de pressões 8 (k = 1,4). A temperatura na saída, em K, é, aproximadamente,",
    T2, [2400.0, 300 * 8 ** 0.4, 689.0, 400.0], d=0,
    res=f"T₂ = T₁ × r<sub>p</sub><sup>(k−1)/k</sup> = 300 × 8<sup>0,286</sup> = <b>{br(T2,0)} K</b>. Com razão de PRESSÕES o expoente é (k−1)/k; com razão de VOLUMES seria k − 1.")

f = 8 ** (0.4 / 1.4); T4 = 1300 / f
wn = 1.005 * ((1300 - T4) - (T2 - 300))
num("MEC-K18", M, "Trabalho líquido do Brayton",
    "Um ciclo Brayton ideal tem T₁ = 300 K, razão de pressões 8 e temperatura de entrada da turbina de 1.300 K (c<sub>p</sub> = 1,005 kJ/kg·K, k = 1,4). O trabalho líquido, em kJ/kg, é, aproximadamente,",
    wn, [1.005 * (1300 - T4), 1.005 * (T2 - 300), 1.005 * 1000, 150.0], d=0,
    res=f"T₂ = 300 × 1,811 = 543 K; T₄ = 1.300/1,811 = 718 K. w<sub>t</sub> = 1,005 × (1.300 − 718) = 585 kJ/kg; w<sub>c</sub> = 1,005 × (543 − 300) = 245 kJ/kg. w<sub>líq</sub> ≈ <b>{br(wn,0)} kJ/kg</b>. O compressor consome 42% do que a turbina produz.")

con("MEC-K19", M, "O que define o rendimento do Otto",
    "No ciclo Otto padrão a ar (frio), o rendimento térmico depende",
    "apenas da taxa de compressão e da razão de calores específicos k",
    ["da quantidade de calor fornecida por ciclo",
     "da temperatura máxima do ciclo",
     "da rotação do motor",
     "da cilindrada do motor"],
    res="η<sub>Otto</sub> = 1 − 1/r<sup>k−1</sup>: só <b>r</b> e <b>k</b>. Mais calor fornecido aumenta o trabalho por ciclo, mas não o rendimento do ciclo ideal.")

num("MEC-K20", M, "Cogeração: fator de utilização",
    "Uma planta de cogeração consome 80 MW de combustível e entrega 20 MW de eletricidade e 30 MW de calor útil para processo. O fator de utilização de energia é",
    62.5, [25.0, 37.5, 40.0, 100.0], d=1, fmt=pct, alvo=3,
    res="ε<sub>u</sub> = (Ẇ + Q̇<sub>útil</sub>)/Q̇<sub>comb</sub> = (20 + 30)/80 = <b>62,5%</b>. O rendimento só elétrico seria 25%: a cogeração aproveita o calor que uma usina comum jogaria fora.")

con("MEC-K21", M, "Compressão com interresfriamento",
    "Dividir a compressão de uma turbina a gás em estágios com interresfriamento",
    "reduz o trabalho de compressão, pois o gás mais frio tem menor volume específico",
    ["aumenta o trabalho de compressão",
     "dispensa o uso do regenerador em qualquer caso",
     "aumenta a temperatura do ar na entrada da câmara de combustão",
     "não altera o trabalho, só a vazão"],
    res="O trabalho de compressão é ∫v dp: com o gás resfriado entre estágios, v é menor e o trabalho <b>cai</b>, aproximando a compressão de uma isotérmica. Como o ar sai do compressor mais frio, o regenerador fica ainda mais útil.")

con("MEC-K22", M, "Pressão no condensador",
    "No ciclo Rankine, reduzir a pressão no condensador",
    "aumenta o rendimento, mas aumenta a umidade do vapor no fim da expansão",
    ["reduz o rendimento e a umidade",
     "aumenta o rendimento e reduz a umidade",
     "não altera o rendimento",
     "reduz o trabalho da turbina"],
    res="Pressão menor no condensador = temperatura menor de rejeição de calor → <b>rendimento maior</b>. Em compensação, a expansão vai mais longe dentro da região úmida e o título cai, aumentando a erosão das palhetas.")

con("MEC-K23", M, "Stirling e Ericsson",
    "Os ciclos Stirling e Ericsson ideais, com regeneração perfeita, têm rendimento",
    "igual ao do ciclo de Carnot entre as mesmas temperaturas",
    ["igual ao do ciclo Otto de mesma taxa de compressão",
     "sempre menor que o do Brayton",
     "nulo, pois não há compressão",
     "maior que o do ciclo de Carnot"],
    res="Recebem e rejeitam calor externamente em processos <b>isotérmicos</b>, e os demais processos trocam calor só com o regenerador. Assim, atingem o rendimento de Carnot. Nenhum ciclo supera Carnot.")

r, rc, k = 18, 2, 1.4
eta = 1 - r ** (1 - k) * (rc ** k - 1) / (k * (rc - 1))
num("MEC-K24", M, "Rendimento do Diesel ideal",
    "Um ciclo Diesel padrão a ar (k = 1,4) tem taxa de compressão 18 e razão de corte 2. O rendimento térmico é, aproximadamente,",
    eta * 100, [(1 - 18 ** -0.4) * 100, 50.0, 31.5, 75.0], d=1, fmt=pct,
    res=f"η = 1 − (1/r<sup>k−1</sup>) × (r<sub>c</sub><sup>k</sup> − 1)/[k(r<sub>c</sub> − 1)] = 1 − 0,315 × (2,639 − 1)/1,4 = 1 − 0,315 × 1,171 = <b>{br(eta*100,1)}%</b>. Esquecer o fator de corte dá o rendimento do Otto (68,5%).")

con("MEC-K25", M, "Temperatura de entrada da turbina a gás",
    "Em turbinas a gás, aumentar a temperatura de entrada da turbina (TIT), mantida a razão de pressões,",
    "aumenta o trabalho líquido por kg de ar, e o limite prático é a resistência dos materiais das palhetas",
    ["reduz o trabalho líquido",
     "aumenta o trabalho do compressor",
     "não tem limite prático",
     "reduz a temperatura dos gases de exaustão"],
    res="Com r<sub>p</sub> fixo, o trabalho do compressor não muda e o da turbina cresce com a TIT: o <b>trabalho líquido aumenta</b>. Palhetas com refrigeração interna e revestimentos cerâmicos permitem TIT acima de 1.500 °C.")

num("MEC-K26", M, "Pressão média efetiva",
    "Um ciclo Otto tem trabalho líquido de 500 kJ/kg, volume específico máximo de 0,9 m³/kg e taxa de compressão 9. A pressão média efetiva, em kPa, é",
    625.0, [556.0, 5000.0, 62.5, 450.0], d=0,
    res="v<sub>mín</sub> = 0,9/9 = 0,1 m³/kg. Volume deslocado = 0,9 − 0,1 = 0,8 m³/kg. PME = w<sub>líq</sub>/(v<sub>máx</sub> − v<sub>mín</sub>) = 500/0,8 = <b>625 kPa</b>. Dividir só por 0,9 dá 556 kPa.")

num("MEC-K27", M, "Rendimento de segunda lei",
    "Um motor térmico opera entre 800 K e 300 K com rendimento de 30%. O seu rendimento de segunda lei é",
    48.0, [30.0, 62.5, 18.75, 70.0], d=0, fmt=lambda v: br(v, 1 if v % 1 else 0) + "%",
    res="η<sub>Carnot</sub> = 1 − 300/800 = 62,5%. η<sub>II</sub> = η/η<sub>Carnot</sub> = 30/62,5 = <b>48%</b>: o motor aproveita menos da metade do que seria possível.")

con("MEC-K28", M, "Por que a bomba do Rankine gasta pouco",
    "O trabalho de bombeamento no Rankine é muito menor que o trabalho de compressão no Brayton, para razões de pressão parecidas, porque",
    "a bomba comprime líquido, cujo volume específico é cerca de mil vezes menor que o de um gás",
    ["a bomba tem rendimento de 100%",
     "o líquido não tem atrito",
     "a pressão no Rankine é menor",
     "o compressor do Brayton opera a quente"],
    res="O trabalho de compressão é ∫v dp. Com <b>v</b> de líquido (≈ 0,001 m³/kg) contra o de gás (≈ 1 m³/kg), a bomba consome cerca de 1% do trabalho da turbina. Por isso o Rankine condensa o vapor antes de bombear.")

num("MEC-K29", M, "Potência da turbina a vapor",
    "Uma turbina recebe 20 kg/s de vapor, que sofre uma queda de entalpia de 900 kJ/kg. Desprezando perdas, a potência produzida, em MW, é",
    18.0, [45.0, 1.8, 180.0, 22.2], d=1,
    res="Ẇ = ṁ Δh = 20 × 900 = 18.000 kW = <b>18 MW</b>.")

rp = 4 ** (1.4 / (2 * 0.4))
num("MEC-K30", M, "Razão de pressões de trabalho máximo",
    "Num Brayton ideal com T<sub>máx</sub>/T<sub>mín</sub> = 4 (k = 1,4), a razão de pressões que maximiza o trabalho líquido é, aproximadamente,",
    rp, [4.0, 2.0, 16.0, 128.0], d=1,
    res=f"Trabalho máximo quando T₂ = T₄ = √(T₁T₃), o que dá r<sub>p</sub> = (T₃/T₁)<sup>k/[2(k−1)]</sup> = 4<sup>1,75</sup> ≈ <b>{br(rp,1)}</b>. Acima disso o trabalho por kg cai, embora o rendimento continue subindo.")
