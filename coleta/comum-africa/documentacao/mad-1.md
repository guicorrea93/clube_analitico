# Campeonato Malgaxe (`mad-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/mad-1/pacote/`, do código `coleta/mad-1/` e do relatório `docs/coleta/mad-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 62, de 1960 a 2025/26; 33 sem jogos.
- **Jogos:** 2119 (2044 com placar); **gols:** 6101; **gols com autor:** 96 (2%); **cartões:** 0.
- **Clubes:** 228; **artilheiros:** 1 edições com artilheiro (1 linhas, com empates).
- **Classificação final:** 62 edições; **tabelas publicadas guardadas para conferência:** 729 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional de Madagascar (Championnat National, Ligue des Champions, THB Champions League, Pro League, Pureplay Football League) de 1960 a 2025/26, como a lista de campeões da RSSSF: 61 campeões e a 2019/20 sem campeão (abandonada pela Covid-19). Ficam de fora 1956 (era colonial), 1957 a 1959 e 1964 a 1966 (campeão desconhecido) e 1976 e 1984 (sem campeonato). De 1960 a 1997 só o campeão; até 2019, a fase nacional entre os campeões regionais (sem as ligas regionais).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional de Madagascar (mad-1): de 1960 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12/2026, opção A em todas as decisões): o campeonato
nacional desde a independência (26/06/1960), como a lista da RSSSF (tablesm/madagchamp.html, "National Championship"):
62 edições, 61 com campeão e a 2019/20 sem campeão (Pro League abandonada pela Covid-19).
- Ficam de fora: o campeonato regional de Antananarivo de 1935 a 1937 e o nacional de 1956 (era colonial); 1957 a 1959
  e 1964 a 1966 (campeão "not known" na RSSSF; as Wikipédias dão o COSFAP em 1964-66, sem fonte); 1976 e 1984 ("no
  competition"); a Division 2 de 2019 e a Ligue des Champions de 2020 em diante (o 2º nível); a 2026/27.
- 1962 e 1963: a AS Fortior campeã, com a nota da RSSSF ("[*] on occasion of AS Fortior's title 2000 it was reported
  that they also won titles in 1962 and 1963, 27 (?!) years before"). 1969: US Fonctionnaires (RSSSF, Wikipédia pt e
  ogol; as Wikipédias en e fr dão o USCA Foot).
- Até 2019 o campeonato nacional é a fase nacional entre os campeões regionais (Ligue des Champions, THB Champions
  League): entra só ela, com todas as fases e sedes; as ligas regionais (a de Antananarivo, a ALFA de Analamanga, a de
  Vakinankaratra...) ficam de fora. Em 2019, a Phase 1 e a Division 1 (a Division 2, dos 3º a 5º da Phase 1, fica de
  fora). De 2019/20 em diante, a liga nacional (Pro League, Pureplay Football League): conferências e playoffs.
- 2024/25: como a RSSSF, o grupo nacional único (com a 1ª rodada transportada das conferências) e o playoff; as três
  conferências do começo (anuladas) viram nota.

Temporadas: ano civil até 2019 (1999 e 2000 separados: a página madag00 se chama "1999/2000", mas o rótulo da lista é
"2000"); depois, 2019/20, 2021, 2021/22, 2022/23, 2024 (a página se chama "2023/24", mas a liga foi de fevereiro a
julho de 2024), 2024/25 e 2025/26, como a lista da RSSSF.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (madag98, madag99, madag00 ... madag09, madag2010 ...
madag2026). De 1960 a 1997 não há página com a fase nacional (a madag92 só traz a liga de Antananarivo): só o campeão
da lista. trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da fase nacional
(ler_rsssf.secao); linha final None: a copa, as ligas regionais ou outra competição (ler_rsssf.FIM_SEMPRE). O ogol
("Campeonato do Madagáscar") tem os jogos de 2014 em diante (poucos até 2019): 2ª fonte (data e placar), casado em
outras_fontes.
```

**Edições:** 62, de 1960 a 2025/26, como a lista de campeões da RSSSF (`madagchamp.html`, "National Championship"): 61 com campeão e a 2019/20 sem campeão (Pro League abandonada pela Covid-19). Temporadas: ano civil até 2019; depois 2019/20, 2021, 2021/22, 2022/23, 2024, 2024/25 e 2025/26, como a lista. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada de 1998 em diante, com a fase nacional: de 1998 a 2001 só parte dos jogos, de 2002 em diante todas as fases); ogol (Campeonato do Madagáscar: os jogos de 2014 em diante, poucos até 2019, para conferir data e placar); Wikipédia em francês (a lista de campeões, 2ª fonte do campeão, e as tabelas dos artigos de temporada de 2010 em diante, 3ª fonte, que citam a RSSSF).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas ("renamed", "aka", "formerly"); fusão faz clube novo. Regras em `coleta/mad-1/clubes_mad.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada: a da fase final (Poule des As) dá as primeiras posições e os outros clubes vêm pela fase em que pararam (a tabela do grupo dessa fase). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols). Em 2010, 2011 e 2012 o empate ia aos pênaltis (2 pontos para quem ganhava a disputa, 1 para quem perdia): o ajuste de pontos da classificação é isso.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 24.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2011.
- **Edições sem tabela para conferir** (37): 1960, 1961, 1962, 1963, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 9 | 33% | 0% | 89% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 519 | 91% | 0% | 86% | 0% | 0% | 0% | 5% | 0.0 |
| 2010s | 11 | 990 | 100% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 601 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1960 a 1997: 1 clubes
- 1998: 2 clubes
- 1999: 7 clubes
- 2000: 2 clubes
- 2001: 4 clubes
- 2002: 9 clubes
- 2003: 19 clubes
- 2004: 18 clubes
- 2005: 29 clubes
- 2006: 32 clubes
- 2007: 31 clubes
- 2008: 22 clubes
- 2009: 20 clubes
- 2010 a 2011: 24 clubes
- 2012: 22 clubes
- 2013: 24 clubes
- 2014: 23 clubes
- 2015: 22 clubes
- 2016 a 2017: 24 clubes
- 2018: 23 clubes
- 2019: 24 clubes
- 2019/20: 12 clubes
- 2021: 13 clubes
- 2021/22 a 2024: 16 clubes
- 2024/25: 12 clubes
- 2025/26: 15 clubes

**Pontos por vitória:**

- 1960 a 2025/26: 3

**Nome oficial:**

- 1960 a 2001: Championnat National
- 2002 a 2007: Ligue des Champions
- 2008 a 2019: THB Champions League
- 2019/20 a 2022/23: Pro League
- 2024 a 2024/25: Pureplay Football League
- 2025/26: Pro League

**Formato** (fases na ordem, do edicoes.csv):

- 1960 a 1997: sem jogos (só o campeão)
- 1998 a 2001: jogos incompletos (só os resultados que a página traz)
- 2002: pontos corridos + fase final
- 2003: 2 grupos + 4 grupos + 2 grupos + mata-mata
- 2004: 3 grupos + pontos corridos + mata-mata
- 2005: 6 grupos + 2 grupos + pontos corridos + mata-mata
- 2006 a 2007: 8 grupos + 4 grupos + 2 grupos + fase final
- 2008: 4 grupos + fase final
- 2009 a 2010: 6 grupos + desempate + 4 grupos + fase final
- 2011 a 2018: 4 grupos + 2 grupos + fase final
- 2019: 4 grupos + fase final
- 2019/20: temporada não terminada
- 2021: 2 grupos + fase final
- 2021/22: 2 grupos + mata-mata
- 2022/23: 2 grupos + desempate + mata-mata
- 2024: 2 grupos + grupo do rebaixamento + mata-mata
- 2024/25: pontos corridos + mata-mata
- 2025/26: 2 grupos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1999: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2001: Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2002: Primeira fase (liga); Fase final (liga)
- 2003: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 4 grupos); Terceira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004: Primeira fase (grupos, 3 grupos); Segunda fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005: Primeira fase (grupos, 6 grupos); Segunda fase (grupos, 2 grupos); Terceira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 2006: Primeira fase (grupos, 8 grupos); Segunda fase (grupos, 4 grupos); Terceira fase (grupos, 2 grupos); Fase final (liga)
- 2007: Primeira fase (grupos, 8 grupos); Segunda fase (grupos, 4 grupos); Terceira fase (grupos, 2 grupos); Fase final (liga)
- 2008: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 4 grupos); Fase final (liga)
- 2009: Primeira fase (grupos, 6 grupos); Desempate (mata_mata, jogo_unico); Segunda fase (grupos, 4 grupos); Fase final (liga)
- 2010: Primeira fase (grupos, 6 grupos); Desempate (mata_mata, jogo_unico); Grupo de desempate (liga); Segunda fase (grupos, 4 grupos); Fase final (liga)
- 2011: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 2012: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 2013: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 2014: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 2015: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 2016: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 2017: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 2018: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 2019: Primeira fase (grupos, 4 grupos); Fase final (liga)
- 2021: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2021/22: Primeira fase (grupos, 2 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2022/23: Primeira fase (grupos, 2 grupos); Desempate (mata_mata, jogo_unico); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2024: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (grupos, 2 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2024/25: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2025/26: Primeira fase (grupos, 2 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 33 edições
- RSSSF: 26 edições
- calculada com os jogos que a página traz: 3 edições

**Observações das edições:**

- 1960: campeão só na RSSSF (fonte: o livro "Football...quand tu nous tiens", de Bertin Andriamiharinosy e Marius Rasoanaivo, 1989); as Wikipédias e o ogol começam em 1962
- 1961: campeão só na RSSSF (fonte: o livro "Football...quand tu nous tiens", de Bertin Andriamiharinosy e Marius Rasoanaivo, 1989); as Wikipédias e o ogol começam em 1962
- 1962: título que a RSSSF marca com dúvida: "on occasion of AS Fortior's title 2000 it was reported that they also won titles in 1962 and 1963, 27 (?!) years before" (as Wikipédias en, fr e pt e o ogol dão o mesmo campeão)
- 1963: título que a RSSSF marca com dúvida: "on occasion of AS Fortior's title 2000 it was reported that they also won titles in 1962 and 1963, 27 (?!) years before" (as Wikipédias en, fr e pt e o ogol dão o mesmo campeão)
- 1967: campeão da RSSSF (fonte: o livro de Andriamiharinosy e Rasoanaivo, 1989) e das Wikipédias; o ogol não tem a edição
- 1969: campeão US Fonctionnaires, como a RSSSF, a Wikipédia pt e o ogol; as Wikipédias en e fr dão o USCA Foot
- 1998: a página só traz a final da fase nacional (DSA 3-1 AS FTM)
- 1999: a página traz o torneio final incompleto: o grupo A com 3 jogos (o COJI Saifi não compareceu), o grupo B com 3 jogos (um abandonado) e 2 sem resultado, e a final (AS Fortior 0-0 DSA, 4-3 nos pênaltis)
- 2000: a página só traz a final da fase nacional ("Ligue de Champions": AS Fortior 3-2 Club S Namakia, na prorrogação) e os eliminados (DSA e SOE); o resto da página é a liga de Antananarivo, abandonada
- 2001: a página só traz o 1º e o 2º de cada grupo (Pool A: AS Adema e AS Jirama de Fianarantsoa; Pool B: SOE e AS Fortior), as semifinais e a final (SOE 1-0 AS Adema)
- 2010: empate seguido de pênaltis: 2 pontos para quem ganha a disputa e 1 para quem perde (os desempates de três clubes de 2010: 3 e 0)
- 2011: empate seguido de pênaltis: 2 pontos para quem ganha a disputa e 1 para quem perde (os desempates de três clubes de 2010: 3 e 0)
- 2012: empate seguido de pênaltis: 2 pontos para quem ganha a disputa e 1 para quem perde (os desempates de três clubes de 2010: 3 e 0)
- 2019: entram a Phase 1 e a Division 1 (a fase final, em turno único); a Division 2 (os 3º a 5º da Phase 1, o 2º nível) fica de fora
- 2019/20: Pro League suspensa em 20/03/2020 (Covid-19) e abandonada em 15/08/2020, sem campeão declarado (RSSSF: "abandoned"; Wikipédia en: "Not finished")
- 2021: os jogos que faltavam nas conferências não foram disputados e ninguém caiu ("the remaining matches were not played and no clubs were relegated"); o Championship Playoff foi um quadrangular
- 2024/25: as três conferências do começo foram anuladas na reorganização (quatro clubes se recusaram a jogar e foram excluídos: 3FB Toliara, ASA Diana, FC Théo e Zanak'Ala FC); entram o grupo nacional único, com o 1º jogo de cada clube transportado, e o playoff
- 2025/26: o AS Fanalamanga desistiu antes de jogar ("withdrew"): a Conferência Norte ficou com 7 clubes

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- CNaPS Sport: 7
- AS Fortior: 4
- AS Sotema: 4
- AS Adema: 4
- Fortior Club de la Côte Ouest: 3
- ASSM Elgeco Plus: 3
- AS Corps Enseignant: 3
- MMM Toamasina: 2
- Dinamo Fima: 2
- BTM Antananarivo: 2
- Domoina Soavina Atsimondrano: 2
- Ajesaia: 2
- Fosa Juniors FC: 2
- CFFA: 2
- Racing Club de Antananarivo: 1
- Racing Club de Nosy Be: 1
- Fitarikandro: 1
- US Fonctionnaires de Antananarivo: 1
- JSA Antalaha: 1
- AS Somasud: 1
- JOS Nosy Be: 1
- COSFAP: 1
- ASF Fianarantsoa: 1
- FC Rainizafy: 1
- FC Fobar: 1
- FC BFV: 1
- Stade Olympique de l'Emyrne: 1
- Ecoredipharm: 1
- USJF/Ravinala: 1
- USCA Foot: 1
- Académie Ny Antsika: 1
- Japan Actuel's FC: 1
- Disciples FC: 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1960 | Racing Club de Antananarivo | — |
| 1961 | Fortior Club de la Côte Ouest | — |
| 1962 | AS Fortior | — |
| 1963 | AS Fortior | — |
| 1967 | Racing Club de Nosy Be | — |
| 1968 | Fitarikandro | — |
| 1969 | US Fonctionnaires de Antananarivo | — |
| 1970 | MMM Toamasina | — |
| 1971 | ASSM Elgeco Plus | — |
| 1972 | Fortior Club de la Côte Ouest | — |
| 1973 | JSA Antalaha | — |
| 1974 | AS Corps Enseignant | — |
| 1975 | AS Corps Enseignant | — |
| 1977 | AS Corps Enseignant | — |
| 1978 | ASSM Elgeco Plus | — |
| 1979 | Fortior Club de la Côte Ouest | — |
| 1980 | MMM Toamasina | — |
| 1981 | AS Somasud | — |
| 1982 | Dinamo Fima | — |
| 1983 | Dinamo Fima | — |
| 1985 | AS Sotema | — |
| 1986 | BTM Antananarivo | — |
| 1987 | JOS Nosy Be | — |
| 1988 | COSFAP | — |
| 1989 | AS Sotema | — |
| 1990 | ASF Fianarantsoa | — |
| 1991 | AS Sotema | — |
| 1992 | AS Sotema | — |
| 1993 | BTM Antananarivo | — |
| 1994 | FC Rainizafy | — |
| 1995 | FC Fobar | — |
| 1996 | FC BFV | — |
| 1997 | Domoina Soavina Atsimondrano | — |
| 1998 | Domoina Soavina Atsimondrano | AS FTM |
| 1999 | AS Fortior | Domoina Soavina Atsimondrano |
| 2000 | AS Fortior | Club S Namakia |
| 2001 | Stade Olympique de l'Emyrne | AS Adema |
| 2002 | AS Adema | Domoina Soavina Atsimondrano |
| 2003 | Ecoredipharm | Stade Olympique de l'Emyrne |
| 2004 | USJF/Ravinala | AS Fortior |
| 2005 | USCA Foot | USJF/Ravinala |
| 2006 | AS Adema | Académie Ny Antsika |
| 2007 | Ajesaia | AS Adema |
| 2008 | Académie Ny Antsika | AS Adema |
| 2009 | Ajesaia | Académie Ny Antsika |
| 2010 | CNaPS Sport | Académie Ny Antsika |
| 2011 | Japan Actuel's FC | CNaPS Sport |
| 2012 | AS Adema | Tana FC Formation |
| 2013 | CNaPS Sport | ASSM Elgeco Plus |
| 2014 | CNaPS Sport | AS Adema |
| 2015 | CNaPS Sport | 3FB Toliara |
| 2016 | CNaPS Sport | ASSM Elgeco Plus |
| 2017 | CNaPS Sport | ASSM Elgeco Plus |
| 2018 | CNaPS Sport | Fosa Juniors FC |
| 2019 | Fosa Juniors FC | AS Adema |
| 2019/20 | — | — |
| 2021 | AS Adema | COSFA |
| 2021/22 | CFFA | Ajesaia |
| 2022/23 | Fosa Juniors FC | AS Fanalamanga |
| 2024 | Disciples FC | ASSM Elgeco Plus |
| 2024/25 | ASSM Elgeco Plus | COSFA |
| 2025/26 | CFFA | Ajesaia |

**Rebaixados marcados na classificação:** 6 em 3 edições (só onde a tabela publicada marca a queda); quem mais caiu: Five FC (1), ASJF Capricorne (1), AS JET-Kintana FC (1), Tia Kitra (1), KFCA (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2003: FC Jirama de Antsirabe +1
- 2007: FC JEM Manakara +1
- 2010: AS Fortior -1
- 2010: Voromaherin'Alaotra -1
- 2011: ASCUM +1
- 2011: Racing Club de Nosy Be +1
- 2011: HZAM Amparafaravola +1
- 2011: FC2A Amboasary Atsimo +1
- 2011: Fitamy Mampikony +1
- 2011: Fomela Club +2
- 2011: AS BAS +1
- 2011: RDN Arivonimamo +1
- 2011: MMM Vohipeno +2
- 2011: FC Maeva +1
- 2011: Olympique de Menabe +1
- 2011: ASJ Sainte-Marie +1
- 2011: FC Joël +1
- 2012: Tanora Heranton'i Manakara FC +1
- 2012: Terrible de la Côte Ouest +1
- 2012: Toamasina FC +1
- 2012: FC2A Amboasary Atsimo +1
- 2012: FC Vakinankaratra +1
- 2012: AS Comato +1
- 2012: FCA Ilakaka +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mad-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 12)

- **madag08 · 269:** «Varatraza Antsohihy» → «Voromaherin Alaotra»: os jogos do Carré d'As põem o Varatraza Antsohihy, mas a tabela final e a 2ª fase dão o Voromaherin'Alaotra (a campanha dos três jogos é a dele na tabela)
- **madag08 · 274:** «Varatraza Antsohihy» → «Voromaherin Alaotra»: os jogos do Carré d'As põem o Varatraza Antsohihy, mas a tabela final e a 2ª fase dão o Voromaherin'Alaotra (a campanha dos três jogos é a dele na tabela)
- **madag08 · 280:** «Varatraza Antsohihy» → «Voromaherin Alaotra»: os jogos do Carré d'As põem o Varatraza Antsohihy, mas a tabela final e a 2ª fase dão o Voromaherin'Alaotra (a campanha dos três jogos é a dele na tabela)
- **madag98 · 15:** «[DSA = Domoina Soavina Atsimondrano]» → «»: a nota da sigla não é a lista dos autores
- **madag99 · 66:** «Domoina Soavina Atsimondrano» → «Domoina Soavina Atsimondrano  [4-3 pen]»: a nota de baixo ("AS Fortior won 4-3 on penalties") vai para o jogo, como os pênaltis
- **madag99 · 67:** «[AS Fortior won 4-3 on penalties]» → «»: a nota dos pênaltis foi para a linha do jogo
- **madag05 · 219:** «[no extra time played]» → «»: a nota (sem prorrogação) não é a lista dos autores
- **madag05 · 226:** «[USJF/Ravinala refused to play, stating several regulations (to» → «»: a nota do W.O. não é a lista dos autores (fica na explicação de 2005)
- **madag05 · 227:** «have same referees) were not followed; Uscafoot won by default]» → «»: a nota do W.O. não é a lista dos autores (fica na explicação de 2005)
- **madag00 · 164:** «Lydien (2nd half extra time on penalty)» → «Lydien (pen)»: o gol do Lydien foi de pênalti no 2º tempo da prorrogação (a página não dá o minuto)
- **madag07 · 316:** «3  1  0  1  3- 4» → «3  1  0  2  3- 4»: a linha soma 2 resultados em 3 jogos; os jogos do FC Fagnany dão 1 vitória e 2 derrotas (3-4)
- **madag07 · 317:** «3  0  0  2  1- 7» → «3  0  0  3  1- 7»: a linha soma 2 resultados em 3 jogos; os jogos do FC Tiko dão 3 derrotas (1-7)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 8)

- **2005 · madag05:81:** [grupo = B] jogo do grupo B listado no fim do grupo F (os dois clubes são do grupo B)
- **2005 · madag05:82:** [grupo = B] jogo do grupo B listado no fim do grupo F (os dois clubes são do grupo B)
- **2005 · madag05:83:** [grupo = B] jogo do grupo B listado no fim do grupo F (os dois clubes são do grupo B)
- **2005 · madag05:84:** [grupo = B] jogo do grupo B listado no fim do grupo F (os dois clubes são do grupo B)
- **2005 · madag05:85:** [grupo = B] jogo do grupo B listado no fim do grupo F (os dois clubes são do grupo B)
- **2005 · madag05:78:** [wo_v] a página diz que o jogo foi dado ao USJF/Ravinala (o USERJ usou um jogador irregular), sem o placar dado
- **2002 · madag02:35:** [anulado] o FCO não compareceu ("awarded 0-0 win to DSA, cancelled?") e a tabela não conta o jogo (o DSA tem 6 jogos)
- **2003 · madag03:238:** [wo_m] o Aigles não compareceu ("Aigles dns"): vitória do DSA, que a tabela conta sem gols ("w/o goals awarded match round 1")

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 1)

- **2002:** AS Adema 149-0 SOE (Fase final, rsssf:madag02:123) o SOE marcou 149 gols contra em protesto contra uma decisão do árbitro ("SOE scored 149 own goals in protest over a refereeing decision"); a tabela da página conta o placar

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2024/25 · madag2025:149:** tabela do começo do grupo nacional ("Table at start": só o jogo transportado das conferências)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 16)

- **1969:** Divergência que fica: as Wikipédias fr e en dão o USCA Foot; vale a RSSSF (US Fonctionnaires), com a Wikipédia pt e o ogol (decisão do Guilherme, 23/12).
- **2002:** Fase final, 6ª rodada: AS Adema 149-0 SOE, o recorde mundial de placar (gols contra do SOE em protesto); a linha da página tem placar de três algarismos e entra à mão (EXTRAS). USA x DSA, a última partida, não foi jogada ("DSA finished second so did not lose this match").
- **2003:** 2ª fase: o "FC Jirama" do grupo A é o de Mahajanga e o do grupo B o de Antsirabe, como as tabelas dos grupos (TROCA_FAIXA). 3ª fase, grupo A: o Lazan'Antalaha desistiu e os cinco jogos dele não foram jogados; a tabela dá 8 pontos ao FC Jirama de Antsirabe, com 2 vitórias e 1 empate (7): fica a tabela publicada.
- **2005:** 1ª fase: a página não traz tabelas (os clubes que não passaram de fase ficam com a campanha calculada) e lista no grupo F cinco jogos do grupo B (CORRIGE); o jogo do USERJ com o USJF/Ravinala foi dado ao USJF (jogador irregular), sem o placar dado.
- **2005:** Final: 0-0 em 20/11/2005 (sem prorrogação); o jogo de desempate de 27/11 foi adiado e o de 04/06/2006 não foi jogado: o USJF/Ravinala se recusou e o USCA Foot ganhou por W.O. ("Uscafoot won by default"), campeão como na lista da RSSSF.
- **2007:** 3ª fase, grupo 1: as linhas do FC Fagnany e do FC Tiko na tabela somam 2 resultados em 3 jogos; os jogos dão uma derrota a mais a cada um (CONSERTA_TEXTO). 1ª fase, grupo 5: a tabela dá 1 ponto ao FC JEM, com 1 jogo e 1 derrota (o W.O. sobre o FC Imango, excluído, não conta): fica a tabela publicada.
- **2008:** Carré d'As: os três jogos põem o Varatraza Antsohihy, mas a tabela final e a 2ª fase dão o Voromaherin'Alaotra (vencedor do grupo 2 da 2ª fase; o Varatraza foi 2º do grupo 4), com a campanha exata dos três jogos: o nome foi trocado nos jogos (CONSERTA_TEXTO).
- **2010:** Dois empates triplos foram decididos num "Playoff" de três clubes em turno único (o grupo F da Phase 1 e o grupo 2 da Phase 2), com tabela própria ("all wins counted for 3 points and all losses for 0, whether after 90 minutes, extra time or penalties"): ficam como "Grupo de desempate".
- **2011:** Divergência que fica (sem terceira fonte independente): na tabela do grupo 2 da Phase 2, o Académie Ny Antsika tem 2-2 nos gols, mas os três jogos somam 3-3 (2-0 ASJF Capricorne, 1-1 ASCUM, 0-2 FCE; os outros três clubes do grupo fecham); a Wikipédia fr copia a tabela da RSSSF.
- **2021:** O ogol tem 8 jogos de abril e maio de 2021 com o resultado "ANU" (não jogados: a RSSSF diz que os jogos que faltavam não foram disputados); ficam fora do casamento.
- **2021/22:** O ogol põe a ida das quartas de final em 17/03/2022, antes do fim das conferências (27/03); fica a data da RSSSF (10/04), e os 4 jogos não casam (o placar é o mesmo).
- **2021/22:** O ogol chama a Disciples FC de "CNaPS Sport" (usa a página do clube antigo para o clube da fusão de 2021): os jogos casam com os da Disciples FC na RSSSF.
- **2024:** O ogol chama a Disciples FC de "CNaPS Sport" (usa a página do clube antigo para o clube da fusão de 2021): os jogos casam com os da Disciples FC na RSSSF.
- **2024/25:** As três conferências do começo (Norte, Centro e Sul, de 30/11 a 15/12/2024) foram anuladas na reorganização: quatro clubes (3FB Toliara, ASA Diana, FC Théo e Zanak'Ala FC) se recusaram a jogar no formato novo e foram excluídos, e os outros doze foram para um grupo nacional único, com o resultado do primeiro jogo transportado. Entram, como a RSSSF, o grupo nacional e o playoff; o jogo da 2ª rodada da conferência Norte (Tsaramandroso Formation 1-2 Fosa Juniors) fica de fora ("annulled after reorganisation").
- **2024/25:** O ogol chama a Disciples FC de "CNaPS Sport" (usa a página do clube antigo para o clube da fusão de 2021): os jogos casam com os da Disciples FC na RSSSF.
- **2025/26:** O ogol chama a Disciples FC de "CNaPS Sport" (usa a página do clube antigo para o clube da fusão de 2021): os jogos casam com os da Disciples FC na RSSSF.

### Identidade dos clubes

Regras em `coleta/mad-1/clubes_mad.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Madagascar: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("AS Adema", "CNaPS Sport", "ASSM Elgeco Plus").
  Nomes que se repetem em outras regiões ou em outros países levam a cidade ("AS Jirama de Fianarantsoa", "Racing Club
  de Antananarivo", "3FB Toliara", "JSA Antalaha").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (madagchamp.html) e pelas notas das páginas
  ("renamed", "aka", "formerly"):
  ASSM Elgeco Plus = AS Saint-Michel = AS St.-Michel Elgeco Plus ("[includes AS Saint-Michel]", decisão do Guilherme,
  23/12); Disciples FC = CS-DFC ("CS-DFC were renamed Disciples FC", 2021/22); FC Rouge = Inate FC Rouge = Inate FC
  ("Inate FC Rouge were apparently renamed FC Rouge", 2024/25); Tanora Heranton'i Manakara FC = Tiavo Tem = THEM FC
  ("Tiavo Tem were renamed Tanora Heranton i Manakara FC", 2014); ASA Diana = ASA Nosy Be ("ASA Nosy Be were renamed
  ASA Diana", 2022/23); FC Maeva = Maharavo Maeva FC = MMFC ("[aka MMFC]", 2015); FC2A = FC Amboasary Atsimo ("aka FC2A
  Amboasary"); ASJ Ambodifotaka = ASJ Sainte-Marie ("[aka ASJ Sainte Marie]", 2008); DCF Tôlanaro = DCF Fort Dauphin
  ("formerly Fort Dauphin", 2019); AS Fortior = AS Fortior de la Côte Est (Toamasina); Fortior Club de la Côte Ouest =
  FCO (Mahajanga); AS Corps Enseignant = AS Corps Enseignement (Toliara); BFV = FC BFV/SG; Fosa Juniors FC = Fosa
  Juniors Elite FC = SOM-Fosa Juniors FC; RFM Mahasolo = RFM/AS Andry = AS Andry (Tsiroanomandidy, Bongolava); AS BAS =
  USA BAS (Tsiroanomandidy); AS JET Mada = RTS-Jet Mada (Itasy); Terrible de la Côte Ouest = TCO (Boeny); JS Antalaha
  (o "Antalaha" campeão de 1973) = JSA Antalaha; JOS Nosy Be = Jos Nosy-Bé (Hell-Ville); Olympique de Menabe = FC Grand
  Olympique (os jogos de 2011 e 2013 põem um nome e as tabelas o outro); ASJF Capricorne = AS JFC Capricorne (a
  Wikipédia en: "ASJFC Capricorne", Atsimo-Andrefana).
- Separados (fusão, que faz um clube novo, como na decisão do Guilherme de 23/12 sobre a CNaPS): CNaPS Sport e Disciples
  FC ("CNaPS Sports and Disciples FC merged into CS-DFC", 2021: a CS-DFC, renomeada Disciples FC, segue a Disciples FC);
  AS Adema e A Dato FC ("AS Adema merged with Dato FC into A Dato FC", 2021); FCA Ilakaka e Mama FCA ("FCA Ilakaka
  merged with Mama FC into Mama FCA"); AS JET Mada e AS JET-Kintana FC ("AS JET-Mada and Kintana FC merged into AS
  JET-Kintana FC", 2021); AS Avenir Sainte-Anne (fusão do FC Avenir du Sud com a AS Sainte-Anne, 2024/25). Sem nota que
  os ligue: os Jirama de cada cidade (Fianarantsoa, Antsirabe, Mahajanga, Sava); COSFAP (campeão de 1988) e COSFA; AJSM
  de Mangarivotra (Mahajanga, 2004) e AJSM de Maintirano (Melaky, 2010 em diante); JSA Antalaha e JSA de Ihorombe; ASA de
  Marovoay (2003) e ASA Diana; PRESCOI de Marovoay (Boeny) e FC Prescoi (Haute Matsiatra); Lions de Transfoot (2003) e
  Léopards Transfoot (2004); RTS Soavinandriana (2005, 2006) e RTS-Jet Mada; HZAM Amparafaravola e HZAM 3FB; FC2A e FCC
  Amboasary Atsimo; os 3FB de cada cidade. O ogol (2017 em diante) e a Wikipédia fr chamam a COSFA de "COSFAP": essa
  grafia, de 2000 em diante, é a COSFA.
- Nomes do ogol: "CNaPS Sport" de 2021/22 em diante é a Disciples FC (o ogol usa a página do clube antigo para o da
  fusão); "AS Stando Disciples" (2021, 2021/22) também; "ASED Diana" (2024) é a ASA Diana (mesmos jogos); "Dato FC" é a
  A Dato FC; "Zanakala FC", "Jet Kintana", "Port Bergé", "Tsaramandroso Form", "TGBC".
- Nomes genéricos levam a cidade ou, sem ela, o país (regra da casa; outros agentes da África coletam ao mesmo tempo):
  "FC Lazio de Antananarivo", "FC Tigre de Morondava", "FC Transport de Tôlanaro", "US Fonctionnaires de Antananarivo",
  "BTM Antananarivo", "FC Black Star (Madagascar)", "FC Léopard (Madagascar)".
- Grafias curtas que dependem do trecho da página (o mesmo "FC Jirama" é o de Mahajanga num grupo e o de Antsirabe em
  outro, 2003): explicacoes.TROCA_FAIXA.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1956 e antes, 1957 a 1959, 1964 a 1966, 1976 e 1984 (sem campeonato), as ligas regionais, a Division 2 de 2019, a Ligue des Champions de 2020 em diante (o 2º nível), a Coupe de Madagascar, a Super Coupe e a 2026/27.
- **Edições sem jogos** (33): 1960, 1961, 1962, 1963, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1960 a 1997 só com o campeão: a RSSSF não tem página da fase nacional desses anos (a madag92 só traz a liga de Antananarivo). 1998 a 2001 com parte dos jogos: em 1998 e 2000 só a final, em 2001 só as semifinais e a final, em 1999 o torneio final incompleto. Fonte que resolveria: o arquivo da Fédération Malagasy de Football ou a imprensa de Antananarivo (Midi Madagasikara, L'Express de Madagascar, Les Nouvelles).
- Decisões do Guilherme (23/12, opção A em todas): começa em 1960 (fora 1956 e o regional de Antananarivo de 1935 a 1937); 1964 a 1966 fora (RSSSF: "not known"; as Wikipédias dão o COSFAP, sem fonte); 1969 com o US Fonctionnaires (a Wikipédia fr e a en dão o USCA Foot); 1962 e 1963 com a AS Fortior e a nota de dúvida da RSSSF; até 2019 só a fase nacional, sem as ligas regionais; em 2019 a Phase 1 e a Division 1, sem a Division 2; 2019/20 sem campeão; 2024/25 com o grupo nacional único e o playoff, sem as conferências anuladas.
- Tabelas que faltam nas páginas: a 1ª fase de 2005, de 2006 em parte e de 2009 não traz tabelas com números (os clubes que pararam ali ficam com a campanha calculada). 2011 com uma divergência pequena (Académie Ny Antsika: a tabela dá 2-2 nos gols, os jogos 3-3; a Wikipédia fr copia a RSSSF). Tabelas que a página erra e ficam como publicadas: 8 pontos do FC Jirama de Antsirabe em 2003 (os jogos dão 7) e 1 ponto do FC JEM em 2007.
- Artilheiro com duas fontes só em 2015 (Elvi Brunat Baritoa, FC Prescoi, 11: Wikipédia en e fr; COD1-009); a RSSSF não dá artilheiro em nenhum ano. Autores dos gols só em 96 dos 6.101 gols (alguns jogos das fases finais); cartões, nenhum.
- Identidade a conferir: AS Fortior = AS Fortior de la Côte Est (Toamasina); Fortior Club de la Côte Ouest = FCO (Mahajanga); Olympique de Menabe = FC Grand Olympique; AS Andry = RFM Mahasolo = RFM/AS Andry; AS JET Mada = RTS-Jet Mada; JSA Antalaha = o "Antalaha" campeão de 1973; Racing Club de Nosy Be de 1967 = o de 2010; ASJF Capricorne = AS JFC Capricorne; Ajesaia de Analamanga e de Bongolava; COSFAP (1988) e COSFA separados (o ogol e a Wikipédia fr os juntam). Fusões fazem clube novo: A Dato FC, Mama FCA, AS JET-Kintana FC, AS Avenir Sainte-Anne, CS-DFC (= Disciples FC). O ogol chama a Disciples FC de "CNaPS Sport" de 2021/22 em diante e troca o mando em 4 jogos.

## 10. Arquivos e comandos

Código em `coleta/mad-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato de Madagascar no ogol ("Campeonato do Madagáscar", |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional de Madagascar para data/coleta/mad-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato de Madagascar, em francês ("Championnat de |
| `clubes_mad.py` | Identidade dos clubes de Madagascar: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional de Madagascar (mad-1): de 1960 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional de Madagascar, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional de Madagascar e grava o pacote em data/coleta/mad-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato nacional de Madagascar: o trecho da fase nacional (Ligue des Champions, THB |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/cpv-1/outras_fontes.py; o ogol tem os jogos de Madagascar de 2014 |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Wikipédia do campeonato de Madagascar (data/coleta/mad-1/wikipedia/): a lista de campeões do artigo da liga em |

- Fontes baixadas: `data/coleta/mad-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-mad-1/`.
- Pacote: `data/coleta/mad-1/pacote/`; relatório: `docs/coleta/mad-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/mad-1/baixar_ogol.py
python coleta/mad-1/baixar_rsssf.py
python coleta/mad-1/baixar_wikipedia.py
python coleta/mad-1/importar.py
python coleta/mad-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py mad-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

