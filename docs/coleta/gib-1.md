# Campeonato Gibraltino — coleta de dados

Gerado por `python coleta/gib-1/importar.py`. Pacote em `data/coleta/gib-1/pacote/`.

**Edições:** 112, de 1907/08 a 2025/26: os títulos da lista de campeões da RSSSF (gibchamp.html; escopo A, Guilherme, 23/12/2026): 119 temporadas menos as 7 sem campeão (1915/16, 1941/42 a 1944/45 e 1977/78, "no competition", e 2019/20, "season abandoned"). São 113 títulos: o de 1984/85 foi dividido entre o Glacis United e o Lincoln (`co_campeao`). 81 edições, de 1907/08 a 1997/98, têm só o campeão (como as antigas do kvx-1); 1950/51, 1951/52, 1993/94, 1994/95 e 1998/99 (parcial) têm só a tabela da RSSSF; desde 1999/00, os jogos. Ficam de fora os 11 "campeões" de 1895/96 a 1905/06 do artigo "Gibraltar Premier Division" da Wikipédia (Gibraltar, Jubilee, Albion, Exiles, Prince of Wales e Athletic: para a RSSSF, a 1ª liga é de outubro de 1907, e antes havia só a Merchants Cup, uma copa), 2019/20 (anulada pela covid, "null and void"), as barragens com a 2ª divisão e 2026/27.

**Total:** 2153 jogos (2046 com data, 1972 com rodada), 7842 gols, 32 clubes. Gols com autor: 3061, das fichas do ogol desde 2017/18 (só nos jogos em que os gols da ficha batem com o placar; de 2013/14 a 2016/17 as fichas vêm sem os autores, e a RSSSF não os tem na liga). Sem a ESPN e sem o football-data (não têm a liga): sem cartões.

**Fontes:**
- ogol (zerozero: "liga-gibraltina/2631"; o endereço sem o id cai em "Competições"): base dos jogos desde 2013/14, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada, pelo id de cada edição (`OGOL_ID` em edicoes.py; as edições de antes vêm vazias, e a de 2012/13 com 30 dos 45 jogos); calendários em `data/cache/ogol-gib-1/`; as fichas dos jogos desde 2017/18, com os autores dos gols, em `data/cache/ogol-gib-1/fichas/`;
- Wikipédia (en): os artigos de temporada desde 2011/12 ("2011–12 Gibraltar Premier Division", "2020–21 Gibraltar National League", "2022–23 Gibraltar Football League"...): a matriz de resultados (base dos jogos de 2011/12 e 2012/13; depois, conferência jogo a jogo), as tabelas (ordem oficial, punições, notas) e os artilheiros; não há artigo antes de 2011/12;
- RSSSF: a lista de campeões (gibchamp.html) e a página de cada temporada (tablesg/gib1908, gib51, gib52, gib53, gib88, gib94, gib95, gib99, gib00 a gib09, gib2010 a gib2026), lidas por `coleta/gib-1/rsssf_gib.py`: as tabelas e os jogos rodada a rodada (de 1999/00 a 2010/11, a base dos jogos; em 2011/12 e 2012/13, a rodada, a data e o 3º placar dos jogos da matriz; desde 2013/14, os W.O., o voto na conferência e as datas; 2025/26 só tem as tabelas).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (2011/12 e 2012/13): fica a RSSSF só quando fecha melhor com as tabelas. De 1999/00 a 2010/11, a tabela da RSSSF é a única publicada (sem artigo na Wikipédia). Antes, a classificação é a tabela da RSSSF, sem outra para conferir, ou só o campeão. Rebaixado = clube que não está na 1ª divisão na temporada seguinte do escopo, depois de buscar o motivo (D-18; para 2018/19, a seguinte é 2020/21). 2 pontos por vitória nas tabelas de 1950/51 a 1994/95, 3 desde 1998/99 (o ano da troca entre 1995/96 e 1997/98 não se sabe).

**Formatos:** até 1998/99, liga única pequena (4 clubes em 1950/51 e 1951/52, 6 nos anos 1990). De 1999/00 a 2012/13, de 5 a 8 clubes em 2, 3 ou 4 turnos (2008/09 só começou em janeiro de 2009, com 7 clubes em 2 turnos). 2013/14, 8 clubes em 2 turnos; 2014/15, 8 em 3; de 2015/16 a 2018/19, 10 em 3. Desde 2020/21 (National League, a única divisão): fase regular em turno único (11 clubes) e depois o grupo do título (6) e o grupo inferior (o "Challenge Group", 5), em turno e returno, com os pontos da fase regular (2020/21 a 2022/23); em 2023/24 e 2024/25, 11 clubes em 2 turnos e o grupo do título (6) em turno único, sem o grupo inferior; em 2025/26, 12 clubes em 2 turnos e o grupo do título em turno único.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 33 tabelas, confronto direto em 2, número de vitórias em 0).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1907/08 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1908/09 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1909/10 | — | 0 | 0 | 0 | 0 / 0 | South United | — |
| 1910/11 | — | 0 | 0 | 0 | 0 / 0 | South United | — |
| 1911/12 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1912/13 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1913/14 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1914/15 | — | 0 | 0 | 0 | 0 / 0 | Royal Sovereign | — |
| 1916/17 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1917/18 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1918/19 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1919/20 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1920/21 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1921/22 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1922/23 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1923/24 | — | 0 | 0 | 0 | 0 / 0 | Gibraltar FC | — |
| 1924/25 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1925/26 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1926/27 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1927/28 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1928/29 | — | 0 | 0 | 0 | 0 / 0 | Europa (Gibraltar) | — |
| 1929/30 | — | 0 | 0 | 0 | 0 / 0 | Europa (Gibraltar) | — |
| 1930/31 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1931/32 | — | 0 | 0 | 0 | 0 / 0 | Europa (Gibraltar) | — |
| 1932/33 | — | 0 | 0 | 0 | 0 / 0 | Europa (Gibraltar) | — |
| 1933/34 | — | 0 | 0 | 0 | 0 / 0 | Commander of the Yard | — |
| 1934/35 | — | 0 | 0 | 0 | 0 / 0 | Chief Construction | — |
| 1935/36 | — | 0 | 0 | 0 | 0 / 0 | Chief Construction | — |
| 1936/37 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1937/38 | — | 0 | 0 | 0 | 0 / 0 | Europa (Gibraltar) | — |
| 1938/39 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1939/40 | — | 0 | 0 | 0 | 0 / 0 | Prince of Wales | — |
| 1940/41 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1945/46 | — | 0 | 0 | 0 | 0 / 0 | Fortress Royal Engineers | — |
| 1946/47 | — | 0 | 0 | 0 | 0 / 0 | Gibraltar United | — |
| 1947/48 | — | 0 | 0 | 0 | 0 / 0 | Gibraltar United | — |
| 1948/49 | — | 0 | 0 | 0 | 0 / 0 | Gibraltar United | — |
| 1949/50 | — | 0 | 0 | 0 | 0 / 0 | Gibraltar United | — |
| 1950/51 | 4 | 1 | 5 | 0 | 0 / 0 | Gibraltar United | — |
| 1951/52 | 4 | 0 | 0 | 0 | 0 / 0 | Europa (Gibraltar) | — |
| 1952/53 | — | 2 | 9 | 0 | 0 / 0 | Prince of Wales | — |
| 1953/54 | — | 0 | 0 | 0 | 0 / 0 | Gibraltar United | — |
| 1954/55 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1955/56 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1956/57 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1957/58 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1958/59 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1959/60 | — | 0 | 0 | 0 | 0 / 0 | Gibraltar United | — |
| 1960/61 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1961/62 | — | 0 | 0 | 0 | 0 / 0 | Gibraltar United | — |
| 1962/63 | — | 0 | 0 | 0 | 0 / 0 | Britannia XI | — |
| 1963/64 | — | 0 | 0 | 0 | 0 / 0 | Gibraltar United | — |
| 1964/65 | — | 0 | 0 | 0 | 0 / 0 | Gibraltar United | — |
| 1965/66 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1966/67 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1967/68 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1968/69 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1969/70 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1970/71 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1971/72 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1972/73 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1973/74 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1974/75 | — | 0 | 0 | 0 | 0 / 0 | Manchester 62 | — |
| 1975/76 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1976/77 | — | 0 | 0 | 0 | 0 / 0 | Manchester 62 | — |
| 1978/79 | — | 0 | 0 | 0 | 0 / 0 | Manchester 62 | — |
| 1979/80 | — | 0 | 0 | 0 | 0 / 0 | Manchester 62 | — |
| 1980/81 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1981/82 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1982/83 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1983/84 | — | 0 | 0 | 0 | 0 / 0 | Manchester 62 | — |
| 1984/85 | — | 0 | 0 | 0 | 0 / 0 | Glacis United e Lincoln Red Imps | — |
| 1985/86 | — | 0 | 0 | 0 | 0 / 0 | Lincoln Red Imps | — |
| 1986/87 | — | 0 | 0 | 0 | 0 / 0 | St Theresa's | — |
| 1987/88 | — | 0 | 0 | 0 | 0 / 0 | St Theresa's | — |
| 1988/89 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1989/90 | — | 0 | 0 | 0 | 0 / 0 | Lincoln Red Imps | — |
| 1990/91 | — | 0 | 0 | 0 | 0 / 0 | Lincoln Red Imps | — |
| 1991/92 | — | 0 | 0 | 0 | 0 / 0 | Lincoln Red Imps | — |
| 1992/93 | — | 0 | 0 | 0 | 0 / 0 | Lincoln Red Imps | — |
| 1993/94 | 6 | 0 | 0 | 0 | 0 / 0 | Lincoln Red Imps | — |
| 1994/95 | 6 | 0 | 0 | 0 | 0 / 0 | Manchester 62 | — |
| 1995/96 | — | 0 | 0 | 0 | 0 / 0 | St Joseph's (Gibraltar) | — |
| 1996/97 | — | 0 | 0 | 0 | 0 / 0 | Glacis United | — |
| 1997/98 | — | 0 | 0 | 0 | 0 / 0 | St Theresa's | — |
| 1998/99 | 6 | 0 | 0 | 0 | 0 / 0 | Manchester 62 | — |
| 1999/00 | 6 | 60 | 287 | 0 | 0 / 1 | Glacis United | — |
| 2000/01 | 7 | 84 | 359 | 0 | 1 / 0 | Lincoln Red Imps | — |
| 2001/02 | 8 | 84 | 313 | 0 | 1 / 0 | Gibraltar United | — |
| 2002/03 | 6 | 45 | 211 | 0 | 1 / 0 | Lincoln Red Imps | — |
| 2003/04 | 6 | 45 | 199 | 0 | 1 / 0 | Lincoln Red Imps | — |
| 2004/05 | 6 | 45 | 167 | 0 | 1 / 0 | Lincoln Red Imps | — |
| 2005/06 | 5 | 40 | 114 | 0 | 1 / 0 | Lincoln Red Imps | — |
| 2006/07 | 5 | 40 | 112 | 0 | 1 / 0 | Lincoln Red Imps | — |
| 2007/08 | 5 | 40 | 129 | 0 | 1 / 0 | Lincoln Red Imps | — |
| 2008/09 | 7 | 42 | 166 | 0 | 1 / 0 | Lincoln Red Imps | — |
| 2009/10 | 7 | 63 | 218 | 0 | 1 / 0 | Lincoln Red Imps | — |
| 2010/11 | 6 | 60 | 218 | 0 | 1 / 0 | Lincoln Red Imps | — |
| 2011/12 | 6 | 60 | 257 | 0 | 2 / 0 | Lincoln Red Imps | — |
| 2012/13 | 6 | 45 | 194 | 0 | 1 / 1 | Lincoln Red Imps | — |
| 2013/14 | 8 | 56 | 243 | 0 | 1 / 1 | Lincoln Red Imps | — |
| 2014/15 | 8 | 84 | 252 | 0 | 2 / 0 | Lincoln Red Imps | — |
| 2015/16 | 10 | 135 | 512 | 0 | 2 / 0 | Lincoln Red Imps | — |
| 2016/17 | 10 | 135 | 443 | 0 | 2 / 0 | Europa (Gibraltar) | — |
| 2017/18 | 10 | 135 | 421 | 375 | 2 / 0 | Lincoln Red Imps | — |
| 2018/19 | 10 | 135 | 477 | 436 | 2 / 0 | Lincoln Red Imps | — |
| 2020/21 | 12 | 110 | 423 | 356 | 6 / 0 | Lincoln Red Imps | — |
| 2021/22 | 11 | 105 | 366 | 332 | 6 / 0 | Lincoln Red Imps | — |
| 2022/23 | 11 | 105 | 359 | 324 | 2 / 4 | Lincoln Red Imps | — |
| 2023/24 | 11 | 125 | 428 | 379 | 4 / 0 | Lincoln Red Imps | — |
| 2024/25 | 11 | 125 | 438 | 401 | 4 / 0 | Lincoln Red Imps | — |
| 2025/26 | 12 | 147 | 522 | 458 | 2 / 2 | Lincoln Red Imps | Manchester 62 -12 pontos |

## Conferência e ocorrências, temporada a temporada

### 1907/08

- a página da RSSSF (gib1908.html) só tem o texto: "League started Oct 1907 with 8 participating clubs"
- a 1ª liga de Gibraltar, criada em outubro de 1907 pela Gibraltar Civilian Football Association, com 8 clubes, parte deles militares (RSSSF, gib1908.html); o campeão é o da RSSSF, que anota "other sources: Britannia FC" (a Wikipédia dá o Britannia XI)

### 1908/09

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1909/10

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1910/11

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1911/12

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1912/13

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1913/14

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1914/15

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1916/17

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1917/18

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1918/19

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1919/20

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1920/21

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1921/22

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1922/23

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1923/24

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1924/25

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1925/26

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1926/27

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1927/28

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1928/29

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1929/30

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1930/31

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1931/32

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1932/33

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1933/34

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1934/35

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1935/36

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1936/37

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1937/38

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1938/39

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1939/40

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1940/41

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1945/46

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- o campeão é um time militar, o Fortress Royal Engineers (RSSSF, gibchamp.html), sem artigo na Wikipédia; a Wikipédia (artigo Gibraltar Premier Division) dá "No competition" de 1941 a 1946

### 1946/47

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1947/48

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1948/49

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1949/50

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1950/51

- tabela final da RSSSF (2 pontos por vitória; uma fonte só, sem outra para conferir): as contas fecham (jogos, pontos, gols e vitórias x derrotas)
- Gibraltar United e Europa empataram em pontos no 1º lugar (9) e decidiram o título num jogo extra ("Tie-breaker playoff [9-Dec-1950]": Gibraltar United 3-2 Europa, RSSSF gib51.html)
- rebaixados (não estão em 1951/52): —

### 1951/52

- tabela final da RSSSF (2 pontos por vitória; uma fonte só, sem outra para conferir): as contas fecham (jogos, pontos, gols e vitórias x derrotas)
- o Europa foi campeão invicto (RSSSF, gibchamp.html: "(unbeaten)")
- rebaixados: a temporada seguinte só tem o campeão; a RSSSF não dá nenhum

### 1952/53

- a página da RSSSF (gib53.html) só tem os 2 primeiros jogos (rodadas 1 e 2, com o público) e o campeão; os 2 jogos entram no pacote, sem a classificação
- 2 jogos da RSSSF: Britannia XI 5-0 St Joseph's (Gibraltar) (1952-10-04); St Joseph's (Gibraltar) 3-1 Gibraltar United (1952-10-10)

### 1953/54

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1954/55

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1955/56

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1956/57

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1957/58

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1958/59

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1959/60

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1960/61

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1961/62

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1962/63

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1963/64

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1964/65

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1965/66

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1966/67

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1967/68

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1968/69

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1969/70

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1970/71

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1971/72

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1972/73

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1973/74

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1974/75

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1975/76

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1976/77

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1978/79

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1979/80

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1980/81

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1981/82

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1982/83

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1983/84

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1984/85

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia
- título dividido entre o Glacis United e o Lincoln (RSSSF: "Glacis United FC and Lincoln FC (shared)")

### 1985/86

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1986/87

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1987/88

- a página da RSSSF (gib88.html) só tem o campeão e o rebaixado ("Relegated: St Joseph's FC [promoted again 1988/89 after winning Second Division]"), sem a tabela

### 1988/89

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1989/90

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1990/91

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1991/92

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1992/93

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1993/94

- tabela final da RSSSF (2 pontos por vitória; uma fonte só, sem outra para conferir): as contas não fecham — a soma dos gols pró (179) não é a dos gols contra (178)
- a RSSSF (gib94.html) anota "[1 more goal scored than conceded]": os gols da tabela não fecham
- rebaixados (não estão em 1994/95): Sheffield

### 1994/95

- tabela final da RSSSF (2 pontos por vitória; uma fonte só, sem outra para conferir): as contas fecham (jogos, pontos, gols e vitórias x derrotas)
- a RSSSF (gib95.html) dá a tabela como J-Pts (GP-GC) V E D e anota "Promotion / Relegation unknown"
- rebaixados: a temporada seguinte só tem o campeão; a RSSSF não dá nenhum

### 1995/96

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1996/97

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1997/98

- só o campeão (lista de campeões da RSSSF, gibchamp.html): a RSSSF não tem a tabela nem os jogos, a Wikipédia não tem artigo da temporada e o ogol não tem a edição ou a tem vazia

### 1998/99

- tabela final da RSSSF (3 pontos por vitória; uma fonte só, sem outra para conferir): as contas não fecham — Lincoln Red Imps: 13 jogos e 7-2-3; a soma dos gols pró (187) não é a dos gols contra (184); a soma das vitórias (31) não é a das derrotas (30)
- tabela parcial da RSSSF (gib99.html, "Table:", atualizada em 25/02/2000): de 10 a 13 jogos por clube, não a final; o campeão é o da lista de campeões (Manchester United)
- rebaixados (não estão em 1999/00): Combined Services, St Theresa's

### 1999/00

- o Lions (o Lions Gibraltar de hoje) tem a marca "Relegated" na tabela da RSSSF, mas a mesma página anota "NB: relegation of Lions not carried out", e ele jogou 2000/01: não caiu
- RSSSF rodada a rodada: 60 jogos (10 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)
- tabela da RSSSF x jogos — Gibraltar United tabela [20, 6, 6, 8, 46, 43, 24] jogos [20, 6, 6, 8, 46, 44, 24]
- tabela da RSSSF x jogos — Lions Gibraltar tabela [20, 0, 1, 19, 17, 91, 1] jogos [20, 0, 1, 19, 18, 91, 1]
- os jogos das rodadas da RSSSF não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- rebaixados (—) diferentes da marca da RSSSF (Lions Gibraltar)

### 2000/01

- RSSSF rodada a rodada: 84 jogos (83 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)

### 2001/02

- RSSSF rodada a rodada: 84 jogos (34 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)
- rodadas: a página dá duas vezes "Round 17" e numera as seguintes de 18 a 20 (são 21 rodadas, 3 turnos de 7): a rodada é a ordem do cabeçalho na página

### 2002/03

- RSSSF rodada a rodada: 45 jogos (42 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)

### 2003/04

- RSSSF rodada a rodada: 45 jogos (45 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)

### 2004/05

- RSSSF rodada a rodada: 45 jogos (45 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)

### 2005/06

- RSSSF rodada a rodada: 40 jogos (38 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)

### 2006/07

- RSSSF rodada a rodada: 40 jogos (40 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)

### 2007/08

- RSSSF rodada a rodada: 40 jogos (40 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)

### 2008/09

- RSSSF rodada a rodada: 42 jogos (42 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)
- Shamrock 101 não está na temporada seguinte, mas não caiu: não está em 2009/10 por ter desistido ou sido excluído antes da temporada (RSSSF, gib2010.html: "Shamrock 101 apparently withdrew or excluded"); desistência e exclusão não são queda em campo (D-18)

### 2009/10

- RSSSF rodada a rodada: 63 jogos (62 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)

### 2010/11

- RSSSF rodada a rodada: 60 jogos (60 com a data do dia; os outros só com a rodada, quando a RSSSF dá mais de um dia para ela)
- Gibraltar United não está na temporada seguinte, mas não caiu: juntou-se ao Lions FC em 2011, e o time jogou 2011/12 como Lions Gibraltar (artigos Lions Gibraltar F.C. e Gibraltar United F.C. da Wikipédia; RSSSF, gib2012.html: "Lions Gibraltar are presumably a merger of Gibraltar United and Lions FC"); fusão não é queda em campo (D-18)

### 2011/12

- RSSSF rodada a rodada: 60 de 60 jogos da matriz com a rodada (60 com a data)

### 2012/13

- Lynx x St Joseph's (rodada 9): fica 2-5 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-5
- RSSSF rodada a rodada: 45 de 45 jogos da matriz com a rodada (45 com a data)
- tabela da Wikipédia x jogos — Lynx tabela [15, 4, 2, 9, 18, 42, 14] jogos [15, 4, 2, 9, 17, 42, 14] (a tabela da RSSSF fecha com os jogos)

### 2013/14

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Europa x Gibraltar Phoenix, ogol 2013-10-28, RSSSF 2013-10-26)
- placar diferente na matriz da Wikipédia — Manchester 62 x Gibraltar Phoenix: ogol 5-0; Wikipédia 4-0
- RSSSF com o mando ao contrário do ogol (o mesmo placar visto de cada clube) em 1 jogos: Manchester 62 1-1 Lynx
- tabela da Wikipédia x jogos — St Joseph's tabela [14, 4, 1, 9, 20, 29, 13] jogos [14, 4, 1, 9, 23, 30, 13] (a tabela da RSSSF fecha com os jogos)

### 2014/15

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Glacis United x Manchester 62, ogol 2015-02-23, RSSSF 2015-03-14)
- RSSSF com o mando ao contrário do ogol (o mesmo placar visto de cada clube) em 1 jogos: Britannia 0-4 St Joseph's

### 2015/16

- 5 jogos do ogol com a hora antes das 8 da manhã na hora local (um erro do ogol): ficam sem hora
- Manchester 62 x St Joseph's (2016-03-11): fica 3-0, decidido fora de campo (RSSSF: "awarded 3-0, originally 1-2"); o ogol dá 1-2
- Lincoln Red Imps x Manchester 62 (2016-01-29): fica 4-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 4-1
- Lynx x Europa (2016-04-02): fica 0-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- Manchester 62 x Lions Gibraltar (2016-04-09): fica 2-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- Angels x Gibraltar United (2016-05-09): fica 1-7 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Gibraltar United x Lynx: ogol 1-3; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Lynx x Manchester 62: ogol 2-2, 3-0; Wikipédia 2-2, 2-0

### 2016/17

- sem ocorrências

### 2017/18

- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Europa x Gibraltar Phoenix, ogol 2018-03-03, RSSSF 2018-03-06)
- 7 jogos com a ficha do ogol cujos gols não batem com o placar do pacote: ficam sem os autores
- 6 jogos com gols e a ficha do ogol sem os autores

### 2018/19

- Boca Gibraltar x Lynx (2019-01-20): fica 0-3, decidido fora de campo (RSSSF: "awarded 0-3, Boca forfeited"); o ogol não dá o placar ("DA")
- Europa x Boca Gibraltar (2018-12-01): DA no ogol; fica 3-0 pela matriz da Wikipédia
- 6 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Mons Calpe x Lions Gibraltar, ogol 2018-10-21, RSSSF 2018-10-22)
- Gibraltar Phoenix não está na temporada seguinte, mas não caiu: desistiu em 09/08/2019, antes de 2019/20 (RSSSF, gib2020.html: "Gibraltar Phoenix FC withdrew on Aug 9"); 2019/20 juntou as duas divisões, sem rebaixamento em 2018/19; desistência não é queda em campo (D-18)
- Gibraltar United não está na temporada seguinte, mas não caiu: excluído em 12/08/2019, antes de 2019/20, por não pagar dívidas (RSSSF, gib2020.html: "Gibraltar United FC were excluded for failure to repay debts on Aug 12"); exclusão não é queda em campo (D-18)
- 4 jogos com a ficha do ogol cujos gols não batem com o placar do pacote: ficam sem os autores
- 6 jogos com gols e a ficha do ogol sem os autores

### 2020/21

- Glacis United x Lynx (2020-11-01): fica 0-3, decidido fora de campo (RSSSF: "awarded 0-3, originally 1-1"); o ogol não dá o placar ("DA")
- Boca Gibraltar x Mons Calpe (2020-12-05, rodada 7): "ANU" no ogol, "n/p" na RSSSF (initially awarded 0-3; annulled): não jogado, fora do pacote
- Boca Gibraltar x Europa (2020-12-09, rodada 4): "ANU" no ogol, sem o jogo na RSSSF: não jogado, fora do pacote
- Lions Gibraltar x Boca Gibraltar (2020-12-13, rodada 8): "ANU" no ogol, sem o jogo na RSSSF: não jogado, fora do pacote
- Boca Gibraltar x Lynx (2020-12-21, rodada 9): "ANU" no ogol, sem o jogo na RSSSF: não jogado, fora do pacote
- 5 jogos do Boca Gibraltar anulados (n/p, sem placar; o de campo na observação): o Boca Juniors (F.C. Boca Gibraltar) não compareceu em 05/12/2020 (Mons Calpe) e em 09/12/2020 (Europa), perdeu a licença e foi excluído da liga, com todos os resultados anulados (RSSSF, gib2021.html: "all their results were annulled"; Wikipédia, 2020–21 Gibraltar National League)
- Glacis United x Europa Point (2020-11-21): DA no ogol; fica 3-0 pela matriz da Wikipédia
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: St Joseph's x Lions Gibraltar, ogol 2020-10-30, RSSSF 2020-10-31)
- placar diferente na matriz da Wikipédia — Europa x Lions Gibraltar: ogol 4-0; Wikipédia 3-0
- 7 jogos com a ficha do ogol cujos gols não batem com o placar do pacote: ficam sem os autores
- 6 jogos com gols e a ficha do ogol sem os autores

### 2021/22

- Lions Gibraltar x College 1975 (2021-12-04): fica 0-3, decidido fora de campo (RSSSF: "awarded 0-3; originally 1-0"); o ogol não dá o placar ("DA")
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Magpies x Mons Calpe, ogol 2022-04-12, RSSSF 2022-04-01)
- 6 jogos com a ficha do ogol cujos gols não batem com o placar do pacote: ficam sem os autores
- 3 jogos com gols e a ficha do ogol sem os autores

### 2022/23

- a matriz da Wikipédia dá Glacis United 3-0 Mons Calpe e Mons Calpe 0-3 Lynx, e a tabela dela conta esses placares nas linhas do Glacis e do Lynx, mas não na do Mons Calpe (os gols da tabela não fecham); o ogol e a RSSSF (jogos e tabela) dão 1-0 e 1-2, e ficam os do ogol
- St Joseph's x Mons Calpe (2022-12-16): fica 3-0 (terminou 2-2 e o resultado foi dado como 3-0 ao St Joseph's (Wikipédia, 2022–23 Gibraltar Football League: "The match between St Joseph's and Mons Calpe on 16 December 2022 originally finished 2–2, but was later awarded as a 3–0 win to St Joseph's"; o ogol dá "DA", sem placar; a RSSSF dá o 2-2 e a tabela dela conta o 2-2))
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Lincoln Red Imps x Europa, ogol 2023-04-22, RSSSF 2023-04-21)
- placar diferente na matriz da Wikipédia — Glacis United x Mons Calpe: ogol 1-0; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Mons Calpe x Lynx: ogol 1-2; Wikipédia 0-3
- RSSSF — St Joseph's x Mons Calpe: ogol 3-0, RSSSF 2-2
- tabela da Wikipédia x jogos — Lynx tabela [10, 6, 1, 3, 19, 9, 19] jogos [10, 6, 1, 3, 18, 10, 19] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Glacis United tabela [10, 4, 0, 6, 14, 20, 12] jogos [10, 4, 0, 6, 12, 20, 12] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — St Joseph's tabela [10, 5, 2, 3, 25, 12, 17] jogos [10, 6, 1, 3, 26, 10, 19] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Mons Calpe tabela [10, 3, 2, 5, 9, 13, 11] jogos [10, 3, 1, 6, 7, 14, 10] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — St Joseph's tabela [20, 9, 3, 8, 35, 27, 30] jogos [20, 10, 2, 8, 36, 25, 32] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Mons Calpe tabela [18, 9, 2, 7, 28, 25, 29] jogos [18, 9, 1, 8, 26, 26, 28] (a tabela da Wikipédia fecha com os jogos)
- 7 jogos com a ficha do ogol cujos gols não batem com o placar do pacote: ficam sem os autores
- 2 jogos com gols e a ficha do ogol sem os autores

### 2023/24

- 8 jogos com a ficha do ogol cujos gols não batem com o placar do pacote: ficam sem os autores
- 5 jogos com gols e a ficha do ogol sem os autores

### 2024/25

- 7 jogos com a ficha do ogol cujos gols não batem com o placar do pacote: ficam sem os autores
- 5 jogos com gols e a ficha do ogol sem os autores

### 2025/26

- Mons Calpe x Magpies (2025-08-31): fica 3-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- Magpies x Europa (2025-09-12): fica 0-3 pela matriz da Wikipédia; o ogol dá 1-2, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Lynx x College 1975: ogol 0-0; Wikipédia 0-1
- tabela da Wikipédia x jogos — Magpies tabela [22, 8, 2, 12, 22, 37, 26] jogos [22, 8, 3, 11, 24, 36, 27]
- tabela da Wikipédia x jogos — Manchester 62 tabela [22, 6, 1, 15, 29, 77, 7] jogos [22, 5, 2, 15, 28, 79, 5]
- tabela da RSSSF x jogos — Magpies tabela [22, 8, 2, 12, 22, 37, 26] jogos [22, 8, 3, 11, 24, 36, 27]
- tabela da RSSSF x jogos — Manchester 62 tabela [22, 6, 1, 15, 29, 77, 7] jogos [22, 5, 2, 15, 28, 79, 5]
- Manchester 62 não está na temporada seguinte, mas não caiu: o clube foi dissolvido em 2026 (artigo Manchester 62 F.C. da Wikipédia, "dissolved = 2026", consulta de 23/12/2026) e não está em 2026/27 no ogol; dissolução não é queda em campo (D-18)
- 8 jogos com a ficha do ogol cujos gols não batem com o placar do pacote: ficam sem os autores
- 6 jogos com gols e a ficha do ogol sem os autores

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_gib.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/gib-1/wikipedia/_redirecionamentos.json`). País GIB.
- Juntos pelo artigo: o Lincoln, o Newcastle FC (2002/03 a 2006/07, "a temporary name for Lincoln FC" na RSSSF) e o Lincoln Red Imps; o Manchester United FC e o Manchester 62; o Europa antigo, o College Cosmos, o College Europa e o Europa de hoje (artigo único do Europa F.C., "founded in 1925"; o artigo do College 1975 F.C. conta outra história, e o College 1975 é outro clube); o Lions FC e o Lions Gibraltar (o Gibraltar United é outro artigo, que se juntou ao Lions em 2011 e voltou sozinho em 2014); o Britannia FC e o F.C. Britannia XI; o Bruno's Magpies e o F.C. Magpies; o Boca Juniors de 2020/21 e o F.C. Boca Gibraltar; o Pegasus FC e o Europa Pegasus F.C. ("Pegasus F.C. (Gibraltar)" redireciona para ele); o Chief Construction (1934/35) e o Chief Constructor (1935/36), que a RSSSF conta como um clube só ("2 Chief Construction FC").
- Sem artigo em inglês (chave pelo nome da RSSSF): South United, Royal Sovereign, Commander of the Yard, Chief Construction, Fortress Royal Engineers (time militar, campeão de 1945/46), St Theresa's, Sheffield, Combined Services, Rock Wolves, Shamrock 101, PwC Laguna e SJ Athletic Corinthians.
- Nomes que já existem noutro país: o Europa fica "Europa (Gibraltar)" (o CE Europa do esp-1) e o Sheffield fica "Sheffield (Gibraltar)"; o Gibraltar F.C. fica "Gibraltar FC" (sem a sigla, seria o nome do país). Os outros nomes que podiam colidir já são os dos artigos (Manchester 62, Lincoln Red Imps, Boca Gibraltar, Lions Gibraltar, Glacis United).
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF ("Gib Utd", "Gibraltar U.", "Man Eurobet", "Newcastle U.", "St. Theresia") entre os clubes da temporada (`nome_rs_curto`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **1907/08 a 1997/98:** só o campeão em 81 edições (nenhuma fonte acessível tem a tabela ou os jogos; o vice também falta); 1952/53 tem só os 2 primeiros jogos.
- **1950/51, 1951/52, 1993/94, 1994/95 e 1998/99:** só a tabela da RSSSF, sem outra fonte para conferir (a de 1998/99 é parcial, de 10 a 13 jogos por clube); os gols de 1993/94 não fecham, como a própria RSSSF anota.
- **Datas:** 1999/00 quase sem datas (a RSSSF só dá a rodada, salvo 10 jogos); de 2000/01 a 2012/13, a data do dia ou da rodada na RSSSF (as rodadas de mais de um dia ficam sem a data); hora só desde 2013/14 (ogol).
- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** 49 jogos com só o intervalo de datas na RSSSF (as rodadas de 2001/02, como "Round 1 [Oct 6-9]" e "[Nov 3-6]"; os outros intervalos das páginas, em gib2011.html e gib2016.html, são da copa): 49 sem data, com "data entre ... (a página dá só o intervalo)" na observação, e 0 com a data exata de outra fonte (0 fora do intervalo); o ogol só tem a liga desde 2013/14.
- **Autores dos gols e cartões:** só os das fichas do ogol desde 2017/18 (as de 2013/14 a 2016/17 vêm sem os autores; a RSSSF não os traz na liga; a ESPN e o football-data não têm a liga); sem cartões.
- **Artilheiros:** só os da Wikipédia, desde 2011/12 (a ficha do artigo ou a tabela "Top goalscorers").
