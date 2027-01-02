# Campeonato Palestino (1ª divisão, liga da Cisjordânia) — coleta de dados

Gerado por `python coleta/ple-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/ple-1/pacote/`.

**Edições:** 26. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga da Cisjordânia, a West Bank
Premier League, que dá a vaga na AFC; de 1976/77 a 2023/24, as 26 temporadas da lista de campeões da RSSSF,
`paleschamp.html`, seção "West Bank League", de Hans Schöggl e Karel Stokkermans, atualizada em 12/10/2024). Campeão:
a lista; vice: o 2º da tabela. Títulos: Shabab Al-Khalil 6, Hilal Al-Quds 4, Taraji Wadi Al-Nes 3, Markaz Tulkarm 2, Markaz Shabab Al-Am'ari 2, Jabal Al-Mukaber 2, Shabab Al-Dhahiriya 2, Silwan 1, Markaz Balata 1.

- **De 1976/77 a 1997 e em 2006/07 (10 edições):** só o que a página da temporada tem, sem número inventado: os 5
  primeiros com os pontos (1976/77), os 2 primeiros (1979), a ordem dos 12 (1981/82), os 3 primeiros (1984, 1985/86 e
  1986/87) ou só o campeão (1980, 1997 e 2006/07). Não houve liga de 1987/88 a 1996, de 1998 a 2004/05 nem em 2007/08.
- **2005/06:** as 7 rodadas que a RSSSF tem (22 clubes em turno único, em campo neutro) e a tabela parcial delas.
- **2008/09, 2009/10 e de 2012/13 a 2022/23:** todos os jogos e a tabela final; em 2008/09, 22 clubes em turno único e o
  desempate pelo 10º lugar (a vaga na nova 1ª divisão) em fase própria.
- **2010/11 e 2011/12:** só a tabela final (nenhuma fonte tem os jogos).
- **2023/24:** as 4 rodadas e a tabela na hora do abandono (a guerra de outubro de 2023).
- **Sem campeão** (decisões do Guilherme): 1986/87 (parou no começo da Intifada; os 3 primeiros da parada), 2005/06
  ("not known (possibly abandoned)"; o ogol e a Wikipédia dão o Markaz Tulkarm, sem fonte: fica na observação) e
  2023/24 (abandonada; o ogol põe um campeão que não houve).
- **Rótulos:** os da RSSSF (decisão do Guilherme): "1984" e "1985/86" (o ogol dá "1983/84" e "1984/85"), "2005/06" e
  "2006/07" (a lista de campeões escreve "2006" e "2007").
- **Divergências da Wikipédia** (o artigo "West Bank Premier League"): a lista dela não tem 1979 nem 1980, conta 1985 e
  1986 como dois títulos do Shabab Al-Khalil e acrescenta 1999 (Shabab Al-Khalil), 2000 (Wadi Al-Nes) e 2006 (Markaz
  Tulkarem), sem fonte. Vale a RSSSF em tudo (decisão do Guilherme): 1979 e 1980 entram, o segundo título de 1986 não
  entra (a RSSSF dá 1986/87 abandonada, com o Markaz Tulkarm na frente) e 1999 e 2000 não entram. A seção sem fonte do
  artigo dá ainda números para 1981/82 (24 clubes, 81 pontos do campeão), 1984, 1985/86 e 1997, que vão só na
  observação de cada edição.

**Fora do pacote:** a liga de Gaza (Gaza Strip League; pode virar competição à parte, com 19 edições e os jogos de 2012/13
a 2022/23 na RSSSF); o "Palestine Championship" nacional de 1996 a 2002; o campeonato do Mandato (APSF/PSF: 1938 e de
1944/45 a 1946/47); as copas (West Bank Cup, Yassir Arafat Cup, Super Cup, Palestine Cup, FA Cup); a 2ª divisão e as de
baixo; o "West Bank Club Championship" de 2007 (mata-mata); a temporada 2026/27, que recomeçou em setembro de 2026 depois
de três anos parada (2024/25 e 2025/26 não foram disputadas).

**Fontes:** RSSSF (`data/coleta/ple-1/rsssf/`, pasta `tablesp/`: a lista de campeões, a lista das datas de fundação
`palesfound.html` e as páginas que a lista liga, com a temporada pelo título: `pales2019.html` é a 2018/19, `pales06.html`
a 2005/06; a liga é o trecho da página entre o título dela e o da seção seguinte, `ler_rsssf.trecho`); ogol (competição
"liga-da-palestina", id 2999: a liga da Cisjordânia; jogos em 2014/15 e de 2017/18 a 2023/24, só para conferir;
`data/coleta/ple-1/ogol/` e `data/cache/ogol-ple-1/`); Wikipédia em inglês (o artigo da liga, os artigos das temporadas,
com a tabela de 2008/09 a 2021/22 e de 2023/24, sem matriz de resultados; os artigos dos clubes, em
`data/coleta/ple-1/wikipedia/clubes/`). Nenhuma fonte tem os autores dos gols nem os cartões.

**Clubes:** 34, todos com o país PLE (os de Jerusalém Oriental também). Nome do artigo da Wikipédia em inglês, com o
nome da cidade na grafia da RSSSF ("Al-Khalil", "Tulkarm"); sem artigo, o nome da RSSSF. Identidade pela regra D-29 a
(motivos no `coleta/ple-1/clubes_ple.py`):
- Shabab Al-Dhahiriya = Al-Thahriyeh (RSSSF, 2 títulos) = Shabab Al Thahrea (ogol) = Shabab Azthahiryya (1986/87);
- Taraji Wadi Al-Nes = Wadi Al-Neiss (RSSSF, ogol, 3 títulos) = Wadi Al-Nes;
- Markaz Shabab Al-Am'ari = Shabab Al-Am'ari (RSSSF, 2 títulos) = "Shabab al-Amaari" (1997);
- Markaz Balata = Markaz ash-Shabab al Ijtima'i [Balata] (1981/82) = "Shabab Balata";
- Markaz Tulkarm (o centro da juventude, 2 títulos) e Thaqafi Tulkarm (o clube cultural) são clubes diferentes;
  Shabab Al-Khalil (6 títulos) e Ahli Al-Khalil também; Hilal Al-Quds, Jabal Al-Mukaber e Silwan, os três de Jerusalém
  Oriental, também;
- Mosaset Al-Bireh = Al-Bireh (RSSSF, ogol) = Al-Bireh Institute e Shabab Al-Bireh (Wikipédia) = Mu'assassat al-Bireh
  (1981/82) = "Al-Bireh Group" (1976/77: o "Primeiro Grupo de Al-Bireh", de 1964, que a fusão de 1976 continua;
  decisão do Guilherme de 24/12/2026);
- Islami Bethlehem = Islamic Club of Bethlehem = "Al-Islam" (2005/06; a confirmar); Hittin Nablus = Majmoo'at Hittin
  (1984); Duwwara = Shabab Dura (Wikipédia); Al-Quwaat Al-Falistinia = Palestinian Forces;
- Silwan: o campeão de 1976/77 e o Silwan de hoje são o mesmo clube pela lista de campeões, embora a lista de fundação dê
  1992 (a confirmar); o "Shabab Azzaririya" de 1981/82 fica à parte (pode ser o Shabab Al-Dhahiriya; a confirmar).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado, também sobre o placar de campo do ogol (o ogol erra o
campeão de 2018/19 por isso); jogos anulados e abandonados sem o resultado mantido ficam fora, e o jogo de novo entra;
o resto de um jogo abandonado, jogado em outro dia, entra com o placar final, num jogo só, com a data do início e
"suspenso em ... e completado em ..." (D-259; 2018/19 e 2019/20); o dia com "?" fica, com "data incerta (a página:
30/10?)" (D-246; 2009/10). Jogos: a RSSSF; o ogol confere. Correções
com prova em `coleta/ple-1/explicacoes.py` (`CONSERTA_TEXTO`: as notas dos jogos dados que continuam na linha de baixo;
`OGOL_DIVERGE`: os placares em que o ogol diverge e fica a RSSSF; `TABELA_RSSSF`: as diferenças das tabelas da
Wikipédia). Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições antigas, os clubes que a página
dá, sem números (só os pontos de 1976/77). Pontos por vitória: 3 em todas as temporadas com tabela.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecham todas, inclusive as parciais de 2005/06 e
2023/24); a tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol.

**Edições sem jogos:** 9 (1976/77, 1979, 1980, 1981/82, 1984, 1985/86, 1986/87, 1997, 2006/07).

**Resumo:** 2097 jogos, 0 gols com autor (nenhuma fonte tem os autores); sem cartões.

| Temporada | Clubes | Jogos | Gols | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|
| 1976/77 |  | 0 | 0 | nenhuma | Silwan | Al-Arabi Beit Safafa |
| 1979 |  | 0 | 0 | nenhuma | Shabab Al-Khalil | Silwan |
| 1980 |  | 0 | 0 | nenhuma | Markaz Tulkarm | — |
| 1981/82 | 12 | 0 | 0 | nenhuma | Shabab Al-Khalil | YMCA Jerusalem |
| 1984 |  | 0 | 0 | nenhuma | Markaz Tulkarm | Hittin Nablus |
| 1985/86 |  | 0 | 0 | nenhuma | Shabab Al-Khalil | Thaqafi Tulkarm |
| 1986/87 |  | 0 | 0 | nenhuma | — | — |
| 1997 |  | 0 | 0 | nenhuma | Markaz Shabab Al-Am'ari | — |
| 2005/06 | 22 | 68 | 193 | RSSSF | — | — |
| 2006/07 |  | 0 | 0 | nenhuma | Taraji Wadi Al-Nes | — |
| 2008/09 | 22 | 232 | 712 | RSSSF | Taraji Wadi Al-Nes | Markaz Shabab Al-Am'ari |
| 2009/10 | 12 | 132 | 395 | RSSSF | Jabal Al-Mukaber | Hilal Al-Quds |
| 2010/11 | 12 | 105 | 272 | Soccerway | Markaz Shabab Al-Am'ari | Hilal Al-Quds |
| 2011/12 | 10 | 90 | 260 | Soccerway | Hilal Al-Quds | Shabab Al-Khalil |
| 2012/13 | 12 | 132 | 380 | RSSSF | Shabab Al-Dhahiriya | Hilal Al-Quds |
| 2013/14 | 12 | 132 | 345 | RSSSF | Taraji Wadi Al-Nes | Shabab Al-Dhahiriya |
| 2014/15 | 12 | 132 | 359 | RSSSF | Shabab Al-Dhahiriya | Markaz Balata |
| 2015/16 | 12 | 132 | 339 | RSSSF | Shabab Al-Khalil | Shabab Al-Khadr |
| 2016/17 | 12 | 132 | 324 | RSSSF | Hilal Al-Quds | Thaqafi Tulkarm |
| 2017/18 | 12 | 132 | 378 | RSSSF | Hilal Al-Quds | Ahli Al-Khalil |
| 2018/19 | 12 | 132 | 345 | RSSSF | Hilal Al-Quds | Shabab Al-Khalil |
| 2019/20 | 12 | 132 | 369 | RSSSF | Markaz Balata | Markaz Shabab Al-Am'ari |
| 2020/21 | 12 | 132 | 366 | RSSSF | Shabab Al-Khalil | Markaz Balata |
| 2021/22 | 12 | 132 | 397 | RSSSF | Shabab Al-Khalil | Jabal Al-Mukaber |
| 2022/23 | 12 | 132 | 377 | RSSSF | Jabal Al-Mukaber | Hilal Al-Quds |
| 2023/24 | 12 | 18 | 62 | RSSSF | — | — |

## Conferência e observações, edição a edição

### 1976/77

- Formato: só os 5 primeiros com os pontos (a RSSSF não tem a tabela inteira).
- Jogos: nenhuma.
- a primeira temporada da liga da Cisjordânia ("First Division (West Bank)"); a RSSSF só tem os 5 primeiros com os pontos ("Reported Final Standings"; "NB: points system unclear"; fonte: [Kha 13] e a Wikipédia); a Wikipédia dá a mesma tabela.

### 1979

- Formato: só os 2 primeiros (a RSSSF não tem a tabela inteira).
- Jogos: nenhuma.
- a RSSSF só tem os dois primeiros ("Top Standings"; fonte: [Kha 13]); a lista de campeões da Wikipédia não tem 1979 (vale a RSSSF; decisão do Guilherme).

### 1980

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- a RSSSF só tem o campeão ("Champions: Markaz-Tulkarm"; fonte: [Kha 13]); clubes do norte (Nablus, Tulkarm, Qalqilya, Jenin) entraram na liga; a lista de campeões da Wikipédia não tem 1980 (vale a RSSSF).

### 1981/82

- Formato: pontos corridos, 12 clubes (só a ordem final, sem os números).
- Jogos: nenhuma.
- a RSSSF tem a ordem dos 12 clubes, sem os números ("Final Standings"; fonte: [Kha 13]); a Wikipédia (seção sem fonte) dá uma liga de 24 clubes, com o Shabab Al-Khalil campeão com 81 pontos e o YMCA em 2º.

### 1984

- Formato: só os 3 primeiros (a RSSSF não tem a tabela inteira).
- Jogos: nenhuma.
- 12 clubes; a RSSSF só tem os 3 primeiros ("Top Standings"; fonte: [Kha 13]); a Wikipédia (seção sem fonte) dá o Markaz Tulkarm com 60 pontos, um à frente do Hittin ("Hateen"); o ogol chama a temporada de 1983/84 (vale o rótulo da RSSSF; decisão do Guilherme).

### 1985/86

- Formato: só os 3 primeiros (a RSSSF não tem a tabela inteira).
- Jogos: nenhuma.
- 12 clubes; a RSSSF só tem os 3 primeiros ("Top Standings"; fonte: [Kha 13]); a Wikipédia (seção sem fonte) dá o Shabab Al-Khalil com 60 pontos, seis à frente do Thaqafi Tulkarm, e conta dois títulos dele, em 1985 e 1986 (a RSSSF só tem este; vale a RSSSF); o ogol chama a temporada de 1984/85.

### 1986/87

- Formato: só os 3 primeiros (a RSSSF não tem a tabela inteira).
- Jogos: nenhuma.
- a RSSSF só tem os 3 primeiros no momento da parada (fonte: [Kha 13]); o ogol não tem a temporada.
- sem campeão: a temporada parou no começo da Intifada; a RSSSF dá "abandoned" e os três primeiros no momento da parada ("Top Standings (at breakout of Intifada)"), com o Markaz Tulkarm na frente; a Wikipédia conta um título de 1986 do Shabab Al-Khalil, que a RSSSF não tem (vale a RSSSF).

### 1997

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- a RSSSF só tem o campeão ("Champions (West Bank): Shabab al-Amaari"; fonte: AFC Magazine); a Wikipédia (seção sem fonte) dá 16 clubes, o Markaz Shabab Al-Am'ari com 64 pontos e o Thaqafi Tulkarm vice com 53; o ogol chama a temporada de 1996/97.

### 2005/06

- Formato: pontos corridos, 22 clubes, turno único (só as 7 primeiras rodadas; o fim não se sabe).
- Jogos: RSSSF.
- 22 clubes em turno único, em campo neutro (RSSSF: "22 participants playing single round robin with matches on neutral grounds; 8 clubs to be relegated, 2 promoted"); a RSSSF só tem as 7 primeiras rodadas (de setembro de 2005 a março de 2006) e a tabela delas; o resto não se sabe. Jogos sem placar na página: Markaz Balata x Shabab Al-Khadr, Al-Arabi Beit Safafa x Markaz Tulkarm, Hilal Ariha x Mosaset Al-Bireh e Ahli Al-Khalil x Thaqafi Tulkarm (" - "), e Sur Baher x Markaz Askar, abandonado em 0-1 (fora da tabela).
- sem campeão: a RSSSF dá "not known (possibly abandoned)": a página tem 7 rodadas, com jogos de setembro de 2005 a março de 2006, e a tabela parcial, com o Thaqafi Tulkarm em 1º; o ogol e a Wikipédia dão o Markaz Tulkarm como campeão, sem fonte (decisão do Guilherme: sem campeão, como a RSSSF); a classificação é a tabela no momento da parada.

### 2006/07

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- a RSSSF só tem o campeão, na lista de campeões (a página da temporada só tem as copas e o "West Bank Club Championship", em mata-mata, que é outro torneio).

### 2008/09

- Formato: pontos corridos, 22 clubes, turno único, com desempate pelo 10º lugar.
- Jogos: RSSSF.
- 22 clubes em turno único: os 10 primeiros foram para a nova 1ª divisão ("Division A") de 2009/10, do 11º ao 20º para a 2ª ("Division B") e os 2 últimos para a 3ª. O Shabab Al-Khalil e o Markaz Askar empataram em 10º com 32 pontos e jogaram um desempate (2-1), que fica em fase própria.
- a tabela do artigo da Wikipédia dá 35 gols contra ao Ahli Al-Khalil (a RSSSF, 32): os jogos da RSSSF fecham com 32; as rodadas 1 e 2 (de 21 a 31 de agosto, 22 jogos) são de 2008 (a página não dá o ano; até 30/12/2026 iam para 2009, porque o desempate do 10º lugar, de janeiro, vem antes das rodadas na página, e caíam em cima das rodadas de agosto de 2009 da temporada seguinte).
- a tabela do artigo da Wikipédia difere da da RSSSF em 1 clube(s); a da RSSSF fecha com os jogos e fica.
- correção na página da RSSSF: 17ª rodada, Silwan x Shabab Al-Am'ari: a nota do jogo abandonado continua na coluna da direita da linha de baixo, a da data de 14/12: a nota volta para o jogo dela.
- Wikipédia (tabela): 21 iguais, 1 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Ahli Al-Khalil: 21 7-7-7 27-32 x 21 7-7-7 27-35.

### 2009/10

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- 12 clubes (a "Division A", os 10 primeiros de 2008/09 e os 2 que subiram); na lista da RSSSF o Jabal Al-Mukaber x Hilal Al-Quds tem o mesmo mandante nos dois turnos (2-1 na 6ª rodada e 1-1 na 17ª); não há outra fonte com o mando (o ogol não tem os jogos e o artigo da Wikipédia não tem a matriz): fica o da lista.
- a tabela do artigo da Wikipédia dá ao Thaqafi Tulkarm 11 vitórias, 2 empates e 6 derrotas (19 jogos, e não 22): erro do artigo; a RSSSF fecha com os jogos.
- a tabela do artigo da Wikipédia difere da da RSSSF em 1 clube(s); a da RSSSF fecha com os jogos e fica.
- Wikipédia (tabela): 11 iguais, 1 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Thaqafi Tulkarm: 22 11-2-9 39-31 x 19 11-2-6 39-31.

### 2010/11

- Formato: pontos corridos, 12 clubes, dois turnos (jogos incompletos).
- Jogos: Soccerway.
- a primeira temporada da liga profissional; a RSSSF só tem a tabela final (o ogol e a Wikipédia não têm os jogos); os jogos são os 105 do Soccerway (a página mostra só os últimos, da 5ª rodada em diante; faltam 27 das rodadas 1 a 5); sem acesso da 2ª divisão: a 1ª caiu para 10 clubes.
- jogos pelo Soccerway (105, com a data; a RSSSF, o ogol e a Wikipédia não têm os jogos), conferidos com a tabela da RSSSF.
- 105 dos 132 jogos da tabela (o Soccerway só mostra estes).
- Wikipédia (tabela): 12 iguais, 0 diferentes.

### 2011/12

- Formato: pontos corridos, 10 clubes, dois turnos.
- Jogos: Soccerway.
- 10 clubes; a RSSSF só tem a tabela final (o ogol e a Wikipédia não têm os jogos); os 90 jogos do Soccerway, com a data, fecham a tabela da RSSSF clube a clube.
- a tabela do artigo da Wikipédia troca um resultado entre o Jabal Al-Mukaber e o Thaqafi Tulkarm (Jabal Al-Mukaber 5-4-9 e 17-30, Thaqafi Tulkarm 4-3-11 e 20-37; a RSSSF, 6-4-8 e 18-29, 3-3-12 e 19-38): fica a da RSSSF, que os 90 jogos do Soccerway fecham clube a clube (o Soccerway confirma a tabela da RSSSF).
- jogos pelo Soccerway (90, com a data; a RSSSF, o ogol e a Wikipédia não têm os jogos), conferidos com a tabela da RSSSF.
- a tabela do artigo da Wikipédia difere da da RSSSF em 2 clube(s); a da RSSSF fecha com os jogos e fica.
- Wikipédia (tabela): 8 iguais, 2 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Jabal Al-Mukaber: 18 6-4-8 18-29 x 18 5-4-9 17-30; tabela RSSSF x Wikipédia, Thaqafi Tulkarm: 18 3-3-12 19-38 x 18 4-3-11 20-37.

### 2012/13

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- correção na página da RSSSF: Al-Thahriyeh x Ahli Al-Khalil: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela.
- Wikipédia (tabela): 12 iguais, 0 diferentes.

### 2013/14

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- Wikipédia (tabela): 12 iguais, 0 diferentes.

### 2014/15

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- jogos pela RSSSF; o ogol confere os placares.
- ogol: 132 iguais, 0 diferentes.
- Wikipédia (tabela): 12 iguais, 0 diferentes.

### 2015/16

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- a tabela do artigo da Wikipédia é de antes do fim (126 jogos, contra 132 da RSSSF): não confere.
- correção na página da RSSSF: Shabab Al-Khalil x Silwan: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela.

### 2016/17

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- correção na página da RSSSF: Shabab Yatta x Al-Thahriyeh: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela.
- Wikipédia (tabela): 12 iguais, 0 diferentes.

### 2017/18

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- a tabela do artigo da Wikipédia dá ao Ahli Al-Khalil 12-9-1 e 51-20 e ao Mosaset Al-Bireh 9-5-8 e 28-29 (a RSSSF, 11-10-1 e 48-19, 9-6-7 e 27-26): é o Ahli Al-Khalil 2-2 Mosaset Al-Bireh da 11ª rodada dado como 5-3; o ogol dá 2-2, como a RSSSF, e os jogos da RSSSF fecham com a tabela dela.
- jogos pela RSSSF; o ogol confere os placares.
- a tabela do artigo da Wikipédia difere da da RSSSF em 2 clube(s); a da RSSSF fecha com os jogos e fica.
- ogol: 132 iguais, 0 diferentes.
- Wikipédia (tabela): 10 iguais, 2 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Ahli Al-Khalil: 22 11-10-1 48-19 x 22 12-9-1 51-20; tabela RSSSF x Wikipédia, Mosaset Al-Bireh: 22 9-6-7 27-26 x 22 9-5-8 28-29.

### 2018/19

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- o Markaz Balata x Thaqafi Tulkarm (2-1 em campo, abandonado aos 80 minutos quando o Markaz Balata saiu de campo) foi dado 0-3; com isso o Hilal Al-Quds foi campeão com 45 pontos, um à frente do Shabab Al-Khalil e dois do Markaz Balata. O ogol traz o 2-1 de campo e dá o título ao Markaz Balata.
- jogos pela RSSSF; o ogol confere os placares.
- Thaqafi Tulkarm 2-0 Markaz Shabab Al-Am'ari (2018-11-08): o ogol dá 1-3; fica o 2-0 da RSSSF, que fecha a tabela dela (com o 1-3 o Thaqafi Tulkarm teria 7 vitórias, e não 8, e o Markaz Shabab Al-Am'ari 8, e não 7) e a do artigo da Wikipédia, igual à da RSSSF nos 12 clubes.
- correção na página da RSSSF: Markaz Balata x Thagafi Tulkarm: a nota do jogo dado continua na coluna da direita da linha de baixo, a de outro jogo: a nota volta para o jogo dela.
- ogol: 130 iguais, 1 diferentes.
- Wikipédia (tabela): 12 iguais, 0 diferentes.
- Diferenças: 2018-11-08 Thaqafi Tulkarm 2-0 Markaz Shabab Al-Am'ari (ogol 1-3): explicado.

### 2019/20

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- jogos pela RSSSF; o ogol confere os placares.
- ogol: 128 iguais, 0 diferentes.
- Wikipédia (tabela): 12 iguais, 0 diferentes.

### 2020/21

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- jogos pela RSSSF; o ogol confere os placares.
- ogol: 130 iguais, 0 diferentes.
- Wikipédia (tabela): 12 iguais, 0 diferentes.

### 2021/22

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- 3 jogos com a data corrigida: a 12ª rodada de 2021/22 em 28/01/2022, não em 28/02 (erro de digitação do mês na página da RSSSF; o ogol e o Soccerway dão 28/01).
- jogos pela RSSSF; o ogol confere os placares.
- ogol: 132 iguais, 0 diferentes.
- Wikipédia (tabela): 12 iguais, 0 diferentes.

### 2022/23

- Formato: pontos corridos, 12 clubes, dois turnos.
- Jogos: RSSSF.
- jogos pela RSSSF; o ogol confere os placares.
- Taraji Wadi Al-Nes 1-1 Mosaset Al-Bireh (2023-01-20): o ogol dá 1-3; fica o 1-1 da RSSSF, que fecha a tabela dela (com o 1-3 o Taraji Wadi Al-Nes teria 9 derrotas, e não 8, e o Mosaset Al-Bireh uma vitória a mais); a temporada não tem artigo na Wikipédia.
- ogol: 130 iguais, 1 diferentes.
- Diferenças: 2023-01-20 Taraji Wadi Al-Nes 1-1 Mosaset Al-Bireh (ogol 1-3): explicado.

### 2023/24

- Formato: pontos corridos, 12 clubes, dois turnos (abandonada).
- Jogos: RSSSF.
- a liga parou depois de 4 rodadas (de 17/8 a 7/10/2023) por causa da guerra; a RSSSF tem os jogos e a tabela do abandono ("Table at abandonment"); 6 jogos da 4ª rodada ficaram sem data ("tba") e não foram jogados.
- jogos pela RSSSF; o ogol confere os placares.
- Taraji Wadi Al-Nes 1-2 Hilal Al-Quds (2023-10-06): o ogol dá Hilal Al-Quds 1-2 Taraji Wadi Al-Nes, com o mando e o vencedor trocados; fica o da RSSSF, que fecha a tabela do abandono (Hilal Al-Quds 1-1-1 e 3-6, Taraji Wadi Al-Nes 1-1-2 e 3-7).
- o ogol tem 6 jogo(s) adiado(s) sem placar ("ADI"), os mesmos que a RSSSF dá sem placar (" - ", "tba"): não foram jogados.
- a tabela do artigo da Wikipédia é de antes do fim (10 jogos, contra 18 da RSSSF): não confere.
- sem campeão: a liga parou depois de 4 rodadas por causa da guerra de outubro de 2023 (RSSSF: "league abandoned due to Israeli invasion and destruction of Gaza Strip"); o ogol põe um campeão, que não houve; a classificação é a tabela no momento da parada.
- ogol: 17 iguais, 1 diferentes.
- Diferenças: 2023-10-06 Taraji Wadi Al-Nes 1-2 Hilal Al-Quds (ogol Hilal Al-Quds 1-2 Taraji Wadi Al-Nes, com o mando trocado): explicado.
