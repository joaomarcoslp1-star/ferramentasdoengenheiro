# -*- coding: utf-8 -*-
"""Página /revisao-final-transpetro-engenharia-mecanica/ (04/12/2026): revisão de véspera da prova Transpetro de 06/12."""
import sys

PATH = "/revisao-final-transpetro-engenharia-mecanica/"
ORDEM = [("Termodinâmica", [1, 6, 8, 9]), ("Ciclos de Potência", [0, 3, 4, 5]), ("Mecânica dos Fluidos", [3, 4, 7, 8]),
         ("Máquinas de Fluxo", [0, 3, 4]), ("Transferência de Calor", [2, 5, 6, 7]), ("Resistência dos Materiais", [2, 4, 6, 7]),
         ("Elementos de Máquinas", [0, 1, 5]), ("Dinâmica", [4, 5, 8]), ("Vibrações", [0, 2, 3]), ("Motores de Combustão", [0, 1, 3]),
         ("Materiais e Tratamentos Térmicos", [2, 3]), ("Fabricação e Soldagem", [0, 3]), ("Corrosão", [0, 1]),
         ("Eletrotécnica", [3, 4, 6]), ("Estatística", [5, 7, 8]), ("Segurança e NRs", [2, 3, 6])]


def build(B):
    sys.path.insert(0, f"{B.SRC}/questoes")
    from resumos import RESUMOS
    from resumos_v2 import RV2
    from materias import MATERIAS, res_slug
    import resumos_build as RB
    fx_all = []
    for mat, idx in ORDEM:
        for i in idx: fx_all.append(RV2[mat]["fx"][i][1])
    htm = iter(RB.tex_batch(fx_all))
    secs = []
    for mat, idx in ORDEM:
        r = RESUMOS[mat]; m = MATERIAS[mat]; cor = r["cor"]
        cards = "".join(f'<div class="fxc"><div class="n">{RV2[mat]["fx"][i][0].lstrip("*")}</div><div class="f">{next(htm)}</div><div class="o">{RV2[mat]["fx"][i][2]}</div></div>' for i in idx)
        peg = "".join(f"<li>{p}</li>" for p in r["pegadinhas"][:2])
        secs.append(f'<section class="rv" style="--c:{cor}"><h2>{mat}</h2><div class="fxg">{cards}</div>'
                    f'<p class="pg"><b>Pegadinhas:</b></p><ul>{peg}</ul>'
                    f'<p class="lk"><a href="/resumos/{res_slug(m["slug"])}/">Resumo completo com figuras</a> · <a href="/simulados/{m["slug"]}/">Questões de {mat} com resolução</a></p></section>')
    css = """<link rel="stylesheet" href="/assets/katex/katex.min.css"><style>
.rv{border-left:6px solid var(--c);padding:2px 0 6px 16px;margin:26px 0}
.rv h2{margin:0 0 10px}.rv ul{margin:4px 0 6px;padding-left:20px}.rv .pg{margin:12px 0 2px}.rv .lk{font-size:.92rem}
.fxg{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:10px}
.fxc{border:1px solid #dde3ea;border-top:4px solid var(--c);border-radius:10px;padding:10px 12px 9px;background:#fff}
.fxc .n{font-weight:800;font-size:.8rem;color:#0f2742}.fxc .f{font-size:1.1rem;text-align:center;overflow-x:auto;overflow-y:hidden}.fxc .f .katex-display{margin:.35em 0}
.fxc .o{font-size:.8rem;color:#5a6575;line-height:1.35}
.box{background:#fff7ec;border:1px solid #f3c58f;border-radius:14px;padding:14px 18px;margin:14px 0}
.toc{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 4px}.toc a{font-size:.85rem;border:1px solid #dde3ea;border-radius:999px;padding:4px 10px;text-decoration:none;color:#0f2742}
@media print{.toc,.box{display:none}}
</style>"""
    toc = "".join(f'<a href="#r{i}">{mat}</a>' for i, (mat, _) in enumerate(ORDEM))
    secs = [s.replace('<section class="rv"', f'<section id="r{i}" class="rv"', 1) for i, s in enumerate(secs)]
    body = f"""{css}<div class="wrap"><nav class="crumb"><a href="/">Início</a> › <a href="/resumos/">Resumos</a></nav>
<h1>Revisão final Transpetro 2026: Engenharia Mecânica</h1>
<p>A prova da Transpetro é no <b>domingo, 06/12/2026</b> (Cesgranrio). Esta página junta, numa leitura só, as fórmulas que mais aparecem em cada assunto do edital de Engenharia Mecânica e as pegadinhas mais comuns. Dá para revisar tudo em cerca de 40 minutos.</p>
<div class="box"><b>Como a prova funciona:</b> 70 questões em 4h30, sendo 50 de Conhecimentos Específicos e 20 de Português e Inglês. É eliminado quem fizer menos de 50% em Específicos. Na média, são uns 3,8 minutos por questão: resolva primeiro as que você sabe, marque as longas e volte nelas no fim. Antes de marcar, confira as unidades (kPa × Pa, mm × m, rpm × rad/s), que é onde a banca esconde as alternativas erradas.</div>
<p><b>Ir direto para:</b></p><div class="toc">{toc}</div>
{"".join(secs)}
<h2>Última volta</h2>
<p>Quer testar o ritmo? Faça o <a href="/simulados/engenharia-mecanica-petrobras/"><b>simulado completo de Engenharia Mecânica</b></a>, cronometrado, ou procure um assunto específico na <a href="/busca/">busca de questões</a>. As questões do site são inéditas, feitas para treino, e não têm vínculo com a Cesgranrio ou a Transpetro.</p>
<p><b>Já saiu:</b> a <a href="/resolucao-transpetro-2026-engenharia-mecanica/">resolução comentada da prova de Engenharia Mecânica</a>, com gabarito e pontos de recurso.</p>
<p><b>Boa prova!</b></p></div>"""
    title = "Revisão final Transpetro 2026: Engenharia Mecânica (fórmulas e pegadinhas)"
    desc = "Revisão de véspera para a prova da Transpetro de 06/12/2026, Engenharia Mecânica: as fórmulas que mais caem em cada assunto do edital e as pegadinhas da Cesgranrio."
    B.write(PATH, B.layout(path=PATH, title=title, desc=desc, body=body, active="/resumos/"))
    return [(PATH, B.TODAY)]
