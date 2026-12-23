# Revisão: Trofeo de Campeones (`arg-trofeo-campeones`)

Data: 23/12/2026 (1ª revisão; prefixo ARGTC). Agente dono: coleta América do Sul. Pacote revisado: commit `b3df63f7`
(`git log --oneline -1 -- data/coleta/arg-trofeo-campeones/pacote`). Ainda fora do banco e do site.

**Resumo.** 8 edições, 9 jogos (2019-2026): os 7 campeões e vices certos, 2020 sem campeão nem vice (D-31), e os 9 jogos
batem com a Wikipédia es; 2019-2025 também com a lista da en e 2026 com a ficha da Liga Profesional. Achados: 5 baixos (o
Boca fora dos participantes de 2020, o "1º colocado" de 2020 na carga, o local na observação, o texto da competição, os
artilheiros de 2026 de fonte única). Nenhuma pergunta.

## A. Edições e títulos
- 2019 Racing 2-0 Tigre (14/12/2019, Mar del Plata); 2021 River 4-0 Colón; 2022 semifinal Tigre 2-3 Racing e final Boca
  1-2 Racing, as duas com prorrogação (2-2 e 1-1 nos 90 min); 2023 River 2-0 Rosario Central; 2024 Estudiantes 3-0 Vélez;
  2025 Estudiantes 2-1 Platense (San Nicolás); 2026 River 4-0 Belgrano (19/12/2026, Kempes): data, placar e local 9 de 9
  com a es; 2021-2025 também com a en; 2026 com a LPF (a coleta usou a es; a LPF é a 2ª fonte).
- 2020: semifinal Banfield 2-3 River (22/02/2023, Kempes) e a final Boca x River "Cancelado" (es); a en diz "not held". Sem
  campeão nem vice no pacote (D-31): certo. Mas o Boca, classificado direto à final, não está entre os participantes
  (num_clubes 2) → **ARGTC-001**; e a classificação põe o River em 1º → **ARGTC-002** (para conferir na carga).
- A es conta a de 2019 (Superliga) como a 1ª edição e a de 2020 como a "II edición": 2019 na mesma competição está certo.
- Ano da edição = ano do troféu: certo (2020 jogada em 2023). Nenhuma edição sem jogo.

## B. Classificação
- Campeão 1º e vice 2º nas 7 com campeão; em 2022, Tigre 3º (semifinal). Ok.

## C. Jogos
- Local: os 9 batem com a es; os 8 da RSSSF ficam só na observação; o de 2026 (Wikipédia) está nas colunas, certo
  ("Estadio Mario Alberto Kempes", "Córdoba": a quebra na última vírgula funcionou) → **ARGTC-003**.
- A ESPN (`arg.supercopa`) não tem o Trofeo.
- Varredura (`revisao/ARGCL/varredura_pacote.py`): nada. Teste de carga: OK nos dois (banco de teste apagado). Nenhum jogo em dobro com a arg-1 (pacote e banco; `revisao/ARGCL/duplica_arg1_saida.txt`).

## D. Gols e artilheiros
- Só 2026 tem autores (Wikipédia): a ficha da LPF confere os 4 (o texto da mesma página troca Correa por Andrada) →
  **ARGTC-005** (D-75).

## E. Clubes
- 11 clubes, nenhum novo: todos no banco com o mesmo nome, cidade e região, país ARG e jogos na arg-1; nenhum homônimo nos pacotes de outros países.

## F. Painel
- Não está no banco nem no site (https://clubeanalitico.pages.dev/dados/arg-trofeo-campeones.js devolve a página inicial).
- Texto da competição (2025 e 2026 entre Apertura e Clausura) → **ARGTC-004**.

## Fontes
- https://es.wikipedia.org/wiki/Trofeo_de_Campeones_de_la_Liga_Profesional_2020 a 2026 e
  https://es.wikipedia.org/wiki/Trofeo_de_Campeones_de_la_Superliga_Argentina ;
  https://en.wikipedia.org/wiki/Trofeo_de_Campeones_de_la_Liga_Profesional ;
  https://www.ligaprofesional.ar/notas/trofeo-de-campeones/2026/12/19/todo-sobre-el-trofeo-de-campeones-3/ (cache em
  data/cache/revisao/ARGSC/).
