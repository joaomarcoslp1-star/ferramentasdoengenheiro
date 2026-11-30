# -*- coding: utf-8 -*-
# Lote 15 (30/11/2026): Corrosão, 30 questões (MEC-X01 a MEC-X30).
import math
from nbase import num, con, br

M = "Corrosão"

con("MEC-X01", M, "Par galvânico",
    "Num par galvânico formado por aço-carbono e cobre, imerso em água do mar, é correto afirmar que",
    "o aço é o ânodo e sofre corrosão acelerada, enquanto o cobre fica protegido",
    ["o cobre é o ânodo e corrói",
     "os dois corroem igualmente, pois estão no mesmo eletrólito",
     "nenhum dos dois corrói, pois o contato elétrico os protege",
     "o aço fica protegido, pois é mais resistente mecanicamente"],
    res="Na série galvânica em água do mar, o aço é mais <b>ativo</b> (anódico) que o cobre. O metal mais ativo do par vira ânodo e corrói mais rápido do que corroeria sozinho; o mais nobre vira cátodo.")

con("MEC-X02", M, "Ânodo de sacrifício",
    "Na proteção catódica galvânica de uma estrutura de aço enterrada ou submersa, usam-se ânodos de",
    "zinco, magnésio ou alumínio, mais ativos que o aço, que corroem no lugar dele",
    ["cobre, mais nobre que o aço",
     "aço inoxidável, que não corrói",
     "grafite ligado ao polo negativo de um retificador",
     "chumbo, por ser mais denso"],
    res="O ânodo de sacrifício precisa ser <b>mais ativo</b> que o aço na série galvânica. Ele se consome e torna toda a estrutura catódica. Grafite e ferro-silício são ânodos inertes de corrente impressa.")

con("MEC-X03", M, "Corrente impressa",
    "Na proteção catódica por corrente impressa,",
    "um retificador força corrente contínua dos ânodos (inertes ou pouco consumíveis) para a estrutura, que é ligada ao polo negativo",
    ["a estrutura é ligada ao polo positivo do retificador",
     "não há necessidade de fonte externa",
     "os ânodos precisam ser mais ativos que o aço",
     "a estrutura passa a corroer mais rápido"],
    res="A estrutura vai no <b>polo negativo</b> (vira cátodo). Ligar ao positivo inverte a proteção e destrói a estrutura rapidamente. Indicada para estruturas grandes e solos de alta resistividade.")

taxa = 100 / 7.87 / 1000 * 10
num("MEC-X04", M, "Taxa de corrosão por perda de massa",
    "Um cupom de aço (ρ = 7,87 g/cm³) com 0,1 m² de área exposta perdeu 100 g em um ano por corrosão uniforme. A taxa de corrosão, em mm/ano, é, aproximadamente,",
    taxa, [1.27, 0.0127, 12.7, 0.787], d=3,
    res=f"Volume perdido = 100/7,87 = 12,7 cm³. Espessura = volume/área = 12,7 cm³/1.000 cm² = 0,0127 cm = <b>{br(taxa,3)} mm/ano</b>. A armadilha é a conversão de 0,1 m² = 1.000 cm².")

m = 1 * 3600 * 24 * 365 * 55.85 / (2 * 96485) / 1000
num("MEC-X05", M, "Lei de Faraday",
    "Uma corrente de corrosão de 1 A sai de uma peça de aço durante 1 ano (Fe → Fe²⁺ + 2e⁻; M = 55,85 g/mol; F = 96.485 C/mol). A massa de ferro perdida, em kg, é, aproximadamente,",
    m, [m * 2, 0.0091, 0.58, 91.0], d=1,
    res=f"m = I·t·M/(n·F) = 1 × 31.536.000 × 55,85/(2 × 96.485) ≈ 9.128 g ≈ <b>{br(m,1)} kg</b>. Esquecer o n = 2 elétrons dobra o resultado.")

con("MEC-X06", M, "Relação de áreas",
    "Ao unir chapas de aço com rebites de cobre em água do mar,",
    "a corrosão do aço é pouco acelerada, pois o ânodo (aço) é grande e o cátodo (rebites) é pequeno; o inverso, rebites de aço em chapa de cobre, seria crítico",
    ["os rebites de cobre corroem rapidamente",
     "a corrosão do aço é intensa, pois o cátodo é pequeno",
     "a relação entre áreas não influencia a corrosão galvânica",
     "o cobre protege o aço como ânodo de sacrifício"],
    res="A corrente galvânica é limitada pelo <b>cátodo</b>. Cátodo pequeno → pouca corrente espalhada numa área anódica grande → ataque leve. <b>Ânodo pequeno e cátodo grande</b> concentram a corrosão: rebites de aço em chapa de cobre somem em pouco tempo.")

con("MEC-X07", M, "Passivação do aço inoxidável",
    "O aço inoxidável resiste à corrosão porque",
    "forma uma película fina e aderente de óxido de cromo (camada passiva), o que exige pelo menos cerca de 10,5% a 12% de Cr em solução",
    ["o níquel forma uma camada grossa de óxido",
     "não contém ferro",
     "é mais ativo que o aço-carbono na série galvânica",
     "o carbono alto forma carbonetos protetores"],
    res="A <b>camada passiva</b> de Cr₂O₃ tem poucos nanômetros e se regenera na presença de oxigênio. Carbono alto atrapalha: prende o cromo em carbonetos e empobrece a matriz.")

con("MEC-X08", M, "Corrosão por pite",
    "A corrosão por pite em aços inoxidáveis é tipicamente provocada por",
    "íons cloreto, que rompem localmente a camada passiva e geram cavidades profundas com pouca perda de massa",
    ["exposição ao ar seco",
     "pH muito alto e ausência de íons",
     "tensões de compressão",
     "temperatura abaixo de 0 °C"],
    res="Cloretos (água do mar, salmoura) furam a película passiva em pontos. O pite é perigoso porque fura a parede com perda de massa pequena, difícil de detectar. Molibdênio (inox 316) aumenta a resistência ao pite.")

con("MEC-X09", M, "Corrosão em frestas",
    "A corrosão em frestas (sob juntas, arruelas e depósitos) ocorre principalmente porque",
    "o eletrólito estagnado na fresta perde oxigênio e acidifica, tornando-se anódico em relação à superfície livre",
    ["a fresta recebe mais oxigênio que a superfície",
     "a fresta é sempre catódica",
     "só ocorre em metais não passiváveis",
     "depende apenas da temperatura"],
    res="Dentro da fresta o O₂ se esgota (pilha de <b>aeração diferencial</b>): a região pobre em oxigênio vira ânodo. A hidrólise dos íons metálicos acidifica o meio e acelera o ataque.")

con("MEC-X10", M, "Corrosão sob tensão",
    "Para ocorrer corrosão sob tensão fraturante, é necessária a combinação de",
    "material suscetível, meio corrosivo específico e tensão de tração (aplicada ou residual)",
    ["qualquer metal, qualquer meio e tensão de compressão",
     "apenas tensão de tração elevada, acima do escoamento",
     "apenas meio ácido, sem tensões",
     "tensão alternada sem meio corrosivo"],
    res="Exemplos clássicos: inox austenítico + cloretos a quente; latão + amônia; aço-carbono + soda cáustica. A tensão residual de <b>soldagem</b> basta. Compressão (por shot peening, por exemplo) ajuda a prevenir.")

con("MEC-X11", M, "Sensitização do inox",
    "A corrosão intergranular de inox austenítico após soldagem (sensitização) é evitada usando",
    "aços de baixo carbono (série L, como 304L) ou estabilizados com titânio ou nióbio (321, 347)",
    ["aços com mais carbono, como o 304H",
     "preaquecimento a 600 °C antes de soldar",
     "resfriamento lento entre 450 °C e 850 °C",
     "aços ferríticos com menos de 5% de cromo"],
    res="Entre cerca de 450 °C e 850 °C, carbonetos de cromo precipitam nos contornos de grão e empobrecem a região vizinha em cromo. Menos carbono (L) ou Ti/Nb (que \"prendem\" o carbono) evitam isso. Tratamento de solubilização também recupera o material.")

con("MEC-X12", M, "Aeração diferencial",
    "Numa estaca de aço parcialmente enterrada, numa pilha de aeração diferencial, a região que corrói é",
    "a menos aerada (com menos oxigênio), que funciona como ânodo",
    ["a mais aerada, que funciona como ânodo",
     "a região acima do solo, sempre",
     "nenhuma, pois o oxigênio protege o aço",
     "a que tem mais oxigênio dissolvido"],
    res="Onde há mais O₂ ocorre a reação catódica (O₂ + 2H₂O + 4e⁻ → 4OH⁻). A região com <b>menos oxigênio</b> vira ânodo e perde metal. É o mesmo mecanismo das frestas e de depósitos.")

con("MEC-X13", M, "Diagrama de Pourbaix",
    "O diagrama de Pourbaix de um metal relaciona",
    "o potencial de eletrodo e o pH, indicando regiões de imunidade, corrosão e passivação",
    ["a temperatura e a composição da liga",
     "a tensão e a deformação",
     "a taxa de corrosão e o tempo",
     "a dureza e a resistência à corrosão"],
    res="Eixos: <b>potencial × pH</b>. Mostra em que condições o metal é estável (imune), se dissolve (corrosão) ou forma óxido protetor (passivação). Não informa a <b>velocidade</b> da corrosão, só a termodinâmica.")

con("MEC-X14", M, "Inibidores anódicos",
    "Sobre inibidores de corrosão anódicos (como cromatos e nitritos), é correto afirmar que",
    "favorecem a passivação, mas em concentração insuficiente podem causar pites, sendo considerados \"perigosos\"",
    ["atuam apenas na reação catódica",
     "são eficazes em qualquer concentração",
     "funcionam formando depósitos de carbonato na superfície",
     "aumentam a taxa de corrosão uniforme"],
    res="Abaixo da dose crítica, a passivação fica incompleta: pequenas áreas anódicas sobram e concentram o ataque em <b>pites</b>. Inibidores catódicos (como sais de zinco) não têm esse risco.")

con("MEC-X15", M, "Galvanização",
    "Uma chapa de aço galvanizada (revestida de zinco) que sofre um risco que expõe o aço",
    "continua protegida no risco, pois o zinco é anódico em relação ao aço e corrói no lugar dele",
    ["passa a corroer mais rápido no risco que uma chapa sem revestimento",
     "fica protegida apenas por barreira, sem efeito galvânico",
     "tem o zinco protegido pelo aço",
     "deve ser descartada imediatamente"],
    res="O zinco protege de dois jeitos: <b>barreira</b> e <b>proteção catódica</b> (ânodo de sacrifício). Num risco pequeno, o zinco vizinho continua protegendo o aço exposto.")

con("MEC-X16", M, "Folha de flandres",
    "Na folha de flandres (aço revestido de estanho) exposta ao ar úmido, um risco que atinge o aço",
    "acelera a corrosão do aço no risco, pois nesse meio o estanho é catódico em relação ao aço",
    ["é protegido pelo estanho, como na galvanização",
     "não tem importância, pois o estanho é anódico",
     "provoca a corrosão do estanho",
     "passiva o aço exposto"],
    res="Ao contrário do zinco, o estanho é mais <b>nobre</b> que o aço em meio aerado: com o revestimento rompido, forma-se ânodo pequeno (aço no risco) e cátodo grande (estanho). Ataque localizado e rápido.")

con("MEC-X17", M, "Corrosão-erosão",
    "A corrosão-erosão em tubulações ocorre principalmente em",
    "regiões de alta velocidade ou turbulência, como curvas, reduções e saídas de bombas, onde o fluxo remove a película protetora",
    ["trechos de fluido estagnado",
     "tubulações de baixa velocidade sem partículas",
     "superfícies externas expostas ao ar",
     "regiões com tensões de compressão"],
    res="O escoamento arranca a película de óxido ou de produtos de corrosão, expondo metal novo continuamente. Aparece em formato de ferradura ou ondulações alinhadas com o fluxo. Limitar a velocidade e usar materiais mais duros ajuda.")

con("MEC-X18", M, "Corrosão microbiológica",
    "As bactérias redutoras de sulfato estão associadas à corrosão",
    "de aço em ambientes anaeróbios (sem oxigênio), como fundos de tanques e solos, produzindo sulfetos",
    ["apenas em meios bem aerados",
     "somente em aços inoxidáveis",
     "a altas temperaturas, acima de 200 °C",
     "por oxidação direta do ferro com oxigênio"],
    res="As BRS vivem <b>sem oxigênio</b> e reduzem sulfato a sulfeto, despolarizando o cátodo e formando FeS (depósito preto com cheiro de ovo podre). Comum em água de injeção, fundo de tanques e dutos enterrados.")

con("MEC-X19", M, "Fragilização por hidrogênio",
    "A fragilização por hidrogênio é mais crítica em",
    "aços de alta resistência, sendo favorecida por meios com H₂S, decapagem ácida e proteção catódica excessiva",
    ["aços de baixa resistência e alta ductilidade",
     "ligas de alumínio puro em ar seco",
     "materiais não metálicos",
     "aços aquecidos acima de 1.000 °C, que absorvem mais hidrogênio"],
    res="O hidrogênio atômico entra na rede cristalina e reduz a ductilidade. Quanto maior a resistência do aço, maior a suscetibilidade. Em serviço com H₂S (\"sour service\"), normas como a NACE MR0175 limitam a dureza.")

con("MEC-X20", M, "Corrosão grafítica",
    "A corrosão grafítica (grafitização) é típica de",
    "ferro fundido cinzento, em que o ferro é dissolvido e sobra uma rede de grafita porosa e frágil, mantendo a forma da peça",
    ["aço inoxidável austenítico",
     "latão em contato com amônia",
     "alumínio em água do mar",
     "aço galvanizado"],
    res="A grafita é catódica em relação ao ferro. O ferro sai e fica um \"esqueleto\" de grafita com aparência intacta, mas sem resistência. Comum em tubulações antigas de ferro fundido enterradas.")

con("MEC-X21", M, "Dezincificação",
    "A dezincificação é uma forma de corrosão seletiva que ocorre em",
    "latões, em que o zinco é removido e sobra cobre poroso de baixa resistência",
    ["aço galvanizado, em que o zinco protege o aço",
     "bronzes de estanho, em que o estanho é removido",
     "aços inoxidáveis com zinco",
     "ferro fundido nodular"],
    res="Latão = cobre + zinco. O zinco, mais ativo, sai preferencialmente. Latões com mais de 15% de Zn são suscetíveis; adições de arsênio ou o uso de latão almirantado reduzem o problema.")

num("MEC-X22", M, "Sobre-espessura de corrosão",
    "Um vaso de pressão sofre corrosão uniforme estimada em 0,2 mm/ano. Para vida útil de projeto de 25 anos, a sobre-espessura de corrosão, em mm, deve ser",
    5.0, [0.2, 2.5, 50.0, 12.5], d=1,
    res="Sobre-espessura = taxa × vida = 0,2 × 25 = <b>5,0 mm</b>, somada à espessura mínima calculada para a pressão.")

num("MEC-X23", M, "Vida remanescente",
    "Uma tubulação tem espessura medida de 12 mm, espessura mínima requerida de 8 mm e taxa de corrosão de 0,25 mm/ano. A vida remanescente, em anos, é",
    16.0, [48.0, 32.0, 4.0, 20.0], d=0,
    res="Vida = (t<sub>atual</sub> − t<sub>mín</sub>)/taxa = (12 − 8)/0,25 = <b>16 anos</b>. Dividir a espessura total pela taxa (48) ignora a espessura mínima.")

con("MEC-X24", M, "Critério de proteção catódica",
    "Um critério usual para considerar uma estrutura de aço enterrada protegida catodicamente é o potencial estrutura-solo",
    "igual ou mais negativo que −0,85 V em relação ao eletrodo de referência de Cu/CuSO₄",
    ["igual ou mais positivo que +0,85 V em relação ao eletrodo de Cu/CuSO₄",
     "igual a zero",
     "mais positivo que o potencial natural da estrutura",
     "igual ou mais negativo que −5,0 V, para garantir margem"],
    res="O critério clássico é <b>−0,85 V (Cu/CuSO₄)</b> ou mais negativo. Potenciais negativos demais (superproteção) geram hidrogênio, que descola o revestimento e pode fragilizar aços de alta resistência.")

con("MEC-X25", M, "Preparo de superfície",
    "Na pintura anticorrosiva de aço, o grau de preparo Sa 2½ (ISO 8501-1) corresponde a",
    "jateamento abrasivo ao metal quase branco, restando apenas leves manchas",
    ["limpeza manual com escova de aço",
     "limpeza mecânica com lixadeira",
     "jateamento ligeiro (brush-off)",
     "desengraxe com solvente apenas"],
    res="Escala ISO 8501-1: Sa 1 (ligeiro), Sa 2 (comercial), <b>Sa 2½ (metal quase branco)</b> e Sa 3 (metal branco). St 2 e St 3 são limpezas manual e mecânica. A durabilidade da pintura depende mais do preparo do que da tinta.")

con("MEC-X26", M, "Corrosão atmosférica",
    "A velocidade da corrosão atmosférica do aço-carbono aumenta muito",
    "acima de uma umidade relativa crítica (da ordem de 60% a 80%) e na presença de poluentes como SO₂ e cloretos",
    ["em ar seco, abaixo de 30% de umidade relativa",
     "em ambientes sem poluentes, qualquer que seja a umidade",
     "apenas em temperaturas abaixo de 0 °C",
     "somente com radiação solar intensa"],
    res="Sem filme de água não há eletrólito. Acima da <b>umidade crítica</b>, forma-se um filme úmido contínuo; SO₂ (atmosfera industrial) e cloretos (marinha) tornam esse filme mais condutor e agressivo.")

i = 1000 * 0.05 * 0.020
num("MEC-X27", M, "Corrente de proteção catódica",
    "Um duto tem 1.000 m² de superfície com revestimento de 95% de eficiência. Para o aço exposto, a densidade de corrente de proteção é 20 mA/m². A corrente necessária, em A, é",
    i, [20.0, 19.0, 0.1, 10.0], d=1,
    res=f"Área exposta = 1.000 × (1 − 0,95) = 50 m². I = 50 × 0,020 = <b>{br(i,1)} A</b>. Calcular sobre a área total daria 20 A: o revestimento reduz drasticamente a corrente de proteção.")

mm = 1 * 87600 / (780 * 0.85)
num("MEC-X28", M, "Massa de ânodos de sacrifício",
    "Uma estrutura precisa de 1 A de proteção catódica por 10 anos (87.600 h). Ânodos de zinco têm capacidade de 780 A·h/kg e fator de utilização 0,85. A massa mínima de zinco, em kg, é, aproximadamente,",
    mm, [112.0, 1.3, 1320.0, 66.0], d=0,
    res=f"m = I × t/(C × u) = 87.600/(780 × 0,85) ≈ <b>{br(mm,0)} kg</b>. Sem o fator de utilização seriam 112 kg: o ânodo não é consumido por inteiro.")

con("MEC-X29", M, "Uniforme × localizada",
    "Do ponto de vista da integridade de equipamentos, a corrosão localizada (pite, fresta, intergranular) é geralmente mais perigosa que a uniforme porque",
    "pode furar ou romper o componente com pouca perda de massa e é difícil de prever e detectar",
    ["sempre provoca mais perda de massa",
     "é facilmente medida por perda de espessura média",
     "ocorre apenas em metais nobres",
     "não depende do meio"],
    res="A uniforme é previsível: mede-se a espessura e calcula-se a vida. A <b>localizada</b> concentra o ataque em pontos, e a espessura média pode parecer boa até o vazamento ou a fratura.")

con("MEC-X30", M, "Série galvânica",
    "Na série galvânica em água do mar, da extremidade mais ativa (anódica) para a mais nobre (catódica), a ordem correta é",
    "magnésio, zinco, alumínio, aço-carbono, cobre, inox passivo, titânio",
    ["titânio, inox passivo, cobre, aço-carbono, alumínio, zinco, magnésio",
     "zinco, magnésio, aço-carbono, alumínio, cobre, titânio, inox passivo",
     "cobre, aço-carbono, zinco, magnésio, alumínio, titânio, inox passivo",
     "aço-carbono, magnésio, zinco, cobre, alumínio, inox passivo, titânio"],
    res="Mais ativos: <b>Mg &gt; Zn &gt; Al</b> (por isso servem de ânodo de sacrifício), depois o aço, as ligas de cobre e, no lado nobre, inox passivo e titânio. Quanto mais distantes na série, maior a força motriz da corrosão galvânica.")
