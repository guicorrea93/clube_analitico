# Campeonato Sueco — coleta de dados

Gerado por `python coleta/swe-1/importar.py`. Pacote em `data/coleta/swe-1/pacote/`.

**Edições:** 132: os 126 títulos que a federação (SvFF) reconhece, como a lista da RSSSF — a copa Svenska Mästerskapet de 1896 a 1925 (30) e a Allsvenskan de 1930/31 a 2026 (96) — mais as seis primeiras edições da Allsvenskan (1924/25 a 1929/30), que não davam o título (não oficiais). Ficam de fora a Svenska Serien (1910 a 1924), a Kvalsvenskan de 1991 e 1992 e 2027.

**Total:** 17506 jogos, 54668 gols, 171 clubes. Autores dos gols e cartões pela ESPN (desde 2009) e, na copa, os da Wikipédia em sueco onde a ficha traz.

**Hora:** a hora local do jogo, no horário de Estocolmo (`Europe/Stockholm`; PE-T1): 4405 pela ESPN (em UTC), 746 pelo ogol (no horário de Brasília), 14 pelo football-data (no horário do Reino Unido), convertidas por `coleta/comum-europa/fuso.py`. A ESPN vem na frente; depois, o ogol; depois, o football-data. Conferência: ogol e ESPN dão a mesma hora em 4280 de 4384 jogos; football-data e ESPN dão a mesma hora em 3522 de 3533 jogos; ogol e football-data dão a mesma hora em 3442 de 3542 jogos. 7746 horas do ogol ficam de fora (3573 passam da meia-noite no horário local e 4173 caem antes das 08:00 ou depois das 22:59): é a marca de hora desconhecida do ogol.

**Fontes:**
- Wikipédia (sv): a copa de cada ano ("Svenska mästerskapet i fotboll 1912"), com rodada, data, estádio, público e árbitro;
- Wikipédia (en): matriz de resultados da Allsvenskan (base dos jogos até 1938/39) e tabelas (ordem oficial, punições);
- ogol (zerozero): base dos jogos desde 1939/40, com data, hora e rodada; calendários em `data/cache/ogol-swe-1/`;
- ESPN (desde 2009): hora, estádio, público, gols e cartões; football-data (desde 2012): conferência de placar e hora;
- RSSSF: tabelas finais (zwedhist.html até 1997 e a página de cada temporada desde 1998), lista de campeões e de artilheiros.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1989 e 3-1-0 desde 1990. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência e retirada viram "não caiu"). Mando invertido no ogol: vale a matriz da Wikipédia quando ela tem o par ao contrário com o mesmo placar. Copa: o vencedor do W.O. é quem joga a fase seguinte (a marca da página às vezes fica no clube que desistiu); na final, o campeão da RSSSF.

**Formatos:** copa em mata-mata (jogo único; empate, prorrogação e novo jogo) de 1896 a 1925; Allsvenskan em turno e returno, de outono-primavera até 1957/58 (esta de um ano e meio, em três turnos) e de ano civil desde 1959; play-off do título depois da liga de 1982 a 1990 (o campeão é o vencedor; a classificação traz o campeão e o vice em 1º e 2º, depois os eliminados nas semifinais e nas quartas, pela ordem da liga, e o resto da liga; os números são só os da liga, D-94); em 1991 e 1992 a Mästerskapsserien (os 6 primeiros, com a metade dos pontos da 1ª fase) dá o título.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 70 tabelas, confronto direto em 0, média de gols em 34).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1896 | 2 | 1 | 3 | 0 | 0 / 0 | Örgryte IS | — |
| 1897 | 2 | 1 | 1 | 0 | 0 / 0 | Örgryte IS | — |
| 1898 | 2 | 1 | 3 | 0 | 0 / 0 | Örgryte IS | — |
| 1899 | 2 | 1 | 4 | 0 | 0 / 0 | Örgryte IS | — |
| 1900 | 2 | 1 | 1 | 1 | 0 / 0 | AIK | — |
| 1901 | 4 | 3 | 4 | 0 | 0 / 0 | AIK | — |
| 1902 | 2 | 1 | 8 | 0 | 0 / 0 | Örgryte IS | — |
| 1903 | 4 | 3 | 20 | 0 | 0 / 0 | Göteborgs IF | — |
| 1904 | 22 | 21 | 81 | 0 | 0 / 0 | Örgryte IS | — |
| 1905 | 53 | 58 | 274 | 0 | 0 / 0 | Örgryte IS | — |
| 1906 | 8 | 7 | 34 | 0 | 0 / 0 | Örgryte IS | — |
| 1907 | 16 | 17 | 113 | 0 | 0 / 0 | Örgryte IS | — |
| 1908 | 18 | 19 | 102 | 7 | 0 / 0 | IFK Göteborg | — |
| 1909 | 26 | 26 | 130 | 0 | 0 / 0 | Örgryte IS | — |
| 1910 | 16 | 18 | 93 | 3 | 0 / 0 | IFK Göteborg | — |
| 1911 | 21 | 22 | 105 | 5 | 0 / 0 | AIK | — |
| 1912 | 27 | 32 | 123 | 8 | 0 / 0 | Djurgårdens IF | — |
| 1913 | 19 | 21 | 90 | 5 | 0 / 0 | Örgryte IS | — |
| 1914 | 28 | 32 | 128 | 9 | 0 / 0 | AIK | — |
| 1915 | 28 | 32 | 120 | 5 | 0 / 0 | Djurgårdens IF | — |
| 1916 | 26 | 25 | 110 | 4 | 0 / 0 | AIK | — |
| 1917 | 31 | 35 | 115 | 4 | 0 / 0 | Djurgårdens IF | — |
| 1918 | 34 | 34 | 162 | 5 | 0 / 0 | IFK Göteborg | — |
| 1919 | 40 | 45 | 167 | 5 | 0 / 0 | GAIS | — |
| 1920 | 46 | 53 | 199 | 1 | 0 / 0 | Djurgårdens IF | — |
| 1921 | 57 | 66 | 241 | 3 | 0 / 0 | IFK Eskilstuna | — |
| 1922 | 68 | 73 | 280 | 4 | 0 / 0 | GAIS | — |
| 1923 | 25 | 23 | 110 | 6 | 0 / 0 | AIK | — |
| 1924 | 13 | 13 | 56 | 5 | 0 / 0 | Fässbergs IF | — |
| 1924/25 | 12 | 132 | 542 | 0 | 2 / 0 | GAIS | — |
| 1925 | 8 | 7 | 29 | 6 | 0 / 0 | Brynäs IF | — |
| 1925/26 | 12 | 132 | 603 | 0 | 2 / 0 | Örgryte IS | — |
| 1926/27 | 12 | 132 | 544 | 0 | 2 / 0 | GAIS | — |
| 1927/28 | 12 | 132 | 564 | 0 | 2 / 0 | Örgryte IS | — |
| 1928/29 | 12 | 132 | 575 | 0 | 2 / 0 | Helsingborgs IF | — |
| 1929/30 | 12 | 132 | 585 | 0 | 2 / 0 | Helsingborgs IF | — |
| 1930/31 | 12 | 132 | 582 | 0 | 0 / 2 | GAIS | — |
| 1931/32 | 12 | 132 | 535 | 0 | 2 / 0 | AIK | — |
| 1932/33 | 12 | 132 | 578 | 0 | 2 / 0 | Helsingborgs IF | — |
| 1933/34 | 12 | 110 | 472 | 0 | 0 / 2 | Helsingborgs IF | — |
| 1934/35 | 12 | 132 | 545 | 0 | 2 / 0 | IFK Göteborg | — |
| 1935/36 | 12 | 132 | 491 | 0 | 2 / 0 | IF Elfsborg | — |
| 1936/37 | 12 | 132 | 469 | 0 | 2 / 0 | AIK | — |
| 1937/38 | 12 | 132 | 413 | 0 | 2 / 0 | IK Sleipner | — |
| 1938/39 | 12 | 132 | 459 | 0 | 2 / 0 | IF Elfsborg | — |
| 1939/40 | 12 | 132 | 471 | 0 | 2 / 0 | IF Elfsborg | — |
| 1940/41 | 12 | 132 | 466 | 0 | 2 / 0 | Helsingborgs IF | — |
| 1941/42 | 12 | 132 | 448 | 0 | 2 / 0 | IFK Göteborg | — |
| 1942/43 | 12 | 132 | 498 | 0 | 2 / 0 | IFK Norrköping | — |
| 1943/44 | 12 | 132 | 505 | 0 | 0 / 2 | Malmö FF | — |
| 1944/45 | 12 | 132 | 513 | 0 | 2 / 0 | IFK Norrköping | — |
| 1945/46 | 12 | 132 | 499 | 0 | 2 / 0 | IFK Norrköping | — |
| 1946/47 | 12 | 132 | 545 | 0 | 1 / 1 | IFK Norrköping | — |
| 1947/48 | 12 | 132 | 494 | 0 | 2 / 0 | IFK Norrköping | — |
| 1948/49 | 12 | 132 | 473 | 0 | 0 / 2 | Malmö FF | — |
| 1949/50 | 12 | 132 | 461 | 0 | 2 / 0 | Malmö FF | — |
| 1950/51 | 12 | 132 | 438 | 0 | 2 / 0 | Malmö FF | — |
| 1951/52 | 12 | 132 | 446 | 0 | 2 / 0 | IFK Norrköping | — |
| 1952/53 | 12 | 132 | 462 | 0 | 2 / 0 | Malmö FF | — |
| 1953/54 | 12 | 132 | 416 | 0 | 0 / 2 | GAIS | — |
| 1954/55 | 12 | 132 | 451 | 0 | 2 / 0 | Djurgårdens IF | — |
| 1955/56 | 12 | 132 | 471 | 0 | 2 / 0 | IFK Norrköping | — |
| 1956/57 | 12 | 132 | 453 | 0 | 2 / 0 | IFK Norrköping | — |
| 1957/58 | 12 | 198 | 674 | 0 | 2 / 0 | IFK Göteborg | — |
| 1959 | 12 | 132 | 509 | 0 | 2 / 0 | Djurgårdens IF | — |
| 1960 | 12 | 132 | 498 | 0 | 2 / 0 | IFK Norrköping | — |
| 1961 | 12 | 132 | 469 | 0 | 2 / 0 | IF Elfsborg | — |
| 1962 | 12 | 132 | 416 | 0 | 2 / 0 | IFK Norrköping | — |
| 1963 | 12 | 132 | 469 | 0 | 2 / 0 | IFK Norrköping | — |
| 1964 | 12 | 132 | 462 | 0 | 2 / 0 | Djurgårdens IF | — |
| 1965 | 12 | 132 | 455 | 0 | 2 / 0 | Malmö FF | — |
| 1966 | 12 | 132 | 429 | 0 | 2 / 0 | Djurgårdens IF | — |
| 1967 | 12 | 132 | 442 | 0 | 2 / 0 | Malmö FF | — |
| 1968 | 12 | 132 | 397 | 0 | 2 / 0 | Östers IF | — |
| 1969 | 12 | 132 | 364 | 0 | 1 / 1 | IFK Göteborg | — |
| 1970 | 12 | 132 | 358 | 0 | 2 / 0 | Malmö FF | — |
| 1971 | 12 | 132 | 329 | 0 | 2 / 0 | Malmö FF | — |
| 1972 | 12 | 132 | 402 | 0 | 2 / 0 | Åtvidabergs FF | — |
| 1973 | 14 | 182 | 544 | 0 | 2 / 0 | Åtvidabergs FF | — |
| 1974 | 14 | 182 | 578 | 0 | 2 / 0 | Malmö FF | — |
| 1975 | 14 | 182 | 517 | 0 | 2 / 0 | Malmö FF | — |
| 1976 | 14 | 182 | 558 | 0 | 2 / 0 | Halmstads BK | — |
| 1977 | 14 | 182 | 491 | 0 | 2 / 0 | Malmö FF | — |
| 1978 | 14 | 182 | 473 | 0 | 2 / 0 | Östers IF | — |
| 1979 | 14 | 182 | 461 | 0 | 2 / 0 | Halmstads BK | — |
| 1980 | 14 | 182 | 443 | 0 | 2 / 0 | Östers IF | — |
| 1981 | 14 | 182 | 534 | 0 | 2 / 0 | Östers IF | — |
| 1982 | 12 | 146 | 389 | 0 | 2 / 0 | IFK Göteborg | — |
| 1983 | 12 | 146 | 409 | 0 | 2 / 0 | IFK Göteborg | — |
| 1984 | 12 | 146 | 384 | 0 | 2 / 0 | IFK Göteborg | — |
| 1985 | 12 | 138 | 377 | 0 | 0 / 2 | Örgryte IS | — |
| 1986 | 12 | 138 | 358 | 0 | 2 / 0 | Malmö FF | — |
| 1987 | 12 | 138 | 355 | 0 | 2 / 0 | IFK Göteborg | — |
| 1988 | 12 | 138 | 359 | 0 | 1 / 0 | Malmö FF | — |
| 1989 | 12 | 139 | 357 | 0 | 2 / 0 | IFK Norrköping | — |
| 1990 | 12 | 138 | 352 | 0 | 2 / 0 | IFK Göteborg | — |
| 1991 | 10 | 120 | 302 | 0 | 3 / 0 | IFK Göteborg | — |
| 1992 | 10 | 120 | 346 | 0 | 3 / 0 | AIK | — |
| 1993 | 14 | 182 | 579 | 0 | 2 / 0 | IFK Göteborg | — |
| 1994 | 14 | 182 | 540 | 0 | 2 / 0 | IFK Göteborg | — |
| 1995 | 14 | 182 | 483 | 0 | 2 / 0 | IFK Göteborg | — |
| 1996 | 14 | 182 | 482 | 0 | 2 / 0 | IFK Göteborg | — |
| 1997 | 14 | 182 | 520 | 0 | 1 / 1 | Halmstads BK | — |
| 1998 | 14 | 182 | 473 | 0 | 2 / 0 | AIK | — |
| 1999 | 14 | 182 | 488 | 0 | 2 / 0 | Helsingborgs IF | — |
| 2000 | 14 | 182 | 522 | 0 | 2 / 0 | Halmstads BK | — |
| 2001 | 14 | 182 | 535 | 0 | 2 / 0 | Hammarby IF | — |
| 2002 | 14 | 182 | 512 | 0 | 2 / 0 | Djurgårdens IF | — |
| 2003 | 14 | 182 | 518 | 0 | 2 / 0 | Djurgårdens IF | — |
| 2004 | 14 | 182 | 443 | 0 | 1 / 1 | Malmö FF | — |
| 2005 | 14 | 182 | 487 | 0 | 2 / 0 | Djurgårdens IF | — |
| 2006 | 14 | 182 | 470 | 0 | 2 / 0 | IF Elfsborg | Hammarby IF -3 pontos |
| 2007 | 14 | 182 | 466 | 0 | 2 / 0 | IFK Göteborg | — |
| 2008 | 16 | 240 | 637 | 361 | 1 / 1 | Kalmar FF | — |
| 2009 | 16 | 240 | 584 | 584 | 2 / 0 | AIK | — |
| 2010 | 16 | 240 | 600 | 600 | 2 / 0 | Malmö FF | — |
| 2011 | 16 | 240 | 628 | 611 | 2 / 0 | Helsingborgs IF | — |
| 2012 | 16 | 240 | 649 | 635 | 2 / 0 | IF Elfsborg | — |
| 2013 | 16 | 240 | 659 | 583 | 2 / 0 | Malmö FF | — |
| 2014 | 16 | 240 | 702 | 681 | 2 / 0 | Malmö FF | — |
| 2015 | 16 | 240 | 674 | 635 | 2 / 0 | IFK Norrköping | — |
| 2016 | 16 | 240 | 737 | 701 | 2 / 0 | Malmö FF | — |
| 2017 | 16 | 240 | 667 | 649 | 2 / 0 | Malmö FF | — |
| 2018 | 16 | 240 | 654 | 649 | 2 / 0 | AIK | — |
| 2019 | 16 | 240 | 650 | 639 | 2 / 0 | Djurgårdens IF | — |
| 2020 | 16 | 240 | 674 | 671 | 2 / 0 | Malmö FF | — |
| 2021 | 16 | 240 | 638 | 638 | 2 / 0 | Malmö FF | — |
| 2022 | 16 | 240 | 662 | 658 | 2 / 0 | BK Häcken | — |
| 2023 | 16 | 240 | 665 | 665 | 2 / 0 | Malmö FF | — |
| 2024 | 16 | 240 | 680 | 668 | 2 / 0 | Malmö FF | — |
| 2025 | 16 | 240 | 683 | 668 | 2 / 0 | Mjällby AIF | — |
| 2026 | 16 | 240 | 674 | 674 | 2 / 0 | IK Sirius | — |

## Conferência e ocorrências, temporada a temporada

### 1896

- sem ocorrências

### 1897

- sem ocorrências

### 1898

- sem ocorrências

### 1899

- sem ocorrências

### 1900

- sem ocorrências

### 1901

- final: o AIK venceu o Örgryte IS 2 por W.O. no mesmo dia da semifinal (08/09/1901), como a Wikipédia sueca e a RSSSF dão

### 1902

- sem ocorrências

### 1903

- sem ocorrências

### 1904

- autores da Wikipédia não batem com o placar: Djurgårdens IF 1-2 Örgryte IS

### 1905

- IFK Sala x IF Norden de 18/06 anulado e jogado de novo em 09/07 (Wikipédia sueca); a mesma página dá o IFK Sala 0-14 IFK Köping (2ª eliminatória) também em 09/07, sem outra fonte

### 1906

- sem ocorrências

### 1907

- autores da Wikipédia não batem com o placar: IFK Uppsala 1-4 Örgryte IS

### 1908

- sem ocorrências

### 1909

- autores da Wikipédia não batem com o placar: Örgryte IS 8-2 Djurgårdens IF

### 1910

- sem ocorrências

### 1911

- sem ocorrências

### 1912

- sem ocorrências

### 1913

- sem ocorrências

### 1914

- sem ocorrências

### 1915

- 1ª eliminatória: IK Sleipner 1-3 IFK Stockholm (1915-09-06) fica de fora: a ficha copia a do IK Sleipner 1-3 IFK Stockholm de 06/09/1914, com o mesmo dia, placar e local (Norrköping); em 1915 o IK Sleipner jogou a 2ª eliminatória e o IFK Stockholm caiu em 08/08 (PE-52)

### 1916

- sem ocorrências

### 1917

- sem ocorrências

### 1918

- sem ocorrências

### 1919

- sem ocorrências

### 1920

- sem ocorrências

### 1921

- sem ocorrências

### 1922

- sem ocorrências

### 1923

- quartas de final: IK Sleipner passou sem adversário (o adversário desistiu); sem jogo no pacote

### 1924

- sem ocorrências

### 1924/25

- sem ocorrências

### 1925

- sem ocorrências

### 1925/26

- IFK Malmö x Örgryte IS: fica 1-6; a matriz da Wikipédia dá 6-1 (invertido), que não fecha com as tabelas

### 1926/27

- sem ocorrências

### 1927/28

- sem ocorrências

### 1928/29

- IFK Göteborg x Westermalms IF: fica 8-1; a matriz da Wikipédia dá 1-8 (invertido), que não fecha com as tabelas

### 1929/30

- sem ocorrências

### 1930/31

- tabela da Wikipédia x jogos — IFK Göteborg tabela [22, 13, 4, 5, 45, 31, 30] jogos [22, 13, 5, 4, 45, 31, 31]
- tabela da Wikipédia x jogos — Sandvikens IF tabela [22, 6, 2, 14, 39, 52, 14] jogos [22, 5, 3, 14, 39, 52, 13]
- tabela da RSSSF x jogos — IFK Göteborg tabela [22, 13, 4, 5, 45, 31, 30] jogos [22, 13, 5, 4, 45, 31, 31]
- tabela da RSSSF x jogos — Sandvikens IF tabela [22, 6, 2, 14, 39, 52, 14] jogos [22, 5, 3, 14, 39, 52, 13]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['AIK', 'IFK Göteborg'])

### 1931/32

- sem ocorrências

### 1932/33

- sem ocorrências

### 1933/34

- Malmö FF excluído depois de 13 rodadas por pagar os jogadores (regras do amadorismo); os resultados dele foram apagados e não estão na matriz: fica em 12º, sem números, e rebaixado (Wikipédia e RSSSF)
- tabela da Wikipédia x jogos — Malmö FF tabela [13, 5, 0, 8, 27, 38, 0] jogos None
- tabela da RSSSF x jogos — Malmö FF tabela [0, 0, 0, 0, 0, 0, 0] jogos None
- 110 jogos para 12 clubes (esperados 116)

### 1934/35

- sem ocorrências

### 1935/36

- sem ocorrências

### 1936/37

- sem ocorrências

### 1937/38

- campeão diferente na lista de campeões da RSSSF: IF Sleipner (classificação: IK Sleipner)

### 1938/39

- sem ocorrências

### 1939/40

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1940/41

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1941/42

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1942/43

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1943/44

- tabela da Wikipédia x jogos — IF Elfsborg tabela [22, 15, 2, 5, 63, 29, 32] jogos [22, 15, 2, 5, 63, 30, 32]
- tabela da Wikipédia x jogos — AIK tabela [22, 16, 0, 6, 54, 25, 32] jogos [22, 16, 1, 5, 54, 25, 33]
- tabela da Wikipédia x jogos — Degerfors IF tabela [22, 9, 7, 6, 42, 31, 25] jogos [22, 8, 8, 6, 42, 30, 24]
- tabela da RSSSF x jogos — IF Elfsborg tabela [22, 15, 2, 5, 63, 29, 32] jogos [22, 15, 2, 5, 63, 30, 32]
- tabela da RSSSF x jogos — AIK tabela [22, 16, 0, 6, 54, 25, 32] jogos [22, 16, 1, 5, 54, 25, 33]
- tabela da RSSSF x jogos — Degerfors IF tabela [22, 9, 7, 6, 42, 31, 25] jogos [22, 8, 8, 6, 42, 30, 24]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (media) difere em 2 posições (ex.: ['IF Elfsborg', 'AIK'])
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1944/45

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1945/46

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1946/47

- tabela da Wikipédia x jogos — AIK tabela [22, 13, 5, 4, 59, 32, 31] jogos [22, 13, 4, 5, 59, 32, 30] (a tabela da RSSSF fecha com os jogos)
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1947/48

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1948/49

- tabela da Wikipédia x jogos — Örebro SK tabela [22, 5, 4, 13, 30, 57, 14] jogos [22, 5, 4, 13, 30, 50, 14]
- tabela da RSSSF x jogos — Örebro SK tabela [22, 5, 4, 13, 30, 57, 14] jogos [22, 5, 4, 13, 30, 50, 14]
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1949/50

- placar diferente na matriz da Wikipédia — IFK Göteborg x Jönköpings Södra IF: ogol 1-3; Wikipédia 2-1
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1950/51

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1951/52

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1952/53

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1953/54

- tabela da Wikipédia x jogos — IFK Göteborg tabela [22, 7, 8, 7, 22, 26, 22] jogos [22, 7, 8, 7, 23, 26, 22]
- tabela da Wikipédia x jogos — Kalmar FF tabela [22, 9, 3, 10, 33, 42, 21] jogos [22, 9, 3, 10, 32, 42, 21]
- tabela da RSSSF x jogos — IFK Göteborg tabela [22, 7, 8, 7, 22, 26, 22] jogos [22, 7, 8, 7, 23, 26, 22]
- tabela da RSSSF x jogos — Kalmar FF tabela [22, 9, 3, 10, 33, 42, 21] jogos [22, 9, 3, 10, 32, 42, 21]
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1954/55

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1955/56

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1956/57

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1957/58

- placar diferente na matriz da Wikipédia — Djurgårdens IF x IFK Eskilstuna: ogol 4-2; Wikipédia 4-1
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 198 jogos

### 1959

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1960

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1961

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1962

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1963

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1964

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1965

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1966

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1967

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1968

- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1969

- tabela da Wikipédia x jogos — IFK Norrköping tabela [22, 9, 4, 9, 27, 33, 22] jogos [22, 9, 4, 9, 37, 33, 22] (a tabela da RSSSF fecha com os jogos)
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1970

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1971

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1972

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1973

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 182 jogos

### 1974

- placar diferente na matriz da Wikipédia — Hammarby IF x Malmö FF: ogol 0-5; Wikipédia 0-4
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 182 jogos

### 1975

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 182 jogos

### 1976

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 27 jogos
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: 142 jogos

### 1977

- placar diferente na matriz da Wikipédia — Östers IF x IFK Sundsvall: ogol 2-0; Wikipédia 2-1
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 182 jogos

### 1978

- placar diferente na matriz da Wikipédia — IFK Göteborg x Malmö FF: ogol 0-1; Wikipédia 0-2
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 182 jogos

### 1979

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 182 jogos

### 1980

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 182 jogos

### 1981

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 182 jogos

### 1982

- play-off do título: IFK Göteborg campeão e Hammarby IF vice (a liga: IFK Göteborg em 1º); a classificação traz os dois em 1º e 2º, depois os eliminados nas semifinais e nas quartas (na mesma fase, pela ordem da liga) e o resto pela ordem da liga (D-02 e D-94)
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1983

- play-off do título: IFK Göteborg campeão e Östers IF vice (a liga: AIK em 1º); a classificação traz os dois em 1º e 2º, depois os eliminados nas semifinais e nas quartas (na mesma fase, pela ordem da liga) e o resto pela ordem da liga (D-02 e D-94)
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1984

- play-off do título: IFK Göteborg campeão e IFK Norrköping vice (a liga: IFK Göteborg em 1º); a classificação traz os dois em 1º e 2º, depois os eliminados nas semifinais e nas quartas (na mesma fase, pela ordem da liga) e o resto pela ordem da liga (D-02 e D-94)
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1985

- tabela da Wikipédia x jogos — Kalmar FF tabela [22, 10, 8, 4, 36, 30, 28] jogos [22, 10, 8, 4, 37, 30, 28]
- tabela da Wikipédia x jogos — IFK Göteborg tabela [22, 9, 8, 5, 39, 25, 26] jogos [22, 9, 8, 5, 38, 25, 26]
- tabela da RSSSF x jogos — Kalmar FF tabela [22, 10, 8, 4, 36, 30, 28] jogos [22, 10, 8, 4, 37, 30, 28]
- tabela da RSSSF x jogos — IFK Göteborg tabela [22, 9, 8, 5, 39, 25, 26] jogos [22, 9, 8, 5, 38, 25, 26]
- play-off do título: Örgryte IS campeão e IFK Göteborg vice (a liga: Malmö FF em 1º); a classificação traz os dois em 1º e 2º, depois os eliminados nas semifinais e nas quartas (na mesma fase, pela ordem da liga) e o resto pela ordem da liga (D-02 e D-94)
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1986

- play-off do título: Malmö FF campeão e AIK vice (a liga: Malmö FF em 1º); a classificação traz os dois em 1º e 2º, depois os eliminados nas semifinais e nas quartas (na mesma fase, pela ordem da liga) e o resto pela ordem da liga (D-02 e D-94)
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1987

- play-off do título: IFK Göteborg campeão e Malmö FF vice (a liga: Malmö FF em 1º); a classificação traz os dois em 1º e 2º, depois os eliminados nas semifinais e nas quartas (na mesma fase, pela ordem da liga) e o resto pela ordem da liga (D-02 e D-94)
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1988

- play-off do título: Malmö FF campeão e Djurgårdens IF vice (a liga: Malmö FF em 1º); a classificação traz os dois em 1º e 2º, depois os eliminados nas semifinais e nas quartas (na mesma fase, pela ordem da liga) e o resto pela ordem da liga (D-02 e D-94)
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1989

- play-off do título: IFK Norrköping campeão e Malmö FF vice (a liga: Malmö FF em 1º); a classificação traz os dois em 1º e 2º, depois os eliminados nas semifinais e nas quartas (na mesma fase, pela ordem da liga) e o resto pela ordem da liga (D-02 e D-94)
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1990

- play-off do título: IFK Göteborg campeão e IFK Norrköping vice (a liga: IFK Göteborg em 1º); a classificação traz os dois em 1º e 2º, depois os eliminados nas semifinais e nas quartas (na mesma fase, pela ordem da liga) e o resto pela ordem da liga (D-02 e D-94)
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 132 jogos

### 1991

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 90 jogos

### 1992

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 90 jogos

### 1993

- sem ocorrências

### 1994

- sem ocorrências

### 1995

- sem ocorrências

### 1996

- sem ocorrências

### 1997

- tabela da RSSSF x jogos — AIK tabela [26, 7, 7, 12, 38, 26, 37] jogos [26, 9, 10, 7, 38, 26, 37] (a tabela da Wikipédia fecha com os jogos)

### 1998

- Örgryte IS 0-1 AIK (1ª rodada) fica sem data (PE-54, decisão do Guilherme de 24/12/2026): o ogol dá 05/04/1998, a data da rodada, que está errada; o transfermarkt dá 11/06/1998 e a RSSSF, 12/06/1998, e não há uma 3ª fonte; as datas ficam na observação do jogo
- 7 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): AIK x Trelleborgs FF, 1998-04-12 -> 1998-04-13; BK Häcken x Örgryte IS, 1998-04-12 -> 1998-04-13; IF Elfsborg x Helsingborgs IF, 1998-04-12 -> 1998-04-13; Örebro SK x IFK Norrköping, 1998-04-12 -> 1998-04-13; Malmö FF x Hammarby IF, 1998-04-12 -> 1998-04-13; IFK Norrköping x IF Elfsborg, 1998-04-05 -> 1998-05-07; Halmstads BK x Malmö FF, 1998-08-09 -> 1998-08-06
- 109 jogos de rodadas de vários dias na RSSSF ("[Apr 25-26]"), sem o dia de cada jogo: fica o dia do ogol, com "data entre ... (a página dá só o intervalo; dia do ogol)" (D-245); 0 fora do intervalo

### 1999

- AIK x IF Elfsborg (1999-06-21): fica IF Elfsborg 2-2 AIK (mando da matriz da Wikipédia); o ogol dá AIK 2-2 IF Elfsborg
- IF Elfsborg x AIK (1999-07-31): fica AIK 3-0 IF Elfsborg (mando da matriz da Wikipédia); o ogol dá IF Elfsborg 0-3 AIK

### 2000

- rodada 21: o ogol põe os 7 jogos em 20/09, o dia do Örgryte x Elfsborg adiado da 19ª; a RSSSF dá de 20 a 26/09. Corrigidos pela RSSSF os dois que ficavam com dois jogos do mesmo clube no dia (Örgryte x Halmstad 24/09, Elfsborg x Västra Frölunda 25/09) e, desde 24/12/2026, mais 4 pelo transfermarkt, igual à RSSSF (SWE1-008); o Hammarby x AIK fica em 20/09 (ogol e RSSSF; o transfermarkt dá 21/09)
- 44 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): IFK Norrköping x GAIS, 2000-04-17 -> 2000-04-18; GAIS x Halmstads BK, 2000-06-04 -> 2000-07-04; Hammarby IF x IF Elfsborg, 2000-06-04 -> 2000-07-04; Helsingborgs IF x Västra Frölunda IF, 2000-06-05 -> 2000-07-05; IFK Norrköping x AIK, 2000-06-05 -> 2000-07-05; GIF Sundsvall x IFK Göteborg, 2000-06-05 -> 2000-07-05; Örebro SK x Trelleborgs FF, 2000-06-05 -> 2000-07-05; Örgryte IS x BK Häcken, 2000-06-05 -> 2000-07-05; e mais 36

### 2001

- Helsingborgs IF x IF Elfsborg (2001-05-08): DA no ogol; fica 3-0 pela matriz da Wikipédia
- IF Elfsborg x Hammarby IF (2001-05-14): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Trelleborgs FF x IF Elfsborg (2001-05-20): DA no ogol; fica 3-0 pela matriz da Wikipédia
- IF Elfsborg x Örgryte IS (2001-07-30): DA no ogol; fica 0-3 pela matriz da Wikipédia

### 2002

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 158 jogos

### 2003

- 80 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): Landskrona BoIS x IFK Göteborg, 2003-04-07 -> 2003-04-05; AIK x Enköpings SK, 2003-04-07 -> 2003-04-06; Örgryte IS x Helsingborgs IF, 2003-04-07 -> 2003-04-06; GIF Sundsvall x AIK, 2003-04-14 -> 2003-04-13; IF Elfsborg x Örgryte IS, 2003-04-14 -> 2003-04-13; Enköpings SK x Landskrona BoIS, 2003-04-14 -> 2003-04-15; Halmstads BK x Örebro SK, 2003-04-21 -> 2003-04-18; Helsingborgs IF x GIF Sundsvall, 2003-04-21 -> 2003-04-18; e mais 72
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Halmstads BK x IF Elfsborg, ogol 2003-05-26, RSSSF 2003-05-27)

### 2004

- Örebro SK (8º) rebaixado pela federação: a comissão de licenças negou a licença da Allsvenskan de 2005 pela situação financeira do clube; o Assyriska FF subiu no lugar (Wikipédia)
- GIF Sundsvall x Örgryte IS (2004-04-18): fica 3-0 (1-1 em campo; vitória dada ao GIF Sundsvall pela SvFF em 05/11/2004 (jogadores estrangeiros irregulares no Örgryte IS; Wikipédia sueca, "Fotbollsallsvenskan 2004", com a decisão da SvFF))
- 8 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): Halmstads BK x Trelleborgs FF, 2004-04-11 -> 2004-04-09; IFK Göteborg x IF Elfsborg, 2004-04-11 -> 2004-04-09; Malmö FF x Örebro SK, 2004-04-11 -> 2004-04-09; AIK x Helsingborgs IF, 2004-08-30 -> 2004-08-29; Hammarby IF x Halmstads BK, 2004-08-29 -> 2004-08-30; Halmstads BK x Malmö FF, 2004-09-12 -> 2004-09-14; Landskrona BoIS x Kalmar FF, 2004-09-19 -> 2004-09-18; Djurgårdens IF x Trelleborgs FF, 2004-09-27 -> 2004-09-26
- tabela da RSSSF x jogos — GIF Sundsvall tabela [26, 8, 8, 10, 28, 30, 32] jogos [26, 9, 7, 10, 30, 29, 34] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Örgryte IS tabela [26, 6, 10, 10, 25, 33, 28] jogos [26, 6, 9, 11, 24, 35, 27] (a tabela da Wikipédia fecha com os jogos)
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: 157 jogos

### 2005

- 7 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): BK Häcken x Malmö FF, 2005-07-24 -> 2005-07-21; Gefle IF x Hammarby IF, 2005-07-24 -> 2005-07-25; IF Elfsborg x Assyriska FF, 2005-07-24 -> 2005-07-25; Örgryte IS x Kalmar FF, 2005-07-24 -> 2005-07-25; Malmö FF x IF Elfsborg, 2005-07-31 -> 2005-07-30; Landskrona BoIS x Gefle IF, 2005-08-01 -> 2005-08-02; Örgryte IS x Malmö FF, 2005-08-21 -> 2005-08-20
- 7 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Gefle IF x Malmö FF, ogol 2005-10-16, RSSSF 2005-10-03)
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: IF Elfsborg x Örgryte IS (2005-04-17, 20:00 no ogol); IFK Göteborg x Assyriska FF (2005-04-17, 20:00 no ogol); Landskrona BoIS x Malmö FF (2005-04-17, 20:00 no ogol)

### 2006

- placar diferente na matriz da Wikipédia — AIK x Gefle IF: ogol 2-2; Wikipédia 2-1

### 2007

- 2 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): Trelleborgs FF x IF Elfsborg, 2007-07-28 -> 2007-05-17; Trelleborgs FF x GAIS, 2007-07-15 -> 2007-07-14
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Gefle IF x Halmstads BK, ogol 2007-06-24, RSSSF 2007-06-23)

### 2008

- 1 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): Malmö FF x IFK Göteborg, 2008-04-02 -> 2008-03-31
- tabela da RSSSF x jogos — IFK Norrköping tabela [30, 4, 8, 18, 31, 58, 17] jogos [30, 4, 8, 18, 31, 58, 20] (a tabela da Wikipédia fecha com os jogos)

### 2009

- GAIS x Halmstads BK (2009-11-01): fica Halmstads BK 1-3 GAIS (mando da matriz da Wikipédia); o ogol dá GAIS 3-1 Halmstads BK

### 2010

- placar diferente na ESPN — Malmö FF x Gefle IF (2010-08-15): 2-0, ESPN 1-0
- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: AIK x Mjällby AIF (2010-03-14, 22:30 no ogol); BK Häcken x Djurgårdens IF (2010-03-14, 22:00 no ogol); Halmstads BK x Trelleborgs FF (2010-03-14, 22:00 no ogol); Helsingborgs IF x IF Brommapojkarna (2010-03-14, 22:00 no ogol)
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: Kalmar FF x IFK Göteborg (2010-03-13, 00:00 no ogol); GAIS x Malmö FF (2010-03-15, 03:00 no ogol); Gefle IF x IF Elfsborg (2010-03-15, 03:00 no ogol); Örebro SK x Åtvidabergs FF (2010-03-15, 03:00 no ogol)

### 2011

- Syrianska FC x AIK (2011-04-25): WO no ogol; fica 3-0 pela matriz da Wikipédia
- Malmö FF x Helsingborgs IF (2011-05-24): WO no ogol; fica 0-3 pela matriz da Wikipédia

### 2012

- hora do ogol que passa da meia-noite no horário de Estocolmo (a marca de hora desconhecida do ogol), fica sem hora: Gefle IF x Örebro SK (2012-05-23, 20:00 no ogol); Helsingborgs IF x Djurgårdens IF (2012-05-23, 20:00 no ogol); IFK Norrköping x Åtvidabergs FF (2012-05-23, 20:00 no ogol); Syrianska FC x Mjällby AIF (2012-05-23, 20:00 no ogol)

### 2013

- 6 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): Östers IF x IF Brommapojkarna, 2013-08-04 -> 2013-08-03; Kalmar FF x Syrianska FC, 2013-08-04 -> 2013-08-03; AIK x IF Elfsborg, 2013-08-04 -> 2013-08-03; IFK Norrköping x Mjällby AIF, 2013-08-04 -> 2013-08-05; Djurgårdens IF x Helsingborgs IF, 2013-08-04 -> 2013-08-05; IF Elfsborg x IFK Norrköping, 2013-09-16 -> 2013-09-15
- placar diferente na matriz da Wikipédia — Östers IF x IF Brommapojkarna: ogol 0-0; Wikipédia 1-1
- placar diferente na ESPN — Syrianska FC x Kalmar FF (2013-03-31): 0-3, ESPN 0-1

### 2014

- 1 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): BK Häcken x Malmö FF, 2014-09-14 -> 2014-09-13
- placar diferente na ESPN — Halmstads BK x Åtvidabergs FF (2014-10-05): 1-3, ESPN 1-2

### 2015

- sem ocorrências

### 2016

- IFK Göteborg x Malmö FF (2016-04-27): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Jönköpings Södra IF x Östersunds FK (2016-08-15): SUSP no ogol; fica 1-1 pela matriz da Wikipédia
- 4 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): Östersunds FK x BK Häcken, 2016-04-17 -> 2016-04-15; Malmö FF x BK Häcken, 2016-05-05 -> 2016-05-01; Jönköpings Södra IF x Helsingborgs IF, 2016-05-15 -> 2016-05-13; Helsingborgs IF x Gefle IF, 2016-08-07 -> 2016-08-05
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Djurgårdens IF x AIK, ogol 2016-09-21, RSSSF 2016-09-22)
- placar diferente na matriz da Wikipédia — IFK Göteborg x Hammarby IF: ogol 2-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — IFK Göteborg x Helsingborgs IF: ogol 2-0; Wikipédia 2-1

### 2017

- 1 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): IFK Göteborg x IK Sirius, 2017-10-01 -> 2017-09-29

### 2018

- 1 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): Hammarby IF x Malmö FF, 2018-05-22 -> 2018-05-16
- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: BK Häcken x IF Elfsborg, ogol 2018-05-14, RSSSF 2018-05-12)

### 2019

- 5 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): Örebro SK x Helsingborgs IF, 2019-06-30 -> 2019-06-28; Helsingborgs IF x Östersunds FK, 2019-09-01 -> 2019-08-30; IK Sirius x Falkenbergs FF, 2019-09-15 -> 2019-09-13; GIF Sundsvall x Djurgårdens IF, 2019-09-22 -> 2019-09-20; AFC Eskilstuna x GIF Sundsvall, 2019-10-20 -> 2019-10-18
- hora do ogol que cai antes das 08:00 ou depois das 22:59 no horário local (a marca de hora desconhecida do ogol), fica sem hora: GIF Sundsvall x AFC Eskilstuna (2019-06-29, 18:00 no ogol)

### 2020

- sem ocorrências

### 2021

- sem ocorrências

### 2022

- nome do football-data sem cadastro: Oster x Varberg
- nome do football-data sem cadastro: Varberg x Oster

### 2023

- sem ocorrências

### 2024

- 1 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): IFK Värnamo x BK Häcken, 2024-07-21 -> 2024-07-20

### 2025

- nome do football-data sem cadastro: Norrkoping x Oster
- nome do football-data sem cadastro: Oster x Hacken
- nome do football-data sem cadastro: Halmstad x Oster
- nome do football-data sem cadastro: Oster x AIK
- nome do football-data sem cadastro: Djurgarden x Oster
- nome do football-data sem cadastro: Malmo FF x Oster
- nome do football-data sem cadastro: Oster x Hammarby
- nome do football-data sem cadastro: Oster x Elfsborg
- nome do football-data sem cadastro: Goteborg x Oster
- nome do football-data sem cadastro: Oster x GAIS
- nome do football-data sem cadastro: Varnamo x Oster
- nome do football-data sem cadastro: Degerfors x Oster
- nome do football-data sem cadastro: Oster x Sirius
- nome do football-data sem cadastro: Oster x Mjallby
- nome do football-data sem cadastro: Brommapojkarna x Oster
- nome do football-data sem cadastro: Oster x Malmo FF
- nome do football-data sem cadastro: AIK x Oster
- nome do football-data sem cadastro: Sirius x Oster
- nome do football-data sem cadastro: Oster x Brommapojkarna
- nome do football-data sem cadastro: Hacken x Oster
- nome do football-data sem cadastro: Oster x Norrkoping
- nome do football-data sem cadastro: Hammarby x Oster
- nome do football-data sem cadastro: Oster x Varnamo
- nome do football-data sem cadastro: Mjallby x Oster
- nome do football-data sem cadastro: Oster x Goteborg
- nome do football-data sem cadastro: Oster x Halmstad
- nome do football-data sem cadastro: Elfsborg x Oster
- nome do football-data sem cadastro: Oster x Degerfors
- nome do football-data sem cadastro: GAIS x Oster
- nome do football-data sem cadastro: Oster x Djurgarden

### 2026

- 1 datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do football-data (SWE1-008): Örgryte IS x IFK Göteborg, 2026-05-18 -> 2026-05-19
- placar diferente na ESPN — Örgryte IS x IF Elfsborg (2026-05-29): 2-2, ESPN 0-0
- artilheiro: Paulos Abraham (Hammarby IF), 18, pela Wikipédia (sv e en, "Fotbollsallsvenskan 2026" e "2026 Allsvenskan"; a sueca cita a estatística da SvFF); a lista da RSSSF ainda não tem 2026

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_swe.py`, pelo alvo do link da Wikipédia (en nas tabelas da Allsvenskan, sv na copa), os mesmos artigos nas duas: "AIK Fotboll" = AIK, "Hammarby Fotboll" = Hammarby IF, "Eskilstuna City FK" = IK City, o "Kalmar IS" (1919-1923) e o "IF Gothia" (1917) da copa = Kalmar FF (D-95 a); o segundo time do Örgryte das finais de 1897 e 1901 é "Örgryte IS 2". Na copa, as grafias do mesmo clube em anos diferentes ficam juntas (Köping IS / Köpings IS, Johanneshof IF / Johanneshofs IF / IK); o IF Svithiod de Helsingborg (1905) fica separado do IF Swithiod de Estocolmo (D-95 b) e o IF Sleipner de Estocolmo (1904), do IK Sleipner de Norrköping.
- Nas fontes sem link (ogol, RSSSF, ESPN, football-data), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas da Allsvenskan antes de 1939/40:** o ogol não tem os jogos; a Wikipédia e a RSSSF só têm a matriz.
- **Autores dos gols antes de 2009:** sem a ESPN; na copa, só os das fichas da Wikipédia em sueco.
