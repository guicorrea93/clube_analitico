# Campeonato Catariano (`qat-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/qat-1/pacote/`, do código `coleta/qat-1/` e do relatório `docs/coleta/qat-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 62, de 1963/64 a 2025/26; 32 sem jogos.
- **Jogos:** 3606 (3606 com placar); **gols:** 11200; **gols com autor:** 8751 (78%); **cartões:** 0.
- **Clubes:** 20; **artilheiros:** 43 edições com artilheiro (49 linhas, com empates).
- **Classificação final:** 62 edições; **tabelas publicadas guardadas para conferência:** 370 linhas.
- **No banco:** sim; **último commit do pacote:** 3d0db766.
- **Observação da competição:** Qatar League (1963/64 em diante; não oficial até 1971/72) e Qatar Stars League (2009/10 em diante)

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 62, de 1963/64 a 2025/26 (escopo aprovado pelo Guilherme em 02/12/2026): as 9 de 1963/64 a 1971/72 não oficiais (`oficial` = "não", só o campeão; RSSSF e Wikipédia) e as oficiais de 1972/73 em diante (Qatar League; Qatar Stars League de 2009/10 em diante). 1974/75 sem campeonato (sem edição). Campeão: a lista da RSSSF (`qatchamp.html`), igual à da Wikipédia em inglês ("Qatar Stars League", títulos por clube) nas 53 oficiais; nas não oficiais, a Wikipédia dá ao Qatar SC os 5 títulos do Al-Oruba (1966/67 a 1970/71), e a RSSSF os conta à parte (ver Clubes). Vice: o 2º da tabela da RSSSF (sem a página da temporada, só o campeão). Títulos oficiais: Al-Sadd 18, Al-Rayyan 8, Al-Duhail 8, Al-Arabi de Doha 7, Al-Gharafa 7, Qatar SC 3, Al-Wakrah 2.

**Fontes:** RSSSF (`data/coleta/qat-1/rsssf/`, pasta `tablesq/` do site: campeões de todos os anos; páginas de 1979/80, 1983/84, 1984/85, 1991/92, 1993/94 e de 1995/96 em diante; jogos de 1996/97 (4 rodadas), de 1998/99 a 2009/10 e de 2012/13 a 2024/25; autores dos gols de 1999/00 a 2005/06; a lista de artilheiros `qattops.html`, de 1972/73 a 2003/04); ogol (competição "liga-catari", jogos de 2008/09 a 2025/26: `data/coleta/qat-1/ogol/` e `data/cache/ogol-qat-1/`); Wikipédia em inglês (títulos por clube, artilheiros, a identidade dos clubes e, como terceira fonte, as temporadas 2003/04, 2009/10, 2010/11, 2011/12, 2016/17 e 2025/26, em `data/coleta/qat-1/wikipedia/`). Pendência de fonte de 25/12/2026: o site da liga (qsl.qa, "Doha Bank Stars League Archive", `baixar_qsl.py`, em `data/coleta/qat-1/qsl/`): de 2008/09 em diante o campeão, a tabela e os 20 primeiros artilheiros de cada temporada (em 18 das 18 o campeão e o vice iguais aos do pacote), e os jogos de 2010/11 e 2011/12 rodada a rodada, com a data e a hora local; o transfermarkt (`baixar_tm_gols.py`, em `data/coleta/qat-1/transfermarkt/`, 2011/12 em diante): o calendário (2ª fonte dos jogos de 2011/12) e os autores dos gols das rodadas (6782 gols, 2027 jogos). A ESPN não tem a liga.

**Clubes:** 20. Nome atual, na grafia da Wikipédia em inglês, com hífen; homônimo de clube de outro país leva a cidade (Al-Ahli de Doha, Al-Arabi de Doha, Al-Oruba de Doha). Identidade (escopo, 02/12): Al-Duhail = Lekhwiya = Al-Shorta (o El Jaish, que se juntou a ele em 2017, fica separado); Qatar SC = Al-Esteqlal; Al-Gharafa = Al-Ittihad. Do agente, pelos artigos dos clubes: Al-Khor = Al-Taawun; Al-Markhiya = Al-Ittifaq; Al-Oruba ≠ Qatar SC (a fusão de 1972 com o Al-Nasour fez um clube novo; decisão do Guilherme de 15/12, D-29 a). Regras em `coleta/qat-1/clubes_qat.py`.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação. Jogos: da RSSSF até 2007/08 e do ogol de 2008/09 em diante; o ogol e a RSSSF são casados pelo par de clubes e pela data mais perto (o par se repete nos três turnos de 2004/05 a 2008/09); onde os dois discordam, fica o placar que fecha a tabela da RSSSF, e a data da RSSSF quando a do ogol é a do dia seguinte. Correções com prova em `coleta/qat-1/explicacoes.py`. Jogos de desempate: o do título de 1979/80 (Al-Sadd 1-0 Al-Arabi) e o do rebaixamento de 2010/11 (Al-Ahli 1-0 Al-Siliya), em fases próprias. Classificação: a tabela da RSSSF, com o campeão em cima. Pontos por vitória tirados da tabela: 2 até 1991/92 e 3 de 1995/96 em diante; diferenças em `ajuste_pontos`. Rebaixado: o marcado na tabela da RSSSF, o perdedor do desempate e o perdedor da repescagem contra a 2ª divisão ("NB: ... relegated" da página; só o Al-Markhiya em 2023/24). Datas de 2010/11: as do qsl.qa (o ogol dá a data da rodada; com mais de 3 dias de diferença, jogo adiado, fica a do ogol). Datas (D-228, 25/12/2026): jogo da RSSSF em rodada de vários dias ("Round 2 [Nov 25,26]", "Round 1 [Dec 31, Jan 1]"; 1996/97, 1998/99 e 1999/00) fica sem data, com "data entre ... (a página dá só o intervalo)" na observação (76 jogos; nenhuma outra fonte tem o dia desses jogos); o jogo "[later]" de 1999/00 fica sem data, com "data desconhecida (a página: later, ...)". Autores dos gols do transfermarkt só onde somam o placar, lado a lado (gol contra com o clube que ganhou o gol). Autores da RSSSF: a grafia do mesmo jogador no mesmo clube vira uma só (`explicacoes.NOMES_JOGADOR`, revisão de 26/12/2026), o apelido entre aspas fica entre parênteses e, em 1996/97, entram os autores sem minuto. Artilheiro: até 2001/02 o publicado pela RSSSF (`qattops.html` e páginas das temporadas, conferido com a Wikipédia en; sem 1973/74, 1976/77, 1977/78 e 1979/80); de 2002/03 a 2005/06 a soma dos gols com autor (ao menos 95% dos gols com autor; o publicado diferente na observação; 2005/06 sem artilheiro pela D-75: a soma e a Wikipédia não se conferem); de 2008/09 em diante a lista oficial do qsl.qa (a soma do transfermarkt e a Wikipédia diferentes na observação; D-253); 2006/07 e 2007/08 sem artilheiro. Hora: a do Catar (o ogol dá a de Brasília; conferida com o transfermarkt, 95% iguais em UTC); em 2010/11 e 2011/12 a hora e o estádio do qsl.qa nos jogos com a mesma data e o mesmo placar (a hora da noite sem o "PM" ganha 12 h); nas rodadas 1 e 2 de 2009/10 (Ramadã, jogos às 21:00 e 23:00) a do qsl.qa onde o ogol troca a hora dos jogos do dia.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 28.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (34): 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98.
- **Edições com menos jogos que o esperado:** 1996/97 (17 de 72), 2010/11 (133 de 132).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 9 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 161 | 44% | 0% | 99% | 0% | 0% | 0% | 43% | 0.0 |
| 2000s | 10 | 1131 | 100% | 12% | 100% | 0% | 0% | 0% | 51% | 0.0 |
| 2010s | 10 | 1521 | 100% | 97% | 100% | 17% | 0% | 0% | 91% | 0.0 |
| 2020s | 6 | 792 | 100% | 100% | 100% | 0% | 0% | 0% | 98% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1963/64 a 1982/83:  clubes
- 1983/84 a 1984/85: 7 clubes
- 1985/86 a 1990/91:  clubes
- 1991/92: 9 clubes
- 1992/93 a 1994/95:  clubes
- 1995/96 a 2001/02: 9 clubes
- 2002/03 a 2008/09: 10 clubes
- 2009/10 a 2012/13: 12 clubes
- 2013/14 a 2016/17: 14 clubes
- 2017/18 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1963/64 a 1982/83: 
- 1983/84 a 1984/85: 2
- 1985/86 a 1990/91: 
- 1991/92: 2
- 1992/93 a 1994/95: 
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1963/64 a 2008/09: Qatar League <ano>
- 2009/10 a 2025/26: Qatar Stars League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1963/64 a 1978/79: sem tabela nem jogos: só o campeão
- 1979/80: pontos corridos (sem a tabela: só o jogo de desempate do título)
- 1980/81 a 1982/83: sem tabela nem jogos: só o campeão
- 1983/84 a 1984/85: pontos corridos, 7 clubes (sem jogos: só a tabela final)
- 1985/86 a 1990/91: sem tabela nem jogos: só o campeão
- 1991/92: pontos corridos, 9 clubes (sem jogos: só a tabela final)
- 1992/93: sem tabela nem jogos: só o campeão
- 1993/94: pontos corridos (sem jogos; a RSSSF só dá os dois primeiros da tabela)
- 1994/95: sem tabela nem jogos: só o campeão
- 1995/96: pontos corridos, 9 clubes (sem jogos: só a tabela final)
- 1996/97: pontos corridos, 9 clubes (jogos incompletos)
- 1997/98: pontos corridos, 9 clubes (sem jogos: só a tabela final)
- 1998/99 a 2001/02: pontos corridos, 9 clubes
- 2002/03 a 2003/04: pontos corridos, 10 clubes
- 2004/05 a 2008/09: pontos corridos, 10 clubes, 27 rodadas (três turnos)
- 2009/10 a 2012/13: pontos corridos, 12 clubes
- 2013/14 a 2016/17: pontos corridos, 14 clubes
- 2017/18 a 2025/26: pontos corridos, 12 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1979/80: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 2010/11: Liga (liga); Desempate do rebaixamento (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 36 edições
- lista de campeões: 26 edições

**Observações das edições:**

- 1963/64: campeonato não oficial (RSSSF e Wikipédia; o primeiro oficial é o de 1972/73)
- 1964/65: campeonato não oficial (RSSSF e Wikipédia; o primeiro oficial é o de 1972/73)
- 1965/66: campeonato não oficial (RSSSF e Wikipédia; o primeiro oficial é o de 1972/73)
- 1966/67: campeonato não oficial (RSSSF e Wikipédia; o primeiro oficial é o de 1972/73)
- 1967/68: campeonato não oficial (RSSSF e Wikipédia; o primeiro oficial é o de 1972/73)
- 1968/69: campeonato não oficial (RSSSF e Wikipédia; o primeiro oficial é o de 1972/73)
- 1969/70: campeonato não oficial (RSSSF e Wikipédia; o primeiro oficial é o de 1972/73)
- 1970/71: campeonato não oficial (RSSSF e Wikipédia; o primeiro oficial é o de 1972/73)
- 1971/72: campeonato não oficial (RSSSF e Wikipédia; o primeiro oficial é o de 1972/73)
- 1979/80: os dois primeiros empataram em pontos e o título foi decidido num jogo de desempate; a RSSSF não tem a tabela
- 1995/96: Al-Khor: +1 ponto(s) na tabela da RSSSF (punição ou bônus)
- 1996/97: 4 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228)
- 1997/98: Al-Gharafa: -3 ponto(s) na tabela da RSSSF (punição ou bônus)
- 1998/99: a RSSSF repete o mandante em 1 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável; 34 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228)
- 1999/00: a RSSSF repete o mandante em 1 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável; 38 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228)
- 2001/02: a RSSSF repete o mandante em 6 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável
- 2002/03: a RSSSF repete o mandante em 10 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável; Qatar SC: -1 ponto(s) na tabela da RSSSF (punição ou bônus)
- 2003/04: a RSSSF repete o mandante em 16 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável
- 2004/05: a RSSSF repete o mandante em 1 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável; artilheiro: a Wikipédia en dá o Sonny Anderson com 20 (na soma, 24); D-253: fica o número da soma (ao menos 95% dos gols com autor)
- 2005/06: a RSSSF repete o mandante em 1 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável; artilheiro: sem artilheiro (D-75: nenhuma fonte confere com outra): a soma dos gols com autor (379 de 384) dá o Sebastián Soria (Qatar SC) com 20; a Wikipédia en (2005–06 Qatar Stars League) dá o Carlos Tenorio (Al-Sadd) com 21 (na soma, 19)
- 2006/07: a RSSSF repete o mandante em 17 confronto(s) (mais jogos em casa do que os turnos permitem): o mando desses jogos não é confiável
- 2008/09: Qatar SC x Al-Khor: placar da RSSSF (o ogol dá 2-0)
- 2009/10: Al-Gharafa x Al-Khor (2009-09-12): corrigido: o ogol dá 21:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 1) dá 23:00; Al-Khor x Al-Sailiya (2009-09-18): corrigido: o ogol dá 21:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 23:00; Al-Sadd x Al-Ahli de Doha (2009-09-18): corrigido: o ogol dá 23:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 21:00; Al-Kharaitiyat x Al-Rayyan (2009-09-19): corrigido: o ogol dá 21:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 23:00; Qatar SC x Al-Arabi de Doha (2009-09-19): corrigido: o ogol dá 23:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 21:00; Al-Kharaitiyat x Al-Sadd (2009-09-25): corrigido: o ogol dá o Al-Kharaitiyat mandante; a RSSSF (qat2010) e a tabela de resultados da Wikipédia en (2009–10 Qatar Stars League) dão Al-Sadd 1-1 Al-Kharaitiyat (o Al-Kharaitiyat 0-2 Al-Sadd é o do returno); Al-Sailiya x Al-Kharaitiyat (2009-11-23): corrigido: o ogol dá o Al-Sailiya mandante nos dois jogos do par (23/11/2009 e 20/02/2010); o site da liga (qsl.qa, arquivo 2009/2010, Week 8: Al Kharaitiyat 1 - 1 Al Sailiya) e a tabela de resultados da Wikipédia en (2009–10 Qatar Stars League) (KHA_SAI 1–1, SAI_KHA 0–0) dão o Al-Kharaitiyat mandante no 1-1; a RSSSF (qat2010) dá o mando ao contrário nos dois jogos; Al-Wakrah x Qatar SC: placar da RSSSF (o ogol dá 1-1); Al-Sailiya x Umm Salal: placar da RSSSF (o ogol dá 0-2); 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2010/11: Al-Ahli de Doha x Al-Gharafa (2010-09-15): corrigido: jogo adiado da rodada 1: o ogol dá 15/09/2010, a data da rodada; o site da liga (qsl.qa, arquivo 2010/2011, Week 1: 2010-11-14 17:30 Al Ahli 1-7 Al Gharafa) e o transfermarkt (gesamtspielplan QSL 2010: Sun 14/11/10 Al-Ahli SC 1:7 Al-Gharafa) dão 14/11/2010; Al-Khor x Qatar SC (2010-09-20): corrigido: o ogol dá 2-5; a tabela de resultados da Wikipédia en (2010–11 Qatar Stars League) dá 3-5, e com ele o Al-Khor e o Qatar SC fecham com a tabela da RSSSF (a RSSSF não tem os jogos desta temporada); 61 datas do site da liga (qsl.qa) no lugar das do ogol; o ogol dá quase sempre uma data só para a rodada inteira (13 das 22 rodadas com todos os jogos no mesmo dia; o Al-Sadd x Al-Sailiya da rodada 13 no mesmo dia de dois jogos dos dois clubes na rodada 12); o site da liga (qsl.qa, arquivo da temporada 2010/2011, rodada a rodada) dá a data e a hora de cada jogo, com os 133 placares e mandos iguais aos do pacote. Entra a data do qsl.qa até 3 dias da do ogol (a mesma semana); com mais (jogo adiado), ou quando o qsl.qa põe o mesmo clube em dois jogos no mesmo dia, fica a do ogol, com a do qsl.qa na observação. Conferência em 2011/12 (já corrigida a data do Qatar SC x El Jaish): das 132 datas do qsl.qa, 128 iguais às do ogol e do transfermarkt; as outras 4 são de jogos adiados ou remarcados (o Al-Sadd 4-1 Al-Arabi de 16/01/2012 e o Al-Duhail 0-1 Al-Sadd de 20/11/2011, confirmados pela Wikipédia en, "2011–12 Al Sadd SC season", com a ficha do Soccerway, aparecem no qsl.qa em 23/10 e 29/11/2011; o Al-Wakrah x Al-Kharaitiyat e o Al-Rayyan x Al-Gharafa da rodada 7, em 28 e 29/11); em 2011/12 o qsl.qa ainda dá o Al-Ahli mandante contra o Al-Arabi (12/01/2012; o ogol, o transfermarkt e a Wikipédia dão o Al-Arabi) e Al-Ahli 0-1 El Jaish (09/03/2012; o ogol, o transfermarkt e a tabela da RSSSF dão 0-2); ficam as do ogol: Al-Rayyan x Al-Sadd (ogol 2011-02-05, qsl.qa 2011-03-02); Qatar SC x Al-Khor (ogol 2011-02-13, qsl.qa 2011-03-13); Al-Ahli de Doha x Al-Sadd (ogol 2011-03-05, qsl.qa 2011-03-02); Al-Ahli de Doha x Al-Wakrah (ogol 2011-03-23, qsl.qa 2011-03-27); hora e estádio do site da liga (qsl.qa) em 129 jogos (com a mesma data e o mesmo placar; em 5 a hora do ogol era outra); Al-Ahli de Doha e Al-Sailiya empataram em pontos no fim da tabela e jogaram o desempate do rebaixamento (Al-Ahli de Doha 1-0 Al-Sailiya); o Al-Sailiya caiu
- 2011/12: Qatar SC x El Jaish (2011-09-25): corrigido: o ogol dá 25/09/2011; o transfermarkt e o qsl.qa (Week 2, 24/09/11 20:30) dão 24/09/2011 (o dia seguinte nos jogos da noite); Umm Salal x Al-Ahli de Doha (2011-10-30): corrigido: o ogol dá Umm Salal 1-3 Al-Ahli (rodada 6) e Umm Salal 3-0 Al-Ahli (rodada 17), o Umm Salal mandante nos dois; o transfermarkt (gesamtspielplan 2011), o qsl.qa (Week 6, Al Ahli 3 - 1 Umm Salal, 30/10/2011) e a tabela de resultados da Wikipédia en (2011–12 Qatar Stars League) (AHL_UMM 3–1) dão o Al-Ahli mandante; Al-Gharafa x Al-Wakrah (2012-02-18): corrigido: o ogol dá 3-1; a tabela de resultados da Wikipédia en (2011–12 Qatar Stars League) dá 2-1, e com ele o Al-Gharafa e o Al-Wakrah fecham com a tabela da RSSSF (a RSSSF não tem os jogos desta temporada); hora e estádio do site da liga (qsl.qa) em 126 jogos (com a mesma data e o mesmo placar; em 10 a hora do ogol era outra); autores dos gols do transfermarkt (rodadas): 132 dos 132 jogos casados com os gols somando o placar; artilheiro: a Wikipédia en dá o Adriano com 18; D-253: fica o número da lista oficial (qsl.qa); a soma dos gols com autor do transfermarkt (373 de 373) dá Adriano (El Jaish) com 18
- 2012/13: 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols do transfermarkt (rodadas): 131 dos 132 jogos casados com os gols somando o placar; artilheiro: a Wikipédia en dá o Sebastián Soria com 19; D-253: fica o número da lista oficial (qsl.qa); a soma dos gols com autor do transfermarkt (376 de 378) dá Sebastián Soria (Al-Duhail) com 19
- 2013/14: autores dos gols do transfermarkt (rodadas): 181 dos 182 jogos casados com os gols somando o placar; artilheiro: a soma dos gols com autor do transfermarkt (544 de 553) dá Dioko Kaluyituka (Al-Ahli de Doha) com 21
- 2014/15: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols do transfermarkt (rodadas): 181 dos 182 jogos casados com os gols somando o placar
- 2015/16: 5 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols do transfermarkt (rodadas): 182 dos 182 jogos casados com os gols somando o placar
- 2016/17: Umm Salal x Al-Kharaitiyat (2016-11-04): corrigido: o ogol dá o Umm Salal mandante nos dois jogos do par (04/11/2016 e 04/02/2017); a RSSSF (qat2017) dá Al-Kharaitiyat 0-2 Umm Salal em 03/11/2016; autores dos gols do transfermarkt (rodadas): 180 dos 182 jogos casados com os gols somando o placar; artilheiro: a soma dos gols com autor do transfermarkt (566 de 570) dá Baghdad Bounedjah (Al-Sadd) com 24, Youssef El Arabi (Al-Duhail) com 24
- 2017/18: autores dos gols do transfermarkt (rodadas): 130 dos 132 jogos casados com os gols somando o placar
- 2018/19: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols do transfermarkt (rodadas): 130 dos 132 jogos casados com os gols somando o placar
- 2019/20: autores dos gols do transfermarkt (rodadas): 132 dos 132 jogos casados com os gols somando o placar
- 2020/21: autores dos gols do transfermarkt (rodadas): 126 dos 132 jogos casados com os gols somando o placar
- 2021/22: autores dos gols do transfermarkt (rodadas): 128 dos 132 jogos casados com os gols somando o placar; artilheiro: a Wikipédia en dá o Michael Olunga com 25 (artigo atualizado em 02/03/2022, antes do fim); D-253: fica o número da lista oficial (qsl.qa); a soma dos gols com autor do transfermarkt (414 de 424) dá Michael Olunga (Al-Duhail) com 22
- 2022/23: autores dos gols do transfermarkt (rodadas): 130 dos 132 jogos casados com os gols somando o placar
- 2023/24: autores dos gols do transfermarkt (rodadas): 131 dos 132 jogos casados com os gols somando o placar; o Al-Markhiya perdeu a repescagem contra o Al-Shahania (2ª divisão; Al-Markhiya 1-3 Al-Shahania) e caiu
- 2024/25: autores dos gols do transfermarkt (rodadas): 131 dos 132 jogos casados com os gols somando o placar
- 2025/26: Qatar SC 3-0 Al-Wakrah (2026-04-03), decidido fora de campo: jogo de 03/04/2026 marcado "DA" (decisão administrativa) no calendário do ogol; a tabela de resultados da Wikipédia en (2025–26 Qatar Stars League) dá o 1-4 de campo, mas a tabela final da RSSSF e a da própria Wikipédia (Qatar SC 9-5-8, 34-32; Al-Wakrah 7-6-9, 32-36) só fecham com 3-0 para o Qatar SC; Al-Shamal 3-0 Qatar SC (2026-04-13), decidido fora de campo: jogo marcado "DA" (decisão administrativa) no calendário do ogol; a tabela de resultados da Wikipédia en (2025–26 Qatar Stars League) dá 3-0 com a nota "Original match ended 0–2, but due to a regulatory violation by Qatar (fielding an ineligible foreign player), Al-Shamal's protest was accepted and the result was overturned to a 3–0 administrative win for Al-Shamal" (Al Jazeera, 19/04/2026); autores dos gols do transfermarkt (rodadas): 129 dos 132 jogos casados com os gols somando o placar

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Sadd: 19
- Al-Rayyan: 8
- Al-Duhail: 8
- Al-Arabi de Doha: 7
- Al-Gharafa: 7
- Al-Oruba de Doha: 5
- Al-Maref: 3
- Qatar SC: 3
- Al-Wakrah: 2

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1963/64 | Al-Maref | — |
| 1964/65 | Al-Maref | — |
| 1965/66 | Al-Maref | — |
| 1966/67 | Al-Oruba de Doha | — |
| 1967/68 | Al-Oruba de Doha | — |
| 1968/69 | Al-Oruba de Doha | — |
| 1969/70 | Al-Oruba de Doha | — |
| 1970/71 | Al-Oruba de Doha | — |
| 1971/72 | Al-Sadd | — |
| 1972/73 | Qatar SC | — |
| 1973/74 | Al-Sadd | — |
| 1975/76 | Al-Rayyan | — |
| 1976/77 | Qatar SC | — |
| 1977/78 | Al-Rayyan | — |
| 1978/79 | Al-Sadd | — |
| 1979/80 | Al-Sadd | Al-Arabi de Doha |
| 1980/81 | Al-Sadd | — |
| 1981/82 | Al-Rayyan | — |
| 1982/83 | Al-Arabi de Doha | — |
| 1983/84 | Al-Rayyan | Al-Ahli de Doha |
| 1984/85 | Al-Arabi de Doha | Qatar SC |
| 1985/86 | Al-Rayyan | — |
| 1986/87 | Al-Sadd | — |
| 1987/88 | Al-Sadd | — |
| 1988/89 | Al-Sadd | — |
| 1989/90 | Al-Rayyan | — |
| 1990/91 | Al-Arabi de Doha | — |
| 1991/92 | Al-Gharafa | Qatar SC |
| 1992/93 | Al-Arabi de Doha | — |
| 1993/94 | Al-Arabi de Doha | Al-Rayyan |
| 1994/95 | Al-Rayyan | — |
| 1995/96 | Al-Arabi de Doha | Al-Rayyan |
| 1996/97 | Al-Arabi de Doha | Al-Rayyan |
| 1997/98 | Al-Gharafa | Al-Rayyan |
| 1998/99 | Al-Wakrah | Al-Gharafa |
| 1999/00 | Al-Sadd | Al-Rayyan |
| 2000/01 | Al-Wakrah | Al-Arabi de Doha |
| 2001/02 | Al-Gharafa | Qatar SC |
| 2002/03 | Qatar SC | Al-Sadd |
| 2003/04 | Al-Sadd | Qatar SC |
| 2004/05 | Al-Gharafa | Al-Rayyan |
| 2005/06 | Al-Sadd | Qatar SC |
| 2006/07 | Al-Sadd | Al-Gharafa |
| 2007/08 | Al-Gharafa | Al-Sadd |
| 2008/09 | Al-Gharafa | Al-Sadd |
| 2009/10 | Al-Gharafa | Al-Sadd |
| 2010/11 | Al-Duhail | Al-Gharafa |
| 2011/12 | Al-Duhail | El Jaish |
| 2012/13 | Al-Sadd | Al-Duhail |
| 2013/14 | Al-Duhail | El Jaish |
| 2014/15 | Al-Duhail | Al-Sadd |
| 2015/16 | Al-Rayyan | El Jaish |
| 2016/17 | Al-Duhail | Al-Sadd |
| 2017/18 | Al-Duhail | Al-Sadd |
| 2018/19 | Al-Sadd | Al-Duhail |
| 2019/20 | Al-Duhail | Al-Rayyan |
| 2020/21 | Al-Sadd | Al-Duhail |
| 2021/22 | Al-Sadd | Al-Duhail |
| 2022/23 | Al-Duhail | Al-Arabi de Doha |
| 2023/24 | Al-Sadd | Al-Rayyan |
| 2024/25 | Al-Sadd | Al-Duhail |
| 2025/26 | Al-Sadd | Al-Shamal |

**Rebaixados marcados na classificação:** 31 em 25 edições (só onde a tabela publicada marca a queda); quem mais caiu: Al-Shamal (4), Al-Sailiya (4), Al-Markhiya (3), Al-Kharaitiyat (3), Muaither (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1995/96: Al-Khor +1
- 1997/98: Al-Gharafa -3
- 2002/03: Qatar SC -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/qat-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **2011 · 1:** «Al-Ahli       22   4  3 15» → «12.Al-Ahli       22   4  3 15»: a RSSSF (qat2011) deixa o Al-Ahli sem posição, empatado em pontos com o Al-Siliya (11º): os dois jogaram o desempate do rebaixamento ("Playoff against Relegation"); sem o número a linha não é lida

### Saídas da liga que não foram rebaixamento comum (`OBS_CLASSIFICACAO`, 3)

- **1996 · Al-Gharafa:** a tabela da RSSSF (qat96, a única com a temporada) tem 71 dos 72 jogos: dá 16 jogos ao Al-Gharafa (4-4-7) e ao Al-Ahli de Doha (4-2-9), que somam 15 (falta um jogo Al-Ittihad x Al-Ahli)
- **1996 · Al-Ahli de Doha:** a tabela da RSSSF (qat96, a única com a temporada) tem 71 dos 72 jogos: dá 16 jogos ao Al-Gharafa (4-4-7) e ao Al-Ahli de Doha (4-2-9), que somam 15 (falta um jogo Al-Ittihad x Al-Ahli)
- **1996 · Al-Khor:** a tabela da RSSSF (qat96) dá ao Al-Taawon 12 pontos com 3-2-11 (11 pelas vitórias e empates): erro da tabela ou bônus, sem outra fonte

### Jogos decididos fora de campo (placar oficial; o de campo no gols_texto) (`AWD`, 2)

- **2026 · Al-Shamal · Qatar SC:** [gm = 3, gv = 0, campo = (0, 2)] jogo marcado "DA" (decisão administrativa) no calendário do ogol; a tabela de resultados da Wikipédia en (2025–26 Qatar Stars League) dá 3-0 com a nota "Original match ended 0–2, but due to a regulatory violation by Qatar (fielding an ineligible foreign player), Al-Shamal's protest was accepted and the result was overturned to a 3–0 administrative win for Al-Shamal" (Al Jazeera, 19/04/2026)
- **2026 · Qatar SC · Al-Wakrah:** [gm = 3, gv = 0, campo = (1, 4)] jogo de 03/04/2026 marcado "DA" (decisão administrativa) no calendário do ogol; a tabela de resultados da Wikipédia en (2025–26 Qatar Stars League) dá o 1-4 de campo, mas a tabela final da RSSSF e a da própria Wikipédia (Qatar SC 9-5-8, 34-32; Al-Wakrah 7-6-9, 32-36) só fecham com 3-0 para o Qatar SC

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 13)

- **2010 · 2009-09-25 · Al-Kharaitiyat · Al-Sadd:** [mandante = Al-Sadd, visitante = Al-Kharaitiyat] o ogol dá o Al-Kharaitiyat mandante; a RSSSF (qat2010) e a tabela de resultados da Wikipédia en (2009–10 Qatar Stars League) dão Al-Sadd 1-1 Al-Kharaitiyat (o Al-Kharaitiyat 0-2 Al-Sadd é o do returno)
- **2011 · 2010-09-20 · Al-Khor · Qatar SC:** [gm = 3] o ogol dá 2-5; a tabela de resultados da Wikipédia en (2010–11 Qatar Stars League) dá 3-5, e com ele o Al-Khor e o Qatar SC fecham com a tabela da RSSSF (a RSSSF não tem os jogos desta temporada)
- **2012 · 2012-02-18 · Al-Gharafa · Al-Wakrah:** [gm = 2] o ogol dá 3-1; a tabela de resultados da Wikipédia en (2011–12 Qatar Stars League) dá 2-1, e com ele o Al-Gharafa e o Al-Wakrah fecham com a tabela da RSSSF (a RSSSF não tem os jogos desta temporada)
- **2012 · 2011-10-30 · Umm Salal · Al-Ahli de Doha:** [mandante = Al-Ahli de Doha, visitante = Umm Salal, gm = 3, gv = 1] o ogol dá Umm Salal 1-3 Al-Ahli (rodada 6) e Umm Salal 3-0 Al-Ahli (rodada 17), o Umm Salal mandante nos dois; o transfermarkt (gesamtspielplan 2011), o qsl.qa (Week 6, Al Ahli 3 - 1 Umm Salal, 30/10/2011) e a tabela de resultados da Wikipédia en (2011–12 Qatar Stars League) (AHL_UMM 3–1) dão o Al-Ahli mandante
- **2012 · 2011-09-25 · Qatar SC · El Jaish:** [data = 2011-09-24] o ogol dá 25/09/2011; o transfermarkt e o qsl.qa (Week 2, 24/09/11 20:30) dão 24/09/2011 (o dia seguinte nos jogos da noite)
- **2010 · 2009-11-23 · Al-Sailiya · Al-Kharaitiyat:** [mandante = Al-Kharaitiyat, visitante = Al-Sailiya] o ogol dá o Al-Sailiya mandante nos dois jogos do par (23/11/2009 e 20/02/2010); o site da liga (qsl.qa, arquivo 2009/2010, Week 8: Al Kharaitiyat 1 - 1 Al Sailiya) e a tabela de resultados da Wikipédia en (2009–10 Qatar Stars League) (KHA_SAI 1–1, SAI_KHA 0–0) dão o Al-Kharaitiyat mandante no 1-1; a RSSSF (qat2010) dá o mando ao contrário nos dois jogos
- **2010 · 2009-09-12 · Al-Gharafa · Al-Khor:** [hora = 23:00] o ogol dá 21:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 1) dá 23:00
- **2010 · 2009-09-18 · Al-Khor · Al-Sailiya:** [hora = 23:00] o ogol dá 21:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 23:00
- **2010 · 2009-09-18 · Al-Sadd · Al-Ahli de Doha:** [hora = 21:00] o ogol dá 23:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 21:00
- **2010 · 2009-09-19 · Al-Kharaitiyat · Al-Rayyan:** [hora = 23:00] o ogol dá 21:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 23:00
- **2010 · 2009-09-19 · Qatar SC · Al-Arabi de Doha:** [hora = 21:00] o ogol dá 23:00; o site da liga (qsl.qa, arquivo 2009/2010, Week 2) dá 21:00
- **2011 · 2010-09-15 · Al-Ahli de Doha · Al-Gharafa:** [data = 2010-11-14, hora = 17:30, data_ordem = 2010-09-15] jogo adiado da rodada 1: o ogol dá 15/09/2010, a data da rodada; o site da liga (qsl.qa, arquivo 2010/2011, Week 1: 2010-11-14 17:30 Al Ahli 1-7 Al Gharafa) e o transfermarkt (gesamtspielplan QSL 2010: Sun 14/11/10 Al-Ahli SC 1:7 Al-Gharafa) dão 14/11/2010
- **2017 · 2016-11-04 · Umm Salal · Al-Kharaitiyat:** [mandante = Al-Kharaitiyat, visitante = Umm Salal, gm = 0, gv = 2, data = 2016-11-03] o ogol dá o Umm Salal mandante nos dois jogos do par (04/11/2016 e 04/02/2017); a RSSSF (qat2017) dá Al-Kharaitiyat 0-2 Umm Salal em 03/11/2016

### Identidade dos clubes

Regras em `coleta/qat-1/clubes_qat.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga do Catar: cada grafia de cada fonte (RSSSF, ogol) aponta para um clube.

Nome de exibição: o nome atual do clube, na grafia da Wikipédia em inglês, com hífen (Al-Sadd, Al-Gharafa, Al-Wakrah);
homônimo de clube de outro país leva a cidade (Al-Ahli de Doha, Al-Arabi de Doha, Al-Oruba de Doha; regra dos nomes
árabes, coleta/comum-asia/COMECE-AQUI.md, seção 5).

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; a fusão só continua um clube quando o novo
fica com a história dele). Decisões do escopo (Guilherme, 02/12/2026): Al-Duhail = Lekhwiya = Al-Shorta (Lekhwiya em
2009, Al-Duhail em 2017 com o El Jaish, que fica separado); Al-Esteqlal = Qatar SC (1981); Al-Ittihad = Al-Gharafa
(2004). Do agente, pelos artigos dos clubes na Wikipédia em inglês (data/coleta/qat-1/wikipedia/clubes/, consulta de
15/12/2026):
- Al-Khor = Al-Taawun ("known as Al-Taawun" de 1964 até a troca de nome; a RSSSF escreve "Al Taawon [Khor]" em 1998/99);
- Al-Markhiya = Al-Ittifaq ("founded in 1995 as Al-Ittifaq, but was renamed to Al-Markhiya in 2004"; RSSSF 2002/03:
  "Al-Ittifaq [Markheya]");
- Al-Oruba ≠ Qatar SC (decisão do Guilherme de 15/12/2026, D-29 a): em 1972 o Al-Oruba e o Al-Nasour se juntaram
  num clube novo, o Al-Esteqlal, que não ficou com a história de nenhum dos dois (a RSSSF conta os 5 títulos não
  oficiais do Al-Oruba à parte dos do Qatar SC; a Wikipédia en, "Qatar Stars League", os dá ao Qatar SC).
  Confirmado em 24/12/2026 pela lista de fundações da RSSSF (tablesq/qatfound.html): o Al-Nasour "later renamed
  Al-Sharar and Nadi Qatar (Qatar SC); merged with Al-Orouba to form Al-Esteqlal in 1972", e o Al-Esteqlal
  "reverted to name of Qatar SC in 1981" (a linha que segue é a do Al-Nasour); o artigo en do Al-Oruba dá
  "dissolved 1972";
- Al-Maref: desfeito em 1966/67 (RSSSF qatchamp).
```

## 8. O que não deu para coletar

- **Fora do pacote:** as copas (Emir/Amir Cup, Crown Prince Cup, Sheikh Jassem/Qassim Cup, Qatar Cup, a "Golden Four" de 1995/96, o "Combined Tournament" da 1ª e da 2ª divisão de 2002/03 e 2003/04), a 2ª divisão e a repescagem contra ela.
- **Edições sem jogos:** 32 (1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1975/76, 1976/77, 1977/78, 1978/79, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1997/98).
- **Edições sem jogos** (32): 1963/64, 1964/65, 1965/66, 1966/67, 1967/68, 1968/69, 1969/70, 1970/71, 1971/72, 1972/73, 1973/74, 1975/76, 1976/77, 1977/78, 1978/79, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1997/98.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Só o campeão em 26 edições (1963/64 a 1978/79, 1980/81 a 1982/83, 1985/86 a 1990/91, 1992/93, 1994/95): a RSSSF não tem a página da temporada. 1979/80 só com o jogo de desempate do título; 1993/94 só com os dois primeiros. Sem os jogos também em 1983/84, 1984/85, 1991/92, 1995/96 e 1997/98, e 1996/97 com 4 rodadas. Procurado em 25/12/2026, sem achar: Wikipédia en e ar, ogol, transfermarkt (desde 2011/12), qsl.qa (desde 2008/09), qfa.qa e Kooora. Em 2010/11, 5 datas ficaram as do ogol (jogo adiado ou o mesmo clube em dois jogos no mesmo dia no qsl.qa), com a do qsl.qa na observação.
- Mando não confiável onde a RSSSF repete o mandante nos dois jogos do par (2001/02, 2002/03, 2003/04, 2006/07 e 1 confronto em outros anos; muitos clubes dividem estádio). 2003/04: 1 gol a mais do Al-Sadd contra o Al-Khor nos jogos da RSSSF (a tabela e a Wikipédia en dão 1 a menos). Nenhuma outra fonte tem os jogos desses anos (procurado em 25/12/2026: Wikipédia en e ar, ogol, transfermarkt, qsl.qa, qfa.qa).
- Autores dos gols de 2006/07 a 2010/11 e de 1996/97 (16 dos 42) só onde a RSSSF tem. O transfermarkt começa em 2011/12. O "Match Summary" do qsl.qa (2008/09 em diante) é um PDF por jogo, 132 por temporada, e não foi baixado. De 2011/12 em diante faltam os autores de 24 jogos (84 gols), em que o transfermarkt não soma o placar. Sem cartões: o transfermarkt só tem os vermelhos. Sem artilheiro em 1973/74, 1976/77, 1977/78 e 1979/80 (só a Wikipédia, ou a RSSSF sem os gols). Também sem artilheiro em 1991/92, 1993/94 e 1997/98 (a RSSSF e a Wikipédia discordam entre si) e em 2006/07 e 2007/08 (só a Wikipédia).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/qat-1.md`):

- QAT1-001 (alta) B rebaixados — 2023/24: A RSSSF (qat2024, "Promotion/Relegation Playoff [May 5] Markheya 1-3 Shahaniya ... NB: Shahaniya promoted, Markheya relegated"), a Wikipédia en (2023–24 Qatar Stars League, infobox "relegated = Al-Markhiya, Muaither") e 
- QAT1-002 (media) C placar (awd) — 2003/04: RSSSF qat2004: Round 2 [Oct 17] "Sadd 2-0 Khor [Carlos Tenorio 23, Youssef Chippo 52]" (jogo normal); o awd 3-0 é o da Round 11 [Feb 5] (2004-0051, já certo). Causa: em importar.py o laço "jogo decidido fora de campo na 
- QAT1-003 (media) D artilheiro — 2002/03: RSSSF qattops.html ("2002/03 Rachid Rouki (Morocco) Al-Khor 15") e Wikipédia en (2002–03 Qatar Stars League, top_goalscorer "Rachid Rokki (15 goals)") concordam; e a própria soma dá 15 juntando as grafias da RSSSF: "Rach
- QAT1-004 (media) D artilheiro — 2005/06: Juntando as grafias da RSSSF a soma dá Sebastián Súria 20 sozinho ("Sebastián Súria" 19 + "Sebastian Suria" 1), Younes Mahmoud 19 e Carlos Tenorio 19 ("Carlos Tenorio" 16 + "Carlos Tenerio" 3). A Wikipédia en dá Carlos T
- QAT1-005 (media) D autores (nomes) — 1996/97, 1999/00 a 2005/06: Grafias da própria página da RSSSF de cada temporada (qat00 a qat06). Elas mudam a artilharia somada: 2002/03 (QAT1-003), 2005/06 (QAT1-004), e as observações de 2000/01 ("a soma dá Sitora 12 e Diop 11": juntando, Diop 1
- QAT1-006 (baixa) D autores (lixo no nome) — 2000/01 a 2004/05: A RSSSF usa o apóstrofo e as aspas do cp1252 (0x92, 0x93, 0x94) | SUGESTÃO: ler as páginas da RSSSF como cp1252 (ou trocar 0x92 por ' e 0x93/0x94 por aspas) e tirar as aspas do apelido ("Jose Carlos Pedro (Kalou)" ou só 
- QAT1-007 (media) C datas — 1999/00: RSSSF qat00, Round 1: "[Nov 19] Taawun 2-1 Shamal / [later] Rayyan 1-1 Ittihad / [Dec 20] Sadd 1-0 Arabi": o jogo é "later" (depois de 19/11/1999, antes da rodada seguinte não se sabe); nenhuma outra fonte tem o dia | SU
- QAT1-008 (media) C mando — 2009/10: RSSSF qat2010: "[Nov 22/23] Siliya 1-1 Khritiyat" e "[Feb 19/20] Khritiyat 0-0 Siliya"; a matriz da Wikipédia en (2009–10 Qatar Stars League) também dá cada um mandante uma vez. É o mesmo caso do Al-Kharaitiyat x Al-Sadd
- QAT1-009 (media) C datas — 2010/11: O qsl.qa (arquivo 2010/2011, Week 1: "2010-11-14 17:30 Al Ahli 1-7 Al Gharafa") e o transfermarkt (gesamtspielplan QSL 2010: "Sun 14/11/10 Al-Ahli SC 1:7 Al-Gharafa") dão 14/11/2010 (jogo adiado da 1ª rodada); nenhum dos
- QAT1-010 (baixa) D artilheiro (gols) — 2004/05, 2011/12, 2012/13, 2021/22: 2011/12: Wikipédia en (tabela do goalzz de 13/04/2012, última rodada) 18 e a soma do transfermarkt 18 (373 de 373 gols); 2012/13: Wikipédia en (goalzz, 18/04/2013) 19 e soma 19 (376 de 378); 2004/05: Wikipédia en 20; 202
- QAT1-011 (baixa) C hora e estádio — 2009/10 a 2011/12: O qsl.qa (data/coleta/qat-1/qsl/jogos_2011.json e jogos_2012.json, já baixados pela coleta) tem a hora local e o estádio de cada jogo de 2010/11 e 2011/12 (revisao/QAT1/hora_qsl.txt) | SUGESTÃO: nessas duas temporadas, h
- QAT1-012 (baixa) D autores (sem minuto) — 1996/97: RSSSF qat97 (os nomes somam o placar dos 7 jogos) | SUGESTÃO: gravar os autores sem minuto (minuto vazio), como o 1997-0016: 1996/97 passa de 16 para 33 dos 42 gols com autor; fonte: https://www.rsssf.org/tablesq/qat97.h
- QAT1-013 (baixa) B classificação — 1995/96: A tabela da RSSSF (qat96, única fonte; a Wikipédia en não tem a tabela) tem 71 dos 72 jogos: falta um jogo entre o Al-Ittihad e o Al-Ahli, e o Al-Taawon (Khor) tem 3-2-11 e 12 pontos (deveria ter 11) | SUGESTÃO: jogos = 
- QAT1-014 (baixa) C observação (texto) — 2017/18: RSSSF qat2018: "[Sep 16] Markheya awd Sadd [awarded 0-3; originally 2-1, Markheya / Arabi 1-3 Siliya used suspended player]": a 2ª linha do colchete divide a linha do jogo seguinte (Arabi 1-3 Siliya); o leitor juntou o p

## 10. Arquivos e comandos

Código em `coleta/qat-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga do Catar no ogol ("liga-catari") para data/coleta/qat-1/ogol/<fim>.json |
| `baixar_qsl.py` | Baixa o arquivo do site da liga (qsl.qa, "Doha Bank Stars League Archive", 2008/09 em diante) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão do Catar para data/coleta/qat-1/rsssf/: a lista de campeões |
| `baixar_tm_gols.py` | Baixa do transfermarkt (Qatar Stars League, QSL) o calendário e as rodadas ("spieltag") de cada temporada, para |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/qat-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga do Catar pela lista da RSSSF (data/coleta/qat-1/rsssf/qatchamp.html), conferido |
| `clubes_qat.py` | Identidade dos clubes da liga do Catar: cada grafia de cada fonte (RSSSF, ogol) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga do Catar, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Catar, já com o nome de exibição dos clubes (clubes_qat.py). |
| `importar.py` | Monta o pacote do Campeonato Catariano (qat-1) em data/coleta/qat-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF do Catar (data/coleta/qat-1/rsssf/qatNN.html e qatNNNN.html, uma por temporada; o nome é o |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/qat-1.md) a partir do pacote e de data/coleta/qat-1/conferencia_detalhe.json. |

- Fontes baixadas: `data/coleta/qat-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-qat-1/`.
- Pacote: `data/coleta/qat-1/pacote/`; relatório: `docs/coleta/qat-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/qat-1/baixar_ogol.py
python coleta/qat-1/baixar_qsl.py
python coleta/qat-1/baixar_rsssf.py
python coleta/qat-1/baixar_tm_gols.py
python coleta/qat-1/baixar_wikipedia.py
python coleta/qat-1/importar.py
python coleta/qat-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py qat-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

