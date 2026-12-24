# Campeonato Zambiano (`zam-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/zam-1/pacote/`, do código `coleta/zam-1/` e do relatório `docs/coleta/zam-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 65, de 1962 a 2025/26; 21 sem jogos.
- **Jogos:** 7522 (7485 com placar); **gols:** 15417; **gols com autor:** 12745 (83%); **cartões:** 0.
- **Clubes:** 68; **artilheiros:** 17 edições com artilheiro (21 linhas, com empates).
- **Classificação final:** 65 edições; **tabelas publicadas guardadas para conferência:** 623 linhas.
- **No banco:** sim; **último commit do pacote:** 1eb8e3459.
- **Observação da competição:** Campeonato nacional da Zâmbia de 1962 a 2025/26, como a lista de campeões da RSSSF (National Football League, Premier League, Super League): ano civil até 2019, duas metades de 2019/20 em diante. Sem a liga da Rodésia e Niassalândia de 1961 e os campeonatos regionais de antes de 1962.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Zâmbia (zam-1): de 1962 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde 1962 ("Northern Rhodesia National Football League", depois "National Football League",
"Premier League", "Super League"), como a lista da RSSSF (zambchamp.html): 65 títulos, 1962 a 2025/26, todos com
campeão. Ficam de fora a liga da Rodésia e Niassalândia de 1961 (Malawi, Zâmbia e Zimbábue, interrompida), os
campeonatos das federações regionais de antes de 1962, 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.

Temporadas como as páginas da RSSSF: ano civil de 1962 a 2019, duas metades de 2019/20 em diante (o "2020" da lista é a
2019/20; a Wikipédia en usa o mesmo).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão (as
  páginas de 2010 em diante repetem o título no índice do topo); linha final None: a copa ou outra divisão (FIM_PADRAO).
- parcial: a classificação só com a ordem e os pontos ("Top Final Table", "Final Ranking").
Pontos: como as tabelas da RSSSF contam (Edicao.pontos).
```

**Edições:** 65, de 1962 a 2025/26, como a lista de campeões da RSSSF (`zambchamp.html`): ano civil até 2019, duas metades de 2019/20 em diante (o "2020" da lista é a 2019/20). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Fontes:** RSSSF (lista de campeões, sem vice; página de cada temporada, fora 1992 e 1996: poucos jogos ou só a tabela até 1998, a temporada inteira de 1999 em diante e em 1972); Wikipédia em inglês (lista de campeões por clube, 2ª fonte). O ogol não tem a liga.

**Clubes:** o nome mais usado (a RSSSF recente). Regras em `coleta/zam-1/clubes_zam.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 24.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2000, 2001, 2006.
- **Edições sem tabela para conferir** (38): 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999.
- **Edições com menos jogos que o esperado:** 2000 (238 de 240), 2001 (237 de 240).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 8 | 33 | 55% | 0% | 18% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 153 | 99% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 9 | 56% | 0% | 0% | 0% | 0% | 0% | 7% | 0.0 |
| 1990s | 10 | 152 | 59% | 0% | 68% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 2399 | 100% | 0% | 100% | 0% | 0% | 0% | 85% | 0.0 |
| 2010s | 11 | 2932 | 100% | 0% | 100% | 0% | 0% | 0% | 89% | 0.0 |
| 2020s | 6 | 1844 | 100% | 0% | 100% | 0% | 0% | 0% | 96% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1962: 13 clubes
- 1963: 10 clubes
- 1964: 9 clubes
- 1965: 10 clubes
- 1966: 12 clubes
- 1967 a 1968:  clubes
- 1969: 1 clubes
- 1970: 3 clubes
- 1971:  clubes
- 1972: 14 clubes
- 1973:  clubes
- 1974: 4 clubes
- 1975: 14 clubes
- 1976:  clubes
- 1977 a 1978: 1 clubes
- 1979: 16 clubes
- 1980: 18 clubes
- 1981 a 1982: 12 clubes
- 1983: 1 clubes
- 1984 a 1986: 12 clubes
- 1987: 14 clubes
- 1988 a 1990: 1 clubes
- 1991: 14 clubes
- 1992: 1 clubes
- 1993 a 1995: 16 clubes
- 1996: 1 clubes
- 1997: 16 clubes
- 1998: 15 clubes
- 1999 a 2015: 16 clubes
- 2016: 18 clubes
- 2017 a 2019: 20 clubes
- 2019/20 a 2025/26: 18 clubes

**Pontos por vitória:**

- 1962 a 1987: 2
- 1988 a 2025/26: 3

**Nome oficial:**

- 1962 a 1971: National Football League
- 1972 a 2009: Premier League
- 2010 a 2025/26: Super League

**Formato** (fases na ordem, do edicoes.csv):

- 1962 a 1968: jogos incompletos (só os resultados que a página traz)
- 1969: sem jogos (só o campeão)
- 1970: sem jogos (só a classificação incompleta)
- 1971 a 1973: jogos incompletos (só os resultados que a página traz)
- 1974: sem jogos (só a classificação incompleta)
- 1975 a 1976: jogos incompletos (só os resultados que a página traz)
- 1977 a 1978: sem jogos (só o campeão)
- 1979: sem jogos (só a tabela final)
- 1980 a 1982: jogos incompletos (só os resultados que a página traz)
- 1983: sem jogos (só o campeão)
- 1984 a 1985: sem jogos (só a tabela final)
- 1986: sem jogos (só a classificação incompleta)
- 1987: sem jogos (só a tabela final)
- 1988 a 1990: sem jogos (só o campeão)
- 1991: sem jogos (só a tabela final)
- 1992: sem jogos (só o campeão)
- 1993 a 1995: sem jogos (só a tabela final)
- 1996: sem jogos (só o campeão)
- 1997: jogos incompletos (só os resultados que a página traz)
- 1998: sem jogos (só a classificação incompleta)
- 1999: jogos incompletos (só os resultados que a página traz; a classificação é a última tabela)
- 2000 a 2018: pontos corridos
- 2019: pontos corridos + jogos de classificação + mata-mata
- 2019/20 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2019: Primeira fase (liga); Jogos de classificação (liga); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 53 edições
- lista de campeões da RSSSF: 12 edições

**Observações das edições:**

- 1962: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos); vice City of Lusaka (lista de participantes da RSSSF, zambianfootball.co.zm e Wikipédia en); o "Top of table (Dec 1962)" da RSSSF dá 2º Nchanga Sports e 3º City of Lusaka
- 1964: 13 clubes começaram a temporada e 9 a terminaram ("13 clubs ... started the season, 9 finished it")
- 1965: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1966: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1968: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1969: a RSSSF só traz o campeão
- 1970: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1974: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1977: a RSSSF só traz o campeão
- 1978: a RSSSF só traz o campeão
- 1979: a RSSSF só traz a "Reported Table": tabela relatada (incompleta, 17 a 25 jogos por clube), não a final
- 1980: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1981: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos); rebaixado: Roan United ("Relegated: Roan United")
- 1982: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1983: a RSSSF só traz o campeão
- 1984: a RSSSF só traz a tabela final
- 1985: a RSSSF só traz a tabela final
- 1986: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)
- 1987: a RSSSF só traz a tabela final
- 1988: a RSSSF só traz o campeão
- 1989: a RSSSF só traz o campeão
- 1990: a RSSSF só traz o campeão
- 1991: a RSSSF só traz a tabela final
- 1992: a RSSSF só traz o campeão (sem página do ano)
- 1993: a RSSSF só traz a tabela final
- 1994: a RSSSF só traz a tabela final
- 1995: a RSSSF só traz a tabela final
- 1996: a RSSSF só traz o campeão (sem página do ano)
- 1998: a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos); segundo outras fontes o Power Dynamos terminou em 2º e o Nkana em 3º; a página não diz por que o Roan United falta na tabela
- 2000: faltam 2 jogos na página; alguns placares não fecham com a tabela final
- 2001: faltam 3 jogos na página; alguns placares não fecham com a tabela final

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Nkana: 13
- Mufulira Wanderers: 9
- Power Dynamos: 9
- Zesco United: 9
- Zanaco: 7
- Green Buffaloes: 6
- Kabwe Warriors: 5
- Red Arrows: 3
- Nchanga Rangers: 2
- Roan United: 1
- City of Lusaka: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1962 | Roan United | City of Lusaka |
| 1963 | Mufulira Wanderers | Roan United |
| 1964 | City of Lusaka | Roan United |
| 1965 | Mufulira Wanderers | — |
| 1966 | Mufulira Wanderers | Nkana |
| 1967 | Mufulira Wanderers | — |
| 1968 | Kabwe Warriors | Ndola United |
| 1969 | Mufulira Wanderers | — |
| 1970 | Kabwe Warriors | Mufulira Wanderers |
| 1971 | Kabwe Warriors | — |
| 1972 | Kabwe Warriors | Nchanga Rangers |
| 1973 | Green Buffaloes | — |
| 1974 | Green Buffaloes | Mufulira Wanderers |
| 1975 | Green Buffaloes | — |
| 1976 | Mufulira Wanderers | — |
| 1977 | Green Buffaloes | — |
| 1978 | Mufulira Wanderers | — |
| 1979 | Green Buffaloes | Mufulira Wanderers |
| 1980 | Nchanga Rangers | — |
| 1981 | Green Buffaloes | Nkana |
| 1982 | Nkana | Mufulira Blackpool |
| 1983 | Nkana | — |
| 1984 | Power Dynamos | Mufulira Wanderers |
| 1985 | Nkana | Mufulira Wanderers |
| 1986 | Nkana | Green Buffaloes |
| 1987 | Kabwe Warriors | Power Dynamos |
| 1988 | Nkana | — |
| 1989 | Nkana | — |
| 1990 | Nkana | — |
| 1991 | Power Dynamos | Nkana |
| 1992 | Nkana | — |
| 1993 | Nkana | Power Dynamos |
| 1994 | Power Dynamos | Zamsure |
| 1995 | Mufulira Wanderers | Power Dynamos |
| 1996 | Mufulira Wanderers | — |
| 1997 | Power Dynamos | Nkana |
| 1998 | Nchanga Rangers | Kabwe Warriors |
| 1999 | Nkana | Zamsure |
| 2000 | Power Dynamos | Nkana |
| 2001 | Nkana | Zanaco |
| 2002 | Zanaco | Power Dynamos |
| 2003 | Zanaco | Green Buffaloes |
| 2004 | Red Arrows | Green Buffaloes |
| 2005 | Zanaco | Zesco United |
| 2006 | Zanaco | Green Buffaloes |
| 2007 | Zesco United | Green Buffaloes |
| 2008 | Zesco United | Red Arrows |
| 2009 | Zanaco | Zesco United |
| 2010 | Zesco United | Nchanga Rangers |
| 2011 | Power Dynamos | Red Arrows |
| 2012 | Zanaco | Power Dynamos |
| 2013 | Nkana | Zesco United |
| 2014 | Zesco United | Power Dynamos |
| 2015 | Zesco United | Zanaco |
| 2016 | Zanaco | Zesco United |
| 2017 | Zesco United | Zanaco |
| 2018 | Zesco United | Nkana |
| 2019 | Zesco United | Green Eagles |
| 2019/20 | Nkana | Forest Rangers |
| 2020/21 | Zesco United | Zanaco |
| 2021/22 | Red Arrows | Zesco United |
| 2022/23 | Power Dynamos | FC MUZA |
| 2023/24 | Red Arrows | Zesco United |
| 2024/25 | Power Dynamos | Zesco United |
| 2025/26 | Power Dynamos | Red Arrows |

**Rebaixados marcados na classificação:** 123 em 34 edições (só onde a tabela publicada marca a queda); quem mais caiu: Konkola Blades (6), Forest Rangers (6), Indeni (6), Kalulushi Modern Stars (5), Nkwazi (5).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1993: Ndola United -10
- 1994: Roan United +1
- 1994: Circuit Chiefs -2
- 1999: Zanaco +3
- 1999: Green Buffaloes +1
- 2001: Power Dynamos -1
- 2001: Green Buffaloes -2
- 2001: Konkola Blades -3
- 2001: Ndola United +2
- 2004: Chambishi -3
- 2004: Forest Rangers -3
- 2019: Lusaka Dynamos -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/zam-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **zamb00 · 35:** «[Mar 11, ppd to Apr 21]» → «[Apr 21, ppd from Mar 11]»: rodada 1 adiada de 11/03 para 21/04
- **zamb00 · 52:** «[Mar 13, ppd to May 6]» → «[May 6, ppd from Mar 13]»: rodada 2 adiada de 13/03 para 06/05
- **zamb97 · 62:** «Final Round» → «Round 30»: a rodada final ("Final Round") da liga de 16 clubes é a 30ª

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 13)

- **1981 · zamb81:18:** [data = None, nota = rodada final ("Final Round"), sem data na página] jogo da rodada final ("Final Round"), sem data na página: não herda o 02/08 do jogo de cima (ZAM1-009)
- **1981 · zamb81:19:** [data = None, nota = rodada final ("Final Round"), sem data na página] jogo da rodada final ("Final Round"), sem data na página: não herda o 02/08 do jogo de cima (ZAM1-009)
- **2000 · zamb00:104:** [descartado] linha repetida na rodada 5 ("Green Buffaloes 1-0 Nchanga Ranches", o mesmo jogo da linha 101): fica de fora (ZAM1-011)
- **2017 · zamb2017:913:** [data = 2017-12-02, nota = data do Soccerway (a RSSSF não dá a data da rodada 38)] rodada 38 sem data na RSSSF: data do Soccerway (02/12/2017, mesmos placares; ZAM1-021)
- **2017 · zamb2017:915:** [data = 2017-12-02, nota = data do Soccerway (a RSSSF não dá a data da rodada 38)] rodada 38 sem data na RSSSF: data do Soccerway (02/12/2017, mesmos placares; ZAM1-021)
- **2017 · zamb2017:917:** [data = 2017-12-02, nota = data do Soccerway (a RSSSF não dá a data da rodada 38)] rodada 38 sem data na RSSSF: data do Soccerway (02/12/2017, mesmos placares; ZAM1-021)
- **2017 · zamb2017:919:** [data = 2017-12-02, nota = data do Soccerway (a RSSSF não dá a data da rodada 38)] rodada 38 sem data na RSSSF: data do Soccerway (02/12/2017, mesmos placares; ZAM1-021)
- **2017 · zamb2017:921:** [data = 2017-12-02, nota = data do Soccerway (a RSSSF não dá a data da rodada 38)] rodada 38 sem data na RSSSF: data do Soccerway (02/12/2017, mesmos placares; ZAM1-021)
- **2017 · zamb2017:924:** [data = 2017-12-02, nota = data do Soccerway (a RSSSF não dá a data da rodada 38)] rodada 38 sem data na RSSSF: data do Soccerway (02/12/2017, mesmos placares; ZAM1-021)
- **2017 · zamb2017:926:** [data = 2017-12-02, nota = data do Soccerway (a RSSSF não dá a data da rodada 38)] rodada 38 sem data na RSSSF: data do Soccerway (02/12/2017, mesmos placares; ZAM1-021)
- **2017 · zamb2017:928:** [data = 2017-12-02, nota = data do Soccerway (a RSSSF não dá a data da rodada 38)] rodada 38 sem data na RSSSF: data do Soccerway (02/12/2017, mesmos placares; ZAM1-021)
- **2017 · zamb2017:930:** [data = 2017-12-02, nota = data do Soccerway (a RSSSF não dá a data da rodada 38)] rodada 38 sem data na RSSSF: data do Soccerway (02/12/2017, mesmos placares; ZAM1-021)
- **2017 · zamb2017:932:** [data = 2017-12-02, nota = data do Soccerway (a RSSSF não dá a data da rodada 38)] rodada 38 sem data na RSSSF: data do Soccerway (02/12/2017, mesmos placares; ZAM1-021)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **1999 · zamb99:103:** tabela do meio da temporada (depois da rodada 18)
- **1999 · zamb99:233:** tabela do meio da temporada ("Table around this stage")

### Divergências entre fontes já explicadas (`EXPLICACOES`, 4)

- **2006:** Nkwazi não fecha com a tabela por um gol (27-36 x 28-37); sem terceira fonte (o ogol não tem a liga), os placares ficam os da página
- **2000:** a tabela final é conferida com os jogos (ZAM1-028): faltam 2 jogos na página (Roan United, Railway Express, Indeni e Lusaka Tigers com 29) e os outros clubes não fecham por placares; a própria página nota "[1 more goal scored than conceded]" na tabela. Sem terceira fonte (o ogol não tem a liga; o Soccerway começa em 2006), ficam os jogos e a tabela da página; a classificação é a tabela
- **2001:** a tabela final é conferida com os jogos (ZAM1-028): faltam 3 jogos na página (Nkana, Nchanga Rangers, Power Dynamos, Konkola Blades, Zamsure e Ndola United com 29) e os outros clubes não fecham por placares; a própria página nota "1 more loss than win; odd number of draws; 5 more goals scored than conceded" e que os pontos dados e tirados não estão claros. Sem terceira fonte, ficam os jogos e a tabela da página; a classificação é a tabela
- **2013:** a tabela da RSSSF põe o Red Arrows (47 pontos) em 4º e o Zanaco (49) em 5º, sem nota que explique; sem terceira fonte (a classificação do Soccerway é montada no navegador), fica a ordem da página (ZAM1-025)

### Identidade dos clubes

Regras em `coleta/zam-1/clubes_zam.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Zâmbia: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome mais usado (a RSSSF recente: "Nkana", "Zesco United", "Power Dynamos");
- as páginas abreviam e erram a grafia ("Kabwe W", "Power Dyn", "Poer Dynamos", "Nchanga Ranchers", "N Kana Red D",
  "Nkwiza", "Nadola Wanderers", "Roan Unted"): cada grafia na regra do clube; o nome da cidade sozinho é o clube dela
  ("Kabwe" = Kabwe Warriors, "Mufulira" = Mufulira Wanderers, "Ndola" = Ndola United, "Kalulushi" = Kalulushi Modern
  Stars, "Nchanga" = Nchanga Rangers, "Roan" = Roan United);
- o mesmo clube com outro nome é um só (decisão D-29 a): Nkana = Nkana FC = Nkana Red Devils = Rhokana (Rokana) United
  (a lista da RSSSF: "Nkana FC [includes Nkana Red Devils]"); Green Buffaloes = Zambia Army ("[includes Zambia Army]");
  Profund Warriors = Profound Warriors; Railway Express = Rail Express; Green Eagles de Kabwe (2008) e de Choma (2011 em
  diante) = Green Eagles; Kabwe Youth Academy = Kabwe Youth Soccer Academy; FC MUZA = MUZA;
- trocas de nome juntadas pela decisão D-106 (ZAM1-D1, opção A, 16/12; o nome da época vai no nomes_fonte como
  "epoca:", importar.EPOCAS): Broken Hill Warriors (até 1965) = Kabwe Warriors (zamb65 "later renamed Kabwe Warriors");
  Bancroft North End (até 1964) = Konkola Blades (zambianfootball.co.zm "now called Konkola Blades"); Profund Warriors
  (até 2011) = NAPSA Stars (zamb2012 "Profund Warriors were renamed NAPSA Stars"); FC Leopards (2025/26) = Prison
  Leopards (zamb2026 "Prison Leopards were renamed FC Leopards"); Chibuluma Modern Stars (2001) = Kalulushi Modern Stars
  (zamb01 "new name for Kalulushi Modern Stars"); Lusaka Celtic (até 2006) = Kafue Celtic (zamb2010 "Lusaka Celtic
  moved to Kafue and were renamed Kafue Celtic");
- separados pela mesma decisão (os dois na mesma temporada): Ndola FC (1962, clube "só de brancos") e Ndola United; Nkwiza
  (Kitwe, 2000) e Nkwazi (Lusaka, da polícia: "Relegated: ... Nkwazi" e "Promoted: ... Nkhwiza (Kitwe)" em zamb99);
- ficaram separados (sem fonte que os junte): City of Lusaka e Lusaka City Council; Circuit Chiefs (1994) e Circuit City
  (2019); Prison Leopards e Nakambala Leopards.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a liga da Rodésia e Niassalândia de 1961 (interrompida), os campeonatos das federações regionais de antes de 1962, 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.
- **Edições sem jogos** (21): 1969, 1970, 1974, 1977, 1978, 1979, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1998.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 1980s, 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1962 a 1998 (fora 1972): poucos jogos ("Known results"), só a tabela final (1979, 1984, 1985, 1987, 1991, 1993 a 1995) ou só a ordem dos primeiros; 1992 e 1996 sem página (só o campeão). Fonte que resolveria: o Times of Zambia e o Zambia Daily Mail, ou o arquivo da FAZ.
- 1972, 1999, 2000 e 2001: jogos incompletos (1999 com muitos jogos sem resultado; a classificação é a "Last Table Known"). 2006: o Nkwazi não fecha com a tabela por um gol.
- Mando repetido na própria página em 1972 e 1999 (a página lista assim; não muda a tabela).
- Autores dos gols em boa parte dos jogos de 2000 em diante; cartões, nenhum. A lista da RSSSF não tem vice: sai da tabela e, nas edições antigas sem tabela, só onde a página dá o 2º (ZAM1-001). O ogol não tem a liga; a Wikipédia en dá os campeões por clube (65 de 65 iguais).
- Identidade a conferir: Nkana = Nkana Red Devils = Rhokana United; Green Buffaloes = Zambia Army; City of Lusaka e Lusaka City Council separados; o "Dynamos" de 1993 é o Power Dynamos (o Lusaka Dynamos subiu para 1994).
- Revisão de 24/12 (ZAM1-001 a 028): feita. Ficam: 2000 e 2001 conferidas com a Final Table, com 16 e 15 linhas divergentes (faltam 2 e 3 jogos na página e há placares que não fecham; a página avisa); 2013 com a ordem da RSSSF (Red Arrows, 47, acima do Zanaco, 49), com nota.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/zam-1.md`):

- ZAM1-001 (alta) A vice (edições antigas) — 1963; 1964; 1965; 1967; 1971; 1973; 1975; 1976; 1980; 1982: RSSSF: zamb63 "Roan United [runners-up]" e "Mufulira Blackpool [finished 7th]"; zamb64 "Runners-up: Roan United" e "NB: Mufulira Blackpool finished 7th"; zamb82 "Top Final Table: 1.Nkana Red Devils 2.Mufulira Blackpool 3
- ZAM1-002 (alta) B classificação e vice — 1997: RSSSF zamb97 "Final Table: 1.Power Dynamos 66 Champions 2.Nkana FC 64 3.Nchanga Rangers 56 ... 13.Lusaka City Council Relegated 14.Indeni Relegated 15.Lifebuoy Strikers 30 5 10 14 20-37 25 Relegated 16.City Snipers 30 1 
- ZAM1-003 (alta) B classificação — 1999: RSSSF zamb99 "Last Table Known: ... 9.Roan United 27 ... 40 10.Lusaka Tigers 28 11 6 12 27-43 36 11.Green Buffaloes 27 ... 36 ... 16.Mufulira Blackpool ... 16"; o tabelas_publicadas.csv de 1999 pula a posição 10 | SUGEST
- ZAM1-004 (alta) B rebaixados (faltam) — 1986; 1981: RSSSF zamb86 "Relegated: Konkola Blades, Kabwe United"; zamb81 "Relegated: Roan United"; a tabela de 1987 não tem os dois | SUGESTÃO: marcar "rebaixado" em Konkola Blades e Kabwe United (1986); 1981: nota da edição "reba
- ZAM1-005 (alta) A vice — 1962: RSSSF zamb62: "Participating Teams (13): Roan United (champions), City of Lusaka (runners-up) ..." x "Top of table (Dec 1962): 1.Roan United 2.Nchanga Sports 3.City of Lusaka"; zambianfootball.co.zm (60 anos): "On 21st O
- ZAM1-006 (media) B classificação parcial (posições) — 1965; 1966; 1968; 1980; 1982: RSSSF zamb65 "1.Mufulira Wanderers . 3.Broken Hill Warriors"; zamb66 "1.Mufulira Wanderers 2.Rhokana United . 6.Kitwe United 7.Mufulira Blackpool"; zamb68 "1.Kabwe Warriors 2.Ndola United . 4.Kitwe United"; zamb80 "1.Nch
- ZAM1-007 (media) B classificação — 1979: RSSSF zamb79 "Reported Table: ... 12.Kabwe United 24 5 11 9 38-49 20 ... 16.Mufulira Blackpool 22 4 4 11 37-49 18" | SUGESTÃO: as 16 linhas com os números publicados e a nota "tabela relatada (incompleta), não a final"; 
- ZAM1-008 (media) B classificação (fases) — 2019: RSSSF zamb2019 "Third Place Match [Jun 29] Zanaco 1-3 Buildcon"; tabelas das séries A e B; varredura (pontos fora de ordem) | SUGESTÃO: 1 Zesco United, 2 Green Eagles, 3 Buildcon, 4 Zanaco, depois por pontos (D-02 A); fo
- ZAM1-009 (media) B fases — 1981; 1997; 2019/20: RSSSF zamb81 "Final Round"; zamb97 "Final Round / Power 7-0 Indeni"; zamb2020 l.600-602 "NB: ... at the end of that supposedly / final round, it was announced ..." | SUGESTÃO: fase única nas três (rodada final é rodada);
- ZAM1-010 (media) C datas (herdadas) — 1999; 2000: RSSSF zamb99 "Week 13 [Jun 26] ... Week 14 [Jun 26] ... Week 16 / Week 17 / Week 18" (sem data); zamb00 "Week 27 [Oct 22] ... Week 28" (sem data; só "[Nov 25] Mufulira Wanderers 7-0 Profund Warriors" tem linha própria) |
- ZAM1-011 (media) C jogo repetido — 2000: RSSSF zamb00 (Week 5 [Apr 8]) "Green Buffaloes 1-0 Nchanga Rangers ... Green Buffaloes 1-0 Nchanga Ranches"; varredura: "jogo repetido (mesma data)" | SUGESTÃO: tirar o 2º (fonte_id rsssf:zamb00:104); conferir 2000 e 200
- ZAM1-012 (media) D artilheiros — 2002 a 2008; 2013 a 2025/26; 1962; 1972; 1995: RSSSF "Topscorers:" em zamb02, zamb03 a zamb08, zamb2013, zamb2014, zamb2015, zamb2018 a zamb2021, zamb2023; Wikipédia en Zambia_Super_League#Top_goalscorers e top_goalscorer dos artigos de temporada 2014 a 2025-26; zamb
- ZAM1-013 (media) E clube (mesmo clube) — 2001: RSSSF zamb01 "15.Chibuluma Modern Stars (Kalulushi) 30 6 9 15 26-41 27 Relegated [*] / [*] new name for Kalulushi Modern Stars" | SUGESTÃO: juntar (D-29 a: troca de nome), "Chibuluma Modern Stars" como nome da época em 2
- ZAM1-014 (media) E clube (mesmo clube) — 1987 a 2000; 2012 a 2025/26: RSSSF zamb2011 "NB: Profund Warriors were renamed NAPSA Stars ahead of the 2012 season"; zamb2012 "[*] promoted side Profund Warriors were renamed NAPSA Stars"; Wikipédia en NAPSA Stars F.C.: "Previously known as Profund
- ZAM1-015 (media) E clube (mesmo clube) — 2003 a 2023/24; 2025/26: RSSSF zamb2026 "17.FC Leopards (Kabwe) ... Relegated [*] / [*] Prison Leopards were renamed FC Leopards"; zamb2025 "4.Prison Leopards (Kabwe) ... Promoted" (2ª divisão); Wikipédia en Prison_Leopards_F.C.: "FC Leopards, c
- ZAM1-016 (media) E clube (mesmo clube) — 1962 a 1965; 1968 a 2025/26: RSSSF zamb65 "3.Broken Hill Warriors [later renamed Kabwe Warriors]"; Wikipédia en Kabwe_Warriors_F.C.: "changed their name to Kabwe Warriors in 1966" | SUGESTÃO: juntar (D-29 a), "Broken Hill Warriors" como nome da époc
- ZAM1-017 (media) E clube (mesmo clube) — 1962 a 1964; 1979 a 2025/26: zambianfootball.co.zm (60 anos): "Bancroft North End (now called Konkola Blades) lifted the Heinrich Cup"; RSSSF zamb66 "Bancroft Blades 2-1 Kitwe United", zamb70 "Participants included: ... Bancroft Blades" | SUGESTÃO: 
- ZAM1-018 (media) E clube (mesmo clube) — 2004 a 2006; 2021/22: RSSSF zamb2010 "[*] Lusaka Celtic moved to Kafue and were renamed Kafue Celtic"; Wikipédia en Kafue_Celtic_F.C. (fundado em 2002) | SUGESTÃO: juntar (D-29 a: mudança de cidade e de nome), "Lusaka Celtic" (Lusaka) como no
- ZAM1-019 (media) E clube (clubes diferentes juntados) — 1962: RSSSF zamb62 "Participating Teams (13): ... Ndola United, Ndola FC / NB: Ndola FC, Nchanga Sports and Mufulira United were all white clubs"; zambianfootball.co.zm (os 13 inscritos: "Ndola F.C.", "Ndola United") | SUGESTÃ
- ZAM1-020 (media) E clube (clubes diferentes juntados) — 1999; 2000: RSSSF zamb99 "Relegated: Ndola Wanderers, Nkwazi, Kalulushi Modern Stars and Mufulira Blackpool / Promoted: Indeni (Ndola), Lusaka Dynamos, Nkhwiza (Kitwe) and Profund Warriors"; zamb00 "14.Nkwiza (Kitwe) ... Relegated";
- ZAM1-021 (baixa) C datas (faltam) — 2017: RSSSF zamb2017 "Round 38" (sem data); Soccerway 2017 (feed da página de resultados) | SUGESTÃO: data 2017-12-02 com a fonte (Soccerway) na observação; fonte: https://int.soccerway.com/zambia/super-league-2017/results/ ; 
- ZAM1-022 (baixa) C datas e mando (Soccerway) — 2006; 2007; 2008; 2009; 2014; 2020/21: Soccerway https://int.soccerway.com/zambia/super-league-2007/results/ , https://int.soccerway.com/zambia/super-league-2009/results/ , https://int.soccerway.com/zambia/super-league-2006/results/ | SUGESTÃO: manter a RSSSF
- ZAM1-023 (baixa) A número de clubes — 1962; 1963; 1964; 1965; 1966; 1980; 1981: RSSSF zamb62 "Participating Teams (13)"; zamb63 "Participating teams (10)"; zamb64 "13 clubs ... started the season, 9 finished it"; zamb65 "number of participants reduced to 10"; zamb66 "12 participants"; zamb80 "the bo
- ZAM1-024 (baixa) A pontos por vitória — 1988; 1989; 1990: zambianfootball.co.zm (60 anos): "3 points for a win was introduced in 1988"; RSSSF zamb87 (2 pontos) e zamb91 (3 pontos) | SUGESTÃO: 3-1-0 desde 1988; fonte: https://zambianfootball.co.zm/60-years-of-the-zambian-footbal
- ZAM1-025 (baixa) B classificação (ordem) — 2013: RSSSF zamb2013 "4.Red Arrows 30 11 14 5 30-22 47 / 5.Zanaco 30 13 10 7 41-26 49"; sem 3ª fonte (a classificação do Soccerway é montada no navegador) | SUGESTÃO: Zanaco 4º e Red Arrows 5º pelos pontos, ou manter com nota 
- ZAM1-026 (baixa) A observação da edição — 1998: RSSSF zamb98 "NB: other sources claimed Power Dynamos finished 2nd, Nkana 3rd; it is also unclear why Roan United are missing from this table" | SUGESTÃO: observação da edição com as duas notas; vice Kabwe Warriors (a ta
- ZAM1-028 (baixa) A texto (código e conferência) — 2000; 2001; 2019/20: coleta/zam-1/baixar_rsssf.py, baixar_wikipedia.py, outras_fontes.py (docstrings); docs/coleta/zam-1.md; RSSSF zamb2020 "the last seven rounds were cancelled" | SUGESTÃO: corrigir as docstrings; conferir 2000 e 2001 com a

## 10. Arquivos e comandos

Código em `coleta/zam-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da Zâmbia para data/coleta/zam-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês (wikitexto, pela API) o artigo da liga ("Zambia Super League") e o de cada temporada |
| `clubes_zam.py` | Identidade dos clubes da Zâmbia: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional da Zâmbia (zam-1): de 1962 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão da Zâmbia, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da Zâmbia e grava o pacote em data/coleta/zam-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/zam-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN). Na Zâmbia nem o ogol nem a |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/zam-1/wikipedia/en_<temporada>.txt). A |

- Fontes baixadas: `data/coleta/zam-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/zam-1/pacote/`; relatório: `docs/coleta/zam-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/zam-1/baixar_rsssf.py
python coleta/zam-1/baixar_wikipedia.py
python coleta/zam-1/importar.py
python coleta/zam-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py zam-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

