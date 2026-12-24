# Campeonato Chadiano (`cha-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/cha-1/pacote/`, do código `coleta/cha-1/` e do relatório `docs/coleta/cha-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 34, de 1961/62 a 2025/26; 23 sem jogos.
- **Jogos:** 393 (386 com placar); **gols:** 1224; **gols com autor:** 7 (1%); **cartões:** 0.
- **Clubes:** 54; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 34 edições; **tabelas publicadas guardadas para conferência:** 89 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional do Chade (Championnat National, LINAFOOT, Championnat National Intégral) de 1961/62 a 2025/26, como a lista de campeões da RSSSF: 34 edições, 32 com campeão e 2016 e 2017 sem campeão (abandonadas). Ficam de fora os anos de campeão desconhecido e os não disputados, inclusive 2010, 2011, 2012 e 2014, em que só houve a liga de N'Djaména (regional). De 1961/62 a 2008 só o campeão; jogos de 2009/10 em diante.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Chade (cha-1): de 1961/62 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões): o campeonato nacional
(Championnat National, LINAFOOT, Championnat National Intégral), como a lista da RSSSF (tablest/tsjachamp.html, "Number of
Titles (32 known)"): 34 edições, 32 com campeão e 2 sem campeão (2016 e 2017, abandonadas). Decisões do Guilherme:
- 2010, 2011, 2012 e 2014 (só os campeões da liga de N'Djaména, que a Wikipédia en conta como nacionais) ficam de fora:
  a RSSSF diz "not held" e cita o campeão do Chari-Baguirmi entre parênteses; a liga de N'Djaména é regional;
- 2001/02 e 2002/03 (campeão desconhecido) e 2003/04 (não disputado; a Wikipédia en e o ogol dão o Renaissance) ficam de
  fora; também os outros anos "unknown" (1962/63, 1963/64, 1966/67 a 1970/71, 1973/74 a 1977/78, 1986/87) e os não
  disputados (1978 a 1986, 2021, 2024 e 2025);
- 2016 e 2017 entram sem campeão, com o que a RSSSF põe sob o "Championnat National": em 2016 a 1ª fase da Zona de
  N'Djaména (a LINAFOOT foi suspensa por falta de dinheiro); em 2017 a fase de zonas e a fase final até o abandono;
- os títulos antigos (1961/62 a 2000/01), que a RSSSF diz serem talvez da liga de N'Djaména, entram como a lista os dá,
  só com o campeão;
- rótulos como a lista da RSSSF: duas metades até 2000/01, ano civil de 2005 a 2008, 2009/10, 2013, 2014/15 (a LINAFOOT
  2015, jogada em 2015), ano civil de 2016 a 2023 (a página tsja2020 se chama "Chad 2019/20" e a tsja2023 "Chad 2022/23",
  mas a lista diz 2020 e 2023) e 2025/26;
- 2019: as datas da RSSSF (9 a 25 de junho); o ogol tem o mesmo dia em outubro;
- 2014/15: o campeão, os 14 resultados conhecidos e a classificação final só com os pontos;
- clubes homônimos de cidades diferentes ficam separados, com a cidade no nome (clubes_cha.py);
- de 2018 a 2023, a RSSSF é a base dos jogos e o ogol a conferência.
A 2026/27 (em andamento) fica de fora. Não há era colonial (independência em 11/08/1960). As ligas regionais (a de
N'Djaména ou do Chari-Baguirmi, as zonas das "Regional Leagues"), as copas e a 2ª divisão ficam de fora.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (tsja05, tsja06, tsja08, tsja09, tsja2013, tsja2014,
tsja2016 a tsja2020, tsja2022, tsja2023 e tsja2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0:
logo depois do título da fase nacional ("Championnat National Intégral 2018", "Championnat National 2025/26"; o último
dos 40 primeiros, porque o topo repete os títulos num índice); linha final None: a copa, a supercopa, as ligas regionais ou
a navegação do fim da página (ler_rsssf.FIM_SEMPRE). O ogol ("Campeonato do Chade") tem os jogos de 2013 (a final) e de
2018 a 2023: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 34, de 1961/62 a 2025/26, como a lista de campeões da RSSSF (`tsjachamp.html`, "Number of Titles (32 known)"): 32 com campeão e 2016 e 2017 sem campeão (abandonadas). Temporadas como a lista: duas metades até 2000/01, ano civil de 2005 a 2008, 2009/10, 2013, 2014/15 (a LINAFOOT 2015), ano civil de 2016 a 2023 e 2025/26. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 2009/10 em diante a fase nacional, com só a final em 2013 e os resultados conhecidos em 2014/15); ogol (Campeonato do Chade: os jogos de 2013 e de 2018 a 2023, para conferir data e placar); Wikipédia (a lista de campeões do artigo en "Chad Premier League", 2ª fonte do campeão; a do fr "Championnat du Tchad de football", 3ª fonte; as tabelas dos artigos de temporada, 3ª fonte da tabela).

**Clubes:** o nome com a cidade ("Renaissance de N'Djaména", "Gazelle de Sarh"), porque há muitos homônimos; grafias de uma página a outra juntadas pela cidade e pela zona. Regras em `coleta/cha-1/clubes_cha.py`.

**Regras:** o placar é o da RSSSF (o oficial, quando ela dá o placar decidido fora de campo). A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e mata-mata, o campeão e o finalista em cima e os outros pela posição no grupo e pelos pontos. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 8.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (26): 1961/62, 1964/65, 1965/66, 1971/72, 1972/73, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2005, 2006, 2007, 2008, 2009/10, 2013, 2014/15.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 3 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 3 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 6 | 2 | 100% | 0% | 50% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 6 | 168 | 90% | 0% | 86% | 0% | 0% | 0% | 1% | 0.0 |
| 2020s | 4 | 223 | 100% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1961/62 a 2008: 1 clubes
- 2009/10: 4 clubes
- 2013: 2 clubes
- 2014/15: 12 clubes
- 2016: 6 clubes
- 2017: 15 clubes
- 2018 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1961/62 a 2025/26: 3

**Nome oficial:**

- 1961/62 a 2013: Championnat National
- 2014/15: Ligue Nationale de Football (LINAFOOT)
- 2016 a 2017: Championnat National (LINAFOOT)
- 2018 a 2023: Championnat National Intégral
- 2025/26: Championnat National

**Formato** (fases na ordem, do edicoes.csv):

- 1961/62 a 2008: sem jogos (só o campeão)
- 2009/10: jogos incompletos (só um jogo da 1ª rodada e a final)
- 2013: jogos incompletos (só a final)
- 2014/15: jogos incompletos (só 14 resultados conhecidos e a classificação final só com os pontos)
- 2016 a 2017: temporada não terminada
- 2018 a 2023: 2 grupos + mata-mata
- 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2009/10: Primeira fase (liga); Final (mata_mata, jogo_unico)
- 2017: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2018: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2020: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2022: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2023: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 23 edições
- RSSSF: 9 edições
- calculada com os jogos que a página traz: 2 edições

**Observações das edições:**

- 1961/62: a RSSSF só traz o campeão; a nota da lista diz que vários campeões antigos "presumably refer to winners of the Ligue de Chari Baguirmi (N'Djaména regional league) rather than a national league" (decisão do Guilherme: entram como a lista os dá)
- 1964/65: a RSSSF só traz o campeão; a nota da lista diz que vários campeões antigos "presumably refer to winners of the Ligue de Chari Baguirmi (N'Djaména regional league) rather than a national league" (decisão do Guilherme: entram como a lista os dá)
- 1965/66: a RSSSF só traz o campeão; a nota da lista diz que vários campeões antigos "presumably refer to winners of the Ligue de Chari Baguirmi (N'Djaména regional league) rather than a national league" (decisão do Guilherme: entram como a lista os dá)
- 1971/72: a RSSSF só traz o campeão; a nota da lista diz que vários campeões antigos "presumably refer to winners of the Ligue de Chari Baguirmi (N'Djaména regional league) rather than a national league" (decisão do Guilherme: entram como a lista os dá)
- 1972/73: a RSSSF só traz o campeão; a nota da lista diz que vários campeões antigos "presumably refer to winners of the Ligue de Chari Baguirmi (N'Djaména regional league) rather than a national league" (decisão do Guilherme: entram como a lista os dá)
- 1987/88: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá); a nota [*1] da lista cita uma notícia de que o Elect-Sport ganhou a final da Ligue de Chari Baguirmi contra o Renaissance (1-0, 30/07/1988)
- 1988/89: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 1989/90: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 1990/91: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 1991/92: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 1992/93: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 1993/94: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 1994/95: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 1995/96: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 1996/97: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 1997/98: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 1998/99: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 1999/00: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 2000/01: a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)
- 2005: a página da RSSSF (tsja05) só traz o campeão nacional ("National champions: Renaissance FC (N'Djaména)") e o jogo da Zona 6 (Sarh) do inter-regiões, que classifica para a fase nacional
- 2006: a página da RSSSF (tsja06) só traz o campeão nacional ("National champions: Renaissance FC (N'Djaména)") e os jogos da Zona 6 (Sarh) do inter-regiões
- 2007: a RSSSF só traz o campeão (não há página da temporada: a tsja07 dá 404)
- 2008: a página da RSSSF (tsja08) só traz os 13 classificados das ligas regionais e o campeão ("National Championship [Nov 20 - Dec 1] Champions: Elect Sport (N'Djamena)"), sem jogos
- 2009/10: a página da RSSSF (tsja09, "National Championship") só traz um jogo da 1ª rodada (ASLAD de Moundou 5-2 AS Mairie de Moussoro, 27/12/2009) e a final (Gazelle 3-1 Renaissance d'Abéché, 03/01/2010)
- 2013: a página da RSSSF só traz a final (Foullah Edifice 1-0 AS Clando de Bébédjia, 24/11) de um torneio de 12 clubes jogado de 17 a 24/11 em N'Djaména; o Elect-Sport d'Abéché foi um dos outros participantes
- 2014/15: a LINAFOOT 2015, 1ª edição com 12 clubes (de 07/02/2015; parada por falta de dinheiro e retomada em agosto): a página só traz 14 resultados (quase todos do Renaissance de N'Djaména) e a classificação final só com os pontos (Gazelle 54); "later, the federation decided to inscribe Ascot and Renaissance for the African club competition following a controversy over a Gazelle player with contracts with two clubs" (a Wikipédia en diz que o AS CotonTchad chegou a ser proclamado campeão e depois o título voltou ao Gazelle); fica o Gazelle da lista
- 2016: LINAFOOT 2016 suspensa por falta de dinheiro ("competition suspended for financial reasons") depois da 1ª fase da Zona de N'Djaména, sem a fase final; sem campeão (a lista da RSSSF: "abandoned"); só a Zona de N'Djaména da 1ª fase tem jogos (15 e 1 não jogado; o Gazelle em 1º); a tabela da página é a classificação
- 2017: Championnat National 2016/17 abandonado na fase final ("tournament apparently abandoned"); sem campeão (a lista da RSSSF: "abandoned"); a fase de zonas (Zona 1, N'Djaména, completa; Zonas 2 e 3 com poucos jogos) e a fase final de 11 clubes até o abandono, com a tabela dos resultados conhecidos (AS CotonTchad de N'Djaména em 1º); o Gazelle foi excluído no início da fase final; os 11 da fase final jogaram o campeonato de 2018 com o Gazelle
- 2018: dois grupos de 6, semifinais, disputa do 3º lugar e final (15/09 a 07/10/2018)
- 2019: dois grupos de 6 e a final (09 a 25/06/2019, as datas da RSSSF; o ogol tem os mesmos dias em outubro, decisão do Guilherme: ficam as da RSSSF)
- 2020: dois grupos de 6 e a final (27/09 a 08/10/2020, todos os jogos em N'Djaména; a página da RSSSF se chama "Chad 2019/20", a lista diz 2020); o Foullah Edifice perdeu todos os jogos por W.O. (um jogador com duas licenças); dois jogos da 5ª rodada do grupo B sem resultado
- 2022: dois grupos de 6 e a final (03 a 17/07/2022, todos os jogos em N'Djaména)
- 2023: dois grupos de 6 e a final (12 a 23/07/2023; a página da RSSSF se chama "Chad 2022/23", a lista diz 2023)
- 2025/26: liga nacional de 12 clubes em pontos corridos (13/12/2025 a 06/06/2026), "which replaced the championship playoff of 2025"; o Foullah Edifice de Moussoro foi ao play-off do rebaixamento (resultado não publicado) e o Scorpion caiu

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Renaissance de N'Djaména: 7
- Elect-Sport de N'Djaména: 7
- Tourbillon FC: 4
- Gazelle de N'Djaména: 3
- Yal Club: 2
- Postel 2000: 2
- Renaissance d'Abéché: 2
- AS CotonTchad de N'Djaména: 2
- Foullah Edifice de N'Djaména: 1
- AS PSI: 1
- Aiglons de N'Djaména: 1
- Sem campeão: 2016, 2017

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1961/62 | Renaissance de N'Djaména | — |
| 1964/65 | Renaissance de N'Djaména | — |
| 1965/66 | Renaissance de N'Djaména | — |
| 1971/72 | Yal Club | — |
| 1972/73 | Yal Club | — |
| 1987/88 | Elect-Sport de N'Djaména | — |
| 1988/89 | Renaissance de N'Djaména | — |
| 1989/90 | Elect-Sport de N'Djaména | — |
| 1990/91 | Tourbillon FC | — |
| 1991/92 | Elect-Sport de N'Djaména | — |
| 1992/93 | Postel 2000 | — |
| 1993/94 | Renaissance d'Abéché | — |
| 1994/95 | Postel 2000 | — |
| 1995/96 | AS CotonTchad de N'Djaména | — |
| 1996/97 | Tourbillon FC | — |
| 1997/98 | AS CotonTchad de N'Djaména | — |
| 1998/99 | Renaissance d'Abéché | — |
| 1999/00 | Tourbillon FC | — |
| 2000/01 | Tourbillon FC | — |
| 2005 | Renaissance de N'Djaména | — |
| 2006 | Renaissance de N'Djaména | — |
| 2007 | Renaissance de N'Djaména | — |
| 2008 | Elect-Sport de N'Djaména | — |
| 2009/10 | Gazelle de N'Djaména | Renaissance d'Abéché |
| 2013 | Foullah Edifice de N'Djaména | AS Clando de Bébédjia |
| 2014/15 | Gazelle de N'Djaména | AS CotonTchad de N'Djaména |
| 2016 | — | — |
| 2017 | — | — |
| 2018 | Elect-Sport de N'Djaména | AS CotonTchad de N'Djaména |
| 2019 | Elect-Sport de N'Djaména | AS CotonTchad de N'Djaména |
| 2020 | Gazelle de N'Djaména | Renaissance de N'Djaména |
| 2022 | Elect-Sport de N'Djaména | AS Santé d'Abéché |
| 2023 | AS PSI | Elect-Sport de N'Djaména |
| 2025/26 | Aiglons de N'Djaména | AS PSI |

**Rebaixados marcados na classificação:** 1 em 1 edições (só onde a tabela publicada marca a queda); quem mais caiu: Scorpion de Faya (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cha-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **tsja2016 · 31:** «Zone de N Djaména» → «»: a única zona com jogos; o título virava o grupo "DE"
- **tsja2017 · 135:** «Group A» → «»: a "Poule A" é a única da Zona 2: os jogos ficam no grupo da zona

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2017 · tsja2017:146:** [data = None] o play-off da Zona 2 não tem data na página (ficava com a de 19/05, dos jogos de cima)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2020 · tsja2020:93:** tabela do grupo B depois da 4ª rodada (de 5): não é a final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 8)

- **2014/15:** "Elect-Sport 1-0 champions Sarh": o adversário é o AS Kokaga, o "AS Kokaga (champions Sarh)" da lista de participantes (clubes_cha.py).
- **2014/15:** A Wikipédia en (artigo da temporada, "source: FTFA", atualizado em 15/06/2017) traz uma tabela com vitórias, empates, derrotas e gols, mas que não fecha: o Renaissance de N'Djaména com 25 jogos e 54 pontos (a RSSSF: 48), o AS Mirim e o FC Kebbi com 27 jogos e os mesmos números, o AS Wadi-Fira com 19, num campeonato de 22 rodadas; os pontos batem com a RSSSF em 7 dos 12 clubes. Fica a classificação da RSSSF, só com os pontos (decisão do Guilherme). O artigo também dá o Beadoum Monde (Gazelle, 28) como artilheiro: fica de fora (uma fonte só).
- **2017:** O Gazelle de N'Djaména, 1º da Zona 1, foi excluído no início da fase final ("Gazelle dns and excluded", jogo n/p com o AS CotonTchad de N'Djaména): fica depois dos 11 clubes da fase final, com a campanha da Zona 1.
- **2017:** Zona 2: o "Play off" Aslycod de Doba x Sonacim FC ("bt": o Lycod venceu, sem placar) entra no grupo da Zona 2; a Zona 2 classificou o AS CotonTchad de Moundou, o Lycod e o Abeilles du Mandoul (que não tem jogo na zona). Zona 3: só 3 jogos (o Eléphant de Zakouma também se classificou, sem jogo na zona).
- **2019:** Na lista "Top goalscorers" da Wikipédia en o artilheiro é o Hassane Brahim (Elect-Sport, sem os gols) e no artigo da temporada o Goyam César (Avenir de Sarh, 10); a RSSSF diz "Topscorer: Brahim Hassan (TP Elect-Sport)", sem os gols: o artilheiro fica de fora (sem duas fontes com os gols).
- **2020:** O ogol dá 0-0 em AS Mine de Faya x AS Santos de Moussoro (27/09), que a RSSSF dá como não jogado ("n/p"; a tabela conta 4 jogos de cada um), e em Espoir de Bongor x Or Noir de Doba e AS Mairie de Binder x Renaissance d'Abéché (06/10, 5ª rodada do grupo B), que a RSSSF lista sem resultado (" - "): os 0-0 do ogol parecem marcadores de jogo sem resultado; ficam os da RSSSF (os dois últimos fora do pacote).
- **2020:** Djarabé de Moundou x Renaissance de N'Djaména (06/10): a RSSSF só diz que o Djarabé perdeu ("lt"); o ogol dá 0-1. Fica sem placar, como a RSSSF.
- **2022:** O ogol chama o Gazelle de Sarh de "Gazelle FC" (com o código do Gazelle de N'Djaména) e o Espoir de Guéra de "Espoir De Bongor" (com o código do Espoir de Bongor) nos 9 jogos deles no grupo A; os placares e as datas batem com a RSSSF (clubes_cha.py liga os dois nomes em 2022).

### Identidade dos clubes

Regras em `coleta/cha-1/clubes_cha.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Chade: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição leva a cidade, no modelo "<clube> de <cidade>" das ligas francófonas ("Renaissance de N'Djaména",
  "Gazelle de Sarh"): o Chade tem muitos clubes homônimos de cidades diferentes, que a RSSSF distingue pela cidade entre
  parênteses (decisão do Guilherme, 24/12/2026, opção A: separados). Ficam sem a cidade só os nomes que não se repetem e
  não são genéricos ("Tourbillon FC", "AS PSI", "Postel 2000", "Yal Club", "FC Kebbi", "FC Amboko", "FC Onape").
- Homônimos separados:
  Renaissance FC de N'Djaména, de Abéché e de Moussoro (2019: "Renaissance (Moussoro)"); AS CotonTchad (o "Ascot" de
  N'Djaména) e AS Coton Tchad de Moundou ("Ascot (Moundou)", "AS Coton/Tchad (Moundou)", o "Cotontchad Moundou" do
  ogol); Gazelle de N'Djaména e de Sarh (2022); Aiglons de N'Djaména e de Hadjer-Lamis (2025/26: "Aiglons FC (ND)" e
  "(HL)"); Foullah Edifice de N'Djaména e de Moussoro (2025/26: o de N'Djaména jogava a liga regional enquanto o de
  Moussoro estava na liga nacional); Elect-Sport de N'Djaména e de Bongor (2023); AS Santé de Abéché e de Amdjarass
  (2022); AS Mairie de Moussoro (2009/10), de Binder (2020) e de Pala (2023); Espoir de Bongor (2020, 2025/26) e Espoir
  de Guéra (2022).
- Grafias de um clube só (a mesma cidade e a mesma zona, com a grafia variando de uma página a outra): "AS Lycot Doba"
  (2014/15), "Aslycod de Doba" e "AS Lycod de Doba" (2017, 2018); "FC Wadi-Fira" e "AS Wadi-Fira (Biltine)"; "FC AS
  Mirim (Mongo)", "AS Mirim Mongo" e "AS Mirim de Mongo"; "Eléphant de Zakouma d'Am-Timan" (2017 a 2019) e "Eléphant
  Zakouma du Salamat" (2023, 2025/26; Am-Timan é a capital do Salamat); "Scorpion de Faya (Bourkou)" (2019) e "Scorpion
  FC (Borkou)" (2025/26; Faya é a capital do Borkou); "Abeilles FC du Mandoul" e "Les Abeilles du Mandoul"; "AS
  Commune (Kélo)" = "AS Mairie" de Kélo ("AS Commune aka AS Mairie", 2019); o "Tout-puissant Elect Sports" da lista =
  "TP Elect-Sport FC"; o "AS Coton Chad" da lista = "AS CotonTchad".
- Nomes curtos que dependem do ano: "AS Coton Tchad" (e "AS Coton/Tchad") é o de Moundou em 2017 (a tabela da fase final
  tem os dois: "AS CotonTchad" e "AS Coton/Tchad") e o de N'Djaména nos outros anos; "Renaissance", "Gazelle",
  "Foullah Edifice", "Aiglons" e "Elect-Sport" sozinhos são os de N'Djaména; "Espoir FC" (2025/26) é o de Bongor; "AS
  Santé" (2025/26) é o de Abéché; "champions Sarh" (2014/15, "Elect-Sport 1-0 champions Sarh") é o AS Kokaga ("AS
  Kokaga (champions Sarh)" na lista de participantes).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** os anos de campeão desconhecido (1962/63, 1963/64, 1966/67 a 1970/71, 1973/74 a 1977/78, 1986/87, 2001/02 e 2002/03), os não disputados (1978 a 1986, 2003/04, 2010, 2011, 2012, 2014, 2021, 2024 e 2025), a 2026/27 (em andamento), as ligas regionais (a de N'Djaména ou do Chari-Baguirmi e as zonas das "Regional Leagues"), as copas, a supercopa e a 2ª divisão.
- **Edições sem jogos** (23): 1961/62, 1964/65, 1965/66, 1971/72, 1972/73, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2005, 2006, 2007, 2008.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1961/62 a 2008 só com o campeão (23 edições; a RSSSF não tem página antes de 2002, e as de 2005, 2006 e 2008 só dão o campeão); 2009/10 com 2 jogos, 2013 só com a final e 2014/15 com 14 resultados e a classificação só com os pontos. A nota da lista da RSSSF diz que vários campeões antigos talvez sejam os da liga de N'Djaména. Fonte que resolveria: o arquivo da Fédération Tchadienne de Football Association (FTFA) ou a imprensa de N'Djaména (Tchadinfos, Le Progrès).
- Decisões do Guilherme (24/12, opção A em todas): fora 2010, 2011, 2012 e 2014 (só a liga de N'Djaména), os anos de campeão desconhecido (inclusive 2001/02 e 2002/03) e os não disputados (inclusive 2003/04, 2021, 2024 e 2025); 2016 e 2017 sem campeão, com a Zona de N'Djaména de 2016 e as zonas e a fase final de 2017; rótulos como a lista; em 2019 as datas da RSSSF; homônimos separados, com a cidade no nome.
- 2017 com só 6 jogos nas Zonas 2 e 3 e a fase final com a tabela dos resultados conhecidos (o Gazelle, excluído, depois dos 11 da fase final); 2020 com a tabela do grupo B só da 4ª rodada (fora da conferência; o grupo B pelos jogos, na ORDEM_FINAL); a tabela da Wikipédia en de 2014/15 não fecha (25 e 27 jogos num campeonato de 22 rodadas); o play-off do rebaixamento da 2025/26 sem resultado.
- Artilheiros: nenhum com duas fontes (COD1-009; em 2019 a RSSSF dá o Brahim Hassan sem os gols e a Wikipédia en dá o Hassane Brahim na lista e o Goyam César no artigo da temporada); autores dos gols só em 3 finais (7 gols); cartões, nenhum.
- Identidade a conferir: AS CotonTchad de N'Djaména (o Ascot) x AS CotonTchad de Moundou (em 2017 o "AS Coton/Tchad" é o de Moundou); Renaissance de N'Djaména, d'Abéché e de Moussoro; Gazelle de N'Djaména e de Sarh; Aiglons de N'Djaména e de Hadjer-Lamis; Foullah Edifice de N'Djaména e de Moussoro; Elect-Sport de N'Djaména e de Bongor; AS Lycod de Doba = Lycot = Aslycod; Eléphant de Zakouma (d'Am-Timan = du Salamat); Scorpion de Faya (Bourkou = Borkou); AS Commune de Kélo = AS Mairie de Kélo. O ogol erra o mês de 2019 (outubro no lugar de junho), troca o mando da final de 2020 e chama o Gazelle de Sarh e o Espoir de Guéra de "Gazelle FC" e "Espoir De Bongor" em 2022.

## 10. Arquivos e comandos

Código em `coleta/cha-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato do Chade no ogol ("Campeonato do Chade", competição 2991) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Chade para data/coleta/cha-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Chade, em inglês ("Chad Premier League") e em francês |
| `clubes_cha.py` | Identidade dos clubes do Chade: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato do Chade: nomes reconhecidos e soma dos jogos x tabelas publicadas pela |
| `edicoes.py` | Edições do campeonato nacional do Chade (cha-1): de 1961/62 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional do Chade, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Chade e grava o pacote em data/coleta/cha-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato do Chade: trechos das páginas da RSSSF (data/coleta/cha-1/rsssf/) com o leitor |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py, com o 3º passo da les-1 e os mandos |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/cha-1/wikipedia/en_<temporada>.txt; sem ele, o |

- Fontes baixadas: `data/coleta/cha-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-cha-1/`.
- Pacote: `data/coleta/cha-1/pacote/`; relatório: `docs/coleta/cha-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/cha-1/baixar_ogol.py
python coleta/cha-1/baixar_rsssf.py
python coleta/cha-1/baixar_wikipedia.py
python coleta/cha-1/importar.py
python coleta/cha-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py cha-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

