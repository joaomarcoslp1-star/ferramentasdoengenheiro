# -*- coding: utf-8 -*-
# Gera site_src/posts/post-cilindro-hidraulico.html (texto + calculadora tool.html)
import math, os
AQUI = os.path.dirname(os.path.abspath(__file__))
nf = lambda x, dd=0: f"{x:,.{dd}f}".replace(",", "X").replace(".", ",").replace("X", ".")
area = lambda D: math.pi * D * D / 4 / 100          # cm²
kN = lambda p, A: p * A * 0.01                      # bar × cm² → kN
S = 'style="padding:7px 8px;border-bottom:1px solid #eef1f5;text-align:right"'
S0 = 'style="padding:7px 8px;border-bottom:1px solid #eef1f5"'
H = 'style="padding:8px;border-bottom:2px solid #dde3ec;text-align:right;background:#f6f8fb"'
H0 = 'style="padding:8px;border-bottom:2px solid #dde3ec;text-align:left;background:#f6f8fb"'
F = lambda s: f'<p style="background:#f6f8fb;border-left:4px solid #1f6feb;padding:12px 16px;border-radius:6px">{s}</p>'

PRESS = [100, 160, 200, 250]
DS = [32, 40, 50, 63, 80, 100, 125, 160, 200, 250, 320]
rows = "".join(f'<tr><td {S0}><b>Ø {D}</b></td><td {S}>{nf(area(D), 1)}</td>' +
               "".join(f'<td {S}>{nf(kN(p, area(D)) / 9.80665, 1 if kN(p, area(D)) / 9.80665 < 100 else 0)}</td>' for p in PRESS) + '</tr>' for D in DS)
tabela = (f'<table style="border-collapse:collapse;width:100%;font-size:.95rem;margin:8px 0 6px"><thead><tr><th {H0}>Camisa (mm)</th><th {H}>Área (cm²)</th>' +
          "".join(f'<th {H}>{p} bar (tf)</th>' for p in PRESS) + f'</tr></thead><tbody>{rows}</tbody></table>'
          '<p style="font-size:.82rem;color:#5a6575;margin:0 0 16px">Força teórica de avanço (área cheia), sem descontar a eficiência mecânica. 1 tf = 9,81 kN.</p>')

# exemplo resolvido: D 100, d 56, 200 bar, 40 L/min, curso 500, eficiências 95% e 85%
D, d, p, Q, c, em, et = 100, 56, 200, 40, 500, 0.95, 0.85
A, a = area(D), area(d); An = A - a
Fa, Fr = kN(p, A), kN(p, An)
va, vr = Q * 1000 / A / 60, Q * 1000 / An / 60
ph = p * Q / 600; pm = ph / et
# conta do Radar #2: teto de Montreal
carga_t, torres, pm_bar = 3350, 6, 700
Ft = carga_t * 9.80665 / torres                     # kN por torre
At = Ft / (pm_bar * 0.01)                           # cm²
Dt = math.sqrt(At * 100 * 4 / math.pi)              # mm

svg = '''<figure style="margin:10px 0 22px"><svg viewBox="0 0 720 230" role="img" aria-label="Cilindro hidráulico: área do êmbolo no avanço e área anular no retorno" style="width:100%;height:auto;background:#fff;border:1px solid #dde3ec;border-radius:12px">
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="#1c2430"/></marker></defs>
<rect x="70" y="60" width="330" height="110" rx="6" fill="#e8eef7" stroke="#0f2742" stroke-width="3"/>
<rect x="76" y="66" width="150" height="98" fill="#f9c58f"/><rect x="246" y="66" width="148" height="98" fill="#cfe3ff"/>
<rect x="226" y="62" width="20" height="106" fill="#5a6575"/>
<rect x="246" y="99" width="360" height="32" fill="#9aa5b4" stroke="#5a6575"/>
<rect x="40" y="95" width="30" height="40" fill="#0f2742"/><rect x="606" y="92" width="22" height="46" rx="4" fill="#0f2742"/>
<path d="M150 40 V60" stroke="#b35f00" stroke-width="3" marker-end="url(#ar)"/><text x="105" y="32" font-size="15" font-family="system-ui" fill="#b35f00" font-weight="700">óleo no avanço</text>
<path d="M330 40 V60" stroke="#1f6feb" stroke-width="3" marker-end="url(#ar)"/><text x="280" y="32" font-size="15" font-family="system-ui" fill="#1f6feb" font-weight="700">óleo no retorno</text>
<text x="96" y="122" font-size="16" font-family="system-ui" fill="#1c2430" font-weight="700">A = π·D²/4</text>
<text x="262" y="88" font-size="14" font-family="system-ui" fill="#1c2430">área anular</text><text x="262" y="160" font-size="14" font-family="system-ui" fill="#1c2430">A − a</text>
<text x="420" y="122" font-size="15" font-family="system-ui" fill="#1c2430" font-weight="700">haste: a = π·d²/4</text>
<path d="M630 115 H700" stroke="#b35f00" stroke-width="4" marker-end="url(#ar)"/><text x="634" y="100" font-size="15" font-family="system-ui" fill="#b35f00" font-weight="700">F</text>
<path d="M58 180 H412" stroke="#1c2430" stroke-width="1.5" marker-start="url(#ar)" marker-end="url(#ar)"/><text x="210" y="205" font-size="14" font-family="system-ui" fill="#1c2430">D = diâmetro da camisa</text>
</svg><figcaption style="font-size:.85rem;color:#5a6575;margin-top:6px">No avanço, a pressão age na área cheia do êmbolo. No retorno, só na área anular, porque a haste ocupa o centro.</figcaption></figure>'''

top = '''<div style="font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;line-height:1.65;color:#1c2430;max-width:860px;margin:0 auto">
<p>Um cilindro hidráulico transforma pressão de óleo em força. A conta é a mais simples da hidráulica, <b>força = pressão × área</b>, mas na prática aparecem as dúvidas: a força de retorno é menor? Quantas toneladas um cilindro de 100 mm levanta a 200 bar? Qual a velocidade com a bomba que eu tenho? E qual motor elétrico vai acionar essa bomba?</p>
<p>A calculadora abaixo responde tudo isso de uma vez: <b>força de avanço e de retorno</b> (em kN e tf), <b>velocidade</b> e tempo de curso, <b>vazão da bomba</b> e <b>potência do motor</b>. Na segunda aba, ela faz o caminho inverso: diz o <b>diâmetro de camisa</b> necessário para uma carga.</p>
<h2>Calculadora de cilindro hidráulico</h2>
'''

bottom = f'''
<h2>Como calcular a força de um cilindro hidráulico</h2>
{svg}
<p>A pressão do óleo empurra o êmbolo por igual em toda a área. Pelo <b>princípio de Pascal</b>, a força é a pressão vezes a área em que ela age:</p>
{F("<b>Avanço:</b> F<sub>av</sub> = p × A = p × π·D²/4<br><b>Retorno:</b> F<sub>ret</sub> = p × (A − a) = p × π·(D² − d²)/4")}
<p>Com a pressão em bar e a área em cm², existe um atalho prático: <b>1 bar × 1 cm² = 10 N</b>. Então F (kN) = p (bar) × A (cm²) ÷ 100, e F (tf) ≈ p × A ÷ 1.000. Na vida real, o atrito das vedações come de 5% a 10% da força, por isso a calculadora aplica uma eficiência mecânica (95% por padrão).</p>

<h3>Velocidade e tempo de curso</h3>
{F("<b>Velocidade:</b> v = Q ÷ A (avanço) e v = Q ÷ (A − a) (retorno)<br>Com Q em L/min e A em cm²: v (cm/s) = Q × 1.000 ÷ A ÷ 60")}
<p>O retorno é <b>mais rápido</b> que o avanço, porque a mesma vazão enche um volume menor (a haste ocupa parte da câmara). A razão entre as velocidades é a relação de áreas φ = A ÷ (A − a).</p>

<h3>Vazão da bomba e potência do motor</h3>
{F("<b>Vazão da bomba:</b> Q (L/min) = V<sub>g</sub> (cm³/rot) × n (rpm) × η<sub>v</sub> ÷ 1.000<br><b>Potência do motor:</b> P (kW) = p (bar) × Q (L/min) ÷ (600 × η<sub>t</sub>)")}
<p>O 600 vem da conversão de unidades: 1 bar × 1 L/min = 100.000 Pa × (0,001 ÷ 60) m³/s = 1,667 W, ou seja, 1/600 kW. A eficiência total da bomba (η<sub>t</sub>) costuma ficar entre 80% e 90% em bombas de engrenagem e de pistões novas.</p>

<h2>Exemplo resolvido</h2>
<p>Cilindro com <b>camisa de 100 mm, haste de 56 mm e curso de 500 mm</b>, trabalhando a <b>200 bar</b>, com <b>40 L/min</b>. É o exemplo que já vem preenchido na calculadora.</p>
<ol>
<li><b>Áreas:</b> A = π × 10² ÷ 4 = {nf(A, 2)} cm²; a = π × 5,6² ÷ 4 = {nf(a, 2)} cm²; área anular = {nf(An, 2)} cm².</li>
<li><b>Força de avanço (teórica):</b> 200 × {nf(A, 2)} ÷ 100 = <b>{nf(Fa, 1)} kN</b> ≈ {nf(Fa / 9.80665, 1)} tf. Com 95% de eficiência: {nf(Fa * em, 1)} kN.</li>
<li><b>Força de retorno (teórica):</b> 200 × {nf(An, 2)} ÷ 100 = <b>{nf(Fr, 1)} kN</b> ≈ {nf(Fr / 9.80665, 1)} tf.</li>
<li><b>Velocidades:</b> avanço = 40.000 ÷ {nf(A, 2)} ÷ 60 = {nf(va, 2)} cm/s (curso em {nf(c / 10 / va, 1)} s); retorno = {nf(vr, 2)} cm/s (curso em {nf(c / 10 / vr, 1)} s).</li>
<li><b>Potência:</b> hidráulica = 200 × 40 ÷ 600 = {nf(ph, 1)} kW; no motor, com 85% de eficiência, {nf(pm, 1)} kW (≈ {nf(pm * 1.3596, 0)} cv). O motor comercial seria de {next(x for x in (1,1.5,2,3,4,5,6,7.5,10,12.5,15,20,25,30,40,50,60,75,100) if x >= pm * 1.3596)} cv.</li>
</ol>

<h2>Tabela de força de cilindros hidráulicos</h2>
<p>Força de avanço, em toneladas-força, para os diâmetros de camisa mais comuns da série ISO 3320 e as pressões usuais da indústria:</p>
{tabela}

<h2>Na notícia: o teto de 3.350 t de Montreal</h2>
<p>Em novembro de 2026, o novo teto do Estádio Olímpico de Montreal, com cerca de 3.350 toneladas, foi erguido a 55 m por <b>6 torres</b> de macacos hidráulicos. Cada torre segura cerca de {nf(carga_t / torres, 0)} t, ou {nf(Ft / 1000, 2)} MN. Se o sistema trabalhar a 700 bar (pressão típica de macacos hidráulicos; suposição nossa), a área de êmbolo necessária por torre é:</p>
{F(f"A = F ÷ p = {nf(Ft, 0)} kN ÷ (700 bar × 0,01) ≈ <b>{nf(At, 0)} cm²</b> → um único êmbolo de <b>Ø ≈ {nf(Dt, 0)} mm</b>")}
<p>Ou seja: um pistão de uns 32 cm de diâmetro segura 560 toneladas. Na prática, as torres usam vários macacos menores trabalhando juntos. A história completa está no <a href="/radar/">Radar da Engenharia</a>.</p>

<h2>Cuidados no dimensionamento</h2>
<ul>
<li><b>Flambagem da haste:</b> em cursos longos e com carga de compressão, a haste pode flambar antes de o cilindro chegar à força máxima. Verifique pela fórmula de Euler, com o tipo de fixação do cilindro (o fabricante fornece o comprimento livre de flambagem).</li>
<li><b>Pressão nominal:</b> a pressão de trabalho não pode passar da pressão nominal do cilindro, das mangueiras e das válvulas. Cilindros industriais comuns são de 160 ou 250 bar; macacos e ferramentas de alta pressão, de 700 bar.</li>
<li><b>Fator de segurança:</b> dimensione com folga na força (1,2 a 1,5), porque atrito, desalinhamento e picos de pressão reduzem a força útil.</li>
<li><b>Velocidade alta:</b> exige amortecimento de fim de curso e portas maiores. Siga o catálogo do fabricante.</li>
</ul>

<h2>Perguntas frequentes</h2>
<h3>Por que a força de retorno é menor que a de avanço?</h3>
<p>No retorno, a pressão age só na área anular, já que a haste ocupa o centro do êmbolo. Com uma haste de 56 mm num cilindro de 100 mm, a força de retorno é cerca de 69% da força de avanço.</p>
<h3>Como converter bar em kgf/cm² e psi?</h3>
<p>1 bar = 1,02 kgf/cm² = 14,5 psi = 0,1 MPa. Na prática da manutenção, bar e kgf/cm² são tratados como quase iguais (a diferença é de 2%).</p>
<h3>Quantas toneladas levanta um cilindro de 100 mm?</h3>
<p>A 100 bar, cerca de 8 tf; a 200 bar, cerca de 16 tf; a 250 bar, cerca de 20 tf (força teórica de avanço). Desconte de 5% a 10% de atrito e aplique o fator de segurança.</p>
<h3>Aumentar a pressão aumenta a velocidade?</h3>
<p>Não. A velocidade depende da <b>vazão</b> (L/min) e da área. A pressão define a <b>força</b>. Para andar mais rápido, é preciso mais vazão: bomba maior ou rotação maior.</p>
<h3>Isso cai em concurso?</h3>
<p>Cai. Princípio de Pascal, prensa hidráulica e potência de bomba (P = p·Q/η) aparecem com frequência em Mecânica dos Fluidos e Máquinas de Fluxo nas provas da Cesgranrio.</p>

<p style="font-size:.85rem;color:#5a6575;border-top:1px solid #dde3ec;padding-top:12px;margin-top:28px">Os valores são de referência para estudo e pré-dimensionamento. Em projeto, siga o catálogo do fabricante do cilindro e as normas aplicáveis. Treine o assunto nas <a href="/simulados/questoes-de-mecanica-dos-fluidos/">questões de Mecânica dos Fluidos</a> e nas <a href="/simulados/questoes-de-maquinas-de-fluxo/">questões de Máquinas de Fluxo</a>, e calcule a tubulação na <a href="/calculadoras/perda-de-carga/">calculadora de perda de carga</a>.</p>
</div>'''

out = '/home/claude/site_src/posts/post-cilindro-hidraulico.html'
open(out, 'w', encoding='utf-8').write(top + open(os.path.join(AQUI, 'tool.html'), encoding='utf-8').read() + bottom)
print('ok', nf(Fa, 1), nf(Fr, 1), nf(va, 2), nf(vr, 2), nf(ph, 2), nf(pm, 2), nf(Dt, 0))
