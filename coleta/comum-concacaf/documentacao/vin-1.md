# Campeonato Vicentino (`vin-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/vin-1/pacote/`, do código `coleta/vin-1/` e do relatório `docs/coleta/vin-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 18, de 1961 a 2026; 2 sem jogos.
- **Jogos:** 839 (821 com placar); **gols:** 3030; **gols com autor:** 229 (8%); **cartões:** 0.
- **Clubes:** 35; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 18 edições; **tabelas publicadas guardadas para conferência:** 201 linhas.
- **No banco:** sim; **último commit do pacote:** b4f244c8.
- **Observação da competição:** Campeonato nacional de clubes de São Vicente e Granadinas (Premier Division) de 1961 a 2026, uma edição por título (16 títulos: a lista de campeões da RSSSF, com 2003/04 e 2004/05 pela imprensa da época e sem a 2005/06, que é a liga de 2004/05), e os campeonatos de 2007/08 e 2020/21, abandonados sem campeão. Os campeonatos regionais da mesma lista ficam de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de São Vicente e Granadinas (vin-1), uma por título do campeonato nacional de clubes, como na lista
da RSSSF (tabless/stvinchamp.html, "National Club Championship", 17 títulos de 1961 a 2026). Escopo aprovado pelo Guilherme
em 16/12/2026 (opção A):

- os títulos e os dois campeonatos abandonados (2007/08 e 2020/21), com os jogos da página e sem campeão;
- 1961 e 2012 só com o campeão (sem página, ou a página só diz o campeão); "not known" e "not held" sem edição;
- de cada página só o campeonato nacional (Premier Division; 1998/99 o "Hairoun Club Championship"); os campeonatos
  regionais, a 1ª e a 2ª divisões e as copas ficam de fora.

Decisões do Guilherme de 16/12/2026 (revisão de 16/12, docs/revisao/vin-1.md):
- D-143 A (VIN1-001): a lista da RSSSF dá 2003/04 ao Hope, 2004/05 ao Samba e 2005/06 ao Hope, mas pela imprensa da época
  (Searchlight) são dois campeonatos: 2003/04 = a "2004 Guinness National Club Championship" (fev. a abr. de 2004), campeão
  Samba, vice Hope, com a final de 30/04/2004; 2004/05 = a 1ª National League (nov/2004 a fev/2005), campeão Hope, vice
  System 3, com a tabela final e a grade do 1º turno da stvin06 e os jogos do System 3 da stvin03 (a "System 3 National
  League 2003/04" da página, que é esta liga, com as datas um ano antes). A 2005/06 sai (16 títulos);
- D-144 A (VIN1-005): 2014/15 com os 77 jogos do ogol (cache da coleta, data/cache/ogol-vin-1/78880.json).
```

**Edições:** 18, uma por título do campeonato nacional (16 títulos de 1961 a 2026: a lista de campeões da RSSSF, `stvinchamp.html`, com 2003/04 e 2004/05 pela imprensa da época e sem a 2005/06, D-143; os anos "not known" e "not held" sem edição), e os campeonatos de 2007/08 e 2020/21, abandonados sem campeão. Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página só o campeonato nacional (Premier Division); os campeonatos regionais da lista, a 1ª e a 2ª divisões e as copas ficam de fora.

**Clubes:** nomes e identidades no começo de `coleta/vin-1/clubes_vin.py` (sem os nomes de patrocinador: Nemwil Hope International = Hope International, Universal Mufflers Samba = Samba...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 7.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (11): 1961, 1998/99, 2003/04, 2004/05, 2009/10, 2010/11, 2012, 2013/14, 2014/15, 2016, 2018/19.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 1 | 3 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 4 | 96 | 69% | 0% | 0% | 1% | 1% | 0% | 4% | 0.0 |
| 2010s | 8 | 468 | 96% | 0% | 100% | 0% | 0% | 0% | 10% | 0.0 |
| 2020s | 4 | 272 | 100% | 0% | 100% | 0% | 0% | 0% | 4% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1961: 0 clubes
- 1998/99: 4 clubes
- 2003/04: 2 clubes
- 2004/05: 9 clubes
- 2007/08: 16 clubes
- 2009/10 a 2010/11: 12 clubes
- 2012: 0 clubes
- 2013/14: 15 clubes
- 2014/15: 16 clubes
- 2016: 14 clubes
- 2017 a 2019/20: 12 clubes
- 2020/21: 10 clubes
- 2022/23: 9 clubes
- 2024/25 a 2026: 10 clubes

**Pontos por vitória:**

- 1961 a 2026: 3

**Nome oficial:**

- 1961 a 1998/99: Campeonato de São Vicente e Granadinas <ano>
- 2003/04: Guinness National Club Championship <ano>
- 2004/05 a 2026: Campeonato de São Vicente e Granadinas <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1961: sem jogos (só a tabela final)
- 1998/99 a 2003/04: jogos incompletos; mata-mata
- 2004/05: jogos incompletos; pontos corridos
- 2007/08: pontos corridos
- 2009/10 a 2010/11: jogos incompletos; pontos corridos
- 2012: sem jogos (só a tabela final)
- 2013/14: jogos incompletos; pontos corridos
- 2014/15: jogos incompletos; 2 grupos + pontos corridos
- 2016: jogos incompletos; pontos corridos
- 2017: pontos corridos
- 2018/19: jogos incompletos; pontos corridos
- 2019/20 a 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1998/99: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013/14: Primeira fase (liga); Fase final (liga)
- 2014/15: Primeira fase (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 13 edições
- lista de campeões da RSSSF: 3 edições
- Searchlight de 07/05/2004: 1 edições
- calculada: 1 edições

**Observações das edições:**

- 1961: só o campeão (lista da RSSSF, stvinchamp.html): a RSSSF não tem os jogos desta temporada
- 1998/99: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2003/04: a "2004 Guinness National Club Championship" (fev. a abr. de 2004, 28 clubes), ganha pelo Samba (Universal Mufflers Frenches/Samba) na final de 30/04/2004 contra o Hope International (Searchlight de 30/04 e 07/05/2004; a Wikipédia en também dá Samba em 2003-04); a lista da RSSSF dá este título ao Hope International, por causa da "System 3 National League 2003/04" da stvin03, que é a National League de 2004/05 (D-143, VIN1-001); a stvin03 tem outros jogos do torneio, sem dizer quais são de clubes, de masters ou de sub-20: ficam de fora; jogos incompletos: só a final (Searchlight): a RSSSF não tem os jogos do torneio
- 2004/05: a 1ª National League (Premiership, de 06/11/2004 a fev/2005), ganha pelo Hope International com o System 3 em 2º (Searchlight de 05/11/2004 e 25/02/2005); a lista da RSSSF põe esta liga em 2005/06 (a stvin06) e em 2003/04 (a "System 3 National League 2003/04" da stvin03, com as datas um ano antes) e dá 2004/05 ao Samba, campeão de 2004, que é a edição 2003/04 (D-143, VIN1-001); jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2007/08: campeonato abandonado (lista da RSSSF: "apparently abandoned"), sem título; a classificação é a tabela da página
- 2009/10: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2010/11: a página tem 10 dos 66 jogos; o Searchlight de 12/04/2011 dá a tabela de 12 clubes com o Avenues United campeão (29 pts em 11 jogos), o System 3 em 4º (20 pts), o Jebelle em 5º e o BESCO Pastures em 8º (12 pts); o 2º e o 3º (Hope International e Prospect United) ainda se decidiam; jogos incompletos: a página da RSSSF tem só parte dos jogos; 12 clubes: "12-team table" (Searchlight de 12/04/2011)
- 2012: só o campeão na lista da RSSSF (stvinchamp.html), sem página da temporada; o vice (BESCO Pastures, 16 pts; o Avenues United ficou com o título pelo saldo) e o 3º (Layou FC, 15 pts em 8 jogos) são do Searchlight de 21/12/2012; rebaixado: Carib Warriors, pela stvin2014 ("Relegated last season"), uma fonte só: fica só nesta nota
- 2013/14: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2014/15: sem página da RSSSF (a lista dá o campeão, Hope International); os jogos são do ogol (data/cache/ogol-vin-1/78880.json, D-144): a fase de zonas (Grupos A e B, 7 rodadas) e o Super 8 (os 4 primeiros de cada zona, 7 rodadas); o Searchlight de 12/09/2014 dá 16 clubes em 2 grupos de 8, o Super 8 e 4 rebaixados (sem dizer quais); o ogol não tem os 7 jogos do K&R Strikers (grupo A), que fica fora da classificação; as datas do ogol são as da rodada; jogos incompletos: faltam os 7 jogos do K&R Strikers na fase de zonas (o ogol não os tem); 16 clubes: 16 clubes em 2 grupos de 8 (Searchlight de 12/09/2014); o ogol não tem o K&R Strikers
- 2016: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2018/19: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2020/21: campeonato abandonado (lista da RSSSF: "abandoned"), sem título; a classificação é a tabela da página no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Avenues United: 4
- Hope International: 3
- BESCO Pastures: 2
- System 3: 2
- Eagles: 1
- Camdonia Chelsea: 1
- Samba: 1
- Jebelle: 1
- North Leeward Predators: 1
- Sem campeão: 2007/08, 2020/21

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1961 | Eagles | — |
| 1998/99 | Camdonia Chelsea | Hope International |
| 2003/04 | Samba | Hope International |
| 2004/05 | Hope International | System 3 |
| 2007/08 | — | — |
| 2009/10 | Avenues United | System 3 |
| 2010/11 | Avenues United | — |
| 2012 | Avenues United | BESCO Pastures |
| 2013/14 | BESCO Pastures | Avenues United |
| 2014/15 | Hope International | Camdonia Chelsea |
| 2016 | System 3 | Bequia United |
| 2017 | Avenues United | System 3 |
| 2018/19 | BESCO Pastures | North Leeward Predators |
| 2019/20 | Hope International | North Leeward Predators |
| 2020/21 | — | — |
| 2022/23 | Jebelle | North Leeward Predators |
| 2024/25 | North Leeward Predators | Hope International |
| 2026 | System 3 | Layou FC |

**Rebaixados marcados na classificação:** 19 em 8 edições (só onde a tabela publicada marca a queda); quem mais caiu: Greggs (2), Largo Height (2), SV United (2), Bequia United (2), Cane End (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2009/10: Cane End -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/vin-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 5)

- **stvin2010 · 112:** «Digicel Jebelle  FC» → «Digicel Jebelle FC»: espaço duplo no nome
- **stvin03 · 174:** «[Feb 5]» → «[date unknown]»: data fora de ordem, repetida do jogo de cima (VIN1-001)
- **stvin2025 · 71:** «[awarded 0-3; originally 4-2,» → «[awarded 0-3; originally 4-2, SV United fielded ineligible player]»: nota de três linhas, à direita dos jogos de baixo
- **stvin2025 · 72:** «Hope International       SV United fielded ineligible» → «Hope International»: o fim da nota do jogo de cima
- **stvin2025 · 73:** «[Jan 10]                                             player]» → «[Jan 10]»: o fim da nota do jogo de cima

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 20)

- **2004/05 · stvin03:145:** [descartado] jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- **2004/05 · stvin03:147:** [descartado] jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- **2004/05 · stvin03:149:** [descartado] jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- **2004/05 · stvin03:151:** [descartado] jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- **2004/05 · stvin03:153:** [descartado] jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- **2004/05 · stvin03:155:** [descartado] jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- **2004/05 · stvin03:157:** [descartado] jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- **2004/05 · stvin03:161:** [obs_extra = mando não informado (a página dá só a lista dos jogos do System 3)] lista dos jogos do System 3: mando não informado
- **2004/05 · stvin03:163:** [obs_extra = mando não informado (a página dá só a lista dos jogos do System 3)] lista dos jogos do System 3: mando não informado
- **2004/05 · stvin03:165:** [obs_extra = mando não informado (a página dá só a lista dos jogos do System 3)] lista dos jogos do System 3: mando não informado
- **2004/05 · stvin03:167:** [obs_extra = mando não informado (a página dá só a lista dos jogos do System 3)] lista dos jogos do System 3: mando não informado
- **2004/05 · stvin03:169:** [obs_extra = mando não informado (a página dá só a lista dos jogos do System 3)] lista dos jogos do System 3: mando não informado
- **2004/05 · stvin03:171:** [obs_extra = mando não informado (a página dá só a lista dos jogos do System 3)] lista dos jogos do System 3: mando não informado
- **2004/05 · stvin03:173:** [obs_extra = mando não informado (a página dá só a lista dos jogos do System 3)] lista dos jogos do System 3: mando não informado
- **2004/05 · stvin03:175:** [obs_extra = mando não informado (a página dá só a lista dos jogos do System 3)] lista dos jogos do System 3: mando não informado
- **2004/05 · stvin03:159:** [obs_extra = mando não informado (a página dá só a lista dos jogos do System 3); jogo do 1º turno (a grade da stvin06 dá "F" para os dois: não tinha sido jogado na metade do campeonato)] jogo adiado do 1º turno; mando não informado
- **2013/14 · stvin2014:143:** [vale o placar de campo, gm = 0, gv = 3, obs_extra = placar do Searchlight (21/01/2014); a página diz só que o Avenues United venceu] placar do Searchlight de 21/01/2014 (a página dá só o vencedor)
- **2013/14 · stvin2014:116:** [obs_extra = data provável 12/01/2014 (a página dá "[Jan 12?]")] data com interrogação na página (VIN1-011)
- **1998/99 · stvin98:15:** [obs_extra = a página chama a fase de "Semifinals (?)" (não tem certeza)] fase com interrogação na página
- **1998/99 · stvin98:16:** [obs_extra = a página chama a fase de "Semifinals (?)" (não tem certeza)] fase com interrogação na página

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 114)

- **2003/04:** Samba 1-0 Hope International (Final, searchlight:2004-05-07 (https://www.searchlight.vc/sports/2004/05/07/samba-snuffs-out-nemwil-hope/)) final em campo neutro (Victoria Park); a stvin03 traz o jogo sem placar ("Nemwill Hope - Samba")
- **2004/05:** Hope International 3-1 Samba (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Hope International 4-1 Stingers (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Hope International 0-0 Prospect United (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Hope International 3-0 System 3 (, rsssf:stvin06:18 rsssf:stvin03:153) grade de resultados do 1º turno (Cross-Table): mando não informado; data da lista dos jogos do System 3 (stvin03), com o ano corrigido (D-143)
- **2004/05:** Hope International 1-0 SVG Under-20 (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Hope International 0-0 Buccament Bay Warriors (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Hope International 4-0 Hotspurs (São Vicente) (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Hope International None-None Rose Place (, rsssf:stvin06:18) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)
- **2004/05:** Samba 4-0 Stingers (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Samba 0-0 Prospect United (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Samba 0-1 System 3 (, rsssf:stvin06:19 rsssf:stvin03:155) grade de resultados do 1º turno (Cross-Table): mando não informado; data da lista dos jogos do System 3 (stvin03), com o ano corrigido (D-143)
- **2004/05:** Samba 2-1 SVG Under-20 (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Samba 1-0 Buccament Bay Warriors (, rsssf:stvin06:19 rsssf:stvin04:16) grade de resultados do 1º turno (Cross-Table): mando não informado; data da stvin04
- **2004/05:** Samba 1-0 Hotspurs (São Vicente) (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Samba None-None Rose Place (, rsssf:stvin06:19) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)
- **2004/05:** Stingers 2-2 Prospect United (, rsssf:stvin06:20) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Stingers 2-1 System 3 (, rsssf:stvin06:20 rsssf:stvin03:157) grade de resultados do 1º turno (Cross-Table): mando não informado; data da lista dos jogos do System 3 (stvin03), com o ano corrigido (D-143)
- **2004/05:** Stingers 0-0 SVG Under-20 (, rsssf:stvin06:20) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Stingers 1-0 Buccament Bay Warriors (, rsssf:stvin06:20) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Stingers None-None Hotspurs (São Vicente) (, rsssf:stvin06:20) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)
- **2004/05:** Stingers 3-0 Rose Place (, rsssf:stvin06:20) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Prospect United 2-0 System 3 (, rsssf:stvin06:21 rsssf:stvin03:151) grade de resultados do 1º turno (Cross-Table): mando não informado; data da lista dos jogos do System 3 (stvin03), com o ano corrigido (D-143)
- **2004/05:** Prospect United 1-1 SVG Under-20 (, rsssf:stvin06:21) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Prospect United 2-1 Buccament Bay Warriors (, rsssf:stvin06:21) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Prospect United 1-1 Hotspurs (São Vicente) (, rsssf:stvin06:21) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Prospect United None-None Rose Place (, rsssf:stvin06:21) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)
- **2004/05:** System 3 3-1 Buccament Bay Warriors (, rsssf:stvin06:22 rsssf:stvin03:149) grade de resultados do 1º turno (Cross-Table): mando não informado; data da lista dos jogos do System 3 (stvin03), com o ano corrigido (D-143)
- **2004/05:** System 3 5-0 Hotspurs (São Vicente) (, rsssf:stvin06:22 rsssf:stvin03:145) grade de resultados do 1º turno (Cross-Table): mando não informado; data da lista dos jogos do System 3 (stvin03), com o ano corrigido (D-143)
- **2004/05:** System 3 1-0 Rose Place (, rsssf:stvin06:22 rsssf:stvin03:147) grade de resultados do 1º turno (Cross-Table): mando não informado; data da lista dos jogos do System 3 (stvin03), com o ano corrigido (D-143)
- **2004/05:** SVG Under-20 3-1 Buccament Bay Warriors (, rsssf:stvin06:23) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** SVG Under-20 2-1 Hotspurs (São Vicente) (, rsssf:stvin06:23) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** SVG Under-20 None-None Rose Place (, rsssf:stvin06:23) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)
- **2004/05:** Buccament Bay Warriors 2-0 Hotspurs (São Vicente) (, rsssf:stvin06:24) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Buccament Bay Warriors 3-3 Rose Place (, rsssf:stvin06:24) grade de resultados do 1º turno (Cross-Table): mando não informado
- **2004/05:** Hotspurs (São Vicente) None-None Rose Place (, rsssf:stvin06:25) grade de resultados do 1º turno (Cross-Table): mando não informado; W.O. ("3-F" na grade)
- **2013/14:** Camdonia Chelsea 8-2 Layou FC (Fase final, searchlight:2014-01-21 (https://www.searchlight.vc/sports/2014/01/21/pastures-take-premier-division-football-title-avenues-dethroned) rsssf:stvin2014:140) placar do Searchlight (21/01/2014); a página traz o jogo sem placar
- **2014/15:** Prospect United 3-0 Richmond Hill (, ogol:4322183) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Sion Hill 3-2 Parkside Rollers (, ogol:4322184) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** BESCO Pastures 0-5 Camdonia Chelsea (, ogol:4322185) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Bequia United 2-4 Jugglers (, ogol:4322204) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** SV United 3-1 Hope International (, ogol:4322205) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** System 3 3-2 Avenues United (, ogol:4322206) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** North Leeward Predators 1-3 Jebelle (, ogol:4322207) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Parkside Rollers 3-2 Layou FC (, ogol:4322186) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Prospect United 1-0 BESCO Pastures (, ogol:4322187) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Sion Hill 4-7 Camdonia Chelsea (, ogol:4322188) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** System 3 6-1 SV United (, ogol:4322208) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Jugglers 3-2 Avenues United (, ogol:4322209) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Hope International 0-2 Jebelle (, ogol:4322210) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Bequia United 2-2 North Leeward Predators (, ogol:4322211) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Parkside Rollers 2-0 Prospect United (, ogol:4322189) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** BESCO Pastures 4-3 Richmond Hill (, ogol:4322190) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Camdonia Chelsea 1-1 Layou FC (, ogol:4322191) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** SV United 1-4 Jugglers (, ogol:4322212) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Hope International 6-3 North Leeward Predators (, ogol:4322213) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** System 3 1-0 Jebelle (, ogol:4322214) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Bequia United 0-1 Avenues United (, ogol:4322215) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Richmond Hill 1-3 Sion Hill (, ogol:4322192) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Layou FC 0-2 Prospect United (, ogol:4322193) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Parkside Rollers 0-0 BESCO Pastures (, ogol:4322194) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Avenues United 3-0 SV United (, ogol:4322216) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Bequia United 2-1 Jebelle (, ogol:4322217) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Jugglers 3-0 North Leeward Predators (, ogol:4322218) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** System 3 3-2 Hope International (, ogol:4322219) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Avenues United 3-0 Jebelle (, ogol:4322220) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** System 3 4-1 Jugglers (, ogol:4322221) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Bequia United 2-4 Hope International (, ogol:4322222) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** SV United 1-2 North Leeward Predators (, ogol:4322223) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Prospect United 0-3 Sion Hill (, ogol:4322195) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** BESCO Pastures 3-2 Layou FC (, ogol:4322196) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Camdonia Chelsea 3-0 Richmond Hill (, ogol:4322197) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Parkside Rollers 0-0 Camdonia Chelsea (, ogol:4322198) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Layou FC 1-0 Richmond Hill (, ogol:4322199) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Sion Hill 2-2 BESCO Pastures (, ogol:4322200) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** North Leeward Predators 3-0 System 3 (, ogol:4322224) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Jebelle 4-1 Jugglers (, ogol:4322225) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Hope International 2-2 Avenues United (, ogol:4322226) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Bequia United 5-3 SV United (, ogol:4322227) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Layou FC 0-3 Sion Hill (, ogol:4322201) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Prospect United 0-0 Camdonia Chelsea (, ogol:4322202) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Parkside Rollers 1-1 Richmond Hill (, ogol:4322203) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** SV United 1-1 Jebelle (, ogol:4322228) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Jugglers 1-3 Hope International (, ogol:4322229) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Avenues United 5-1 North Leeward Predators (, ogol:4322230) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Bequia United 0-8 System 3 (, ogol:4322231) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Prospect United 1-3 System 3 (Fase final, ogol:4363349) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Jugglers 1-2 Camdonia Chelsea (Fase final, ogol:4363350) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Avenues United 7-1 Parkside Rollers (Fase final, ogol:4363351) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Hope International 4-0 Sion Hill (Fase final, ogol:4363352) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Parkside Rollers 1-6 System 3 (Fase final, ogol:4363353) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Jugglers 3-1 Prospect United (Fase final, ogol:4363354) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Sion Hill 1-3 Camdonia Chelsea (Fase final, ogol:4363355) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Hope International 3-0 Avenues United (Fase final, ogol:4363356) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Prospect United 3-2 Parkside Rollers (Fase final, ogol:4363357) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Hope International 1-0 Camdonia Chelsea (Fase final, ogol:4363358) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** System 3 6-4 Sion Hill (Fase final, ogol:4363359) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Jugglers 1-6 Avenues United (Fase final, ogol:4363360) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Avenues United 7-0 Prospect United (Fase final, ogol:4363361) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Parkside Rollers 1-2 Hope International (Fase final, ogol:4363362) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Camdonia Chelsea 4-1 System 3 (Fase final, ogol:4363363) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Jugglers 0-2 Sion Hill (Fase final, ogol:4363364) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Jugglers 0-5 System 3 (Fase final, ogol:4363365) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Parkside Rollers 1-9 Camdonia Chelsea (Fase final, ogol:4363366) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Prospect United 1-2 Hope International (Fase final, ogol:4363367) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Sion Hill 1-1 Avenues United (Fase final, ogol:4363368) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Prospect United 1-4 Camdonia Chelsea (Fase final, ogol:4363369) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Avenues United 0-2 System 3 (Fase final, ogol:4363370) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Sion Hill 3-1 Parkside Rollers (Fase final, ogol:4363371) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Hope International 3-1 Jugglers (Fase final, ogol:4363372) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Parkside Rollers 3-1 Jugglers (Fase final, ogol:4363373) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Prospect United 1-3 Sion Hill (Fase final, ogol:4363374) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Avenues United 4-7 Camdonia Chelsea (Fase final, ogol:4363375) data do ogol (a da rodada; pode não ser a do jogo)
- **2014/15:** Hope International 2-0 System 3 (Fase final, ogol:4363376) data do ogol (a da rodada; pode não ser a do jogo)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2010/11 · stvin2011:46:** tabela dos resultados conhecidos (1 ou 2 jogos por clube): não é a classificação

### Divergências entre fontes já explicadas (`EXPLICACOES`, 11)

- **1998/99:** o "Hairoun Club Championship": as semifinais ("Semifinals (?)" na página), a final e a classificação final (só a ordem dos 5 primeiros)
- **2003/04:** D-143 (VIN1-001): a 2004 Guinness National Club Championship, só com a final (Searchlight); campeão Samba, vice Hope International; a lista da RSSSF dá 2003/04 ao Hope International por causa da "System 3 National League 2003/04" da stvin03, que é a National League de 2004/05 (as datas da página estão um ano antes)
- **2004/05:** D-143 (VIN1-001): a 1ª National League (Premiership, nov/2004 a fev/2005); os jogos do 1º turno saem da grade de resultados da stvin06 ("Cross-Table (first half season only)"), com cada jogo uma vez e sem o mando; "F" na grade = W.O.; os jogos do 2º turno são só os do System 3 (a lista da stvin03, com o ano corrigido: 2004/05, não 2003/04), sem o mando; os 7 jogos da lista que repetem a grade ficam só na grade, com a data da lista; o 1-1 do System 3 com a sub-20 (05/02/2005) é o jogo do 1º turno que a grade dá como não jogado; o 3-0 no Rose Place fica sem data (a página repete o "[Feb 5]" fora de ordem); a classificação é a tabela final da stvin06; a lista da RSSSF dá o título de 2004/05 ao Samba (o campeão de 2004, edição 2003/04)
- **2007/08:** campeonato abandonado ("apparently abandoned"): parte dos jogos e a tabela da página, sem campeão; os jogos preliminares ("probably not part of league") ficam de fora
- **2010/11:** a página tem parte dos jogos e uma tabela só dos resultados conhecidos (fora da classificação); a seleção sub-20 do país jogou (a página não sabe se valia para a tabela); a classificação tem só o campeão e as posições do Searchlight de 12/04/2011 (4º System 3, 5º Jebelle, 8º BESCO Pastures; VIN1-006); sem artilheiro (10 jogos de 66: a contagem não é a da liga; VIN1-007)
- **2012:** vice BESCO Pastures e 3º Layou FC pelo Searchlight de 21/12/2012 (VIN1-006); o rebaixado (Carib Warriors, pela stvin2014) só na nota da edição, porque é uma fonte só
- **2013/14:** fase de zonas (Zone A e B, tabelas da página) e Super 8 (parte dos jogos; a página não tem a tabela final): campeão BESCO Pastures; a classificação vai pela fase alcançada e, no Super 8, pela ordem final do Searchlight de 21/01/2014 (2º Avenues United, 3º System 3, 4º Camdonia Chelsea) e pela tabela do Super 8 da página com os jogos de 17 e 19/01 (5º Jebelle, 6º Layou FC, 7º Hope International, 8º Prospect United; o Hope x Prospect de 17/01 não tem resultado conhecido) (D-02, VIN1-004); os números são os da fase de zonas; o Camdonia Chelsea 8-2 Layou FC (17/01) e o placar do Jebelle 0-3 Avenues United (19/01) são do Searchlight
- **2014/15:** D-144 (VIN1-005): os 77 jogos do ogol (49 da fase de zonas e os 28 do Super 8); a classificação vai pela fase alcançada (D-02): o Super 8 pelos pontos do Super 8 (Hope International 21, Camdonia Chelsea 18, System 3 15), depois os eliminados nas zonas pelos pontos; o K&R Strikers (grupo A, sem jogos no ogol) fica fora; os 4 rebaixados que o Searchlight anuncia não têm nome
- **2016:** a "Final Table" só tem os 4 primeiros (13 jogos); os outros entram com os números da tabela de abril e na ordem final do Searchlight de 29/04/2016 (5º Jebelle, 6º Sion Hill, 7º Avenues United, 8º BESCO Pastures, 9º Greggs, 10º SV United; VIN1-003)
- **2018/19:** a página tem 128 dos 132 jogos e gols que não fecham com a tabela: a classificação é a tabela final; o Camdonia Chelsea x Bequia United de 09/03/2019 ("drw" nos "Moved Matches") entra como empate sem placar (VIN1-008)
- **2020/21:** campeonato abandonado depois de 4 rodadas (pandemia de covid-19), sem campeão

### Identidade dos clubes

Regras em `coleta/vin-1/clubes_vin.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de São Vicente e Granadinas: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tabless/stvinchamp.html, em data/coleta/vin-1/rsssf/) e as páginas das temporadas (a cidade vem delas, entre parênteses;
sem cidade na página, fica vazia). Os nomes de patrocinador saem ("Nemwil", "Universal Mufflers", "Digicel", "JG & Sons",
"BESCO", "ECGC", "Metrocint General", "St Vincent Motors", "General Marine Agency", "Toni/Tony Store", "Pepsi"):
- Hope International = Nemwil Hope International = Nemwil = Hope (Kingstown); Avenues United = Avenues (Kingstown);
  Camdonia Chelsea = Chelsea (Lowmans); System 3 = System 3 FC = System 3 Sports Academy = St Vincent Motors S.3; Samba =
  Universal Mufflers Samba FC; Buccament Bay Warriors = Buccament Warriors; Jebelle = JeBelle = Je Belle = Digicel Jebelle(s)
  (Kingstown); Stingers = JG Stingers = JG & Sons Stingers; Hotspurs = Hot Spurs; Jugglers = Toni Store Jugglers = Tony Store
  Jugglers = Toni Store; Prospect United = Prospect; Greggs = Greiggs; Pride and Joy = Richland Park Pride and Joy; Cane End =
  Cane End United; Doves = Dove; K&R Strikers; Mespo United = ECGC Mespo United (Mesopotamia); Frenches;
- BESCO Pastures = Pastures United (2007/08: o mesmo clube, com o patrocinador depois); Predators = Predators of Fitz Hughes =
  North Leeward Predators (Fitz Hughes fica no North Leeward: a lista de campeões dá "North Leeward Predators"; o "North
  Leeward" de 2013/14 também); Parkside Rollers = Parkside Rollerz = Parkside Rovers (2013/14) = Parkside; Pepsi (Sion Hill,
  1998/99) = Sion Hill; Bequia United = Bequia, separado do United Force e do Zodiac (também de Bequia);
- a seleção sub-20 do país jogou o campeonato ("Under-20" em 2003/04 e 2005/06, "National U-20" em 2010/11): "SVG Under-20";
- homônimo de clube do banco leva o país: Hotspurs (São Vicente);
- Richmond Hill (só no ogol de 2014/15, "Richmond Hill FC", D-144): nenhum homônimo no banco (há Richmond, Richmond Athletic
  e Richmond City, da Nova Zelândia, com outro nome de exibição).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (2) e com parte dos jogos (9):** 1961 e 2012 só com o campeão (2012 também com o vice e o 3º do Searchlight); 2003/04 só com a final (Searchlight); 2014/15 com os jogos do ogol, sem os do K&R Strikers (D-144); até 2018/19 as páginas têm só parte dos jogos.
- **Edições sem jogos** (2): 1961, 2012.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1961, 2012 e 2014/15 só com o campeão; 1998/99, 2003/04, 2004/05, 2005/06, 2009/10, 2010/11, 2013/14, 2016 e 2018/19 com parte dos jogos. Fonte que resolveria: a SVGFF (St. Vincent and the Grenadines Football Federation) ou o Searchlight / The Vincentian da época.
- 2003/04: a "System 3 National League" (só os jogos do System 3); 2005/06: o 1º turno pela grade de resultados (EXTRAS). 2007/08 e 2020/21: abandonados, sem campeão.
- Identidades: sem os nomes de patrocinador; BESCO Pastures = Pastures United (o ogol também); North Leeward Predators = Predators of Fitz Hughes = North Leeward; a seleção sub-20 do país ("SVG Under-20") jogou o campeonato.
- Os campeonatos regionais da lista ficam de fora. A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-vin-1/).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/vin-1.md`):

- VIN1-001 (alta) A títulos 2003/04 a 2005/06 — 2003/04; 2004/05; 2005/06: As três edições são UM campeonato só, a 1ª National League (Premiership), de nov/2004 a 2005, e o título de 2004 é de outro torneio. Searchlight 30/04/2004 e 07/05/2004: a "2004 Guinness National Club Championship" (28 c
- VIN1-002 (alta) B rebaixados — 2016: A "Final Table" da stvin2016 tem as linhas "11.Toni's Store Jugglers Relegated" e "12.Prospect United Relegated" (sem números), com Parkside e Dove, e "NB: top level reduced to 12 clubs for 2016/17". O Searchlight de 29/
- VIN1-003 (media) B classificação — 2016: Searchlight 29/04/2016 dá a ordem final dos 13 jogos: "Je Belle 5th; Sion Hill 6th, Avenues 7th, Pastures 8th, Greiggs 9th and SV United 9th" (o 2º "9th" é o 10º). Os 4 primeiros (System 3 32, Bequia 28, Hope 26, Camdoni
- VIN1-004 (media) B classificação e jogos — 2013/14: Searchlight 21/01/2014: Pastures campeão com 16 pts no Super 8, Avenues 2º ("had to settle for second"), "System 3 placed third with 13 points", "Campdonia Chelsea finished fourth with 12 points, as they laced Layou 8-2 
- VIN1-005 (media) C jogos (fonte nova) — 2014/15: O cache do ogol que a coleta baixou (data/cache/ogol-vin-1/78880.json, edição "2014/15") tem 77 jogos de 13/09 a 05/12/2014: as zonas (7 rodadas, 49 jogos) e o Super 8 completo (28 jogos, de 02/11 a 05/12/2014). A soma d
- VIN1-006 (media) A dados de edições só com o campeão — 2010/11; 2012: 2012: Searchlight 21/12/2012: Avenues e BESCO Pastures terminam com 16 pts e o Avenues fica com o título pelo saldo; "Layou closed out the top three with 15 points from their eight matches". 2010/11: Searchlight 12/04/20
- VIN1-007 (media) D artilheiros — 2010/11: A página só tem 10 jogos da temporada (de 66) e nenhuma lista de artilheiros; a contagem de 10 jogos não é o artilheiro da liga (LCA1-003, ZAM1-012) e é uma fonte só (D-75). Nenhuma temporada da vin-1 tem duas fontes que
- VIN1-008 (media) C jogos fora do pacote — 2018/19: A stvin2018, em "Moved Matches", tem "[Mar 9] Camdonia Chelsea drw Bequia United": empate sem placar, que ficou fora (defeito comum ATG1-006: os "drw" não entram, e os "bt/lt" entram). É um dos 5 jogos que faltam para os
- VIN1-009 (baixa) C W.O. que são vitórias sem placar — 2013/14; 2018/19: A página escreve "bt"/"lt" (venceu/perdeu, placar não conhecido), não W.O.: é o CIV1-014/LCA1-007 herdado. O de 2014 tem placar no Searchlight (0-3, VIN1-004). Dois têm o placar provável na página ("[2-1?]" e "[2-4?]"). 
- VIN1-010 (baixa) C observação de jogo — 2024/25: Na stvin2025 a nota do SV United x Avenues continua em duas linhas à direita dos jogos de baixo: "[awarded 0-3; originally 4-2, SV United fielded ineligible player]". O fim da nota foi para o jogo do Jebelle, e "player]"
- VIN1-011 (baixa) C datas — 2009/10; 2013/14; 2017: A página dá intervalos: "[Nov 14,15]" (stvin2010) e "[Jul 22-23?]" (stvin2017); o leitor guardou o 1º dia (ATG1-013 herdado). O replay de 2013/14 tem "[Jan 12?]". | SUGESTÃO: nesses 7 jogos, data vazia ou o 1º dia com a 
- VIN1-012 (baixa) B fases — 1998/99: A stvin98 chama de "Semifinals (?)": é mata-mata de jogo único, como a final. É o "mata-mata lido como liga" (GUY1-006, PUR1-012). A classificação já segue a "Final Ranking" da página. | SUGESTÃO: fase "Semifinal" (mata_
- VIN1-013 (baixa) E clubes (fonte) — 1961: O título de 1961 vem da RSSSF (stvin61: "St Vincent championship 1961 (Verall Shield): Eagles", e stvinchamp); a lista da Wikipédia en começa em 1998-99 (como o ATG1-015). | SUGESTÃO: "rsssf:Eagles:1961"; fonte: https://
- VIN1-014 (baixa) F textos da ficha — : O banco local já tem a vin-1 igual ao pacote (revisao/VIN1/pacote_banco_site.txt) e o commit é b4f244c8. A Wikipédia en dá Samba em 2003-04 (o pacote dá Hope): a conferência com ela não foi feita. 9 edições têm parte dos

## 10. Arquivos e comandos

Código em `coleta/vin-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de São Vicente e Granadinas para data/coleta/vin-1/rsssf/: a lista de campeões |
| `clubes_vin.py` | Identidade dos clubes da 1ª divisão de São Vicente e Granadinas: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de São Vicente e Granadinas (vin-1), uma por título do campeonato nacional de clubes, como na lista |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de São Vicente e Granadinas, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de São Vicente e Granadinas e grava o pacote em data/coleta/vin-1/pacote/ e o relatório em docs/coleta/vin-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de São Vicente e Granadinas nas páginas da RSSSF (data/coleta/vin-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em São Vicente e Granadinas a ESPN não cobre a liga; o |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/vin-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-vin-1/`.
- Pacote: `data/coleta/vin-1/pacote/`; relatório: `docs/coleta/vin-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/vin-1/baixar_rsssf.py
python coleta/vin-1/importar.py
python coleta/vin-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py vin-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

