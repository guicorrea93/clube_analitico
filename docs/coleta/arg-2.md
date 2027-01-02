# 2ª divisão argentina — coleta de dados

Gerado por `python coleta/arg-2/importar.py`. Pacote em `data/coleta/arg-2/pacote/`.

**Escopo (ok do Guilherme, 25/11/2026):** a 2ª divisão de cada época, de 1899 a 2025, com o nome que a AFA deu em cada era: Segunda División (1899-1910), Intermedia (1911-1926), Primera División B (1927-1932), Segunda División (1933-1948), Primera B (1949-1985), Nacional B (1986/87-1995/96), Primera B Nacional (1996/97-2018/19) e Primera Nacional (2019/20 em diante). A AFA conta a história da Primera Nacional desde 1986/87; a Primera B antiga seguiu como Primera B Metropolitana (hoje a 3ª divisão).

**Edições:** 143, uma por título da lista de campeões do segundo nível da RSSSF (`arg2champ.html`): ligas rivais em 1912-1914 (Asociación x Federación), 1919-1926 (Asociación x Amateurs) e 1934 (Asociación x Liga); dois campeonatos em 1976; duas zonas em 2014, sem campeão (D-49: subiram os 5 primeiros de cada zona). 1948 e 2019/20 foram abandonados, sem campeão. 2025: campeão pela página da temporada (a lista vai até 2024). 2026 (ARG2-013, D-30): jogos e tabelas da Wikipédia em espanhol, conferidos com a ESPN (a RSSSF ainda não tem a temporada). 28 edições sem jogos: 25 só com o campeão (sem página da RSSSF: 1899-1902, 1906-1916, a Asociación de 1921-1926 e a Amateurs de 1919) e 3 com a tabela final (Amateurs de 1920 a 1922).

**Reservas:** times reservas que jogaram (e às vezes ganharam) a 2ª divisão entram como clube à parte, "<clube> (reservas)" (1902-1906, 1922-1923, 1934 Liga, 1935, 1936, 1939); em 1905, o segundo time de um clube vira "<clube> (time B)".

**Fora do pacote:** Torneo Preparación de 1937 e 1944, Copa de Honor de 1964, o torneio de 1933 por duas vagas na 1ª divisão (página de 1932), o Torneo Apertura de 1986 e o playoff por uma vaga na Primera A de 1986/87 (transição), os torneios de reclassificação da Primera A (1967-1970) e os playoffs contra a 3ª divisão ("Playoff to confirm participation in Nacional B" de 1987/88 a 1991/92, o torneio de reclassificação de 1995/96 e os "Promotion/Relegation Playoff" de 2ª x 3ª de 1997/98 a 2007/08 e de 2011/12).

**Fontes:** RSSSF (uma página por temporada, `data/coleta/arg-2/rsssf/arg2-*.html`, 1903-2009/10; de 2010/11 em diante, a seção da 2ª divisão das páginas anuais em `data/coleta/arg-1/rsssf/`): base de jogos, fases, grupos, rodadas, datas e autores dos gols; as tabelas da página e o índice `arg2hist.html` são a conferência. ESPN (liga `arg.2`, de 2008 em diante; em 2007 ela só tem os jogos agendados, sem resultado): hora, estádio, público, gols com minuto e cartões. Wikipédia em inglês (Intermedia 1911-1926, Primera B Metropolitana 1899-1910 e 1927-1985, Primera Nacional 1986/87 em diante): segunda fonte do campeão e do vice. Wikipédia em espanhol: os jogos e as tabelas de 2026 (a RSSSF ainda não tem; `data/coleta/arg-2/wikipedia/es_2026.txt`).

**Regras:** o placar é o da RSSSF. O reducido (playoff pelo 2º acesso) é fase própria ("Reducido: ..."). A promoção contra a 1ª divisão ("Desempate da promoção (contra a 1ª divisão)") e os desempates de acesso, de vaga e de rebaixamento começam por "Desempate" e não contam na tabela; os clubes da 1ª divisão que só jogam a promoção ficam fora da classificação. Jogo suspenso que não foi repetido fica com o placar (as tabelas o contam); clube que abandonou o campeonato tem os jogos anulados (1931). A classificação é a tabela publicada quando ela fecha com todos os clubes; sem isso, calculada pela fase alcançada e pelos pontos da temporada regular; o campeão da lista fica em 1º e o vice da Wikipédia em 2º. Pontos por vitória: 2 até 1994/95 e 3 a partir de 1995/96. Divergências entre jogos e tabelas que ficam (quase todas de 1 gol ou de um jogo que falta na página) estão explicadas edição a edição.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1899 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Banfield | - |
| 1900 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Banfield | - |
| 1901 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Barracas Athletic | - |
| 1902 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Belgrano Athletic (reservas) | - |
| 1903 | 10 | 42 (42) | 153 | 7 | 4 / 1 | Barracas Athletic (reservas) | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1904 | 10 | 45 (45) | 128 | 2 | 3 / 3 | Barracas Athletic (reservas) | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1905 | 12 | 50 (50) | 154 | 6 | 5 / 1 | América (Argentina) | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1906 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estudiantes de Buenos Aires (reservas) | - |
| 1907 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Nacional de Buenos Aires | - |
| 1908 | 0 | 0 (0) | 0 | 0 | 0 / 0 | River Plate | - |
| 1909 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Gimnasia de Buenos Aires | - |
| 1910 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club | - |
| 1911 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estudiantes | - |
| 1912 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ferro Carril Oeste | - |
| 1912 Federación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Tigre | - |
| 1913 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Huracán | - |
| 1913 Federación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Floresta | - |
| 1914 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Honor y Patria de Floresta | - |
| 1914 Federación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defensores de Belgrano | - |
| 1915 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Gimnasia La Plata | - |
| 1916 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Barracas | - |
| 1917 | 3 | 2 (2) | 8 | 0 | 0 / 0 | Defensores de Belgrano | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1918 | 2 | 2 (2) | 5 | 0 | 0 / 0 | Eureka | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1919 Asociación | 3 | 2 (2) | 4 | 0 | 0 / 0 | Banfield | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1919 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | Barracas Central | - |
| 1920 Asociación | 3 | 3 (3) | 4 | 0 | 0 / 0 | El Porvenir | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1920 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | General Mitre | - |
| 1921 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Dock Sud | - |
| 1921 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | Palermo | - |
| 1922 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Boca Juniors (reservas) | - |
| 1922 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | Argentino del Sud | - |
| 1923 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Boca Juniors (reservas) | - |
| 1923 Amateurs | 3 | 3 (3) | 10 | 0 | 0 / 0 | Liberal Argentino | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1924 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Chacarita Juniors | - |
| 1924 Amateurs | 2 | 1 (1) | 3 | 0 | 0 / 0 | Excursionistas | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1925 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Balcarce | - |
| 1925 Amateurs | 2 | 1 (1) | 1 | 1 | 0 / 0 | Talleres de Remedios de Escalada | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1926 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Nacional de Adrogué | - |
| 1926 Amateurs | 3 | 4 (4) | 7 | 3 | 0 / 0 | Honor y Patria | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1927 | 18 | 306 (306) | 784 | 0 | 0 / 1 | El Porvenir | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1928 | 19 | 342 (341) | 847 | 0 | 0 / 1 | Colegiales | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1929 | 21 | 210 (210) | 490 | 0 | 0 / 1 | Honor y Patria | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1930 | 21 | 216 (216) | 621 | 1 | 1 / 1 | Nueva Chicago | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1931 | 21 | 180 (180) | 485 | 0 | 1 / 1 | Liberal Argentino | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1932 | 16 | 240 (240) | 485 | 0 | 0 / 1 | Sportivo Dock Sud | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1933 | 21 | 132 (132) | 311 | 0 | 5 / 0 | Ramsar | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1934 Asociación | 20 | 172 (172) | 367 | 0 | 1 / 1 | Bella Vista (Argentina) | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1934 Liga | 17 | 240 (240) | 1005 | 0 | 0 / 1 | River Plate (reservas) | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1935 | 34 | 561 (561) | 2238 | 0 | 0 / 1 | Estudiantes (reservas) | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1936 | 34 | 567 (561) | 2425 | 0 | 0 / 1 | Boca Juniors (reservas) | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1937 | 17 | 136 (136) | 512 | 0 | 1 / 0 | Almagro | RSSSF (arg2-37) |
| 1938 | 16 | 242 (242) | 1055 | 0 | 1 / 0 | Argentino de Quilmes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1939 | 33 | 546 (544) | 2570 | 0 | 0 / 3 | Banfield | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1940 | 18 | 306 (306) | 1302 | 0 | 0 / 1 | Argentinos Juniors | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1941 | 18 | 306 (306) | 1194 | 0 | 0 / 1 | Chacarita Juniors | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1942 | 17 | 272 (272) | 1017 | 3 | 0 / 1 | Rosario Central | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1943 | 18 | 308 (306) | 1150 | 0 | 0 / 1 | Vélez Sarsfield | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1944 | 21 | 420 (420) | 1761 | 0 | 0 / 1 | Gimnasia La Plata | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1945 | 21 | 420 (420) | 1752 | 0 | 0 / 2 | Tigre | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1946 | 21 | 420 (420) | 1811 | 0 | 1 / 0 | Banfield | RSSSF (arg2-46) |
| 1947 | 20 | 380 (380) | 1481 | 0 | 0 / 1 | Gimnasia La Plata | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1948 | 22 | 297 (297) | 1112 | 0 | 2 / 2 | None | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1949 | 21 | 420 (420) | 1724 | 0 | 0 / 1 | Quilmes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1950 | 12 | 132 (132) | 558 | 0 | 1 / 0 | Lanús | RSSSF (arg2-50) |
| 1951 | 16 | 240 (240) | 949 | 0 | 1 / 0 | Rosario Central | RSSSF (arg2-51) |
| 1952 | 18 | 306 (306) | 1213 | 5 | 0 / 1 | Gimnasia La Plata | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1953 | 18 | 306 (306) | 1188 | 0 | 0 / 1 | Tigre | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1954 | 18 | 306 (306) | 1177 | 5 | 1 / 0 | Estudiantes | RSSSF (arg2-54) |
| 1955 | 18 | 306 (306) | 1113 | 0 | 0 / 1 | Argentinos Juniors | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1956 | 18 | 307 (306) | 1132 | 0 | 0 / 1 | Atlanta | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1957 | 18 | 308 (308) | 1120 | 0 | 0 / 2 | Central Córdoba de Rosario | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1958 | 18 | 306 (306) | 1175 | 0 | 1 / 0 | Ferro Carril Oeste | RSSSF (arg2-58) |
| 1959 | 18 | 306 (306) | 1095 | 0 | 0 / 1 | Chacarita Juniors | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1960 | 18 | 306 (306) | 1080 | 0 | 0 / 1 | Los Andes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1961 | 18 | 306 (306) | 928 | 0 | 0 / 1 | Quilmes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1962 | 18 | 306 (306) | 1014 | 0 | 0 / 1 | Banfield | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1963 | 17 | 278 (278) | 924 | 0 | 2 / 0 | Ferro Carril Oeste | RSSSF (arg2-63) |
| 1964 | 24 | 340 (340) | 978 | 0 | 3 / 1 | Lanús | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1965 | 23 | 506 (506) | 1422 | 0 | 0 / 1 | Colón | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1966 | 22 | 480 (480) | 1238 | 0 | 0 / 1 | Unión | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1967 | 21 | 201 (201) | 548 | 0 | 2 / 0 | Defensores de Belgrano | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1968 | 19 | 171 (171) | 455 | 0 | 1 / 0 | Almagro | RSSSF (arg2-68) |
| 1969 | 17 | 208 (208) | 604 | 0 | 2 / 0 | Ferro Carril Oeste | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1970 | 16 | 296 (296) | 823 | 0 | 2 / 1 | Ferro Carril Oeste | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1971 | 15 | 210 (210) | 600 | 0 | 0 / 1 | Lanús | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1972 | 17 | 272 (272) | 718 | 0 | 1 / 0 | All Boys | RSSSF (arg2-72) |
| 1973 | 19 | 342 (342) | 936 | 0 | 0 / 1 | Banfield | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1974 | 20 | 379 (379) | 980 | 0 | 7 / 0 | Temperley | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1975 | 20 | 395 (395) | 1178 | 0 | 1 / 1 | Quilmes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1976 1º | 20 | 208 (208) | 568 | 0 | 2 / 1 | Platense | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1976 2º | 19 | 202 (202) | 611 | 0 | 1 / 1 | Lanús | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1977 | 19 | 343 (343) | 937 | 0 | 0 / 1 | Estudiantes de Buenos Aires | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1978 | 18 | 307 (307) | 858 | 0 | 0 / 1 | Ferro Carril Oeste | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1979 | 18 | 306 (306) | 807 | 0 | 1 / 0 | Tigre | RSSSF (arg2-79) |
| 1980 | 20 | 380 (380) | 912 | 0 | 1 / 0 | Sarmiento | RSSSF (arg2-80) |
| 1981 | 22 | 463 (463) | 1159 | 0 | 0 / 1 | Nueva Chicago | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1982 | 22 | 477 (477) | 1174 | 0 | 0 / 2 | San Lorenzo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1983 | 22 | 477 (477) | 1133 | 0 | 0 / 2 | Atlanta | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1984 | 22 | 476 (476) | 1166 | 0 | 2 / 0 | Deportivo Español | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1985 | 22 | 476 (476) | 1107 | 0 | 0 / 3 | Rosario Central | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1986/87 | 22 | 479 (479) | 1252 | 0 | 2 / 0 | Deportivo Armenio | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1987/88 | 25 | 484 (484) | 1120 | 0 | 1 / 0 | Deportivo Mandiyú | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1988/89 | 25 | 484 (484) | 1174 | 0 | 1 / 0 | Chaco For Ever | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1989/90 | 25 | 484 (484) | 1097 | 0 | 1 / 0 | Huracán | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1990/91 | 25 | 485 (485) | 1050 | 0 | 1 / 0 | Quilmes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1991/92 | 24 | 484 (484) | 1019 | 0 | 0 / 1 | Lanús | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1992/93 | 23 | 477 (477) | 1056 | 0 | 1 / 0 | Banfield | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1993/94 | 23 | 476 (476) | 1155 | 0 | 0 / 1 | Gimnasia de Jujuy | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1994/95 | 23 | 476 (476) | 1213 | 0 | 1 / 0 | Estudiantes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1995/96 | 23 | 478 (478) | 1281 | 0 | 3 / 0 | Huracán de Corrientes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1996/97 | 32 | 598 (598) | 1682 | 0 | 6 / 1 | Argentinos Juniors | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1997/98 | 32 | 718 (718) | 2002 | 0 | 6 / 0 | Talleres | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1998/99 | 33 | 570 (570) | 1493 | 4 | 0 / 2 | Instituto | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1999/00 | 34 | 577 (577) | 1484 | 1460 | 1 / 1 | Huracán | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2000/01 | 30 | 460 (460) | 1143 | 1113 | 1 / 2 | Banfield | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2001/02 | 25 | 486 (486) | 1323 | 1293 | 2 / 3 | Olimpo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002/03 | 20 | 386 (386) | 960 | 948 | 0 / 3 | Atlético Rafaela | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003/04 | 20 | 389 (390) | 972 | 935 | 0 / 3 | Instituto | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2004/05 | 20 | 394 (394) | 959 | 476 | 1 / 2 | Tiro Federal | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005/06 | 20 | 394 (394) | 873 | 868 | 3 / 0 | Godoy Cruz | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006/07 | 20 | 395 (394) | 903 | 441 | 2 / 1 | Olimpo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007/08 | 20 | 385 (384) | 893 | 287 | 1 / 0 | San Martín de Tucumán | RSSSF (arg2-08) |
| 2008/09 | 20 | 380 (380) | 898 | 882 | 1 / 0 | Atlético Tucumán | RSSSF (arg2-09) |
| 2009/10 | 20 | 385 (384) | 889 | 866 | 0 / 1 | Olimpo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010/11 | 20 | 380 (380) | 823 | 817 | 1 / 0 | Atlético Rafaela | RSSSF (arg2011) |
| 2011/12 | 20 | 384 (384) | 836 | 828 | 1 / 1 | River Plate | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012/13 | 20 | 380 (380) | 776 | 769 | 0 / 1 | Rosario Central | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013/14 | 22 | 463 (463) | 986 | 737 | 1 / 0 | Banfield | RSSSF (arg2014) |
| 2014 Zona A | 11 | 113 (113) | 209 | 205 | 2 / 0 | None | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014 Zona B | 11 | 111 (111) | 238 | 231 | 2 / 0 | None | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015 | 22 | 469 (469) | 994 | 940 | 3 / 1 | Atlético Tucumán | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016 | 22 | 231 (231) | 530 | 521 | 1 / 0 | Talleres | RSSSF (arg2016) |
| 2016/17 | 23 | 506 (506) | 1085 | 1024 | 0 / 1 | Argentinos Juniors | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017/18 | 25 | 311 (311) | 633 | 605 | 1 / 0 | Aldosivi | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018/19 | 25 | 315 (315) | 648 | 642 | 2 / 0 | Arsenal de Sarandí | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019/20 | 32 | 334 (334) | 692 | 691 | 2 / 0 | None | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2020 | 32 | 131 (131) | 291 | 275 | 4 / 0 | Sarmiento | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 | 35 | 590 (1167) | 1226 | 1218 | 3 / 0 | Tigre | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 | 37 | 680 (680) | 1390 | 1388 | 1 / 0 | Belgrano | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 | 37 | 669 (669) | 1413 | 1407 | 2 / 0 | Independiente Rivadavia | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 38 | 745 (745) | 1330 | 1324 | 2 / 0 | Aldosivi | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 | 36 | 634 (634) | 1136 | 1133 | 4 / 1 | Gimnasia de Mendoza | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 36 | 670 (670) | 1309 | 1308 | 2 / 0 | Godoy Cruz | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1899

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1900

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1901

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1902

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1903

- tabela publicada x jogos — arg2-1903:22: Porteño tabela [8, 2, 1, 5, 21, 8] jogos [7, 2, 1, 4, 2, 18] — a diferença vem de Porteño x Tigre Athletic (1903-06-11), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-1903:22: Tigre Athletic tabela [7, 2, 0, 5, 17, 13] jogos [6, 2, 0, 4, 17, 13] — a diferença vem de Porteño x Tigre Athletic (1903-06-11), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- vice da lista oficial (Estudiantes (BA)) não está na classificação
- vice na Wikipédia em inglês: Estudiantes (BA); a classificação do pacote põe Estudiantes de Buenos Aires (time B) em 2º
- W.O./pontos para o mandante — San Isidro Belgrano Athletic (reservas) (1903-05-10)
- W.O./pontos para o mandante — Estudiantes de Buenos Aires (time B) San Martín Athletic (1903-07-05)
- W.O./pontos para o mandante — Estudiantes de Buenos Aires (time B) Belgrano Athletic (reservas) (1903-08-09)
- não jogado — Tigre Athletic Alumni (reservas) (1903-05-25): abandoned at 1:2, annulled
- W.O./pontos para o mandante — Porteño Tigre Athletic (1903-06-11): at Parque

### 1904

- tabela publicada x jogos — arg2-1904:14: Lomas Juniors tabela [8, 4, 0, 4, 21, 10] jogos [9, 4, 0, 5, 21, 12] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-1904:14: Alumni (reservas) tabela [8, 3, 2, 3, 5, 6] jogos [10, 5, 2, 3, 8, 6] — a outra tabela publicada (arg2-1904) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-1904:14: San Isidro tabela [8, 3, 2, 3, 7, 16] jogos [9, 3, 2, 4, 7, 17] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-1904:21: Alumni (reservas) tabela [2, 2, 0, 0, 3, 0] jogos [6, 3, 2, 1, 7, 4] — a outra tabela publicada (arg2-1904) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-1904:21: San Isidro tabela [1, 0, 0, 1, 0, 1] jogos [5, 1, 2, 2, 3, 8] — sobram 4 jogo(s) do clube na página
- tabela publicada x jogos — arg2-1904:21: Lomas Juniors tabela [1, 0, 0, 1, 0, 2] jogos [5, 2, 0, 3, 7, 5] — sobram 4 jogo(s) do clube na página
- tabela publicada x jogos — arg2-1904:26: Belgrano Athletic (reservas) tabela [8, 7, 0, 1, None, None] jogos [8, 7, 0, 1, 20, 6] — a outra tabela publicada (arg2-1904) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-1904:26: Barracas Athletic (reservas) tabela [8, 6, 0, 2, None, None] jogos [8, 6, 0, 2, 13, 9] — a outra tabela publicada (arg2-1904) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-1904:26: Porteño tabela [8, 3, 0, 5, None, None] jogos [8, 3, 0, 5, 10, 20] — a diferença vem de Porteño x Belgrano Athletic (reservas) (1904-08-14), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-1904:26: San Martín Athletic tabela [8, 0, 1, 7, None, None] jogos [8, 0, 1, 7, 4, 9] — a diferença vem de Barracas Athletic (reservas) x San Martín Athletic (1904-05-08), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- W.O./pontos para o mandante — Argentino de Quilmes Banfield (1904-07-03)
- W.O./pontos para o visitante — Banfield Alumni (reservas) (1904-07-17)
- W.O./pontos para o visitante — Banfield San Isidro (1904-07-24)
- W.O./pontos para o mandante — Barracas Athletic (reservas) San Martín Athletic (1904-05-08): missing score
- W.O./pontos para o mandante — Barracas Athletic (reservas) Estudiantes de Buenos Aires (reservas) (1904-08-14)
- W.O./pontos para o mandante — Estudiantes de Buenos Aires (reservas) San Martín Athletic (1904-08-14)
- W.O./pontos para o visitante — Porteño Belgrano Athletic (reservas) (1904-08-14): missing score
- W.O./pontos para o mandante — Porteño San Martín Athletic (1904-08-14): missing score
- W.O./pontos para o visitante — San Martín Athletic Barracas Athletic (reservas) (1904-08-14)

### 1905

- tabela publicada x jogos — arg2-1905:14: Argentino de Quilmes tabela [8, 5, 1, 2, 17, 11] jogos [8, 5, 1, 2, 15, 9] — a outra tabela publicada (arg2-1905) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-1905:14: San Martín Athletic tabela [8, 2, 2, 4, 7, 17] jogos [8, 1, 2, 5, 5, 15] — a diferença vem de Argentino de Quilmes x San Martín Athletic (1905-08-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-1905:14: Instituto Americano tabela [8, 0, 2, 6, 4, 9] jogos [8, 1, 2, 5, 4, 9] — a diferença vem de Argentino de Quilmes x Instituto Americano (1905-10-08), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- vice da lista oficial (Belgrano A.C.) não está na classificação
- vice na Wikipédia em inglês: Belgrano A.C.; a classificação do pacote põe Belgrano Athletic (reservas) B em 2º
- não jogado — Colegio Militar Estudiantes de Buenos Aires (reservas) (1905-04-30): 2:3, later annulled, at San Martín
- não jogado — Colegio Militar Belgrano Athletic (reservas) B (1905-05-07): 0:4, later annulled, at San Martín
- não jogado — Estudiantes de Buenos Aires (reservas) Colegio Militar (1905-05-14): wp:lp, later annulled, Colegio Militar forfeited
- W.O./pontos para o mandante — Argentino de Quilmes San Martín Athletic (1905-08-20): abandoned at 2:2 in 75, later awarded wp:lp
- W.O./pontos para o visitante — Instituto Americano Belgrano Athletic (reservas) B (1905-08-20): not played, later awarded lp:wp
- W.O./pontos para o mandante — Argentino de Quilmes Instituto Americano (1905-10-08)
- W.O./pontos para o mandante — Instituto Americano San Martín Athletic (1905-10-08)
- não jogado — Porteño Barracas Athletic (reservas) (1905-05-21): 3:1, annulled, at Palermo
- não jogado — Barracas Athletic (reservas) Belgrano Athletic (reservas) (1905-05-25): lp:wp, Barracas Athletic II forfeited
- W.O./pontos para o mandante — América (Argentina) Argentino de Quilmes (time B) (1905-09-08)
- W.O./pontos para o mandante — San Isidro Argentino de Quilmes (time B) (1905-09-08)
- W.O./pontos para o mandante — Belgrano Athletic (reservas) Porteño (1905-09-08)
- W.O./pontos para o mandante — Belgrano Athletic (reservas) Argentino de Quilmes (time B) (1905-09-08)

### 1906

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)
- campeão na Wikipédia em inglês: Estudiantes (BA); fica o da lista da RSSSF (Estudiantes II)

### 1907

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1908

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1909

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1910

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1911

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1912 Asociación

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1912 Federación

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1913 Asociación

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1913 Federación

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1914 Asociación

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1914 Federación

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1915

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1916

- sem jogos: a RSSSF não tem página deste ano (só o campeão da lista)

### 1917

- sem ocorrências

### 1918

- sem ocorrências

### 1919 Asociación

- sem ocorrências

### 1919 Amateurs

- sem jogos: a página da RSSSF só traz a Intermedia da Asociación (só o campeão da lista)

### 1920 Asociación

- sem ocorrências

### 1920 Amateurs

- sem ocorrências

### 1921 Asociación

- sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)

### 1921 Amateurs

- sem ocorrências

### 1922 Asociación

- sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)

### 1922 Amateurs

- sem ocorrências

### 1923 Asociación

- sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)

### 1923 Amateurs

- sem ocorrências

### 1924 Asociación

- sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)

### 1924 Amateurs

- sem ocorrências

### 1925 Asociación

- sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)

### 1925 Amateurs

- sem ocorrências

### 1926 Asociación

- sem jogos: a página da RSSSF só traz a Intermedia da Amateurs (só o campeão da lista)

### 1926 Amateurs

- sem ocorrências

### 1927

- tabela publicada x jogos — arg2-27:32: All Boys tabela [34, 12, 16, 6, 42, 25] jogos [34, 12, 16, 6, 43, 26] — a diferença vem de General San Martín x All Boys (1927-07-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-27:32: Sportivo Dock Sud tabela [34, 14, 9, 11, 36, 28] jogos [34, 13, 9, 12, 39, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-27:32: General San Martín tabela [34, 12, 9, 13, 50, 44] jogos [34, 12, 9, 13, 51, 45] — a diferença vem de General San Martín x All Boys (1927-07-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-27:32: Universal tabela [34, 10, 10, 14, 44, 57] jogos [34, 11, 10, 13, 47, 59] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-27:32: Boca Alumni tabela [34, 2, 9, 23, 28, 70] jogos [34, 2, 9, 23, 28, 71] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- W.O./pontos para o visitante — Boca Alumni Nueva Chicago (1927-06-05)
- W.O./pontos para o mandante — General San Martín 1-1 All Boys (1927-07-03): Later General San Martín won points
- W.O./pontos para o mandante — Nueva Chicago Universal (1927-12-25)
- W.O./pontos para o mandante — El Porvenir All Boys (1928-01-01)
- W.O./pontos para o mandante — Argentino de Lomas Del Plata (1927-11-06)
- W.O./pontos para o mandante — Honor y Patria General San Martín (1927-11-27)
- W.O./pontos para o mandante — Alvear Argentino de Lomas (1927-11-27)
- W.O./pontos para o mandante — El Porvenir Colegiales (1928-01-15)
- W.O./pontos para o mandante — El Porvenir Argentino de Lomas (1927-12-08)
- W.O./pontos para o visitante — Sportivo Balcarce Nacional de Adrogué (1927-12-08)
- W.O./pontos para o mandante — Nueva Chicago Sportivo Dock Sud (1928-01-08)
- W.O./pontos para o mandante — Del Plata Honor y Patria (1928-01-01)

### 1928

- tabela publicada x jogos — arg2-28:26: Temperley tabela [36, 20, 11, 5, 63, 32] jogos [36, 20, 11, 5, 56, 30] — a diferença vem de Temperley x Gutenberg (1929-06-30), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-28:26: All Boys tabela [36, 20, 9, 7, 67, 33] jogos [36, 21, 9, 6, 67, 32] — a diferença vem de All Boys x Sportivo Balcarce (1928-11-11), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-28:26: Sportivo Dock Sud tabela [35, 21, 4, 10, 56, 33] jogos [36, 21, 4, 11, 57, 34] — a diferença vem de Nacional de Adrogué x Sportivo Dock Sud (1929-06-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-28:26: Honor y Patria tabela [36, 19, 3, 14, 58, 39] jogos [36, 19, 3, 14, 57, 39] — a diferença vem de Honor y Patria x Universal (1929-06-30), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-28:26: San Telmo tabela [36, 18, 3, 15, 40, 29] jogos [36, 18, 5, 13, 41, 32] — a diferença vem de Alvear x San Telmo (1929-06-23), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-28:26: Nueva Chicago tabela [36, 15, 8, 13, 45, 45] jogos [36, 14, 8, 14, 44, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-28:26: Sportivo Balcarce tabela [36, 14, 9, 13, 40, 33] jogos [36, 14, 9, 13, 36, 37] — a diferença vem de All Boys x Sportivo Balcarce (1928-11-11), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-28:26: Gutenberg tabela [36, 12, 9, 15, 56, 53] jogos [36, 12, 9, 15, 52, 47] — a diferença vem de Sportivo Balcarce x Gutenberg (1929-07-14), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-28:26: Boca Alumni tabela [36, 12, 9, 15, 33, 36] jogos [36, 11, 9, 16, 33, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-28:26: Sportsman tabela [36, 13, 6, 17, 37, 64] jogos [36, 14, 6, 16, 45, 61] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-28:26: Unión de Caseros tabela [36, 11, 10, 15, 32, 46] jogos [36, 11, 11, 14, 34, 46] — a diferença vem de Unión de Caseros x San Telmo (1929-05-12), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-28:26: Del Plata tabela [36, 11, 8, 17, 40, 56] jogos [36, 11, 7, 18, 40, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-28:26: Nacional de Adrogué tabela [35, 9, 12, 14, 42, 43] jogos [36, 10, 11, 15, 40, 44] — a diferença vem de Nacional de Adrogué x Sportivo Dock Sud (1929-06-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-28:26: General San Martín tabela [36, 10, 10, 16, 43, 50] jogos [36, 10, 10, 16, 45, 51] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-28:26: Universal tabela [36, 9, 8, 19, 34, 59] jogos [36, 9, 8, 19, 33, 57] — a diferença vem de Honor y Patria x Universal (1929-06-30), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-28:26: Alvear tabela [36, 8, 6, 22, 20, 60] jogos [36, 8, 7, 21, 21, 59] — a diferença vem de Alvear x San Telmo (1929-06-23), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- vice pela lista oficial: Temperley (a tabela o punha em 3º)
- W.O./pontos para o mandante — All Boys 1-0 Sportivo Balcarce (1928-11-11): Suspended in 44'; later All Boys won points
- W.O./pontos para o mandante — Nacional de Adrogué 0-1 Sportivo Dock Sud (1929-06-09): Suspended in 26'; later Nacional won points
- W.O./pontos para o mandante — Alvear San Telmo (1929-06-23)
- W.O./pontos para o visitante — San Telmo Palermo (1929-05-05)
- W.O./pontos para o mandante — Sportivo Balcarce Gutenberg (1929-07-14)
- W.O./pontos para o mandante — Nacional de Adrogué San Telmo (1929-07-14)
- W.O./pontos para o mandante — Temperley Gutenberg (1929-06-30)
- W.O./pontos para o mandante — Honor y Patria Universal (1929-06-30)
- W.O./pontos para o mandante — Nacional de Adrogué Alvear (1929-06-30)
- W.O./pontos para o mandante — Alvear Honor y Patria (1929-07-07)
- W.O./pontos para o visitante — San Telmo Sportivo Balcarce (1929-07-07)
- W.O./pontos para o mandante — Unión de Caseros San Telmo (1929-05-12)
- W.O./pontos para o visitante — San Telmo Temperley (1929-05-19)

### 1929

- tabela publicada x jogos — arg2-29:26: Honor y Patria tabela [20, 12, 7, 1, 34, 14] jogos [20, 13, 6, 1, 34, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-29:26: Porteño tabela [19, 11, 5, 3, 29, 20] jogos [20, 11, 6, 3, 31, 22] — a diferença vem de Porteño x Nacional de Adrogué (1929-12-22), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-29:26: Unión de Caseros tabela [19, 11, 5, 3, 33, 19] jogos [19, 10, 6, 3, 35, 20] — a diferença vem de Unión de Caseros x Del Plata (1929-12-22), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-29:26: Alvear tabela [20, 8, 8, 4, 28, 26] jogos [19, 7, 8, 4, 27, 25] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-29:26: All Boys tabela [20, 8, 8, 4, 25, 19] jogos [19, 7, 8, 4, 25, 19] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-29:26: Sportivo Dock Sud tabela [19, 9, 5, 5, 22, 12] jogos [18, 9, 5, 4, 22, 9] — a diferença vem de Sportivo Dock Sud x Sportivo Acassuso (1929-09-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-29:26: Sportivo Acassuso tabela [20, 8, 7, 5, 33, 25] jogos [19, 7, 7, 5, 30, 25] — a diferença vem de Sportivo Dock Sud x Sportivo Acassuso (1929-09-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-29:26: Progreso (Argentina) tabela [20, 9, 3, 8, 34, 27] jogos [0, 0, 0, 0, 0, 0] — faltam 20 jogo(s) do clube na página
- tabela publicada x jogos — arg2-29:26: Palermo tabela [18, 7, 4, 7, 22, 23] jogos [19, 9, 4, 6, 27, 21] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-29:26: Nacional de Adrogué tabela [20, 6, 5, 9, 19, 18] jogos [18, 6, 5, 7, 19, 18] — a diferença vem de Porteño x Nacional de Adrogué (1929-12-22), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-29:26: Boca Alumni tabela [18, 6, 1, 11, 17, 27] jogos [19, 6, 2, 11, 17, 28] — a diferença vem de Boca Alumni x Del Plata (1929-10-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-29:26: Universal tabela [20, 5, 2, 13, 15, 43] jogos [19, 3, 3, 13, 15, 43] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-29:26: Del Plata tabela [19, 4, 2, 13, 17, 35] jogos [20, 4, 3, 13, 17, 35] — a diferença vem de Boca Alumni x Del Plata (1929-10-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-29:26: Sportivo Balcarce tabela [17, 3, 3, 11, 5, 19] jogos [18, 3, 5, 10, 6, 19] — a diferença vem de Sportivo Balcarce x San Telmo (1929-12-29), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-29:26: San Telmo tabela [18, 1, 4, 13, 13, 30] jogos [17, 1, 5, 11, 13, 31] — a diferença vem de Sportivo Balcarce x San Telmo (1929-12-29), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- W.O./pontos para o visitante — Sportivo Dock Sud Sportivo Acassuso (1929-09-01)
- W.O./pontos para o mandante — Boca Alumni Del Plata (1929-10-20)
- W.O./pontos para o mandante — Nueva Chicago Gutenberg (1929-11-24)
- W.O./pontos para o visitante — Liberal Argentino Boca Alumni (1929-11-24)
- W.O./pontos para o visitante — Liberal Argentino Gutenberg (1929-12-01)
- não jogado — General San Martín Temperley (1929-12-01): not played
- não jogado — Sportsman San Telmo (1929-12-01): not played
- W.O./pontos para o visitante — Del Plata Liberal Argentino (1929-12-14)
- não jogado — Unión de Caseros Boca Alumni (1929-12-14): not played
- não jogado — Sportivo Balcarce Sportivo Dock Sud (1929-12-14): not played
- W.O./pontos para o mandante — Porteño Nacional de Adrogué (1929-12-22)
- W.O./pontos para o mandante — Unión de Caseros Del Plata (1929-12-22)
- W.O./pontos para o mandante — Nueva Chicago San Telmo (1929-12-22)
- W.O./pontos para o mandante — Temperley Nueva Chicago (1929-12-29)
- W.O./pontos para o mandante — Sportivo Balcarce San Telmo (1929-12-29)
- não jogado — Alvear Palermo (1929-12-29): not played
- W.O./pontos para o mandante — Sportivo Acassuso Sportsman (1930-01-05)
- W.O./pontos para o mandante — Gutenberg Sportivo Balcarce (1930-01-05)
- não jogado — Universal Nacional de Adrogué (1930-01-05)
- não jogado — San Telmo All Boys (1930-01-05): not played
- W.O./pontos para o mandante — All Boys Gutenberg (1930-01-12)
- não jogado — Liberal Argentino Sportivo Balcarce (1930-01-12): not played
- não jogado — San Telmo General San Martín (1930-01-12): not played
- não jogado — Nacional de Adrogué Sportivo Acassuso (1930-01-12): not played
- não jogado — Progresista Sportivo Dock Sud (1930-01-12): not played

### 1930

- tabela publicada x jogos — arg2-30:26: Temperley tabela [20, 14, 3, 3, 39, 16] jogos [19, 13, 3, 3, 38, 15] — a outra tabela publicada (arg2-30) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-30:26: All Boys tabela [20, 14, 3, 3, 43, 22] jogos [19, 14, 2, 3, 40, 19] — a outra tabela publicada (arg2-30) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-30:26: Nueva Chicago tabela [20, 14, 3, 3, 29, 12] jogos [20, 14, 3, 3, 30, 13] — a outra tabela publicada (arg2-30) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-30:26: Gimnasia y Esgrima de Lanús tabela [20, 12, 5, 3, 33, 19] jogos [19, 12, 4, 3, 32, 18] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-30:26: Liberal Argentino tabela [20, 10, 6, 4, 32, 14] jogos [19, 9, 6, 4, 28, 14] — a diferença vem de Temperley x Liberal Argentino (1930-11-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-30:26: Alvear tabela [20, 10, 5, 5, 30, 17] jogos [20, 10, 5, 5, 31, 18] — a diferença vem de Alvear x Nacional de Adrogué (1930-11-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-30:26: Sportivo Acassuso tabela [20, 10, 3, 7, 39, 33] jogos [19, 10, 3, 6, 39, 32] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-30:26: General San Martín tabela [20, 10, 2, 8, 42, 36] jogos [20, 10, 2, 8, 43, 35] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-30:26: Sportivo Dock Sud tabela [20, 8, 3, 9, 31, 28] jogos [20, 8, 3, 9, 31, 29] — a diferença vem de Sportivo Dock Sud x Nueva Chicago (1930-11-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-30:26: Palermo tabela [20, 6, 5, 9, 29, 33] jogos [18, 6, 4, 8, 27, 28] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — arg2-30:26: Sportivo Balcarce tabela [20, 7, 3, 10, 28, 34] jogos [19, 7, 2, 10, 27, 33] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-30:26: Boca Alumni tabela [20, 6, 4, 10, 30, 33] jogos [19, 5, 4, 10, 27, 34] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-30:26: Nacional de Adrogué tabela [20, 6, 2, 12, 29, 39] jogos [19, 6, 2, 11, 30, 36] — a diferença vem de Alvear x Nacional de Adrogué (1930-11-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-30:26: San Telmo tabela [20, 4, 6, 10, 21, 32] jogos [19, 3, 6, 10, 17, 30] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-30:26: Gutenberg tabela [20, 4, 6, 10, 27, 39] jogos [18, 4, 5, 9, 23, 34] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — arg2-30:26: Universal tabela [20, 5, 4, 11, 22, 43] jogos [19, 5, 4, 10, 20, 40] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-30:26: Sportsman tabela [20, 4, 6, 10, 17, 39] jogos [19, 4, 5, 10, 16, 37] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-30:26: Progresista tabela [20, 5, 3, 12, 32, 46] jogos [17, 4, 2, 11, 25, 38] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — arg2-30:26: Porteño tabela [20, 4, 5, 11, 27, 42] jogos [18, 3, 4, 11, 21, 42] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — arg2-30:26: Del Plata tabela [20, 4, 2, 14, 22, 44] jogos [20, 4, 2, 14, 22, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- não jogado — Temperley Sportivo Acassuso (1930-05-29)
- não jogado — Palermo Progresista (1930-05-29)
- não jogado — Gutenberg All Boys (1930-05-29)
- não jogado — Universal Progresista (1930-04-20)
- não jogado — Boca Alumni Gutenberg (1930-09-28)
- não jogado — Liberal Argentino Palermo (1930-05-29)
- não jogado — Sportsman Porteño (1930-07-20)
- não jogado — Sportivo Balcarce Gimnasia y Esgrima de Lanús (1930-07-20)
- não jogado — San Telmo Nacional de Adrogué (1930-07-27)
- não jogado — Porteño Progresista (1930-09-14)
- W.O./pontos para o mandante — Temperley 0-0 Liberal Argentino (1930-11-09): Suspended in 45'; Temperley won points
- W.O./pontos para o mandante — Alvear Nacional de Adrogué (1930-11-09)
- W.O./pontos para o visitante — Sportivo Dock Sud 0-1 Nueva Chicago (1930-11-09): Suspended in 80'; Nueva Chicago won points

### 1931

- Retiro (o antigo Universal) e Argentino del Sud abandonaram o campeonato; os jogos deles foram anulados (a tabela não os conta)
- tabela publicada x jogos — arg2-31:33: Boca Alumni tabela [18, 12, 4, 2, 31, 17] jogos [18, 12, 4, 2, 31, 16] — a outra tabela publicada (arg2-31) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-31:33: Sportivo Dock Sud tabela [18, 12, 3, 3, 43, 18] jogos [18, 12, 3, 3, 43, 19] — a diferença vem de Sportivo Dock Sud x Nacional de Adrogué (1931-12-27), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-31:33: Temperley tabela [17, 6, 2, 9, 23, 29] jogos [17, 6, 2, 9, 22, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-31:33: Nacional de Adrogué tabela [13, 2, 1, 10, 4, 15] jogos [14, 2, 1, 11, 4, 15] — a diferença vem de Sportivo Dock Sud x Nacional de Adrogué (1931-12-27), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-31:33: Alvear tabela [16, 1, 3, 12, 13, 24] jogos [16, 1, 3, 12, 12, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- anulado — All Boys x Universal (1931-06-28): Universal abandonou o campeonato
- anulado — Palermo x Argentino del Sud (1931-07-05): Argentino del Sud abandonou o campeonato
- rebaixados: Alvear, Nacional de Adrogué (fontes: RSSSF)
- anulado — All Boys Universal (1931-06-28): annulled
- anulado — Argentino del Sud 3-1 Alvear (1931-06-28): annulled
- anulado — Palermo Argentino del Sud (1931-07-05): annulled
- W.O./pontos para o mandante — Sportivo Balcarce General San Martín (1931-08-16)
- W.O./pontos para o mandante — Liberal Argentino Temperley (1931-08-16)
- W.O./pontos para o mandante — Sportsman Gimnasia y Esgrima de Lanús (1931-09-13)
- W.O./pontos para o mandante — Gutenberg Alvear (1931-09-13)
- W.O./pontos para o visitante — Nacional de Adrogué Sportsman (1931-09-20)
- W.O./pontos para o visitante — Nacional de Adrogué San Telmo (1931-10-04)
- W.O./pontos para o mandante — Sportivo Acassuso Alvear (1931-10-11)
- W.O./pontos para o mandante — Sportsman Alvear (1931-10-18)
- W.O./pontos para o mandante — Sportivo Balcarce Alvear (1931-11-22)
- W.O./pontos para o mandante — Sportivo Acassuso Gimnasia y Esgrima de Lanús (1931-11-22)
- W.O./pontos para o mandante — Sportivo Dock Sud General San Martín (1931-11-29)
- W.O./pontos para o mandante — Palermo Gutenberg (1931-11-29)
- W.O./pontos para o mandante — Liberal Argentino Alvear (1931-11-29)
- W.O./pontos para o mandante — Boca Alumni Gutenberg (1931-12-13)
- W.O./pontos para o visitante — Alvear Progresista (1931-12-13)
- W.O./pontos para o mandante — Sportsman Unión de Caseros (1931-12-13)
- W.O./pontos para o mandante — Progresista General San Martín (1931-12-27)
- W.O./pontos para o mandante — Progresista Nacional de Adrogué (1931-12-27)
- W.O./pontos para o mandante — Gimnasia y Esgrima de Lanús San Telmo (1931-12-27)
- W.O./pontos para o mandante — Sportivo Balcarce Sportivo Acassuso (1931-12-27)
- W.O./pontos para o mandante — Boca Alumni Sportivo Acassuso (1931-12-27)
- W.O./pontos para o mandante — Unión de Caseros Nacional de Adrogué (1931-12-27)
- W.O./pontos para o mandante — Del Plata Nacional de Adrogué (1931-12-27)
- W.O./pontos para o mandante — All Boys Nacional de Adrogué (1931-12-27)
- W.O./pontos para o mandante — Sportivo Dock Sud Nacional de Adrogué (1931-12-27)
- não jogado — La Paternal Nacional de Adrogué (1931-12-27)
- não jogado — Gutenberg Nacional de Adrogué (1931-12-27)
- não jogado — Gimnasia y Esgrima de Lanús Nacional de Adrogué (1931-12-27)
- não jogado — Alvear Temperley (1931-12-27)
- não jogado — General San Martín Boca Alumni (1931-12-27)
- não jogado — General San Martín Gutenberg (1931-12-27)
- não jogado — General San Martín Nacional de Adrogué (1931-12-27)
- não jogado — General San Martín Alvear (1931-12-27)
- não jogado — All Boys Boca Alumni (1932-02-21)

### 1932

- tabela publicada x jogos — arg2-32:31: Sportivo Dock Sud tabela [25, 17, 5, 3, 54, 22] jogos [25, 17, 5, 3, 53, 22] — a diferença vem de Sportivo Dock Sud x 25 de Mayo (1932-12-08), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-32:31: 25 de Mayo tabela [25, 14, 5, 6, 52, 34] jogos [25, 14, 5, 6, 52, 33] — a diferença vem de Sportivo Dock Sud x 25 de Mayo (1932-12-08), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- corrigido — 25 de Mayo x Sportsman (1932-05-08): "wp-lp [annulled]": vitória anulada (o Sportsman perdeu a filiação e seus jogos foram anulados); a Table da página não conta o jogo (25 de Mayo 25 J, 33 pts) (RC5-474)
- rebaixados: Albion (Argentina), San Fernando, Unión de Caseros (fontes: RSSSF)
- anulado — San Telmo 3-2 Sportsman (1932-04-10): annulled
- anulado — Del Plata 3-1 Gimnasia y Esgrima de Lanús (1932-04-10): annulled
- anulado — Sportivo Dock Sud 2-0 Del Plata (1932-04-17): annulled
- anulado — Sportsman 2-3 Palermo (1932-04-17): annulled
- anulado — Sportivo Balcarce 4-0 Sportsman (1932-04-24): annulled
- anulado — Del Plata 1-0 Sportivo Acassuso (1932-04-24): annulled
- anulado — Del Plata 0-1 25 de Mayo (1932-05-01): annulled
- anulado — Sportsman 1-1 San Fernando (1932-05-01): annulled
- anulado — 25 de Mayo Sportsman (1932-05-08): annulled
- anulado — Albion (Argentina) 1-2 Del Plata (1932-05-08): annulled
- anulado — Del Plata 2-3 Gutenberg (1932-05-22): annulled
- não jogado — General San Martín Sportsman (1932-05-22)
- não jogado — Sportsman Unión de Caseros (1932-05-29)
- anulado — Progresista 3-1 Del Plata (1932-05-29): annulled
- W.O./pontos para o mandante — Gutenberg Albion (Argentina) (1932-05-29)
- anulado — Del Plata 2-3 San Telmo (1932-06-05): annulled
- não jogado — La Paternal Sportsman (1932-06-05)
- não jogado — Sportsman Gimnasia y Esgrima de Lanús (1932-06-12)
- anulado — Palermo 0-0 Del Plata (1932-06-12): annulled
- não jogado — Del Plata Sportivo Balcarce (1932-06-19)
- não jogado — Sportivo Dock Sud Sportsman (1932-06-19)
- W.O./pontos para o mandante — Unión de Caseros Gimnasia y Esgrima de Lanús (1932-06-26)
- não jogado — Sportsman Sportivo Acassuso (1932-06-26)
- não jogado — San Fernando Del Plata (1932-06-26)
- não jogado — San Telmo 25 de Mayo (1932-07-24)
- não jogado — Del Plata Sportsman (1932-07-24)
- não jogado — General San Martín Del Plata (1932-07-31)
- não jogado — Sportsman Albion (Argentina) (1932-07-31)
- não jogado — Gutenberg Sportsman (1932-08-14)
- não jogado — Del Plata Unión de Caseros (1932-08-14)
- não jogado — La Paternal Del Plata (1932-08-21)
- W.O./pontos para o mandante — Unión de Caseros Albion (Argentina) (1932-08-21)
- não jogado — Sportsman Progresista (1932-08-21)
- não jogado — Sportsman San Telmo (1932-09-04)
- não jogado — Unión de Caseros Gutenberg (1932-09-04)
- W.O./pontos para o mandante — La Paternal Albion (Argentina) (1932-09-04)
- não jogado — Gimnasia y Esgrima de Lanús Del Plata (1932-09-04)
- não jogado — Del Plata Sportivo Dock Sud (1932-09-11)
- não jogado — Palermo Sportsman (1932-09-11)
- não jogado — Sportsman Sportivo Balcarce (1932-09-18)
- W.O./pontos para o mandante — Sportivo Dock Sud Albion (Argentina) (1932-09-18)
- não jogado — Sportivo Acassuso Del Plata (1932-09-18)
- não jogado — 25 de Mayo Del Plata (1932-09-25)
- W.O./pontos para o mandante — Palermo Unión de Caseros (1932-09-25)
- não jogado — San Fernando Sportsman (1932-09-25)
- não jogado — Sportsman 25 de Mayo (1932-10-02)
- não jogado — General San Martín San Fernando (1932-10-02)
- não jogado — Del Plata Albion (Argentina) (1932-10-02)
- W.O./pontos para o mandante — 25 de Mayo Albion (Argentina) (1932-10-09)
- não jogado — Gutenberg Del Plata (1932-10-09)
- W.O./pontos para o mandante — San Fernando Unión de Caseros (1932-10-09)
- não jogado — Sportsman General San Martín (1932-10-09)
- não jogado — Unión de Caseros Sportsman (1932-10-16)
- não jogado — Del Plata Progresista (1932-10-16)
- não jogado — Albion (Argentina) Gutenberg (1932-10-16)
- não jogado — Progresista Albion (Argentina) (1932-10-23)
- não jogado — San Telmo Del Plata (1932-10-23)
- não jogado — Sportsman La Paternal (1932-10-23)
- não jogado — La Paternal General San Martín (1932-10-30)
- não jogado — Gimnasia y Esgrima de Lanús Sportsman (1932-10-30)
- W.O./pontos para o mandante — Sportivo Dock Sud San Fernando (1932-10-30)
- não jogado — Del Plata Palermo (1932-10-30)
- não jogado — Albion (Argentina) San Telmo (1932-10-30)
- não jogado — Palermo Albion (Argentina) (1932-11-01)
- não jogado — Sportivo Balcarce Del Plata (1932-11-01)
- não jogado — Sportsman Sportivo Dock Sud (1932-11-01)
- não jogado — General San Martín Gimnasia y Esgrima de Lanús (1932-11-01)
- não jogado — Gimnasia y Esgrima de Lanús Unión de Caseros (1932-11-27)
- não jogado — Sportivo Acassuso Sportsman (1932-11-27)
- não jogado — Del Plata San Fernando (1932-11-27)
- não jogado — Albion (Argentina) Sportivo Balcarce (1932-11-27)
- não jogado — Gutenberg Palermo (1932-11-27)
- W.O./pontos para o mandante — Progresista San Telmo (1932-11-27)
- W.O./pontos para o mandante — Sportivo Balcarce Gutenberg (1932-11-13)
- não jogado — San Fernando Albion (Argentina) (1932-11-13)
- não jogado — Sportsman Del Plata (1932-11-13)
- não jogado — La Paternal Gimnasia y Esgrima de Lanús (1932-11-13)
- não jogado — Sportivo Dock Sud La Paternal (1932-12-04)
- não jogado — Sportivo Acassuso Unión de Caseros (1932-12-04)
- não jogado — Del Plata General San Martín (1932-12-04)
- não jogado — Albion (Argentina) Sportsman (1932-12-04)
- não jogado — Sportsman Gutenberg (1932-11-06)
- não jogado — General San Martín Albion (Argentina) (1932-11-06)
- não jogado — Unión de Caseros Del Plata (1932-11-06)
- não jogado — Sportivo Acassuso Gimnasia y Esgrima de Lanús (1932-11-13)
- não jogado — Del Plata La Paternal (1932-11-13)
- não jogado — Albion (Argentina) Unión de Caseros (1932-11-13)
- não jogado — Progresista Sportsman (1932-11-13)
- W.O./pontos para o mandante — Sportivo Dock Sud 25 de Mayo (1932-12-08): Suspended in 54'; continued Dec 8

### 1933

- W.O./pontos para o visitante — Bella Vista (Argentina) San Miguel (Argentina) (1933-06-11)
- W.O./pontos para o mandante — Ramsar La Paternal (1933-07-23)
- W.O./pontos para o mandante — San Miguel (Argentina) Porteños de Morón (1933-07-23)
- W.O./pontos para o visitante — Porteños de Morón Defensores de Santos Lugares (1933-08-06)
- W.O./pontos para o mandante — Social y Deportivo Liniers La Paternal (1933-08-13)
- W.O./pontos para o mandante — Ramsar Social y Deportivo Liniers (1933-09-03)
- W.O./pontos para o mandante — La Paternal San Miguel (Argentina) (1933-10-01)
- W.O./pontos para o mandante — Bella Vista (Argentina) Porteños de Morón (1933-10-01)
- W.O./pontos para o visitante — Social y Deportivo Liniers Defensores de Santos Lugares (1933-10-01)
- W.O./pontos para o mandante — La Paternal Porteños de Morón (1933-10-01)
- W.O./pontos para o visitante — Porteños de Morón Social y Deportivo Liniers (1933-10-01)
- W.O./pontos para o visitante — Porteños de Morón Ramsar (1933-10-01)
- W.O./pontos para o mandante — Florida (Argentina) Villa Ballester (1933-07-30)
- W.O./pontos para o mandante — Martínez Villa Ballester (1933-08-06)
- W.O./pontos para o mandante — 25 de Mayo Boulogne (Argentina) (1933-08-06)
- W.O./pontos para o mandante — Villa Ballester Olivos (1933-08-13)
- W.O./pontos para o visitante — Martínez Central Argentino (1933-08-20)
- W.O./pontos para o mandante — Florida (Argentina) Martínez (1933-08-27)
- W.O./pontos para o mandante — 25 de Mayo Villa Ballester (1933-08-27)
- W.O./pontos para o mandante — Boulogne (Argentina) Florida (Argentina) (1933-09-03)
- W.O./pontos para o mandante — 25 de Mayo Olivos (1933-09-10)
- W.O./pontos para o mandante — Boulogne (Argentina) Villa Ballester (1933-10-01)
- W.O./pontos para o mandante — Central Argentino Martínez (1933-10-01)
- W.O./pontos para o mandante — Florida (Argentina) Olivos (1933-10-01)
- W.O./pontos para o mandante — Lomas (Argentina) Progresista (1933-07-30)
- W.O./pontos para o mandante — Marplatense Los Andes (1933-08-06)
- W.O./pontos para o mandante — Progresista Estrella Blanca (1933-08-06)
- W.O./pontos para o mandante — Estrella Blanca Huracán de Lanús (1933-08-13)
- W.O./pontos para o mandante — Progresista Huracán de Lanús (1933-08-20)
- W.O./pontos para o mandante — Los Andes Estrella Blanca (1933-08-27)
- W.O./pontos para o mandante — Marplatense Lomas (Argentina) (1933-08-27)
- W.O./pontos para o mandante — Gimnasia y Esgrima de Lanús Lomas (Argentina) (1933-09-10)
- W.O./pontos para o mandante — Estrella Blanca Gimnasia y Esgrima de Lanús (1933-10-01)
- W.O./pontos para o mandante — Los Andes Progresista (1933-10-01)

### 1934 Asociación

- tabela publicada x jogos — arg2-34:30: Bella Vista (Argentina) tabela [18, 13, 4, 1, 26, 15] jogos [16, 11, 4, 1, 22, 14] — a diferença vem de Bella Vista (Argentina) x Olivos (1934-09-23), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-34:30: 25 de Mayo tabela [18, 11, 2, 5, 19, 10] jogos [16, 9, 2, 5, 18, 10] — a diferença vem de 25 de Mayo x Olivos (1934-08-05), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-34:30: San Miguel (Argentina) tabela [18, 11, 2, 5, 26, 20] jogos [17, 10, 2, 5, 26, 20] — a diferença vem de Central Argentino x San Miguel (Argentina) (1934-08-05), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-34:30: Florida (Argentina) tabela [18, 9, 2, 7, 15, 13] jogos [16, 8, 1, 7, 11, 11] — a diferença vem de Florida (Argentina) x La Paternal (1934-08-26), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-34:30: Central Argentino tabela [18, 6, 2, 10, 21, 14] jogos [16, 5, 1, 10, 16, 13] — a diferença vem de Central Argentino x San Miguel (Argentina) (1934-08-05), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-34:30: Olivos tabela [18, 6, 2, 10, 12, 19] jogos [16, 6, 2, 8, 12, 15] — a diferença vem de 25 de Mayo x Olivos (1934-08-05), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-34:30: Boulogne (Argentina) tabela [18, 5, 2, 11, 16, 28] jogos [17, 5, 2, 10, 15, 25] — a diferença vem de Boulogne (Argentina) x La Paternal (1934-09-30), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-34:30: La Paternal tabela [18, 3, 4, 11, 15, 24] jogos [17, 3, 3, 11, 14, 23] — a diferença vem de Florida (Argentina) x La Paternal (1934-08-26), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-34:30: Defensores de Santos Lugares tabela [18, 1, 1, 16, 8, 28] jogos [13, 1, 0, 12, 6, 22] — a diferença vem de 25 de Mayo x Defensores de Santos Lugares (1934-08-26), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- W.O./pontos para o visitante — Central Argentino Social y Deportivo Liniers (1934-07-29)
- W.O./pontos para o visitante — Central Argentino San Miguel (Argentina) (1934-08-05)
- W.O./pontos para o mandante — 25 de Mayo Olivos (1934-08-05)
- W.O./pontos para o mandante — Florida (Argentina) La Paternal (1934-08-26)
- W.O./pontos para o mandante — Olivos Central Argentino (1934-08-26)
- W.O./pontos para o mandante — 25 de Mayo Defensores de Santos Lugares (1934-08-26)
- W.O./pontos para o mandante — Defensores de Santos Lugares Olivos (1934-09-02)
- W.O./pontos para o mandante — Social y Deportivo Liniers Florida (Argentina) (1934-09-02)
- W.O./pontos para o visitante — La Paternal 25 de Mayo (1934-09-02)
- W.O./pontos para o mandante — San Miguel (Argentina) La Paternal (1934-09-16)
- W.O./pontos para o mandante — Bella Vista (Argentina) Olivos (1934-09-23)
- W.O./pontos para o mandante — La Paternal Defensores de Santos Lugares (1934-09-23)
- W.O./pontos para o mandante — Boulogne (Argentina) La Paternal (1934-09-30)
- W.O./pontos para o visitante — Defensores de Santos Lugares Social y Deportivo Liniers (1934-09-30)
- W.O./pontos para o mandante — Olivos San Miguel (Argentina) (1934-09-30)
- W.O./pontos para o mandante — 25 de Mayo Florida (Argentina) (1934-09-30)
- W.O./pontos para o mandante — Bella Vista (Argentina) Defensores de Santos Lugares (1934-10-07)
- W.O./pontos para o mandante — Florida (Argentina) Olivos (1934-10-07)
- W.O./pontos para o mandante — Social y Deportivo Liniers 25 de Mayo (1934-10-07)
- W.O./pontos para o mandante — La Paternal Central Argentino (1934-10-07)
- W.O./pontos para o mandante — San Miguel (Argentina) Boulogne (Argentina) (1934-10-07)
- W.O./pontos para o mandante — Social y Deportivo Liniers Central Argentino (1934-10-14)
- W.O./pontos para o mandante — Olivos La Paternal (1934-10-14)
- W.O./pontos para o mandante — 25 de Mayo Boulogne (Argentina) (1934-10-14)
- W.O./pontos para o mandante — Boulogne (Argentina) Olivos (1934-10-21)
- W.O./pontos para o mandante — Florida (Argentina) Defensores de Santos Lugares (1934-10-21)
- W.O./pontos para o mandante — San Miguel (Argentina) 25 de Mayo (1934-10-21)
- W.O./pontos para o mandante — Boulogne (Argentina) Defensores de Santos Lugares (1934-10-28)
- W.O./pontos para o mandante — San Miguel (Argentina) Central Argentino (1934-10-28)
- W.O./pontos para o visitante — Deportivo Huracán Estrella Blanca (1934-06-24)
- W.O./pontos para o visitante — Deportivo Huracán Los Andes (1934-08-05)
- W.O./pontos para o mandante — Estrella Blanca Lomas (Argentina) (1934-08-05)
- W.O./pontos para o mandante — Progresista Almirante Brown (1934-08-05)
- W.O./pontos para o mandante — Progresista Honor y Patria (1934-08-12)
- W.O./pontos para o visitante — Almirante Brown Honor y Patria (1934-08-26)
- W.O./pontos para o mandante — Sportivo El Progreso Lomas (Argentina) (1934-08-26)
- W.O./pontos para o mandante — Almirante Brown Lomas (Argentina) (1934-09-16)
- W.O./pontos para o mandante — Deportivo Huracán Honor y Patria (1934-09-16)
- W.O./pontos para o mandante — Los Andes Marplatense (1934-09-16)
- W.O./pontos para o mandante — Estrella Blanca Deportivo Huracán (1934-09-23)
- W.O./pontos para o mandante — Gimnasia y Esgrima de Lanús Almirante Brown (1934-09-23)
- W.O./pontos para o mandante — Almirante Brown Sportivo El Progreso (1934-09-30)
- W.O./pontos para o mandante — Deportivo Huracán Lomas (Argentina) (1934-09-30)
- W.O./pontos para o mandante — Progresista Marplatense (1934-09-30)
- W.O./pontos para o mandante — Estrella Blanca Honor y Patria (1934-10-07)
- W.O./pontos para o visitante — Lomas (Argentina) Progresista (1934-10-07)
- W.O./pontos para o mandante — Marplatense Almirante Brown (1934-10-07)
- W.O./pontos para o visitante — Sportivo El Progreso Los Andes (1934-10-07)
- W.O./pontos para o mandante — Deportivo Huracán Sportivo El Progreso (1934-10-14)
- W.O./pontos para o mandante — Gimnasia y Esgrima de Lanús Lomas (Argentina) (1934-10-14)
- W.O./pontos para o mandante — Estrella Blanca Gimnasia y Esgrima de Lanús (1934-10-21)
- W.O./pontos para o mandante — Lomas (Argentina) Honor y Patria (1934-10-21)
- W.O./pontos para o mandante — Los Andes Almirante Brown (1934-10-21)
- W.O./pontos para o mandante — Marplatense Deportivo Huracán (1934-10-21)
- W.O./pontos para o mandante — Almirante Brown Progresista (1934-10-28)
- W.O./pontos para o mandante — Lomas (Argentina) Estrella Blanca (1934-10-28)
- W.O./pontos para o mandante — Los Andes Deportivo Huracán (1934-10-28)
- W.O./pontos para o mandante — Marplatense Gimnasia y Esgrima de Lanús (1934-10-28)
- W.O./pontos para o mandante — Sportivo El Progreso Honor y Patria (1934-10-28)

### 1934 Liga

- reservas dos clubes da Liga profissional junto com Quilmes e Tigre (melhor time de 2ª divisão: Quilmes)
- tabela publicada x jogos — arg2-34p:51: Estudiantes (reservas) tabela [30, 16, 5, 9, 71, 59] jogos [30, 16, 4, 10, 71, 59] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-34p:51: Vélez Sarsfield (reservas) tabela [30, 13, 6, 11, 57, 67] jogos [30, 13, 6, 11, 67, 60] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-34p:51: Unión Talleres-Lanús (reservas) tabela [30, 13, 3, 14, 58, 74] jogos [30, 12, 3, 15, 58, 74] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-34p:51: Quilmes tabela [30, 11, 6, 13, 67, 73] jogos [30, 11, 6, 13, 68, 73] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-34p:51: Racing Club (reservas) tabela [30, 11, 5, 14, 58, 62] jogos [30, 11, 5, 14, 55, 66] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-34p:51: Ferro Carril Oeste (reservas) tabela [30, 11, 5, 14, 54, 73] jogos [30, 12, 4, 14, 57, 70] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-34p:51: Chacarita Juniors (reservas) tabela [30, 11, 2, 17, 56, 65] jogos [30, 12, 2, 16, 56, 65] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-34p:51: Argentinos Juniors (reservas) tabela [30, 4, 4, 22, 44, 93] jogos [6, 1, 1, 4, 9, 16] — faltam 24 jogo(s) do clube na página

### 1935

- reservas dos clubes da 1ª divisão junto com os de 2ª divisão; campeão: os reservas do Estudiantes (melhor time de 2ª divisão: Defensores de Belgrano)
- tabela publicada x jogos — arg2-35:25: Defensores de Belgrano tabela [33, 16, 3, 14, 58, 54] jogos [33, 17, 3, 13, 58, 54] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-35:25: Tigre (reservas) tabela [33, 13, 2, 18, 66, 81] jogos [33, 13, 3, 17, 66, 81] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-35:25: Estudiantil Porteño tabela [33, 8, 9, 16, 47, 67] jogos [33, 9, 9, 15, 47, 67] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-35:25: Temperley tabela [33, 8, 8, 17, 36, 50] jogos [33, 8, 7, 18, 36, 50] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-35:25: Colegiales tabela [33, 9, 5, 19, 50, 89] jogos [33, 8, 5, 20, 50, 89] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-35:25: Argentino de Quilmes tabela [33, 9, 3, 21, 58, 110] jogos [33, 9, 3, 21, 58, 120] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-35:25: Banfield tabela [33, 6, 6, 21, 51, 96] jogos [33, 6, 7, 20, 51, 96] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1936

- reservas dos clubes da 1ª divisão junto com os de 2ª divisão; campeão: os reservas do Boca (melhor time de 2ª divisão: Sportivo Dock Sud)
- tabela publicada x jogos — arg2-36:25: El Porvenir tabela [33, 8, 7, 18, 51, 75] jogos [33, 7, 7, 19, 50, 76] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-36:25: Argentino de Quilmes tabela [33, 6, 4, 23, 49, 103] jogos [33, 7, 4, 22, 50, 102] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- abandonado/suspenso, sem valer — Argentinos Juniors (reservas) 0-0 Nueva Chicago (1936-05-30): Suspended in 26'; played again Jun 29
- abandonado/suspenso, sem valer — Estudiantes de Buenos Aires 0-0 Racing Club (reservas) (1936-05-30): Suspended in 25'; played again Jun 29
- abandonado/suspenso, sem valer — Sportivo Dock Sud 0-0 El Porvenir (1936-05-30): Suspended in 18'; played again Jun 29
- abandonado/suspenso, sem valer — All Boys 0-0 Gimnasia La Plata (reservas) (1936-05-30): Suspended in 17'; played again Jun 29
- abandonado/suspenso, sem valer — Colegiales 0-0 Banfield (1936-05-30): Suspended in  8'; played again Jun 29
- abandonado/suspenso, sem valer — River Plate (reservas) 1-1 Excursionistas (1936-05-30): Suspended in 45'; played again Jun 29
- W.O./pontos para o visitante — Talleres de Remedios de Escalada (reservas) Nueva Chicago (1936-07-04)
- W.O./pontos para o mandante — Argentinos Juniors (reservas) Talleres de Remedios de Escalada (reservas) (1936-07-18)

### 1937

- rebaixados: Nueva Chicago, Sportivo Alsina, Sportivo Barracas (fontes: RSSSF)

### 1938

- placar da RSSSF fica (ARG2-012): Quilmes 1-1 Argentino de Quilmes (es: 0-1): com o placar da RSSSF as linhas dos dois clubes fecham com a tabela publicada; com o da es, não
- corrigido — Sportivo Acassuso x Argentino de Quilmes (1938-04-16): Sportivo Acassuso 2-7 Argentino de Quilmes, como diz a Wikipédia em espanhol (a página da RSSSF dá 0-6): só assim a tabela publicada da página fecha com os jogos (Acassuso 67-69 e Argentino de Quilmes 89-50) (ARG2-012)
- corrigido — All Boys x Temperley (1938-08-27): All Boys 6-1 Temperley, como diz a Wikipédia em espanhol (a página da RSSSF dá 6-0): só assim a tabela publicada da página fecha com os jogos (All Boys 75-50 e Temperley 65-77) (ARG2-012)

### 1939

- reservas dos clubes da 1ª divisão junto com os de 2ª divisão na 1ª fase; o título e o acesso saíram dos torneios de promoção e final, só com os de 2ª divisão
- tabela publicada x jogos — arg2-39:22: Huracán (reservas) tabela [32, 13, 7, 12, 32, 57] jogos [32, 13, 7, 12, 84, 84] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-39:72: Excursionistas tabela [16, 7, 4, 5, 30, 29] jogos [16, 7, 4, 5, 30, 28] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-39:72: Quilmes tabela [16, 5, 2, 9, 33, 36] jogos [16, 5, 2, 9, 32, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-39:932: Barracas Central tabela [5, 2, 2, 1, 14, 11] jogos [5, 3, 0, 2, 14, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Sportivo Buenos Aires (fontes: RSSSF)
- abandonado/suspenso, sem valer — Chacarita Juniors (reservas) 1-1 Estudiantes (reservas) (1939-08-26): Suspended; played again Aug 30
- abandonado/suspenso, sem valer — Argentinos Juniors 1-1 Talleres de Remedios de Escalada (1939-08-26): Suspended; played again Aug 30
- W.O./pontos para o visitante — Argentino de Quilmes (reservas) Chacarita Juniors (reservas) (1939-11-18): Suspended; continued Nov 18
- W.O./pontos para o mandante — El Porvenir Tigre (reservas) (1939-11-18): Suspended; continued Nov 18
- W.O./pontos para o mandante — Barracas Central Estudiantes (reservas) (1939-11-18): Suspended; continued Nov 18
- W.O./pontos para o mandante — Atlanta (reservas) Quilmes (1939-11-18): Suspended; continued Nov 18

### 1940

- tabela publicada x jogos — arg2-40:21: Sportivo Acassuso tabela [34, 21, 6, 7, 88, 56] jogos [34, 21, 6, 7, 88, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-40:21: Sportivo Dock Sud tabela [34, 15, 5, 14, 78, 68] jogos [34, 15, 5, 14, 77, 68] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-40:21: Colegiales tabela [34, 14, 6, 14, 77, 84] jogos [34, 14, 6, 14, 77, 85] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-40:21: Quilmes tabela [34, 14, 3, 17, 64, 66] jogos [34, 14, 3, 17, 63, 66] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-40:21: Argentino de Quilmes tabela [34, 11, 4, 19, 62, 71] jogos [34, 11, 4, 19, 63, 70] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Boulogne (Argentina), Estudiantes de Buenos Aires (fontes: RSSSF)

### 1941

- tabela publicada x jogos — arg2-41:21: Colegiales tabela [34, 19, 7, 8, 63, 47] jogos [34, 19, 7, 8, 66, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-41:21: Almagro tabela [34, 16, 9, 9, 69, 49] jogos [34, 16, 9, 9, 69, 47] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-41:21: Sportivo Acassuso tabela [34, 14, 9, 11, 81, 69] jogos [34, 14, 9, 11, 81, 68] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-41:21: All Boys tabela [34, 14, 9, 11, 57, 56] jogos [34, 14, 9, 11, 57, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-41:21: Sportivo Dock Sud tabela [34, 15, 4, 15, 70, 82] jogos [34, 15, 4, 15, 69, 82] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-41:21: Temperley tabela [34, 12, 6, 16, 62, 76] jogos [34, 12, 6, 16, 60, 78] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-41:21: Defensores de Belgrano tabela [34, 13, 4, 17, 58, 81] jogos [34, 13, 4, 17, 57, 81] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-41:21: Argentinos Juniors tabela [34, 10, 9, 15, 66, 79] jogos [34, 10, 9, 15, 67, 80] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- RC5-475/D-74: ordem dentro da fase alcançada pela tabela da página (arg2-41:557)
- rebaixados: Argentino de Quilmes, Barracas Central, Los Andes (fontes: RSSSF)

### 1942

- tabela publicada x jogos — arg2-42:21: Quilmes tabela [32, 16, 7, 9, 58, 41] jogos [32, 16, 7, 9, 58, 40] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-42:21: Unión tabela [32, 15, 7, 10, 57, 54] jogos [32, 15, 7, 10, 57, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-42:21: Defensores de Belgrano tabela [32, 16, 3, 13, 59, 55] jogos [32, 16, 3, 13, 57, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-42:21: Talleres de Remedios de Escalada tabela [32, 15, 3, 14, 67, 56] jogos [32, 15, 3, 14, 67, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-42:21: Argentinos Juniors tabela [32, 9, 7, 16, 49, 74] jogos [32, 9, 7, 16, 50, 74] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: El Porvenir, Sportivo Alsina (fontes: RSSSF)

### 1943

- tabela publicada x jogos — arg2-43:21: Vélez Sarsfield tabela [34, 24, 7, 3, 81, 34] jogos [34, 23, 8, 3, 81, 35] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-43:21: Unión tabela [34, 22, 4, 8, 87, 42] jogos [35, 23, 4, 8, 89, 42] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-43:21: Central Córdoba de Rosario tabela [34, 14, 6, 14, 55, 59] jogos [34, 14, 7, 13, 55, 57] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-43:21: All Boys tabela [34, 12, 8, 14, 60, 58] jogos [34, 12, 8, 14, 60, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-43:21: Nueva Chicago tabela [34, 12, 7, 15, 68, 79] jogos [34, 12, 7, 15, 68, 81] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-43:21: Excursionistas tabela [34, 11, 8, 15, 56, 57] jogos [35, 11, 8, 16, 55, 60] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-43:21: Colegiales tabela [34, 9, 8, 17, 50, 70] jogos [34, 9, 8, 17, 49, 68] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-43:21: Defensores de Belgrano tabela [34, 8, 7, 19, 48, 77] jogos [34, 8, 7, 19, 47, 77] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-43:21: Argentino de Quilmes tabela [34, 9, 2, 23, 49, 77] jogos [34, 9, 2, 23, 50, 77] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Argentino de Quilmes (fontes: RSSSF)
- abandonado/suspenso, sem valer — Sportivo Dock Sud 2-2 Colegiales (1943-09-04): Suspended in 67'; played again Sep 8

### 1944

- tabela publicada x jogos — arg2-44:174: El Porvenir tabela [40, 23, 6, 11, 90, 78] jogos [40, 23, 6, 11, 91, 78] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-44:174: Argentino de Rosario tabela [40, 18, 11, 11, 90, 51] jogos [40, 18, 11, 11, 90, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-44:174: Temperley tabela [40, 17, 11, 12, 91, 76] jogos [40, 17, 11, 12, 91, 77] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-44:174: Central Córdoba de Rosario tabela [40, 15, 11, 14, 83, 70] jogos [40, 15, 11, 14, 82, 70] — a diferença vem de Talleres de Remedios de Escalada x Central Córdoba de Rosario (1944-08-05), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-44:174: Talleres de Remedios de Escalada tabela [40, 16, 8, 16, 97, 76] jogos [40, 16, 8, 16, 94, 76] — a diferença vem de Talleres de Remedios de Escalada x Central Córdoba de Rosario (1944-08-05), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-44:174: Sportivo Dock Sud tabela [40, 12, 15, 13, 83, 82] jogos [40, 12, 15, 13, 82, 81] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-44:174: Unión tabela [40, 12, 11, 17, 69, 105] jogos [40, 12, 11, 17, 68, 104] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-44:174: Estudiantes de Buenos Aires tabela [40, 9, 8, 23, 70, 126] jogos [40, 7, 8, 25, 69, 125] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-44:174: All Boys tabela [40, 10, 4, 26, 77, 122] jogos [40, 9, 4, 27, 78, 122] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Colegiales (fontes: RSSSF)
- W.O./pontos para o visitante — Talleres de Remedios de Escalada 1-0 Central Córdoba de Rosario (1944-08-05): Suspended in 20'; Central Córdoba won points

### 1945

- placar da RSSSF fica (ARG2-012): All Boys 1-5 Argentinos Juniors (es: 0-4) e Central Córdoba (Rosario) 5-1 Los Andes (es: 3-1): com os placares da RSSSF as linhas dos quatro clubes fecham com a tabela publicada; com os da es, não
- tabela publicada x jogos — arg2-45:21: Talleres de Remedios de Escalada tabela [40, 17, 9, 14, 84, 77] jogos [40, 18, 9, 13, 87, 77] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-45:33: El Porvenir tabela [40, 12, 11, 17, 83, 84] jogos [40, 12, 11, 17, 80, 80] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-45:33: Estudiantes de Buenos Aires tabela [40, 8, 9, 23, 52, 102] jogos [40, 7, 9, 24, 52, 105] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: All Boys (fontes: RSSSF)
- decidido fora de campo — El Porvenir Tiro Federal (1945-11-24): placar em campo 3-4; Suspended in 70'; loss both teams

### 1946

- rebaixados: Barracas Central, Sportivo Acassuso (fontes: RSSSF)

### 1947

- tabela publicada x jogos — arg2-47:20: Nueva Chicago tabela [38, 15, 4, 19, 79, 91] jogos [38, 15, 4, 19, 77, 90] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-47:20: Tiro Federal tabela [38, 13, 7, 18, 79, 89] jogos [38, 13, 8, 17, 79, 86] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-47:20: All Boys tabela [38, 12, 7, 19, 69, 91] jogos [38, 11, 8, 19, 66, 89] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-47:20: Sportivo Dock Sud tabela [38, 8, 12, 18, 55, 80] jogos [38, 8, 12, 18, 54, 80] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- W.O./pontos para o visitante — Talleres de Remedios de Escalada 2-2 Almagro (1947-11-08): Suspended in 45'; Almagro won points
- W.O./pontos para o visitante — Sportivo Dock Sud 1-1 Talleres de Remedios de Escalada (1947-11-15): Suspended in 77'; Talleres won points

### 1948

- campeonato interrompido pela greve dos jogadores e abandonado, sem campeão (o Argentinos Juniors liderava); a AFA devolveu à 1ª divisão os últimos rebaixados (Atlanta e Ferro Carril Oeste) e não houve rebaixamento
- tabela publicada x jogos — arg2-48:615: Argentino de Rosario tabela [7, 4, 1, 2, 13, 14] jogos [7, 3, 1, 3, 12, 15] — a outra tabela publicada (arg2-48) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-48:615: Argentino de Quilmes tabela [7, 3, 1, 3, 18, 13] jogos [7, 4, 1, 2, 19, 12] — a outra tabela publicada (arg2-48) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-48:744: Unión tabela [7, 4, 2, 1, 18, 10] jogos [7, 4, 2, 1, 17, 10] — a outra tabela publicada (arg2-48) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-48:744: Central Córdoba de Rosario tabela [7, 4, 0, 3, 22, 11] jogos [7, 4, 1, 2, 22, 10] — a outra tabela publicada (arg2-48) fecha com os jogos: o erro é desta tabela
- W.O./pontos para o visitante — Quilmes 1-0 El Porvenir (1948-10-02): Suspended in 21'; El Porvenir won points

### 1949

- tabela publicada x jogos — arg2-49:21: Unión tabela [40, 21, 7, 12, 90, 49] jogos [40, 22, 7, 11, 90, 49] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-49:21: Argentinos Juniors tabela [40, 15, 11, 14, 75, 82] jogos [40, 15, 11, 14, 75, 81] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-49:21: Defensores de Belgrano tabela [40, 16, 6, 18, 91, 102] jogos [40, 16, 6, 18, 90, 102] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-49:21: Estudiantes de Buenos Aires tabela [40, 14, 7, 19, 72, 107] jogos [40, 13, 7, 20, 72, 107] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: All Boys, Argentino de Rosario, Barracas Central, Central Córdoba de Rosario, Colegiales, Defensores de Belgrano, Estudiantes de Buenos Aires, Excursionistas, Tiro Federal (fontes: RSSSF)

### 1950

- sem ocorrências

### 1951

- rebaixados: El Porvenir (fontes: RSSSF)

### 1952

- tabela publicada x jogos — arg2-52:21: Sarmiento tabela [34, 17, 7, 10, 70, 57] jogos [34, 17, 7, 10, 70, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-52:21: Defensores de Belgrano tabela [34, 5, 12, 17, 47, 77] jogos [34, 5, 12, 17, 46, 77] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Defensores de Belgrano (fontes: RSSSF)
- W.O./pontos para o visitante — Temperley 1-1 Talleres de Remedios de Escalada (1952-06-07): Suspended in 82'; Talleres won points

### 1953

- tabela publicada x jogos — arg2-53:21: Atlanta tabela [34, 20, 6, 8, 79, 46] jogos [34, 20, 6, 8, 80, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-53:21: Nueva Chicago tabela [34, 14, 6, 14, 55, 62] jogos [34, 14, 6, 14, 54, 62] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Tiro Federal (fontes: RSSSF)

### 1954

- rebaixados: Los Andes (fontes: RSSSF)

### 1955

- placar da RSSSF fica (ARG2-012): Central Córdoba (Rosario) 2-1 Argentino de Quilmes (es: 2-2), Sarmiento 1-4 Nueva Chicago (es: 0-3), Sarmiento 2-1 Banfield (es: 2-3), Unión 1-0 Nueva Chicago (es: 2-1), Sarmiento 1-1 Argentino de Quilmes (es: 2-0), Unión 7-0 Dock Sud (es: 6-0) e Talleres (RE) 3-2 Dock Sud (es: 4-2): nenhuma destas trocas, sozinha ou junto com as outras, faz a tabela publicada fechar melhor (sobra 1 gol de diferença em Unión, Talleres, Central Córdoba, Argentino de Quilmes e Banfield); Temperley x Banfield (2-2 em campo) e Nueva Chicago x Argentinos Juniors (1-1 em campo) ficam com a decisão do tribunal, que a es não mostra
- tabela publicada x jogos — arg2-55:21: Unión tabela [34, 19, 8, 7, 81, 40] jogos [34, 19, 8, 7, 81, 39] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-55:21: Talleres de Remedios de Escalada tabela [34, 18, 7, 9, 74, 56] jogos [34, 18, 7, 9, 73, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-55:21: Banfield tabela [34, 15, 8, 11, 83, 62] jogos [34, 15, 8, 11, 82, 62] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-55:21: Central Córdoba de Rosario tabela [34, 12, 8, 14, 53, 68] jogos [34, 12, 8, 14, 53, 67] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-55:21: Argentino de Quilmes tabela [34, 8, 11, 15, 52, 71] jogos [34, 8, 11, 15, 52, 70] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — Almagro x Temperley (1955-09-10): Almagro 3-1 Temperley, como diz a Wikipédia em espanhol (a página da RSSSF dá 3-0): só assim a tabela publicada da página fecha com os jogos (Almagro 61-86 e Temperley 71-77) (ARG2-012)
- corrigido — Colón x Sarmiento (1955-09-11): Colón 0-3 Sarmiento, como diz a Wikipédia em espanhol (a página da RSSSF dá 0-2): só assim a tabela publicada da página fecha com os jogos (Sarmiento 56-49; o Colón (59-63) só fecha com esta troca e a de El Porvenir 2-0 Colón juntas) (ARG2-012)
- corrigido — El Porvenir x Colón (1955-12-22): El Porvenir 2-0 Colón, como diz a Wikipédia em espanhol (a página da RSSSF dá 3-0): só assim a tabela publicada da página fecha com os jogos (El Porvenir 71-47; o Colón (59-63) só fecha com esta troca e a de Colón 0-3 Sarmiento juntas) (ARG2-012)
- RC5-475/D-74: ordem dentro da fase alcançada pela tabela da página (arg2-55:576)
- rebaixados: Defensores de Belgrano (fontes: RSSSF)
- W.O./pontos para o visitante — Temperley 2-2 Banfield (1955-11-19): Suspended in 67'; Banfield won points
- W.O./pontos para o visitante — Nueva Chicago 1-1 Argentinos Juniors (1955-11-26): Suspended in 80'; Argentinos won points

### 1956

- tabela publicada x jogos — arg2-56:26: Atlanta tabela [34, 22, 7, 5, 70, 38] jogos [34, 22, 7, 5, 71, 39] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-56:26: Central Córdoba de Rosario tabela [34, 19, 6, 9, 96, 48] jogos [35, 20, 6, 9, 95, 52] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-56:26: Sarmiento tabela [34, 17, 7, 10, 70, 51] jogos [34, 17, 7, 10, 69, 52] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-56:26: Colón tabela [34, 16, 5, 13, 54, 54] jogos [35, 16, 5, 14, 56, 59] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-56:26: Platense tabela [34, 14, 8, 12, 72, 59] jogos [34, 14, 8, 12, 73, 59] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-56:26: Unión tabela [34, 13, 9, 12, 68, 55] jogos [34, 13, 9, 12, 66, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-56:26: All Boys tabela [34, 11, 11, 12, 60, 64] jogos [34, 11, 11, 12, 59, 64] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-56:26: Excursionistas tabela [34, 11, 9, 14, 56, 72] jogos [34, 11, 9, 14, 57, 72] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-56:26: Almagro tabela [34, 12, 7, 15, 56, 74] jogos [34, 12, 7, 15, 56, 73] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-56:26: Nueva Chicago tabela [34, 10, 10, 14, 61, 69] jogos [34, 10, 11, 13, 61, 66] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-56:26: El Porvenir tabela [34, 11, 7, 16, 61, 71] jogos [34, 11, 7, 16, 60, 71] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-56:26: Argentino de Quilmes tabela [34, 11, 7, 16, 54, 82] jogos [34, 11, 6, 17, 54, 81] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-56:26: Sportivo Dock Sud tabela [34, 9, 9, 16, 56, 67] jogos [34, 9, 9, 16, 55, 66] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-56:26: Colegiales tabela [34, 7, 5, 22, 42, 94] jogos [34, 7, 5, 22, 43, 88] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Colegiales (fontes: RSSSF)

### 1957

- tabela publicada x jogos — arg2-57:24: Banfield tabela [34, 16, 9, 9, 67, 56] jogos [34, 15, 9, 10, 67, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-57:24: Talleres de Remedios de Escalada tabela [34, 11, 9, 14, 64, 71] jogos [34, 10, 9, 15, 64, 71] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-57:24: San Telmo tabela [34, 11, 8, 15, 59, 71] jogos [34, 12, 8, 14, 59, 71] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-57:24: El Porvenir tabela [34, 11, 6, 17, 61, 67] jogos [34, 10, 6, 18, 61, 67] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-57:24: Temperley tabela [34, 10, 3, 21, 58, 73] jogos [34, 12, 3, 19, 58, 73] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2hist:953: Banfield tabela [34, 16, 9, 9, 67, 56] jogos [34, 15, 9, 10, 67, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2hist:953: Talleres de Remedios de Escalada tabela [34, 11, 9, 14, 64, 71] jogos [34, 10, 9, 15, 64, 71] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2hist:953: San Telmo tabela [34, 11, 8, 15, 59, 71] jogos [34, 12, 8, 14, 59, 71] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2hist:953: El Porvenir tabela [34, 11, 6, 17, 61, 67] jogos [34, 10, 6, 18, 61, 67] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2hist:953: Temperley tabela [34, 10, 3, 21, 58, 73] jogos [34, 12, 3, 19, 58, 73] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1958

- rebaixados: San Telmo (fontes: RSSSF)

### 1959

- tabela publicada x jogos — arg2-59:23: Chacarita Juniors tabela [34, 20, 5, 9, 78, 49] jogos [34, 20, 5, 9, 78, 50] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-59:23: Unión tabela [34, 15, 10, 9, 63, 48] jogos [34, 15, 10, 9, 63, 50] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-59:23: Sarmiento tabela [34, 16, 6, 12, 63, 69] jogos [34, 16, 6, 12, 64, 68] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-59:23: Los Andes tabela [34, 12, 11, 11, 56, 58] jogos [34, 12, 11, 11, 58, 58] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-59:23: Nueva Chicago tabela [34, 14, 7, 13, 71, 65] jogos [34, 14, 7, 13, 70, 63] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-59:23: Talleres de Remedios de Escalada tabela [34, 8, 10, 16, 52, 60] jogos [34, 8, 10, 16, 50, 59] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-59:23: Colón tabela [34, 7, 6, 21, 49, 82] jogos [34, 7, 6, 21, 48, 82] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- RC5-475/D-74: ordem dentro da fase alcançada pela tabela da página (arg2-59:558)
- rebaixados: Colón (fontes: RSSSF)

### 1960

- tabela publicada x jogos — arg2-60:21: Temperley tabela [34, 12, 5, 17, 66, 75] jogos [34, 12, 5, 17, 62, 75] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-60:21: Central Córdoba de Rosario tabela [34, 11, 6, 17, 49, 72] jogos [34, 11, 6, 17, 49, 68] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- RC5-475/D-74: ordem dentro da fase alcançada pela tabela da página (arg2-60:518)
- rebaixados: Talleres de Remedios de Escalada (fontes: RSSSF)

### 1961

- tabela publicada x jogos — arg2hist:1084: Tigre tabela [34, 14, 7, 13, 53, 49] jogos [34, 14, 7, 13, 53, 50] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2hist:1084: Sarmiento tabela [34, 11, 11, 12, 49, 55] jogos [34, 11, 11, 12, 50, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2hist:1084: Excursionistas tabela [34, 10, 12, 12, 42, 65] jogos [34, 10, 12, 12, 43, 65] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- vice pela lista oficial: Banfield (a tabela o punha em 3º)
- rebaixados: Defensores de Belgrano, El Porvenir (fontes: RSSSF)

### 1962

- tabela publicada x jogos — arg2-62:25: Banfield tabela [34, 21, 10, 3, 86, 31] jogos [34, 21, 10, 3, 85, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-62:25: Unión tabela [34, 12, 10, 12, 48, 51] jogos [34, 12, 10, 12, 48, 50] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- RC5-475/D-74: ordem dentro da fase alcançada pela tabela da página (arg2-62:584)
- rebaixados: All Boys, Almagro, Excursionistas (fontes: RSSSF)
- W.O./pontos para o mandante — Lanús Newell's Old Boys (1962-03-24)

### 1963

- desempate do acesso (Ferro Carril Oeste, Sarmiento, Unión e San Telmo, todos com 42): ordem do 2º ao 4º pela tabela do desempate da RSSSF (arg2-63, D-74 A): 2 Sarmiento (vice), 3 Unión, 4 San Telmo, os três com 2 pontos; a página não diz o critério; pelo saldo do desempate seria o Unión (+1; San Telmo -2, Sarmiento -4)

### 1964

- tabela publicada x jogos — arg2-64:24: Temperley tabela [22, 15, 4, 3, 39, 18] jogos [22, 15, 4, 3, 38, 18] — a outra tabela publicada (arg2-64) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-64:24: El Porvenir tabela [22, 6, 3, 13, 30, 44] jogos [22, 6, 3, 13, 30, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1965

- placar da RSSSF fica (ARG2-012): Sarmiento 1-4 Deportivo Morón (es: 0-1): com o placar da RSSSF as linhas dos dois clubes fecham com a tabela publicada; com o da es, não. Das 68 datas diferentes de 1965, 35 vão para a da es, que o sitio do Almagro confirma (rodadas 6, 7 e 8 inteiras, uma semana antes da RSSSF, e dois jogos do Almagro; 29/12/2026); as outras 33 (quase todas de 1 dia: sábado x domingo) ficam com a RSSSF, sem 3ª fonte, com a nota no jogo
- tabela publicada x jogos — arg2-65:18: Deportivo Italiano tabela [44, 12, 9, 23, 50, 70] jogos [44, 11, 10, 23, 50, 70] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-65:18: Central Córdoba de Rosario tabela [44, 13, 8, 23, 68, 89] jogos [44, 13, 9, 22, 62, 89] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — All Boys x Nueva Chicago (1965-04-10): data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- corrigido — Temperley x Deportivo Español (1965-04-10): data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- corrigido — Talleres de Remedios de Escalada x Defensores de Belgrano (1965-04-10): data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- corrigido — Sportivo Dock Sud x Central Córdoba de Rosario (1965-04-10): data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- corrigido — Villa Dálmine x Argentino de Quilmes (1965-04-10): data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- corrigido — Unión x Colón (1965-04-11): data 11/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- corrigido — Quilmes x Arsenal de Sarandí (1965-04-10): data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- corrigido — Sarmiento x San Telmo (1965-04-11): data 11/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- corrigido — Tigre x El Porvenir (1965-04-10): data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- corrigido — Excursionistas x Los Andes (1965-04-10): data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- corrigido — Deportivo Morón x Deportivo Italiano (1965-04-10): data 10/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 17/04/1965 (ARG2-012)
- corrigido — Deportivo Italiano x Almagro (1965-04-17): data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- corrigido — Los Andes x Deportivo Morón (1965-04-17): data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- corrigido — El Porvenir x Excursionistas (1965-04-17): data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- corrigido — San Telmo x Tigre (1965-04-17): data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- corrigido — Arsenal de Sarandí x Sarmiento (1965-04-17): data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- corrigido — Colón x Quilmes (1965-04-18): data 18/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- corrigido — Argentino de Quilmes x Unión (1965-04-17): data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- corrigido — Central Córdoba de Rosario x Villa Dálmine (1965-04-17): data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- corrigido — Defensores de Belgrano x Sportivo Dock Sud (1965-04-17): data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- corrigido — Deportivo Español x Talleres de Remedios de Escalada (1965-04-17): data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- corrigido — Nueva Chicago x Temperley (1965-04-17): data 17/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 24/04/1965 (ARG2-012)
- corrigido — Temperley x All Boys (1965-04-24): data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- corrigido — Talleres de Remedios de Escalada x Nueva Chicago (1965-04-24): data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- corrigido — Sportivo Dock Sud x Deportivo Español (1965-04-24): data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- corrigido — Villa Dálmine x Defensores de Belgrano (1965-04-24): data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- corrigido — Unión x Central Córdoba de Rosario (1965-04-25): data 25/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- corrigido — Quilmes x Argentino de Quilmes (1965-04-24): data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- corrigido — Sarmiento x Colón (1965-04-25): data 25/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- corrigido — Tigre x Arsenal de Sarandí (1965-04-24): data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- corrigido — Excursionistas x San Telmo (1965-04-24): data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- corrigido — Deportivo Morón x El Porvenir (1965-04-24): data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- corrigido — Almagro x Los Andes (1965-04-24): data 24/04/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 28/04/1965 (ARG2-012)
- corrigido — Deportivo Español x Almagro (1965-11-09): data 09/11/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 10/11/1965 (ARG2-012)
- corrigido — Villa Dálmine x Almagro (1965-12-15): data 15/12/1965 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em 24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou); a RSSSF dá 14/12/1965 (ARG2-012)
- RC5-498/D-74: empatados nos jogos e pontos na ordem da tabela da página (arg2-65:871): 14º-15º: Defensores de Belgrano, Sarmiento; 18º-19º: El Porvenir, Sportivo Dock Sud

### 1966

- tabela publicada x jogos — arg2-66:24: Tigre tabela [42, 17, 9, 16, 56, 55] jogos [42, 17, 9, 16, 55, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-66:24: Central Córdoba de Rosario tabela [42, 12, 10, 20, 43, 54] jogos [42, 12, 10, 20, 44, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1967

- sem ocorrências

### 1968

- sem ocorrências

### 1969

- sem ocorrências

### 1970

- placar da RSSSF fica (ARG2-012): San Telmo 4-2 Defensores de Belgrano (es: 4-3), Deportivo Morón 1-0 Excursionistas (es: 2-0), Defensores de Belgrano 3-1 Liniers (es: 5-2) e Deportivo Español 0-0 Comunicaciones (es: 2-2): com os placares da RSSSF a tabela da 1ª fase fecha (menos 1 gol do Defensores, que a outra tabela da página confirma); com os da es, não
- tabela publicada x jogos — arg2-70:22: Defensores de Belgrano tabela [30, 11, 6, 13, 49, 52] jogos [30, 11, 6, 13, 48, 52] — a outra tabela publicada (arg2-70) fecha com os jogos: o erro é desta tabela
- corrigido — Almagro x Estudiantes de Buenos Aires (1970-07-25): data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- corrigido — Deportivo Español x Social y Deportivo Liniers (1970-07-25): data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- corrigido — Arsenal de Sarandí x Defensores de Belgrano (1970-07-25): data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- corrigido — Deportivo Morón x Comunicaciones (Argentina) (1970-07-25): data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- corrigido — Nueva Chicago x Almirante Brown (1970-07-25): data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- corrigido — All Boys x Ferro Carril Oeste (1970-07-25): data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- corrigido — Excursionistas x San Telmo (1970-07-25): data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- corrigido — Temperley x Tigre (1970-07-25): data 25/07/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 27/07/1970 (ARG2-012)
- corrigido — All Boys x Ferro Carril Oeste (1970-11-07): data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- corrigido — San Telmo x Deportivo Morón (1970-11-07): data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- corrigido — Estudiantes de Buenos Aires x Excursionistas (1970-11-07): data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- corrigido — Arsenal de Sarandí x Almirante Brown (1970-11-07): data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- corrigido — Defensores de Belgrano x Social y Deportivo Liniers (1970-11-07): data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- corrigido — Comunicaciones (Argentina) x Nueva Chicago (1970-11-07): data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- corrigido — Tigre x Temperley (1970-11-07): data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- corrigido — Deportivo Español x Almagro (1970-11-07): data 07/11/1970 pela Wikipédia em espanhol e pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª fase em 04/11 e 1ª do Reclasificación em 07/11); a RSSSF dá 05/11/1970 (ARG2-012)
- rebaixados: Tigre (fontes: RSSSF)

### 1971

- tabela publicada x jogos — arg2-71:25: Lanús tabela [28, 17, 7, 4, 66, 31] jogos [28, 17, 7, 4, 66, 34] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- RC5-475/D-74: ordem dentro da fase alcançada pela tabela da página (arg2-71:463)
- rebaixados: Defensores de Belgrano (fontes: RSSSF)

### 1972

- rebaixados: Deportivo Español, Excursionistas (fontes: RSSSF)

### 1973

- tabela publicada x jogos — arg2-73:22: Platense tabela [36, 13, 13, 10, 57, 48] jogos [36, 14, 13, 9, 57, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-73:22: Arsenal de Sarandí tabela [36, 12, 11, 13, 44, 52] jogos [36, 11, 11, 14, 42, 52] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1974

- sem ocorrências

### 1975

- placar da RSSSF fica (ARG2-012): Tigre 3-1 Lanús (es: 2-1) e Sarmiento 4-3 Dock Sud (es: 3-0): com os placares da RSSSF as linhas fecham com a tabela publicada; com os da es, não. Nueva Chicago x Flandria (2-0 em campo), Central Córdoba (Rosario) x Dock Sud e San Telmo x Sarmiento (W.O.; a es dá 2-1 e 3-1) ficam com a decisão da página
- tabela publicada x jogos — arg2-75:23: Quilmes tabela [38, 24, 10, 4, 70, 30] jogos [38, 24, 11, 3, 70, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-75:23: San Telmo tabela [38, 19, 15, 4, 69, 41] jogos [38, 19, 15, 4, 66, 40] — a outra tabela publicada (arg2-75) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-75:23: Central Córdoba de Rosario tabela [38, 18, 8, 12, 58, 45] jogos [38, 18, 8, 12, 56, 44] — a outra tabela publicada (arg2-75) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-75:23: Arsenal de Sarandí tabela [38, 14, 11, 13, 47, 42] jogos [38, 13, 12, 13, 47, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-75:23: Sportivo Dock Sud tabela [38, 5, 15, 18, 35, 69] jogos [38, 5, 15, 18, 37, 68] — a diferença vem de Central Córdoba de Rosario x Sportivo Dock Sud (1975-08-14), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- W.O./pontos para o visitante — Nueva Chicago 2-0 Flandria (1975-04-19): Later Flandria won points
- W.O./pontos para o mandante — Central Córdoba de Rosario Sportivo Dock Sud (1975-08-14)
- W.O./pontos para o mandante — San Telmo Sarmiento (1975-08-14)

### 1976 1º

- primeiro dos dois campeonatos de 1976, cada um com seu campeão e acesso
- tabela publicada x jogos — arg2-76:28: Platense tabela [19, 10, 6, 3, 32, 21] jogos [19, 10, 6, 3, 32, 20] — a outra tabela publicada (arg2-76) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-76:28: Central Córdoba de Rosario tabela [19, 8, 6, 5, 25, 15] jogos [19, 8, 6, 5, 25, 16] — a outra tabela publicada (arg2-76) fecha com os jogos: o erro é desta tabela
- W.O./pontos para o visitante — Los Andes Talleres de Remedios de Escalada (1976-04-03): awarded 0-1
- não jogado — Central Córdoba de Rosario Almagro (1976-06-25): not played
- não jogado — Los Andes Tigre (1976-07-13): not played

### 1976 2º

- segundo dos dois campeonatos de 1976, com o grupo do rebaixamento do ano
- tabela publicada x jogos — arg2-76:870: Villa Dálmine tabela [5, 1, 0, 4, 5, 12] jogos [5, 1, 0, 4, 5, 11] — a diferença vem de Central Córdoba de Rosario x Villa Dálmine (1976-12-18), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-76:870: Central Córdoba de Rosario tabela [5, 1, 0, 4, 2, 9] jogos [5, 1, 0, 4, 2, 8] — a diferença vem de Central Córdoba de Rosario x Villa Dálmine (1976-12-18), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- rebaixados: Sarmiento, Sportivo Dock Sud (fontes: RSSSF)
- W.O./pontos para o mandante — Central Córdoba de Rosario Tigre (1976-12-15): awarded 1-0; Tigre 2 points deducted
- decidido fora de campo — Central Córdoba de Rosario Villa Dálmine (1976-12-18): awarded 0-1 to both teams and 2 points deducted

### 1977

- tabela publicada x jogos — arg2-77:22: Defensores de Belgrano tabela [36, 13, 14, 9, 56, 48] jogos [36, 12, 15, 9, 55, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-77:22: Villa Dálmine tabela [36, 11, 16, 9, 47, 52] jogos [36, 11, 17, 8, 47, 51] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados das fontes não reconhecidos como clube desta edição: Talleres (RSSSF arg2-77:628; Talleres, fora da edição)
- rebaixados: Central Córdoba de Rosario, Comunicaciones (Argentina), Deportivo Morón (fontes: RSSSF)

### 1978

- tabela publicada x jogos — arg2-78:22: Almirante Brown tabela [34, 17, 12, 5, 52, 37] jogos [34, 17, 12, 5, 51, 38] — a diferença vem de Nueva Chicago x Almirante Brown (1978-04-15), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-78:22: Deportivo Italiano tabela [34, 10, 13, 11, 47, 47] jogos [34, 10, 13, 11, 47, 52] — a diferença vem de Nueva Chicago x Deportivo Italiano (1978-05-13), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-78:22: El Porvenir tabela [34, 12, 8, 14, 46, 55] jogos [34, 12, 8, 14, 44, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-78:22: Nueva Chicago tabela [34, 9, 14, 11, 45, 49] jogos [34, 9, 14, 11, 51, 48] — a diferença vem de Nueva Chicago x Almirante Brown (1978-04-15), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-78:22: Almagro tabela [34, 8, 16, 10, 42, 50] jogos [34, 8, 16, 10, 43, 50] — a diferença vem de San Telmo x Almagro (1978-10-21), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-78:22: Arsenal de Sarandí tabela [34, 8, 15, 11, 44, 47] jogos [34, 8, 15, 11, 44, 45] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-78:22: San Telmo tabela [34, 11, 5, 18, 52, 64] jogos [34, 11, 5, 18, 52, 65] — a diferença vem de San Telmo x Almagro (1978-10-21), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- rebaixados: Lanús, San Telmo (fontes: RSSSF)
- W.O./pontos para o visitante — Nueva Chicago 1-0 Almirante Brown (1978-04-15): Later Almirante Brown won points
- W.O./pontos para o visitante — Nueva Chicago 5-2 Deportivo Italiano (1978-05-13): Later Deportivo Italiano won points
- W.O./pontos para o mandante — San Telmo 1-1 Almagro (1978-10-21): Later San Telmo won points

### 1979

- rebaixados: Flandria (fontes: RSSSF)

### 1980

- rebaixados: Chacarita Juniors (fontes: RSSSF)

### 1981

- tabela publicada x jogos — arg2-81:25: Atlanta tabela [42, 16, 11, 15, 56, 63] jogos [42, 16, 11, 15, 56, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Almagro, Villa Dálmine (fontes: RSSSF)

### 1982

- tabela publicada x jogos — arg2-82:25: Deportivo Armenio tabela [42, 15, 13, 14, 52, 53] jogos [42, 15, 13, 14, 52, 52] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-82:50: San Lorenzo tabela [42, 23, 11, 8, 56, 27] jogos [42, 23, 11, 8, 57, 27] — a diferença vem de Deportivo Morón x San Lorenzo (1982-05-22), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-82:50: Temperley tabela [42, 15, 14, 13, 59, 49] jogos [42, 15, 14, 13, 59, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-82:50: Deportivo Italiano tabela [42, 16, 12, 14, 51, 43] jogos [42, 16, 12, 14, 51, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-82:50: Lanús tabela [42, 12, 17, 13, 43, 43] jogos [42, 12, 17, 13, 42, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-82:50: Deportivo Morón tabela [42, 11, 15, 16, 43, 62] jogos [42, 11, 15, 16, 43, 63] — a diferença vem de Deportivo Morón x San Lorenzo (1982-05-22), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-82:50: All Boys tabela [42, 10, 16, 16, 44, 56] jogos [42, 10, 16, 16, 44, 57] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- vice pela lista oficial: Atlanta (a tabela o punha em 4º)
- rebaixados das fontes não reconhecidos como clube desta edição: Talleres (RSSSF arg2-82:823; Talleres, fora da edição)
- rebaixados: Argentino de Quilmes (fontes: RSSSF)
- W.O./pontos para o mandante — Deportivo Morón 1-1 San Lorenzo (1982-05-22): Suspended in 88'; later Morón won points 1-0

### 1983

- tabela publicada x jogos — arg2-83:25: Deportivo Armenio tabela [42, 11, 17, 14, 50, 50] jogos [42, 10, 17, 15, 50, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-83:46: Atlanta tabela [42, 18, 17, 7, 60, 40] jogos [42, 19, 17, 6, 63, 40] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- vice pela lista oficial: Chacarita Juniors (a tabela o punha em 10º)
- rebaixados: Central Córdoba de Rosario, Villa Dálmine (fontes: RSSSF)
- decidido fora de campo — Villa Dálmine 1-3 Colón (1983-10-22): Suspended in 74'; awarded 0-3

### 1984

- rebaixados: Arsenal de Sarandí, Deportivo Armenio (fontes: RSSSF)

### 1985

- placar da RSSSF fica (ARG2-012): Talleres (RE) x Deportivo Italiano (1-0 na es): fica a decisão do tribunal da página
- tabela publicada x jogos — arg2-85:28: Talleres de Remedios de Escalada tabela [42, 7, 17, 18, 33, 63] jogos [42, 7, 17, 18, 32, 67] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-85:53: Deportivo Italiano tabela [42, 13, 16, 13, 48, 40] jogos [42, 13, 16, 13, 52, 39] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-85:785: Deportivo Italiano tabela [42, 13, 16, 13, 48, 40] jogos [42, 13, 16, 13, 52, 39] — a diferença vem de Talleres de Remedios de Escalada x Deportivo Italiano (1985-07-13), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-85:785: Talleres de Remedios de Escalada tabela [42, 7, 17, 18, 33, 63] jogos [42, 7, 17, 18, 32, 67] — a diferença vem de Talleres de Remedios de Escalada x Deportivo Italiano (1985-07-13), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- rebaixados: Sarmiento, Talleres de Remedios de Escalada (fontes: RSSSF)
- W.O./pontos para o mandante — Talleres de Remedios de Escalada 1-4 Deportivo Italiano (1985-07-13): Later Talleres won points; 2-0

### 1986/87

- rebaixados: Atlético Concepción, Central Norte, Unión de Villa Krause (fontes: RSSSF)

### 1987/88

- rebaixados: Ferro Carril Oeste de General Pico, Gimnasia de Jujuy, Guaraní Antonio Franco (fontes: RSSSF)

### 1988/89

- rebaixados: Chacarita Juniors, Estación Quequén, Temperley (fontes: RSSSF)
- decidido fora de campo — Central Córdoba de Santiago del Estero 0-0 Huracán (1988-08-27): Suspended in 83'; awarded 0-1

### 1989/90

- rebaixados: Deportivo Armenio, Los Andes, Olimpo (fontes: RSSSF)
- decidido fora de campo — Central Córdoba de Santiago del Estero 1-0 Atlético Tucumán (1990-05-19): Suspended in 49'; awarded 0-1

### 1990/91

- placar da RSSSF fica (ARG2-012): Almirante Brown 3-1 Deportivo Morón (es: 3-0): com o placar da RSSSF a tabela publicada fecha; com o da es, não
- vice pela lista oficial: Atlético Tucumán (a tabela o punha em 3º)
- rebaixados: Atlanta, Cipolletti, Tigre (fontes: RSSSF)
- decidido fora de campo — Racing de Córdoba 0-0 Quilmes (1990-10-31): Suspended in 30'; in Nov 8 awarded 0-1
- decidido fora de campo — Belgrano 1-1 San Martín de Tucumán (1991-04-27): Suspended in 68'; awarded 0-1

### 1991/92

- tabela publicada x jogos — arg2-92:23: Almirante Brown tabela [42, 19, 14, 9, 56, 38] jogos [42, 19, 14, 9, 55, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-92:23: Deportivo Italiano tabela [42, 10, 18, 14, 42, 43] jogos [42, 10, 18, 14, 43, 44] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Central Córdoba de Santiago del Estero, Deportivo Maipú, San Martín de San Juan (fontes: RSSSF)
- decidido fora de campo — Central Córdoba de Santiago del Estero 1-0 Instituto (1992-05-24): Later awarded 1-2

### 1992/93

- rebaixados: Defensa y Justicia, Racing de Córdoba, Villa Dálmine (fontes: RSSSF)

### 1993/94

- tabela publicada x jogos — arg2-94:23: San Martín de Tucumán tabela [42, 14, 19, 9, 51, 39] jogos [42, 14, 18, 10, 51, 40] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-94:23: Sarmiento tabela [42, 9, 18, 15, 43, 55] jogos [42, 9, 19, 14, 43, 54] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Chaco For Ever, Ituzaingó, Sarmiento (fontes: RSSSF)

### 1994/95

- rebaixado nas fontes (nota da tabela publicada ("Relegated")); na edição seguinte (1995/96) só joga o mata-mata (Reducido: quartas de final, 2 jogo(s)), não a fase regular: Deportivo Italiano, marcado (a marca da fonte vale; RC5-417)
- rebaixados: Deportivo Italiano, Deportivo Laferrere, Talleres de Remedios de Escalada (fontes: RSSSF)

### 1995/96

- sem ocorrências

### 1996/97

- tabela publicada x jogos — arg2-97:1257: Instituto tabela [16, 9, 1, 6, 35, 29] jogos [16, 9, 1, 6, 31, 29] — a outra tabela publicada (arg2-97) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-97:1257: San Martín de Tucumán tabela [16, 6, 4, 6, 26, 26] jogos [16, 6, 4, 6, 26, 22] — a outra tabela publicada (arg2-97) fecha com os jogos: o erro é desta tabela
- jogo interzonal repetido na outra subzona — Instituto x Atlético Rafaela (arg2-97:297): fica de fora
- jogo interzonal repetido na outra subzona — Olimpo x Cipolletti (arg2-97:298): fica de fora
- jogo interzonal repetido na outra subzona — Chaco For Ever x Gimnasia de Concepción del Uruguay (arg2-97:299): fica de fora
- jogo interzonal repetido na outra subzona — San Martín de San Juan x Godoy Cruz (arg2-97:301): fica de fora
- jogo interzonal repetido na outra subzona — Gimnasia y Tiro x Juventud Antoniana (arg2-97:302): fica de fora
- jogo interzonal repetido na outra subzona — Belgrano x Talleres (arg2-97:303): fica de fora
- jogo interzonal repetido na outra subzona — Douglas Haig x Aldosivi (arg2-97:304): fica de fora
- jogo interzonal repetido na outra subzona — Atlético Tucumán x San Martín de Tucumán (arg2-97:305): fica de fora
- jogo interzonal repetido na outra subzona — Godoy Cruz x San Martín de San Juan (arg2-97:382): fica de fora
- jogo interzonal repetido na outra subzona — Talleres x Belgrano (arg2-97:383): fica de fora
- jogo interzonal repetido na outra subzona — Aldosivi x Douglas Haig (arg2-97:384): fica de fora
- jogo interzonal repetido na outra subzona — Atlético Rafaela x Instituto (arg2-97:386): fica de fora
- jogo interzonal repetido na outra subzona — Cipolletti x Olimpo (arg2-97:387): fica de fora
- jogo interzonal repetido na outra subzona — Gimnasia de Concepción del Uruguay x Chaco For Ever (arg2-97:388): fica de fora
- jogo interzonal repetido na outra subzona — Juventud Antoniana x Gimnasia y Tiro (arg2-97:389): fica de fora
- jogo interzonal repetido na outra subzona — San Martín de Tucumán x Atlético Tucumán (arg2-97:390): fica de fora
- jogo interzonal repetido na outra subzona — Almagro x Estudiantes de Buenos Aires (arg2-97:685): fica de fora
- jogo interzonal repetido na outra subzona — Arsenal de Sarandí x Deportivo Italiano (arg2-97:686): fica de fora
- jogo interzonal repetido na outra subzona — Deportivo Morón x Almirante Brown (arg2-97:687): fica de fora
- jogo interzonal repetido na outra subzona — Los Andes x Temperley (arg2-97:688): fica de fora
- jogo interzonal repetido na outra subzona — Chacarita Juniors x Atlanta (arg2-97:689): fica de fora
- jogo interzonal repetido na outra subzona — All Boys x Nueva Chicago (arg2-97:690): fica de fora
- jogo interzonal repetido na outra subzona — Quilmes x Argentinos Juniors (arg2-97:692): fica de fora
- jogo interzonal repetido na outra subzona — Sarmiento x Central Córdoba de Rosario (arg2-97:693): fica de fora
- jogo interzonal repetido na outra subzona — Deportivo Italiano x Arsenal de Sarandí (arg2-97:769): fica de fora
- jogo interzonal repetido na outra subzona — Atlanta x Chacarita Juniors (arg2-97:770): fica de fora
- jogo interzonal repetido na outra subzona — Central Córdoba de Rosario x Sarmiento (arg2-97:771): fica de fora
- jogo interzonal repetido na outra subzona — Nueva Chicago x All Boys (arg2-97:772): fica de fora
- jogo interzonal repetido na outra subzona — Estudiantes de Buenos Aires x Almagro (arg2-97:773): fica de fora
- jogo interzonal repetido na outra subzona — Almirante Brown x Deportivo Morón (arg2-97:775): fica de fora
- jogo interzonal repetido na outra subzona — Argentinos Juniors x Quilmes (arg2-97:776): fica de fora
- jogo interzonal repetido na outra subzona — Temperley x Los Andes (arg2-97:778): fica de fora
- rebaixados: Gimnasia de Concepción del Uruguay, Juventud Antoniana, Sarmiento, Temperley (fontes: RSSSF)

### 1997/98

- suspenso e não repetido — Banfield 4-1 Los Andes (1997-08-31): fica o placar (Suspended in 69')
- suspenso e não repetido — Deportivo Morón 0-2 Atlanta (1997-09-20): fica o placar (Suspended in 80')
- suspenso e não repetido — San Miguel (Argentina) 0-3 Deportivo Morón (1998-03-04): fica o placar (Suspended in 76')
- rebaixado nas fontes (nota da tabela publicada ("Relegated")), mas joga a edição seguinte desta liga: Douglas Haig, não marcado
- rebaixados: Almirante Brown, Chaco For Ever, Deportivo Italiano (fontes: RSSSF)

### 1998/99

- tabela publicada x jogos — arg2-99:392: Chacarita Juniors tabela [32, 19, 6, 7, 50, 28] jogos [32, 19, 6, 7, 50, 27] — a diferença vem de Chacarita Juniors x Deportivo Morón (1998-12-08), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-99:392: All Boys tabela [32, 14, 9, 9, 46, 40] jogos [31, 13, 9, 9, 43, 39] — a diferença vem de All Boys x Nueva Chicago (1999-03-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-99:392: Nueva Chicago tabela [32, 11, 11, 10, 45, 39] jogos [31, 11, 11, 9, 45, 36] — a diferença vem de All Boys x Nueva Chicago (1999-03-20), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-99:392: Central Córdoba de Rosario tabela [32, 10, 13, 9, 43, 41] jogos [32, 10, 13, 9, 44, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-99:392: Deportivo Español tabela [32, 11, 10, 11, 47, 46] jogos [32, 11, 10, 11, 46, 46] — a diferença vem de Nueva Chicago x Deportivo Español (1999-06-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-99:392: Almagro tabela [32, 8, 12, 12, 35, 50] jogos [32, 8, 12, 12, 36, 50] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-99:392: Deportivo Morón tabela [32, 7, 12, 13, 32, 38] jogos [32, 7, 12, 13, 33, 38] — a diferença vem de Chacarita Juniors x Deportivo Morón (1998-12-08), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-99:392: Los Andes tabela [32, 4, 16, 12, 29, 42] jogos [32, 4, 16, 12, 29, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-99:745: Instituto tabela [30, 17, 6, 7, 57, 30] jogos [30, 16, 7, 7, 57, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-99:745: Olimpo tabela [30, 11, 10, 9, 43, 44] jogos [30, 10, 11, 9, 43, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-99:745: Aldosivi tabela [30, 12, 6, 12, 39, 41] jogos [30, 13, 6, 11, 39, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-99:745: San Martín de Mendoza tabela [30, 10, 8, 12, 36, 42] jogos [30, 10, 8, 12, 36, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-99:745: Gimnasia de Concepción del Uruguay tabela [30, 10, 7, 13, 41, 41] jogos [30, 10, 7, 13, 40, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-99:745: Gimnasia y Tiro tabela [30, 8, 10, 12, 37, 45] jogos [30, 8, 9, 13, 36, 45] — a diferença vem de Gimnasia y Tiro x Douglas Haig (1998-11-05), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg2-99:745: Huracán de Corrientes tabela [30, 7, 8, 15, 29, 47] jogos [30, 7, 10, 13, 32, 47] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-99:745: Douglas Haig tabela [30, 6, 7, 17, 37, 56] jogos [30, 6, 6, 18, 33, 55] — a diferença vem de Gimnasia y Tiro x Douglas Haig (1998-11-05), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- suspenso e não repetido — Douglas Haig 0-2 Aldosivi (1998-11-26): fica o placar (Abandoned 4-2 at 70' because of incidents Awarded 0-2 to Douglas Haig and 2-4 to Aldosivi)
- decidido fora de campo — Chacarita Juniors Deportivo Morón (1998-12-08): placar em campo 0-0; Abandoned 0-0 at 37' because of incidents. Awarded 0-1 to both teams
- abandonado/suspenso, sem valer — All Boys Nueva Chicago (1999-03-20): Abandoned 3-0 at 87' because of incidents. Score allowed to stand
- decidido fora de campo — Gimnasia y Tiro Douglas Haig (1998-11-05): Abandoned 1-1 at 69' because of incidents. Awarded 0-1
- decidido fora de campo — Nueva Chicago Deportivo Español (1999-06-03)

### 1999/00

- tabela publicada x jogos — arg2-00:1243: Independiente Rivadavia tabela [30, 13, 6, 11, 52, 53] jogos [30, 13, 6, 11, 53, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-00:1243: Godoy Cruz tabela [30, 11, 7, 12, 42, 37] jogos [30, 12, 7, 11, 42, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-00:1243: Gimnasia y Tiro tabela [30, 11, 7, 12, 41, 42] jogos [30, 11, 7, 12, 41, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-00:1243: San Martín de Tucumán tabela [30, 6, 10, 14, 25, 46] jogos [30, 6, 10, 14, 24, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — Deportivo Español Huracán (1999-08-14): awarded 1-0 because of ineligible player Héctor González; originally 1-5
- abandonado/suspenso, sem valer — Quilmes Nueva Chicago (1999-11-06): abandoned because of incidents

### 2000/01

- tabela publicada x jogos — arg2-01:437: Platense tabela [24, 9, 6, 9, 32, 25] jogos [24, 9, 6, 9, 33, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-01:1208: San Martín de Tucumán tabela [32, 9, 5, 18, 35, 42] jogos [32, 9, 5, 18, 36, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- abandonado/suspenso, sem valer — Platense All Boys (2001-03-11): Abandoned before beginning because of incidents
- abandonado/suspenso, sem valer — Villa Mitre Gimnasia de Jujuy (2000-12-03): Abandoned 1-0 at 77' because of incidents
- decidido fora de campo — General Paz Juniors Gimnasia de Concepción del Uruguay (2000-12-03): Abandoned 2-4 at 85' because of incidents; Awarded 0-4
- abandonado/suspenso, sem valer — San Martín de Mendoza Platense (2001-04-29): Abandoned 1-0 at 45' - Referee has injured and Platense left the playground

### 2001/02

- tabela publicada x jogos — arg2-02:16: Defensa y Justicia tabela [24, 9, 6, 9, 32, 36] jogos [23, 9, 6, 8, 31, 33] — a outra tabela publicada (arg2-02) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-02:16: Independiente Rivadavia tabela [24, 7, 10, 7, 31, 24] jogos [24, 7, 10, 7, 32, 24] — a outra tabela publicada (arg2-02) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-02:16: Godoy Cruz tabela [24, 5, 6, 13, 33, 47] jogos [23, 4, 6, 13, 30, 46] — a outra tabela publicada (arg2-02) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-02:16: Tigre tabela [24, 3, 5, 16, 27, 47] jogos [24, 3, 5, 16, 27, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-02:972: Central Córdoba de Rosario tabela [14, 9, 3, 2, 30, 21] jogos [14, 9, 3, 2, 30, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-02:972: Tigre tabela [14, 2, 2, 10, 12, 24] jogos [14, 2, 2, 10, 12, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-02:1351: Defensa y Justicia tabela [38, 16, 9, 13, 56, 55] jogos [37, 16, 9, 12, 55, 52] — a outra tabela publicada (arg2-02) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-02:1351: Godoy Cruz tabela [38, 12, 11, 15, 51, 62] jogos [37, 11, 11, 15, 52, 61] — a outra tabela publicada (arg2-02) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-02:1351: Independiente Rivadavia tabela [38, 10, 14, 14, 41, 44] jogos [38, 10, 14, 14, 42, 44] — a outra tabela publicada (arg2-02) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-02:1351: Tigre tabela [38, 5, 7, 26, 39, 72] jogos [38, 5, 7, 26, 39, 73] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- punição sem conferir com a linha: Quilmes -3 (RSSSF arg2-02, linha 972: 6V 2E 20 pts, marca «[*]: arg2-02, linha 982: 3 points deducted in General Table»): fora do ajuste
- vice pela lista oficial: Quilmes (a tabela o punha em 5º)
- abandonado/suspenso, sem valer — Tigre San Martín de Mendoza (2001-12-04): Abandoned 1-1 at 34' because of incidents

### 2002/03

- tabela publicada x jogos — arg2-03:17: Instituto tabela [19, 9, 5, 5, 29, 17] jogos [19, 9, 5, 5, 31, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-03:17: Juventud Antoniana tabela [19, 8, 5, 6, 20, 22] jogos [19, 8, 5, 6, 19, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-03:17: Huracán de Tres Arroyos tabela [19, 7, 6, 6, 26, 23] jogos [19, 7, 6, 6, 26, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-03:17: Los Andes tabela [19, 5, 7, 7, 25, 28] jogos [19, 5, 7, 7, 24, 27] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-03:559: Defensa y Justicia tabela [19, 6, 6, 7, 18, 22] jogos [19, 6, 6, 7, 19, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-03:1095: Instituto tabela [38, 15, 15, 8, 49, 37] jogos [38, 15, 15, 8, 51, 38] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-03:1095: Huracán de Tres Arroyos tabela [38, 16, 7, 15, 56, 46] jogos [38, 16, 7, 15, 56, 47] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-03:1095: Defensa y Justicia tabela [38, 15, 10, 13, 46, 43] jogos [38, 15, 10, 13, 47, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-03:1095: Juventud Antoniana tabela [38, 14, 11, 13, 36, 40] jogos [38, 14, 11, 13, 35, 39] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-03:1095: Los Andes tabela [38, 10, 15, 13, 50, 58] jogos [38, 10, 15, 13, 49, 57] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — El Porvenir Comisión de Actividades Infantiles (2002-08-26): Abandoned 0-0 at 78' because of light cut. Awarded 0-0

### 2003/04

- tabela publicada x jogos — arg2-04:16: Belgrano tabela [19, 8, 5, 6, 24, 19] jogos [19, 8, 5, 6, 24, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:16: Gimnasia de Jujuy tabela [19, 7, 6, 6, 24, 24] jogos [18, 6, 6, 6, 22, 23] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-04:16: Defensores de Belgrano tabela [19, 6, 8, 5, 27, 19] jogos [19, 6, 8, 5, 28, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:16: Huracán tabela [19, 6, 8, 5, 18, 20] jogos [19, 6, 8, 5, 19, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:16: Juventud Antoniana tabela [19, 7, 4, 8, 25, 27] jogos [19, 7, 4, 8, 25, 28] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:16: Tiro Federal tabela [19, 4, 11, 4, 26, 28] jogos [18, 4, 11, 3, 25, 26] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-04:16: Unión tabela [19, 4, 9, 6, 19, 22] jogos [19, 4, 9, 6, 20, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:16: El Porvenir tabela [19, 5, 6, 8, 19, 26] jogos [19, 5, 6, 8, 18, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:16: San Martín de San Juan tabela [19, 4, 6, 9, 18, 27] jogos [19, 5, 6, 8, 18, 27] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:540: Instituto tabela [19, 7, 3, 9, 22, 24] jogos [19, 7, 3, 9, 22, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:540: Comisión de Actividades Infantiles tabela [19, 6, 2, 11, 22, 24] jogos [19, 6, 2, 11, 23, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:1082: Instituto tabela [38, 17, 9, 12, 56, 46] jogos [38, 17, 9, 12, 56, 45] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:1082: Belgrano tabela [38, 15, 12, 11, 46, 34] jogos [38, 15, 12, 11, 46, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:1082: Ferro Carril Oeste tabela [38, 15, 9, 14, 46, 37] jogos [38, 15, 9, 14, 43, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:1082: Huracán tabela [38, 13, 15, 10, 49, 48] jogos [38, 13, 15, 10, 50, 49] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:1082: El Porvenir tabela [38, 14, 10, 14, 45, 42] jogos [38, 14, 10, 14, 44, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:1082: Tiro Federal tabela [38, 12, 14, 12, 53, 54] jogos [37, 12, 14, 11, 52, 52] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-04:1082: Gimnasia de Jujuy tabela [38, 13, 10, 15, 50, 56] jogos [37, 12, 10, 15, 48, 55] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — arg2-04:1082: Defensa y Justicia tabela [38, 14, 9, 15, 49, 56] jogos [38, 13, 9, 16, 49, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:1082: Comisión de Actividades Infantiles tabela [38, 13, 8, 17, 54, 54] jogos [38, 13, 8, 17, 55, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:1082: Unión tabela [38, 11, 14, 13, 47, 51] jogos [38, 11, 14, 13, 48, 52] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:1082: Defensores de Belgrano tabela [38, 11, 13, 14, 48, 45] jogos [38, 11, 13, 14, 49, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2-04:1082: Juventud Antoniana tabela [38, 10, 12, 16, 42, 59] jogos [38, 10, 12, 16, 42, 60] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados das fontes não reconhecidos como clube desta edição: Atlético de Rafaela (RSSSF arg2-04:1164; Atlético Rafaela, fora da edição); Talleres (RSSSF arg2-04:1164; Talleres, fora da edição)

### 2004/05

- tabela publicada x jogos — arg2-05:504: Comisión de Actividades Infantiles tabela [19, 8, 10, 1, 26, 18] jogos [18, 7, 10, 1, 24, 17] — a outra tabela publicada (arg2-05) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-05:504: San Martín de Mendoza tabela [19, 6, 8, 5, 29, 24] jogos [18, 6, 8, 4, 28, 22] — a outra tabela publicada (arg2-05) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-05:1063: Comisión de Actividades Infantiles tabela [38, 16, 13, 9, 44, 38] jogos [37, 15, 13, 9, 42, 37] — a outra tabela publicada (arg2-05) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-05:1063: San Martín de Mendoza tabela [38, 14, 13, 11, 51, 46] jogos [37, 14, 13, 10, 50, 44] — a outra tabela publicada (arg2-05) fecha com os jogos: o erro é desta tabela
- linha de nota que repete o jogo San Martín de Mendoza x Comisión de Actividades Infantiles (arg2-05:814): fica de fora
- linha de nota que repete o jogo San Martín de Mendoza x Comisión de Actividades Infantiles (arg2-05:1115): fica de fora
- punição sem conferir com a linha: Nueva Chicago -9 (RSSSF arg2-05, linha 504: 5V 8E 23 pts, marca «[*]: arg2-05, linha 525: Nueva Chicago temporarily had 9 points deducted for incidents in match against Huracán (Cl»): fora do ajuste
- punição sem conferir com a linha: Nueva Chicago -9 (RSSSF arg2-05, linha 1036: 5V 8E 23 pts, marca «[*]: arg2-05, linha 525: Nueva Chicago temporarily had 9 points deducted for incidents in match against Huracán (Cl»): fora do ajuste

### 2005/06

- rebaixados das fontes não reconhecidos como clube desta edição: Olimpo (RSSSF arg2-06:1201; Olimpo, fora da edição)

### 2006/07

- tabela publicada x jogos — arg2-07:927: Almagro tabela [37, 12, 13, 12, 43, 52] jogos [38, 12, 13, 13, 44, 55] — a outra tabela publicada (arg2-07) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2-07:927: Ferro Carril Oeste tabela [37, 8, 12, 17, 24, 40] jogos [38, 9, 12, 17, 27, 41] — a outra tabela publicada (arg2-07) fecha com os jogos: o erro é desta tabela
- abandonado/suspenso, sem valer — Olimpo Ferro Carril Oeste (2006-10-14): abandoned at 0-1 in 52'
- abandonado/suspenso, sem valer — Tiro Federal Huracán (2007-02-05): at Newell's Old Boys, abandoned at 1-1 in 88'

### 2007/08

- ESPN: 124 jogos casados
- abandonado/suspenso, sem valer — Independiente Rivadavia Nueva Chicago (2007-10-14): (suspended at 0-0 at halftime)

### 2008/09

- ESPN: 377 jogos casados
- decidido fora de campo — Talleres Atlético Tucumán (2009-06-07): awarded 0-4; abandoned at 1-4 in 76'

### 2009/10

- ESPN: 379 jogos casados
- tabela publicada x jogos — arg2-2010:16: Platense tabela [38, 11, 14, 13, 39, 40] jogos [38, 11, 14, 13, 40, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — Independiente Rivadavia Gimnasia de Jujuy (2010-03-10): awarded 0-3; abandoned at 1-3 in 87'
- abandonado/suspenso, sem valer — Atlético Rafaela Comisión de Actividades Infantiles (2010-05-04): abandoned at 1-1 in 46'
- decidido fora de campo — San Martín de San Juan Independiente Rivadavia (2010-05-04): awarded 0-3; abandoned at 1-3 in 73'

### 2010/11

- ESPN: 380 jogos casados

### 2011/12

- ESPN: 380 jogos casados
- tabela publicada x jogos — arg2012:1155: Defensa y Justicia tabela [38, 14, 12, 12, 50, 50] jogos [38, 14, 12, 12, 50, 49] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2012:1155: Huracán tabela [38, 12, 10, 16, 43, 50] jogos [38, 12, 10, 16, 42, 50] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- W.O./pontos para o visitante — Chacarita Juniors 1-1 Atlanta (2012-03-11): Later Atlanta won points 0-1

### 2012/13

- ESPN: 380 jogos casados
- tabela publicada x jogos — arg2013:1472: Olimpo tabela [38, 18, 12, 8, 43, 23] jogos [38, 18, 12, 8, 43, 22] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg2013:1472: Atlético Tucumán tabela [38, 12, 15, 11, 45, 40] jogos [38, 12, 15, 11, 44, 40] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Deportivo Merlo, Nueva Chicago (fontes: RSSSF)

### 2013/14

- ESPN: 461 jogos casados

### 2014 Zona A

- torneio de transição de 2014 em duas zonas, sem campeão (D-49): subiram os 5 primeiros de cada zona (a RSSSF dá o Colón, 1º da Zona A, como campeão)
- ESPN: 112 jogos casados

### 2014 Zona B

- torneio de transição de 2014 em duas zonas, sem campeão (D-49): subiram os 5 primeiros de cada zona (a RSSSF dá o Unión, 1º da Zona B, como campeão)
- ESPN: 111 jogos casados

### 2015

- placar da RSSSF fica (ARG2-012): Sportivo Belgrano 2-1 Gimnasia de Jujuy (es: 3-0; a ESPN também dá 2-1): com o placar da RSSSF a tabela publicada fecha; com o da es, não
- ESPN: 469 jogos casados
- tabela publicada x jogos — arg2015a:1054: Patronato tabela [4, 2, 1, 1, 7, 5] jogos [2, 1, 1, 0, 4, 2] — a outra tabela publicada (arg2015a) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2015a:1054: Ramón Santamarina tabela [4, 2, 1, 1, 7, 5] jogos [2, 1, 1, 0, 4, 2] — a outra tabela publicada (arg2015a) fecha com os jogos: o erro é desta tabela
- rebaixados: Gimnasia de Mendoza, Guaraní Antonio Franco, Sportivo Belgrano de San Francisco, Unión de Mar del Plata (fontes: RSSSF)

### 2016

- ESPN: 231 jogos casados
- rebaixados: Juventud Unida Universitario (fontes: RSSSF)

### 2016/17

- Paraná x All Boys (27/06/2017): abandonado aos 78' com 0-0; o tribunal deu derrota de 0-1 ao Paraná e empate de 0-0 ao All Boys. O pacote guarda o jogo como 0-1 (awd); a tabela publicada dá ao All Boys um empate, e não uma vitória, desse jogo (1 linha de diferença que fica).
- ESPN: 504 jogos casados
- tabela publicada x jogos — arg2017:1281: All Boys tabela [44, 16, 12, 16, 42, 45] jogos [44, 17, 11, 16, 43, 45] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — Atlético Paraná x All Boys (2017-06-27): abandonado aos 78' com 0-0; o tribunal deu 0-1 contra o Paraná e 0-0 para o All Boys (nota da página): a tabela conta derrota para um e empate para o outro
- decidido fora de campo — Atlético Paraná 0-1 All Boys (2017-06-27): abandoned at 0-0 in 78m, awarded on Jul 14

### 2017/18

- ESPN: 310 jogos casados

### 2018/19

- ESPN: 314 jogos casados
- corrigido — Sarmiento x Arsenal de Sarandí (2018-11-13): Sarmiento 2-0 Arsenal suspenso aos 81' com 1-0 e completado em 14/11 (os 9 minutos restantes): vale o 2-0, que a tabela conta

### 2019/20

- abandonado pela pandemia, sem campeão (Atlanta e San Martín de Tucumán lideravam as zonas)
- ESPN: 333 jogos casados

### 2020

- ESPN: 131 jogos casados

### 2021

- ESPN: 590 jogos casados

### 2022

- ESPN: 680 jogos casados
- rebaixados: Ramón Santamarina, Sacachispas (Argentina) (fontes: RSSSF)

### 2023

- ESPN: 668 jogos casados
- corrigido — Flandria x Temperley (2023-09-03): data 03/09/2023 pela Wikipédia em espanhol e pela ESPN (jogo 670386: 03/09/2023, 15h30); a RSSSF dá 02/09/2023 (ARG2-012)

### 2024

- ESPN: 745 jogos casados
- rebaixados: Brown de Adrogué (fontes: RSSSF)

### 2025

- campeão pela final do 1º acesso (Gimnasia de Mendoza 1-1 Deportivo Madryn, 3-0 nos pênaltis); o 2º acesso, pelo reducido, foi do Estudiantes de Río Cuarto (a lista de campeões da RSSSF vai até 2024; campeão pela página da temporada)
- ESPN: 633 jogos casados
- tabela publicada x jogos — arg2025:1276: Talleres tabela [34, 6, 5, 23, 17, 40] jogos [0, 0, 0, 0, 0, 0] — faltam 34 jogo(s) do clube na página
- rebaixado nas fontes (RSSSF (arg2025, linha 1276)), mas joga a edição seguinte desta liga: Colón, não marcado
- rebaixados das fontes não reconhecidos como clube desta edição: Club Atlético Alvarado 34 6 15 13 18- 33 33 (RSSSF arg2025:1278); Club Atlético Defensores Unidos 34 3 12 19 17- 52 21 (RSSSF arg2025:1279); Club Atlético Talleres 34 6 5 23 17- 40 20 (RSSSF arg2025:1280; Talleres, fora da edição)
- rebaixados: Alvarado, Arsenal de Sarandí, Defensores Unidos, Talleres de Remedios de Escalada (fontes: RSSSF)

### 2026

- jogos e tabelas das zonas pela Wikipédia em espanhol ("Campeonato de Primera Nacional 2026", baixada em 23/12/2026 para data/coleta/arg-2/wikipedia/es_2026.txt): 670 jogos (648 das zonas, com 36 interzonais, a final do título e 21 do reducido); as tabelas das duas zonas fecham com os jogos (ARG2-013)
- segunda fonte: a ESPN (liga arg.2, 670 jogos): 668 casados com o mesmo placar e a mesma data; os outros 2 (Güemes 1-3 Tristán Suárez, 03/08, e Deportivo Madryn 3-1 Deportivo Maipú, 14/11, reducido) estão na ESPN com o mesmo placar e a situação "abandonado"/"suspenso"; o placar valeu (a tabela da Zona B fecha com ele e o Madryn seguiu no reducido)
- rebaixados (4) pela legenda das tabelas da Wikipédia: Acassuso e San Miguel (Zona A), Nueva Chicago e Güemes (Zona B)
- conferir com a RSSSF quando ela publicar a temporada (D-30)
- pela Wikipédia em espanhol (a RSSSF ainda não tem; D-30), conferida com a ESPN: campeão Godoy Cruz pela final do 1º acesso (Godoy Cruz 3-1 Tristán Suárez, em Córdoba, 15/11/2026); o 2º acesso, pelo reducido, foi do Deportivo Madryn (final contra o Colón, 1-1 e 3-2)
- ESPN: 668 jogos casados
- corrigido — Güemes x Tristán Suárez (2026-08-03): Güemes 1-3 Tristán Suárez (03/08/2026): abandonado segundo a ESPN; o placar valeu (a tabela da Zona B fecha); autores pelos lances da ESPN, que fecham com o 1-3 (RC5-149)
- corrigido — Deportivo Madryn x Deportivo Maipú (2026-11-14): Deportivo Madryn 3-1 Deportivo Maipú (14/11/2026, reducido): suspenso aos 81' com 3-1; o Tribunal de Disciplina da AFA deu o jogo por terminado com esse placar (es); autores pela es (RC5-149)
- rebaixados: Güemes, Nueva Chicago, San Miguel (Argentina), Sportivo Acassuso (fontes: Wikipédia e RSSSF)

