# Campeonato Gibraltino (`gib-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/gib-1/pacote/` e do importador `coleta/gib-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/gib-1.md`.

## 1. O que temos

- **Edições:** 112, de 1907/08 a 2025/26.
- **Jogos:** 2153; **gols:** 7842; **gols com autor:** 3061 (39%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 32; **artilheiros:** 12 temporadas com artilheiro (12 linhas, com empates).
- **Classificação final:** 31 temporadas; **rodada a rodada:** 26 temporadas.
- **Tabelas publicadas guardadas para conferência:** 472 linhas, de 45 tabelas.
- **Observação da competição:** Os 112 títulos da lista de campeões da RSSSF, de 1907/08 a 2025/26 (113 títulos: o de 1984/85 foi dividido). Até 1998/99, quase só o campeão; desde 1999/00, os jogos. Ficam de fora 1915/16, 1941/42 a 1944/45 e 1977/78 (sem competição), 2019/20 (anulada pela covid) e os "campeões" de 1895/96 a 1905/06 da Wikipédia (para a RSSSF, a 1ª liga é de 1907).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero: "liga-gibraltina/2631"; o endereço sem o id cai em "Competições"): base dos jogos desde 2013/14, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada, pelo id de cada edição (`OGOL_ID` em edicoes.py; as edições de antes vêm vazias, e a de 2012/13 com 30 dos 45 jogos); calendários em `data/cache/ogol-gib-1/`; as fichas dos jogos desde 2017/18, com os autores dos gols, em `data/cache/ogol-gib-1/fichas/`;
- Wikipédia (en): os artigos de temporada desde 2011/12 ("2011–12 Gibraltar Premier Division", "2020–21 Gibraltar National League", "2022–23 Gibraltar Football League"...): a matriz de resultados (base dos jogos de 2011/12 e 2012/13; depois, conferência jogo a jogo), as tabelas (ordem oficial, punições, notas) e os artilheiros; não há artigo antes de 2011/12;
- RSSSF: a lista de campeões (gibchamp.html) e a página de cada temporada (tablesg/gib1908, gib51, gib52, gib53, gib88, gib94, gib95, gib99, gib00 a gib09, gib2010 a gib2026), lidas por `coleta/gib-1/rsssf_gib.py`: as tabelas e os jogos rodada a rodada (de 1999/00 a 2010/11, a base dos jogos; em 2011/12 e 2012/13, a rodada, a data e o 3º placar dos jogos da matriz; desde 2013/14, os W.O., o voto na conferência e as datas; 2025/26 só tem as tabelas).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (2011/12 e 2012/13): fica a RSSSF só quando fecha melhor com as tabelas. De 1999/00 a 2010/11, a tabela da RSSSF é a única publicada (sem artigo na Wikipédia). Antes, a classificação é a tabela da RSSSF, sem outra para conferir, ou só o campeão. Rebaixado = clube que não está na 1ª divisão na temporada seguinte do escopo, depois de buscar o motivo (D-18; para 2018/19, a seguinte é 2020/21). 2 pontos por vitória nas tabelas de 1950/51 a 1994/95, 3 desde 1998/99 (o ano da troca entre 1995/96 e 1997/98 não se sabe).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 33 tabelas, confronto direto em 2, número de vitórias em 0).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 49 tabelas fecham com os jogos e 9 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1907/08, 1908/09, 1909/10, 1910/11, 1911/12, 1912/13, 1913/14, 1914/15, 1916/17, 1917/18, 1918/19, 1919/20, 1920/21, 1921/22, 1922/23, 1923/24, 1924/25, 1925/26, 1926/27, 1927/28, 1928/29, 1929/30, 1930/31, 1931/32, 1932/33, 1933/34, 1934/35, 1935/36, 1936/37, 1937/38, 1938/39, 1939/40, 1940/41, 1945/46, 1946/47, 1947/48, 1948/49, 1949/50, 1952/53, 1953/54, 1954/55, 1955/56, 1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1995/96, 1996/97, 1997/98, 1950/51, 1951/52, 1993/94, 1994/95, 1998/99, 1999/00.
- Temporadas com alguma tabela divergente: 1999/00, 2012/13, 2013/14, 2022/23, 2025/26.
- Temporadas com número de jogos diferente do turno e returno completo: 2005/06 (40 de 39), 2009/10 (63 de 62).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1950s | 3 | 100% | 0% | 67% | 0% | 67% | 0% | 0% | 0% | 0.0 |
| 1990s | 60 | 17% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 528 | 89% | 0% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 845 | 100% | 52% | 100% | 0% | 0% | 0% | 0% | 27% | 0.0 |
| 2020s | 717 | 100% | 100% | 75% | 0% | 0% | 0% | 0% | 89% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1907/08 a 1997/98:  clubes
- 1950/51 a 1951/52: 4 clubes
- 1993/94 a 1999/00: 6 clubes
- 2000/01: 7 clubes
- 2001/02: 8 clubes
- 2002/03 a 2004/05: 6 clubes
- 2005/06 a 2007/08: 5 clubes
- 2008/09 a 2009/10: 7 clubes
- 2010/11 a 2012/13: 6 clubes
- 2013/14 a 2014/15: 8 clubes
- 2015/16 a 2018/19: 10 clubes
- 2020/21: 12 clubes
- 2021/22 a 2024/25: 11 clubes
- 2025/26: 12 clubes

**Pontos por vitória:**

- 1907/08 a 1997/98: 
- 1950/51 a 1994/95: 2
- 1998/99 a 2025/26: 3

**Nome oficial:**

- 1907/08 a 1949/50: Gibraltar Football League
- 1952/53 a 1997/98: First Division
- 1950/51 a 1951/52: GFA Senior League
- 1993/94 a 2011/12: First Division
- 2012/13 a 2018/19: Premier Division
- 2020/21 a 2021/22: National League
- 2022/23 a 2025/26: Gibraltar Football League

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1950/51: Liga (liga, pontos_corridos); Desempate do título (mata_mata, jogo_unico)
- 2020/21: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo inferior (grupos, pontos_corridos)
- 2021/22: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo inferior (grupos, pontos_corridos)
- 2022/23: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo inferior (grupos, pontos_corridos)
- 2023/24: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2024/25: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2025/26: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 25 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 8 temporadas
- pontos (a ordem da tabela publicada): 5 temporadas
- pontos: 1 temporadas
- jogo único: 1 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas
- pontos, confronto direto, saldo de gols: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1907/08: a 1ª liga de Gibraltar, criada em outubro de 1907 pela Gibraltar Civilian Football Association, com 8 clubes, parte deles militares (RSSSF, gib1908.html); o campeão é o da RSSSF, que anota "other sources: Britannia FC" (a Wikipédia dá o Britannia XI); a página da RSSSF (gib1908.html) só tem o texto: "League started Oct 1907 with 8 participating clubs"
- 1908/09: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1909/10: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1910/11: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1911/12: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1912/13: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1913/14: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1914/15: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1916/17: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1917/18: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1918/19: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1919/20: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1920/21: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1921/22: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1922/23: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1923/24: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1924/25: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1925/26: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1926/27: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1927/28: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1928/29: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1929/30: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1930/31: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1931/32: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1932/33: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1933/34: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1934/35: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1935/36: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1936/37: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1937/38: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1938/39: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1939/40: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1940/41: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1945/46: o campeão é um time militar, o Fortress Royal Engineers (RSSSF, gibchamp.html), sem artigo na Wikipédia; a Wikipédia (artigo Gibraltar Premier Division) dá "No competition" de 1941 a 1946; só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1946/47: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1947/48: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1948/49: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1949/50: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1952/53: a página da RSSSF (gib53.html) só tem os 2 primeiros jogos (rodadas 1 e 2, com o público) e o campeão; os 2 jogos entram no pacote, sem a classificação
- 1953/54: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1954/55: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1955/56: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1956/57: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1957/58: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1958/59: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1959/60: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1960/61: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1961/62: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1962/63: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1963/64: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1964/65: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1965/66: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1966/67: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1967/68: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1968/69: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1969/70: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1970/71: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1971/72: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1972/73: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1973/74: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1974/75: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1975/76: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1976/77: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1978/79: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1979/80: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1980/81: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1981/82: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1982/83: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1983/84: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1984/85: título dividido entre o Glacis United e o Lincoln (RSSSF: "Glacis United FC and Lincoln FC (shared)"); só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1985/86: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1986/87: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1987/88: a página da RSSSF (gib88.html) só tem o campeão e o rebaixado ("Relegated: St Joseph's FC [promoted again 1988/89 after winning Second Division]"), sem a tabela
- 1988/89: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1989/90: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1990/91: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1991/92: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1992/93: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1995/96: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1996/97: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1997/98: só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- 1950/51: Gibraltar United e Europa empataram em pontos no 1º lugar (9) e decidiram o título num jogo extra ("Tie-breaker playoff [9-Dec-1950]": Gibraltar United 3-2 Europa, RSSSF gib51.html)
- 1951/52: o Europa foi campeão invicto (RSSSF, gibchamp.html: "(unbeaten)")
- 1993/94: a RSSSF (gib94.html) anota "[1 more goal scored than conceded]": os gols da tabela não fecham
- 1994/95: a RSSSF (gib95.html) dá a tabela como J-Pts (GP-GC) V E D e anota "Promotion / Relegation unknown"
- 1998/99: tabela parcial da RSSSF (gib99.html, "Table:", atualizada em 25/02/2000): de 10 a 13 jogos por clube, não a final; o campeão é o da lista de campeões (Manchester United)
- 2025/26: punições: Manchester 62 -12 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Lincoln Red Imps: 29
- Glacis United: 17
- Prince of Wales: 16
- Britannia XI: 13
- Gibraltar United: 11
- Europa (Gibraltar): 7
- Manchester 62: 7
- St Theresa's: 3
- South United: 2
- Chief Construction: 2
- Royal Sovereign: 1
- Gibraltar FC: 1
- Commander of the Yard: 1
- Fortress Royal Engineers: 1
- St Joseph's (Gibraltar): 1

**Rebaixamentos:** 16 no total; quem mais caiu: St Theresa's (2), Sheffield (Gibraltar) (1), Combined Services (1), Rock Wolves (1), Europa Pegasus (1).

**Punições em pontos:**

- 2025/26: Manchester 62 -12

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/gib-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **2008/09 · Shamrock 101:** não está em 2009/10 por ter desistido ou sido excluído antes da temporada (RSSSF, gib2010.html: "Shamrock 101 apparently withdrew or excluded"); desistência e exclusão não são queda em campo (D-18)
- **2010/11 · Gibraltar United:** juntou-se ao Lions FC em 2011, e o time jogou 2011/12 como Lions Gibraltar (artigos Lions Gibraltar F.C. e Gibraltar United F.C. da Wikipédia; RSSSF, gib2012.html: "Lions Gibraltar are presumably a merger of Gibraltar United and Lions FC"); fusão não é queda em campo (D-18)
- **2018/19 · Gibraltar Phoenix:** desistiu em 09/08/2019, antes de 2019/20 (RSSSF, gib2020.html: "Gibraltar Phoenix FC withdrew on Aug 9"); 2019/20 juntou as duas divisões, sem rebaixamento em 2018/19; desistência não é queda em campo (D-18)
- **2018/19 · Gibraltar United:** excluído em 12/08/2019, antes de 2019/20, por não pagar dívidas (RSSSF, gib2020.html: "Gibraltar United FC were excluded for failure to repay debts on Aug 12"); exclusão não é queda em campo (D-18)
- **2020/21 · Boca Gibraltar:** excluído no meio da temporada, com todos os resultados anulados (RSSSF, gib2021.html: "FC Boca Juniors Gibraltar had their license revoked and were excluded from the league"); exclusão não é queda em campo (D-18)
- **2025/26 · Manchester 62:** o clube foi dissolvido em 2026 (artigo Manchester 62 F.C. da Wikipédia, "dissolved = 2026", consulta de 23/12/2026) e não está em 2026/27 no ogol; dissolução não é queda em campo (D-18)

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2022/23 · St Joseph's · Mons Calpe · 2022-12-16:** [3, 0] terminou 2-2 e o resultado foi dado como 3-0 ao St Joseph's (Wikipédia, 2022–23 Gibraltar Football League: "The match between St Joseph's and Mons Calpe on 16 December 2022 originally finished 2–2, but was later awarded as a 3–0 win to St Joseph's"; o ogol dá "DA", sem placar; a RSSSF dá o 2-2 e a tabela dela conta o 2-2)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1999/00:** o Lions (o Lions Gibraltar de hoje) tem a marca "Relegated" na tabela da RSSSF, mas a mesma página anota "NB: relegation of Lions not carried out", e ele jogou 2000/01: não caiu
- **2022/23:** a matriz da Wikipédia dá Glacis United 3-0 Mons Calpe e Mons Calpe 0-3 Lynx, e a tabela dela conta esses placares nas linhas do Glacis e do Lynx, mas não na do Mons Calpe (os gols da tabela não fecham); o ogol e a RSSSF (jogos e tabela) dão 1-0 e 1-2, e ficam os do ogol

## 8. O que não deu para coletar

- **1907/08 a 1997/98:** só o campeão em 81 edições (nenhuma fonte acessível tem a tabela ou os jogos; o vice também falta); 1952/53 tem só os 2 primeiros jogos.
- **1950/51, 1951/52, 1993/94, 1994/95 e 1998/99:** só a tabela da RSSSF, sem outra fonte para conferir (a de 1998/99 é parcial, de 10 a 13 jogos por clube); os gols de 1993/94 não fecham, como a própria RSSSF anota.
- **Datas:** 1999/00 quase sem datas (a RSSSF só dá a rodada, salvo 10 jogos); de 2000/01 a 2012/13, a data do dia ou da rodada na RSSSF (as rodadas de mais de um dia ficam sem a data); hora só desde 2013/14 (ogol).
- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** 49 jogos com só o intervalo de datas na RSSSF (as rodadas de 2001/02, como "Round 1 [Oct 6-9]" e "[Nov 3-6]"; os outros intervalos das páginas, em gib2011.html e gib2016.html, são da copa): 49 sem data, com "data entre ... (a página dá só o intervalo)" na observação, e 0 com a data exata de outra fonte (0 fora do intervalo); o ogol só tem a liga desde 2013/14.
- **Autores dos gols e cartões:** só os das fichas do ogol desde 2017/18 (as de 2013/14 a 2016/17 vêm sem os autores; a RSSSF não os traz na liga; a ESPN e o football-data não têm a liga); sem cartões.
- **Artilheiros:** só os da Wikipédia, desde 2011/12 (a ficha do artigo ou a tabela "Top goalscorers").

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- De 1907/08 a 1997/98, 81 edições têm só o campeão, sem o vice: a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia. 1952/53 tem só os 2 primeiros jogos da RSSSF. 1950/51, 1951/52, 1993/94, 1994/95 e 1998/99 têm só a tabela da RSSSF, sem outra fonte para conferir. A de 1998/99 é parcial, com 10 a 13 jogos por clube. Os gols de 1993/94 não fecham, como a própria RSSSF anota.
- 1999/00 quase não tem datas (só 10 jogos). Até 2012/13, as rodadas de mais de um dia da RSSSF ficam sem a data. Pela D-228, os 49 jogos de 2001/02 nessas rodadas ("Round 1 [Oct 6-9]", "[Nov 3-6]") levam "data entre ... (a página dá só o intervalo)". A hora só existe desde 2013/14: é a do ogol, convertida do horário de Brasília para o de Gibraltar; 5 jogos de 2015/16 com a hora de madrugada, um erro do ogol, ficam sem hora. Os autores dos gols vêm só das fichas do ogol desde 2017/18: as de 2013/14 a 2016/17 vêm sem eles, e a RSSSF não os traz na liga. Não há cartões, porque a ESPN e o football-data não têm a liga. Os artilheiros só existem desde 2013/14, pela Wikipédia.
- Em 1999/00, a tabela da RSSSF tem 1 gol a mais do Lions e 1 gol sofrido a menos do Gibraltar United que os jogos da mesma página, e não há 3ª fonte; a classificação fica com os números publicados dos dois. Em 2001/02, 2009/10, 2010/11 e 1998/99, alguns clubes que não estão na temporada seguinte ficam como rebaixados pela regra, sem o motivo nas fontes: Rock Wolves e Pegasus, PwC Laguna, Lynx, Combined Services e St Theresa's.
- Fora do escopo (decisão do Guilherme, 23/12/2026): os 11 "campeões" de 1895/96 a 1905/06 do artigo da Wikipédia (para a RSSSF, a 1ª liga é de 1907, e antes havia só a Merchants Cup, uma copa); 1915/16, 1941/42 a 1944/45 e 1977/78, sem competição; 2019/20, anulada pela covid; as barragens com a 2ª divisão; e 2026/27.
- D-246 (26/12/2026): os 2 jogos com o dia marcado '?' na RSSSF (Glacis United x Manchester 62, '[Apr 19?]' de 2000/01; Manchester 62 x St Joseph's, '[Dec 22?]' de 2009/10) ficam com o dia, com 'data incerta (a página: 19/04?)'. Os '[May ?]' de 2000/01 e de 2013/14 não dão o dia e continuam sem data. O Rock Wolves de 2001/02 (6º de 8, sem a zona na página nem o motivo da saída) fica como rebaixado, pela ausência na temporada seguinte.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2013/14 ("liga-gibraltina/2631", pelo id de cada edição, porque o endereço sem o id cai em "Competições"), conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF (voto e W.O.). Em 2011/12 e 2012/13, a matriz, com a rodada, a data e o 3º placar da RSSSF (casar_rsssf). De 1999/00 a 2010/11, as rodadas da RSSSF (liga_rsssf), lidas pelo leitor próprio rsssf_gib.py, que entende os dois formatos de jogo, o empatado sem posição na tabela e os W.O. "awd", "w/o" e "o/w" (o vencedor pela nota). Antes, montar_antigas: o campeão ou a tabela da RSSSF, e o desempate do título de 1950/51. Pontos: 2 por vitória nas tabelas até 1994/95 e 3 desde 1998/99.
- Desde 2020/21, a liga tem fase regular, "Grupo do título" e "Grupo inferior" (o Challenge Group, sem rebaixamento, porque a liga é a única divisão), com os pontos acumulados. Na falta da rodada do ogol, os grupos saem dos códigos POff, POut e FF ou de jogo sem código, e a fase regular é só a das rodadas "R". Em 2001/02, a rodada é a ordem do cabeçalho na página: a RSSSF repete "Round 17".
- Correções, todas com fonte. Em 2012/13, o Lynx 2-5 St Joseph's vem da RSSSF. Em 2015/16, 4 placares vêm da matriz e da RSSSF, e o Manchester 62 x St Joseph's é W.O. pela RSSSF. Em 2025/26, 2 jogos do Magpies vêm da matriz. Os "DA" do ogol ficam com o placar dado pela RSSSF ou pela matriz. Em 2022/23, o St Joseph's 3-0 Mons Calpe vem da nota da Wikipédia (DECIDIDOS; o jogo terminou 2-2). Os Glacis 3-0 Mons Calpe e Mons Calpe 0-3 Lynx da matriz não entram: a tabela da Wikipédia não fecha neles. Em 2025/26, o Magpies e o Manchester 62 ficam com os números das duas tabelas publicadas (PUBLICADOS_CONFIRMADOS: o 2-2 da 2ª rodada contado como 0-3). Em 2020/21, os 5 jogos anulados do Boca entram sem placar (n/p), com o placar de campo da RSSSF, e os 4 não jogados ficam de fora.
- Não caíram (D-18): o Shamrock 101 em 2008/09 (desistiu ou foi excluído); o Gibraltar United em 2010/11 (juntou-se ao Lions); o Gibraltar Phoenix e o Gibraltar United em 2018/19 (desistência e exclusão antes de 2019/20); o Boca Gibraltar em 2020/21 (excluído); e o Manchester 62 em 2025/26 (dissolvido em 2026). Em 1999/00, o Lions tem a marca "Relegated", mas a RSSSF diz que a queda não foi feita. Identidade 1: o Lincoln, o Newcastle FC e o Lincoln Red Imps são um clube só, e o Manchester United FC é o Manchester 62. O Europa é um clube só desde 1925, com o College Cosmos e o College Europa, contra a versão do artigo do College 1975. O Lions FC é o Lions Gibraltar, e o Gibraltar United fica separado. O Britannia FC é o Britannia XI, o Pegasus é o Europa Pegasus e o Chief Construction e o Chief Constructor são um clube só. Para não repetir nome de outro país, ficam "Europa (Gibraltar)", "Sheffield (Gibraltar)", "St Joseph's (Gibraltar)" (24/12/2026) e "Gibraltar FC".

## 10. Arquivos

- Código: `coleta/gib-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_gib.py`.
- Fontes baixadas: `data/coleta/gib-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-gib-1/`.
- Pacote: `data/coleta/gib-1/pacote/`; relatório: `docs/coleta/gib-1.md`.
- Refazer do zero: `python coleta/gib-1/baixar.py ...` (ver o docstring), `python coleta/gib-1/importar.py`, `python coleta/comum-europa/testar_carga.py gib-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

