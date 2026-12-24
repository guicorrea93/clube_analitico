# Campeonato Botsuanês (`bot-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/bot-1/pacote/`, do código `coleta/bot-1/` e do relatório `docs/coleta/bot-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 51, de 1967 a 2025/26; 24 sem jogos.
- **Jogos:** 5565 (5500 com placar); **gols:** 14512; **gols com autor:** 359 (2%); **cartões:** 0.
- **Clubes:** 51; **artilheiros:** 4 edições com artilheiro (5 linhas, com empates).
- **Classificação final:** 51 edições; **tabelas publicadas guardadas para conferência:** 480 linhas.
- **No banco:** sim; **último commit do pacote:** 1eb8e3459.
- **Observação da competição:** Campeonato nacional de Botsuana de 1967 a 2025/26, como a lista de campeões da RSSSF (Castle Super League, Premier League, FNB Premiership): 51 campeões. 1966, 1968 e 1971 a 1977 sem campeão conhecido; 2020/21 não teve campeonato. 1999 é a mini liga de transição (o título talvez não seja oficial) e 2003 a mini liga depois da briga entre as duas federações.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional de Botswana (bot-1): de 1967 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato oficial, que começou em 1966, como a lista da RSSSF (tablesb/botschamp.html): 51 títulos, 51 edições. Os anos
sem campeão conhecido (1966, 1968, 1971 a 1977) e sem campeonato (2020/21, "not held") não são edição. Ficam de fora a
liga da época colonial (Bechuanaland Union African Soccer League, 1949 a 1977), a 2026/27 (em andamento), as copas e as
divisões de baixo. Decisões do Guilherme (16/12, opção A nas duas):
- 1999: a "Mini League" de transição (sem acesso nem rebaixamento; a RSSSF: "this title may not be official") entra, com
  a nota;
- 1967, 1969 e 1970: entram sem jogos, só com o campeão (Gaborone United).

Temporadas como as páginas da RSSSF: ano civil até 1999 e em 2003 (a "Mini-League" depois da briga das duas
federações); duas metades de 1999/2000 em diante. A lista usa o ano do fim: o "2000" é a 1999/00 ... o "2026" a 2025/26
(ROTULO_LISTA).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("Castle
  Super League", "Mascom Premier League", "Premier League", "FNB Premiership"; as páginas de 2009/10 em diante repetem o
  título no índice do topo); linha final None: a copa ou outra divisão (FIM_PADRAO).
- o ogol (Botswana Premier League) tem os jogos de 2009/10 a 2025/26: a base dos jogos de 2011/12 (a RSSSF só traz a
  tabela final) e a 2ª fonte (data e placar) dos outros anos, casado em outras_fontes.
Pontos: 2-1-0 até 1995 (as tabelas de 1988 e 1992 contam assim; em 1993 o campeão fez 29 pontos em 22 jogos, número de 2
por vitória; 1994 e 1995 sem tabela com os pontos); 3-1-0 desde 1996 (a tabela do meio de 1996: 9 vitórias = 27 pontos; a
de 1997: 12 vitórias e 4 empates = 40).
```

**Edições:** 51, de 1967 a 2025/26, como a lista de campeões da RSSSF (`botschamp.html`): 51 campeões. Temporadas como as páginas: ano civil até 1999 e em 2003, duas metades de 1999/2000 em diante; a lista usa o ano do fim (o "2000" é a 1999/00 ... o "2026" a 2025/26). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Fontes:** RSSSF (lista de campeões, sem vice; páginas de 1980, 1981, 1983, 1988, 1990 a 1994, 1996 a 1999 e de cada temporada de 1999/2000 em diante: até 1998 só o campeão, o topo ou a tabela final; a temporada inteira de 1999/2000 em diante, fora 2003 e 2011/12); ogol (Botswana Premier League: os jogos de 2009/10 a 2025/26, para conferir data e placar, e a base dos jogos de 2011/12, em que a RSSSF só traz a tabela); Wikipédia em inglês (lista de campeões, que copia a da RSSSF; artilheiros) e as tabelas dos artigos de temporada em inglês e em francês (3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas. Regras em `coleta/bot-1/clubes_bot.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar, com o resultado especial "vit_m"/"vit_v" (vitória sem placar, não W.O.); empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 21.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2011/12.
- **Edições sem tabela para conferir** (29): 1967, 1969, 1970, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 1999/00, 2003, 2003/04, 2004/05.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 3 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 11 | 192 | 76% | 0% | 55% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1839 | 98% | 0% | 54% | 0% | 0% | 0% | 2% | 0.0 |
| 2010s | 10 | 2328 | 100% | 0% | 100% | 0% | 0% | 0% | 4% | 0.0 |
| 2020s | 5 | 1206 | 100% | 0% | 100% | 0% | 0% | 0% | 1% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1967 a 1987:  clubes
- 1988: 12 clubes
- 1989 a 1991:  clubes
- 1992 a 1994: 12 clubes
- 1995:  clubes
- 1996 a 2003/04: 12 clubes
- 2004/05 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1967 a 1995: 2
- 1996 a 2025/26: 3

**Nome oficial:**

- 1967 a 1987: Botswana League
- 1988 a 2001/02: Castle Super League
- 2003 a 2024/25: Premier League
- 2025/26: FNB Premiership

**Formato** (fases na ordem, do edicoes.csv):

- 1967 a 1979: sem jogos (só o campeão)
- 1980 a 1981: sem jogos (só o campeão e o vice)
- 1982 a 1987: sem jogos (só o campeão)
- 1988: sem jogos (só a tabela final)
- 1989: sem jogos (só o campeão)
- 1990: sem jogos (só a classificação incompleta)
- 1991: sem jogos (só o campeão)
- 1992: sem jogos (só a tabela final)
- 1993 a 1994: sem jogos (só a classificação incompleta)
- 1995 a 1996: sem jogos (só o campeão)
- 1997 a 1998: sem jogos (só a tabela final)
- 1999 a 1999/00: jogos incompletos (só os resultados que a página traz)
- 2000/01 a 2001/02: pontos corridos
- 2003 a 2004/05: jogos incompletos (só os resultados que a página traz)
- 2005/06 a 2014/15: pontos corridos
- 2015/16: pontos corridos + desempate
- 2016/17 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2003: Primeira fase (liga); Desempate do título (mata_mata, jogo_unico)
- 2015/16: Primeira fase (liga); Desempate do título (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 34 edições
- lista de campeões da RSSSF: 17 edições

**Observações das edições:**

- 1967: a RSSSF só traz o campeão ("Gaberones United"; Gaborone se chamava Gaberones até 1969)
- 1969: a RSSSF só traz o campeão
- 1970: a RSSSF só traz o campeão
- 1978: a RSSSF só traz o campeão
- 1979: a RSSSF só traz o campeão
- 1980: a RSSSF só traz o campeão e o vice (o Township Rollers ganhou o título depois de um protesto)
- 1981: a RSSSF só traz o campeão e o vice (o BDF XI ganhou o título com uma vitória dada contra o Police XI, que escalou jogador irregular; o Centre Chiefs terminou um ponto atrás)
- 1982: a RSSSF só traz o campeão
- 1983: a RSSSF só traz o campeão e uma tabela de novembro, do meio da temporada (o BDF XI na frente); o campeão foi o Township Rollers
- 1984: a RSSSF só traz o campeão
- 1985: a RSSSF só traz o campeão
- 1986: a RSSSF só traz o campeão
- 1987: a RSSSF só traz o campeão
- 1988: a RSSSF só traz a tabela final ("Reported Final Table")
- 1989: a RSSSF só traz o campeão
- 1990: a RSSSF só traz os dois primeiros da tabela final e dois jogos da fase final; rebaixado: Nico United ("NB: Nico United were relegated"), fora da classificação: a página não diz a posição nem o número de clubes da liga
- 1991: a RSSSF só traz o campeão e uma tabela de agosto, do meio da temporada
- 1992: a RSSSF só traz a tabela final
- 1993: a RSSSF só traz os dois primeiros da tabela final (empatados em pontos) e um jogo
- 1994: a RSSSF só traz os três primeiros e os dois últimos da tabela final, sem números
- 1995: a RSSSF só traz o campeão
- 1996: a RSSSF só traz o campeão e uma tabela do meio da temporada (o Notwane na frente)
- 1997: a RSSSF só traz a tabela final
- 1998: a RSSSF só traz a tabela final
- 1999: "Mini League" de transição, em turno único, sem acesso nem rebaixamento; a RSSSF avisa que o título "may not be official" (entra como a lista da RSSSF a conta; decisão do Guilherme, 16/12/2026, D-141); parte dos resultados é inferida pela RSSSF (17 jogos)
- 1999/00: vários jogos com o placar incerto na página ("[?]", "[inferred]", "also reported") e alguns sem resultado; a classificação é a tabela final; parte dos resultados é inferida pela RSSSF (4 jogos)
- 2000/01: parte dos resultados é inferida pela RSSSF (2 jogos)
- 2003: "Mini-League" em turno único, depois da briga entre as duas federações (BFA e BOSA), que adiou a 2002/03; o Police XI terminou na frente, mas com pontos ganhos num protesto, e o regulamento pedia 4 pontos de vantagem: houve um desempate, e o Mogoditshane Fighters ganhou (2-1)
- 2003/04: a página só traz uma tabela "reportada" (20 a 22 jogos por clube, com os resultados conhecidos desde 10 de maio), que não é a final: a classificação é incompleta (D-142): o campeão (BDF XI) e o vice (Police XI) que a página dá abaixo dela e, no fim, os dois últimos, que foram à repescagem com a 2ª divisão (fora do pacote): o Jwaneng Comets caiu e o Mochudi Centre Chiefs ficou; do 3º ao 10º a ordem final não é conhecida (a tabela reportada fica nas tabelas publicadas); parte dos resultados é inferida pela RSSSF (16 jogos)
- 2004/05: faltam alguns jogos na página (221 de 240); a classificação é a tabela final; parte dos resultados é inferida pela RSSSF (18 jogos)
- 2005/06: parte dos resultados é inferida pela RSSSF (1 jogo)
- 2015/16: o Centre Chiefs terminou 1 ponto à frente, mas a federação mandou jogar um desempate (o título não pode vir só de jogos decididos fora de campo): Township Rollers 5-1 no Centre Chiefs, campeão
- 2019/20: abandonado em 14 de junho de 2020 (covid-19); a tabela do abandono vale como final (Jwaneng Galaxy campeão)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Township Rollers: 16
- Gaborone United: 9
- BDF XI: 7
- Mogoditshane Fighters: 4
- Mochudi Centre Chiefs: 4
- Notwane FC: 3
- Extension Gunners: 3
- Jwaneng Galaxy: 3
- Police XI: 1
- ECCO City Greens: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1967 | Gaborone United | — |
| 1969 | Gaborone United | — |
| 1970 | Gaborone United | — |
| 1978 | Notwane FC | — |
| 1979 | Township Rollers | — |
| 1980 | Township Rollers | Extension Gunners |
| 1981 | BDF XI | Mochudi Centre Chiefs |
| 1982 | Township Rollers | — |
| 1983 | Township Rollers | — |
| 1984 | Township Rollers | — |
| 1985 | Township Rollers | — |
| 1986 | Gaborone United | — |
| 1987 | Township Rollers | — |
| 1988 | BDF XI | Extension Gunners |
| 1989 | BDF XI | — |
| 1990 | Gaborone United | Mochudi Centre Chiefs |
| 1991 | BDF XI | — |
| 1992 | Extension Gunners | TAFIC |
| 1993 | Extension Gunners | Gaborone United |
| 1994 | Extension Gunners | Township Rollers |
| 1995 | Township Rollers | — |
| 1996 | Notwane FC | — |
| 1997 | BDF XI | Gaborone United |
| 1998 | Notwane FC | BDF XI |
| 1999 | Mogoditshane Fighters | BDF XI |
| 1999/00 | Mogoditshane Fighters | Mochudi Centre Chiefs |
| 2000/01 | Mogoditshane Fighters | BDF XI |
| 2001/02 | BDF XI | Mogoditshane Fighters |
| 2003 | Mogoditshane Fighters | Police XI |
| 2003/04 | BDF XI | Police XI |
| 2004/05 | Township Rollers | Police XI |
| 2005/06 | Police XI | BDF XI |
| 2006/07 | ECCO City Greens | Mochudi Centre Chiefs |
| 2007/08 | Mochudi Centre Chiefs | Gaborone United |
| 2008/09 | Gaborone United | Mochudi Centre Chiefs |
| 2009/10 | Township Rollers | Mochudi Centre Chiefs |
| 2010/11 | Township Rollers | Mochudi Centre Chiefs |
| 2011/12 | Mochudi Centre Chiefs | Gilport Lions |
| 2012/13 | Mochudi Centre Chiefs | Nico United |
| 2013/14 | Township Rollers | BDF XI |
| 2014/15 | Mochudi Centre Chiefs | Orapa United |
| 2015/16 | Township Rollers | Mochudi Centre Chiefs |
| 2016/17 | Township Rollers | Jwaneng Galaxy |
| 2017/18 | Township Rollers | Jwaneng Galaxy |
| 2018/19 | Township Rollers | Jwaneng Galaxy |
| 2019/20 | Jwaneng Galaxy | Township Rollers |
| 2021/22 | Gaborone United | Township Rollers |
| 2022/23 | Jwaneng Galaxy | Gaborone United |
| 2023/24 | Jwaneng Galaxy | Township Rollers |
| 2024/25 | Gaborone United | TAFIC |
| 2025/26 | Gaborone United | Jwaneng Galaxy |

**Rebaixados marcados na classificação:** 81 em 32 edições (só onde a tabela publicada marca a queda); quem mais caiu: Jwaneng Comets (5), Mogoditshane Fighters (5), Prisons XI (5), TASC (4), Gilport Lions (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2005/06: ECCO City Greens -1
- 2013/14: BDF XI -6
- 2018/19: Gaborone United -3
- 2019/20: Notwane FC -6
- 2019/20: Extension Gunners -6
- 2019/20: Molepolole City Stars -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bot-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 6)

- **bots2014 · 401:** «[Mar 11]» → «[Apr 11]»: rodada 28 em abril (Soccerway: 11/04/2014), não em março
- **bots2014 · 403:** «[Mar 12]» → «[Apr 12]»: rodada 28 em abril (Soccerway: 12/04/2014), não em março
- **bots99 · 99:** «[May 16-29;» → «[May 16-May 29;»: intervalo de datas (16 a 29/05): o dia de cada jogo não é conhecido
- **bots99 · 120:** «[ppd]» → «[postponed]»: jogo adiado: a data não é a de cima (e o "ppd" não é autor de gol do jogo de cima)
- **bots01 · 170:** «[between Feb 26 and Mar 9]» → «[between Feb 26-Mar 9]»: intervalo de datas: o dia não é conhecido
- **bots05 · 353:** «[inferred, before Jun 28]» → «[played before Jun 28; inferred]»: antes de 28/06: o dia não é conhecido (o texto não é autor de gol do jogo de cima)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 6)

- **1999/00 · bots00:67:** [descartado] jogo de "Other Matches" (sem data) que repete o da rodada 7 (Comets 0-0 Rollers): fica o da rodada
- **1999/00 · bots00:68:** [descartado] jogo de "Other Matches" (sem data) que repete o da rodada 9 (Gunners 1-2 Comets [inferred]; o Comets manda o 2º jogo em 15/03): fica o da rodada
- **1999/00 · bots00:56:** [descartado] jogo de "Other Matches" (sem data) que repete o da rodada 9 (BDF XI 1-2 Fighters; a página diz só "Fighters bt BDF [?]"): fica o da rodada
- **2011/12 · ogol:2132528:** [data = 2012-07-03] data do Soccerway (03/07/2012; o ogol dá 07/07, o mesmo dia de outro jogo do Mogoditshane)
- **2011/12 · ogol:2132523:** [data = 2012-07-03] data do Soccerway (03/07/2012; o ogol dá 04/07)
- **2015/16 · bots2016:477:** [nota = campo neutro: Lobatse Sports Complex (Lobatse)] desempate em campo neutro (bots2016: "[Aug 11, Lobatse Sports Complex]")

### Divergências entre fontes já explicadas (`EXPLICACOES`, 3)

- **2011/12:** os jogos vêm do ogol (a página da RSSSF só traz a tabela final); seis clubes não fecham com a tabela da RSSSF por 1 a 4 gols (Mochudi Centre Chiefs, BDF XI, Mogoditshane Fighters, Union Flamengo Santos, Great North Tigers, FC Satmos): placares diferentes entre as duas fontes, sem terceira fonte para dizer qual
- **2003:** "Tafic lost 2-3" (rodada 4): a página não diz o adversário, o jogo fica de fora
- **2023/24:** as rodadas 13 e 14 foram boicotadas pela maioria dos clubes: 12 jogos com derrota por 0-0 para os dois ("awarded 0-0 loss to both"), que a tabela conta

### Identidade dos clubes

Regras em `coleta/bot-1/clubes_bot.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Botswana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome de hoje ou o mais usado pela RSSSF recente ("Township Rollers", "Gaborone United", "BDF XI");
- as páginas abreviam os nomes nas rodadas ("Rollers", "GU", "Chiefs", "Fighters", "Gunners", "Nico U"): cada grafia na
  regra do clube;
- o mesmo clube com outro nome é um só (decisão D-29 a), pelas notas das páginas da RSSSF:
  Extension Gunners = LCS Gunners = Lobtrans Gunners ("Extension Gunners were renamed Lobtrans Gunners", 2005;
  "Lobtrans Gunners changed name to Extension Gunners", 2007/08); Gilport Lions = BMC ("Botswana Meat Commission changed
  name to Gilport Lions", 2015/16); Police XI = Wonder Sporting ("Wonder Sporting were renamed Police XI on Jan 29",
  2013/14); Molepolole City Stars = Sharps Shooting Stars (2019/20); MR Highlanders = BR Highlanders ("renamed
  Mahalapye Railway Highlanders", 2019/20); Security Systems = Tsholofelo Rolling Boys (2016/17); Union Flamengo Santos =
  Uniao Flamengo Santos = Gabane Santos ("Gabane Santos were renamed Flamengo Santos", 2004/05; "Uniao Flamengo Santos
  were renamed Union Flamengo Santos", 2021/22); Mochudi Centre Chiefs = Centre Chiefs = Pitse Centre Chiefs ("Pitse
  Centre Chiefs later became Mochudi Centre Chiefs", 1994); Notwane FC = Notwane PG = PG Notwane; Motlakase Power Dynamos =
  Motlakase (2009/10);
- nome que já existia no banco leva a cidade: "Black Lions de Gaborone" (o Black Lions da Jamaica está na jam-1);
- ficaram separados (sem fonte que os junte): Orapa Wanderers e Orapa United (a página de 2012/13: "Orapa United are a
  2012 merger of Orapa Bucs, Orapa Wanderers, Orapa Swallows ..."; fusão = clube novo); Boteti Young Fighters e Mokgosi
  Young Fighters; Masitaoka FC (que vendeu a vaga ao Mochudi Centre Chiefs em 2024/25); Copper Chiefs e W/Chiefs (1988).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a liga da época colonial (Bechuanaland Union, 1949 a 1977), os anos sem campeão conhecido (1966, 1968, 1971 a 1977), a 2020/21 (não teve campeonato), a 2026/27 (em andamento), as copas e as divisões de baixo.
- **Edições sem jogos** (24): 1967, 1969, 1970, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1967 a 1998: quase só o campeão (a RSSSF não tem página de 1967 a 1979, 1982, 1984 a 1987, 1989 e 1995; 1980 e 1981 com o vice; 1983, 1991 e 1996 com uma tabela do meio da temporada; 1990, 1993 e 1994 com o topo da tabela; 1988, 1992, 1997 e 1998 com a tabela final). Fonte que resolveria: o arquivo da BFA ou o Mmegi e o Daily News.
- Jogos incompletos ou incertos em 1999, 1999/00 (placares [?] e [inferred]), 2003 (a mini liga), 2003/04 (só uma tabela reportada; campeão e vice pela página) e 2004/05 (221 de 240 jogos). 2011/12: os jogos vêm do ogol (a RSSSF só traz a tabela); seis clubes não fecham por 1 a 4 gols (sem terceira fonte).
- Decisões do Guilherme (16/12, opção A): a mini liga de transição de 1999 entra, com a nota (a RSSSF: this title may not be official); 1967, 1969 e 1970 entram sem jogos. Desempates do título: 2003 (Fighters x Police) e 2015/16 (Township Rollers x Centre Chiefs).
- A lista de campeões da Wikipédia en copia a da RSSSF (não é fonte independente). Artilheiros só nas 4 temporadas com duas fontes (COD1-009); autores dos gols em parte dos jogos; cartões, nenhum.
- Identidade a conferir: Extension Gunners = LCS Gunners = Lobtrans Gunners; Gilport Lions = BMC; Police XI = Wonder Sporting; Molepolole City Stars = Sharps Shooting Stars; MR Highlanders = BR Highlanders; Security Systems = Tsholofelo Rolling Boys; Union Flamengo Santos = Gabane Santos; separados: Orapa Wanderers e Orapa United (fusão de 2012), Boteti e Mokgosi Young Fighters. Nome com a cidade: Black Lions de Gaborone (o da Jamaica está na jam-1).
- Revisão de 24/12 (BOT1-001 a 017): feita. Ficam: 1990, o Nico United rebaixado só na observação da edição (sem posição conhecida); os 2 confrontos triplos de 1999/00 (Fighters x Gunners, Satmos x Chiefs), com a nota, e os jogos que faltam na página de 1999/00.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/bot-1.md`):

- BOT1-001 (alta) B rebaixados (faltam) — 1990; 1992; 1993; 1996; 2000/01; 2004/05; 2005/06; 2008/09; 2009/10; 2010/11; 2011/12: Wikipédia fr, "Tableau d'honneur" (relégué1..3): 2004/05 Union Flamengo Santos; 2005/06 e 2008/09 Mogoditshane Fighters; 2009/10 Killer Giants; 2010/11 Motlakase; 2011/12 Police XI (6 temporadas; as outras 15 batem: revi
- BOT1-002 (alta) B rebaixados (a mais) — 2011/12: RSSSF bots2012: "14.Notwane FC ... Relegated" e "NB: Notwane were later reinstated as both Police XI and promoted side Security Systems ... were refused admission"; Wikipédia fr 2011-2012, Tableau d'honneur: relégués FC 
- BOT1-003 (alta) B classificação (tabela reportada) — 2003/04: RSSSF bots04: "Reported Table (progressed with known results since May 10)"; "Champions: Botswane Defence Force / Runners-Up: Police XI / Relegation Playoff: Comets, Centre Chiefs"; "NB: obviously there must be a mistake
- BOT1-004 (media) C jogos (repetidos) — 1999/00; 2001/02; 2004/05: RSSSF bots00: blocos "Other Matches" sem data (Chiefs 2-0 Fighters, Fighters 3-2 Gunners, Satmos drw GU, Fighters bt BDF, Comets 0-0 Rollers, Comets 2-1 Gunners) que repetem jogos das rodadas (Round 7 "Comets 0-0 Rollers
- BOT1-005 (media) C datas (mês errado na página) — 2013/14: Soccerway: os 8 jogos da "Round 28" em 11 e 12/04/2014, com os mesmos placares; RSSSF bots2014 "Round 28 [Mar 11] ... [Mar 12]" (erro de digitação da página; o ogol não casou esses jogos: 232 de 240) | SUGESTÃO: 2014-04-
- BOT1-006 (media) C datas (cabeçalho com texto) — 1999; 2000/01; 2004/05: RSSSF bots99 "[May 16-29; inferred scores (home/away unclear)]"; bots01 "[between Feb 26 and Mar 9]"; bots05 "[inferred, before Jun 28]". O leitor toma o 1º dia do intervalo ou herda a data de cima (é o RC5-083/LBY1-017)
- BOT1-007 (baixa) C jogos (placares inferidos) — 1999; 1999/00; 2000/01; 2003/04; 2004/05; 2005/06: RSSSF bots99 "[inferred scores (home/away unclear)]"; bots04 "Table (based on known and inferred results)"; bots05 "[inferred]" | SUGESTÃO: manter, mas pôr na observação da edição "parte dos placares é inferida pela RSSS
- BOT1-008 (baixa) C datas e mandos x Soccerway — 2010/11 a 2025/26: Soccerway (feed da página de resultados) x pacote: revisao/BOT1/sw_x_pacote.txt; RSSSF bots2016 "[Aug 11, Lobatse Sports Complex]" | SUGESTÃO: 2011/12 Mogoditshane x Gaborone United e Rollers x Gilport em 2012-07-03 (Soc
- BOT1-009 (baixa) C rodada (desempate) — 2003; 2015/16: RSSSF bots03 "Championship Playoff [Aug 6]"; bots2016 "Championship Playoff" (sem rodada). É o CGO1-023/GUI1-012 | SUGESTÃO: rodada vazia nos jogos da fase "Desempate do título"; fonte: https://www.rsssf.org/tablesb/bots
- BOT1-010 (baixa) A pontos por vitória — 1993; 1994; 1995: RSSSF bots93 "Top Final Table: 1.Lobatse Extension Gunners 22 29 / 2.Gaberone United 22 29": 29 pontos em 22 jogos é número de 2 por vitória (1988: 31; 1992: 30); com 3 seria um campeão com 8 ou 9 vitórias. A 1ª tabela c
- BOT1-011 (baixa) A num_clubes — 1967 a 1996 (parciais); 2003: RSSSF bots03 (12 clubes na Mini-League: BMC, Gunners, Fighters, Notwane, Satmos, TASC, Comets, BDF, Prisons, Police, Tafic, Chiefs); bots93 e bots94 (liga de 12: "11.Centre Chiefs / 12.Comets"). É o ZAM1-023/GUI1-014 | S
- BOT1-012 (baixa) C resultado (bt/lt como W.O.) — 1999/00; 2003; 2003/04; 2004/05: RSSSF bots00 "Comets lt Police", bots04 "Comets lt Police": é só o vencedor, não W.O. É o CIV1-014/GUI1-011 | SUGESTÃO: o código que a coleta adotar no CIV1-014 (vitória sem placar, não W.O.); fonte: https://www.rsssf.or
- BOT1-013 (baixa) E país novo (nome) — todas: os outros países da CAF estão em português ("Zâmbia", "Guiné", "Líbia", "Costa do Marfim"); em português do Brasil o país é "Botsuana" (a própria competição se chama "Campeonato Botsuanês") | SUGESTÃO: pais_nome "Botsuan
- BOT1-015 (baixa) E clubes (cidade) — 1988; 2023/24; 2024/25: Wikipédia en 2023-24 Botswana Premier League, tabela "Club / City / Town": "VTM FC | Gaborone | Promoted"; W/Chiefs (1988) sem fonte | SUGESTÃO: VTM FC: South-East, Gaborone; W/Chiefs fica sem cidade, com a nota "nome co
- BOT1-016 (baixa) E clubes (nome de época) — 2013/14: RSSSF bots2014 "[*] Wonder Sporting were renamed Police XI on Jan 29"; Wikipédia en Wonder Sporting Club: "merged on 28 January 2014 with Botswana Police XI SC to Police XI FC"; o Soccerway chama o clube de Wonder Sporti
- BOT1-017 (alta) A título 1999 (mini liga) — 1999: RSSSF botschamp "[*1] includes 1999 transitional mini league without promotion/relegation; this title may not be official"; as Wikipédias en, fr, es, pt e de contam o título (copiam a RSSSF); prova nova: na Liga dos Camp

## 10. Arquivos e comandos

Código em `coleta/bot-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição da 1ª divisão de Botswana no ogol ("Botswana Premier League") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional de Botswana para data/coleta/bot-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Botswana, em inglês ("Botswana Premier League") e em |
| `clubes_bot.py` | Identidade dos clubes de Botswana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional de Botswana (bot-1): de 1967 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Botswana, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional de Botswana e grava o pacote em data/coleta/bot-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/bot-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/bot-1/wikipedia/en_<temporada>.txt; sem ele, o |

- Fontes baixadas: `data/coleta/bot-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-bot-1/`.
- Pacote: `data/coleta/bot-1/pacote/`; relatório: `docs/coleta/bot-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/bot-1/baixar_ogol.py
python coleta/bot-1/baixar_rsssf.py
python coleta/bot-1/baixar_wikipedia.py
python coleta/bot-1/importar.py
python coleta/bot-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py bot-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

