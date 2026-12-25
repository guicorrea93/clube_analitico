# Campeonato Caimanês (`cay-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/cay-1/pacote/`, do código `coleta/cay-1/` e do relatório `docs/coleta/cay-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 55, de 1970/71 a 2025/26; 1 sem jogos.
- **Jogos:** 3170 (3025 com placar); **gols:** 11954; **gols com autor:** 409 (3%); **cartões:** 0.
- **Clubes:** 75; **artilheiros:** 12 edições com artilheiro (13 linhas, com empates).
- **Classificação final:** 55 edições; **tabelas publicadas guardadas para conferência:** 727 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d253.
- **Observação da competição:** Liga nacional da CIFA de 1970/71 a 2025/26 (Soccer League, Division One, National League Division One, Foster's League, CIFA Premier League), uma edição por título da lista de campeões da RSSSF (55 títulos; 1982/83 não houve liga), com os playoffs de campeonato como fases. Até 2007/08 quase sempre só parte dos jogos (fonte de jornal); de 2008/09 em diante os jogos completos (os de 2011/12 do ogol), menos 2022, 2022/23 e 2024/25.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão das Ilhas Cayman (cay-1), uma por título, como na lista de campeões da RSSSF (tablesc/caymanchamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): a liga nacional da CIFA de 1970/71 a 2025/26, 55 títulos (1982/83 não
houve liga), com os playoffs de campeonato como fases da edição:

- 1970/71 a 1985/86 "Soccer League" (1972/73 "Soccer League Division 'A'"; em 1978/79 a liga se dividiu em "Division One" e
  "Division Two" depois do 1º turno: é uma edição só); 1987 e 1988 "Division One"; 1988/89 a 2000/01 "National League
  Division One" (Texaco, Foster Group); 2001/02 "Foster Brothers League"; 2002/03 "Foster's National League"; 2003/04 e
  2004/05 "Regular Season" (zonas e mata-mata); 2005/06 a 2007/08 "Foster's League"; 2008/09 em diante "CIFA Premier League";
- 1987 (começou em janeiro de 1987, no lugar da 1986/87), 1988 (temporada curta, grupos e mata-mata) e 2022 (no lugar da
  2021/22) são de um ano só, como na lista;
- ficam de fora as copas (FA Cup, League Cup, Schlitz Cup, Digicel Cup, President's Cup, Charity Shield), a 2ª divisão
  ("Division 'B'", "National League Division Two"; de 2008/09 em diante "CIFA First Division"/"Division One"), os playoffs de
  acesso e descenso com clubes da 2ª divisão, as ligas juniores, as de Cayman Brac, de Little Cayman e das comunidades, a
  "CIFA Master League 2006" e a 2026/27, em andamento.
```

**Edições:** 55, uma por título da liga nacional da CIFA, como a lista de campeões da RSSSF (`caymanchamp.html`, 55 títulos de 1970/71 a 2025/26; 1982/83 não houve liga). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): a 1ª divisão em todas as eras (Soccer League até 1985/86, Division One em 1987 e 1988, National League Division One até 2000/01, Foster Brothers/Foster's League de 2001/02 a 2007/08, CIFA Premier League desde 2008/09), com os playoffs de campeonato como fases; 1987, 1988 e 2022 são de um ano só, como na lista. Ficam de fora as copas, a 2ª divisão (Division 'B', National League Division Two e, de 2008/09 em diante, CIFA First Division/Division One), os playoffs de acesso e descenso com clubes da 2ª divisão, as ligas juniores, as de Cayman Brac, de Little Cayman e das comunidades, a CIFA Master League 2006 e a 2026/27, em andamento.

**Clubes:** nomes e identidades no começo de `coleta/cay-1/clubes_cay.py` (Scholars International = Western Scholars; By-Rite Stars = Benfica; Hadsphaltic Eagles = Royal Eagles = Eagles United; Strikers FC = PC/SR/RC Strikers; Western Union FC = Money Express = WD United...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 19.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 2011/12, 2018/19.
- **Edições sem tabela para conferir** (34): 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1983/84, 1984/85, 1985/86, 1987, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2002/03, 2003/04, 2004/05, 2005/06, 2006/07, 2007/08, 2022, 2022/23, 2024/25.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 34): 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1983/84, 1984/85, 1985/86, 1987, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2002/03, 2003/04, 2004/05, 2005/06, 2006/07, 2007/08, 2022, 2022/23, 2024/25.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2009/10 (85 de 84), 2015/16 (85 de 84), 2023/24 (57 de 56).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 10 | 542 | 67% | 0% | 70% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 9 | 321 | 93% | 0% | 9% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 456 | 80% | 0% | 49% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 662 | 70% | 0% | 60% | 0% | 0% | 0% | 19% | 0.0 |
| 2010s | 10 | 837 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 352 | 97% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1970/71: 9 clubes
- 1971/72: 11 clubes
- 1972/73: 9 clubes
- 1973/74: 10 clubes
- 1974/75: 9 clubes
- 1975/76: 10 clubes
- 1976/77: 9 clubes
- 1977/78 a 1978/79: 12 clubes
- 1979/80: 10 clubes
- 1980/81: 9 clubes
- 1981/82: 13 clubes
- 1983/84: 17 clubes
- 1984/85: 13 clubes
- 1985/86: 14 clubes
- 1987: 7 clubes
- 1988: 8 clubes
- 1988/89 a 1989/90: 9 clubes
- 1990/91 a 1992/93: 8 clubes
- 1993/94: 7 clubes
- 1994/95 a 2000/01: 8 clubes
- 2001/02: 13 clubes
- 2002/03 a 2003/04: 11 clubes
- 2004/05 a 2005/06: 13 clubes
- 2006/07: 14 clubes
- 2007/08: 12 clubes
- 2008/09 a 2016/17: 8 clubes
- 2017/18 a 2018/19: 14 clubes
- 2019/20: 12 clubes
- 2020/21 a 2022: 10 clubes
- 2022/23 a 2023/24: 8 clubes
- 2024/25: 11 clubes
- 2025/26: 12 clubes

**Pontos por vitória:**

- 1970/71 a 1985/86: 2
- 1987: 3
- 1988 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1970/71 a 2025/26: Campeonato Caimanês <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1970/71 a 1973/74: pontos corridos
- 1974/75 a 1985/86: jogos incompletos; pontos corridos
- 1987: jogos incompletos; pontos corridos + desempate + mata-mata
- 1988: 2 grupos + mata-mata
- 1988/89: jogos incompletos; pontos corridos
- 1989/90: jogos incompletos; pontos corridos + desempate + pontos corridos
- 1990/91 a 2000/01: jogos incompletos; pontos corridos
- 2001/02: pontos corridos + mata-mata
- 2002/03 a 2003/04: jogos incompletos; pontos corridos + mata-mata
- 2004/05: jogos incompletos; 2 grupos + mata-mata
- 2005/06 a 2006/07: jogos incompletos; pontos corridos + mata-mata
- 2007/08: jogos incompletos; pontos corridos
- 2008/09 a 2020/21: pontos corridos
- 2022 a 2022/23: jogos incompletos; pontos corridos
- 2023/24: pontos corridos
- 2024/25: jogos incompletos; pontos corridos (só a tabela)
- 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1978/79: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 1987: Primeira fase (liga); Desempate do 2º lugar (mata_mata, jogo_unico); Disputa do 5º lugar (mata_mata, jogo_unico)
- 1988: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1989/90: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico); Fase final (liga)
- 1999/00: Primeira fase (liga); Fase final (liga)
- 2001/02: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2002/03: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2003/04: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2004/05: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005/06: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2006/07: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 55 edições

**Observações das edições:**

- 1974/75: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição dos 2 primeiros é a do topo da tabela final ("Top Final Table"); os números de todos e a ordem dos outros são da tabela de 04/11/1974, do meio da temporada (4 a 7 jogos por clube)
- 1975/76: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição dos 2 primeiros é a do topo da tabela final ("Top Final Table"); os números de todos e a ordem dos outros são da tabela de 11/03/1976, de antes do fim (13 a 18 jogos por clube)
- 1976/77: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição é a da ordem final da página ("Final Standings"); os números são da tabela de 22/02/1977, de antes do fim (11 a 13 jogos por clube)
- 1977/78: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição e os números são da tabela da metade do campeonato ("Halfway Table", 21/02/1978; 11 jogos por clube); a página não tem a tabela final
- 1978/79: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição dos 2 primeiros é a do topo da tabela final ("Top Final Table"); os números de todos e a ordem dos outros são da tabela da divisão da liga em duas, depois do 1º turno ("Table at split", 11 jogos por clube)
- 1979/80: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: os 3 primeiros com a posição e os números do topo da tabela final ("Top Final Table"); os outros 7 com a ordem e os números da tabela de 11/03/1980, de antes do fim (13 a 18 jogos por clube)
- 1980/81: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição e os números são da tabela de 11/11/1980, do começo do campeonato (2 a 5 jogos por clube); a página não tem a tabela final
- 1981/82: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição dos 4 primeiros é a do topo da tabela final ("Top Final Table"); os números de todos e a ordem dos outros são da tabela de 25/11/1981, do meio da temporada (5 a 7 jogos por clube)
- 1983/84: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição dos 2 primeiros é a do topo da tabela final ("Top Final Table"); os números de todos e a ordem dos outros são da tabela de 13/02/1984, do meio da temporada (7 a 9 jogos por clube)
- 1984/85: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: só os 3 primeiros têm posição (o topo da tabela final, "Top Final Table": o campeão com a campanha, o 2º e o 3º só com a posição); os outros 10 clubes jogaram (estão nos jogos) e ficam fora da classificação (D-38)
- 1985/86: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal)
- 1987: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal)
- 1988/89: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição dos 2 primeiros é a do topo da tabela final ("Top Final Table"); os números de todos e a ordem dos outros são da tabela de 17/02/1989, do meio da temporada (7 a 9 jogos por clube)
- 1989/90: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição dos 4 primeiros é a do quadrangular final ("Final Four"); a dos outros, a da tabela de 19/01/1990, do meio da fase de liga (4 a 7 jogos por clube), de onde são os números de todos; 7º e 8º pelo desempate do rebaixamento
- 1990/91: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição dos 3 primeiros é a do topo da tabela final ("Top Final Table"); os números de todos e a ordem dos outros são da tabela da metade do campeonato ("Reported Halfway Table", 27/12/1990; 7 jogos por clube): por isso o campeão CNB aparece com 9 pontos, atrás de dois clubes com 10
- 1991/92: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal)
- 1992/93: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição e os números são da tabela de 25/01/1993 (11 a 12 jogos por clube), que já dá o campeão; a página não tem a tabela final
- 1993/94: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição dos 2 primeiros é a do topo da tabela final ("Top Final Table"); os números de todos e a ordem dos outros são da tabela da metade do campeonato ("Halfway Table", 20/10/1993; 6 jogos por clube)
- 1994/95: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal)
- 1995/96: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição e os números são da tabela de 05/03/1996 ("Reported Table"; 13 a 14 jogos por clube), a última da página, que não a dá como final
- 1996/97: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição e os números são da tabela de 17/03/1997 (13 a 14 jogos por clube), a última da página, que não a dá como final
- 1997/98: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); pontuação: empate decidido nos pênaltis: 3 pontos por vitória, 2 pelo empate com vitória nos pênaltis e 1 pelo empate com derrota nos pênaltis (a classificação é a tabela publicada)
- 1998/99: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); pontuação: empate decidido nos pênaltis: 3 pontos por vitória, 2 pelo empate com vitória nos pênaltis e 1 pelo empate com derrota nos pênaltis (a classificação é a tabela publicada)
- 1999/00: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); pontuação: empate decidido nos pênaltis: 3 pontos por vitória, 2 pelo empate com vitória nos pênaltis e 1 pelo empate com derrota nos pênaltis (a classificação é a tabela publicada)
- 2000/01: jogos incompletos: a página da RSSSF tem só a tabela final e um jogo
- 2002/03: jogos incompletos: a página da RSSSF não tem a tabela final: só 14 jogos (a 23ª semana e o mata-mata) e as tabelas das zonas em 24/03
- 2003/04: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal)
- 2004/05: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal)
- 2005/06: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal)
- 2006/07: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a fase alcançada e, dentro dela, as tabelas das zonas de 03/04/2007 (16 a 18 jogos por clube), as últimas da página, que não as dá como finais
- 2007/08: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal); classificação: a posição e os números são da tabela de 23/05/2008 (a de 08/05 completada pela página com os jogos seguintes; 19 a 20 jogos por clube), que não é dada como final
- 2011/12: a classificação é a tabela final da página (cayman2012), que não tem os jogos; os 84 jogos (8 clubes, 3 turnos, de 18/09/2011 a 09/05/2012) vêm do ogol, com a data do ogol (nas outras temporadas ele dá o mesmo dia da RSSSF ou o seguinte) (regra da D-78/D-139); a soma deles dá a tabela em vitórias, empates, derrotas e pontos nos 8 clubes e nos gols em 5: Elite SC (49-16 na tabela, 52-19 nos jogos), Bodden Town FC (56-28 x 55-29) e Future SC (14-50 x 18-52) diferem; fica a tabela da RSSSF
- 2022: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal)
- 2022/23: jogos incompletos: a página da RSSSF tem só parte dos jogos (fonte de jornal)
- 2024/25: jogos incompletos: a página da RSSSF tem só a tabela final (nenhum jogo)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Scholars International: 21
- Strikers FC (Ilhas Cayman): 5
- Cayman National Bank: 4
- Elite SC: 4
- Bodden Town FC: 4
- By-Rite Stars: 3
- George Town SC: 3
- McAlpine: 2
- Western Union FC: 2
- Saprissa (Ilhas Cayman): 1
- Barclays (Ilhas Cayman): 1
- Woods United: 1
- Ramoon's Rangers: 1
- FC International: 1
- West Bay United: 1
- Latinos FC: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1970/71 | By-Rite Stars | Scotia |
| 1971/72 | By-Rite Stars | Saprissa (Ilhas Cayman) |
| 1972/73 | Saprissa (Ilhas Cayman) | By-Rite Stars |
| 1973/74 | By-Rite Stars | Police (Ilhas Cayman) |
| 1974/75 | McAlpine | By-Rite Stars |
| 1975/76 | Barclays (Ilhas Cayman) | Interpool |
| 1976/77 | Cayman National Bank | Innkeepers |
| 1977/78 | Cayman National Bank | West Bay Lions |
| 1978/79 | Woods United | Cayman National Bank |
| 1979/80 | Cayman National Bank | Scholars International |
| 1980/81 | McAlpine | Cayman National Bank |
| 1981/82 | Scholars International | McAlpine |
| 1983/84 | Strikers FC (Ilhas Cayman) | Scholars International |
| 1984/85 | Scholars International | McAlpine |
| 1985/86 | Scholars International | McAlpine |
| 1987 | Strikers FC (Ilhas Cayman) | Ramoon's Rangers |
| 1988 | Ramoon's Rangers | Police (Ilhas Cayman) |
| 1988/89 | Strikers FC (Ilhas Cayman) | Scholars International |
| 1989/90 | Scholars International | Strikers FC (Ilhas Cayman) |
| 1990/91 | Cayman National Bank | Scholars International |
| 1991/92 | Strikers FC (Ilhas Cayman) | Scholars International |
| 1992/93 | Strikers FC (Ilhas Cayman) | Yobbo Rangers |
| 1993/94 | Scholars International | Strikers FC (Ilhas Cayman) |
| 1994/95 | FC International | Cayman National Bank |
| 1995/96 | West Bay United | Scholars International |
| 1996/97 | George Town SC | Scholars International |
| 1997/98 | Scholars International | George Town SC |
| 1998/99 | George Town SC | Scholars International |
| 1999/00 | Western Union FC | Scholars International |
| 2000/01 | Scholars International | George Town SC |
| 2001/02 | George Town SC | Future SC |
| 2002/03 | Scholars International | Sunset FC |
| 2003/04 | Latinos FC | Scholars International |
| 2004/05 | Western Union FC | Scholars International |
| 2005/06 | Scholars International | George Town SC |
| 2006/07 | Scholars International | Latinos FC |
| 2007/08 | Scholars International | Latinos FC |
| 2008/09 | Elite SC | George Town SC |
| 2009/10 | Scholars International | Bodden Town FC |
| 2010/11 | Elite SC | George Town SC |
| 2011/12 | Scholars International | Elite SC |
| 2012/13 | Bodden Town FC | Scholars International |
| 2013/14 | Bodden Town FC | Scholars International |
| 2014/15 | Scholars International | Elite SC |
| 2015/16 | Scholars International | Elite SC |
| 2016/17 | Bodden Town FC | Elite SC |
| 2017/18 | Scholars International | Roma United |
| 2018/19 | Scholars International | Bodden Town FC |
| 2019/20 | Bodden Town FC | Scholars International |
| 2020/21 | Scholars International | Bodden Town FC |
| 2022 | Scholars International | Elite SC |
| 2022/23 | Scholars International | Elite SC |
| 2023/24 | Scholars International | 345 FC |
| 2024/25 | Elite SC | 345 FC |
| 2025/26 | Elite SC | Academy SC |

**Rebaixados marcados na classificação:** 35 em 25 edições (só onde a tabela publicada marca a queda); quem mais caiu: East End United (5), Roma United (4), Sunset FC (3), Future SC (3), Naya Sporting (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1980/81: Pearls -2
- 1997/98: Scholars International +2
- 1997/98: George Town SC +1
- 1997/98: Bodden Town FC +2
- 1997/98: Cayman National Bank +3
- 1997/98: FC International +2
- 1997/98: Naya Sporting +1
- 1997/98: Sunset FC +3
- 1997/98: East End United +2
- 1998/99: Bodden Town FC +1
- 1998/99: Sunset FC +2
- 1998/99: FC International +1
- 1998/99: Soweto United +5
- 1998/99: Cayman National Bank +2
- 1999/00: George Town SC +1
- 1999/00: Bodden Town FC +1
- 1999/00: Cayman National Bank +2
- 1999/00: FC International +4
- 2004/05: FC International -2
- 2010/11: Tigers FC -6
- 2016/17: Roma United -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cay-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 20)

- **cayman71 · 158:** «scoreline of 4-4; possibly both matches finished» → «»: o fim da nota do jogo de cima, na coluna da direita, grudava neste jogo
- **cayman71 · 159:** «2-2, or the match was played once and counted twice]» → «»: o fim da nota do jogo de cima, na coluna da direita, grudava neste jogo
- **cayman93 · 141:** «insultation of referee by Bodden Town player]» → «»: o fim da nota do jogo de cima, na coluna da direita, grudava neste jogo
- **cayman2010 · 168:** «Tigers used ineligible players]» → «»: o fim da nota do jogo de cima, na coluna da direita, grudava neste jogo
- **cayman2017 · 101:** «Cayman Athletic refused to leave the playing area]» → «»: o fim da nota do jogo de cima, na coluna da direita, grudava neste jogo
- **cayman2019 · 58:** «sent off following a fight]» → «»: o fim da nota do jogo de cima, na coluna da direita, grudava neste jogo
- **cayman2020 · 123:** «by a Bodden Town player; result stood]» → «»: o fim da nota do jogo de cima, na coluna da direita, grudava neste jogo
- **cayman72 · 119:** «[Nov 27,28]» → «[date unknown]»: jogos de dois dias (27 ou 28/11): o The Aliens jogou nos dois
- **cayman72 · 129:** «[Dec 18,19]» → «[date unknown]»: jogos de dois dias (18 ou 19/12): o Cable & Wireless jogou nos dois
- **cayman72 · 139:** «[Jan 8,9]» → «[date unknown]»: jogos de dois dias (8 ou 9/01): Cable & Wireless e Police jogaram nos dois
- **cayman74 · 216:** «[w/o date]» → «[date unknown]»: W.O. sem data ("w/o date"): não herda a data de cima
- **cayman74 · 231:** «[w/o date]» → «[date unknown]»: W.O. sem data ("w/o date"): não herda a data de cima
- **cayman86 · 158:** «replayed May 10]» → «»: o fim da nota do jogo de cima, na coluna da direita, grudava neste jogo (a data de 23/03 não era lida e os jogos herdavam a de 12/03)
- **cayman02 · 255:** «[inferred, dates unknown]» → «[date unknown]»: jogos remarcados sem data ("dates unknown"): não herdam a data da 22ª rodada
- **cayman03 · 21:** «[Mar 19-24; inferred; home/away unclear]» → «[date unknown]»: jogos de um intervalo de 6 dias (19 a 24/03): Sunset e Bodden Town jogaram duas vezes nele
- **cayman04 · 93:** «Week 12» → «Week 12 [date unknown]»: rodada sem data: não herda a da 9ª rodada
- **cayman04 · 118:** «[Jan ?]» → «[date unknown]»: data só com o mês e "?": não herda a da 15ª rodada
- **cayman04 · 129:** «[Feb ?]» → «[date unknown]»: data só com o mês e "?": não herda a de 27/01
- **cayman04 · 133:** «Week 22» → «Week 22 [date unknown]»: rodada sem data: não herda a de 27/01
- **cayman04 · 158:** «[Mar ?]» → «[date unknown]»: data só com o mês e "?": não herda a de 07/03

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 10)

- **1970/71 · cayman71:90:** [vale o placar de campo, gm = 2, gv = 2, obs_extra = a página dá só "drw" (empate); o 2-2 vem da tabela de confrontos ("2?2") e da nota (os dois empates somaram 4-4)] "drw" sem placar; 2-2 pela tabela de confrontos ("2?2") e pela nota (4-4 nos dois)
- **1970/71 · cayman71:157:** [vale o placar de campo, gm = 2, gv = 2, obs_extra = a página dá só "drw" (empate); o 2-2 vem da tabela de confrontos ("2?2") e da nota (os dois empates somaram 4-4)] "drw" sem placar; 2-2 pela tabela de confrontos ("2?2") e pela nota (4-4 nos dois)
- **1970/71 · cayman71:133:** [anulado] o George Town Wanderers desistiu e todos os jogos dele foram anulados ("awarded 0-4, Wanderers forfeited; annulled")
- **2018/19 · cayman2019:56:** [decidido fora de campo, gm = None, gv = None] derrota por 0-3 dada aos dois clubes ("awarded a 0-3 loss against both"; a briga com 10 expulsões): sem vencedor; a tabela conta a derrota para os dois
- **2005/06 · cayman06:191:** [descartado] jogo depois da final que a página diz não ser da liga
- **2005/06 · cayman06:192:** [descartado] jogo depois da final que a página diz não ser da liga
- **2005/06 · cayman06:193:** [descartado] jogo depois da final que a página diz não ser da liga
- **2006/07 · cayman07:24:** [anulado] o WD United foi expulso em 16/03 e todos os jogos dele foram anulados ("w/o ... [annulled]")
- **2006/07 · cayman07:101:** [anulado] o WD United foi expulso em 16/03 e todos os jogos dele foram anulados ("all their results were annulled"); a página não marca este
- **1993/94 · cayman94:42:** [descartado] jogo da 2ª divisão ("National League Division Two", 21/09, o mesmo placar): West Bay United e Soweto United não estão nas tabelas da 1ª

### Tabelas da página que não são da edição (`TABELAS_FORA`, 4)

- **2001/02 · cayman02:24:** campanha do East End FC até desistir ("record"): os jogos dele foram anulados
- **2001/02 · cayman02:276:** campanha do East End FC até desistir ("record"): os jogos dele foram anulados
- **2006/07 · cayman07:153:** tabela da zona leste em 26/02, do meio da temporada (vale a de 03/04)
- **2006/07 · cayman07:163:** tabela da zona oeste em 26/02, do meio da temporada e ainda com o WD United, expulso em 16/03 (vale a de 03/04)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 76)

- **1970/71:** a 1ª temporada da liga da CIFA (fundada em agosto de 1970)
- **1970/71:** o George Town Wanderers desistiu na 14ª rodada e todos os jogos dele foram anulados ("[annulled]"): ficam nos jogos, sem valer, e fora da classificação
- **1970/71:** os dois empates Scotia x Police vêm sem placar ("drw"); a nota da página diz que somaram 4-4 e a tabela de confrontos dá "2?2" nos dois: entram como 2-2 (CORRIGE nos dois jogos lidos, uma linha por jogo), e a tabela fecha
- **1970/71:** os 4-0 "probably awarded" (provavelmente pontos dados, a página não confirma) ficam como placar, como a tabela conta; a tabela de confrontos (que repete os jogos) sai da leitura
- **1970/71:** Royal Eagles é o Hadsphaltic Eagles (o mesmo clube: Royal Eagles, Eagles United, Hadsphaltic Eagles)
- **1971/72:** o The Braves e o West Bay United desistiram e os jogos deles foram anulados (ficam nos jogos, sem valer, e fora da classificação), como o "Extra Match" de 16/10; Royal Eagles virou Eagles United no fim de setembro
- **1972/73:** Lions x Juventus (o returno) nunca foi jogado e foi anulado: os dois ficam com 13 jogos, como na tabela; West Bay Lions jogou como Fiat Lions; o The Cosmos desistiu (sem jogos que contem); a "Division 'B'" da página é a 2ª divisão e fica de fora
- **1973/74:** dois clubes com dois times na liga: By-Rite Stars 'A' e 'B', Lions 'A' e 'B'; o 'A' é o próprio clube (By-Rite Stars, West Bay Lions) e o 'B' fica à parte (By-Rite Stars B, West Bay Lions B)
- **1973/74:** a página corrige os gols da tabela publicada no jornal (Saprissa, Lions 'B', East End): fica a tabela da página, que fecha com os jogos
- **1974/75:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- **1974/75:** By-Rite Stars jogou como Benfica (o mesmo clube)
- **1975/76:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- **1975/76:** By-Rite Stars jogou como Benfica (o mesmo clube); o Ajax desistiu e os jogos que faltavam foram dados aos adversários
- **1976/77:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; a ordem final ("Final Standings", com os pontos de alguns) vai por cima
- **1977/78:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página
- **1978/79:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- **1978/79:** depois do 1º turno a liga se dividiu em duas metades de seis ("Division One", que disputou o título, e "Division Two"), com os pontos do 1º turno: aqui as duas são fases da edição ("Fase final" e "Grupo do rebaixamento"); Innkeepers jogou como Holiday Inn Strikers e Mariculture virou Cayman Turtle Farm
- **1978/79:** Woods United (de Spot Bay, em Cayman Brac) campeão pela média de gols ("goal average"), empatado em pontos com o CNB
- **1979/80:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página (com os números dos três primeiros)
- **1979/80:** o Woods United desistiu e os jogos que faltavam foram dados aos adversários (4-0)
- **1980/81:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (as tabelas da página são de outubro e novembro)
- **1981/82:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- **1981/82:** o Barclays Eagles e o NETFA foram expulsos no meio da temporada (os jogos deles valeram)
- **1983/84:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- **1983/84:** "Bodden Town Nissan" é o Nissan United (presumido pelo patrocinador)
- **1984/85:** fonte de jornal: a página tem 52 jogos e só o topo da tabela final ("Top Final Table": o campeão com a campanha, o 2º e o 3º só com a posição); a classificação fica só com esses três (os outros clubes não estão em tabela nenhuma da página)
- **1985/86:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página ("Reported Final Table")
- **1987:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final, com 3 pontos por vitória: SR Strikers 7-4-1, 25 pontos)
- **1987:** nominalmente a temporada 1986/87, mas começou em janeiro de 1987: "1987", como na lista
- **1987:** os desempates do 2º e do 5º lugar não foram jogados ("teams did not show"); Innkeepers jogou como DJ Lions
- **1988:** temporada curta (começou em janeiro de 1988): dois grupos de quatro e mata-mata com os dois primeiros de cada; Ramoon's Rangers campeão na final contra o Police (3-1 na prorrogação)
- **1988/89:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- **1988/89:** o CNB está na tabela sem a campanha ("no record given") e fica fora da classificação; o McAlpine desistiu antes da temporada
- **1989/90:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o quadrangular final ("Final Four") dá a ordem dos quatro primeiros, com os números da tabela da fase de liga (19/01)
- **1989/90:** o empate Scholars x Strikers do quadrangular vem sem placar ("drw") e entra como empate sem placar conhecido (a tabela do quadrangular também não tem os gols dele: "missing goals match Apr 29"); o desempate do rebaixamento (Boca Juniors 3-2 Nissan United) é entre clubes da 1ª divisão e entra como fase
- **1989/90:** Boca Juniors 7º e Nissan United 8º pelo desempate do rebaixamento ("Nissan and Boca (tied for seventh) play off against eighth place and relegation"; Boca 3-2, 06/06), com os números da tabela de 19/01 (CAY1-005)
- **1989/90:** o Soweto United, 9º, caiu ("Soweto (ninth) relegated"); o Nissan United perdeu o desempate mas ficou na 1ª ("relegated but reprieved")
- **1990/91:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página (tabela da metade do campeonato, 27/12)
- **1991/92:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final)
- **1992/93:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela de 25/01, já com o campeão); o Boca Juniors desistiu
- **1993/94:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página (tabela da metade do campeonato, 20/10)
- **1993/94:** o West Bay United 9-0 Soweto United de 21/09, listado também na 1ª divisão, é da 2ª (está na "Division Two", na mesma data, e os dois não estão nas tabelas da 1ª): fica de fora
- **1994/95:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final; a partir daqui 3 pontos por vitória)
- **1995/96:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página ("Reported Table" de 05/03, com saldo total +1)
- **1996/97:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (tabela de 17/03); o Strikers e o Yobbo Rangers se fundiram no George Town SC antes da temporada
- **1997/98:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final)
- **1997/98:** o empate ia aos pênaltis, com um ponto a mais para quem ganhava (a tabela dá "2/0" nos empates: aqui a soma)
- **1998/99:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (faltam 4 jogos e há placares que não fecham com a tabela final)
- **1998/99:** o empate ia aos pênaltis, com um ponto a mais para quem ganhava
- **1999/00:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final da fase regular)
- **1999/00:** o quadrangular final ("Playoff Stage") tem só o último jogo (Western Union 0-0 Scholars, Western Union nos pênaltis); o empate ia aos pênaltis, com um ponto a mais para quem ganhava
- **2000/01:** a página tem só a tabela final e um jogo (Scholars 4-2 Bodden Town)
- **2001/02:** o East End FC desistiu depois de 15 jogos e todos os jogos dele foram anulados: ficam nos jogos, sem valer, e fora da classificação (a campanha dele fica fora da conferência)
- **2001/02:** nas semifinais os pontos foram dados ao Future (o Scholars usou jogador irregular) e o Scholars não foi ao desempate ("Semifinal Playoff", dado ao Future); George Town SC campeão na final
- **2002/03:** a página não tem a tabela final: só a 23ª semana, as tabelas das zonas em 24/03 e o mata-mata; a classificação vai pela fase alcançada e, dentro dela, pelas tabelas das zonas
- **2003/04:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (as tabelas finais das zonas); a classificação vai pela fase alcançada (semifinais e final)
- **2004/05:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (as tabelas das zonas; temporada adiada pelo furacão Ivan); a classificação vai pela fase alcançada; Western Union campeão nos pênaltis
- **2005/06:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (as tabelas finais das zonas); a classificação vai pela fase alcançada
- **2005/06:** os três jogos de 05/02 listados depois da final ficam de fora: a página diz que não são da liga
- **2005/06:** Western Union jogou como Money Express
- **2006/07:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (as tabelas das zonas em 03/04); a classificação vai pela fase alcançada
- **2006/07:** o WD United (ex-Money Express, ex-Western Union) foi expulso em 16/03 e todos os jogos dele foram anulados: fica fora da classificação; as tabelas de 26/02 (ainda com ele) ficam de fora
- **2006/07:** Scholars campeão na final, 2-2 e 6-5 nos pênaltis
- **2007/08:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela de 23/05, a de 08/05 completada pela página com os jogos seguintes)
- **2009/10:** Elite x Roma foi abandonado (briga) e jogado de novo (1-0): fica o 2º jogo
- **2011/12:** a página tem só a tabela final (nenhum jogo da 1ª divisão): os 84 jogos vêm do ogol (CAY1-007, regra da D-78/D-139) e a tabela da RSSSF é a classificação; ela diverge dos jogos nos gols de três clubes (abaixo)
- **2015/16:** Scholars x Sunset foi abandonado (chuva) e jogado de novo (4-0): fica o 2º jogo
- **2017/18:** a 1ª e a 2ª divisão juntas num turno único de 14 clubes (13 jogos cada)
- **2018/19:** Tigers x North Side (04/11/2018) foi abandonado depois de uma briga (10 expulsos) e a derrota por 0-3 foi dada aos dois ("awarded a 0-3 loss against both"): o jogo fica sem vencedor e a tabela da página, que conta a derrota para os dois, é a classificação (por isso a tabela diverge em um jogo para os dois clubes)
- **2019/20:** parou em março pela covid-19 e terminou em agosto de 2020 (a 11ª rodada)
- **2022:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final)
- **2022:** "2022" no lugar da 2021/22, como na lista (temporada de janeiro a maio)
- **2022/23:** fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final)
- **2023/24:** Elite x Academy foi abandonado no intervalo (tiroteio) e jogado de novo (2-1): fica o 2º jogo
- **2024/25:** a página tem só a tabela final (nenhum jogo); o Alliance desistiu no meio da temporada e o Cayman Brac e o Roma United, da 2ª divisão, foram chamados para a 1ª
- **2025/26:** campeão o Elite SC, um ponto à frente do Academy

### Identidade dos clubes

Regras em `coleta/cay-1/clubes_cay.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão das Ilhas Cayman: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesc/caymanchamp.html, em data/coleta/cay-1/rsssf/) e as notas de troca de nome das páginas das temporadas (caymanAA.html
e caymanAAAA.html). Os erros de digitação das páginas ("Scholars Internatioal", "Nisssan United", "Bodden Toewn", "Nortn
Side", "Slite", "Strikes", "Weast Bay United", "McApline", "Inkeepers") vão para o clube certo:
- Scholars International (West Bay) = Western Scholars (até 1981/82: "Western Scholars were renamed Scholars International
  after the season") = Scholars FC = Scholars (West Bay) = Scholars International FC/SC (a lista soma os 21 títulos);
- By-Rite Stars (George Town) = By-Rite Stars 'A' (1973/74) = Benfica (1974/75 e 1975/76: "By-Rite Stars were renamed
  Benfica"); o By-Rite Stars 'B' (1973/74, o 2º time do clube na mesma liga) fica à parte;
- Hadsphaltic Eagles = Royal Eagles (1970/71) = Eagles United ("Royal Eagles renamed Eagles United at end of September",
  1971/72); o Hadsphaltic Mets (1970/71) é outro clube; o Barclays Eagles e o West Bay Eagles (os dois em 1981/82) e o
  Barclays (campeão de 1975/76) ficam à parte;
- West Bay Lions = Lions = Fiat Lions (1972/73: "West Bay Lions played as Fiat Lions during this season") = Republic Lions
  (1980/81: "Republic Lions formerly known as (West Bay) Lions") = Lions 'A' (1973/74); o Lions 'B' (1973/74, "West Bay
  Lions 'B'") fica à parte;
- McAlpine = Clan McAlpine (George Town; "Clan McAlpine FC were new entrants", 1974/75);
- Cayman National Bank = CNB = CNB FC = Cayman National Bank SC (em setembro de 1997, "CNB and West Bay United merged into
  Cayman National Bank Sports Club": fica a linha do CNB, com o nome; o West Bay United, até 1996/97, fica à parte);
- Strikers FC (George Town) = PC Strikers = PC Warriors (1980/81: "PC Warriors aka PC Strikers") = SR Strikers (1985/86 e
  1987) = RC Strikers (1992/93 a 1994/95) = Strikers (a lista conta os 5 títulos do "Strikers FC" com os de PC Strikers,
  1983/84, e SR Strikers, 1987); em 1996/97 o Strikers e o Yobbo Rangers se fundiram no George Town SC ("Strikers and
  Yobbo Rangers merged into George Town SC"), que fica à parte (a lista conta os títulos dele à parte); o Commodity
  Strikers (1978/79) fica à parte, por falta de fonte que o ligue;
- Innkeepers = Holiday Inn Strikers (1978/79: "Innkeepers were renamed Holiday Inn Strikers for this season") = DJ Lions
  (1987: "Innkeepers were renamed DJ Lions"); não é o Strikers FC;
- George Town SC = George Town FC (1996/97) = George Town = GTSC;
- Western Union FC (George Town) = Western Union = Western U = Money Express (2005/06: "former Western Union") = WD United
  (2006/07: "Money Express were renamed WD United; they were expelled on Mar 16"); antes, como Island Air, só jogou a 2ª
  divisão ("Island Air were renamed Western Union FC in January 1999");
- East End United = East End FC (2004/05: "former East End FC") = East End = East End U/UFC/SC = PC East End (1996/97);
- Nissan United = Bodden Town Nissan (1983/84; presumido pelo patrocinador, o Nissan United aparece no ano seguinte);
  Bodden Town FC = Bodden Town = Bodden Town Reunited (1992/93) fica à parte;
- Cayman Turtle Farm = Mariculture (1978/79: "Mariculture later renamed Cayman Turtle Farm");
- Roma United = Roma = Roma FC = Roma United SC; Tigers FC = Tigers = Savannah Tigers (2017/18); Elite SC = Elite = Elite FC;
  Future SC = Future = Future FC; Sunset FC = Sunset = Sunset United (FC); North Side SC = North Side = Northside = North
  Side FC; Academy SC = Academy = Academy FC; Cayman Athletic SC = Cayman Athletic(s); Latinos FC = Latinos; FC
  International = International; Naya Sporting = Naya (FC); Alliance FC = Alliance; Cayman Brac FC = Cayman Brac; Police
  = RCI Police (Royal Cayman Islands Police); Ramoon's Rangers = Ramoon Rangers; Roper's Rovers = Rope's Rovers; Her
  Majesty's Prison = HM Prison; Traffic United; West Bay Dodgers = Dodgers; Kiwanis (North Side);
- separados por falta de fonte que os ligue: Cable & Wireless (1971/72), Aliens and Exiles (1972/73) e Cable & Wireless
  Exiles (1978/79); The Aliens (1971/72);
- homônimo de clube do banco ou de outro pacote leva o país: Juventus, Saprissa, Celtic, Ajax, Boca Juniors, Police (do
  banco), Strikers FC (aia-1), Barclays (ken-1), Cable & Wireless (brb-1), e também Leeds United e Honduras (Ilhas Cayman).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos** (1): 2024/25.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Ilhas Cayman (cay-1): 34 das 55 edições têm só parte dos jogos. A fonte da RSSSF até 2007/08 é o jornal (Caymanian Weekly, Cayman Compass), com jogos sem placar e tabelas do meio do campeonato (a observação "classificação: ..." diz de onde vêm a posição e os números, em 19 edições); 2000/01 (um jogo) e 2024/25 têm só a tabela final, e 2002/03 só 14 jogos. A 2011/12 tem os 84 jogos do ogol desde 24/12 (CAY1-007, D-78/D-139); a classificação é a tabela da RSSSF, e os gols de Elite, Bodden Town e Future diferem dos jogos.
- Fonte que resolveria: o arquivo do Cayman Compass (Cayman Compass Archives, que a RSSSF já usa) e a CIFA. Para 2022 e 2022/23, o site da CIFA ou o ogol (1970/71 a 2025/26, em data/cache/ogol-cay-1/). A 2024/25 do ogol (77 jogos, 193332.json) não serve: a página mistura jogos de 2023/24 (CAY1-012), e fica fora.
- Identidades presumidas ou separadas por falta de fonte: Bodden Town Nissan = Nissan United; PC East End = East End United; o Commodity Strikers (1978/79) separado do Strikers FC; o Cable & Wireless (1971/72) separado do Cable & Wireless Exiles (1978/79); o Barclays, o Barclays Eagles e o West Bay Eagles à parte.
- Ficaram fora: as copas, a 2ª divisão, as ligas de Cayman Brac e das comunidades, a CIFA Master League 2006 e a 2026/27 (entra depois do fim da temporada). Não há hora, estádio nem cartões; os gols com autor são só de 2007/08 a 2009/10. Artilheiros em 12 temporadas, de 2000/01 a 2025/26 (13 linhas), onde a RSSSF e a Wikipédia en se conferem (CAY1-008, D-75); o de 2002/03 vai com o clube da página (FC International).
- Rebaixados: Roma United 2008/09 e Cayman Athletic SC 2016/17 sem a marca (NAO_REBAIXADOS); East End 1991/92, Sunset 2000/01 e Future 2023/24 ficam rebaixados, com a nota de que jogaram a edição seguinte. 1989/90: Boca Juniors 7º e Nissan United 8º pelo desempate.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/cay-1.md`):

- CAY1-001 (alta) B rebaixados — 1989/90: a nota da página diz "Soweto (ninth) relegated" (linha 105 do HTML); o Soweto United não joga a 1ª divisão de 1990/91 (só volta em 1998/99, promovido da 2ª divisão em 1997/98) | SUGESTÃO: marcar Soweto United como rebaix
- CAY1-002 (alta) B rebaixados — 1990/91: a página dá, logo abaixo do "Top Final Table", "Relegated:" numa linha e os dois nomes nas linhas de baixo ("Hadsphaltic Eagles", "Ramoon Rangers"); nenhum dos dois joga 1991/92 (entram Hurlstone e East End, promovidos) 
- CAY1-003 (alta) B rebaixados — 2013/14: a página diz "NB: Academy lost the relegation playoff against Cayman Brac" (linha 178), e a de 2014/15 traz "Promoted: Academy" (o Academy jogou a 2ª divisão em 2014/15 e não está na tabela da 1ª) | SUGESTÃO: marcar Acad
- CAY1-004 (media) B rebaixados — 2008/09; 2016/17 (e notas em 1991/92, 2000/01, 2023/24): o rebaixamento foi desfeito depois: cayman2010 linha 247 "[*] Roma FC enter instead of Latinos FC as the latter failed to meet certain requirements"; cayman2017 linhas 192-194 "later Cayman Brac were promoted (along with
- CAY1-005 (baixa) B classificação — 1989/90: a página diz "Nissan and Boca (tied for seventh) play off against eighth place and relegation" e o Boca ganhou (3-2): Boca 7º e Nissan 8º; os números da tabela de 19/01 são do meio da temporada | SUGESTÃO: Boca Juniors (
- CAY1-006 (media) A edições (aviso) — 1974/75 a 1996/97 (17 edições), 2002/03, 2006/07, 2007/08; 1984/85: as tabelas usadas: 1974/75 Nov 4; 1975/76 Mar 11; 1976/77 Feb 22; 1977/78 Halfway (Feb 21); 1978/79 a tabela da divisão em duas ("Table at split"); 1979/80 Mar 11; 1980/81 Nov 11; 1981/82 Nov 25; 1983/84 Feb 13; 1984/85 
- CAY1-007 (media) C jogos (fonte nova) — 2011/12: o ogol (cache da coleta, data/cache/ogol-cay-1/35022.json, baixado só para os escudos) tem os 84 jogos (8 clubes, 3 turnos, de 18/09/2011 a 09/05/2012); a soma dá a tabela da RSSSF em vitórias, empates, derrotas e pontos
- CAY1-008 (media) D artilheiros — 2000/01, 2001/02, 2002/03, 2003/04, 2010/11, 2013/14, 2018/19, 2019/20, 2022/23, 2023/24, 2024/25, 2025/26: RSSSF e Wikipédia en (Top goalscorers) dão o mesmo artilheiro e os mesmos gols: 2000/01 Anthony Fogarty (George Town) 21; 2001/02 Gary Whittaker (George Town) 23; 2003/04 Michael Wilks (George Town) 12; 2010/11 Dwayne Wr
- CAY1-009 (baixa) E clubes (cidade) — todas: a Wikipédia en (Clubs) dá George Town para Academy, Roma United e Sunset, e a es dá George Town para o 345 FC | SUGESTÃO: cidade George Town nos quatro (os outros 42 são de anos antigos, sem fonte); fonte: https://en.wik

## 10. Arquivos e comandos

Código em `coleta/cay-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Ilhas Cayman para data/coleta/cay-1/rsssf/: a lista de campeões |
| `clubes_cay.py` | Identidade dos clubes da 1ª divisão das Ilhas Cayman: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão das Ilhas Cayman (cay-1), uma por título, como na lista de campeões da RSSSF (tablesc/caymanchamp.html). |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão das Ilhas Cayman, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão das Ilhas Cayman e grava o pacote em data/coleta/cay-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão das Ilhas Cayman nas páginas da RSSSF (data/coleta/cay-1/rsssf/) com o leitor |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/, via blz-1). Nas Ilhas Cayman não há 2ª fonte dos jogos: |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/cay-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-cay-1/`.
- Pacote: `data/coleta/cay-1/pacote/`; relatório: `docs/coleta/cay-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/cay-1/baixar_rsssf.py
python coleta/cay-1/importar.py
python coleta/cay-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py cay-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

