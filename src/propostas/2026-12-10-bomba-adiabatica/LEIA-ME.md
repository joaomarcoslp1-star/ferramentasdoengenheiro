# Proposta: questão resolvida de bomba adiabática (10/12/2026)
Aguardando o OK do usuário. Não está no build.

Motivo: consultas no Search Console com o enunciado colado ("uma bomba adiabática deve ser usada para comprimir água líquida saturada a 10 kPa...", posição 25).
Enunciado e resolução próprios; números conferidos com IAPWS-IF97 (iapws): h1 = 191,81 kJ/kg, h2s = 196,85 kJ/kg, v1 = 0,0010103 m³/kg.

Para publicar:
1. Acrescentar a função de fig_bomba.py a FIGS em site_src/exer/figs.py (chave "bomba").
2. Acrescentar '/simulados/questoes-de-termodinamica/': 'lista de questões de Termodinâmica' a TOOLN em site_src/exer/gen_ex.py.
3. Acrescentar o conteúdo de exercicio.json ao fim de site_src/exer/exercicios.json.
4. python3 site_src/exer/gen_ex.py --capas ; publicar.sh "mensagem".
URL final: /exercicios/questao-bomba-adiabatica-agua-liquida-saturada-10-kpa/

Atenção ao publicar: o gen_ex.py sempre põe o bloco de vídeo (/ig/ex-<id>/reel.mp4). Ou se grava o vídeo (skill video-concurso-3d), ou se faz o bloco aparecer só quando o reel existe. preview.png mostra como a página fica.
