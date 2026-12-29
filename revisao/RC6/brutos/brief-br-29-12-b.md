# Reconferência Brasil (29/12/2026, 2ª): partes A, B e C (a8310fbb2, cc0068f54, fa589a5a9)

Leia e siga à RISCA o arquivo C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\revisao\RC5\brief-reconf5.md, com
<G> = o grupo da sua tarefa, MAS com estas trocas (hoje é 29/12/2026). Faça o trabalho VOCÊ MESMO, sem lançar subagentes. Use
nomes de arquivo temporário próprios (nunca x.txt em C:\tmp ou no Temp).

- SCRATCH = C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad
- Pastas: entrada SCRATCH/RC6/abertos_<G>.csv; saídas SCRATCH/RC6/reconf_<G>.csv e SCRATCH/RC6/novos_<G>.csv (ids provisórios
  <G>-N01...); scripts e saídas pequenas em projeto/revisao/RC6/<G>/ (crie; "projeto" =
  C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico; NUNCA crie uma pasta "projeto" dentro do repositório). Cache:
  reaproveite antes revisao/RC6/BR11..BR15/, revisao/BRA, BRB, BRC (json do Futebol Nacional e da Bola n@ Área) e
  data/cache/revisao/; o novo vai em data/cache/revisao/RC6/<G>/. DISCO quase cheio: não crie bancos de teste; no fim, apague
  SCRATCH/RC6/<G>/, deixando só os CSVs (e o arquivo de decisões, se houver).
- **Revise o pacote NO COMMIT fa589a5a9** (`git show fa589a5a9:data/coleta/<slug>/pacote/<arquivo>.csv`), não o disco.
  **Base da regressão = o que está no site: 6121ddd97** (`git show 6121ddd97:...`). Para bra-rn-1 e bra-ro-1 a base no site é
  dfd9b513 (elas não foram recarregadas pelo 6121ddd97); compare também com 6121ddd97.
- O que a coleta diz ter feito: as seções do fim de docs/coleta/pedidos.md: a da parte A (a8310fbb2: datas do recado de 26/12,
  D-245 e D-246, e RC5-360/367), a da parte B (cc0068f54: o parecer de 29/12 e o resto do recado de 26/12) e "Parecer da revisão
  de 29/12 e resto do recado de 26/12 (Brasil): parte C, código e cadastro comuns" (fa589a5a9: RC5-014, D-247 e RC5-260 na ordem
  da classificação dos 26 estaduais; D-187 Real Brasília no DF, Série D e Copa; D-192 Intercap; BRTO1-006 Paraíso do Tocantins;
  RC5-142 Toledo FC e Maringá FC; RC5-146 autores do SP; BRAP1-011; RC5-380, 311 observações com parêntese; BRAMG1-009 nomes;
  BRC-001 AL 2025 Igaci). Não feitos: BRDF1-013, BRMS1-007, BRRR1-007, BRRO1-010, RC5-242 (rótulos de tabelas repetidas),
  RC5-357, BRRN1-009: confira só se o motivo é verdadeiro. O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, seções
  "Agente 2, coleta Brasil (29/12)" e o recado junto de 29/12. Decisões: docs/revisao/decisoes-guilherme.md (D-01 a D-261; em
  especial D-07, D-15, D-59, D-75, D-187, D-192, D-228, D-245, D-246, D-247, D-256).
- Regressão: toda mudança contra a base tem de ser explicada por um id, uma decisão ou pelo recado. Campeões, vices, pódios e
  rebaixados que mudaram (cada um com id ou decisão: liste todos); jogos que entraram ou saíram; punições; datas; nenhum jogo certo
  sumido; nenhum clube com 2 jogos no mesmo dia novo; partida_id que mudaram de jogo (a coleta diz: só AP 1975, 6 jogos).
- No fim, diga por liga se pode ser recarregada pelo fa589a5a9 (só altos abertos e regressões impedem).

## Grupos
- **BR16:** os estaduais antigos e as nacionais: bra-sc-1, sp-1, pa-1, al-1, am-1, ba-1, go-1, mg-1, pe-1, pr-1, rs-1, rj-1,
  ce-1, mt-1, bra-sp-2, bra-serie-c, bra-serie-d, bra-copa-do-brasil (os ids de abertos_BR16.csv). Em especial: RC5-146 (SP, os
  autores com "/" e "e": +454 gols; amostra contra a página), RC5-142 (PR 1980 e 1996), BRAMG1-009 (MG), BRC-001 (AL 2025: o
  Igaci perde os 7 jogos por W.O. e entra em 8º, rebaixado; a seletiva da Copa do Brasil como "Torneio extra"), D-192 (Série C
  1995 Intercap), +216 gols na Série C.
- **BR17:** bra-rn-1, bra-pb-1, bra-ma-1 (abertos_BR17.csv). Em especial: RC5-360 (RN 1950: o +1 do ABC voltou, 20 a 19?).
- **BR18:** bra-se-1, bra-df-1, bra-ms-1 (abertos_BR18.csv). Em especial: D-187 (um cadastro só "Real Brasília", 3228, no DF,
  na Série D e na Copa; o vice do DF de 1999 e 2008 só muda de nome).
- **BR19:** bra-rr-1, bra-ro-1, bra-pi-1, bra-ac-1, bra-es-1, bra-to-1, bra-ap-1 (abertos_BR19.csv). Em especial: RC5-367 (RO
  2003: o -3 do CFA saiu?), BRTO1-006 (Paraíso do Tocantins), BRAP1-011 (AP 1975 São José 1-1 Trem de 26/10, do FN; os 6 ids
  que mudaram).
- **BR20 (código comum, todas as 27):** RC5-014, RC5-260 e a D-247 na ordem da classificação (os pontos da última fase só ordenam
  quem chegou à fase final; quem caiu antes fica pela campanha em pontos por jogo, depois saldo e gols pró por jogo): confira os
  casos pedidos (MS 2000 Taveirópolis 9º e CENE 10º; MS 2008 Rio Verde 14º e Aquidauanense 15º; RO 2020 Barcelona 8º e Guaporé
  11º; CE 2004 Limoeiro 3º) e uma amostra grande de outras edições contra as tabelas da página; e RC5-380 (311 observações com
  parêntese aberto viraram 0: amostra de 30, nenhuma nota cortada nem com sentido perdido). E a **PERGUNTA ao Guilherme** (escreva
  em SCRATCH/RC6/decisoes_BR20.md, formato "### BR20-D1 título", Hoje, Opções A/B, Prova com URL, Recomendação, Ids): a D-247
  vale também para o VICE? A coleta manteve o vice calculado (o 2º da tabela) pela ordem de antes. Com a ordem nova mudariam 4
  vices: MT 1942 Paulistano-MT -> Mixto; PB 1943 Felipeia -> 19 de Março; PR 1926 Coritiba -> Athletico-PR; SE 1999 Coritiba-SE ->
  Lagartense; e em outras 8 edições o vice deixaria de bater com o da Wikipédia: AM 1968 e 2005, BA 1980, CE 2003, GO 1967, RJ
  2003, RN 1945 e SC 2010. Para cada uma das 12, veja nas fontes (página da RSSSF, Futebol Nacional, Wikipédia, Bola n@ Área)
  quem é o vice e por quê (final, fase final, tabela geral), e diga a regra que acerta mais (ex.: o vice é sempre quem a fonte
  dá; a D-247 só ordena do 3º para baixo, ou só os eliminados antes da fase final).
