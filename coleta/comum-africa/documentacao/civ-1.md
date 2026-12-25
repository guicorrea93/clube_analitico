# Campeonato Marfinense (`civ-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/civ-1/pacote/`, do código `coleta/civ-1/` e do relatório `docs/coleta/civ-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 67, de 1960 a 2025/26; 33 sem jogos.
- **Jogos:** 5218 (5116 com placar); **gols:** 10809; **gols com autor:** 235 (2%); **cartões:** 0.
- **Clubes:** 59; **artilheiros:** 21 edições com artilheiro (21 linhas, com empates).
- **Classificação final:** 67 edições; **tabelas publicadas guardadas para conferência:** 504 linhas.
- **No banco:** sim; **último commit do pacote:** 0f66d140b.
- **Observação da competição:** Campeonato nacional da Costa do Marfim de 1960 a 2025/26, como a lista de campeões da RSSSF (Championnat National; Ligue 1 desde 2008): ano civil até 2012, duas metades de 2012/13 em diante. Sem a era colonial (1956 e 1958).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Costa do Marfim (civ-1): de 1960 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 09/12/2026, aprovada pelo Guilherme em 15/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde a independência (1960), como a lista da RSSSF (ivochamp.html, "since independence"): 67
títulos, 1960 a 2026 (Championnat National, Ligue 1 MTN). Ficam de fora a era colonial (1956 e 1958, "before
independence"), a copa, a supercopa e as divisões de baixo.

Temporadas como as páginas da RSSSF: ano civil de 1960 a 2012, fora três páginas de duas metades ("1963/64", o título de
1964 da lista; "1986/87", o de 1987; "1987/88", o de 1988); duas metades de 2012/13 em diante (o "2013" da lista é a
2012/13).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão (as
  páginas de 2010 em diante repetem o título no índice do topo); linha final None: a copa ou outra divisão (FIM_PADRAO).
- tabelas: anos em que a página só tem a tabela (1981, 1991, 1994, 1995, 2011, 2012).
- parcial: anos em que a página só tem a ordem dos primeiros colocados.
Pontos: como as tabelas da RSSSF contam (Edicao.pontos): 3-2-1 até 1987/88 ("3-2-1 points system"), 2-1-0 de 1991 a
1994, 3-1-0 desde 1995.
```

**Edições:** 67, de 1960 a 2025/26, como a lista de campeões da RSSSF (`ivochamp.html`, "since independence"): ano civil até 2012 (com três páginas de duas metades: 1963/64, 1986/87 e 1987/88) e duas metades de 2012/13 em diante. Pesquisa de 09/12/2026, aprovada pelo Guilherme em 15/12.

**Fontes:** RSSSF (lista de campeões, com o vice só em 1976; páginas por ano: a final de 1963/64 e de 1984, a tabela de alguns anos, os jogos de 1997 em diante); Wikipédia em inglês (lista de campeões e tabela das temporadas que têm artigo). O ogol e a ESPN não têm a liga.

**Clubes:** o nome mais usado no país, com a sigla ("ASEC Mimosas", "Africa Sports", "Stade d'Abidjan", "SOA"); o nome da cidade sozinho é o clube dela na 1ª divisão do ano. Regras em `coleta/civ-1/clubes_civ.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 23.
- **Edições com alguma tabela divergente** (5; motivo no relatório, na edição): 2000, 2003, 2005, 2006, 2023/24.
- **Edições sem tabela para conferir** (39): 1960, 1961, 1962, 1963, 1963/64, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1986/87, 1987/88, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 2011, 2012.
- **Edições com menos jogos que o esperado:** 1999 (201 de 210).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 10 | 1 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 23 | 4% | 0% | 96% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 485 | 53% | 0% | 100% | 2% | 5% | 0% | 7% | 0.0 |
| 2000s | 10 | 1657 | 90% | 0% | 100% | 0% | 0% | 0% | 5% | 0.0 |
| 2010s | 11 | 1809 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1243 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1960 a 1963: 1 clubes
- 1963/64: 2 clubes
- 1965 a 1975: 1 clubes
- 1976: 2 clubes
- 1977 a 1980: 1 clubes
- 1981: 10 clubes
- 1982 a 1983: 1 clubes
- 1984: 2 clubes
- 1985 a 1986: 1 clubes
- 1986/87: 16 clubes
- 1987/88 a 1990: 1 clubes
- 1991: 16 clubes
- 1992: 1 clubes
- 1993: 16 clubes
- 1994 a 1995: 6 clubes
- 1996: 1 clubes
- 1997 a 1998: 16 clubes
- 1999: 20 clubes
- 2000: 16 clubes
- 2001: 12 clubes
- 2002 a 2003: 16 clubes
- 2004 a 2021/22: 14 clubes
- 2022/23 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1960 a 1989: 3
- 1990 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1960 a 2007: Championnat National
- 2008 a 2025/26: Ligue 1

**Formato** (fases na ordem, do edicoes.csv):

- 1960 a 1963: sem jogos (só o campeão)
- 1963/64: jogos incompletos (só a final)
- 1965 a 1975: sem jogos (só o campeão)
- 1976: sem jogos (só o campeão e o vice)
- 1977 a 1980: sem jogos (só o campeão)
- 1981: sem jogos (só a tabela final)
- 1982 a 1983: sem jogos (só o campeão)
- 1984: jogos incompletos (só a final)
- 1985 a 1986: sem jogos (só o campeão)
- 1986/87: jogos incompletos (só a rodada 30)
- 1987/88: jogos incompletos (só as rodadas 2 e 16)
- 1989 a 1990: sem jogos (só o campeão)
- 1991: sem jogos (só a tabela final)
- 1992: sem jogos (só o campeão)
- 1993: sem jogos (só os participantes e o campeão)
- 1994 a 1995: sem jogos (só a tabela final)
- 1996: sem jogos (só o campeão)
- 1997 a 1998: 2 grupos + fase final
- 1999: jogos incompletos (faltam 9 jogos da 1ª fase)
- 2000: 2 grupos + fase final + desempate
- 2001: pontos corridos
- 2002 a 2003: 2 grupos + fase final
- 2004 a 2010: pontos corridos
- 2011: jogos incompletos (faltam 9 jogos da 1ª fase e os 6 do grupo do rebaixamento)
- 2012: jogos incompletos (faltam 14 jogos da 1ª fase)
- 2012/13 a 2019/20: pontos corridos
- 2020/21: 2 grupos + fase final
- 2021/22 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1997: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 1998: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 1999: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2000: Primeira fase (grupos, 2 grupos); Fase final (liga); Desempate do 2º lugar (mata_mata, jogo_unico)
- 2002: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2003: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2011: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2012: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 2020/21: Primeira fase (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 35 edições
- lista de campeões da RSSSF: 30 edições
- calculada com os jogos que a página traz: 2 edições

**Observações das edições:**

- 1960: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1961: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1962: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1963: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1963/64: pontos 3-2-1 (vitória, empate, derrota)
- 1965: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1966: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1967: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1968: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1969: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1970: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1971: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1972: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1973: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1974: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1975: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1976: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1977: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1978: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1979: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1980: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1981: a RSSSF só traz a tabela final; pontos 3-2-1 (vitória, empate, derrota)
- 1982: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1983: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1984: pontos 3-2-1 (vitória, empate, derrota)
- 1985: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1986: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1986/87: pontos 3-2-1 (vitória, empate, derrota)
- 1987/88: pontos 3-2-1 (vitória, empate, derrota)
- 1989: a RSSSF só traz o campeão; pontos 3-2-1 (vitória, empate, derrota)
- 1990: a RSSSF só traz o campeão
- 1991: a RSSSF só traz a tabela final
- 1992: a RSSSF só traz o campeão
- 1993: a RSSSF só traz os participantes (dois grupos de 8 e os 8 da fase final, sem a ordem) e o campeão
- 1994: a RSSSF só traz a tabela da fase final (a "Super Division")
- 1995: a RSSSF só traz a tabela da fase final (a "Super Division")
- 1996: a RSSSF só traz o campeão
- 2011: a RSSSF só traz as tabelas (1ª fase em dois grupos, grupo do título e grupo do rebaixamento); os jogos vêm do Soccerway (decisão D-78)
- 2012: a RSSSF só traz as tabelas (1ª fase em dois grupos, grupo do título e grupo do rebaixamento); os jogos vêm do Soccerway (decisão D-78)
- 2019/20: interrompida em março de 2020 (Covid-19) depois de 20 das 26 rodadas (último jogo em 08/03/2020) e encerrada em 25/06/2020 com o título para o líder (L'Équipe, 26/06/2020; RSSSF: "Table at abandonment"); no começo foi anunciado que ninguém cairia, mas WAC e Issia Wazi foram rebaixados

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- ASEC Mimosas: 30
- Africa Sports: 17
- Stade d'Abidjan: 6
- Stella Club d'Adjamé: 3
- Séwé Sport: 3
- USC Bassam: 2
- AS Tanda: 2
- SC Gagnoa: 1
- SOA: 1
- Racing Club d'Abidjan: 1
- FC San-Pédro: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1960 | USC Bassam | — |
| 1961 | USC Bassam | — |
| 1962 | Stade d'Abidjan | — |
| 1963 | ASEC Mimosas | — |
| 1963/64 | Stade d'Abidjan | Unisport de Bouaké |
| 1965 | Stade d'Abidjan | — |
| 1966 | Stade d'Abidjan | — |
| 1967 | Africa Sports | — |
| 1968 | Africa Sports | — |
| 1969 | Stade d'Abidjan | — |
| 1970 | ASEC Mimosas | — |
| 1971 | Africa Sports | — |
| 1972 | ASEC Mimosas | — |
| 1973 | ASEC Mimosas | — |
| 1974 | ASEC Mimosas | — |
| 1975 | ASEC Mimosas | — |
| 1976 | SC Gagnoa | Alliance Bouaké |
| 1977 | Africa Sports | — |
| 1978 | Africa Sports | — |
| 1979 | Stella Club d'Adjamé | — |
| 1980 | ASEC Mimosas | — |
| 1981 | Stella Club d'Adjamé | USC Bassam |
| 1982 | Africa Sports | — |
| 1983 | Africa Sports | — |
| 1984 | Stella Club d'Adjamé | Stade d'Abidjan |
| 1985 | Africa Sports | — |
| 1986 | Africa Sports | — |
| 1986/87 | Africa Sports | ASEC Mimosas |
| 1987/88 | Africa Sports | — |
| 1989 | Africa Sports | — |
| 1990 | ASEC Mimosas | — |
| 1991 | ASEC Mimosas | Africa Sports |
| 1992 | ASEC Mimosas | — |
| 1993 | ASEC Mimosas | — |
| 1994 | ASEC Mimosas | Africa Sports |
| 1995 | ASEC Mimosas | SOA |
| 1996 | Africa Sports | — |
| 1997 | ASEC Mimosas | SOA |
| 1998 | ASEC Mimosas | FC Man |
| 1999 | Africa Sports | ASEC Mimosas |
| 2000 | ASEC Mimosas | Africa Sports |
| 2001 | ASEC Mimosas | Satellite FC |
| 2002 | ASEC Mimosas | Jeunesse Club d'Abidjan |
| 2003 | ASEC Mimosas | Africa Sports |
| 2004 | ASEC Mimosas | Africa Sports |
| 2005 | ASEC Mimosas | Africa Sports |
| 2006 | ASEC Mimosas | Séwé Sport |
| 2007 | Africa Sports | ASEC Mimosas |
| 2008 | Africa Sports | ASEC Mimosas |
| 2009 | ASEC Mimosas | Africa Sports |
| 2010 | ASEC Mimosas | Jeunesse Club d'Abidjan |
| 2011 | Africa Sports | AFAD Djékanou |
| 2012 | Séwé Sport | AFAD Djékanou |
| 2012/13 | Séwé Sport | ASEC Mimosas |
| 2013/14 | Séwé Sport | SC Gagnoa |
| 2014/15 | AS Tanda | ASEC Mimosas |
| 2015/16 | AS Tanda | Séwé Sport |
| 2016/17 | ASEC Mimosas | Williamsville AC |
| 2017/18 | ASEC Mimosas | SC Gagnoa |
| 2018/19 | SOA | FC San-Pédro |
| 2019/20 | Racing Club d'Abidjan | FC San-Pédro |
| 2020/21 | ASEC Mimosas | FC San-Pédro |
| 2021/22 | ASEC Mimosas | SC Gagnoa |
| 2022/23 | ASEC Mimosas | SOA |
| 2023/24 | FC San-Pédro | Stade d'Abidjan |
| 2024/25 | Stade d'Abidjan | ASEC Mimosas |
| 2025/26 | ASEC Mimosas | FC San-Pédro |

**Rebaixados marcados na classificação:** 66 em 27 edições (só onde a tabela publicada marca a queda); quem mais caiu: Réveil Club de Daloa (3), Issia Wazi (3), SC Gagnoa (3), USC Bassam (3), Séwé Sport (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2004: Africa Sports -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/civ-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 49)

- **2002 · ivo02:232:** [wo_v, gm = None, gv = None] "awarded to Daloa; originally 3-1" sem placar: vitória do Daloa sem gols, como a tabela conta ("[*14] w/o goals awarded match round 14")
- **2006 · ivo06:71:** [oficial = (0, 3)] "n/p" na página, mas com "awarded 0-3; Africa forfait": o 0-3 dado vale (a tabela conta o jogo)
- **1998 · ivo98:176:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **1999 · ivo99:379:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **1999 · ivo99:419:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **1999 · ivo99:421:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **1999 · ivo99:425:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **1999 · ivo99:434:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **1999 · ivo99:435:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **2000 · ivo00:118:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **2000 · ivo00:126:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **2000 · ivo00:130:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **2000 · ivo00:203:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **2000 · ivo00:205:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **2000 · ivo00:263:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **2001 · ivo01:151:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **2001 · ivo01:186:** [troca_mando = True, obs = mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)] mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)
- **1999 · ivo99:440:** [gm = 1, gv = 4, obs = RSSSF 4-1; a tabela da RSSSF e a matriz da Wikipédia fr dão 1-4] a página dá 4-1, mas a tabela dela (Bassam 8-21, Korhogo 8-26) só fecha com 1-4, o placar da matriz de resultados da Wikipédia fr
- **2023/24 · ivo2024:440:** [gm = 3, gv = 0, obs = RSSSF 2-0; Soccerway e as tabelas da Wikipédia (en e fr) dão 3-0] a RSSSF dá 2-0 (e a tabela dela segue o 2-0); o Soccerway dá 3-0 e as tabelas da Wikipédia en e fr (SOL 32-31, ASI 27-47) fecham com o 3-0
- **2012 · soccerway:dU2hZrCc:** [wo_m, gm = 2, gv = 2, gcp = (0, 5), obs = Soccerway 3-0; a tabela da RSSSF conta 2-2 para o ASI e 0-5 para o SOA] 2-2 em campo, vitória dada ao ASI (com 2-2) e derrota por 0-5 ao SOA (nota da RSSSF); o Soccerway dá 3-0
- **1999 · ivo99:194:** [abandonado] "[abandoned]" sem "result stood" nem placar dado: abandonado, não vale na tabela (como os outros abandonados)
- **1999 · ivo99:271:** [wo_v, gm = 0, gv = 0, nota = o Gagnoa escalou um jogador irregular e perdeu os pontos (decisão de 19/08)] "[awarded*]": 0-0 em campo e derrota do Gagnoa por jogador irregular (nota do asterisco)
- **1999 · ivo99:281:** [gols_texto = ] a nota do asterisco do Gagnoa x San Pedro não é autor de gol
- **1997 · ivo97:84:** [data = 1997-03-18] "played Mar 18"
- **1997 · ivo97:102:** [data = 1997-04-10] "played Apr 10"
- **1997 · ivo97:172:** [data = 1997-05-21] "played May 21"
- **1997 · ivo97:191:** [data = 1997-06-04] "played Jun 4"
- **1999 · ivo99:196:** [data = 1999-06-03] "[Jun 3 - inferred]"
- **1997 · ivo97:90:** [data = None] "played later" / "later": jogado depois, sem data na página
- **1997 · ivo97:101:** [data = None] "played later" / "later": jogado depois, sem data na página
- **1997 · ivo97:126:** [data = None] "played later" / "later": jogado depois, sem data na página
- **1999 · ivo99:245:** [data = None] "played later" / "later": jogado depois, sem data na página
- **2000 · ivo00:145:** [data = None] "played later" / "later": jogado depois, sem data na página
- **1999 · ivo99:154:** [data = 1999-08-19, nota = replay em 19/08; o 1º jogo (22/05) foi abandonado aos 75 min, com o Stade vencendo por 1-0, quando o assistente foi ferido por um objeto atirado da arquibancada] "[Aug 19 *]": o 0-2 é o do replay de 19/08 (nota do asterisco)
- **1999 · ivo99:164:** [nota = ] a nota do asterisco (replay em 19/08) é do Daoukro x Stade
- **2001 · ivo01:76:** [data = None, nota = a página dá a rodada 6 em "Mar 7-9", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): provável erro de digitação de 7 a 9/04; data deixada em branco] "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- **2001 · ivo01:77:** [data = None, nota = a página dá a rodada 6 em "Mar 7-9", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): provável erro de digitação de 7 a 9/04; data deixada em branco] "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- **2001 · ivo01:78:** [data = None, nota = a página dá a rodada 6 em "Mar 7-9", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): provável erro de digitação de 7 a 9/04; data deixada em branco] "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- **2001 · ivo01:79:** [data = None, nota = a página dá a rodada 6 em "Mar 7-9", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): provável erro de digitação de 7 a 9/04; data deixada em branco] "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- **2001 · ivo01:80:** [data = None, nota = a página dá a rodada 6 em "Mar 7-9", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): provável erro de digitação de 7 a 9/04; data deixada em branco] "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- **2001 · ivo01:81:** [data = None, nota = a página dá a rodada 6 em "Mar 7-9", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): provável erro de digitação de 7 a 9/04; data deixada em branco] "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): data deixada em branco
- **2019/20 · ivo2020:253:** [data = 2020-02-07] a RSSSF dá 07/01/2020; o Soccerway e o Le Kpakpato Sportif (prévia de 06/02 e crônica de 07/02/2020, "match inaugural de la 16e journée") dão 07/02/2020 (CIV1-013)
- **2012/13 · ivo2013:174:** [data = 2013-01-27] a RSSSF dá 26/01/2013; o Soccerway e a Xinhua (Abidjan.net, 28/01/2013: a 12ª rodada foi "disputée vendredi et dimanche", sem jogo no sábado) dão 27/01/2013 (CIV1-013)
- **2012/13 · ivo2013:175:** [data = 2013-01-27] a RSSSF dá 26/01/2013; o Soccerway e a Xinhua (Abidjan.net, 28/01/2013: a 12ª rodada foi "disputée vendredi et dimanche", sem jogo no sábado) dão 27/01/2013 (CIV1-013)
- **2012/13 · ivo2013:176:** [data = 2013-01-27] a RSSSF dá 26/01/2013; o Soccerway e a Xinhua (Abidjan.net, 28/01/2013: a 12ª rodada foi "disputée vendredi et dimanche", sem jogo no sábado) dão 27/01/2013 (CIV1-013)
- **2012/13 · ivo2013:177:** [data = 2013-01-27] a RSSSF dá 26/01/2013; o Soccerway e a Xinhua (Abidjan.net, 28/01/2013: a 12ª rodada foi "disputée vendredi et dimanche", sem jogo no sábado) dão 27/01/2013 (CIV1-013)
- **2012/13 · ivo2013:178:** [data = 2013-01-27] a RSSSF dá 26/01/2013; o Soccerway e a Xinhua (Abidjan.net, 28/01/2013: a 12ª rodada foi "disputée vendredi et dimanche", sem jogo no sábado) dão 27/01/2013 (CIV1-013)
- **2017/18 · ivo2018:256:** [data = None, nota = jogo adiado em março; a tabela do Fraternité Matin de 16/04/2018 ainda não o conta e a de 31/05 já conta: jogado entre 17/04 e 30/05/2018, dia sem fonte] a RSSSF dá 11/04 e o Soccerway 12/03, as duas erradas pelas tabelas do Fraternité Matin (16/04 sem o jogo; 31/05 com ele): sem data (CIV1-013)
- **2024/25 · ivo2025:296:** [troca_mando = True, obs = mando pela imprensa marfinense e pelo Soccerway (a RSSSF dá SOL FC x Inova SCA)] mando do ISCA (sport-ivoire 16/02/2025, mondialsport, ami-sportif, afad.ci e o Soccerway); a RSSSF e o Eurosport dão o SOL (CIV1-013)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 21)

- **1998:** W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- **2003:** ASEC Mimosas e SOA não fecham com a tabela por um gol: com o ASEC 8-1 SOA ou o SOA 1-3 ASEC sem o gol do SOA (8-0 ou 0-3) as duas linhas fechariam; só a tabela indica isso e não diz qual dos dois jogos, então o placar fica o da página
- **2004:** W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- **2008:** W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- **2009:** W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- **2012/13:** W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor
- **2015/16:** W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele ("awarded 2-0 to the winners") e a tabela conta 0-5 contra o perdedor ("and 0-5 against the losers"). O jogo fica com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor (cinco jogos com 3-0 e 0-5). A tabela da Wikipédia conta 0-3 para o perdedor
- **1997:** as tabelas dos dois grupos da 1ª fase só têm pontos e saldo (e os jogos têm muitos "w-l" e "tie" sem placar): os clubes que não foram à "Super Division" entram com os pontos da página, sem os números calculados com os jogos (classificação parcial, CIV1-004), na ordem dos pontos e do saldo (D-02); o Lazer, que desistiu ("withdrew"), fica no fim; os rebaixados (Daloa, Oumé, Bassam e Lazer) vêm da página
- **1997:** o "Bassam" rebaixado é o JS Bassam, não o USC Bassam, que estava na 2ª divisão e subiu para 1998 (decisão D-76; Wikipédia fr 1997)
- **1999:** as listas dos dois grupos da 1ª fase só têm a ordem e os pontos (o grupo B nem os pontos: "There were too many missing results to reconstruct the final table in Pool B"): os clubes que não foram à "Super Division" entram com a posição no grupo e os pontos que a página dá, sem os números calculados com os jogos (classificação parcial, CIV1-004); sem os pontos do grupo B, a ordem é a da posição no grupo (o 4º do A, o 4º do B, o 5º do A...); os seis rebaixados vêm da página ("[relegated]")
- **1999:** faltam 9 jogos da 1ª fase (a página marca as rodadas sem resultado: "[*15,18]"): 171 de 180 (CIV1-005)
- **1999:** na "Super Division" os autores dos gols vêm sem colchetes, numa coluna à direita do placar
- **1999:** Korhogo x Bassam da última rodada: a página dá 4-1, mas a tabela da "Super Division" só fecha com 1-4, o placar da matriz de resultados da Wikipédia fr; fica 1-4 (CIV1-007)
- **2000:** o Alliance Bouaké não fecha com a tabela do grupo A: a própria página avisa que "other tables suggest 1st round match SOA vs Alliance finished 0-4 instead of 4-4" (o jogo traz "[0-4?]"), mas nem com 0-4 a linha fecha; o placar fica o da página (4-4)
- **2000:** Africa Sports e Sabé terminaram a fase final com 16 pontos; o desempate do 2º lugar (Africa 2-2 Sabé, 3-0 nos pênaltis, 28/11) dá o 2º lugar ao Africa (CIV1-001); a classificação fica com os números da fase final
- **2011:** os jogos vêm do Soccerway (decisão D-78): 105 dos 120; o grupo do título tem os 30 jogos e fecha com a tabela da RSSSF; da 1ª fase faltam 9 jogos (75 de 84) e do grupo do rebaixamento os 6. Os jogos que o feed traz fecham com as tabelas dos grupos da RSSSF (as diferenças são só os jogos que faltam). A classificação segue as tabelas da RSSSF
- **2012:** os jogos vêm do Soccerway (decisão D-78): 106 dos 120; o grupo do título (30) e o do rebaixamento (6) estão completos e fecham com a RSSSF, fora o ASI x SOA (Soccerway 3-0): a RSSSF diz que o jogo terminou 2-2 e foi dado ao ASI (vitória com 2-2 para ele, derrota por 0-5 para o SOA); da 1ª fase faltam 14 jogos (70 de 84). A classificação segue as tabelas da RSSSF
- **2012:** grupo A da 1ª fase: a RSSSF diz que o Africa Sports e o EF Yéo Martial tiveram um jogo dado por 0-5 contra eles que tinha terminado em vitória de 1-0 do adversário; o Soccerway não diz qual (o Africa perdeu por 1-0 do Bassam e do ASI) e os jogos ficam com o placar de campo
- **2023/24:** SOL FC x AS Indenié da última rodada: a RSSSF dá 2-0, o Soccerway dá 3-0 e as tabelas da Wikipédia en e fr (SOL 32-31, ASI 27-47) fecham com o 3-0; fica 3-0 (CIV1-008). A tabela da RSSSF segue o 2-0 e não fecha nas linhas dos dois; a classificação usa os números dos jogos, e o SOL (32-31) fica em 9º, à frente do CO Korhogo (31-31), os dois com 40 pontos
- **2005:** Stade d'Abidjan e Stella Club d'Adjamé não fecham com a tabela (uma vitória e 3 gols trocados entre eles), mas nenhum dos dois jogos entre eles (1-1 e 1-0) explica a diferença sozinho; sem outra fonte, os placares ficam os da página
- **2006:** o Africa Sports x Stella Club d'Adjamé não foi jogado: 0-3 dado ao Stella e "5 goals deducted" do Africa; a tabela tira os 5 gols marcados do Africa (19 em vez dos 24 dos jogos), o que nenhum placar mostra

### Identidade dos clubes

Regras em `coleta/civ-1/clubes_civ.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes marfinenses: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome mais usado no país, com a sigla ("ASEC Mimosas", "Africa Sports", "Stade d'Abidjan", "SOA");
- as páginas abreviam ("ASEC", "Africa", "Stade", "Stella", "JCA", "AFAD", "ASI", "Sabé", "Séwé"): cada abreviação na regra
  do clube; o nome da cidade sozinho é o clube da cidade na 1ª divisão do ano ("Bouaké", "Daloa", "Man", "Bouna");
- o mesmo clube com outro nome é um só, com o nome atual (decisão D-29 a):
  - USC Bassam = Onze Frères de Bassam (campeão de 1960 e 1961: "Onze Frères (Bassam) [now USC Bassam]") = US Bassam;
  - Séwé Sport = San Pedro Séwé Sports (o "San Pedro" de 1991 a 2003); o FC San-Pédro (2015/16 em diante) é outro clube;
  - AS Indenié = ASI d'Abengourou ("ASI", "Abengourou"); o "ASI Abengourou Issia-Wazzi" de 1991 e 1993 entra como o AS
    Indenié (o Issia Wazi aparece separado de 1995 em diante);
  - AS Denguélé = Denguélé d'Odienné; Sabé Sports = Sabé SC de Bouna; Réveil Club de Daloa = RC Daloa;
  - o "Bassam" de 1997 é o JS Bassam (rebaixado), outro clube (D-76);
  - Alliance Bouaké = SC Renaissance Alliance de Bouaké = Gonfreville Alliance de Bouaké (vice de 1976, D-77 a);
    ASC Bouaké = AS Bouaké ("Bouaké" sozinho até 2013, também o 6º de 1981, D-77 b); o Bouaké FC
    (2014 em diante) é outro clube;
  - SC Gagnoa = Sporting Club de Gagnoa (= o "ASC Gagnoa" de 1998);
  - SOA = Société Omnisports de l'Armée (em Abidjan nos anos 1990, depois em Yamoussoukro: o mesmo clube);
  - Racing Club d'Abidjan = RCA; Jeunesse Club d'Abidjan = JCA = JCAT; AFAD Djékanou = Académie de Football Amadou Diallo;
  - US Tchologo = Guerry FC ("Guerry FC were renamed US Tchologo").

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial (1956 e 1958, "before independence"), 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.
- **Edições sem jogos** (33): 1960, 1961, 1962, 1963, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1985, 1986, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1960 a 1996: quase só o campeão da RSSSF (o vice só em 1976); a tabela final de 1981 e 1991, a da fase final ("Super Division") de 1994 e 1995 e a final de 1963/64 e de 1984. 1986/87 só com a última rodada e a tabela de pontos; 1987/88 só com duas rodadas (a classificação fica só com o campeão). Fonte que resolveria: o jornal Fraternité Matin (Abidjan) ou o arquivo da FIF.
- 1997 e 1999: os grupos da 1ª fase só têm pontos e saldo (ou só a ordem): os clubes fora da "Super Division" ficam na ordem dos grupos da página (CIV1-004); os rebaixados vêm da página. 2011 e 2012: os jogos vêm do Soccerway (105 e 106, incompletos; CIV1-023); a classificação é a das tabelas.
- Divergências sem terceira fonte (o placar fica o da página; o jogo provável está no relatório): 1999 (Korhogo x Bassam), 2000 (Alliance; a própria página duvida do SOA 4-4 Alliance), 2003 (ASEC x SOA), 2005 (Stade e Stella). 2006: os 5 gols descontados do Africa Sports só estão na tabela.
- W.O. com dois placares (1998 a 2016: 2-0 ou 3-0 para o vencedor e 0-5 contra o perdedor): o jogo fica com o placar do vencedor; os 0-5 estão na observação e na conferência.
- Autores dos gols só na fase final de 1999 e em 2008 (parte de 2009); cartões, nenhum. Os nomes dos jogadores levam o apóstrofo ("N'Da Kouadio", CIV1-015). Artilheiros em 15 temporadas (1992 a 2011), onde a lista da RSSSF ou a página da temporada confere com a Wikipédia; as outras linhas da Wikipédia ficaram de fora. O ogol e a ESPN não têm a liga.
- Identidade a conferir: USC Bassam = Onze Frères (campeão de 1960 e 1961); o "ASI Abengourou Issia-Wazzi" de 1991 e 1993 entrou como AS Indenié; "San Pedro" até 2014 é o Séwé Sport e depois o FC San-Pédro; "Bouaké" até 2013 é o ASC Bouaké (o Alliance em 1998, pela tabela) e depois o Bouaké FC; AS Dibo e Lazer sem cidade.
- Revisão de 24/12 (CIV1-001 a 023): feita. CIV1-013 (datas e mandos diferentes no Soccerway) pela 3ª fonte em 25/12 (Fraternité Matin, sport-ivoire.ci, Xinhua no Abidjan.net, Le Kpakpato Sportif): a RSSSF certa em 17 jogos e no mando de Issia x Stella de 2008; corrigidos pelo Soccerway 2019/20 SOL x Tanda (07/02/2020) e os 5 da 12ª rodada de 2012/13 (27/01/2013); 2017/18 San-Pédro x WAC sem data (entre 17/04 e 30/05); 2024/25 Inova SCA x SOL FC (18ª) com o mando da imprensa marfinense. Ficam: 2017/18 WAC x Bassam (10/05, sem prova) e 10 jogos de 1 a 4 dias sem 3ª fonte. Faltam jogos: 1999, 9 da 1ª fase; 2011, 9 da 1ª fase e os 6 do grupo do rebaixamento; 2012, 14 da 1ª fase. 2012, grupo A: não se sabe que jogos do Africa Sports e do EF Yéo Martial foram dados por 0-5 (ficam com o placar de campo).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/civ-1.md`):

- CIV1-001 (alta) B pódio (vice) — 2000: RSSSF ivo00 linhas 329-332: "NB: Sabé and Africa are to play off for second place (and CAF Cup qualification)" / "Second Place Playoff [Nov 28] Africa Sport 2-2 Sabé [3-0 on pen]"; Wikipédia fr 2000, "Qualifications cont
- CIV1-002 (alta) B rebaixados — 2001: RSSSF ivo01 marca "Relegated", mas a liga passou de 12 para 16 clubes: Wikipédia fr 2001, "Promotions et relégations": "Relégués en 2e division: Aucun (passage de 12 à 16 clubs)"; os dois estão na tabela da RSSSF ivo02 |
- CIV1-003 (media) E clube (identidade) / B rebaixado — 1997: Wikipédia fr 1997: o rebaixado é o "JS Bassam" ("Relégués: Réveil Club de Daloa, Lazer, JS Bassam, AS Oumé"; "Promus: USC Bassam, Alliance Bouaké, CO Korhogo, RFC Daoukro"); Wikipédia fr do USC Bassam: "retrouve la premi
- CIV1-004 (media) B classificação (1ª fase) — 1999; 1997: RSSSF ivo99 linhas 14-45 (ordem oficial dos grupos, com pontos no grupo A): A 4 Séwé 27, 5 Daoukro 26, 6 Alliance 20, 7 Man 16, 8 ASI 16, 9 Gagnoa 15, 10 Daloa 13; B 4 SOA, 5 Stella, 6 Satellite, 7 ASC Bouaké, 8 Issia, 9
- CIV1-005 (baixa) C jogos (cobertura) / A formato — 1999: a 1ª fase tem 2 grupos de 10 (ida e volta = 180 jogos) e o pacote tem 171: faltam 9 (Gagnoa, Man, Stella e Sabé com 16 jogos; a RSSSF marca as rodadas sem resultado: "[*15,18]"...) | SUGESTÃO: esperados 210 e formato "jo
- CIV1-006 (media) C jogos (mando) — 1998; 1999; 2000; 2001: matrizes de resultados da Wikipédia fr 1998, 1999, 2000 e 2001 dão o jogo com o mando invertido (ex.: 2000 "Africa Sports x Man 3-0", "Stella x SOA 3-2"; 2001 "ASEC x Stade 3-1", "Stade x Africa 1-3"; 1999 "Bassam x ASEC
- CIV1-007 (media) C placar — 1999: matriz da Wikipédia fr 1999 (Poule nationale): "CO Korhogo x USC Bassam 1-4"; a tabela da RSSSF (Bassam 8-21, Korhogo 8-26) só fecha com 1-4 | SUGESTÃO: CO Korhogo 1-4 USC Bassam, com a observação "RSSSF 4-1; tabela e Wi
- CIV1-008 (media) C placar / B classificação — 2023/24: Soccerway (resultados 2023-2024): "SOL 3-0 ASI d'Abengourou" em 01/06/2024; tabela da Wikipédia fr 2023-2024: SOL 9º 40 pts 32-31, Korhogo 10º 31-31, ASI 27-47 (fecha com 3-0) | SUGESTÃO: SOL FC 3-0 AS Indenié e SOL 9º, 
- CIV1-009 (media) C jogo abandonado — 1999: RSSSF ivo99 linha 194: "Korhogo 1-0 Stella [abandoned]" (sem "result stood" nem placar dado) | SUGESTÃO: resultado_especial "abd" (não vale), como os outros abandonados; ou manter com a nota "abandonado; resultado mantid
- CIV1-010 (media) C grupos / A formato — 2020/21: RSSSF ivo2021 linhas 22-45: "decided to play in a group format" (Group A e Group B, 7 clubes cada; a coleta guardou as duas tabelas com grupo A e B) | SUGESTÃO: grupo A nos 42 jogos do grupo A; fase "Primeira fase" tipo 
- CIV1-011 (baixa) C grupos — 2003; 2002: RSSSF ivo03 linhas 180-187: "Poule B" vem na mesma linha da continuação da nota ("Poule B for Stade stood]") e não troca o grupo | SUGESTÃO: grupo B nesses 4 jogos; 2002 com o mesmo rótulo nos jogos e nas tabelas (A/B); 
- CIV1-012 (media) C datas (data na nota) — 1997; 1999; 2000; 2001: RSSSF ivo97 linhas 84, 90, 101, 102, 126, 172, 191; ivo99 154, 164-167, 196, 245; ivo00 145; ivo01 64-84 ("Round 6 [Mar 7-9]", erro de digitação provável de Apr 7-9) | SUGESTÃO: a data da nota (18/03, 10/04, 21/05, 04/06
- CIV1-013 (baixa) C datas (2ª fonte) — 2007 a 2024/25: Soccerway (feed da página de resultados, 2º turno de 2007 a 2025/26): 11/03, 12/03, 12/04, 17/01/2018; 07/02/2020; 16/02/2025 (0-0); 2008: Stella 1-2 Issia em 14/06 e Issia 1-1 Stella em 23/11; lista em revisao/CIV1/sw_x
- CIV1-014 (baixa) C W.O. (texto) — 1997; 2001; 2002: RSSSF ivo97 linha 52 "Stade w-l Abengourou [+3 GD]": jogo disputado, a tabela da RSSSF conta o saldo (+3); ivo02 linha 133 "Rio w-l Daoukro [bt; by 2 goals]" | SUGESTÃO: o mesmo texto dos de 1999 ("vitória do X sem placa
- CIV1-015 (baixa) D autores — 1999; 2008: RSSSF ivo99 linhas 381, 421, 428, 439 e 281-285; ivo08 linha 357 | SUGESTÃO: ler "(2/1 pen.)" (2 gols, 1 de pênalti) e cortar "att: ..." (público); a nota do asterisco no Gagnoa x Séwé (decidido fora: 0-0 em campo, derro
- CIV1-016 (baixa) D artilheiros — 2001; 2016/17; 2017/18; 2018/19; 2022/23: a Wikipédia fr (infobox "meilleur buteur" da temporada) dá o mesmo que a en: 2001 Jean-Marc Bénie (Stella) 20; 2016/17 Aristide Bancé (ASEC); 2017/18 William Togui (SC Gagnoa) 23; 2018/19 Mohamed Sylla (SC Gagnoa) 13; 20
- CIV1-017 (baixa) B punição (motivo) — 2004: RSSSF ivo04 linha 33: "NB: Africa Sports deducted 6 points by demand of FIFA for non-payment"; Wikipédia fr 2004: "pénalité de 6 points à la demande de la FIFA pour ne pas avoir réglé le salaire de leur entraîneur suisse
- CIV1-018 (baixa) A edição (nota) — 2019/20: Wikipédia fr (palmarès, nota de 2020): "Coronavirus : Le Racing Club Abidjan sacré champion" (L'Équipe, 26/06/2020); RSSSF ivo2020 (tabela com 20 jogos) | SUGESTÃO: observação "interrompido em março de 2020 (Covid-19) de
- CIV1-019 (baixa) B ordem dos eliminados (D-02) — 1998; 2002; 2003; 2020/21: D-02 A: "depois os eliminados por fase alcançada e, dentro da mesma fase, pelos pontos da campanha toda" (a D-74 só troca os números: tabela da última fase) | SUGESTÃO: dentro da mesma fase, pontos, saldo e gols pró; fon
- CIV1-020 (baixa) A edição (participantes) — 1993; 1987/88: RSSSF ivo93 linhas 12-50: os 16 participantes (grupos A e B) e os 8 da fase final ("Championship Playoff: 1. ASEC; Other participants: Africa, AS Bouaké, Sabé, Sacraboutou, SC Gagnoa, SOA, Stella"); ivo88: os 16 clubes d
- CIV1-021 (baixa) E clube (identidade) — 1976; 1981: RSSSF ivochamp: "1976 SC Gagnoa [runners-up: Gonfreville Alliance de Bouaké]"; Wikipédia fr do Alliance Bouaké: finalista da Copa de 1977 (o clube já existia com esse nome); Wikipédia fr 1981 dá "Alliance Bouaké" na tabe
- CIV1-022 (baixa) C observação (local) — 1998: RSSSF ivo98 (Super Division em campo neutro: "played in San Pedro", "played at Stade Champroux, Abidjan") | SUGESTÃO: o local na coluna cidade/estadio (San-Pédro, Bouaké, Daloa; Abidjan, Stade Champroux / Félix Houphouët
- CIV1-023 (baixa) C jogos (cobertura: fonte nova) — 2011; 2012: Soccerway tem 105 jogos de 2011 (05/06 a 23/11, rodadas 1-14: quase toda a 1ª fase e o grupo do título) e 106 de 2012 (18/03 a 01/09), com data e rodada; nos outros anos o mesmo feed bateu 1.872 de 1.883 placares com o p

## 10. Arquivos e comandos

Código em `coleta/civ-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da Costa do Marfim para data/coleta/civ-1/rsssf/: a lista de |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês (wikitexto, pela API) o artigo da liga ("Ligue 1 (Ivory Coast)") e o de cada temporada |
| `clubes_civ.py` | Identidade dos clubes marfinenses: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional da Costa do Marfim (civ-1): de 1960 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão da Costa do Marfim, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da Costa do Marfim e grava o pacote em data/coleta/civ-1/pacote/ e o relatório |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/civ-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `soccerway.py` | Soccerway (2ª fonte dos jogos de 2011 e 2012, decisão D-78 / D-CIV1-3 do Guilherme, 16/12/2026): o feed de resultados |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/civ-1/wikipedia/en_<temporada>.txt). A |

- Fontes baixadas: `data/coleta/civ-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/civ-1/pacote/`; relatório: `docs/coleta/civ-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/civ-1/baixar_rsssf.py
python coleta/civ-1/baixar_wikipedia.py
python coleta/civ-1/importar.py
python coleta/civ-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py civ-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

