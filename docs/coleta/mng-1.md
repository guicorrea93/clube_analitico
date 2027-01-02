# Campeonato Mongol (1ª divisão) — coleta de dados

Gerado por `python coleta/mng-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/mng-1/pacote/`.

**Edições:** 58. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1955 a 2025/26, as 58 edições da lista de
campeões da RSSSF, `mongchamp.html`, de Neil Morrison e Andre Zlotkowski, atualizada em 10/11/2026). Campeão e vice: a
lista. Títulos: Erchim 13, Tengeriin Bugnuud 9, Khudulmur 4, Aldar 4, Khangarid 4, Khuch 3, FC Ulaanbaatar 3, Sükhbaatar 2, Khoromkhon 2, Athletic 220 2, SP Falcons 2, Soyol 1, Darkhan 1, Zamchin 1, Ajilchin 1, Idsskh 1, Delger 1, ITI Bank-Bars 1, Ulaanbaataryn Unaganuud 1, Ulaanbaatar City 1.

- **National Championship, de 1955 a 1995 (27 edições):** só o campeão (e o vice, quando a lista dá). O pódio em 1970,
  1974, 1985, 1987 e 1989 e a final em 1987 e 1989 (as páginas da RSSSF da temporada). Os anos "not known" (1956 a 1963,
  1986, 1991 a 1993), "not held" (1965) e "not played?" (1977) não entram. A Wikipédia dá campeão para 1986
  (Nairamdal), 1991 (Sor), 1992 (Idsskh) e 1993 (Udriin-Od), sem outra fonte além da própria RSSSF, que diz "not known":
  ficam fora (decisão do Guilherme).
- **MFF League, de 1996 a 2025/26 (31 edições):** só os três primeiros em 1996 e de 1998 a 2002; tabela e jogos de 1997
  e de 2003 em diante (2004 e 2005 só com o mata-mata). Em fases: 1997, 2003 a 2011, 2013 e 2014 (fase regular ou
  grupos, depois o mata-mata), 2019 e 2025/26 (fase regular, depois o grupo do título e o de baixo, com os pontos
  levados). Tabela única: 2012, de 2015 a 2018 e de 2020 a 2024/25 (2022/23 a 2024/25 em três turnos).
- **2006 sem campeão** (decisão do Guilherme): a MFF não conta o título, disputado em duas fases de grupos de 4 por causa
  da reforma do único campo do país; o Khasiin Khulguud ganhou a final (2-2, 4-2 nos pênaltis), e a Wikipédia o conta
  como campeão.

**Fora do pacote:** a temporada de transição de 2026 (MFF Development League, decisão do Guilherme); as Spartakiadas de
1946 a 1961 e o campeonato da cidade de Ulaanbaatar; a copa (MFF Tsom / Federation Cup), a Supercopa, a National Cup das
províncias; a 2ª e a 3ª divisões; a repescagem contra a 2ª divisão; a Tiger League (amadora).

**Fontes:** RSSSF (`data/coleta/mng-1/rsssf/`, pasta `tablesm/`: as 38 páginas que a lista liga, com a temporada pelo
título: `mong2022.html` é a 2021/22 e `mong2026.html` a 2025/26; as rodadas com as datas de 2007 em diante; os autores
de todos os gols em 2003); ogol (competição "liga-mongolia", id 2627; jogos de 2011 em diante, menos 2016, que
o ogol não tem; a edição de cada temporada em `fontes.OGOL_ID`, pelas datas: os rótulos do seletor enganam, a "2015/16" é
a de 2015 e a "2018/19" a de 2019; `data/coleta/mng-1/ogol/` e `data/cache/ogol-mng-1/`); Wikipédia em inglês (o artigo
da liga, os 58 artigos das temporadas, com a tabela de 1997, 2003 e de 2006 em diante e a matriz de resultados em 1997,
2003, 2007, 2009, 2013 a 2017 e 2020; os artigos dos clubes, em `data/coleta/mng-1/wikipedia/clubes/`).

**Clubes:** 57, todos da Mongólia. Nome atual do clube, sem patrocinador e sem "FC" (o "FC" fica no FC Ulaanbaatar),
na grafia do artigo da Wikipédia ou, sem artigo, na da RSSSF. Identidade pela regra D-29 a (motivos no
`coleta/mng-1/clubes_mng.py`):
- Erchim = Khaan Khuns-Erchim (a fusão de 2020 com o Khaan Khuns Titem ficou com a história do Erchim: a RSSSF conta 13
  títulos "[includes Erchim]"; voltou a ser Erchim em 2024/25); o Khaan Khuns Titem de 2019 é outro clube;
- Ulaanbaataryn Unaganuud = Ulaanbaatar University = Ulaanbaatar DS (UBDES) = Ulaanbaatar IS = "UB College" (2007) =
  "Ulaanbaatar" (2006): o time da universidade, campeão de 2009; não é o FC Ulaanbaatar nem o Ulaanbaatar City (que
  comprou a vaga do Khangarid City em 2016: clube novo);
- SP Falcons = Selenge Press = Bulgan SP Falcons; Ulaanbaataryn Mazaalaynuud = Mazaalai; Khoromkhon = Bishrelt
  Khoromkhon; Central Stallions = Tuv Buganuud = Tuv Azarganuud; Brera Ilch = Erdenes Ilch = Bayanzurkh Sporting Ilch;
  Anduud City = Goyo; Sumida-Gepro = Gepro; New Mongol Bayangol = Bayangol FC; Khovdyn Khuleguud = Khovd (o Khovd
  Western é outro); Hunters = Hunters Mongolia;
- antigos: Khuch (a polícia, "aka Dynamo Ulan Bator") = "Strength" (Public Security Sports Association), vice de 1987;
  Khudulmur = "Labour Ulan Bator"; Sükhbaatar = o distrito Sükhbaatar de Ulaanbaatar ("Sukhe-Bator District"); Darkhan
  (o campeão de 1968, o "Darchan" de 2002 e o Darkhan de 2005 e 2006), Zamchin (1974, 1978 e 2006) e Udriin Od =
  Ordiin-Od = Odriin-Od: o mesmo nome na mesma cidade (a confirmar);
- separados, sem ligação conhecida: ITR Bank (1997) e ITI Bank-Bars (1999); Selenge CBB (1997) e SP Falcons; Erdenet Ninj
  (1997) e Khangarid; Bajangol (1999 e 2000) e New Mongol Bayangol; o Friendship Darkhan (a base militar soviética) e o
  Darkhan; os clubes antigos (Soyol, Aldar, Tengeriin Bugnuud, Ajilchin, October District, Idsskh) e os de hoje.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados de quem desistiu (2012, o
Mazaalaynuud; 2022/23, o Ulaanbaatar City; 2025/26, o SP Falcons) ficam fora, também os do ogol. Jogos: a RSSSF; o ogol
e a matriz da Wikipédia conferem. O mando: o da lista da RSSSF; nos pares com os dois jogos com o mesmo mandante na
lista (a RSSSF não diz o mando; em 1997 e 2007), o mando sai da matriz da Wikipédia quando ela bate com os placares.
Correções com prova em `coleta/mng-1/explicacoes.py` (`CONSERTA_TEXTO`, `EXTRAS`, `TABELA_RSSSF`). Classificação: a
tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, o mata-mata e depois cada fase, da última para a
primeira, e na mesma fase pelos pontos dela, o saldo e os gols pró (D-263, D-268; a fase de tabela única, pela ordem da
tabela; os números somam as fases de liga e de grupos), ou as tabelas finais dos grupos do título e de baixo (2019 e
2025/26); datas: o dia com "?" fica, com "data incerta (a página: 18/08?)" (D-246, 2003); o jogo sob o intervalo da
rodada fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228, 2010); nas edições só com o campeão ou o pódio, os clubes sem números. Pontos por vitória tirados da tabela (3 em
todas as temporadas com tabela). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (2003).

**Recado da revisão de 02/01/2027 (MNG1-001 a 003 e o código comum):** 2015, o Soyombiin Barsuud rebaixado (a 1st
League de 2016 da RSSSF o marca "[R]"); 2021/22, o BCH Lions com a marca de rebaixado e a nota (D-319: ficou pela
desistência ou exclusão do Athletic 220); 2024/25, rodada 10, o mando de 3 jogos pelo ogol e pelo Soccerway
(`explicacoes.MANDO`); 2007, a nota dos dois jogos do UB United no mesmo dia (`explicacoes.NOTA_JOGO`); 2010, o "lt" da
7ª rodada como vitória sem placar ("vit_v"); a ordem dos eliminados de grupos diferentes pela campanha toda (D-295; muda
só 2006, 7º e 8º); a grafia de letra trocada de 2003 (`explicacoes.GRAFIAS`).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (todas fecham, com as explicações de 1997 e 2008); a
tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol e contra a matriz da Wikipédia.

**Edições sem jogos:** 31 (1955, 1964, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1988, 1990, 1994, 1995, 1996, 1998, 1999, 2000, 2001, 2002).

**Resumo:** 1725 jogos, 195 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1955 |  | 0 | 0 | 0 | nenhuma | Soyol | — |
| 1964 |  | 0 | 0 | 0 | nenhuma | Khudulmur | — |
| 1966 |  | 0 | 0 | 0 | nenhuma | Khudulmur | — |
| 1967 |  | 0 | 0 | 0 | nenhuma | Tengeriin Bugnuud | — |
| 1968 |  | 0 | 0 | 0 | nenhuma | Darkhan | — |
| 1969 |  | 0 | 0 | 0 | nenhuma | Tengeriin Bugnuud | — |
| 1970 |  | 0 | 0 | 0 | nenhuma | Aldar | Khudulmur |
| 1971 |  | 0 | 0 | 0 | nenhuma | Tengeriin Bugnuud | — |
| 1972 |  | 0 | 0 | 0 | nenhuma | Khudulmur | — |
| 1973 |  | 0 | 0 | 0 | nenhuma | Tengeriin Bugnuud | — |
| 1974 |  | 0 | 0 | 0 | nenhuma | Aldar | Zamchin |
| 1975 |  | 0 | 0 | 0 | nenhuma | Tengeriin Bugnuud | — |
| 1976 |  | 0 | 0 | 0 | nenhuma | Aldar | — |
| 1978 |  | 0 | 0 | 0 | nenhuma | Zamchin | — |
| 1979 |  | 0 | 0 | 0 | nenhuma | Tengeriin Bugnuud | — |
| 1980 |  | 0 | 0 | 0 | nenhuma | Aldar | — |
| 1981 |  | 0 | 0 | 0 | nenhuma | Tengeriin Bugnuud | — |
| 1982 |  | 0 | 0 | 0 | nenhuma | Tengeriin Bugnuud | — |
| 1983 |  | 0 | 0 | 0 | nenhuma | Ajilchin | — |
| 1984 |  | 0 | 0 | 0 | nenhuma | Tengeriin Bugnuud | — |
| 1985 |  | 0 | 0 | 0 | nenhuma | Khuch | Friendship Darkhan |
| 1987 |  | 1 | 5 | 0 | RSSSF | Sükhbaatar | Khuch |
| 1988 |  | 0 | 0 | 0 | nenhuma | Sükhbaatar | — |
| 1989 |  | 1 | 1 | 0 | RSSSF | Khudulmur | Sükhbaatar |
| 1990 |  | 0 | 0 | 0 | nenhuma | Khuch | — |
| 1994 |  | 0 | 0 | 0 | nenhuma | Khuch | — |
| 1995 |  | 0 | 0 | 0 | nenhuma | Idsskh | — |
| 1996 |  | 0 | 0 | 0 | nenhuma | Erchim | Biznesijn Cengeruud |
| 1997 | 8 | 48 | 207 | 0 | RSSSF | Delger | Erchim |
| 1998 |  | 0 | 0 | 0 | nenhuma | Erchim | Delger |
| 1999 |  | 0 | 0 | 0 | nenhuma | ITI Bank-Bars | Erchim |
| 2000 |  | 0 | 0 | 0 | nenhuma | Erchim | Sonor |
| 2001 |  | 0 | 0 | 0 | nenhuma | Khangarid | Mon-Uran |
| 2002 |  | 0 | 0 | 0 | nenhuma | Erchim | Khangarid |
| 2003 | 5 | 34 | 184 | 184 | RSSSF | Khangarid | Mon-Uran |
| 2004 | 6 | 4 | 13 | 1 | RSSSF | Khangarid | Khoromkhon |
| 2005 | 5 | 4 | 17 | 1 | RSSSF | Khoromkhon | Khangarid |
| 2006 | 12 | 32 | 173 | 0 | RSSSF | — | — |
| 2007 | 9 | 78 | 359 | 2 | RSSSF | Erchim | Khangarid |
| 2008 | 8 | 60 | 288 | 4 | RSSSF | Erchim | Khoromkhon |
| 2009 | 8 | 39 | 155 | 2 | RSSSF | Ulaanbaataryn Unaganuud | Erchim |
| 2010 | 7 | 31 | 103 | 0 | RSSSF | Khangarid | Ulaanbaataryn Mazaalaynuud |
| 2011 | 8 | 62 | 202 | 1 | RSSSF | FC Ulaanbaatar | Ulaanbaataryn Unaganuud |
| 2012 | 7 | 42 | 183 | 0 | RSSSF | Erchim | Khoromkhon |
| 2013 | 7 | 49 | 185 | 0 | RSSSF | Erchim | Khangarid |
| 2014 | 7 | 46 | 173 | 0 | RSSSF | Khoromkhon | Erchim |
| 2015 | 9 | 72 | 340 | 0 | RSSSF | Erchim | FC Ulaanbaatar |
| 2016 | 10 | 90 | 375 | 0 | RSSSF | Erchim | Khangarid |
| 2017 | 10 | 90 | 264 | 0 | RSSSF | Erchim | Ulaanbaatar City |
| 2018 | 10 | 90 | 312 | 0 | RSSSF | Erchim | FC Ulaanbaatar |
| 2019 | 10 | 110 | 471 | 0 | RSSSF | Ulaanbaatar City | Erchim |
| 2020 | 10 | 90 | 393 | 0 | RSSSF | Athletic 220 | FC Ulaanbaatar |
| 2021 | 10 | 90 | 330 | 0 | RSSSF | Athletic 220 | Deren |
| 2021/22 | 10 | 90 | 370 | 0 | RSSSF | Erchim | FC Ulaanbaatar |
| 2022/23 | 9 | 108 | 573 | 0 | RSSSF | FC Ulaanbaatar | Deren |
| 2023/24 | 10 | 135 | 638 | 0 | RSSSF | SP Falcons | Khangarid |
| 2024/25 | 10 | 135 | 614 | 0 | RSSSF | SP Falcons | Khangarid |
| 2025/26 | 9 | 94 | 485 | 0 | RSSSF | FC Ulaanbaatar | Central Stallions |

## Conferência e observações, edição a edição

### 1955

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- o primeiro campeonato nacional (RSSSF: "The first national championship was apparently held in 1955"); o vice foi o time reserva do Soyol ("Soyol (2nd team)").

### 1964

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1966

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1967

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1968

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1969

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1970

- Formato: só o pódio (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- a RSSSF só tem o pódio (fonte: Novosti Mongolii, 8/8/1970).

### 1971

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1972

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1973

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1974

- Formato: só o pódio (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- a RSSSF só tem o pódio ("Top of Final Ranking"; fonte: Deutsches Sportecho, 1974).

### 1975

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1976

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1978

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1979

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1980

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1981

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1982

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1983

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1984

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1985

- Formato: só o pódio (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- a RSSSF só tem o pódio ("National Championship (biennial)"; fonte: [MB 86]).

### 1987

- Formato: só o pódio e a final (a RSSSF não tem a tabela).
- Jogos: RSSSF.
- 13 clubes; a RSSSF só tem o pódio e a final (fonte: Xinhua).

### 1988

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1989

- Formato: só o pódio e a final (a RSSSF não tem a tabela).
- Jogos: RSSSF.
- a RSSSF só tem a final (fonte: Deutsches Sportecho, 13/9/1989).

### 1990

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1994

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1995

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- o campeão foi a seleção das universidades (RSSSF: "Idsskh (Mongolian All-University Team)").

### 1996

- Formato: só o pódio (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- a primeira temporada da MFF League (liga semiprofissional); a RSSSF só tem os três primeiros.

### 1997

- Formato: primeira fase (7 clubes), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- os dois turnos vêm só nas tabelas de confrontos (sem o mando e sem a data); depois os 3 primeiros da tabela geral e o HET, que não jogou a liga (a Wikipédia: "It is not clear how they became involved at this stage"), jogaram as semifinais em ida e volta, o 3º lugar e a final.
- Delger x Erchim (sem data): mando trocado (a matriz de resultados da Wikipédia dá Delger 2-2 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente).
- Selenge CBB x Erchim (sem data): mando trocado (a matriz de resultados da Wikipédia dá Selenge CBB 4-3 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente).
- Erdenet Ninj x Erchim (sem data): mando trocado (a matriz de resultados da Wikipédia dá Erdenet Ninj 1-7 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente).
- Hurmastyn Ezed x Erchim (sem data): mando trocado (a matriz de resultados da Wikipédia dá Hurmastyn Ezed 0-8 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente).
- Erdenet Ninj x Delger (sem data): mando trocado (a matriz de resultados da Wikipédia dá Erdenet Ninj 2-5 Delger; na lista da RSSSF os dois jogos têm o Delger na frente).
- Hurmastyn Ezed x Delger (sem data): mando trocado (a matriz de resultados da Wikipédia dá Hurmastyn Ezed 0-1 Delger; na lista da RSSSF os dois jogos têm o Delger na frente).
- Erdenet Ninj x Selenge CBB (sem data): mando trocado (a matriz de resultados da Wikipédia dá Erdenet Ninj 2-3 Selenge CBB; na lista da RSSSF os dois jogos têm o Selenge CBB na frente).
- Hurmastyn Ezed x Selenge CBB (sem data): mando trocado (a matriz de resultados da Wikipédia dá Hurmastyn Ezed 1-3 Selenge CBB; na lista da RSSSF os dois jogos têm o Selenge CBB na frente).
- Udriin Od x ITR Bank (sem data): mando trocado (a matriz de resultados da Wikipédia dá Udriin Od 0-2 ITR Bank; na lista da RSSSF os dois jogos têm o ITR Bank na frente).
- Erdenet Ninj x ITR Bank (sem data): mando trocado (a matriz de resultados da Wikipédia dá Erdenet Ninj 2-2 ITR Bank; na lista da RSSSF os dois jogos têm o ITR Bank na frente).
- Hurmastyn Ezed x ITR Bank (sem data): mando trocado (a matriz de resultados da Wikipédia dá Hurmastyn Ezed 1-6 ITR Bank; na lista da RSSSF os dois jogos têm o ITR Bank na frente).
- Erdenet Ninj x Udriin Od (sem data): mando trocado (a matriz de resultados da Wikipédia dá Erdenet Ninj 2-3 Udriin Od; na lista da RSSSF os dois jogos têm o Udriin Od na frente).
- Hurmastyn Ezed x Udriin Od (sem data): mando trocado (a matriz de resultados da Wikipédia dá Hurmastyn Ezed 0-2 Udriin Od; na lista da RSSSF os dois jogos têm o Udriin Od na frente).
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata).
- correção na página da RSSSF: 1º turno, Erchim x Hurmastyn Ezed: a casa do Erchim dá 8:1 e a do Hurmastyn Ezed, 0:8; com 8-0 fecham a tabela do turno (Erchim 29-7, Hurmastyn Ezed 3-22) e a geral (52-15 e 11-37), e a matriz da Wikipédia dá 0-8.

### 1998

- Formato: só o pódio (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 1999

- Formato: só o pódio (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 2000

- Formato: só o pódio (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 2001

- Formato: só o pódio (a RSSSF não tem a tabela).
- Jogos: nenhuma.

### 2002

- Formato: só o pódio (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- a RSSSF só tem o pódio, com o 3º lugar dividido ("Third: Darchan and Mon-Uran").

### 2003

- Formato: primeira fase (5 clubes), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- a fase regular, em três turnos (12 jogos por clube), tem os jogos com os autores dos gols, sem a data e sem dizer o mando (cada par tem dois jogos com o mesmo mandante na lista).
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata).
- Artilheiro: Bajarzorig (Khangarid), 24.

### 2004

- Formato: 6 clubes; fase regular sem os jogos, semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- a RSSSF só tem o mata-mata dos 4 primeiros (6 participantes; "Erchim and Mazaalai eliminted in regular stage").
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela).

### 2005

- Formato: 5 clubes; fase regular sem os jogos, semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- a RSSSF só tem o mata-mata (5 participantes; "first round matches eliminated Kharaatsai").
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela).

### 2006

- Formato: primeira fase (3 grupos: grupo a, 4, grupo b, 4, grupo c, 4), segunda fase (2 grupos: grupo d, 4, grupo e, 4), disputa do 3º lugar, final.
- Jogos: RSSSF.
- jogada em duas fases de grupos de 4 por causa da reforma do único campo de futebol do país; a MFF não conta o título (decisão do Guilherme de 23/12/2026: sem campeão).
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase de grupos pela campanha toda (D-295), pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata).

### 2007

- Formato: primeira fase (9 clubes), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- na lista da RSSSF o 2º turno repete a ordem dos jogos do 1º, com o mesmo mandante; o mando dos pares sai da matriz de resultados da Wikipédia (que dá um jogo para cada lado), onde ela bate com os placares. A RSSSF põe dois jogos do UB United no mesmo dia, em 28/7 e em 24/8 (o UB United não joga em 1/7 nem em 25/7, e o Khangarid e o Erchim folgam em 28/7): um dos dois deve ser de outro dia, que não se sabe; ficam as datas da RSSSF.
- Cowboys x Khoromkhon (2007-07-30): mando trocado (a matriz de resultados da Wikipédia dá Cowboys 2-1 Khoromkhon; na lista da RSSSF os dois jogos têm o Khoromkhon na frente).
- Erchim x Ulaanbaataryn Unaganuud (2007-07-30): mando trocado (a matriz de resultados da Wikipédia dá Erchim 3-0 Ulaanbaataryn Unaganuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Unaganuud na frente).
- Khasiin Khulguud x Ulaanbaataryn Mazaalaynuud (2007-07-30): mando trocado (a matriz de resultados da Wikipédia dá Khasiin Khulguud 2-5 Ulaanbaataryn Mazaalaynuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Mazaalaynuud na frente).
- Kharaatsai x Khangarid (2007-07-30): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 2-5 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente).
- Ulaanbaataryn Unaganuud x Cowboys (2007-08-02): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Unaganuud 3-0 Cowboys; na lista da RSSSF os dois jogos têm o Cowboys na frente).
- Ulaanbaataryn Mazaalaynuud x Erchim (2007-08-02): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Mazaalaynuud 2-2 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente).
- Kharaatsai x Khasiin Khulguud (2007-08-02): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 2-0 Khasiin Khulguud; na lista da RSSSF os dois jogos têm o Khasiin Khulguud na frente).
- UB United x Khangarid (2007-08-02): mando trocado (a matriz de resultados da Wikipédia dá UB United 1-11 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente).
- Khasiin Khulguud x UB United (2007-08-05): mando trocado (a matriz de resultados da Wikipédia dá Khasiin Khulguud 14-0 UB United; na lista da RSSSF os dois jogos têm o UB United na frente).
- Kharaatsai x Erchim (2007-08-05): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 1-1 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente).
- Khoromkhon x Khangarid (2007-08-05): mando trocado (a matriz de resultados da Wikipédia dá Khoromkhon 1-5 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente).
- Khasiin Khulguud x Khangarid (2007-08-07): mando trocado (a matriz de resultados da Wikipédia dá Khasiin Khulguud 4-1 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente).
- UB United x Erchim (2007-08-07): mando trocado (a matriz de resultados da Wikipédia dá UB United 1-15 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente).
- Kharaatsai x Cowboys (2007-08-07): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 4-3 Cowboys; na lista da RSSSF os dois jogos têm o Cowboys na frente).
- Ulaanbaataryn Unaganuud x Khoromkhon (2007-08-07): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Unaganuud 2-2 Khoromkhon; na lista da RSSSF os dois jogos têm o Khoromkhon na frente).
- Khoromkhon x Erchim (2007-08-09): mando trocado (a matriz de resultados da Wikipédia dá Khoromkhon 2-0 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente).
- Ulaanbaataryn Unaganuud x Khasiin Khulguud (2007-08-09): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Unaganuud 1-4 Khasiin Khulguud; na lista da RSSSF os dois jogos têm o Khasiin Khulguud na frente).
- Ulaanbaataryn Mazaalaynuud x Khangarid (2007-08-09): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Mazaalaynuud 3-8 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente).
- UB United x Kharaatsai (2007-08-09): mando trocado (a matriz de resultados da Wikipédia dá UB United 1-8 Kharaatsai; na lista da RSSSF os dois jogos têm o Kharaatsai na frente).
- Khoromkhon x Khasiin Khulguud (2007-08-14): mando trocado (a matriz de resultados da Wikipédia dá Khoromkhon 0-4 Khasiin Khulguud; na lista da RSSSF os dois jogos têm o Khasiin Khulguud na frente).
- Ulaanbaataryn Unaganuud x Khangarid (2007-08-14): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Unaganuud 2-2 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente).
- UB United x Ulaanbaataryn Mazaalaynuud (2007-08-14): mando trocado (a matriz de resultados da Wikipédia dá UB United 5-4 Ulaanbaataryn Mazaalaynuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Mazaalaynuud na frente).
- Cowboys x Erchim (2007-08-14): mando trocado (a matriz de resultados da Wikipédia dá Cowboys 0-5 Erchim; na lista da RSSSF os dois jogos têm o Erchim na frente).
- Ulaanbaataryn Mazaalaynuud x Khoromkhon (2007-08-17): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Mazaalaynuud 1-4 Khoromkhon; na lista da RSSSF os dois jogos têm o Khoromkhon na frente).
- Kharaatsai x Ulaanbaataryn Unaganuud (2007-08-17): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 5-1 Ulaanbaataryn Unaganuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Unaganuud na frente).
- UB United x Cowboys (2007-08-17): mando trocado (a matriz de resultados da Wikipédia dá UB United 1-7 Cowboys; na lista da RSSSF os dois jogos têm o Cowboys na frente).
- Erchim x Khangarid (2007-08-17): mando trocado (a matriz de resultados da Wikipédia dá Erchim 1-1 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente).
- Khoromkhon x Kharaatsai (2007-08-21): mando trocado (a matriz de resultados da Wikipédia dá Khoromkhon 5-3 Kharaatsai; na lista da RSSSF os dois jogos têm o Kharaatsai na frente).
- Ulaanbaataryn Mazaalaynuud x Ulaanbaataryn Unaganuud (2007-07-25): mando trocado (a matriz de resultados da Wikipédia dá Ulaanbaataryn Mazaalaynuud 1-3 Ulaanbaataryn Unaganuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Unaganuud na frente).
- Cowboys x Khangarid (2007-08-21): mando trocado (a matriz de resultados da Wikipédia dá Cowboys 2-1 Khangarid; na lista da RSSSF os dois jogos têm o Khangarid na frente).
- Erchim x Khasiin Khulguud (2007-08-21): mando trocado (a matriz de resultados da Wikipédia dá Erchim 1-0 Khasiin Khulguud; na lista da RSSSF os dois jogos têm o Khasiin Khulguud na frente).
- Cowboys x Khasiin Khulguud (2007-08-24): mando trocado (a matriz de resultados da Wikipédia dá Cowboys 0-3 Khasiin Khulguud; na lista da RSSSF os dois jogos têm o Khasiin Khulguud na frente).
- UB United x Ulaanbaataryn Unaganuud (2007-08-24): mando trocado (a matriz de resultados da Wikipédia dá UB United 0-10 Ulaanbaataryn Unaganuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Unaganuud na frente).
- Kharaatsai x Ulaanbaataryn Mazaalaynuud (2007-08-24): mando trocado (a matriz de resultados da Wikipédia dá Kharaatsai 2-4 Ulaanbaataryn Mazaalaynuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Mazaalaynuud na frente).
- UB United x Khoromkhon (2007-08-24): mando trocado (a matriz de resultados da Wikipédia dá UB United 1-6 Khoromkhon; na lista da RSSSF os dois jogos têm o Khoromkhon na frente).
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata).

### 2008

- Formato: primeira fase (8 clubes), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- na lista da RSSSF o 2º turno repete a ordem dos jogos do 1º, com o mesmo mandante, e não há outra fonte com o mando (nem matriz na Wikipédia, nem o ogol): fica o mando da lista.
- a tabela da RSSSF dá 10 pontos ao Ulaanbaataryn Unaganuud com 4 vitórias, 1 empate e 9 derrotas (seriam 13) e 9 ao Ulaanbaataryn Mazaalaynuud com 1-3-10 (seriam 6); os jogos fecham com as vitórias, os empates e os gols da tabela, e a Wikipédia copia com "-3 points?" e "+3 points?". Os 3 pontos passariam do 3-1 do Ulaanbaataryn Unaganuud sobre o Mazaalaynuud (12ª rodada) se o jogo tivesse sido dado ao Mazaalaynuud, mas nenhuma fonte diz isso: fica o número da RSSSF, sem explicação (não muda o mata-mata: os dois ficaram fora dos 4 primeiros). As notas "[31-25?]" e "[41-51?]" da RSSSF põem em dúvida os gols do Khoromkhon e do Ulaanbaataryn Unaganuud; os jogos dão os números da tabela (32-25 e 40-51).
- Ulaanbaataryn Unaganuud: -3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- Ulaanbaataryn Mazaalaynuud: +3 ponto(s) nas tabelas da RSSSF (punição ou bônus).
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata).

### 2009

- Formato: primeira fase (8 clubes), segunda fase (2 grupos: grupo a, 3, grupo b, 3), semifinais, disputa do 5º lugar, disputa do 3º lugar, final.
- Jogos: RSSSF.
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, 5º e 6º pela disputa do 5º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase de grupos pela campanha toda (D-295), pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata).
- correção na página da RSSSF: 1ª fase, 6ª rodada: a RSSSF dá ao Erchim x Khangarid a data de 1/8, mas os dois jogaram nesse dia pela 4ª rodada (Khangarid 2-5 Selenge Press e Erchim 2-5 Khasiin Khulguud) e os outros jogos da 6ª rodada são de 8 a 10/8: a data está errada (talvez 11/8) e o jogo fica sem a data.

### 2010

- Formato: primeira fase (7 clubes), segunda fase (2 grupos: grupo a, 3, grupo b, 3), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- um jogo da 7ª rodada só com o vencedor ("Ulaanbaatar DS   lt  Erchim"; a tabela: "missing goals rd 7"): fica sem placar, e a tabela conta a vitória do Erchim sem os gols.
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase de grupos pela campanha toda (D-295), pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata).

### 2011

- Formato: primeira fase (8 clubes), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- o FC Ulaanbaatar, recém-admitido, ganhou a final na prorrogação.
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata).
- ogol: 61 placares iguais, 0 diferentes.

### 2012

- Formato: pontos corridos, 7 clubes.
- Jogos: RSSSF.
- o Ulaanbaataryn Mazaalaynuud desistiu depois do primeiro turno e os jogos dele foram anulados (RSSSF: "withdrew after first half of season; all results annulled"): fica fora da tabela e dos jogos.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 38 placares iguais, 4 diferentes.
- Diferenças: 2012-06-30 Erchim 0-1 Khoromkhon (ogol 1-1); 2012-07-01 Erchim 3-0 SP Falcons (ogol 7-1); 2012-08-11 Khoromkhon 1-1 Erchim (ogol 1-0); 2012-08-12 SP Falcons 1-7 Erchim (ogol 0-3).

### 2013

- Formato: primeira fase (7 clubes), disputa da 4ª vaga, semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata).
- ogol: 35 placares iguais, 3 diferentes.
- Diferenças: 2013-08-14 SP Falcons 3-1 Ulaanbaataryn Unaganuud (ogol 1-0); 2013-08-16 Ulaanbaataryn Unaganuud 0-4 Erchim (ogol 3-1); 2013-08-17 Khangarid 3-2 FC Ulaanbaatar (ogol 0-4).

### 2014

- Formato: primeira fase (7 clubes), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- Erchim x Ulaanbaataryn Unaganuud (2014-08-22): mando trocado (a matriz de resultados da Wikipédia dá Erchim 2-1 Ulaanbaataryn Unaganuud; na lista da RSSSF os dois jogos têm o Ulaanbaataryn Unaganuud na frente).
- classificação: 1º e 2º pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira (a fase alcançada), e na mesma fase pelos pontos dela, pelo saldo e pelos gols pró (a fase de tabela única, pela ordem da tabela); os números somam as tabelas das fases de liga e de grupos (sem o mata-mata).
- ogol: 45 placares iguais, 0 diferentes.

### 2015

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 72 placares iguais, 0 diferentes.
- Wikipédia: 68 placares iguais, 0 diferentes.

### 2016

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- Wikipédia: 90 placares iguais, 0 diferentes.

### 2017

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 87 placares iguais, 3 diferentes.
- Diferenças: 2017-05-31 Khoromkhon 0-1 Ulaanbaataryn Unaganuud (Wikipédia 1-1); 2017-09-23 Khangarid 1-6 FC Ulaanbaatar (Wikipédia 1-4); 2017-09-29 Khangarid 1-4 Ulaanbaatar City (Wikipédia 1-6).

### 2018

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 90 placares iguais, 0 diferentes.

### 2019

- Formato: primeira fase em turno e returno (10 clubes), segunda fase em dois grupos (título, 5 clubes, em turno único; de baixo, 5, em turno único), com os pontos da primeira.
- Jogos: RSSSF.
- classificação: o grupo do título (1º ao 5º) e o de baixo (6º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 110 placares iguais, 0 diferentes.

### 2020

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 90 placares iguais, 0 diferentes.

### 2021

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 89 placares iguais, 0 diferentes.

### 2021/22

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 90 placares iguais, 0 diferentes.

### 2022/23

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- três turnos (27 jogos por clube); o Ulaanbaatar City desistiu e os jogos dele foram anulados (RSSSF: "withdrew; all results annulled"; o clube fechou).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- FC Ulaanbaatar: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- Khovdyn Khuleguud: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Central Stallions: -6 ponto(s) na tabela (RSSSF; punição ou bônus).
- Erchim: -3 ponto(s) na tabela (RSSSF; punição ou bônus).
- correção na página da RSSSF: o fim da nota do jogo anulado do Ulaanbaatar City vem na coluna da direita da linha de baixo, a do BCH Lions 2-10 Tuv Buganuud: a nota volta para o jogo dela.
- ogol: 108 placares iguais, 0 diferentes.

### 2023/24

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- três turnos (27 jogos por clube); um par de clubes tem dois jogos com o mesmo mandante.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- a tabela do artigo da Wikipédia difere da da RSSSF em 4 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica.
- ogol: 133 placares iguais, 1 diferentes.
- Diferenças: 2024-06-21 Khangarid 3-0 Bavarians (ogol 11-0); tabela RSSSF x Wikipédia, SP Falcons: 27 21-2-4 88-19 x 27 21-2-4 85-18; tabela RSSSF x Wikipédia, FC Ulaanbaatar: 27 15-1-11 70-40 x 27 15-1-11 69-37; tabela RSSSF x Wikipédia, Khoromkhon: 27 14-1-12 69-66 x 27 14-1-12 70-66; tabela RSSSF x Wikipédia, Erchim: 27 11-7-9 72-70 x 27 11-7-9 72-71.

### 2024/25

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- três turnos (27 jogos por clube); a liga parou depois da eleição da MFF de 28/4/2025 e voltou cinco semanas depois (RSSSF); o Tuv Azarganuud x Khangarid foi abandonado aos 10 minutos e dado 0-4.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- SP Falcons x FC Ulaanbaatar (2025-03-15): mando pelo ogol e pelo Soccerway (a lista da RSSSF dá o outro).
- Khoromkhon x Brera Ilch (2025-03-15): mando pelo ogol e pelo Soccerway (a lista da RSSSF dá o outro).
- Khovdyn Khuleguud x Khangarid (2025-03-16): mando pelo ogol e pelo Soccerway (a lista da RSSSF dá o outro).
- a tabela do artigo da Wikipédia difere da da RSSSF em 1 clube(s) (quase sempre 1 ou 2 gols); a da RSSSF fecha com os jogos (RSSSF) e fica.
- correção na página da RSSSF: a nota do jogo dado Tuv Azarganuud x Khangarid continua na coluna da direita das três linhas de baixo (a da data de 14/9 e as de dois jogos): a nota volta para o jogo dela.
- ogol: 121 placares iguais, 1 diferentes.
- Diferenças: 2024-08-18 Khoromkhon 2-0 Brera Ilch (ogol 0-2); tabela RSSSF x Wikipédia, Khovdyn Khuleguud: 27 9-5-13 72-61 x 27 9-5-13 69-61.

### 2025/26

- Formato: primeira fase em turno e returno (9 clubes), segunda fase em dois grupos (título, 4 clubes, em turno e returno; de baixo, 5, em turno único), com os pontos da primeira.
- Jogos: RSSSF.
- o SP Falcons desistiu nas férias de inverno e os jogos dele foram anulados; o Erchim desistiu antes da temporada. O ogol dá o nome do Khovd Broncos (o Khovdyn Khuleguud, código 259894) a vários jogos do Khovd Western: esses jogos não conferem.
- classificação: o grupo do título (1º ao 4º) e o de baixo (5º ao 9º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 62 placares iguais, 1 diferentes.
- Diferenças: 2026-06-28 Ulaangom City 3-3 Khovdyn Khuleguud (ogol 0-0).
