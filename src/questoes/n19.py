# -*- coding: utf-8 -*-
# Lote 19 (para 02/12/2026, dia de Termodinâmica): 30 questões (MEC-T71 a MEC-T100), ligadas aos vídeos #07 a #09.
import math
from nbase import num, con, br

M = "Termodinâmica"
pct = lambda v: br(v, 1) + "%"

ds = 1000 / 500 * -1 + 1000 / 300
num("MEC-T71", M, "Entropia gerada na troca de calor",
    "1.000 kJ de calor passam de um reservatório a 500 K para outro a 300 K. A variação total de entropia dos dois reservatórios, em kJ/K, é, aproximadamente,",
    ds, [0.0, 5.33, 2.0, 3.33], d=2, alvo=1,
    res=f"Quente: −1.000/500 = −2,00 kJ/K. Frio: +1.000/300 = +3,33 kJ/K. Total = <b>+{br(ds,2)} kJ/K</b>. Positivo, como manda a segunda lei: o mesmo calor dividido por uma temperatura menor dá mais entropia.")

con("MEC-T72", M, "Processo adiabático reversível",
    "Num processo adiabático e reversível, a entropia do sistema",
    "permanece constante (processo isentrópico)",
    ["aumenta sempre", "diminui sempre", "depende do fluido de trabalho", "aumenta se houver trabalho realizado"],
    res="ΔS = ∫δQ/T + S<sub>ger</sub>. Adiabático: δQ = 0. Reversível: S<sub>ger</sub> = 0. Logo, <b>ΔS = 0</b>. Adiabático <b>irreversível</b>, por outro lado, aumenta a entropia.")

con("MEC-T73", M, "Segunda lei para sistema isolado",
    "Para um sistema isolado, a segunda lei da termodinâmica estabelece que a variação de entropia",
    "é maior ou igual a zero, sendo nula apenas em processos reversíveis",
    ["é sempre nula", "é sempre negativa", "pode ter qualquer sinal", "é igual ao calor trocado dividido pela temperatura"],
    res="Princípio do aumento da entropia: <b>ΔS<sub>isolado</sub> ≥ 0</b>. Um sistema não isolado pode perder entropia (ao rejeitar calor), mas o conjunto sistema + vizinhança não.")

ds4 = 334 / 273
num("MEC-T74", M, "Entropia na fusão do gelo",
    "1 kg de gelo a 0 °C derrete completamente, recebendo 334 kJ. A variação de entropia do gelo, em kJ/K, é, aproximadamente,",
    ds4, [0.0, 334.0, 0.82, 12.2], d=2,
    res=f"Mudança de fase a temperatura constante: ΔS = Q/T = 334/273 ≈ <b>{br(ds4,2)} kJ/K</b>. Com 0 °C no denominador a conta nem existiria: temperatura sempre em kelvin.")

con("MEC-T75", M, "Sistema fechado",
    "Um sistema fechado (massa de controle) é aquele em que",
    "não há fluxo de massa através da fronteira, mas pode haver troca de calor e trabalho",
    ["não há troca de massa nem de energia",
     "há fluxo de massa, mas não de energia",
     "a fronteira é sempre rígida",
     "a temperatura é constante"],
    res="Fechado = massa fixa. Energia pode atravessar a fronteira como <b>calor</b> e <b>trabalho</b> (gás num cilindro com pistão). Quem não troca nada é o sistema <b>isolado</b>.")

con("MEC-T76", M, "Volume de controle",
    "Uma turbina a vapor em regime permanente deve ser analisada como",
    "volume de controle, com a primeira lei escrita em termos de entalpia",
    ["sistema isolado", "sistema fechado", "sistema fechado e adiabático", "massa de controle com fronteira móvel"],
    res="O vapor <b>entra e sai</b>: é volume de controle. Em regime permanente: Q̇ − Ẇ = ṁ(h<sub>s</sub> − h<sub>e</sub>) (desprezando energias cinética e potencial). A entalpia já inclui o trabalho de fluxo pv.")

con("MEC-T77", M, "Sistema isolado",
    "É exemplo próximo de um sistema isolado",
    "uma garrafa térmica fechada e bem vedada, num curto intervalo de tempo",
    ["uma panela de pressão no fogo",
     "um compressor de ar em operação",
     "um radiador de automóvel",
     "um motor elétrico ligado"],
    res="Isolado: <b>nem massa nem energia</b> atravessam a fronteira. A garrafa térmica fechada aproxima isso (paredes isolantes, sem trabalho). Os outros trocam calor, trabalho ou massa.")

num("MEC-T78", M, "COP de refrigerador",
    "Um refrigerador retira 300 W do espaço refrigerado consumindo 100 W. Seu COP de refrigeração é",
    3.0, [4.0, 0.33, 2.0, 1.33], d=2, alvo=3,
    res="COP<sub>R</sub> = Q<sub>F</sub>/W = 300/100 = <b>3</b>: o que se quer (calor retirado) dividido pelo que se paga (trabalho).")

num("MEC-T79", M, "COP de bomba de calor",
    "Um refrigerador retira 300 W do espaço refrigerado consumindo 100 W. Operando como bomba de calor, com os mesmos fluxos, o COP de aquecimento é",
    4.0, [3.0, 2.0, 0.33, 1.33], d=2, alvo=4,
    res="Q<sub>Q</sub> = Q<sub>F</sub> + W = 400 W. COP<sub>BC</sub> = 400/100 = <b>4</b>. Atalho: COP<sub>BC</sub> = COP<sub>R</sub> + 1.")

num("MEC-T80", M, "Calor rejeitado pela geladeira",
    "Uma geladeira com COP de 2,5 retira 500 W do interior. O calor rejeitado na cozinha, em W, é",
    700.0, [500.0, 200.0, 1250.0, 300.0], d=0, alvo=3,
    res="W = Q<sub>F</sub>/COP = 500/2,5 = 200 W. Q<sub>Q</sub> = 500 + 200 = <b>700 W</b>. Por isso deixar a geladeira aberta esquenta a cozinha.")

cop = 293 / (293 - 268)
num("MEC-T81", M, "COP de Carnot da bomba de calor",
    "Uma bomba de calor ideal (Carnot) aquece uma casa a 20 °C retirando calor do ar externo a −5 °C. O COP máximo de aquecimento é, aproximadamente,",
    cop, [10.7, 0.8, 4.0, 1.09], d=1,
    res=f"COP<sub>BC,máx</sub> = T<sub>Q</sub>/(T<sub>Q</sub> − T<sub>F</sub>) = 293/(293 − 268) = 293/25 ≈ <b>{br(cop,1)}</b>. 10,7 é o COP de refrigeração de Carnot (268/25).")

con("MEC-T82", M, "Enunciado de Clausius",
    "O enunciado de Clausius da segunda lei afirma que",
    "é impossível um dispositivo, operando em ciclo, cujo único efeito seja transferir calor de um corpo frio para um corpo quente",
    ["é impossível converter trabalho integralmente em calor",
     "a energia do universo é constante",
     "a entropia de um cristal perfeito a 0 K é zero",
     "dois corpos em equilíbrio térmico com um terceiro estão em equilíbrio entre si"],
    res="Clausius: calor não passa sozinho do frio para o quente; é preciso trabalho (a geladeira paga com o compressor). Kelvin-Planck trata do motor térmico; os dois enunciados são equivalentes.")

con("MEC-T83", M, "Moto-perpétuo de segunda espécie",
    "Uma máquina que, operando em ciclo, recebesse calor de um único reservatório e o convertesse integralmente em trabalho",
    "violaria a segunda lei (enunciado de Kelvin-Planck)",
    ["violaria apenas a primeira lei",
     "seria possível se fosse reversível",
     "seria o ciclo de Carnot",
     "violaria a lei zero"],
    res="É o moto-perpétuo de <b>segunda espécie</b>: conserva energia (respeita a 1.ª lei), mas tem rendimento de 100%, o que Kelvin-Planck proíbe. Todo motor térmico precisa rejeitar calor a um reservatório frio.")

tf = (2 * 80 + 3 * 20) / 5
num("MEC-T84", M, "Mistura de água",
    "Misturam-se 2 kg de água a 80 °C com 3 kg de água a 20 °C, num recipiente isolado. A temperatura final, em °C, é",
    tf, [50.0, 40.0, 60.0, 36.0], d=0,
    res=f"Calor cedido = calor recebido: 2c(80 − T) = 3c(T − 20) → T = (160 + 60)/5 = <b>{br(tf,0)} °C</b>. A média simples (50 °C) só vale para massas iguais.")

t85 = 10 * 4.18 * 30 / 3 / 60
num("MEC-T85", M, "Tempo de aquecimento",
    "Um aquecedor elétrico de 3 kW aquece 10 kg de água (c = 4,18 kJ/kg·K) de 20 °C a 50 °C, sem perdas. O tempo necessário, em minutos, é, aproximadamente,",
    t85, [418.0, 4.2, 23.2, 41.8], d=1,
    res=f"Q = mcΔT = 10 × 4,18 × 30 = 1.254 kJ. t = Q/P = 1.254/3 = 418 s ≈ <b>{br(t85,1)} min</b>. 418 é o tempo em segundos.")

con("MEC-T86", M, "Energia interna do gás ideal",
    "Para um gás ideal, a energia interna específica depende",
    "apenas da temperatura",
    ["apenas da pressão", "da pressão e do volume, mas não da temperatura", "da temperatura e da pressão", "apenas do volume específico"],
    res="Joule mostrou que, no gás ideal, u = u(T) e h = h(T). Por isso Δu = c<sub>v</sub>ΔT e Δh = c<sub>p</sub>ΔT valem para qualquer processo de gás ideal, não só a volume ou pressão constante.")

con("MEC-T87", M, "Expansão livre",
    "Um gás ideal num tanque rígido e isolado se expande para uma câmara vizinha evacuada (expansão livre). Nesse processo,",
    "a temperatura não muda, o trabalho é nulo e a entropia aumenta",
    ["a temperatura cai, pois o gás realiza trabalho",
     "a entropia não muda, pois não há calor",
     "a pressão aumenta",
     "a energia interna diminui"],
    res="Sem calor (isolado) e sem trabalho (expansão contra o vácuo): ΔU = 0 → T constante no gás ideal. Mas o processo é <b>irreversível</b>: ΔS = mR ln(V₂/V₁) &gt; 0, mesmo sem calor.")

p2 = 100 * 600 / 300
num("MEC-T88", M, "Aquecimento a volume constante",
    "Um tanque rígido contém ar a 100 kPa (absoluta) e 27 °C. O ar é aquecido até 327 °C. A pressão final, em kPa (absoluta), é",
    p2, [1211.0, 100.0, 300.0, 150.0], d=0, alvo=2,
    res="Volume constante: p₂/p₁ = T₂/T₁ = 600/300 → p₂ = <b>200 kPa</b>. Com °C (327/27) daria 1.211 kPa, absurdo: na lei dos gases, sempre kelvin e pressão absoluta.")

con("MEC-T89", M, "Expoente politrópico",
    "No processo politrópico pv<sup>n</sup> = constante de um gás ideal, o expoente n = 1 corresponde ao processo",
    "isotérmico",
    ["isobárico", "isocórico", "isentrópico", "adiabático irreversível"],
    res="n = 0: isobárico. <b>n = 1: isotérmico</b> (pv = RT constante). n = k: isentrópico. n → ∞: isocórico.")

v2 = math.sqrt(2 * 100 * 1000)
num("MEC-T90", M, "Velocidade na saída de bocal",
    "Num bocal adiabático, o vapor entra com velocidade desprezível e sua entalpia cai 100 kJ/kg até a saída. A velocidade de saída, em m/s, é, aproximadamente,",
    v2, [14.1, 200.0, 141.0, 1000.0], d=1, alvo=3,
    res=f"h₁ = h₂ + V₂²/2 → V₂ = √(2Δh) = √(2 × 100.000) ≈ <b>{br(v2,0)} m/s</b>. O Δh precisa entrar em J/kg: com kJ/kg sairia 14,1 m/s.")

con("MEC-T91", M, "Válvula de expansão",
    "Na válvula de expansão de um ciclo de refrigeração, o processo é",
    "isentálpico (h constante), com queda de pressão e de temperatura e aumento de entropia",
    ["isentrópico, sem variação de temperatura",
     "isotérmico, com aumento de pressão",
     "isobárico, com rejeição de calor",
     "isentálpico e reversível"],
    res="Estrangulamento: sem calor, sem trabalho, ΔEc desprezível → <b>h₁ = h₂</b>. O fluido passa a mistura fria. É altamente irreversível: a entropia aumenta.")

w = 1 * 0.287 * 300 * math.log(5)
num("MEC-T92", M, "Compressão isotérmica",
    "1 kg de ar (R = 0,287 kJ/kg·K) é comprimido isotermicamente a 300 K, com o volume reduzido a 1/5. O trabalho de compressão, em kJ, é, aproximadamente, (ln 5 = 1,61)",
    w, [86.1, 344.4, 62.0, 430.5], d=0,
    res=f"Isotérmico: |W| = mRT ln(V₁/V₂) = 1 × 0,287 × 300 × 1,61 ≈ <b>{br(w,0)} kJ</b>, todo ele rejeitado como calor (ΔU = 0).")

con("MEC-T93", M, "Panela de pressão",
    "A panela de pressão cozinha os alimentos mais rápido porque",
    "a pressão maior eleva a temperatura de ebulição da água, acima de 100 °C",
    ["a pressão maior reduz a temperatura de ebulição",
     "o vapor tem calor latente maior a alta pressão",
     "a água ferve mais rápido, sem mudar de temperatura",
     "a válvula retira calor do alimento"],
    res="Na saturação, temperatura e pressão andam juntas. A cerca de 2 atm (absoluta), a água ferve perto de <b>120 °C</b>: a cocção, que depende da temperatura, acelera.")

con("MEC-T94", M, "Processo quase-estático",
    "Um processo quase-estático (quase em equilíbrio) é aquele em que",
    "o sistema passa por uma sucessão de estados de equilíbrio, lentamente o bastante para que as propriedades fiquem uniformes",
    ["a temperatura é constante",
     "não há troca de calor",
     "o sistema muda de estado instantaneamente",
     "o volume não varia"],
    res="É a idealização que permite calcular W = ∫p dV e desenhar o processo num diagrama p-v. Todo processo reversível é quase-estático (o contrário não é necessariamente verdade).")

eta = 1 - 300 / 900
num("MEC-T95", M, "Rendimento a partir dos calores",
    "Um motor térmico recebe 900 kJ de calor por ciclo e rejeita 600 kJ. O rendimento térmico é",
    100 / 3, [66.7, 50.0, 25.0, 20.0], d=1, fmt=pct, alvo=2,
    res="W = 900 − 600 = 300 kJ. η = W/Q<sub>entra</sub> = 300/900 ≈ <b>33,3%</b>. Dividir o rejeitado pelo recebido dá 66,7%, que é o que se perde.")

con("MEC-T96", M, "Câmara de mistura",
    "Numa câmara de mistura adiabática em regime permanente, sem trabalho e com energias cinética e potencial desprezíveis, o balanço de energia fica",
    "Σṁ<sub>e</sub>h<sub>e</sub> = Σṁ<sub>s</sub>h<sub>s</sub>",
    ["Σṁ<sub>e</sub>u<sub>e</sub> = Σṁ<sub>s</sub>u<sub>s</sub>",
     "Σṁ<sub>e</sub>T<sub>e</sub> = 0",
     "Σṁ<sub>e</sub>s<sub>e</sub> = Σṁ<sub>s</sub>s<sub>s</sub>",
     "Q̇ = Ẇ"],
    res="Volume de controle: a energia carregada pelo fluxo é a <b>entalpia</b> (u + pv). A entropia não se conserva na mistura: ela aumenta.")

con("MEC-T97", M, "Entropia do reservatório",
    "Um reservatório térmico a temperatura T recebe uma quantidade de calor Q. Sua variação de entropia é",
    "Q/T, pois a temperatura do reservatório não muda",
    ["zero, pois o reservatório é muito grande",
     "Q × T",
     "negativa, pois recebeu calor",
     "Q/T apenas se o processo for adiabático"],
    res="O reservatório é tão grande que sua temperatura fica constante e ele recebe calor de forma reversível internamente: <b>ΔS = Q/T</b> (positiva quando recebe, negativa quando cede).")

con("MEC-T98", M, "Bomba de calor × aquecedor elétrico",
    "Para aquecer um ambiente, uma bomba de calor com COP = 3 em comparação com um aquecedor por resistência elétrica",
    "entrega cerca de três vezes mais calor para a mesma energia elétrica consumida",
    ["entrega a mesma quantidade de calor",
     "entrega um terço do calor",
     "viola a primeira lei, pois entrega mais energia do que consome",
     "só funciona se o ar externo estiver mais quente que o ambiente"],
    res="A resistência converte 1 kWh elétrico em 1 kWh de calor (COP = 1). A bomba de calor gasta 1 kWh para <b>transportar</b> calor do ar externo e entrega 3 kWh. Não viola nada: os 2 kWh extras vêm do ambiente frio.")

dh = 2257
q99 = 0.5 * (4.18 * 80 + 2257)
num("MEC-T99", M, "Calor para vaporizar",
    "Quanto calor, em kJ, é necessário para transformar 0,5 kg de água a 20 °C em vapor saturado a 100 °C, à pressão atmosférica? (c = 4,18 kJ/kg·K; h<sub>lv</sub> = 2.257 kJ/kg)",
    q99, [1128.5, 167.2, 2591.4, 334.4], d=0,
    res=f"Sensível: 0,5 × 4,18 × 80 = 167,2 kJ. Latente: 0,5 × 2.257 = 1.128,5 kJ. Total ≈ <b>{br(q99,0)} kJ</b>. O calor latente é quase sete vezes o sensível.")

con("MEC-T100", M, "Entropia gerada",
    "Sobre a entropia gerada (S<sub>ger</sub>) num processo, é correto afirmar que",
    "é sempre maior ou igual a zero, sendo nula só em processos reversíveis, e mede as irreversibilidades",
    ["pode ser negativa se o sistema perder calor",
     "é igual à variação de entropia do sistema em qualquer processo",
     "é nula em todo processo adiabático",
     "só existe em sistemas abertos"],
    res="A entropia de um sistema pode cair (rejeitando calor), mas a <b>gerada</b> nunca é negativa. Atrito, mistura, troca de calor com diferença finita de temperatura e expansões livres geram entropia.")
