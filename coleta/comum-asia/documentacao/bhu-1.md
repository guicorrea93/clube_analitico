# Campeonato Butanês (`bhu-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/bhu-1/pacote/`, do código `coleta/bhu-1/` e do relatório `docs/coleta/bhu-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 32, de 1986 a 2026; 8 sem jogos.
- **Jogos:** 1084 (1077 com placar); **gols:** 4825; **gols com autor:** 31 (1%); **cartões:** 0.
- **Clubes:** 50; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 25 edições; **tabelas publicadas guardadas para conferência:** 178 linhas.
- **No banco:** ainda não; **último commit do pacote:** f4497fbf.
- **Observação da competição:** a A-Division de Thimphu (1986 e de 1996 a 2011, a 1ª divisão de fato) e a liga nacional (National League de 2012/13 a 2018, Premier League de 2019 em diante); de 1987 a 1995 não há edição; de 1996 a 2008 e em 2011 só o campeão ou dados parciais

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 32. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a A-Division de Thimphu de 1986 e de 1996 a 2011 (a 1ª divisão de fato, que dava o campeão nacional e, desde 2004, o representante na AFC President's Cup) e a liga nacional de 2012/13 a 2026 (National League até 2018, Premier League de 2019 em diante). Campeão: a lista da RSSSF (`bhutanchamp.html`, atualizada em 3/10/2026); vice: as listas da Wikipédia ("Thimphu League" e "Bhutan Premier League") ou o 2º da tabela. Títulos: Druk Pol 7, Paro FC 7, Transport United 6, Yeedzin 4, Druk Stars 2, Thimphu City 2, Tensung 1, Ugyen Academy 1, Druk United 1, FC Tertons 1.

**Fontes:** RSSSF (`data/coleta/bhu-1/rsssf/`, pasta `tablesb/`: as 29 páginas de temporada que a lista de campeões liga e a lista de datas de fundação dos clubes, `bhutanfound.html`); ogol (competição "liga-butanesa", id 2084, jogos em 2010, 2012/13, 2013 e de 2015 em diante; os rótulos do seletor estão deslocados e a edição de cada temporada sai das datas, `fontes.OGOL_EDICAO`; `data/coleta/bhu-1/ogol/` e `data/cache/ogol-bhu-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela de 1986 a 2022, menos 1996 a 2000, 2002, 2004 e 2006; 2023 não tem artigo e o de 2026 redireciona para o da liga; os artigos dos clubes, em `data/coleta/bhu-1/wikipedia/clubes/`).

**Clubes:** 50, todos do Butão. Nome sem o "FC", menos onde ele diferencia (Paro FC, Thimphu FC, Samtse FC, FC Tertons, FC Takin, FC Gelephu). Identidade pela regra D-29 a (motivos no `coleta/bhu-1/clubes_bhu.py`): Druk Pol = Royal Bhutan Police (1986); Tensung = Royal Bhutan Army ("later renamed Tensung FC" e "formerly Royal Bhutan Army", RSSSF); Thimphu City = Zimdra; Drukpa = Namlha; Druk United de 2003 = o de 2014 em diante ("revived 2009": inatividade, sem refundação); RIHS = Health School (1986). Clubes à parte: o Paro FC, o Thimphu FC e o Samtse da Super League de 2001 ("(2001)": o Paro FC é de 2018, o Thimphu FC de 2015 e o Samtse FC de 2012); o Thimphu FC promovido em 2026 ("(2026)": o de 2015 foi dissolvido em 2019, e o ogol dá outro código); o Phuentsholing FC (2012/13, 2013; fundado em 2012) e o Phuentsholing City (2017: "entered the league for the first time", Daily Bhutan; decisão do Guilherme de 24/12/2026; a Wikipédia e o ogol juntam os dois); o Phuentsholing United (2018).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2009: 1; 2016: 5, os do Bhutan Clearing, que abandonou; 2024: 1); jogo interrompido e completado em outro dia: um jogo só, com o placar final, a data do início e "suspenso em ... e completado em ..." (D-259; 2024 e 2025); o dia com "?" fica, com "data incerta (a página: 24/07?)" (D-246; 2003 e 2007); resultados sem placar ("bt", "lt", "drw", "-") fora dos jogos, na observação da edição. Jogos: a RSSSF (com a data; o ano pela temporada: a 2012/13 de dezembro a fevereiro, a 2022 de agosto a janeiro). O mando: o da lista da RSSSF (em 2009 e 2010 todos os jogos em Thimphu, e a lista põe o mesmo clube na frente nos dois jogos de vários pares). Classificação: a tabela final da RSSSF, com o campeão em cima; em 2001, o mata-mata e depois a fase de grupos. Pontos por vitória: 2 em 1986, 3 depois. Artilheiro: o publicado (RSSSF em 2007 e 2016; o quadro do artigo da Wikipédia em 2015, 2017, 2019, 2021, 2022 e 2024).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 19.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (13): 1996, 1997, 1998, 1999, 2000, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2011.
- **Edições com menos jogos que o esperado:** 2003 (6 de 36), 2005 (5 de 42), 2008 (15 de 21).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 1 | 45 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 4 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 10 | 101 | 100% | 0% | 69% | 0% | 0% | 0% | 6% | 0.0 |
| 2010s | 10 | 342 | 100% | 40% | 74% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 596 | 100% | 89% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1986: 10 clubes
- 1996 a 2000:  clubes
- 2001: 6 clubes
- 2002:  clubes
- 2003: 9 clubes
- 2004:  clubes
- 2005: 7 clubes
- 2006:  clubes
- 2007 a 2009: 8 clubes
- 2010 a 2011: 7 clubes
- 2012/13 a 2018: 6 clubes
- 2019: 10 clubes
- 2020: 8 clubes
- 2021 a 2026: 10 clubes

**Pontos por vitória:**

- 1986: 2
- 1996 a 2000: 
- 2001: 3
- 2002: 
- 2003: 3
- 2004: 
- 2005 a 2026: 3

**Nome oficial:**

- 1986 a 2000: A-Division <ano>
- 2001: A-Division <ano> (Super League)
- 2002 a 2011: A-Division <ano>
- 2012/13 a 2018: Bhutan National League <ano>
- 2019 a 2026: Bhutan Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1986: pontos corridos, 10 clubes, turno único
- 1996 a 2000: pontos corridos (sem a tabela: só o campeão)
- 2001: primeira fase (2 grupos de 3), semifinais, disputa do 3º lugar, final
- 2002: pontos corridos (sem a tabela: só o campeão)
- 2003: pontos corridos, 9 clubes (tabela sem os gols e parte dos jogos)
- 2004: pontos corridos (sem a tabela: só o campeão)
- 2005: pontos corridos, 7 clubes (tabela sem os gols e parte dos jogos)
- 2006: pontos corridos (sem a tabela: só o campeão e parte dos jogos)
- 2007: pontos corridos, 8 clubes (tabela parcial e parte dos jogos)
- 2008: pontos corridos, 8 clubes (só os 3 primeiros da tabela e parte dos jogos)
- 2009: pontos corridos, 8 clubes
- 2010: pontos corridos, 7 clubes
- 2011: pontos corridos, 7 clubes, turno único (só a ordem de chegada)
- 2012/13 a 2018: pontos corridos, 6 clubes
- 2019: pontos corridos, 10 clubes
- 2020: pontos corridos, 8 clubes
- 2021 a 2026: pontos corridos, 10 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 2001: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 25 edições

**Observações das edições:**

- 1986: turno único com 10 clubes, todos os jogos no Changlimithang, em Thimphu; os 45 jogos vêm da tabela de confrontos da RSSSF ("Crosstable"), sem as datas e sem o mando (a casa de cada par está na linha de quem a RSSSF pôs primeiro); a Wikipédia diz que foi "a one-off competition"
- 1996: só o campeão (lista da RSSSF e Wikipédia; decisão do Guilherme de 23/12/2026); a página da RSSSF de 1996 só tem a final do "8th Thimphu Championship" (Bhutan Telecom Company IECH 1-1 Senao, IECH nos pênaltis), de outro torneio, que não entra como jogo da liga
- 1997: só o campeão (a RSSSF não tem a página do ano)
- 1998: só o campeão (a RSSSF não tem a página do ano)
- 1999: só o campeão (a RSSSF não tem a página do ano)
- 2000: só o campeão (lista da RSSSF e Wikipédia; decisão do Guilherme de 23/12/2026); a página da RSSSF de 2000 só tem a final do "Inter-club League cum Knockout-tournament" (Phuentsholing FC 1-0 Police), de outro torneio, que não entra como jogo da liga
- 2001: a Super League nacional, em Phuentsholing (12 a 19/08/2001): dois grupos de 3 e mata-mata; a fase de Thimphu ("Thimphu National League", 9 clubes) fica fora, decisão do Guilherme de 23/12/2026; o Phuentsholing FC e o Chhukha FC desistiram e o Drukstars entrou no lugar; classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois os 3ºs dos grupos pelos pontos e pelo saldo; os números são os da fase de grupos (sem o mata-mata); correção na página da RSSSF: grupo B, 2ª rodada: "[Auf 13]" é 13 de agosto (o grupo A jogou em 12, 13 e 14/08)
- 2002: só o campeão: o Druk Pol ganhou a Super League ("was to start in September; winners: DrukPol"), da qual a RSSSF não tem os jogos nem a tabela; a A-Division de julho e agosto (11 clubes, 4 de Phuentsholing e 7 de Thimphu) era a fase de classificação para ela e fica fora, como a fase de Thimphu de 2001 (a RSSSF só tem 6 resultados: Paro FC empatou com o Royal Bhutan Army; Thimphu FC 4-1 Transport United; Thimphu FC 5-1 Druk Pol; Druk Pol 5-0 RSTA; Drukstars 2-0 Paro FC; Drukstars 5-0 RBP)
- 2003: a RSSSF tem a tabela final só com os jogos, as vitórias, os empates, as derrotas e os pontos (sem os gols) e só os jogos do Druk United; ela anota "[or 2 4 2]" no Yeedzin e "[or 2 0 6]" no Ranjung United (outra campanha possível, com os mesmos pontos); a data da 1ª rodada é "[May 17 (May 22?)]"; sem placar na RSSSF, fora dos jogos: Druk United "-" Yeedzin (2003-07-06); sem placar na RSSSF, fora dos jogos: Druk United "-" Druk Pol (2003-07-12)
- 2004: só o campeão: a RSSSF só tem o topo da tabela em 21 de maio (Yeedzin 13, Druk Pol 11, Transport United 10, Drukstars 10) e diz "Transport United won championship and represent Bhutan in the AFC President Cup 2005"
- 2005: a RSSSF tem a tabela final sem os gols e 5 jogos; ela anota que a soma não fecha ("one more win than loss; odd number of draws; presumably Rigzung should have a 2-0-10 record"); Druk Pol e Yeedzin empataram no 2º lugar (28 pontos; a primeira tabela da página dá os dois em 2º, a do fim põe o Yeedzin em 3º; o vice é o Druk Pol, como a lista da Wikipédia); sem placar na RSSSF, fora dos jogos: Druk Pol "-" Yeedzin (2005-07-24)
- 2006: só o campeão e 6 jogos; da tabela a RSSSF só tem o 3º (Royal Bhutan Army) e o 4º (Druk Pol); sem placar na RSSSF, fora dos jogos: Tensung "-" Choden (2006-05-02); sem placar na RSSSF, fora dos jogos: Transport United "-" Yeedzin (2006-05-07); sem placar na RSSSF, fora dos jogos: Transport United "-" RIHS
- 2007: a RSSSF só tem as rodadas 11 a 14 e a tabela final com a ordem dos 8 clubes e os números do Transport United (14 jogos, 31 pontos), do Royal Bhutan Army (14 jogos, 22 pontos) e do Rigzung (14 jogos, 1-0-13, 3 pontos); RIHS e Rigzung foram à repescagem; sem placar na RSSSF, fora dos jogos: Choden "-" Tensung (2007-07-23); sem placar na RSSSF, fora dos jogos: Druk Pol "-" Choden (2007-08-01); sem placar na RSSSF, fora dos jogos: Druk Stars "-" Yeedzin (2007-08-01); artilheiro: a RSSSF dá Passang Tshering (Transport United), 28 gols (bhutan07: "Topscorer: Passang Tshering (Transport) 28 goals"); a tabela da Wikipédia cita a RSSSF (a mesma fonte); uma fonte só, fica de fora (D-75)
- 2008: a RSSSF só tem os 3 primeiros da tabela final (e a tabela inteira depois de 7 rodadas) e 10 jogos com placar; sem placar na RSSSF, fora dos jogos: Tensung "-" Choden (2008-07-16); sem placar na RSSSF, fora dos jogos: Druk Athletic "-" Choden (2008-07-23); sem placar na RSSSF, fora dos jogos: Druk Stars "-" Druk Athletic (2008-07-31)
- 2009: o Royal Bhutan Army (hoje Tensung) abandonou depois de 6 jogos ("their matches in the second half of the season were cancelled"); o 7º jogo dele, com o Choden, foi dado 0-2; todos os jogos em Thimphu, e a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 19 pares: o mando não é conhecido
- 2010: todos os jogos em Thimphu; a lista da RSSSF (e o ogol) põe o mesmo clube na frente nos dois jogos de 19 pares: o mando não é conhecido; o ogol dá Druk Stars 1-12 Druk Athletic (01/07; a RSSSF 12-1, que fecha a tabela) e as datas um dia antes das da RSSSF em todos os 42 jogos; fica a RSSSF
- 2011: turno único ("played as single round robin due to planned National League which eventually was cancelled"); a RSSSF e a Wikipédia só têm a ordem de chegada, sem os números
- 2012/13: 1ª National League, de dezembro de 2012 a fevereiro de 2013: os 3 primeiros da A-Division de Thimphu de 2012 e 3 clubes dos distritos; o ogol não tem 3 jogos e dá 1-1 em Thimphu City x Ugyen Academy (23/12/2012; a RSSSF 0-1, que fecha a tabela); fica a RSSSF
- 2013: a National League de setembro a novembro de 2013 (a segunda edição do ano, depois da 2012/13); o ogol dá outros placares em 4 jogos (Druk Pol 2-2 Thimphu City, Phuentsholing FC 0-0 Yeedzin, Druk Pol 0-4 Ugyen Academy, Phuentsholing FC 1-0 Thimphu City; a RSSSF 1-1, 1-10, 0-5 e 1-2, que fecham a tabela); a tabela da Wikipédia dá 15-17 de gols ao Druk Pol (a RSSSF 26-18, que os jogos confirmam, com o 15-1 no Phuentsholing FC); fica a RSSSF; Thimphu City x Druk Pol: corrigido: mando do ogol (Thimphu City 3-3 Druk Pol FC, 03/11/2013): a lista da RSSSF põe o Druk Pol na frente nos dois jogos do par (o outro, 1-1 em 28/09, o ogol também dá com o Druk Pol em casa); o empate não muda a tabela
- 2014: o ogol não tem a National League de 2014; o Soccerway tem os 30 jogos, com o mando e a data iguais e o placar igual em 28 (nos 2 outros, Druk United x Bhutan Clearing, o Soccerway dá a versão "also reported" da RSSSF, 4-0 e 1-5; a tabela não muda); Druk United x Bhutan Clearing: o Soccerway dá 4-0, a versão "also reported" da RSSSF; fica o 4-1 da RSSSF (a tabela não muda); Bhutan Clearing x Druk United: o Soccerway dá 1-5, a versão "also reported" da RSSSF; fica o 0-5 da RSSSF (a tabela não muda)
- 2015: a tabela da Wikipédia dá 26-11 ao Thimphu City e 11-37 ao Bhutan Clearing (a RSSSF 27-11 e 11-38, que os jogos da RSSSF e do ogol confirmam: os 30 placares são iguais); fica a RSSSF; artilheiro: a Wikipédia dá Chencho Gyeltshen, 17 gols (2015 Bhutan National League, "top_goalscorer"); uma fonte só, fica de fora (D-75)
- 2016: o Bhutan Clearing abandonou no meio do turno ("apparently withdrew at the halfway stage"): os 5 jogos do returno foram dados 3-0 aos adversários; a tabela da Wikipédia conta a vitória dada ao Ugyen Academy sobre o Paro United (0-3), que a RSSSF diz que foi revogada ("1-1 [award of 0-3 revoked]"), e tem outros gols em 3 clubes; os 25 placares jogados batem com o ogol; fica a RSSSF; o Soccerway tem os 30, com os placares e os mandos iguais e 2 datas diferentes (02/08 e 11/08); Paro United x Druk United: corrigido: data 03/07/2016 pelo Soccerway (Premier League 2016, "Paro United 1-3 Druk United", 03/07/2016, 1ª rodada, um dia depois dos outros dois jogos da rodada); a RSSSF e o ogol dão 03/06/2016, um mês antes da 1ª rodada (02/07) e durante a Thimphu League (03/04 a 19/06, Wikipédia en), em que o Druk United jogava; Paro United x Ugyen Academy: o Soccerway dá a data 17/07/2016; Thimphu City x Druk United: o Soccerway dá a data 13/08/2016
- 2017: o ogol só tem 20 dos 30 jogos, com datas diferentes em 13; o Soccerway tem os 30, com o placar, o mando e a data iguais aos da RSSSF; artilheiro: a Wikipédia dá Chencho Gyeltshen, 22 gols (2017 Bhutan National League, "top_goalscorer"); uma fonte só, fica de fora (D-75)
- 2018: o ogol só tem 12 dos 30 jogos; o Soccerway tem os 30, com o placar, o mando e a data iguais aos da RSSSF (o Paro FC é "Paro United" no Soccerway)
- 2019: o ogol só tem 72 dos 90 jogos e dá a toda a rodada a data do primeiro jogo dela (55 datas diferentes); fica a data da RSSSF; o Soccerway tem os 90, com os placares iguais, 2 datas a um dia (28/06 e 12/09) e 1 mando trocado (24/10); BFF Academy x Phuentsholing United: o Soccerway dá a data 29/06/2019; Thimphu City x Druk Stars: o Soccerway dá a data 11/09/2019; High Quality United x Transport United: o Soccerway dá o mando trocado (Transport United 4-3 High Quality United); artilheiro: a Wikipédia dá Ellon Maxwell, 39 gols (2019 Bhutan Premier League, "top_goalscorer"); uma fonte só, fica de fora (D-75)
- 2021: o ogol só tem 72 dos 90 jogos; o Soccerway tem os 90, com o placar, o mando e a data iguais aos da RSSSF (o FC Gelephu é "Gel-Sar United" no Soccerway); artilheiro: a Wikipédia dá Yeshi Dorji, 24 gols (2021 Bhutan Premier League, "top_goalscorer", com a Kuensel); uma fonte só, fica de fora (D-75)
- 2022: a temporada "2022/23" da RSSSF, de agosto de 2022 a 6 de janeiro de 2023 (a "2022" da lista de campeões, da Wikipédia e do ogol); o High Quality United desistiu antes de começar ("apparently withdrew"); o ogol dá Royal Thimphu College 1-3 Ugyen Academy (03/11/2022; a RSSSF 1-2, que fecha a tabela) e os dois jogos do Ugyen Academy com o Paro Rinpung com o Ugyen em casa, o de 01/01/2023 como 6-7 (a RSSSF dá Paro Rinpung 6-7 Ugyen Academy, que fecha a tabela); fica a RSSSF; artilheiro: a Wikipédia dá Kazuo Homma, 34 gols (2022 Bhutan Premier League, "top_goalscorer", seção sem fonte); uma fonte só, fica de fora (D-75)
- 2024: o ogol dá Samtse 0-0 Phuentsholing Heroes (09/10; a RSSSF 1-0, que fecha a tabela); o Phuentsholing Heroes x Tsirang de 21/08 foi interrompido no intervalo, com 1-3, pela chuva, e o 2º tempo foi jogado em 22/08 (RSSSF: "1-6 [second half]"; o 1-6 é o placar final, como o ogol e a tabela da RSSSF); o Transport United x Thimphu City de 05/10 (5-5 em campo) foi dado 3-0 ao Transport United ("Thimphu City fielded five foreign players simultaneously"); sem placar na RSSSF, fora dos jogos: Phuentsholing Heroes "abd" Tsirang (2024-08-21) [abandoned at 1-3 at half-time due]
- 2025: o RTC x Paro de 15/09 foi interrompido aos 33 minutos, com 0-0, pela chuva, e os 57 minutos restantes foram jogados em 16/09 (RSSSF: "2-0 [remaining 57']"; o placar final, como o ogol); sem placar na RSSSF, fora dos jogos: Royal Thimphu College "abd" Paro FC (2025-09-15) [abandoned at 0-0 in 33' due to heavy rain]

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Druk Pol: 7
- Paro FC: 7
- Transport United: 6
- Yeedzin: 4
- Druk Stars: 2
- Thimphu City: 2
- Tensung: 1
- Ugyen Academy: 1
- Druk United: 1
- FC Tertons: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1986 | Tensung | Social Service |
| 1996 | Druk Pol | — |
| 1997 | Druk Pol | — |
| 1998 | Druk Pol | — |
| 1999 | Druk Pol | — |
| 2000 | Druk Pol | — |
| 2001 | Druk Stars | Samtse FC (2001) |
| 2002 | Druk Pol | — |
| 2003 | Druk Pol | Dzongree |
| 2004 | Transport United | — |
| 2005 | Transport United | Druk Pol |
| 2006 | Transport United | — |
| 2007 | Transport United | Druk Pol |
| 2008 | Yeedzin | Transport United |
| 2009 | Druk Stars | Yeedzin |
| 2010 | Yeedzin | Druk Pol |
| 2011 | Yeedzin | Thimphu City |
| 2012/13 | Yeedzin | Druk Pol |
| 2013 | Ugyen Academy | Yeedzin |
| 2014 | Druk United | Ugyen Academy |
| 2015 | FC Tertons | Thimphu FC |
| 2016 | Thimphu City | Druk United |
| 2017 | Transport United | Thimphu City |
| 2018 | Transport United | Paro FC |
| 2019 | Paro FC | Transport United |
| 2020 | Thimphu City | Ugyen Academy |
| 2021 | Paro FC | Thimphu City |
| 2022 | Paro FC | Thimphu City |
| 2023 | Paro FC | Thimphu City |
| 2024 | Paro FC | Transport United |
| 2025 | Paro FC | Thimphu City |
| 2026 | Paro FC | Thimphu City |

**Rebaixados marcados na classificação:** 16 em 9 edições (só onde a tabela publicada marca a queda); quem mais caiu: Druk United (1), RIHS (1), Rigzung (1), Tensung (1), Phuentsholing United (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bhu-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **2001 · 1:** «[Auf 13]» → «[Aug 13]»: grupo B, 2ª rodada: "[Auf 13]" é 13 de agosto (o grupo A jogou em 12, 13 e 14/08)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 13)

- **2010:** o ogol dá Druk Stars 1-12 Druk Athletic (01/07; a RSSSF 12-1, que fecha a tabela) e as datas um dia antes das da RSSSF em todos os 42 jogos; fica a RSSSF
- **2012/13:** o ogol não tem 3 jogos e dá 1-1 em Thimphu City x Ugyen Academy (23/12/2012; a RSSSF 0-1, que fecha a tabela); fica a RSSSF
- **2013:** o ogol dá outros placares em 4 jogos (Druk Pol 2-2 Thimphu City, Phuentsholing FC 0-0 Yeedzin, Druk Pol 0-4 Ugyen Academy, Phuentsholing FC 1-0 Thimphu City; a RSSSF 1-1, 1-10, 0-5 e 1-2, que fecham a tabela); a tabela da Wikipédia dá 15-17 de gols ao Druk Pol (a RSSSF 26-18, que os jogos confirmam, com o 15-1 no Phuentsholing FC); fica a RSSSF
- **2014:** o ogol não tem a National League de 2014; o Soccerway tem os 30 jogos, com o mando e a data iguais e o placar igual em 28 (nos 2 outros, Druk United x Bhutan Clearing, o Soccerway dá a versão "also reported" da RSSSF, 4-0 e 1-5; a tabela não muda)
- **2015:** a tabela da Wikipédia dá 26-11 ao Thimphu City e 11-37 ao Bhutan Clearing (a RSSSF 27-11 e 11-38, que os jogos da RSSSF e do ogol confirmam: os 30 placares são iguais); fica a RSSSF
- **2016:** a tabela da Wikipédia conta a vitória dada ao Ugyen Academy sobre o Paro United (0-3), que a RSSSF diz que foi revogada ("1-1 [award of 0-3 revoked]"), e tem outros gols em 3 clubes; os 25 placares jogados batem com o ogol; fica a RSSSF; o Soccerway tem os 30, com os placares e os mandos iguais e 2 datas diferentes (02/08 e 11/08)
- **2017:** o ogol só tem 20 dos 30 jogos, com datas diferentes em 13; o Soccerway tem os 30, com o placar, o mando e a data iguais aos da RSSSF
- **2018:** o ogol só tem 12 dos 30 jogos; o Soccerway tem os 30, com o placar, o mando e a data iguais aos da RSSSF (o Paro FC é "Paro United" no Soccerway)
- **2019:** o ogol só tem 72 dos 90 jogos e dá a toda a rodada a data do primeiro jogo dela (55 datas diferentes); fica a data da RSSSF; o Soccerway tem os 90, com os placares iguais, 2 datas a um dia (28/06 e 12/09) e 1 mando trocado (24/10)
- **2021:** o ogol só tem 72 dos 90 jogos; o Soccerway tem os 90, com o placar, o mando e a data iguais aos da RSSSF (o FC Gelephu é "Gel-Sar United" no Soccerway)
- **2022:** o ogol dá Royal Thimphu College 1-3 Ugyen Academy (03/11/2022; a RSSSF 1-2, que fecha a tabela) e os dois jogos do Ugyen Academy com o Paro Rinpung com o Ugyen em casa, o de 01/01/2023 como 6-7 (a RSSSF dá Paro Rinpung 6-7 Ugyen Academy, que fecha a tabela); fica a RSSSF
- **2024:** o ogol dá Samtse 0-0 Phuentsholing Heroes (09/10; a RSSSF 1-0, que fecha a tabela); o Phuentsholing Heroes x Tsirang de 21/08 foi interrompido no intervalo, com 1-3, pela chuva, e o 2º tempo foi jogado em 22/08 (RSSSF: "1-6 [second half]"; o 1-6 é o placar final, como o ogol e a tabela da RSSSF); o Transport United x Thimphu City de 05/10 (5-5 em campo) foi dado 3-0 ao Transport United ("Thimphu City fielded five foreign players simultaneously")
- **2025:** o RTC x Paro de 15/09 foi interrompido aos 33 minutos, com 0-0, pela chuva, e os 57 minutos restantes foram jogados em 16/09 (RSSSF: "2-0 [remaining 57']"; o placar final, como o ogol)

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 9)

- **2014 · 2014-08-06 · Druk United · Bhutan Clearing:** o Soccerway dá 4-0, a versão "also reported" da RSSSF; fica o 4-1 da RSSSF (a tabela não muda)
- **2014 · 2014-08-19 · Bhutan Clearing · Druk United:** o Soccerway dá 1-5, a versão "also reported" da RSSSF; fica o 0-5 da RSSSF (a tabela não muda)
- **2016 · 2016-08-02 · Paro United · Ugyen Academy:** o Soccerway dá a data 17/07/2016
- **2016 · 2016-08-11 · Thimphu City · Druk United:** o Soccerway dá a data 13/08/2016
- **2019 · 2019-06-28 · BFF Academy · Phuentsholing United:** o Soccerway dá a data 29/06/2019
- **2019 · 2019-09-12 · Thimphu City · Druk Stars:** o Soccerway dá a data 11/09/2019
- **2019 · 2019-10-24 · High Quality United · Transport United:** o Soccerway dá o mando trocado (Transport United 4-3 High Quality United)
- **2016 · 2016-06-03 · Paro United · Druk United:** [data = 2016-07-03, data_ordem = 2016-06-03] data 03/07/2016 pelo Soccerway (Premier League 2016, "Paro United 1-3 Druk United", 03/07/2016, 1ª rodada, um dia depois dos outros dois jogos da rodada); a RSSSF e o ogol dão 03/06/2016, um mês antes da 1ª rodada (02/07) e durante a Thimphu League (03/04 a 19/06, Wikipédia en), em que o Druk United jogava
- **2013 · 2013-11-03 · Druk Pol · Thimphu City:** [mandante = Thimphu City, visitante = Druk Pol] mando do ogol (Thimphu City 3-3 Druk Pol FC, 03/11/2013): a lista da RSSSF põe o Druk Pol na frente nos dois jogos do par (o outro, 1-1 em 28/09, o ogol também dá com o Druk Pol em casa); o empate não muda a tabela

### Identidade dos clubes

Regras em `coleta/bhu-1/clubes_bhu.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da liga do Butão: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade.

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são a nota da
lista de campeões da RSSSF (bhutanchamp.html), a lista de datas de fundação da RSSSF (bhutanfound.html, de 30/06/2022,
em data/coleta/bhu-1/rsssf/), os artigos dos clubes na Wikipédia em inglês (wikipedia/clubes/) e o código do clube no
ogol. As regras foram conferidas casando a tabela da RSSSF com os jogos e com a tabela da Wikipédia pelos números.

Os casos:
- Druk Pol = Royal Bhutan Police (1986) = Drukpol FC = DrukPol: "Druk Pol known as Royal Bhutan Police until 1996"
  (RSSSF, lista de campeões); o artigo da Wikipédia conta o 4º lugar de 1986 como do Drukpol. É o time da polícia.
- Tensung = Royal Bhutan Army (1986, 2003 a 2009) = RBA FC: "Royal Bhutan Army later renamed Tensung FC" (RSSSF, lista
  de campeões, 3/10/2026); a Wikipédia diz que o Tensung "is the football section of the Royal Bhutan Army". A lista de
  fundação da RSSSF de 2022 traz os dois em linhas separadas (1996 e 2003): fica a nota mais nova. Confirmado em
  24/12/2026 por outra página e outro autor da RSSSF (bhutan2017.html, Karel Stokkermans): "Promoted: Phuensum FC,
  Tensung FC (formerly Royal Bhutan Army)".
- Thimphu City = Zimdra FC (2011, 2012/13): "Zimdra FC were renamed Thimphu City FC" (RSSSF 2013); a lista de fundação
  diz "[founded as Zimdra FC]"; o código do ogol é o mesmo (75631).
- Drukpa = Namlha FC (2023): "Namlha FC were renamed Drukpa FC" (RSSSF 2026); o ogol dá o mesmo código (274147).
- Druk Stars = Drukstars = Druk Star = DrukStar (a Wikipédia usa "Druk Stars FC"; ogol 27835).
- Dzongree = Dzongric = Dzongrig; Rigzung = Rigzung Club = Rigzhung; Nangpa = Ngangpa; Choden = "Chooden" (2007).
- RIHS = Health School (1986): "Royal Institute of Health and Sciences FC [RIHS; aka Health School]", fundado em 1986
  (lista de fundação).
- Druk United: o de 2003 e o de 2014 em diante são o mesmo clube ("[revived 2009 after prolonged inactivity]", lista de
  fundação; o artigo da Wikipédia conta os dois períodos e dá "2002" e "2009 (revived)"). Confirmado em 24/12/2026: as
  duas fontes falam em inatividade e volta do mesmo clube, sem dissolução nem refundação (como o Hafia da D-116; o
  Kokand da D-135 ficou à parte porque "deixou de existir").
- Phuentsholing FC (2012/13, 2013) ≠ Phuentsholing City (2017): dois clubes. O Daily Bhutan de 19/08/2017 ("It was
  raining goals!") diz "Phuentsholing City entered the league for the first time and replaced Bhutan Clearing FC". Bate
  com a lista de fundação da RSSSF (2012 Phuentsholing FC; 2017 Phuentsholing City FC) e com o diretório da federação
  (BFF) de 2014 ("Phuentsholing Football Club ... Year of Estb: 2012"); as páginas da RSSSF de 2012 e 2013 dizem
  "Phuentsholing FC". O artigo da Wikipédia do Phuentsholing City conta o 5º lugar de 2012/13 como dele, e o ogol dá o
  mesmo código (78593): os dois juntam os clubes, sem fonte. Decisão do Guilherme de 24/12/2026 (antes, um clube só).
- Phuentsholing United (2018, 2019) é outro clube: fundado em 2018 (Wikipedia, com a Kuensel), embora o ogol use o mesmo
  código do Phuentsholing City. Phuentsholing Heroes (2024) também é outro.
- Samtse FC: o de 2012/13 e o de 2024 e 2025 são o mesmo (código 69743 no ogol; a Wikipédia diz "2023 (refounded)" no
  quadro, sem fonte: a confirmar). O Samtse da Super League de 2001 fica à parte, "Samtse FC (2001)": a lista de fundação
  da RSSSF e a federação (BFF) dão 2012 para o Samtse FC, e a Wikipédia diz "It is unclear whether this is the same team".
- Paro FC (2018 em diante) foi fundado em 2018 ("2-year-old Paro FC", BBS, 2019; lista de fundação): o Paro FC da
  Super League de 2001 é outro clube, "Paro FC (2001)".
- Thimphu FC: o de 2015 a 2018 foi fundado em 2015 e "[dissolved 2019]" (lista de fundação). O da Super League de 2001
  é outro, "Thimphu FC (2001)", e o promovido em 2026 também, "Thimphu FC (2026)" (o ogol dá outro código, 386382, contra
  o 105327 de 2015 a 2018). O ano entre parênteses é o da primeira temporada na liga (o de fundação não é conhecido).
- BFF Academy = BFF Academy "A" (2019; a Wikipédia chama de "BFF Academy U-19"): o time da academia da federação
  (código 247666 no ogol nos dois nomes).
- Paro Rinpung = Rinpung FC (2021); FC Takin = Takin; Thimphu Raven = Raven; FC Tertons = Tertons = FC Terton.
- 1986: os times de ministérios e escolas de Thimphu, com o nome da lista de fundação quando ele diferencia ("Finance
  Ministry", "Education Ministry"; "Finance" e "Education" na tabela).
Nomes de exibição sem o "FC" quando o nome não se confunde; com o "FC" em "Paro FC" (há o Paro United e o Paro
Rinpung), "Thimphu FC" (há o Thimphu City), "Samtse FC", "FC Tertons", "FC Takin", "FC Gelephu".

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região (distrito), país).
```

## 8. O que não deu para coletar

- **Fora do pacote:** a fase de Thimphu de 2001 e a A-Division de 2002; a A-Division/Thimphu League de 2012 a 2019 e a Super League de 2019 e 2020 (2ª divisão e eliminatórias); a B e a C Division; as eliminatórias da Premier League (2022 a 2026); as copas (Club Championship, Knock-Out Championship, Club Cup, President's Cup 2022); a repescagem; as finais de 1996 ("8th Thimphu Championship") e de 2000 ("Inter-club League cum Knockout-tournament").
- **Edições sem jogos:** 8 (1996, 1997, 1998, 1999, 2000, 2002, 2004, 2011).
- **Edições sem jogos** (8): 1996, 1997, 1998, 1999, 2000, 2002, 2004, 2011.
- **Décadas com menos da metade dos gols com autor:** 1980s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/bhu-1.md`):

- BHU1-001 (alta) B rebaixados — 2019; 2021; 2022: o mesmo caso de 2023-2025, com a mesma prova: 2019 Phuentsholing United 10º (Wikipédia en, 2019 Bhutan Premier League: "result10=REL", "Relegated to 2020 Bhutan Super League"; não jogou a Super League 2020 nem a Premier 
- BHU1-002 (media) D artilheiros (D-75) — 2007; 2015; 2017; 2019; 2021; 2022; 2024: a D-75 pede duas fontes que se conferem (o recado de 30/12 diz "a regra dos 95% sozinha saiu: o artilheiro só com 2 fontes"). 2007: a tabela "Topscorers" da Wikipédia cita a RSSSF (ref RSSSF2007): mesma linhagem; 2022: a

## 10. Arquivos e comandos

Código em `coleta/bhu-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol a liga do Butão ("liga-butanesa", id 2084) para data/coleta/bhu-1/ogol/: a página da competição, o |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Butão para data/coleta/bhu-1/rsssf/: a lista de campeões (bhutanchamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/bhu-1/wikipedia/: |
| `campeoes.py` | Campeão e vice de cada edição da liga do Butão. |
| `clubes_bhu.py` | Clubes da liga do Butão: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade. |
| `explicacoes.py` | Correções e casos especiais da liga do Butão, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Butão, já com o nome de exibição dos clubes (clubes_bhu.py). |
| `importar.py` | Monta o pacote do Campeonato Butanês (bhu-1) em data/coleta/bhu-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Butão (data/coleta/bhu-1/rsssf/, pasta tablesb/ da RSSSF). |
| `parte2.py` | A edição em fases da liga do Butão: 2001, a Super League nacional jogada em Phuentsholing (12 a 19/08/2001). |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/bhu-1.md) a partir do pacote e de data/coleta/bhu-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final dos artigos de temporada da Wikipédia em inglês (data/coleta/bhu-1/wikipedia/temporadas/): de 1986 a |

- Fontes baixadas: `data/coleta/bhu-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-bhu-1/`.
- Pacote: `data/coleta/bhu-1/pacote/`; relatório: `docs/coleta/bhu-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/bhu-1/baixar_ogol.py
python coleta/bhu-1/baixar_rsssf.py
python coleta/bhu-1/baixar_wikipedia.py
python coleta/bhu-1/importar.py
python coleta/bhu-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py bhu-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

