# Campeonato Arubano (liga da A.V.B., 1ª divisão de Aruba) — coleta de dados

Gerado por `python coleta/aru-1/importar.py`. Pacote em `data/coleta/aru-1/pacote/`.

**Edições:** 89, uma por título da A.V.B., como a lista de campeões da RSSSF (`arubachamp.html`, 87 títulos de 1930/31 a 2025/26, com o vice; 1944 com o campeão desconhecido, Aruba Juniors ou Hollandia), e 1933/34 e 2019/20, abandonados sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): as três eras da lista (o Escudo Rodger, 1930/31 a 1959; a era das Antilhas, 1960 a 1985, com a liga de Aruba nas páginas das Antilhas Holandesas, `nedantAA.html`; e o campeonato depois do status aparte, 1986 a 2025/26). Ficam de fora a LIPROF de 1990 (a liga dissidente, em itálico na lista), o Torneo AVB 2021 (não oficial), o futebol da refinaria de Lago (`aruba4856lago.html`), a Kopa Antiano, as copas, as divisões de baixo, a repescagem contra os clubes da 2ª divisão (Silver League, Promotion/Relegation) e a 2026/27, em andamento.

**Edições sem jogos (45) e com parte dos jogos (18):** 23 anos só com o campeão (e o vice, quando a lista dá; 1930/31 e 1989 têm página, mas sem resultados) e 1944, com o campeão desconhecido; 21 só com a tabela final (1942, 1949, 1951, 1953/54, 1955/56, 1956, 1958, 1959 a 1970/71, 1973, 1974 e 1976); 1933/34, 1975, 1977, 1978, 1981, 1983, 1984, 1990, 1991, 1993, 1994, 1998 a 2002, 2004/05 e 2011/12 com parte dos jogos. As 26 edições com todos os jogos fecham com as tabelas da página.

**Fonte:** RSSSF (`data/coleta/aru-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/aru-1/clubes_aru.py` (Racing Club Aruba = R.C.A. = RCA Solito; Deportivo Nacional = Nacional; Juventud Tanki Leendert = JTL; Independiente Caravel e o Independiente Porto Caravel, da fusão de 2018/19, separados...).

**Pontos:** 2 por vitória até 1994, 3 de 1998 em diante (pelas tabelas da página).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1930/31 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Lago FC | lista de campeões da RSSSF (arubachamp.html) |
| 1933/34 | 9 | 23 (23) | 61 | 0 | 0 / 0 | None | RSSSF (aruba34) |
| 1934/35 | 6 | 19 (19) | 48 | 0 | 1 / 0 | Hollandia (Aruba) | RSSSF (aruba35 + jogos da fase final) |
| 1938 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1939 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1940 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1941 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1942 | 5 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | RSSSF (aruba42) |
| 1943 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Hollandia (Aruba) | lista de campeões da RSSSF (arubachamp.html) |
| 1944 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1945 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1946 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1947 | 8 | 23 (23) | 70 | 0 | 1 / 0 | Racing Club Aruba | RSSSF (aruba47) |
| 1948 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1949 | 7 | 0 (0) | 0 | 0 | 0 / 0 | Aruba Juniors | RSSSF (aruba49) |
| 1950 | 6 | 16 (16) | 30 | 0 | 1 / 0 | Racing Club Aruba | RSSSF (aruba50) |
| 1951 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | RSSSF (aruba51) |
| 1952/53 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1953/54 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Aruba Juniors | RSSSF (aruba53) |
| 1954 | 5 | 20 (20) | 60 | 0 | 1 / 0 | Racing Club Aruba | RSSSF (aruba54) |
| 1955/56 | 5 | 0 (0) | 0 | 0 | 0 / 0 | Aruba Juniors | RSSSF (aruba55) |
| 1956 | 7 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | RSSSF (aruba56) |
| 1957 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1958 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Aruba Juniors | RSSSF (aruba58) |
| 1959 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | RSSSF (nedant60) |
| 1960 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | RSSSF (nedant61) |
| 1961 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | RSSSF (nedant62) |
| 1962/63 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | RSSSF (nedant63) |
| 1963/64 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | RSSSF (nedant64) |
| 1964/65 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | RSSSF (aruba64) |
| 1965/66 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | RSSSF (nedant66) |
| 1966/67 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | RSSSF (nedant67) |
| 1967/68 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | RSSSF (aruba67) |
| 1968/69 | 8 | 56 (56) | 271 | 0 | 1 / 0 | Estrella (Aruba) | RSSSF (aruba68) |
| 1969/70 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | RSSSF (nedant70) |
| 1970/71 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | RSSSF (nedant70) |
| 1971/72 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | lista de campeões da RSSSF (arubachamp.html) |
| 1973 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Estrella (Aruba) | RSSSF (nedant73, tabela parcial) |
| 1974 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | RSSSF (nedant75, tabela parcial) |
| 1975 | 8 | 7 (7) | 7 | 0 | 0 / 0 | Bubali | RSSSF (nedant75) |
| 1976 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | RSSSF (nedant76) |
| 1977 | 8 | 14 (14) | 35 | 0 | 0 / 0 | Estrella (Aruba) | RSSSF (nedant77) |
| 1978 | 2 | 2 (2) | 5 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1979 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1980 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | lista de campeões da RSSSF (arubachamp.html) |
| 1981 | 8 | 12 (12) | 27 | 0 | 0 / 0 | Dakota | RSSSF (aruba81) |
| 1982 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | lista de campeões da RSSSF (arubachamp.html) |
| 1983 | 6 | 4 (4) | 7 | 0 | 0 / 0 | Dakota | RSSSF (nedant83) |
| 1984 | 4 | 13 (13) | 28 | 0 | 0 / 0 | San Luis Deportivo | RSSSF (nedant84) |
| 1985 | 6 | 55 (55) | 132 | 0 | 2 / 0 | Estrella (Aruba) | RSSSF (aruba85 + jogos da fase final) |
| 1986 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1987 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club Aruba | lista de campeões da RSSSF (arubachamp.html) |
| 1988 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estrella (Aruba) | lista de campeões da RSSSF (arubachamp.html) |
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estrella (Aruba) | lista de campeões da RSSSF (arubachamp.html) |
| 1990 | 6 | 21 (21) | 63 | 0 | 0 / 0 | Estrella (Aruba) | RSSSF (aruba90, tabela parcial) |
| 1991 | 11 | 32 (32) | 112 | 0 | 0 / 0 | Racing Club Aruba | RSSSF (aruba91) |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estrella (Aruba) | lista de campeões da RSSSF (arubachamp.html) |
| 1993 | 8 | 3 (3) | 11 | 0 | 0 / 0 | Riverplate (Aruba) | RSSSF (aruba93) |
| 1994 | 8 | 2 (2) | 7 | 0 | 0 / 0 | Racing Club Aruba | RSSSF (aruba94) |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Dakota | lista de campeões da RSSSF (arubachamp.html) |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estrella (Aruba) | lista de campeões da RSSSF (arubachamp.html) |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Riverplate (Aruba) | lista de campeões da RSSSF (arubachamp.html) |
| 1998 | 4 | 13 (13) | 21 | 0 | 0 / 0 | Estrella (Aruba) | RSSSF (aruba98) |
| 1999 | 8 | 28 (28) | 97 | 0 | 0 / 0 | Estrella (Aruba) | RSSSF (aruba99) |
| 2000 | 8 | 27 (27) | 90 | 11 | 0 / 0 | Deportivo Nacional (Aruba) | RSSSF (aruba00) |
| 2001 | 8 | 49 (49) | 149 | 0 | 0 / 0 | Deportivo Nacional (Aruba) | RSSSF (aruba01) |
| 2002 | 10 | 45 (45) | 157 | 0 | 0 / 0 | Racing Club Aruba | RSSSF (aruba02) |
| 2003/04 | 10 | 107 (107) | 386 | 0 | 2 / 0 | Deportivo Nacional (Aruba) | RSSSF (aruba03 + jogos da fase final) |
| 2004/05 | 10 | 47 (47) | 156 | 0 | 0 / 0 | Britannia | RSSSF (aruba05) |
| 2005/06 | 10 | 105 (105) | 305 | 0 | 2 / 0 | Estrella (Aruba) | RSSSF (aruba06 + jogos da fase final) |
| 2006/07 | 10 | 105 (105) | 419 | 6 | 2 / 0 | Deportivo Nacional (Aruba) | RSSSF (aruba07 + jogos da fase final) |
| 2007/08 | 10 | 104 (104) | 359 | 224 | 2 / 0 | Racing Club Aruba | RSSSF (aruba08 + jogos da fase final) |
| 2008/09 | 10 | 105 (105) | 349 | 236 | 2 / 0 | Britannia | RSSSF (aruba09 + jogos da fase final) |
| 2009/10 | 10 | 105 (105) | 304 | 130 | 2 / 0 | Britannia | RSSSF (aruba2010 + jogos da fase final) |
| 2010/11 | 10 | 105 (104) | 343 | 3 | 2 / 0 | Racing Club Aruba | RSSSF (aruba2011 + jogos da fase final) |
| 2011/12 | 10 | 2 (2) | 8 | 0 | 0 / 0 | Racing Club Aruba | RSSSF (aruba2012) |
| 2012/13 | 10 | 110 (110) | 335 | 0 | 3 / 0 | La Fama | RSSSF (aruba2013 + jogos da fase final) |
| 2013/14 | 10 | 105 (105) | 388 | 3 | 2 / 0 | Britannia | RSSSF (aruba2014 + jogos da fase final) |
| 2014/15 | 10 | 104 (104) | 406 | 0 | 2 / 0 | Racing Club Aruba | RSSSF (aruba2015 + jogos da fase final) |
| 2015/16 | 10 | 104 (104) | 379 | 2 | 2 / 0 | Racing Club Aruba | RSSSF (aruba2016 + jogos da fase final) |
| 2016/17 | 10 | 96 (96) | 321 | 0 | 2 / 0 | Deportivo Nacional (Aruba) | RSSSF (aruba2017 + jogos da fase final) |
| 2017/18 | 10 | 104 (104) | 378 | 0 | 2 / 0 | Dakota | RSSSF (aruba2018 + jogos da fase final) |
| 2018/19 | 10 | 105 (105) | 376 | 0 | 2 / 0 | Racing Club Aruba | RSSSF (aruba2019 + jogos da fase final) |
| 2019/20 | 10 | 55 (55) | 230 | 0 | 0 / 0 | None | RSSSF (aruba2020) |
| 2021/22 | 10 | 104 (104) | 493 | 10 | 2 / 0 | Dakota | RSSSF (aruba2022 + jogos da fase final) |
| 2022/23 | 10 | 83 (82) | 321 | 174 | 3 / 0 | Racing Club Aruba | RSSSF (aruba2023 + jogos da fase final) |
| 2023/24 | 10 | 82 (82) | 290 | 2 | 3 / 0 | Britannia | RSSSF (aruba2024 + jogos da fase final) |
| 2024/25 | 10 | 82 (82) | 333 | 0 | 3 / 0 | Britannia | RSSSF (aruba2025 + jogos da fase final) |
| 2025/26 | 10 | 82 (82) | 348 | 0 | 3 / 0 | Britannia | RSSSF (aruba2026 + jogos da fase final) |

## Conferência e correções, edição a edição

### 1930/31

- a 1ª edição do Escudo Rodger, antes da fundação da A.V.B. (1932); a página tem só os participantes (Lago FC, campeão, Hollandia, Vitesse, Pan Am SA, Eagle FC e Nederlandse Mariniers)
- só o campeão (lista da RSSSF): a página da temporada (aruba31) tem só os participantes

### 1933/34

- campeonato abandonado ("competition apparently abandoned as a new competition started on Jun 17"), sem campeão; a página tem 23 jogos e duas tabelas (9 de abril e 21 de maio de 1934): a classificação é a de 21 de maio, que tem mais jogos do que a página

### 1934/35

- o Republiek e o Velocitas desistiram e os resultados deles foram anulados; o Trappers e o Valeria desistiram no 2º turno e os jogos que faltavam foram dados por 0-5 ao Aruba Juniors e ao Hollandia
- o título foi decidido numa melhor de três entre os dois primeiros ("Championship Playoff": Hollandia 1-0 e 1-0; o 1º depois de protesto, "originally 1-1"; o 3º jogo não foi preciso)
- a nota [*1] da lista: um jornal de Curaçao de 1944 diz que o Eagle ganhou o escudo em 1934, mas o clube não aparece nos jornais de Aruba de 1934; fica o Hollandia, como a lista
- tabela aruba35:34 fora da conferência: tabela de 3 de setembro de 1934 ("Table (Sep 3)"), no meio do campeonato, com o Republiek e o Velocitas, que desistiram depois
- anulado — Republiek (Aruba) 1-4 Valeria (1934-06-17): annulled
- anulado — Hollandia (Aruba) 1-0 Velocitas (Aruba) (1934-06-24): annulled
- anulado — Trappers (Aruba) 0-0 Republiek (Aruba) (1934-07-08): annulled
- anulado — Republiek (Aruba) 0-5 Aruba Juniors (1934-09-02): annulled
- decidido fora de campo — Trappers (Aruba) Valeria (1934-09-16): apparently awarded 5-0; originally reported 0-1
- decidido fora de campo — Trappers (Aruba) Aruba Juniors (1934-09-23): apparently awarded 0-5; originally reported 0-4
- decidido fora de campo — Hollandia (Aruba) Valeria (1934-09-30): awarded 5-0; presumably not played
- decidido fora de campo — Valeria Aruba Juniors (s/d): awarded 0-5; presumably not played
- decidido fora de campo — Trappers (Aruba) Hollandia (Aruba) (s/d): awarded 0-5; presumably not played
- não jogado — Aruba Juniors Hollandia (Aruba) (s/d)

### 1938

- só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1939

- só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1940

- só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1941

- só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1942

- a página tem só uma tabela de 5 de agosto de 1942, sem os gols, ordenada pela média de pontos por jogo ("points/match ratio"), e os três jogos que faltavam; o La Fama desistiu (fora); a nota da página: "R.C.A. won championship"; a A.S.U. 1942, na mesma página, é outra federação e fica de fora
- só a tabela: a página da RSSSF não tem os jogos

### 1943

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1944

- campeão desconhecido: a lista diz que foi o Aruba Juniors ou o Hollandia (nota [*2]); a edição fica sem campeão, sem vice e sem classificação
- só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1945

- só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1946

- só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1947

- o Jong Holland desistiu depois de dois jogos, anulados; o Trappers não apareceu ("dns") em três jogos, dados ao adversário sem gols ("awarded 0-0 win"), como a tabela conta
- Aruba Juniors 2-2 R.C.A. foi abandonado faltando 10 minutos, e o placar valeu ("result stood")
- corrigido — Racing Club Aruba x Trappers (Aruba) (1947-09-28): W.O. para o R.C.A. ("awarded 0-0 win to R.C.A.; Trappers dns")
- anulado — Arsenal (Aruba) 7-1 Jong Holland (Aruba) (1947-04-13): annulled
- anulado — Jong Holland (Aruba) 0-3 Trappers (Aruba) (s/d): annulled; data entre 04/05/1947 e 11/05/1947 (a página dá só o intervalo)
- W.O./pontos para o mandante — Aruba Juniors 0-0 Trappers (Aruba) (1947-09-07): awarded 0-0 win to Aruba Jrs.; Trappers dns
- W.O./pontos para o mandante — Racing Club Aruba Trappers (Aruba) (1947-09-28): awarded 0-0 win to R.C.A.; Trappers dns
- W.O./pontos para o mandante — Arsenal (Aruba) 0-0 Trappers (Aruba) (1947-10-12): awarded 0-0 win to Arsenal; Trappers dns
- W.O./pontos para o visitante — San Nicolas Juniors 0-0 Volharding (Aruba) (1947-10-19): awarded 0-0 win to Volharding; San Nicolaas dns

### 1948

- só o campeão (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1949

- só a tabela; o La Fama iria à repescagem com o Ajax, que não foi jogada (o A-Klasse foi reduzido a seis clubes): o La Fama, abaixo da linha de corte e fora de 1950, fica como rebaixado (a regra da linha de corte, revisão de 24/12)
- só a tabela: a página da RSSSF não tem os jogos

### 1950

- o Aruba Juniors foi expulso em 17 de outubro (jogadores do San Nicolas Juniors) e o Arsenal desistiu: os resultados dos dois foram anulados; o San Nicolas Juniors desistiu sem jogar; a classificação são os três que ficaram, e o Aruba Juniors fica de fora
- corrigido — Hollandia (Aruba) x Aruba Juniors (1950-10-15): "under protest Hollandia; not homologated": o Aruba Juniors foi expulso dois dias depois e os resultados dele foram anulados
- não jogado — San Nicolas Juniors Aruba Juniors (1950-03-26): San Nicolas Juniors dns
- anulado — Arsenal (Aruba) 0-3 Hollandia (Aruba) (1950-04-02): annulled
- não jogado — Racing Club Aruba San Nicolas Juniors (1950-04-09)
- anulado — Volharding (Aruba) 0-4 Aruba Juniors (1950-04-16): annulled
- anulado — Arsenal (Aruba) 1-9 Racing Club Aruba (1950-05-07): annulled
- anulado — Aruba Juniors 2-2 Racing Club Aruba (1950-06-11): annulled
- anulado — Aruba Juniors 2-1 Hollandia (Aruba) (1950-07-09): annulled
- anulado — Aruba Juniors 3-1 Volharding (Aruba) (1950-07-16): annulled
- anulado — Hollandia (Aruba) 1-3 Aruba Juniors (1950-10-15): under protest Hollandia; not homologated
- não jogado — Aruba Juniors Racing Club Aruba (1950-10-29)

### 1951

- tabela sem os gols; o Hollandia e o Volharding perderam todos os pontos por abandonar jogos; o San Nicolas Juniors desistiu ou foi excluído (fica fora)
- só a tabela: a página da RSSSF não tem os jogos

### 1952/53

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1953/54

- o A-Klasse ainda era a 1ª divisão; os cinco primeiros foram para a nova Hoofdklasse de 1954
- só a tabela: a página da RSSSF não tem os jogos

### 1954

- o Aruba Juniors desistiu em 18 de agosto e todos os jogos dele foram anulados (fica fora da classificação)
- Trappers e Atomic, empatados em 2º, jogaram um desempate ("Second Place Playoff": Trappers 4-1); o vice da lista é o Trappers
- corrigido — Aruba Juniors x Racing Club Aruba (1954-06-19): o Aruba Juniors desistiu e os jogos dele foram anulados ("result annulled")
- corrigido — Racing Club Aruba x Lasalle (Aruba) (1954-09-11): o 2º tempo foi jogado de novo ("2nd half replayed after protest Lasalle"): vale o 4-1 do jogo refeito
- anulado — Aruba Juniors 1-1 Racing Club Aruba (1954-06-19): following a protest by Aruba Juniors, the last 12 minutes were to be replayed; this either did not happen or did not change the score; result annulled
- anulado — Lasalle (Aruba) 2-3 Aruba Juniors (1954-07-03): annulled
- anulado — Trappers (Aruba) 0-3 Aruba Juniors (1954-08-07): annulled
- anulado — Aruba Juniors 2-1 Atomic (Aruba) (1954-08-14): annulled
- não jogado — Racing Club Aruba Aruba Juniors (1954-08-21)
- não jogado — Aruba Juniors Trappers (Aruba) (1954-08-28)
- não jogado — Aruba Juniors Lasalle (Aruba) (1954-09-04)

### 1955/56

- só a tabela; o Hollandia desistiu e os resultados dele foram anulados (fica fora)
- só a tabela: a página da RSSSF não tem os jogos

### 1956

- só a tabela; a repescagem do Hollandia com o Jong Aruba, do A-Klasse, fica fora
- só a tabela: a página da RSSSF não tem os jogos

### 1957

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1958

- só a tabela; a repescagem do La Fama com o Jong Aruba, do A-Klasse, fica fora (o La Fama caiu)
- só a tabela: a página da RSSSF não tem os jogos

### 1959

- só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant60); a repescagem do Estrella com o Bubali fica fora
- só a tabela: a página da RSSSF não tem os jogos

### 1960

- só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant61); a tabela da página não fecha ("total goal difference -1")
- só a tabela: a página da RSSSF não tem os jogos

### 1961

- só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant62)
- só a tabela: a página da RSSSF não tem os jogos

### 1962/63

- só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant63); a tabela não fecha ("2 more losses than wins; total goal difference -2")
- só a tabela: a página da RSSSF não tem os jogos

### 1963/64

- só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant64); a tabela não fecha ("total goal difference -4")
- só a tabela: a página da RSSSF não tem os jogos

### 1964/65

- só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (aruba64, que é uma página das Antilhas)
- só a tabela: a página da RSSSF não tem os jogos

### 1965/66

- só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant66); o desempate do 2º lugar ("Playoff for Subkampioenschap": Estrella 2-1 Jong Aruba) fica fora; o vice é o Estrella, como a lista
- só a tabela: a página da RSSSF não tem os jogos

### 1966/67

- só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant67)
- só a tabela: a página da RSSSF não tem os jogos

### 1967/68

- só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (aruba67); a tabela não fecha ("total goal difference -1"); o desempate do rebaixamento (Sport Boys x Tropical) fica fora
- só a tabela: a página da RSSSF não tem os jogos

### 1968/69

- A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (aruba68), com todos os 56 jogos

### 1969/70

- só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant70, seção #aruba)
- só a tabela: a página da RSSSF não tem os jogos

### 1970/71

- só a tabela: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant70, seção #aruba71)
- só a tabela: a página da RSSSF não tem os jogos

### 1971/72

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1973

- só as tabelas: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant73): uma tabela de 27 de setembro ("not all results Oct 1973 known") e o topo da tabela final ("Top Final Table": os cinco primeiros, os dois primeiros sem números); a classificação é o topo da tabela final e, depois, os outros três na ordem da tabela de 27 de setembro
- só a tabela: a página da RSSSF não tem os jogos

### 1974

- só a tabela, só com os pontos (o Dakota e o Sportboys com V-E-D): a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant75, seção #aruba); a repescagem do S.C.A. com o Independiente fica fora
- só a tabela: a página da RSSSF não tem os jogos

### 1975

- A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant75, seção #arubb): a tabela da fase regular, sem os gols, as semifinais e a final; a repescagem (Atlantico x Jong San Nicolas) fica fora
- a semifinal Bubali x R.C.A. teve um 3º jogo (1-1 na prorrogação; "Bubali qualified on better overall record"); "S.C.A. bt Dakota" sem placar
- vitória do mandante sem placar conhecido — S.C.A. Dakota (1975-10-21)

### 1976

- só as tabelas: a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant76); a classificação é a tabela da fase semifinal e, depois, a da fase regular; o desempate com o 7º (S.C.A. x La Fama) e a repescagem do La Fama com o Sportboys ficam fora
- só a tabela: a página da RSSSF não tem os jogos

### 1977

- A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant77); a classificação é a tabela da fase semifinal e, depois, a da fase regular; o título foi decidido na final entre os dois primeiros da fase semifinal (Estrella 0-0 e 2-1 R.C.A.); a repescagem do S.C.A. com o La Fama fica fora

### 1978

- A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant78): só a final (R.C.A. 2-1 e 2-0 Estrella)

### 1979

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1980

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1981

- a página (aruba81, das Antilhas) tem uma tabela da fase regular de 9 de setembro, antes do fim, e todos os jogos da fase final ("Final Round"): a classificação é a tabela da fase final e, depois, a de 9 de setembro; a repescagem dos três últimos com o C.D.R.A. fica fora

### 1982

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1983

- A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant83): a tabela da fase regular, as semifinais e a final; a semifinal R.C.A. x Estrella não tem resultados ("R.C.A. eliminated Estrella; results not known")
- corrigido — Dakota x Racing Club Aruba (1983-10-30): abandonado com 1-1 ("R.C.A. assaulted referee") e dado ao Dakota ("awarded to Dakota"; a lista: "w/o")
- W.O./pontos para o mandante — Dakota Racing Club Aruba (1983-10-30): abandoned at 1-1 as R.C.A. assaulted referee; awarded to Dakota

### 1984

- A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora) (nedant84): só a fase semifinal (a tabela sem os gols da última rodada, "missing goals last round") e a final, em jogo único
- vitória do visitante sem placar conhecido — Estrella (Aruba) Dakota (1984-12-08)
- vitória do mandante sem placar conhecido — San Luis Deportivo Racing Club Aruba (1984-12-09)

### 1985

- a final (Estrella 3-0 e 1-2 Dakota) foi jogada de novo, porque cada um venceu um jogo; o 2º jogo da final de novo foi abandonado e o título dado ao Estrella; a tabela da fase semifinal começa no 2º lugar (o Dakota, 1º da fase regular, já estava na final)
- corrigido — Dakota x Estrella (Aruba) (1985-10-12): abandonado com 1-0 aos 25' (o Dakota saiu de campo) e o título dado ao Estrella ("Estrella were then of course handed the trophy")
- W.O./pontos para o visitante — Dakota Estrella (Aruba) (1985-10-12): abandoned at 1-0 in 25'

### 1986

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1987

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1988

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1989

- só o campeão (lista da RSSSF): a página da temporada (aruba89) não tem resultados; o título foi dado ao Estrella pela A.V.B. em novembro de 1989, sem a fase semifinal (Dakota, La Fama e RCA não jogaram)

### 1990

- Bubali, Dakota, La Fama, R.C.A. e San Luis Deportivo saíram da A.V.B. e jogaram a LIPROF (fora); a classificação é o topo da tabela da fase regular ("Top Final Table"; o Jong San Nicolas com 15 jogos, 23-18 e 17 pontos), com o Jong San Nicolas, vice, em 2º; o 3º jogo da final não foi preciso
- corrigido — Jong San Nicolas x CD Rooi Afo (None): W.O. para o Jong San Nicolas ("Jong San Nicolas w/o C.D.R.A.")
- vitória do visitante sem placar conhecido — Estrella (Aruba) Jong Aruba (s/d)
- abandonado/suspenso, sem valer — Estrella (Aruba) CD Rooi Afo (s/d): abandoned at 2-1 in 72' due to fighting
- W.O./pontos para o mandante — Jong San Nicolas CD Rooi Afo (s/d)

### 1991

- turno único com 11 clubes; a página tem 32 jogos e só o topo da tabela (R.C.A. e Dakota; o Jong Aruba e o Arsenal sem posição): a classificação são os dois primeiros
- corrigido — Dakota x Jong Aruba (1991-09-14): W.O. para o Dakota ("Jong Aruba dns")
- W.O./pontos para o mandante — Dakota Jong Aruba (1991-09-14): Jong Aruba dns
- vitória do mandante sem placar conhecido — La Fama Jong San Nicolas (1991-10-13)

### 1992

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1993

- a classificação é a tabela da fase semifinal ("Play-off Semi Final") e, depois, a da fase regular; a final teve três jogos (2-2, 1-1 e Riverplate 3-2)

### 1994

- a classificação é a tabela da fase semifinal ("Play-off Semi Final") e, depois, a da fase regular

### 1995

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1996

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1997

- só o campeão e o vice (lista da RSSSF, arubachamp.html): a RSSSF não tem os jogos desta temporada

### 1998

- só a fase semifinal ("Partial Results"; a tabela sem os gols) e a final, em jogo único
- vitória do visitante sem placar conhecido — Estrella (Aruba) Dakota (s/d)
- empate sem placar conhecido — Deportivo Nacional (Aruba) Dakota (s/d)
- empate sem placar conhecido — Dakota Racing Club Aruba (s/d)
- empate sem placar conhecido — Deportivo Nacional (Aruba) Racing Club Aruba (s/d)

### 1999

- só os jogos conhecidos; a tabela da fase final tem gols faltando ("missing goals of 1 match")
- vitória do visitante sem placar conhecido — Independiente Caravel Estrella (Aruba) (s/d)
- vitória do mandante sem placar conhecido — Dakota Estrella (Aruba) (s/d)
- vitória do mandante sem placar conhecido — Estrella (Aruba) Racing Club Aruba (s/d)
- vitória do visitante sem placar conhecido — Deportivo Nacional (Aruba) Racing Club Aruba (s/d)

### 2000

- dois jogos da fase semifinal foram dados ao adversário do Estrella por jogador irregular (as notas da página); a final teve três jogos (1-1, 1-1 e Nacional 1-0), em março de 2001: a edição acaba em 2001 (o rótulo "2000" fica, como a lista; ARU1-005)
- corrigido — Estrella (Aruba) x Dakota (2000-10-28): pontos para o Dakota: jogador irregular do Estrella ("Eddy Landbrug (Estrella) ineligible; awarded to Dakota")
- corrigido — Deportivo Nacional (Aruba) x Estrella (Aruba) (2000-10-31): pontos para o Nacional: jogador irregular do Estrella ("awarded to Nacional")
- W.O./pontos para o visitante — Estrella (Aruba) 4-2 Dakota (2000-10-28): NB: Eddy Landbrug (Estrella) ineligible; awarded to Dakota
- W.O./pontos para o mandante — Deportivo Nacional (Aruba) 0-1 Estrella (Aruba) (2000-10-31): NB: Estrella player (Landbrug?) ineligible; awarded to Nacional;

### 2001

- só os jogos conhecidos; a tabela da fase regular é a dos jogos conhecidos ("based on known results"), e a da fase final tem só a ordem: a classificação é essa ordem
- vitória do mandante sem placar conhecido — Estrella (Aruba) Juventud Tanki Leendert (s/d)
- empate sem placar conhecido — Deportivo Nacional (Aruba) Independiente Caravel (s/d): junho de 2001 (a página dá só o mês)
- vitória do visitante sem placar conhecido — Estrella (Aruba) Racing Club Aruba (s/d)
- vitória do mandante sem placar conhecido — Racing Club Aruba Estrella (Aruba) (s/d)

### 2002

- a fase semifinal ("Buelta di 6") e a fase final levam os pontos da fase regular; a classificação é a tabela da fase final, depois a da fase semifinal e, depois, a da fase regular
- a tabela da fase semifinal repete os pontos da fase regular (Estrella 35, Caravel 32, Dakota 22): na classificação o 4º, o 5º e o 6º ficam com os pontos da fase semifinal (11, 10 e 10), sem ajuste, com a nota (ARU1-002)
- vitória do mandante sem placar conhecido — Independiente Caravel Juventud Tanki Leendert (s/d)

### 2003/04

- Caravel x Estrella (0-0) foi dado 0-2 ao Estrella, depois de recursos; o Britannia e o Estrella, empatados em 2º na fase final, jogaram um desempate de três jogos ("'Additional Playoff'") pela vaga na final
- a página põe a data na frente do jogo, com o ano de dois dígitos (às vezes errado, "11-07-06"): fica o dia e o mês, com o ano da temporada
- o Riverplate, 10º abaixo da linha de corte da tabela e fora de 2004/05, fica como rebaixado (ARU1-001); o Sportboys, 9º, joga 2004/05
- decidido fora de campo — Independiente Caravel Estrella (Aruba) (2003-11-18): originally 0-0; then awarded 0-2 as Caravel fielded Jonathan Wernet

### 2004/05

- a página tem só o 1º turno da fase regular (9 rodadas; "Round 10 start Feb 25") e a final (Britannia 2-1 e 1-0 R.C.A.); a página diz que o Nacional foi o 3º e o Dakota o 4º ("Third Place: Nacional"), ao contrário da tabela do 1º turno: fica a ordem da tabela

### 2005/06

- a tabela da fase regular tem os gols em dúvida para o Dakota e o Sportboys ("[31-18?]", "[12-61?]"); a final teve três jogos
- decidido fora de campo — Estudiantes (Aruba) Sportboys (Aruba) (s/d): awarded 0-2

### 2006/07

- o Juventud Tanki Leendert, 10º abaixo da linha de corte da tabela e fora de 2007/08, fica como rebaixado; o Caiquetio caiu na repescagem ("Relegated" na tabela dela)

### 2007/08

- decidido fora de campo — Deportivo Nacional (Aruba) Estudiantes (Aruba) (2008-04-27): awarded 2-0, Estudiantes showed with only 7 players

### 2008/09

- sem ocorrências

### 2009/10

- Bubali 1-2 Sportboys foi abandonado aos 90', mas o placar valeu e o Bubali perdeu 1 ponto
- o Brazil Juniors e o Sportboys caíram na repescagem com a 2ª divisão ("SV Brazil Juniors and SV Sportboys were both relegated from Division di Honor to Division Uno"; ARU1-001)
- corrigido — Bubali x Sportboys (Aruba) (2009-10-18): abandonado aos 90', mas o placar valeu ("result stood")

### 2010/11

- Sporting x Bubali não foi jogado, por não valer mais nada ("not played due to irrelevance")
- não jogado — Sporting (Aruba) Bubali (s/d): not played due to irrelevance

### 2011/12

- a página tem só as tabelas e a final: a classificação é a tabela da fase final e, depois, a da fase regular

### 2012/13

- o Sporting desistiu e os jogos dele foram anulados (fica fora); a fase regular é seguida da Calle 6, da Calle 4 e da final
- anulado — Sporting (Aruba) 0-1 Racing Club Aruba (2012-10-14): annulled
- anulado — Britannia 7-0 Sporting (Aruba) (2012-10-18): annulled
- anulado — Caiquetio 3-1 Sporting (Aruba) (2012-10-27): annulled
- anulado — Sporting (Aruba) 0-7 La Fama (2012-11-02): annulled
- anulado — Sporting (Aruba) 0-8 Dakota (2012-11-11): annulled
- não jogado — Deportivo Nacional (Aruba) Sporting (Aruba) (2012-11-16)
- não jogado — La Fama Britannia (2013-07-06)

### 2013/14

- o Caiquetio jogou a repescagem com a 2ª divisão e não ficou ("SV Bubali and FC San Nicolas qualified for Division di Honor 2014/15"): rebaixado (ARU1-001)
- decidido fora de campo — Caiquetio Independiente Caravel (2013-10-02): awarded 2-0, originally 1-1
- decidido fora de campo — Estrella (Aruba) Deportivo Nacional (Aruba) (2013-11-20): awarded 0-2, originally 4-0
- decidido fora de campo — La Fama Bubali (2014-03-23): awarded 2-0, originally 1-1
- decidido fora de campo — Racing Club Aruba Dakota (2014-04-14): awarded 0-2, originally 6-1

### 2014/15

- decidido fora de campo — Bubali Britannia (2015-05-19): awarded 0-2, originally 1-0

### 2015/16

- decidido fora de campo — Riverplate (Aruba) Bubali (2015-10-24): awarded 2-0, Bubali dns
- decidido fora de campo — Deportivo Nacional (Aruba) Britannia (2016-05-29): awarded 0-2; originally 1-1

### 2016/17

- o Jong Aruba desistiu depois de nove jogos, que foram anulados (fica fora)
- anulado — Britannia 3-1 Jong Aruba (2016-10-08): annulled
- anulado — Jong Aruba 1-1 Bubali (2016-10-16): annulled
- anulado — Riverplate (Aruba) 4-0 Jong Aruba (2016-10-21): annulled
- anulado — Jong Aruba 1-4 Estrella (Aruba) (2016-10-29): annulled
- anulado — La Fama 5-1 Jong Aruba (2016-11-12): annulled
- anulado — Racing Club Aruba 8-0 Jong Aruba (2016-11-18): annulled
- anulado — Jong Aruba 1-6 Deportivo Nacional (Aruba) (2016-11-27): annulled
- anulado — Dakota 12-0 Jong Aruba (2016-12-03): annulled
- anulado — Jong Aruba 0-1 Independiente Caravel (2016-12-09): annulled

### 2017/18

- decidido fora de campo — Dakota Juventud Tanki Leendert (2018-04-21): awarded 2-0, Juventud dns

### 2018/19

- sem ocorrências

### 2019/20

- campeonato abandonado (pandemia de covid-19), sem campeão: a classificação é a tabela da parada ("Table at abandonment", 11 rodadas)

### 2021/22

- sem ocorrências

### 2022/23

- Nacional x Dakota foi abandonado com 1-1 aos 81' (falta de luz) e jogado de novo; depois da fase regular, a Gold League (os seis primeiros), a Calle 4 e a final; a Silver League (os quatro últimos com clubes da Division Uno) é a repescagem e fica fora; o SC United e o Independiente Porto Caravel, abaixo da linha de corte e fora de 2023/24, ficam como rebaixados (Wikipédia en: "relegated: Caravel, United"; ARU1-001)
- abandonado/suspenso, sem valer — Deportivo Nacional (Aruba) Dakota (2022-11-05): abandoned at 1-1 in 81' due to light failure

### 2023/24

- decidido fora de campo — Bubali Atletico Santa Fe (2023-09-22): awarded 2-0; originally 1-2
- decidido fora de campo — La Fama Britannia (2023-11-12): awarded 0-2; originally 1-0

### 2024/25

- sem ocorrências

### 2025/26

- dois jogos da Calle 4 foram dados ao adversário depois de recursos (14 de julho), o que trocou os finalistas: a tabela de 17 de junho, com os placares de campo, fica fora da conferência
- tabela aruba2026:263 fora da conferência: tabela da Calle 4 de 17 de junho ("Final Table (Jun 17)"), com os placares de campo, antes dos recursos de 14 de julho; a de 15 de julho fecha com os jogos
- decidido fora de campo — La Fama Dakota (2026-06-10): awarded 0-2; originally 1-1
- decidido fora de campo — Dakota Sporting (Aruba) (2026-06-15): awarded 0-2; originally 1-1

