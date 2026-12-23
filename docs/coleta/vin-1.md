# Campeonato Vicentino (campeonato nacional de clubes de São Vicente e Granadinas) — coleta de dados

Gerado por `python coleta/vin-1/importar.py`. Pacote em `data/coleta/vin-1/pacote/`.

**Edições:** 18, uma por título do campeonato nacional (16 títulos de 1961 a 2026: a lista de campeões da RSSSF, `stvinchamp.html`, com 2003/04 e 2004/05 pela imprensa da época e sem a 2005/06, D-143; os anos "not known" e "not held" sem edição), e os campeonatos de 2007/08 e 2020/21, abandonados sem campeão. Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página só o campeonato nacional (Premier Division); os campeonatos regionais da lista, a 1ª e a 2ª divisões e as copas ficam de fora.

**Edições sem jogos (2) e com parte dos jogos (9):** 1961 e 2012 só com o campeão (2012 também com o vice e o 3º do Searchlight); 2003/04 só com a final (Searchlight); 2014/15 com os jogos do ogol, sem os do K&R Strikers (D-144); até 2018/19 as páginas têm só parte dos jogos.

**Fonte:** RSSSF (`data/coleta/vin-1/rsssf/`); 2003/04 e parte de 2010/11, 2012, 2013/14 e 2016 pelo Searchlight (jornal de Kingstown); 2014/15 pelo ogol (`data/cache/ogol-vin-1/78880.json`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/vin-1/clubes_vin.py` (sem os nomes de patrocinador: Nemwil Hope International = Hope International, Universal Mufflers Samba = Samba...).

**Pontos:** 3 por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1961 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Eagles | lista de campeões da RSSSF (stvinchamp.html) |
| 1998/99 | 4 | 3 (3) | 13 | 0 | 0 / 0 | Camdonia Chelsea | RSSSF (stvin98, tabela parcial) |
| 2003/04 | 2 | 1 (1) | 1 | 1 | 0 / 0 | Samba | Searchlight de 07/05/2004 (campeão: a final de 30/04/2004; a lista da RSSSF dá o título ao Hope International, D-143) |
| 2004/05 | 9 | 44 (44) | 97 | 0 | 0 / 0 | Hope International | RSSSF (stvin06) |
| 2007/08 | 16 | 29 (29) | 88 | 0 | 1 / 0 | None | RSSSF (stvin08) |
| 2009/10 | 12 | 22 (22) | 95 | 11 | 0 / 0 | Avenues United | RSSSF (stvin2010) |
| 2010/11 | 11 | 10 (10) | 35 | 35 | 0 / 0 | Avenues United | lista de campeões da RSSSF (stvinchamp.html); jogos e pontos: Searchlight de 12/04/2011 (https://www.searchlight.vc/sports/2011/04/12/avenues-takes-premier-division-football-title-again/) |
| 2012 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Avenues United | lista de campeões da RSSSF (stvinchamp.html); pontos: Searchlight de 21/12/2012 (https://www.searchlight.vc/sports/2012/12/21/avenues-3peats-ncc-premier-division-football-title) |
| 2013/14 | 15 | 27 (27) | 91 | 0 | 0 / 0 | BESCO Pastures | RSSSF (stvin2014) |
| 2014/15 | 15 | 77 (77) | 325 | 0 | 0 / 0 | Hope International | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2016 | 14 | 28 (28) | 102 | 0 | 0 / 0 | System 3 | RSSSF (stvin2016) |
| 2017 | 12 | 66 (66) | 303 | 18 | 1 / 0 | Avenues United | RSSSF (stvin2017) |
| 2018/19 | 12 | 128 (128) | 426 | 96 | 0 / 0 | BESCO Pastures | RSSSF (stvin2018) |
| 2019/20 | 12 | 132 (132) | 506 | 30 | 1 / 0 | Hope International | RSSSF (stvin2020) |
| 2020/21 | 10 | 20 (20) | 72 | 38 | 1 / 0 | None | RSSSF (stvin2021) |
| 2022/23 | 9 | 72 (72) | 247 | 0 | 1 / 0 | Jebelle | RSSSF (stvin2023) |
| 2024/25 | 10 | 90 (90) | 294 | 0 | 1 / 0 | North Leeward Predators | RSSSF (stvin2025) |
| 2026 | 10 | 90 (90) | 335 | 0 | 1 / 0 | System 3 | RSSSF (stvin2026) |

## Conferência e correções, edição a edição

### 1961

- só o campeão (lista da RSSSF, stvinchamp.html): a RSSSF não tem os jogos desta temporada

### 1998/99

- o "Hairoun Club Championship": as semifinais ("Semifinals (?)" na página), a final e a classificação final (só a ordem dos 5 primeiros)
- corrigido — Camdonia Chelsea x Sion Hill (None): fase com interrogação na página
- corrigido — Hope International x Mespo United (None): fase com interrogação na página

### 2003/04

- D-143 (VIN1-001): a 2004 Guinness National Club Championship, só com a final (Searchlight); campeão Samba, vice Hope International; a lista da RSSSF dá 2003/04 ao Hope International por causa da "System 3 National League 2003/04" da stvin03, que é a National League de 2004/05 (as datas da página estão um ano antes)
- a "2004 Guinness National Club Championship" (fev. a abr. de 2004, 28 clubes), ganha pelo Samba (Universal Mufflers Frenches/Samba) na final de 30/04/2004 contra o Hope International (Searchlight de 30/04 e 07/05/2004; a Wikipédia en também dá Samba em 2003-04); a lista da RSSSF dá este título ao Hope International, por causa da "System 3 National League 2003/04" da stvin03, que é a National League de 2004/05 (D-143, VIN1-001); a stvin03 tem outros jogos do torneio, sem dizer quais são de clubes, de masters ou de sub-20: ficam de fora

### 2004/05

- D-143 (VIN1-001): a 1ª National League (Premiership, nov/2004 a fev/2005); os jogos do 1º turno saem da grade de resultados da stvin06 ("Cross-Table (first half season only)"), com cada jogo uma vez e sem o mando; "F" na grade = W.O.; os jogos do 2º turno são só os do System 3 (a lista da stvin03, com o ano corrigido: 2004/05, não 2003/04), sem o mando; os 7 jogos da lista que repetem a grade ficam só na grade, com a data da lista; o 1-1 do System 3 com a sub-20 (05/02/2005) é o jogo do 1º turno que a grade dá como não jogado; o 3-0 no Rose Place fica sem data (a página repete o "[Feb 5]" fora de ordem); a classificação é a tabela final da stvin06; a lista da RSSSF dá o título de 2004/05 ao Samba (o campeão de 2004, edição 2003/04)
- a 1ª National League (Premiership, de 06/11/2004 a fev/2005), ganha pelo Hope International com o System 3 em 2º (Searchlight de 05/11/2004 e 25/02/2005); a lista da RSSSF põe esta liga em 2005/06 (a stvin06) e em 2003/04 (a "System 3 National League 2003/04" da stvin03, com as datas um ano antes) e dá 2004/05 ao Samba, campeão de 2004, que é a edição 2003/04 (D-143, VIN1-001)
- corrigido — System 3 x Hotspurs (São Vicente) (2004-11-07): jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- corrigido — System 3 x Rose Place (2004-11-14): jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- corrigido — System 3 x Buccament Bay Warriors (2005-01-20): jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- corrigido — System 3 x Prospect United (2005-01-23): jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- corrigido — System 3 x Hope International (2005-01-26): jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- corrigido — System 3 x Samba (2005-01-28): jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- corrigido — System 3 x Stingers (2005-02-01): jogo repetido na grade do 1º turno (stvin06), que fica com a data desta lista (D-143)
- corrigido — System 3 x SVG Under-20 (2005-02-05): jogo adiado do 1º turno; mando não informado
- corrigido — System 3 x Prospect United (2005-02-07): lista dos jogos do System 3: mando não informado
- corrigido — System 3 x Hope International (2005-02-09): lista dos jogos do System 3: mando não informado
- corrigido — System 3 x Buccament Bay Warriors (2005-02-11): lista dos jogos do System 3: mando não informado
- corrigido — System 3 x SVG Under-20 (2005-02-13): lista dos jogos do System 3: mando não informado
- corrigido — System 3 x Stingers (2005-02-15): lista dos jogos do System 3: mando não informado
- corrigido — System 3 x Hotspurs (São Vicente) (2005-02-19): lista dos jogos do System 3: mando não informado
- corrigido — System 3 x Samba (2005-02-26): lista dos jogos do System 3: mando não informado
- corrigido — System 3 x Rose Place (None): lista dos jogos do System 3: mando não informado

### 2007/08

- campeonato abandonado ("apparently abandoned"): parte dos jogos e a tabela da página, sem campeão; os jogos preliminares ("probably not part of league") ficam de fora

### 2009/10

- não jogado — Prospect United United Force (2009-11-22): not played as United Force missed the boat; was to be rescheduled
- decidido fora de campo — Jebelle Cane End (2009-12-14): awarded 3-0, Cane End dns

### 2010/11

- a página tem parte dos jogos e uma tabela só dos resultados conhecidos (fora da classificação); a seleção sub-20 do país jogou (a página não sabe se valia para a tabela); a classificação tem só o campeão e as posições do Searchlight de 12/04/2011 (4º System 3, 5º Jebelle, 8º BESCO Pastures; VIN1-006); sem artilheiro (10 jogos de 66: a contagem não é a da liga; VIN1-007)
- a página tem 10 dos 66 jogos; o Searchlight de 12/04/2011 dá a tabela de 12 clubes com o Avenues United campeão (29 pts em 11 jogos), o System 3 em 4º (20 pts), o Jebelle em 5º e o BESCO Pastures em 8º (12 pts); o 2º e o 3º (Hope International e Prospect United) ainda se decidiam
- tabela stvin2011:46 fora da conferência: tabela dos resultados conhecidos (1 ou 2 jogos por clube): não é a classificação

### 2012

- vice BESCO Pastures e 3º Layou FC pelo Searchlight de 21/12/2012 (VIN1-006); o rebaixado (Carib Warriors, pela stvin2014) só na nota da edição, porque é uma fonte só
- só o campeão na lista da RSSSF (stvinchamp.html), sem página da temporada; o vice (BESCO Pastures, 16 pts; o Avenues United ficou com o título pelo saldo) e o 3º (Layou FC, 15 pts em 8 jogos) são do Searchlight de 21/12/2012; rebaixado: Carib Warriors, pela stvin2014 ("Relegated last season"), uma fonte só: fica só nesta nota

### 2013/14

- fase de zonas (Zone A e B, tabelas da página) e Super 8 (parte dos jogos; a página não tem a tabela final): campeão BESCO Pastures; a classificação vai pela fase alcançada e, no Super 8, pela ordem final do Searchlight de 21/01/2014 (2º Avenues United, 3º System 3, 4º Camdonia Chelsea) e pela tabela do Super 8 da página com os jogos de 17 e 19/01 (5º Jebelle, 6º Layou FC, 7º Hope International, 8º Prospect United; o Hope x Prospect de 17/01 não tem resultado conhecido) (D-02, VIN1-004); os números são os da fase de zonas; o Camdonia Chelsea 8-2 Layou FC (17/01) e o placar do Jebelle 0-3 Avenues United (19/01) são do Searchlight
- corrigido — Prospect United x Camdonia Chelsea (None): data com interrogação na página (VIN1-011)
- corrigido — Jebelle x Avenues United (2014-01-19): placar do Searchlight de 21/01/2014 (a página dá só o vencedor)
- abandonado/suspenso, sem valer — Prospect United Camdonia Chelsea (2014-01-05): abandoned at 1-0 due to rain

### 2014/15

- D-144 (VIN1-005): os 77 jogos do ogol (49 da fase de zonas e os 28 do Super 8); a classificação vai pela fase alcançada (D-02): o Super 8 pelos pontos do Super 8 (Hope International 21, Camdonia Chelsea 18, System 3 15), depois os eliminados nas zonas pelos pontos; o K&R Strikers (grupo A, sem jogos no ogol) fica fora; os 4 rebaixados que o Searchlight anuncia não têm nome
- sem página da RSSSF (a lista dá o campeão, Hope International); os jogos são do ogol (data/cache/ogol-vin-1/78880.json, D-144): a fase de zonas (Grupos A e B, 7 rodadas) e o Super 8 (os 4 primeiros de cada zona, 7 rodadas); o Searchlight de 12/09/2014 dá 16 clubes em 2 grupos de 8, o Super 8 e 4 rebaixados (sem dizer quais); o ogol não tem os 7 jogos do K&R Strikers (grupo A), que fica fora da classificação; as datas do ogol são as da rodada

### 2016

- a "Final Table" só tem os 4 primeiros (13 jogos); os outros entram com os números da tabela de abril e na ordem final do Searchlight de 29/04/2016 (5º Jebelle, 6º Sion Hill, 7º Avenues United, 8º BESCO Pastures, 9º Greggs, 10º SV United; VIN1-003)

### 2017

- sem ocorrências

### 2018/19

- a página tem 128 dos 132 jogos e gols que não fecham com a tabela: a classificação é a tabela final; o Camdonia Chelsea x Bequia United de 09/03/2019 ("drw" nos "Moved Matches") entra como empate sem placar (VIN1-008)
- vitória do visitante sem placar conhecido — Avenues United Jebelle (2019-01-18)
- vitória do mandante sem placar conhecido — Pride and Joy Camdonia Chelsea (2019-01-20)
- vitória do visitante sem placar conhecido — Pride and Joy System 3 (2019-02-21)
- empate sem placar conhecido — Camdonia Chelsea Bequia United (2019-03-09)
- vitória do mandante sem placar conhecido — Sion Hill System 3 (s/d)
- vitória do mandante sem placar conhecido — Hope International SV United (2019-03-15)
- vitória do visitante sem placar conhecido — Bequia United BESCO Pastures (2019-03-17)
- vitória do mandante sem placar conhecido — SV United Jebelle (2019-03-17)
- vitória do mandante sem placar conhecido — Camdonia Chelsea Pride and Joy (2019-03-17)
- vitória do visitante sem placar conhecido — Hope International Avenues United (2019-03-17)

### 2019/20

- decidido fora de campo — Greggs Hope International (2019-12-15): awarded 0-3, Greiggs defaulted
- decidido fora de campo — System 3 Sion Hill (2020-01-29): awarded 3-0
- decidido fora de campo — North Leeward Predators Greggs (2020-08-29): awarded 3-0, originally 0-1

### 2020/21

- campeonato abandonado depois de 4 rodadas (pandemia de covid-19), sem campeão

### 2022/23

- decidido fora de campo — Avenues United BESCO Pastures (2022-12-13): awarded 0-3, originally 1-1

### 2024/25

- decidido fora de campo — SV United Avenues United (2025-01-08): awarded 0-3; originally 4-2, SV United fielded ineligible player

### 2026

- decidido fora de campo — Avenues United North Leeward Predators (2026-06-07): awarded 0-3, Avenues forfeited

