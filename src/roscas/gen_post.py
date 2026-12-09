# -*- coding: utf-8 -*-
# Gera site_src/posts/post-furo-macho-roscas.html (texto + calculadora tool.html)
# Valores calculados pelo perfil básico das normas (ISO 68-1/261, ASME B1.1, ISO 228-1);
# brocas pela regra D − P (corte), D − 0,45·P (laminação) e D − 1,08·P (BSP).
import math, os
AQUI = os.path.dirname(os.path.abspath(__file__))
IN = 25.4
nf = lambda x, dd=0: f"{x:,.{dd}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def nt(x):  # até 3 casas, sem zeros sobrando
    s = f"{x:.3f}".rstrip("0").rstrip(".")
    return s.replace(".", ",") if "." in s else s + ",0" if x < 10 and x != int(x) else s.replace(".", ",")

def broca(x):  # passo comercial 0,05 abaixo de 3 mm e 0,1 acima; meio a meio vai para o par (como a DIN 336)
    st = 0.05 if x < 3 else 0.1
    return round(round(x / st) * st, 2)
lam = lambda D, P: math.floor((D - 0.45 * P) / 0.05 + 1e-6) * 0.05
pct = lambda D, b, P, w=False: (D - b) / ((1.280654 if w else 1.299038) * P) * 100
def fmtb(b):
    return nf(b, 2) if abs(b * 10 - round(b * 10)) > 1e-6 else nf(b, 1)
def frac(mm):
    n, d = round(mm / IN * 64), 64
    while n % 2 == 0 and d > 1: n //= 2; d //= 2
    return f'{n}/{d}"'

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

M = [(1,.25),(1.2,.25),(1.6,.35),(2,.4),(2.5,.45),(3,.5),(4,.7),(5,.8),(6,1),(8,1.25),(10,1.5),(12,1.75),(14,2),(16,2),(18,2.5),(20,2.5),(22,2.5),(24,3),(27,3),(30,3.5),(33,3.5),(36,4),(42,4.5),(48,5),(56,5.5),(64,6)]
MF = [(8,1),(10,1.25),(10,1),(12,1.5),(12,1.25),(14,1.5),(16,1.5),(18,1.5),(20,1.5),(22,1.5),(24,2),(24,1.5),(27,2),(30,2),(33,2),(36,3),(42,3),(48,3)]
UNC = [('Nº 4',.112,40),('Nº 6',.138,32),('Nº 8',.164,32),('Nº 10',.19,24),('1/4"',.25,20),('5/16"',.3125,18),('3/8"',.375,16),('7/16"',.4375,14),('1/2"',.5,13),('5/8"',.625,11),('3/4"',.75,10),('7/8"',.875,9),('1"',1,8)]
UNF = [('Nº 10',.19,32),('1/4"',.25,28),('5/16"',.3125,24),('3/8"',.375,24),('7/16"',.4375,20),('1/2"',.5,20),('5/8"',.625,18),('3/4"',.75,16),('7/8"',.875,14),('1"',1,12)]
G = [('G 1/8',9.728,28),('G 1/4',13.157,19),('G 3/8',16.662,19),('G 1/2',20.955,14),('G 3/4',26.441,14),('G 1',33.249,11),('G 1.1/4',41.910,11),('G 1.1/2',47.803,11),('G 2',59.614,11)]

tM = tab(['Rosca', 'Passo (mm)', 'Broca, macho de corte', 'Broca, laminação', 'D₁ básico (mm)', 'Barra p/ cossinete'],
         [(f'M{nt(D)}', nt(P), fmtb(broca(D - P)), fmtb(lam(D, P)), nf(D - 1.082532 * P, 2), nf(D - 0.1 * P, 2)) for D, P in M],
         'Broca de corte = D − P (≈ 75–80% de rosca); laminação ≈ D − 0,45·P. D₁ é o menor diâmetro que o furo pode ter: broca abaixo dele faz o macho cortar o fundo e quebrar.')
tMF = tab(['Rosca fina', 'Broca, macho de corte', 'Broca, laminação', 'D₁ básico (mm)'],
          [(f'M{nt(D)} × {nt(P)}', fmtb(broca(D - P)), fmtb(lam(D, P)), nf(D - 1.082532 * P, 2)) for D, P in MF],
          'Na rosca fina vale a mesma regra: broca = diâmetro − passo.')
def lin_u(n, d, t, tipo):
    D, P = d * IN, IN / t; b = broca(D - P)
    return (f'{n}-{t} {tipo}', nf(D, 2), nf(t, 0), f'{fmtb(b)} mm ({frac(b)})', nf(pct(D, b, P), 0) + '%')
tU = tab(['Rosca', 'Diâmetro (mm)', 'Fios/pol', 'Broca', 'Rosca'],
         [lin_u(*x, 'UNC') for x in UNC] + [lin_u(*x, 'UNF') for x in UNF],
         'Broca métrica mais próxima da regra D − P e a fração de polegada equivalente (1/64"). As brocas numeradas americanas (nº 7 para 1/4"-20, por exemplo) dão quase o mesmo furo.')
def lin_g(n, D, t):
    P = IN / t; b = math.ceil((D - 1.08 * P) / 0.05 - 1e-6) * 0.05
    return (n, nf(t, 0), nf(D, 3), nf(D - 1.280654 * P, 3), fmtb(b))
tG = tab(['Rosca BSP', 'Fios/pol', 'Diâm. externo (mm)', 'Diâm. menor (mm)', 'Broca (mm)'],
         [lin_g(*x) for x in G],
         'Rosca paralela G (ISO 228-1, perfil Whitworth 55°). O nome em polegadas é o diâmetro nominal do tubo, não o da rosca: G 1/2 mede quase 21 mm por fora.')

# exemplo resolvido: M12 grossa
D, P = 12, 1.75
D1, D2, h3 = D - 1.082532 * P, D - 0.649519 * P, 0.613343 * P
b = broca(D - P)
# conferências
assert broca(8 - 1.25) == 6.8 and broca(12 - 1.75) == 10.2 and broca(10 - 1.5) == 8.5 and broca(2.5 - 0.45) == 2.05
assert abs(lam(8, 1.25) - 7.4) < 1e-9 and abs(lam(10, 1.5) - 9.3) < 1e-9

svg = '''<figure style="margin:10px 0 22px"><svg viewBox="0 0 720 250" role="img" aria-label="Perfil de rosca métrica com diâmetro maior, de flanco e menor, passo e broca" style="width:100%;height:auto;background:#fff;border:1px solid #dde3ec;border-radius:12px">
<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="#1c2430"/></marker></defs>
<rect x="40" y="40" width="520" height="170" fill="#e9eefb"/>
<path d="M40 60 L70 60 L100 120 L130 120 L160 60 L190 60 L220 120 L250 120 L280 60 L310 60 L340 120 L370 120 L400 60 L430 60 L460 120 L490 120 L520 60 L560 60 L560 40 L40 40 Z" fill="#9aa5b4" stroke="#3a4452" stroke-width="2"/>
<path d="M40 190 L70 190 L100 130 L130 130 L160 190 L190 190 L220 130 L250 130 L280 190 L310 190 L340 130 L370 130 L400 190 L430 190 L460 130 L490 130 L520 190 L560 190 L560 210 L40 210 Z" fill="#9aa5b4" stroke="#3a4452" stroke-width="2"/>
<rect x="40" y="120" width="520" height="10" fill="#f9c58f" opacity=".9"/>
<path d="M590 60 V190" stroke="#1c2430" stroke-width="1.5" marker-start="url(#ar)" marker-end="url(#ar)"/><text x="598" y="100" font-size="14" font-family="system-ui" fill="#1c2430" font-weight="700">D (nominal)</text>
<text x="598" y="128" font-size="13" font-family="system-ui" fill="#3a4452">D₁ = D − 1,0825·P</text><text x="598" y="156" font-size="13" font-family="system-ui" fill="#b35f00" font-weight="700">broca ≈ D − P</text><path d="M565 125 H592" stroke="#b35f00" stroke-width="2"/>
<path d="M160 228 H280" stroke="#3E63DD" stroke-width="2" marker-start="url(#ar)" marker-end="url(#ar)"/><text x="196" y="246" font-size="14" font-family="system-ui" fill="#3E63DD" font-weight="700">passo P</text>
<text x="48" y="30" font-size="13" font-family="system-ui" fill="#5a6575">corte da porca (furo roscado), perfil de 60°</text>
</svg><figcaption style="font-size:.85rem;color:#5a6575;margin-top:6px">A broca abre o furo um pouco acima do diâmetro menor D₁. O macho corta os filetes entre esse furo e o diâmetro nominal D.</figcaption></figure>'''

top = '''<div style="font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;line-height:1.65;color:#1c2430;max-width:860px;margin:0 auto">
<p>Qual broca usar antes do macho? É a dúvida mais comum da oficina, e a resposta errada custa caro: broca pequena quebra o macho dentro da peça, broca grande deixa a rosca espanando. A calculadora abaixo dá a <b>broca para macho</b> de roscas <b>métricas (grossa e fina), UNC, UNF e BSP</b>, para macho de corte e de laminação, com o passo, os diâmetros da norma e o diâmetro da barra para o cossinete.</p>
<p>Na segunda aba, ela faz o contrário: você mede um parafuso com o paquímetro e o pente de rosca, e ela diz <b>que rosca é essa</b>.</p>
<h2>Calculadora de furo para macho</h2>
'''

bottom = f'''
<h2>Como calcular a broca para macho</h2>
{svg}
<p>Para macho de corte, a regra de oficina é simples e vale para métrica grossa e fina:</p>
{F("<b>Broca = diâmetro nominal − passo</b> &nbsp;(d<sub>broca</sub> = D − P)")}
<p>Ela não é a conta exata do fundo da rosca, e é de propósito. O diâmetro menor básico da norma é D₁ = D − 1,0825·P (ISO 68-1). Furar um pouco acima disso deixa a rosca com cerca de 75% a 80% da altura do filete. Os ensaios mostram que, a partir daí, a resistência ao arrancamento quase não aumenta, mas o esforço no macho sobe muito. Por isso as tabelas de broca (como a DIN 336) seguem D − P.</p>
<h3>Macho de laminação</h3>
<p>O macho de laminação (ou de conformação) não tira cavaco: ele empurra o material, que escoa e forma os filetes. Por isso o furo é <b>maior</b>, perto de <b>D − 0,45·P</b>. Só funciona em material dúctil (aço de baixo carbono, inox austenítico, alumínio, latão). Em ferro fundido e aço duro, use macho de corte.</p>
<h3>Barra para cossinete</h3>
<p>Para fazer a rosca externa com cossinete, a barra fica um pouco abaixo do nominal, cerca de <b>D − 0,1·P</b>. Barra no diâmetro cheio força o cossinete e arranca a crista dos filetes.</p>

<h2>Exemplo resolvido: M12</h2>
<ol>
<li><b>Passo:</b> a M12 grossa tem passo de 1,75 mm (ISO 261).</li>
<li><b>Broca:</b> 12 − 1,75 = 10,25 mm → broca comercial de <b>{nf(b, 1)} mm</b> (a da DIN 336).</li>
<li><b>Diâmetro menor básico:</b> D₁ = 12 − 1,0825 × 1,75 = {nf(D1, 3)} mm. A broca de 10,2 está acima, então o macho não corta o fundo.</li>
<li><b>Diâmetro de flanco:</b> D₂ = 12 − 0,6495 × 1,75 = {nf(D2, 3)} mm (é nele que se mede a rosca com arames).</li>
<li><b>Porcentagem de rosca:</b> (12 − 10,2) ÷ (1,299 × 1,75) ≈ <b>{nf(pct(12, b, 1.75), 0)}%</b>. Com broca de 10,5 mm, cairia para {nf(pct(12, 10.5, 1.75), 0)}%, ainda aceitável em aço; com 9,8 mm, a broca ficaria abaixo de D₁ e o macho quebraria.</li>
</ol>

<h2>Tabela de broca para macho: rosca métrica grossa</h2>
{tM}
<h2>Tabela de broca para rosca métrica fina</h2>
{tMF}
<h2>Tabela de broca para rosca UNC e UNF</h2>
{tU}
<h2>Tabela de broca para rosca BSP (G)</h2>
{tG}

<h2>Cuidados na hora de rosquear</h2>
<ul>
<li><b>Profundidade do furo cego:</b> fure pelo menos 1,5 × D além do comprimento de rosca útil, ou o macho bate no fundo e quebra. Os primeiros filetes do macho são chanfrados e não formam rosca completa.</li>
<li><b>Lubrificação:</b> óleo de corte no aço e no inox; alumínio pede querosene ou óleo próprio; ferro fundido e latão podem ir a seco.</li>
<li><b>Macho manual (jogo de 3):</b> passe o 1, o 2 e o 3 na ordem. Volte meia volta a cada volta para quebrar o cavaco.</li>
<li><b>Rosca no alumínio e em chapa fina:</b> a rosca curta espana fácil. Use comprimento de rosca de pelo menos 1,5 a 2 × D, ou insira uma rosca postiça (helicoil).</li>
<li><b>Furo para rosca cônica</b> (R/BSPT, NPT) é diferente: o furo é menor, porque o macho cônico corta mais fundo à medida que avança. Esta calculadora cobre só as roscas paralelas.</li>
</ul>

<h2>Perguntas frequentes</h2>
<h3>Qual a broca para macho M8?</h3>
<p>Broca de 6,8 mm para a M8 grossa (passo 1,25). Para a M8 × 1 fina, 7 mm. Para macho de laminação, 7,4 mm.</p>
<h3>Qual a broca para macho M10?</h3>
<p>8,5 mm para a M10 grossa (passo 1,5). Para a M10 × 1,25 fina, 8,8 mm, e para a M10 × 1, 9 mm.</p>
<h3>Qual a broca para rosca 1/4" UNC?</h3>
<p>A 1/4"-20 UNC pede broca de 5,1 mm (ou 13/64"). A 1/4"-28 UNF pede 5,4 mm (a broca americana nº 3 dá quase o mesmo furo).</p>
<h3>Qual a broca para rosca BSP 1/2"?</h3>
<p>19 mm para a G 1/2 (14 fios por polegada). Para a G 1/4, 11,75 mm (na prática, 11,8).</p>
<h3>Como descobrir o passo de um parafuso sem pente de rosca?</h3>
<p>Meça com o paquímetro o comprimento de 10 filetes e divida por 10. Se der perto de 1,27 mm, 1,41 mm ou 1,59 mm, provavelmente é rosca em polegada (20, 18 ou 16 fios por polegada). Use a aba <b>Identificar uma rosca</b> da calculadora.</p>
<h3>Isso cai em concurso?</h3>
<p>Cai em Fabricação e Elementos de Máquinas: designação de roscas (M, UNC, BSP), passo, diâmetro de flanco, rosca de uma ou mais entradas e o avanço por volta (avanço = número de entradas × passo).</p>

<p style="font-size:.85rem;color:#5a6575;border-top:1px solid #dde3ec;padding-top:12px;margin-top:28px">Valores de referência calculados pelo perfil básico das normas ISO 68-1, ISO 261, ASME B1.1 e ISO 228-1. Em peças críticas, siga a recomendação do fabricante do macho. Treine nas <a href="/simulados/questoes-de-fabricacao-e-soldagem/">questões de Fabricação e Soldagem</a> e nas <a href="/simulados/questoes-de-elementos-de-maquinas/">questões de Elementos de Máquinas</a>, e calcule o aperto do parafuso na <a href="/calculadoras/torque-de-aperto-de-parafusos/">calculadora de torque de aperto</a>.</p>
</div>'''

out = '/home/claude/site_src/posts/post-furo-macho-roscas.html'
open(out, 'w', encoding='utf-8').write(top + open(os.path.join(AQUI, 'tool.html'), encoding='utf-8').read() + bottom)
print('ok', b, nf(D1, 3), nf(D2, 3), nf(pct(12, b, 1.75), 0))
