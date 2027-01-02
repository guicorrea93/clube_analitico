# Campeonato Laosiano (1ª divisão) — coleta de dados

Gerado por `python coleta/lao-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/lao-1/pacote/`.

**Edições:** 34. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões da RSSSF inteira
(`laoschamp.html`, atualizada em 9/11/2026), de 1990 a 2025/26: 1990 a 1998, 2000 a 2005, 2005/06, 2006/07, 2008, 2010
a 2020, 2021 (sem campeão, abandonada pela covid-19), 2022, 2023, 2024/25 e 2025/26. São a L-League (até 2004), a Lao
League (2005 a 2014), a Lao Premier League (2015 a 2019) e a Lao League 1 (2020 em diante). Títulos: Lao Army 8, FC Chanthabouly 5, Yotha 4, Bank of Laos 2, Vientiane FC 2, Young Elephant 2, Ezra 2, Education Team 1, Khammouan Province 1, Vientiane Municipality 1, Lao-American College 1, Lao Police 1, SHB Vientiane 1, Hoang Anh Attapeu 1, Lanexang United 1
(co-campeões: Savannakhet Province 1993, Pakse 1995, Sayaboury Province 1997).

Decisões do Guilherme (23/12/2026):
1. 1993, 1995 e 1997 (dois torneios no ano): uma edição por ano com os dois campeões (D-07); o principal é o do torneio
   de Vientiane (1993 Lao Army, 1995 Education Team, 1997 Lao Army) e o outro é o co-campeão (Savannakhet, Pakse,
   Sayaboury, as seleções das províncias), com a nota da RSSSF;
2. 1999 sem edição ("not known");
3. 1998 (Khammouan Province Team, "unclear whether league championship") e 2000 (a final dos Jogos Nacionais, Vientiane
   Municipality) entram com o campeão da lista e a nota de que pode não ser a liga;
4. identidade: "Army" de 2008 = Lao Army; Telecom and Transportation = MCTPC = MPWT = Yotha (4 títulos); Banks 2001 = Bank
   of Laos; Lao Toyota = FC Chanthabouly; National Public Security = MPS = Lao Police;
5. os rótulos da RSSSF (2005/06, 2006/07 e 2008; a Wikipédia usa 2006, 2007 e 2008).
Fora: 2009 (a liga 2008/09 foi cancelada pela preparação dos Jogos do Sudeste Asiático), as copas (Prime Minister's Cup,
LFF Cup, os Jogos Nacionais, menos o de 2000), a 2ª divisão e a 2026/27 (em andamento).

Do agente: Vientiane FC = Vientiane Capital (2010, 2011; a RSSSF usa os dois nomes para o mesmo clube em 2011, e a
Wikipédia trata os dois como um só, o "Vientiane Capital F.C.", com os títulos de 2005 e 2006; confirmado em 24/12/2026,
contra o escopo, que os separava); 2001 é a
National Club Championship (a final de 22/03, Banks 3-1 Ministry of the Interior, e o pódio); a 14ª rodada de 2023 foi em
2 de julho (a RSSSF dá 2 de abril; `explicacoes.CONSERTA_TEXTO`).

O que há em cada período: só o campeão (e o vice ou o co-campeão) de 1990 a 1998 e em 2000; o pódio e a final em 2001;
só o campeão e parte dos jogos em 2002, 2003, 2005/06, 2006/07 e 2008 (com as tabelas parciais da RSSSF em
tabelas_publicadas); a ordem final, os números do campeão e 18 jogos em 2010; a tabela sem os gols e 11 jogos em 2011;
a tabela e 8 jogos em 2012; a tabela e todos os jogos em 2004, 2005 e de 2013 a 2025/26 (2021: a tabela do abandono e os
6 jogos).

**Fora do pacote:** 1999 e 2009; a 2026/27; a Prime Minister's Cup, a LFF Cup (Commando LFF Cup, Lao Ford Cup), a
Celebration Football Tournament, a Minister Cup, o Trio Cup, o PSI Cup e as outras copas; os Jogos Nacionais (menos o
de 2000, a edição da lista); a Championship League de outubro a dezembro de 2001; a 2ª divisão (Lao League 2, Division
One) e a repescagem.

**Fontes:** RSSSF (`data/coleta/lao-1/rsssf/`, pasta `tablesl/`: a lista de campeões e as 28 páginas de temporada do
escopo; a temporada sai do título, em `rsssf/paginas.json`; `laos08.html` é a "League 2008" e `laos2025.html` a
2024/25); ogol (competição "liga-do-laos", id 2303; jogos em 2013, 2014, 2015, de 2017 a 2020 e de 2023 em diante; o
rótulo do seletor é o ano em que a temporada termina, "2024" = 2024/25 e "2026" = 2025/26; `fontes.OGOL_EDICAO`;
`data/coleta/lao-1/ogol/` e `data/cache/ogol-lao-1/`); Wikipédia em inglês (o artigo da liga, com a lista de campeões
copiada da RSSSF; os artigos das temporadas, com a tabela em 2004, 2005, de 2012 a 2020 e de 2022 a 2025/26 e a matriz
em 2004, 2019, 2020 e 2025/26; os artigos dos clubes, em `data/coleta/lao-1/wikipedia/clubes/`).

**Clubes:** 56, todos de Laos (país novo: LAO). Nome sem o patrocinador (FC Chanthabouly, e não Lao Toyota;
Viengchanh, e não Mazda Laos GB); com o "(Laos)" onde o nome já existe no banco (Eastern Star (Laos), Education Ministry
(Laos)). Identidade pela regra D-29 a (motivos no `coleta/lao-1/clubes_lao.py`): Lao Army = Army = Army FC; Bank of Laos =
Bank = Banks; Yotha = MCTPC = Telecom and Transportation = MPWT; Lao Police = National Public Security = MPS = Police;
Vientiane FC = Vientiane Capital; Ministry of Information and Culture = National Radio = Lao Journalists'
Association; Lanexang United = Lao Lane Xang = Laolangxang = Lanexang Intra; FC Chanthabouly = Lao Toyota; National
University of Laos = NUoL/NUOL; Pheuanphatthana = Friends Development; Savan United = Savannakhet FC (2014) = Savan FC;
SHB Vientiane = SHB Champasak; Champasak Avenir = IDSEA Champasak United = Champasak FC; Viengchanh = Mazda Laos GB; Master
7 = BIS Master. À parte: Vientiane Municipality (2000 a 2003), CSC Champa (2016; a RSSSF diz que é o SHB, a Wikipédia
e o ZNews de 20/03/2016 que o SHB parou depois de 2015), Savannakhet FC (2025/26), TIP Savan, Vientiane United, Vientiane FT, Luang Prabang United (2018) e
Luang Prabang FC (2022 em diante), Education Team (1995) e as seleções de província (Savannakhet Province, Pakse,
Sayaboury Province, Khammouan Province, Champasak Province).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2005: National University x Na Video, 0-3); jogo
abandonado e jogado de novo (2014, 2017) com o placar final, e o abandonado fora; o terminado depois (2019) é um jogo
só, com o placar final, a data do início e "suspenso em ... e completado em ..." (D-259);
os resultados só com o vencedor ("bt", "lt") entram sem gols, com resultado_especial vit_m/vit_v, no fim da temporada
(código comum de 02/01/2027: 2001, 2002 e 2006/07); os sem placar ("-", "abd") e os de adversário desconhecido (2008:
"MIC/Ezra"; 2005/06: "[unknown] bt") ficam fora dos jogos, na observação da edição; o dia com "?" ("[Oct 23?]") fica, com "data incerta (a página: 23/10?)", ou com o dia do ogol
quando ele tem o jogo (D-246); o jogo com só o intervalo ("[Jan 5,6]", "[Jun 6-14?]") fica sem data, com "data entre ...
(a página dá só o intervalo)" (D-228); as outras datas incertas ("[Oct?]", "[date?]") deixam o jogo sem a data, com o
texto na observação. O mando: o da lista da RSSSF; nos pares em que ela põe o mesmo clube na frente nos dois jogos (2004, 2005,
2013 a 2015), o mando do ogol quando ele tem o jogo com o mesmo placar (3 jogos, que o Soccerway confirma), senão a ordem
da RSSSF, com a nota; onde o transfermarkt dá outro mando ou outra data, a nota diz o que o Soccerway dá
(`explicacoes.MANDO_NOTA`); o placar de 2022 Master 7 2-2 Ezra e a data de 18/01/2026 da 10ª rodada de 2025/26 pelo
transfermarkt e pelo Soccerway (`explicacoes.JOGO_CORRIGE`). Classificação: a tabela final da RSSSF, com o campeão em
cima; os rebaixados das edições sem tabela (2003, 2005/06) sem posição; o rebaixado no campo que ficou porque outros não
entraram fica com a marca e a nota (D-319: 2012 Eastern Star); a cidade de época (D-29 a: o SHB em Pakse em 2013 e 2014). Pontos por vitória: 3. Artilheiro: o publicado (RSSSF em
2004, 2005 e 2010; Wikipédia em 2015, 2016, 2020 e de 2022 em diante).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com os jogos inteiros: 2004,
2005, de 2013 a 2020 e de 2022 a 2025/26); a tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do
ogol (com o jogo de mando trocado à parte) e contra a matriz da Wikipédia; a lista de campeões da RSSSF contra a da
Wikipédia (iguais).

**Edições sem jogos:** 10 (1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 2000).

**Resumo:** 1220 jogos, 14 gols com autor (3 jogos de 2003 e 1 de 2010); sem cartões (nenhuma fonte os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1990 |  | 0 | 0 | 0 | nenhuma | Lao Army | — |
| 1991 |  | 0 | 0 | 0 | nenhuma | Lao Army | Public Health Ministry |
| 1992 |  | 0 | 0 | 0 | nenhuma | Lao Army | — |
| 1993 |  | 0 | 0 | 0 | nenhuma | Lao Army / Savannakhet Province | — |
| 1994 |  | 0 | 0 | 0 | nenhuma | Lao Army | — |
| 1995 |  | 0 | 0 | 0 | nenhuma | Education Team / Pakse | — |
| 1996 |  | 0 | 0 | 0 | nenhuma | Lao Army | — |
| 1997 |  | 0 | 0 | 0 | nenhuma | Lao Army / Sayaboury Province | — |
| 1998 |  | 0 | 0 | 0 | nenhuma | Khammouan Province | — |
| 2000 |  | 0 | 0 | 0 | nenhuma | Vientiane Municipality | Champasak Province |
| 2001 |  | 4 | 4 | 0 | RSSSF | Bank of Laos | Ministry of the Interior |
| 2002 |  | 5 | 11 | 0 | RSSSF | Yotha | Vientiane Municipality |
| 2003 | 8 | 11 | 52 | 11 | RSSSF | Yotha | — |
| 2004 | 11 | 110 | 425 | 0 | RSSSF | Yotha | Lao-American College |
| 2005 | 11 | 110 | 395 | 0 | RSSSF | Vientiane FC | Yotha |
| 2005/06 | 12 | 9 | 25 | 0 | RSSSF | Vientiane FC | — |
| 2006/07 | 10 | 15 | 51 | 0 | RSSSF | Lao-American College | — |
| 2008 | 10 | 11 | 34 | 0 | RSSSF | Lao Army | — |
| 2010 | 8 | 18 | 53 | 3 | RSSSF | Bank of Laos | Lao Police |
| 2011 | 10 | 11 | 40 | 0 | RSSSF | Yotha | Bank of Laos |
| 2012 | 10 | 8 | 58 | 0 | RSSSF | Lao Police | Yotha |
| 2013 | 8 | 56 | 303 | 0 | RSSSF | SHB Vientiane | Hoang Anh Attapeu |
| 2014 | 10 | 90 | 356 | 0 | RSSSF | Hoang Anh Attapeu | FC Chanthabouly |
| 2015 | 11 | 110 | 421 | 0 | RSSSF | FC Chanthabouly | Lanexang United |
| 2016 | 14 | 182 | 685 | 0 | RSSSF | Lanexang United | FC Chanthabouly |
| 2017 | 8 | 56 | 200 | 0 | RSSSF | FC Chanthabouly | Lao Police |
| 2018 | 8 | 56 | 167 | 0 | RSSSF | FC Chanthabouly | Lao Police |
| 2019 | 6 | 45 | 172 | 0 | RSSSF | FC Chanthabouly | Master 7 |
| 2020 | 7 | 42 | 149 | 0 | RSSSF | FC Chanthabouly | Master 7 |
| 2021 | 5 | 6 | 16 | 0 | RSSSF | — | — |
| 2022 | 7 | 63 | 199 | 0 | RSSSF | Young Elephant | Master 7 |
| 2023 | 8 | 56 | 207 | 0 | RSSSF | Young Elephant | Master 7 |
| 2024/25 | 8 | 56 | 245 | 0 | RSSSF | Ezra | Young Elephant |
| 2025/26 | 10 | 90 | 323 | 0 | RSSSF | Ezra | Young Elephant |

## Conferência e observações, edição a edição

### 1990

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- só o campeão (a RSSSF não tem a página do ano).

### 1991

- Formato: só o campeão e o vice (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- só o campeão e o vice (RSSSF laos91: "Champions: Lao Army", "Runners-Up: Public Health Ministry (best ever league finish)").

### 1992

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- só o campeão (a RSSSF não tem a página do ano).

### 1993

- Formato: só os dois campeões, de dois torneios no ano (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- dois torneios no ano (D-07, decisão do Guilherme de 23/12/2026): o Lao Army ganhou o de Vientiane e o Savannakhet (a seleção da província) o outro, jogado em Thakhek; a RSSSF: "the tournaments won 1993 by Savannakhet and 1995 by Pakse were held without Vientiane teams, who were excluded, and apparently organised a second championship".
- só os dois campeões (a RSSSF não tem a página do ano).

### 1994

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- só o campeão (a RSSSF não tem a página do ano).

### 1995

- Formato: só os dois campeões, de dois torneios no ano (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- dois torneios no ano (D-07, decisão do Guilherme de 23/12/2026): o Education Team ganhou o de Vientiane e o Pakse (a seleção da cidade) o outro, sem os times de Vientiane, que foram excluídos (RSSSF).
- só os dois campeões (a RSSSF não tem a página do ano).

### 1996

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- só o campeão (RSSSF laos96: "Champions: Lao Army").

### 1997

- Formato: só os dois campeões, de dois torneios no ano (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- dois torneios no ano (D-07, decisão do Guilherme de 23/12/2026): o Lao Army ganhou o de Vientiane, que a RSSSF diz ter sido "the first official championship, played by 4 teams from Vientiane and 4 from the provinces"; o Sayaboury (a seleção da província) ganhou o outro, jogado em Luang Prabang.
- só os dois campeões (a RSSSF não tem a página do ano).

### 1998

- Formato: só o campeão (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- a RSSSF não sabe se o título do Khammouan Province Team foi de liga ("unclear whether league championship"); entra como na lista (decisão do Guilherme de 23/12/2026, (3)); o Public Health Ministry deixou a liga, onde estava sem interrupção desde pelo menos 1982.
- só o campeão (RSSSF laos98).

### 2000

- Formato: só o campeão e o vice (a RSSSF não tem a tabela).
- Jogos: nenhuma.
- o campeão da lista é o vencedor dos 6º Jogos Nacionais (Vientiane, novembro de 2000), "Vientiane Municipality bt Champassak Province" na final, sem o placar; pode não ser a liga (decisão do Guilherme de 23/12/2026, (3)); a RSSSF diz ainda que o National Bank jogou a A-Division (campeão não conhecido) e ganhou o "National Trophy" ("presumably a cup competition, maybe the league title").
- só o campeão e o vice, sem o placar da final.

### 2001

- Formato: só o pódio, as semifinais, a disputa do 3º e a final (a RSSSF não tem os números dos grupos).
- Jogos: RSSSF.
- a National Club Championship de 2001 (o campeão da lista é o Banks, que ganhou a final de 22/03): dois grupos (Pool 1: Banks, Interior Ministry, Luang Prabang Province, Education Ministry e Army; Pool 2: Champassak Province, Vientiane Municipality, Industry Ministry, Khammuan Province e Savannakhet Province), dos quais a RSSSF só tem os dois primeiros de cada, sem números; semifinais "Banks bt Vientiance Municipality" e "Ministry of the Interior bt Champassak Province", sem o placar; a "Championship League 2001" de outubro a dezembro (grupos de 4, sem resultados; "National Bank apparently finished second") fica fora.

### 2002

- Formato: pontos corridos (sem a tabela final: só o campeão e o vice e parte dos jogos).
- Jogos: RSSSF.
- a RSSSF só tem 3 jogos com placar da "L League (First Division) 2002", o campeão e o vice; não há tabela.
- sem placar na RSSSF, fora dos jogos: Ministry of Information and Culture "-" Lao Army (2002-11-09).
- sem placar na RSSSF, fora dos jogos: Lao Army "-" National University of Laos (2002-11-20).
- sem placar na RSSSF, fora dos jogos: Yotha "-" Ministry of the Interior (2002-11-20).

### 2003

- Formato: pontos corridos (sem a tabela final: só o campeão e parte dos jogos).
- Jogos: RSSSF.
- a RSSSF tem 11 jogos (rodadas 1, 2, 5? e a última, 7?) e a tabela depois da 2ª rodada (em tabelas_publicadas); a classificação final só tem o campeão; caíram o National Radio (hoje Ministry of Information and Culture) e o Education Ministry.
- sem placar na RSSSF, fora dos jogos: Lao Police "-" Lao Army (2003-05-11).

### 2004

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- 11 clubes, dois turnos (o National Radio desistiu antes do começo); o Thongkahnkham South perdeu a repescagem para o Na Video FC (3-2).
- a matriz de resultados do artigo da Wikipédia tem 15 casas diferentes da RSSSF e não fecha com a tabela do próprio artigo (que é a da RSSSF, igual nos 11 clubes): fica a RSSSF; o Bank 3-0 National University de 16/06 tem a nota "earlier reported 2-3; awarded?" (com o 3-0 a tabela fecha).
- a lista da RSSSF põe o mesmo clube na frente nos jogos de 8 pares, e nenhuma outra fonte dá o mando (Kanlagna x ?; Lao Army x ?; Lao Police x ?; Lao-American College x ?; National University of Laos x ?; Public Health Ministry x ?; Public Health Ministry x ?; Public Health Ministry x ?): fica a ordem da RSSSF.
- correção na página da RSSSF: a nota "[earlier reported 2-3; awarded?]" do Bank 3-0 National University (16/06) continua na linha de baixo, na coluna da direita do Public Health Ministry 0-1 National Public Security: juntada na linha do jogo a que pertence.
- sem artilheiro (não há duas fontes que se conferem, D-75): só a RSSSF (laos04: "Topscorers: 24 Bounlap Khenkittisack (MCTPC)"); a Wikipédia e o transfermarkt não têm.
- Matriz da Wikipédia: 110 casas; 95 iguais aos jogos da RSSSF, 15 sem igual.
- Wikipédia: 11 linhas da tabela iguais às da RSSSF.
- Diferenças: matriz da Wikipédia Bank of Laos 1-5 Lao Police sem igual na RSSSF (3-2); matriz da Wikipédia Bank of Laos 1-1 Public Health Ministry sem igual na RSSSF (1-0); matriz da Wikipédia Lao Army 1-0 Bank of Laos sem igual na RSSSF (4-1); matriz da Wikipédia Lao Army 0-4 Yotha sem igual na RSSSF (1-5); matriz da Wikipédia Lao-American College 7-1 Public Health Ministry sem igual na RSSSF (par sem jogo); matriz da Wikipédia National University of Laos 0-1 Kanlagna sem igual na RSSSF (par sem jogo); matriz da Wikipédia National University of Laos 0-3 Lao-American College sem igual na RSSSF (par sem jogo); matriz da Wikipédia National University of Laos 1-0 Lao Police sem igual na RSSSF (par sem jogo); matriz da Wikipédia Public Health Ministry 1-1 Lao Army sem igual na RSSSF (1-2); matriz da Wikipédia Public Health Ministry 1-2 National University of Laos sem igual na RSSSF (1-1); matriz da Wikipédia Vientiane FC 0-3 Lao Army sem igual na RSSSF (par sem jogo); matriz da Wikipédia Vientiane FC 1-6 National University of Laos sem igual na RSSSF (par sem jogo); matriz da Wikipédia Vientiane FC 3-0 Public Health Ministry sem igual na RSSSF (par sem jogo); matriz da Wikipédia Yotha 4-2 Net-Tech sem igual na RSSSF (6-1); matriz da Wikipédia Yotha 3-0 Public Health Ministry sem igual na RSSSF (par sem jogo).

### 2005

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- 11 clubes, dois turnos; a RSSSF anota entre colchetes os gols da tabela do site do Kanlagna FC, que dão "a total goal difference of +5" (National Public Security 41-25, Lao-American College 47-18, No. 8 Road Construction 9-68); 8 resultados (7 de 6 a 14/06 e um sem data) são inferidos pela RSSSF ("Inferred Results"); o Prime Minister's Office ganhou a repescagem do Trio FC (sem placar).
- nenhuma outra fonte tem os jogos; a tabela da Wikipédia (copiada da RSSSF) troca os gols do Bank (16-33; a RSSSF 35-16, que os jogos confirmam).
- a lista da RSSSF põe o mesmo clube na frente nos jogos de 28 pares, e nenhuma outra fonte dá o mando (Bank of Laos x ?; Bank of Laos x ?; Lao Army x ?; Lao Army x ?; Lao Army x ?; Lao Army x ?; Lao Army x ?; Lao Police x ?; Lao Police x ?; Lao Police x ?; Lao Police x ?; Lao-American College x ?; Lao-American College x ?; Lao-American College x ?; Lao-American College x ?; National University of Laos x ?; National University of Laos x ?; Vientiane FC x ?; Vientiane FC x ?; Vientiane FC x ?; Vientiane FC x ?; Vientiane FC x ?; Vientiane FC x ?; Yotha x ?; Yotha x ?; Yotha x ?; Yotha x ?; Yotha x ?): fica a ordem da RSSSF.
- correção na página da RSSSF: a nota do jogo dado National University awd Na Video (13/02, "[awarded 0-3, University dns]") continua na linha de baixo, na coluna da direita do Vientiane FC 2-2 MCTPC: juntada na linha do jogo dado.
- sem artilheiro (não há duas fontes que se conferem, D-75): só a RSSSF (laos05: "Topscorer: 24 Vongsackda Chansavang (Lao Journalists' Association)").
- 7 jogo(s) com só o intervalo de datas na RSSSF ("[Jan 5,6]"): sem data, com a nota "data entre ..." (D-228).
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Bank of Laos: (20, 9, 6, 5, 35, 16) x (20, 9, 6, 5, 16, 33).

### 2005/06

- Formato: pontos corridos (sem a tabela final: só o campeão e parte dos jogos).
- Jogos: RSSSF.
- 12 clubes (a lista "(Known) Participants" da RSSSF: Vientiane FC, MCTPC, Ministry of Public Security, Lao-American College, Army, Bank, National University, Lao Journalists' Association, Vilakone, Kavin College, Prime Minister's Office e Vientiane Province); a RSSSF só tem 9 jogos com placar; o Prime Minister's Office desistiu por volta de 18/05; caiu o Vilakone; a classificação final só tem o campeão.
- sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Yotha (2005-10-01).
- sem placar na RSSSF, fora dos jogos: Lao Police "-" Lao-American College (2005-10-01).
- sem placar na RSSSF, fora dos jogos: Lao Army "-" Bank of Laos (2005-10-02).
- sem placar na RSSSF, fora dos jogos: Ministry of Information and Culture "-" National University of Laos (2005-10-02).
- sem placar na RSSSF, fora dos jogos: Ministry of Information and Culture "-" Kavin College ([Nov 5 or 12?]).
- sem placar na RSSSF, fora dos jogos: Lao Police "-" Vientiane FC ([Nov 6 or 13?]).
- sem placar na RSSSF, fora dos jogos: (desconhecido) "bt" Lao Police ([Nov 5,6]).
- sem placar na RSSSF, fora dos jogos: (desconhecido) "bt" Prime Minister's Office ([Nov 5,6]).
- sem placar na RSSSF, fora dos jogos: Lao Army "-" Lao-American College ([Jan 14?]).
- sem placar na RSSSF, fora dos jogos: Lao Army "-" Prime Minister's Office (2006-01-22).
- sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Lao-American College (2006-04-27).
- sem placar na RSSSF, fora dos jogos: Lao Army "-" Kavin College (2006-04-29).
- sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Lao Army (2006-06-07).
- 4 jogo(s) com o dia marcado como incerto na RSSSF ("[Oct 23?]"): fica o dia, com a nota (D-246).

### 2006/07

- Formato: pontos corridos (sem a tabela final: só o campeão e parte dos jogos).
- Jogos: RSSSF.
- 10 clubes no começo; o Kavin College e a Vientiane Province desistiram ou foram excluídos ("the league is played with 8 clubs"); a RSSSF só tem 13 jogos com placar, o topo da tabela depois de 11 e de 12 rodadas (o Lao-American College campeão, o Vientiane FC em 2º, 7 pontos atrás, com duas rodadas por jogar) e os dois últimos da tabela final (Ministry of Public Security 7º, à repescagem, e National University 8º, "Relegated", em tabelas_publicadas; "possibly not held as top level extended to 10 clubs").
- sem placar na RSSSF, fora dos jogos: Lao-American College "-" Kavin College (2006-12-09).
- sem placar na RSSSF, fora dos jogos: Lao Army "-" Bank of Laos (2006-12-09).
- sem placar na RSSSF, fora dos jogos: Vientiane FC "-" National University of Laos (2006-12-10).
- sem placar na RSSSF, fora dos jogos: Yotha "-" Vientiane Province (2006-12-10).
- sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Lao Army (2007-03-24).
- sem placar na RSSSF, fora dos jogos: Yotha "-" Bank of Laos (2007-03-24).

### 2008

- Formato: pontos corridos (sem a tabela final: só o campeão e parte dos jogos).
- Jogos: RSSSF.
- a "League 2008" (página "Laos 2007/08" da RSSSF), de janeiro a junho de 2008, com 10 clubes; a RSSSF só tem 11 jogos com placar (3 deles da 2ª rodada sem o adversário certo, "MIC/Ezra", fora) e a tabela depois da 3ª rodada (em tabelas_publicadas); a classificação final só tem o campeão ("Army", o Lao Army, decisão do Guilherme de 23/12/2026).
- sem placar na RSSSF, fora dos jogos: Lao Army "1-0" MIC/Ezra ([Jan 12,13]).
- sem placar na RSSSF, fora dos jogos: Lao-American College "1-0" Banks/MIC/Ezra ([Jan 12,13]).
- sem placar na RSSSF, fora dos jogos: Moon the Night "1-0" Banks/MIC/Ezra ([Jan 12,13]).
- sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Ministry of Information and Culture (2008-01-20).
- sem placar na RSSSF, fora dos jogos: Moon the Night "-" National University of Laos ([tba]).
- sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Yotha (2008-06-15).
- 4 jogo(s) com só o intervalo de datas na RSSSF ("[Jan 5,6]"): sem data, com a nota "data entre ..." (D-228).

### 2010

- Formato: pontos corridos, 8 clubes (só a ordem final, os números do campeão e parte dos jogos).
- Jogos: RSSSF.
- 8 clubes, dois turnos (14 rodadas); a RSSSF tem as rodadas 1 a 4, um jogo da 5ª e um da 14ª, a tabela de 28/05 depois de 10 rodadas ("2 mores losses than wins; total goal difference +10", em tabelas_publicadas) e a ordem final ("Final Ranking") com os números só do campeão (14 jogos, 9-2-3, 29 pontos, sem os gols); caiu o City Copy Centre.
- sem placar na RSSSF, fora dos jogos: Ezra "-" Yotha (2010-03-27).
- sem placar na RSSSF, fora dos jogos: Lao Police "-" City Copy Centre (2010-03-27).
- sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Bank of Laos (2010-03-28).
- sem placar na RSSSF, fora dos jogos: Ezra "-" Lao Police (2010-04-03).
- sem placar na RSSSF, fora dos jogos: Lao-American College "-" Yotha (2010-04-03).
- sem placar na RSSSF, fora dos jogos: Vientiane FC "-" City Copy Centre (2010-04-04).
- sem placar na RSSSF, fora dos jogos: Lao Army "-" Bank of Laos (2010-04-04).
- sem placar na RSSSF, fora dos jogos: Bank of Laos "-" City Copy Centre (2010-04-10).
- sem placar na RSSSF, fora dos jogos: Lao Army "-" Yotha (2010-04-10).
- sem placar na RSSSF, fora dos jogos: Lao-American College "-" Lao Police (2010-04-11).
- sem placar na RSSSF, fora dos jogos: Vientiane FC "-" Ezra (2010-04-11).
- sem artilheiro (não há duas fontes que se conferem, D-75): só a RSSSF (laos2010: "Topscorer: 17 Lamnao Singto (MPWT)").

### 2011

- Formato: pontos corridos, 10 clubes (tabela sem os gols e parte dos jogos).
- Jogos: RSSSF.
- 10 clubes, dois turnos; a RSSSF tem a tabela final sem os gols (só o saldo do Ezra, +55, e do Army, +36, empatados em pontos) e 11 jogos com placar.
- sem placar na RSSSF, fora dos jogos: Bank of Laos "-" Vientiane FC (2011-03-26).
- sem placar na RSSSF, fora dos jogos: Lao Police "-" Lao-American College (2011-03-26).
- sem placar na RSSSF, fora dos jogos: Lanexang United "-" Lao Army (2011-03-27).
- sem placar na RSSSF, fora dos jogos: Eastern Star (Laos) "-" Yotha (2011-03-27).
- sem placar na RSSSF, fora dos jogos: Bank of Laos "-" Lanexang United (2011-04-02).
- sem placar na RSSSF, fora dos jogos: Yotha "-" Vientiane FC (2011-04-02).
- sem placar na RSSSF, fora dos jogos: Eastern Star (Laos) "-" Lao Army (2011-04-03).
- sem placar na RSSSF, fora dos jogos: Lao-American College "-" Pheuanphatthana (2011-04-03).
- sem placar na RSSSF, fora dos jogos: Lao Police "-" Lao Army (2011-05-01).
- sem placar na RSSSF, fora dos jogos: Lao Police "-" Ezra.
- sem placar na RSSSF, fora dos jogos: Lao-American College "-" Yotha (2011-06-18).
- sem placar na RSSSF, fora dos jogos: Lao Army "-" Vientiane FC (2011-06-18).
- 1 jogo(s) com o dia marcado como incerto na RSSSF ("[Oct 23?]"): fica o dia, com a nota (D-246).

### 2012

- Formato: pontos corridos, 10 clubes (jogos incompletos).
- Jogos: RSSSF.
- 10 clubes, dois turnos; a RSSSF tem a tabela final publicada ("Reported Final Table", "total goal difference -12") e só 8 jogos.
- Wikipédia: 10 linhas da tabela iguais às da RSSSF.

### 2013

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o ogol dá Hoang Anh Attapeu 2-1 Eastern Star (a RSSSF 6-2) e Lao Police 10-0 Pheuanphatthana (a RSSSF 19-3), os dois em 12/06; com os placares da RSSSF a tabela dela fecha; fica a RSSSF.
- SHB Vientiane 1-0 Hoang Anh Attapeu (2013-05-05): mando do ogol (a lista da RSSSF põe o mesmo clube na frente nos dois jogos do par).
- ogol: 56 jogos; 53 placares iguais, 2 diferentes, 1 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 2 datas diferentes.
- Wikipédia: 8 linhas da tabela iguais às da RSSSF.
- Diferenças: 2013-06-12 Hoang Anh Attapeu 6-2 Eastern Star (Laos) (ogol 2-1); 2013-06-12 Lao Police 19-3 Pheuanphatthana (ogol 10-0).

### 2014

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o ogol dá outro placar em 6 jogos, não tem 2 e dá outras datas em 55 (quase sempre um dia antes); a tabela da Wikipédia tem um gol a mais ou a menos em 4 clubes; com os placares da RSSSF a tabela dela fecha; fica a RSSSF; o SHB Champasak x Hoang Anh Attapeu de 27/04 foi abandonado com 0-0 e jogado de novo em 08/05 (0-3, "replay").
- sem placar na RSSSF, fora dos jogos: SHB Vientiane "abd" Hoang Anh Attapeu (2014-04-27) [abandoned at 0-0].
- a lista da RSSSF põe o mesmo clube na frente nos jogos de 1 pares, e nenhuma outra fonte dá o mando (Hoang Anh Attapeu x ?): fica a ordem da RSSSF.
- 1 jogo(s) com o dia marcado como incerto na RSSSF ("[Oct 23?]"): fica o dia, com a nota (D-246).
- ogol: 90 jogos; 81 placares iguais, 6 diferentes, 1 com o mando trocado, 2 jogos da RSSSF sem par no ogol; 55 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.
- Diferenças: 2014-03-09 FC Chanthabouly 2-1 SHB Vientiane (ogol 4-1); 2014-04-27 Savan United 1-3 FC Chanthabouly (ogol 3-1); 2014-05-03 Yotha 1-5 SHB Vientiane (ogol 0-5); 2014-05-11 Lanexang United 5-1 Yotha (ogol 5-0); 2014-05-11 SHB Vientiane 4-1 Savan United (ogol 4-0); 2014-06-01 FC Chanthabouly 2-0 Lao Police (ogol 0-2); tabela RSSSF x Wikipédia, Lao Police: (18, 10, 3, 5, 45, 24) x (18, 10, 3, 5, 45, 25); tabela RSSSF x Wikipédia, Lanexang United: (18, 10, 3, 5, 28, 23) x (18, 10, 3, 5, 28, 22); tabela RSSSF x Wikipédia, Ezra: (18, 8, 3, 7, 30, 31) x (18, 8, 3, 7, 31, 31); tabela RSSSF x Wikipédia, Yotha: (18, 3, 1, 14, 28, 72) x (18, 3, 1, 14, 28, 73).

### 2015

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- o ogol dá ao IDSEA Champasak United o nome do SHB Vientiane (os 20 jogos dele e 4 do SHB ficam sem par) e outro placar em 3 jogos; a tabela da Wikipédia tem um gol a mais no SHB Vientiane e no EDL; com os placares da RSSSF a tabela dela fecha; fica a RSSSF; Lao Toyota e Lanexang United empataram em pontos (48), e o título foi pelo confronto direto ("[2 1 1 0 3-1 4]", RSSSF).
- Savan United 2-1 Eastern Star (Laos) (2015-05-24): mando do ogol (a lista da RSSSF põe o mesmo clube na frente nos dois jogos do par).
- FC Chanthabouly 3-1 EDL (2015-06-24): mando do ogol (a lista da RSSSF põe o mesmo clube na frente nos dois jogos do par).
- a lista da RSSSF põe o mesmo clube na frente nos jogos de 1 pares, e nenhuma outra fonte dá o mando (Lanexang United x ?): fica a ordem da RSSSF.
- sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2015 Lao Premier League: Kazuo Homma, Lao Toyota, 17); o transfermarkt não tem a lista.
- ogol: 110 jogos; 77 placares iguais, 3 diferentes, 6 com o mando trocado, 24 jogos da RSSSF sem par no ogol; 6 datas diferentes.
- Wikipédia: 9 linhas da tabela iguais às da RSSSF.
- Diferenças: 2015-09-16 EDL 5-0 Ezra (ogol 3-0); 2015-09-20 EDL 3-3 Hoang Anh Attapeu (ogol 0-4); 2015-10-04 EDL 0-0 Savan United (ogol, com o mando trocado: Savan United 1-1 EDL); 2015-10-18 Eastern Star (Laos) 0-0 Savan United (ogol 0-6); tabela RSSSF x Wikipédia, SHB Vientiane: (20, 13, 5, 2, 50, 23) x (20, 13, 5, 2, 51, 23); tabela RSSSF x Wikipédia, EDL: (20, 5, 9, 6, 30, 41) x (20, 5, 9, 6, 31, 42).

### 2016

- Formato: pontos corridos, 14 clubes.
- Jogos: RSSSF.
- o ogol não tem jogos; a tabela da Wikipédia dá 60-83 de gols ao IDSEA Champasak United (a RSSSF 19-60, que os jogos confirmam).
- sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2016 Lao Premier League: Abu Kamara, 19); o transfermarkt não tem a lista.
- Wikipédia: 13 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, Champasak Avenir: (26, 2, 8, 16, 19, 60) x (26, 2, 8, 16, 60, 83).

### 2017

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- nove clubes, entre eles o campeão de 2016, Lanexang United, desistiram antes do começo pelo escândalo de manipulação de resultados; 8 clubes, dois turnos.
- a tabela da Wikipédia dá 46-10 ao Lao Toyota e 21-31 ao Vientiane United (a RSSSF 48-12 e 21-39, que os jogos da RSSSF e do ogol confirmam); o Police x TIP Savan de 01/07 foi abandonado ("at 1-1?") e jogado de novo em 02/08 (3-2, "replay").
- sem placar na RSSSF, fora dos jogos: Lao Police "abd" TIP Savan (2017-07-01) [abandoned (at 1-1?) in second half].
- ogol: 56 jogos; 54 placares iguais, 0 diferentes, 2 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela RSSSF x Wikipédia, FC Chanthabouly: (14, 12, 1, 1, 48, 12) x (14, 12, 1, 1, 46, 10); tabela RSSSF x Wikipédia, Vientiane United: (14, 3, 1, 10, 21, 39) x (14, 3, 1, 10, 21, 31).

### 2018

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o Luang Prabang United 2-2 Police (17/05, "postponed from Mar 11 due to crash Police bus on way to Luang Prabang on Mar 8", RSSSF) e o Lao Army 3-2 Police (09/05) o ogol dá em 10/03, sem par na conferência.
- correção na página da RSSSF: a nota do Luang Prabang United 2-2 Police (17/05, adiado de 11/03) continua em duas linhas, a última na linha do título da 4ª rodada: juntada na linha do jogo.
- ogol: 56 jogos; 54 placares iguais, 0 diferentes, 0 com o mando trocado, 2 jogos da RSSSF sem par no ogol; 33 datas diferentes.
- Wikipédia: 8 linhas da tabela iguais às da RSSSF.

### 2019

- Formato: pontos corridos, 6 clubes, três turnos.
- Jogos: RSSSF.
- 6 clubes, três turnos (15 rodadas).
- o Young Elephant x Lao Army de 17/08 foi interrompido pela chuva aos 81 minutos, com 3-1, e os 9 minutos restantes foram jogados em 18/08 (4-1, o placar final, como a RSSSF e o ogol); o ogol dá 4 jogos do Lao Toyota de março a maio, e a RSSSF de junho a julho (adiados, ao que parece), sem par na conferência.
- ogol: 45 jogos; 41 placares iguais, 0 diferentes, 0 com o mando trocado, 4 jogos da RSSSF sem par no ogol; 10 datas diferentes.
- Matriz da Wikipédia: 10 casas; 10 iguais aos jogos da RSSSF, 0 sem igual.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.

### 2020

- Formato: pontos corridos, 7 clubes.
- Jogos: RSSSF.
- sem artilheiro (não há duas fontes que se conferem, D-75): a Wikipédia (2020 Lao League 1) dá o Keoviengphet Liththideth com 10 e o transfermarkt (saison_id 2019) dá o Laércio (Lao Toyota) e o Keoviengphet Lithideth (Master 7) com 12.
- ogol: 42 jogos; 42 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 17 datas diferentes.
- Matriz da Wikipédia: 42 casas; 42 iguais aos jogos da RSSSF, 0 sem igual.
- Wikipédia: 7 linhas da tabela iguais às da RSSSF.

### 2021

- Formato: pontos corridos, 5 clubes (abandonada depois de 3 rodadas).
- Jogos: RSSSF.
- abandonada pela covid-19 depois de 3 rodadas, sem campeão; a classificação é a tabela do abandono ("Table at abandonment", 6 jogos; 4 jogos da 3ª rodada não foram jogados).
- sem placar na RSSSF, fora dos jogos: FC Chanthabouly "-" Ezra ([not played]).
- sem placar na RSSSF, fora dos jogos: Lao Army "-" Young Elephant ([not played]).
- sem placar na RSSSF, fora dos jogos: Viengchanh "-" Ezra ([not played]).
- sem placar na RSSSF, fora dos jogos: Young Elephant "-" FC Chanthabouly ([not played]).

### 2022

- Formato: pontos corridos, 7 clubes, três turnos.
- Jogos: RSSSF.
- 7 clubes, três turnos (21 rodadas).
- o ogol não tem jogos; a tabela da Wikipédia ("update=20 August 2022") tem outros gols em todos os 7 clubes, com as mesmas vitórias, empates e derrotas; com os placares da RSSSF a tabela dela fecha; fica a RSSSF, menos o Master 7 x Ezra de 17/08/2022, 2-2 pelo transfermarkt e pelo Soccerway (a RSSSF 1-1): a tabela da RSSSF fica com um gol pró e um contra a menos no Master 7 (36-22) e no Ezra (28-24) (LAO1-003).
- Master 7 x Ezra: corrigido: 2-2 pelo transfermarkt (gesamtspielplan LAO1 2021, "Master 7 FC 2-2 Ezra FC") e pelo Soccerway ("BIS 2-2 Ezra", 17/08/2022); a RSSSF dá 1-1 (e a tabela dela fecha com o 1-1).
- correção na página da RSSSF: o índice do topo da página escreve "LFF Lao Ford Cup Cup 2022" ("Cup" repetido) e o título da copa é "LFF Lao Ford Cup 2022": sem a correção, os jogos da copa entravam na liga.
- correção na página da RSSSF: "Rouund 17" é a 17ª rodada.
- Wikipédia: 0 linhas da tabela iguais às da RSSSF.
- Diferenças: tabela, Master 7: RSSSF {'jogos': 18, 'vitorias': 9, 'empates': 6, 'derrotas': 3, 'gols_pro': 36, 'gols_contra': 22}, jogos {'jogos': 18, 'vitorias': 9, 'empates': 6, 'derrotas': 3, 'gols_pro': 37, 'gols_contra': 23}; tabela, Ezra: RSSSF {'jogos': 18, 'vitorias': 8, 'empates': 5, 'derrotas': 5, 'gols_pro': 28, 'gols_contra': 24}, jogos {'jogos': 18, 'vitorias': 8, 'empates': 5, 'derrotas': 5, 'gols_pro': 29, 'gols_contra': 25}; tabela RSSSF x Wikipédia, Young Elephant: (18, 13, 5, 0, 44, 12) x (18, 13, 5, 0, 41, 9); tabela RSSSF x Wikipédia, Master 7: (18, 9, 6, 3, 36, 22) x (18, 9, 6, 3, 31, 17); tabela RSSSF x Wikipédia, Ezra: (18, 8, 5, 5, 28, 24) x (18, 8, 5, 5, 25, 21); tabela RSSSF x Wikipédia, Luang Prabang FC: (18, 5, 4, 9, 27, 31) x (18, 5, 4, 9, 21, 25); tabela RSSSF x Wikipédia, Lao Army: (18, 5, 4, 9, 19, 25) x (18, 5, 4, 9, 15, 21); tabela RSSSF x Wikipédia, Viengchanh: (18, 3, 6, 9, 20, 47) x (18, 3, 6, 9, 17, 44); tabela RSSSF x Wikipédia, Champasak Avenir: (18, 3, 4, 11, 23, 36) x (18, 3, 4, 11, 21, 34).
- Artilheiro: Keoviengphet Liththideth (Master 7), 15.

### 2023

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- correção na página da RSSSF: a 14ª rodada (a última) foi em 2 de julho, e não em 2 de abril ("Round 14 [Apr 2]"; com 2 de abril o Namtha United e o Champasak jogavam duas vezes no mesmo dia, também na 6ª rodada): o artigo da temporada na Wikipédia ("Viengchanh 0–18 Luang Prabang (2 July 2023)") e os do Luang Prabang FC e do Mazda GB ("On 2 July 2023, Luang Prabang defeated Viengchanh FC 18–0"); o ogol copia o 2 de abril.
- ogol: 56 jogos; 52 placares iguais, 0 diferentes, 0 com o mando trocado, 4 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 8 linhas da tabela iguais às da RSSSF.
- Artilheiro: Rafinha (Master 7), 18.

### 2024/25

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o ogol dá outro placar em 10 jogos (6 deles 0-0, que parecem jogos sem o placar lançado, e o Ezra 12-0 Viengchanh de 03/11 invertido); a tabela da Wikipédia tem outros gols no Lao Army e no Namtha United; com os placares da RSSSF a tabela dela fecha; fica a RSSSF.
- ogol: 56 jogos; 46 placares iguais, 10 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.
- Diferenças: 2024-09-21 Viengchanh 1-1 Lao Army (ogol 0-0); 2024-10-02 Young Elephant 3-0 Champasak Avenir (ogol 0-0); 2024-11-06 Namtha United 1-2 Luang Prabang FC (ogol 2-2); 2024-10-05 Young Elephant 6-2 Lao Army (ogol 3-0); 2024-10-20 Viengchanh 0-5 Master 7 (ogol 0-0); 2024-11-03 Ezra 12-0 Viengchanh (ogol 0-12); 2025-02-01 Viengchanh 1-6 Luang Prabang FC (ogol 1-2); 2025-02-02 Young Elephant 0-1 Ezra (ogol 0-0); 2025-02-08 Ezra 1-1 Master 7 (ogol 0-1); 2025-02-08 Champasak Avenir 0-3 Young Elephant (ogol 0-0); tabela RSSSF x Wikipédia, Lao Army: (14, 5, 1, 8, 28, 38) x (14, 5, 1, 8, 27, 32); tabela RSSSF x Wikipédia, Namtha United: (14, 3, 3, 8, 23, 24) x (14, 3, 3, 8, 24, 30).
- Artilheiro: Takumu Nishihara (Young Elephant), 26.

### 2025/26

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o Master 7 joga como BIS Master ("Master 7 FC were renamed BIS Master FC", RSSSF); o transfermarkt dá um id novo ao BIS Master e a Wikipédia en ("BIS Football Club") dá "founded 2025", mas também "formerly known as Master": fica o mesmo clube (LAO1-005).
- o ogol não tem o Savannakhet FC 0-4 Lao Army de 14/02/2026; a matriz da Wikipédia dá Master 7 1-2 Namtha United (a RSSSF e o ogol 0-2); a tabela da Wikipédia tem um gol a mais ou a menos em 4 clubes; com os placares da RSSSF a tabela dela fecha; fica a RSSSF.
- Champasak Avenir x Master 7: corrigido: data 18/01/2026 pelo ogol ("2026-01-18"), pelo transfermarkt e pelo Soccerway ("Round 10", 18/01/2026 15:30); a RSSSF dá 17/01.
- Viengchanh x Luang Prabang FC: corrigido: data 18/01/2026 pelo ogol ("2026-01-18"), pelo transfermarkt e pelo Soccerway ("Round 10", 18/01/2026 15:30); a RSSSF dá 17/01.
- Savannakhet FC x Young Elephant: corrigido: data 18/01/2026 pelo ogol ("2026-01-18"), pelo transfermarkt e pelo Soccerway ("Round 10", 18/01/2026 15:30); a RSSSF dá 17/01.
- ogol: 89 jogos; 89 placares iguais, 0 diferentes, 0 com o mando trocado, 1 jogos da RSSSF sem par no ogol; 2 datas diferentes.
- Matriz da Wikipédia: 72 casas; 71 iguais aos jogos da RSSSF, 1 sem igual.
- Wikipédia: 6 linhas da tabela iguais às da RSSSF.
- Diferenças: matriz da Wikipédia Master 7 1-2 Namtha United sem igual na RSSSF (0-2); tabela RSSSF x Wikipédia, Champasak Avenir: (18, 8, 4, 6, 34, 20) x (18, 8, 4, 6, 34, 19); tabela RSSSF x Wikipédia, Lao Army: (18, 8, 3, 7, 25, 32) x (18, 8, 3, 7, 24, 32); tabela RSSSF x Wikipédia, Luang Prabang FC: (18, 5, 5, 8, 26, 30) x (18, 5, 5, 8, 25, 30); tabela RSSSF x Wikipédia, Savannakhet FC: (18, 0, 1, 17, 10, 86) x (18, 0, 1, 17, 10, 85).
- Artilheiro: Koki Narita (Ezra), 22.
