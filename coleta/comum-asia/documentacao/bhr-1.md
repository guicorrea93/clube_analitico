# Campeonato Bareinita (`bhr-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/bhr-1/pacote/`, do código `coleta/bhr-1/` e do relatório `docs/coleta/bhr-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 70, de 1956/57 a 2025/26; 41 sem jogos.
- **Jogos:** 2875 (2875 com placar); **gols:** 8345; **gols com autor:** 306 (4%); **cartões:** 0.
- **Clubes:** 25; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 34 edições; **tabelas publicadas guardadas para conferência:** 375 linhas.
- **No banco:** ainda não; **último commit do pacote:** 0faf1f25.
- **Observação da competição:** liga nacional desde 1956/57 (Bahraini Premier League; liga de classificação em 2002 e 2008/09; First Division League de 2009/10 a 2016/17); de 1956/57 a 1982/83 e em vários anos dos 80 e 90 só os campeões

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 70. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1956/57 a 2025/26, as 70 edições da lista de campeões da RSSSF, "Number of Titles (70, since 1957)", a mesma contagem da Wikipédia e do ogol; 2026/27, em andamento, fica de fora). A temporada é a da lista, com dois anos (a RSSSF usa o ano final: 1957 é a 1956/57; a liga de classificação de fevereiro a maio de 2002 é a 2001/02). Campeão: a lista da RSSSF (`bahchamp.html`). Títulos: Al-Muharraq 36, Al-Riffa 14, Bahrain Club 5, Al-Ahli de Manama 5, Al-Hidd 2, Al-Khaldiya 2, Al-Nasr (Bahrein) 1, Al-Najma de Manama 1, Al-Hala 1, East Riffa 1, Busaiteen 1, Malkiya 1.

**Fontes:** RSSSF (`data/coleta/bhr-1/rsssf/`, pasta `tablesb/`: as 34 páginas de temporada que a lista de campeões liga, com a tabela e as rodadas com as datas; autores só em 2003/04 e 2005/06); ogol (competição "liga-barenita", id 821, jogos em 2009/10, 2012/13, 2013/14 e de 2015/16 em diante, `data/coleta/bhr-1/ogol/` e `data/cache/ogol-bhr-1/`); Wikipédia em inglês (artigos das temporadas: tabela de 1983/84 em diante e a matriz de resultados em 2009/10, 2011/12, 2019/20 e de 2022/23 em diante; os artigos dos clubes, em `data/coleta/bhr-1/wikipedia/clubes/`) e em árabe (os artigos do Al-Najma, do Al-Shabab e do Al-Ittihad, em `wikipedia/clubes_ar/`). Pendências de fonte de 26/12/2026: Soccerway (`coleta/bhr-1/soccerway.py`, cache `data/cache/sw-bhr-1/`): os 55 jogos de 2010/11 (fecham a tabela da RSSSF nos 8 clubes), a data de 85 jogos de 2011/12 e 2 jogos que a matriz não tem, e a data do jogo de 2025/26 que o ogol copiou; kooora (notícia de 11/02/2012, `data/cache/kooora-bhr-1/`): os outros 2 jogos de 2011/12, que passa a ter os 90 e fecha a tabela da RSSSF nos 10 clubes.

**Clubes:** 25, todos do Bahrein. Nome na grafia da Wikipédia em inglês, sem "SC"/"Club" (menos Bahrain Club e Manama Club), com a cidade quando o nome já é de um clube de outro país (Al-Ahli de Manama, Al-Najma de Manama, Al-Shabab de Manama, Al-Ittihad de Manama, Al-Qadisiya de Manama, Al-Ittifaq de Maqaba, Al-Tadamun de Buri) e com o país quando nem a cidade se sabe (Al-Nasr (Bahrein), o campeão de 1958/59; Al-Khaleej (Bahrein), de 1988/89). Identidade pela regra D-29 a (motivos no `coleta/bhr-1/clubes_bhr.py`): Al-Riffa = West Riffa (troca de nome em 2001; a RSSSF: "Riffa (includes West Riffa)"); Bahrain Club = Bahrain (+ Al-Khaleej em 2002); Al-Hidd = Al-Sahel (fusão de 2002 do Qalali e do Hidd, rebatizada Al-Hadd em 2006/07; o clube guarda a fundação do Hidd, 1945); Al-Najma de Manama = Al-Hilal (1996-2001) = Al-Wehda (1977-1996) = Al-Arabi, o campeão de 1974/75 (a linhagem do artigo em árabe do Al-Najma, com a fonte do jornal Al-Ayam, e do artigo da liga na Wikipédia em inglês, "Al-Arabi (Al-Najma SC now)"; o "Al-Arabi" da fusão do Al-Ittifaq de 2002 é outro, o de Daraz, de 1984; confirmado pelas conquistas do Al-Najma no Al-Ayam); separados: Al-Qadisiya de Manama, Qalali, Jidhafs (no Al-Shabab de 2001), Al-Ittifaq de Maqaba e Al-Tadamun de Buri (fusões de 2002), East Riffa.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora; jogos anulados (2010/11: o Al-Shabab e o Malkiya, que desistiram) ficam de fora. Jogos: a RSSSF; o ogol em 2025/26 (a RSSSF só tem a tabela), com o placar da matriz da Wikipédia onde os dois discordam e a tabela da RSSSF fecha com ele; a matriz da Wikipédia em 2011/12 (com o Soccerway e o kooora); o Soccerway em 2010/11. O mando: o da lista da RSSSF (quase todos os jogos no Estádio Nacional; a lista às vezes põe o mesmo clube na frente nos dois jogos do par); onde a matriz da Wikipédia tem os dois jogos do par, o mando sai dela. Correções com prova em `coleta/bhr-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; em 1999/00, o mata-mata e depois cada fase. Pontos por vitória tirados da tabela (2 até 1994/95, 3 de 1995/96 em diante). Rebaixado: o marcado na tabela e os de `explicacoes.REBAIXADO` (repescagem perdida e abaixo da linha cheia: 2003/04, 2004/05, 2006/07, 2008/09, 2023/24); sem a marca os readmitidos (1998/99 e 2005/06, rebaixamento anulado); conferido com a temporada seguinte. Mando do Soccerway em 5 jogos (`explicacoes.MANDO_SW`). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor e a temporada tem todos os jogos (nenhuma temporada). Hora (só em 2025/26): a do Bahrein (o ogol dá a de Brasília; conferida com o Soccerway, 96 de 96 iguais em UTC). Data (D-228, 25/12/2026): o jogo de um cabeçalho com vários dias ("Round 2 [Dec 2-4]") fica sem data, com "data entre 2 e 4/12 (a página dá só o intervalo)" na observação: 82 jogos, todos de 1998/99 (os outros cabeçalhos de vários dias das páginas são de copas).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 27.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (43): 1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 2000/01.
- **Edições com menos jogos que o esperado:** 1994/95 (6 de 90), 2000/01 (66 de 132).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1950s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 198 | 56% | 0% | 94% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1104 | 100% | 0% | 100% | 0% | 0% | 0% | 9% | 0.0 |
| 2010s | 10 | 865 | 100% | 0% | 89% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 708 | 100% | 19% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1956/57 a 1982/83:  clubes
- 1983/84 a 1984/85: 9 clubes
- 1985/86 a 1987/88:  clubes
- 1988/89: 10 clubes
- 1989/90 a 1993/94:  clubes
- 1994/95: 10 clubes
- 1995/96: 4 clubes
- 1996/97:  clubes
- 1997/98 a 1998/99: 10 clubes
- 1999/00 a 2000/01: 12 clubes
- 2001/02: 18 clubes
- 2002/03 a 2005/06: 10 clubes
- 2006/07 a 2007/08: 12 clubes
- 2008/09: 19 clubes
- 2009/10: 10 clubes
- 2010/11: 8 clubes
- 2011/12 a 2021/22: 10 clubes
- 2022/23 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1956/57 a 1982/83: 
- 1983/84 a 1984/85: 2
- 1985/86 a 1987/88: 
- 1988/89: 2
- 1989/90 a 1993/94: 
- 1994/95: 2
- 1995/96: 3
- 1996/97: 
- 1997/98 a 2025/26: 3

**Nome oficial:**

- 1956/57 a 2000/01: Bahraini Premier League <ano>
- 2001/02: Bahraini Classification League <ano>
- 2002/03 a 2007/08: Bahraini Premier League <ano>
- 2008/09: Bahrain Classification Soccer League <ano>
- 2009/10 a 2016/17: Bahrain First Division League <ano>
- 2017/18 a 2025/26: Bahraini Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1956/57 a 1982/83: pontos corridos (sem a tabela: só o campeão)
- 1983/84: pontos corridos, 9 clubes (só os jogos e os pontos da tabela final)
- 1984/85: pontos corridos, 9 clubes (sem jogos: só a tabela final)
- 1985/86 a 1987/88: pontos corridos (sem a tabela: só o campeão)
- 1988/89: pontos corridos, 10 clubes (só a tabela do meio do turno e o campeão)
- 1989/90 a 1993/94: pontos corridos (sem a tabela: só o campeão)
- 1994/95: pontos corridos, 10 clubes (jogos incompletos)
- 1995/96: quadrangular final, 4 clubes em turno único (só a fase final, sem os jogos; a primeira fase não é conhecida)
- 1996/97: pontos corridos (sem a tabela: só o campeão)
- 1997/98: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1998/99: pontos corridos, 10 clubes
- 1999/00: primeira fase (2 grupos), segunda fase (2 grupos), grupo do rebaixamento, semifinais, disputa do 3º lugar, final
- 2000/01: pontos corridos, 12 clubes (jogos incompletos)
- 2001/02: pontos corridos, 18 clubes
- 2002/03 a 2005/06: pontos corridos, 10 clubes
- 2006/07 a 2007/08: pontos corridos, 12 clubes
- 2008/09: pontos corridos, 19 clubes
- 2009/10: pontos corridos, 10 clubes
- 2010/11: pontos corridos, 8 clubes
- 2011/12 a 2021/22: pontos corridos, 10 clubes
- 2022/23 a 2025/26: pontos corridos, 12 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1999/00: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Semifinais (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 34 edições

**Observações das edições:**

- 1983/84: a RSSSF e a Wikipédia só têm os jogos e os pontos de cada clube (2 pontos por vitória)
- 1984/85: na última rodada o Muharraq perdeu por W.O. o jogo com o Al-Ahli, por indisciplina (RSSSF: "had they won the match, they would have won the championship")
- 1988/89: a RSSSF só tem a tabela do meio do turno (9 rodadas, "Table at half-way stage") e o campeão ("Champions at end of season: Bahrain"); a classificação final só tem o campeão
- 1994/95: a RSSSF tem a tabela final e só 6 resultados soltos ("Known results", sem a data)
- 1995/96: a RSSSF e a Wikipédia só têm o quadrangular final ("Championship Playoff", 4 clubes, sem os jogos); a primeira fase não é conhecida; classificação: cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela)
- 1998/99: a RSSSF dá a data só de alguns jogos; nos outros, só o intervalo dos dias da rodada ("Round 2 [Dec 2-4]"): pela D-228, o jogo fica sem a data, com "data entre ..." na observação
- 1999/00: depois da 1ª fase a RSSSF diz que o Al-Hilal não caiu e o Qalali também subiu: 12 clubes em dois grupos; a tabela da 1ª fase da RSSSF dá 11 pontos ao Qalali com 2 vitórias, 4 empates e 4 derrotas (seriam 10; os jogos fecham com as vitórias, os empates e os gols); a Wikipédia copia com "1 bonus point?"; fica o número da RSSSF, sem explicação; Qalali: +1 ponto(s) nas tabelas da RSSSF (punição ou bônus); classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois cada fase, da última para a primeira; entre os eliminados na mesma fase, pelos pontos da última fase de liga que todos jogaram (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as tabelas das fases de grupos (sem o mata-mata); correção na página da RSSSF: Championship Playoff, grupo A, 6ª rodada: o jogo abandonado aos 77 minutos com 0-2 conta na tabela da RSSSF com esse placar (Muharraq 6 jogos, 4-2-0, 15-8; East Riffa 6 jogos, 3-1-2, 11-8; sem ele os dois ficam com 5 jogos e 2 gols a menos): o resultado foi mantido
- 2000/01: a RSSSF só tem os jogos do 1º turno (11 rodadas); Malkiya: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2001/02: liga de classificação de fevereiro a maio de 2002, turno único com 18 clubes, depois das fusões de clubes da reforma de 2001/02 (RSSSF: "top-10 will build Premier Division 2002/03, bottom-8 will form First Division 2002/03"); Al-Muharraq e Al-Ahli empataram nos pontos (46): título do Muharraq pelo saldo
- 2007/08: a RSSSF dá 56 pontos ao Al-Muharraq com 16 vitórias, 4 empates e 2 derrotas (seriam 52; os jogos fecham com as vitórias, os empates e os gols); a Wikipédia copia com "+4?"; fica o número da RSSSF, sem explicação (o título não muda: o 2º tem 42); Al-Muharraq: +4 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2009/10: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2010/11: o Al-Shabab e o Malkiya desistiram e os jogos deles foram anulados (RSSSF: "withdrew, results annulled"): ficam fora da tabela e dos jogos; os jogos são os do Soccerway (a RSSSF só tem a tabela), com a data e a rodada dele; o Soccerway (e a tabela da Wikipédia, copiada dele) tem Al-Hala 1-0 Al-Najma de Manama em 24/05/2011 (14ª rodada), que a tabela da RSSSF não conta (13 jogos para os dois; sem ele os 8 clubes fecham, com ele o Al-Hala e o Al-Najma não fecham): fica de fora; jogos do Soccerway (55; a RSSSF só tem a tabela); 11 jogo(s) do Al-Shabab e do Malkiya (anulados) ficam de fora
- 2011/12: a RSSSF só tem a tabela; a matriz de resultados da Wikipédia tem 86 dos 90 jogos. Os 4 que faltam: Al-Hidd 0-0 Al-Ahli de Manama e Al-Hala 1-2 East Riffa (Soccerway, 17/03/2012), Al-Hala 3-1 Al-Ahli de Manama e Al-Hidd 1-0 Manama Club (kooora, 11/02/2012, abertura da 10ª rodada). East Riffa x Busaiteen fica 0-0 (Soccerway; a matriz dá 1-1). Com os 90 jogos, a tabela da RSSSF fecha nos 10 clubes. A data vem do Soccerway (o mesmo par e placar); jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos); East Riffa x Busaiteen: placar do Soccerway (0-0, 13/02/2012, com o Busaiteen na frente; a matriz da Wikipédia dá East Riffa 1-1 Busaiteen): com o 0-0 a tabela da RSSSF fecha no East Riffa e no Busaiteen (com o 1-1, os dois têm 1 gol pró e 1 contra a mais); o mando é o da matriz, que tem os dois jogos do par (o outro, Busaiteen 2-2 East Riffa, 02/12/2011, também no Soccerway); 4 jogo(s) que a matriz da Wikipédia não tem: Al-Hidd 0-0 Al-Ahli de Manama (Soccerway); Al-Hala 1-2 East Riffa (Soccerway); Al-Hala 3-1 Al-Ahli de Manama (kooora); Al-Hidd 1-0 Manama Club (kooora); 85 data(s) do Soccerway nos jogos da matriz (o mesmo par e placar)
- 2012/13: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Najma de Manama: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2013/14: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2015/16: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2016/17: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2017/18: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Ahli de Manama: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2018/19: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019/20: a temporada parou em março de 2020 pela covid-19; as rodadas 12 a 18 foram de agosto a outubro de 2020 (explicacoes.RETOMADA); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020/21: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2021/22: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2022/23: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 9 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2023/24: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2024/25: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2025/26: Al-Khaldiya x Al-Najma de Manama (2025-10-05): corrigido: o ogol põe o jogo da 11ª rodada (os outros dessa rodada são de 8 a 10/01/2026) em 05/10/2025, às 13:00 e com 1-3, o dia, a hora e o placar do Al-Khaldiya 1-3 Malkiya da 4ª rodada (cópia); a matriz de resultados da Wikipédia dá 3-0, que fecha a tabela da RSSSF; a data do ogol não serve; Al-Khaldiya x Al-Najma de Manama: data e hora do Soccerway (2026-01-09, 16:25)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Muharraq: 36
- Al-Riffa: 14
- Bahrain Club: 5
- Al-Ahli de Manama: 5
- Al-Hidd: 2
- Al-Khaldiya: 2
- Al-Nasr (Bahrein): 1
- Al-Najma de Manama: 1
- Al-Hala: 1
- East Riffa: 1
- Busaiteen: 1
- Malkiya: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1956/57 | Al-Muharraq | — |
| 1957/58 | Al-Muharraq | — |
| 1958/59 | Al-Nasr (Bahrein) | — |
| 1959/60 | Al-Muharraq | — |
| 1960/61 | Al-Muharraq | — |
| 1961/62 | Al-Muharraq | — |
| 1962/63 | Al-Muharraq | — |
| 1963/64 | Al-Muharraq | — |
| 1964/65 | Al-Muharraq | — |
| 1965/66 | Al-Muharraq | — |
| 1966/67 | Al-Muharraq | — |
| 1967/68 | Bahrain Club | — |
| 1968/69 | Al-Ahli de Manama | — |
| 1969/70 | Al-Muharraq | — |
| 1970/71 | Al-Muharraq | — |
| 1971/72 | Al-Ahli de Manama | — |
| 1972/73 | Al-Muharraq | — |
| 1973/74 | Al-Muharraq | — |
| 1974/75 | Al-Najma de Manama | — |
| 1975/76 | Al-Muharraq | — |
| 1976/77 | Al-Ahli de Manama | — |
| 1977/78 | Bahrain Club | — |
| 1978/79 | Al-Hala | — |
| 1979/80 | Al-Muharraq | — |
| 1980/81 | Bahrain Club | — |
| 1981/82 | Al-Riffa | — |
| 1982/83 | Al-Muharraq | — |
| 1983/84 | Al-Muharraq | Bahrain Club |
| 1984/85 | Bahrain Club | Al-Muharraq |
| 1985/86 | Al-Muharraq | — |
| 1986/87 | Al-Riffa | — |
| 1987/88 | Al-Muharraq | — |
| 1988/89 | Bahrain Club | — |
| 1989/90 | Al-Riffa | — |
| 1990/91 | Al-Muharraq | — |
| 1991/92 | Al-Muharraq | — |
| 1992/93 | Al-Riffa | — |
| 1993/94 | East Riffa | — |
| 1994/95 | Al-Muharraq | Al-Riffa |
| 1995/96 | Al-Ahli de Manama | Al-Muharraq |
| 1996/97 | Al-Riffa | — |
| 1997/98 | Al-Riffa | Al-Muharraq |
| 1998/99 | Al-Muharraq | Al-Ahli de Manama |
| 1999/00 | Al-Riffa | East Riffa |
| 2000/01 | Al-Muharraq | Busaiteen |
| 2001/02 | Al-Muharraq | Al-Ahli de Manama |
| 2002/03 | Al-Riffa | Al-Muharraq |
| 2003/04 | Al-Muharraq | Al-Riffa |
| 2004/05 | Al-Riffa | Al-Muharraq |
| 2005/06 | Al-Muharraq | Al-Ahli de Manama |
| 2006/07 | Al-Muharraq | Al-Riffa |
| 2007/08 | Al-Muharraq | Busaiteen |
| 2008/09 | Al-Muharraq | Al-Riffa |
| 2009/10 | Al-Ahli de Manama | Al-Muharraq |
| 2010/11 | Al-Muharraq | Al-Riffa |
| 2011/12 | Al-Riffa | Al-Muharraq |
| 2012/13 | Busaiteen | Al-Muharraq |
| 2013/14 | Al-Riffa | Manama Club |
| 2014/15 | Al-Muharraq | Al-Hidd |
| 2015/16 | Al-Hidd | Al-Muharraq |
| 2016/17 | Malkiya | Al-Riffa |
| 2017/18 | Al-Muharraq | Al-Najma de Manama |
| 2018/19 | Al-Riffa | Manama Club |
| 2019/20 | Al-Hidd | Al-Muharraq |
| 2020/21 | Al-Riffa | East Riffa |
| 2021/22 | Al-Riffa | Manama Club |
| 2022/23 | Al-Khaldiya | Manama Club |
| 2023/24 | Al-Khaldiya | Al-Riffa |
| 2024/25 | Al-Muharraq | Al-Khaldiya |
| 2025/26 | Al-Muharraq | Al-Khaldiya |

**Rebaixados marcados na classificação:** 57 em 26 edições (só onde a tabela publicada marca a queda); quem mais caiu: Budaiya (6), Bahrain Club (6), Sitra (5), Al-Hidd (4), Malkiya (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1999/00: Qalali +1
- 2000/01: Malkiya -3
- 2007/08: Al-Muharraq +4
- 2012/13: Al-Najma de Manama -3
- 2017/18: Al-Ahli de Manama -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bhr-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **1999/00 · 1:** «East Riffa   abd Muharraq      [abandoned at 0-2 in 77']» → «East Riffa   0-2 Muharraq      [abandoned at 0-2 in 77'; result stood]»: Championship Playoff, grupo A, 6ª rodada: o jogo abandonado aos 77 minutos com 0-2 conta na tabela da RSSSF com esse placar (Muharraq 6 jogos, 4-2-0, 15-8; East Riffa 6 jogos, 3-1-2, 11-8; sem ele os dois ficam com 5 jogos e 2 gols a menos): o resultado foi mantido

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 3)

- **1999/00:** a tabela da 1ª fase da RSSSF dá 11 pontos ao Qalali com 2 vitórias, 4 empates e 4 derrotas (seriam 10; os jogos fecham com as vitórias, os empates e os gols); a Wikipédia copia com "1 bonus point?"; fica o número da RSSSF, sem explicação
- **2011/12:** a RSSSF só tem a tabela; a matriz de resultados da Wikipédia tem 86 dos 90 jogos. Os 4 que faltam: Al-Hidd 0-0 Al-Ahli de Manama e Al-Hala 1-2 East Riffa (Soccerway, 17/03/2012), Al-Hala 3-1 Al-Ahli de Manama e Al-Hidd 1-0 Manama Club (kooora, 11/02/2012, abertura da 10ª rodada). East Riffa x Busaiteen fica 0-0 (Soccerway; a matriz dá 1-1). Com os 90 jogos, a tabela da RSSSF fecha nos 10 clubes. A data vem do Soccerway (o mesmo par e placar)
- **2007/08:** a RSSSF dá 56 pontos ao Al-Muharraq com 16 vitórias, 4 empates e 2 derrotas (seriam 52; os jogos fecham com as vitórias, os empates e os gols); a Wikipédia copia com "+4?"; fica o número da RSSSF, sem explicação (o título não muda: o 2º tem 42)

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 1)

- **2025/26 · 2025-10-05 · Al-Khaldiya · Al-Najma de Manama:** [gm = 3, gv = 0, data = None] o ogol põe o jogo da 11ª rodada (os outros dessa rodada são de 8 a 10/01/2026) em 05/10/2025, às 13:00 e com 1-3, o dia, a hora e o placar do Al-Khaldiya 1-3 Malkiya da 4ª rodada (cópia); a matriz de resultados da Wikipédia dá 3-0, que fecha a tabela da RSSSF; a data do ogol não serve

### Identidade dos clubes

Regras em `coleta/bhr-1/clubes_bhr.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga do Bahrein: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube na grafia da Wikipédia em inglês, sem "SC"/"Club"/"SCC" (Al-Muharraq, Al-Riffa, East
Riffa, Al-Hidd, Malkiya, Sitra, Isa Town, Busaiteen, Budaiya, Al-Khaldiya, A'Ali, Manama Club, Bahrain Club); com a
cidade quando o nome já é de um clube de outro país (Al-Ahli de Manama, Al-Najma de Manama, Al-Shabab de Manama,
Al-Ittihad de Manama, Al-Qadisiya de Manama, Al-Ittifaq de Maqaba, Al-Tadamun de Buri). Sem a cidade conhecida, o
Al-Nasr de 1958/59 e o Al-Khaleej de 1988/89 levam o país: "Al-Nasr (Bahrein)", "Al-Khaleej (Bahrein)" (a confirmar).
"Bahrain Club" é o clube de Muharraq (não a seleção). As grafias variam muito (Besaitin, Besaiteen, Busaiteen; Budaia,
Budaiya; Setra, Sitra; Malikiya, Malkiya; Hadd, Hidd; Essa Town, Isa Town; Jid Hafs, Jad Hafs; Khalidiya, Al
Khalidiya, Al-Khaldiya; Halla, Hala): a chave tira o "Al-", os apóstrofos, o "SC"/"Club"/"SCC" e a cidade.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês e em árabe (data/coleta/bhr-1/wikipedia/clubes/ e clubes_ar/, consulta de
23/12/2026), pelas notas da RSSSF (a página de 2002 lista as fusões daquele ano; a lista de campeões, bahchamp.html) e
pelas tabelas dos artigos das temporadas:
- troca de nome, o mesmo clube: Al-Riffa = West Riffa ("founded in 1953 as West Riffa Sports Club. In 2001, the club
  changed its name"; a RSSSF: "Riffa (includes West Riffa)"; em 2002 absorveu o Zallaq, "amalgamation of West Riffa and
  Zallaq"); Bahrain Club = Bahrain (em 2002 absorveu o Al-Khaleej, "amalgamation of Bahrain and Al-Khaleej": fica a
  história do Bahrain, o artigo "founded 1936"); Al-Hidd = Al-Sahel (2002: "amalgamation of Qalali and Hadd"; a
  RSSSF de 2006/07: "Al-Sahel apparently were renamed Al-Hadd during the season"; o artigo do Al-Hidd guarda a
  fundação do Hidd, 1945: o novo ficou com a história do Hidd); Al-Ahli de Manama = Al-Nusoor (o artigo: "formerly known
  as Al Nusoor");
- a linhagem do Al-Najma (artigo em árabe "نادي النجمة (البحرين)", com a fonte do jornal Al-Ayam de 2023, «الفجر» الذي
  استحال هلالاً.. ثم اكتمل «نجمة»): o Al-Arabi (1960) entrou em 1977 na fusão com o Al-Yarmouk, o Al-Walaa e o Al-Watani,
  com o nome Al-Wehda; em 1996 o Al-Wehda se fundiu com o Al-Qadisiya com o nome Al-Hilal (os do Al-Qadisiya voltaram
  depois ao clube deles, em Salmaniya); em 2001 o Al-Hilal se fundiu com o Al-Qadisiya, o Ras Al-Rumman e o Nabih Saleh
  com o nome Al-Najma ("pode-se considerar que o Al-Najma começou como Al-Fajr, depois Al-Arabi, depois Al-Wehda, depois
  Al-Hilal e, por fim, Al-Najma"). O artigo em inglês do Al-Najma diz o mesmo ("merged with Al Wahda ... and Al-Arabi,
  which won ... the 1974–75 Bahraini Premier League; then with Al-Hilal, Al-Qadisiya ... in 2002") e o da liga põe o
  campeão de 1974/75 como "Al-Arabi (Al-Najma SC now)". Fica um clube só: Al-Najma de Manama = Al-Hilal (1996-2001) =
  Al-Wehda (1977-1996) = Al-Arabi (o campeão de 1974/75). A RSSSF diz que o Al-Ittifaq de 2002 tem um "Al-Arabi" entre
  os fundadores: é outro Al-Arabi, o de Daraz, de 1984 (o artigo em inglês do Al-Arabi: "another franchise of Al-Arabi
  formed from mergers of several clubs with Al Ittifaq Daraz in 1984"). Confirmado em 24/12/2026 pelo próprio
  artigo do Al-Ayam (Abdullah Al-Babtain, "com base nos registros oficiais do Reino do Bahrein"; cópia do Archive de
  31/05/2023): nas conquistas do Al-Najma está "الدوري العام ... 1974-1975م" (o título de 1974/75 é da linhagem e o
  clube ficou com a história, D-29 a). A RSSSF conta o título como do "Al-Arabi", sem dizer de quem é hoje; o site
  da federação (BFA) e o kooora não foram achados;
- separados: Al-Qadisiya de Manama (Salmaniya; entrou no Al-Najma em 2001) ≠ Al-Najma; Qalali ≠ Al-Hidd (entrou no
  Al-Sahel em 2002 e voltou a jogar com o próprio nome na 1ª divisão em 2008/09); Al-Shabab de Manama (2001, fusão de
  sete clubes, entre eles o Jidhafs: clube novo, "founded 2001") ≠ Jidhafs; Al-Ittifaq de Maqaba e Al-Tadamun de Buri
  (fusões de 2002, clubes novos); Al-Khaleej (Bahrein) ≠ Bahrain Club; East Riffa ≠ Al-Riffa; Al-Khaldiya (fundado em
  2020) ≠ os outros; Al-Nasr (Bahrein), o campeão de 1958/59, fica como o clube de hoje que a RSSSF e a Wikipédia ligam
  ("Al-Nasr Cultural and Sports Club"), separado do Al-Najma (o artigo em árabe diz que um Al-Nasr de 1958 se fundiu ao
  Al-Wehda daquele tempo no Al-Fajr, mas não liga o título a ele).
- pendências de fonte de 26/12/2026 (cidade e identidade do Al-Nasr e do Al-Khaleej): a busca da Wikipédia em árabe
  (API de busca: "نادي النصر البحرين", "نادي الخليج البحرين") não acha artigo dos dois; a busca na web (kooora, notícias
  em árabe e inglês) não achou a cidade nem o destino dos dois. Nada muda. As grafias do Soccerway ("Malkia", "Al Shabbab") entraram nas regras.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a Amir Cup / King's Cup, a FA Cup, a Crown Prince Cup, a Super Cup, a Federation Cup, a Elite Cup, a 2ª divisão, a repescagem ("Promotion/Relegation Playoff", "Playoff Against Ninth Place") e a liga de empresas; o torneio de 1931 (Muharraq) e o de 1951 (BAPCO), com a Força Aérea e empresas, que a RSSSF não conta; 2026/27.
- **Edições sem jogos:** 41 (1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1995/96, 1996/97, 1997/98).
- **Edições sem jogos** (41): 1956/57, 1957/58, 1958/59, 1959/60, 1960/61, 1961/62, 1962/63, 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1995/96, 1996/97, 1997/98.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- 2000/01 só tem o 1º turno (66 de 132 jogos) e 1994/95 só 6 resultados; 1983/84, 1984/85, 1988/89, 1995/96 e 1997/98 não têm jogos; o Soccerway começa em 2002 e o goalzz/kooora antigo não está no Web Archive; os arquivos do jornal Al-Ayam/Akhbar Al-Khaleej poderiam completar.
- Sem cidade conhecida: Al-Nasr (Bahrein), campeão de 1958/59, e Al-Khaleej (Bahrein), de 1988/89; o kooora ou a lista de clubes do Ministério da Juventude e Esportes do Bahrein dariam a cidade (a busca na Wikipédia ar e na web de 26/12/2026 não achou).
- Pontos sem explicação na RSSSF: Qalali com +1 na 1ª fase de 1999/00 e Al-Muharraq com +4 em 2007/08 (a Wikipédia copia com '?'; o Soccerway de 2007/08 não tem a tabela na página); a imprensa da época explicaria.
- Identidade sem fonte depois da pesquisa de 24/12 e 26/12/2026 (onde se procurou está na docstring do clubes_bhr.py): Al-Nasr (Bahrein); Al-Khaleej (Bahrein).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/bhr-1.md`):

- BHR1-001 (media) B rebaixados — 1998/99; 2005/06: RSSSF: 2005/06 "eventually Bahrain's relegation was annulled and the top level extended to 12 clubs" (bah06); 1998/99 o Al-Hilal joga o grupo 2 de 1999/00 (bah00; a liga foi a 12). Herdado de UZB1-011 (readmitidos). | SU
- BHR1-002 (media) B rebaixados — 2003/04; 2004/05; 2006/07; 2008/09; 2023/24: RSSSF: 2004/05 "Manama lost playoff against Malikiya"; 2008/09 "Hadd relegated"; 2006/07 e 2023/24 "Relegation Playoff" e fora em seguida (2024/25: o Soccerway tem Al-Hidd 1-3 Malkiya na repescagem); 2003/04 10º abaixo d
- BHR1-003 (baixa) B saídas sem nota — 2000/01; 2009/10: RSSSF: 2000/01 sem marca (Qalali se funde no Al-Hidd em 2002); 2010/11 "withdrew, results annulled" (a nota está só em 2010/11). | SUGESTÃO: nota na linha ("fundiu-se no Al-Hidd em 2002"; "desistiu de 2010/11, jogos anul
- BHR1-004 (baixa) C mando — 2014/15; 2015/16; 2022/23: Soccerway (fonte nova) dá o outro mando nesses 5 jogos, o que equilibra o par. Nos outros 54 jogos em que o Soccerway dá o mando trocado, o par do pacote já é equilibrado (é só a ordem de quem aparece primeiro; quase tud
- BHR1-005 (baixa) D artilheiros — 2003/04-2024/25: A Wikipédia ar tem a lista "الهدافين" de 2003/04 a 2024/25 (ex.: 2006/07 Rico, Al-Muharraq, 25; 2021/22 Mahdi Abduljabbar, Manama, 17). Com a Wikipédia en das temporadas seriam 2 fontes (D-75), se não forem cópia uma da 

## 10. Arquivos e comandos

Código em `coleta/bhr-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga do Bahrein no ogol ("liga-barenita", id 821; as edições com o nome |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Bahrein para data/coleta/bhr-1/rsssf/: a lista de campeões (bahchamp.html) e as |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/bhr-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga do Bahrein pela lista da RSSSF (data/coleta/bhr-1/rsssf/bahchamp.html: "1957 |
| `clubes_bhr.py` | Identidade dos clubes da liga do Bahrein: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `explicacoes.py` | Correções e casos especiais da liga do Bahrein, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Bahrein, já com o nome de exibição dos clubes (clubes_bhr.py). A temporada é |
| `importar.py` | Monta o pacote do Campeonato Bareinita (bhr-1) em data/coleta/bhr-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Bahrein (data/coleta/bhr-1/rsssf/, pasta tablesb/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga do Bahrein em fases, pela página da RSSSF. Cópia do coleta/vie-1/parte2.py (o mesmo mecanismo, |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/bhr-1.md) a partir do pacote e de data/coleta/bhr-1/conferencia_detalhe.json. |
| `soccerway.py` | Soccerway (pendências de fonte, 26/12/2026): os jogos da página de resultados |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/bhr-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-bhr-1/`.
- Pacote: `data/coleta/bhr-1/pacote/`; relatório: `docs/coleta/bhr-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/bhr-1/baixar_ogol.py
python coleta/bhr-1/baixar_rsssf.py
python coleta/bhr-1/baixar_wikipedia.py
python coleta/bhr-1/importar.py
python coleta/bhr-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py bhr-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

