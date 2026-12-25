# 3ª divisão boliviana (Copa Bolivia) — coleta de dados

Gerado por `python coleta/bol-3/importar.py`. Pacote em `data/coleta/bol-3/pacote/`.

**Escopo (A, ok do Guilherme, 22/12/2026):** o 3º nível nacional boliviano, a Copa Bolivia de 2012 a 2016. **Edições:** 5, uma por título da lista da RSSSF (`bolcuphist.html`, seção "Copa Bolivia" que vem depois da Nacional B). A Copa Bolivia juntava os vices das 9 ligas departamentais (e, em alguns anos, o vice do Torneo Nacional Interprovincial, os 3ºs de La Paz e Santa Cruz e convidados), em dois grupos e mata-mata; os primeiros subiam à Nacional B. Fora: o Torneo Nacional Interprovincial (2011-2019, rota paralela dos clubes de província), as ligas departamentais (Primera A) e a "Copa Bolivia" de 1976-2002 da mesma página (copa da liga da 1ª divisão, depois Copa Aerosur).

**Fontes:** RSSSF (seção da Copa Bolivia das páginas anuais em `data/coleta/bol-1/rsssf/`, 2013 a 2016): os jogos de 2013, o 3º lugar e a final de 2014 e as tabelas publicadas (conferência). Wikipédia em espanhol (`data/coleta/bol-3/wikipedia/`, páginas "Copa Bolivia <ano>"): os jogos de 2012 (a RSSSF não tem a edição) e os dos grupos de 2014 e 2015 (a RSSSF só tem as tabelas); a ficha é a segunda fonte do campeão e do vice. 2016 só com as tabelas dos grupos (nenhuma das duas tem os jogos).

**Clubes:** a identidade segue a da bol-2 e a da bol-1 (`coleta/bol-2/clubes_bol2.py`, `coleta/bol-1/clubes_bol.py`); os clubes que só jogaram a Copa Bolivia estão em `coleta/bol-3/clubes_bol3.py` (com as decisões de identidade). Nomes genéricos ("Universitario") com o departamento pelo grupo.

**Regras:** o placar é o da RSSSF (e o da Wikipédia onde ela é a fonte). O jogo do 3º lugar é a fase "Disputa do 3º lugar" (em 2013 o vencedor também subiu à Nacional B). A classificação é a calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista ficam em 1º e 2º. Pontos por vitória: 3.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 2012 | 12 | 34 (34) | 118 | 0 | 1 / 1 | Real Trópico | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013 | 12 | 34 (34) | 111 | 2 | 2 / 0 | ABB | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014 | 12 | 32 (32) | 106 | 0 | 2 / 2 | El Torno FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015 | 13 | 36 (36) | 154 | 0 | 2 / 1 | Royal Pari | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016 | 10 | 0 (0) | 0 | 0 | 2 / 0 | Destroyers | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 2012

- Jogos da Wikipédia em espanhol (a RSSSF não tem a Copa Bolivia de 2012): dois grupos, semifinais, 3º lugar e final; as rodadas da fase final só em negrito na página.
- Enrique Happ e Emilio Alave: 1 gol de diferença entre a tabela e os jogos (o jogo entre os dois, provavelmente; a página não diz qual).
- campeão: o Real Trópico de Entre Ríos, que comprou a franquia da Escuela de Fútbol Enrique Happ (Cochabamba) e jogou com o nome "Enrique Happ Real Trópico" (Wikipédia em espanhol, Copa Bolivia 2012): outro clube pela D-29 a 2 (BOL3-002)
- tabela publicada x jogos — wiki-es_2012:146: Real Trópico tabela [5, 3, 1, 1, 12, 7] jogos [5, 3, 1, 1, 12, 6] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2012:146: Emilio Alave tabela [5, 1, 1, 3, 8, 15] jogos [5, 1, 1, 3, 7, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2013

- Jogos da RSSSF (grupos em Tarija e Guayaramerín, semifinais, 3º lugar e final).
- os 3 primeiros subiram à Nacional B 2013/14: o Calleja, 3º, ganhou a disputa do 3º lugar (BOL3-001)

### 2014

- Grupos da Wikipédia em espanhol (a RSSSF só tem as tabelas); 3º lugar e final da RSSSF.
- A tabela da Serie B da Wikipédia tem erros (Atlético Bermejo 5 vitórias, 10-1; Ramiro Castillo 14 gols sofridos); a da RSSSF fecha com os jogos, menos o Stormers (1 gol a mais pró e contra nos jogos).
- tabela publicada x jogos — bol2014:935: Stormers tabela [5, 3, 0, 2, 9, 5] jogos [5, 3, 0, 2, 10, 6] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014:114: Atlético Bermejo tabela [5, 5, 0, 0, 10, 1] jogos [5, 4, 0, 1, 11, 6] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014:114: Ramiro Castillo tabela [5, 3, 0, 2, 15, 14] jogos [5, 3, 0, 2, 15, 4] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014:114: Stormers tabela [5, 3, 0, 2, 8, 7] jogos [5, 3, 0, 2, 10, 6] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2014:114: Emilio Alave tabela [5, 0, 1, 4, 3, 13] jogos [5, 0, 1, 4, 3, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2015

- Grupos da Wikipédia em espanhol (a RSSSF só tem as tabelas). O 3º lugar e a final foram cancelados: os dois primeiros de cada série subiram à Nacional B e o Royal Pari foi declarado campeão pelo saldo de gols.
- A tabela da Serie B da Wikipédia dá 13 gols sofridos ao Deportivo Tiluchi; a da RSSSF (11) fecha com os jogos.
- D-208 A (23/12/2026): o campeão declarado fica, com a nota do cancelamento na edição.
- o 3º lugar e a final foram cancelados ("organisatorial problems") e a RSSSF dá o campeão como declarado (Royal Pari Sión "declared champions on better goal difference", bol2015); o artigo da Wikipédia em espanhol "Copa Bolivia de Ascenso" diz "Solo ganadores por zonas, sin campeón general", mas o mesmo artigo conta 1 título ao Royal Pari e 1 ao Destroyers. D-208 A (23/12/2026): campeão declarado, com esta nota; os primeiros de cada série subiram à Nacional B 2015/16
- tabela publicada x jogos — wiki-es_2015:390: Deportivo Tiluchi tabela [5, 1, 1, 3, 9, 13] jogos [5, 1, 1, 3, 9, 11] — a outra tabela publicada (bol2015) fecha com os jogos: o erro é desta tabela
- corrigido — Guaraní de Sucre x Ramiro Castillo (2015-09-28): placar invertido na Wikipédia (1-3): as tabelas da RSSSF e da própria página só fecham com Guaraní 3-1 Ramiro Castillo
- corrigido — Deportivo Kivón x 23 de Marzo (2015-10-06): a Wikipédia dá o jogo da rodada 4 em 07/10, o dia da rodada 5 dos dois clubes; os outros jogos da rodada 4 são de 06/10 (BOL3-005)

### 2016

- Só as tabelas dos grupos (nem a RSSSF nem a Wikipédia têm os jogos): os números delas entram na campanha. O 3º lugar e a final foram cancelados: o Destroyers foi declarado campeão pela campanha melhor que a do Always Ready.
- D-208 A (23/12/2026): o campeão declarado fica, com a nota do cancelamento na edição. Jogos: o jornal Los Tiempos tem alguns (BOL3-006), não procurados ainda.
- o 3º lugar e a final foram cancelados ("organisatorial problems") e a RSSSF dá o campeão como declarado (Destroyers "declared champions on better record than Always Ready", bol2016); o artigo da Wikipédia em espanhol "Copa Bolivia de Ascenso" diz "Solo ganadores por zonas, sin campeón general", mas o mesmo artigo conta 1 título ao Royal Pari e 1 ao Destroyers. D-208 A (23/12/2026): campeão declarado, com esta nota; os primeiros de cada série subiram à Copa Simón Bolívar 2016/17 (a Nacional B acabou em 2016); só as tabelas dos dois grupos (nenhuma fonte tem os jogos)
- fases só com a tabela publicada (sem os jogos): Fase única A (bol2016:978); Fase única B (bol2016:985): os números delas entram na campanha da classificação

