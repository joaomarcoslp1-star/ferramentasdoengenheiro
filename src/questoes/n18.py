# -*- coding: utf-8 -*-
# Lote 18 (30/11/2026): Segurança e NRs, 30 questões (MEC-N01 a MEC-N30).
from nbase import num, con, br

M = "Segurança e NRs"

con("MEC-N01", M, "NR-35: quando é trabalho em altura",
    "Pela NR-35, considera-se trabalho em altura toda atividade executada",
    "acima de 2,00 m do nível inferior, onde haja risco de queda",
    ["acima de 1,50 m do piso, mesmo sem risco de queda",
     "acima de 3,00 m do nível inferior",
     "em qualquer altura, desde que o trabalhador use cinto",
     "somente em andaimes e plataformas elevatórias"],
    res="NR-35: atividade <b>acima de 2,00 m</b> do nível inferior, onde haja risco de queda. A capacitação inicial tem carga mínima de 8 horas, com treinamento periódico a cada dois anos.")

con("MEC-N02", M, "NR-10: faixas de tensão",
    "Pela NR-10, considera-se alta tensão a tensão superior a",
    "1.000 V em corrente alternada ou 1.500 V em corrente contínua, entre fases ou entre fase e terra",
    ["220 V em corrente alternada",
     "380 V em corrente alternada ou 600 V em contínua",
     "50 V em corrente alternada ou 120 V em contínua",
     "13.800 V em corrente alternada"],
    res="Extra-baixa: até 50 V CA ou 120 V CC. Baixa: acima disso até 1.000 V CA ou 1.500 V CC. <b>Alta: acima de 1.000 V CA ou 1.500 V CC</b>.")

con("MEC-N03", M, "NR-10: sequência de desenergização",
    "Pela NR-10, a sequência correta para considerar uma instalação desenergizada é",
    "seccionamento; impedimento de reenergização; constatação da ausência de tensão; aterramento temporário com equipotencialização; proteção dos elementos energizados na zona controlada; sinalização de impedimento de reenergização",
    ["constatação da ausência de tensão; seccionamento; aterramento; sinalização",
     "aterramento temporário; seccionamento; constatação da ausência de tensão; sinalização",
     "seccionamento; aterramento temporário; constatação da ausência de tensão; impedimento de reenergização",
     "sinalização; seccionamento; liberação imediata para o serviço"],
    res="A ordem importa: primeiro <b>seccionar</b> e <b>travar</b>, depois <b>testar</b> a ausência de tensão e só então <b>aterrar</b>. Aterrar antes de testar pode provocar curto-circuito com arco elétrico.")

con("MEC-N04", M, "NR-33: oxigênio",
    "Pela NR-33, a atmosfera de um espaço confinado é considerada deficiente de oxigênio quando a concentração é",
    "inferior a 19,5% em volume",
    ["inferior a 21% em volume",
     "inferior a 16% em volume",
     "superior a 23% em volume",
     "inferior a 10% em volume"],
    res="Faixa aceitável: <b>19,5% a 23%</b>. Abaixo de 19,5%: deficiente. Acima de 23%: enriquecida (risco de incêndio). A medição é feita antes e durante a entrada, com a Permissão de Entrada e Trabalho (PET).")

con("MEC-N05", M, "NR-33: funções",
    "Em espaço confinado, o vigia é o trabalhador que",
    "fica fora do espaço, acompanha os trabalhadores autorizados e aciona o resgate quando necessário, sem entrar",
    ["entra no espaço junto com a equipe para medir gases",
     "emite e assina a Permissão de Entrada e Trabalho",
     "realiza o resgate dentro do espaço",
     "é o único que pode executar o serviço"],
    res="O vigia permanece <b>fora</b>, controla entradas e saídas, mantém comunicação e aciona a equipe de resgate. Quem emite a PET é o <b>supervisor de entrada</b>.")

num("MEC-N06", M, "Ruído: tempo máximo de exposição",
    "Pelo Anexo 1 da NR-15, o tempo máximo diário de exposição a ruído contínuo de 90 dB(A), sem proteção, é de",
    4.0, [8.0, 2.0, 6.0, 1.0], d=0, fmt=lambda v: br(v, 0) + (" hora" if v == 1 else " horas"),
    res="Limite de tolerância: 85 dB(A) por 8 h. Na NR-15, cada aumento de 5 dB(A) reduz o tempo à metade: 90 dB(A) → <b>4 horas</b>; 95 → 2 h; 100 → 1 h.")

num("MEC-N07", M, "Dose de ruído",
    "Um trabalhador fica exposto 2 h a 90 dB(A) e 4 h a 85 dB(A) na jornada. Pelos tempos da NR-15 (90 dB(A): 4 h; 85 dB(A): 8 h), a dose diária é",
    100.0, [50.0, 75.0, 150.0, 25.0], d=0, fmt=lambda v: br(v, 0) + "%",
    res="D = C₁/T₁ + C₂/T₂ = 2/4 + 4/8 = 0,5 + 0,5 = 1,0 → <b>100%</b>. Dose acima de 1 (100%) ultrapassa o limite de tolerância.")

con("MEC-N08", M, "Adicional de periculosidade",
    "O adicional de periculosidade previsto na NR-16 e na CLT corresponde a",
    "30% sobre o salário-base do empregado, sem os acréscimos de gratificações, prêmios ou participação nos lucros",
    ["40% do salário mínimo",
     "20% do salário mínimo",
     "30% do salário mínimo",
     "10% sobre o salário-base"],
    res="Periculosidade (NR-16): <b>30% do salário-base</b>. Insalubridade (NR-15): 40%, 20% ou 10% (graus máximo, médio e mínimo), calculados sobre o salário mínimo. Os dois não se acumulam: o trabalhador opta por um.")

num("MEC-N09", M, "NR-13: grupo de potencial de risco",
    "Um vaso de pressão opera a 1,0 MPa com volume interno de 5 m³. Pela NR-13 (P em MPa e V em m³), o produto P·V e o grupo de potencial de risco são",
    5.0, [50.0, 0.2, 1.0, 100.0], d=1,
    fmt=lambda v: {5.0: "5; grupo 3", 50.0: "50; grupo 2", 0.2: "0,2; grupo 5", 1.0: "1; grupo 4", 100.0: "100; grupo 1"}.get(round(v, 1), br(v, 1)),
    res="P·V = 1,0 × 5 = 5. Grupos: 1 (≥ 100), 2 (30 a 100), <b>3 (2,5 a 30)</b>, 4 (1 a 2,5) e 5 (&lt; 1). Com a classe do fluido, o grupo define a categoria do vaso (I a V). Veja a <a href=\"/calculadoras/categoria-vaso-de-pressao-nr-13/\">calculadora de categoria NR-13</a>.", alvo=2)

con("MEC-N10", M, "NR-13: categorias de caldeiras",
    "Pela NR-13, uma caldeira é da categoria A quando",
    "a pressão de operação é igual ou superior a 1.960 kPa (19,98 kgf/cm²)",
    ["o volume interno é superior a 100 litros",
     "a pressão de operação é igual ou inferior a 588 kPa",
     "queima combustível líquido",
     "opera com vapor superaquecido, qualquer que seja a pressão"],
    res="Categoria <b>A</b>: P ≥ 1.960 kPa. Categoria C: P ≤ 588 kPa e volume interno ≤ 100 L. Categoria B: todas as demais.")

con("MEC-N11", M, "NR-13: válvula de segurança",
    "A válvula de segurança de um vaso de pressão deve ter pressão de abertura ajustada em valor",
    "igual ou inferior à PMTA (pressão máxima de trabalho admissível)",
    ["igual a 1,5 vez a PMTA",
     "igual à pressão de teste hidrostático",
     "superior à PMTA, para evitar aberturas indesejadas",
     "igual à pressão atmosférica"],
    res="A PMTA é o limite seguro do equipamento: a válvula precisa abrir <b>antes</b> de chegar lá (ajuste ≤ PMTA). A pressão de teste hidrostático é maior que a PMTA e não é referência de ajuste.")

con("MEC-N12", M, "PGR",
    "O Programa de Gerenciamento de Riscos (PGR), que substituiu o antigo PPRA no gerenciamento dos riscos ocupacionais, está previsto na",
    "NR-1",
    ["NR-9", "NR-7", "NR-5", "NR-15"],
    res="Desde 2022, a <b>NR-1</b> traz o Gerenciamento de Riscos Ocupacionais (GRO), documentado no PGR (inventário de riscos e plano de ação). A NR-9 passou a tratar da avaliação e do controle das exposições a agentes físicos, químicos e biológicos.")

con("MEC-N13", M, "Hierarquia das medidas de controle",
    "Na hierarquia das medidas de prevenção, a ordem de prioridade correta é",
    "eliminar o perigo ou substituir, depois medidas de proteção coletiva (engenharia), depois medidas administrativas e, por último, EPI",
    ["EPI, medidas administrativas, proteção coletiva, eliminação",
     "medidas administrativas, EPI, proteção coletiva, eliminação",
     "proteção coletiva, EPI, eliminação, medidas administrativas",
     "EPI e proteção coletiva com a mesma prioridade, antes da eliminação"],
    res="Primeiro tentar <b>eliminar</b> o risco na fonte; depois proteger o coletivo (enclausuramento, ventilação, guarda-corpo); depois organizar o trabalho; o <b>EPI</b> é a última barreira, porque depende do comportamento de cada pessoa.")

con("MEC-N14", M, "EPI e Certificado de Aprovação",
    "Pela NR-6, o Equipamento de Proteção Individual",
    "só pode ser comercializado e usado com Certificado de Aprovação (CA) e deve ser fornecido gratuitamente pelo empregador",
    ["pode ser cobrado do empregado em caso de primeira entrega",
     "dispensa CA se for importado",
     "substitui as medidas de proteção coletiva em qualquer situação",
     "é de uso facultativo quando o risco é baixo"],
    res="O empregador fornece <b>gratuitamente</b> o EPI adequado, com <b>CA</b>, e exige o uso; o empregado deve usar, guardar e conservar. O EPI é complementar às medidas coletivas.")

num("MEC-N15", M, "Taxa de frequência de acidentes",
    "Uma empresa registrou 6 acidentes com afastamento em 1.200.000 horas-homem trabalhadas. Pela NBR 14280, a taxa de frequência é",
    5.0, [0.5, 50.0, 7.2, 2.0], d=1,
    res="TF = N × 1.000.000/HHT = 6 × 1.000.000/1.200.000 = <b>5,0</b> acidentes por milhão de horas-homem.")

num("MEC-N16", M, "Taxa de gravidade",
    "No mesmo período (1.200.000 horas-homem), os acidentes somaram 300 dias perdidos, sem dias debitados. A taxa de gravidade, pela NBR 14280, é",
    250.0, [25.0, 360.0, 2500.0, 0.25], d=0,
    res="TG = (dias perdidos + dias debitados) × 1.000.000/HHT = 300 × 1.000.000/1.200.000 = <b>250</b>.")

con("MEC-N17", M, "Classes de incêndio",
    "Um incêndio em painel elétrico energizado é de classe",
    "C, e não deve ser combatido com água ou espuma enquanto houver energia",
    ["A, combatido preferencialmente com água",
     "B, combatido com espuma",
     "D, combatido com pó especial para metais",
     "K, combatido com agente úmido"],
    res="A: sólidos comuns (água). B: líquidos inflamáveis (espuma, pó, CO₂). <b>C: equipamentos energizados</b> (CO₂, pó; nunca água). D: metais pirofóricos (pó especial). K: óleos e gorduras de cozinha. Desligada a energia, o fogo passa a ser tratado pela classe do material que queima.")

con("MEC-N18", M, "NR-20: líquido inflamável",
    "Pela NR-20, líquido inflamável é aquele que possui ponto de fulgor",
    "menor ou igual a 60 °C",
    ["maior que 93 °C",
     "entre 60 °C e 93 °C",
     "menor ou igual a 37,8 °C apenas",
     "igual à temperatura ambiente"],
    res="NR-20: inflamável = ponto de fulgor <b>≤ 60 °C</b>; combustível = acima de 60 °C e até 93 °C. Gasolina e etanol são inflamáveis; o óleo diesel comum é combustível.")

num("MEC-N19", M, "Calor: IBUTG",
    "Num ambiente interno, sem carga solar direta, foram medidas temperatura de bulbo úmido natural de 25 °C e temperatura de globo de 35 °C. O IBUTG, em °C, é",
    28.0, [30.0, 32.0, 25.0, 35.0], d=1,
    res="Sem carga solar: IBUTG = 0,7 t<sub>bn</sub> + 0,3 t<sub>g</sub> = 0,7 × 25 + 0,3 × 35 = 17,5 + 10,5 = <b>28,0 °C</b>. Com carga solar: 0,7 t<sub>bn</sub> + 0,1 t<sub>bs</sub> + 0,2 t<sub>g</sub>.")

con("MEC-N20", M, "CIPA",
    "Pela NR-5, o mandato dos membros eleitos da CIPA é de",
    "um ano, permitida uma reeleição",
    ["dois anos, sem reeleição",
     "um ano, sem reeleição",
     "três anos, com reeleições ilimitadas",
     "seis meses, permitida uma reeleição"],
    res="Mandato de <b>1 ano</b>, com <b>uma</b> reeleição permitida. Os representantes eleitos dos empregados têm estabilidade desde o registro da candidatura até um ano após o fim do mandato.")

con("MEC-N21", M, "Comunicação de acidente",
    "A Comunicação de Acidente de Trabalho (CAT) deve ser emitida pela empresa",
    "até o primeiro dia útil seguinte ao da ocorrência e, em caso de morte, imediatamente",
    ["em até 30 dias, em qualquer caso",
     "apenas se houver afastamento superior a 15 dias",
     "somente em caso de morte",
     "apenas quando o empregado solicitar"],
    res="Lei 8.213/91: CAT até o <b>primeiro dia útil seguinte</b>; morte: <b>de imediato</b>. Vale mesmo para acidentes sem afastamento.")

con("MEC-N22", M, "NR-12: parada de emergência",
    "Pela NR-12, os dispositivos de parada de emergência de máquinas",
    "devem ser facilmente acessíveis, ter prioridade sobre os demais comandos e exigir rearme manual, sem que o rearme, por si só, reinicie a máquina",
    ["podem ser usados como dispositivo normal de partida",
     "dispensam as proteções fixas e móveis",
     "devem reiniciar a máquina automaticamente ao serem soltos",
     "podem ficar dentro da zona de perigo"],
    res="A parada de emergência é medida <b>complementar</b>, não substitui proteções. Após o acionamento, a máquina só volta a operar com rearme e novo comando de partida.")

con("MEC-N23", M, "Proteções de máquinas",
    "Uma proteção móvel de máquina, que pode ser aberta para acesso à zona de perigo, deve",
    "ser associada a dispositivo de intertravamento, que impede o funcionamento com a proteção aberta",
    ["ser removida durante a operação normal",
     "dispensar qualquer dispositivo de segurança",
     "ser fixada apenas com fita adesiva",
     "permitir a operação com a proteção aberta em velocidade reduzida, sem outras medidas"],
    res="Proteção <b>fixa</b>: só sai com ferramenta. Proteção <b>móvel</b>: precisa de <b>intertravamento</b> (chave de segurança monitorada) para a máquina não funcionar aberta.")

con("MEC-N24", M, "Mapa de riscos",
    "Na convenção usual do mapa de riscos, o círculo vermelho representa riscos",
    "químicos",
    ["físicos", "biológicos", "ergonômicos", "de acidentes"],
    res="Convenção de cores: verde (físicos), <b>vermelho (químicos)</b>, marrom (biológicos), amarelo (ergonômicos) e azul (acidentes). O tamanho do círculo indica a gravidade.")

con("MEC-N25", M, "NR-17: avaliação ergonômica",
    "Pela NR-17, após a revisão de 2021, a organização deve",
    "realizar a avaliação ergonômica preliminar (AEP) das situações de trabalho e, quando necessário, a análise ergonômica do trabalho (AET)",
    ["realizar AET obrigatoriamente em todos os postos, sem avaliação preliminar",
     "limitar a carga manual a 60 kg para qualquer trabalhador",
     "dispensar a avaliação em empresas com menos de 100 empregados, em qualquer caso",
     "substituir a avaliação ergonômica pelo uso de EPI"],
    res="A <b>AEP</b> identifica os perigos ergonômicos de forma simplificada, integrada ao PGR. A <b>AET</b>, mais aprofundada, é exigida em situações específicas (por exemplo, quando a AEP não basta ou há indicação do PCMSO).")

con("MEC-N26", M, "NR-7: exame de retorno",
    "Pela NR-7, o exame de retorno ao trabalho deve ser feito antes de o empregado reassumir suas funções quando ele esteve afastado por",
    "período igual ou superior a 30 dias, por doença ou acidente, ocupacional ou não",
    ["qualquer período, mesmo de um dia",
     "período superior a 15 dias, apenas por acidente de trabalho",
     "período superior a 90 dias",
     "férias de 30 dias"],
    res="Retorno ao trabalho: afastamento <b>≥ 30 dias</b> por doença ou acidente. Os demais exames do PCMSO são admissional, periódico, de mudança de risco ocupacional e demissional.")

con("MEC-N27", M, "Permissão de trabalho a quente",
    "Antes de liberar um serviço de solda (trabalho a quente) em área de processo com inflamáveis, é essencial",
    "avaliar a atmosfera com explosímetro, isolar e limpar a área, emitir a permissão de trabalho e manter prevenção e combate a incêndio disponíveis",
    ["apenas usar luvas e máscara de solda",
     "liberar o serviço se não houver chama visível",
     "dispensar a medição se o soldador for experiente",
     "medir somente a temperatura ambiente"],
    res="O explosímetro mede a concentração de inflamáveis em <b>% do limite inferior de explosividade (LIE)</b>. A permissão de trabalho formaliza a análise de riscos, as medidas e os responsáveis.")

con("MEC-N28", M, "SESMT",
    "O dimensionamento do SESMT (NR-4) é feito em função",
    "do grau de risco da atividade principal e do número de empregados do estabelecimento",
    ["apenas do faturamento da empresa",
     "apenas do número de acidentes do ano anterior",
     "do número de máquinas",
     "da quantidade de membros da CIPA"],
    res="O <b>grau de risco</b> (1 a 4, pela CNAE) e o <b>número de empregados</b> definem quantos técnicos, engenheiros de segurança, médicos e enfermeiros do trabalho o SESMT precisa ter.")

con("MEC-N29", M, "NR-10: capacitação",
    "Pela NR-10, os trabalhadores autorizados a intervir em instalações elétricas devem receber treinamento básico com carga horária mínima de",
    "40 horas, com reciclagem bienal (e sempre que houver troca de função, retorno de afastamento acima de três meses ou mudança significativa nas instalações)",
    ["8 horas, sem reciclagem",
     "16 horas, com reciclagem anual",
     "80 horas, com reciclagem a cada cinco anos",
     "4 horas, com reciclagem mensal"],
    res="Curso básico NR-10: <b>40 h</b>. Quem trabalha no Sistema Elétrico de Potência (SEP) ou perto dele faz também o complementar (40 h). Reciclagem: <b>a cada dois anos</b>, ou antes nas situações listadas.")

con("MEC-N30", M, "Limite de ruído sem proteção",
    "Pelo Anexo 1 da NR-15, não é permitida exposição a níveis de ruído contínuo ou intermitente acima de",
    "115 dB(A) para indivíduos que não estejam adequadamente protegidos",
    ["85 dB(A), em qualquer situação",
     "100 dB(A), mesmo com proteção auditiva",
     "120 dB(A), apenas para ruído de impacto",
     "90 dB(A) para jornadas acima de 4 horas"],
    res="O quadro do Anexo 1 vai de 85 dB(A) (8 h) a 115 dB(A) (7 minutos). <b>Acima de 115 dB(A)</b>, a exposição de pessoas sem proteção adequada não é permitida e a condição é de risco grave e iminente.")
