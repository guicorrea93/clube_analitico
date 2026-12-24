# Campeonato da RD Congo (`cod-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/cod-1/pacote/`, do código `coleta/cod-1/` e do relatório `docs/coleta/cod-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 63, de 1964 a 2025/26; 21 sem jogos.
- **Jogos:** 4451 (4286 com placar); **gols:** 9964; **gols com autor:** 643 (6%); **cartões:** 0.
- **Clubes:** 126; **artilheiros:** 5 edições com artilheiro (5 linhas, com empates).
- **Classificação final:** 63 edições; **tabelas publicadas guardadas para conferência:** 620 linhas.
- **No banco:** sim; **último commit do pacote:** 1eb8e3459.
- **Observação da competição:** Campeonato nacional da RD Congo (ex-Zaire) de 1964 a 2025/26, como a lista de campeões da RSSSF: a Coupe du Congo/Zaïre entre os campeões regionais (1964 a 1989 e 1992 a 1997) e a liga nacional (LINAFOOT: 1990, 1991 e 1998 em diante). 1969, 1970 e 2022/23 sem campeão. Pontos 2-1-0 (vitória, empate, derrota) até 1994 e 3-1-0 desde 1995.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da RD Congo (cod-1): de 1964 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 02/12/2026, aprovada pelo Guilherme; registrada em coleta/comum-africa/COMECE-AQUI.md): o campeonato
nacional desde a independência, nos dois formatos que a RSSSF, o ogol e os clubes contam juntos (o TP Mazembe soma os
títulos de 1966 e 1967 aos da LINAFOOT):
- 1964 a 1989 e 1992 a 1997: a "Coupe du Congo/Zaïre" entre os campeões das ligas regionais (mata-mata ou mini-grupos);
- 1990, 1991 e 1998 em diante: a liga nacional (LINAFOOT, "Division Une" em 2012 e 2013).
1969 e 1970 (torneios não terminados) e 2022/23 (abandonado) ficam sem campeão. Ficam de fora as ligas da era colonial,
o torneio da ARSC (1958), a copa nacional atual (a Coupe du Congo de hoje), as ligas regionais e provinciais (que entram
nas páginas como classificação) e as divisões de baixo.

Temporadas como na lista da RSSSF: ano civil até 2005 (com 1967/68 e 1972/73), duas metades de 2005/06 a 2008/09, ano
civil de 2010 a 2013 e duas metades de 2013/14 em diante (a lista chama 2013/14 de "2014").

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] com a parte da página que é o campeonato nacional (as páginas
  trazem também as ligas regionais, as copas e as divisões de baixo); linha final None: FIM_PADRAO.
- tabelas, parcial: anos em que a página só tem a tabela ou os primeiros colocados.
- ogol: o calendário do ogol (campeonato-da-rep-dem-congo), quando a RSSSF não tem os jogos.
Pontos: como as tabelas da RSSSF contam (Edicao.pontos).
```

**Edições:** 63, de 1964 a 2025/26, como a lista de campeões da RSSSF (`zairechamp.html`), nos dois formatos que a RSSSF, o ogol e os clubes contam juntos: a Coupe du Congo/Zaïre entre os campeões regionais (1964 a 1989 e 1992 a 1997) e a liga nacional, a LINAFOOT (1990, 1991 e 1998 em diante). 1969 e 1970 (torneios não terminados) e 2022/23 (abandonado) ficam sem campeão. Pesquisa de 02/12/2026, aprovada pelo Guilherme.

**Fontes:** RSSSF (lista de campeões, com o vice e a final nos anos da copa; páginas por ano de 1964 a 1974, 1984, 1988, 1990, 1994 e de 1997 em diante); ogol (1964 e 2017/18 em diante: conferência, rodada e data); Wikipédia em inglês (tabela das temporadas que têm artigo). A ESPN não tem a liga.

**Clubes:** o nome pelo qual o clube é conhecido (TP Mazembe, AS Vita Club, DC Motema Pembe...). Mesmo clube com outro nome na mesma cidade é um só (TP Mazembe = TP Englebert; DC Motema Pembe = CS Imana; AS Dragons = AS Bilima). Regras em `coleta/cod-1/clubes_cod.py`.

**Regras:** o placar é o da RSSSF. Ida e volta escritas numa linha só viram dois jogos. A classificação é a tabela publicada (ordem oficial e pontos); nos anos da copa, o campeão e o vice da lista vêm primeiro. Pontos 2-1-0 (vitória, empate, derrota) até 1994 e 3-1-0 desde 1995.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 21.
- **Edições com alguma tabela divergente** (9; motivo no relatório, na edição): 2002, 2004, 2011, 2013, 2015/16, 2017/18, 2023/24, 2024/25, 2025/26.
- **Edições sem tabela para conferir** (33): 1964, 1965, 1969, 1970, 1971, 1972/73, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1999, 2001.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 6 | 51 | 2% | 0% | 53% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 13 | 15% | 0% | 0% | 0% | 0% | 0% | 14% | 0.0 |
| 1980s | 10 | 14 | 57% | 0% | 0% | 0% | 0% | 0% | 3% | 0.0 |
| 1990s | 10 | 39 | 38% | 0% | 31% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 595 | 97% | 0% | 34% | 0% | 0% | 0% | 36% | 0.0 |
| 2010s | 11 | 2079 | 99% | 0% | 99% | 0% | 0% | 0% | 2% | 0.0 |
| 2020s | 6 | 1660 | 100% | 0% | 32% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1964: 2 clubes
- 1965: 3 clubes
- 1966: 9 clubes
- 1967/68: 7 clubes
- 1968: 13 clubes
- 1969: 2 clubes
- 1970: 4 clubes
- 1971 a 1973: 2 clubes
- 1974: 4 clubes
- 1975 a 1983: 2 clubes
- 1984: 8 clubes
- 1985 a 1989: 2 clubes
- 1990: 16 clubes
- 1991: 1 clubes
- 1992 a 1993: 2 clubes
- 1994: 4 clubes
- 1995 a 1996: 2 clubes
- 1997: 4 clubes
- 1998: 15 clubes
- 1999: 6 clubes
- 2000 a 2001: 10 clubes
- 2002: 6 clubes
- 2003: 10 clubes
- 2004: 14 clubes
- 2005 a 2006/07: 20 clubes
- 2007/08: 26 clubes
- 2008/09: 29 clubes
- 2010: 25 clubes
- 2011 a 2013: 14 clubes
- 2013/14: 16 clubes
- 2014/15: 20 clubes
- 2015/16 a 2017/18: 28 clubes
- 2018/19 a 2020/21: 16 clubes
- 2021/22 a 2023/24: 20 clubes
- 2024/25: 25 clubes
- 2025/26: 31 clubes

**Pontos por vitória:**

- 1964 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1964 a 1989: Championnat national (Coupe du Congo/Zaïre)
- 1990 a 1991: Championnat national (LINAFOOT)
- 1992 a 1997: Championnat national (Coupe du Congo/Zaïre)
- 1998 a 2025/26: Championnat national (LINAFOOT)

**Formato** (fases na ordem, do edicoes.csv):

- 1964: mata-mata
- 1965: sem jogos (só a classificação incompleta)
- 1966 a 1968: mata-mata + fase final
- 1969 a 1970: temporada não terminada
- 1971 a 1972/73: mata-mata
- 1973: sem jogos (só o campeão e o vice)
- 1974: mata-mata
- 1975 a 1983: sem jogos (só o campeão e o vice)
- 1984: mata-mata
- 1985 a 1987: sem jogos (só o campeão e o vice)
- 1988: mata-mata
- 1989: sem jogos (só o campeão e o vice)
- 1990: sem jogos (só a classificação incompleta)
- 1991: sem jogos (só o campeão)
- 1992 a 1993: sem jogos (só o campeão e o vice)
- 1994: mata-mata
- 1995 a 1996: sem jogos (só o campeão e o vice)
- 1997: mata-mata
- 1998: mata-mata + fase final
- 1999: jogos incompletos (parte da qualificação e o playoff final)
- 2000: 3 grupos + fase final
- 2001: jogos incompletos (a 1ª fase só com os resultados conhecidos)
- 2002: fase final
- 2003: pontos corridos
- 2004 a 2005: mata-mata + pontos corridos + fase final
- 2005/06: mata-mata + 4 grupos + fase final
- 2006/07: mata-mata + 5 grupos + fase final
- 2007/08: mata-mata + 6 grupos + fase final
- 2008/09: 6 grupos + jogos de classificação + fase final + mata-mata
- 2010: 6 grupos + 2 grupos + fase final
- 2011: 2 grupos + fase final
- 2012 a 2013: pontos corridos
- 2013/14 a 2014/15: 2 grupos + fase final
- 2015/16 a 2017/18: 3 grupos + fase final
- 2018/19 a 2021/22: pontos corridos
- 2022/23: temporada não terminada
- 2023/24: 2 grupos + grupos do título e do rebaixamento
- 2024/25 a 2025/26: 2 grupos + fase final

**Fases e grupos de cada edição com mais de uma fase:**

- 1966: Eliminatórias (mata_mata, ida_volta); Fase final (liga)
- 1967/68: Eliminatórias (mata_mata, ida_volta); Fase final (liga)
- 1968: Eliminatórias (mata_mata, ida_volta); Fase final (liga)
- 1970: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1974: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1984: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1994: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1997: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1998: Eliminatórias (mata_mata, ida_volta); Fase final (liga)
- 2000: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2001: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2003: Primeira fase (liga); Segunda fase (liga)
- 2004: Eliminatórias (mata_mata, ida_volta); Segunda fase (liga); Fase final (liga)
- 2005: Eliminatórias (mata_mata, ida_volta); Segunda fase (liga); Fase final (liga)
- 2005/06: Eliminatórias (mata_mata, ida_volta); Primeira fase (grupos, 4 grupos); Fase final (liga)
- 2006/07: Eliminatórias (mata_mata, ida_volta); Segunda fase (grupos, 5 grupos); Fase final (liga)
- 2007/08: Eliminatórias (mata_mata, ida_volta); Segunda fase (grupos, 6 grupos); Fase final (liga)
- 2008/09: Primeira fase (grupos, 6 grupos); Jogos de classificação (liga); Fase final (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2010: Primeira fase (grupos, 6 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 2011: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2013/14: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2014/15: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2015/16: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2016/17: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2017/18: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2023/24: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (grupos, 2 grupos); Fase final (liga)
- 2024/25: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2025/26: Primeira fase (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 33 edições
- lista de campeões da RSSSF: 19 edições
- calculada com os jogos que a página traz: 11 edições

**Observações das edições:**

- 1965: a RSSSF só traz a ordem da fase final
- 1969: não terminado: a volta da final (TP Englebert x CS Imana) foi cancelada pelo Conselho Executivo Nacional e o título não foi dado
- 1970: não terminado: o torneio final, anulado e jogado de novo em Kisangani, não acabou e o título não foi dado
- 1973: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1975: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1976: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1977: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1978: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1979: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1980: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1981: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1982: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1983: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1985: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1986: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1987: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1989: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1990: a RSSSF só traz a tabela sem os gols
- 1991: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1992: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1993: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1995: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 1996: a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- 2019/20: abandonado em 13/05/2020 (Covid-19); a tabela de 16/03 é a final e o TP Mazembe foi declarado campeão
- 2022/23: abandonado, sem campeão

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- TP Mazembe: 19
- AS Vita Club: 15
- DC Motema Pembe: 11
- FC Saint-Eloi Lupopo: 5
- AS Dragons: 4
- SM Sanga Balende: 1
- US Tshinkunku: 1
- SCOM Mikishi: 1
- US Bilombe: 1
- AS Bantous: 1
- Les Aigles du Congo: 1
- Sem campeão: 1969, 1970, 2022/23

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1964 | DC Motema Pembe | FC Saint-Eloi Lupopo |
| 1965 | AS Dragons | US Panda B52 |
| 1966 | TP Mazembe | US Tshinkunku |
| 1967/68 | TP Mazembe | TS Malekesa |
| 1968 | FC Saint-Eloi Lupopo | AS Vita Club |
| 1969 | — | — |
| 1970 | — | — |
| 1971 | AS Vita Club | Tshipepele |
| 1972/73 | AS Vita Club | TP Mazembe |
| 1973 | AS Vita Club | FC Saint-Eloi Lupopo |
| 1974 | DC Motema Pembe | SM Sanga Balende |
| 1975 | AS Vita Club | US Tshinkunku |
| 1976 | TP Mazembe | SM Sanga Balende |
| 1977 | AS Vita Club | AS Inga Sport |
| 1978 | DC Motema Pembe | TP Mazembe |
| 1979 | AS Dragons | CS Mokanda |
| 1980 | AS Vita Club | Lubumbashi Sport |
| 1981 | FC Saint-Eloi Lupopo | AS Vita Club |
| 1982 | AS Dragons | TP Mazembe |
| 1983 | SM Sanga Balende | AS Dragons |
| 1984 | AS Dragons | OC Muungano |
| 1985 | US Tshinkunku | AS Dragons |
| 1986 | FC Saint-Eloi Lupopo | BCZ |
| 1987 | DC Motema Pembe | TP Mazembe |
| 1988 | AS Vita Club | DC Motema Pembe |
| 1989 | DC Motema Pembe | TP Mazembe |
| 1990 | FC Saint-Eloi Lupopo | DC Motema Pembe |
| 1991 | SCOM Mikishi | — |
| 1992 | US Bilombe | FC Scibe Zaïre |
| 1993 | AS Vita Club | AS Bantous |
| 1994 | AS Vita Club | SM Sanga Balende |
| 1995 | AS Bantous | AS Vita Club |
| 1996 | DC Motema Pembe | AS Bantous |
| 1997 | AS Vita Club | DC Motema Pembe |
| 1998 | DC Motema Pembe | AS Vita Club |
| 1999 | DC Motema Pembe | AS Vita Club |
| 2000 | TP Mazembe | SM Sanga Balende |
| 2001 | TP Mazembe | FC Saint-Eloi Lupopo |
| 2002 | FC Saint-Eloi Lupopo | TP Mazembe |
| 2003 | AS Vita Club | OC Bukavu Dawa |
| 2004 | DC Motema Pembe | TP Mazembe |
| 2005 | DC Motema Pembe | FC Saint-Eloi Lupopo |
| 2005/06 | TP Mazembe | FC Saint-Eloi Lupopo |
| 2006/07 | TP Mazembe | DC Motema Pembe |
| 2007/08 | DC Motema Pembe | TP Mazembe |
| 2008/09 | TP Mazembe | FC Saint-Eloi Lupopo |
| 2010 | AS Vita Club | TP Mazembe |
| 2011 | TP Mazembe | AS Vita Club |
| 2012 | TP Mazembe | AS Vita Club |
| 2013 | TP Mazembe | AS Vita Club |
| 2013/14 | TP Mazembe | SM Sanga Balende |
| 2014/15 | AS Vita Club | TP Mazembe |
| 2015/16 | TP Mazembe | AS Vita Club |
| 2016/17 | TP Mazembe | AS Vita Club |
| 2017/18 | AS Vita Club | TP Mazembe |
| 2018/19 | TP Mazembe | AS Vita Club |
| 2019/20 | TP Mazembe | AS Vita Club |
| 2020/21 | AS Vita Club | TP Mazembe |
| 2021/22 | TP Mazembe | AS Vita Club |
| 2022/23 | — | — |
| 2023/24 | TP Mazembe | AS Maniema Union |
| 2024/25 | Les Aigles du Congo | FC Saint-Eloi Lupopo |
| 2025/26 | TP Mazembe | Les Aigles du Congo |

**Rebaixados marcados na classificação:** 28 em 8 edições (só onde a tabela publicada marca a queda); quem mais caiu: AS Vutuka (2), AC Nkoy Bilombe (2), OC Bukavu Dawa (2), AS Saint-Luc (1), TP Molunge (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2003: FC Saint-Eloi Lupopo -3
- 2007/08: SC Cilu -3
- 2008/09: DC Virunga -3
- 2011: FC Saint-Eloi Lupopo -3
- 2015/16: US Tshinkunku -3
- 2025/26: DC Motema Pembe -24

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cod-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 12)

- **2013 · zaire2013:44:** [descartado] nota sobre resultados dados lida como jogo ("TC Elima had all 13 matches awarded 0-3 losses against them")
- **2013 · zaire2013:256:** [descartado] nota sobre resultados dados lida como jogo ("TC Elima had all 13 matches awarded 0-3 losses against them")
- **2023/24 · zaire2024:325:** [descartado] nota sobre resultados dados lida como jogo
- **2023/24 · zaire2024:430:** [descartado] nota sobre resultados dados lida como jogo
- **2001 · zaire01:163:** [gols_texto = , nota = the match was originally scheduled for Oct 14, but DCMP had asked for it to be postponed (without sending Lupopo a copy of the request); LINAFOOT (national league) granted the postponement but sent match officials to Lubumbashi for the match on Oct 14, who then noted that DCMP did not show; LINAFOOT set a new date of Oct 18 but were overruled by the Fécofa (national FA), who disqualified DCMP based on the reports (i.e. DCMP not showing) of the match officials of LINAFOOT in spite of the latter organisation having granted a postponement; Fécofa suspended the LINAFOOT organisation committee upon which the vice-president of LINAFOOT has appealed to the sports minister] a nota da página (linhas 164 a 172) estava como autores dos gols
- **2007/08 · zaire08:121:** [gols_texto = , nota = stade Lumumba, Kindu; match cancelled; both clubs progress to second stage (qualifying round)] a nota da página estava como autores dos gols
- **2007/08 · zaire08:135:** [gols_texto = , nota = stade de la Kenya, Lubumbashi; match cancelled; both clubs progress to second stage (qualifying round)] a nota da página estava como autores dos gols
- **2023/24 · zaire2024:378:** [gols_texto = , nota = awarded 0-3; abandoned at 1-2 in 87'; match initially stopped by referee after 87' due to error in time keeping; after some minutes he wanted to restart the match for the remaining time but Rangers refused to continue] a nota da página (linhas 379 a 381) estava como autores dos gols
- **2006/07 · zaire07:288:** [gols_texto = Taddi Amisi 45, Djuma 55; Kabengele 34, nota = awarded 0-3; originally 2-1, Kabasha fielded ineligible player Ikuku Ajiribonda] nota em duas colunas: o autor Kabengele 34 (da coluna da esquerda) estava na observação (RC5-122)
- **2006/07 · zaire07:343:** [nota = DCMP were late for the match in Aug 12 due to a delay with their flight; Kabasha refused to play on Aug 13] nota em duas colunas: o meio da nota ("to a delay with their flight; Kabasha") estava perdido (RC5-124)
- **2006/07 · zaire07:345:** [data = 2007-10-03, nota = remarcado para 3/10/2007, em Lukala, com portões fechados; de novo não jogado] o jogo remarcado é de 3/10/2007 ("[Oct 3, in Lukala, closed doors]", na coluna da esquerda, entre as duas linhas do jogo); estava com a data de 12/08 (RC5-124)
- **2013 · zaire2013:79:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois; 2-2 em campo] "awarded 0-3 against both, originally 2-2": derrota para os dois (o leitor tinha lido vitória do TC Elima)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **2020/21 · zaire2021:455:** tabela de 30/06/2021, antes de o CAS anular os três resultados dados contra o AS Vita Club (8/10/2021)
- **2020/21 · zaire2021:507:** tabela publicada pela LINAFOOT em junho de 2022, que a RSSSF aponta como errada

### Divergências entre fontes já explicadas (`EXPLICACOES`, 5)

- **2013:** O TC Elima perdeu no tribunal os 13 jogos ("had all 13 matches awarded 0-3 losses against them"); um deles foi derrota dada aos dois (TP Molunge x TC Elima). As linhas do OC Muungano e do DC Virunga não fecham com os jogos contra o Elima (a página não diz o motivo).
- **2020/21:** O CAS anulou em 8/10/2021 os três resultados dados contra o AS Vita Club (3-0 para os adversários): vale o placar de campo, e a classificação é a tabela final depois da decisão (o Vita campeão, invicto).
- **1987:** A Wikipédia dá o TP Mazembe campeão; a RSSSF traz a final, DC Motema Pembe 1-0 e 4-0 TP Mazembe. Fica a RSSSF.
- **1994:** A Wikipédia dá o DC Motema Pembe campeão; a RSSSF traz a final, AS Vita Club 1-2 e 4-2 SM Sanga Balende. Fica a RSSSF.
- **1971:** Vice: FC Renaissance de Kananga (hoje Tshipepele), como a lista e a página da temporada da RSSSF (zaire71: "NB: Renaissance later renamed Tshipepele"). A Wikipédia fr (palmarès da Coupe du Congo) escreve "FC Renaissance (Kisangani)"; sem 3ª fonte, fica a RSSSF (COD1-007).

### Identidade dos clubes

Regras em `coleta/cod-1/clubes_cod.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da RD Congo: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- nome pelo qual o clube é conhecido: TP Mazembe, AS Vita Club, DC Motema Pembe, FC Saint-Eloi Lupopo...;
- nome que já existe em outro país leva primeiro a cidade e, sem cidade que resolva, o país entre parênteses;
- o mesmo clube com outro nome, na mesma cidade, é um só, com o nome atual (como os totais de títulos da RSSSF):
  - TP Mazembe = TP Englebert (Lubumbashi); AS Vita Club = AS Victoria Club = AS V. Club (Kinshasa);
  - DC Motema Pembe = CS Imana = Daring Club (Kinshasa); o CS Imana de Matadi (2004 a 2006) é outro clube;
  - AS Dragons = AS Bilima = FC Bilima ("later renamed AS Dragons"; "AS Dragons/Bilima");
  - US Tshinkunku = Union Saint-Gilloise (Kananga, antes Luluabourg);
  - Tshipepele = FC Renaissance de Kananga ("Renaissance later renamed Tshipepele"); o FC Renaissance du Congo (Kinshasa,
    2016 em diante) é outro clube;
  - TS Malekesa = Sporting Malekesa = Sporting (Kisangani); CS Manika = Cercle Benfica / Manika Sport (Kolwezi);
  - AS Simba = FC Simba Kamikaze (Kolwezi); Lubumbashi Sport = FC Lubumbashi Sport;
  - FC Tshisekedi Kasalu = FC Tshikas (a abreviação, nos jogos de 2025/26);
  - o FC Renaissance du Congo e o OC Renaissance du Congo (Kinshasa) são dois clubes (os dois na liga em 2025/26);
- o AS V. Club e o AS Vita Club de Mbuji-Mayi (2004, 2007) são outro clube, separados pela cidade.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** as ligas da era colonial, o torneio da ARSC (1958), a copa nacional atual, as ligas regionais e provinciais (que as páginas trazem como classificação) e as divisões de baixo.
- **Edições sem jogos** (21): 1965, 1973, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1985, 1986, 1987, 1989, 1990, 1991, 1992, 1993, 1995, 1996.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1964 a 1997 (a era da copa): só o campeão e o vice em 21 edições (a RSSSF não tem página); nas outras, só os jogos da fase nacional que a página traz (a final, o mini-grupo, às vezes as rodadas de qualificação). 1990: tabela sem gols. Fonte que resolveria: jornais de Kinshasa (Elima, Salongo) ou o arquivo da FECOFA/LINAFOOT.
- 1998 a 2010: a fase nacional da LINAFOOT com parte dos jogos ("known results"); 1999 e 2001 marcados como jogos incompletos; nos outros anos as linhas que não fecham ficam no relatório.
- Rebaixamento só onde a tabela marca; a LINAFOOT mudou de formato e de número de clubes quase todo ano.
- Autores dos gols em poucos jogos; cartões, nenhum. O ogol só tem jogos de 2017/18 em diante. Artilheiros só de 2003, 2006/07, 2007/08, 2013 e 2015/16 (a lista da Wikipédia fr onde ela se confirma: a RSSSF dá o mesmo ou a linha cita fonte); nas outras temporadas a fr não cita fonte ou a RSSSF dá outro (2004, 2005), e o 2000 da fr é o da liga de Kinshasa.
- Identidade a conferir: TP Mazembe = TP Englebert; DC Motema Pembe = CS Imana; AS Dragons = AS Bilima; US Tshinkunku = Union Saint-Gilloise; Tshipepele = FC Renaissance de Kananga; FC Tshisekedi Kasalu = FC Tshikas; o FC e o OC Renaissance du Congo separados.
- Revisão de 24/12: RC5-080, RC5-122, RC5-124 e COD1-009 feitos (saiu o artilheiro de 1988, sem 2ª fonte).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/cod-1.md`):

- COD1-009 (baixa) D artilheiros — 2000-2014/15: A RSSSF tem 'Topscorer' em 9 páginas (zaire00 a zaire09); a Wikipédia fr tem a lista de artilheiros de 2000 a 2014/15 (ex.: 2005 Tresor Mputu 22; 2012 Mbwana Samatta 23) | SUGESTÃO: preencher artilheiros.csv; fonte: http
- RC5-124 (baixa) C jogo repetido (mesmo dia, mesmos clubes) — 2006/07: RSSSF zaire07: 'Kabasha n/p DCMP [DCMP were late for the match in Aug 12 due' / '[Oct 3, in Lukala, closed doors]  to a delay with their flight; Kabasha' / 'Kabasha n/p DCMP  refused to play on Aug 13]': é o mesmo jogo m

## 10. Arquivos e comandos

Código em `coleta/cod-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição da 1ª divisão da RD Congo no ogol para data/coleta/cod-1/ogol/<id>.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da RD Congo para data/coleta/cod-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês (wikitexto, pela API) o artigo da liga ("Linafoot") e o de cada temporada ("2015 |
| `clubes_cod.py` | Identidade dos clubes da RD Congo: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional da RD Congo (cod-1): de 1964 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional da RD Congo, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da RD Congo e grava o pacote em data/coleta/cod-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/cod-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/cod-1/wikipedia/en_<temporada>.txt). A lista de campeões vem do artigo da liga (2ª fonte do campeão); a de artilheiros fica vazia. |

- Fontes baixadas: `data/coleta/cod-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-cod-1/`.
- Pacote: `data/coleta/cod-1/pacote/`; relatório: `docs/coleta/cod-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/cod-1/baixar_ogol.py
python coleta/cod-1/baixar_rsssf.py
python coleta/cod-1/baixar_wikipedia.py
python coleta/cod-1/importar.py
python coleta/cod-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py cod-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

