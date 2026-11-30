# -*- coding: utf-8 -*-
# Lote 17 (30/11/2026): Estatística, 30 questões (MEC-S01 a MEC-S30).
import math
from nbase import num, con, br

M = "Estatística"
pct = lambda v: br(v, 1) + "%"

num("MEC-S01", M, "Média aritmética",
    "Os tempos de usinagem de cinco peças foram 4, 6, 8, 10 e 12 minutos. A média, em minutos, é",
    8.0, [10.0, 6.0, 40.0, 7.0], d=0,
    res="Média = (4 + 6 + 8 + 10 + 12)/5 = 40/5 = <b>8 min</b>.")

num("MEC-S02", M, "Mediana",
    "A mediana do conjunto {3, 7, 1, 9, 5, 11} é",
    6.0, [5.0, 7.0, 9.0, 3.0], d=0,
    res="Ordenando: 1, 3, 5, 7, 9, 11. Com número par de valores, a mediana é a média dos dois centrais: (5 + 7)/2 = <b>6</b>. Pegar o valor central sem ordenar (9 ou 1) é o erro clássico.")

num("MEC-S03", M, "Moda",
    "Num lote, as quantidades de defeitos por peça foram 2, 3, 3, 5, 7, 3, 5. A moda é",
    3.0, [4.0, 5.0, 2.0, 7.0], d=0,
    res="A moda é o valor mais frequente: o 3 aparece três vezes → <b>3</b>. A média seria 4 e a mediana, 3.")

num("MEC-S04", M, "Desvio padrão amostral",
    "Uma amostra tem os valores 2, 4 e 6. O desvio padrão amostral é",
    2.0, [1.63, 4.0, 2.67, 1.0], d=2,
    res="Média = 4. Soma dos quadrados dos desvios = 4 + 0 + 4 = 8. Variância amostral = 8/(n − 1) = 8/2 = 4. s = <b>2</b>. Dividir por n dá o desvio populacional, 1,63.")

num("MEC-S05", M, "Coeficiente de variação",
    "A resistência de um lote de parafusos tem média 50 kN e desvio padrão 5 kN. O coeficiente de variação é",
    10.0, [1.0, 5.0, 20.0, 45.0], d=0, fmt=lambda v: br(v, 1 if v % 1 else 0) + "%",
    res="CV = s/média = 5/50 = 0,10 = <b>10%</b>. Medida de dispersão relativa, sem unidade: serve para comparar lotes com médias diferentes.")

num("MEC-S06", M, "Dois dados",
    "Lançando dois dados honestos, a probabilidade de a soma ser 7 é, aproximadamente,",
    100 / 6, [100 / 12, 100 / 36, 100 / 11, 7 / 12 * 100], d=1, fmt=pct,
    res="Há 36 resultados igualmente prováveis; somam 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) = 6 casos. P = 6/36 = 1/6 ≈ <b>16,7%</b>. Pensar em 11 somas possíveis \"igualmente prováveis\" (9,1%) é o erro.")

num("MEC-S07", M, "Eventos independentes",
    "Dois sensores independentes funcionam com probabilidades 0,9 e 0,8. A probabilidade de os dois funcionarem é",
    72.0, [98.0, 85.0, 17.0, 26.0], d=0, fmt=lambda v: br(v, 0) + "%",
    res="Independentes: P(A e B) = P(A) × P(B) = 0,9 × 0,8 = <b>0,72</b>. A probabilidade de pelo menos um funcionar seria 1 − 0,1 × 0,2 = 0,98.")

num("MEC-S08", M, "Confiabilidade em série",
    "Um sistema tem três componentes em série, cada um com confiabilidade 0,9. A confiabilidade do sistema é",
    72.9, [90.0, 99.9, 27.0, 70.0], d=1, fmt=pct,
    res="Em série, basta um falhar para o sistema parar: R = 0,9³ = <b>0,729</b>. A confiabilidade do conjunto é menor que a de qualquer componente.")

num("MEC-S09", M, "Redundância em paralelo",
    "Duas bombas idênticas e independentes, cada uma com confiabilidade 0,9, operam em paralelo redundante (basta uma funcionar). A confiabilidade do sistema é",
    99.0, [81.0, 90.0, 95.0, 98.0], d=0, alvo=4, fmt=lambda v: br(v, 0) + "%",
    res="O sistema só falha se as duas falharem: R = 1 − (1 − 0,9)² = 1 − 0,01 = <b>0,99</b>. Por isso bombas críticas têm reserva.")

p = 0.9 ** 10
num("MEC-S10", M, "Distribuição binomial",
    "Numa linha de produção, 10% das peças são defeituosas. Numa amostra aleatória de 10 peças, a probabilidade de nenhuma ser defeituosa é, aproximadamente,",
    p * 100, [90.0, 1.0, 10.0, 65.1], d=1, fmt=pct,
    res=f"Binomial com p = 0,1: P(X = 0) = 0,9<sup>10</sup> ≈ <b>{br(p*100,1)}%</b>. Ou seja, quase dois terços das amostras de 10 teriam pelo menos uma peça defeituosa.")

con("MEC-S11", M, "Regra empírica da normal",
    "Numa distribuição normal, a porcentagem aproximada dos valores entre μ − σ e μ + σ é",
    "68%",
    ["50%", "95%", "99,7%", "34%"],
    res="Regra 68-95-99,7: ±1σ → <b>68%</b>; ±2σ → 95%; ±3σ → 99,7%. 34% é só um dos lados (de μ a μ + σ).")

num("MEC-S12", M, "Probabilidade na normal",
    "O diâmetro de eixos segue distribuição normal com média 100 mm e desvio padrão 5 mm. A probabilidade de um eixo ter diâmetro maior que 110 mm é, aproximadamente,",
    2.3, [4.6, 15.9, 0.13, 47.7], d=1, fmt=pct,
    res="z = (110 − 100)/5 = 2. Pela tabela, P(Z &gt; 2) ≈ <b>2,3%</b>. P(|Z| &gt; 2) seria 4,6% (as duas caudas).")

p = math.exp(-2)
num("MEC-S13", M, "Distribuição de Poisson",
    "Um equipamento apresenta, em média, 2 falhas por mês, segundo um processo de Poisson. A probabilidade de não ocorrer falha num mês é, aproximadamente,",
    p * 100, [86.5, 50.0, 27.1, 36.8], d=1, fmt=pct, alvo=0,
    res=f"Poisson: P(X = 0) = e<sup>−λ</sup> = e<sup>−2</sup> ≈ <b>{br(p*100,1)}%</b>. 27,1% é P(X = 1) = λe<sup>−λ</sup>, e 36,8% seria e<sup>−1</sup>.")

r = math.exp(-0.5)
num("MEC-S14", M, "Confiabilidade exponencial",
    "Um componente tem taxa de falhas constante de 0,001 falha/h. A probabilidade de ele operar 500 h sem falhar é, aproximadamente,",
    r * 100, [50.0, 39.3, 99.9, 36.8], d=1, fmt=pct, alvo=3,
    res=f"Taxa constante → distribuição exponencial: R(t) = e<sup>−λt</sup> = e<sup>−0,5</sup> ≈ <b>{br(r*100,1)}%</b>. 39,3% é a probabilidade de falhar (1 − R).")

num("MEC-S15", M, "MTBF",
    "Para um equipamento com taxa de falhas constante de 0,001 falha/h, o tempo médio entre falhas (MTBF), em horas, é",
    1000.0, [0.001, 500.0, 693.0, 100.0], d=0,
    res="Com taxa constante, MTBF = 1/λ = 1/0,001 = <b>1.000 h</b>. Atenção: a chance de durar até o MTBF é só e<sup>−1</sup> ≈ 37%.")

num("MEC-S16", M, "Disponibilidade",
    "Um compressor tem MTBF de 990 h e tempo médio de reparo (MTTR) de 10 h. A disponibilidade inerente é",
    99.0, [98.99, 1.0, 99.99, 90.0], d=2, alvo=3, fmt=lambda v: br(v, 2 if abs(v - round(v)) > 0.001 else 0) + "%",
    res="A = MTBF/(MTBF + MTTR) = 990/1.000 = <b>99%</b>. Calcular (990 − 10)/990 = 98,99% é usar a fórmula errada.")

p = 0.6 * 0.02 / (0.6 * 0.02 + 0.4 * 0.05)
num("MEC-S17", M, "Teorema de Bayes",
    "A máquina A produz 60% das peças, com 2% de defeitos; a máquina B produz 40%, com 5% de defeitos. Uma peça sorteada é defeituosa. A probabilidade de ter vindo da máquina A é",
    p * 100, [60.0, 1.2, 62.5, 28.6], d=1, fmt=pct,
    res=f"P(def) = 0,6 × 0,02 + 0,4 × 0,05 = 0,012 + 0,020 = 0,032. P(A|def) = 0,012/0,032 = <b>{br(p*100,1)}%</b>. Embora produza mais, A responde por menos da metade dos defeitos.")

num("MEC-S18", M, "Combinações",
    "De 10 peças, quantas amostras diferentes de 3 peças (sem importar a ordem) podem ser formadas?",
    120.0, [720.0, 30.0, 1000.0, 13.0], d=0,
    res="C(10, 3) = 10!/(3! × 7!) = (10 × 9 × 8)/6 = <b>120</b>. 720 é o arranjo (com ordem).")

con("MEC-S19", M, "Coeficiente de correlação",
    "Um coeficiente de correlação de Pearson r = −0,9 entre a velocidade de corte e a vida da ferramenta indica",
    "forte associação linear negativa: quando a velocidade aumenta, a vida tende a diminuir",
    ["associação fraca, pois o valor é negativo",
     "que a velocidade causa obrigatoriamente a redução da vida",
     "que não há relação entre as variáveis",
     "forte associação linear positiva"],
    res="|r| perto de 1 = associação linear <b>forte</b>; o sinal dá o sentido. Correlação não prova causa (nesse caso a física da usinagem confirma, mas a estatística sozinha não).")

num("MEC-S20", M, "Coeficiente de determinação",
    "Numa regressão linear simples, o coeficiente de correlação é r = 0,8. A fração da variação de y explicada pelo modelo é",
    64.0, [80.0, 89.4, 20.0, 36.0], d=0, fmt=lambda v: br(v, 1 if abs(v - round(v)) > 0.04 else 0) + "%",
    res="R² = r² = 0,8² = 0,64 → <b>64%</b> da variação de y é explicada pela reta. Os 36% restantes ficam no resíduo.")

num("MEC-S21", M, "Intervalo de confiança",
    "Uma amostra de 100 medidas tem média 50, e o desvio padrão populacional é conhecido, σ = 10. A semiamplitude do intervalo de 95% de confiança para a média é",
    1.96, [19.6, 0.196, 1.645, 3.92], d=2,
    res="E = z × σ/√n = 1,96 × 10/√100 = <b>1,96</b>. Intervalo: 48,04 a 51,96. Esquecer o √n dá 19,6.")

con("MEC-S22", M, "Tamanho da amostra",
    "Para reduzir à metade a semiamplitude de um intervalo de confiança da média (mesma confiança e mesmo σ), o tamanho da amostra deve ser",
    "multiplicado por 4",
    ["multiplicado por 2", "multiplicado por √2", "dividido por 2", "mantido, mudando só o nível de confiança"],
    res="E = zσ/√n. Para E cair à metade, √n tem de dobrar → <b>n × 4</b>. A precisão cresce devagar com a amostra.")

num("MEC-S23", M, "Capacidade do processo Cp",
    "Uma cota tem tolerância total (LSE − LIE) de 12 µm e o processo tem desvio padrão de 1,5 µm. O índice Cp é, aproximadamente,",
    12 / 9, [12 / 1.5, 12 / 3, 0.75, 2.0], d=2,
    res="Cp = (LSE − LIE)/(6σ) = 12/(6 × 1,5) = 12/9 ≈ <b>1,33</b>. Cp ≥ 1,33 costuma ser o mínimo aceitável na indústria.")

num("MEC-S24", M, "Capacidade do processo Cpk",
    "Um processo tem média 52 mm, desvio padrão 1 mm, LIE = 44 mm e LSE = 56 mm. O índice Cpk é, aproximadamente,",
    4 / 3, [2.0, 8 / 3, 4.0, 1.0], d=2,
    res="Cpk = mín[(LSE − μ)/3σ; (μ − LIE)/3σ] = mín(4/3; 8/3) ≈ <b>1,33</b>. O Cp seria 12/6 = 2,0: a diferença mostra que o processo está descentrado.")

con("MEC-S25", M, "Gráfico de controle",
    "Num gráfico de controle de Shewhart, os limites de controle são normalmente posicionados",
    "a ±3 desvios padrão da estatística em torno da linha média, calculados a partir do próprio processo",
    ["nos limites de especificação do projeto",
     "a ±1 desvio padrão, para detectar desvios mais rápido",
     "a ±6 desvios padrão",
     "no maior e no menor valor já medidos"],
    res="Limites de <b>controle</b> vêm do processo (±3σ); limites de <b>especificação</b> vêm do projeto. Confundir os dois é a pegadinha clássica. Um ponto fora dos limites sugere causa especial.")

con("MEC-S26", M, "Erro do tipo I",
    "Num teste de hipóteses, o erro do tipo I consiste em",
    "rejeitar a hipótese nula quando ela é verdadeira; sua probabilidade é o nível de significância α",
    ["aceitar a hipótese nula quando ela é falsa",
     "rejeitar a hipótese nula quando ela é falsa",
     "usar a amostra errada",
     "calcular o desvio padrão com n no lugar de n − 1"],
    res="Tipo I = <b>falso alarme</b> (rejeitar H₀ verdadeira), probabilidade α. Tipo II = deixar passar (não rejeitar H₀ falsa), probabilidade β. Poder do teste = 1 − β.")

num("MEC-S27", M, "Propriedades da variância",
    "Se uma variável X tem variância 9, a variância de Y = 2X + 5 é",
    36.0, [18.0, 23.0, 41.0, 6.0], d=0,
    res="Var(aX + b) = a² Var(X): somar constante não muda a dispersão. Var(Y) = 4 × 9 = <b>36</b>.")

p = (1 - 0.8 ** 3) * 100
num("MEC-S28", M, "Pelo menos um sucesso",
    "Cada tentativa de partida de um motor tem 20% de chance de sucesso, independentemente das outras. A probabilidade de pelo menos um sucesso em três tentativas é",
    p, [60.0, 0.8, 51.2, 38.4], d=1, fmt=pct,
    res=f"P(pelo menos um) = 1 − P(nenhum) = 1 − 0,8³ = 1 − 0,512 = <b>{br(p,1)}%</b>. Somar 20% três vezes (60%) só funcionaria com eventos excludentes.")

num("MEC-S29", M, "Limite para valores discrepantes",
    "Num conjunto de dados, Q1 = 20 e Q3 = 35. Pelo critério do boxplot, o limite superior acima do qual um valor é considerado discrepante (outlier) é",
    57.5, [50.0, 35.0, 42.5, 65.0], d=1,
    res="AIQ = Q3 − Q1 = 15. Limite superior = Q3 + 1,5 × AIQ = 35 + 22,5 = <b>57,5</b>. O inferior seria 20 − 22,5 = −2,5.")

con("MEC-S30", M, "Parâmetro de forma da Weibull",
    "Na distribuição de Weibull usada em confiabilidade, um parâmetro de forma β &gt; 1 indica",
    "taxa de falhas crescente com o tempo, típica de desgaste",
    ["taxa de falhas decrescente, típica de mortalidade infantil",
     "taxa de falhas constante, como na exponencial",
     "que o componente nunca falha",
     "falhas aleatórias sem relação com a idade"],
    res="β &lt; 1: taxa decrescente (falhas precoces, \"mortalidade infantil\"). β = 1: taxa constante (exponencial). <b>β &gt; 1</b>: taxa crescente (desgaste, fadiga). Juntas formam a curva da banheira.")
