# Campeonato Zimbabuense (`zim-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/zim-1/pacote/`, do código `coleta/zim-1/` e do relatório `docs/coleta/zim-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 62, de 1962 a 2026; 24 sem jogos.
- **Jogos:** 6611 (6595 com placar); **gols:** 14560; **gols com autor:** 2890 (20%); **cartões:** 0.
- **Clubes:** 114; **artilheiros:** 6 edições com artilheiro (6 linhas, com empates).
- **Classificação final:** 62 edições; **tabelas publicadas guardadas para conferência:** 574 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional do Zimbábue (Premier Soccer League) e, antes da independência, da Rodésia (Rhodesia National Football League), de 1962 a 2026, como a lista de campeões da RSSSF: 62 campeões, 18 da era da Rodésia (1962 a 1979). 2020 (não disputado, pela Covid-19) fica de fora. Em 1962, 1966, 1973 e 1979, a final entre os campeões das zonas ou das ligas.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Zimbábue (e da Rodésia) (zim-1): de 1962 a 2026, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o campeonato nacional
desde a Rhodesia National Football League de 1962 (Castle League, RNFL, NPSL, Premier Soccer League), como a lista da
RSSSF (tablesz/zimbchamp.html, "Number of Titles (62; 44 since independence, 18 before)") e a Wikipédia en ("List of
Zimbabwean football champions"): 62 edições, todas com campeão. Decisões do Guilherme (23/12, opção A):
- a era da Rodésia (1962 a 1979, 18 edições) entra: a liga de hoje sucede direto a de 1962 e a contagem de títulos a
  inclui (como a Zâmbia com a Rodésia do Norte);
- 2026 entra: é de ano civil e acabou em 25/11/2026 (Hardrock FC campeão);
- as edições da Rodésia decididas em final entre zonas ou ligas (1962, 1966, 1973 e 1979) entram com a fase nacional (a
  final ou o playoff, com os jogos) e, em 1973, também com a tabela da Castle League (uma liga nacional inteira) como 1ª
  fase; os topos parciais das zonas de 1966 vão só na observação;
- vice de 1973: o Highlanders, que perdeu a final dos campeões (como a Wikipédia en e pt);
- identidade Chibuku / Black Aces / State House Tornados pela RSSSF: o Chibuku (1975) e o Black Aces (1992) são o mesmo
  clube ("Black Aces (Harare) [includes Chibuku]"); o State House Tornados (1967) é outro;
- 1966: St Pauls campeão (a RSSSF e a Wikipédia en, com o playoff na página), com nota (as Wikipédias fr e pt dão o
  Dynamos, sem fonte);
- as competições de transição de 1999 (o Madison Trophy 1999 e a "Transitional Competition 1999/2000") ficam de fora.
Ficam de fora também 2020 (não disputado, pela Covid-19), a liga da Rodésia e Niassalândia de 1961 (abortada), as ligas
locais de antes de 1962, a South Zone Soccer League (a liga paralela do Highlanders depois de 1976), as copas e as
divisões de baixo.

Temporadas: ano civil, menos 1998/99 (de agosto de 1998 a meados de 1999) e 2021/22 (de novembro de 2021 a 2022). A
página de 2000 tem o título "1999/2000", mas a lista e a Wikipédia chamam a liga de "2000" (de fevereiro a dezembro).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (zimb62 ... zimb99, zimb00 ... zimb09, zimb2010 ...
zimb2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da liga ("National
Premier Soccer League 2002", "Premier Soccer League 2021/22"); linha final None: a copa ou outra competição
(FIM_PADRAO). O ogol ("Liga do Zimbabué") tem os jogos de 2008 a 2019 e de 2023 a 2026: 2ª fonte (data e placar),
casado em outras_fontes.
```

**Edições:** 62, de 1962 a 2026, como a lista de campeões da RSSSF (`zimbchamp.html`, "Number of Titles (62; 44 since independence, 18 before)") e a Wikipédia en ("List of Zimbabwean football champions"): todas com campeão. Temporadas: ano civil, menos 1998/99 e 2021/22. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1962 a 1998/99 só o campeão, o topo da tabela, a tabela final ou parte dos jogos; 2000 e 2001 com parte dos jogos; a temporada inteira de 2002 em diante); ogol (Liga do Zimbabué: os jogos de 2008 a 2019 e de 2023 a 2026, para conferir data e placar); Wikipédia em inglês (a lista de campeões e vices, 2ª fonte, a de artilheiros e as tabelas dos artigos de temporada de 2012 em diante, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas; as franquias vendidas são clubes diferentes. Regras em `coleta/zim-1/clubes_zim.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória nos anos antigos). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 23.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (39): 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998/99, 2000, 2001.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 8 | 3 | 33% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 4 | 25% | 0% | 25% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 2 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 124 | 82% | 0% | 31% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 2345 | 99% | 0% | 99% | 0% | 0% | 0% | 41% | 0.0 |
| 2010s | 10 | 2602 | 100% | 0% | 100% | 0% | 0% | 0% | 8% | 0.0 |
| 2020s | 5 | 1531 | 100% | 0% | 100% | 0% | 0% | 0% | 2% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1962 a 1963: 2 clubes
- 1964 a 1965: 1 clubes
- 1966: 2 clubes
- 1967 a 1970: 1 clubes
- 1971: 12 clubes
- 1972: 1 clubes
- 1973: 13 clubes
- 1974 a 1975: 1 clubes
- 1976: 10 clubes
- 1977 a 1978: 1 clubes
- 1979: 2 clubes
- 1980: 12 clubes
- 1981 a 1982: 1 clubes
- 1983 a 1986: 3 clubes
- 1987: 2 clubes
- 1988: 4 clubes
- 1989 a 1990: 3 clubes
- 1991: 2 clubes
- 1992: 14 clubes
- 1993 a 1998/99: 16 clubes
- 2000: 20 clubes
- 2001 a 2002: 16 clubes
- 2003: 14 clubes
- 2004 a 2016: 16 clubes
- 2017 a 2026: 18 clubes

**Pontos por vitória:**

- 1962 a 1993: 2
- 1994 a 2026: 3

**Nome oficial:**

- 1962 a 1979: Rhodesia National Football League
- 1980 a 1992: National Professional Soccer League
- 1993 a 2009: National Premier Soccer League
- 2010 a 2026: Premier Soccer League

**Formato** (fases na ordem, do edicoes.csv):

- 1962: mata-mata
- 1963: sem jogos (só o campeão e o vice)
- 1964 a 1965: sem jogos (só o campeão)
- 1966: mata-mata
- 1967 a 1970: sem jogos (só o campeão)
- 1971: sem jogos (só a tabela final)
- 1972: sem jogos (só o campeão)
- 1973: jogos incompletos (só os resultados que a página traz)
- 1974 a 1975: sem jogos (só o campeão)
- 1976: jogos incompletos (só os resultados que a página traz)
- 1977 a 1978: sem jogos (só o campeão)
- 1979: mata-mata
- 1980: jogos incompletos (só os resultados que a página traz)
- 1981 a 1982: sem jogos (só o campeão)
- 1983: jogos incompletos (só os resultados que a página traz)
- 1984 a 1990: sem jogos (só a classificação incompleta)
- 1991: jogos incompletos (só os resultados que a página traz)
- 1992 a 1993: sem jogos (só a tabela final)
- 1994 a 2001: jogos incompletos (só os resultados que a página traz)
- 2002 a 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 44 edições
- lista de campeões da RSSSF: 15 edições
- calculada com os jogos que a página traz: 3 edições

**Observações das edições:**

- 1962: só a final do campeonato (Bulawayo Rovers 1-0 Salisbury City, em 14/10); a página traz também dois resultados soltos da National League de março (Salisbury City 4-1 Wankie e Cam and Motor Mine 1-4 Salisbury United), que ficam de fora (decisão do Guilherme: só a fase nacional)
- 1963: a página só traz o campeão (Dynamos) e o vice (Salisbury Callies)
- 1964: a RSSSF não tem página da temporada: só o campeão, da lista
- 1965: a RSSSF não tem página da temporada: só o campeão, da lista
- 1966: só o playoff do título entre os campeões das zonas (St Pauls 5-4 no agregado sobre o Bulawayo Rovers); a página só traz o topo das duas zonas, que fica aqui: Northern Zone (9 clubes da região de Salisbury) 1.St Pauls 16 jogos 25 pts, 2.Salisbury Callies 21, 3.B.S.A.P. 21, 4.Mangula 21; Southern Zone (11 clubes da região de Bulawayo) 1.Bulawayo Rovers 19 jogos 35 pts, 2.Wankie 28, 3.Bulawayo Postals 26, 4.Bulawayo Mashona 21 (18 jogos)
- 1967: a RSSSF não tem página da temporada: só o campeão, da lista
- 1968: a RSSSF não tem página da liga (o link da lista vai para a copa de 1968): só o campeão, da lista
- 1969: a RSSSF não tem página da temporada: só o campeão, da lista
- 1970: a RSSSF não tem página da temporada: só o campeão, da lista
- 1971: a página só traz a tabela final da Castle League; os dois resultados da Southern League (outra liga) ficam de fora
- 1972: a RSSSF não tem página da temporada: só o campeão, da lista
- 1973: a Castle League (tabela final, sem jogos) e a final "Champion of Champions" em ida e volta contra o vencedor da Southern League (Metal Box 4-1 e 1-2 Highlanders); o Highlanders, finalista, é o vice (decisão do Guilherme); o 2º da Castle League foi o Bulawayo Sables
- 1974: a RSSSF não tem página da temporada: só o campeão, da lista
- 1975: a RSSSF não tem página da temporada: só o campeão, da lista
- 1976: a página só traz um jogo (18ª rodada) e a tabela final; os jogos que faltavam não foram disputados por já não valerem nada ("remaining matches apparently not played due to irrelevance"); depois da temporada o Highlanders saiu da RNFL e fundou a South Zone Soccer League (fora do escopo)
- 1977: a RSSSF não tem página da temporada: só o campeão, da lista
- 1978: a RSSSF não tem página da temporada: só o campeão, da lista
- 1979: só a final entre os campeões da Northern League (CAPS United) e da Southern League (Zimbabwe Saints): CAPS United 2-1
- 1980: a página só traz um jogo (Dynamos 2-0 Risco) e a tabela final publicada pelo The Herald (24/11/1980)
- 1981: a página só traz o campeão: "Dynamos won the championship finishing with an unbeaten run of 20 matches; Rio Tinto and CAPS United were far behind"
- 1982: a RSSSF não tem página da temporada: só o campeão, da lista
- 1983: a página só traz um jogo e os três primeiros (Dynamos e Rio Tinto com 36 pontos, o Dynamos pelo saldo; Gweru United com 30)
- 1984: a página só traz o 1º (Black Rhinos), o 2º (Karls United, o Arcadia United com o nome do patrocinador) e o 4º (Gweru United)
- 1985: a página só traz os três primeiros (Dynamos, Highlanders e CAPS United)
- 1986: a página só traz os três primeiros (Dynamos, CAPS United e Zimbabwe Saints)
- 1987: a página só traz o 1º (Black Rhinos) e o 2º (Dynamos), depois o Highlanders e o CAPS United sem posição, e o rebaixado (Wankie)
- 1988: a página só traz os quatro primeiros (Zimbabwe Saints, Dynamos, Black Rhinos e Tornadoes)
- 1989: a página só traz os três primeiros da tabela final (Dynamos, Zimbabwe Saints e Blue Line Aces, o Black Aces) e uma tabela de junho, fora da classificação
- 1990: a página só traz os três primeiros (Highlanders; CAPS United e Dynamos empatados com 30 pontos)
- 1991: a página só traz dois jogos, uma tabela de setembro (fora da classificação) e o campeão (Dynamos, "2 points ahead of Black Rhinos"; "Tanganda were also reported to have finished runners-up")
- 1992: a página só traz a tabela final; ninguém caiu (a liga passou a 16 clubes com a criação da Premier Soccer League)
- 1993: a página só traz a tabela final (a do site oficial da PSL)
- 1996: a tabela depois da 23ª rodada fica fora da classificação
- 1998/99: de agosto de 1998 a maio de 1999; o Madison Trophy 1999, a competição de transição do 2º semestre de 1999, fica de fora
- 2000: a página tem o título "1999/2000" (a lista e a Wikipédia: "2000"); a "Transitional Competition 1999/2000", regional, fica de fora; 20 clubes e 6 rebaixados

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Dynamos de Harare: 21
- Highlanders de Bulawayo: 7
- CAPS United: 5
- FC Platinum: 4
- Bulawayo Rovers: 2
- Bulawayo Sables: 2
- Salisbury Sables: 2
- Black Aces de Harare: 2
- Zimbabwe Saints: 2
- Black Rhinos: 2
- St Pauls de Musami: 1
- State House Tornados: 1
- Arcadia United: 1
- Metal Box: 1
- AmaZulu de Bulawayo: 1
- Monomotapa United: 1
- Gunners de Harare: 1
- Motor Action: 1
- Chicken Inn: 1
- Ngezi Platinum Stars: 1
- Simba Bhora: 1
- Scottland FC: 1
- Hardrock FC: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1962 | Bulawayo Rovers | Salisbury City |
| 1963 | Dynamos de Harare | Salisbury Callies |
| 1964 | Bulawayo Rovers | — |
| 1965 | Dynamos de Harare | — |
| 1966 | St Pauls de Musami | Bulawayo Rovers |
| 1967 | State House Tornados | — |
| 1968 | Bulawayo Sables | — |
| 1969 | Bulawayo Sables | — |
| 1970 | Dynamos de Harare | — |
| 1971 | Arcadia United | Mhangura |
| 1972 | Salisbury Sables | — |
| 1973 | Metal Box | Highlanders de Bulawayo |
| 1974 | Salisbury Sables | — |
| 1975 | Black Aces de Harare | — |
| 1976 | Dynamos de Harare | Highlanders de Bulawayo |
| 1977 | Zimbabwe Saints | — |
| 1978 | Dynamos de Harare | — |
| 1979 | CAPS United | Zimbabwe Saints |
| 1980 | Dynamos de Harare | Black Aces de Harare |
| 1981 | Dynamos de Harare | — |
| 1982 | Dynamos de Harare | — |
| 1983 | Dynamos de Harare | Rio Tinto (Zimbábue) |
| 1984 | Black Rhinos | Arcadia United |
| 1985 | Dynamos de Harare | Highlanders de Bulawayo |
| 1986 | Dynamos de Harare | CAPS United |
| 1987 | Black Rhinos | Dynamos de Harare |
| 1988 | Zimbabwe Saints | Dynamos de Harare |
| 1989 | Dynamos de Harare | Zimbabwe Saints |
| 1990 | Highlanders de Bulawayo | CAPS United |
| 1991 | Dynamos de Harare | Black Rhinos |
| 1992 | Black Aces de Harare | CAPS United |
| 1993 | Highlanders de Bulawayo | CAPS United |
| 1994 | Dynamos de Harare | Highlanders de Bulawayo |
| 1995 | Dynamos de Harare | Blackpool de Harare |
| 1996 | CAPS United | Dynamos de Harare |
| 1997 | Dynamos de Harare | CAPS United |
| 1998/99 | Highlanders de Bulawayo | Dynamos de Harare |
| 2000 | Highlanders de Bulawayo | AmaZulu de Bulawayo |
| 2001 | Highlanders de Bulawayo | AmaZulu de Bulawayo |
| 2002 | Highlanders de Bulawayo | Black Rhinos |
| 2003 | AmaZulu de Bulawayo | Highlanders de Bulawayo |
| 2004 | CAPS United | Highlanders de Bulawayo |
| 2005 | CAPS United | Masvingo United |
| 2006 | Highlanders de Bulawayo | Motor Action |
| 2007 | Dynamos de Harare | Highlanders de Bulawayo |
| 2008 | Monomotapa United | Dynamos de Harare |
| 2009 | Gunners de Harare | Dynamos de Harare |
| 2010 | Motor Action | Dynamos de Harare |
| 2011 | Dynamos de Harare | FC Platinum |
| 2012 | Dynamos de Harare | Highlanders de Bulawayo |
| 2013 | Dynamos de Harare | Highlanders de Bulawayo |
| 2014 | Dynamos de Harare | ZPC Kariba |
| 2015 | Chicken Inn | Dynamos de Harare |
| 2016 | CAPS United | FC Platinum |
| 2017 | FC Platinum | Dynamos de Harare |
| 2018 | FC Platinum | Ngezi Platinum Stars |
| 2019 | FC Platinum | Chicken Inn |
| 2021/22 | FC Platinum | Chicken Inn |
| 2023 | Ngezi Platinum Stars | Manica Diamonds |
| 2024 | Simba Bhora | FC Platinum |
| 2025 | Scottland FC | MWOS FC |
| 2026 | Hardrock FC | Scottland FC |

**Rebaixados marcados na classificação:** 107 em 34 edições (só onde a tabela publicada marca a queda); quem mais caiu: Black Rhinos (5), Zimbabwe Saints (4), Hwange (4), Ziscosteel (3), Eiffel Flats (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2001: Eiffel Flats -3
- 2002: Dynamos de Harare -3
- 2003: Dynamos de Harare -3
- 2012: Quelaton -3
- 2016: Mutare City Rovers -3
- 2018: ZPC Kariba -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/zim-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2002 · zimb02:509:** [oficial = (0, 2)] vitória de 2-0 dada ao Sporting Lions ("awarded 0-2"; o jogo foi abandonado com 1-1 aos 74 minutos, com o Lancashire sentado em campo em protesto contra um pênalti), como a tabela final conta

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **1991 · zimb91:19:** tabela de setembro de 1991 (13 ou 14 jogos de 22): não é a final
- **2000 · zimb00:486:** tabela calculada pela RSSSF com os jogos conhecidos ("Table (based on known results)"): não é a final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 10)

- **2008:** O ogol chama o Eastern Lions de "Bantu Rovers" (o clube que comprou a vaga dele em 2009). Eastern Lions x Motor Action (07/12) fica sem par no ogol: o ogol dá o 3-0 dado ao Eastern Lions, e a RSSSF o placar de campo, 3-2 quando o Motor Action saiu de campo (com o 3-0 dado).
- **2009:** O ogol troca o mandante e o visitante (mesmo placar, data perto) em 1 jogo (Dynamos de Harare x Highlanders de Bulawayo, 08/11); fica o mando da RSSSF.
- **2010:** FC Victoria x Douglas Warriors não foi jogado ("ANU" no ogol, "n/p" na RSSSF). O ogol dá Dynamos x CAPS United (0-0) em 14/10, e a RSSSF em 14/11.
- **2015:** O ogol troca o mandante e o visitante (mesmo placar, data perto) em 3 jogos (os dois jogos de How Mine x Highlanders de Bulawayo e How Mine x Chicken Inn); fica o mando da RSSSF.
- **2017:** Chapungu x Dynamos de Harare: abandonado em 18/06 com 0-4 aos 56 minutos (trave quebrada); os 34 minutos que faltavam foram jogados em 21/09 e o placar ficou 0-4 (a linha "remaining 34'"); o ogol dá o 0-4 em 21/08.
- **2024:** ZPC Kariba x Highlanders de Bulawayo (18/05): 1-1 na RSSSF, 0-0 no ogol; fica a RSSSF (a tabela final fecha com o 1-1).
- **1966:** Campeão: o St Pauls (de Musami), como a lista da RSSSF e a Wikipédia en, com o playoff na página (Bulawayo Rovers 2-2 St Pauls e St Pauls 3-2, 5-4 no agregado); as Wikipédias fr e pt dão o Dynamos, sem fonte (decisão do Guilherme, 23/12: fica a RSSSF).
- **1967:** O State House Tornados é um clube próprio, como a lista da RSSSF ("[defunct]"); a Wikipédia en diz que ele virou o Chibuku Shumba (1967/68), que a RSSSF junta ao Black Aces (decisão do Guilherme, 23/12: fica a RSSSF).
- **1973:** Vice: o Highlanders, que perdeu a final "Champion of Champions" (como as Wikipédias en e pt); o 2º da Castle League foi o Bulawayo Sables (decisão do Guilherme, 23/12). A linha do Metal Box é a da Castle League, sem os dois jogos da final.
- **1975:** O campeão Chibuku é o mesmo clube do Black Aces ("Black Aces (Harare) [includes Chibuku]"; "Black Aces FC were a splinter club from the previous Chibuku FC which folded"), como a RSSSF conta os títulos (decisão do Guilherme, 23/12).

### Identidade dos clubes

Regras em `coleta/zim-1/clubes_zim.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Zimbábue (e da Rodésia): cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de
exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Dynamos", "CAPS United", "Highlanders",
  "Hwange").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (zimbchamp.html) e pelas notas das páginas
  ("renamed", "aka", "formerly known as", "later renamed"):
  Black Aces = Chibuku ("Black Aces (Harare) [includes Chibuku]"; decisão do Guilherme, 23/12: a RSSSF manda) = Blue
  Line Aces ("Blue Line Aces aka Black Aces", 1989); Arcadia United = Karls United ("Arcadia known as Karls United due
  to sponsorship", 1984); Mhangura = Mangula ("Mangula later renamed Mhangura", 1973); Ziscosteel = Risco ("ZISCO ...
  known as RISCO before independence", 1989); Hwange = Wankie ("Wankie were renamed Hwange", 2005); Buymore = CAPS FC
  ("Buymore were renamed CAPS FC", 2007); Shooting Stars = Davison Chemicals ("renamed Shooting Stars following a
  take-over", 2006; o Davison Chemicals não jogou a 1ª divisão); Eiffel Flats = Eiffel Wildcats ("a merger of Eiffel
  Flats and Athletico Wildcats", 2005, com a vaga do Eiffel Flats); Chiredzi FC = Hippo Valley ("formerly known as Hippo
  Valley", 2014); FC Platinum = Mimosa ("promoted side Mimosa FC were renamed FC Platinum", 2011); Gweru United = Gwelo
  United (a cidade de Gwelo passou a se chamar Gweru em 1982); Highlanders = Matebeleland Highlanders = Bulawayo
  Highlanders = Zimbabwe Highlanders; Darryn Textiles = Darryn T = DT Africa United ("DT Africa United (formerly as
  Darryn Textiles in top level)", 2005); Air Zimbabwe Jets = Jets; Railstars = United Railstars; Njube Sundowns =
  Sundowns; Shabanie Mine = Shabanie; Kiglon = Kiglon Bird; Herentals = Herentals College; Tsholotsho Pirates =
  Tsholotsho; Blue Rangers = Blue Ribbon ("promoted side Blue Ribbon were renamed Blue Rangers", 2011); Triangle
  United = Triangle; Ngezi Platinum Stars = Ngezi Platinum; Mutare City Rovers = Mutare City.
- Separados: o State House Tornados (campeão de 1967; "[defunct]" na lista) e o Tornadoes de 1988; as franquias
  vendidas ficam como clubes diferentes: Blackpool e Motor Action ("Motor Action took over the franchise of defunct
  Blackpool", 2000; "they went out of existence and Motor Action were formed as a new club"), Tanganda e Mutare United
  ("Tanganda sold their franchise to Mutare United for 1996"), Grain Tigers e Arcadia United ("Grain Tigers sold
  franchise to Arcadia United for 1996"), Eastern Lions e Bantu Rovers ("sold their franchise to newly formed Bantu
  Tshintsha Guluva Rovers", 2009); o Wankie United de 1976 e o Wankie (sem nota que os ligue); o Umtali de 1976 e os
  clubes de Mutare.
- O Black Rhinos (o clube do exército) jogou em Mutare nos anos 1980 e 1990 e em Harare depois: é um só.
- Nomes do ogol: "Caps Chitungwiza" (o Buymore), "Monomotapa Utd", "Blue Ribbon", "Dongo", "Hunters FC", "Scotland
  Mabvuku", "Wha Wha"; o ogol chama o Eastern Lions de 2008 de "Bantu Rovers" e o Highlanders de um jogo de 2019 de
  "Highfield Utd" (casado pelo código do clube).
- Nomes com a cidade (o mesmo nome em outro país, ou nome genérico): Highlanders de Bulawayo (a nga-1 tem o
  Highlanders), AmaZulu de Bulawayo (o da rsa-1), Blackpool de Harare (o da eng-1), Dynamos de Harare, Black Aces de
  Harare, Black Mambas de Harare (a ken-1 tem o Black Mamba), Eagles de Chitungwiza, Gunners de Harare, Buffaloes de
  Mutare, Highway de Mutare, Shooting Stars de Harare (a nga-1 tem o Shooting Stars de Ibadan), St Pauls de Musami; sem
  cidade nas fontes, o país: Bata (Zimbábue) (o da bol-1), Happy Valley (Zimbábue) (o da hkg-1), Rio Tinto (Zimbábue)
  (o da bra-pb-1), Tornadoes (Zimbábue).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 2020 (não disputado, pela Covid-19), a liga da Rodésia e Niassalândia de 1961 (abortada), as ligas locais de antes de 1962, a South Zone Soccer League (a liga paralela do Highlanders, 1977), o Madison Trophy 1999 e a "Transitional Competition 1999/2000", os play-offs de acesso, as copas e as divisões de baixo.
- **Edições sem jogos** (24): 1963, 1964, 1965, 1967, 1968, 1969, 1970, 1971, 1972, 1974, 1975, 1977, 1978, 1981, 1982, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1992, 1993.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1962 a 1998/99 pela página de cada temporada da RSSSF: só o campeão em 14 anos (1964, 1965, 1967 a 1970, 1972, 1974, 1975, 1977, 1978, 1981, 1982; 1963 com o vice), só a tabela final em 1971, 1992 e 1993, só o topo da tabela de 1984 a 1990 e em 1983, a tabela final e poucos jogos em 1976, 1980 e de 1994 a 1998/99; 2000 e 2001 com parte dos jogos (296 de 380 e 180 de 240). Fonte que resolveria: o arquivo da ZIFA ou da PSL, ou o The Herald e o Chronicle.
- Decisões do Guilherme (23/12, opção A em todas): a era da Rodésia (1962 a 1979) entra; 2026 entra; em 1962, 1966, 1973 e 1979 só a final ou o playoff entre os campeões das zonas ou das ligas (1973 também com a tabela da Castle League; o vice é o Highlanders, finalista); os topos das zonas de 1966 só na observação; o Chibuku e o Black Aces são o mesmo clube e o State House Tornados é outro; 1966 com o St Pauls (as Wikipédias fr e pt dão o Dynamos); fora 2020, a liga de 1961, o Madison Trophy 1999 e a Transitional Competition 1999/2000.
- Tabelas conferidas com a soma dos jogos em 23 anos (2002 a 2026), todas fechando; em 2002, o 2-0 dado ao Sporting Lions entrou pela tabela (o "abd" virava derrota para os dois). 2002, 2003 e 2006 a 2008 estão completos (a pesquisa os dava como parciais).
- Artilheiros com duas fontes em 6 anos (1996, 2000, 2003, 2004, 2005 e 2007; COD1-009): a RSSSF não dá o artilheiro nos outros; a Wikipédia en chama a de 2000 de "1999–2000" e dá em "2000" o Thomas Makwasha, que fica de fora. Autores dos gols em 2.890 de 14.560 gols (sobretudo de 2002 a 2010); cartões, nenhum.
- Identidade a conferir: Black Aces = Chibuku = Blue Line Aces; Arcadia United = Karls United; Mhangura = Mangula; Ziscosteel = Risco; Hwange = Wankie (o Wankie United de 1976 separado); Buymore = CAPS FC; Eiffel Flats = Eiffel Wildcats; Chiredzi FC = Hippo Valley; Gweru United = Gwelo United; Black Rhinos de Mutare e de Harare juntos; franquias vendidas separadas (Blackpool x Motor Action, Tanganda x Mutare United, Grain Tigers x Arcadia United, Eastern Lions x Bantu Rovers); State House Tornados x Tornadoes de 1988. O ogol chama o Eastern Lions de 2008 de "Bantu Rovers" e troca o mando em 4 jogos (2009 e 2015).

## 10. Arquivos e comandos

Código em `coleta/zim-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato do Zimbábue no ogol ("Liga do Zimbabué") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato do Zimbábue (e da Rodésia) para data/coleta/zim-1/rsssf/: a lista de |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato do Zimbábue para data/coleta/zim-1/wikipedia/: em |
| `clubes_zim.py` | Identidade dos clubes do Zimbábue (e da Rodésia): cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Zimbábue (e da Rodésia) (zim-1): de 1962 a 2026, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato do Zimbábue (e da Rodésia), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Zimbábue (e da Rodésia) e grava o pacote em data/coleta/zim-1/pacote/ e o |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato do Zimbábue (e da Rodésia): trechos das páginas da RSSSF |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (2ª fonte do campeonato do Zimbábue; a ESPN não tem a liga zimbabuense). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/zim-1/wikipedia/en_<temporada>.txt; de |

- Fontes baixadas: `data/coleta/zim-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-zim-1/`.
- Pacote: `data/coleta/zim-1/pacote/`; relatório: `docs/coleta/zim-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/zim-1/baixar_ogol.py
python coleta/zim-1/baixar_rsssf.py
python coleta/zim-1/baixar_wikipedia.py
python coleta/zim-1/importar.py
python coleta/zim-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py zim-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

