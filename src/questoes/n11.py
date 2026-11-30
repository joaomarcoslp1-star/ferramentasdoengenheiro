# -*- coding: utf-8 -*-
# Lote 11 (01/12/2026): +30 questões de Mecânica dos Fluidos (MEC-F71 a MEC-F100), dia de Fluidos do calendário.
import math
from nbase import num, con, br

F = "Mecânica dos Fluidos"
g = 10.0

# 1 Venturi: velocidade na garganta
num("MEC-F71", F, "Venturi: velocidade na garganta",
    "Num tubo de Venturi horizontal, a água entra a 1,5 m/s numa seção de 80 cm² e passa por uma garganta de 20 cm². A velocidade na garganta, em m/s, é",
    6.0, [0.375, 3.0, 24.0, 1.5], d=1,
    res="Pela continuidade, A₁V₁ = A₂V₂ → V₂ = V₁ × A₁/A₂ = 1,5 × 80/20 = <b>6,0 m/s</b>. A área caiu 4 vezes, então a velocidade sobe 4 vezes (e não 16: a velocidade é inversamente proporcional à área, não ao quadrado dela).")

# 2 Venturi: diferença de pressão
dp = 1000 / 2 * (4 ** 2 - 2 ** 2) / 1000
num("MEC-F72", F, "Venturi: diferença de pressão",
    "Água (ρ = 1.000 kg/m³) escoa num Venturi horizontal. Na entrada, V₁ = 2 m/s; a garganta tem metade da área da entrada. Desprezando perdas, a diferença de pressão p₁ − p₂, em kPa, é",
    dp, [2.0, 4.0, 8.0, 12.0], d=1,
    res=f"Continuidade: V₂ = 2 × V₁ = 4 m/s. Bernoulli (mesma altura): p₁ − p₂ = ρ(V₂² − V₁²)/2 = 1.000 × (16 − 4)/2 = 6.000 Pa = <b>{br(dp,1)} kPa</b>. É essa diferença que o Venturi mede para calcular a vazão.")

# 3 Manômetro em U simples
p3 = 13600 * g * 0.15 / 1000
num("MEC-F73", F, "Manômetro em U com mercúrio",
    "Um manômetro em U com mercúrio (ρ = 13.600 kg/m³) tem um ramo ligado a um tanque de gás e o outro aberto para a atmosfera. O mercúrio fica 15 cm mais alto no ramo aberto. Desprezando o peso do gás, a pressão manométrica no tanque, em kPa, é (g = 10 m/s²)",
    p3, [2.04, 13.6, 15.0, 204.0], d=1,
    res=f"Pontos na mesma altura, no mesmo fluido parado, têm a mesma pressão. Assim, p<sub>tanque</sub> = ρ g h = 13.600 × 10 × 0,15 = 20.400 Pa ≈ <b>{br(p3,1)} kPa</b> (manométrica). Erro comum: usar h em cm sem converter para metro.")

# 4 Manômetro diferencial água-mercúrio
p4 = (13600 - 1000) * g * 0.10 / 1000
num("MEC-F74", F, "Manômetro diferencial água-mercúrio",
    "Um manômetro diferencial de mercúrio (13.600 kg/m³) liga dois pontos de uma tubulação horizontal de água. O desnível do mercúrio é de 10 cm. A diferença de pressão entre os pontos, em kPa, é (g = 10 m/s²)",
    p4, [13.6, 1.26, 14.6, 1.36], d=1, alvo=2,
    res=f"Com água acima do mercúrio nos dois ramos, a coluna de água do desnível desconta: Δp = (ρ<sub>Hg</sub> − ρ<sub>água</sub>) g h = 12.600 × 10 × 0,10 = <b>{br(p4,1)} kPa</b>. Quem esquece a água marca 13,6 kPa.")

con("MEC-F75", F, "Navier-Stokes: termo convectivo",
    "Na equação de Navier-Stokes, ρ(∂V/∂t + V·∇V) = −∇p + μ∇²V + ρg, o termo V·∇V representa",
    "a aceleração convectiva, que existe porque a partícula se desloca para regiões de velocidade diferente, mesmo em regime permanente",
    ["a força de pressão por unidade de volume",
     "a força viscosa entre camadas do fluido",
     "a aceleração local, que só existe em regime transiente",
     "a força peso por unidade de volume"],
    res="O lado esquerdo é massa × aceleração. <b>∂V/∂t</b> é a aceleração local (muda no tempo num ponto fixo) e <b>V·∇V</b> é a aceleração convectiva (a partícula é levada para onde a velocidade é outra, como num bocal convergente em regime permanente). O lado direito traz as forças: pressão (−∇p), viscosas (μ∇²V) e peso (ρg).")

con("MEC-F76", F, "Equação de Euler",
    "A equação de Euler para o escoamento de fluidos é a equação de Navier-Stokes",
    "sem o termo viscoso, ou seja, para fluido ideal (μ = 0)",
    ["sem o termo de pressão",
     "sem o termo de aceleração convectiva",
     "válida apenas para gases",
     "para escoamento laminar com viscosidade dominante"],
    res="Euler = Navier-Stokes com <b>μ = 0</b> (fluido invíscido). Integrando a equação de Euler ao longo de uma linha de corrente, em regime permanente e incompressível, obtém-se a equação de Bernoulli.")

con("MEC-F77", F, "Condição de incompressibilidade",
    "Para um escoamento incompressível, a equação da continuidade na forma diferencial reduz-se a",
    "∇·V = 0, isto é, o divergente do campo de velocidade é nulo",
    ["∇×V = 0, isto é, o escoamento é irrotacional",
     "∂V/∂t = 0, isto é, o regime é permanente",
     "V = constante em todo o escoamento",
     "p = constante em todo o escoamento"],
    res="Continuidade: ∂ρ/∂t + ∇·(ρV) = 0. Com ρ constante, sobra <b>∇·V = 0</b>: o volume que entra num elemento é igual ao que sai. ∇×V = 0 é a condição de escoamento irrotacional, outra coisa.")

re8 = 2 * 0.05 / 1e-6
num("MEC-F78", F, "Número de Reynolds em tubo",
    "Água (ν = 1,0 × 10⁻⁶ m²/s) escoa a 2 m/s num tubo de 50 mm de diâmetro. O número de Reynolds vale",
    re8, [1e4, 5e4, 2e5, 1e6], fmt=lambda v: br(v, 0),
    res=f"Re = VD/ν = 2 × 0,05/10⁻⁶ = <b>{br(re8,0)}</b>, bem acima de ~2.300: escoamento <b>turbulento</b>. Atenção à viscosidade: com ν (cinemática) não entra a densidade; com μ (dinâmica), Re = ρVD/μ.")

con("MEC-F79", F, "Regime pelo Reynolds",
    "Óleo escoa num tubo com número de Reynolds igual a 1.500. O escoamento é",
    "laminar, com perfil de velocidade parabólico e fator de atrito f = 64/Re",
    ["turbulento, com fator de atrito dado pelo diagrama de Moody em função da rugosidade",
     "de transição, impossível de classificar",
     "sempre turbulento, pois o óleo é viscoso",
     "laminar, mas com fator de atrito f = 16/Re na equação de Darcy-Weisbach"],
    res="Em tubos, Re abaixo de ~2.300 indica <b>escoamento laminar</b>. O fator de atrito de Darcy é <b>f = 64/Re</b> = 0,0427. O valor 16/Re é o fator de Fanning, 4 vezes menor: usá-lo na equação de Darcy é a pegadinha clássica.")

v10 = math.sqrt(2 * g * 5)
num("MEC-F80", F, "Lei de Torricelli",
    "Um tanque aberto tem um pequeno orifício 5 m abaixo da superfície livre. Desprezando perdas, a velocidade do jato, em m/s, é (g = 10 m/s²)",
    v10, [5.0, 7.07, 50.0, 100.0], d=1,
    res=f"Bernoulli entre a superfície (V ≈ 0, p = p<sub>atm</sub>) e o jato (p = p<sub>atm</sub>): V = √(2gh) = √(2 × 10 × 5) = <b>{br(v10,1)} m/s</b>, a mesma velocidade de um corpo em queda livre de 5 m.")

q11 = 0.6 * 0.01 * math.sqrt(2 * g * 5) * 1000
num("MEC-F81", F, "Vazão por orifício",
    "Um orifício de 0,01 m² de área, com coeficiente de descarga 0,6, está 5 m abaixo da superfície de um tanque aberto. A vazão, em L/s, é (g = 10 m/s²)",
    q11, [6.0, 100.0, 166.7, 600.0], d=0, alvo=1,
    res=f"Q = C<sub>d</sub> A √(2gh) = 0,6 × 0,01 × 10 = 0,06 m³/s = <b>{br(q11,0)} L/s</b>. O C<sub>d</sub> (≈ 0,6 em orifício de aresta viva) junta a contração do jato (vena contracta) e as perdas.")

num("MEC-F82", F, "Fração submersa de um corpo flutuante",
    "Um bloco de madeira (ρ = 600 kg/m³) flutua em água doce. A fração do volume que fica submersa, em %, é",
    60.0, [40.0, 50.0, 66.7, 100.0], d=0, fmt=lambda v: br(v, 1 if abs(v - round(v)) > 0.01 else 0) + "%",
    res="Em equilíbrio, peso = empuxo: ρ<sub>c</sub> V g = ρ<sub>água</sub> V<sub>sub</sub> g → V<sub>sub</sub>/V = ρ<sub>c</sub>/ρ<sub>água</sub> = 600/1.000 = <b>60%</b>. Os outros 40% ficam fora d'água.")

ice = 917 / 1025 * 100
num("MEC-F83", F, "Iceberg",
    "Um iceberg (ρ = 917 kg/m³) flutua na água do mar (ρ = 1.025 kg/m³). A fração do volume que fica acima da superfície é, aproximadamente,",
    100 - ice, [ice, 8.3, 25.0, 50.0], d=1, fmt=lambda v: br(v, 1) + "%",
    res=f"Fração submersa = 917/1.025 ≈ {br(ice,1)}%. Logo, <b>{br(100-ice,1)}%</b> fica de fora: a famosa \"ponta do iceberg\". A pergunta pede a parte emersa, não a submersa.")

f14 = 1000 * g * 1.5 * (2 * 3) / 1000
num("MEC-F84", F, "Força em comporta vertical",
    "Uma comporta retangular vertical, de 2 m de largura e 3 m de altura, tem a borda superior na superfície livre da água. A força hidrostática resultante, em kN, é (g = 10 m/s²)",
    f14, [45.0, 180.0, 30.0, 135.0], d=0, alvo=2,
    res=f"F = ρ g h<sub>cg</sub> A = 1.000 × 10 × 1,5 × (2 × 3) = 90.000 N = <b>{br(f14,0)} kN</b>. A pressão no centroide (1,5 m) vezes a área. Erro comum: usar a profundidade do fundo (3 m), que dá o dobro.")

num("MEC-F85", F, "Centro de pressão",
    "Na comporta da questão anterior (vertical, 3 m de altura, topo na superfície), a força resultante atua a uma profundidade, em m, de",
    2.0, [1.0, 1.5, 2.5, 3.0], d=1,
    res="Para retângulo vertical com o topo na superfície, y<sub>cp</sub> = y<sub>cg</sub> + I<sub>cg</sub>/(y<sub>cg</sub>A) = 1,5 + (2 × 3³/12)/(1,5 × 6) = 1,5 + 0,5 = <b>2,0 m</b>, isto é, a 2/3 da altura. O centro de pressão fica sempre abaixo do centroide, porque a pressão cresce com a profundidade.")

p16 = 1000 * g * 0.05 * 40 / 0.8 / 1000
num("MEC-F86", F, "Potência no eixo de uma bomba",
    "Uma bomba recalca 50 L/s de água com altura manométrica de 40 m e rendimento de 80%. A potência no eixo, em kW, é (g = 10 m/s²)",
    p16, [20.0, 16.0, 31.25, 50.0], d=1, alvo=2,
    res=f"Potência hidráulica = ρ g Q H = 1.000 × 10 × 0,05 × 40 = 20 kW. No eixo: 20/0,8 = <b>{br(p16,1)} kW</b>. Dividir pelo rendimento (e não multiplicar), porque o eixo precisa entregar mais do que o fluido recebe.")

num("MEC-F87", F, "Altura manométrica do sistema",
    "Uma bomba transfere água entre dois reservatórios abertos com desnível de 30 m. A perda de carga total na tubulação é de 5 m. A altura manométrica que a bomba deve fornecer, em m, é",
    35.0, [25.0, 30.0, 5.0, 150.0], d=0,
    res="Equação da energia entre as superfícies livres (p e V iguais): H<sub>bomba</sub> = Δz + h<sub>f</sub> = 30 + 5 = <b>35 m</b>. A bomba vence o desnível e ainda repõe a energia perdida por atrito.")

con("MEC-F88", F, "Perda de carga e comprimento",
    "Mantidos vazão, diâmetro e rugosidade, se o comprimento de uma tubulação dobrar, a perda de carga distribuída",
    "dobra, pois h<sub>f</sub> é diretamente proporcional ao comprimento L",
    ["quadruplica, pois depende de L²",
     "não muda, pois depende só da velocidade",
     "cai pela metade",
     "aumenta √2 vezes"],
    res="Darcy-Weisbach: h<sub>f</sub> = f (L/D) V²/2g. Com f, D e V iguais, h<sub>f</sub> ∝ L: <b>dobra</b>. Quem quadruplica a perda é a velocidade (quando a vazão dobra).")

tau = 0.1 * 2 / 0.001
num("MEC-F89", F, "Tensão de cisalhamento viscosa",
    "Uma placa desliza a 2 m/s sobre uma película de óleo de 1 mm de espessura (μ = 0,1 Pa·s), com perfil de velocidade linear. A tensão de cisalhamento no óleo, em Pa, é",
    tau, [20.0, 2000.0, 1000.0, 100000.0], d=0, alvo=1,
    res=f"Lei de Newton da viscosidade: τ = μ du/dy = 0,1 × 2/0,001 = <b>{br(tau,0)} Pa</b>. Converter a espessura para metro é o passo que mais derruba.")

num("MEC-F90", F, "Pressão absoluta em profundidade",
    "Num lago, a 20 m de profundidade, a pressão absoluta é de aproximadamente (p<sub>atm</sub> = 100 kPa, g = 10 m/s²)",
    300.0, [200.0, 100.0, 120.0, 400.0], d=0, fmt=lambda v: br(v, 0) + " kPa",
    res="p<sub>abs</sub> = p<sub>atm</sub> + ρ g h = 100 + 1.000 × 10 × 20/1.000 = 100 + 200 = <b>300 kPa</b>. A manométrica seria 200 kPa: cada 10 m de água somam cerca de 1 atmosfera.")

con("MEC-F91", F, "Capilaridade",
    "Em tubos capilares de vidro, a altura de ascensão da água",
    "aumenta quando o diâmetro do tubo diminui, pois h = 4σ cosθ/(ρ g D)",
    ["independe do diâmetro do tubo",
     "aumenta quando o diâmetro do tubo aumenta",
     "é sempre negativa, como no mercúrio",
     "depende apenas da pressão atmosférica"],
    res="Lei de Jurin: <b>h = 4σ cosθ/(ρgD)</b>. Tubo mais fino, água sobe mais. No mercúrio, o ângulo de contato é maior que 90° (cos θ < 0) e a coluna desce.")

con("MEC-F92", F, "Cavitação",
    "A cavitação num escoamento de líquido ocorre quando",
    "a pressão local cai abaixo da pressão de vapor do líquido, formando bolhas que colapsam ao chegar a regiões de pressão maior",
    ["a temperatura do líquido ultrapassa 100 °C em qualquer pressão",
     "a velocidade é muito baixa",
     "o escoamento é laminar",
     "a pressão local supera a pressão atmosférica"],
    res="Cavitação é ebulição por <b>queda de pressão</b>, não por aquecimento. Ocorre na sucção de bombas, em estrangulamentos e em hélices. O colapso das bolhas arranca material (pitting) e causa ruído e vibração.")

con("MEC-F93", F, "Crescimento da camada limite",
    "Ao longo de uma placa plana em escoamento paralelo, a espessura da camada limite",
    "cresce no sentido do escoamento, porque o efeito da viscosidade se difunde para regiões cada vez mais afastadas da parede",
    ["diminui no sentido do escoamento",
     "é constante ao longo da placa",
     "é nula, pois a placa é lisa",
     "só existe no bordo de ataque"],
    res="A camada limite <b>engrossa</b> ao longo da placa: no regime laminar, δ ∝ x/√Re<sub>x</sub>, ou seja, cresce com √x. Depois da transição (Re<sub>x</sub> ≈ 5 × 10⁵), cresce mais rápido.")

con("MEC-F94", F, "Separação da camada limite",
    "A separação da camada limite tende a ocorrer em regiões de",
    "gradiente adverso de pressão (pressão aumentando no sentido do escoamento), como na traseira de corpos rombudos e em difusores muito abertos",
    ["gradiente favorável de pressão, como em bocais convergentes",
     "pressão constante, em qualquer placa plana",
     "velocidade crescente junto à parede",
     "escoamento sem viscosidade"],
    res="Com a pressão subindo à frente, o fluido lento junto à parede perde energia, para e recua: o escoamento <b>descola</b>, formando esteira e aumentando muito o arrasto. Por isso difusores têm ângulo pequeno e carros e aviões têm traseira afilada.")

num("MEC-F95", F, "Arrasto e velocidade",
    "Num regime em que o coeficiente de arrasto é constante, a força de arrasto num corpo é de 100 N a 20 m/s. A 40 m/s, a força será, em N,",
    400.0, [200.0, 100.0, 800.0, 141.4], d=0,
    res="F<sub>D</sub> = C<sub>D</sub> ρ A V²/2. Com C<sub>D</sub> constante, F ∝ V²: dobrar a velocidade multiplica o arrasto por 4 → <b>400 N</b>. A potência para vencer o arrasto (F × V) cresce com V³.")

num("MEC-F96", F, "Semelhança de Reynolds",
    "Um modelo em escala 1:5 é ensaiado no mesmo fluido do protótipo. Se o protótipo opera a 4 m/s, para igualar o número de Reynolds, o modelo deve ser ensaiado a (em m/s)",
    20.0, [0.8, 4.0, 8.9, 100.0], d=1,
    res="Re<sub>m</sub> = Re<sub>p</sub> com o mesmo fluido → V<sub>m</sub> D<sub>m</sub> = V<sub>p</sub> D<sub>p</sub> → V<sub>m</sub> = V<sub>p</sub> × (D<sub>p</sub>/D<sub>m</sub>) = 4 × 5 = <b>20 m/s</b>. Modelo menor exige velocidade maior (ou outro fluido, menos viscoso).")

con("MEC-F97", F, "Dimensão da viscosidade dinâmica",
    "No sistema MLT, a dimensão da viscosidade dinâmica μ é",
    "M L⁻¹ T⁻¹ (no SI, Pa·s = kg/(m·s))",
    ["L² T⁻¹ (no SI, m²/s)",
     "M L T⁻²",
     "M L⁻³",
     "adimensional"],
    res="De τ = μ du/dy: μ = τ/(du/dy) = (N/m²)/(1/s) = N·s/m² = <b>kg/(m·s)</b> → M L⁻¹ T⁻¹. L² T⁻¹ (m²/s) é a viscosidade <b>cinemática</b> ν = μ/ρ.")

con("MEC-F98", F, "Placa de orifício × Venturi",
    "Comparando medidores de vazão por obstrução, é correto afirmar que a placa de orifício, em relação ao tubo de Venturi,",
    "é mais barata e compacta, mas provoca perda de carga permanente bem maior",
    ["provoca perda de carga permanente menor",
     "não depende de diferença de pressão para medir",
     "tem coeficiente de descarga próximo de 1",
     "só funciona com gases"],
    res="Os dois medem pela queda de pressão numa obstrução. No <b>Venturi</b>, o difusor recupera boa parte da pressão (C<sub>d</sub> ≈ 0,98, perda permanente pequena). Na <b>placa de orifício</b>, a expansão brusca dissipa energia (C<sub>d</sub> ≈ 0,6): mais barata, mas \"cara\" em energia de bombeamento.")

con("MEC-F99", F, "Linhas de corrente e trajetórias",
    "Em escoamento em regime permanente, as linhas de corrente, as trajetórias e as linhas de emissão",
    "coincidem",
    ["são sempre perpendiculares entre si",
     "nunca coincidem",
     "só coincidem em escoamento turbulento",
     "só coincidem se o fluido for compressível"],
    res="Em regime <b>permanente</b>, o campo de velocidade não muda no tempo; cada partícula segue a mesma linha de corrente que passa pelo seu ponto de partida. Assim, linhas de corrente, trajetórias e linhas de emissão <b>coincidem</b>. Em regime transiente, em geral são diferentes.")

rho = 100000 / (287 * 300)
num("MEC-F100", F, "Massa específica do ar",
    "A massa específica do ar (R = 287 J/kg·K) a 27 °C e 100 kPa vale, aproximadamente, em kg/m³,",
    rho, [12.9, 0.35, 1.0, 0.0116], d=2,
    res=f"Gás ideal: ρ = p/(RT) = 100.000/(287 × 300) ≈ <b>{br(rho,2)} kg/m³</b>. A temperatura entra em kelvin (27 + 273 = 300 K); usar 27 °C dá 12,9 kg/m³, um absurdo para o ar.")
