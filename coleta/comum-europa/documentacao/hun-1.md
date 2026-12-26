# Campeonato Húngaro (`hun-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/hun-1/pacote/` e do importador `coleta/hun-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/hun-1.md`.

## 1. O que temos

- **Edições:** 124, de 1901 a 2025/26.
- **Jogos:** 24015; **gols:** 75847; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 114; **artilheiros:** 124 temporadas com artilheiro (135 linhas, com empates).
- **Classificação final:** 124 temporadas; **rodada a rodada:** 24 temporadas.
- **Tabelas publicadas guardadas para conferência:** 3363 linhas, de 237 tabelas.
- **Observação da competição:** Os 124 títulos que a federação (MLSZ) reconhece, desde 1901: o campeonato de Budapeste até 1925/26 (com as finais contra os campeões do interior), a liga profissional desde 1926/27 e a Nemzeti Bajnokság I desde 1935/36, com os campeonatos da guerra (1916/17 a 1918/19) e os de ano civil (1945, 1950 a 1957, 1963 a 1970). Não inclui 1914, 1915 (não oficiais), 1944 e 1956 (abandonados).

## 2. Fontes e regras

**Fontes:**

- Wikipédia (en): matriz de resultados de cada temporada (base dos jogos até 1999/00 e em 2000/01 e 2001/02, cujas fases o ogol não separa), tabelas (ordem oficial, punições) e confrontos de colocação de 1970;
- ogol (zerozero): base dos jogos desde 2002/03, com data, hora e rodada; datas de 2000/01 e 2001/02; calendários em `data/cache/ogol-hun-1/`;
- RSSSF: tabelas de todas as temporadas (páginas por década, honghist1900 a honghist1980, e a de cada temporada desde 1992/93), a fase nacional da era amadora, lista de campeões e de artilheiros;
- 3ª fonte nos casos que a revisão de 10/12 apontou (HUN1): magyarfutball.hu (tabelas finais oficiais e as notas de cada temporada: punições, fusões, desistências), transfermarkt (datas, mandos e os jogos do Gázszer em 1999/00) e a Wikipédia húngara (placares da matriz); cada correção fica no código com a fonte.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Quando os jogos da matriz não fecham e as duas tabelas concordam entre si, a classificação final fica com os números publicados (observação na linha); um placar invertido na matriz só é corrigido quando, com isso, os dois clubes fecham com as duas tabelas. W.O. ("+:-" na matriz): 3-0 para o vencedor, sem gols nas tabelas (`awd`). Pontos 2-1-0; 3-1-0 em 1988/89 (com o empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor), em 1989/90 e desde 1994/95. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo: fusão, extinção, desistência ou vaga vendida viram "não caiu" com o motivo (NAO_REBAIXADOS, pelas notas do magyarfutball); em 1943/44 e 1955 (a temporada seguinte foi abandonada), quem o magyarfutball dá como caído. Punição que a Wikipédia não tem só entra com a 3ª fonte (RSSSF e magyarfutball). Mando invertido no ogol: quando a matriz da Wikipédia tem o par ao contrário com o mesmo placar, vale a matriz (o transfermarkt desempata quando é preciso). Era amadora (1901 a 1925/26): a liga de Budapeste; a fase nacional contra os campeões do interior (1908/09, 1922/23 a 1925/26, pela RSSSF, sem data e sem mando) é uma fase à parte, fora dos números da liga (D-72). Temporadas com fases (1945/46 e 2000/01): a classificação é a tabela publicada da última fase (D-74); de 2001/02 a 2003/04, os grupos do título e de rebaixamento somam os pontos da fase regular.

**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em 65 tabelas, saldo em 61, confronto direto em 10).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 206 tabelas fecham com os jogos e 43 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1905, 1910/11, 1918/19, 1932/33, 1938/39, 1942/43, 1943/44, 1971/72, 1972/73, 1983/84, 1985/86, 1988/89, 1999/00.
- Temporadas com alguma tabela divergente: 1902, 1905, 1910/11, 1918/19, 1924/25, 1932/33, 1935/36, 1936/37, 1938/39, 1942/43, 1943/44, 1945/46, 1950, 1959/60, 1960/61, 1963, 1965, 1970, 1971/72, 1972/73, 1975/76, 1983/84, 1985/86, 1988/89, 1994/95, 1995/96, 1998/99, 1999/00, 2010/11, 2011/12.
- Temporadas com número de jogos diferente do turno e returno completo: 1905 (71 de 72), 1918/19 (129 de 132), 1971/72 (238 de 240), 1999/00 (291 de 306).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1900s | 512 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1910s | 963 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1920s | 1320 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 1570 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 2490 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 1642 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 1903 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 2760 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 2532 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 2649 | 1% | 0% | 1% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2296 | 100% | 56% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 2190 | 100% | 98% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1188 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1901 a 1902: 5 clubes
- 1903: 8 clubes
- 1904 a 1905: 9 clubes
- 1906/07: 8 clubes
- 1907/08 a 1909/10: 9 clubes
- 1910/11 a 1913/14: 10 clubes
- 1916/17 a 1918/19: 12 clubes
- 1919/20: 15 clubes
- 1920/21: 13 clubes
- 1921/22 a 1925/26: 12 clubes
- 1926/27: 10 clubes
- 1927/28 a 1934/35: 12 clubes
- 1935/36 a 1940/41: 14 clubes
- 1941/42 a 1943/44: 16 clubes
- 1945: 12 clubes
- 1945/46: 28 clubes
- 1946/47: 16 clubes
- 1947/48: 17 clubes
- 1948/49 a 1950: 16 clubes
- 1951 a 1955: 14 clubes
- 1957: 12 clubes
- 1957/58 a 1966: 14 clubes
- 1967 a 1973/74: 16 clubes
- 1974/75: 15 clubes
- 1975/76: 16 clubes
- 1976/77 a 1981/82: 18 clubes
- 1982/83 a 1995/96: 16 clubes
- 1996/97 a 1999/00: 18 clubes
- 2000/01: 16 clubes
- 2001/02 a 2003/04: 12 clubes
- 2004/05 a 2014/15: 16 clubes
- 2015/16 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1901 a 1987/88: 2
- 1988/89 a 1989/90: 3
- 1990/91 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1901 a 1925/26: I. osztály (campeonato de Budapeste)
- 1926/27 a 1934/35: I. osztály (liga profissional)
- 1935/36 a 2025/26: Nemzeti Bajnokság I

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1908/09: Liga (liga, pontos_corridos); Final nacional (mata_mata, jogo_unico)
- 1922/23: Liga (liga, pontos_corridos); Final nacional (mata_mata, jogo_unico)
- 1923/24: Liga (liga, pontos_corridos); Final nacional (mata_mata, jogo_unico)
- 1924/25: Liga (liga, pontos_corridos); Campeonato nacional · Quartas de final (mata_mata, jogo_unico); Campeonato nacional · Semifinal (mata_mata, jogo_unico); Final nacional (mata_mata, jogo_unico)
- 1925/26: Liga (liga, pontos_corridos); Campeonato nacional · Quartas de final (mata_mata, jogo_unico); Campeonato nacional · Semifinal (mata_mata, jogo_unico); Final nacional (mata_mata, jogo_unico)
- 1945/46: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1970: Primeira fase (grupos, pontos_corridos); Play-off de colocação (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2000/01: Primeira fase (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos)
- 2001/02: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2002/03: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2003/04: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, média de gols (goal average): 62 temporadas
- pontos, saldo de gols: 55 temporadas
- jogo único; empate, jogo extra: 9 temporadas
- pontos, confronto direto, saldo de gols: 8 temporadas
- pontos, saldo de gols; pontos acumulados com a fase regular: 4 temporadas
- pontos, média de gols (goal average); pontos acumulados com a fase regular: 2 temporadas
- soma dos placares; empate, jogo extra ou sorteio: 2 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 2 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1905: as fontes divergem: a Wikipédia dá 12 pontos ao 33 FC e o magyarfutball 10 (os dos jogos)
- 1910/11: punições: 33 FC -2 pontos
- 1912/13: as fontes divergem em um gol: Ferencváros 77-13 e Nemzeti SC 19-68 (Wikipédia e RSSSF); 77-14 e 19-67 (magyarfutball)
- 1917/18: as fontes divergem em um gol: Ferencváros 42-22 e Magyar AC 26-69 (Wikipédia e RSSSF); 41-22 e 26-68 (magyarfutball)
- 1918/19: as fontes divergem: o magyarfutball diz que não se jogaram Ferencváros x MÁVAG, Vasas x MÁVAG, Újpest x Vasas e Törekvés x BAK (com o Vasas em 5º, 22 pontos); a Wikipédia e a RSSSF contam o Újpest 0-1 Vasas (Vasas em 4º, 24 pontos)
- 1922/23: as fontes divergem em um gol: Zuglói AC 20-32 e MAFC 10-41 (Wikipédia e RSSSF); 20-31 e 10-42 (magyarfutball)
- 1935/36: punições: Miskolci AK -2 pontos
- 1958/59: punições: Haladás -2 pontos
- 1970/71: pontos de bônus pelo campeonato de primavera de 1970 (8 ao vencedor de cada grupo, de 7 a 1 aos outros, pela posição; Wikipédia) (em ajuste_pontos): Újpest 8; Ferencváros 8; Vasas 6; Honvéd 7; MTK 7; Csepel 6; Salgótarján 2; Tatabánya 4; Győri ETO 1; Videoton 3; Pécsi MFC 5; Diósgyőr 5; Haladás 3; Komló 2; Dunaújváros FC 4; Szegedi EAC 1
- 1971/72: punições: MTK -2 pontos; Vörös Meteor -2 pontos; pontos oficiais da RSSSF e do magyarfutball: Ferencváros, 36 (a Wikipédia desconta 2 pontos, que a RSSSF e o magyarfutball não descontam (só o MTK e o Vörös Meteor perderam 2))
- 1983/84: pontos oficiais da RSSSF e do magyarfutball: Honvéd, 39 (5 pontos a menos (punição) e o jogo com o Volán anulado, 0-0 sem pontos (magyarfutball; a Wikipédia não tem a punição)); Volán, 24 (o jogo com o Honvéd anulado, 0-0 sem pontos (magyarfutball)); Nyíregyháza, 23 (o jogo com o Diósgyőr anulado, 0-0 sem pontos (magyarfutball, que dá 8-8-14)); Diósgyőr, 12 (o jogo com o Nyíregyháza anulado, 0-0 sem pontos (magyarfutball, que dá 2-9-19))
- 1988/89: empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)
- 1994/95: punições: Győri ETO -3 pontos; pontos oficiais da RSSSF e do magyarfutball: SFAC Sopron, 25 (3 pontos a menos (punição; RSSSF e magyarfutball, que a Wikipédia não tem))
- 1995/96: punições: Pécsi MFC -3 pontos
- 1998/99: pontos oficiais da RSSSF e do magyarfutball: BVSC, 26 (1 ponto a menos (punição; RSSSF e magyarfutball, que a Wikipédia não tem))
- 1999/00: pontos oficiais da RSSSF e do magyarfutball: Siófok, 25 (3 pontos a menos (punição; RSSSF e magyarfutball, que a Wikipédia não tem))
- 2000/01: pontos de bônus levados da 1ª fase para a 2ª (em ajuste_pontos): Ferencváros 4; Dunaújváros FC 5; Vasas 4; Újpest 5; Győri ETO 2; MTK 6; Honvéd 1; Videoton 2; Sopron 3; Zalaegerszeg 1; Debrecen 3; Tatabánya 6
- 2001/02: Dunaújváros FC: os 6 pontos descontados foram devolvidos (RSSSF: "Dunaferr apparently had their 6 points reinstated"); os pontos da tabela já não têm o desconto
- 2004/05: punições: MTK -1 pontos; Videoton -3 pontos; Békéscsaba -15 pontos
- 2006/07: punições: Újpest -3 pontos
- 2007/08: punições: Sopron -11 pontos
- 2011/12: punições: Vasas -2 pontos
- 2014/15: punições: Dunaújváros PASE -1 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Ferencváros: 36
- MTK: 23
- Újpest: 20
- Honvéd: 14
- Debrecen: 7
- Vasas: 6
- Győri ETO: 5
- Csepel: 4
- Videoton: 3
- BTC: 2
- Nagyváradi AC: 1
- Vác: 1
- Dunaújváros FC: 1
- Zalaegerszeg: 1

**Rebaixamentos:** 263 no total; quem mais caiu: Haladás (13), Diósgyőr (12), Szegedi EAC (10), Debrecen (8), Vasas (7).

**Punições em pontos:**

- 1910/11: 33 FC -2
- 1935/36: Miskolci AK -2
- 1958/59: Haladás -2
- 1971/72: MTK -2
- 1971/72: Vörös Meteor -2
- 1994/95: Győri ETO -3
- 1995/96: Pécsi MFC -3
- 2004/05: MTK -1
- 2004/05: Videoton -3
- 2004/05: Békéscsaba -15
- 2006/07: Újpest -3
- 2007/08: Sopron -11
- 2011/12: Vasas -2
- 2014/15: Dunaújváros PASE -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/hun-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1902 · Budapesti SC:** não está em 1903, quando a 1ª divisão passou de 5 para 8 clubes; as fontes (Wikipédia, RSSSF, magyarfutball) não dizem por quê (o clube acabou em 1905, pela en.wikipedia)
- **1904 · BTC:** não se inscreveu para 1905, alegando os compromissos internacionais (magyarfutball, 1905)
- **1905 · Postás:** deixou a federação e o campeonato depois que o título de 1905 lhe foi tirado na mesa (magyarfutball, 1906/07)
- **1925/26 · BEAC:** amador: o título passou à liga profissional em 1926/27 e o clube não entrou nela (o magyarfutball não o marca como saído)
- **1925/26 · Erzsébeti TC:** amador: o título passou à liga profissional em 1926/27 e o clube não entrou nela (o magyarfutball não o marca como saído)
- **1925/26 · Törekvés:** amador: o título passou à liga profissional em 1926/27 e o clube não entrou nela (o magyarfutball não o marca como saído)
- **1938/39 · Phöbus:** 8º de 14; em 1939 o Phöbus FC virou Phöbus SE e não jogou 1939/40 (en.wikipedia; o magyarfutball não o marca como saído)
- **1939/40 · MTK:** o clube (Hungária) foi dissolvido em 1940 pelas leis antijudaicas e voltou em 1945 (o magyarfutball não o marca como saído)
- **1948/49 · Szentlőrinci AC:** fundiu-se com o Postás SE (magyarfutball)
- **1949/50 · Gamma FC:** o Teherfuvar MSE fundiu-se com o Előre SE, que por isso ficou na NB I em 1950 (magyarfutball)
- **1953 · Szegedi Honvéd:** extinto em 22/12/1953; a vaga na NB I passou ao Szegedi Haladás (magyarfutball)
- **1973/74 · Vörös Meteor:** começou 1974/75 e fundiu-se com o MTK no meio da temporada (magyarfutball)
- **1998/99 · Gázszer:** jogou 1999/00 até a 17ª rodada e vendeu a vaga ao Pécsi MFC (magyarfutball; D-70)
- **2003/04 · Siófok:** fusão: o Balaton FC (Siófok) fundiu-se com o Diósgyőri VTK, que seguiu em Miskolc como DVTK (RSSSF; D-73)
- **2005/06 · Ferencváros:** expulso da 1ª divisão: a licença de 2006/07 foi retirada em 25/07/2006, três dias antes do início da temporada, por não cumprir as exigências financeiras (RSSSF hong06: "Expelled"; o Vasas, 15º, ficou com a vaga)
- **2014/15 · Győri ETO:** não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: "Denied Licence"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)
- **2014/15 · Kecskemét:** não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: "Denied Licence"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)
- **2014/15 · Pécsi MFC:** não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: "Denied Licence"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)
- **2014/15 · Nyíregyháza:** não obteve a licença da 1ª divisão para 2015/16 (RSSSF hong2015: "Denied Licence"; a linha de queda fica abaixo do 14º: caíram o 15º e o 16º; D-18, parecer de 26/12/2026)

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **2005/06 · Vasas:** ficou com a vaga do Ferencváros, expulso sem a licença (RSSSF hong06: "Reprieved")

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **2000/01:** classificação pela tabela da 2ª fase com o bônus da 1ª (D-74); os eliminados na 1ª fase em 13º a 16º / Újpest e Győri ETO empatados com 40 pontos: a Wikipédia e a RSSSF põem o Újpest em 4º, o magyarfutball o Győri ETO; fica a ordem das duas / Debrecen (11º) caiu em campo e ficou na NB I com a licença do BKV Előre, que subiu e desistiu (magyarfutball, RSSSF); o Haladás (7º do grupo A) caiu para a 2ª fase da NB I/B e voltou no mesmo ano, por isso está em 2001/02
- **1945/46:** classificação pelos grupos finais (o do título, 1º a 10º, e o de rebaixamento, 11º a 20º, com os números publicados: os 8 jogos da 1ª fase entre os clubes do grupo mais os 10 novos), depois os eliminados na 1ª fase (11º a 14º de cada grupo regional, 21º a 28º) (D-74)

## 8. O que não deu para coletar

- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; só a ficha de cada jogo no ogol.
- **Datas antes de 2000/01:** o ogol não tem os jogos (a página da edição vem vazia); a RSSSF e a Wikipédia só têm a matriz. Fonte possível: magyarfutball.hu (jogo a jogo).
- **Diferenças de um gol entre a matriz e as tabelas** em algumas temporadas antigas: as duas matrizes (Wikipédia e RSSSF) dão o mesmo placar e as duas tabelas outro; fica a matriz nos jogos e os números publicados na classificação (temporada a temporada acima).
- **Matrizes que não fecham por um gol ou um jogo** em temporadas antigas (1905, 1910/11, 1932/33, 1938/39, 1942/43, 1943/44, 1945/46, 1972/73, 1985/86, 1999/00): sem 3ª fonte jogo a jogo, a classificação fica com os números publicados; a Wikipédia húngara (uma página por temporada) pode resolver.
- **1902 Budapesti SC:** não está em 1903 e nenhuma fonte diz por quê (fica "não caiu", com a observação).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem autores dos gols e cartões (a ESPN e o football-data não têm a liga) e sem datas antes de 2000/01 (o ogol só tem os jogos desde então; a base é a matriz da Wikipédia). Exceções: os 17 jogos do Gázszer em 1999/00 (transfermarkt) e a final de 1970. Os 16 jogos de 1998/99 e 1999/00 que a RSSSF põe sob um intervalo de datas levam 'data entre ... (a página dá só o intervalo)' (D-228). Fonte possível: magyarfutball.hu ou transfermarkt (desde 1976), jogo a jogo, e as páginas de temporada da RSSSF desde 1992/93, que trazem a data de cada rodada.
- Em algumas temporadas antigas a matriz (a mesma na Wikipédia e na RSSSF) não fecha com as tabelas, que concordam entre si, por um gol ou um jogo: fica a matriz nos jogos e os números publicados na classificação (observação na linha). Os 8 placares que a Wikipédia húngara ou o transfermarkt resolvem estão corrigidos (HUN1-009); as outras temporadas pedem a matriz da Wikipédia húngara.
- Fase nacional da era amadora (1908/09, 1922/23 a 1925/26) pela RSSSF, sem data e sem mando, fora dos números da liga (D-72): os clubes do interior jogam só essa fase e não estão na classificação.
- Diferenças entre as fontes sem 3ª fonte, anotadas na edição: 1905, 1912/13, 1917/18, 1918/19 e 1922/23 (um jogo ou um gol) e os gols do artilheiro em 1905, 1917/18 e 1933/34 (fica a RSSSF).
- Fora do escopo (decisão do Guilherme, 09/12/2026): 1914 e 1915 (não oficiais), 1944 e 1956 (abandonados), os campeonatos regionais do interior antes de 1926 e 2026/27 (em andamento).
- A hora é a local de Budapeste, pelo ogol (no horário de Brasília, convertida), desde 2004/05; de 2000/01 a 2002/03 o ogol só dá a marca de hora desconhecida e esses jogos ficam sem hora.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Identidade pelos links da Wikipédia, com três exceções: o artigo do Dunaújváros PASE (1998) usado para o clube de 1952 (Dunaferr) em 1969, 1977/78 e de 1998/99 a 2002/03; o "MOGÜRT" de 1947/48 ligado à fábrica Ikarus na matriz (fica o FőTAXI da tabela); "FC Nagykanizsa" e "Nagykanizsai Olajbányász" num cadastro (o mesmo time em 1994/95). Clubes das regiões anexadas (1938-1944) com o país de hoje; o Kassai AC é o VSS Košice do tch-1.
- Zugló (D-71): VII. Kerületi SC (1920/21-1921/22) e Zuglói AC em dois cadastros; o Zuglói MADISZ de 1945 e 1945/46 é o Zuglói SE. O SZEOL é o Szegedi EAC. 1999/00 (D-70): os 17 jogos do Gázszer com ele; a classificação com a linha oficial do Pécsi MFC; os jogos do Szeged LC, que desistiu, anulados (n/p).
- W.O. ("+:-" na matriz da Wikipédia): 3-0 para o vencedor, sem gols nas tabelas. Placar invertido na matriz só quando os dois clubes passam a fechar com as duas tabelas. Clubes com os jogos trocados na matriz (1910/11, 1916/17, 2001/02) e mando invertido no ogol (8 jogos pela matriz; 2023/24 pelo transfermarkt e pela RSSSF): corrigidos, com a observação no jogo.
- 2000/01 e 2001/02: base na matriz da Wikipédia (o ogol não separa as fases), com as datas do ogol pelo par e o placar; 1945/46 e 1970: fases pelas tabelas da Wikipédia (grupos, grupo do título e de rebaixamento, confrontos de colocação de 1970). Classificação de 1945/46 e 2000/01: a tabela publicada da última fase (D-74); de 2001/02 a 2003/04, os grupos do título e de rebaixamento (este só com clubes da NB I) somando os pontos da fase regular.
- Rebaixados: quem não está na seguinte, depois de buscar o motivo. Fusão, extinção, desistência, vaga vendida, expulsão ou falta de licença viram "não caiu" com o motivo: 19 casos, pelas notas do magyarfutball, da RSSSF e da Wikipédia. Os 5 de expulsão e licença vêm do parecer de 26/12/2026: 2005/06 Ferencváros ("Expelled") e 2014/15 Győri ETO, Kecskemét, Pécsi MFC e Nyíregyháza ("Denied Licence"). Quem ficou com a vaga na zona de queda leva "rebaixado em campo, readmitido" (2005/06 Vasas, D-18 d). Punições que a Wikipédia não tem entram só com a RSSSF e o magyarfutball (1983/84, 1994/95, 1998/99, 1999/00; 1971/72 sem o desconto do Ferencváros).
- Nomes de época (D-03, item 6 do parecer de 26/12/2026): o nome da tabela da Wikipédia em cada temporada vira "epoca:<nome>:<faixa>" no nomes_fonte pela regra comum (epocas.py). São 109 faixas em 44 clubes (BSZKRT, Kispest AC, Vörös Lobogó, Bp. Dózsa...). Ficam de fora (EPOCAS_IGNORAR) a sigla por extenso ("Budapesti AK" do BAK, "FTC", "ZTE") e o nome de hoje mais longo que o de exibição ("Debreceni VSC", "Diósgyőri VTK").

## 10. Arquivos

- Código: `coleta/hun-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_hun.py`.
- Fontes baixadas: `data/coleta/hun-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-hun-1/`.
- Pacote: `data/coleta/hun-1/pacote/`; relatório: `docs/coleta/hun-1.md`.
- Refazer do zero: `python coleta/hun-1/baixar.py ...` (ver o docstring), `python coleta/hun-1/importar.py`, `python coleta/comum-europa/testar_carga.py hun-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

