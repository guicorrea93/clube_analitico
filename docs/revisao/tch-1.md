# Revisão: Tchecoslováquia (`tch-1`) — 4ª rodada, 03/12/2026 (grupo EUC)

**Resumo.** Campeão e vice das 67 edições oficiais batem com a Wikipédia tcheca (1948 não oficial, certo), e 2.287 de 2.289
placares de 13 temporadas batem com a Wikipédia alemã (os 2 restantes são inversões da própria coleta, sustentadas pelas
tabelas). Achados: falta o desempate de 1961/62 (e a tabela da RSSSF trocou dois nomes), não há artilheiros e 48 clubes
estão sem escudo. 4 achados: 1 médio, 2 baixos, 1 não-é-erro.

Fontes da coleta: Wikipédia em inglês (matriz, base) e RSSSF (tabelas). Fontes da revisão: Wikipédia tcheca e alemã, RSSSF csfr92.

## A. Edições e títulos
- 68 edições (1925 a 1992/93, com o Protetorado; 1948 "não oficial"). Campeão e vice das 67 oficiais contra
  https://cs.wikipedia.org/wiki/Fotbalová_liga_Československa ("Historie vítězů"): **67/67** (`revisao/EUC/cs_campeoes.py`).
- Títulos no painel: Sparta 21, Slavia 13, Dukla 11, Slovan 8, Trnava 5, Baník 3… iguais à lista tcheca (1948 sem título; a
  ficha gerada conta Slavia 14 porque soma 1948, mas o painel mostra 13).
- 1945/46 (grupos e final) e a ordem final: certos.

## B. Classificação
- Punições 1964/65 (Sparta -2) e 1968/69 (Dukla B. Bystrica -2): sem contraprova (cs wiki não mostra); mantidas.
- 1975/76: 6º e 7º empatados (Inter e Zbrojovka, 31 pontos, saldo +7); a de wiki (que cita csfotbal.cz) põe a Zbrojovka em 6º,
  a RSSSF e a en wiki o Inter. Fica como está (2 x 1).
- 1961/62: ordem certa (Sparta 11º, Žilina 12º e rebaixado), mas **falta o jogo que decidiu (TCH1-001)**.
- 1992/93 sem rebaixados (separação): certo.

## C. Jogos
- Sem datas nem rodadas (limite da fonte; a Corrida não anda): nenhuma fonte com datas encontrada (csfotbal.cz não respondeu).
- Placares contra a Kreuztabelle da Wikipédia alemã: 1928/29, 1929/30, 1935/36, 1946/47, 1954, 1957/58, 1960/61, 1965/66,
  1969/70, 1975/76, 1984/85, 1989/90, 1991/92 — **2.287 de 2.289 iguais**. Os 2: Bohemians x Dukla 1960/61 e Petržalka x Sparta
  1984/85, que a coleta inverteu para fechar com as tabelas; a de wiki dá a versão da matriz, mas as duas tabelas sustentam a
  inversão (**TCH1-004**, não é erro). Sem amostra dos anos 1940 do Protetorado e de 1925/26 (a de wiki não tem a matriz).
- Varredura: só "Grupo Grupo" em 1945/46 (cosmético, já conhecido).

## D. Artilheiros
- **Nenhum** nas 68 edições; a cs wiki e a de wiki trazem (TCH1-002).

## E. Clubes e escudos
- 66 clubes; os 15 eslovacos com país Eslováquia, Rusj Užhorod Ucrânia, o resto Tchéquia: certo. Mesmo cadastro do cze-1 para
  os 18 que jogaram as duas (Sparta, Slavia, Dukla, Baník, Bohemians…): certo. Trocas de nome da era comunista (Spartak Sokolovo,
  Dynamo Praha, ÚDA/ATK, NV Bratislava, ČH Bratislava = Inter…) conferidas nos nomes_fonte: certas.
- Erro de casamento: a linha "Dynamo Zilina" da RSSSF virou apelido do Sparta em clube_nome (TCH1-001). Verificado em todas as
  temporadas (`revisao/EUC/tch_pares.py`): só esse caso.
- Dukla histórico x Příbram x FK Dukla de hoje: separados, coerente com a regra do plano (mudança de cidade/refundação).
  DFC Prag em dois cadastros e escudo do Dukla: já registrados (CL4-015, CL4-032).
- **Escudos: 18 de 66**; faltam todos os eslovacos, inclusive Slovan (8 títulos) e Trnava (5): **TCH1-003**.

## F. Painel (site)
- Telas: História/Pódio (títulos certos, 1948 sem título), Classificação. "de 1925 a hoje": já registrado (PN4-010).

## Perguntas ao Guilherme
- Nenhuma nova.

Data: 03/12/2026.
