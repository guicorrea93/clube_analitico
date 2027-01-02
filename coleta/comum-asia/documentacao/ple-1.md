# Campeonato Palestino (`ple-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/ple-1/pacote/`, do código `coleta/ple-1/` e do relatório `docs/coleta/ple-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 26, de 1976/77 a 2023/24; 9 sem jogos.
- **Jogos:** 2097 (2097 com placar); **gols:** 5873; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 34; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 26 edições; **tabelas publicadas guardadas para conferência:** 250 linhas.
- **No banco:** sim; **último commit do pacote:** 0b5f5f8b.
- **Observação da competição:** a liga da Cisjordânia (West Bank Premier League, a que dá a vaga na AFC), de 1976/77 a 2023/24, pela lista de campeões da RSSSF; as temporadas antigas (até 1997 e 2006/07) só com o campeão ou os primeiros; 1986/87, 2005/06 e 2023/24 sem campeão; a liga de Gaza, o "Palestine Championship" de 1996 a 2002 e o campeonato do Mandato não entram

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 26. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga da Cisjordânia, a West Bank Premier League, que dá a vaga na AFC; de 1976/77 a 2023/24, as 26 temporadas da lista de campeões da RSSSF, `paleschamp.html`, seção "West Bank League", de Hans Schöggl e Karel Stokkermans, atualizada em 12/10/2024). Campeão: a lista; vice: o 2º da tabela. Títulos: Shabab Al-Khalil 6, Hilal Al-Quds 4, Taraji Wadi Al-Nes 3, Markaz Tulkarm 2, Markaz Shabab Al-Am'ari 2, Jabal Al-Mukaber 2, Shabab Al-Dhahiriya 2, Silwan 1, Markaz Balata 1.

**Fontes:** RSSSF (`data/coleta/ple-1/rsssf/`, pasta `tablesp/`: a lista de campeões, a lista das datas de fundação `palesfound.html` e as páginas que a lista liga, com a temporada pelo título: `pales2019.html` é a 2018/19, `pales06.html` a 2005/06; a liga é o trecho da página entre o título dela e o da seção seguinte, `ler_rsssf.trecho`); ogol (competição "liga-da-palestina", id 2999: a liga da Cisjordânia; jogos em 2014/15 e de 2017/18 a 2023/24, só para conferir; `data/coleta/ple-1/ogol/` e `data/cache/ogol-ple-1/`); Wikipédia em inglês (o artigo da liga, os artigos das temporadas, com a tabela de 2008/09 a 2021/22 e de 2023/24, sem matriz de resultados; os artigos dos clubes, em `data/coleta/ple-1/wikipedia/clubes/`). Nenhuma fonte tem os autores dos gols nem os cartões.

**Clubes:** 34, todos com o país PLE (os de Jerusalém Oriental também). Nome do artigo da Wikipédia em inglês, com o nome da cidade na grafia da RSSSF ("Al-Khalil", "Tulkarm"); sem artigo, o nome da RSSSF. Identidade pela regra D-29 a (motivos no `coleta/ple-1/clubes_ple.py`): - Shabab Al-Dhahiriya = Al-Thahriyeh (RSSSF, 2 títulos) = Shabab Al Thahrea (ogol) = Shabab Azthahiryya (1986/87); - Taraji Wadi Al-Nes = Wadi Al-Neiss (RSSSF, ogol, 3 títulos) = Wadi Al-Nes; - Markaz Shabab Al-Am'ari = Shabab Al-Am'ari (RSSSF, 2 títulos) = "Shabab al-Amaari" (1997); - Markaz Balata = Markaz ash-Shabab al Ijtima'i [Balata] (1981/82) = "Shabab Balata"; - Markaz Tulkarm (o centro da juventude, 2 títulos) e Thaqafi Tulkarm (o clube cultural) são clubes diferentes; Shabab Al-Khalil (6 títulos) e Ahli Al-Khalil também; Hilal Al-Quds, Jabal Al-Mukaber e Silwan, os três de Jerusalém Oriental, também; - Mosaset Al-Bireh = Al-Bireh (RSSSF, ogol) = Al-Bireh Institute e Shabab Al-Bireh (Wikipédia) = Mu'assassat al-Bireh (1981/82) = "Al-Bireh Group" (1976/77: o "Primeiro Grupo de Al-Bireh", de 1964, que a fusão de 1976 continua; decisão do Guilherme de 24/12/2026); - Islami Bethlehem = Islamic Club of Bethlehem = "Al-Islam" (2005/06; a confirmar); Hittin Nablus = Majmoo'at Hittin (1984); Duwwara = Shabab Dura (Wikipédia); Al-Quwaat Al-Falistinia = Palestinian Forces; - Silwan: o campeão de 1976/77 e o Silwan de hoje são o mesmo clube pela lista de campeões, embora a lista de fundação dê 1992 (a confirmar); o "Shabab Azzaririya" de 1981/82 fica à parte (pode ser o Shabab Al-Dhahiriya; a confirmar).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado, também sobre o placar de campo do ogol (o ogol erra o campeão de 2018/19 por isso); jogos anulados e abandonados sem o resultado mantido ficam fora, e o jogo de novo entra; o resto de um jogo abandonado, jogado em outro dia, entra com o placar final, num jogo só, com a data do início e "suspenso em ... e completado em ..." (D-259; 2018/19 e 2019/20); o dia com "?" fica, com "data incerta (a página: 30/10?)" (D-246; 2009/10). Jogos: a RSSSF; o ogol confere. Correções com prova em `coleta/ple-1/explicacoes.py` (`CONSERTA_TEXTO`: as notas dos jogos dados que continuam na linha de baixo; `OGOL_DIVERGE`: os placares em que o ogol diverge e fica a RSSSF; `TABELA_RSSSF`: as diferenças das tabelas da Wikipédia). Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições antigas, os clubes que a página dá, sem números (só os pontos de 1976/77). Pontos por vitória: 3 em todas as temporadas com tabela.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 16.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (10): 1976/77, 1979, 1980, 1981/82, 1984, 1985/86, 1986/87, 1997, 2006/07, 2010/11.
- **Edições com menos jogos que o esperado:** 2008/09 (232 de 231), 2010/11 (105 de 132).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 1 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 4 | 432 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 1251 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 4 | 414 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1976/77 a 1980:  clubes
- 1981/82: 12 clubes
- 1984 a 1997:  clubes
- 2005/06: 22 clubes
- 2006/07:  clubes
- 2008/09: 22 clubes
- 2009/10 a 2010/11: 12 clubes
- 2011/12: 10 clubes
- 2012/13 a 2023/24: 12 clubes

**Pontos por vitória:**

- 1976/77 a 1997: 
- 2005/06: 3
- 2006/07: 
- 2008/09 a 2023/24: 3

**Nome oficial:**

- 1976/77 a 1979: West Bank First Division <ano>
- 1980 a 2009/10: West Bank Premier League <ano>
- 2010/11 a 2023/24: West Bank League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1976/77: só os 5 primeiros com os pontos (a RSSSF não tem a tabela inteira)
- 1979: só os 2 primeiros (a RSSSF não tem a tabela inteira)
- 1980: só o campeão (a RSSSF não tem a tabela)
- 1981/82: pontos corridos, 12 clubes (só a ordem final, sem os números)
- 1984 a 1986/87: só os 3 primeiros (a RSSSF não tem a tabela inteira)
- 1997: só o campeão (a RSSSF não tem a tabela)
- 2005/06: pontos corridos, 22 clubes, turno único (só as 7 primeiras rodadas; o fim não se sabe)
- 2006/07: só o campeão (a RSSSF não tem a tabela)
- 2008/09: pontos corridos, 22 clubes, turno único, com desempate pelo 10º lugar
- 2009/10: pontos corridos, 12 clubes, dois turnos
- 2010/11: pontos corridos, 12 clubes, dois turnos (jogos incompletos)
- 2011/12: pontos corridos, 10 clubes, dois turnos
- 2012/13 a 2022/23: pontos corridos, 12 clubes, dois turnos
- 2023/24: pontos corridos, 12 clubes, dois turnos (abandonada)

**Fases e grupos de cada edição com mais de uma fase:**

- 2008/09: Liga (liga); Desempate do 10º lugar (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 26 edições

**Observações das edições:**

- 1976/77: a primeira temporada da liga da Cisjordânia ("First Division (West Bank)"); a RSSSF só tem os 5 primeiros com os pontos ("Reported Final Standings"; "NB: points system unclear"; fonte: [Kha 13] e a Wikipédia); a Wikipédia dá a mesma tabela
- 1979: a RSSSF só tem os dois primeiros ("Top Standings"; fonte: [Kha 13]); a lista de campeões da Wikipédia não tem 1979 (vale a RSSSF; decisão do Guilherme)
- 1980: a RSSSF só tem o campeão ("Champions: Markaz-Tulkarm"; fonte: [Kha 13]); clubes do norte (Nablus, Tulkarm, Qalqilya, Jenin) entraram na liga; a lista de campeões da Wikipédia não tem 1980 (vale a RSSSF)
- 1981/82: a RSSSF tem a ordem dos 12 clubes, sem os números ("Final Standings"; fonte: [Kha 13]); a Wikipédia (seção sem fonte) dá uma liga de 24 clubes, com o Shabab Al-Khalil campeão com 81 pontos e o YMCA em 2º
- 1984: 12 clubes; a RSSSF só tem os 3 primeiros ("Top Standings"; fonte: [Kha 13]); a Wikipédia (seção sem fonte) dá o Markaz Tulkarm com 60 pontos, um à frente do Hittin ("Hateen"); o ogol chama a temporada de 1983/84 (vale o rótulo da RSSSF; decisão do Guilherme)
- 1985/86: 12 clubes; a RSSSF só tem os 3 primeiros ("Top Standings"; fonte: [Kha 13]); a Wikipédia (seção sem fonte) dá o Shabab Al-Khalil com 60 pontos, seis à frente do Thaqafi Tulkarm, e conta dois títulos dele, em 1985 e 1986 (a RSSSF só tem este; vale a RSSSF); o ogol chama a temporada de 1984/85
- 1986/87: a RSSSF só tem os 3 primeiros no momento da parada (fonte: [Kha 13]); o ogol não tem a temporada; sem campeão: a temporada parou no começo da Intifada; a RSSSF dá "abandoned" e os três primeiros no momento da parada ("Top Standings (at breakout of Intifada)"), com o Markaz Tulkarm na frente; a Wikipédia conta um título de 1986 do Shabab Al-Khalil, que a RSSSF não tem (vale a RSSSF)
- 1997: a RSSSF só tem o campeão ("Champions (West Bank): Shabab al-Amaari"; fonte: AFC Magazine); a Wikipédia (seção sem fonte) dá 16 clubes, o Markaz Shabab Al-Am'ari com 64 pontos e o Thaqafi Tulkarm vice com 53; o ogol chama a temporada de 1996/97
- 2005/06: 22 clubes em turno único, em campo neutro (RSSSF: "22 participants playing single round robin with matches on neutral grounds; 8 clubs to be relegated, 2 promoted"); a RSSSF só tem as 7 primeiras rodadas (de setembro de 2005 a março de 2006) e a tabela delas; o resto não se sabe. Jogos sem placar na página: Markaz Balata x Shabab Al-Khadr, Al-Arabi Beit Safafa x Markaz Tulkarm, Hilal Ariha x Mosaset Al-Bireh e Ahli Al-Khalil x Thaqafi Tulkarm (" - "), e Sur Baher x Markaz Askar, abandonado em 0-1 (fora da tabela); sem campeão: a RSSSF dá "not known (possibly abandoned)": a página tem 7 rodadas, com jogos de setembro de 2005 a março de 2006, e a tabela parcial, com o Thaqafi Tulkarm em 1º; o ogol e a Wikipédia dão o Markaz Tulkarm como campeão, sem fonte (decisão do Guilherme: sem campeão, como a RSSSF); a classificação é a tabela no momento da parada
- 2006/07: a RSSSF só tem o campeão, na lista de campeões (a página da temporada só tem as copas e o "West Bank Club Championship", em mata-mata, que é outro torneio)
- 2008/09: 22 clubes em turno único: os 10 primeiros foram para a nova 1ª divisão ("Division A") de 2009/10, do 11º ao 20º para a 2ª ("Division B") e os 2 últimos para a 3ª. O Shabab Al-Khalil e o Markaz Askar empataram em 10º com 32 pontos e jogaram um desempate (2-1), que fica em fase própria; a tabela do artigo da Wikipédia dá 35 gols contra ao Ahli Al-Khalil (a RSSSF, 32): os jogos da RSSSF fecham com 32; as rodadas 1 e 2 (de 21 a 31 de agosto, 22 jogos) são de 2008 (a página não dá o ano; até 30/12/2026 iam para 2009, porque o desempate do 10º lugar, de janeiro, vem antes das rodadas na página, e caíam em cima das rodadas de agosto de 2009 da temporada seguinte); a tabela do artigo da Wikipédia difere da da RSSSF em 1 clube(s); a da RSSSF fecha com os jogos e fica; correção na página da RSSSF: 17ª rodada, Silwan x Shabab Al-Am'ari: a nota do jogo abandonado continua na coluna da direita da linha de baixo, a da data de 14/12: a nota volta para o jogo dela
- 2009/10: 12 clubes (a "Division A", os 10 primeiros de 2008/09 e os 2 que subiram); na lista da RSSSF o Jabal Al-Mukaber x Hilal Al-Quds tem o mesmo mandante nos dois turnos (2-1 na 6ª rodada e 1-1 na 17ª); não há outra fonte com o mando (o ogol não tem os jogos e o artigo da Wikipédia não tem a matriz): fica o da lista; a tabela do artigo da Wikipédia dá ao Thaqafi Tulkarm 11 vitórias, 2 empates e 6 derrotas (19 jogos, e não 22): erro do artigo; a RSSSF fecha com os jogos; a tabela do artigo da Wikipédia difere da da RSSSF em 1 clube(s); a da RSSSF fecha com os jogos e fica
- 2010/11: a primeira temporada da liga profissional; a RSSSF só tem a tabela final (o ogol e a Wikipédia não têm os jogos); os jogos são os 105 do Soccerway (a página mostra só os últimos, da 5ª rodada em diante; faltam 27 das rodadas 1 a 5); sem acesso da 2ª divisão: a 1ª caiu para 10 clubes; jogos pelo Soccerway (105, com a data; a RSSSF, o ogol e a Wikipédia não têm os jogos), conferidos com a tabela da RSSSF; 105 dos 132 jogos da tabela (o Soccerway só mostra estes)
- 2011/12: 10 clubes; a RSSSF só tem a tabela final (o ogol e a Wikipédia não têm os jogos); os 90 jogos do Soccerway, com a data, fecham a tabela da RSSSF clube a clube; a tabela do artigo da Wikipédia troca um resultado entre o Jabal Al-Mukaber e o Thaqafi Tulkarm (Jabal Al-Mukaber 5-4-9 e 17-30, Thaqafi Tulkarm 4-3-11 e 20-37; a RSSSF, 6-4-8 e 18-29, 3-3-12 e 19-38): fica a da RSSSF, que os 90 jogos do Soccerway fecham clube a clube (o Soccerway confirma a tabela da RSSSF); jogos pelo Soccerway (90, com a data; a RSSSF, o ogol e a Wikipédia não têm os jogos), conferidos com a tabela da RSSSF; a tabela do artigo da Wikipédia difere da da RSSSF em 2 clube(s); a da RSSSF fecha com os jogos e fica
- 2012/13: correção na página da RSSSF: Al-Thahriyeh x Ahli Al-Khalil: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela
- 2014/15: jogos pela RSSSF; o ogol confere os placares
- 2015/16: a tabela do artigo da Wikipédia é de antes do fim (126 jogos, contra 132 da RSSSF): não confere; correção na página da RSSSF: Shabab Al-Khalil x Silwan: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela
- 2016/17: correção na página da RSSSF: Shabab Yatta x Al-Thahriyeh: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela
- 2017/18: a tabela do artigo da Wikipédia dá ao Ahli Al-Khalil 12-9-1 e 51-20 e ao Mosaset Al-Bireh 9-5-8 e 28-29 (a RSSSF, 11-10-1 e 48-19, 9-6-7 e 27-26): é o Ahli Al-Khalil 2-2 Mosaset Al-Bireh da 11ª rodada dado como 5-3; o ogol dá 2-2, como a RSSSF, e os jogos da RSSSF fecham com a tabela dela; jogos pela RSSSF; o ogol confere os placares; a tabela do artigo da Wikipédia difere da da RSSSF em 2 clube(s); a da RSSSF fecha com os jogos e fica
- 2018/19: o Markaz Balata x Thaqafi Tulkarm (2-1 em campo, abandonado aos 80 minutos quando o Markaz Balata saiu de campo) foi dado 0-3; com isso o Hilal Al-Quds foi campeão com 45 pontos, um à frente do Shabab Al-Khalil e dois do Markaz Balata. O ogol traz o 2-1 de campo e dá o título ao Markaz Balata; jogos pela RSSSF; o ogol confere os placares; Thaqafi Tulkarm 2-0 Markaz Shabab Al-Am'ari (2018-11-08): o ogol dá 1-3; fica o 2-0 da RSSSF, que fecha a tabela dela (com o 1-3 o Thaqafi Tulkarm teria 7 vitórias, e não 8, e o Markaz Shabab Al-Am'ari 8, e não 7) e a do artigo da Wikipédia, igual à da RSSSF nos 12 clubes; correção na página da RSSSF: Markaz Balata x Thagafi Tulkarm: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela
- 2019/20: jogos pela RSSSF; o ogol confere os placares
- 2020/21: jogos pela RSSSF; o ogol confere os placares
- 2021/22: 3 jogos com a data corrigida: a 12ª rodada de 2021/22 em 28/01/2022, não em 28/02 (erro de digitação do mês na página da RSSSF; o ogol e o Soccerway dão 28/01); jogos pela RSSSF; o ogol confere os placares
- 2022/23: jogos pela RSSSF; o ogol confere os placares; Taraji Wadi Al-Nes 1-1 Mosaset Al-Bireh (2023-01-20): o ogol dá 1-3; fica o 1-1 da RSSSF, que fecha a tabela dela (com o 1-3 o Taraji Wadi Al-Nes teria 9 derrotas, e não 8, e o Mosaset Al-Bireh uma vitória a mais); a temporada não tem artigo na Wikipédia
- 2023/24: a liga parou depois de 4 rodadas (de 17/8 a 7/10/2023) por causa da guerra; a RSSSF tem os jogos e a tabela do abandono ("Table at abandonment"); 6 jogos da 4ª rodada ficaram sem data ("tba") e não foram jogados; jogos pela RSSSF; o ogol confere os placares; Taraji Wadi Al-Nes 1-2 Hilal Al-Quds (2023-10-06): o ogol dá Hilal Al-Quds 1-2 Taraji Wadi Al-Nes, com o mando e o vencedor trocados; fica o da RSSSF, que fecha a tabela do abandono (Hilal Al-Quds 1-1-1 e 3-6, Taraji Wadi Al-Nes 1-1-2 e 3-7); o ogol tem 6 jogo(s) adiado(s) sem placar ("ADI"), os mesmos que a RSSSF dá sem placar (" - ", "tba"): não foram jogados; a tabela do artigo da Wikipédia é de antes do fim (10 jogos, contra 18 da RSSSF): não confere; sem campeão: a liga parou depois de 4 rodadas por causa da guerra de outubro de 2023 (RSSSF: "league abandoned due to Israeli invasion and destruction of Gaza Strip"); o ogol põe um campeão, que não houve; a classificação é a tabela no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Shabab Al-Khalil: 6
- Hilal Al-Quds: 4
- Taraji Wadi Al-Nes: 3
- Markaz Tulkarm: 2
- Markaz Shabab Al-Am'ari: 2
- Jabal Al-Mukaber: 2
- Shabab Al-Dhahiriya: 2
- Silwan: 1
- Markaz Balata: 1
- Sem campeão: 1986/87, 2005/06, 2023/24

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1976/77 | Silwan | Al-Arabi Beit Safafa |
| 1979 | Shabab Al-Khalil | Silwan |
| 1980 | Markaz Tulkarm | — |
| 1981/82 | Shabab Al-Khalil | YMCA Jerusalem |
| 1984 | Markaz Tulkarm | Hittin Nablus |
| 1985/86 | Shabab Al-Khalil | Thaqafi Tulkarm |
| 1986/87 | — | — |
| 1997 | Markaz Shabab Al-Am'ari | — |
| 2005/06 | — | — |
| 2006/07 | Taraji Wadi Al-Nes | — |
| 2008/09 | Taraji Wadi Al-Nes | Markaz Shabab Al-Am'ari |
| 2009/10 | Jabal Al-Mukaber | Hilal Al-Quds |
| 2010/11 | Markaz Shabab Al-Am'ari | Hilal Al-Quds |
| 2011/12 | Hilal Al-Quds | Shabab Al-Khalil |
| 2012/13 | Shabab Al-Dhahiriya | Hilal Al-Quds |
| 2013/14 | Taraji Wadi Al-Nes | Shabab Al-Dhahiriya |
| 2014/15 | Shabab Al-Dhahiriya | Markaz Balata |
| 2015/16 | Shabab Al-Khalil | Shabab Al-Khadr |
| 2016/17 | Hilal Al-Quds | Thaqafi Tulkarm |
| 2017/18 | Hilal Al-Quds | Ahli Al-Khalil |
| 2018/19 | Hilal Al-Quds | Shabab Al-Khalil |
| 2019/20 | Markaz Balata | Markaz Shabab Al-Am'ari |
| 2020/21 | Shabab Al-Khalil | Markaz Balata |
| 2021/22 | Shabab Al-Khalil | Jabal Al-Mukaber |
| 2022/23 | Jabal Al-Mukaber | Hilal Al-Quds |
| 2023/24 | — | — |

**Rebaixados marcados na classificação:** 41 em 15 edições (só onde a tabela publicada marca a queda); quem mais caiu: Markaz Tulkarm (4), Hilal Ariha (3), Shabab Yatta (3), Markaz Askar (2), Ahli Al-Khalil (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ple-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 5)

- **2008/09 · 1:** «Silwan              1-2 Shabab Al-Am'ari     [abandoned at 1-2 in second half
[Dec 14]                                      due to violence; result stood]» → «Silwan              1-2 Shabab Al-Am'ari     [abandoned at 1-2 in second half due to violence; result stood]
[Dec 14]»: 17ª rodada, Silwan x Shabab Al-Am'ari: a nota do jogo abandonado continua na coluna da direita da linha de baixo, a da data de 14/12: a nota volta para o jogo dela
- **2012/13 · 1:** «Al-Thahriyeh        awd Ahli Al-Khalil      [awarded 3-0; abandoned at 2-1,
Jenin               0-1 Markaz Balata        Ahli Al-Khalil walked off]» → «Al-Thahriyeh        awd Ahli Al-Khalil      [awarded 3-0; abandoned at 2-1, Ahli Al-Khalil walked off]
Jenin               0-1 Markaz Balata»: Al-Thahriyeh x Ahli Al-Khalil: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela
- **2015/16 · 1:** «Shabab Al-Khalil    awd Silwan              [awarded 3-0; originally 2-1, Silwan
Thagafi Tulkarm     1-3 Shabab Al-Khader     used suspended player]» → «Shabab Al-Khalil    awd Silwan              [awarded 3-0; originally 2-1, Silwan used suspended player]
Thagafi Tulkarm     1-3 Shabab Al-Khader»: Shabab Al-Khalil x Silwan: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela
- **2016/17 · 1:** «Shabab Yatta        awd Al-Thahriyeh        [awarded 3-0; originally 0-1, Thahriyeh
Shabab Al-Khalil    2-0 Duwwara              fielded ineligible player]» → «Shabab Yatta        awd Al-Thahriyeh        [awarded 3-0; originally 0-1, Thahriyeh fielded ineligible player]
Shabab Al-Khalil    2-0 Duwwara»: Shabab Yatta x Al-Thahriyeh: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela
- **2018/19 · 1:** «Markaz Balata        awd Thagafi Tulkarm      [awarded 0-3; abandoned at 2-1 in 80',
Shabab Al-Khalil     0-0 Ahli Al-Khalil        Balata walked off]» → «Markaz Balata        awd Thagafi Tulkarm      [awarded 0-3; abandoned at 2-1 in 80', Balata walked off]
Shabab Al-Khalil     0-0 Ahli Al-Khalil»: Markaz Balata x Thagafi Tulkarm: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 4)

- **2008/09:** a tabela do artigo da Wikipédia dá 35 gols contra ao Ahli Al-Khalil (a RSSSF, 32): os jogos da RSSSF fecham com 32; as rodadas 1 e 2 (de 21 a 31 de agosto, 22 jogos) são de 2008 (a página não dá o ano; até 30/12/2026 iam para 2009, porque o desempate do 10º lugar, de janeiro, vem antes das rodadas na página, e caíam em cima das rodadas de agosto de 2009 da temporada seguinte)
- **2009/10:** a tabela do artigo da Wikipédia dá ao Thaqafi Tulkarm 11 vitórias, 2 empates e 6 derrotas (19 jogos, e não 22): erro do artigo; a RSSSF fecha com os jogos
- **2011/12:** a tabela do artigo da Wikipédia troca um resultado entre o Jabal Al-Mukaber e o Thaqafi Tulkarm (Jabal Al-Mukaber 5-4-9 e 17-30, Thaqafi Tulkarm 4-3-11 e 20-37; a RSSSF, 6-4-8 e 18-29, 3-3-12 e 19-38): fica a da RSSSF, que os 90 jogos do Soccerway fecham clube a clube (o Soccerway confirma a tabela da RSSSF)
- **2017/18:** a tabela do artigo da Wikipédia dá ao Ahli Al-Khalil 12-9-1 e 51-20 e ao Mosaset Al-Bireh 9-5-8 e 28-29 (a RSSSF, 11-10-1 e 48-19, 9-6-7 e 27-26): é o Ahli Al-Khalil 2-2 Mosaset Al-Bireh da 11ª rodada dado como 5-3; o ogol dá 2-2, como a RSSSF, e os jogos da RSSSF fecham com a tabela dela

### Identidade dos clubes

Regras em `coleta/ple-1/clubes_ple.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga da Cisjordânia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões)
aponta para um clube.

Nome de exibição: o nome do clube na grafia do artigo da Wikipédia em inglês (Hilal Al-Quds, Jabal Al-Mukaber, Markaz
Balata, Markaz Shabab Al-Am'ari, Shabab Al-Dhahiriya, Taraji Wadi Al-Nes, Shabab Al-Khadr, Shabab Al-Samu...) ou, sem
artigo, na da RSSSF. O nome da cidade vai na grafia da RSSSF, a mesma em todos os clubes: "Al-Khalil" (Hebron; a
Wikipédia escreve "Ahli Al-Khaleel" e "Shabab Al-Khalil") e "Tulkarm" (a Wikipédia: "Markaz Tulkarem", "Thaqafi
Tulkarem"). Nenhum nome se repete no banco nem nos outros pacotes (conferido em 23/12/2026): os nomes árabes comuns
levam a cidade, como já vêm nas fontes (Al-Arabi Beit Safafa, Ahli Al-Khalil, Ahli Qalqilya, Islami Bethlehem, Hilal
Al-Quds, Hilal Ariha); o YMCA leva a cidade ("YMCA Jerusalem", como na RSSSF de 1981/82). Os clubes de Jerusalém
Oriental (Hilal Al-Quds, Jabal Al-Mukaber, Silwan, Sur Baher, Abu Dis, Al-Arabi Beit Safafa, YMCA Jerusalem) entram com
o país PLE.

As grafias mudam muito: a RSSSF de 2005/06 usa a transliteração da federação (Yata, Salwan, Jabal Al-Mokaper, Hilal
Al-Makdesi, Al-Khedher, Al-Dhahriah, Thagafi Tulkarem), a de 2008/09 em diante outra (Jabal Mukabar, Al-Thahriyeh, Wadi
Al-Neiss, Thagafi Tulkarm), o ogol uma terceira (Shabab Al Thahrea, Shabab Al-Khaleel, Shabab Al Amari) e as páginas
antigas trazem o nome árabe inteiro ("Nadi Shabab al-Khalil [Hebron SC]", "Markaz Ashabab al-Ijtima'i Tulkarm [Youth
Social Center]"). A chave tira os acentos, as aspas, o que vem entre colchetes, as cidades entre parênteses, os
prefixos "Nadi"/"Al-Nadi" (clube) e os hífens.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelas
notas da RSSSF (lista de campeões paleschamp.html, lista de fundação palesfound.html e as páginas das temporadas) e pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/ple-1/wikipedia/clubes/, consulta de 23/12/2026), conferidas
casando a tabela da RSSSF com os jogos, com a tabela da Wikipédia e com os jogos do ogol pelos números:
- Shabab Al-Dhahiriya = Al-Thahriyeh (RSSSF) = Al-Dhahriah/Al-Dhariah (2005/06) = Shabab Al Thahrea (ogol) = Shabab
  Azthahiryya (1986/87) = Shabab Al-Zahiriyya (copa de 1983): o clube de ad-Dhahiriya, perto de Hebron (o artigo:
  "founded 1974 as Al-Dhahiriya Youth Football Club"; a lista de campeões conta 2 títulos do "Al-Thahriyeh"). A tabela
  da Wikipédia põe o "Shabab Al-Dhahiriya SC" na linha do Al-Thahriyeh da RSSSF em todas as temporadas.
- Taraji Wadi Al-Nes = Wadi Al-Neiss (RSSSF, ogol) = Wadi Al-Nes (2005/06) = Tarji Wadi Al-Nes: o clube da aldeia de
  Wadi Al-Nes, perto de Belém (a lista de fundação: "Wadi Al-Neiss YC 1974 Bethlehem"; o artigo dá 1984). Os três
  títulos da lista (2006/07, 2008/09, 2013/14) são dele.
- Markaz Shabab Al-Am'ari = Shabab Al-Am'ari (RSSSF) = Shabab Al Amari (ogol) = "Shabab al-Amaari" (1997): o clube do
  campo de refugiados de Al-Am'ari, em Ramallah/Al-Bireh (o artigo: "founded in 1953 at Al-Am'ari refugee camp ... West
  Bank Premier League trophy two times in 1997 and 2011").
- Markaz Balata = "Markaz ash-Shabab al Ijtima'i [Balata]" (1981/82) = "Shabab Balata" (a RSSSF de 2005/06: "earlier
  listed as Shabab Balata; possibly changed name"): o centro da juventude do campo de Balata, em Nablus (o artigo:
  "Markaz Shabab Balata ... Founded in 1954"; a lista de fundação: "Nadi Shabab Balatah 1950 Nablus").
- Markaz Tulkarm = "Markaz-Tulkarm" (1980) = "Markaz Ashabab al-Ijtima'i Tulkarm [Youth Social Center]" (1981/82) =
  "Markaz Shabab Tulkarm" (1984; a Wikipédia de 2010/11 e 2011/12) = Markaz Tulkarem: o centro da juventude de Tulkarm (a
  lista de campeões conta 2 títulos do "Markaz Tulkarm", 1980 e 1984). Não é o Thaqafi Tulkarm.
- Thaqafi Tulkarm = Thagafi Tulkarm/Tulkarem (RSSSF) = "Al-Nadi al-Thaqafi Tulkarim [Cultural SC]" (1981/82) = "Thaqafi
  Tulkarm" (1985/86) = Thaqafi Tulkarem (ogol, Wikipédia): o clube cultural de Tulkarm (o artigo: fundado em 1970).
- Shabab Al-Khalil = "Nadi Shabab al-Khalil [Hebron SC]" (1981/82) = Shabab Al-Khaleel (2005/06, ogol): o clube da
  juventude de Hebron (o artigo: fundado em 1943; a lista de fundação: 1944). Seis títulos na lista. Não é o Ahli
  Al-Khalil (outro clube de Hebron, fundado em 1974).
- Hilal Al-Quds = "Hilal Al-Makdesi (Jerusalem)" (2005/06; "maqdisi" é "de Jerusalém", e a tabela dá "[Jerusalem]"):
  o clube de Jerusalém Oriental fundado em 1972 (o artigo; a lista de fundação: "Al-Hilal Al-Quds 1972"). Não é o
  Jabal Al-Mukaber nem o Silwan, também de Jerusalém Oriental.
- Jabal Al-Mukaber = Jabal Mukabar (RSSSF, ogol) = Jabal Al-Mokaper (2005/06): o clube do bairro de Jabel Mukaber, em
  Jerusalém Oriental (o artigo dá 1996; joga em Al-Ram).
- Silwan = Silwan SC = Salwan (2005/06): o clube do bairro de Silwan, em Jerusalém Oriental, campeão de 1976/77 (a lista
  de campeões conta o título do "Silwan" de 1976/77 e o mesmo nome sobe da 2ª divisão em 2014/15). A lista de fundação
  dá 1992 ("Nadi Silwan ... 1992"), depois do título de 1976/77. Confirmado um clube só em 24/12/2026: a Wikipédia em
  árabe ("نادي سلوان", com a PalSport) dá a fundação em 13/10/1965, em Jerusalém, e a história seguida até hoje, com
  "1977م: أهم الإنجازات وهي الفوز ببطولة الدوري الفلسطيني" (o título de 1976/77); o 1992 da RSSSF não é refundação.
- Mosaset Al-Bireh = Al-Bireh/Al-Birah (RSSSF, ogol) = Al-Bireh Institute/Institution, Shabab Al-Bireh Institute e
  Shabab Al-Bireh (a Wikipédia, na linha do Al-Bireh da RSSSF, conforme o ano) = "Mu'assassat al-Bireh" (1981/82;
  "mu'assasa" é "instituição"): o clube de Al-Bireh, ao lado de Ramallah. O nome é o do artigo da liga na Wikipédia
  ("Mosaset Al-Bireh Club", 9º de 2021/22, a linha do Al-Bireh da RSSSF). A lista de fundação da RSSSF dá um "Shabab
  Al-Bireh 1964 Ramallah", o mesmo clube com o nome curto (confirmado em 24/12/2026: o nome árabe é "مؤسسة شباب
  البيرة", Mu'assasat Shabab al-Bireh, e a Wikipédia em árabe, com a página do clube na federação, pfa.ps, cópia do
  Archive de 02/05/2011, dá 1964 como o ano da "مجموعة البيرة الأولى", que se fundiu ao Al-Bireh Al-Ahli em 1976 com o
  nome de hoje). O "Al-Bireh Group (Al-Bireh)", 4º de 1976/77 (a Wikipédia: "Al-Beireh Group"), é o mesmo clube: é a
  "مجموعة البيرة الأولى" ("o Primeiro Grupo de Al-Bireh", de 1964) antes ou na hora da fusão de 1976. A federação
  (pfa-club7.html) conta a história da "Group" como a do clube, e o 1964 da lista de fundação da RSSSF é o ano dela.
  Pela D-29 a, a fusão continua a "Group", porque o clube novo fica com a história dela. Decisão do Guilherme de
  24/12/2026 (antes, um clube à parte).
- Duwwara = Shabab Dura (a Wikipédia de 2014/15 a 2016/17, na linha do Duwwara da RSSSF, com os mesmos números) = Duwwara
  SC: o clube de Dura, perto de Hebron (o artigo do Shabab Dura: fundado em 1943).
- Ahli Al-Khalil = Ahli Al-Khaleel (2005/06, Wikipédia) = Al-Ahli Al-Khalil (2008/09): o Al-Ahli de Hebron (o artigo:
  fundado em 1974).
- Ahli Qalqilya = Al-Ahli Qalqilya (2019/20) = "Al-ahli SC" (ogol de 2019/20, o mesmo código de equipe nos jogos dele) =
  "Al-Nadi al Ahli Qalqilia" (1981/82): o Al-Ahli de Qalqilya. Não é o Islami Qalqilya.
- Islami Bethlehem = "Nadi Islami Beithlehem [Islamic Club of Bethlehem]" (1981/82) = "Islamic Club of Bethlehem"
  (1985/86 e 1986/87) = "Al-Islam" (2005/06): o clube islâmico de Belém. O "Al-Islam" de 2005/06 é ele, e não o Islami
  Qalqilya: o Islami Bethlehem está na 1ª divisão de 2008/09 (sem ter subido em 2006/07 a 2007/08, que não tiveram liga)
  e o Islami Qalqilya joga a 2ª divisão de 2008/09 (a confirmar).
- Hittin Nablus = "Hittin Club Nablus" (1981/82) = "Majmoo'at Hittin" (1984, "o grupo Hittin"): o clube Hittin de
  Nablus (a lista de fundação: "Nadi Al-Hattein, Hattein SC, 1959 Nablus").
- Shabab Yatta = Yatta = Yata (2005/06) = Yatta FC (ogol): o clube de Yatta, perto de Hebron (o artigo: fundado em 1982).
- Shabab Al-Khadr = Al-Khader = Al-Khedher (2005/06) = Shabab Al-Khader: o clube de Al-Khader, perto de Belém (o artigo).
- Shabab Al-Samu = Shabab Al-Smoa (RSSSF) = Shabab Alsamu (ogol, Wikipédia): o clube de as-Samu, perto de Hebron.
- Shabab Al-Ubeidieh = Shabab Al-Ubeidi (2023/24, o nome cortado na lista dos jogos) = Shabab Al-Obaideya (ogol) =
  Shabab Al-Ibedea, Shabab Al-Ubaidiya (Wikipédia): o clube de al-Ubeidiya, perto de Belém.
- Al-Quwaat Al-Falistinia = "Palestinian Forces" (a RSSSF de 2019/20: "aka Al-Quwaat Al-Falistinia"): o time das forças
  de segurança palestinas.
- Sur Baher = "Sur Baher (Al-Maqdesi)" (2008/09); Abu Dis = Abu Dees; Markaz Askar = "Markaz Azkar" (2005/06, erro de
  digitação: o Markaz Askar joga as outras rodadas); Hilal Ariha = Hilal Areeha (Jericó); Al-Arabi Beit Safafa =
  "Al-Arabi" (2005/06) = "Al-Arabi (Beit Safafa)" (2008/09) = "Arabi Club Beit Safafa" (1981/82); YMCA Jerusalem = "YMCA
  (Jerusalem)" (1976/77) = "YMCA" (1984).
- "Shabab Azzaririya", 10º de 1981/82, fica à parte, sem ligação conhecida: pode ser o Shabab Al-Dhahiriya (com o "h"
  trocado por "r") ou um clube de al-Eizariya (Betânia); nenhuma fonte diz qual (a confirmar).
```

## 8. O que não deu para coletar

- **Fora do pacote:** a liga de Gaza (Gaza Strip League; pode virar competição à parte, com 19 edições e os jogos de 2012/13 a 2022/23 na RSSSF); o "Palestine Championship" nacional de 1996 a 2002; o campeonato do Mandato (APSF/PSF: 1938 e de 1944/45 a 1946/47); as copas (West Bank Cup, Yassir Arafat Cup, Super Cup, Palestine Cup, FA Cup); a 2ª divisão e as de baixo; o "West Bank Club Championship" de 2007 (mata-mata); a temporada 2026/27, que recomeçou em setembro de 2026 depois de três anos parada (2024/25 e 2025/26 não foram disputadas).
- **Edições sem jogos:** 9 (1976/77, 1979, 1980, 1981/82, 1984, 1985/86, 1986/87, 1997, 2006/07).
- **Edições sem jogos** (9): 1976/77, 1979, 1980, 1981/82, 1984, 1985/86, 1986/87, 1997, 2006/07.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/ple-1.md`):

- PLE1-001 (media) C datas — 2021/22: a página dá "Round 12 [Feb 28]" e logo abaixo "[Jan 29]" para os outros 3 jogos da rodada: erro de digitação do mês; o ogol e o Soccerway dão 28/01/2022 aos três (e 29/01 aos outros), e 28/02 cai depois da rodada 16 (25 
- PLE1-002 (media) C jogos (fonte nova) — 2010/11; 2011/12: o Soccerway mostra os jogos no formato novo: 2011/12 os 90 (a tabela que eles dão é igual à da RSSSF no pacote, clube a clube: Jabal Al-Mukaber 6-4-8 18-29, Thaqafi Tulkarm 3-3-12 19-38, o que decide a divergência com a 

## 10. Arquivos e comandos

Código em `coleta/ple-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa do ogol a liga da Palestina ("liga-da-palestina", id 2999: é a liga da Cisjordânia, a West Bank League; a de |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da Palestina para data/coleta/ple-1/rsssf/: a lista de campeões (paleschamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/ple-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga da Cisjordânia pela lista da RSSSF (data/coleta/ple-1/rsssf/paleschamp.html, de Hans |
| `clubes_ple.py` | Identidade dos clubes da liga da Cisjordânia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) |
| `explicacoes.py` | Correções e casos especiais da liga da Cisjordânia, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga da Cisjordânia, já com o nome de exibição dos clubes (clubes_ple.py). A temporada |
| `importar.py` | Monta o pacote do Campeonato Palestino (ple-1), a liga da Cisjordânia (West Bank Premier League, a que dá a vaga na |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga da Cisjordânia (data/coleta/ple-1/rsssf/, pasta tablesp/ da RSSSF). A temporada de cada |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/ple-1.md) a partir do pacote e de data/coleta/ple-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final dos artigos de temporada da liga da Cisjordânia na Wikipédia em inglês |

- Fontes baixadas: `data/coleta/ple-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-ple-1/`.
- Pacote: `data/coleta/ple-1/pacote/`; relatório: `docs/coleta/ple-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ple-1/baixar_ogol.py
python coleta/ple-1/baixar_rsssf.py
python coleta/ple-1/baixar_wikipedia.py
python coleta/ple-1/importar.py
python coleta/ple-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py ple-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

