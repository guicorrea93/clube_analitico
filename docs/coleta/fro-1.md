# Campeonato Faroês — coleta de dados

Gerado por `python coleta/fro-1/importar.py`. Pacote em `data/coleta/fro-1/pacote/`.

**Edições:** 84, de 1942 a 2026: os títulos da lista da RSSSF (farchamp.html), um por ano (1944 não foi disputado, por falta de bolas na ocupação britânica). A 1ª divisão é a Meistaradeildin até 1975, a 1. deild de 1976 a 2004, os nomes de patrocínio de 2005 a 2025 (Formuladeildin, Vodafonedeildin, Effodeildin e Betrideildin) e de novo a Meistaradeildin em 2026. De 1942 a 1946, o torneio inteiro: as fases regionais (Eystan, Sunnan, Vestan e Miðjan), a inter-regional e a nacional. Ficam de fora as barragens entre o 9º da 1ª e o 2º da 2ª divisão (1995 a 2005) e 2027.

**Total:** 5703 jogos (5093 com data, 5276 com rodada), 19248 gols (10002 com autor), 32 clubes. Sem a ESPN e sem o football-data (não têm a liga): sem cartões.

**Fontes:**
- ogol (zerozero: "liga-ilhas-faroe"): base dos jogos desde 2005, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de antes vêm vazias ou com poucos jogos); calendários em `data/cache/ogol-fro-1/`. O ogol troca a página da competição por outra: a lista de edições só vale com o canonical dela (`baixar.py`);
- Wikipédia (en): a matriz de resultados (base dos jogos de 1947 a 2004; depois, conferência jogo a jogo), as tabelas (ordem oficial, notas) e os confrontos de 1942 a 1946 ({{TwoLegResult}}, {{OneLegResult}}: o vencedor dos W.O. e a conferência);
- RSSSF: a farhist.html (os jogos do torneio de 1942 a 1946, as tabelas dos grupos sem os jogos e as tabelas finais até 1999), a página de cada temporada desde 1947 (tablesf/far47.html a far2026.html: as tabelas desde 2000, os jogos rodada a rodada com a data e, nas páginas revisadas por Denis Polsinelli, os autores dos gols; nos anos sem o ogol, a rodada, a data, os W.O. e o 3º placar dos jogos da matriz; nos do ogol, voto na conferência; em 1993, 2011 e 2012, só a matriz), a lista de campeões (farchamp.html) e a de artilheiros (fartops.html, desde 1980).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. W.O. ("awd" na RSSSF, a célula vazia ou com a nota de "forfeit" na matriz): 3-0 sem os gols nas tabelas quando elas não os contam, com o vencedor da RSSSF; o resultado dado pelo tribunal no lugar do de campo (2017 e 2022) com os gols que as tabelas contam. Os jogos anulados (1953: o VB; 1964: o KÍ) e o abandonado e anulado de 1973 ficam fora, como nas tabelas oficiais. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (até 1975 não havia acesso e rebaixamento; as fusões de 2004, 2007, 2016 e o fim da de 2018 não são queda). Pontos: 2 por vitória até 1994, 3 desde 1995.

**Formatos:** de 1942 a 1946, o torneio (fases regionais em grupo ou ida e volta, inter-regional em 1942, semifinal e final em jogo único, com o jogo extra de 1943); 1947 a 1949, turno único (7, 6 e 6 clubes, com os reservas do HB e do B36 em 1948 e o do HB em 1949); 1950 a 1975, turno e returno com 3 a 6 clubes; 1976 a 1987, 7 e 8 clubes; 1988 a 2004, 10 clubes em turno e returno; desde 2005, 10 clubes em três turnos (27 rodadas).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 76 tabelas, confronto direto em 3, número de vitórias em 0, média de gols em 1; em 1952 o KÍ foi campeão pela média de gols).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1942 | 9 | 14 | 60 | 0 | 0 / 0 | KÍ Klaksvík | — |
| 1943 | 12 | 14 | 55 | 0 | 0 / 0 | TB Tvøroyri | — |
| 1945 | 8 | 5 | 19 | 0 | 0 / 0 | KÍ Klaksvík | — |
| 1946 | 8 | 6 | 19 | 0 | 0 / 0 | B36 Tórshavn | — |
| 1947 | 7 | 21 | 69 | 0 | 2 / 0 | SÍ Sørvágur | — |
| 1948 | 6 | 15 | 82 | 0 | 2 / 0 | B36 Tórshavn | — |
| 1949 | 6 | 15 | 82 | 0 | 2 / 0 | TB Tvøroyri | — |
| 1950 | 5 | 20 | 90 | 0 | 1 / 1 | B36 Tórshavn | — |
| 1951 | 4 | 12 | 32 | 0 | 2 / 0 | TB Tvøroyri | — |
| 1952 | 5 | 20 | 65 | 0 | 2 / 0 | KÍ Klaksvík | — |
| 1953 | 4 | 12 | 38 | 0 | 2 / 0 | KÍ Klaksvík | — |
| 1954 | 4 | 12 | 39 | 0 | 2 / 0 | KÍ Klaksvík | — |
| 1955 | 4 | 12 | 46 | 0 | 2 / 0 | HB Tórshavn | — |
| 1956 | 5 | 20 | 86 | 0 | 2 / 0 | KÍ Klaksvík | — |
| 1957 | 5 | 20 | 75 | 0 | 2 / 0 | KÍ Klaksvík | — |
| 1958 | 5 | 20 | 103 | 0 | 2 / 0 | KÍ Klaksvík | — |
| 1959 | 5 | 20 | 90 | 0 | 2 / 0 | B36 Tórshavn | — |
| 1960 | 4 | 12 | 42 | 0 | 2 / 0 | HB Tórshavn | — |
| 1961 | 4 | 12 | 44 | 0 | 2 / 0 | KÍ Klaksvík | — |
| 1962 | 4 | 12 | 34 | 18 | 2 / 0 | B36 Tórshavn | — |
| 1963 | 4 | 12 | 48 | 36 | 2 / 0 | HB Tórshavn | — |
| 1964 | 3 | 6 | 29 | 20 | 2 / 0 | HB Tórshavn | — |
| 1965 | 4 | 12 | 50 | 31 | 2 / 0 | HB Tórshavn | — |
| 1966 | 5 | 20 | 104 | 62 | 2 / 0 | KÍ Klaksvík | — |
| 1967 | 5 | 20 | 121 | 79 | 2 / 0 | KÍ Klaksvík | — |
| 1968 | 5 | 20 | 111 | 84 | 2 / 0 | KÍ Klaksvík | — |
| 1969 | 5 | 20 | 89 | 78 | 2 / 0 | KÍ Klaksvík | — |
| 1970 | 5 | 20 | 84 | 44 | 1 / 1 | KÍ Klaksvík | — |
| 1971 | 6 | 30 | 183 | 130 | 1 / 1 | HB Tórshavn | — |
| 1972 | 6 | 30 | 133 | 120 | 2 / 0 | KÍ Klaksvík | — |
| 1973 | 6 | 29 | 120 | 104 | 2 / 0 | HB Tórshavn | — |
| 1974 | 6 | 30 | 117 | 113 | 2 / 0 | HB Tórshavn | — |
| 1975 | 6 | 30 | 95 | 95 | 2 / 0 | HB Tórshavn | — |
| 1976 | 7 | 42 | 176 | 176 | 2 / 0 | TB Tvøroyri | — |
| 1977 | 7 | 42 | 135 | 135 | 2 / 0 | TB Tvøroyri | — |
| 1978 | 7 | 42 | 138 | 122 | 2 / 0 | HB Tórshavn | — |
| 1979 | 8 | 56 | 208 | 208 | 2 / 0 | ÍF Fuglafjørður | — |
| 1980 | 8 | 56 | 181 | 172 | 0 / 2 | TB Tvøroyri | — |
| 1981 | 8 | 56 | 159 | 159 | 2 / 0 | HB Tórshavn | — |
| 1982 | 8 | 56 | 146 | 146 | 2 / 0 | HB Tórshavn | — |
| 1983 | 8 | 56 | 177 | 171 | 1 / 1 | GÍ Gøta | — |
| 1984 | 8 | 56 | 177 | 169 | 2 / 0 | B68 Toftir | — |
| 1985 | 8 | 56 | 147 | 136 | 0 / 2 | B68 Toftir | — |
| 1986 | 8 | 56 | 190 | 190 | 1 / 1 | GÍ Gøta | — |
| 1987 | 8 | 56 | 178 | 174 | 2 / 0 | TB Tvøroyri | — |
| 1988 | 10 | 90 | 250 | 241 | 2 / 0 | HB Tórshavn | — |
| 1989 | 10 | 90 | 273 | 273 | 2 / 0 | B71 Sandoy | — |
| 1990 | 10 | 90 | 257 | 250 | 1 / 1 | HB Tórshavn | — |
| 1991 | 10 | 90 | 269 | 0 | 2 / 0 | KÍ Klaksvík | — |
| 1992 | 10 | 90 | 278 | 0 | 2 / 0 | B68 Toftir | — |
| 1993 | 10 | 90 | 272 | 0 | 2 / 0 | GÍ Gøta | — |
| 1994 | 10 | 90 | 311 | 0 | 0 / 2 | GÍ Gøta | — |
| 1995 | 10 | 90 | 299 | 0 | 2 / 0 | GÍ Gøta | — |
| 1996 | 10 | 90 | 309 | 0 | 1 / 1 | GÍ Gøta | — |
| 1997 | 10 | 90 | 349 | 0 | 2 / 0 | B36 Tórshavn | — |
| 1998 | 10 | 90 | 385 | 0 | 2 / 0 | HB Tórshavn | — |
| 1999 | 10 | 90 | 311 | 0 | 1 / 1 | KÍ Klaksvík | — |
| 2000 | 10 | 90 | 361 | 0 | 2 / 0 | VB Vágur | — |
| 2001 | 10 | 90 | 330 | 0 | 2 / 0 | B36 Tórshavn | — |
| 2002 | 10 | 90 | 329 | 0 | 2 / 0 | HB Tórshavn | — |
| 2003 | 10 | 90 | 283 | 0 | 2 / 0 | HB Tórshavn | — |
| 2004 | 10 | 90 | 301 | 301 | 2 / 0 | HB Tórshavn | — |
| 2005 | 10 | 135 | 434 | 423 | 2 / 0 | B36 Tórshavn | — |
| 2006 | 10 | 135 | 432 | 407 | 1 / 1 | HB Tórshavn | — |
| 2007 | 10 | 135 | 429 | 429 | 2 / 0 | NSÍ Runavík | — |
| 2008 | 10 | 135 | 364 | 364 | 2 / 0 | EB/Streymur | — |
| 2009 | 10 | 135 | 450 | 437 | 2 / 0 | HB Tórshavn | — |
| 2010 | 10 | 135 | 438 | 417 | 2 / 0 | HB Tórshavn | — |
| 2011 | 10 | 135 | 478 | 0 | 1 / 1 | B36 Tórshavn | — |
| 2012 | 10 | 135 | 412 | 0 | 1 / 1 | EB/Streymur | — |
| 2013 | 10 | 135 | 463 | 0 | 2 / 0 | HB Tórshavn | — |
| 2014 | 10 | 135 | 415 | 0 | 2 / 0 | B36 Tórshavn | — |
| 2015 | 10 | 135 | 474 | 0 | 2 / 0 | B36 Tórshavn | — |
| 2016 | 10 | 135 | 422 | 0 | 2 / 0 | Víkingur Gøta | — |
| 2017 | 10 | 135 | 430 | 0 | 2 / 0 | Víkingur Gøta | — |
| 2018 | 10 | 135 | 401 | 0 | 1 / 1 | HB Tórshavn | — |
| 2019 | 10 | 135 | 435 | 435 | 2 / 0 | KÍ Klaksvík | — |
| 2020 | 10 | 135 | 466 | 447 | 2 / 0 | HB Tórshavn | — |
| 2021 | 10 | 135 | 490 | 484 | 2 / 0 | KÍ Klaksvík | — |
| 2022 | 10 | 135 | 442 | 425 | 2 / 0 | KÍ Klaksvík | — |
| 2023 | 10 | 135 | 425 | 418 | 2 / 0 | KÍ Klaksvík | — |
| 2024 | 10 | 135 | 445 | 425 | 2 / 0 | Víkingur Gøta | — |
| 2025 | 10 | 135 | 490 | 478 | 2 / 0 | KÍ Klaksvík | — |
| 2026 | 10 | 135 | 380 | 376 | 2 / 0 | NSÍ Runavík | — |

## Conferência e ocorrências, temporada a temporada

### 1942

- folga: TB Tvøroyri (Sunnan · Semifinal)
- folga: TB Tvøroyri (semifinal)
- confrontos da Wikipédia: 12 de 12 jogos da RSSSF com o mesmo placar
- a classificação traz o campeão e o vice pela final e os outros pela fase a que chegaram (depois pontos, saldo e gols, somando os grupos sem jogos pela tabela da RSSSF): KÍ Klaksvík, TB Tvøroyri, SÍF Sandavágur, B36 Tórshavn, HB Tórshavn, Royn Hvalba, SVB Sandvík, MB Miðvágur, EB Eiði

### 1943

- RSSSF: NB: Royn (Hvalba) withdrew
- RSSSF: NB: SÍ (Sórvagur) and SÍF (Sandavagur) withdrew;
- RSSSF: MB (Miðvagur) qualified by default
- VB Vágur 3-0 SÍ Sumba (1943-08-04): a Wikipédia dá o jogo na casa do SÍ Sumba (fica a ordem da RSSSF)
- TB Tvøroyri 2-2 MB Miðvágur (1943-09-19): a Wikipédia dá o jogo na casa do MB Miðvágur (fica a ordem da RSSSF)
- confrontos da Wikipédia: 9 de 11 jogos da RSSSF com o mesmo placar; 2 que a Wikipédia não traz jogo a jogo (TB Tvøroyri 3-1 TGB Trongisvágur, TGB Trongisvágur 1-2 TB Tvøroyri)
- a classificação traz o campeão e o vice pela final e os outros pela fase a que chegaram (depois pontos, saldo e gols, somando os grupos sem jogos pela tabela da RSSSF): TB Tvøroyri, MB Miðvágur, KÍ Klaksvík, B36 Tórshavn, SÍ Sumba, ØB Øravík, HB Tórshavn, VB Vágur, TGB Trongisvágur, FB Fámjin, BF Sandur, EB Eiði
- EB Eiði não está na temporada seguinte, mas não caiu: sem acesso e rebaixamento até 1975: o campeonato era dos clubes inscritos, e quem não voltou no ano seguinte não se inscreveu (RSSSF, farhist.html: o primeiro "Relegated" é o de 1976)

### 1945

- folga: KÍ Klaksvík (semifinal)
- RSSSF: NB: remaining 3 matches not played
- TB Tvøroyri 1-1 VB Vágur (1945-07-01): a Wikipédia dá o jogo na casa do VB Vágur (fica a ordem da RSSSF)
- KÍ Klaksvík 1-0 SÍ Sørvágur (1945-08-26): a Wikipédia dá o jogo na casa do SÍ Sørvágur (fica a ordem da RSSSF)
- confrontos da Wikipédia: 4 de 5 jogos da RSSSF com o mesmo placar
- placar diferente na Wikipédia — VB Vágur 1-6 TB Tvøroyri (1945-06-17): a Wikipédia dá VB Vágur 1-1 TB Tvøroyri, TB Tvøroyri 7-1 VB Vágur (fica a RSSSF)
- a classificação traz o campeão e o vice pela final e os outros pela fase a que chegaram (depois pontos, saldo e gols, somando os grupos sem jogos pela tabela da RSSSF): KÍ Klaksvík, SÍ Sørvágur, TB Tvøroyri, SÍF Sandavágur, B36 Tórshavn, MB Miðvágur, VB Vágur, HB Tórshavn

### 1946

- tabela do grupo Vestan: SÍ Sørvágur 0-0-1 0-3 na RSSSF e 0-0-2 0-4 na Wikipédia (fica a RSSSF)
- tabela do grupo Vestan: MB Miðvágur 0-0-2 0-4 na RSSSF e 0-0-1 0-3 na Wikipédia (fica a RSSSF)
- RSSSF: NB: both TB and VB qualified to national stage
- RSSSF: NB: remaining 3 matches not played
- VB Vágur 1-1 TB Tvøroyri (1946-07-14): a Wikipédia dá o jogo na casa do TB Tvøroyri (fica a ordem da RSSSF)
- VB Vágur 3-2 SÍF Sandavágur (1946-08-04): a Wikipédia dá o jogo na casa do SÍF Sandavágur (fica a ordem da RSSSF)
- confrontos da Wikipédia: 5 de 5 jogos da RSSSF com o mesmo placar
- a classificação traz o campeão e o vice pela final e os outros pela fase a que chegaram (depois pontos, saldo e gols, somando os grupos sem jogos pela tabela da RSSSF): B36 Tórshavn, VB Vágur, SÍF Sandavágur, TB Tvøroyri, KÍ Klaksvík, HB Tórshavn, SÍ Sørvágur, MB Miðvágur

### 1947

- 9 W.O. sem placar na matriz da Wikipédia (a célula vazia, com a nota de "forfeit" ou sem nota): o vencedor pela RSSSF ("awarded 0-0 win to ..."), sem os gols nas tabelas
- SÍF Sandavágur 2-1 KÍ Klaksvík: a RSSSF dá KÍ 2-1 SÍF (rodada 6), com o vencedor trocado; fica a matriz, que fecha com as tabelas, com a rodada e a data da RSSSF
- RSSSF rodada a rodada: 21 de 21 jogos da matriz com a rodada (21 com a data)
- SÍ Sørvágur não está na temporada seguinte, mas não caiu: sem acesso e rebaixamento até 1975: o campeonato era dos clubes inscritos, e quem não voltou no ano seguinte não se inscreveu (RSSSF, farhist.html: o primeiro "Relegated" é o de 1976)
- SÍF Sandavágur não está na temporada seguinte, mas não caiu: sem acesso e rebaixamento até 1975: o campeonato era dos clubes inscritos, e quem não voltou no ano seguinte não se inscreveu (RSSSF, farhist.html: o primeiro "Relegated" é o de 1976)
- MB Miðvágur não está na temporada seguinte, mas não caiu: sem acesso e rebaixamento até 1975: o campeonato era dos clubes inscritos, e quem não voltou no ano seguinte não se inscreveu (RSSSF, farhist.html: o primeiro "Relegated" é o de 1976)

### 1948

- 2 W.O. sem placar na matriz da Wikipédia (a célula vazia, com a nota de "forfeit" ou sem nota): o vencedor pela RSSSF ("awarded 0-0 win to ..."), sem os gols nas tabelas
- placar diferente na RSSSF — B36 (reservas) x HB Tórshavn (rodada 3): matriz 1-4, RSSSF 1-2 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 15 de 15 jogos da matriz com a rodada (15 com a data)
- B36 (reservas) não está na temporada seguinte, mas não caiu: sem acesso e rebaixamento até 1975: o campeonato era dos clubes inscritos, e quem não voltou no ano seguinte não se inscreveu (RSSSF, farhist.html: o primeiro "Relegated" é o de 1976)

### 1949

- RSSSF rodada a rodada: 15 de 15 jogos da matriz com a rodada (15 com a data)
- HB (reservas) não está na temporada seguinte, mas não caiu: sem acesso e rebaixamento até 1975: o campeonato era dos clubes inscritos, e quem não voltou no ano seguinte não se inscreveu (RSSSF, farhist.html: o primeiro "Relegated" é o de 1976)

### 1950

- 3 W.O. sem placar na matriz da Wikipédia (a célula vazia, com a nota de "forfeit" ou sem nota): o vencedor pela RSSSF ("awarded 0-0 win to ..."), sem os gols nas tabelas
- RSSSF rodada a rodada: 20 de 20 jogos da matriz com a rodada (20 com a data)
- tabela da Wikipédia x jogos — TB Tvøroyri tabela [8, 4, 1, 3, 25, 10, 9] jogos [8, 4, 1, 3, 26, 10, 9] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — HB Tórshavn tabela [8, 4, 1, 3, 19, 11, 9] jogos [8, 4, 1, 3, 19, 12, 9] (a tabela da RSSSF fecha com os jogos)
- VB Vágur não está na temporada seguinte, mas não caiu: sem acesso e rebaixamento até 1975: o campeonato era dos clubes inscritos, e quem não voltou no ano seguinte não se inscreveu (RSSSF, farhist.html: o primeiro "Relegated" é o de 1976)

### 1951

- placar diferente na RSSSF — B36 Tórshavn x TB Tvøroyri (rodada 4): matriz 0-2, RSSSF 0-1 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 12 de 12 jogos da matriz com a rodada (12 com a data)

### 1952

- RSSSF rodada a rodada: 20 de 20 jogos da matriz com a rodada (20 com a data)

### 1953

- 4 jogos anulados na RSSSF ("[annulled]"), fora do pacote, como nas tabelas oficiais: TB 14-0 VB (1953-06-07); KÍ 13-0 VB (1953-05-25); VB 6-1 B36 (1953-05-31); VB 1-3 TB (1953-06-14)
- RSSSF rodada a rodada: 12 de 12 jogos da matriz com a rodada (12 com a data)

### 1954

- 1 W.O. sem placar na matriz da Wikipédia (a célula vazia, com a nota de "forfeit" ou sem nota): o vencedor pela RSSSF ("awarded 0-0 win to ..."), sem os gols nas tabelas
- placar diferente na RSSSF — KÍ Klaksvík x B36 Tórshavn (rodada 2): matriz 3-1, RSSSF 4-2 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — B36 Tórshavn x KÍ Klaksvík (rodada 5): matriz 2-4, RSSSF 1-3 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 12 de 12 jogos da matriz com a rodada (12 com a data)

### 1955

- RSSSF rodada a rodada: 12 de 12 jogos da matriz com a rodada (12 com a data)

### 1956

- RSSSF rodada a rodada: 20 de 20 jogos da matriz com a rodada (20 com a data)

### 1957

- RSSSF rodada a rodada: 20 de 20 jogos da matriz com a rodada (20 com a data)

### 1958

- RSSSF rodada a rodada: 20 de 20 jogos da matriz com a rodada (20 com a data)

### 1959

- RSSSF rodada a rodada: 20 de 20 jogos da matriz com a rodada (20 com a data)
- VB Vágur não está na temporada seguinte, mas não caiu: sem acesso e rebaixamento até 1975: o campeonato era dos clubes inscritos, e quem não voltou no ano seguinte não se inscreveu (RSSSF, farhist.html: o primeiro "Relegated" é o de 1976)

### 1960

- um clube em dois jogos no mesmo dia nas datas da RSSSF (erro da fonte; sem outra fonte com as datas dessa temporada, ficam as dela): o KÍ em 22/05, KÍ 3-3 B36 e TB 2-1 KÍ, os dois na rodada 2 da far60.html
- RSSSF rodada a rodada: 12 de 12 jogos da matriz com a rodada (12 com a data)

### 1961

- RSSSF rodada a rodada: 12 de 12 jogos da matriz com a rodada (12 com a data)

### 1962

- RSSSF rodada a rodada: 12 de 12 jogos da matriz com a rodada (12 com a data)

### 1963

- RSSSF rodada a rodada: 12 de 12 jogos da matriz com a rodada (12 com a data)
- KÍ Klaksvík não está na temporada seguinte, mas não caiu: sem acesso e rebaixamento até 1975: o campeonato era dos clubes inscritos, e quem não voltou no ano seguinte não se inscreveu (RSSSF, farhist.html: o primeiro "Relegated" é o de 1976)

### 1964

- 2 jogos anulados na RSSSF ("[annulled]"), fora do pacote, como nas tabelas oficiais: HB 4-0 KÍ (1964-04-19); KÍ 1-1 B36 (1964-05-30)
- RSSSF rodada a rodada: 6 de 6 jogos da matriz com a rodada (6 com a data)

### 1965

- RSSSF rodada a rodada: 12 de 12 jogos da matriz com a rodada (12 com a data)

### 1966

- um clube em dois jogos no mesmo dia nas datas da RSSSF (erro da fonte; sem outra fonte com as datas dessa temporada, ficam as dela): o HB em 19/06, KÍ 2-1 HB (rodada 5) e TB 2-0 HB (rodada 6), na far66.html
- RSSSF rodada a rodada: 20 de 20 jogos da matriz com a rodada (20 com a data)

### 1967

- B36 Tórshavn x HB Tórshavn (2-3): a RSSSF dá o jogo na outra casa (rodada 10, HB x B36); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF
- RSSSF rodada a rodada: 20 de 20 jogos da matriz com a rodada (20 com a data)

### 1968

- RSSSF rodada a rodada: 19 de 20 jogos da matriz com a rodada (19 com a data); 1 jogos da RSSSF sem par na matriz (ex.: HB 0-3 B36, rodada 8)

### 1969

- RSSSF rodada a rodada: 20 de 20 jogos da matriz com a rodada (20 com a data)

### 1970

- um clube em dois jogos no mesmo dia nas datas da RSSSF (erro da fonte; sem outra fonte com as datas dessa temporada, ficam as dela): o VB em 09/08, KÍ 10-0 VB (rodada 9) e VB 2-4 TB (rodada 10), na far70.html
- placar diferente na RSSSF — B36 Tórshavn x KÍ Klaksvík (rodada 1): matriz 1-2, RSSSF 2-1 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — TB Tvøroyri x HB Tórshavn (rodada 1): matriz 1-1, RSSSF 2-2 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 20 de 20 jogos da matriz com a rodada (20 com a data)
- tabela da RSSSF x jogos — HB Tórshavn tabela [8, 5, 2, 1, 27, 14, 12] jogos [8, 4, 2, 2, 23, 16, 10] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — TB Tvøroyri tabela [8, 4, 1, 3, 16, 14, 9] jogos [8, 4, 1, 3, 15, 13, 9] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — VB Vágur tabela [8, 1, 1, 6, 7, 35, 3] jogos [8, 2, 1, 5, 10, 32, 5] (a tabela da Wikipédia fecha com os jogos)

### 1971

- um clube em dois jogos no mesmo dia nas datas da RSSSF (erro da fonte; sem outra fonte com as datas dessa temporada, ficam as dela): as rodadas 6 e 7 com a mesma data na far71.html ("Round 6 [Aug 8]" e "Round 7 [Aug 8]"): os seis clubes em dois jogos em 08/08
- placar diferente na RSSSF — ÍF Fuglafjørður x B36 Tórshavn (rodada 3): matriz 2-1, RSSSF 1-3 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — TB Tvøroyri x B36 Tórshavn (rodada 8): matriz 3-1, RSSSF 1-0 (fica a matriz, que fecha melhor com as tabelas)
- placar diferente na RSSSF — B36 Tórshavn x ÍF Fuglafjørður (rodada 10): matriz 3-1, RSSSF 1-2 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)
- tabela da RSSSF x jogos — TB Tvøroyri tabela [10, 3, 0, 7, 15, 38, 6] jogos [10, 3, 0, 7, 17, 39, 6] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — B36 Tórshavn tabela [10, 2, 1, 7, 11, 30, 5] jogos [10, 2, 1, 7, 12, 32, 5] (a tabela da Wikipédia fecha com os jogos)

### 1972

- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)

### 1973

- TB Tvøroyri x VB Vágur: fora do pacote, abandonado aos 80 minutos com 1-3 e anulado (RSSSF, far73.html: "TB abd VB [abandoned at 1-3 in 80'; declared void]"; matriz da Wikipédia: "Match suspended"); as tabelas publicadas dão 9 jogos ao TB e ao VB
- RSSSF rodada a rodada: 29 de 29 jogos da matriz com a rodada (29 com a data)

### 1974

- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (30 com a data)

### 1975

- RSSSF rodada a rodada: 30 de 30 jogos da matriz com a rodada (28 com a data)

### 1976

- RSSSF rodada a rodada: 42 de 42 jogos da matriz com a rodada (42 com a data)

### 1977

- KÍ Klaksvík x HB Tórshavn (rodada 4): fica 0-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- TB Tvøroyri x ÍF Fuglafjørður (rodada 4): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 5-1
- ÍF Fuglafjørður x VB Vágur (rodada 5): fica 1-4 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-2
- B36 Tórshavn x KÍ Klaksvík (rodada 5): fica 3-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-0
- RSSSF rodada a rodada: 42 de 42 jogos da matriz com a rodada (39 com a data)

### 1978

- um clube em dois jogos no mesmo dia nas datas da RSSSF (erro da fonte; sem outra fonte com as datas dessa temporada, ficam as dela): o ÍF e o MB em 10/09, nas rodadas 13 e 14 da far78.html (HB 2-1 ÍF e MB 0-7 TB; ÍF 4-0 MB)
- RSSSF rodada a rodada: 42 de 42 jogos da matriz com a rodada (42 com a data)

### 1979

- MB Miðvágur x B36 Tórshavn (rodada 4): fica 4-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- TB Tvøroyri x HB Tórshavn (rodada 4): fica 3-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- KÍ Klaksvík x MB Miðvágur (rodada 5): fica 0-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-0
- VB Vágur x TB Tvøroyri (rodada 5): fica 1-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-4
- RSSSF rodada a rodada: 56 de 56 jogos da matriz com a rodada (56 com a data)

### 1980

- KÍ Klaksvík x ÍF Fuglafjørður (rodada 12): fica 2-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-5
- HB Tórshavn x MB Miðvágur (rodada 13): fica 2-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 5-0
- ÍF Fuglafjørður x VB Vágur (rodada 13): fica 2-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- TB Tvøroyri x GÍ Gøta (rodada 13): fica 4-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-0
- RSSSF rodada a rodada: 56 de 56 jogos da matriz com a rodada (56 com a data)
- tabela da Wikipédia x jogos — KÍ Klaksvík tabela [15, 7, 4, 4, 18, 16, 18] jogos [14, 7, 3, 4, 20, 16, 17]
- tabela da Wikipédia x jogos — ÍF Fuglafjørður tabela [14, 5, 3, 6, 18, 19, 13] jogos [14, 5, 3, 6, 18, 20, 13] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — VB Vágur tabela [14, 3, 3, 8, 13, 20, 9] jogos [14, 3, 3, 8, 12, 30, 9] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — B36 Tórshavn tabela [14, 2, 2, 10, 12, 26, 6] jogos [14, 2, 2, 10, 12, 27, 6] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — MB Miðvágur tabela [14, 2, 1, 11, 10, 44, 5] jogos [14, 2, 1, 11, 10, 33, 5] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — KÍ Klaksvík tabela [14, 7, 4, 4, 20, 16, 17] jogos [14, 7, 3, 4, 20, 16, 17]

### 1981

- RSSSF rodada a rodada: 56 de 56 jogos da matriz com a rodada (56 com a data)

### 1982

- B36 Tórshavn 3-1 B68 Toftir: a RSSSF dá B68 3-1 B36 (rodada 10), com o vencedor trocado; fica a matriz, que fecha com as tabelas, com a rodada e a data da RSSSF
- RSSSF rodada a rodada: 56 de 56 jogos da matriz com a rodada (56 com a data)

### 1983

- placar diferente na RSSSF — LÍF Leirvík x TB Tvøroyri (rodada 12): matriz 0-3, RSSSF 3-0 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 56 de 56 jogos da matriz com a rodada (56 com a data)
- tabela da Wikipédia x jogos — B36 Tórshavn tabela [14, 5, 3, 6, 20, 26, 13] jogos [14, 4, 3, 7, 17, 27, 11] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — TB Tvøroyri tabela [14, 5, 0, 9, 20, 22, 10] jogos [14, 6, 0, 8, 23, 21, 12] (a tabela da RSSSF fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['B36 Tórshavn', 'TB Tvøroyri'])
- TB Tvøroyri em 5º: 5º com 12 pontos, à frente do LÍF Leirvík e do B36 (11 pontos), como na RSSSF (farhist.html) e nos jogos; a tabela da Wikipédia dá ao TB 5-0-9 e 10 pontos e ao B36 5-3-6 e 13, que não fecham com a própria matriz
- LÍF Leirvík em 6º: 6º à frente do B36, os dois com 11 pontos, pelo saldo (-6 a -10), como na RSSSF (farhist.html)

### 1984

- RSSSF rodada a rodada: 56 de 56 jogos da matriz com a rodada (56 com a data)

### 1985

- RSSSF rodada a rodada: 56 de 56 jogos da matriz com a rodada (56 com a data)
- tabela da Wikipédia x jogos — B68 Toftir tabela [14, 8, 5, 1, 19, 7, 21] jogos [14, 8, 5, 1, 21, 7, 21] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — KÍ Klaksvík tabela [14, 9, 1, 4, 19, 11, 19] jogos [14, 9, 1, 4, 20, 14, 19] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — TB Tvøroyri tabela [14, 3, 4, 7, 11, 20, 10] jogos [14, 3, 4, 7, 12, 21, 10] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — NSÍ Runavík tabela [14, 4, 3, 7, 13, 16, 13] jogos [14, 4, 3, 7, 13, 16, 11] (a tabela da Wikipédia fecha com os jogos)

### 1986

- B36 Tórshavn x B68 Toftir (rodada 10): fica 1-1 pela RSSSF, que fecha com as tabelas na temporada inteira; a matriz da Wikipédia dá 1-4
- B68 Toftir x B36 Tórshavn (rodada 3): fica 6-1 pela RSSSF, que fecha com as tabelas na temporada inteira; a matriz da Wikipédia dá 1-1
- RSSSF rodada a rodada: 56 de 56 jogos da matriz com a rodada (56 com a data)
- tabela da Wikipédia x jogos — B68 Toftir tabela [14, 7, 3, 4, 26, 19, 17] jogos [14, 7, 3, 4, 26, 20, 17] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — B36 Tórshavn tabela [14, 3, 2, 9, 20, 36, 8] jogos [14, 3, 2, 9, 20, 35, 8] (a tabela da RSSSF fecha com os jogos)

### 1987

- KÍ Klaksvík x GÍ Gøta (rodada 6): fica 0-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-0
- GÍ Gøta x KÍ Klaksvík (rodada 13): fica 3-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-0
- RSSSF rodada a rodada: 56 de 56 jogos da matriz com a rodada (56 com a data)

### 1988

- ÍF Fuglafjørður x B68 Toftir (rodada 2): fica 1-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-0
- RSSSF rodada a rodada: 89 de 90 jogos da matriz com a rodada (87 com a data); 1 jogos da RSSSF sem par na matriz (ex.: B68 1-0 B36, rodada 14)

### 1989

- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (90 com a data)

### 1990

- B36 Tórshavn x VB Vágur (rodada 4): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-0
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (90 com a data)
- tabela da RSSSF x jogos — GÍ Gøta tabela [18, 8, 3, 7, 28, 20, 19] jogos [18, 7, 4, 7, 28, 20, 18] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — MB Miðvágur tabela [18, 6, 6, 6, 28, 25, 18] jogos [18, 6, 7, 5, 28, 25, 19] (a tabela da Wikipédia fecha com os jogos)

### 1991

- B36 Tórshavn x B68 Toftir (rodada None): fica 3-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (0 com a data)

### 1992

- sem ocorrências

### 1993

- B71 Sandoy x GÍ Gøta (rodada None): fica 1-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 4-2
- B71 Sandoy x ÍF Fuglafjørður (rodada None): fica 4-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 5-1
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (0 com a data)

### 1994

- sem 3ª fonte jogo a jogo: a RSSSF só tem a tabela (far94.html e farhist.html, que não batem entre si nem com a matriz da Wikipédia); os jogos são os da matriz e a classificação fica com os números publicados nos clubes em que a matriz não fecha
- tabela da Wikipédia x jogos — GÍ Gøta tabela [18, 14, 2, 2, 59, 16, 30] jogos [18, 13, 3, 2, 55, 15, 29]
- tabela da Wikipédia x jogos — B68 Toftir tabela [18, 5, 7, 6, 22, 30, 17] jogos [18, 5, 8, 5, 21, 26, 18]
- tabela da Wikipédia x jogos — B36 Tórshavn tabela [18, 5, 5, 8, 24, 34, 15] jogos [18, 5, 5, 8, 25, 34, 15]
- tabela da Wikipédia x jogos — TB Tvøroyri tabela [18, 6, 2, 10, 32, 49, 14] jogos [18, 5, 2, 11, 29, 52, 12]
- tabela da Wikipédia x jogos — ÍF Fuglafjørður tabela [18, 3, 2, 13, 17, 44, 8] jogos [18, 3, 3, 12, 17, 45, 9]
- tabela da Wikipédia x jogos — EB/Streymur tabela [18, 2, 3, 13, 15, 61, 7] jogos [18, 2, 4, 12, 18, 58, 8]
- tabela da RSSSF x jogos — GÍ Gøta tabela [18, 14, 2, 2, 59, 16, 30] jogos [18, 13, 3, 2, 55, 15, 29]
- tabela da RSSSF x jogos — B68 Toftir tabela [18, 5, 7, 6, 22, 30, 17] jogos [18, 5, 8, 5, 21, 26, 18]
- tabela da RSSSF x jogos — B36 Tórshavn tabela [18, 5, 5, 8, 24, 34, 15] jogos [18, 5, 5, 8, 25, 34, 15]
- tabela da RSSSF x jogos — TB Tvøroyri tabela [18, 6, 2, 10, 32, 49, 14] jogos [18, 5, 2, 11, 29, 52, 12]
- tabela da RSSSF x jogos — ÍF Fuglafjørður tabela [18, 3, 2, 13, 20, 47, 9] jogos [18, 3, 3, 12, 17, 45, 9]
- tabela da RSSSF x jogos — EB/Streymur tabela [18, 2, 3, 13, 18, 64, 6] jogos [18, 2, 4, 12, 18, 58, 8]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['GÍ Gøta', 'HB Tórshavn'])

### 1995

- GÍ Gøta x HB Tórshavn (rodada 12): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-3
- B36 Tórshavn x TB Tvøroyri (rodada 12): fica 1-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 6-0
- NSÍ Runavík x KÍ Klaksvík (rodada 12): fica 1-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-4
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (0 com a data)

### 1996

- placar diferente na RSSSF — HB Tórshavn x 07 Vestur (rodada 17): matriz 4-2, RSSSF 4-1 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (0 com a data)
- tabela da RSSSF x jogos — HB Tórshavn tabela [18, 10, 2, 6, 47, 28, 32] jogos [18, 10, 2, 6, 47, 29, 32] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — 07 Vestur tabela [18, 4, 1, 13, 19, 47, 13] jogos [18, 4, 1, 13, 20, 47, 13] (a tabela da Wikipédia fecha com os jogos)

### 1997

- 5 jogos de rodadas de vários dias na RSSSF ("Round 9 [Jun 28,29]", sem o dia de cada jogo; D-228): sem data, com o intervalo na observação
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (35 com a data)

### 1998

- 5 jogos de rodadas de vários dias na RSSSF ("Round 9 [Jun 28,29]", sem o dia de cada jogo; D-228): sem data, com o intervalo na observação
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (85 com a data)

### 1999

- B71 Sandoy x KÍ Klaksvík (rodada 2): fica 1-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-0
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (90 com a data)
- tabela da RSSSF x jogos — B68 Toftir tabela [18, 5, 3, 9, 22, 41, 18] jogos [18, 5, 3, 10, 22, 41, 18] (a tabela da Wikipédia fecha com os jogos)

### 2000

- KÍ Klaksvík x VB Vágur (rodada 3): fica 2-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-1
- NSÍ Runavík x HB Tórshavn (rodada 3): fica 1-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-2
- HB Tórshavn x B68 Toftir (rodada 7): fica 3-4 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- 07 Vestur x GÍ Gøta (rodada 8): fica 2-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-5
- HB Tórshavn x KÍ Klaksvík (rodada 2): fica 1-0 pela RSSSF, que fecha com as tabelas na temporada inteira; a matriz da Wikipédia dá 3-4
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (90 com a data)

### 2001

- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (90 com a data)

### 2002

- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (90 com a data)

### 2003

- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (90 com a data)

### 2004

- B36 Tórshavn x GÍ Gøta (rodada 12): fica 0-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 4-0
- RSSSF rodada a rodada: 90 de 90 jogos da matriz com a rodada (90 com a data)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['EB/Streymur', 'NSÍ Runavík'])
- EB/Streymur em 5º: 5º à frente do NSÍ e do VB, os três com 25 pontos, pelo saldo (+5, +3 e +3; o NSÍ à frente do VB pelos gols marcados, 28 a 27), como na RSSSF (far04.html) e no critério das outras temporadas; a Wikipédia põe o VB em 5º, o EB/Streymur em 6º e o NSÍ em 7º
- NSÍ Runavík em 6º: 6º à frente do VB, os dois com 25 pontos e saldo +3, pelos gols marcados (28 a 27), como na RSSSF (far04.html)
- VB Vágur não está na temporada seguinte, mas não caiu: fusão: o futebol do VB juntou-se ao SÍ Sumba no VB/Sumba de 2005 (hoje FC Suðuroy), que ficou com a vaga (Wikipédia, "Vágs Bóltfelag": "The football department merged with SÍ Sumba in 2005"; o VB foi 5º)

### 2005

- 27 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KÍ Klaksvík x Skála, ogol 2005-04-17, RSSSF 2005-04-19)
- placar diferente na matriz da Wikipédia — EB/Streymur x KÍ Klaksvík: ogol 1-0; Wikipédia 0-0, 1-0
- placar diferente na matriz da Wikipédia — HB Tórshavn x GÍ Gøta: ogol 3-1, 4-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — KÍ Klaksvík x Skála: ogol 0-0, 0-2; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — TB Tvøroyri x B36 Tórshavn: ogol 0-0, 1-2; Wikipédia 0-0

### 2006

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 16 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: B36 Tórshavn x B68 Toftir, ogol 2006-04-23, RSSSF 2006-04-22)
- placar diferente na matriz da Wikipédia — B36 Tórshavn x GÍ Gøta: ogol 1-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — B36 Tórshavn x HB Tórshavn: ogol 1-2; Wikipédia 6-0
- placar diferente na matriz da Wikipédia — B36 Tórshavn x NSÍ Runavík: ogol 1-1, 2-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — B36 Tórshavn x Skála: ogol 2-2; Wikipédia 0-1, 2-2
- placar diferente na matriz da Wikipédia — B68 Toftir x EB/Streymur: ogol 1-1; Wikipédia 2-8, 1-1
- placar diferente na matriz da Wikipédia — B68 Toftir x GÍ Gøta: ogol 0-1, 1-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — B68 Toftir x Suðuroy: ogol 6-1; Wikipédia 1-1, 6-1
- placar diferente na matriz da Wikipédia — EB/Streymur x B68 Toftir: ogol 2-1, 8-2; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — EB/Streymur x HB Tórshavn: ogol 1-1; Wikipédia 2-2, 1-1
- placar diferente na matriz da Wikipédia — EB/Streymur x ÍF Fuglafjørður: ogol 2-0, 2-0; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — EB/Streymur x NSÍ Runavík: ogol 4-1; Wikipédia 2-3, 4-1
- placar diferente na matriz da Wikipédia — GÍ Gøta x B36 Tórshavn: ogol 0-0, 1-2; Wikipédia 1-1, 1-2
- placar diferente na matriz da Wikipédia — GÍ Gøta x B68 Toftir: ogol 1-1; Wikipédia 1-0, 1-1
- placar diferente na matriz da Wikipédia — GÍ Gøta x ÍF Fuglafjørður: ogol 1-1, 3-1; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — GÍ Gøta x NSÍ Runavík: ogol 1-1, 1-1; Wikipédia 1-1
- ... e mais 32 pares com placar diferente na matriz da Wikipédia
- RSSSF — B36 Tórshavn x GÍ Gøta: ogol 1-1, RSSSF 0-0
- RSSSF — B36 Tórshavn x HB Tórshavn: ogol 1-2, RSSSF 6-0
- RSSSF — HB Tórshavn x B36 Tórshavn: ogol 2-0, 0-6, RSSSF 2-1
- tabela da RSSSF x jogos — GÍ Gøta tabela [27, 10, 11, 6, 39, 34, 40] jogos [27, 10, 11, 6, 39, 34, 41] (a tabela da Wikipédia fecha com os jogos)

### 2007

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 13 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: HB Tórshavn x EB/Streymur, ogol 2007-05-13, RSSSF 2007-05-14)
- placar diferente na matriz da Wikipédia — B36 Tórshavn x B71 Sandoy: ogol 0-1; Wikipédia 3-0
- placar diferente na matriz da Wikipédia — B71 Sandoy x B36 Tórshavn: ogol 0-3, 1-2; Wikipédia 0-3, 1-0
- GÍ Gøta não está na temporada seguinte, mas não caiu: fusão: o GÍ e o LÍF Leirvík formaram o Víkingur em 2008, que ficou com a vaga (Wikipédia, "Víkingur Gøta": "founded in 2008 after the merger of GÍ Gøta and Leirvík ÍF"; RSSSF, farchamp.html: "merged into Víkingur (Gøta/Leirvík) before the 2008 season"; o GÍ foi 5º)

### 2008

- Víkingur Gøta x B36 Tórshavn (2008-08-31): fica 1-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- 34 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: NSÍ Runavík x B71 Sandoy, ogol 2008-03-29, RSSSF 2008-03-30)

### 2009

- B68 x IF Fuglafjorour (2009-06-21): rodada 13 no lugar da 4 (a RSSSF dá o B68 2-1 ÍF na rodada 13, em 21/06 (far09.html); o ogol, na 4)
- IF Fuglafjorour x B68 (2009-06-21): rodada 4 no lugar da 13 (a RSSSF dá o ÍF 3-2 B68 na rodada 4, em 26/04 (far09.html); o ogol, na 13)
- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: HB Tórshavn x Víkingur Gøta (2009-04-26, 20:00 no ogol)
- ÍF Fuglafjørður x B68 Toftir (3-2): fica 2009-04-26, a data da RSSSF; o ogol dá 2009-06-21, o dia de outro jogo de um dos dois clubes
- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: AB Argir x NSÍ Runavík, ogol 2009-08-08, RSSSF 2009-08-09)
- placar diferente na matriz da Wikipédia — B36 Tórshavn x KÍ Klaksvík: ogol 1-0, 3-0; Wikipédia 1-0, 2-0

### 2010

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 7 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: ÍF Fuglafjørður x EB/Streymur, ogol 2010-04-06, RSSSF 2010-04-05)
- placar diferente na matriz da Wikipédia — B36 Tórshavn x Víkingur Gøta: ogol 1-2, 1-3; Wikipédia 1-2
- placar diferente na matriz da Wikipédia — Víkingur Gøta x B36 Tórshavn: ogol 1-0; Wikipédia 1-3, 1-0

### 2011

- placar diferente na matriz da Wikipédia — B71 Sandoy x Víkingur Gøta: ogol 0-6, 1-4; Wikipédia 0-3, 1-4
- placar diferente na matriz da Wikipédia — Víkingur Gøta x EB/Streymur: ogol 3-1; Wikipédia 2-1
- tabela da Wikipédia x jogos — EB/Streymur tabela [27, 19, 3, 5, 66, 32, 60] jogos [27, 19, 3, 5, 66, 33, 60] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Víkingur Gøta tabela [27, 18, 5, 4, 61, 31, 59] jogos [27, 18, 5, 4, 62, 31, 59] (a tabela da RSSSF fecha com os jogos)

### 2012

- KÍ Klaksvík x TB Tvøroyri (2012-04-21): fica 1-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- B68 Toftir x EB/Streymur (2012-05-19): fica 0-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-2, que fecha pior com as tabelas
- HB Tórshavn x B36 Tórshavn (2012-08-29): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-2, que fecha pior com as tabelas
- ÍF Fuglafjørður x EB/Streymur (2012-08-29): fica 1-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- B36 Tórshavn x EB/Streymur (2012-09-12): fica 1-4 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-3, que fecha pior com as tabelas
- NSÍ Runavík x HB Tórshavn (2012-09-12): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- Suðuroy x HB Tórshavn (2012-09-23): fica 0-4 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-3, que fecha pior com as tabelas
- Suðuroy x ÍF Fuglafjørður (2012-09-29): fica 1-4 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-3, que fecha pior com as tabelas
- Víkingur Gøta x KÍ Klaksvík (2012-09-29): fica 4-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-3, que fecha pior com as tabelas
- HB Tórshavn x TB Tvøroyri (2012-09-29): fica 3-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-0, que fecha pior com as tabelas
- Víkingur Gøta x ÍF Fuglafjørður (2012-09-12): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-3, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — EB/Streymur x NSÍ Runavík: ogol 1-0, 3-2; Wikipédia 1-0, 4-0
- tabela da Wikipédia x jogos — EB/Streymur tabela [27, 17, 7, 3, 51, 25, 58] jogos [27, 17, 7, 3, 50, 27, 58] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — NSÍ Runavík tabela [27, 9, 4, 14, 36, 43, 31] jogos [27, 9, 4, 14, 38, 42, 31] (a tabela da RSSSF fecha com os jogos)

### 2013

- 3 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: ÍF Fuglafjørður x EB/Streymur (2013-05-24, 20:00 no ogol); EB/Streymur x Víkingur Gøta (2013-06-15, 20:00 no ogol); NSÍ Runavík x 07 Vestur (2013-06-15, 20:00 no ogol)
- placar diferente na matriz da Wikipédia — AB Argir x 07 Vestur: ogol 2-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — EB/Streymur x TB Tvøroyri: ogol 2-2, 3-0; Wikipédia 2-2, 3-1

### 2014

- sem ocorrências

### 2015

- sem ocorrências

### 2016

- 5 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KÍ Klaksvík x HB Tórshavn, ogol 2016-05-16, RSSSF 2016-05-01)
- TB Tvøroyri não está na temporada seguinte, mas não caiu: fusão: o TB, o FC Suðuroy e o Royn formaram o TB/FC Suðuroy/Royn de 2017, que ficou com a vaga (Wikipédia, "TB/FC Suðuroy/Royn": "a merger between all three clubs from the island of Suðuroy"; o TB foi 7º)

### 2017

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- TB/FC Suðuroy/Royn x ÍF Fuglafjørður (2017-03-12): fica 3-0, dado fora de campo (RSSSF: "awarded 3-0, originally 2-1"); em campo 2-1
- placar diferente na matriz da Wikipédia — B36 Tórshavn x ÍF Fuglafjørður: ogol 4-0, 5-2; Wikipédia 4-0, 4-2
- placar diferente na matriz da Wikipédia — HB Tórshavn x TB/FC Suðuroy/Royn: ogol 2-1, 3-1; Wikipédia 2-1
- placar diferente na matriz da Wikipédia — HB Tórshavn x Víkingur Gøta: ogol 1-2, 2-2; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — ÍF Fuglafjørður x HB Tórshavn: ogol 0-0, 2-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — KÍ Klaksvík x EB/Streymur: ogol 1-0, 6-0; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — KÍ Klaksvík x ÍF Fuglafjørður: ogol 3-1, 4-0; Wikipédia 3-1
- placar diferente na matriz da Wikipédia — NSÍ Runavík x Skála: ogol 1-1, 3-4; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — TB/FC Suðuroy/Royn x ÍF Fuglafjørður: ogol 1-0, 3-0; Wikipédia 2-1, 1-0
- placar diferente na matriz da Wikipédia — TB/FC Suðuroy/Royn x NSÍ Runavík: ogol 0-0, 1-3; Wikipédia 1-3
- placar diferente na matriz da Wikipédia — Víkingur Gøta x 07 Vestur: ogol 2-2, 3-1; Wikipédia 2-2

### 2018

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- placar diferente na matriz da Wikipédia — Skála x B36 Tórshavn: ogol 0-2, 1-5; Wikipédia 0-2, 1-4
- RSSSF — Skála x B36 Tórshavn: ogol 0-2, 1-5, RSSSF 1-4
- tabela da RSSSF x jogos — B36 Tórshavn tabela [27, 16, 5, 6, 57, 33, 53] jogos [27, 16, 5, 6, 58, 33, 53] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Skála tabela [27, 8, 5, 14, 31, 41, 29] jogos [27, 8, 5, 14, 31, 42, 29] (a tabela da Wikipédia fecha com os jogos)
- TB/FC Suðuroy/Royn não está na temporada seguinte, mas não caiu: fim da fusão: em 2019 jogou o TB (Wikipédia, "2019 Faroe Islands Premier League", e RSSSF, far2019.html); o TB/FC Suðuroy/Royn foi 7º, fora da zona de queda

### 2019

- 1 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: KÍ Klaksvík x TB Tvøroyri, ogol 2019-09-14, RSSSF 2019-09-15)

### 2020

- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: ÍF Fuglafjørður x HB Tórshavn (2020-07-04, 20:00 no ogol)

### 2021

- placar diferente na matriz da Wikipédia — EB/Streymur x B68 Toftir: ogol 0-1, 3-2; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — HB Tórshavn x ÍF Fuglafjørður: ogol 2-0, 6-1; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — TB Tvøroyri x 07 Vestur: ogol 1-5, 2-4; Wikipédia 1-5
- placar diferente na matriz da Wikipédia — Víkingur Gøta x KÍ Klaksvík: ogol 1-1, 1-2; Wikipédia 1-1

### 2022

- B36 Tórshavn x B68 Toftir (2022-09-04): DA no ogol; fica 3-1 pela matriz da Wikipédia
- B36 Tórshavn x B68 Toftir (2022-09-04): fica 0-3, dado fora de campo (RSSSF: "awarded 0-3; originally 3-1, B36 fielded"); em campo 3-1
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Víkingur Gøta x EB/Streymur, ogol 2022-03-11, RSSSF 2022-03-12)
- placar diferente na matriz da Wikipédia — B36 Tórshavn x B68 Toftir: ogol 0-3, 4-1; Wikipédia 4-1, 3-1
- placar diferente na matriz da Wikipédia — Skála x 07 Vestur: ogol 0-0, 3-3; Wikipédia 0-0, 0-1

### 2023

- 2 jogos do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: B36 Tórshavn x ÍF Fuglafjørður (2023-09-01, 19:00 no ogol); KÍ Klaksvík x ÍF Fuglafjørður (2023-09-30, 19:00 no ogol)
- 2 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: B36 Tórshavn x ÍF Fuglafjørður, ogol 2023-09-01, RSSSF 2023-09-02)
- placar diferente na matriz da Wikipédia — AB Argir x ÍF Fuglafjørður: ogol 2-0; Wikipédia 1-0

### 2024

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: B68 Toftir x HB Tórshavn, ogol 2024-04-08, RSSSF 2024-04-07)

### 2025

- 10 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: Suðuroy x HB Tórshavn, ogol 2025-08-04, RSSSF 2025-08-03)

### 2026

- 3 datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data da rodada; ex.: B36 Tórshavn x B68 Toftir, ogol 2026-03-21, RSSSF 2026-03-22)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_fro.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026. Nas fusões, cada clube antigo fica separado do novo e os títulos não passam ao sucessor: o GÍ Gøta (6 títulos) e o LÍF Leirvík separados do Víkingur Gøta; o VB Vágur (o título de 2000) separado do Suðuroy (o VB/Sumba de 2005 a 2009, hoje FC Suðuroy); o SÍF Sandavágur e o MB Miðvágur separados do 07 Vestur (o FS Vágar de 1995 a 2003, com o nome da época); o EB Eiði separado do EB/Streymur; o TB Tvøroyri separado do TB/FC Suðuroy/Royn (2017 e 2018).
- O "Sumba/VB" de 1995 redireciona para o VB (fica no VB Vágur, com o nome da época); o Sumba de 1991 e de 1998 a 2000 (link vermelho) é o SÍ Sumba, para onde a temporada de 1943 liga o "Sumba"; o IF Fram de 1977 é o Hoyvík. Em 2005 e 2006 a tabela da Wikipédia liga o "VB Vágur" e a matriz, o "VB/Sumba": é o VB/Sumba (`LINK_TEMPORADA`).
- Os reservas de 1948 e 1949 ficam à parte (escopo, como na arg-2): "HB (reservas)" e "B36 (reservas)".
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos das rodadas da RSSSF ("KI", "B 36", "GI", "Sumba/VB") entre os clubes da temporada (`nome_rs_curto`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.

## O que não deu para coletar

- **Datas:** jogos sem data em 1943, 1968, 1975, 1977, 1988 e 1991 a 1998 (só alguns em 1943, 1968, 1975, 1977, 1988 e 1997 a 1998): a RSSSF não traz as datas de 1991 a 1996 (1991 e 1995: os jogos sem o dia; 1992 e 1994: só a tabela; 1993: só a matriz; 1996: as rodadas sem o dia) nem as de parte das rodadas de 1997 e 1998; nos outros anos, um jogo da matriz sem par nas rodadas da RSSSF (e o W.O. sem jogo de 1943); o ogol só começa em 2005. Nos grupos de 1943, 1945 e 1946, nem os jogos (só as tabelas da RSSSF).
- **Autores dos gols:** só nas páginas da RSSSF que os trazem; nenhum autor em 1942 a 1961, 1991 a 2003 e 2011 a 2018; poucos em 1962 a 1968 e 1970 a 1971. O "N.N." da RSSSF (autor desconhecido) entra como gol sem o nome.
- **Hora:** só a do ogol, desde 2005, na hora local (o ogol dá a de Brasília; convertida pelo fuso das Ilhas Faroé).
- **Cartões:** a ESPN e o football-data não têm a liga; o faroesoccer.com (a base da federação) bloqueia o acesso.
