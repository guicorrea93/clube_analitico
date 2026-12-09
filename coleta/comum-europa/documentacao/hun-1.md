# Campeonato Húngaro (`hun-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/hun-1/pacote/` e do importador `coleta/hun-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/hun-1.md`.

## 1. O que temos

- **Edições:** 124, de 1901 a 2025/26.
- **Jogos:** 23938; **gols:** 75637; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 115; **artilheiros:** 124 temporadas com artilheiro (135 linhas, com empates).
- **Classificação final:** 124 temporadas; **rodada a rodada:** 24 temporadas.
- **Tabelas publicadas guardadas para conferência:** 3345 linhas, de 237 tabelas.
- **Observação da competição:** Os 124 títulos que a federação (MLSZ) reconhece, desde 1901: o campeonato de Budapeste até 1925/26 (com as finais contra os campeões do interior), a liga profissional desde 1926/27 e a Nemzeti Bajnokság I desde 1935/36, com os campeonatos da guerra (1916/17 a 1918/19) e os de ano civil (1945, 1950 a 1957, 1963 a 1970). Não inclui 1914, 1915 (não oficiais), 1944 e 1956 (abandonados).

## 2. Fontes e regras

**Fontes:**

- Wikipédia (en): matriz de resultados de cada temporada (base dos jogos até 1999/00 e em 2000/01 e 2001/02, cujas fases o ogol não separa), tabelas (ordem oficial, punições) e confrontos de colocação de 1970;
- ogol (zerozero): base dos jogos desde 2002/03, com data, hora e rodada; datas de 2000/01 e 2001/02; calendários em `data/cache/ogol-hun-1/`;
- RSSSF: tabelas de todas as temporadas (páginas por década, honghist1900 a honghist1980, e a de cada temporada desde 1992/93), a fase nacional da era amadora, lista de campeões e de artilheiros.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Quando os jogos da matriz não fecham e as duas tabelas concordam entre si, a classificação final fica com os números publicados (observação na linha); um placar invertido na matriz só é corrigido quando, com isso, os dois clubes fecham com as duas tabelas. W.O. ("+:-" na matriz): 3-0 para o vencedor, sem gols nas tabelas (`awd`). Pontos 2-1-0; 3-1-0 em 1988/89 (com o empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor), em 1989/90 e desde 1994/95. Rebaixado = clube que não está na 1ª divisão na temporada seguinte. Era amadora (1901 a 1925/26): a liga de Budapeste; a fase nacional contra os campeões do interior (1908/09, 1922/23 a 1925/26, pela RSSSF, sem data e sem mando) entra depois, fora da tabela.

**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em 62 tabelas, saldo em 59, confronto direto em 12).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 185 tabelas fecham com os jogos e 61 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1905, 1910/11, 1916/17, 1918/19, 1932/33, 1936/37, 1938/39, 1942/43, 1943/44, 1947/48, 1952, 1967, 1971/72, 1972/73, 1983/84, 1985/86, 1988/89, 1991/92, 1992/93, 1993/94, 1996/97, 1999/00, 2023/24.
- Temporadas com alguma tabela divergente: 1902, 1905, 1910/11, 1916/17, 1918/19, 1924/25, 1932/33, 1935/36, 1936/37, 1938/39, 1942/43, 1943/44, 1945/46, 1947/48, 1950, 1952, 1959/60, 1960/61, 1963, 1965, 1967, 1970, 1971/72, 1972/73, 1975/76, 1983/84, 1985/86, 1988/89, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1998/99, 1999/00, 2010/11, 2011/12, 2023/24.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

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
| 1980s | 2530 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 2649 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2221 | 99% | 83% | 78% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 2190 | 100% | 98% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1188 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1901 a 1902: 5 clubes
- 1903: 8 clubes
- 1904 a 1905: 9 clubes
- 1906/07: 8 clubes
- 1907/08: 9 clubes
- 1908/09: 10 clubes
- 1909/10: 9 clubes
- 1910/11 a 1913/14: 10 clubes
- 1916/17 a 1918/19: 12 clubes
- 1919/20: 15 clubes
- 1920/21: 13 clubes
- 1921/22: 12 clubes
- 1922/23 a 1923/24: 13 clubes
- 1924/25 a 1925/26: 18 clubes
- 1926/27: 10 clubes
- 1927/28 a 1934/35: 12 clubes
- 1935/36 a 1940/41: 14 clubes
- 1941/42 a 1943/44: 16 clubes
- 1945: 12 clubes
- 1945/46: 29 clubes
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
- 1970: Primeira fase (grupos, pontos_corridos); Play-off de colocação (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2000/01: Primeira fase (grupos, pontos_corridos); Segunda fase (grupos, pontos_corridos)
- 2001/02: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2002/03: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2003/04: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, média de gols (goal average): 61 temporadas
- pontos, saldo de gols: 55 temporadas
- pontos, confronto direto, saldo de gols: 11 temporadas
- jogo único; empate, jogo extra: 10 temporadas
- pontos, saldo de gols; pontos acumulados com a fase regular: 2 temporadas
- soma dos placares; empate, jogo extra ou sorteio: 1 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1910/11: punições: 33 FC -2 pontos
- 1935/36: punições: Miskolci AK -2 pontos
- 1958/59: punições: Haladás -2 pontos
- 1970/71: punições: Újpest +8 pontos; Ferencváros +8 pontos; Vasas +6 pontos; Honvéd +7 pontos; MTK +7 pontos; Csepel +6 pontos; Salgótarján +2 pontos; Tatabánya +4 pontos; Győri ETO +1 pontos; Videoton +3 pontos; Pécsi MFC +5 pontos; Diósgyőr +5 pontos; Haladás +3 pontos; Komló +2 pontos; Dunaújváros FC +4 pontos; Szegedi EAC +1 pontos
- 1971/72: punições: Ferencváros -2 pontos; MTK -2 pontos; Vörös Meteor -2 pontos
- 1988/89: empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)
- 1994/95: punições: Győri ETO -3 pontos
- 1995/96: punições: Pécsi MFC -3 pontos
- 2000/01: punições: Ferencváros +4 pontos; Dunaújváros FC +5 pontos; Vasas +4 pontos; Újpest +5 pontos; Győri ETO +2 pontos; MTK +6 pontos; Honvéd +1 pontos; Videoton +2 pontos; Sopron +3 pontos; Zalaegerszeg +1 pontos; Debrecen +3 pontos; Tatabánya +6 pontos
- 2001/02: punições: Dunaújváros FC -6 pontos; pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2002/03: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
- 2003/04: pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)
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

**Rebaixamentos:** 277 no total; quem mais caiu: Haladás (13), Diósgyőr (11), Szegedi EAC (10), Debrecen (8), Törekvés (7).

**Punições em pontos:**

- 1910/11: 33 FC -2
- 1935/36: Miskolci AK -2
- 1945/46: Újpest -36
- 1945/46: Vasas -30
- 1945/46: Csepel -25
- 1945/46: Szegedi AK -31
- 1945/46: Ferencváros -36
- 1945/46: MTK -30
- 1945/46: Debrecen -26
- 1945/46: Szentlőrinci AC -22
- 1945/46: Honvéd -24
- 1945/46: Haladás -20
- 1945/46: Soroksár -18
- 1945/46: Dorog -15
- 1945/46: Szolnoki MÁV -18
- 1945/46: Győri ETO -21
- 1945/46: PVSK -20
- 1945/46: Zuglói SE 7
- 1945/46: Salgótarján -13
- 1945/46: Diósgyőr -20
- 1945/46: Kőbányai Barátság -17
- 1945/46: Elektromos -19
- 1958/59: Haladás -2
- 1970/71: Újpest 8
- 1970/71: Ferencváros 8
- 1970/71: Vasas 6
- 1970/71: Honvéd 7
- 1970/71: MTK 7
- 1970/71: Csepel 6
- 1970/71: Salgótarján 2
- 1970/71: Tatabánya 4
- 1970/71: Győri ETO 1
- 1970/71: Videoton 3
- 1970/71: Pécsi MFC 5
- 1970/71: Diósgyőr 5
- 1970/71: Haladás 3
- 1970/71: Komló 2
- 1970/71: Dunaújváros FC 4
- 1970/71: Szegedi EAC 1
- 1971/72: Ferencváros -2
- 1971/72: MTK -2
- 1971/72: Vörös Meteor -2
- 1988/89: Honvéd 6
- 1988/89: Ferencváros 5
- 1988/89: MTK 8
- 1988/89: Videoton 1
- 1988/89: Tatabánya 3
- 1988/89: Békéscsaba 3
- 1988/89: Vác 5
- 1988/89: Újpest 2
- 1988/89: Veszprém 6
- 1988/89: Pécsi MFC 3
- 1988/89: Siófok 4
- 1988/89: Haladás 5
- 1988/89: Vasas 2
- 1994/95: Győri ETO -3
- 1995/96: Pécsi MFC -3
- 2000/01: Ferencváros 4
- 2000/01: Dunaújváros FC 5
- 2000/01: Vasas 4
- 2000/01: Újpest 5
- 2000/01: Győri ETO 2
- 2000/01: MTK 6
- 2000/01: Honvéd 1
- 2000/01: Videoton 2
- 2000/01: Sopron 3
- 2000/01: Zalaegerszeg 1
- 2000/01: Debrecen 3
- 2000/01: Tatabánya 6
- 2004/05: MTK -1
- 2004/05: Videoton -3
- 2004/05: Békéscsaba -15
- 2006/07: Újpest -3
- 2007/08: Sopron -11
- 2011/12: Vasas -2
- 2014/15: Dunaújváros PASE -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/hun-1/importar.py`; cada uma também aparece no relatório, na temporada.

- nenhuma

## 8. O que não deu para coletar

- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; só a ficha de cada jogo no ogol.
- **Datas antes de 2000/01:** o ogol não tem os jogos (a página da edição vem vazia); a RSSSF e a Wikipédia só têm a matriz. Fonte possível: magyarfutball.hu (jogo a jogo).
- **Diferenças de um gol entre a matriz e as tabelas** em algumas temporadas antigas: as duas matrizes (Wikipédia e RSSSF) dão o mesmo placar e as duas tabelas outro; fica a matriz nos jogos e os números publicados na classificação (temporada a temporada acima).
- **Rebaixados sem a marca da Wikipédia** (Postás 1905, Phöbus 1938/39, Dorog e Soroksár 1946/47, Vörös Meteor 1973/74, SZEOL 1976/77, Gázszer 1998/99): não estão na temporada seguinte e a Wikipédia não diz por quê; ficam como rebaixados, a confirmar (fusão ou retirada viram "não caiu").

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem autores dos gols e cartões (a ESPN e o football-data não têm a liga) e sem datas antes de 2000/01 (o ogol só tem os jogos desde então; a RSSSF e a Wikipédia só têm a matriz). Fonte possível: magyarfutball.hu, jogo a jogo.
- Em algumas temporadas antigas a matriz (a mesma na Wikipédia e na RSSSF) não fecha com as tabelas, que concordam entre si, por um gol: fica a matriz nos jogos e os números publicados na classificação (observação na linha).
- Fase nacional da era amadora (1908/09, 1922/23 a 1925/26) pela RSSSF, sem data e sem mando.
- Rebaixados sem a marca da Wikipédia (Postás 1905, Phöbus 1938/39, Dorog e Soroksár 1946/47, Vörös Meteor 1973/74, SZEOL 1976/77, Gázszer 1998/99): a confirmar se foi fusão ou retirada.
- Fora do escopo (decisão do Guilherme, 09/12/2026): 1914 e 1915 (não oficiais), 1944 e 1956 (abandonados), os campeonatos regionais do interior antes de 1926 e 2026/27 (em andamento).

**Com o agente de revisão:** decisões da coleta que ele confere.

- Identidade pelos links da Wikipédia, com três exceções: o artigo do Dunaújváros PASE (1998) usado para o clube de 1952 (Dunaferr) em 1969, 1977/78 e de 1998/99 a 2002/03; o "MOGÜRT" de 1947/48 ligado à fábrica Ikarus na matriz (fica o FőTAXI da tabela); "FC Nagykanizsa" e "Nagykanizsai Olajbányász" num cadastro (o mesmo time em 1994/95). Clubes das regiões anexadas (1938-1944) com o país de hoje; o Kassai AC é o VSS Košice do tch-1.
- W.O. ("+:-" na matriz da Wikipédia): 3-0 para o vencedor, sem gols nas tabelas. Placar invertido na matriz só quando os dois clubes passam a fechar com as duas tabelas (2 jogos).
- 2000/01 e 2001/02: base na matriz da Wikipédia (o ogol não separa as fases), com as datas do ogol pelo par e o placar; 1945/46 e 1970: fases pelas tabelas da Wikipédia (grupos, grupo do título e de rebaixamento, confrontos de colocação de 1970).
- Era amadora: a fase nacional entra inteira em 1924/25 e 1925/26 (o torneio com os campeões regionais), com os clubes do interior no fim da classificação.

## 10. Arquivos

- Código: `coleta/hun-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_hun.py`.
- Fontes baixadas: `data/coleta/hun-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-hun-1/`.
- Pacote: `data/coleta/hun-1/pacote/`; relatório: `docs/coleta/hun-1.md`.
- Refazer do zero: `python coleta/hun-1/baixar.py ...` (ver o docstring), `python coleta/hun-1/importar.py`, `python coleta/comum-europa/testar_carga.py hun-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

