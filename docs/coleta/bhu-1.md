# Campeonato Butanês (1ª divisão) — coleta de dados

Gerado por `python coleta/bhu-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/bhu-1/pacote/`.

**Edições:** 32. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a A-Division de Thimphu de 1986 e de 1996
a 2011 (a 1ª divisão de fato, que dava o campeão nacional e, desde 2004, o representante na AFC President's Cup) e a
liga nacional de 2012/13 a 2026 (National League até 2018, Premier League de 2019 em diante). Campeão: a lista da RSSSF
(`bhutanchamp.html`, atualizada em 3/10/2026); vice: as listas da Wikipédia ("Thimphu League" e "Bhutan Premier
League") ou o 2º da tabela. Títulos: Druk Pol 7, Paro FC 7, Transport United 6, Yeedzin 4, Druk Stars 2, Thimphu City 2, Tensung 1, Ugyen Academy 1, Druk United 1, FC Tertons 1.

Decisões do Guilherme (23/12/2026): (1) 1996 e 2000 com o Druk Pol campeão, como a lista; as finais das páginas da
RSSSF são de outros torneios e não entram como jogos da liga; (2) 1987 a 1995 ("not known") sem edição; (3) 2001 é a
Super League nacional (grupos e mata-mata em Phuentsholing), em fases; a fase de Thimphu fica fora; (4) a A-Division de
2012 (eliminatória da National League 2012/13), a Thimphu League de 2013 a 2018 e a Super League de 2019 e 2020 ficam
fora; 2013 tem duas edições ("2012/13", de dezembro de 2012 a fevereiro de 2013, e "2013", de setembro a novembro);
(5) 2026 entra (Paro FC campeão; os jogos da RSSSF). Do agente: 2002 só com o campeão (a A-Division de julho e agosto
era a fase de classificação da Super League, da qual não há jogos; os 6 resultados conhecidos ficam na observação, como
a fase de Thimphu de 2001); a temporada "2022/23" da RSSSF é a "2022" (de agosto de 2022 a janeiro de 2023).

O que há em cada período: só o campeão em 7 edições (1996 a 2000, 2002 e 2004) e em 2006 (com 6 jogos); só a ordem
de chegada em 2011; tabela sem os gols e parte dos jogos em 2003 e 2005; tabela parcial e parte dos jogos em 2007 e
2008; 2001 em fases (dois grupos de 3, semifinais, 3º lugar e final, com os autores dos gols do mata-mata); tabela e
todos os jogos em 1986 (pela tabela de confrontos, sem as datas), 2009, 2010 e de 2012/13 a 2026.

**Fora do pacote:** a fase de Thimphu de 2001 e a A-Division de 2002; a A-Division/Thimphu League de 2012 a 2019 e a
Super League de 2019 e 2020 (2ª divisão e eliminatórias); a B e a C Division; as eliminatórias da Premier League
(2022 a 2026); as copas (Club Championship, Knock-Out Championship, Club Cup, President's Cup 2022); a repescagem; as
finais de 1996 ("8th Thimphu Championship") e de 2000 ("Inter-club League cum Knockout-tournament").

**Fontes:** RSSSF (`data/coleta/bhu-1/rsssf/`, pasta `tablesb/`: as 29 páginas de temporada que a lista de campeões
liga e a lista de datas de fundação dos clubes, `bhutanfound.html`); ogol (competição "liga-butanesa", id 2084, jogos
em 2010, 2012/13, 2013 e de 2015 em diante; os rótulos do seletor estão deslocados e a edição de cada temporada sai das
datas, `fontes.OGOL_EDICAO`; `data/coleta/bhu-1/ogol/` e `data/cache/ogol-bhu-1/`); Wikipédia em inglês (artigos das
temporadas, com a tabela de 1986 a 2022, menos 1996 a 2000, 2002, 2004 e 2006; 2023 não tem artigo e o de 2026
redireciona para o da liga; os artigos dos clubes, em `data/coleta/bhu-1/wikipedia/clubes/`).

**Clubes:** 50, todos do Butão. Nome sem o "FC", menos onde ele diferencia (Paro FC, Thimphu FC, Samtse FC, FC
Tertons, FC Takin, FC Gelephu). Identidade pela regra D-29 a (motivos no `coleta/bhu-1/clubes_bhu.py`): Druk Pol =
Royal Bhutan Police (1986); Tensung = Royal Bhutan Army ("later renamed Tensung FC" e "formerly Royal Bhutan Army", RSSSF); Thimphu City =
Zimdra; Drukpa = Namlha; Druk United de 2003 = o de 2014 em diante ("revived 2009": inatividade, sem refundação); RIHS =
Health School (1986). Clubes à parte: o Paro FC, o Thimphu FC e o Samtse da Super League de 2001 ("(2001)": o Paro FC é
de 2018, o Thimphu FC de 2015 e o Samtse FC de 2012); o Thimphu FC promovido em 2026 ("(2026)": o de 2015 foi dissolvido
em 2019, e o ogol dá outro código); o Phuentsholing FC (2012/13, 2013; fundado em 2012) e o Phuentsholing City (2017:
"entered the league for the first time", Daily Bhutan; decisão do Guilherme de 24/12/2026; a Wikipédia e o ogol juntam
os dois); o Phuentsholing United (2018).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2009: 1; 2016: 5, os do Bhutan Clearing, que abandonou;
2024: 1); jogo interrompido e completado em outro dia: um jogo só, com o placar final, a data do início e "suspenso em
... e completado em ..." (D-259; 2024 e 2025); o dia com "?" fica, com "data incerta (a página: 24/07?)" (D-246; 2003 e
2007); resultados sem placar ("bt",
"lt", "drw", "-") fora dos jogos, na observação da edição. Jogos: a RSSSF (com a data; o ano pela temporada: a 2012/13
de dezembro a fevereiro, a 2022 de agosto a janeiro). O mando: o da lista da RSSSF (em 2009 e 2010 todos os jogos em
Thimphu, e a lista põe o mesmo clube na frente nos dois jogos de vários pares). Classificação: a tabela final da RSSSF,
com o campeão em cima; em 2001, o mata-mata e depois a fase de grupos. Pontos por vitória: 2 em 1986, 3 depois.
Artilheiro: o publicado (RSSSF em 2007 e 2016; o quadro do artigo da Wikipédia em 2015, 2017, 2019, 2021, 2022 e 2024).

**Recado da revisão de 02/01/2027 (BHU1-001, 002 e o código comum):** os rebaixados de 2019 (Phuentsholing United),
2021 (Gomo, FC Gelephu) e 2022 (FC Takin, Paro Rinpung), como os de 2023 a 2025: sem a vaga automática e fora da liga
seguinte; o artilheiro só com duas fontes (D-75): fica 2016, e 2024 (Richard Gadze, Paro FC, 27: a Wikipédia e a BBS
de 21/10/2024; 23 no transfermarkt, D-324); os de uma fonte só (2007, 2015, 2017, 2019, 2021, 2022) vão para a observação da edição; os jogos
"bt"/"lt" da página (2003, 2007 e 2008, 7 jogos) entram sem placar como vitória ("vit_m"/"vit_v"), com os ids no fim da
temporada, e contam na tabela.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com os jogos inteiros); a
tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol (com o jogo de mando trocado à parte).

**Edições sem jogos:** 8 (1996, 1997, 1998, 1999, 2000, 2002, 2004, 2011).

**Resumo:** 1084 jogos, 31 gols com autor (2001 e um jogo de 2007); sem cartões (nenhuma fonte os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1986 | 10 | 45 | 128 | 0 | RSSSF | Tensung | Social Service |
| 1996 |  | 0 | 0 | 0 | nenhuma | Druk Pol | — |
| 1997 |  | 0 | 0 | 0 | nenhuma | Druk Pol | — |
| 1998 |  | 0 | 0 | 0 | nenhuma | Druk Pol | — |
| 1999 |  | 0 | 0 | 0 | nenhuma | Druk Pol | — |
| 2000 |  | 0 | 0 | 0 | nenhuma | Druk Pol | — |
| 2001 | 6 | 10 | 28 | 11 | RSSSF | Druk Stars | Samtse FC (2001) |
| 2002 |  | 0 | 0 | 0 | nenhuma | Druk Pol | — |
| 2003 | 9 | 6 | 33 | 0 | RSSSF | Druk Pol | Dzongree |
| 2004 |  | 0 | 0 | 0 | nenhuma | Transport United | — |
| 2005 | 7 | 5 | 17 | 0 | RSSSF | Transport United | Druk Pol |
| 2006 |  | 6 | 22 | 0 | RSSSF | Transport United | — |
| 2007 | 8 | 10 | 63 | 20 | RSSSF | Transport United | Druk Pol |
| 2008 | 8 | 15 | 72 | 0 | RSSSF | Yeedzin | Transport United |
| 2009 | 8 | 49 | 321 | 0 | RSSSF | Druk Stars | Yeedzin |
| 2010 | 7 | 42 | 211 | 0 | RSSSF | Yeedzin | Druk Pol |
| 2011 | 7 | 0 | 0 | 0 | nenhuma | Yeedzin | Thimphu City |
| 2012/13 | 6 | 30 | 116 | 0 | RSSSF | Yeedzin | Druk Pol |
| 2013 | 6 | 30 | 148 | 0 | RSSSF | Ugyen Academy | Yeedzin |
| 2014 | 6 | 30 | 139 | 0 | RSSSF | Druk United | Ugyen Academy |
| 2015 | 6 | 30 | 122 | 0 | RSSSF | FC Tertons | Thimphu FC |
| 2016 | 6 | 30 | 107 | 0 | RSSSF | Thimphu City | Druk United |
| 2017 | 6 | 30 | 178 | 0 | RSSSF | Transport United | Thimphu City |
| 2018 | 6 | 30 | 108 | 0 | RSSSF | Transport United | Paro FC |
| 2019 | 10 | 90 | 515 | 0 | RSSSF | Paro FC | Transport United |
| 2020 | 8 | 56 | 216 | 0 | RSSSF | Thimphu City | Ugyen Academy |
| 2021 | 10 | 90 | 393 | 0 | RSSSF | Paro FC | Thimphu City |
| 2022 | 10 | 90 | 364 | 0 | RSSSF | Paro FC | Thimphu City |
| 2023 | 10 | 90 | 423 | 0 | RSSSF | Paro FC | Thimphu City |
| 2024 | 10 | 90 | 374 | 0 | RSSSF | Paro FC | Transport United |
| 2025 | 10 | 90 | 399 | 0 | RSSSF | Paro FC | Thimphu City |
| 2026 | 10 | 90 | 328 | 0 | RSSSF | Paro FC | Thimphu City |

## Conferência e observações, edição a edição

### 1986

- Formato: pontos corridos, 10 clubes, turno único.
- Jogos: RSSSF.
- turno único com 10 clubes, todos os jogos no Changlimithang, em Thimphu; os 45 jogos vêm da tabela de confrontos da RSSSF ("Crosstable"), sem as datas e sem o mando (a casa de cada par está na linha de quem a RSSSF pôs primeiro); a Wikipédia diz que foi "a one-off competition".
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.

### 1996

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista da RSSSF e Wikipédia; decisão do Guilherme de 23/12/2026); a página da RSSSF de 1996 só tem a final do "8th Thimphu Championship" (Bhutan Telecom Company IECH 1-1 Senao, IECH nos pênaltis), de outro torneio, que não entra como jogo da liga.

### 1997

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (a RSSSF não tem a página do ano).

### 1998

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (a RSSSF não tem a página do ano).

### 1999

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (a RSSSF não tem a página do ano).

### 2000

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista da RSSSF e Wikipédia; decisão do Guilherme de 23/12/2026); a página da RSSSF de 2000 só tem a final do "Inter-club League cum Knockout-tournament" (Phuentsholing FC 1-0 Police), de outro torneio, que não entra como jogo da liga.

### 2001

- Formato: primeira fase (2 grupos de 3), semifinais, disputa do 3º lugar, final.
- Jogos: RSSSF.
- a Super League nacional, em Phuentsholing (12 a 19/08/2001): dois grupos de 3 e mata-mata; a fase de Thimphu ("Thimphu National League", 9 clubes) fica fora, decisão do Guilherme de 23/12/2026; o Phuentsholing FC e o Chhukha FC desistiram e o Drukstars entrou no lugar.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar, depois os 3ºs dos grupos pelos pontos e pelo saldo; os números são os da fase de grupos (sem o mata-mata).
- correção na página da RSSSF: grupo B, 2ª rodada: "[Auf 13]" é 13 de agosto (o grupo A jogou em 12, 13 e 14/08).

### 2002

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão: o Druk Pol ganhou a Super League ("was to start in September; winners: DrukPol"), da qual a RSSSF não tem os jogos nem a tabela; a A-Division de julho e agosto (11 clubes, 4 de Phuentsholing e 7 de Thimphu) era a fase de classificação para ela e fica fora, como a fase de Thimphu de 2001 (a RSSSF só tem 6 resultados: Paro FC empatou com o Royal Bhutan Army; Thimphu FC 4-1 Transport United; Thimphu FC 5-1 Druk Pol; Druk Pol 5-0 RSTA; Drukstars 2-0 Paro FC; Drukstars 5-0 RBP).

### 2003

- Formato: pontos corridos, 9 clubes (tabela sem os gols e parte dos jogos).
- Jogos: RSSSF.
- a RSSSF tem a tabela final só com os jogos, as vitórias, os empates, as derrotas e os pontos (sem os gols) e só os jogos do Druk United; ela anota "[or 2 4 2]" no Yeedzin e "[or 2 0 6]" no Ranjung United (outra campanha possível, com os mesmos pontos); a data da 1ª rodada é "[May 17 (May 22?)]".
- sem placar na RSSSF, fora dos jogos: Druk United "-" Yeedzin (2003-07-06).
- sem placar na RSSSF, fora dos jogos: Druk United "-" Druk Pol (2003-07-12).
- Wikipédia: 9 linhas da tabela iguais às da RSSSF.

### 2004

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão: a RSSSF só tem o topo da tabela em 21 de maio (Yeedzin 13, Druk Pol 11, Transport United 10, Drukstars 10) e diz "Transport United won championship and represent Bhutan in the AFC President Cup 2005".

### 2005

- Formato: pontos corridos, 7 clubes (tabela sem os gols e parte dos jogos).
- Jogos: RSSSF.
- a RSSSF tem a tabela final sem os gols e 5 jogos; ela anota que a soma não fecha ("one more win than loss; odd number of draws; presumably Rigzung should have a 2-0-10 record"); Druk Pol e Yeedzin empataram no 2º lugar (28 pontos; a primeira tabela da página dá os dois em 2º, a do fim põe o Yeedzin em 3º; o vice é o Druk Pol, como a lista da Wikipédia).
- sem placar na RSSSF, fora dos jogos: Druk Pol "-" Yeedzin (2005-07-24).
- Wikipédia: 7 linhas da tabela iguais às da RSSSF.

### 2006

- Formato: pontos corridos (sem a tabela: só o campeão e parte dos jogos).
- Jogos: RSSSF.
- só o campeão e 6 jogos; da tabela a RSSSF só tem o 3º (Royal Bhutan Army) e o 4º (Druk Pol).
- sem placar na RSSSF, fora dos jogos: Tensung "-" Choden (2006-05-02).
- sem placar na RSSSF, fora dos jogos: Transport United "-" Yeedzin (2006-05-07).
- sem placar na RSSSF, fora dos jogos: Transport United "-" RIHS.

### 2007

- Formato: pontos corridos, 8 clubes (tabela parcial e parte dos jogos).
- Jogos: RSSSF.
- a RSSSF só tem as rodadas 11 a 14 e a tabela final com a ordem dos 8 clubes e os números do Transport United (14 jogos, 31 pontos), do Royal Bhutan Army (14 jogos, 22 pontos) e do Rigzung (14 jogos, 1-0-13, 3 pontos); RIHS e Rigzung foram à repescagem.
- sem placar na RSSSF, fora dos jogos: Choden "-" Tensung (2007-07-23).
- sem placar na RSSSF, fora dos jogos: Druk Pol "-" Choden (2007-08-01).
- sem placar na RSSSF, fora dos jogos: Druk Stars "-" Yeedzin (2007-08-01).
- artilheiro: a RSSSF dá Passang Tshering (Transport United), 28 gols (bhutan07: "Topscorer: Passang Tshering (Transport) 28 goals"); a tabela da Wikipédia cita a RSSSF (a mesma fonte); uma fonte só, fica de fora (D-75).
- Wikipédia: 1 linhas da tabela iguais às da RSSSF.

### 2008

- Formato: pontos corridos, 8 clubes (só os 3 primeiros da tabela e parte dos jogos).
- Jogos: RSSSF.
- a RSSSF só tem os 3 primeiros da tabela final (e a tabela inteira depois de 7 rodadas) e 10 jogos com placar.
- sem placar na RSSSF, fora dos jogos: Tensung "-" Choden (2008-07-16).
- sem placar na RSSSF, fora dos jogos: Druk Athletic "-" Choden (2008-07-23).
- sem placar na RSSSF, fora dos jogos: Druk Stars "-" Druk Athletic (2008-07-31).
- Wikipédia: 3 linhas da tabela iguais às da RSSSF.

### 2009

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o Royal Bhutan Army (hoje Tensung) abandonou depois de 6 jogos ("their matches in the second half of the season were cancelled"); o 7º jogo dele, com o Choden, foi dado 0-2; todos os jogos em Thimphu, e a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 19 pares: o mando não é conhecido.
- Wikipédia: 8 linhas da tabela iguais às da RSSSF.

### 2010

- Formato: pontos corridos, 7 clubes.
- Jogos: RSSSF.
- todos os jogos em Thimphu; a lista da RSSSF (e o ogol) põe o mesmo clube na frente nos dois jogos de 19 pares: o mando não é conhecido.
- o ogol dá Druk Stars 1-12 Druk Athletic (01/07; a RSSSF 12-1, que fecha a tabela) e as datas um dia antes das da RSSSF em todos os 42 jogos; fica a RSSSF.
- ogol: 42 jogos; 41 placares iguais, 1 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 42 datas diferentes.
- Wikipédia: 7 linhas da tabela iguais às da RSSSF.
- Diferenças: 2010-07-01 Druk Stars 12-1 Druk Athletic (ogol 1-12).

### 2011

- Formato: pontos corridos, 7 clubes, turno único (só a ordem de chegada).
- Jogos: nenhuma.
- turno único ("played as single round robin due to planned National League which eventually was cancelled"); a RSSSF e a Wikipédia só têm a ordem de chegada, sem os números.
- Wikipédia: 0 linhas da tabela iguais às da RSSSF.

### 2012/13

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- 1ª National League, de dezembro de 2012 a fevereiro de 2013: os 3 primeiros da A-Division de Thimphu de 2012 e 3 clubes dos distritos.
- o ogol não tem 3 jogos e dá 1-1 em Thimphu City x Ugyen Academy (23/12/2012; a RSSSF 0-1, que fecha a tabela); fica a RSSSF.
- ogol: 27 jogos; 26 placares iguais, 1 diferentes, 0 com o mando trocado, 3 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.
- Diferenças: 2012-12-23 Thimphu City 0-1 Ugyen Academy (ogol 1-1).

### 2013

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- a National League de setembro a novembro de 2013 (a segunda edição do ano, depois da 2012/13).
- o ogol dá outros placares em 4 jogos (Druk Pol 2-2 Thimphu City, Phuentsholing FC 0-0 Yeedzin, Druk Pol 0-4 Ugyen Academy, Phuentsholing FC 1-0 Thimphu City; a RSSSF 1-1, 1-10, 0-5 e 1-2, que fecham a tabela); a tabela da Wikipédia dá 15-17 de gols ao Druk Pol (a RSSSF 26-18, que os jogos confirmam, com o 15-1 no Phuentsholing FC); fica a RSSSF.
- Thimphu City x Druk Pol: corrigido: mando do ogol (Thimphu City 3-3 Druk Pol FC, 03/11/2013): a lista da RSSSF põe o Druk Pol na frente nos dois jogos do par (o outro, 1-1 em 28/09, o ogol também dá com o Druk Pol em casa); o empate não muda a tabela.
- ogol: 30 jogos; 26 placares iguais, 4 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 2 datas diferentes.
- Wikipédia: 5 linhas da tabela iguais às da RSSSF.
- Diferenças: 2013-09-28 Druk Pol 1-1 Thimphu City (ogol 2-2); 2013-10-20 Phuentsholing FC 1-10 Yeedzin (ogol 0-0); 2013-11-23 Druk Pol 0-5 Ugyen Academy (ogol 0-4); 2013-11-23 Phuentsholing FC 1-2 Thimphu City (ogol 1-0); tabela RSSSF x Wikipédia, Druk Pol: (10, 2, 5, 3, 26, 18) x (10, 2, 5, 3, 15, 17).

### 2014

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- o ogol não tem a National League de 2014; o Soccerway tem os 30 jogos, com o mando e a data iguais e o placar igual em 28 (nos 2 outros, Druk United x Bhutan Clearing, o Soccerway dá a versão "also reported" da RSSSF, 4-0 e 1-5; a tabela não muda).
- Druk United x Bhutan Clearing: o Soccerway dá 4-0, a versão "also reported" da RSSSF; fica o 4-1 da RSSSF (a tabela não muda).
- Bhutan Clearing x Druk United: o Soccerway dá 1-5, a versão "also reported" da RSSSF; fica o 0-5 da RSSSF (a tabela não muda).
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.

### 2015

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia dá 26-11 ao Thimphu City e 11-37 ao Bhutan Clearing (a RSSSF 27-11 e 11-38, que os jogos da RSSSF e do ogol confirmam: os 30 placares são iguais); fica a RSSSF.
- artilheiro: a Wikipédia dá Chencho Gyeltshen, 17 gols (2015 Bhutan National League, "top_goalscorer"); uma fonte só, fica de fora (D-75).
- ogol: 30 jogos; 30 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 4 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Thimphu City: (10, 6, 2, 2, 27, 11) x (10, 6, 2, 2, 26, 11); tabela RSSSF x Wikipédia, Bhutan Clearing: (10, 1, 1, 8, 11, 38) x (10, 1, 1, 8, 11, 37).

### 2016

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- o Bhutan Clearing abandonou no meio do turno ("apparently withdrew at the halfway stage"): os 5 jogos do returno foram dados 3-0 aos adversários.
- a tabela da Wikipédia conta a vitória dada ao Ugyen Academy sobre o Paro United (0-3), que a RSSSF diz que foi revogada ("1-1 [award of 0-3 revoked]"), e tem outros gols em 3 clubes; os 25 placares jogados batem com o ogol; fica a RSSSF; o Soccerway tem os 30, com os placares e os mandos iguais e 2 datas diferentes (02/08 e 11/08).
- Paro United x Druk United: corrigido: data 03/07/2016 pelo Soccerway (Premier League 2016, "Paro United 1-3 Druk United", 03/07/2016, 1ª rodada, um dia depois dos outros dois jogos da rodada); a RSSSF e o ogol dão 03/06/2016, um mês antes da 1ª rodada (02/07) e durante a Thimphu League (03/04 a 19/06, Wikipédia en), em que o Druk United jogava.
- Paro United x Ugyen Academy: o Soccerway dá a data 17/07/2016.
- Thimphu City x Druk United: o Soccerway dá a data 13/08/2016.
- ogol: 29 jogos; 24 placares iguais, 0 diferentes, 0 com o mando trocado, 1 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 1 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Thimphu City: (10, 7, 1, 2, 27, 13) x (10, 7, 1, 2, 25, 12); tabela RSSSF x Wikipédia, Druk United: (10, 6, 2, 2, 21, 14) x (10, 6, 2, 2, 20, 12); tabela RSSSF x Wikipédia, Paro United: (10, 4, 3, 3, 12, 16) x (10, 3, 3, 4, 9, 19); tabela RSSSF x Wikipédia, Ugyen Academy: (10, 4, 2, 4, 21, 12) x (10, 5, 1, 4, 23, 11); tabela RSSSF x Wikipédia, Bhutan Clearing: (10, 0, 0, 10, 2, 38) x (10, 0, 1, 9, 3, 36).
- Artilheiro: Chencho Gyeltshen (Thimphu FC), 15.

### 2017

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- o ogol só tem 20 dos 30 jogos, com datas diferentes em 13; o Soccerway tem os 30, com o placar, o mando e a data iguais aos da RSSSF.
- artilheiro: a Wikipédia dá Chencho Gyeltshen, 22 gols (2017 Bhutan National League, "top_goalscorer"); uma fonte só, fica de fora (D-75).
- ogol: 20 jogos; 20 placares iguais, 0 diferentes, 0 com o mando trocado, 10 jogos da RSSSF sem par no ogol; 13 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.

### 2018

- Formato: pontos corridos, 6 clubes.
- Jogos: RSSSF.
- o ogol só tem 12 dos 30 jogos; o Soccerway tem os 30, com o placar, o mando e a data iguais aos da RSSSF (o Paro FC é "Paro United" no Soccerway).
- ogol: 12 jogos; 12 placares iguais, 0 diferentes, 0 com o mando trocado, 18 jogos da RSSSF sem par no ogol; 7 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.

### 2019

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o ogol só tem 72 dos 90 jogos e dá a toda a rodada a data do primeiro jogo dela (55 datas diferentes); fica a data da RSSSF; o Soccerway tem os 90, com os placares iguais, 2 datas a um dia (28/06 e 12/09) e 1 mando trocado (24/10).
- BFF Academy x Phuentsholing United: o Soccerway dá a data 29/06/2019.
- Thimphu City x Druk Stars: o Soccerway dá a data 11/09/2019.
- High Quality United x Transport United: o Soccerway dá o mando trocado (Transport United 4-3 High Quality United).
- artilheiro: a Wikipédia dá Ellon Maxwell, 39 gols (2019 Bhutan Premier League, "top_goalscorer"); uma fonte só, fica de fora (D-75).
- ogol: 72 jogos; 72 placares iguais, 0 diferentes, 0 com o mando trocado, 18 jogos da RSSSF sem par no ogol; 55 datas diferentes.
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.

### 2020

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- ogol: 56 jogos; 56 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 8 linhas da tabela iguais às da RSSSF.

### 2021

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o ogol só tem 72 dos 90 jogos; o Soccerway tem os 90, com o placar, o mando e a data iguais aos da RSSSF (o FC Gelephu é "Gel-Sar United" no Soccerway).
- artilheiro: a Wikipédia dá Yeshi Dorji, 24 gols (2021 Bhutan Premier League, "top_goalscorer", com a Kuensel); uma fonte só, fica de fora (D-75).
- ogol: 72 jogos; 72 placares iguais, 0 diferentes, 0 com o mando trocado, 18 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.

### 2022

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a temporada "2022/23" da RSSSF, de agosto de 2022 a 6 de janeiro de 2023 (a "2022" da lista de campeões, da Wikipédia e do ogol); o High Quality United desistiu antes de começar ("apparently withdrew").
- o ogol dá Royal Thimphu College 1-3 Ugyen Academy (03/11/2022; a RSSSF 1-2, que fecha a tabela) e os dois jogos do Ugyen Academy com o Paro Rinpung com o Ugyen em casa, o de 01/01/2023 como 6-7 (a RSSSF dá Paro Rinpung 6-7 Ugyen Academy, que fecha a tabela); fica a RSSSF.
- artilheiro: a Wikipédia dá Kazuo Homma, 34 gols (2022 Bhutan Premier League, "top_goalscorer", seção sem fonte); uma fonte só, fica de fora (D-75).
- ogol: 70 jogos; 68 placares iguais, 1 diferentes, 1 com o mando trocado, 20 jogos da RSSSF sem par no ogol; 4 datas diferentes.
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.
- Diferenças: 2022-11-03 Royal Thimphu College 1-2 Ugyen Academy (ogol 1-3); 2023-01-01 Paro Rinpung 6-7 Ugyen Academy (ogol, com o mando trocado: Ugyen Academy 6-7 Paro Rinpung).

### 2023

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- ogol: 72 jogos; 68 placares iguais, 0 diferentes, 4 com o mando trocado, 18 jogos da RSSSF sem par no ogol; 3 datas diferentes.

### 2024

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o ogol dá Samtse 0-0 Phuentsholing Heroes (09/10; a RSSSF 1-0, que fecha a tabela); o Phuentsholing Heroes x Tsirang de 21/08 foi interrompido no intervalo, com 1-3, pela chuva, e o 2º tempo foi jogado em 22/08 (RSSSF: "1-6 [second half]"; o 1-6 é o placar final, como o ogol e a tabela da RSSSF); o Transport United x Thimphu City de 05/10 (5-5 em campo) foi dado 3-0 ao Transport United ("Thimphu City fielded five foreign players simultaneously").
- sem placar na RSSSF, fora dos jogos: Phuentsholing Heroes "abd" Tsirang (2024-08-21) [abandoned at 1-3 at half-time due].
- ogol: 90 jogos; 88 placares iguais, 1 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 6 datas diferentes.
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.
- Diferenças: 2024-10-09 Samtse FC 1-0 Phuentsholing Heroes (ogol 0-0).
- Artilheiro: Richard Gadze (Paro FC), 27.

### 2025

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o RTC x Paro de 15/09 foi interrompido aos 33 minutos, com 0-0, pela chuva, e os 57 minutos restantes foram jogados em 16/09 (RSSSF: "2-0 [remaining 57']"; o placar final, como o ogol).
- sem placar na RSSSF, fora dos jogos: Royal Thimphu College "abd" Paro FC (2025-09-15) [abandoned at 0-0 in 33' due to heavy rain].
- ogol: 94 jogos; 90 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 1 datas diferentes.
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.

### 2026

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- ogol: 91 jogos; 89 placares iguais, 0 diferentes, 1 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
