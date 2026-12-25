# Campeonato Granadino (`grn-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/grn-1/pacote/`, do código `coleta/grn-1/` e do relatório `docs/coleta/grn-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 35, de 1962 a 2025; 9 sem jogos.
- **Jogos:** 1642 (1602 com placar); **gols:** 5197; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 35; **artilheiros:** 1 edições com artilheiro (1 linhas, com empates).
- **Classificação final:** 34 edições; **tabelas publicadas guardadas para conferência:** 247 linhas.
- **No banco:** ainda não; **último commit do pacote:** cfdf9236b.
- **Observação da competição:** 1ª divisão de Granada (Premier League / Premier Division) de 1962 a 2025, uma edição por título da lista de campeões da RSSSF (30 títulos), e as 5 edições sem campeão que têm página (2004, 2009, 2010, 2016 e 2019/20). Até 1997 quase só o campeão; de 1998 em diante os jogos das páginas da RSSSF.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Granada (grn-1), uma por título, como na lista de campeões da RSSSF (tablesg/grenadachamp.html,
30 títulos de 1962 a 2025). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A):

- os 30 títulos e as 5 edições sem campeão que têm página (2004, 2009 e 2010 abandonadas, 2016 sem final, 2019/20 abandonada
  depois de um jogo), com os jogos da página;
- 1962 a 1997 quase só o campeão (1986 com a tabela final; 1998 com a final); "not known" e "no competition" sem edição;
- de cada página só a 1ª divisão (Premier League / Premier Division); as copas, a 1ª e a 2ª divisões de baixo, as ligas
  regionais e a GFA Club Championship de 2020 (o torneio que ficou no lugar do campeonato) ficam de fora; 2026, em andamento,
  também.
```

**Edições:** 35, uma por título, como a lista de campeões da RSSSF (`grenadachamp.html`, 30 títulos de 1962 a 2025; os anos "not known" e "no competition" sem edição), e as 5 edições sem campeão que têm página (2004, 2009 e 2010 abandonadas, 2016 sem final, 2019/20 abandonada depois de um jogo). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página só a 1ª divisão; as copas, as divisões de baixo, as ligas regionais e a GFA Club Championship de 2020 ficam de fora; 2026, em andamento, também.

**Clubes:** nomes e identidades no começo de `coleta/grn-1/clubes_grn.py` (sem os nomes de patrocinador; SAFL = St. Andrew's Football League, o campeão de 1999).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 16.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2005.
- **Edições sem tabela para conferir** (18): 1962, 1975/76, 1982, 1984, 1986, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2006, 2009.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 9): 1995, 1998, 1999, 2000, 2002, 2003, 2004, 2006, 2009.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2010 (88 de 84), 2017/18 (111 de 108), 2021/22 (90 de 89), 2023/24 (90 de 73).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 3 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 6 | 39 | 8% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 411 | 81% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 834 | 100% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 4 | 358 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1962 a 1984: 0 clubes
- 1986: 9 clubes
- 1994: 0 clubes
- 1995: 2 clubes
- 1996 a 1997: 0 clubes
- 1998: 2 clubes
- 1999: 10 clubes
- 2000 a 2001: 8 clubes
- 2002 a 2008: 10 clubes
- 2009: 6 clubes
- 2010 a 2016: 10 clubes
- 2017/18: 11 clubes
- 2018/19: 10 clubes
- 2019/20: 8 clubes
- 2021/22 a 2025: 10 clubes

**Pontos por vitória:**

- 1962 a 1986: 2
- 1994 a 2025: 3

**Nome oficial:**

- 1962 a 2025: Campeonato de Granada <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1962 a 1984: só o campeão
- 1986: sem jogos (só a tabela final)
- 1994: só o campeão
- 1995: jogos incompletos; pontos corridos
- 1996 a 1997: só o campeão
- 1998: jogos incompletos; mata-mata
- 1999 a 2000: jogos incompletos; pontos corridos
- 2001: sem jogos (só a tabela final)
- 2002 a 2004: jogos incompletos; pontos corridos
- 2005: pontos corridos
- 2006: jogos incompletos; pontos corridos
- 2007 a 2008: pontos corridos
- 2009: jogos incompletos; pontos corridos
- 2010 a 2015: pontos corridos
- 2016: pontos corridos + mata-mata
- 2017/18 a 2025: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2016: Primeira fase (liga); Semifinal (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 24 edições
- lista de campeões da RSSSF: 10 edições

**Observações das edições:**

- 1962: só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada
- 1975/76: só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada
- 1982: só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada
- 1984: só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada
- 1986: só a tabela final da página (grenada86), sem os jogos
- 1994: só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada
- 1995: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1996: só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada
- 1997: só o campeão (lista da RSSSF, grenadachamp.html): a RSSSF não tem os jogos desta temporada
- 1998: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1999: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2000: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2001: só a tabela final da página (grenada01), sem os jogos
- 2002: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2003: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2004: jogos incompletos: a página da RSSSF tem só parte dos jogos; campeonato abandonado (lista da RSSSF: "abandoned"; o Police SC, da 2ª divisão, ganhou um torneio alternativo), sem título
- 2006: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2009: jogos incompletos: a página da RSSSF tem só parte dos jogos; campeonato abandonado (lista da RSSSF: "abandoned"), sem título
- 2010: campeonato abandonado (lista da RSSSF: "abandoned"; o Paradise ficou com o prêmio do 1º lugar), sem título
- 2016: campeonato sem final (lista da RSSSF: "not finished": só dois dos quatro primeiros jogaram a decisão; não se sabe se o título foi do Paradise, do Hard Rock ou de ninguém), sem título (D-214); a Wikipédia en da temporada diz "By default, Hard Rock won the league title after beating St. John's Sports 4-0 on aggregate in their semifinal series. St. John's was the default runner-up", sem citar fonte, e a lista da mesma Wikipédia dá "not finished"
- 2019/20: campeonato abandonado depois de um jogo (lista da RSSSF: "abandoned"; no lugar houve a GFA Club Championship, que fica de fora), sem título

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Queens Park Rangers: 7
- Hurricanes FC: 6
- Paradise FC: 6
- Hard Rock (Granada): 3
- GBSS: 2
- Green Street: 1
- Carenage FC: 1
- Seven Seas Rock City: 1
- Fontenoy United: 1
- SAFL: 1
- St. John's Sports: 1
- Sem campeão: 2004, 2009, 2010, 2016, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1962 | Green Street | — |
| 1975/76 | Queens Park Rangers | — |
| 1982 | Queens Park Rangers | — |
| 1984 | Queens Park Rangers | — |
| 1986 | Carenage FC | Honved (Granada) |
| 1994 | Queens Park Rangers | — |
| 1995 | Queens Park Rangers | — |
| 1996 | Queens Park Rangers | — |
| 1997 | Seven Seas Rock City | — |
| 1998 | Fontenoy United | SAFL |
| 1999 | SAFL | Fontenoy United |
| 2000 | GBSS | St. John's Sports |
| 2001 | GBSS | Hurricanes FC |
| 2002 | Queens Park Rangers | — |
| 2003 | Hurricanes FC | Paradise FC |
| 2004 | — | — |
| 2005 | Paradise FC | Fontenoy United |
| 2006 | Hurricanes FC | Queens Park Rangers |
| 2007 | Paradise FC | Hurricanes FC |
| 2008 | Hurricanes FC | Eagles Super Strikers |
| 2009 | — | — |
| 2010 | — | — |
| 2011 | Hard Rock (Granada) | Paradise FC |
| 2012 | Hard Rock (Granada) | Paradise FC |
| 2013 | Hard Rock (Granada) | Paradise FC |
| 2014 | Paradise FC | Hurricanes FC |
| 2015 | Hurricanes FC | Paradise FC |
| 2016 | — | — |
| 2017/18 | Hurricanes FC | Paradise FC |
| 2018/19 | Paradise FC | St. John's Sports |
| 2019/20 | — | — |
| 2021/22 | Hurricanes FC | Paradise FC |
| 2023/24 | Paradise FC | Queens Park Rangers |
| 2024/25 | Paradise FC | St. John's Sports |
| 2025 | St. John's Sports | Paradise FC |

**Rebaixados marcados na classificação:** 43 em 20 edições (só onde a tabela publicada marca a queda); quem mais caiu: Eagles Super Strikers (5), Happy Hill SC (4), Police (Granada) (3), Ball Dogs (3), Chantimelle FC (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/grn-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 26)

- **grenada2021 · 52:** «[May 8]» → «[May 8, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 54:** «[Jun 29]» → «[Jun 29, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 56:** «[Jul 14]» → «[Jul 14, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 99:** «[Jul 10]» → «[Jul 10, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 104:** «[Jul 21]» → «[Jul 21, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 115:** «[Jul 27]» → «[Jul 27, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 118:** «[Jul 28]» → «[Jul 28, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 155:** «[Aug 14]» → «[Aug 14, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 160:** «[Aug 17]» → «[Aug 17, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 61:** «[May 15]» → «[May 15, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 68:** «[May 22]» → «[May 22, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 75:** «[May 29]» → «[May 29, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 82:** «[Jun 12]» → «[Jun 12, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 89:** «[Jun 19]» → «[Jun 19, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 107:** «[Jul 24]» → «[Jul 24, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 140:** «[Jul 31]» → «[Jul 31, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2021 · 147:** «[Aug 7]» → «[Aug 7, 2021]»: data sem o ano, antes das de 2022 na página
- **grenada2014 · 136:** «[Apr 24]» → «[Aug 24]»: erro de digitação da página (o ogol dá 24/08/2014)
- **grenada2016 · 60:** «[Aug 17?]» → «[Aug 17]»: a data com "?" da página é a do ogol (17/08/2016)
- **grenada2016 · 89:** «[Aug 17?]» → «[Aug 17]»: a data com "?" da página é a do ogol (17/08/2016)
- **grenada2013 · 121:** «[Aug 3?]» → «[Aug 4]»: a página põe "Aug 3?"; o ogol dá 04/08/2013
- **grenada95 · 12:** «Known result [just before Oct 18]» → «[date unknown]»: resultado sem data (pouco antes de 18/10/1995)
- **grenada99 · 27:** «[Jul 11-13]» → «[date unknown]»: bloco de várias rodadas numa data só
- **grenada99 · 36:** «[Mid-July]» → «[date unknown]»: bloco de várias rodadas numa data só
- **grenada99 · 50:** «[remaining match first 9 rounds]» → «[date unknown]»: bloco de várias rodadas numa data só
- **grenada99 · 59:** «[Aug - Sep 5]» → «[date unknown]»: bloco de várias rodadas numa data só

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **2002 · grenada02:28:** tabela depois da 1ª rodada: não é a classificação
- **2021/22 · grenada2021:220:** a "Original Final Table", de antes de três vitórias do Chantimelle serem dadas aos adversários (a "Final Table" da página, a de depois, é a que vale)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 23)

- **1986:** só a tabela final da página (grenada86, da "The Grenadian Voice" de 1987), com os nomes como a fonte dá; 2 pontos por vitória
- **1998:** a página só tem a final da Heineken League (Fontenoy United 3-2 St. Andrew's Football League)
- **1999:** a página tem a tabela (16 ou 17 jogos dos 18) e parte dos jogos; o campeão da lista, "St. Andrews Football League", é o clube SAFL ("Cable Vision SAFL won the championship")
- **2001:** só a tabela final da página (grenada01), sem os jogos
- **2002:** a página tem só a 1ª rodada e o campeão (Queens Park Rangers)
- **2004:** campeonato abandonado: a página tem poucos jogos e uma tabela do começo
- **2005:** St. John's Sports x Hurricanes "drw" entra como empate sem placar ("[0-0?, 1-1?, 2-2?]"); Springs "lt" Hurricane (vitória sem placar) fica sem gols, e a tabela diverge nos gols do Hurricanes e do Springs
- **2005:** artilheiro: Nigel Bishop (GBSS), 15 gols (RSSSF, "Topscorers", e Wikipédia en, GFA Premier League; GRN1-007)
- **2014:** os dois jogos de "[Apr 24]" da rodada 10 são de 24/08/2014 (erro de digitação da página; o ogol dá 24/08; GRN1-018)
- **2000:** Paradise rebaixado (8º e último): em 2001 está na 2ª divisão (grenada01, "Second Level": "3.Paradise"; GRN1-001)
- **1995:** o único resultado conhecido ("Known result [just before Oct 18]"): Queens Park Rangers 1-0 Eagles Super Strikers, sem data (GRN1-012)
- **2009:** campeonato abandonado: a página tem 3 jogos
- **2010:** campeonato abandonado (o Paradise ficou com o prêmio do 1º lugar): a classificação é a tabela da página
- **2010:** os últimos jogos são de 22 e 23/01/2011 ("[Jan 22]"): a edição vai de 2010 a 2011 (GRN1-011)
- **2016:** sem final: a fase regular completa e a decisão ("Championship Playoff") entre os quatro primeiros, que só dois jogaram; a lista não dá o título a ninguém (D-214: sem título, com a dúvida na observação da edição)
- **2016:** classificação pela D-02 (GRN1-005): números de todos os jogos (a semifinal entra) e a fase alcançada: o Hard Rock, que venceu a semifinal, em 1º; os outros semifinalistas depois, pelos pontos
- **2018/19:** Eagles Super Strikers x Happy Hill: "declared void; awarded as a 0-0 loss to both clubs": fica como decidido fora de campo, sem gols, e conta derrota para os dois, como a tabela (GRN1-019)
- **2019/20:** campeonato abandonado depois de um jogo; a GFA Club Championship de 2020, que ficou no lugar, fica de fora
- **2019/20:** a classificação é a "Table at abandonment" da página, com os 8 clubes (GRN1-010)
- **2021/22:** três vitórias do Chantimelle foram dadas aos adversários depois da temporada ("awarded 0-3, originally ..."); vale a "Final Table" da página, e a "Original Final Table" fica fora da conferência
- **2021/22:** as rodadas 1 a 12 (maio a agosto, sem o ano na página) são de 2021, como o ogol dá (GRN1-003)
- **2023/24:** Happy Hill SC e Sunsetters saíram (ou foram excluídos) no meio: os resultados deles no 2º turno foram anulados, e eles ficam no fim da classificação, sem posição na página
- **2023/24:** Happy Hill SC rebaixado: em 2024/25 joga a 2ª divisão (grenada2024, "Division I": "8.Happy Hill SC ... [R]"); o Sunsetters some sem prova de rebaixamento e fica sem a marca (GRN1-001)

### Identidade dos clubes

Regras em `coleta/grn-1/clubes_grn.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Granada: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesg/grenadachamp.html, em data/coleta/grn-1/rsssf/) e as páginas das temporadas (a cidade vem da lista e das páginas;
sem cidade, fica vazia). Os nomes de patrocinador saem ("Anchor", "Capital Bank", "Cape Bank", "Carib", "ASOMS", "Andall",
"Demerara Mutual Life", "Cable Vision", "VanSigns", "Dano", "Sunshine Flour", "Campari", "Beacon", "D'Sports"):
- Queens Park Rangers = QPR = Queens Park Rangers FC 1969 (River Road); Hurricanes FC = Hurricane (FC, SC) = Hurricanes SC
  (Victoria); Paradise FC = Paradise FC International (Grenville); GBSS = Grenada Boys Secondary School = Grenada Boys =
  "Demerara" (1999) (St. George's); SAFL = St. Andrew's Football League = St. Andrews FL = Cablevision (Grenville: o campeão
  de 1999 da lista, "St. Andrews Football League", é este clube); St. John's Sports = St Johns Sport(s) (Gouyave); Fontenoy
  United = Fontenoy U; Eagles Super Strikers = Superstrikers; Happy Hill SC; Springs; Carenage FC = Carenage (o campeão de
  1986; "earlier known as Carenage United"); Morne Jaloux; FC Camerhogne; TAMCC = T.A. Marryshow Community College; New
  Hampshire United = Hampshire United; South Stars = South Star; St. David's United;
- 1986 (grenada86): os nomes da tabela, como a fonte dá ("table and team names as given by source");
- homônimo de clube do banco leva o país: Boca Juniors, Police e Shamrock (Granada); Honved (Granada), pelo Honvéd da
  Hungria, e Hard Rock (Granada), pelo Hardrock FC da zim-1 (nome único da D-35; GRN1-008, GRN1-009).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (9) e com parte dos jogos (9):** até 1997 só o campeão (1986 só a tabela final); 1998 a 2006 e 2009 com parte dos jogos (2001 só a tabela).
- **Edições sem jogos** (9): 1962, 1975/76, 1982, 1984, 1986, 1994, 1996, 1997, 2001.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1962 a 1997 só o campeão (1986 só a tabela final; 1995 com o único jogo conhecido, QPR 1-0 Eagles, sem data); 1998 a 2006 e 2009 com parte dos jogos (2001 só a tabela). Fonte que resolveria: a GFA (Grenada Football Association) ou a The Grenadian Voice / Grenada Informer da época.
- 2004, 2009, 2010, 2016 e 2019/20 sem campeão (abandonados ou sem final; 2016 sem título, com a dúvida na observação, D-214 A). 2005: a tabela diverge dos jogos nos gols do Hurricanes e do Springs (o "lt" sem placar; o "drw" entra como empate sem placar conhecido), explicada. 2018/19: o "loss to both" conta derrota para os dois, e a tabela fecha. 2019/20: a classificação é a tabela da parada. 2021/22: vale a tabela de depois da punição ao Chantimelle.
- Identidades: sem os nomes de patrocinador; SAFL = St. Andrew's Football League (o campeão de 1999 da lista); GBSS = Grenada Boys Secondary School. Homônimos com o país (D-35): "Honved (Granada)" (pelo Honvéd da hun-1) e "Hard Rock (Granada)" (pelo Hardrock FC da zim-1).
- Aberto: GRN1-023 (banco e painel: a bandeira de Granada e os escudos; na carga, o Honved (Granada) e o Hard Rock (Granada) não podem herdar escudo de outro país).
- Fora a GFA Club Championship de 2020 e 2026 (em andamento). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-grn-1/).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/grn-1.md`):

- RC5-188 (baixa) B classificação (ordem da tabela) — 1999: grenada99 'Final Table': ' 7.Sunshine Flour Happy Hill 16 7 3 6 25-26 24' e ' 8.Capital Bank Hurricane 17 7 3 7 24-23 24' (tabelas_publicadas.csv do pacote igual). O importar.py refaz a ordem da tabela única por pontos, 
- RC5-192 (baixa) A edição (num_clubes) — 2019/20: grenada2020 'Table at abandonment' com 8 clubes (Paradise ... SAB Spartans) | SUGESTÃO: num_clubes 8; fonte: https://www.rsssf.org/tablesg/grenada2020.html ; mexer em: coleta/grn-1/importar.py (num_clubes pela classifica

## 10. Arquivos e comandos

Código em `coleta/grn-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Granada para data/coleta/grn-1/rsssf/: a lista de campeões |
| `clubes_grn.py` | Identidade dos clubes da 1ª divisão de Granada: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Granada (grn-1), uma por título, como na lista de campeões da RSSSF (tablesg/grenadachamp.html, |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Granada, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Granada e grava o pacote em data/coleta/grn-1/pacote/ e o relatório em docs/coleta/grn-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Granada nas páginas da RSSSF (data/coleta/grn-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Granada não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/grn-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-grn-1/`.
- Pacote: `data/coleta/grn-1/pacote/`; relatório: `docs/coleta/grn-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/grn-1/baixar_rsssf.py
python coleta/grn-1/importar.py
python coleta/grn-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py grn-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

