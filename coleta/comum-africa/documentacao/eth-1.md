# Campeonato Etíope (`eth-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/eth-1/pacote/`, do código `coleta/eth-1/` e do relatório `docs/coleta/eth-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 80, de 1944 a 2025/26; 48 sem jogos.
- **Jogos:** 5175 (5119 com placar); **gols:** 11356; **gols com autor:** 6 (0%); **cartões:** 0.
- **Clubes:** 75; **artilheiros:** 4 edições com artilheiro (4 linhas, com empates).
- **Classificação final:** 80 edições; **tabelas publicadas guardadas para conferência:** 399 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional da Etiópia (National Championship de 1944 a 1997, entre os campeões regionais; National League e Premier League desde 1997/98) de 1944 a 2025/26, como a lista de campeões da RSSSF: 79 campeões e a 2019/20 anulada pela Covid-19. 1945 a 1947 não houve; as ligas regionais da ocupação italiana e o campeonato de Shoa ficam de fora. Os clubes de Asmara e da Eritreia levam o país Eritreia.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Etiópia (eth-1): de 1944 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o "National
Championship" de 1944 a 1997 (os playoffs entre os campeões regionais) e a National League / Premier League desde
1997/98, como a lista da RSSSF (tablese/ethichamp.html, "Number of Titles (79; national league titles (28; since
1998)...)") e as Wikipédias en, fr e pt: 80 edições, 79 com campeão e a 2019/20 sem campeão (anulada pela Covid-19, com a
tabela da interrupção). Decisões do Guilherme (23/12, opção A):
- começa em 1944 (a contagem de 79 títulos da RSSSF e das Wikipédias); 1945 a 1947 não houve competição;
- as ligas regionais da ocupação italiana (1938/39 e 1939/40) e o campeonato de Shoa (Addis Abeba) ficam de fora;
- os clubes de Asmara e da Eritreia (Key Baher, Hamassien/GS Asmara, Tele SC, Akale Guzay/Embassoyra) têm país Eritreia
  (ERI), como a yug-1 faz com os da Sérvia e da Croácia (clubes_eth.PAIS);
- 2019/20 entra sem campeão, com a tabela da interrupção e os 136 jogos;
- 1991, 1992 e 2006/07 (abandonadas, com o título dado pela federação ao líder) entram com o campeão; em 2006/07 também
  os jogos e a tabela da interrupção;
- 2007/08 (a cisão: a liga de 25 clubes depois da readmissão dos 11 que tinham saído) entra com o St. George campeão, a
  tabela final da RSSSF (só com o saldo) e os poucos jogos conhecidos, marcada como incompleta;
- 2005/06 entra com os jogos reportados e a "Top Final Table" (St. George 56, Coffee 52) como classificação parcial;
- rótulos como as páginas da RSSSF: ano civil de 1944 a 1997 (o 1948 como na lista, embora a página diga 1947/48) e duas
  metades de 1997/98 a 2025/26 (a lista usa o ano do fim: "1998" é a 1997/98); o 1997 (o playoff) e o 1997/98 (a 1ª
  National League) são edições diferentes;
- o play-off de acesso e rebaixamento de 2020/21 fica de fora; os 3 clubes de Tigré, sem jogos, também;
- o St. George e o "Brewery" (1985, 1986 e 1990) são o mesmo clube.
Ficam de fora as copas, a Supercopa, a Copa da Cidade de Addis, a 2ª divisão e as ligas regionais; a 2026/27 (em
andamento).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (ethi44, ethi48, ethi53, ethi64, ethi72, ethi84,
ethi85, ethi88, ethi89, ethi94, ethi96, ethi97, ethi98 ... ethi09, ethi2010 ... ethi2026); de 1949 a 1996 a maioria dos
anos não tem página (só o campeão da lista). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo
depois do título da liga ("National League", "Premier League", "Ethiopia Premier League"); linha final None: a copa ou
outra competição (FIM_SEMPRE do ler_rsssf). O ogol ("Campeonato da Etiópia") tem os jogos de 2015/16 a 2018/19 e de
2020/21 a 2025/26, e as finais de 1953 e de 1997: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 80, de 1944 a 2025/26, como a lista de campeões da RSSSF (`ethichamp.html`, "Number of Titles (79; ...)") e as Wikipédias en, fr e pt: 79 com campeão e a 2019/20 sem campeão (anulada pela Covid-19). Temporadas: ano civil de 1944 a 1997 (o National Championship, os playoffs entre os campeões regionais) e duas metades de 1997/98 a 2025/26 (a National League e a Premier League); o 1997 e o 1997/98 são edições diferentes. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1944 a 1997 só alguns jogos soltos, duas tabelas e duas classificações incompletas; a temporada inteira de 1997/98 em diante, menos 2000/01, 2004/05, 2005/06 e 2007/08, incompletas, e 2010/11 e 2011/12, só com a tabela); ogol (Campeonato da Etiópia: os jogos de 2015/16 a 2018/19 e de 2020/21 a 2025/26 e as finais de 1953 e 1997, para conferir data e placar); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão; os artilheiros do en e do pt; as tabelas dos artigos de temporada em inglês, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Os clubes de Asmara e da Eritreia (Asmara Brewery, Embassoyra, Tele SC e Key Baher) levam o país ERI. Regras em `coleta/eth-1/clubes_eth.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993, 3 de 1994 em diante). Jogo com só o vencedor conhecido ("bt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 21.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 1999/00, 2001/02, 2006/07.
- **Edições sem tabela para conferir** (56): 1944, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 2000/01, 2005/06, 2007/08, 2010/11, 2011/12.
- **Edições com menos jogos que o esperado:** 2006/07 (146 de 145).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1940s | 3 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | — | 0.0 |
| 1950s | 10 | 1 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 10 | 5 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 11 | 283 | 77% | 0% | 78% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1712 | 96% | 0% | 92% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 1588 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1585 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1944: 2 clubes
- 1948 a 1952: 1 clubes
- 1953: 2 clubes
- 1954 a 1963: 1 clubes
- 1964: 4 clubes
- 1965 a 1971: 1 clubes
- 1972: 6 clubes
- 1973 a 1983: 1 clubes
- 1984: 10 clubes
- 1985 a 1993: 1 clubes
- 1994: 7 clubes
- 1995: 1 clubes
- 1996 a 1997: 4 clubes
- 1997/98: 8 clubes
- 1998/99: 10 clubes
- 1999/00: 12 clubes
- 2000/01 a 2004/05: 14 clubes
- 2005/06: 2 clubes
- 2006/07: 16 clubes
- 2007/08: 25 clubes
- 2008/09: 16 clubes
- 2009/10: 18 clubes
- 2010/11: 16 clubes
- 2011/12 a 2015/16: 14 clubes
- 2016/17 a 2019/20: 16 clubes
- 2020/21: 13 clubes
- 2021/22 a 2023/24: 16 clubes
- 2024/25: 19 clubes
- 2025/26: 20 clubes

**Pontos por vitória:**

- 1944 a 1993: 2
- 1994 a 2025/26: 3

**Nome oficial:**

- 1944 a 1997: National Championship
- 1997/98 a 1998/99: National League
- 1999/00 a 2025/26: Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1944: jogos incompletos (só os resultados que a página traz)
- 1948 a 1952: sem jogos (só o campeão)
- 1953: jogos incompletos (só os resultados que a página traz)
- 1954 a 1963: sem jogos (só o campeão)
- 1964: jogos incompletos (só os resultados que a página traz)
- 1965 a 1971: sem jogos (só o campeão)
- 1972: sem jogos (só a classificação incompleta)
- 1973 a 1983: sem jogos (só o campeão)
- 1984: sem jogos (só a tabela final)
- 1985 a 1993: sem jogos (só o campeão)
- 1994: sem jogos (só a classificação incompleta)
- 1995: sem jogos (só o campeão)
- 1996 a 1997: jogos incompletos (só os resultados que a página traz)
- 1997/98 a 1999/00: pontos corridos
- 2000/01: jogos incompletos (a página traz 151 dos 182)
- 2001/02 a 2004/05: pontos corridos
- 2005/06: jogos incompletos (só os resultados reportados)
- 2006/07: pontos corridos
- 2007/08: jogos incompletos (a página traz só uns poucos resultados)
- 2008/09 a 2009/10: pontos corridos
- 2010/11 a 2011/12: sem jogos (só a tabela final)
- 2012/13 a 2018/19: pontos corridos
- 2019/20: temporada não terminada
- 2020/21 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1996: Jogos de classificação (liga); Final (mata_mata, jogo_unico)
- 1997: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 43 edições
- RSSSF: 33 edições
- calculada com os jogos que a página traz: 4 edições

**Observações das edições:**

- 1944: o primeiro campeonato, em Addis Abeba, com 5 clubes das comunidades da capital (St. George, BMME, Fortitudo, Ararat e Olympiakos); a página só traz a final, sem o placar ("BMME bt Fortitudo")
- 1948: a página ("Ethiopia 1947/48") só traz os 3 participantes (St. George, Mechal e Key Baher) e o campeão; o Key Baher era de Asmara (a NB da lista da RSSSF, por um artigo do Ethiopian Herald de 1965)
- 1953: o primeiro campeonato entre as províncias, com os clubes de Hararghe e da Eritreia pela primeira vez; a página só traz a final
- 1964: mini-liga dos 4 campeões regionais; o jogo Tele x Gessete não tem resultado ("result not found"); o Ethio-Cement campeão pelo saldo ("won the championship on goal average")
- 1972: a página só traz a tabela final, com o saldo e sem os gols pró e contra
- 1984: a página só traz a tabela (10 clubes com 17 jogos cada; "total goal difference -5"), sem os jogos; o Ground Forces é o Mechal
- 1985: a página só traz o campeão (e ligas regionais, que ficam de fora)
- 1988: a página só traz o campeão (e ligas regionais, que ficam de fora)
- 1989: a página só traz o campeão (e ligas regionais, que ficam de fora)
- 1991: campeonato abandonado; o título foi dado ao líder, o St. George (a nota da lista da RSSSF); sem página de temporada
- 1992: campeonato abandonado; o título foi dado ao líder, o St. George (a nota da lista da RSSSF); sem página de temporada
- 1994: a página só traz a ordem da "National Super League" e os pontos do 1º, do 2º, do 3º e do 7º (o 4º e o 5º sem posição)
- 1996: a página só traz a final e o jogo do 3º lugar da "Super League Championship Cup"; a liga da Região 14 (Addis Abeba) é regional e fica de fora
- 1997: a página só traz as semifinais e a final do playoff
- 1997/98: a primeira National League (antes o título saía dos playoffs entre os campeões regionais)
- 2000/01: a tabela final da página tem erros ("6 more wins than losses (!), 2 more goals conceded than scored"; a linha do Wonji Sugar, 7 vitórias, 6 empates e 10 derrotas, soma 23 jogos e não 26): é a classificação, como a página a traz
- 2005/06: a RSSSF só traz os resultados reportados, tabelas intermediárias (uma da federação, com erro) e o topo da tabela final (St. George 56, Ethiopian Coffee 52); rebaixados o Wonji Sugar e o Air Force
- 2006/07: campeonato abandonado em junho, depois do boicote da maioria dos clubes (todos os grandes de Addis Abeba); a federação deu o título ao Awassa City; a classificação é a tabela da interrupção
- 2007/08: cisão: 11 dos 16 clubes romperam com a federação; uma liga oficial de 14 clubes começou em dezembro de 2007 e os 11 foram readmitidos em fevereiro de 2008, num total de 25; a tabela final traz os 25 com 24 jogos cada e só o saldo; os 14 primeiros ficaram na Premier League
- 2010/11: a página só traz a tabela final, sem os jogos; o Banks passou a se chamar CBE SA em dezembro de 2010
- 2011/12: a página só traz a tabela final, sem os jogos
- 2019/20: temporada anulada pela pandemia de Covid-19 (suspensa em março e anulada em 5/5/2020: "season declared void"); a classificação é a tabela da interrupção, depois de 17 rodadas
- 2020/21: os 3 clubes de Tigré (Mekelle 70 Enderta, Suhul Shire e Welwalo Adigrat University) não jogaram ("no matches fixtured") e ficam fora da tabela; o play-off de acesso e rebaixamento (6 clubes, 15 jogos, ninguém mudou de divisão) fica de fora

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Saint George: 31
- Mekelakeya: 11
- Cotton de Dire Dawa: 5
- Asmara Brewery: 4
- Tele SC: 3
- Ethio Electric: 3
- Embassoyra: 2
- Ethio-Cement: 2
- Ethiopian Coffee: 2
- Hawassa City: 2
- BMME: 1
- Key Baher: 1
- Dire Dawa Railway: 1
- Ogaden Anbassa: 1
- Omedla: 1
- Tegl Fre: 1
- Ermejachen: 1
- Dedebit: 1
- Jimma Aba Jifar: 1
- Mekelle 70 Enderta: 1
- Fasil Kenema: 1
- Commercial Bank of Ethiopia: 1
- Ethiopia Medhin: 1
- Sidama Coffee: 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1944 | BMME | Fortitudo de Addis Abeba |
| 1948 | Key Baher | — |
| 1949 | Mekelakeya | — |
| 1950 | Saint George | — |
| 1951 | Mekelakeya | — |
| 1952 | Mekelakeya | — |
| 1953 | Mekelakeya | Asmara Brewery |
| 1954 | Mekelakeya | — |
| 1955 | Asmara Brewery | — |
| 1956 | Mekelakeya | — |
| 1957 | Asmara Brewery | — |
| 1958 | Embassoyra | — |
| 1959 | Tele SC | — |
| 1960 | Cotton de Dire Dawa | — |
| 1961 | Ethio-Cement | — |
| 1962 | Cotton de Dire Dawa | — |
| 1963 | Cotton de Dire Dawa | — |
| 1964 | Ethio-Cement | Omedla |
| 1965 | Cotton de Dire Dawa | — |
| 1966 | Saint George | — |
| 1967 | Saint George | — |
| 1968 | Saint George | — |
| 1969 | Tele SC | — |
| 1970 | Tele SC | — |
| 1971 | Saint George | — |
| 1972 | Asmara Brewery | Cotton de Dire Dawa |
| 1973 | Asmara Brewery | — |
| 1974 | Embassoyra | — |
| 1975 | Saint George | — |
| 1976 | Mekelakeya | — |
| 1977 | Dire Dawa Railway | — |
| 1978 | Ogaden Anbassa | — |
| 1979 | Omedla | — |
| 1980 | Tegl Fre | — |
| 1981 | Ermejachen | — |
| 1982 | Mekelakeya | — |
| 1983 | Cotton de Dire Dawa | — |
| 1984 | Mekelakeya | Ethiopia Medhin |
| 1985 | Saint George | — |
| 1986 | Saint George | — |
| 1987 | Saint George | — |
| 1988 | Mekelakeya | — |
| 1989 | Mekelakeya | — |
| 1990 | Saint George | — |
| 1991 | Saint George | — |
| 1992 | Saint George | — |
| 1993 | Ethio Electric | — |
| 1994 | Saint George | Commercial Bank of Ethiopia |
| 1995 | Saint George | — |
| 1996 | Saint George | Dire Dawa Railway |
| 1997 | Ethiopian Coffee | Wolayta Toussa |
| 1997/98 | Ethio Electric | Ethiopia Medhin |
| 1998/99 | Saint George | Hawassa City |
| 1999/00 | Saint George | Ethio Electric |
| 2000/01 | Ethio Electric | Saint George |
| 2001/02 | Saint George | Ethiopian Coffee |
| 2002/03 | Saint George | Arba Minch City |
| 2003/04 | Hawassa City | Ethiopian Coffee |
| 2004/05 | Saint George | Trans Ethiopia |
| 2005/06 | Saint George | Ethiopian Coffee |
| 2006/07 | Hawassa City | Saint George |
| 2007/08 | Saint George | Adama City |
| 2008/09 | Saint George | Ethiopian Coffee |
| 2009/10 | Saint George | Dedebit |
| 2010/11 | Ethiopian Coffee | Saint George |
| 2011/12 | Saint George | Dedebit |
| 2012/13 | Dedebit | Saint George |
| 2013/14 | Saint George | Ethiopian Coffee |
| 2014/15 | Saint George | Dedebit |
| 2015/16 | Saint George | Ethiopian Coffee |
| 2016/17 | Saint George | Dedebit |
| 2017/18 | Jimma Aba Jifar | Saint George |
| 2018/19 | Mekelle 70 Enderta | Sidama Coffee |
| 2019/20 | — | — |
| 2020/21 | Fasil Kenema | Ethiopian Coffee |
| 2021/22 | Saint George | Fasil Kenema |
| 2022/23 | Saint George | Bahir Dar City |
| 2023/24 | Commercial Bank of Ethiopia | Mekelakeya |
| 2024/25 | Ethiopia Medhin | Ethiopian Coffee |
| 2025/26 | Sidama Coffee | Negele Arsii |

**Rebaixados marcados na classificação:** 62 em 22 edições (só onde a tabela publicada marca a queda); quem mais caiu: Arba Minch City (4), Nyala (3), Ethiopia Medhin (3), Adama City (2), Ethiopian Water Works (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2000/01: Harar City -3
- 2002/03: Dire Dawa Railway +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/eth-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **ethi96 · 19:** «Getnet Motbainor 18' 24', Tsegaye Bati 88'» → «Getnet Motbainor 18, 24, Tsegaye Bati 88»: minutos com apóstrofo e sem vírgula entre os dois gols do Getnet Motbainor
- **ethi07 · 156:** «[tba]» → «»: "[tba]" é a data a definir do jogo de baixo, não o autor do gol do jogo de cima

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2006/07 · ethi07:285:** [data = None] jogo de junho sem dia ("[Jun ?]"); ficava com a data de 20/05 dos jogos de cima

### Tabelas da página que não são da edição (`TABELAS_FORA`, 5)

- **2000/01 · ethi01:16:** pedaço da tabela final, partida pela linha do Wonji Sugar, que não soma (7 + 6 + 10 = 23 jogos, não 26); a classificação é a tabela inteira, lida como classificação da página
- **2000/01 · ethi01:29:** pedaço da tabela final, partida pela linha do Wonji Sugar, que não soma (7 + 6 + 10 = 23 jogos, não 26); a classificação é a tabela inteira, lida como classificação da página
- **2000/01 · ethi01:309:** pedaço da tabela final, partida pela linha do Wonji Sugar, que não soma (7 + 6 + 10 = 23 jogos, não 26); a classificação é a tabela inteira, lida como classificação da página
- **2000/01 · ethi01:322:** pedaço da tabela final, partida pela linha do Wonji Sugar, que não soma (7 + 6 + 10 = 23 jogos, não 26); a classificação é a tabela inteira, lida como classificação da página
- **2005/06 · ethi06:59:** tabela depois da 5ª rodada ("Table:" logo depois da rodada 5): não é a final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 24)

- **1996:** Final: os autores dos gols vêm com o minuto e o apóstrofo ("Getnet Motbainor 18' 24'"); a linha foi ajustada para ser lida (ver CONSERTA_TEXTO).
- **1999/00:** A tabela publicada não fecha consigo mesma (381 gols pró e 383 contra; a soma dos jogos dá 378): as cinco linhas que não fecham com os jogos (Ethiopian Coffee com 2 gols pró a mais; Dire Dawa Railway, Trans Ethiopia e Dire Dawa Textiles com 1 ou 2 gols contra a mais; Adama City com 1 gol pró a mais) não têm terceira fonte (não há artigo da temporada na Wikipédia nem jogos no ogol); os placares ficam como a RSSSF os dá.
- **2001/02:** Divergência que fica (sem terceira fonte): o Muger Cement tem na tabela 1 gol pró a menos e 1 contra a mais que nos jogos, e o Ethiopia Medhin o contrário; nenhum dos dois jogos entre eles (3-3 e 1-0 para o Muger) explica a diferença sem mudar o resultado.
- **2004/05:** A pesquisa dava a temporada como incompleta; a página traz os 182 jogos, e a soma fecha com a tabela final.
- **2006/07:** O jogo Air Force 7-0 Metahara Sugar (de junho, sem dia) vem depois da tabela da interrupção, que conta 18 jogos dos dois clubes: por isso as linhas do Air Force e do Metehara Sugar não fecham (19 jogos na soma). A classificação é a tabela da interrupção; o jogo fica no pacote.
- **2006/07:** O "[tba]" de 6/2 é a data a definir do jogo Trans Ethiopia x Awassa City (sem resultado), e não o autor do gol do St. George 2-1 Defence de cima (ver CONSERTA_TEXTO).
- **2009/10:** A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 2 linhas (Sidama Coffee e Harar Beer com 33 jogos, um a menos); a da RSSSF fecha com a soma dos jogos e fica.
- **2010/11:** A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 6 linhas (Mekelakeya, Adama City, Harar Beer, Trans Ethiopia, Nyala e Fincha Sugar: 1 ou 2 gols, ou um empate no lugar de uma vitória ou derrota); sem os jogos, fica a tabela da RSSSF.
- **2011/12:** A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 10 das 14 linhas (gols e, em 5 clubes, vitórias, empates ou derrotas); sem os jogos, fica a tabela da RSSSF, cujos pontos fecham com as vitórias e os empates de cada linha.
- **2012/13:** A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 6 linhas (1 ou 2 gols; o Ethiopia Medhin com 27 jogos); a da RSSSF fecha com a soma dos jogos e fica.
- **2013/14:** A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 1 linhas (o Commercial Bank of Ethiopia com 16 gols pró e 23 contra; a RSSSF: 27 e 25); a da RSSSF fecha com a soma dos jogos e fica.
- **2016/17:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Dedebit x Ethiopian Coffee e Ethiopian Coffee x Ethio Electric); fica o mando da RSSSF.
- **2016/17:** O ogol chama o Jimma Aba Coffee (o Jimma Aba Bunna, promovido em 2015/16) de "Jimma Aba Jifar", com o código 229511, o do Jimma Aba Jifar de 2017/18 em diante (o Jimma City, promovido no fim de 2016/17 e renomeado depois do acesso): os 30 jogos dele foram casados pela regra de clubes_eth.py.
- **2016/17:** Commercial Bank of Ethiopia x Dire Dawa City: a RSSSF dá 0-0 e o ogol 1-1; a soma dos jogos da RSSSF fecha com a tabela dela, e fica o 0-0.
- **2017/18:** O ogol dá a data marcada da rodada, e não a do jogo adiado ou antecipado, em 53 jogos (as "datas diferentes" abaixo, de 4 dias a alguns meses): fica a data da RSSSF.
- **2018/19:** O ogol dá a data marcada da rodada, e não a do jogo adiado ou antecipado, em 36 jogos (as "datas diferentes" abaixo, de 4 dias a alguns meses): fica a data da RSSSF.
- **2019/20:** A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 16 linhas (a tabela da Wikipédia é de depois da 12ª rodada; a da RSSSF, da interrupção, depois da 17ª); a da RSSSF fecha com a soma dos jogos e fica.
- **2021/22:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Addis Ababa City x Arba Minch City, que o ogol põe em 25/10 e a RSSSF em 24/10); fica o mando da RSSSF.
- **2021/22:** O ogol dá a data marcada da rodada, e não a do jogo adiado ou antecipado, em 36 jogos (as "datas diferentes" abaixo, de 4 dias a alguns meses): fica a data da RSSSF.
- **2022/23:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Mekelakeya x Wolkite City, que o ogol põe em 13/12 e a RSSSF em 12/12); fica o mando da RSSSF.
- **2022/23:** Em 4 jogos de junho e julho o ogol troca o Ethio Electric pelo Ethiopia Medhin (na RSSSF: Ethio Electric 1-2 Hawassa City, Fasil Kenema 0-0 Ethiopia Medhin, Sidama Coffee 1-2 Ethio Electric e Ethiopia Medhin 0-2 Hadiya Hossana): a soma dos jogos da RSSSF fecha com a tabela dela e com a da Wikipédia en; ficam os da RSSSF.
- **2023/24:** Mekelakeya x Shashemene City: a RSSSF dá 2-2 e o ogol 0-0; a soma dos jogos da RSSSF fecha com a tabela dela, e fica o 2-2.
- **2024/25:** Em 2 jogos de janeiro o ogol dá outro adversário: Welwalo Adigrat University 0-2 "Wolkite City" (na RSSSF, 0-2 Welayta Dicha, em 15/01; o Wolkite já tinha sido excluído) e Ethiopia Medhin 2-0 "Bahir Dar City" (na RSSSF, 2-0 Hawassa City, em 16/01); a soma dos jogos da RSSSF fecha com a tabela dela e com a da Wikipédia en; ficam os da RSSSF.
- **2025/26:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (os dois Mekelakeya x Negele Arsii); fica o mando da RSSSF.

### Identidade dos clubes

Regras em `coleta/eth-1/clubes_eth.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Etiópia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Saint George", "Ethiopian Coffee", "Hawassa City").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (ethichamp.html: "includes", "now called", "aka",
  "formerly"), pelas notas das páginas ("renamed", "former", "aka" nas tabelas) e pela decisão do Guilherme (23/12):
  Saint George = Brewery (os títulos de 1985, 1986 e 1990: "St. George [includes Brewery]"; decisão do Guilherme) = Kedus
  Giorgis; Mekelakeya = Army = Mechal = Ground Forces = Defence ("Mechal [includes Army; now called Mekelakeya]";
  "Mekelakeya aka Defence, formerly Mechal", 2005/06; "Ground Forces (Mechal)", 1984); Ethio Electric = Mebrat Hail =
  EELPA = EEPCO ("Mebrat Hail (aka EEPCO, formerly EELPA)"; "EELPA ... renamed EEPCO", 1999/00); Ethiopian Coffee =
  Ethio-Bunna = Ethiopian Bunna = Bunna Gebeya ("Ethio-Bunna (aka Coffee)"); Ethiopia Medhin = Insurance = Medhin
  ("Ethiopia Medhin [aka Insurance]"); Commercial Bank of Ethiopia = Banks = Bankoch = CBE ("Banks SC were renamed CBE SA",
  2010/11); Hawassa City = Awassa City = Awassa Kenema; Dire Dawa Railway = Medr Babur ("Medr Babur (Dire Dawa; aka
  Railway)"; "Dire Dawa Railway [aka Dire Dawa Medr Babur]", 1998/99); Dire Dawa Textiles = Dire Dawa Cherka Cherk;
  Kombolcha Textile = Kombelcha Cherka Cherk; Jimma Aba Jifar = Jimma City ("after promotion, Jimma City were renamed
  Jimma Aba Jifar", 2016/17); Midre Genet Shire = Suhul Shire ("Suhul Shire were renamed Midre Genet Shire", 2025/26);
  Nyala = Lideta Nyala; Sidama Coffee = Sidama Bunna; Fasil Kenema = Fasil City; Arba Minch City = Arba Minch Textile
  (promovido em 2010/11 como "Arba Minch Textile" e na 1ª divisão de 2011/12 como "Arba Minch City [aka Arba Minch
  Kenema]").
- Clubes da Eritreia (decisão do Guilherme, 23/12: país ERI, como a yug-1 com os da Sérvia e da Croácia; ainda não há
  pacote eri-1, que terá de usar os mesmos nomes de exibição): Asmara Brewery = Hamassien = GS Asmara = "Asmara" (1972)
  ("GS Asmara [includes Hamassien] [now in Eritrea]"; a Wikipédia en: "Asmara Brewery FC"); Embassoyra = Akale Guzay
  ("Embassoyra (Eritrea) [includes Akale Guzay] [now in Eritrea]"); Tele SC; Key Baher (aka Red Sea, o campeão de 1948:
  a NB da lista diz que era de Asmara).
- Juntados sem nota explícita, pela grafia e pela cidade (pendência para a revisão): o "Police" de 1984 com o Omedla (a
  lista de 1989 chama o clube de "Omedla Police"); o "Woldya City" de 2014/15 com o Woldia SC (2016/17 e 2017/18); o
  "Banks" de 1994 com o Commercial Bank of Ethiopia; o "Air Force" de 1984 com o Air Force de Debre Zeit.
- Separados: o Addis Abeba Police (2007/08) e o Omedla; o Cotton de Dire Dawa (os títulos de 1960 a 1983 e o "Cotton
  Company" de 1972) e o Dire Dawa Textiles (1997/98 a 1999/00); o Ethio-Cement (Dire Dawa) e o Addis Ababa Cement (1984);
  o Harar City (2000/01) e o Harar Beer; o Bahir Dar City e a Baher Dar University; o Sebeta City e o Meta Abo Brewery
  (Sebeta); o Jimma Aba Jifar e o Jimma Aba Coffee; o Welayta Dicha e o Wolayta Toussa (1997); o Ogaden Anbassa (Harar) e
  o Ambessa (1984).
- Nomes genéricos levam a cidade ou o país: "Air Force de Debre Zeit", "Fortitudo de Addis Abeba", "Cotton de Dire Dawa",
  "Southern Police de Hawassa", "Addis Abeba Police", "Textiles (Etiópia)" (o 3º de 1994, sem cidade na página).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1938/39 e 1939/40 (ligas regionais italianas), 1945 a 1947 (sem competição), o campeonato de Shoa, as ligas regionais das páginas (Addis Abeba, Asmara, Tigré...), o play-off de acesso e rebaixamento de 2020/21, a 2026/27 (em andamento), as copas, a Supercopa, a Copa da Cidade de Addis Abeba e a 2ª divisão.
- **Edições sem jogos** (48): 1948, 1949, 1950, 1951, 1952, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 2010/11, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1950s, 1960s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1940s, 1950s, 1960s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1944 a 1997 pela lista de campeões da RSSSF e as poucas páginas de temporada: só o campeão em 43 anos (de 1948 a 1995; as páginas de 1948, 1985, 1988 e 1989 só trazem o campeão); alguns jogos soltos em 1944 (a final, só o vencedor), 1953 (a final), 1964 (a mini-liga dos 4 campeões regionais), 1996 (a final e o 3º lugar) e 1997 (semifinais e final); só a tabela em 1984 e a classificação incompleta em 1972 (só o saldo) e 1994 (a ordem e alguns pontos). Da National League: 2000/01 (151 dos 182 jogos), 2005/06 (os resultados reportados e o topo da tabela) e 2007/08 (18 jogos e a tabela de 25 clubes só com o saldo) incompletas; 2010/11 e 2011/12 só com a tabela. Fonte que resolveria: o arquivo da Ethiopian Football Federation ou a imprensa de Addis Abeba (Ethiopian Herald, Addis Zemen).
- Decisões do Guilherme (23/12, opção A em todas): começa em 1944 (80 edições, 79 campeões); as ligas regionais italianas (1938/39 e 1939/40) e o campeonato de Shoa fora; os clubes de Asmara e da Eritreia (Asmara Brewery = Hamassien = GS Asmara, Embassoyra = Akale Guzay, Tele SC e Key Baher) com país ERI: o futuro eri-1 terá de usar os mesmos nomes de exibição; 2019/20 sem campeão, com a tabela da interrupção; 1991, 1992 e 2006/07 com o campeão dado pela federação (em 2006/07 o Hawassa City em 1º, acima do Saint George); 2007/08 com a tabela de 25 clubes; 2005/06 com o topo da tabela; o play-off de 2020/21 e os 3 clubes de Tigré sem jogos fora; St. George = Brewery.
- Tabelas conferidas com a soma dos jogos em 24 anos (de 1997/98 a 2025/26), 21 fechando. Ficam sem terceira fonte 1999/00 (a tabela não fecha consigo mesma: 381 gols pró e 383 contra) e 2001/02 (Muger Cement e Ethiopia Medhin, 1 gol); em 2006/07 o Air Force 7-0 Metehara Sugar vem depois da tabela da interrupção. Em 2000/01 a linha do Wonji Sugar soma 23 jogos e não 26. 2004/05 está completa (a pesquisa a dava como incompleta). As tabelas da Wikipédia en de 2010/11 e 2011/12 (os anos só com a tabela) diferem da RSSSF em 6 e 10 linhas; fica a RSSSF.
- Artilheiros com duas fontes em 4 anos (2001/02, 2004/05, 2007/08 e 2011/12; COD1-009): a RSSSF dá o artilheiro em poucos anos; em 2011/12 a Wikipédia en dá 22 gols ao Adane Girma e a RSSSF e a pt, 23. Autores dos gols em 6 de 11.356 gols; cartões, nenhum.
- Identidade a conferir: Saint George = Brewery; Mekelakeya = Army = Mechal = Ground Forces = Defence; Ethio Electric = Mebrat Hail = EELPA = EEPCO; Ethiopian Coffee = Ethio-Bunna; Ethiopia Medhin = Insurance; Commercial Bank of Ethiopia = Banks = CBE; Dire Dawa Railway = Medr Babur; Jimma Aba Jifar = Jimma City (o Jimma Aba Coffee separado); Midre Genet Shire = Suhul Shire; Arba Minch City = Arba Minch Textile (promovido em 2010/11). Juntados sem nota explícita: o Police de 1984 com o Omedla, o Woldya City com o Woldia SC, o Banks de 1994 com o CBE; o 3º de 1994 ("Textiles") sem identidade, como "Textiles (Etiópia)". O ogol chama o Jimma Aba Coffee de 2016/17 de "Jimma Aba Jifar" (o mesmo código 229511: cuidado com o escudo), troca o mando em 6 jogos (2016/17, 2021/22, 2022/23 e 2025/26) e o clube em 6 jogos de 2022/23 e 2024/25.

## 10. Arquivos e comandos

Código em `coleta/eth-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato da Etiópia no ogol ("Campeonato da Etiópia", id 3445) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da Etiópia para data/coleta/eth-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Etiópia, em inglês ("Ethiopian Premier League"), em |
| `clubes_eth.py` | Identidade dos clubes da Etiópia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato da Etiópia: nomes reconhecidos e soma dos jogos x tabelas publicadas pela |
| `edicoes.py` | Edições do campeonato nacional da Etiópia (eth-1): de 1944 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional da Etiópia, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da Etiópia e grava o pacote em data/coleta/eth-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato da Etiópia: trechos das páginas da RSSSF (data/coleta/eth-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (2ª fonte do campeonato da Etiópia; a ESPN não tem a liga etíope). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/eth-1/wikipedia/en_<temporada>.txt, de |

- Fontes baixadas: `data/coleta/eth-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-eth-1/`.
- Pacote: `data/coleta/eth-1/pacote/`; relatório: `docs/coleta/eth-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/eth-1/baixar_ogol.py
python coleta/eth-1/baixar_rsssf.py
python coleta/eth-1/baixar_wikipedia.py
python coleta/eth-1/importar.py
python coleta/eth-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py eth-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

