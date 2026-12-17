# Proposta: questão resolvida de óleo em tubo horizontal, escoamento laminar (17/12/2026)
Aguardando o OK do usuário. Não está no build.

Motivo: consulta no Search Console com o enunciado colado ("óleo ν = 0,00005 m²/s ... tubo de aço horizontal", 4 impressões, posição 16,8, caindo na lista de Mecânica dos Fluidos).
Enunciado e números próprios. Conferido em Python: V = 1,019 m/s, Re = 1.019, f = 0,0628, hf = 6,65 m, Δp = 58.671 Pa (Darcy e Hagen-Poiseuille dão o mesmo). Pegadinhas: Blasius 52,2 kPa, Fanning 14,7 kPa, f = 32/Re 29,3 kPa, hf lido como kPa 6,6.

Para publicar:
1. Acrescentar a função de fig_oleo.py a FIGS em site_src/exer/figs.py (chave "oleo").
2. Acrescentar '/simulados/questoes-de-mecanica-dos-fluidos/': 'lista de questões de Mecânica dos Fluidos' a TOOLN em site_src/exer/gen_ex.py.
3. Acrescentar o conteúdo de exercicio.json ao fim de site_src/exer/exercicios.json (já vem com sem_video: true).
4. Gerar só a capa dele (template COVER do gen_ex.py), python3 site_src/exer/gen_ex.py ; publicar.sh "mensagem".
URL final: /exercicios/questao-oleo-tubo-horizontal-escoamento-laminar-perda-de-carga/
preview.png mostra como a página fica.
