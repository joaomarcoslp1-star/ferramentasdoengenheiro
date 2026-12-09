# -*- coding: utf-8 -*-
"""Página /resolucao-transpetro-2026-engenharia-mecanica/ (08/12/2026): resolução comentada das 50 específicas
da prova 53 (Ênfase 25: Engenharia Mecânica) da Transpetro 2026, Cesgranrio. Enunciados resumidos com palavras nossas."""

PATH = "/resolucao-transpetro-2026-engenharia-mecanica/"
CESG = "https://concursos.cesgranrio.org.br/portal/avaliacoes/22"

# (nº, assunto, resumo do enunciado, gabarito, resolução, nota opcional)
Q = [
 (21, "Mecânica dos Fluidos", "Tubo em U aberto nos dois lados: o fluido 1 fica h2 acima da interface e o fluido 2 ocupa uma coluna de h1 + h2. Pede ρ1/ρ2.", "C",
  "No nível da interface (B), as pressões dos dois ramos são iguais: ρ1·g·h2 = ρ2·g·(h1 + h2). Logo ρ1/ρ2 = (h1 + h2)/h2."),
 (22, "Mecânica dos Fluidos", "Ar a 67 °C com temperatura de estagnação de 680 K, k = 1,4. Pede o número de Mach.", "C",
  "T = 340 K, então T0/T = 2 = 1 + 0,2·M². M² = 5 e M ≈ 2,24. Mach é adimensional, por isso as alternativas em m/s já estão erradas."),
 (23, "Motores de Combustão", "Motor de 6 cilindros, 2,4 L de cilindrada e razão de compressão 8. Pede o volume morto em cm³.", "E",
  "Cada cilindro desloca 400 cm³. r = (Vd + Vc)/Vc → Vc = Vd/(r − 1) = 400/7 ≈ 57 cm³. Usar a cilindrada total daria 343 cm³, que não está nas opções."),
 (24, "Ciclos de Potência", "Brayton ideal com compressor de 300 K para 600 K e saída da turbina a 850 K. Pede a temperatura de entrada da turbina.", "A",
  "Com a mesma razão de pressões, T2/T1 = T3/T4: 600/300 = T3/850, então T3 = 1.700 K."),
 (25, "Mecânica dos Fluidos", "Duto de seção triangular equilátera de lado L, cheio. Pede o diâmetro hidráulico.", "C",
  "Dh = 4A/P = 4·(√3/4·L²)/(3L) = √3·L/3."),
 (26, "Instrumentação", "Para que serve o tubo de Bourdon numa tubulação.", "D",
  "O tubo de Bourdon é o manômetro clássico: mede a pressão manométrica (relativa à atmosfera) do fluido."),
 (27, "Estatística e medição", "V = R·I com R = 25 Ω ± 6% e I = 10 A ± 8%, erros independentes e aleatórios.", "D",
  "V = 250 V. Para produto com erros independentes, as incertezas relativas somam em quadratura: √(6² + 8²) = 10%. Somar direto (14%) é a pegadinha."),
 (28, "Ciclos de Potência", "Efeito de baixar a pressão do condensador num ciclo Rankine.", "B",
  "Baixar a pressão do condensador baixa a temperatura de saturação ali e aumenta a área do ciclo no diagrama T-s, ou seja, aumenta o trabalho líquido."),
 (29, "Ciclos de Potência", "Qual diagrama T-s mostra corretamente compressão e expansão reais (1-2′ e 3-4′) comparadas às ideais.", "B",
  "Nos processos reais adiabáticos a entropia aumenta: o ponto 2′ fica à direita e acima de 2, e 4′ à direita e acima de 4. Só a figura B mostra os dois deslocamentos assim."),
 (30, "Termodinâmica", "Compressão em dois estágios com resfriamento intermediário de volta à temperatura inicial. Pressão intermediária de trabalho mínimo.", "B",
  "O trabalho total é mínimo quando os dois estágios têm a mesma razão de pressões: Ps = √(P1·P2), a média geométrica."),
 (31, "Mecânica dos Fluidos", "Tubo de 0,4 m e 30 m com f = 0,0225, água a 0,8 m/s. Pede a potência perdida (ΔP × vazão).", "E",
  "ΔP = f·(L/D)·ρV²/2 = 0,0225·75·320 = 540 Pa. Q = π·0,2²·0,8 = 0,1005 m³/s. Potência = 540·0,1005 ≈ 54 W."),
 (32, "Motores de Combustão", "Rendimento térmico do ciclo Dual (calor a volume constante em 2-3 e a pressão constante em 3-4).", "E",
  "Qentra = cv(T3 − T2) + cp(T4 − T3) e Qsai = cv(T5 − T1). Dividindo por cv: η = 1 − (T5 − T1)/[(T3 − T2) + k(T4 − T3)]."),
 (33, "Termodinâmica", "Três curvas de compressão saindo do mesmo estado: identificar isotérmica, politrópica e adiabática.", "B",
  "Para chegar à mesma pressão, a isotérmica termina com o menor volume (curva 1), a adiabática com o maior (curva 3) e a politrópica fica no meio (curva 2)."),
 (34, "Mecânica dos Fluidos", "Grupo adimensional formado com μ, ρ, V e D.", "A",
  "É o número de Reynolds, ρVD/μ."),
 (35, "Mecânica dos Fluidos", "Velocidade de saída de um tubo liso ligado a um reservatório grande aberto, sem atrito.", "B",
  "Bernoulli da superfície livre (V ≈ 0) até a saída, ambos à pressão atmosférica: V2 = √(2g(z1 − z2)), a equação de Torricelli."),
 (36, "Mecânica dos Fluidos", "Quando um escoamento pode ser tratado como incompressível.", "D",
  "A regra prática é Mach menor que cerca de 0,3: a variação de massa específica fica abaixo de ~5%."),
 (37, "Termodinâmica", "Variação de entropia de um gás perfeito num processo isobárico.", "C",
  "Com P constante, ΔS = m·cp·ln(T2/T1)."),
 (38, "Motores de Combustão", "Otto ideal, k = 1,5, ar a 27 °C, razão de compressão 9. Pede a temperatura ao fim da compressão.", "C",
  "T2 = T1·r^(k−1) = 300·9^0,5 = 900 K."),
 (39, "Ciclos de Potência", "Bomba de um Rankine entre 10 kPa e 2 MPa, líquido saturado com v = 0,001 m³/kg e h1 = 192 kJ/kg. Pede h na saída.", "E",
  "wb = v·ΔP = 0,001·(2.000 − 10) = 1,99 kJ/kg. h2 = 192 + 1,99 ≈ 194 kJ/kg."),
 (40, "Mecânica dos Fluidos", "Do que depende o fator de atrito no regime turbulento totalmente rugoso.", "B",
  "No trecho plano do diagrama de Moody, f não depende mais de Reynolds, só da rugosidade relativa ε/D."),
 (41, "Motores de Combustão", "Otto ideal com k = 1,5, razão de compressão 9 e 1.500 kJ/kg de calor fornecido. Pede o trabalho líquido.", "C",
  "η = 1 − 1/r^(k−1) = 1 − 1/3 = 2/3. W = 2/3·1.500 = 1.000 kJ/kg."),
 (42, "Termodinâmica", "Dois ciclos de potência, com o A produzindo mais trabalho que o B. Qual afirmação é sempre possível.", "A",
  "Nada obriga o ciclo B a ser mais eficiente: ele pode receber mais calor da fonte quente que o A e ainda assim produzir menos trabalho."),
 (43, "Resistência dos Materiais", "Diagrama de momento de viga biapoiada com um pico positivo em C e um pico negativo em D.", "C",
  "Bico (mudança de inclinação) no diagrama de momento indica carga concentrada. Picos de sinais contrários indicam cargas em sentidos opostos."),
 (44, "Resistência dos Materiais", "Seção retangular a × b (a > b) e σ = My/I. Pede a orientação e a fibra de tensão máxima positiva.", "A",
  "σmáx = 6M/(base·altura²): a tensão é máxima com a altura menor, ou seja, base a e altura b. Pelo sentido de M na figura, a tração fica em y = −b/2."),
 (45, "Resistência dos Materiais", "Extensômetros a 45° e 135° do eixo num eixo sob torção pura.", "D",
  "Em torção pura, as direções a ±45° do eixo são as direções principais: ali só há tensões normais (σ1 = τ e σ2 = −τ), sem cisalhamento."),
 (46, "Elementos de Máquinas", "Eixo com engrenagens em C e D e mancais em A e B: onde há flexão e torção ao mesmo tempo.", "E",
  "O torque só existe entre as engrenagens C e D. A flexão existe ao longo do eixo carregado, então a combinação aparece apenas no trecho entre C e D."),
 (47, "Elementos de Máquinas", "Redutor ideal com ns = nE/25 e torque T na saída. Pede o torque do motor.", "B",
  "Sem perdas, a potência se conserva: Tm·nE = T·ns, então Tm = T/25."),
 (48, "Dinâmica", "Biela-manivela com a manivela a 90° da linha do pistão, velocidade angular constante. Situação da biela nesse instante.", "C",
  "Com a manivela perpendicular à linha de centros, o pino A e o pistão B têm a mesma velocidade horizontal: a biela está em translação instantânea, com ω = 0."),
 (49, "Vibrações", "Como aumentar a frequência natural em 20%.", "C",
  "ωn = √(k/m). Para 1,2·ωn é preciso multiplicar k por 1,2² = 1,44 (+44%). Diminuir a massa em 44% daria +34%, não +20%."),
 (50, "Dinâmica", "Carro de 1.200 kg em curva de raio 20 m a 36 km/h. Força resultante nos pneus.", "A",
  "v = 10 m/s. F = m·v²/R = 1.200·100/20 = 6.000 N, apontando para o centro da curva."),
 (51, "Vibrações", "Modelo de meio-veículo com 4 inércias, 4 rigidezes e 4 amortecedores: a que corresponde cada frequência natural.", "E",
  "Cada frequência natural é a de um modo de vibração, e num sistema acoplado todos os graus de liberdade participam de cada modo. Por isso o gabarito é E, \"todos os graus de liberdade\".",
  "Ponto que pode gerar dúvida: muitos candidatos marcam D (um grau de liberdade por frequência), porque o número de frequências é igual ao número de graus de liberdade. O enunciado pergunta a que cada frequência corresponde, e o modo envolve todos. Achamos o gabarito defensável; um recurso tem pouca chance."),
 (52, "Máquinas de Fluxo", "Bomba para fluido muito viscoso, vazão quase constante com pressão variável e pressões altas.", "D",
  "A bomba de deslocamento positivo desloca um volume fixo por ciclo: a vazão quase não depende da pressão e ela lida bem com fluidos viscosos. Exige válvula de alívio, porque não pode operar com a descarga fechada."),
 (53, "Termodinâmica", "Turbina a vapor: 10 kg/s, h de 3.000 para 2.500 kJ/kg, V de 50 para 150 m/s e perda de calor de 1.000 kW.", "A",
  "W = ṁ[(h1 − h2) + (V1² − V2²)/2] − Q = 10·[500 − 10] − 1.000 = 3.900 kW. Esquecer a energia cinética dá 4.000; esquecer o calor, 4.900."),
 (54, "Termodinâmica", "Dois compressores com a mesma elevação de entalpia, um adiabático e outro resfriado. Por que o resfriado pede mais potência.", "A",
  "Pela 1ª lei, W = ṁ·Δh + Q rejeitado. Se o Δh entre entrada e saída é o mesmo, o calor tirado do gás precisa ser reposto pelo eixo."),
 (55, "Máquinas de Fluxo", "Efeito de ar ambiente mais quente na entrada de uma turbina a gás.", "C",
  "O ar quente é menos denso: entra menos massa pela mesma vazão volumétrica e cada kg pede mais trabalho de compressão para a mesma razão de pressões. A potência líquida cai."),
 (56, "Máquinas de Fluxo", "Bomba com fluido de 800 kg/m³, 0,05 m³/s, altura de 50 m e rendimento de 80%. Pede a potência de eixo.", "B",
  "P = ρ·g·Q·H/η = 800·10·0,05·50/0,8 = 25.000 W = 25 kW."),
 (57, "Materiais e Tratamentos Térmicos", "Sequência de tratamento para ajustar a dureza final de um aço 4340.", "E",
  "Austenitizar, temperar em óleo e revenir. A temperatura de revenimento é o que ajusta a dureza final (50, 40 ou 30 HRC)."),
 (58, "Materiais e Tratamentos Térmicos", "Aço com 1% C resfriado lentamente (diagrama com eutetoide a 0,75% e cementita a 6,7%). Frações de perlita e cementita.", "B",
  "Regra da alavanca entre a perlita (0,75%) e a cementita (6,7%): perlita = (6,7 − 1)/(6,7 − 0,75) = 95,8%; cementita proeutetoide = 4,2%."),
 (59, "Materiais e Tratamentos Térmicos", "Duralumínio (Al + ~3% Cu): solubilização a 530 °C, resfriamento rápido e manutenção a 300 °C.", "C",
  "É o endurecimento por precipitação: a solubilização dissolve os precipitados e o envelhecimento a 300 °C faz precipitar uma segunda fase fina e dispersa."),
 (60, "Materiais e Tratamentos Térmicos", "O que significa a designação ABNT 1025.", "A",
  "10xx é aço ao carbono comum; os dois últimos dígitos dão o carbono em centésimos de %: 0,25% C."),
 (61, "Seleção de materiais", "Barra de menor massa com deformação elástica máxima δ em tração: que propriedades olhar.", "C",
  "Massa depende da densidade, a deformação δ = FL/(EA) depende do módulo de Young e, para continuar no regime elástico, é preciso respeitar o limite de escoamento."),
 (62, "Corrosão", "Tabela de potenciais de redução: qual metal faz proteção anódica (sacrificial) do ferro.", "E",
  "O ânodo de sacrifício precisa ter potencial menor que o do ferro (−0,44 V). Só o zinco (−0,76 V) atende."),
 (63, "Fabricação e Soldagem", "Qual fator NÃO causa fissuração a quente na solda.", "D",
  "Umidade e contaminação trazem hidrogênio, que causa fissuração a frio. Aporte alto, velocidade alta, tensões de contração e impurezas (S, P) favorecem a fissuração a quente."),
 (64, "Fabricação e Soldagem", "Tipo de revestimento de eletrodo com as melhores propriedades mecânicas.", "B",
  "O revestimento básico (baixo hidrogênio) dá a solda mais tenaz e resistente."),
 (65, "Fabricação e Soldagem", "Condições para o oxicorte funcionar.", "B",
  "Os óxidos formados precisam fundir a uma temperatura menor que a do metal e que a alcançada no corte, para escorrer e deixar o jato agir. Além disso, a temperatura de ignição tem de ser menor que a de fusão do metal."),
 (66, "Fabricação e Soldagem", "Tratamentos que, junto com o pré-aquecimento, reduzem as tensões internas da solda.", "E",
  "Alívio de tensões e recozimento."),
 (67, "Fabricação e Soldagem", "Vantagem do TIG sobre o MIG/MAG.", "E",
  "O TIG é versátil quanto às ligas soldáveis e às espessuras, a partir de chapas bem finas (cerca de 0,3 mm). Em penetração e velocidade quem ganha é o MIG/MAG."),
 (68, "Eletrotécnica", "Condutor L = 0,3âx + 0,4âz m com 20 A num campo B = 0,5âz T. Pede o módulo da força.", "D",
  "F = I·L × B. A componente em z de L é paralela a B e não dá força. Sobra 20·0,3·0,5 = 3 N."),
 (69, "Segurança e NRs", "Operadores expostos a 97 dB(A) em 8 h: conduta da empresa pela NR-6.", "C",
  "A empresa fornece o EPI de graça, adequado e com CA válido, treina o trabalhador e garante atenuação suficiente: de 97 para o limite de 85 dB(A), pelo menos 12 dB."),
 (70, "Segurança e NRs", "Limite de extrabaixa tensão em corrente contínua nos circuitos de comando, pela NR-12.", "C",
  "A NR-12 admite extrabaixa tensão de até 25 V em CA ou até 60 V em CC nos comandos."),
]
GAB = "CCEACDDBBBEEBABDCCEBCACADEBCCAEDAACBEBCACEDBBEEDCC"  # 21..70, conferido contra o PDF da Cesgranrio


def build(B):
    assert len(Q) == 50 and "".join(q[3] for q in Q) == GAB
    css = """<style>
.qr{border:1px solid #dde3ea;border-left:6px solid #0f2742;border-radius:10px;padding:12px 16px;margin:14px 0;background:#fff}
.qr h3{margin:0 0 4px;font-size:1.05rem}.qr .m{font-size:.8rem;color:#5a6575;font-weight:700;text-transform:uppercase;letter-spacing:.02em}
.qr .g{display:inline-block;background:#0f2742;color:#fff;border-radius:8px;padding:1px 10px;font-weight:800;margin-left:6px}
.qr .en{color:#333;margin:6px 0}.qr .rs{margin:6px 0 2px}.qr .nt{background:#fff7ec;border:1px solid #f3c58f;border-radius:10px;padding:8px 12px;margin-top:8px;font-size:.93rem}
table.gb{border-collapse:collapse;margin:10px 0}table.gb td{border:1px solid #dde3ea;padding:4px 8px;text-align:center;font-size:.92rem}table.gb td b{color:#0f2742}
.box{background:#eef4ff;border:1px solid #b9cdf5;border-radius:14px;padding:14px 18px;margin:14px 0}
</style>"""
    rows = []
    for i in range(0, 50, 10):
        rows.append("<tr>" + "".join(f"<td>{Q[j][0]}<br><b>{Q[j][3]}</b></td>" for j in range(i, i + 10)) + "</tr>")
    cards = []
    for q in Q:
        n, mat, en, g, res = q[:5]
        nt = f'<div class="nt"><b>Recurso?</b> {q[5]}</div>' if len(q) > 5 else ""
        cards.append(f'<div class="qr" id="q{n}"><div class="m">{mat}</div><h3>Questão {n} <span class="g">{g}</span></h3>'
                     f'<p class="en"><b>O que pede:</b> {en}</p><p class="rs"><b>Resolução:</b> {res}</p>{nt}</div>')
    body = f"""{css}<div class="wrap"><nav class="crumb"><a href="/">Início</a> › <a href="/simulados/">Simulados</a></nav>
<h1>Resolução comentada Transpetro 2026: Engenharia Mecânica</h1>
<p>Prova 53, Ênfase 25: Engenharia Mecânica, aplicada pela Cesgranrio em <b>06/12/2026</b>. Estas são as 50 questões de Conhecimentos Específicos (21 a 70), com o gabarito preliminar oficial e a resolução de cada uma. Os enunciados estão resumidos com as nossas palavras. O caderno completo e o gabarito oficial estão na <a href="{CESG}" rel="nofollow">página do processo na Cesgranrio</a> (é preciso entrar com o login da Área do Candidato).</p>
<div class="box"><b>Resumo:</b> refizemos as 50 questões, com as contas conferidas, e <b>o nosso resultado bateu com o gabarito preliminar em todas</b>. A questão 51 (frequências naturais do meio-veículo) é a que mais pode gerar dúvida; explicamos abaixo por que achamos o gabarito defensável. O prazo de recurso termina em <b>08/12/2026</b>, só pelo site da Cesgranrio.</div>
{B.banner_cnp("Quer treinar as pegadinhas que apareceram nesta prova?", "Caderno Cai na Prova: 100 questões inéditas de Engenharia Mecânica no estilo Cesgranrio, com resolução comentada. R$ 37, garantia de 7 dias.")}
<h2>Gabarito preliminar (questões 21 a 70)</h2>
<table class="gb">{"".join(rows)}</table>
<h2>Questão por questão</h2>
{"".join(cards)}
<h2>Para continuar treinando</h2>
{B.banner_cnp("100 questões inéditas, resolvidas, no estilo desta prova", "O caderno Cai na Prova cobre as 9 matérias que mais caem, com a pegadinha de cada questão explicada.")}
<p>As matérias que mais apareceram foram Mecânica dos Fluidos, Termodinâmica e Ciclos, Motores, Materiais e Soldagem. Treine com as <a href="/simulados/">questões por matéria</a>, todas com resolução, ou faça o <a href="/simulados/engenharia-mecanica-petrobras/">simulado completo de Engenharia Mecânica</a>. As questões do site são inéditas e não têm vínculo com a Cesgranrio ou a Transpetro.</p></div>"""
    title = "Resolução comentada Transpetro 2026 Engenharia Mecânica (gabarito e recursos)"
    desc = "Gabarito e resolução comentada das 50 questões específicas da prova de Engenharia Mecânica da Transpetro 2026 (Cesgranrio, 06/12/2026), com as contas e os pontos de recurso."
    B.write(PATH, B.layout(path=PATH, title=title, desc=desc, body=body, active="/simulados/"))
    return [(PATH, B.TODAY)]
