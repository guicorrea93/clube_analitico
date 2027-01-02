# Campeonato Iraniano (`irn-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/irn-1/pacote/`, do código `coleta/irn-1/` e do relatório `docs/coleta/irn-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 44, de 1970/71 a 2025/26; 11 sem jogos.
- **Jogos:** 6756 (6755 com placar); **gols:** 14960; **gols com autor:** 13468 (90%); **cartões:** 0.
- **Clubes:** 108; **artilheiros:** 21 edições com artilheiro (23 linhas, com empates).
- **Classificação final:** 44 edições; **tabelas publicadas guardadas para conferência:** 737 linhas.
- **No banco:** sim; **último commit do pacote:** 072e8456.
- **Observação da competição:** Local League (1970/71-1971/72), Takht Jamshid Cup (1973/74-1978/79), Qods League (1989/90), Azadegan League (1991/92-2000/01) e Iran Pro League (Persian Gulf Pro League; 2001/02 em diante)

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 44, de 1970/71 a 2025/26 (escopo aprovado pelo Guilherme em 02/12/2026): Local League (1970/71 e 1971/72), Takht Jamshid Cup (1973/74 a 1978/79), Qods League (1989/90), Azadegan League (1991/92 a 2000/01) e Iran Pro League (Persian Gulf Pro League, 2001/02 em diante). 1978/79 (revolução) e 2025/26 (guerra de 2026) sem campeão, com a tabela e os jogos até a parada. Sem campeonato nacional (sem edição): 1972/73, 1979/80 a 1988/89 e 1990/91. Campeão e vice: a lista da Wikipédia em inglês ("List of Iranian football champions"), igual à da RSSSF (`iranchamp.html`) nas 44 temporadas. Títulos: Persepolis 16, Esteghlal 9 (com o Taj), Pas Tehran 5, Sepahan 5, Saipa 3, Foolad 2, Esteghlal Khuzestan 1, Tractor 1.

**Fontes:** RSSSF (`data/coleta/irn-1/rsssf/`, pasta `tablesi/` do site: tabelas de todos os anos; jogos do mata-mata de 1970/71, 1971/72, 1989/90, 1992/93 e 1994/95 e da fase de liga de 1998/99 a 2024/25, menos 2010/11 e 2011/12; autores dos gols sobretudo em 2001/02 e de 2003/04 a 2005/06; público em 1999/00 e 2000/01); ogol (competição "liga-iraniana", jogos de 2005/06 a 2025/26: `data/coleta/irn-1/ogol/` e `data/cache/ogol-irn-1/`); Wikipédia em inglês (campeões e vices, 1970/71, nomes da Qods League de 1989/90 e a identidade dos clubes, em `data/coleta/irn-1/wikipedia/`). A ESPN não tem a liga.

**Clubes:** 108. Nome atual, na grafia mais comum (Esteghlal, Persepolis, Tractor, Shahr Khodro), com a cidade quando as fontes a usam para distinguir. Identidade (decisões do Guilherme, 02/12): Taj = Esteghlal; Persepolis = Piroozi; Pas Tehran ≠ Pas Hamedan (vaga vendida em 2007); Saba Battery (Tehran) ≠ Saba Qom (mudou de cidade em 2008); Esteghlal Ahvaz ≠ Esteghlal Khuzestan; Saipa continua (só mandava jogos em Karaj). Do agente, pelos artigos dos clubes: Paykan (1967), desfeito em 1970, ≠ Paykan (2000, cotas do Bahman); Esteghlal Rasht (= Taj Rasht) ≠ Damash Gilan (= Pegah Gilan, que comprou a vaga em 2002); Foolad ≠ Jonoob Ahvaz (o Foolad ocupou a vaga em 1995); Shahr Khodro = Padideh ≠ Mes Sarcheshmeh; o Paykan que passou 2008-2012 em Qazvin fica um clube só (a confirmar). Regras em `coleta/irn-1/clubes_irn.py`.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; W.O. (`wo`) sem placar. Jogos: da RSSSF até 2005/06 e do ogol de 2006/07 em diante; onde os dois discordam, fica o placar que fecha a tabela da RSSSF (e o `awd` da RSSSF vale sobre o ogol); os jogos sem placar no ogol entram pela RSSSF. Classificação: a tabela da RSSSF, com o campeão e o vice oficiais em cima; nos anos de grupos e mata-mata, pela fase alcançada (D-263): o campeão e o vice das fontes, e na mesma fase (semifinalistas, eliminados nos grupos) pelos pontos da fase de grupos, por jogo só quando os grupos têm tamanhos diferentes (D-247; fase regional de 1970/71 e 1971/72), depois saldo e gols pró; a "Final Ranking" da página vale para o 3º e o 4º de 1970/71 (D-74) (números da fase de grupos). Jogo suspenso e completado depois: um jogo só, com a data do início e a nota (D-259). Pontos por vitória tirados da tabela: 2 até 1994/95 e 3 de 1995/96 em diante; punições em `ajuste_pontos`. Rebaixado: o marcado na tabela da RSSSF. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (fora dos anos de grupos e mata-mata, em que só o mata-mata tem jogos).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 24.
- **Edições com alguma tabela divergente** (4; motivo no relatório, na edição): 1998/99, 2010/11, 2011/12, 2025/26.
- **Edições sem tabela para conferir** (16): 1970/71, 1971/72, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1989/90, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 8 | 28 | 0% | 0% | 0% | 0% | 0% | 0% | 3% | 0.0 |
| 1980s | 1 | 5 | 20% | 0% | 0% | 0% | 0% | 0% | 100% | 0.0 |
| 1990s | 9 | 431 | 99% | 0% | 98% | 0% | 0% | 11% | 15% | 0.0 |
| 2000s | 10 | 2316 | 100% | 0% | 100% | 0% | 0% | 4% | 91% | 0.0 |
| 2010s | 10 | 2598 | 100% | 0% | 100% | 0% | 0% | 0% | 100% | 0.0 |
| 2020s | 6 | 1378 | 100% | 0% | 100% | 0% | 0% | 0% | 99% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1970/71: 24 clubes
- 1971/72: 27 clubes
- 1973/74 a 1974/75: 12 clubes
- 1975/76 a 1978/79: 16 clubes
- 1989/90: 22 clubes
- 1991/92: 12 clubes
- 1992/93: 16 clubes
- 1993/94: 14 clubes
- 1994/95: 24 clubes
- 1995/96 a 1996/97: 16 clubes
- 1997/98: 15 clubes
- 1998/99: 16 clubes
- 1999/00: 14 clubes
- 2000/01: 12 clubes
- 2001/02 a 2003/04: 14 clubes
- 2004/05 a 2006/07: 16 clubes
- 2007/08 a 2012/13: 18 clubes
- 2013/14 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1970/71 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1970/71 a 1971/72: Local League <ano>
- 1973/74 a 1978/79: Takht Jamshid Cup <ano>
- 1989/90: Qods League <ano>
- 1991/92 a 2000/01: Azadegan League <ano>
- 2001/02 a 2025/26: Iran Pro League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1970/71: fase regional (4 regiões) e fase final (2 grupos de 4, semifinais e final)
- 1971/72: fase regional (4 regiões com grupos e mata-mata) e fase final de 8 em pontos corridos
- 1973/74 a 1974/75: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1975/76 a 1977/78: pontos corridos, 16 clubes (sem jogos: só a tabela final)
- 1978/79: pontos corridos, 16 clubes (sem jogos: só a tabela na parada)
- 1989/90: dois grupos, semifinais e final
- 1991/92: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1992/93: dois grupos, semifinais e final
- 1993/94: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 1994/95: dois grupos, semifinais e final
- 1995/96 a 1996/97: pontos corridos, 16 clubes (sem jogos: só a tabela final)
- 1997/98: pontos corridos, 15 clubes (sem jogos: só a tabela final)
- 1998/99: pontos corridos, 16 clubes
- 1999/00: pontos corridos, 14 clubes
- 2000/01: pontos corridos, 12 clubes
- 2001/02 a 2003/04: pontos corridos, 14 clubes
- 2004/05 a 2006/07: pontos corridos, 16 clubes
- 2007/08 a 2012/13: pontos corridos, 18 clubes
- 2013/14 a 2024/25: pontos corridos, 16 clubes
- 2025/26: pontos corridos, 16 clubes (jogos até a parada)

**Fases e grupos de cada edição com mais de uma fase:**

- 1970/71: Fase regional (grupos, 6 grupos); Fase regional - Semifinais (mata_mata, jogo_unico); Fase regional - Disputa do 3º lugar (mata_mata, jogo_unico); Fase regional - Final (mata_mata, jogo_unico); Fase final (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1971/72: Fase regional (grupos, 8 grupos); Fase regional - Semifinais (mata_mata, jogo_unico); Fase regional - Disputa do 3º lugar (mata_mata, jogo_unico); Fase regional - Final (mata_mata, jogo_unico); Fase final (liga)
- 1989/90: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1992/93: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1994/95: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, ida_volta); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 44 edições

**Observações das edições:**

- 1970/71: Local League: fase regional em 4 regiões (Kerman, Rezaeieh, Rasht e Isfahan; nas duas últimas, 2 grupos e mata-mata) e fase final em Tehran com os 2 primeiros de cada região (2 grupos de 4, semifinais e final); o Persepolis entrou na fase final no lugar do Paykan (1967), que se desfez. Semifinal Taj x Persepolis abandonada em 1-1 aos 80' (o Persepolis saiu de campo): 3-0 para o Taj; o Persepolis não jogou a disputa do 3º lugar (W.O. para o Taj Abadan). Pênaltis: a RSSSF dá 4-3 (semifinal Arya x Giv) e 3-2 (final da região C), a Wikipédia 5-4 e 4-3; ficam os da RSSSF; classificação pela fase alcançada (D-263): campeão e vice das fontes, 3º e 4º pela "Final Ranking" da página (D-74); os eliminados nos grupos da fase final pelos pontos da fase de grupos (grupos do mesmo tamanho), depois saldo e gols pró; os números são os da fase de grupos; abaixo dos 8 da fase final, os da fase regional pela fase alcançada (na mesma fase, pela campanha toda na região, grupo e mata-mata, D-295; por jogo quando os grupos têm tamanhos diferentes, D-247); Paykan (1967): +1 ponto(s) na tabela da RSSSF (punição ou bônus)
- 1971/72: Local League: fase regional em 4 regiões, cada uma com 2 grupos, semifinais, 3º lugar e final; os 2 finalistas de cada região foram à fase final de 8 em turno e returno (só a tabela); classificação: a fase final; abaixo dos 8, os da fase regional pela fase alcançada (na mesma fase, pela campanha toda na região, grupo e mata-mata, D-295; por jogo quando os grupos têm tamanhos diferentes, D-247 e D-263)
- 1973/74: Navard Ahvaz: +2 ponto(s) na tabela da RSSSF (punição ou bônus)
- 1975/76: Persepolis: -2 ponto(s) na tabela da RSSSF (punição ou bônus)
- 1978/79: temporada não concluída (sem campeão); temporada abandonada pela revolução (lista oficial: não concluída); tabela na parada, sem os gols, e sem campeão
- 1989/90: Qods League: 2 grupos de 11 em turno e returno, semifinais de ida e volta e final em jogo único; classificação pela fase alcançada (D-263): campeão e vice das fontes; os semifinalistas e os eliminados nos grupos pela campanha toda (a fase de grupos e, dos semifinalistas, a semifinal; D-295; grupos do mesmo tamanho), depois saldo e gols pró; os números são os da fase de grupos
- 1992/93: 2 grupos de 8, semifinais e final; semifinal Persepolis x Keshavarz em jogo único e Pas Tehran x Tractor em ida e volta (a RSSSF não tem os placares: 1-0 e 1-1 pelas Wikipédias en e fa); final 1-1 com o Pas nos pênaltis (5-3 pelas Wikipédias en e fa); classificação pela fase alcançada (D-263): campeão e vice das fontes; os semifinalistas e os eliminados nos grupos pela campanha toda (a fase de grupos e, dos semifinalistas, a semifinal; D-295; grupos do mesmo tamanho), depois saldo e gols pró; os números são os da fase de grupos; Vahdat Sari: +1 ponto(s) na tabela da RSSSF (punição ou bônus); Aboomoslem: -2 ponto(s) na tabela da RSSSF (punição ou bônus)
- 1993/94: a RSSSF chama a temporada de "Azadegan League 1993"
- 1994/95: 2 grupos de 12, semifinais de ida e volta e final; a semifinal Persepolis x Esteghlal (ida) foi abandonada em 2-2 aos 80' por invasão de campo e dada ao Esteghlal por 3-0; na tabela da RSSSF o Zob Ahan e o Nassaji não têm vitórias, empates e derrotas (as Wikipédias en e fa dão 6-11-5 ao Zob Ahan, que soma 23 pontos e não os 24 da RSSSF, e discordam no Nassaji: 5-6-11 na en, 3-9-10 na fa; ficam em branco); classificação pela fase alcançada (D-263): campeão e vice das fontes; os semifinalistas e os eliminados nos grupos pela campanha toda (a fase de grupos e, dos semifinalistas, a semifinal; D-295; grupos do mesmo tamanho), depois saldo e gols pró; os números são os da fase de grupos
- 1998/99: a RSSSF traz a tabela oficial e outra calculada dos resultados conhecidos (5 clubes marcados com diferença); fica a oficial; A RSSSF publica a tabela oficial e avisa que ela não fecha com os resultados ("* indicates discrepancy with results"): Persepolis, Pas Tehran, Aboomoslem, Tractor, Zob Ahan e Malavan diferem por 1 a 3 gols. Fica a oficial na classificação; os jogos são os da página. A tabela de resultados da Wikipédia en (240 jogos) dá os mesmos placares da RSSSF (só 2 com o mando trocado, ver MANDO_RSSSF): a diferença é da tabela oficial (pendência de fonte 2, 25/12/2026).
- 2005/06: Zob Ahan: -1 ponto(s) na tabela da RSSSF (punição ou bônus)
- 2006/07: 90 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); Pas Tehran: -1 ponto(s) na tabela da RSSSF (punição ou bônus)
- 2007/08: 239 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); Persepolis: -6 ponto(s) na tabela da RSSSF (punição ou bônus); Sepahan: -3 ponto(s) na tabela da RSSSF (punição ou bônus)
- 2008/09: Pas Hamedan x Mes Kerman: placar da RSSSF (o ogol dá 0-0); Esteghlal Ahvaz x Foolad: placar da RSSSF (o ogol dá 1-1); Damash Gilan x Aboomoslem: placar da RSSSF (o ogol dá 0-0); Mes Kerman x Damash Gilan: placar da RSSSF (o ogol dá 0-0); Esteghlal Ahvaz x Mes Kerman: placar da RSSSF (o ogol dá 2-0); 111 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte)
- 2009/10: Steel Azin x Esteghlal Ahvaz: placar da RSSSF (o ogol dá 1-1); 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte)
- 2010/11: Sem os jogos na RSSSF (só a tabela). Com o Shahrdari Tabriz 2-4 Paykan do transfermarkt (IRN1-005), sobram Zob Ahan (1 gol sofrido a mais) e Naft Tehran (1 gol marcado a mais); os dois jogos entre eles (2-0 e 1-2) e os demais jogos dos dois batem no ogol, no transfermarkt e nas Wikipédias en e fa (a tabela de resultados da fa bate com os 306 jogos do pacote); a tabela da Wikipédia en dá Zob Ahan 49-31 e Naft Tehran 38-44, como os jogos: o gol a mais ou a menos é da tabela da RSSSF, que fica na classificação (pendência de fonte 2, 25/12/2026).; 7 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte)
- 2011/12: Sem os jogos na RSSSF (só a tabela), os jogos deixam Damash Gilan e Persepolis com 1 gol de diferença da tabela da RSSSF. Os placares do ogol batem com os do transfermarkt e com as tabelas de resultados das Wikipédias en e fa (só o Rah Ahan 2-1 Shahrdari Tabriz sai 2-0 nas duas, e assim os dois clubes deixariam de fechar), e a tabela da Wikipédia en dá Damash Gilan 34-38 e Persepolis 50-54, como os jogos: o gol trocado é da tabela da RSSSF, que fica na classificação (pendência de fonte 2, 25/12/2026).
- 2012/13: 13 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte)
- 2013/14: Mes Kerman x Rah Ahan: placar da RSSSF (o ogol dá 2-1); 31 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); Persepolis: -1 ponto(s) na tabela da RSSSF (punição ou bônus); Esteghlal: -1 ponto(s) na tabela da RSSSF (punição ou bônus); Tractor: -1 ponto(s) na tabela da RSSSF (punição ou bônus); Malavan: -1 ponto(s) na tabela da RSSSF (punição ou bônus); Damash Gilan: -1 ponto(s) na tabela da RSSSF (punição ou bônus)
- 2014/15: 8 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte)
- 2015/16: 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte)
- 2017/18: 29 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); Shahr Khodro: -6 ponto(s) na tabela da RSSSF (punição ou bônus)
- 2018/19: Machine Sazi x Persepolis: placar da RSSSF (o ogol dá 0-3); 40 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); Esteghlal Khuzestan: -6 ponto(s) na tabela da RSSSF (punição ou bônus); sem artilheiro: a soma dos autores dá Kiros com 16 e a Wikipédia en dá Kiros e Pereira com 16 (faltam autores ou a grafia muda entre as fichas)
- 2019/20: 1 jogo(s) sem placar no ogol entraram pela RSSSF
- 2020/21: 2 jogo(s) sem placar no ogol entraram pela RSSSF; 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte)
- 2021/22: 2 jogo(s) sem placar no ogol entraram pela RSSSF; Persepolis x Mes Rafsanjan: placar da RSSSF (o ogol dá 2-1); 3 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte)
- 2022/23: 2 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte)
- 2025/26: temporada não concluída (sem campeão); temporada abandonada pela guerra de 2026 (ataques americanos e israelenses; lista oficial: não concluída); jogos e tabela até a parada, sem campeão; A tabela da RSSSF na parada conta o Chadormalou 5-1 Gol Gohar de campo (20/02/2026); o jogo foi dado por 0-3 ao Gol Gohar (transfermarkt e Wikipédia en, IRN1-003), e por isso os dois diferem da tabela. O Esteghlal x Malavan dado por 3-0 fecha com ela.; 22 jogos marcados para depois da parada (adiados no ogol) não foram jogados; 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); sem artilheiro: a soma dos autores dá Amirhossein Hosseinzadeh com 10 e a Wikipédia en dá Hosseinzadeh com 11 (faltam autores ou a grafia muda entre as fichas)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Persepolis: 16
- Esteghlal: 9
- Pas Tehran: 5
- Sepahan: 5
- Saipa: 3
- Foolad: 2
- Esteghlal Khuzestan: 1
- Tractor: 1
- Sem campeão: 1978/79, 2025/26

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1970/71 | Esteghlal | Pas Tehran |
| 1971/72 | Persepolis | Pas Tehran |
| 1973/74 | Persepolis | Esteghlal |
| 1974/75 | Esteghlal | Persepolis |
| 1975/76 | Persepolis | Homa |
| 1976/77 | Pas Tehran | Persepolis |
| 1977/78 | Pas Tehran | Persepolis |
| 1978/79 | — | — |
| 1989/90 | Esteghlal | Persepolis |
| 1991/92 | Pas Tehran | Esteghlal |
| 1992/93 | Pas Tehran | Persepolis |
| 1993/94 | Saipa | Persepolis |
| 1994/95 | Saipa | Esteghlal |
| 1995/96 | Persepolis | Bahman |
| 1996/97 | Persepolis | Bahman |
| 1997/98 | Esteghlal | Pas Tehran |
| 1998/99 | Persepolis | Esteghlal |
| 1999/00 | Persepolis | Esteghlal |
| 2000/01 | Esteghlal | Persepolis |
| 2001/02 | Persepolis | Esteghlal |
| 2002/03 | Sepahan | Pas Tehran |
| 2003/04 | Pas Tehran | Esteghlal |
| 2004/05 | Foolad | Zob Ahan |
| 2005/06 | Esteghlal | Pas Tehran |
| 2006/07 | Saipa | Esteghlal Ahvaz |
| 2007/08 | Persepolis | Sepahan |
| 2008/09 | Esteghlal | Zob Ahan |
| 2009/10 | Sepahan | Zob Ahan |
| 2010/11 | Sepahan | Esteghlal |
| 2011/12 | Sepahan | Tractor |
| 2012/13 | Esteghlal | Tractor |
| 2013/14 | Foolad | Persepolis |
| 2014/15 | Sepahan | Tractor |
| 2015/16 | Esteghlal Khuzestan | Persepolis |
| 2016/17 | Persepolis | Esteghlal |
| 2017/18 | Persepolis | Zob Ahan |
| 2018/19 | Persepolis | Sepahan |
| 2019/20 | Persepolis | Esteghlal |
| 2020/21 | Persepolis | Sepahan |
| 2021/22 | Esteghlal | Persepolis |
| 2022/23 | Persepolis | Sepahan |
| 2023/24 | Persepolis | Esteghlal |
| 2024/25 | Tractor | Sepahan |
| 2025/26 | — | — |

**Rebaixados marcados na classificação:** 95 em 34 edições (só onde a tabela publicada marca a queda); quem mais caiu: Sanat Naft (6), Paykan (5), Machine Sazi (4), Malavan (4), Tractor (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1970/71: Paykan (1967) +1
- 1973/74: Navard Ahvaz +2
- 1975/76: Persepolis -2
- 1992/93: Vahdat Sari +1
- 1992/93: Aboomoslem -2
- 2005/06: Zob Ahan -1
- 2006/07: Pas Tehran -1
- 2007/08: Persepolis -6
- 2007/08: Sepahan -3
- 2013/14: Persepolis -1
- 2013/14: Esteghlal -1
- 2013/14: Tractor -1
- 2013/14: Malavan -1
- 2013/14: Damash Gilan -1
- 2017/18: Shahr Khodro -6
- 2018/19: Esteghlal Khuzestan -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/irn-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **1977 · 1:** «7 Malavan             30» → «7.Malavan             30»: falta o ponto depois da posição na tabela da RSSSF (iran77); sem ele a linha do Malavan não é lida

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 4)

- **1999:** A RSSSF publica a tabela oficial e avisa que ela não fecha com os resultados ("* indicates discrepancy with results"): Persepolis, Pas Tehran, Aboomoslem, Tractor, Zob Ahan e Malavan diferem por 1 a 3 gols. Fica a oficial na classificação; os jogos são os da página. A tabela de resultados da Wikipédia en (240 jogos) dá os mesmos placares da RSSSF (só 2 com o mando trocado, ver MANDO_RSSSF): a diferença é da tabela oficial (pendência de fonte 2, 25/12/2026).
- **2011:** Sem os jogos na RSSSF (só a tabela). Com o Shahrdari Tabriz 2-4 Paykan do transfermarkt (IRN1-005), sobram Zob Ahan (1 gol sofrido a mais) e Naft Tehran (1 gol marcado a mais); os dois jogos entre eles (2-0 e 1-2) e os demais jogos dos dois batem no ogol, no transfermarkt e nas Wikipédias en e fa (a tabela de resultados da fa bate com os 306 jogos do pacote); a tabela da Wikipédia en dá Zob Ahan 49-31 e Naft Tehran 38-44, como os jogos: o gol a mais ou a menos é da tabela da RSSSF, que fica na classificação (pendência de fonte 2, 25/12/2026).
- **2012:** Sem os jogos na RSSSF (só a tabela), os jogos deixam Damash Gilan e Persepolis com 1 gol de diferença da tabela da RSSSF. Os placares do ogol batem com os do transfermarkt e com as tabelas de resultados das Wikipédias en e fa (só o Rah Ahan 2-1 Shahrdari Tabriz sai 2-0 nas duas, e assim os dois clubes deixariam de fechar), e a tabela da Wikipédia en dá Damash Gilan 34-38 e Persepolis 50-54, como os jogos: o gol trocado é da tabela da RSSSF, que fica na classificação (pendência de fonte 2, 25/12/2026).
- **2026:** A tabela da RSSSF na parada conta o Chadormalou 5-1 Gol Gohar de campo (20/02/2026); o jogo foi dado por 0-3 ao Gol Gohar (transfermarkt e Wikipédia en, IRN1-003), e por isso os dois diferem da tabela. O Esteghlal x Malavan dado por 3-0 fecha com ela.

### Jogos decididos fora de campo (placar oficial; o de campo no gols_texto) (`AWD`, 4)

- **2026 · Tractor · Malavan:** [gm = 3, gv = 0] jogo de 30/12/2025 (rodada 7) marcado "DA" no calendário do ogol; a página do jogo diz "Malavan FC: Derrota administrativa (3-0)"; a tabela da RSSSF na parada conta o jogo (Tractor 22 jogos, 30-12)
- **2026 · Esteghlal · Malavan:** [gm = 3, gv = 0, campo = (1, 1)] o transfermarkt (ficha do jogo 4688217) dá "Esteghlal FC - Malavan 3:0 (uncontested)" e a tabela de resultados da Wikipédia en (2025–26 Persian Gulf Pro League) dá 3-0; com ele a tabela da RSSSF na parada fecha (IRN1-003)
- **2026 · Chadormalou · Gol Gohar:** [gm = 0, gv = 3, campo = (5, 1)] o transfermarkt (ficha do jogo 4817029) dá "Chadormalu SC - Gol Gohar 0:3 (uncontested)" e a tabela de resultados da Wikipédia en (2025–26 Persian Gulf Pro League) dá 0-3; a tabela da RSSSF na parada ainda conta o 5-1 (IRN1-003)
- **2007 · Fajr Sepasi · Pas Tehran:** [gm = 0, gv = 3, campo = (0, 2)] abandonado com 0-2 no 2º tempo e dado por 0-3 ao Pas Tehran (RSSSF iran07: "Fajr-Sepasi abd Paas [abandoned at 0-2 in second half]", "0-3 Paas [apparently awarded]") (IRN1-004)

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 11)

- **2019 · 2018-10-27 · Tractor · Sanat Naft:** [mandante = Sanat Naft, visitante = Tractor, gm = 2, gv = 1, data = 2018-10-20] o ogol dá Tractor 1-2 Sanat Naft em 27/10/2018 (o Tractor mandante nos dois turnos); a RSSSF e o transfermarkt dão Sanat Naft 2-1 Tractor em 20/10/2018 (IRN1-005)
- **2011 · 2010-08-28 · Shahrdari Tabriz · Paykan:** [gm = 2, gv = 4] o ogol dá 2-3; o transfermarkt e a tabela de resultados da Wikipédia en (2010–11 Persian Gulf Cup) dão 2-4, e com ele o Shahrdari Tabriz e o Paykan fecham com a tabela da RSSSF (IRN1-005)
- **2011 · 2010-10-15 · Malavan · Zob Ahan:** [mandante = Zob Ahan, visitante = Malavan, gm = 3, gv = 0] o ogol dá Malavan x Zob Ahan com o mando trocado (o par tem o mesmo mandante nos dois turnos); o transfermarkt e a tabela de resultados da Wikipédia en (2010–11 Persian Gulf Cup) dão Zob Ahan 3-0 Malavan (IRN1-005)
- **2011 · 2011-04-01 · Zob Ahan · Malavan:** [mandante = Malavan, visitante = Zob Ahan, gm = 1, gv = 0] o ogol dá Zob Ahan x Malavan com o mando trocado (o par tem o mesmo mandante nos dois turnos); o transfermarkt e a tabela de resultados da Wikipédia en (2010–11 Persian Gulf Cup) dão Malavan 1-0 Zob Ahan (IRN1-005)
- **2011 · 2010-10-24 · Naft Tehran · Sanat Naft:** [mandante = Sanat Naft, visitante = Naft Tehran, gm = 1, gv = 0] o ogol dá Naft Tehran x Sanat Naft com o mando trocado (o par tem o mesmo mandante nos dois turnos); o transfermarkt e a tabela de resultados da Wikipédia en (2010–11 Persian Gulf Cup) dão Sanat Naft 1-0 Naft Tehran (IRN1-005)
- **2011 · 2011-04-08 · Sanat Naft · Naft Tehran:** [mandante = Naft Tehran, visitante = Sanat Naft, gm = 5, gv = 1] o ogol dá Sanat Naft x Naft Tehran com o mando trocado (o par tem o mesmo mandante nos dois turnos); o transfermarkt e a tabela de resultados da Wikipédia en (2010–11 Persian Gulf Cup) dão Naft Tehran 5-1 Sanat Naft (IRN1-005)
- **2011 · 2010-11-04 · Foolad · Malavan:** [mandante = Malavan, visitante = Foolad, gm = 1, gv = 0] o ogol dá Foolad x Malavan com o mando trocado (o par tem o mesmo mandante nos dois turnos); o transfermarkt e a tabela de resultados da Wikipédia en (2010–11 Persian Gulf Cup) dão Malavan 1-0 Foolad (IRN1-005)
- **2011 · 2011-04-22 · Malavan · Foolad:** [mandante = Foolad, visitante = Malavan, gm = 1, gv = 0] o ogol dá Malavan x Foolad com o mando trocado (o par tem o mesmo mandante nos dois turnos); o transfermarkt e a tabela de resultados da Wikipédia en (2010–11 Persian Gulf Cup) dão Foolad 1-0 Malavan (IRN1-005)
- **2011 · 2011-03-04 · Saba Qom · Steel Azin:** [mandante = Steel Azin, visitante = Saba Qom, gm = 3, gv = 1] o ogol dá Saba Qom x Steel Azin com o mando trocado (o par tem o mesmo mandante nos dois turnos); o transfermarkt e a tabela de resultados da Wikipédia en (2010–11 Persian Gulf Cup) dão Steel Azin 3-1 Saba Qom (IRN1-005)
- **2011 · 2010-10-14 · Rah Ahan · Shahrdari Tabriz:** [mandante = Shahrdari Tabriz, visitante = Rah Ahan, gm = 1, gv = 3] o ogol dá Rah Ahan 3-1 Shahrdari Tabriz (2010-10-14); o transfermarkt e a tabela de resultados da Wikipédia fa (2010/11) dão Shahrdari Tabriz 1-3 Rah Ahan, com o mando trocado; a Wikipédia en dá Shahrdari Tabriz 1-0 Rah Ahan, que não fecha com a tabela. Fica o mando do transfermarkt e da Wikipédia fa, com os placares de cada clube iguais (IRN1-005; pendência de fonte 2)
- **2011 · 2011-03-31 · Shahrdari Tabriz · Rah Ahan:** [mandante = Rah Ahan, visitante = Shahrdari Tabriz, gm = 0, gv = 1] o ogol dá Shahrdari Tabriz 1-0 Rah Ahan (2011-03-31); o transfermarkt e a tabela de resultados da Wikipédia fa (2010/11) dão Rah Ahan 0-1 Shahrdari Tabriz, com o mando trocado (a Wikipédia en também). Fica o mando do transfermarkt e da Wikipédia fa, com os placares de cada clube iguais (IRN1-005; pendência de fonte 2)

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 2)

- **2020 · Naft Tehran:** [clube = Naft Masjed Soleyman] o ogol põe o Naft Tehran (código 46162) em 2019/20 e 2020/21, mas o Naft Tehran foi desfeito em outubro de 2018 (Wikipédia, "Naft Tehran F.C."); quem jogou foi o Naft Masjed Soleyman (Wikipédia, "Naft Masjed Soleyman F.C.": Pro League de 2018/19 a 2022/23; RSSSF: "Naft MS" nos jogos e na tabela)
- **2021 · Naft Tehran:** [clube = Naft Masjed Soleyman] o ogol põe o Naft Tehran (código 46162) em 2019/20 e 2020/21, mas o Naft Tehran foi desfeito em outubro de 2018 (Wikipédia, "Naft Tehran F.C."); quem jogou foi o Naft Masjed Soleyman (Wikipédia, "Naft Masjed Soleyman F.C.": Pro League de 2018/19 a 2022/23; RSSSF: "Naft MS" nos jogos e na tabela)

### Datas que a página da RSSSF não tem (com a fonte) (`DATA_RSSSF`, 1)

- **2005 · 2005-05-15 · Damash Gilan · Saba Battery:** a RSSSF dá "[date?]" (o leitor herdava o 15/05 do jogo de cima, dia em que os dois jogaram a rodada 25); o transfermarkt dá 05/03/2005, o dia da rodada 22 na RSSSF (RC5-213)

### Identidade dos clubes

Regras em `coleta/irn-1/clubes_irn.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga iraniana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube, na grafia mais comum (Esteghlal, Persepolis, Tractor, Shahr Khodro), com a
cidade quando a fonte a usa para distinguir (Pas Tehran, Esteghlal Ahvaz, Mes Kerman). Clube antigo homônimo de um
atual leva o ano de fundação ou o da primeira temporada (Paykan (1967), Pas Hamedan (1970)).

Identidade (plano único: na mesma cidade, a troca de nome é o mesmo clube; mudança de cidade, compra de vaga e refundação
geram outro clube). Decisões do Guilherme (02/12/2026): Taj = Esteghlal; Persepolis = Piroozi; Pas Tehran ≠ Pas Hamedan;
Saba Battery ≠ Saba Qom; Esteghlal Ahvaz ≠ Esteghlal Khuzestan; Saipa continua (só mandava jogos em Karaj). Do agente,
pelos artigos dos clubes na Wikipédia em inglês (data/coleta/irn-1/wikipedia/clubes/, consulta de 02/12/2026):
- Paykan (1967) ≠ Paykan: o de 1967 jogou a Local League de 1970/71 e foi desfeito em 1970 (os jogadores foram para o
  Persepolis, que entrou no lugar dele na fase final); o atual voltou em 2000 comprando as cotas do Bahman. O Paykan
  atual passou 2008-2012 em Qazvin e joga em Qods (Grande Tehran) desde 2013, com o mesmo nome e dono (Iran Khodro):
  um clube só, com a cidade de cada época na observação da classificação (decisão do Guilherme de 09/12/2026, D-29 b,
  pela regra nova D-29 a: mudança de cidade do mesmo clube = mesmo clube; CIDADE_POR_ANO);
- Saba Battery (Tehran) até 2007/08 e Saba Qom de 2008/09 em diante (mudou para Qom em 2008 e trocou de nome);
- Esteghlal Rasht = Taj Rasht (1960) = Abouzar Rasht (1975): troca de nome em Rasht; vendeu a vaga ao Pegah em 2002 e foi
  desfeito: o Pegah Gilan (2002) é outro clube, e o Damash Gilan é o Pegah com outro nome (2008). Confirmado em
  24/12/2026 pelo Hamshahri ("آشنایی با باشگاه داماش گیلان", 25/10/2007, a fonte do artigo do Damash): o Pegah "foi
  fundado com a compra da vaga (امتیاز) do Esteghlal Rasht", que foi dissolvido depois de 2001/02;
- Esteghlal Ahvaz = Taj Ahvaz (troca de nome em 1979);
- Foolad ≠ Jonoob Ahvaz: o Foolad tomou o lugar do Jonoob Ahvaz, desfeito em 1995 (a RSSSF escreve "Jonoob were renamed
  Foolad"; o artigo do Foolad diz que ele ocupou a vaga). Confirmado em 24/12/2026 pelo Hamshahri ("آشنایی با باشگاه
  فولاد خوزستان", 20/10/2008, a fonte da Wikipédia fa, que diz o contrário): o Jonoob "vendeu a licença (پروانه) ao
  Foolad em 1374 (1995)", o Foolad existia desde 1365 (1986) nas ligas de Ahvaz e "a dissolução do Jonoob" o pôs na 2ª
  divisão no lugar dele;
- Nassaji Mazandaran = Nassaji Shahi (Shahi é o nome antigo de Qaem Shahr);
- Shahr Khodro = Padideh (Mashhad, troca de nome em 2019); o Padideh comprou o Mes Sarcheshmeh e mudou de Kerman para
  Mashhad em 2013: o Mes Sarcheshmeh fica separado;
- Payam Mashhad = Payam Gach Khorasan (1992-1996) = Payam-Moghavemat = Payam Khorasan (nomes de patrocinador);
- Fajr Sepasi = Moghavemat Sepasi (2006-2011); Shahin Bushehr = Shahin Pars Jonoubi; Rah Ahan (Tehran) um só;
- Pas Hamedan (1970), o da fase regional da Local League de 1970/71 e 1971/72, ≠ Pas Hamedan, formado em 09/06/2007 com
  o time do Pas Tehran (decisão do Guilherme de 15/12/2026, RC5-120, em docs/revisao/decisoes-guilherme.md: nenhuma
  fonte liga os dois; o "fundado em 1953" da Wikipédia fa é o ano do Pas Tehran, e o artigo está na categoria "clubes
  fundados em 2007"; Wikipédia en e Hamshahri de 02/09/2007). A junção de e0afcd3a foi desfeita;
- Bahman (Karaj, 1994-2000) um só (a RSSSF ora escreve Tehran, ora Karaj); Kheybar Khorramabad (1984) um só;
- Siah Jamegan: o ogol chama de "Mashhad FC" em 2016/17 e 2017/18;
- "Aluminium" (RSSSF, sem cidade): o Aluminium Hormozgan em 2012/13 e o Aluminium Arak de 2020/21 em diante.

CLUBES: nome de exibição -> (cidade, província). REGRAS: (regex sobre a grafia normalizada, sem "FC"/"SC"/"Club", em
minúsculas, com hífen, ponto e parênteses trocados por espaço) -> nome. POR_ANO: grafias que dependem da temporada. Grafia
sem regra é erro (de propósito).
```

## 8. O que não deu para coletar

- **Fora do pacote:** a Qods League das seleções provinciais (1985/86 a 1988/89), as ligas regionais (a de Tehran), a Copa Hazfi, a Supercopa, a 2ª divisão (Azadegan League de 2001/02 em diante), a repescagem e a disputa de vaga na Liga dos Campeões da AFC de 2025/26.
- **Edições sem jogos:** 11 (1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1991/92, 1993/94, 1995/96, 1996/97, 1997/98).
- **Edições sem jogos** (11): 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1991/92, 1993/94, 1995/96, 1996/97, 1997/98.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- 1973/74-1997/98 (17 temporadas) sem os jogos da fase de liga: a RSSSF só tem a tabela, e as matrizes da Wikipédia fa de 1974/75 a 1978/79 (jornal Ettela'at) não fecham com a tabela (1 a 9 gols em vários clubes). A tabela de 1978/79 não tem os gols. Em 1994/95, Zob Ahan e Nassaji continuam sem V-E-D: as Wikipédias dão 6-11-5 ao Zob Ahan (23 pontos, contra 24 na RSSSF) e discordam no Nassaji. Nos anos de grupos (1970/71, 1971/72, 1989/90, 1992/93, 1994/95) só há jogos do mata-mata. Fonte que resolveria: o arquivo da federação iraniana ou os jornais da época (Keyhan Varzeshi, Ettela'at).
- 2010/11 e 2011/12: os jogos (ogol, transfermarkt e Wikipédias en e fa) fecham com as tabelas da en, e o gol de diferença de 2 clubes por temporada é da tabela da RSSSF, que fica na classificação. 1998/99: a tabela oficial não fecha com os resultados, que a Wikipédia en confirma. 2001/02: Paykan 1-0 Saipa nas rodadas 2 e 15, com o mesmo mando; a en dá Saipa 0-1 Paykan, mas não diz qual dos dois jogos é.
- Autores dos gols só onde a RSSSF tem até 2005/06 (2002/03 com 11%, 1998/99 sem nenhum, 1999/00 e 2000/01 em parte). De 2006/07 em diante vêm das fichas do transfermarkt e do ogol (uma fonte por jogo), e faltam cerca de 20 jogos (os que nenhuma ficha soma). Sem cartões. Sem público de 2001/02 em diante: as fichas do transfermarkt em data/cache/tm-ficha-irn-1/ têm os dois ('sb-karten', 'Attendance'), mas só dos jogos com gol; falta escrever o leitor e baixar os 0-0. Artilheiro de 2018/19 e de 2025/26 sem conferência com a Wikipédia en.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/irn-1.md`):

- RC5-603 (alta) B rebaixados (faltam) — 1975/76, 1992/93, 1995/96 (e a conferir 1976/77, 1977/78): Wikipédia en: 1975–76 Takht Jamshid Cup ('relegated = Rah Ahan, Tractor Sazi'), 1995–96 Azadegan League (status R nos 4; e a RSSSF iran97: 'Promoted: Fajr Sepasi, Saypa (Tehran), Foulad (Ahvaz; formerly Jonoob), Shahrdar
- RC5-607 (baixa) D nomes (autor) — 2005/06: Wikipédia en 'Enes Mešanović' (nascido em Tuzla, 1975; Bargh Shiraz, 2 gols; seleção da Bósnia): Anis é a transliteração da RSSSF | SUGESTÃO: 'Enes Mešanović', com nota 'a RSSSF escreve Anis Mešanovic'; fonte: https://en
- RC5-610 (baixa) D autores (apóstrofo e hífen) — 2000/01 a 2003/04: revisao/RC6/AS22/grafias.txt (grafias da própria RSSSF) | SUGESTÃO: a normalização do RC5-343 (sem apóstrofo, hífen e espaço) no mesmo clube e temporada; fonte: https://www.rsssf.org/tablesi/iran01.html ; mexer em: colet

## 10. Arquivos e comandos

Código em `coleta/irn-1/`:

| Arquivo | O que faz |
|---|---|
| `autores_fichas.py` | Autores dos gols nas fichas dos jogos (pendência de fonte 3, 25/12/2026): transfermarkt de 2006/07 a 2011/12 (o ogol |
| `baixar_fichas_ogol.py` | Baixa a ficha de cada jogo do ogol (https://www.ogol.com.br/jogo/...) da liga iraniana, para os autores dos gols |
| `baixar_fichas_tm.py` | Baixa a ficha de cada jogo do transfermarkt (spielbericht) da liga iraniana de 2006/07 a 2011/12, para os autores dos |
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga do Irã no ogol ("liga-iraniana", |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão do Irã para data/coleta/irn-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/irn-1/wikipedia/: |
| `campeoes_wiki.py` | Campeão e vice de cada temporada da liga iraniana pela Wikipédia em inglês ("List of Iranian football champions", em |
| `clubes_irn.py` | Identidade dos clubes da liga iraniana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga iraniana, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga iraniana, já com o nome de exibição dos clubes (clubes_irn.py). |
| `importar.py` | Monta o pacote do Campeonato Iraniano (irn-1) em data/coleta/irn-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF do Irã (data/coleta/irn-1/rsssf/iranNN.html e iranNNNN.html, uma por temporada; o nome |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/irn-1.md) a partir do pacote e de data/coleta/irn-1/conferencia_detalhe.json. |

- Fontes baixadas: `data/coleta/irn-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-irn-1/`.
- Pacote: `data/coleta/irn-1/pacote/`; relatório: `docs/coleta/irn-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/irn-1/baixar_fichas_ogol.py
python coleta/irn-1/baixar_fichas_tm.py
python coleta/irn-1/baixar_ogol.py
python coleta/irn-1/baixar_rsssf.py
python coleta/irn-1/baixar_wikipedia.py
python coleta/irn-1/importar.py
python coleta/irn-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py irn-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

