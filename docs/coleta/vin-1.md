# Campeonato Vicentino (campeonato nacional de clubes de São Vicente e Granadinas) — coleta de dados

Gerado por `python coleta/vin-1/importar.py`. Pacote em `data/coleta/vin-1/pacote/`.

**Edições:** 19, uma por título do campeonato nacional, como a lista de campeões da RSSSF (`stvinchamp.html`, 17 títulos de 1961 a 2026; os anos "not known" e "not held" sem edição), e os campeonatos de 2007/08 e 2020/21, abandonados sem campeão. Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página só o campeonato nacional (Premier Division); os campeonatos regionais da lista, a 1ª e a 2ª divisões e as copas ficam de fora.

**Edições sem jogos (3) e com parte dos jogos (9):** 1961, 2012 e 2014/15 só com o campeão; até 2018/19 as páginas têm só parte dos jogos.

**Fonte:** RSSSF (`data/coleta/vin-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/vin-1/clubes_vin.py` (sem os nomes de patrocinador: Nemwil Hope International = Hope International, Universal Mufflers Samba = Samba...).

**Pontos:** 3 por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1961 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Eagles | lista de campeões da RSSSF (stvinchamp.html) |
| 1998/99 | 4 | 3 (3) | 13 | 0 | 0 / 0 | Camdonia Chelsea | RSSSF (stvin98, tabela parcial) |
| 2003/04 | 9 | 16 (16) | 44 | 0 | 0 / 0 | Hope International | lista de campeões da RSSSF (stvinchamp.html) |
| 2004/05 | 2 | 1 (1) | 1 | 0 | 0 / 0 | Samba | lista de campeões da RSSSF (stvinchamp.html) |
| 2005/06 | 9 | 36 (36) | 72 | 0 | 0 / 0 | Hope International | RSSSF (stvin06) |
| 2007/08 | 16 | 29 (29) | 88 | 0 | 1 / 0 | None | RSSSF (stvin08) |
| 2009/10 | 12 | 22 (22) | 95 | 11 | 0 / 0 | Avenues United | RSSSF (stvin2010) |
| 2010/11 | 11 | 10 (10) | 35 | 35 | 0 / 0 | Avenues United | lista de campeões da RSSSF (stvinchamp.html) |
| 2012 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Avenues United | lista de campeões da RSSSF (stvinchamp.html) |
| 2013/14 | 15 | 26 (26) | 78 | 0 | 0 / 0 | BESCO Pastures | RSSSF (stvin2014) |
| 2014/15 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Hope International | lista de campeões da RSSSF (stvinchamp.html) |
| 2016 | 14 | 28 (28) | 102 | 0 | 0 / 0 | System 3 | RSSSF (stvin2016) |
| 2017 | 12 | 66 (66) | 303 | 18 | 1 / 0 | Avenues United | RSSSF (stvin2017) |
| 2018/19 | 12 | 127 (127) | 426 | 96 | 0 / 0 | BESCO Pastures | RSSSF (stvin2018) |
| 2019/20 | 12 | 132 (132) | 506 | 30 | 1 / 0 | Hope International | RSSSF (stvin2020) |
| 2020/21 | 10 | 20 (20) | 72 | 38 | 1 / 0 | None | RSSSF (stvin2021) |
| 2022/23 | 9 | 72 (72) | 247 | 0 | 1 / 0 | Jebelle | RSSSF (stvin2023) |
| 2024/25 | 10 | 90 (90) | 294 | 0 | 1 / 0 | North Leeward Predators | RSSSF (stvin2025) |
| 2026 | 10 | 90 (90) | 335 | 0 | 1 / 0 | System 3 | RSSSF (stvin2026) |

## Conferência e correções, edição a edição

### 1961

- só o campeão (lista da RSSSF, stvinchamp.html): a RSSSF não tem os jogos desta temporada

### 1998/99

- o "Hairoun Club Championship": as semifinais, a final e a classificação final (só a ordem dos 5 primeiros)

### 2003/04

- a "System 3 National League", que a lista dá ao Hope International: a página só tem os 16 jogos do System 3 e o total dele (2º); a "Guinness Club Championship" da mesma página (campeão Samba), que a página não sabe ligar ao campeonato, fica de fora; o System 3 tem dois jogos com a data de 05/02/2004 (a página repete a data)

### 2004/05

- a página só tem um jogo (Samba 1-0 Buccament Warriors) e o campeão

### 2005/06

- os jogos do 1º turno saem da grade de resultados ("Cross-Table (first half season only)"), com cada jogo uma vez, sem o mando e sem data; "F" na grade = W.O.; a classificação é a tabela final da página

### 2007/08

- campeonato abandonado ("apparently abandoned"): parte dos jogos e a tabela da página, sem campeão; os jogos preliminares ("probably not part of league") ficam de fora

### 2009/10

- não jogado — Prospect United United Force (2009-11-22): not played as United Force missed the boat; was to be rescheduled
- decidido fora de campo — Jebelle Cane End (2009-12-14): awarded 3-0, Cane End dns

### 2010/11

- a página tem parte dos jogos e uma tabela só dos resultados conhecidos (fora da classificação); a seleção sub-20 do país jogou (a página não sabe se valia para a tabela)
- tabela stvin2011:46 fora da conferência: tabela dos resultados conhecidos (1 ou 2 jogos por clube): não é a classificação

### 2012

- só o campeão (lista da RSSSF, stvinchamp.html): a RSSSF não tem os jogos desta temporada

### 2013/14

- fase de zonas (Zone A e B, tabelas da página) e Super 8 (parte dos jogos; a página não tem a tabela final): campeão BESCO Pastures; a classificação vai pela fase alcançada
- abandonado/suspenso, sem valer — Prospect United Camdonia Chelsea (2014-01-05): abandoned at 1-0 due to rain
- vitória do visitante sem placar conhecido — Jebelle Avenues United (2014-01-19)

### 2014/15

- só o campeão (lista da RSSSF, stvinchamp.html): a RSSSF não tem os jogos desta temporada

### 2016

- a "Final Table" só tem os 4 primeiros (13 jogos); os outros entram pela tabela de abril, na ordem dela

### 2017

- sem ocorrências

### 2018/19

- a página tem 127 dos 132 jogos e gols que não fecham com a tabela: a classificação é a tabela final
- vitória do visitante sem placar conhecido — Avenues United Jebelle (2019-01-18)
- vitória do mandante sem placar conhecido — Pride and Joy Camdonia Chelsea (2019-01-20)
- vitória do visitante sem placar conhecido — Pride and Joy System 3 (2019-02-21)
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

- decidido fora de campo — SV United Avenues United (2025-01-08): awarded 0-3; originally 4-2,

### 2026

- decidido fora de campo — Avenues United North Leeward Predators (2026-06-07): awarded 0-3, Avenues forfeited

