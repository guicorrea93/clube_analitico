# Campeonato Norte-Coreano (1ª divisão) — coleta de dados

Gerado por `python coleta/prk-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/prk-1/pacote/`.

**Edições:** 41. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1985 a 2025/26). A base é a lista de
campeões da RSSSF (`nkorchamp.html`, de 1985 a 2023/24), com três edições que ela não tem: 2017 (a última Highest Class
Football League, de março a outubro de 2017), 2024/25 e 2025/26, pela Wikipédia e pelo ogol. A temporada é o ano civil
até 2017 e tem dois anos de 2017/18 em diante (dezembro a outubro). Títulos: April 25 22, Kigwancha 6, Pyongyang City 5, Amnokgang 3, Ryomyong 2, Chadongcha 1, Hwaebul 1.

Decisões do Guilherme (23/12/2026):
1. 2020/21 sem edição: a RSSSF diz "apparently not contested" e chama a 2021/22 de "fourth edition"; a Wikipédia e o
   ogol dão um título ao Ryomyong (a fonte da Wikipédia fala do Mangyongdae Prize de 2022). O Ryomyong fica com 2
   títulos, não 3.
2. 2017 entra: April 25 campeão, Hwaebul vice (Wikipédia e ogol).
3. 1984 fica de fora: só a Wikipédia, citando um livro de Pyongyang de 2014, dá o título ao April 25 (com o Amnokgang
   vice); a lista da RSSSF e a da própria Wikipédia dizem "1960-1984 unknown", e o ogol começa em 1985.
4. 2007: Pyongyang City campeão, como a lista da RSSSF, a Wikipédia e o ogol; a página nkor07 da RSSSF diz "Champions:
   Amnokgang Sports Group" numa fase final de maio.
5. 2014: Hwaebul campeão (a liga, não o Mangyongdae Prize); 2019/20 sem campeão (abandonada pela covid-19), com a
   tabela do abandono.

O que há em cada período: só o campeão em 1985 a 1994, 1997 a 2001, 2003 a 2006, 2008, 2009 e 2025/26; só o pódio
(às vezes com os números do campeão) em 2002, 2010, 2014, 2015, 2016, 2017 e de 2021/22 a 2024/25; só a tabela em
1995 (completa) e 1996 (os três primeiros); em fases em 2007 (o mata-mata), 2011 (o quadrangular final) e 2012 (grupos
e mata-mata, pela Wikipédia); com os jogos em 2013 (38 de 45), 2017/18 (completa), 2018/19 (os 152 jogados) e 2019/20
(abandonada depois de 6 rodadas).

**Fora do pacote:** a era antiga da RSSSF (1947 a 1960: National Tournament, Kukki League, First Class League,
torneios curtos de times de ministérios e do Exército, às vezes dois ou três no mesmo ano); 1984; 2020/21; as copas
(Republic Championship, Hwaebul Cup, FA Cup) e os "Prizes" (Mangyongdae, Pochonbo Torch, Paektusan, Osandok), que
a RSSSF às vezes conta como partes do campeonato; 2026/27, em andamento.

**Fontes:** RSSSF (`data/coleta/prk-1/rsssf/`, pasta `tablesn/`: a lista de campeões, 24 páginas de temporada e a lista
de datas de fundação `nkorfound.html`; nenhuma página tem autores de gol); Wikipédia em inglês (artigo da liga, com a
lista de campeões e os artilheiros; artigos das temporadas: tabelas em 1995, 2011, 2012, 2013, 2014 e de 2017/18 a
2019/20, a matriz de resultados de 2017/18, caixas de jogo em 2007, 2012, 2013 e nos anos recentes; os artigos dos
clubes, em `data/coleta/prk-1/wikipedia/clubes/`); ogol (competição "campeonato-da-coreia-do-norte", id 3037: só os
campeões, nenhuma edição tem jogos; `data/coleta/prk-1/ogol/` e `data/cache/ogol-prk-1/`).

**Clubes:** 26, todos da Coreia do Norte (país novo no banco: PRK). Nome na romanização da RSSSF e da Wikipédia,
sem "Sports Club" e sem os sinais do McCune-Reischauer. Identidade pela regra D-29 a (motivos no
`coleta/prk-1/clubes_prk.py`): April 25 = Central Sports Training School SC (o time do Exército); Pyongyang City =
Pyongyang Club (1991) = Pyongyang Municipal = Pyongyang SC; Kyonggongopsong = Kyonggongop = Ministry of Light Industry;
Kigwancha = Locomotive (Sinuiju); Amnokgang = Amrokgang = Amrokkang; Chadongcha = Jadongcha (1995) = Chandongcha, o
campeão de 1989 (mesmo nome em coreano, 자동차, e mesma cidade, Chongjin; confirmado pela RSSSF da Copa da Ásia de 1989/90). Sobaeksu, Ryomyong e Jebi
(também militares) ficam separados do April 25.

**Regras:** placar da RSSSF; jogos sem placar ("-", "bt", "probably won") ficam de fora, contados na observação da
edição. Data: só quando a página dá um dia; os dois dias do fim de semana ("[Dec 2,3]") e os intervalos ("[Sep 1-16]")
ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação (D-228); o dia com "?" ("[Mar 20?]") fica,
com "data incerta (a página: 20/03?)" (D-246; sem data se põe um clube com 2 jogos no mesmo dia). Em 2017/18 o mando dos jogos que a lista da RSSSF dá com o mesmo clube
em casa nos dois turnos e os 10 jogos que ela não tem saem da matriz de resultados da Wikipédia. Autores dos gols: as
caixas de jogo da Wikipédia (2012 e 2013), só quando estão todos (os incompletos ficam em `gols_texto`). Classificação:
a tabela da RSSSF, com o pódio da lista de campeões em cima; nas edições só com o pódio, o pódio sem números (menos o
campeão, quando a página os dá). Pontos por vitória tirados da tabela (3 em todas as que têm números). Artilheiros: o
artigo da liga na Wikipédia (de 2017/18 em diante; sem o número de gols em 2021/22 e 2024/25). Correções com prova em
`coleta/prk-1/explicacoes.py`.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
contra a matriz da Wikipédia (2017/18) e as caixas de jogo (2013); o campeão da lista contra o da Wikipédia e o do ogol.

**Edições sem jogos:** 34 (1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2008, 2009, 2010, 2011, 2015, 2016, 2017, 2021/22, 2022/23, 2023/24, 2024/25, 2025/26).

**Resumo:** 419 jogos, 18 gols com autor; sem cartões (nenhuma fonte acessível os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1985 |  | 0 | 0 | 0 | nenhuma | April 25 | — |
| 1986 |  | 0 | 0 | 0 | nenhuma | April 25 | — |
| 1987 |  | 0 | 0 | 0 | nenhuma | April 25 | — |
| 1988 |  | 0 | 0 | 0 | nenhuma | April 25 | — |
| 1989 |  | 0 | 0 | 0 | nenhuma | Chadongcha | — |
| 1990 |  | 0 | 0 | 0 | nenhuma | April 25 | — |
| 1991 |  | 0 | 0 | 0 | nenhuma | Pyongyang City | — |
| 1992 |  | 0 | 0 | 0 | nenhuma | April 25 | — |
| 1993 |  | 0 | 0 | 0 | nenhuma | April 25 | — |
| 1994 |  | 0 | 0 | 0 | nenhuma | April 25 | — |
| 1995 | 8 | 0 | 0 | 0 | nenhuma | April 25 | Rimyongsu |
| 1996 |  | 0 | 0 | 0 | nenhuma | Kigwancha | Rimyongsu |
| 1997 |  | 0 | 0 | 0 | nenhuma | Kigwancha | — |
| 1998 |  | 0 | 0 | 0 | nenhuma | Kigwancha | — |
| 1999 |  | 0 | 0 | 0 | nenhuma | Kigwancha | — |
| 2000 |  | 0 | 0 | 0 | nenhuma | Kigwancha | — |
| 2001 |  | 0 | 0 | 0 | nenhuma | Amnokgang | — |
| 2002 |  | 0 | 0 | 0 | nenhuma | April 25 | Rimyongsu |
| 2003 |  | 0 | 0 | 0 | nenhuma | April 25 | — |
| 2004 |  | 0 | 0 | 0 | nenhuma | Pyongyang City | — |
| 2005 |  | 0 | 0 | 0 | nenhuma | Pyongyang City | — |
| 2006 |  | 0 | 0 | 0 | nenhuma | Amnokgang | — |
| 2007 | 4 | 3 | 9 | 0 | RSSSF | Pyongyang City | Amnokgang |
| 2008 |  | 0 | 0 | 0 | nenhuma | Amnokgang | — |
| 2009 |  | 0 | 0 | 0 | nenhuma | Pyongyang City | — |
| 2010 |  | 0 | 0 | 0 | nenhuma | April 25 | Sobaeksu |
| 2011 | 4 | 0 | 0 | 0 | nenhuma | April 25 | Sobaeksu |
| 2012 | 17 | 33 | 96 | 14 | Wikipédia | April 25 | Sonbong |
| 2013 | 10 | 38 | 97 | 4 | RSSSF | April 25 | Mangyongbong |
| 2014 |  | 2 | 8 | 0 | RSSSF e KCNA | Hwaebul | April 25 |
| 2015 |  | 0 | 0 | 0 | nenhuma | April 25 | Hwaebul |
| 2016 |  | 0 | 0 | 0 | nenhuma | Kigwancha | April 25 |
| 2017 |  | 0 | 0 | 0 | nenhuma | April 25 | Hwaebul |
| 2017/18 | 13 | 156 | 381 | 0 | RSSSF e Wikipédia (matriz de resultados) | April 25 | Ryomyong |
| 2018/19 | 13 | 152 | 410 | 0 | RSSSF | April 25 | Ryomyong |
| 2019/20 | 12 | 35 | 85 | 0 | RSSSF | — | — |
| 2021/22 |  | 0 | 0 | 0 | nenhuma | April 25 | Ryomyong |
| 2022/23 |  | 0 | 0 | 0 | nenhuma | April 25 | Ryomyong |
| 2023/24 |  | 0 | 0 | 0 | nenhuma | Ryomyong | April 25 |
| 2024/25 |  | 0 | 0 | 0 | nenhuma | April 25 | Sobaeksu |
| 2025/26 |  | 0 | 0 | 0 | nenhuma | Ryomyong | — |

## Conferência e observações, edição a edição

### 1985

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1986

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1987

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1988

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1989

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1990

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1991

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1992

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1993

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1994

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1995

- Formato: pontos corridos, 8 clubes, 28 jogos cada (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF e a Wikipédia só têm a tabela final (8 clubes, 28 jogos cada, sem os jogos).
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1996

- Formato: 3 primeiros conhecidos, 22 jogos cada (só os jogos e os pontos).
- Jogos: nenhuma.
- a RSSSF só tem os três primeiros, com os jogos e os pontos ("Locomotive won the championship on goal difference (1 better than Rimyongsu's)").
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1997

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1998

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 1999

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2000

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2001

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2002

- Formato: turno único ("Autumn Soccer Round-Robin Competition"; só a ordem dos três primeiros).
- Jogos: nenhuma.
- "Autumn Soccer Round-Robin Competition 2002", do fim de julho a meados de setembro: a RSSSF só tem a ordem dos três primeiros; também jogaram o Pyongyang City, o Wolmido e a North Hwanghae Provincial College of Physical Education.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2003

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2004

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2005

- Formato: duas fases (só o campeão).
- Jogos: nenhuma.
- a RSSSF tem só a "second phase" ("Regional Football Games", de 2 de maio a 25 de junho), com o April 25, o Amnokgang e o Pyongyang City nos três primeiros; o título do ano é do Pyongyang City (lista da RSSSF, Wikipédia e ogol).
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2006

- Formato: três torneios ("Technical Innovation Contests"; só o campeão).
- Jogos: nenhuma.
- a RSSSF só tem o campeão e o 3º (Kigwancha); o Kyonggongopsong "reportedly finished 6th".
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2007

- Formato: grupos, semifinais, disputa do 3º lugar e final (só os jogos do mata-mata, menos uma semifinal sem placar).
- Jogos: RSSSF.
- decisão do Guilherme (23/12/2026): campeão o Pyongyang City, como a lista da RSSSF, a Wikipédia e o ogol (a final do "technical innovation contest of the A class teams", de fevereiro a março: Pyongyang 2-0 Amnokgang). A página da RSSSF de 2007 traz também uma fase final de 19 de maio, com 6 clubes, e diz "Champions: Amnokgang Sports Group".
- a semifinal Amnokgang x Kyonggongopsong ("Amrokgang bt Ministry of Light Industry") só tem o vencedor, o Amnokgang: fica de fora; dos grupos só se sabe "Group A 2. Pyongyang City" e "Group B 1. Amrokgang".
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2008

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2009

- Formato: formato não conhecido (só o campeão).
- Jogos: nenhuma.
- a página da RSSSF de 2009 só tem as copas; o Chadongcha e o Wolmido caíram (Wikipédia; as linhas deles ficam sem posição e sem números, regra comum (e)).
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2010

- Formato: seis torneios ao longo do ano ("rounds"; só o pódio).
- Jogos: nenhuma.
- a liga teve seis "rounds" (torneios) ao longo do ano; a lista da RSSSF dá o pódio do 4º (April 25, Sobaeksu, Amnokgang; junho e julho). Os 20 resultados conhecidos do 3º (maio, parte do Pochonbo Torch Prize) ficam de fora.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2011

- Formato: seis torneios ao longo do ano e quadrangular final dos 4 primeiros (só a tabela do quadrangular).
- Jogos: nenhuma.
- a liga teve seis "rounds" e um quadrangular final dos 4 primeiros em novembro (a tabela da RSSSF e da Wikipédia, sem os jogos). A "Final Ranking" da página da RSSSF e o artigo da liga na Wikipédia põem o Kigwancha em 2º; a lista de campeões da RSSSF segue o quadrangular (Sobaeksu 2º, Amnokgang 3º).
- tabela da Wikipédia: 4 iguais, 0 diferentes.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2012

- Formato: primeira fase em 2 grupos (8 e 9 clubes), semifinais, disputa do 3º lugar e final (só os resultados conhecidos da primeira fase).
- Jogos: Wikipédia.
- 12º Festival Esportivo do Povo, em outubro: dois grupos (8 e 9 clubes), semifinais, 3º lugar e final, pela Wikipédia (a página da RSSSF de 2012 só tem os outros torneios do ano: Mangyongdae Prize, Pochonbo Torch Prize e o Technical Innovation Contest de junho e julho, ganho pelo Rimyongsu). As tabelas dos grupos são as dos resultados conhecidos (13 e 15 jogos), sem as datas.
- as tabelas dos grupos da Wikipédia ("update 1 November 2012", fonte KCTV) são a soma dos resultados conhecidos, menos os gols pró do Maebong (12; os 8 jogos dão 17) e do Rimyongsu (13; os jogos dão 18): os gols contra de todos e os pró dos outros 15 clubes fecham com os jogos, então os dois números são erro de digitação da tabela. A classificação usa a soma dos jogos; tabelas_publicadas fica com o número da Wikipédia.
- tabelas dos grupos x jogos: 15 iguais, 2 diferentes.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.
- Diferenças: tabela, Maebong: Wikipédia 8 6-1-1 12-4, jogos (8, 6, 1, 1, 17, 4); tabela, Rimyongsu: Wikipédia 8 6-0-2 13-6, jogos (8, 6, 0, 2, 18, 6).

### 2013

- Formato: turno único, 10 clubes (jogos incompletos: 38 de 45; a tabela é a dos jogos conhecidos).
- Jogos: RSSSF.
- turno único de 10 clubes, de 2 a 27 de outubro, no Estádio Kim Il Sung: a RSSSF tem 38 dos 45 jogos ("38 of 45 results available"). Os 7 que faltam ficam de fora: Mangyongbong x Kigwancha, Wolmido x Kyonggongopsong e Mangyongbong x Rimyongsu sem resultado conhecido, e quatro com o vencedor provável ("Hwaebul probably won" contra o April 25, "April 25 probably won" contra o Pyongyang City; a Wikipédia também dá a vitória do Amnokgang sobre o Myohyangsan e do Hwaebul sobre o Kigwancha). A classificação é a tabela dos jogos conhecidos, com os três primeiros da "Top Final Table" em cima (o April 25 terminou com 9 jogos, 5 vitórias, 3 empates, 1 derrota e 18 pontos). A tabela da Wikipédia conta os vencedores prováveis e não serve para conferir. Os boletins da KCNA de outubro de 2013 (reproduzidos no blog Chollima Football Fans, calciocorea.altervista.org) dão 31 dos 38 jogos, com os mesmos placares e as mesmas datas da RSSSF (o Pyongyang City x Myohyangsan é 2-0, como na RSSSF), e o mesmo fim (April 25 com 5 vitórias, 3 empates e 1 derrota em 9 jogos; Mangyongbong 2º, Hwaebul 3º); não têm os dias 4, 10, 11 e 14, então não dão os 7 que faltam.
- o Pyongyang City x Myohyangsan da 9ª rodada é 2-0 na RSSSF e 2-1 na Wikipédia; fica o da RSSSF, que fecha a tabela dela (Myohyangsan com 5 gols pró nos 8 jogos conhecidos).
- caixas de jogo da Wikipédia: 37 iguais, 1 diferentes.
- tabela da RSSSF: 10 iguais, 0 diferentes.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.
- Diferenças: Pyongyang City 2-0 Myohyangsan (Wikipédia 2-1).

### 2014

- Formato: turno único, 12 clubes (só os três primeiros; os números só do campeão).
- Jogos: RSSSF e KCNA.
- a RSSSF só tem os três primeiros (o Hwaebul com 11 jogos, 7 vitórias, 3 empates, 1 derrota e 24 pontos, sem os gols) e 16 resultados soltos ("Championship"), sem as datas; 4 deles são os mesmos (com o mesmo placar) dos do Pochonbo Torch Prize da mesma página, e não há como saber quais são da liga: ficam de fora (a tabela da Wikipédia é a soma desses 16). Decisão do Guilherme (23/12/2026): o campeão é o Hwaebul, da liga (o ogol põe na edição "2013/14" o mesmo campeão). Dois desses resultados são da liga pelo boletim da KCNA de 17/10/2014 ("Premier league football matches for the DPRK Championships, started on September 20 ... The match between Sonbong Team and April 25 Team ended 2:1 on September 26 and the match between Kigwancha Team and Amnokgang Team 3:2 on September 30"; blog Chollima Football Fans) e entram; a KCNA de 03/11/2014 confirma o Hwaebul campeão com 7 vitórias, 3 empates e 1 derrota e o April 25 2º.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2015

- Formato: turno único, 12 clubes (só o campeão e o vice).
- Jogos: nenhuma.
- turno único de 12 clubes, de 20 de setembro ao fim de outubro (Wikipédia); só o campeão e o vice são conhecidos. Os números do campeão (11 jogos, 10 vitórias e 1 empate, sem os gols) são do boletim da KCNA do fim da liga, reproduzido no blog Chollima Football Fans ("Concluso il Campionato", 30/10/2015: "I tornei sono stati vinti ... del 25 Aprile (10 vittorie e 1 pareggio per i maschi ...). Secondi ... l'Hwaebul").
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2016

- Formato: mata-mata com 8 clubes nas quartas de final (só o pódio).
- Jogos: nenhuma.
- a liga foi decidida em mata-mata (quartas, semifinais e final); a Wikipédia tem só dois resultados das quartas (25/10/2016: Kigwancha 2-1 Hwaebul e Amnokgang 3-1 Sobaeksu) e diz que o Kigwancha ganhou do April 25 na final, sem o placar: os jogos ficam de fora.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2017

- Formato: Highest Class Football League (só o campeão e o vice).
- Jogos: nenhuma.
- a última Highest Class Football League (março a outubro de 2017), antes da Premier League de 2017/18 (dezembro de 2017 a outubro de 2018): decisão do Guilherme (23/12/2026), a edição entra com o April 25 campeão e o Hwaebul vice, pela Wikipédia e pelo ogol (a lista da RSSSF não a tem).
- campeão: Wikipédia (artigo da temporada e da liga, fonte The Pyongyang Times/Naenara) e ogol (edição "2017"); a lista da RSSSF não tem a edição.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF e Wikipédia (matriz de resultados).
- primeira DPRK Premier League, em ida e volta, de dezembro de 2017 a outubro de 2018. Jogos: os da RSSSF (as datas da página são os dois dias do fim de semana, "[Dec 2,3]", ou um intervalo, "[Sep 1-16]": o jogo fica sem a data, com "data entre ..." na observação);o mando dos jogos que a lista da RSSSF dá com o mesmo clube em casa nos dois turnos, e os jogos que ela não tem, pela matriz de resultados da Wikipédia (completa, sem as datas).
- Ryomyong 3-0 Wolmido: a RSSSF põe o jogo na "Round 25 [Jul 15 - apparently reported erroneously]"; o Ryomyong x Wolmido em casa é o 2-0 de setembro/outubro (a matriz de resultados da Wikipédia também dá 2-0; o Wolmido x Ryomyong foi o 1-2 da 12ª rodada): fica de fora.
- 15 jogo(s) com o mando pela matriz de resultados da Wikipédia; 10 jogo(s) que a RSSSF não tem, pela matriz (sem a data).
- 9 jogo(s) da página sem placar ("-": adiados, não jogados ou jogados depois com a data nova) não entram.
- o artilheiro da Wikipédia (An Il-bom, April 25, 19 gols) fica de fora: fonte única (D-75).
- a tabela final da RSSSF não fecha (ela mesma avisa "total goal difference -1" e põe "[31-18?]" no Kigwancha); com os jogos que ficam, o Kigwancha tem 1 gol contra a menos (17), o Wolmido 1 gol pró a menos (24) e o Sobaeksu 1 gol contra a menos (27). Os três vêm da tabela, não dos jogos: a matriz de resultados da Wikipédia, completa, dá os mesmos números do Kigwancha e do Wolmido; o Sobaeksu x Ryomyong da 8ª rodada é 0-1 na RSSSF e 0-2 na matriz (fica o da RSSSF; com o 0-2 o Ryomyong passaria a 47 gols pró, um a mais que a tabela).
- matriz da Wikipédia: 145 iguais, 1 diferentes.
- tabela da RSSSF: 10 iguais, 3 diferentes.
- tabela da Wikipédia: 13 iguais, 0 diferentes.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.
- Diferenças: Sobaeksu 0-1 Ryomyong (Wikipédia 0-2); tabela, Kigwancha: RSSSF {'jogos': 24, 'vitorias': 13, 'empates': 7, 'derrotas': 4, 'gols_pro': 30, 'gols_contra': 18}, jogos {'jogos': 24, 'vitorias': 13, 'empates': 7, 'derrotas': 4, 'gols_pro': 30, 'gols_contra': 17}; tabela, Sobaeksu: RSSSF {'jogos': 24, 'vitorias': 7, 'empates': 4, 'derrotas': 13, 'gols_pro': 24, 'gols_contra': 28}, jogos {'jogos': 24, 'vitorias': 7, 'empates': 4, 'derrotas': 13, 'gols_pro': 24, 'gols_contra': 27}; tabela, Wolmido: RSSSF {'jogos': 24, 'vitorias': 6, 'empates': 2, 'derrotas': 16, 'gols_pro': 25, 'gols_contra': 46}, jogos {'jogos': 24, 'vitorias': 6, 'empates': 2, 'derrotas': 16, 'gols_pro': 24, 'gols_contra': 46}.

### 2018/19

- Formato: pontos corridos em ida e volta, 13 clubes (152 dos 156 jogos: os outros não foram jogados).
- Jogos: RSSSF.
- 152 dos 156 jogos ("remaining matches apparently not played due to irrelevance"); a RSSSF diz que o Kigwancha "reportedly finished runners-up although published results suggest they cannot have finished higher than fourth": fica a ordem da tabela (Ryomyong vice, como a lista de campeões).
- 4 jogo(s) da página sem placar ("-": adiados, não jogados ou jogados depois com a data nova) não entram.
- o artilheiro da Wikipédia (Rim Chol-min, April 25, 21 gols) fica de fora: fonte única (D-75).
- tabela da RSSSF: 13 iguais, 0 diferentes.
- tabela da Wikipédia: 13 iguais, 0 diferentes.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2019/20

- Formato: pontos corridos, 12 clubes (abandonada).
- Jogos: RSSSF.
- a liga parou depois de 6 rodadas ("break until March 2020, but league was not resumed due to Covid-19 pandemic"); o Amnokgang x Sonbong da 5ª rodada não foi jogado ("[not played]"; a Wikipédia o conta como empate).
- 1 jogo(s) da página sem placar ("-": adiados, não jogados ou jogados depois com a data nova) não entram.
- sem campeão: abandonada pela covid-19 (RSSSF: "abandoned"); a classificação é a tabela no momento do abandono.
- tabela da RSSSF: 12 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 2 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Sonbong: 5 3-1-1 8-6 x 6 3-2-1 8-6; tabela RSSSF x Wikipédia, Amnokgang: 5 3-1-1 6-5 x 6 3-2-1 6-5.

### 2021/22

- Formato: pontos corridos em ida e volta, 12 clubes (só os três primeiros; os números só do campeão).
- Jogos: nenhuma.
- a RSSSF só tem os três primeiros (o April 25 com 22 jogos, 18 vitórias, 1 empate, 3 derrotas, 61 gols pró e 55 pontos) e os outros participantes.
- pódio pela página da temporada (nkor2022): a lista de campeões da RSSSF dá Ryomyong 2º e Amnokgang 3º.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.
- Artilheiro: Choe Ju-song (Amnokgang).

### 2022/23

- Formato: três fases, 12 clubes (só os três primeiros).
- Jogos: nenhuma.
- a RSSSF só tem os três primeiros e dois jogos da 1ª rodada (ficam de fora); a liga passou a ter três fases ("stages"), sem o detalhe conhecido.
- pódio pela página da temporada (nkor2023): a lista de campeões da RSSSF dá Ryomyong 2º e Kigwancha 3º.
- o artilheiro da Wikipédia (Pak Kwang-chon, Ryomyong, 22 gols) fica de fora: fonte única (D-75).
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2023/24

- Formato: três fases, 12 clubes (só os quatro primeiros).
- Jogos: nenhuma.
- a RSSSF só tem os quatro primeiros e três jogos da 1ª rodada (ficam de fora).
- o artilheiro fica de fora: a Wikipédia dá o Pak Kwang-chon com "+ 9" e a RSSSF o Kwon Hyok Jun (Amnokgang) e o Pak Kwang Chon (Ryomyong) com 5 gols cada, sem dizer de qual fase (D-75).
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2024/25

- Formato: três fases (só os três primeiros).
- Jogos: nenhuma.
- só os três primeiros (Wikipédia); a RSSSF tem 2 jogos e a tabela de abril, sem o campeão.
- o artilheiro da Wikipédia (Pak Kwang-chon, Ryomyong, sem o número; fonte KCNA que não se abre) fica de fora: fonte única (D-75).
- campeão: Wikipédia (artigo da temporada: "The April 25 team won the men's premier football league, followed by the Sobaeksu team and the Ryomyong team", fonte KCNA de novembro de 2025) e ogol (edição "2025"); a lista da RSSSF deixa a temporada em branco.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.

### 2025/26

- Formato: três fases (só o campeão).
- Jogos: nenhuma.
- só o campeão (Wikipédia e ogol); os 9 resultados soltos da Wikipédia ficam de fora.
- campeão: Wikipédia (artigo da temporada e da liga, fonte The Pyongyang Times de 22/11/2026) e ogol (edição "2026"); a RSSSF não tem a temporada.
- campeão (Wikipédia, ogol): 2 iguais, 0 diferentes.
