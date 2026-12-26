# Campeonato Finlandês — coleta de dados

Gerado por `python coleta/fin-1/importar.py`. Pacote em `data/coleta/fin-1/pacote/`.

**Edições:** 117, de 1908 a 2026 (escopo A e identidade 1, Guilherme, 23/12/2026): os títulos da lista da RSSSF (finchamp.html), um por ano; 1914 e 1943 não foram disputados. De 1908 a 1929 o campeonato foi em mata-mata (Mestaruuskilpailu), com todas as rodadas, inclusive as preliminares regionais, pela Wikipédia em finlandês. A liga (Mestaruussarja) começa em 1930; 1940 e 1942 voltaram a ser em copa (a guerra). "1941" é a liga de 1940/41 (abandonada, a tabela declarada final) e "1944" a de 1943/44 (com o desempate; sem os jogos anulados do MKV e do TPV). De 1945 a 1947, a liga interna da SPL (a federação) como 1ª fase e a fase final contra os clubes do TUL (a federação operária), que deu o título. 1948: só a temporada de outono. Futisliiga em 1990 e 1991, Veikkausliiga desde 1992. Ficam de fora os grupos de acesso e rebaixamento de 1979 a 1983, 1993 e 2002 (com clubes da 2ª divisão), as barragens, o play-off da vaga europeia (desde 2019) e 2027.

**Total:** 13060 jogos (5732 com data, 4663 com rodada), 40422 gols (2830 com autor), 159 clubes. A ESPN tem a liga ("fin.1"), mas sem nenhum jogo: sem cartões.

**Fontes:**
- Artilheiros (ajustes de 25/12/2026): votam a lista da RSSSF (tablesf/fintops.html, a principal; as da 1ª fase e da liga interna da SPL ficam fora), a ficha de cada artigo e as listas "Top scorers" dos artigos "Mestaruussarja" e "Veikkausliiga" (en), a lista "Maalikuninkaat" do "Veikkausliiga" (fi), as estatísticas de cada edição do ogol (desde 2008; antes ele não tem os autores dos gols) e a lista do transfermarkt (só nas temporadas de fase única: nas outras ela é só da 1ª fase). Duas fontes de sites diferentes que concordam valem contra uma (PE-T2; o artigo da temporada e a lista na mesma Wikipédia contam como um site); o nome é o da Wikipédia em inglês e o clube o que mais fontes dão, entre os da classificação (`artilheiros`, `coleta/fin-1/artilheiros_fontes.py`);
- Wikipédia (fi): os artigos da era de copa ("Jalkapallon suomenmestaruuskilpailut 1908" a 1929, 1942, 1945 a 1947; "Jalkapallon cup-kilpailu 1940"), com as tabelas de cada rodada, as chaves ({{4RoundBracket-Byes}}, {{Turnauspuu16}}) e as fichas ({{Jalkapallo-ottelu}}: data, estádio, público, árbitro, autores dos gols), e as ligas internas da SPL de 1945 a 1947 (tabela e matriz {{Fb r}}); leitor `coleta/fin-1/wiki_fi.py`;
- ogol (zerozero: "liga-finlandesa"): base dos jogos em 1991, 1992, 2000, 2001 e desde 2003, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as outras edições vêm vazias); calendários em `data/cache/ogol-fin-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1930 a 1990 e de 1993 a 1999 e 2002; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas);
- RSSSF: a finhist.html (as tabelas de 1930 a 2019, os desempates, o mata-mata do título de 1984, 1985 e 1990, as semifinais e as finais da era de copa e as ligas internas da SPL), a página de cada temporada de 1993 a 2025 (tablesf/fin93.html a fin2025.html: as tabelas e, desde 1998, os jogos rodada a rodada, com os autores dos gols de 1999 a 2001 e de 2004 a 2006; nos anos sem o ogol, a rodada, a data e o 3º placar dos jogos da matriz; nos do ogol, voto na conferência) e a lista de campeões (finchamp.html); leitor `coleta/fin-1/rsssf_fin.py`;
- football-data (FIN.csv, desde 2012): 3ª fonte dos placares e das datas.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. A matriz que não fecha com as duas tabelas publicadas, que concordam entre si: a classificação fica com os números publicados (observação na linha). Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18). Pontos: 2 por vitória até 1990, 3 desde 1991. Os desempates entre clubes da 1ª divisão (título, rebaixamento, posição) ficam na fase "Desempate", fora dos números da liga. No mata-mata (a era de copa, 1940, 1942, a copa de 1945): o campeão (o da lista da RSSSF), o vice, depois a fase alcançada e a campanha (D-02); a Wikipédia em finlandês (que cita os jornais da época) fica quando difere da RSSSF, com a diferença nas ocorrências.

**Formatos:** 1908 a 1929, 1940 e 1942: copa em jogo único (empate, prorrogação e jogo extra). 1930 a 1978: liga de 8 a 14 clubes (turno único em 1930, 1931, 1943/44 e 1948). 1979 a 1983: fase preliminar e grupo do título (com os pontos levados). 1984, 1985 e 1990: fase preliminar e mata-mata do título. 1988, 1989, 1996 e 1999: grupo do título e de rebaixamento. Desde 2019 (menos 2020, com a fase final cancelada pela covid): 22 rodadas, depois os grupos do título e de rebaixamento, com os pontos levados.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 115 tabelas, média de gols em 1, confronto direto em 3, número de vitórias em 1).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1908 | 5 | 5 | 35 | 0 | 0 / 0 | Unitas | — |
| 1909 | 4 | 4 | 15 | 0 | 0 / 0 | PUS | — |
| 1910 | 6 | 5 | 28 | 0 | 0 / 0 | Åbo IFK | — |
| 1911 | 8 | 10 | 43 | 0 | 0 / 0 | HJK | — |
| 1912 | 5 | 4 | 21 | 8 | 0 / 0 | HJK | — |
| 1913 | 6 | 7 | 42 | 0 | 0 / 0 | Kiffen | — |
| 1915 | 10 | 10 | 66 | 0 | 0 / 0 | Kiffen | — |
| 1916 | 10 | 10 | 70 | 0 | 0 / 0 | Kiffen | — |
| 1917 | 13 | 14 | 82 | 0 | 0 / 0 | HJK | — |
| 1918 | 8 | 8 | 28 | 0 | 0 / 0 | HJK | — |
| 1919 | 9 | 9 | 43 | 0 | 0 / 0 | HJK | — |
| 1920 | 10 | 10 | 43 | 0 | 0 / 0 | Åbo IFK | — |
| 1921 | 14 | 15 | 69 | 0 | 0 / 0 | HPS | — |
| 1922 | 21 | 20 | 117 | 0 | 0 / 0 | HPS | — |
| 1923 | 25 | 25 | 144 | 0 | 0 / 0 | HJK | — |
| 1924 | 21 | 26 | 124 | 0 | 0 / 0 | Åbo IFK | — |
| 1925 | 14 | 15 | 85 | 0 | 0 / 0 | HJK | — |
| 1926 | 17 | 17 | 96 | 0 | 0 / 0 | HPS | — |
| 1927 | 21 | 21 | 121 | 0 | 0 / 0 | HPS | — |
| 1928 | 20 | 20 | 100 | 0 | 0 / 0 | TPS | — |
| 1929 | 22 | 24 | 143 | 0 | 0 / 0 | HPS | — |
| 1930 | 8 | 29 | 156 | 0 | 2 / 0 | HIFK | — |
| 1931 | 8 | 28 | 136 | 0 | 2 / 0 | HIFK | — |
| 1932 | 8 | 56 | 282 | 0 | 2 / 0 | HPS | — |
| 1933 | 8 | 56 | 238 | 0 | 2 / 0 | HIFK | — |
| 1934 | 8 | 56 | 229 | 0 | 2 / 0 | HPS | — |
| 1935 | 8 | 56 | 238 | 0 | 2 / 0 | HPS | — |
| 1936 | 8 | 56 | 234 | 0 | 2 / 0 | HJK | — |
| 1937 | 8 | 56 | 265 | 0 | 2 / 0 | HIFK | — |
| 1938 | 8 | 57 | 240 | 0 | 2 / 0 | HJK | — |
| 1939 | 8 | 49 | 211 | 0 | 2 / 0 | TPS | — |
| 1940 | 18 | 17 | 101 | 35 | 0 / 0 | Sudet | — |
| 1941 | 8 | 52 | 242 | 0 | 2 / 0 | TPS | — |
| 1942 | 15 | 15 | 84 | 0 | 0 / 0 | Toverit Helsinki | — |
| 1944 | 8 | 29 | 134 | 0 | 2 / 0 | Vasa IFK | — |
| 1945 | 88 | 119 | 640 | 0 | 4 / 0 | VPS | — |
| 1946 | 9 | 59 | 245 | 14 | 2 / 0 | Vasa IFK | — |
| 1947 | 10 | 64 | 280 | 5 | 2 / 2 | HIFK | — |
| 1948 | 16 | 121 | 427 | 0 | 2 / 0 | VPS | — |
| 1949 | 12 | 132 | 506 | 0 | 2 / 0 | TPS | — |
| 1950 | 10 | 90 | 357 | 0 | 2 / 0 | Ilves-Kissat | — |
| 1951 | 10 | 90 | 356 | 0 | 0 / 2 | KTP | — |
| 1952 | 10 | 90 | 322 | 0 | 2 / 0 | KTP | — |
| 1953 | 10 | 91 | 304 | 0 | 0 / 2 | Vasa IFK | — |
| 1954 | 10 | 90 | 279 | 0 | 2 / 0 | Pyrkivä Turku | — |
| 1955 | 10 | 91 | 325 | 0 | 2 / 0 | Kiffen | — |
| 1956 | 10 | 90 | 283 | 0 | 2 / 0 | KuPS | — |
| 1957 | 10 | 90 | 342 | 0 | 2 / 0 | HPS | — |
| 1958 | 10 | 92 | 361 | 0 | 0 / 2 | KuPS | — |
| 1959 | 10 | 90 | 355 | 0 | 2 / 0 | HIFK | — |
| 1960 | 12 | 132 | 574 | 0 | 2 / 0 | Haka | — |
| 1961 | 12 | 132 | 515 | 0 | 2 / 0 | HIFK | — |
| 1962 | 12 | 132 | 499 | 0 | 2 / 0 | Haka | — |
| 1963 | 12 | 132 | 428 | 0 | 0 / 2 | Reipas Lahti | — |
| 1964 | 12 | 132 | 423 | 0 | 2 / 0 | HJK | — |
| 1965 | 12 | 132 | 398 | 0 | 2 / 0 | Haka | — |
| 1966 | 12 | 132 | 423 | 0 | 2 / 0 | KuPS | — |
| 1967 | 12 | 132 | 412 | 0 | 2 / 0 | Reipas Lahti | — |
| 1968 | 12 | 132 | 449 | 0 | 2 / 0 | TPS | — |
| 1969 | 12 | 132 | 460 | 0 | 2 / 0 | KPV | — |
| 1970 | 12 | 132 | 446 | 0 | 2 / 0 | Reipas Lahti | — |
| 1971 | 14 | 182 | 535 | 0 | 0 / 2 | TPS | — |
| 1972 | 12 | 132 | 404 | 0 | 2 / 0 | TPS | — |
| 1973 | 12 | 132 | 370 | 0 | 0 / 2 | HJK | — |
| 1974 | 12 | 132 | 406 | 0 | 2 / 0 | KuPS | — |
| 1975 | 12 | 133 | 368 | 0 | 2 / 0 | TPS | — |
| 1976 | 12 | 132 | 364 | 0 | 2 / 0 | KuPS | — |
| 1977 | 12 | 132 | 364 | 0 | 2 / 0 | Haka | — |
| 1978 | 12 | 132 | 370 | 0 | 2 / 0 | HJK | — |
| 1979 | 12 | 160 | 485 | 0 | 4 / 0 | OPS | — |
| 1980 | 12 | 160 | 489 | 0 | 4 / 0 | OPS | OPS -17 pontos; Haka -15 pontos; HJK -15 pontos; TPS -15 pontos; KTP -12 pontos; Ilves -9 pontos; Sepsi-78 -9 pontos; KuPS -8 pontos |
| 1981 | 12 | 160 | 498 | 0 | 4 / 0 | HJK | HJK -14 pontos; Koparit -15 pontos; Haka -13 pontos; TPS -14 pontos; Ilves -12 pontos; KTP -13 pontos; KuPS -11 pontos; OPS -12 pontos |
| 1982 | 12 | 160 | 530 | 0 | 4 / 0 | Kuusysi | Kuusysi -12 pontos; HJK -12 pontos; Haka -14 pontos; TPS -14 pontos; Koparit -14 pontos; KPV -12 pontos; Ilves -13 pontos; KuPS -10 pontos |
| 1983 | 12 | 160 | 514 | 0 | 4 / 0 | Ilves | Ilves -14 pontos; HJK -14 pontos; Haka -14 pontos; TPS -16 pontos; Kuusysi -14 pontos; KPV -11 pontos; Koparit -10 pontos; RoPS -12 pontos |
| 1984 | 12 | 141 | 462 | 0 | 2 / 0 | Kuusysi | — |
| 1985 | 12 | 142 | 424 | 0 | 2 / 0 | HJK | — |
| 1986 | 12 | 132 | 354 | 0 | 2 / 0 | Kuusysi | — |
| 1987 | 12 | 132 | 371 | 0 | 0 / 2 | HJK | — |
| 1988 | 12 | 162 | 441 | 0 | 6 / 0 | HJK | — |
| 1989 | 12 | 162 | 477 | 0 | 0 / 6 | Kuusysi | — |
| 1990 | 12 | 150 | 370 | 0 | 2 / 0 | HJK | — |
| 1991 | 12 | 198 | 600 | 0 | 2 / 0 | Kuusysi | — |
| 1992 | 12 | 198 | 566 | 0 | 2 / 0 | HJK | — |
| 1993 | 12 | 160 | 433 | 0 | 4 / 0 | Jazz | — |
| 1994 | 14 | 182 | 508 | 0 | 0 / 2 | TPV | — |
| 1995 | 14 | 182 | 487 | 0 | 2 / 0 | Haka | — |
| 1996 | 12 | 162 | 412 | 0 | 6 / 0 | Jazz | — |
| 1997 | 10 | 135 | 334 | 0 | 2 / 0 | HJK | — |
| 1998 | 10 | 135 | 343 | 0 | 2 / 0 | Haka | — |
| 1999 | 12 | 172 | 442 | 395 | 6 / 0 | Haka | — |
| 2000 | 12 | 198 | 517 | 499 | 2 / 0 | Haka | — |
| 2001 | 12 | 198 | 508 | 502 | 2 / 0 | Tampere United | — |
| 2002 | 12 | 160 | 408 | 0 | 4 / 0 | HJK | — |
| 2003 | 14 | 182 | 520 | 0 | 2 / 0 | HJK | — |
| 2004 | 14 | 182 | 496 | 490 | 2 / 0 | Haka | — |
| 2005 | 14 | 182 | 473 | 472 | 1 / 1 | MyPa | — |
| 2006 | 13 | 156 | 410 | 410 | 2 / 0 | Tampere United | — |
| 2007 | 14 | 182 | 458 | 0 | 2 / 0 | Tampere United | — |
| 2008 | 14 | 182 | 482 | 0 | 2 / 0 | Inter Turku | — |
| 2009 | 14 | 182 | 498 | 0 | 2 / 0 | HJK | — |
| 2010 | 14 | 182 | 513 | 0 | 2 / 0 | HJK | — |
| 2011 | 12 | 198 | 599 | 0 | 2 / 0 | HJK | — |
| 2012 | 12 | 198 | 535 | 0 | 2 / 0 | HJK | — |
| 2013 | 12 | 198 | 525 | 0 | 2 / 0 | HJK | — |
| 2014 | 12 | 198 | 513 | 0 | 2 / 0 | HJK | — |
| 2015 | 12 | 198 | 448 | 0 | 1 / 1 | SJK | — |
| 2016 | 12 | 198 | 459 | 0 | 2 / 0 | IFK Mariehamn | PK-35 Vantaa -6 pontos |
| 2017 | 12 | 198 | 542 | 0 | 2 / 0 | HJK | — |
| 2018 | 12 | 198 | 490 | 0 | 2 / 0 | HJK | — |
| 2019 | 12 | 162 | 396 | 0 | 3 / 0 | KuPS | — |
| 2020 | 12 | 132 | 372 | 0 | 2 / 0 | HJK | — |
| 2021 | 12 | 162 | 408 | 0 | 6 / 0 | HJK | — |
| 2022 | 12 | 162 | 480 | 0 | 5 / 0 | HJK | — |
| 2023 | 12 | 162 | 417 | 0 | 5 / 0 | HJK | — |
| 2024 | 12 | 162 | 475 | 0 | 5 / 0 | KuPS | — |
| 2025 | 12 | 177 | 583 | 0 | 6 / 0 | KuPS | — |
| 2026 | 12 | 177 | 462 | 0 | 3 / 0 | Inter Turku | — |

## Conferência e ocorrências, temporada a temporada

### 1908

- 5 jogos pela Wikipédia em finlandês (5 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes
- autores da Wikipédia em finlandês que não fecham com o placar (ou com autor desconhecido): Unitas 4-1 PUS

### 1909

- 4 jogos pela Wikipédia em finlandês (4 com data); as semifinais e a final da RSSSF (finhist.html): 2 iguais e 1 diferentes
- HIFK x HJK (1909-09-26): jogo anulado e jogado de novo; fica sem placar (n/p): a semifinal de 26/09 (2-1 em campo) foi declarada "riidan alaiseksi" e mandada jogar de novo pela federação (Wikipédia em finlandês: "ottelu julistettiin riidan alaiseksi ja palloliiton harkinnan jälkeen määrättiin uusittavaksi"); o jogo que valeu foi o de 10/10
- RSSSF diferente — semifinal HIFK x HJK: RSSSF 1-1, 3-2, Wikipédia (fi) 3-1 (fica a Wikipédia em finlandês, que cita os jornais da época)

### 1910

- 5 jogos pela Wikipédia em finlandês (5 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1911

- 10 jogos pela Wikipédia em finlandês (0 com data); as semifinais e a final da RSSSF (finhist.html): 2 iguais e 1 diferentes
- RSSSF diferente — semifinal Åbo IFK x Viipurin Reipas: RSSSF W.O., Wikipédia (fi) 8-0 (fica a Wikipédia em finlandês, que cita os jornais da época)

### 1912

- 4 jogos pela Wikipédia em finlandês (4 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1913

- 7 jogos pela Wikipédia em finlandês (7 com data); as semifinais e a final da RSSSF (finhist.html): 2 iguais e 1 diferentes
- RSSSF diferente — semifinal Åbo IFK x Turun Riento: RSSSF 1-1, 0-0, 3-0, Wikipédia (fi) 1-1, 0-0, 3-1 (fica a Wikipédia em finlandês, que cita os jornais da época)

### 1915

- 10 jogos pela Wikipédia em finlandês (6 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1916

- 10 jogos pela Wikipédia em finlandês (10 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1917

- 14 jogos pela Wikipédia em finlandês (14 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1918

- 8 jogos pela Wikipédia em finlandês (8 com data); as semifinais e a final da RSSSF (finhist.html): 2 iguais e 1 diferentes
- RSSSF diferente — semifinal HJK x HIFK: RSSSF 4-1, Wikipédia (fi) 0-0, 4-1 (fica a Wikipédia em finlandês, que cita os jornais da época)

### 1919

- 9 jogos pela Wikipédia em finlandês (9 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1920

- 10 jogos pela Wikipédia em finlandês (10 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1921

- 15 jogos pela Wikipédia em finlandês (12 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1922

- 20 jogos pela Wikipédia em finlandês (18 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1923

- 25 jogos pela Wikipédia em finlandês (24 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes
- autores da Wikipédia em finlandês que não fecham com o placar (ou com autor desconhecido): HJK 3-1 TPS

### 1924

- 26 jogos pela Wikipédia em finlandês (26 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1925

- 15 jogos pela Wikipédia em finlandês (14 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1926

- 17 jogos pela Wikipédia em finlandês (17 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1927

- 21 jogos pela Wikipédia em finlandês (6 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1928

- 20 jogos pela Wikipédia em finlandês (19 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1929

- 24 jogos pela Wikipédia em finlandês (24 com data); as semifinais e a final da RSSSF (finhist.html): 2 iguais e 1 diferentes
- RSSSF diferente — final HPS x HIFK: RSSSF 4-0, Wikipédia (fi) 6-2 (fica a Wikipédia em finlandês, que cita os jornais da época)

### 1930

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga; RSSSF, finhist.html): HIFK 4-1 TPS

### 1931

- sem ocorrências

### 1932

- sem ocorrências

### 1933

- sem ocorrências

### 1934

- sem ocorrências

### 1935

- sem ocorrências

### 1936

- sem ocorrências

### 1937

- sem ocorrências

### 1938

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga; RSSSF, finhist.html): HIFK 5-1 Koparit

### 1939

- sem ocorrências

### 1940

- 17 jogos pela Wikipédia em finlandês (17 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes

### 1941

- sem ocorrências

### 1942

- 15 jogos pela Wikipédia em finlandês (14 com data); as semifinais e a final da RSSSF (finhist.html): 3 iguais e 0 diferentes
- autores da Wikipédia em finlandês que não fecham com o placar (ou com autor desconhecido): VPS 1-4 Toverit Helsinki
- autores da Wikipédia em finlandês que não fecham com o placar (ou com autor desconhecido): Toverit Helsinki 6-4 Sudet

### 1944

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga; RSSSF, finhist.html): Vasa IFK 5-1 TPS
- artilheiro: Urho Teräs 9 (RSSSF (tablesf/fintops.html), Wikipédia (Mestaruussarja, Top scorers)); Leo Turunen 9 (RSSSF (tablesf/fintops.html), Wikipédia (Mestaruussarja, Top scorers)), com fontes de dois sites ou mais; ficam de fora: Urho Teräs 14 (Wikipédia (1944 Mestaruussarja) ficha), uma fonte só (ou um site só); Leo Turunen 14 (Wikipédia (1944 Mestaruussarja) ficha), uma fonte só (ou um site só)
- artilheiro Leo Turunen: clube Sudet (outras fontes: HJK)

### 1945

- a copa SPL x TUL: 88 jogos pela Wikipédia em finlandês (a qualificação da SPL, a do TUL, a 1ª e a 2ª rodada e a chave das oitavas à final, sem datas); as semifinais e a final da RSSSF: 3 iguais e 0 diferentes; a liga interna da SPL (dois grupos e a final TPS 2-1 VIFK) pela Wikipédia em finlandês, sem datas fora a final

### 1946

- sem ocorrências

### 1947

- tabela (Liga interna da SPL) da Wikipédia (fi) x jogos — VPS tabela [14, 8, 1, 5, 36, 21, 17] jogos [14, 8, 1, 5, 37, 21, 17]
- tabela (Liga interna da SPL) da Wikipédia (fi) x jogos — Kiffen tabela [14, 0, 2, 12, 16, 52, 2] jogos [14, 0, 2, 12, 16, 53, 2]
- tabela (Liga interna da SPL) da RSSSF x jogos — HIFK tabela [14, 9, 2, 3, 37, 19, 20] jogos [14, 9, 2, 3, 37, 18, 20]
- tabela (Liga interna da SPL) da RSSSF x jogos — VPS tabela [14, 8, 1, 5, 36, 21, 17] jogos [14, 8, 1, 5, 37, 21, 17]
- tabela (Liga interna da SPL) da RSSSF x jogos — TPS tabela [14, 8, 1, 5, 35, 22, 17] jogos [14, 8, 1, 5, 34, 22, 17]
- tabela (Liga interna da SPL) da RSSSF x jogos — Kiffen tabela [14, 0, 2, 12, 16, 52, 2] jogos [14, 0, 2, 12, 16, 53, 2]
- VPS: a matriz da Wikipédia (fi) não fecha com as duas tabelas publicadas, que concordam: a classificação fica com os números publicados
- Kiffen: a matriz da Wikipédia (fi) não fecha com as duas tabelas publicadas, que concordam: a classificação fica com os números publicados

### 1948

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga; RSSSF, finhist.html): VPS 3-0 TPS

### 1949

- sem ocorrências

### 1950

- sem ocorrências

### 1951

- tabela da Wikipédia x jogos — TPK tabela [18, 8, 7, 3, 40, 25, 23] jogos [18, 8, 7, 3, 41, 25, 23]
- tabela da Wikipédia x jogos — KuPS tabela [18, 8, 2, 8, 38, 35, 18] jogos [18, 8, 2, 8, 38, 36, 18]
- tabela da RSSSF x jogos — TPK tabela [18, 8, 7, 3, 40, 25, 23] jogos [18, 8, 7, 3, 41, 25, 23]
- tabela da RSSSF x jogos — KuPS tabela [18, 8, 2, 8, 38, 35, 18] jogos [18, 8, 2, 8, 38, 36, 18]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1952

- sem ocorrências

### 1953

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga; RSSSF, finhist.html): Vasa IFK 3-1 Jäntevä Kotka
- tabela da Wikipédia x jogos — HJK tabela [18, 7, 3, 8, 28, 22, 17] jogos [18, 6, 5, 7, 28, 22, 17]
- tabela da RSSSF x jogos — HJK tabela [18, 7, 3, 8, 28, 22, 17] jogos [18, 6, 5, 7, 28, 22, 17]
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)

### 1954

- sem ocorrências

### 1955

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga; RSSSF, finhist.html): HJK 1-0 TuTo
- rebaixados (KoRe, TuTo) diferentes da marca da Wikipédia (KoRe)

### 1956

- VPS x Haka: fica 0-1; a matriz da Wikipédia dá 1-0 (invertido), que não fecha com as tabelas

### 1957

- sem ocorrências

### 1958

- 2 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga; RSSSF, finhist.html): KuPS 1-0 HPS; Haka 4-1 Ilves-Kissat
- tabela da Wikipédia x jogos — TPS tabela [18, 9, 2, 7, 47, 34, 20] jogos [18, 9, 2, 7, 47, 35, 20]
- tabela da Wikipédia x jogos — VPS tabela [18, 3, 4, 11, 24, 48, 10] jogos [18, 3, 4, 11, 25, 48, 10]
- tabela da RSSSF x jogos — TPS tabela [18, 9, 2, 7, 47, 34, 20] jogos [18, 9, 2, 7, 47, 35, 20]
- tabela da RSSSF x jogos — VPS tabela [18, 3, 4, 11, 24, 48, 10] jogos [18, 3, 4, 11, 25, 48, 10]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- rebaixados (KTP, Ilves-Kissat, VPS) diferentes da marca da Wikipédia (KTP, VPS)

### 1959

- PPJ x GBK Kokkola: fica 5-1; a matriz da Wikipédia dá 1-5 (invertido), que não fecha com as tabelas

### 1960

- sem ocorrências

### 1961

- sem ocorrências

### 1962

- KuPS x Kiffen: fica 1-3; a matriz da Wikipédia dá 3-1 (invertido), que não fecha com as tabelas

### 1963

- tabela da Wikipédia x jogos — Kiffen tabela [22, 8, 4, 10, 26, 40, 20] jogos [22, 8, 4, 10, 26, 37, 20]
- tabela da Wikipédia x jogos — Vasa IFK tabela [22, 4, 3, 15, 27, 62, 11] jogos [22, 4, 3, 15, 24, 62, 11]
- tabela da RSSSF x jogos — Kiffen tabela [22, 8, 4, 10, 26, 40, 20] jogos [22, 8, 4, 10, 26, 37, 20]
- tabela da RSSSF x jogos — Vasa IFK tabela [22, 4, 3, 15, 27, 62, 11] jogos [22, 4, 3, 15, 24, 62, 11]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1964

- sem ocorrências

### 1965

- sem ocorrências

### 1966

- sem ocorrências

### 1967

- sem ocorrências

### 1968

- artilheiro: as fontes divergem e nenhuma versão tem duas fontes (fica sem artilheiro): Tommy Lindholm 22 (RSSSF (tablesf/fintops.html)); Tommy Lindholm 23 (Wikipédia (Mestaruussarja, Top scorers))

### 1969

- sem ocorrências

### 1970

- sem ocorrências

### 1971

- tabela da Wikipédia x jogos — HJK tabela [26, 10, 11, 5, 46, 32, 31] jogos [26, 10, 11, 5, 45, 31, 31]
- tabela da Wikipédia x jogos — Kuusysi tabela [26, 10, 9, 7, 40, 29, 29] jogos [26, 10, 9, 7, 39, 28, 29]
- tabela da RSSSF x jogos — HJK tabela [26, 10, 11, 5, 46, 32, 31] jogos [26, 10, 11, 5, 45, 31, 31]
- tabela da RSSSF x jogos — Kuusysi tabela [26, 10, 9, 7, 40, 29, 29] jogos [26, 10, 9, 7, 39, 28, 29]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- rebaixados (MiPK, OTP, TPV, Ilves-Kissat) diferentes da marca da Wikipédia (MiPK, OTP, Ilves-Kissat)

### 1972

- sem ocorrências

### 1973

- tabela da Wikipédia x jogos — KuPS tabela [22, 10, 6, 6, 34, 22, 26] jogos [22, 9, 6, 7, 34, 24, 24]
- tabela da Wikipédia x jogos — MP tabela [22, 6, 7, 9, 23, 24, 19] jogos [22, 7, 7, 8, 25, 24, 21]
- tabela da RSSSF x jogos — KuPS tabela [22, 10, 6, 6, 34, 22, 26] jogos [22, 9, 6, 7, 34, 24, 24]
- tabela da RSSSF x jogos — MP tabela [22, 6, 7, 9, 23, 24, 19] jogos [22, 7, 7, 8, 25, 24, 21]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 3 posições (ex.: ['KuPS', 'OTP'])

### 1974

- sem ocorrências

### 1975

- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga; RSSSF, finhist.html): Haka 1-0 OTP
- rebaixados (MyPa, OTP) diferentes da marca da Wikipédia (MyPa)

### 1976

- sem ocorrências

### 1977

- sem ocorrências

### 1978

- sem ocorrências

### 1979

- sem ocorrências

### 1980

- sem ocorrências

### 1981

- sem ocorrências

### 1982

- sem ocorrências

### 1983

- sem ocorrências

### 1984

- mata-mata do título (RSSSF, finhist.html): 8 jogos; campeão Kuusysi, vice TPS, 3º Ilves
- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga; RSSSF, finhist.html): Koparit 2-1 KPV
- play-off do título: Kuusysi campeão e TPS vice (a liga: Haka em 1º); a classificação traz os dois em 1º e 2º, depois a ordem da liga

### 1985

- mata-mata do título (RSSSF, finhist.html): 8 jogos; campeão HJK, vice Ilves, 3º KePS
- 2 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga; RSSSF, finhist.html): Ilves 3-3 Kuusysi; OTP 3-1 Koparit
- a ordem oficial entre OTP e Koparit (empatados) é a do desempate depois da tabela; o critério calculado (saldo) os inverte
- play-off do título: HJK campeão e Ilves vice (a liga: TPS em 1º); a classificação traz os dois em 1º e 2º, depois a ordem da liga

### 1986

- sem ocorrências

### 1987

- tabela da Wikipédia x jogos — Reipas Lahti tabela [22, 4, 6, 12, 20, 43, 14] jogos [22, 3, 7, 12, 20, 44, 13]
- tabela da Wikipédia x jogos — KePS tabela [22, 5, 3, 14, 19, 33, 13] jogos [22, 5, 4, 13, 20, 33, 14]
- tabela da RSSSF x jogos — Reipas Lahti tabela [22, 4, 6, 12, 20, 43, 14] jogos [22, 3, 7, 12, 20, 44, 13]
- tabela da RSSSF x jogos — KePS tabela [22, 5, 3, 14, 19, 33, 13] jogos [22, 5, 4, 13, 20, 33, 14]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Reipas Lahti', 'KePS'])

### 1988

- sem ocorrências

### 1989

- tabela da Wikipédia x jogos — TPS tabela [22, 12, 8, 2, 37, 17, 32] jogos [22, 13, 7, 2, 39, 17, 33]
- tabela da Wikipédia x jogos — KePS tabela [22, 1, 9, 12, 20, 53, 11] jogos [22, 1, 8, 13, 20, 55, 10]
- tabela da RSSSF x jogos — TPS tabela [22, 12, 8, 2, 37, 17, 32] jogos [22, 13, 7, 2, 39, 17, 33]
- tabela da RSSSF x jogos — KePS tabela [22, 1, 9, 12, 20, 53, 11] jogos [22, 1, 8, 13, 20, 55, 10]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['Kuusysi', 'TPS'])
- tabela da Wikipédia x jogos — TPS tabela [27, 15, 9, 3, 46, 21, 39] jogos [27, 16, 8, 3, 48, 21, 40]
- tabela da RSSSF x jogos — TPS tabela [27, 15, 9, 3, 46, 21, 39] jogos [27, 16, 8, 3, 48, 21, 40]
- tabela da Wikipédia x jogos — KePS tabela [27, 2, 10, 15, 27, 66, 14] jogos [27, 2, 9, 16, 27, 68, 13]
- tabela da RSSSF x jogos — KePS tabela [27, 2, 10, 15, 27, 66, 14] jogos [27, 2, 9, 16, 27, 68, 13]
- rebaixados (Jaro, KePS) diferentes da marca da Wikipédia (Jaro)

### 1990

- mata-mata do título (RSSSF, finhist.html): 17 jogos; campeão HJK, vice Kuusysi, 3º MP
- 1 jogo(s) de desempate depois da tabela (fase "Desempate", fora dos números da liga; RSSSF, finhist.html): OTP 2-1 KPV
- play-off do título: HJK campeão e Kuusysi vice (a liga: Kuusysi em 1º); a classificação traz os dois em 1º e 2º, depois a ordem da liga
- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Marek Czakon 16
- artilheiro: Marek Czakon 16 (RSSSF (tablesf/fintops.html), Wikipédia (Veikkausliiga, Top scorers), Wikipédia (fi) (Veikkausliiga, Maalikuninkaat)), com fontes de dois sites ou mais; ficam de fora: Kimmo Tarkkio 16 (RSSSF (tablesf/fintops.html)), uma fonte só (ou um site só)

### 1991

- OTP não está na temporada seguinte, mas não caiu: ficou na 1ª divisão pela barragem e se fundiu com o OLS no FC Oulu antes de 1992 (RSSSF, finhist.html: "OTP Oulu stayed in Premier Division" e "# merger of OTP Oulu and OLS Oulu")

### 1992

- sem ocorrências

### 1993

- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Antti Sumiala 16

### 1994

- tabela da Wikipédia x jogos — TPS tabela [26, 9, 7, 10, 38, 34, 34] jogos [26, 10, 6, 10, 38, 33, 36]
- tabela da Wikipédia x jogos — Ilves tabela [26, 7, 7, 12, 35, 45, 28] jogos [26, 7, 6, 13, 34, 45, 27]
- tabela da RSSSF x jogos — TPS tabela [26, 9, 7, 10, 38, 34, 34] jogos [26, 10, 6, 10, 38, 33, 36]
- tabela da RSSSF x jogos — Ilves tabela [26, 7, 7, 12, 35, 45, 28] jogos [26, 7, 6, 13, 34, 45, 27]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)

### 1995

- sem ocorrências

### 1996

- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Luiz António 13

### 1997

- sem ocorrências

### 1998

- D-228: 110 jogos com só o intervalo de dias na RSSSF ficam sem data, com "data entre ... (a página dá só o intervalo)" (0 com a data de outra fonte)
- RSSSF rodada a rodada: 135 de 135 jogos da matriz com a rodada (25 com a data)
- PK-35 não está na temporada seguinte, mas não caiu: o PK-35 virou o Jokerit antes de 1999 (RSSSF, fin99.html: "PK-35 Helsinki changed name to Jokerit Helsinki before this season"; finhist.html: "a new club founded on the divisional place of PK-35 Helsinki"); a Wikipédia tem artigos separados para os dois

### 1999

- RSSSF rodada a rodada: 160 de 172 jogos da matriz com a rodada (160 com a data)
- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Valeriy Popovich 20

### 2000

- sem ocorrências

### 2001

- Atlantis não está na temporada seguinte, mas não caiu: o Atlantis virou o AC Allianssi antes de 2002 (RSSSF, fin02.html: "Atlantis were renamed Allianssi"; finhist.html: "a new club founded on the divisional place of Atlantis Helsinki"); a Wikipédia tem artigos separados para os dois
- rebaixados (RoPS) diferentes da marca da Wikipédia (Jokerit, RoPS)

### 2002

- RSSSF rodada a rodada: 160 de 160 jogos da matriz com a rodada (160 com a data)
- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Petteri Kaijasilta 13

### 2003

- 60 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Allianssi x Tampere United, ogol 2003-05-18, RSSSF 2003-05-19)
- Jokerit não está na temporada seguinte, mas não caiu: desistiu da 1ª divisão antes de 2004, e a vaga ficou com o KooTeePee (RSSSF, finhist.html: "Jokerit Helsinki withdrew; their divisional place was inherited by KooTeePee Kotka")
- rebaixados (KuPS) diferentes da marca da Wikipédia (KooTeePee, KuPS)

### 2004

- 177 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Allianssi x Inter Turku (2004-05-06, 20:00 no ogol); Haka x Jaro (2004-05-07, 20:00 no ogol); FC Hämeenlinna x RoPS (2004-05-07, 20:00 no ogol); Jazz x Tampere United (2004-05-07, 20:00 no ogol); KooTeePee x MyPa (2004-05-07, 20:00 no ogol); e mais 172
- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Tampere United x TP-47, ogol 2004-08-12, RSSSF 2004-08-11)

### 2005

- 16 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: FC Lahti x Jaro (2005-05-25, 20:00 no ogol); KooTeePee x Inter Turku (2005-07-27, 20:00 no ogol); HJK x RoPS (2005-07-30, 20:00 no ogol); Jaro x IFK Mariehamn (2005-07-31, 20:00 no ogol); FC Lahti x Haka (2005-07-31, 20:00 no ogol); e mais 11
- placar diferente na matriz da Wikipédia — Tampere United x IFK Mariehamn: ogol 2-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Tampere United x Inter Turku: ogol 1-0; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — Tampere United x Jaro: ogol 3-0; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Tampere United x KooTeePee: ogol 2-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Tampere United x KuPS: ogol 0-0; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — Tampere United x FC Lahti: ogol 3-1; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — TPS x IFK Mariehamn: ogol 4-1; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — TPS x Inter Turku: ogol 1-3; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — TPS x Jaro: ogol 2-0; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — TPS x KuPS: ogol 3-1; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — TPS x FC Lahti: ogol 0-1; Wikipédia 4-1
- placar diferente na matriz da Wikipédia — TP-47 x IFK Mariehamn: ogol 0-2; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — TP-47 x Inter Turku: ogol 1-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — TP-47 x Jaro: ogol 0-0; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — TP-47 x KooTeePee: ogol 0-2; Wikipédia 3-1
- ... e mais 2 pares com placar diferente na matriz da Wikipédia
- RSSSF — IFK Mariehamn x Inter Turku: ogol 0-1, RSSSF 0-2
- tabela da RSSSF x jogos — Inter Turku tabela [26, 12, 8, 6, 38, 20, 44] jogos [26, 12, 8, 6, 37, 20, 44] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — IFK Mariehamn tabela [26, 6, 5, 15, 27, 43, 23] jogos [26, 6, 5, 15, 27, 42, 23] (a tabela da Wikipédia fecha com os jogos)
- Allianssi não está na temporada seguinte, mas não caiu: não recebeu a licença para 2006 e desistiu (RSSSF, finhist.html: "Allianssi Vantaa did not get a licence to the Premier Division and withdrew")
- rebaixados (RoPS, TP-47) diferentes da marca da Wikipédia (TP-47)

### 2006

- sem ocorrências

### 2007

- 2 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Honka x VPS (2007-08-29, 19:00 no ogol); FC Lahti x KooTeePee (2007-08-29, 19:00 no ogol)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: HJK x Honka, ogol 2007-09-03, RSSSF 2007-10-31)
- placar diferente na matriz da Wikipédia — Haka x Tampere United: ogol 1-1; Wikipédia 1-2

### 2008

- sem ocorrências

### 2009

- sem ocorrências

### 2010

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: FC Lahti x JJK Jyväskylä, ogol 2010-06-01, RSSSF 2010-01-01)
- Tampere United não está na temporada seguinte, mas não caiu: banido de todas as competições nacionais em 2011 por causa da ligação com uma empresa de apostas ilegais (RSSSF, finhist.html: "TamU Tampere were banned from all domestic competitions")
- AC Oulu não está na temporada seguinte, mas não caiu: não recebeu a licença para 2011 e jogou a 2ª divisão (RSSSF, finhist.html: "AC Oulu did not get a licence to the Premier Division and played in Division One instead")

### 2011

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: IFK Mariehamn x Honka, ogol 2011-06-19, RSSSF 2011-04-15)

### 2012

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Honka x KuPS, ogol 2012-05-24, RSSSF 2012-08-30)

### 2013

- RoPS x FC Lahti (2013-04-21): DA no ogol; fica 3-0 pela matriz da Wikipédia
- 8 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KuPS x RoPS, ogol 2013-05-18, RSSSF 2013-05-17)
- hora pela ordem da PE-57 (duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o football-data, depois o ogol), diferente da do ogol em 4 jogos: RoPS x FC Lahti (2013-04-21): 15:00, do football-data; o ogol dá 18:30; IFK Mariehamn x HJK (2013-06-27): 18:45, do football-data; o ogol dá 18:30; RoPS x Jaro (2013-08-03): 16:00, do football-data (o ogol não tem a hora); IFK Mariehamn x MyPa (2013-09-16): 18:30, do football-data; o ogol dá 19:00

### 2014

- IFK Mariehamn x VPS (2014-04-13): DA no ogol; fica 0-3 pela matriz da Wikipédia
- HJK x RoPS (2014-10-26): fica 3-0 pela matriz da Wikipédia (igual ao football-data); o ogol dá 0-3, que fecha pior com as tabelas
- RSSSF — HJK x RoPS: ogol 3-0, RSSSF 0-3
- MyPa não está na temporada seguinte, mas não caiu: 8º, fora da zona de queda (a RSSSF, fin2014.html, risca a linha depois do 11º): ficou sem a licença para 2015 por problemas financeiros (RSSSF: "MyPa-47 and Honka were refused licenses for 2015 for financial reasons")
- Honka não está na temporada seguinte, mas não caiu: 11º, fora da zona de queda (a RSSSF, fin2014.html, risca a linha depois do 11º): ficou sem a licença para 2015 por problemas financeiros (RSSSF: "MyPa-47 and Honka were refused licenses for 2015 for financial reasons")
- rebaixados (TPS) diferentes da marca da Wikipédia (Honka, MyPa, TPS)
- hora pela ordem da PE-57 (duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o football-data, depois o ogol), diferente da do ogol em 2 jogos: SJK x TPS (2014-09-21): 16:00, do football-data; o ogol dá 18:30; HJK x RoPS (2014-10-26): 14:00, do football-data; o ogol dá 15:00

### 2015

- tabela da Wikipédia x jogos — Inter Turku tabela [33, 13, 10, 10, 45, 34, 49] jogos [33, 13, 10, 10, 45, 35, 49] (a tabela da RSSSF fecha com os jogos)
- hora pela ordem da PE-57 (duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o football-data, depois o ogol), diferente da do ogol em 6 jogos: SJK x FC Lahti (2015-09-13): 17:30, do football-data; o ogol dá 18:30; FC Lahti x RoPS (2015-10-25): 13:00, do football-data; o ogol dá 14:00; HIFK x Inter Turku (2015-10-25): 13:00, do football-data; o ogol dá 14:00; IFK Mariehamn x VPS (2015-10-25): 13:00, do football-data; o ogol dá 14:00; KTP x Ilves (2015-10-25): 13:00, do football-data; o ogol dá 14:00; KuPS x HJK (2015-10-25): 13:00, do football-data; o ogol dá 14:00

### 2016

- jogos da página da RSSSF fora da conferência: só 1 de 9 batem com o ogol (a página mistura outras competições ou a leitura falhou)
- KePS x SJK (2016-04-09): fica 3-0 pela matriz da Wikipédia (igual ao football-data); o ogol dá 2-0, que fecha pior com as tabelas
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: VPS x SJK, ogol 2016-09-21, RSSSF 2016-04-21)
- nota da tabela sem tradução: 'PK-35 Vantaa were deducted 6 points for overdue debts.'
- artilheiro: Roope Riski 17 (RSSSF (tablesf/fintops.html), Wikipédia (2016 Veikkausliiga) ficha, Wikipédia (Veikkausliiga, Top scorers), Wikipédia (fi) (Veikkausliiga, Maalikuninkaat), ogol (estatísticas da edição), transfermarkt (torschuetzenliste)), com fontes de dois sites ou mais; ficam de fora: Alfredo Morelos 17 (ogol (estatísticas da edição)), uma fonte só (ou um site só)

### 2017

- placar diferente na matriz da Wikipédia — FC Lahti x Inter Turku: ogol 1-0; Wikipédia 1-0, 1-0
- placar diferente na matriz da Wikipédia — FC Lahti x IFK Mariehamn: ogol 0-1, 6-2; Wikipédia 6-2

### 2018

- hora pela ordem da PE-57 (duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o football-data, depois o ogol), diferente da do ogol em 2 jogos: Inter Turku x Honka (2018-10-21): 14:30, do football-data; o ogol dá 14:35; KePS x IFK Mariehamn (2018-10-21): 14:30, do football-data; o ogol dá 14:35

### 2019

- a fase regular e os grupos finais (o do título e o de rebaixamento) pelas tabelas da RSSSF (finhist.html): a Wikipédia só tem a tabela final, com os 27 jogos de cada clube (a ordem dela é a mesma: o grupo do título e depois o de rebaixamento)
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): HJK 2-2 FC Lahti (2019-10-23, fase "QF")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): IFK Mariehamn 0-0 HIFK (2019-10-23, fase "QF")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): HJK 1-2 IFK Mariehamn (2019-10-27, fase "SF")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): IFK Mariehamn 1-2 Honka (2019-10-30, fase "F")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): Honka 1-0 IFK Mariehamn (2019-11-03, fase "F")
- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: RoPS x VPS, ogol 2019-08-11, RSSSF 2019-09-28)
- football-data — HJK x FC Lahti (2019-10-23): ogol 4-0, football-data 2-2
- football-data — IFK Mariehamn x HIFK (2019-10-23): ogol 1-3, football-data 0-0
- football-data — HJK x IFK Mariehamn (2019-10-27): ogol 2-1, 3-0, football-data 1-1
- football-data — IFK Mariehamn x Honka (2019-10-30): ogol 2-2, football-data 1-2
- football-data — Honka x IFK Mariehamn (2019-11-03): ogol 1-3, 3-0, football-data 1-0
- hora pela ordem da PE-57 (duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o football-data, depois o ogol), diferente da do ogol em 2 jogos: RoPS x HIFK (2019-05-03): 18:30, do football-data; o ogol dá 18:35; Inter Turku x RoPS (2019-05-07): 18:30, do football-data; o ogol dá 18:35
- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Filip Valencic 15

### 2020

- hora pela ordem da PE-57 (duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o football-data, depois o ogol), diferente da do ogol em 3 jogos: IFK Mariehamn x Inter Turku (2020-08-05): 18:30, do football-data; o ogol dá 17:30; FC Lahti x Ilves (2020-08-09): 18:30, do football-data; o ogol dá 17:30; HIFK x TPS (2020-08-10): 18:30, do football-data; o ogol dá 17:30
- artilheiro: Roope Riski 16 (RSSSF (tablesf/fintops.html), Wikipédia (Veikkausliiga, Top scorers), Wikipédia (fi) (Veikkausliiga, Maalikuninkaat), ogol (estatísticas da edição), transfermarkt (torschuetzenliste)), com fontes de dois sites ou mais; ficam de fora: Albion Ademi 12 (Wikipédia (2020 Veikkausliiga) ficha), uma fonte só (ou um site só); Roope Riski 12 (Wikipédia (2020 Veikkausliiga) ficha), uma fonte só (ou um site só)

### 2021

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: HJK x Inter Turku, ogol 2021-10-24, RSSSF 2021-10-23)
- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Benjamin Källman 10
- artilheiro: Benjamin Kallman 14 (RSSSF (tablesf/fintops.html), Wikipédia (2021 Veikkausliiga) ficha, Wikipédia (Veikkausliiga, Top scorers), Wikipédia (fi) (Veikkausliiga, Maalikuninkaat), ogol (estatísticas da edição)); Ariel Ngueukam 14 (RSSSF (tablesf/fintops.html), Wikipédia (2021 Veikkausliiga) ficha, Wikipédia (Veikkausliiga, Top scorers), ogol (estatísticas da edição)), com fontes de dois sites ou mais; ficam de fora: Tuco 14 (Wikipédia (fi) (Veikkausliiga, Maalikuninkaat)), uma fonte só (ou um site só)

### 2022

- AC Oulu x Inter Turku: placar corrigido para 0-3 (o jogo foi dado 0-3 ao Inter Turku (RSSSF, fin2022.html, 19ª rodada: "awarded 0-3; originally 1-0; Oulu did not field sufficiently many 'Finnish raised' players"), como contam as tabelas da Wikipédia e da RSSSF; o ogol e o football-data dão o 1-0 de campo)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — AC Oulu x Inter Turku: ogol 0-3; Wikipédia 1-0
- football-data — AC Oulu x Inter Turku (2022-08-21): ogol 0-3, football-data 1-0
- football-data — SJK x AC Oulu (2022-10-19): ogol 3-2, football-data 0-1
- football-data — Inter Turku x VPS (2022-10-19): ogol 1-1, football-data 1-5
- football-data — AC Oulu x VPS (2022-10-22): ogol 0-6, football-data 0-0
- football-data — VPS x Haka (2022-10-26): ogol 3-3, football-data 0-3
- football-data — Haka x VPS (2022-10-30): ogol 0-2, football-data 1-2
- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Lee Erwin 14
- artilheiro: Lee Erwin 20 (RSSSF (tablesf/fintops.html), Wikipédia (Veikkausliiga, Top scorers), Wikipédia (fi) (Veikkausliiga, Maalikuninkaat)), com fontes de dois sites ou mais; ficam de fora: Lee Erwin 17 (ogol (estatísticas da edição)), uma fonte só (ou um site só)

### 2023

- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): Honka 0-0 Inter Turku (2023-10-25, fase "")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): SJK 2-2 AC Oulu (2023-10-25, fase "")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): Honka 5-0 AC Oulu (2023-10-28, fase "")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): Honka 0-1 VPS (2023-11-01, fase "")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): VPS 1-0 Honka (2023-11-05, fase "")
- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: AC Oulu x IFK Mariehamn, ogol 2023-09-16, RSSSF 2023-06-03)
- football-data — Honka x Inter Turku (2023-10-25): ogol 1-0, 3-0, football-data 0-0
- football-data — SJK x AC Oulu (2023-10-25): ogol 1-4, football-data 2-2
- football-data — Honka x AC Oulu (2023-10-28): ogol 4-1, football-data 5-0
- football-data — Honka x VPS (2023-11-01): ogol 1-0, 0-3, football-data 0-1
- football-data — VPS x Honka (2023-11-05): ogol 0-0, football-data 1-0
- Honka não está na temporada seguinte, mas não caiu: 5º, no grupo do título: ficou sem a licença da 1ª divisão para 2024 e foi para a 4ª divisão (RSSSF, fin2023.html: "Honka were denied a first level license for the 2024 season ... they therefore were relegated to the fourth level"; Wikipédia, 2024 Veikkausliiga: "Honka were demoted due to bankruptcy"); a vaga ficou com o Gnistan
- rebaixados (KTP) diferentes da marca da Wikipédia (Honka, KTP)
- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Bojan Radulović 15

### 2024

- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): VPS 0-1 IF Gnistan (2024-10-23, fase "")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): Haka 2-1 Inter Turku (2024-10-23, fase "")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): Haka 3-3 IF Gnistan (2024-10-26, fase "")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): Haka 1-2 SJK (2024-10-30, fase "")
- jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): SJK 2-2 Haka (2024-11-02, fase "")
- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: IF Gnistan x IFK Mariehamn, ogol 2024-09-15, RSSSF 2024-08-21)
- football-data — Haka x Inter Turku (2024-10-23): ogol 0-0, football-data 1-1
- football-data — VPS x IF Gnistan (2024-10-23): ogol 3-2, football-data 0-1
- football-data — Haka x IF Gnistan (2024-10-26): ogol 1-2, football-data 2-2
- football-data — Haka x SJK (2024-10-30): ogol 2-0, 0-3, football-data 1-2
- football-data — SJK x Haka (2024-11-02): ogol 2-1, football-data 2-2
- hora pela ordem da PE-57 (duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o football-data, depois o ogol), diferente da do ogol em 1 jogo: KuPS x VPS (2024-05-10): 18:00, do football-data; o ogol dá 18:15
- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Santeri Haarala 10, Ashley Coffey 10, Mads Borchers 10
- artilheiro: Ashley Coffey 12 (RSSSF (tablesf/fintops.html), Wikipédia (2024 Veikkausliiga) ficha, Wikipédia (Veikkausliiga, Top scorers), Wikipédia (fi) (Veikkausliiga, Maalikuninkaat), ogol (estatísticas da edição)); Jaime Moreno 12 (RSSSF (tablesf/fintops.html), Wikipédia (2024 Veikkausliiga) ficha, Wikipédia (Veikkausliiga, Top scorers), Wikipédia (fi) (Veikkausliiga, Maalikuninkaat), ogol (estatísticas da edição)), com fontes de dois sites ou mais; ficam de fora: Joakim Latonen 12 (ogol (estatísticas da edição)), uma fonte só (ou um site só)

### 2025

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Haka x IF Gnistan, ogol 2025-04-05, RSSSF 2025-06-11)
- placar diferente na matriz da Wikipédia — Haka x Inter Turku: ogol 0-1; Wikipédia 0-2
- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Kasper Paananen 13

### 2026

- artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): Adeleke Akinyemi 13
- artilheiro: Mads Borchers 22 (Wikipédia (fi) (Veikkausliiga, Maalikuninkaat), ogol (estatísticas da edição)), com fontes de dois sites ou mais; ficam de fora: Rasmus Karjalainen 7 (Wikipédia (2026 Veikkausliiga) ficha), uma fonte só (ou um site só)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_fin.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/fin-1/wikipedia/_redirecionamentos.json`); nos artigos em finlandês, o artigo em inglês pelo interlink (`data/coleta/fin-1/wikifi/_interlinks.json`); sem artigo em inglês, o artigo em finlandês ou o link vermelho.
- Juntos, porque o mesmo time aparece ligado a dois artigos na mesma temporada: HIFK (o clube e o "HIFK Fotboll"), Ilves (o clube e o "Ilves (football)") e TPS ("Turun Palloseura" e "TPS Turku"). O link "IKissat Tampere" redireciona para o Ilves, mas o time é o IKissat ("Tampereen-Viipurin Ilves-Kissat"); até 1995 o "FC Lahti" com o nome Kuusysi é o FC Kuusysi.
- Separados (artigos diferentes): Viipurin Reipas e Reipas Lahti; Kuusysi e FC Lahti; IKissat, Ilves e Tampere United; PK-35 e PK-35 Vantaa; PK-35 e Jokerit; Atlantis e Allianssi; KooTeePee e KTP (o código 1906 do ogol é o KooTeePee até 2008 e o KTP desde 2015).
- Nas fontes sem link (ogol, RSSSF, football-data), o código do ogol e os padrões do cadastro (`OGOL`, `NOMES`, `PADROES`); os nomes curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.
- Nome de exibição (PE-T3, decisão do Guilherme, 24/12/2026, como na isl-1): os clubes de nome por extenso aparecem com o nome curto de uso comum, o que o artigo da Wikipédia (em inglês) dá ou, sem ele, o das tabelas da Wikipédia; a chave do cadastro não muda (`EXIBICAO` em `clubes_fin.py`): Helsingin Jalkapalloklubi -> HJK; Turun Palloseura -> TPS; Kuopion Palloseura -> KuPS; Myllykosken Pallo −47 -> MyPa; Vaasan Palloseura -> VPS; Helsingin Palloseura -> HPS; Kotkan Työväen Palloilijat -> KTP; Kokkolan Palloveikot -> KPV; Rovaniemen Palloseura -> RoPS; Seinäjoen Jalkapallokerho -> SJK; Oulun Palloseura -> OPS; Oulun Työväen Palloilijat -> OTP; Mikkelin Pallo-Kissat -> MiPK; Mikkelin Palloilijat -> MP; Kemin Palloseura -> KePS; Kajaanin Palloilijat -> KaPa; Kotkan Reipas -> KoRe; Pallo-Pojat Juniorit -> PPJ; Rosenlewin Urheilijat-38 -> RU-38; Tampereen Kisatoverit -> TKT; Tampereen Pallo-Veikot -> TPV; Tampereen Palloilijat -> TaPa; Tampereen-Viipurin Ilves-Kissat -> Ilves-Kissat; Turun Pallokerho -> TPK; Turun Toverit -> TuTo; Turun Urheiluliitto -> TuUL; Turun Weikot -> TuWe; Vaasan Pallo-Veikot -> VPV; Ylä-Vuoksen Palloseura -> YVPS; Yhdistyneitten Villatehtaitten Palloilijat -> YVP; Aalto University Sports Club -> PUS; Unitas Sports Club -> Unitas.

## O que não deu para coletar

- **Datas de 1930 a 1990 e de 1993 a 1997:** a matriz não tem as datas e a RSSSF só tem as tabelas (fora os desempates e o mata-mata de 1984, 1985 e 1990, sem data); 1911, 1915 e a copa de 1945 também sem data.
- **Mando no mata-mata da era de copa:** o artigo em finlandês nem sempre diz quem jogou em casa (a ordem é a dele).
- **Autores dos gols:** só as rodadas da RSSSF de 1999 a 2001 e de 2004 a 2006 (2002 e 2003 sem os autores) e as fichas das finais na Wikipédia em finlandês; sem cartões (a ESPN não tem os jogos).
- **Artilheiros:** fora da liga não há artilheiro (a era de copa, 1940, 1942 e a fase final SPL x TUL de 1945 a 1947: a RSSSF só dá o artilheiro da liga interna da SPL, a 1ª fase, que não é o da temporada inteira). Sem artilheiro, porque as fontes divergem e nenhuma versão tem duas fontes: 1968 (ver as ocorrências).
