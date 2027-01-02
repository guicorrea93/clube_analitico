# Campeonato Norte-Coreano (`prk-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/prk-1/pacote/`, do código `coleta/prk-1/` e do relatório `docs/coleta/prk-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 41, de 1985 a 2025/26; 34 sem jogos.
- **Jogos:** 419 (419 com placar); **gols:** 1086; **gols com autor:** 18 (2%); **cartões:** 0.
- **Clubes:** 26; **artilheiros:** 1 edições com artilheiro (1 linhas, com empates).
- **Classificação final:** 20 edições; **tabelas publicadas guardadas para conferência:** 86 linhas.
- **No banco:** sim; **último commit do pacote:** 7e5b683b.
- **Observação da competição:** liga nacional desde 1985 (Technical Innovation Contest até 2009, Highest Class Football League de 2010 a 2017, DPR Korea Premier Football League desde 2017/18); a maioria das edições só com o campeão; 2019/20 abandonada; 2020/21 não disputada; 1984 (só na Wikipédia) e a era 1947-1960 fora

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 41. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1985 a 2025/26). A base é a lista de campeões da RSSSF (`nkorchamp.html`, de 1985 a 2023/24), com três edições que ela não tem: 2017 (a última Highest Class Football League, de março a outubro de 2017), 2024/25 e 2025/26, pela Wikipédia e pelo ogol. A temporada é o ano civil até 2017 e tem dois anos de 2017/18 em diante (dezembro a outubro). Títulos: April 25 22, Kigwancha 6, Pyongyang City 5, Amnokgang 3, Ryomyong 2, Chadongcha 1, Hwaebul 1.

**Fontes:** RSSSF (`data/coleta/prk-1/rsssf/`, pasta `tablesn/`: a lista de campeões, 24 páginas de temporada e a lista de datas de fundação `nkorfound.html`; nenhuma página tem autores de gol); Wikipédia em inglês (artigo da liga, com a lista de campeões e os artilheiros; artigos das temporadas: tabelas em 1995, 2011, 2012, 2013, 2014 e de 2017/18 a 2019/20, a matriz de resultados de 2017/18, caixas de jogo em 2007, 2012, 2013 e nos anos recentes; os artigos dos clubes, em `data/coleta/prk-1/wikipedia/clubes/`); ogol (competição "campeonato-da-coreia-do-norte", id 3037: só os campeões, nenhuma edição tem jogos; `data/coleta/prk-1/ogol/` e `data/cache/ogol-prk-1/`).

**Clubes:** 26, todos da Coreia do Norte (país novo no banco: PRK). Nome na romanização da RSSSF e da Wikipédia, sem "Sports Club" e sem os sinais do McCune-Reischauer. Identidade pela regra D-29 a (motivos no `coleta/prk-1/clubes_prk.py`): April 25 = Central Sports Training School SC (o time do Exército); Pyongyang City = Pyongyang Club (1991) = Pyongyang Municipal = Pyongyang SC; Kyonggongopsong = Kyonggongop = Ministry of Light Industry; Kigwancha = Locomotive (Sinuiju); Amnokgang = Amrokgang = Amrokkang; Chadongcha = Jadongcha (1995) = Chandongcha, o campeão de 1989 (mesmo nome em coreano, 자동차, e mesma cidade, Chongjin; confirmado pela RSSSF da Copa da Ásia de 1989/90). Sobaeksu, Ryomyong e Jebi (também militares) ficam separados do April 25.

**Regras:** placar da RSSSF; jogos sem placar ("-", "bt", "probably won") ficam de fora, contados na observação da edição. Data: só quando a página dá um dia; os dois dias do fim de semana ("[Dec 2,3]") e os intervalos ("[Sep 1-16]") ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação (D-228); o dia com "?" ("[Mar 20?]") fica, com "data incerta (a página: 20/03?)" (D-246; sem data se põe um clube com 2 jogos no mesmo dia). Em 2017/18 o mando dos jogos que a lista da RSSSF dá com o mesmo clube em casa nos dois turnos e os 10 jogos que ela não tem saem da matriz de resultados da Wikipédia. Autores dos gols: as caixas de jogo da Wikipédia (2012 e 2013), só quando estão todos (os incompletos ficam em `gols_texto`). Classificação: a tabela da RSSSF, com o pódio da lista de campeões em cima; nas edições só com o pódio, o pódio sem números (menos o campeão, quando a página os dá). Pontos por vitória tirados da tabela (3 em todas as que têm números). Artilheiros: o artigo da liga na Wikipédia (de 2017/18 em diante; sem o número de gols em 2021/22 e 2024/25). Correções com prova em `coleta/prk-1/explicacoes.py`.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 3.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2012, 2017/18, 2019/20.
- **Edições sem tabela para conferir** (35): 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2013, 2014, 2015, 2016, 2017, 2021/22, 2022/23, 2023/24, 2024/25, 2025/26.
- **Edições com menos jogos que o esperado:** 2013 (38 de 45), 2014 (2 de 66).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 10 | 3 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 11 | 416 | 52% | 0% | 79% | 0% | 0% | 0% | 2% | 0.0 |
| 2020s | 5 | 0 | — | — | — | — | — | — | — | — |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1985 a 1994:  clubes
- 1995: 8 clubes
- 1996 a 2006:  clubes
- 2007: 4 clubes
- 2008 a 2010:  clubes
- 2011: 4 clubes
- 2012: 17 clubes
- 2013: 10 clubes
- 2014 a 2017:  clubes
- 2017/18 a 2018/19: 13 clubes
- 2019/20: 12 clubes
- 2021/22 a 2025/26:  clubes

**Pontos por vitória:**

- 1985 a 1994: 
- 1995: 3
- 1996 a 2010: 
- 2011 a 2014: 3
- 2015 a 2017: 
- 2017/18 a 2021/22: 3
- 2022/23 a 2025/26: 

**Nome oficial:**

- 1985 a 2009: DPR Korea League <ano>
- 2010 a 2017: Highest Class Football League <ano>
- 2017/18 a 2025/26: DPR Korea Premier Football League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1985 a 1994: formato não conhecido (só o campeão)
- 1995: pontos corridos, 8 clubes, 28 jogos cada (sem jogos: só a tabela final)
- 1996: 3 primeiros conhecidos, 22 jogos cada (só os jogos e os pontos)
- 1997 a 2001: formato não conhecido (só o campeão)
- 2002: turno único ("Autumn Soccer Round-Robin Competition"; só a ordem dos três primeiros)
- 2003 a 2004: formato não conhecido (só o campeão)
- 2005: duas fases (só o campeão)
- 2006: três torneios ("Technical Innovation Contests"; só o campeão)
- 2007: grupos, semifinais, disputa do 3º lugar e final (só os jogos do mata-mata, menos uma semifinal sem placar)
- 2008 a 2009: formato não conhecido (só o campeão)
- 2010: seis torneios ao longo do ano ("rounds"; só o pódio)
- 2011: seis torneios ao longo do ano e quadrangular final dos 4 primeiros (só a tabela do quadrangular)
- 2012: primeira fase em 2 grupos (8 e 9 clubes), semifinais, disputa do 3º lugar e final (só os resultados conhecidos da primeira fase)
- 2013: turno único, 10 clubes (jogos incompletos: 38 de 45; a tabela é a dos jogos conhecidos)
- 2014: turno único, 12 clubes (só os três primeiros; os números só do campeão)
- 2015: turno único, 12 clubes (só o campeão e o vice)
- 2016: mata-mata com 8 clubes nas quartas de final (só o pódio)
- 2017: Highest Class Football League (só o campeão e o vice)
- 2017/18: pontos corridos, 13 clubes
- 2018/19: pontos corridos em ida e volta, 13 clubes (152 dos 156 jogos: os outros não foram jogados)
- 2019/20: pontos corridos, 12 clubes (abandonada)
- 2021/22: pontos corridos em ida e volta, 12 clubes (só os três primeiros; os números só do campeão)
- 2022/23: três fases, 12 clubes (só os três primeiros)
- 2023/24: três fases, 12 clubes (só os quatro primeiros)
- 2024/25: três fases (só os três primeiros)
- 2025/26: três fases (só o campeão)

**Fases e grupos de cada edição com mais de uma fase:**

- 2007: Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 13 edições
- lista de campeões: 3 edições
- Wikipédia e ogol: 2 edições
- Wikipédia: 1 edições

**Observações das edições:**

- 1995: a RSSSF e a Wikipédia só têm a tabela final (8 clubes, 28 jogos cada, sem os jogos)
- 1996: a RSSSF só tem os três primeiros, com os jogos e os pontos ("Locomotive won the championship on goal difference (1 better than Rimyongsu's)")
- 2002: "Autumn Soccer Round-Robin Competition 2002", do fim de julho a meados de setembro: a RSSSF só tem a ordem dos três primeiros; também jogaram o Pyongyang City, o Wolmido e a North Hwanghae Provincial College of Physical Education
- 2005: a RSSSF tem só a "second phase" ("Regional Football Games", de 2 de maio a 25 de junho), com o April 25, o Amnokgang e o Pyongyang City nos três primeiros; o título do ano é do Pyongyang City (lista da RSSSF, Wikipédia e ogol)
- 2006: a RSSSF só tem o campeão e o 3º (Kigwancha); o Kyonggongopsong "reportedly finished 6th"
- 2007: decisão do Guilherme (23/12/2026): campeão o Pyongyang City, como a lista da RSSSF, a Wikipédia e o ogol (a final do "technical innovation contest of the A class teams", de fevereiro a março: Pyongyang 2-0 Amnokgang). A página da RSSSF de 2007 traz também uma fase final de 19 de maio, com 6 clubes, e diz "Champions: Amnokgang Sports Group"; a semifinal Amnokgang x Kyonggongopsong ("Amrokgang bt Ministry of Light Industry") só tem o vencedor, o Amnokgang: fica de fora; dos grupos só se sabe "Group A 2. Pyongyang City" e "Group B 1. Amrokgang"
- 2009: a página da RSSSF de 2009 só tem as copas; o Chadongcha e o Wolmido caíram (Wikipédia; as linhas deles ficam sem posição e sem números, regra comum (e))
- 2010: a liga teve seis "rounds" (torneios) ao longo do ano; a lista da RSSSF dá o pódio do 4º (April 25, Sobaeksu, Amnokgang; junho e julho). Os 20 resultados conhecidos do 3º (maio, parte do Pochonbo Torch Prize) ficam de fora
- 2011: a liga teve seis "rounds" e um quadrangular final dos 4 primeiros em novembro (a tabela da RSSSF e da Wikipédia, sem os jogos). A "Final Ranking" da página da RSSSF e o artigo da liga na Wikipédia põem o Kigwancha em 2º; a lista de campeões da RSSSF segue o quadrangular (Sobaeksu 2º, Amnokgang 3º)
- 2012: 12º Festival Esportivo do Povo, em outubro: dois grupos (8 e 9 clubes), semifinais, 3º lugar e final, pela Wikipédia (a página da RSSSF de 2012 só tem os outros torneios do ano: Mangyongdae Prize, Pochonbo Torch Prize e o Technical Innovation Contest de junho e julho, ganho pelo Rimyongsu). As tabelas dos grupos são as dos resultados conhecidos (13 e 15 jogos), sem as datas; as tabelas dos grupos da Wikipédia ("update 1 November 2012", fonte KCTV) são a soma dos resultados conhecidos, menos os gols pró do Maebong (12; os 8 jogos dão 17) e do Rimyongsu (13; os jogos dão 18): os gols contra de todos e os pró dos outros 15 clubes fecham com os jogos, então os dois números são erro de digitação da tabela. A classificação usa a soma dos jogos; tabelas_publicadas fica com o número da Wikipédia
- 2013: turno único de 10 clubes, de 2 a 27 de outubro, no Estádio Kim Il Sung: a RSSSF tem 38 dos 45 jogos ("38 of 45 results available"). Os 7 que faltam ficam de fora: Mangyongbong x Kigwancha, Wolmido x Kyonggongopsong e Mangyongbong x Rimyongsu sem resultado conhecido, e quatro com o vencedor provável ("Hwaebul probably won" contra o April 25, "April 25 probably won" contra o Pyongyang City; a Wikipédia também dá a vitória do Amnokgang sobre o Myohyangsan e do Hwaebul sobre o Kigwancha). A classificação é a tabela dos jogos conhecidos, com os três primeiros da "Top Final Table" em cima (o April 25 terminou com 9 jogos, 5 vitórias, 3 empates, 1 derrota e 18 pontos). A tabela da Wikipédia conta os vencedores prováveis e não serve para conferir. Os boletins da KCNA de outubro de 2013 (reproduzidos no blog Chollima Football Fans, calciocorea.altervista.org) dão 31 dos 38 jogos, com os mesmos placares e as mesmas datas da RSSSF (o Pyongyang City x Myohyangsan é 2-0, como na RSSSF), e o mesmo fim (April 25 com 5 vitórias, 3 empates e 1 derrota em 9 jogos; Mangyongbong 2º, Hwaebul 3º); não têm os dias 4, 10, 11 e 14, então não dão os 7 que faltam; o Pyongyang City x Myohyangsan da 9ª rodada é 2-0 na RSSSF e 2-1 na Wikipédia; fica o da RSSSF, que fecha a tabela dela (Myohyangsan com 5 gols pró nos 8 jogos conhecidos)
- 2014: a RSSSF só tem os três primeiros (o Hwaebul com 11 jogos, 7 vitórias, 3 empates, 1 derrota e 24 pontos, sem os gols) e 16 resultados soltos ("Championship"), sem as datas; 4 deles são os mesmos (com o mesmo placar) dos do Pochonbo Torch Prize da mesma página, e não há como saber quais são da liga: ficam de fora (a tabela da Wikipédia é a soma desses 16). Decisão do Guilherme (23/12/2026): o campeão é o Hwaebul, da liga (o ogol põe na edição "2013/14" o mesmo campeão). Dois desses resultados são da liga pelo boletim da KCNA de 17/10/2014 ("Premier league football matches for the DPRK Championships, started on September 20 ... The match between Sonbong Team and April 25 Team ended 2:1 on September 26 and the match between Kigwancha Team and Amnokgang Team 3:2 on September 30"; blog Chollima Football Fans) e entram; a KCNA de 03/11/2014 confirma o Hwaebul campeão com 7 vitórias, 3 empates e 1 derrota e o April 25 2º
- 2015: turno único de 12 clubes, de 20 de setembro ao fim de outubro (Wikipédia); só o campeão e o vice são conhecidos. Os números do campeão (11 jogos, 10 vitórias e 1 empate, sem os gols) são do boletim da KCNA do fim da liga, reproduzido no blog Chollima Football Fans ("Concluso il Campionato", 30/10/2015: "I tornei sono stati vinti ... del 25 Aprile (10 vittorie e 1 pareggio per i maschi ...). Secondi ... l'Hwaebul")
- 2016: a liga foi decidida em mata-mata (quartas, semifinais e final); a Wikipédia tem só dois resultados das quartas (25/10/2016: Kigwancha 2-1 Hwaebul e Amnokgang 3-1 Sobaeksu) e diz que o Kigwancha ganhou do April 25 na final, sem o placar: os jogos ficam de fora
- 2017: a última Highest Class Football League (março a outubro de 2017), antes da Premier League de 2017/18 (dezembro de 2017 a outubro de 2018): decisão do Guilherme (23/12/2026), a edição entra com o April 25 campeão e o Hwaebul vice, pela Wikipédia e pelo ogol (a lista da RSSSF não a tem); campeão: Wikipédia (artigo da temporada e da liga, fonte The Pyongyang Times/Naenara) e ogol (edição "2017"); a lista da RSSSF não tem a edição
- 2017/18: primeira DPRK Premier League, em ida e volta, de dezembro de 2017 a outubro de 2018. Jogos: os da RSSSF (as datas da página são os dois dias do fim de semana, "[Dec 2,3]", ou um intervalo, "[Sep 1-16]": o jogo fica sem a data, com "data entre ..." na observação);o mando dos jogos que a lista da RSSSF dá com o mesmo clube em casa nos dois turnos, e os jogos que ela não tem, pela matriz de resultados da Wikipédia (completa, sem as datas); Ryomyong 3-0 Wolmido: a RSSSF põe o jogo na "Round 25 [Jul 15 - apparently reported erroneously]"; o Ryomyong x Wolmido em casa é o 2-0 de setembro/outubro (a matriz de resultados da Wikipédia também dá 2-0; o Wolmido x Ryomyong foi o 1-2 da 12ª rodada): fica de fora; 15 jogo(s) com o mando pela matriz de resultados da Wikipédia; 10 jogo(s) que a RSSSF não tem, pela matriz (sem a data); 9 jogo(s) da página sem placar ("-": adiados, não jogados ou jogados depois com a data nova) não entram; o artilheiro da Wikipédia (An Il-bom, April 25, 19 gols) fica de fora: fonte única (D-75); a tabela final da RSSSF não fecha (ela mesma avisa "total goal difference -1" e põe "[31-18?]" no Kigwancha); com os jogos que ficam, o Kigwancha tem 1 gol contra a menos (17), o Wolmido 1 gol pró a menos (24) e o Sobaeksu 1 gol contra a menos (27). Os três vêm da tabela, não dos jogos: a matriz de resultados da Wikipédia, completa, dá os mesmos números do Kigwancha e do Wolmido; o Sobaeksu x Ryomyong da 8ª rodada é 0-1 na RSSSF e 0-2 na matriz (fica o da RSSSF; com o 0-2 o Ryomyong passaria a 47 gols pró, um a mais que a tabela)
- 2018/19: 152 dos 156 jogos ("remaining matches apparently not played due to irrelevance"); a RSSSF diz que o Kigwancha "reportedly finished runners-up although published results suggest they cannot have finished higher than fourth": fica a ordem da tabela (Ryomyong vice, como a lista de campeões); 4 jogo(s) da página sem placar ("-": adiados, não jogados ou jogados depois com a data nova) não entram; o artilheiro da Wikipédia (Rim Chol-min, April 25, 21 gols) fica de fora: fonte única (D-75)
- 2019/20: a liga parou depois de 6 rodadas ("break until March 2020, but league was not resumed due to Covid-19 pandemic"); o Amnokgang x Sonbong da 5ª rodada não foi jogado ("[not played]"; a Wikipédia o conta como empate); 1 jogo(s) da página sem placar ("-": adiados, não jogados ou jogados depois com a data nova) não entram; sem campeão: abandonada pela covid-19 (RSSSF: "abandoned"); a classificação é a tabela no momento do abandono
- 2021/22: a RSSSF só tem os três primeiros (o April 25 com 22 jogos, 18 vitórias, 1 empate, 3 derrotas, 61 gols pró e 55 pontos) e os outros participantes; pódio pela página da temporada (nkor2022): a lista de campeões da RSSSF dá Ryomyong 2º e Amnokgang 3º
- 2022/23: a RSSSF só tem os três primeiros e dois jogos da 1ª rodada (ficam de fora); a liga passou a ter três fases ("stages"), sem o detalhe conhecido; pódio pela página da temporada (nkor2023): a lista de campeões da RSSSF dá Ryomyong 2º e Kigwancha 3º; o artilheiro da Wikipédia (Pak Kwang-chon, Ryomyong, 22 gols) fica de fora: fonte única (D-75)
- 2023/24: a RSSSF só tem os quatro primeiros e três jogos da 1ª rodada (ficam de fora); o artilheiro fica de fora: a Wikipédia dá o Pak Kwang-chon com "+ 9" e a RSSSF o Kwon Hyok Jun (Amnokgang) e o Pak Kwang Chon (Ryomyong) com 5 gols cada, sem dizer de qual fase (D-75)
- 2024/25: só os três primeiros (Wikipédia); a RSSSF tem 2 jogos e a tabela de abril, sem o campeão; o artilheiro da Wikipédia (Pak Kwang-chon, Ryomyong, sem o número; fonte KCNA que não se abre) fica de fora: fonte única (D-75); campeão: Wikipédia (artigo da temporada: "The April 25 team won the men's premier football league, followed by the Sobaeksu team and the Ryomyong team", fonte KCNA de novembro de 2025) e ogol (edição "2025"); a lista da RSSSF deixa a temporada em branco
- 2025/26: só o campeão (Wikipédia e ogol); os 9 resultados soltos da Wikipédia ficam de fora; campeão: Wikipédia (artigo da temporada e da liga, fonte The Pyongyang Times de 22/11/2026) e ogol (edição "2026"); a RSSSF não tem a temporada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- April 25: 22
- Kigwancha: 6
- Pyongyang City: 5
- Amnokgang: 3
- Ryomyong: 2
- Chadongcha: 1
- Hwaebul: 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1985 | April 25 | — |
| 1986 | April 25 | — |
| 1987 | April 25 | — |
| 1988 | April 25 | — |
| 1989 | Chadongcha | — |
| 1990 | April 25 | — |
| 1991 | Pyongyang City | — |
| 1992 | April 25 | — |
| 1993 | April 25 | — |
| 1994 | April 25 | — |
| 1995 | April 25 | Rimyongsu |
| 1996 | Kigwancha | Rimyongsu |
| 1997 | Kigwancha | — |
| 1998 | Kigwancha | — |
| 1999 | Kigwancha | — |
| 2000 | Kigwancha | — |
| 2001 | Amnokgang | — |
| 2002 | April 25 | Rimyongsu |
| 2003 | April 25 | — |
| 2004 | Pyongyang City | — |
| 2005 | Pyongyang City | — |
| 2006 | Amnokgang | — |
| 2007 | Pyongyang City | Amnokgang |
| 2008 | Amnokgang | — |
| 2009 | Pyongyang City | — |
| 2010 | April 25 | Sobaeksu |
| 2011 | April 25 | Sobaeksu |
| 2012 | April 25 | Sonbong |
| 2013 | April 25 | Mangyongbong |
| 2014 | Hwaebul | April 25 |
| 2015 | April 25 | Hwaebul |
| 2016 | Kigwancha | April 25 |
| 2017 | April 25 | Hwaebul |
| 2017/18 | April 25 | Ryomyong |
| 2018/19 | April 25 | Ryomyong |
| 2019/20 | — | — |
| 2021/22 | April 25 | Ryomyong |
| 2022/23 | April 25 | Ryomyong |
| 2023/24 | Ryomyong | April 25 |
| 2024/25 | April 25 | Sobaeksu |
| 2025/26 | Ryomyong | — |

**Rebaixados marcados na classificação:** 10 em 9 edições (só onde a tabela publicada marca a queda); quem mais caiu: Chadongcha (1), Wolmido (1), Myohyangsan (1), Ryongaksan (1), Chobyong (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/prk-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 3)

- **2012:** as tabelas dos grupos da Wikipédia ("update 1 November 2012", fonte KCTV) são a soma dos resultados conhecidos, menos os gols pró do Maebong (12; os 8 jogos dão 17) e do Rimyongsu (13; os jogos dão 18): os gols contra de todos e os pró dos outros 15 clubes fecham com os jogos, então os dois números são erro de digitação da tabela. A classificação usa a soma dos jogos; tabelas_publicadas fica com o número da Wikipédia
- **2013:** o Pyongyang City x Myohyangsan da 9ª rodada é 2-0 na RSSSF e 2-1 na Wikipédia; fica o da RSSSF, que fecha a tabela dela (Myohyangsan com 5 gols pró nos 8 jogos conhecidos)
- **2017/18:** a tabela final da RSSSF não fecha (ela mesma avisa "total goal difference -1" e põe "[31-18?]" no Kigwancha); com os jogos que ficam, o Kigwancha tem 1 gol contra a menos (17), o Wolmido 1 gol pró a menos (24) e o Sobaeksu 1 gol contra a menos (27). Os três vêm da tabela, não dos jogos: a matriz de resultados da Wikipédia, completa, dá os mesmos números do Kigwancha e do Wolmido; o Sobaeksu x Ryomyong da 8ª rodada é 0-1 na RSSSF e 0-2 na matriz (fica o da RSSSF; com o 0-2 o Ryomyong passaria a 47 gols pró, um a mais que a tabela)

### Identidade dos clubes

Regras em `coleta/prk-1/clubes_prk.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga da Coreia do Norte: cada grafia de cada fonte (RSSSF, Wikipédia, ogol, lista de
campeões) aponta para um clube.

Nome de exibição: o nome do clube na romanização mais usada pela RSSSF e pela Wikipédia em inglês, sem "Sports Club",
"Sports Group" ou "SC" e sem os sinais do McCune-Reischauer (April 25, Amnokgang, Kigwancha, Pyongyang City,
Rimyongsu, Ryomyong, Sobaeksu, Hwaebul, Sonbong, Wolmido, Kyonggongopsong, Jebi, Kalmaegi, Mangyongbong...). Nenhum
deles existe no banco nem nos outros pacotes (conferido em 23/12/2026; o "Locomotive" dos pacotes da China e do Gabão
não é usado: o Kigwancha fica com o nome coreano). "Pyongyang City" é o nome coreano do clube (평양시체육단, "clube
esportivo da cidade de Pyongyang"), que evita a confusão com a cidade.

As grafias variam muito: Amnokgang, Amrokgang, Amrokkang; Kigwancha, Kigwanch'a, Locomotive; Pyongyang, Pyongyang
City, Pyongyang Club, Pyongyang Municipal, Pyongyang SC, P'yŏngyang City; Kyonggongop, Kyonggongopsong,
Kyonggongopson, Ministry of Light Industry, Light Industry; April 25, 25 April, 4.25 (e "24 April", erro de
digitação da RSSSF de 2014); Man'gyŏngbong, Man'gyŏnbong; Jadongcha, Chadongch'a, Chandongcha. A chave tira os
acentos, os apóstrofos, a cidade entre parênteses e o "Sports Club"/"Sports Group"/"SC"/"S.G.".

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/prk-1/wikipedia/clubes/, consulta de 23/12/2026), pela lista
de datas de fundação da RSSSF (rsssf/nkorfound.html) e pelas tabelas das temporadas, casadas pelos números:
- troca de nome, o mesmo clube:
  - April 25 = Central Sports Training School Sports Club (o artigo: fundado em 1947 ou 1949 com esse nome, rebatizado
    em 1971 ou 1972; o time do Exército, do Ministério da Defesa). A RSSSF da fundação diz "Nampo", e os artigos de
    2011 e 2014 também; a lista de campeões e o artigo do clube dizem Pyongyang, onde ele joga: fica Pyongyang;
  - Pyongyang City = Pyongyang Club (o título de 1991; a RSSSF: "Pyongyang City Sports Group [includes Pyongyang
    Club]") = Pyongyang Municipal (2007) = Pyongyang SC (de 2017/18 em diante); o artigo "Pyongyang Sports Club" é o
    mesmo de "Pyongyang City Sports Club" (redirecionamento), fundado em 30/04/1956; em 1971 absorveu o Rodongja e o
    Morambong (RSSSF, nkorfound: "merged with Pyongyang City SG"), ficando com o nome e a história dele;
  - Kyonggongopsong = Kyonggongop = Ministry of Light Industry (o time do Ministério da Indústria Leve; o artigo: "Ministry
    of Light Industry Sports Club"; a RSSSF de 2017/18: "Kyonggongopson (Ministry of Lighty Industry Team)");
  - Kigwancha = Locomotive (o time da ferrovia, de Sinuiju; o artigo: "known as the Sinuiju Locomotive Sports Club");
  - Amnokgang = Amrokgang = Amrokkang (o time da polícia, Ministério da Segurança Social; o artigo diz Pyongyang; a
    RSSSF da fundação diz Sinuiju, de onde ele veio): fica Pyongyang;
  - Chadongcha = Jadongcha (1995) = Chandongcha, o campeão de 1989 (a lista da RSSSF: "Chandongcha (Ch'ŏngjin)"; o
    artigo da liga: "Ch'andongja", que jogou a Copa dos Campeões da Ásia de 1989/90). O artigo "Chadongcha Sports Club"
    (자동차체육단, "Also spelled Jadongcha") põe o clube em Chongjin, com o campo "Chandongja Park": mesmo nome em coreano
    (자동차, "automóvel") e mesma cidade. Confirmado em 24/12/2026: a RSSSF da Copa dos Campeões da Ásia de 1989/90
    (tablesa/ascup90.html, o grupo 6 em Shenyang) dá o time norte-coreano como "Chadongcha (Jandongcha, N.Kor.)", e o
    artigo da Wikipédia em inglês da mesma copa liga esse time ao artigo do Chadongcha Sports Club (data/cache/ident-prk-1/);
- clubes à parte, sem ligação com outros (os artigos dizem que cada um tem o seu ministério ou a sua organização):
  Sobaeksu e Ryomyong (do Exército, como o April 25, mas o artigo do April 25 e a RSSSF os tratam como clubes
  separados), Jebi (da Força Aérea), Rimyongsu (Sariwon, polícia), Hwaebul (Pochon, fundado em 2013, da Liga da
  Juventude), Sonbong (Rason, Guarda Vermelha Operária-Camponesa), Wolmido (Kimchaek, Ministério da Cultura),
  Kalmaegi, Mangyongbong, Myohyangsan, Ryongnamsan (da Universidade Kim Il Sung), Ponghwasan, Maebong, Wangjaesan,
  Taeryonggang, Hwangryongsan e a "Sports University" de 1995 (sem artigo; não é a North Hwanghae Provincial College
  of Physical Education, que a RSSSF lista à parte em 2002 e 2007).
- O "[aka Saio]" das tabelas da RSSSF de 2017/18 é o April 25 ("Sa io" é 4.25 em coreano); na tabela final a nota
  caiu na linha do Ryomyong, por engano.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era antiga da RSSSF (1947 a 1960: National Tournament, Kukki League, First Class League, torneios curtos de times de ministérios e do Exército, às vezes dois ou três no mesmo ano); 1984; 2020/21; as copas (Republic Championship, Hwaebul Cup, FA Cup) e os "Prizes" (Mangyongdae, Pochonbo Torch, Paektusan, Osandok), que a RSSSF às vezes conta como partes do campeonato; 2026/27, em andamento.
- **Edições sem jogos:** 34 (1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2008, 2009, 2010, 2011, 2015, 2016, 2017, 2021/22, 2022/23, 2023/24, 2024/25, 2025/26).
- **Edições sem jogos** (34): 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2008, 2009, 2010, 2011, 2015, 2016, 2017, 2021/22, 2022/23, 2023/24, 2024/25, 2025/26.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/prk-1.md`):

- PRK1-001 (media) B rebaixados — 2013: a Wikipédia en (2013 DPR Korea Football League, infobox: "relegated = Myohyangsan") é a mesma prova, de uma fonte só, que pôs o Kalmaegi rebaixado em 2018/19 (explicacoes.REBAIXADO); o critério ficou diferente nas duas t
- PRK1-002 (media) B rebaixados — 2009; 2014; 2015; 2021/22; 2022/23; 2023/24; 2024/25: rebaixados conhecidos: 2021/22 Jebi (RSSSF nkor2022: "NB: Jebi were apparently relegated and Ponghwasan promoted") e 2022/23 Ponghwasan (RSSSF nkor2023: "NB: Ponghwasan were apparently relegated and Jebi promoted"); pela

## 10. Arquivos e comandos

Código em `coleta/prk-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Pesquisa de escopo no ogol: a liga da Coreia do Norte ("campeonato-da-coreia-do-norte", id 3037). |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga da Coreia do Norte para data/coleta/prk-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/prk-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga da Coreia do Norte, pelo escopo aprovado pelo Guilherme em 23/12/2026 (opção A: |
| `clubes_prk.py` | Identidade dos clubes da liga da Coreia do Norte: cada grafia de cada fonte (RSSSF, Wikipédia, ogol, lista de |
| `explicacoes.py` | Correções e casos especiais da liga da Coreia do Norte, com a prova de cada um. |
| `fontes.py` | Jogos, tabelas e campeões de cada fonte da liga da Coreia do Norte, já com o nome de exibição do clube |
| `importar.py` | Monta o pacote do Campeonato Norte-Coreano (prk-1) em data/coleta/prk-1/pacote/. |
| `ler_rsssf.py` | Leitura das páginas da RSSSF da liga da Coreia do Norte (data/coleta/prk-1/rsssf/, pasta tablesn/ da RSSSF). |
| `parte2.py` | As temporadas em fases da liga da Coreia do Norte (chamado pelo importar.py; devolve o mesmo dicionário de |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/prk-1.md) a partir do pacote e de data/coleta/prk-1/conferencia_detalhe.json. |
| `wiki.py` | Tabelas, matriz de resultados e caixas de jogo dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/prk-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-prk-1/`.
- Pacote: `data/coleta/prk-1/pacote/`; relatório: `docs/coleta/prk-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/prk-1/baixar_ogol.py
python coleta/prk-1/baixar_rsssf.py
python coleta/prk-1/baixar_wikipedia.py
python coleta/prk-1/importar.py
python coleta/prk-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py prk-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

