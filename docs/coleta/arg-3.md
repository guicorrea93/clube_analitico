# 3º nível argentino (Primera B Metropolitana e antecessores) — coleta de dados

Gerado por `python coleta/arg-3/importar.py`. Pacote em `data/coleta/arg-3/pacote/`.

**Escopo (A, ok do Guilherme, 16/12/2026):** o 3º nível de cada época, de 1900 a 2026, com o nome que ele teve: Tercera División (1900-1910), Segunda División (1911-1926), División Intermedia (1927-1932), Tercera División (1933-1949), Primera División Amateur (1950-1961), Segunda División (1962-1973), Primera División C (1974-1985) e Primera B Metropolitana (1986/87 em diante, os clubes diretamente filiados à AFA).

**Edições:** 140, uma por título da lista de campeões do terceiro nível da RSSSF (`arg3champ.html`): ligas rivais em 1912-1914 (Asociación x Federación) e 1919-1926 (Asociación x Amateurs); dois grupos em 2014, sem campeão (D-153, como a D-49 da arg-2). 2019/20 cancelado pela pandemia, sem campeão, e o Torneo Transición 2020 como edição própria, com o Almirante Brown campeão e sem vice (D-154). 1920 da Asociación: campeão o Dock Sud (D-155; a RSSSF dá o Sportivo Avellaneda II). 1967 sem campeão ("not awarded"). 2025 e 2026: campeão pela página da temporada (a lista vai até 2024). Sem jogos de 1900 a 1985 (só o campeão e, onde a lista da Wikipédia es tem, o vice; a RSSSF tem as tabelas de 1937-1969, sem jogos, ainda não lidas). 2004/05 sem os jogos da fase regular (só as tabelas).

**Reservas:** times reservas e terceiros times campeões entram como clube à parte: "<clube> (reservas)" (II), "<clube> (terceiro time)" (III) e "<clube> (time A)" ("A", "B", "C": vários times do clube no mesmo nível).

**Fora do pacote:** o 3º nível do interior (Torneo del Interior, Argentino A, Federal A: competição paralela), os Torneos Zonales Noroeste e Sureste de 1986/87 a 1992/93 (acesso à Nacional B com os clubes do interior), os Relegation Tournaments e os playoffs contra a 4ª divisão (vão com a 4ª), o Torneo Apertura de 1986 da Primera C (transição), os torneios de reclassificação de 1995/96 e o Torneo Complemento de 2021 (vaga na Copa Argentina).

**Fontes:** RSSSF (uma página por temporada, `data/coleta/arg-3/rsssf/arg3-*.html`, 1986/87-2009/10; de 2010/11 em diante, a seção da Primera B das páginas anuais em `data/coleta/arg-1/rsssf/`): base de jogos, fases, grupos, rodadas, datas e autores dos gols; as tabelas da página são a conferência. Wikipédia em espanhol: os jogos de 2012/13 (a página anual da RSSSF não traz o 3º nível) e de 2026, e a ficha como segunda fonte do campeão.

**Regras:** o placar é o da RSSSF. O reducido (playoff pelo 2º acesso) é fase própria ("Reducido: ..."). A promoção contra a 2ª divisão ("Desempate da promoção (contra a 2ª divisão)") e os desempates começam por "Desempate" e não contam na tabela; os clubes da 2ª divisão que só jogam a promoção ficam fora da classificação. A classificação é a tabela publicada quando ela fecha com todos os clubes; sem isso, calculada pela fase alcançada e pelos pontos; o campeão da lista fica em 1º. Pontos por vitória: 2 até 1994/95 e 3 a partir de 1995/96.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1900 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Alumni (terceiro time) | - |
| 1901 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Alumni (terceiro time) | - |
| 1902 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Lomas Juniors | - |
| 1903 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estudiantes de Buenos Aires (terceiro time) | - |
| 1904 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estudiantes de Buenos Aires (terceiro time) | - |
| 1905 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Alumni (terceiro time) | - |
| 1906 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Gimnasia de Buenos Aires | - |
| 1907 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Atlanta (time A) | - |
| 1908 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Banfield (time A) | - |
| 1909 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ferro Carril Oeste (reservas) | - |
| 1910 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Instituto Americano (reservas) | - |
| 1911 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Riachuelo (time B) | - |
| 1912 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Banfield | - |
| 1912 Federación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Tigre (reservas) | - |
| 1913 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Ferro Carril Oeste (terceiro time) | - |
| 1913 Federación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estudiantes (terceiro time) | - |
| 1914 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | San Lorenzo | - |
| 1914 Federación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Tigre Juniors | - |
| 1915 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Martínez | - |
| 1916 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Huracán (terceiro time) | - |
| 1917 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Palermo | - |
| 1918 | 0 | 0 (0) | 0 | 0 | 0 / 0 | San Fernando | - |
| 1919 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | El Porvenir | - |
| 1919 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Barracas (terceiro time) | - |
| 1920 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Dock Sud | - |
| 1920 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | Oriente del Sud | - |
| 1921 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Huracán (terceiro time) | - |
| 1921 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Crespo | - |
| 1922 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Central Argentino (reservas) | - |
| 1922 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | Nacional de Adrogué | - |
| 1923 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Bristol (Argentina) | - |
| 1923 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Acassuso | - |
| 1924 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Leandro N. Alem (1924) | - |
| 1924 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club (terceiro time) | - |
| 1925 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Balcarce (reservas) | - |
| 1925 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | Perla del Plata | - |
| 1926 Asociación | 0 | 0 (0) | 0 | 0 | 0 / 0 | Libertad (Argentina) | - |
| 1926 Amateurs | 0 | 0 (0) | 0 | 0 | 0 / 0 | Racing Club (terceiro time) | - |
| 1927 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Unión de Caseros | - |
| 1928 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Acassuso | - |
| 1929 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Gimnasia y Esgrima de Lanús | - |
| 1930 | 0 | 0 (0) | 0 | 0 | 0 / 0 | La Paternal | - |
| 1931 | 0 | 0 (0) | 0 | 0 | 0 / 0 | 25 de Mayo | - |
| 1932 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Alsina | - |
| 1933 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Alsina (terceiro time) | - |
| 1934 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Excursionistas (terceiro time) | - |
| 1935 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Progresista | - |
| 1936 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Alsina | - |
| 1937 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Acassuso | - |
| 1938 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Los Andes | - |
| 1939 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Boulogne (Argentina) | - |
| 1940 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Nueva Chicago | - |
| 1941 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sportivo Alsina | - |
| 1942 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estudiantes de Buenos Aires | - |
| 1943 | 0 | 0 (0) | 0 | 0 | 0 / 0 | El Porvenir | - |
| 1944 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Barracas Central | - |
| 1945 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Argentino de Quilmes | - |
| 1946 | 0 | 0 (0) | 0 | 0 | 0 / 0 | All Boys | - |
| 1947 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Colegiales | - |
| 1948 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Barracas Central | - |
| 1949 | 0 | 0 (0) | 0 | 0 | 0 / 0 | San Telmo | - |
| 1950 | 0 | 0 (0) | 0 | 0 | 0 / 0 | All Boys | - |
| 1951 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Tiro Federal | - |
| 1952 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Central Córdoba de Rosario | - |
| 1953 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defensores de Belgrano | - |
| 1954 | 0 | 0 (0) | 0 | 0 | 0 / 0 | El Porvenir | - |
| 1955 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Colegiales | - |
| 1956 | 0 | 0 (0) | 0 | 0 | 0 / 0 | San Telmo | - |
| 1957 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Los Andes | - |
| 1958 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defensores de Belgrano | - |
| 1959 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Morón | - |
| 1960 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Español | - |
| 1961 | 0 | 0 (0) | 0 | 0 | 0 / 0 | San Telmo | - |
| 1962 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Italiano | - |
| 1963 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Dálmine | - |
| 1964 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Arsenal de Sarandí | - |
| 1965 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Almirante Brown | - |
| 1966 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Estudiantes de Buenos Aires | - |
| 1967 | 0 | 0 (0) | 0 | 0 | 0 / 0 | None | - |
| 1968 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Comunicaciones (Argentina) | - |
| 1969 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Comunicaciones (Argentina) | - |
| 1970 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Talleres de Remedios de Escalada | - |
| 1971 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Almagro | - |
| 1972 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defensores de Belgrano | - |
| 1973 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Central Córdoba de Rosario | - |
| 1974 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Italiano | - |
| 1975 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Dálmine | - |
| 1976 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Armenio | - |
| 1977 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Sarmiento | - |
| 1978 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Talleres de Remedios de Escalada | - |
| 1979 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Español | - |
| 1980 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Morón | - |
| 1981 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Lanús | - |
| 1982 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Villa Dálmine | - |
| 1983 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Argentino de Rosario | - |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | San Miguel (Argentina) | - |
| 1985 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Defensa y Justicia | - |
| 1986/87 | 18 | 306 (306) | 747 | 0 | 0 / 1 | Quilmes | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1987/88 | 16 | 255 (255) | 592 | 0 | 2 / 0 | Talleres de Remedios de Escalada | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1988/89 | 16 | 263 (263) | 604 | 0 | 1 / 2 | Villa Dálmine | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1989/90 | 17 | 272 (272) | 608 | 0 | 0 / 1 | Deportivo Morón | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1990/91 | 16 | 240 (240) | 528 | 0 | 0 / 1 | Central Córdoba de Rosario | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1991/92 | 17 | 273 (273) | 566 | 0 | 1 / 0 | Ituzaingó | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1992/93 | 18 | 306 (306) | 738 | 0 | 0 / 1 | All Boys | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1993/94 | 18 | 320 (320) | 715 | 0 | 1 / 2 | Chacarita Juniors | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1994/95 | 18 | 321 (321) | 705 | 0 | 1 / 2 | Atlanta | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1995/96 | 19 | 357 (357) | 916 | 0 | 1 / 2 | Deportivo Italiano | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1996/97 | 18 | 320 (320) | 757 | 0 | 6 / 1 | Defensa y Justicia | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1997/98 | 18 | 320 (320) | 824 | 0 | 1 / 2 | El Porvenir | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1998/99 | 18 | 319 (318) | 778 | 0 | 0 / 3 | Argentino de Rosario | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1999/00 | 18 | 320 (320) | 764 | 0 | 0 / 1 | Estudiantes de Buenos Aires | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2000/01 | 20 | 393 (392) | 1014 | 0 | 1 / 0 | Defensores de Belgrano | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2001/02 | 22 | 482 (480) | 1256 | 0 | 0 / 1 | Deportivo Español | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002/03 | 23 | 426 (424) | 977 | 0 | 2 / 3 | Ferro Carril Oeste | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003/04 | 22 | 471 (471) | 1188 | 0 | 0 / 4 | Sarmiento | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2004/05 | 21 | 14 (14) | 37 | 0 | 0 / 0 | Tigre | RSSSF (arg3-05, tabela da temporada regular) mais os jogos do Reducido |
| 2005/06 | 22 | 384 (383) | 916 | 146 | 0 / 3 | Platense | calculada: tabelas publicadas da 1ª fase (com os W.O.) mais os jogos das outras fases |
| 2006/07 | 22 | 476 (475) | 1130 | 0 | 3 / 0 | Almirante Brown | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007/08 | 21 | 433 (432) | 1034 | 0 | 1 / 0 | All Boys | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008/09 | 21 | 433 (433) | 926 | 0 | 1 / 0 | Deportivo Italiano | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009/10 | 21 | 426 (425) | 834 | 0 | 1 / 0 | Almirante Brown | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010/11 | 22 | 472 (472) | 947 | 0 | 1 / 0 | Atlanta | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011/12 | 21 | 432 (432) | 914 | 0 | 0 / 1 | Sarmiento | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012/13 | 21 | 426 (426) | 885 | 0 | 1 / 0 | Villa San Carlos | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013/14 | 21 | 426 (426) | 812 | 0 | 1 / 0 | Nueva Chicago | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014 Grupo A | 11 | 110 (110) | 251 | 0 | 1 / 0 | None | RSSSF (arg2015) |
| 2014 Grupo B | 14 | 116 (116) | 216 | 0 | 1 / 0 | None | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015 | 22 | 470 (470) | 948 | 0 | 1 / 1 | Brown de Adrogué | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016 | 20 | 190 (190) | 389 | 0 | 1 / 0 | Flandria | RSSSF (arg2016) |
| 2016/17 | 19 | 352 (352) | 744 | 0 | 1 / 0 | Deportivo Morón | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017/18 | 18 | 317 (317) | 670 | 0 | 0 / 1 | Platense | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018/19 | 20 | 386 (386) | 755 | 0 | 1 / 0 | Barracas Central | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019/20 | 18 | 225 (225) | 475 | 0 | 2 / 0 | None | RSSSF (arg2020) |
| 2020 | 18 | 52 (52) | 120 | 0 | 3 / 0 | Almirante Brown | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 | 17 | 283 (283) | 660 | 0 | 3 / 0 | Flandria | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 | 17 | 282 (282) | 637 | 0 | 3 / 0 | Defensores Unidos | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 | 17 | 287 (287) | 546 | 0 | 4 / 0 | Talleres de Remedios de Escalada | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 22 | 476 (476) | 929 | 0 | 3 / 0 | Colegiales | RSSSF (arg2024) |
| 2025 | 21 | 434 (434) | 889 | 0 | 8 / 0 | Ferrocarril Midland | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 22 | 475 (475) | 943 | 0 | 0 / 0 | Excursionistas | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1900

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1901

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1902

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1903

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1904

- sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá "Estudiantes IV" (quarto time); fica o da RSSSF (III "B")

### 1905

- sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá "Alumni II" (reservas); fica o da RSSSF (Alumni III)

### 1906

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1907

- sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá "Atlanta", sem designação; fica o da RSSSF (Atlanta "A")

### 1908

- sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá "Banfield", sem designação; fica o da RSSSF (Banfield FC "A")

### 1909

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1910

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1911

- sem jogos: a RSSSF só tem o campeão (lista de campeões); a lista da Wikipédia es dá "Riachuelo II" (reservas), com link para o Club Sportivo Barracas (o Riachuelo se fundiu a ele em 1913); fica o da RSSSF (Riachuelo "B")

### 1912 Asociación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1912 Federación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1913 Asociación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1913 Federación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1914 Asociación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1914 Federación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1915

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1916

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1917

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1918

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1919 Asociación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1919 Amateurs

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1920 Asociación

- sem jogos: a RSSSF só tem o campeão (lista de campeões); campeão Dock Sud (D-155: a AFA, pela Wikipédia es, que o dá campeão vencendo o Huracán III na final; a lista da RSSSF dá o Sportivo Avellaneda II, que não está entre os participantes)
- campeão Sportivo Dock Sud por decisão do Guilherme (D-155); a lista da RSSSF dá Sportivo Avellaneda II

### 1920 Amateurs

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1921 Asociación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1921 Amateurs

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1922 Asociación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1922 Amateurs

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1923 Asociación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1923 Amateurs

- sem jogos: a RSSSF só tem o campeão (lista de campeões); campeão com o nome de época Villa Acassuso (o Sportivo Acassuso de hoje, que usou esse nome de 1922 a 1925; Wikipédia es do Club Atlético Acassuso; D-29 a 3)

### 1924 Asociación

- sem jogos: a RSSSF só tem o campeão (lista de campeões); o campeão "Leandro N. Alem" é outro clube, não o de General Rodríguez (fundado em 1925, pela Wikipédia es do clube; a lista da es dá "Leandro N. Alem (M)", sem link): clube à parte, sem cidade

### 1924 Amateurs

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1925 Asociación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1925 Amateurs

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1926 Asociación

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1926 Amateurs

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1927

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1928

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1929

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1930

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1931

- sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível

### 1932

- sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível

### 1933

- sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível

### 1934

- sem jogos: a RSSSF só tem o campeão (lista de campeões); a Liga profissional não teve 3º nível

### 1935

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1936

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1937

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1938

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1939

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1940

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1941

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1942

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1943

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1944

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1945

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1946

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1947

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1948

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1949

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1950

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1951

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1952

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1953

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1954

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1955

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1956

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1957

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1958

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1959

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1960

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1961

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1962

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1963

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1964

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1965

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1966

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1967

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html); título não atribuído ("not awarded")

### 1968

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1969

- sem jogos: a RSSSF só tem a tabela final (arg3hist.html)

### 1970

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1971

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1972

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1973

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1974

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1975

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1976

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1977

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1978

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1979

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1980

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1981

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1982

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1983

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1984

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1985

- sem jogos: a RSSSF só tem o campeão (lista de campeões)

### 1986/87

- a soma dos jogos não fecha com as tabelas da RSSSF e da Wikipédia es (iguais entre si) em Nueva Chicago x All Boys (fecham All Boys 0-1 Nueva Chicago em 16/08/1986 ou Nueva Chicago 3-2 All Boys em 13/12/1986); fica o placar da RSSSF (sem 3ª fonte)
- tabela publicada x jogos — arg3-87:505: Nueva Chicago tabela [34, 15, 10, 9, 65, 48] jogos [34, 14, 11, 9, 64, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-87:505: Deportivo Merlo tabela [34, 11, 10, 13, 35, 43] jogos [34, 11, 9, 14, 34, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-87:505: All Boys tabela [34, 9, 13, 12, 39, 42] jogos [34, 9, 14, 11, 39, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-87:505: Defensores de Belgrano tabela [34, 9, 12, 13, 43, 55] jogos [34, 10, 12, 12, 44, 54] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-87:505: Berazategui tabela [34, 7, 12, 15, 36, 57] jogos [34, 6, 13, 15, 36, 58] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Comunicaciones (Argentina), Sportivo Dock Sud (fontes: RSSSF)

### 1987/88

- corrigido — Berazategui x Deportivo Morón (None): sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — San Miguel (Argentina) x El Porvenir (None): sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Nueva Chicago x Arsenal de Sarandí (None): sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — All Boys x Argentino de Rosario (None): sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Estudiantes de Buenos Aires x Almagro (None): sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Talleres de Remedios de Escalada x Defensores de Belgrano (None): sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Villa Dálmine x Atlanta (None): sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Deportivo Merlo x Deportivo Laferrere (None): sem data: a página põe a rodada 21 em 12/12/1987, o dia da rodada 20, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Deportivo Laferrere x Atlanta (1988-01-23): suspenso aos 55' com 1-1; depois o Laferrere perdeu os pontos (0-1): as tabelas contam a derrota (Atlanta 10-9-11) (ARG3-011)
- rebaixados: Berazategui (fontes: Wikipédia)
- decidido fora de campo — Deportivo Laferrere 1-1 Atlanta (1988-01-23): Suspended in 55'; later Deportivo Laferrere lost points (0-1)

### 1988/89

- tabela publicada x jogos — arg3-89:31: Nueva Chicago tabela [30, 8, 10, 12, 39, 31] jogos [30, 8, 10, 12, 39, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-89:497: Atlanta tabela [4, 2, 0, 2, 6, 4] jogos [4, 2, 0, 2, 6, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — Deportivo Morón x Arsenal de Sarandí (1988-12-17): suspenso aos 83' e não continuado: vale o 3-0, que as tabelas contam (ARG3-012)
- rebaixados: Argentino de Rosario, Defensores Unidos (fontes: RSSSF)

### 1989/90

- tabela publicada x jogos — arg3-90:31: Ituzaingó tabela [32, 13, 4, 15, 36, 36] jogos [32, 13, 4, 15, 36, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-90:31: Argentino de Quilmes tabela [32, 4, 8, 20, 20, 37] jogos [32, 4, 8, 20, 20, 57] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Argentino de Quilmes, Defensores de Belgrano (fontes: RSSSF)
- decidido fora de campo — Ituzaingó 0-2 Nueva Chicago (1990-01-20): Later Nueva Chicago lost points; awarded 1-0
- decidido fora de campo — Chacarita Juniors 1-1 San Miguel (Argentina) (1990-01-27): Suspended in 83'; later Chacarita Juniors lost point, awarded 0-1

### 1990/91

- tabela publicada x jogos — arg3-91:31: Nueva Chicago tabela [30, 13, 13, 4, 40, 28] jogos [30, 13, 13, 4, 40, 27] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-91:31: Temperley tabela [30, 11, 7, 12, 28, 34] jogos [30, 11, 7, 12, 26, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-91:31: Deportivo Merlo tabela [30, 7, 11, 12, 24, 34] jogos [30, 7, 11, 12, 22, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Berazategui (fontes: Wikipédia)

### 1991/92

- sem ocorrências

### 1992/93

- tabela publicada x jogos — arg3-93:31: Luján tabela [34, 3, 4, 27, 23, 80] jogos [34, 3, 4, 27, 24, 80] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — Tigre x Estudiantes de Buenos Aires (None): sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- corrigido — Los Andes x Chacarita Juniors (None): sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- corrigido — Defensores de Belgrano x Defensores de Cambaceres (None): sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- corrigido — Deportivo Armenio x Comunicaciones (Argentina) (None): sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- corrigido — Almagro x Argentino de Rosario (None): sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- corrigido — Sarmiento x Deportivo Merlo (None): sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- corrigido — All Boys x Atlanta (None): sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- corrigido — Sportivo Dock Sud x El Porvenir (None): sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- corrigido — San Miguel (Argentina) x Luján (None): sem data: a página põe a rodada 8 em 12/12/1992, entre a 7 (22/08) e a 9 (05/09) (erro da página) (ARG3-020)
- rebaixados: Comunicaciones (Argentina), Luján (fontes: RSSSF)

### 1993/94

- a soma dos jogos não fecha com as tabelas da RSSSF e da Wikipédia es (iguais entre si) em Colegiales x Argentino de Rosario (fecham 2-1 em 21/08/1993 ou 0-1 em 18/12/1993); fica o placar da RSSSF (sem 3ª fonte)
- tabela publicada x jogos — arg3-94:344: Argentino de Quilmes tabela [17, 4, 8, 5, 21, 22] jogos [17, 4, 8, 5, 21, 21] — a outra tabela publicada (arg3-94) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-94:344: Colegiales tabela [17, 4, 7, 6, 19, 31] jogos [17, 3, 8, 6, 18, 31] — a outra tabela publicada (arg3-94) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-94:344: Argentino de Rosario tabela [17, 3, 8, 6, 17, 24] jogos [17, 3, 9, 5, 17, 23] — a outra tabela publicada (arg3-94) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-94:670: Argentino de Quilmes tabela [34, 11, 12, 11, 41, 39] jogos [34, 11, 12, 11, 41, 38] — a outra tabela publicada (arg3-94) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-94:670: Argentino de Rosario tabela [34, 8, 13, 13, 31, 47] jogos [34, 8, 14, 12, 31, 46] — a outra tabela publicada (arg3-94) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-94:670: Colegiales tabela [34, 7, 15, 12, 30, 51] jogos [34, 6, 16, 12, 29, 51] — a outra tabela publicada (arg3-94) fecha com os jogos: o erro é desta tabela
- rebaixados: Deportivo Merlo, Villa Dálmine (fontes: RSSSF)

### 1994/95

- tabela publicada x jogos — arg3-95:32: Excursionistas tabela [17, 3, 4, 10, 15, 29] jogos [17, 3, 4, 10, 14, 26] — a outra tabela publicada (arg3-95) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-95:648: Excursionistas tabela [34, 9, 9, 16, 28, 47] jogos [34, 9, 9, 16, 27, 44] — a outra tabela publicada (arg3-95) fecha com os jogos: o erro é desta tabela
- corrigido — Argentino de Rosario x Defensores Unidos (1995-02-08): "Argentino (Rosario) deducted 2 points" em português (RC5-421)
- rebaixados: Excursionistas, Ituzaingó (fontes: RSSSF)

### 1995/96

- tabela publicada x jogos — arg3-96:32: Deportivo Italiano tabela [18, 11, 4, 3, 26, 10] jogos [18, 11, 4, 3, 26, 11] — a outra tabela publicada (arg3-96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-96:32: Sarmiento tabela [18, 10, 2, 6, 25, 19] jogos [18, 10, 2, 6, 27, 19] — a outra tabela publicada (arg3-96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-96:32: El Porvenir tabela [18, 7, 5, 6, 18, 19] jogos [18, 7, 5, 6, 18, 21] — a outra tabela publicada (arg3-96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-96:32: Colegiales tabela [18, 4, 5, 9, 12, 21] jogos [18, 4, 5, 9, 13, 21] — a outra tabela publicada (arg3-96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-96:736: Deportivo Italiano tabela [36, 21, 7, 8, 67, 29] jogos [36, 21, 7, 8, 67, 30] — a outra tabela publicada (arg3-96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-96:736: Sarmiento tabela [36, 17, 9, 10, 51, 36] jogos [36, 17, 9, 10, 53, 36] — a outra tabela publicada (arg3-96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-96:736: El Porvenir tabela [36, 9, 13, 14, 37, 46] jogos [36, 9, 13, 14, 37, 48] — a outra tabela publicada (arg3-96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-96:736: Colegiales tabela [36, 6, 8, 22, 27, 74] jogos [36, 6, 8, 22, 28, 74] — a outra tabela publicada (arg3-96) fecha com os jogos: o erro é desta tabela
- rebaixados: Defensores de Cambaceres (fontes: Wikipédia)
- W.O./pontos para o mandante — El Porvenir 1-2 Sarmiento (1995-08-19): Later El Porvenir won points
- decidido fora de campo — Colegiales Defensores de Belgrano (1996-05-11): placar em campo 0-0; Suspended in 19'; later both teams lost points; Colegiales deducted 3 points

### 1996/97

- tabela publicada x jogos — arg3-97:896: El Porvenir tabela [34, 14, 14, 6, 38, 31] jogos [34, 14, 14, 6, 39, 31] — a outra tabela publicada (arg3-97) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-97:896: Tristán Suárez tabela [34, 13, 10, 11, 38, 42] jogos [34, 13, 9, 12, 38, 43] — a outra tabela publicada (arg3-97) fecha com os jogos: o erro é desta tabela
- rebaixados: Atlético Campana, Ferrocarril Midland (fontes: RSSSF)

### 1997/98

- tabela publicada x jogos — arg3-98:384: Deportivo Laferrere tabela [17, 3, 4, 10, 20, 29] jogos [17, 3, 4, 10, 20, 28] — a outra tabela publicada (arg3-98) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-98:745: Deportivo Laferrere tabela [34, 8, 11, 15, 45, 52] jogos [34, 8, 11, 15, 45, 51] — a outra tabela publicada (arg3-98) fecha com os jogos: o erro é desta tabela
- corrigido — Deportivo Armenio x San Telmo (1997-10-11): 0-0 na página; o 3-0 é o único placar que fecha as tabelas da RSSSF e da es (ARG3-025)
- jogos das linhas 815-872 de arg3-98 em 1998 (o leitor punha o ano de início)
- rebaixados: Colegiales, Defensores Unidos (fontes: RSSSF)

### 1998/99

- tabela publicada x jogos — arg3-99:208: San Telmo tabela [17, 7, 6, 4, 23, 17] jogos [17, 7, 6, 4, 24, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-99:208: Deportivo Italiano tabela [17, 7, 5, 5, 28, 23] jogos [17, 7, 5, 5, 28, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-99:208: General Lamadrid tabela [17, 4, 6, 7, 23, 25] jogos [17, 4, 6, 7, 22, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-99:208: Sportivo Dock Sud tabela [17, 1, 3, 13, 13, 37] jogos [17, 1, 3, 13, 14, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-99:419: Tristán Suárez tabela [17, 6, 7, 4, 18, 15] jogos [17, 6, 7, 4, 19, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-99:440: Tristán Suárez tabela [34, 15, 13, 6, 50, 33] jogos [34, 15, 13, 6, 51, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-99:440: San Telmo tabela [34, 12, 11, 11, 41, 39] jogos [34, 12, 11, 11, 41, 40] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-99:440: Deportivo Italiano tabela [34, 12, 9, 13, 52, 42] jogos [34, 12, 9, 13, 52, 43] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-99:440: General Lamadrid tabela [34, 10, 12, 12, 43, 45] jogos [34, 10, 12, 12, 43, 44] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-99:440: Berazategui tabela [34, 7, 11, 16, 37, 65] jogos [34, 7, 11, 16, 37, 66] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — Temperley x Deportivo Laferrere (1998-09-26): o resto do jogo (23') foi em 29/09/1998, a data ao lado do placar na página; o jogo começou na rodada 5, que a página dá como intervalo: sem data (D-228, QU-005, ARG3-020)
- corrigido — Tristán Suárez x Deportivo Laferrere (1998-10-24): abandonado aos 89' com 3-1, "score allowed to stand": vale o 3-1 (as tabelas contam: Tristán Suárez 34 J 51-33) (ARG3-011)
- rebaixados: Deportivo Laferrere, Sportivo Dock Sud (fontes: Wikipédia)
- abandonado/suspenso, sem valer — Temperley Deportivo Laferrere (1998-09-26): Abandoned 2-2 at 67' because of rain

### 1999/00

- a soma dos jogos não fecha com as tabelas da RSSSF e da Wikipédia es (iguais entre si) em Sarmiento x Berazategui (fecham 2-2 em 30/10/1999 ou Berazategui 3-6 Sarmiento em 08/04/2000); fica o placar da RSSSF (sem 3ª fonte)
- tabela publicada x jogos — arg3-00:392: Brown de Adrogué tabela [34, 17, 9, 8, 56, 34] jogos [34, 16, 10, 8, 55, 34] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-00:392: Deportivo Italiano tabela [34, 16, 11, 7, 45, 25] jogos [34, 16, 11, 7, 46, 25] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-00:392: Sarmiento tabela [34, 12, 11, 11, 47, 42] jogos [34, 12, 11, 11, 46, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-00:392: Berazategui tabela [34, 11, 13, 10, 35, 41] jogos [34, 11, 13, 10, 34, 40] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-00:392: Defensores de Cambaceres tabela [34, 11, 10, 13, 50, 53] jogos [34, 11, 11, 12, 50, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-00:392: Deportivo Armenio tabela [34, 8, 11, 15, 29, 38] jogos [34, 8, 12, 14, 28, 37] — a diferença vem de Leandro N. Alem x Deportivo Armenio (2000-06-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg3-00:392: Leandro N. Alem tabela [34, 5, 8, 21, 34, 65] jogos [34, 5, 8, 21, 34, 64] — a diferença vem de Leandro N. Alem x Deportivo Armenio (2000-06-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg3-00:392: General Lamadrid tabela [34, 2, 9, 23, 26, 69] jogos [34, 2, 9, 23, 28, 71] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — Leandro N. Alem x Deportivo Armenio (2000-06-03): "L.N. Alem awd Deportivo Armenio": a AFA deu a vitória ao Deportivo Armenio, sem placar (RC5-407)
- rebaixados: General Lamadrid, Leandro N. Alem (fontes: Wikipédia)
- W.O./pontos para o visitante — Leandro N. Alem Deportivo Armenio (2000-06-03)

### 2000/01

- corrigido — Defensores de Belgrano x Deportivo Morón (2000-08-05): 0-1 na página; o 0-0 é o único placar que fecha as tabelas da RSSSF e da es (ARG3-025)
- corrigido — San Telmo x Tristán Suárez (None): sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Deportivo Armenio x Defensores de Belgrano (None): sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Berazategui x Almirante Brown (None): sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Temperley x Deportivo Merlo (None): sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Deportivo Morón x Brown de Adrogué (None): sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Flandria x Argentino de Quilmes (None): sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Deportivo Italiano x Colegiales (None): sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- corrigido — Deportivo Español x Talleres de Remedios de Escalada (None): sem data: a página põe a rodada 6 em 12/09/2000, o dia dos jogos adiados da rodada 1, com os mesmos clubes (erro da página) (ARG3-020)
- suspenso e não repetido — Almirante Brown 1-0 Deportivo Morón (2000-12-16): fica o placar (abandoned 1-0 at 57' because of incidents awarded 1-0)
- rebaixados: Berazategui, Colegiales (fontes: Wikipédia)
- decidido fora de campo — Almirante Brown San Telmo (2001-03-10): Abandoned 0-2 at 45' because of incidents. Awarded 0-2
- abandonado/suspenso, sem valer — Atlanta Defensores de Belgrano (2001-04-07): Abandoned before beginning because of incidents
- decidido fora de campo — Temperley Defensores de Belgrano (2001-06-09): Abandoned 0-0 at 45' because of incidents Awarded 0-1

### 2001/02

- a soma dos jogos não fecha com as tabelas da RSSSF e da Wikipédia es (iguais entre si) em San Telmo x Argentino de Quilmes (3-2 em 28/07/2001), Defensores de Cambaceres x Flandria (0-2 em 12/08/2001 ou Flandria 3-1 em 23/02/2002) e San Miguel x Ituzaingó (3-1 em 31/07/2001 ou Ituzaingó 1-2 em 05/03/2002); fica o placar da RSSSF (sem 3ª fonte)
- tabela publicada x jogos — arg3-02:667: Deportivo Italiano tabela [42, 21, 9, 12, 65, 43] jogos [42, 21, 9, 12, 67, 46] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-02:667: Deportivo Armenio tabela [42, 16, 17, 9, 63, 46] jogos [42, 16, 17, 9, 64, 47] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-02:667: All Boys tabela [42, 18, 11, 13, 69, 54] jogos [42, 18, 11, 13, 70, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-02:667: Flandria tabela [42, 16, 14, 12, 52, 55] jogos [42, 15, 15, 12, 50, 45] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-02:667: Argentino de Quilmes tabela [42, 16, 11, 15, 55, 55] jogos [42, 16, 11, 15, 53, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-02:667: Sarmiento tabela [42, 15, 8, 19, 61, 71] jogos [42, 15, 8, 19, 62, 72] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-02:667: San Miguel (Argentina) tabela [42, 13, 13, 16, 53, 54] jogos [42, 13, 13, 16, 53, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-02:667: Defensores de Cambaceres tabela [42, 13, 13, 16, 52, 60] jogos [42, 13, 14, 15, 52, 58] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-02:667: San Telmo tabela [42, 11, 14, 17, 41, 51] jogos [42, 11, 14, 17, 41, 49] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-02:667: Ituzaingó tabela [42, 3, 13, 26, 34, 83] jogos [42, 3, 13, 26, 33, 83] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — Sarmiento x Deportivo Italiano (2002-03-02): abandonado aos 83' com 0-5, "score allowed to stand": vale o 0-5 (as tabelas da RSSSF e da Wikipédia es só fecham assim: Sportivo Italiano 42 J 67-46, Sarmiento 42 J 62-72) (mesmo caso do ARG3-011)
- rebaixados: Deportivo Merlo, Ituzaingó (fontes: Wikipédia)
- abandonado/suspenso, sem valer — Estudiantes de Buenos Aires Almirante Brown (2001-08-12): Abandoned 1-0 at 45' because of incidents
- decidido fora de campo — Deportivo Merlo Estudiantes de Buenos Aires (2002-02-22): AFA decision: awarded 0-1
- abandonado/suspenso, sem valer — Argentino de Rosario Deportivo Morón (2001-12-01): Abandoned 0-0 at 32' because of incidents

### 2002/03

- tabela publicada x jogos — arg3-03:411: Atlanta tabela [22, 7, 9, 6, 24, 22] jogos [22, 7, 9, 6, 24, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-03:411: Argentino de Quilmes tabela [22, 1, 9, 12, 16, 38] jogos [22, 1, 9, 12, 15, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-03:665: Sarmiento tabela [14, 2, 5, 7, 10, 29] jogos [14, 2, 5, 7, 10, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-03:799: Deportivo Laferrere tabela [36, 15, 11, 10, 35, 32] jogos [36, 16, 10, 10, 37, 33] — a outra tabela publicada (arg3-03) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-03:799: Deportivo Italiano tabela [34, 14, 6, 14, 43, 44] jogos [34, 14, 6, 14, 44, 44] — a outra tabela publicada (arg3-03) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-03:799: Tigre tabela [36, 12, 13, 11, 42, 37] jogos [36, 12, 13, 11, 41, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-03:799: San Telmo tabela [34, 11, 13, 10, 42, 39] jogos [34, 11, 12, 11, 43, 41] — a outra tabela publicada (arg3-03) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-03:799: Defensores de Cambaceres tabela [36, 10, 11, 15, 37, 39] jogos [36, 10, 11, 15, 36, 39] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-03:799: Argentino de Rosario tabela [34, 9, 8, 17, 38, 56] jogos [34, 9, 8, 17, 38, 55] — a outra tabela publicada (arg3-03) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg3-03:799: Sarmiento tabela [36, 9, 8, 19, 37, 55] jogos [36, 9, 8, 19, 37, 56] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-03:799: San Miguel (Argentina) tabela [34, 5, 14, 15, 26, 45] jogos [34, 5, 14, 15, 25, 44] — a outra tabela publicada (arg3-03) fecha com os jogos: o erro é desta tabela
- corrigido — Deportivo Laferrere x All Boys (2002-09-15): abandonado aos 90' com 0-1, "score allowed to stand": vale o 0-1 (as tabelas contam: All Boys 22 J no Apertura) (ARG3-011)
- corrigido — Deportivo Laferrere x All Boys (2003-06-15): jogo do Clausura, não a repetição do abandonado do Apertura (a nota "jogo repetido" sai) (ARG3-011)
- suspenso e não repetido — Defensores de Cambaceres 0-2 Tigre (2002-11-16): fica o placar (Abandoned 0-2 at 87' because of incidents. Score allowed to stand)
- rebaixados: Argentino de Rosario, San Miguel (Argentina) (fontes: Wikipédia)
- abandonado/suspenso, sem valer — Talleres de Remedios de Escalada Temperley (2002-08-18): Abandoned 1-1 at 45' because of rain
- abandonado/suspenso, sem valer — Deportivo Morón Platense (2002-10-19): Abandoned before beginning because of incidents
- abandonado/suspenso, sem valer — Defensores de Cambaceres Atlanta (2003-04-05): Abandonded 0-0 at 84' because of incidents

### 2003/04

- a soma dos jogos não fecha com as tabelas da RSSSF e da Wikipédia es (iguais entre si) em Deportivo Español x Talleres (0-2 em 07/12/2003) e Deportivo Laferrere x Tigre (2-0 em 02/12/2003 ou Tigre 3-0 em 29/02/2004); fica o placar da RSSSF (sem 3ª fonte)
- tabela publicada x jogos — arg3-04:16: Tigre tabela [21, 7, 6, 8, 20, 23] jogos [21, 7, 6, 8, 20, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:16: Deportivo Laferrere tabela [21, 7, 5, 9, 29, 33] jogos [21, 7, 5, 9, 30, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:35: Talleres de Remedios de Escalada tabela [21, 4, 4, 13, 17, 38] jogos [21, 4, 4, 13, 16, 38] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:406: All Boys tabela [21, 8, 6, 7, 42, 28] jogos [21, 8, 6, 7, 42, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:406: Deportivo Morón tabela [21, 8, 6, 7, 27, 27] jogos [21, 8, 6, 7, 28, 28] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:406: Tigre tabela [21, 7, 4, 10, 17, 21] jogos [21, 7, 4, 10, 17, 22] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:406: Deportivo Armenio tabela [21, 4, 6, 11, 18, 30] jogos [21, 4, 5, 12, 18, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:406: Deportivo Laferrere tabela [21, 4, 4, 13, 24, 40] jogos [21, 4, 4, 13, 24, 41] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:406: Argentino de Quilmes tabela [21, 1, 4, 16, 10, 42] jogos [21, 1, 4, 16, 11, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:788: Atlanta tabela [42, 22, 15, 5, 69, 36] jogos [42, 22, 15, 5, 68, 36] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:788: Central Córdoba de Rosario tabela [42, 20, 7, 15, 74, 55] jogos [42, 20, 7, 15, 72, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:788: Tigre tabela [42, 14, 10, 18, 37, 47] jogos [42, 14, 10, 18, 37, 48] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:788: Deportivo Español tabela [42, 11, 15, 16, 56, 65] jogos [42, 11, 15, 16, 56, 64] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:788: Deportivo Laferrere tabela [42, 11, 9, 22, 54, 73] jogos [42, 11, 9, 22, 54, 74] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:788: Defensores de Cambaceres tabela [42, 11, 11, 20, 45, 63] jogos [42, 11, 11, 20, 45, 64] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:788: Talleres de Remedios de Escalada tabela [42, 9, 11, 22, 43, 76] jogos [42, 9, 11, 22, 42, 76] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-04:788: Argentino de Quilmes tabela [42, 6, 8, 28, 25, 74] jogos [42, 6, 8, 28, 26, 74] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- punição sem conferir com a linha: Colegiales -9 (RSSSF arg3-04, linha 406: 5V 4E 14 pts, marca «[*]: arg3-04, linha 429: 9 points deducted»): fora do ajuste
- punição sem conferir com a linha: Colegiales -9 (RSSSF arg3-04, linha 760: 5V 4E 14 pts, marca «[*]: arg3-04, linha 429: 9 points deducted»): fora do ajuste
- rebaixados: Argentino de Quilmes, Colegiales (fontes: Wikipédia)
- abandonado/suspenso, sem valer — Deportivo Morón Talleres de Remedios de Escalada (2003-10-28): Abandoned 1-0 at 18' because of a cut light

### 2004/05

- ARG3-001 (23/12/2026): a página da RSSSF e a Wikipédia es não trazem os jogos do Apertura e do Clausura; as três tabelas da página (Apertura, Clausura e "Total") não eram lidas (a posição vem sem ponto).
- jogos da fase regular sem fonte (a RSSSF e a Wikipédia es só têm as tabelas do Apertura, do Clausura e a "Total"): a classificação é a tabela "Total" da RSSSF (21 clubes, na ordem dela) com os jogos do Reducido somados (D-02); vice Platense, vencedor do Reducido (a Wikipédia es: subcampeón Platense)
- rebaixados: Argentino de Rosario (fontes: Wikipédia)

### 2005/06

- 1ª fase em duas zonas com rodadas interzonais: as tabelas das zonas (11 clubes, 20 jogos entre eles) contam também os 2 jogos interzonais de cada clube; por isso as linhas delas têm 2 jogos a mais que os jogos da zona. A tabela do alto da página (32 jogos) é parcial e fica fora (a final, com os 34, fecha).
- ARG3-015 (23/12/2026): o grupo de cada jogo da 1ª fase sai da zona dos dois clubes (os títulos "Zone B [Aug 20]", com a data, não eram lidos, e os jogos ficavam no grupo de cima); a 2ª fase (turno único contra os 11 da outra zona) fica sem grupo (antes, toda no grupo B).
- ARG3-011: San Telmo x Talleres (11/02/2006) não foi jogado e o tribunal deu derrota aos dois ("awarded 0-1 against both"): o jogo fica sem placar, e os números da fase regular na classificação vêm da tabela final publicada (34 jogos, com as duas derrotas), mais os do Reducido.
- tabela publicada x jogos — arg3-06:558: Talleres de Remedios de Escalada tabela [22, 10, 4, 8, 29, 29] jogos [22, 10, 4, 8, 29, 28] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-06:571: San Telmo tabela [22, 4, 10, 8, 16, 25] jogos [22, 4, 10, 8, 16, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — arg3-06:796: Talleres de Remedios de Escalada tabela [34, 15, 6, 13, 42, 44] jogos [34, 15, 6, 13, 42, 43] — a diferença vem de San Telmo x Talleres de Remedios de Escalada (2006-02-11), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — arg3-06:796: San Telmo tabela [34, 5, 15, 14, 25, 45] jogos [34, 5, 15, 14, 25, 44] — a diferença vem de San Telmo x Talleres de Remedios de Escalada (2006-02-11), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- corrigido — San Telmo x Talleres de Remedios de Escalada (2006-02-11): não jogado, derrota para os dois ("awarded 0-1 against both"): sem placar; a tabela publicada conta a derrota dos dois (Talleres 15-6-13 42-44) (ARG3-011)
- rebaixados: Deportivo Laferrere (fontes: Wikipédia)
- abandonado/suspenso, sem valer — Talleres de Remedios de Escalada Deportivo Italiano (2005-09-17): abandoned at 0-0 in 21'
- decidido fora de campo — San Telmo Talleres de Remedios de Escalada (2006-02-11): not played, awarded 0-1 against both

### 2006/07

- rebaixados: El Porvenir (fontes: Wikipédia)
- abandonado/suspenso, sem valer — Atlanta Deportivo Español (2006-09-05): at Ferro Carril Oeste, abandoned at 0-0 in 28'
- decidido fora de campo — Estudiantes de Buenos Aires San Telmo (2006-10-29): awarded 3-0; abandoned at 3-1 in 86'
- abandonado/suspenso, sem valer — Defensores de Belgrano Deportivo Español (2007-03-16): abandoned at 1-1 in 62'
- abandonado/suspenso, sem valer — Deportivo Morón Comunicaciones (Argentina) (2007-03-27): abandoned at 0-0 in 59'
- abandonado/suspenso, sem valer — Almirante Brown Estudiantes de Buenos Aires (2007-06-02): suspended at 13'

### 2007/08

- rebaixados: Defensores de Cambaceres (fontes: Wikipédia)
- abandonado/suspenso, sem valer — Sarmiento Temperley (2007-11-29): (abandoned at 1-0 in 74')

### 2008/09

- rebaixados: Talleres de Remedios de Escalada (fontes: Wikipédia)
- abandonado/suspenso, sem valer — Deportivo Merlo Deportivo Morón (2009-03-16): abandoned at 0-0 in 12'

### 2009/10

- corrigido — Los Andes x Atlanta (None): sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)
- corrigido — Nueva Chicago x Temperley (None): sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)
- corrigido — Deportivo Armenio x Estudiantes de Buenos Aires (None): sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)
- corrigido — San Telmo x Central Córdoba de Rosario (None): sem data: a página põe este jogo da rodada 34 (26/03/2010) em 27/04/2010, o dia da rodada 40, com os mesmos clubes (provável 27/03; erro da página) (ARG3-020)
- corrigido — Sportivo Acassuso x Sarmiento (None): sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)
- corrigido — Almagro x Deportivo Español (None): sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)
- corrigido — Flandria x Almirante Brown (None): sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)
- corrigido — Brown de Adrogué x Colegiales (None): sem data: a página põe este jogo da rodada 34 (26/03/2010) em 28/04/2010, véspera da rodada 40, com os mesmos clubes (provável 28/03; erro da página) (ARG3-020)
- rebaixados: Central Córdoba de Rosario (fontes: Wikipédia)
- abandonado/suspenso, sem valer — Sarmiento Defensores de Belgrano (2009-11-24): abandoned at 2-2 in 61' due to rain

### 2010/11

- rebaixados: Deportivo Español (fontes: Wikipédia)

### 2011/12

- tabela publicada x jogos — arg2012:1873: General Lamadrid tabela [40, 7, 10, 23, 27, 67] jogos [40, 7, 10, 23, 28, 67] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — Nueva Chicago x Sportivo Acassuso (2012-03-03): suspenso aos 45' e completado em 14/03 (a Wikipédia es: fecha 29, Nueva Chicago 2-0 Acassuso, 14/03/2012) (ARG3-012)
- rebaixados: RSSSF x Wikipédia: Deportivo Italiano só na Wikipédia (lista da Wikipédia (es)); marcado (não joga a edição seguinte)
- rebaixados: RSSSF x Wikipédia: General Lamadrid só na RSSSF (nota da tabela publicada ("Relegated")); marcado (não joga a edição seguinte)
- rebaixados das fontes não reconhecidos como clube desta edição: Chacarita Juniors (RSSSF arg2012:2746; Chacarita Juniors, fora da edição)
- rebaixados: Deportivo Italiano, General Lamadrid (fontes: RSSSF; Wikipédia)
- W.O./pontos para o visitante — General Lamadrid 1-1 Sarmiento (2012-03-10): Sarmiento won points 0-1

### 2012/13

- a página anual da RSSSF não traz o 3º nível: jogos pela Wikipédia em espanhol
- rebaixados: Central Córdoba de Rosario, San Telmo (fontes: Wikipédia)

### 2013/14

- rebaixados das fontes não reconhecidos como clube desta edição: As Defensores de Belgrano (RSSSF arg2014:2258); As Defensores de Belgrano (RSSSF arg2014:3020)
- rebaixados: Defensores de Belgrano, Flandria (fontes: RSSSF)

### 2014 Grupo A

- torneio de transição de 2014 em dois grupos, sem campeão (D-153): subiram o 1º de cada grupo (Chacarita Juniors e Los Andes) e o vencedor do Reducido (Villa Dálmine); a RSSSF dá o Chacarita, 1º do Grupo A, como campeão

### 2014 Grupo B

- torneio de transição de 2014 em dois grupos, sem campeão (D-153): subiram o 1º de cada grupo (Chacarita Juniors e Los Andes) e o vencedor do Reducido (Villa Dálmine); a RSSSF dá o Los Andes, 1º do Grupo B, como campeão; com o Torneo Reducido do ano (pelo 3º acesso, com clubes dos dois grupos)

### 2015

- tabela publicada x jogos — arg2015a:1896: Almagro tabela [4, 3, 1, 0, 10, 3] jogos [1, 1, 0, 0, 2, 1] — a outra tabela publicada (arg2015a) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2015a:1896: Deportivo Morón tabela [4, 2, 1, 1, 5, 6] jogos [1, 1, 0, 0, 2, 0] — a outra tabela publicada (arg2015a) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2015a:1896: Estudiantes de Buenos Aires tabela [2, 1, 0, 1, 3, 3] jogos [1, 1, 0, 0, 2, 0] — a outra tabela publicada (arg2015a) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — arg2015a:1896: Defensores de Belgrano tabela [2, 0, 1, 1, 2, 3] jogos [1, 0, 1, 0, 1, 1] — a outra tabela publicada (arg2015a) fecha com os jogos: o erro é desta tabela
- rebaixados: Deportivo Italiano, Deportivo Merlo (fontes: RSSSF)

### 2016

- rebaixados: Deportivo Armenio (fontes: Wikipédia e RSSSF)

### 2016/17

- rebaixados: Excursionistas (fontes: Wikipédia)

### 2017/18

- tabela publicada x jogos — arg2018:2121: Sacachispas (Argentina) tabela [34, 10, 10, 14, 35, 47] jogos [34, 11, 9, 14, 36, 47] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — Deportivo Español x Sacachispas (Argentina) (2017-11-12): abandonado no intervalo com 0-0; o tribunal deu 0-1 contra o Español e 0-0 para o Sacachispas (nota da página, como na arg-2 em 2016/17)
- rebaixados: Villa San Carlos (fontes: Wikipédia)
- decidido fora de campo — Atlanta 0-0 Colegiales (2017-09-04): originally 0-0, awarded on Sep 29, León Kolbowski, Villa Crespo, C
- decidido fora de campo — Deportivo Español 0-1 Sacachispas (Argentina) (2017-11-12): abandoned at 0-0 in 45m+3, awarded on Jan 24

### 2018/19

- suspenso e não repetido — Sportivo Acassuso 1-0 All Boys (2018-11-06): fica o placar (abandoned at 1-0 in 45m HT, remaining 45 on Nov 28, República de Italia, Ciudad Evita, B)
- rebaixados: Deportivo Español (fontes: Wikipédia)

### 2019/20

- D-154 (23/12/2026, ARG3-006 e ARG3-007): só o Apertura e o Clausura interrompido; o Torneo Transición é a edição 2020. Antes, numa edição de 2019 a 2021, o leitor punha o Clausura (jan-mar/2020) em 2021 e o Transición de dezembro de 2020 em 2019.
- cancelado pela pandemia, sem campeão nem rebaixamento (D-154; a Wikipédia es: "Cancelado sin definición"): o Apertura foi jogado e o Clausura, interrompido; o título e os acessos saíram do Torneo Transición (edição 2020)

### 2020

- Torneo Transición (dez/2020 a fev/2021), separado do 2019/20 cancelado (D-154): campeão Almirante Brown, sem vice (a Wikipédia es: "subcampeón: No hubo"); subiram também o Tristán Suárez (vencedor do Reducido) e o San Telmo

### 2021

- sem ocorrências

### 2022

- rebaixados: Justo José de Urquiza (fontes: RSSSF)

### 2023

- rebaixados: Ituzaingó (fontes: Wikipédia)

### 2024

- vice pela lista oficial: Los Andes (a tabela o punha em 4º)
- rebaixados: Cañuelas (fontes: Wikipédia e RSSSF)

### 2025

- a lista de campeões da RSSSF vai até 2024: campeão pela página da temporada (o Midland ganhou o Apertura e o Clausura e subiu direto, sem final)
- rebaixados: Fénix (Argentina), Sacachispas (Argentina) (fontes: RSSSF)

### 2026

- pela Wikipédia em espanhol (a RSSSF ainda não tem; D-30): campeão Excursionistas; falta a volta da final do reducido (até 19/12/2026)
- rebaixados: Ituzaingó, UAI Urquiza (fontes: Wikipédia)

