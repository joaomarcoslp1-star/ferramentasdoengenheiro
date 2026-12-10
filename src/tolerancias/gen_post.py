# -*- coding: utf-8 -*-
# Gera site_src/posts/post-tolerancias-iso-286.html (texto + calculadora tool.html)
# Dados: tolerâncias-padrão IT e afastamentos fundamentais da ISO 286-1 (iso286.py), conferidos contra
# tabelas de limites da ISO 286-2 (720 comparações; só 3 diferenças, todas erros de digitação da fonte).
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import iso286 as I

nf = lambda x, d=0: f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def sg(x):
    s = nf(abs(x), 1 if x % 1 else 0)
    return ("+" if x > 0 else "−" if x < 0 else "") + s

S = 'style="padding:6px 8px;border-bottom:1px solid #eef1f5;text-align:right"'
S0 = 'style="padding:6px 8px;border-bottom:1px solid #eef1f5"'
H = 'style="padding:7px 8px;border-bottom:2px solid #dde3ec;text-align:right;background:#f6f8fb"'
H0 = 'style="padding:7px 8px;border-bottom:2px solid #dde3ec;text-align:left;background:#f6f8fb"'
T = '<div style="overflow-x:auto"><table style="border-collapse:collapse;width:100%;font-size:.93rem;margin:8px 0 6px">'
F = lambda s: f'<p style="background:#f6f8fb;border-left:4px solid #3E63DD;padding:12px 16px;border-radius:6px">{s}</p>'
def tab(cab, linhas, nota):
    h = f'{T}<thead><tr><th {H0}>{cab[0]}</th>' + "".join(f'<th {H}>{c}</th>' for c in cab[1:]) + '</tr></thead><tbody>'
    for l in linhas:
        h += f'<tr><td {S0}><b>{l[0]}</b></td>' + "".join(f'<td {S}>{c}</td>' for c in l[1:]) + '</tr>'
    return h + f'</tbody></table></div><p style="font-size:.82rem;color:#5a6575;margin:0 0 16px">{nota}</p>'

# ---- tabela de ajustes recomendados em Ø25 ----
PRE = [('H', 11, 'c', 11, 'Folga larga', 'peças com sujeira, montagem em campo, pinos de articulação'),
       ('H', 9, 'd', 9, 'Folga livre', 'mancais com pouca precisão, rotação alta, temperatura que varia'),
       ('H', 8, 'f', 7, 'Rotação justa', 'mancais de deslizamento, eixos de redutores e bombas'),
       ('H', 7, 'g', 6, 'Deslizante', 'guias, embuchamentos, peças que deslizam com precisão'),
       ('H', 7, 'h', 6, 'Posicionamento com folga', 'peças montadas à mão que ficam paradas'),
       ('H', 7, 'k', 6, 'Incerto', 'polias, engrenagens e acoplamentos com chaveta'),
       ('H', 7, 'n', 6, 'Incerto apertado', 'montagem com prensa leve, peças que não podem girar'),
       ('H', 7, 'p', 6, 'Interferência leve', 'buchas prensadas, posicionamento rígido'),
       ('H', 7, 's', 6, 'Interferência média', 'bucha de bronze em cubo de aço, montagem prensada ou a quente')]
def jogo(a):
    if a['tipo'] == 'folga': return f"folga {nf(a['fmin'])} a {nf(a['fmax'])}"
    if a['tipo'] == 'interferência': return f"interferência {nf(-a['fmax'])} a {nf(-a['fmin'])}"
    return f"folga até {nf(a['fmax'])} / interf. até {nf(-a['fmin'])}"
lin = []
for F_, nf_, e, ne, nome, uso in PRE:
    a = I.ajuste(25, F_, nf_, e, ne)
    lin.append((f'{F_}{nf_}/{e}{ne}', nome, f"{sg(a['furo'][0])} / {sg(a['furo'][1])}", f"{sg(a['eixo'][0])} / {sg(a['eixo'][1])}", jogo(a), uso))
tAj = tab(['Ajuste', 'Tipo', 'Furo (µm)', 'Eixo (µm)', 'Resultado em Ø25 (µm)', 'Uso típico'], lin,
          'Valores para Ø25 mm (faixa de 18 a 30 mm). Em outro diâmetro, os números mudam: use a calculadora acima.')

# ---- tabela IT ----
fx = [f'{nf(a)}–{nf(b)}' for a, b in zip([0] + I.MAIN[:-1], I.MAIN)]
tIT = tab(['Faixa (mm)'] + [f'IT{n}' for n in range(5, 12)],
          [(fx[i],) + tuple(nf(I.IT[n][i]) for n in range(5, 12)) for i in range(len(I.MAIN))],
          'Tolerância-padrão em µm (ISO 286-1), para diâmetros "acima de … até …, inclusive". IT12 e IT13 estão na calculadora.')

ex = I.ajuste(25, 'H', 7, 'g', 6); ex2 = I.ajuste(50, 'H', 7, 'p', 6)
top = f'''<div style="font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;line-height:1.65;color:#1c2430;max-width:860px;margin:0 auto">
<p>Digite o diâmetro e o ajuste (H7/g6, H7/p6, H8/f7…) e veja na hora os <b>afastamentos do furo e do eixo</b>, as medidas mínima e máxima em mm e se o ajuste dá <b>folga, interferência ou é incerto</b>. Os valores seguem a ISO 286 (a mesma tabela da NBR 6158), de 0 a 500 mm. Na segunda aba, a tabela completa de uma classe em todas as faixas.</p>
'''
bottom = f'''
<h2>Como ler H7/g6</h2>
<p>A letra diz <b>onde fica</b> a zona de tolerância em relação à medida nominal; o número diz <b>quanto ela mede</b>. Maiúscula é furo, minúscula é eixo.</p>
<ul>
<li><b>H</b> (furo) começa exatamente na medida nominal e só cresce: afastamento inferior zero. É o furo-base, o mais usado, porque o furo é mais difícil de ajustar do que o eixo.</li>
<li><b>h</b> (eixo) termina exatamente na nominal e só diminui: afastamento superior zero.</li>
<li>Letras antes do h (<b>c, d, e, f, g</b>) ficam abaixo da nominal: eixo menor, dá folga. Letras depois (<b>k, m, n, p, r, s</b>) ficam acima: eixo maior, dá aperto.</li>
<li><b>js/JS</b> é simétrico: ± metade da tolerância.</li>
<li>O número é o <b>grau IT</b>. Quanto maior, mais larga a tolerância: IT6 é retífica, IT7 é torneamento fino ou alargador, IT9–IT11 é usinagem comum.</li>
</ul>
{F(f"<b>Exemplo: Ø25 H7/g6.</b> Faixa de 18 a 30 mm, IT7 = 21 µm e IT6 = 13 µm. Furo H7: 0 a +21 µm, ou seja, de 25,000 a 25,021 mm. Eixo g6: afastamento fundamental −7 µm, então −7 a −20 µm (24,980 a 24,993 mm). Folga mínima = 0 − (−7) = <b>{nf(ex['fmin'])} µm</b>; folga máxima = 21 − (−20) = <b>{nf(ex['fmax'])} µm</b>. Sempre tem folga: ajuste deslizante.")}

<h2>Folga, interferência ou incerto</h2>
<p>Compare os extremos:</p>
<ul>
<li><b>Folga máxima</b> = maior furo − menor eixo = ES − ei.</li>
<li><b>Folga mínima</b> = menor furo − maior eixo = EI − es. Se der negativa, é interferência.</li>
<li>Folga mínima ≥ 0 → <b>ajuste com folga</b>. Folga máxima ≤ 0 → <b>ajuste com interferência</b>. No meio → <b>ajuste incerto</b> (de transição): cada par de peças pode sair com folga ou com aperto.</li>
</ul>
{F(f"<b>Exemplo: Ø50 H7/p6.</b> Furo 0 a +{nf(ex2['furo'][0])} µm; eixo +{nf(ex2['eixo'][1])} a +{nf(ex2['eixo'][0])} µm. O menor eixo (+{nf(ex2['eixo'][1])}) já é maior que o maior furo (+{nf(ex2['furo'][0])}): interferência de <b>{nf(-ex2['fmax'])} a {nf(-ex2['fmin'])} µm</b>. Monta com prensa.")}

<h2>Ajustes recomendados (sistema furo-base)</h2>
{tAj}

<h2>Tolerâncias-padrão IT (µm)</h2>
{tIT}

<h2>De onde saem os números</h2>
<p>A ISO 286-1 define duas coisas:</p>
<ul>
<li><b>Tolerância-padrão IT</b>, que depende só da faixa de diâmetro e do grau. Ela cresce com a raiz cúbica do diâmetro: a unidade de tolerância é i = 0,45·∛D + 0,001·D (µm, D em mm), e IT7 ≈ 16·i, IT8 ≈ 25·i, IT9 ≈ 40·i. A tabela da norma traz os valores já arredondados, que são os usados aqui.</li>
<li><b>Afastamento fundamental</b>, o limite mais próximo da linha zero, que depende da letra e da faixa. Para os eixos de a a h ele é o afastamento superior (es); de j a zc, o inferior (ei). O outro limite é o primeiro mais ou menos o IT.</li>
</ul>
<p>Para os furos, o afastamento é o do eixo de mesma letra com o sinal trocado. Há uma exceção: nos furos K, M e N até IT8 e P a ZC até IT7 (acima de 3 mm), soma-se Δ = IT<sub>n</sub> − IT<sub>n−1</sub>. É por isso que H7/p6 e P7/h6 dão o mesmo aperto. A calculadora aplica essa regra e o caso especial do M6 entre 250 e 315 mm.</p>

<h2>Cuidados na prática</h2>
<ul>
<li><b>Rolamentos não seguem estas tabelas no anel:</b> o furo do rolamento tem tolerância própria (só para menos). Use o ajuste do eixo (k5, m5, j6…) recomendado pelo fabricante.</li>
<li><b>Temperatura:</b> as medidas valem a 20 °C. Peça de aço quente de usinagem mede mais; espere esfriar antes de conferir com o micrômetro.</li>
<li><b>Interferência e montagem:</b> ajuste com interferência pede prensa, aquecimento do cubo ou resfriamento do eixo. Aqueça o cubo, não passe de ~200 °C em aço temperado.</li>
<li><b>Calibrador passa/não passa:</b> o lado "passa" tem a medida do limite com mais material (menor furo, maior eixo); o lado "não passa", a do outro limite.</li>
<li><b>Desenho:</b> escreva Ø25 H7/g6 na montagem e Ø25 H7 e Ø25 g6 nos desenhos das peças. Em peças sem indicação, vale a tolerância geral (ISO 2768).</li>
</ul>

<h2>Perguntas frequentes</h2>
<h3>Qual a tolerância H7 para Ø20?</h3>
<p>0 a +21 µm, ou seja, de 20,000 a 20,021 mm (faixa de 18 a 30 mm, IT7 = 21 µm).</p>
<h3>Qual a tolerância h6 para Ø10?</h3>
<p>0 a −9 µm: de 9,991 a 10,000 mm (faixa de 6 a 10 mm, IT6 = 9 µm).</p>
<h3>H7/k6 é ajuste com folga ou com interferência?</h3>
<p>É incerto (de transição). Em Ø25, o eixo k6 vai de +2 a +15 µm e o furo de 0 a +21 µm: pode sobrar até 19 µm de folga ou faltar até 15 µm (aperto).</p>
<h3>Qual a diferença entre furo-base e eixo-base?</h3>
<p>No furo-base o furo é sempre H e o eixo muda de letra para dar a folga ou o aperto (H7/g6, H7/p6). No eixo-base o eixo é sempre h e o furo muda (G7/h6, P7/h6). O furo-base é o mais comum porque usa menos alargadores e calibradores de furo.</p>
<h3>Isso cai em concurso?</h3>
<p>Cai muito em Elementos de Máquinas e Metrologia: identificar o tipo de ajuste, calcular folga ou interferência máxima e mínima a partir dos afastamentos, e saber o que a letra e o número da classe significam.</p>

<p style="font-size:.85rem;color:#5a6575;border-top:1px solid #dde3ec;padding-top:12px;margin-top:28px">Valores da ISO 286-1 (tolerâncias-padrão e afastamentos fundamentais), de 0 a 500 mm, conferidos contra tabelas de limites da ISO 286-2. Em peças críticas, confira na norma ou no catálogo do fabricante. Treine nas <a href="/simulados/questoes-de-elementos-de-maquinas/">questões de Elementos de Máquinas</a> e calcule o aperto dos parafusos na <a href="/calculadoras/torque-de-aperto-de-parafusos/">calculadora de torque de aperto</a>.</p>
</div>'''

dados = dict(MAIN=I.MAIN, SUB=I.SUB, IT={str(k): v for k, v in I.IT.items()},
             ES={k: ({str(a): b for a, b in v.items()} if isinstance(v, dict) else v) for k, v in I.ES.items()},
             EI={k: ({str(a): b for a, b in v.items()} if isinstance(v, dict) else v) for k, v in I.EI.items()},
             GE=I.GRAUS_EIXO, GF=I.GRAUS_FURO)
tool = open(os.path.join(AQUI, 'tool.html'), encoding='utf-8').read().replace('/*DADOS*/null', json.dumps(dados, separators=(',', ':')))
out = '/home/claude/site_src/posts/post-tolerancias-iso-286.html'
open(out, 'w', encoding='utf-8').write(top + tool + bottom)
print('ok', ex['fmin'], ex['fmax'], ex2)
