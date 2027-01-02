# Campeonato Cingalês (`sri-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/sri-1/pacote/`, do código `coleta/sri-1/` e do relatório `docs/coleta/sri-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 35, de 1985 a 2021; 11 sem jogos.
- **Jogos:** 2170 (2150 com placar); **gols:** 6339; **gols com autor:** 140 (2%); **cartões:** 0.
- **Clubes:** 50; **artilheiros:** 8 edições com artilheiro (8 linhas, com empates).
- **Classificação final:** 26 edições; **tabelas publicadas guardadas para conferência:** 363 linhas.
- **No banco:** ainda não; **último commit do pacote:** 591b94de.
- **Observação da competição:** a 1ª divisão do Sri Lanka de 1985 a 2021/22: as 35 edições da lista de campeões da RSSSF (Colombo Football League 1985-1988, Bristol League 1989-1998/99, Premier League 1999/00-2008/09, Champions League 2009/10-2018/19, Super League 2021); os anos antigos só com o campeão ou com parte da tabela; a Super League de 2026 entra quando acabar

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 35. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões inteira da RSSSF (`srilankachamp.html`, "Number of Titles (35)", atualizada em 11/08/2026), de 1985 a 2021/22. A Colombo Football League (1985 a 1988) conta como 1ª divisão, como na RSSSF e na Wikipédia. Os nomes da liga: Colombo Football League (1985 a 1988), Bristol League / Super League (1989 a 1998/99), Premier League (1999/00 a 2008/09), Champions League (2009/10 a 2018/19) e Super League (2021). Títulos: Saunders SC 12, Ratnam SC 5, Renown SC (Colombo) 4, Colombo FC 3, Negombo Youth SC 2, Blue Star SC 2, Defenders FC 2, Old Bens SC 1, Pettah United SC 1, Don Bosco SC (Negombo) 1, Blue Eagles SC (Colombo) 1, Solid SC 1.

**Fontes:** RSSSF (`data/coleta/sri-1/rsssf/`, pasta `tabless/`: a lista de campeões, as 27 páginas de temporada que ela liga e a lista de datas de fundação dos clubes, `srilankafound.html`); a temporada de cada página vem do rótulo da lista ("1988/89" é a de 1989; "2003/04" é a de 2003; "2012/13" é a de 2013; "2015/16" é a de 2015; ver `ler_rsssf.ARQUIVO`); ogol (competição "liga-sri-lanka": jogos só em 2010/11, 2011/12, 2017/18, 2018/19 e 2021, com os rótulos deslocados, "2011" = 2010/11, "2018" = 2017/18; `fontes.OGOL_EDICAO`; `data/coleta/sri-1/ogol/` e `data/cache/ogol-sri-1/`); Wikipédia em inglês (o artigo "Sri Lanka Champions League", com a lista de campeões, os vices e os artilheiros; o "Sri Lanka Super League"; as temporadas, com a tabela em 2010/11, 2011/12, 2013, 2014/15, 2015, 2016/17, 2017/18, 2018/19 e 2021, a matriz em 2016/17 e 2021 e as caixas de jogo de 2021; os artigos dos clubes em `data/coleta/sri-1/wikipedia/clubes/`).

**Clubes:** 50, todos do Sri Lanka (país novo: SRI, o código da FIFA). Nome atual sem o patrocínio. Identidade pela regra D-29 a (motivos no `coleta/sri-1/clubes_sri.py`): Defenders FC = Army SC (renomeado em 2018/19; a RSSSF soma os dois títulos); Blue Eagles SC = Air Force SC (2021; o "Sri Lanka SC" do ogol); Navy Sea Hawks FC = Navy SC; Sri Lanka Police SC = Police SC; Civil Security SC = Nandimithra SC (2016/17); Matara City SC = Matara SC; Old Bens SC = Old Benedictans; Ratnam SC = Ratnams. Dois York SC: o de Colombo (a Colombo Football League de 1985 a 1989) e o de Kandy (de 1996 em diante). Levam a cidade entre parênteses os nomes que já existem no banco ou em outro pacote: Renown, Don Bosco, Victory, Red Star, Crystal Palace, Blue Eagles e Municipal.

**Regras:** placar oficial (o jogo dado com o placar dado e o de campo na observação; o 1989 Saunders 3-3 Ratnam e o 2003 Jupiter x Saunders dados sem o placar, com o vencedor); os jogos abandonados e jogados de novo ("abd") ficam fora, com a nota; os jogos só com o vencedor ou o empate ("bt", "lt", "drw") entram sem gols, com resultado_especial vit_m, vit_v ou emp, no fim da temporada (código comum de 02/01/2027), e contam na tabela; os jogos dados sem o placar dado ficam com o vencedor (wo_m/wo_v); os sem placar ("-", "ppd") ficam fora, na observação; os anulados de quem foi excluído (Don Bosco 2015, Super Sun 2018/19) ficam fora. Regras comuns (30/12/2026, importar.regras_comuns): o dia com "?" da RSSSF ("[Jul 14?]") fica, com "data incerta (a página: 14/07?)" (D-246); o jogo da rodada de vários dias ("[Aug 16,17]", "[Aug 8-11]") fica sem data, com "data entre 16 e 17/08 (a página dá só o intervalo)" (D-228; nenhuma fonte independente dá o dia); o jogo abandonado e completado depois do minuto em que parou ("[remaining 55']") é um jogo só, com a data do início e "suspenso em ... e completado em ..." (D-259). Os jogos só com o mês ou com outra data incerta ("[Nov]", "[dates unknown]", "[Aug 15 (Aug 20?)]") ficam sem a data, com o texto da RSSSF na observação. O mando: o da lista da RSSSF (às vezes o mesmo clube na frente nos dois jogos do par). Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições em fases, os finalistas, os eliminados no mata-mata e os outros pela primeira fase (o Super 8 em 2015 e 2016/17), pela fase alcançada (D-02, D-263) e, entre os eliminados na mesma fase, pela campanha toda (D-295: a primeira fase e o mata-mata, por jogo quando o número de jogos difere), o saldo e os gols pró; os rebaixados conhecidos fora da tabela (1997, 2001/02 Wanathamulla) entram sem posição; o rebaixado no campo que ficou pela desistência de outro fica com a marca e a nota (D-319: 2003 Matara City). Pontos por vitória: 2 em 1985; 3 nas outras. Artilheiro: o publicado, só com duas fontes que batem no nome e nos gols (D-75; `explicacoes.ARTILHEIRO`; 2016/17 fora, uma fonte só para os gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 14.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2011/12.
- **Edições sem tabela para conferir** (20): 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1997/98, 1998/99, 1999/00, 2000/01, 2001/02, 2002, 2003.
- **Edições com menos jogos que o esperado:** 2000/01 (44 de 231), 2001/02 (22 de 91), 2002 (93 de 182), 2003 (139 de 210).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 5 | 20 | 10% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 11 | 48 | 35% | 0% | 50% | 0% | 0% | 0% | 1% | 0.0 |
| 2000s | 10 | 889 | 76% | 0% | 95% | 0% | 0% | 0% | 1% | 0.0 |
| 2010s | 8 | 1168 | 100% | 0% | 99% | 0% | 0% | 0% | 1% | 0.0 |
| 2020s | 1 | 45 | 100% | 0% | 100% | 0% | 0% | 0% | 72% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1985: 17 clubes
- 1986 a 1987:  clubes
- 1988: 13 clubes
- 1989: 9 clubes
- 1990 a 1997:  clubes
- 1997/98: 11 clubes
- 1998/99: 20 clubes
- 1999/00:  clubes
- 2000/01: 22 clubes
- 2001/02: 14 clubes
- 2002:  clubes
- 2003: 15 clubes
- 2004/05: 16 clubes
- 2005/06: 10 clubes
- 2006/07: 9 clubes
- 2007 a 2011/12: 12 clubes
- 2013: 20 clubes
- 2014/15 a 2015: 21 clubes
- 2016/17 a 2017/18: 18 clubes
- 2018/19: 17 clubes
- 2021: 10 clubes

**Pontos por vitória:**

- 1985: 2
- 1986 a 1987: 
- 1988 a 1989: 3
- 1990 a 1995: 
- 1996: 3
- 1997: 
- 1997/98 a 1998/99: 3
- 1999/00: 
- 2000/01 a 2021: 3

**Nome oficial:**

- 1985 a 1988: Colombo Football League <ano>
- 1989 a 1998/99: Bristol League <ano>
- 1999/00 a 2008: Premier League <ano>
- 2009 a 2018/19: Champions League <ano>
- 2021: Super League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1985: pontos corridos, 17 clubes, turno único (só a tabela)
- 1986 a 1987: pontos corridos (sem a tabela: só o campeão)
- 1988: primeira fase (2 grupos de 7/6 clubes); final
- 1989: primeira fase (2 grupos de 5/4 clubes); semifinais; final
- 1990: pontos corridos (sem a tabela: só o campeão)
- 1991: pontos corridos (sem a tabela: só o campeão e o vice)
- 1992 a 1995: pontos corridos (sem a tabela: só o campeão)
- 1996: pontos corridos e semifinais (só o topo da tabela e 18 jogos)
- 1997: pontos corridos e playoff (sem a tabela: só o campeão, o vice e os rebaixados)
- 1997/98: primeira fase (2 grupos de 9/2 clubes); semifinais; final
- 1998/99: Primeira fase (20 clubes); semifinais; final
- 1999/00: pontos corridos (sem a tabela: só o campeão)
- 2000/01: pontos corridos, 22 clubes, turno único (jogos incompletos)
- 2001/02: pontos corridos, 14 clubes, turno único (jogos incompletos) (tabela final parcial)
- 2002: pontos corridos, 14 clubes, turno e returno (só o topo da tabela e parte dos jogos)
- 2003: pontos corridos, 15 clubes, turno e returno (jogos incompletos) (tabela final parcial)
- 2004/05: pontos corridos, 16 clubes, turno e returno
- 2005/06: pontos corridos, 10 clubes, turno e returno
- 2006/07: pontos corridos, 9 clubes, turno e returno
- 2007 a 2009: primeira fase (2 grupos de 6/6 clubes); semifinais; final
- 2010/11 a 2011/12: pontos corridos, 12 clubes, turno e returno
- 2013: primeira fase (2 grupos de 10/10 clubes); quartas de final; semifinais; final
- 2014/15: pontos corridos, 21 clubes, turno único
- 2015: primeira fase (2 grupos de 11/10 clubes); Super 8 (8 clubes)
- 2016/17: primeira fase (2 grupos de 9/9 clubes); Super 8 (8 clubes)
- 2017/18: pontos corridos, 18 clubes, turno único
- 2018/19: pontos corridos, 17 clubes, turno único
- 2021: pontos corridos, 10 clubes, turno único

**Fases e grupos de cada edição com mais de uma fase:**

- 1988: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 1989: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1997/98: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1998/99: Primeira fase (liga); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2009: Primeira fase (grupos, 2 grupos); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2013: Primeira fase (grupos, 2 grupos); Quartas de final (mata_mata, jogo_unico); Semifinais (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015: Primeira fase (grupos, 2 grupos); Super 8 (liga)
- 2016/17: Primeira fase (grupos, 2 grupos); Super 8 (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 26 edições

**Observações das edições:**

- 1985: a Colombo Football League (a 1ª divisão de fato, como na RSSSF e na Wikipédia), 17 clubes em turno único; a RSSSF só dá a tabela final, sem os gols (2 pontos por vitória); o York SC vice é o de Colombo (clubes_sri.py)
- 1986: só o campeão (lista de campeões da RSSSF: "Colombo League"; a Wikipédia também)
- 1987: só o campeão (lista de campeões da RSSSF: "Colombo League"; a Wikipédia também)
- 1988: a Division 1 da Colombo Football League em dois grupos (A com 7 clubes, B com 6, turno único) e a final, jogada em 04/03/1989 ("season is 1988 but finished late"); as semifinais não são conhecidas; a RSSSF dá o título ao Old Bens ("Old Bens SC champions 1988. NB: other sources report York SC as champions but they must have lost to Saunders in the semifinals"), decisão do Guilherme de 23/12/2026; a classificação depois dos dois finalistas segue a posição no grupo e os pontos; a RSSSF anota na tabela do grupo B "total GD +4; presumably error at CTB" (os gols pró passam os contra em 4); ficam os números da RSSSF; Primeira fase, Grupo A: a RSSSF não tem todos os jogos; a tabela é a publicada; Primeira fase, Grupo B: a RSSSF não tem todos os jogos; a tabela é a publicada
- 1989: a Super League de 1989, organizada pela Colombo Football League (a página da RSSSF se chama "1988/89"): dois grupos ("Pool A" com 5 clubes e "Pool B" com 4, turno único, em tabela de confrontos: sem data e sem o mando, o mandante é só o clube da linha), semifinais e final (21/05/1989, Sugathadasa Stadium); na semifinal Saunders 3-3 Ratnam o jogo foi dado ao Saunders ("Ratnam refused to (continue?) play")
- 1990: só o campeão (lista de campeões da RSSSF: "Super League"; a página de 1990/91 diz "Renown SC (defending champions)")
- 1991: a RSSSF (página "1990/91", "Bristol League 1991") só dá o campeão, o vice (Ratnams) e o 6º lugar do Renown ("defending champions")
- 1992: só o campeão (lista de campeões da RSSSF; a Wikipédia também)
- 1993: só o campeão (lista de campeões da RSSSF; a Wikipédia também)
- 1994: só o campeão (lista de campeões da RSSSF; a Wikipédia também)
- 1995: só o campeão (lista de campeões da RSSSF; a Wikipédia também)
- 1996: a Bristol League, Division 1: a RSSSF só tem o topo da tabela pouco antes do fim ("Top of Table (just before end of season)": o Police com 16 jogos, 12-2-2 e 38 pontos, "qualified for semifinals"; Saunders e Jupiter sem os números), 18 jogos de agosto ("Known results [Aug 1996]") e a nota "[Saunders won the title]"; as semifinais e a final não são conhecidas; na classificação, só o campeão
- 1997: o campeão pela lista de campeões da RSSSF (a Wikipédia também); a lista tem também a 1997/98 (Ratnams); a página da RSSSF de 1997 (srilanka97, que a lista não liga) dá o topo da tabela (Saunders 46, Ratnams 45, Renown 42 e Police 42, com um jogo a fazer), as semifinais (Saunders 2-1 Police, Renown 1-0 Ratnams), a final de 01/03 ("Saunders SC bt Renown SC") e os rebaixados ("Relegated: Super Beach SC, Sunny Mount SC, Colpetty United SC, Pelicans SC"); vice o Renown, o perdedor da final (decisão do Guilherme de 02/01/2027, D-316); os rebaixados entram sem posição; os jogos e o 3º e 4º (Police e Ratnams, sem a tabela final) não entram
- 1997/98: a Bristol League em dois grupos (A com 9 clubes, turno único; do grupo B a RSSSF só dá os dois primeiros, Renown e Air Force) e o quadrangular final ("Championship Playoff of Final Four"): semifinais em 01/08/1998 e final em 09/08/1998 (Ratnams 0-0 Saunders, 3-0 nos pênaltis); a RSSSF põe "Renown SC (Kandy)" na semifinal, mas o Renown é de Colombo (a lista de campeões: "Renown SC (Colombo)"); Primeira fase, Grupo A: a RSSSF não tem todos os jogos; a tabela é a publicada; correção na página da RSSSF: final de 1997/98: a linha "Ratnams SC (Colombo) won 3-0 on penalties", embaixo do 0-0, vira a nota "[3-0 pen]" do jogo (só a forma: o leitor lia a linha como outro jogo)
- 1998/99: a Bristol League em turno único com 20 clubes (o norte, sob controle dos separatistas tâmeis, não jogou), semifinais dos 4 primeiros (07/12/1999, Sugathadasa Stadium) e final (11/12/1999); a RSSSF tem uns 30 jogos da fase de liga ("[others unknown]"; "[some results have been appealed against]"); a tabela da RSSSF não fecha: "8 more wins than losses; 12 more goals conceded than scored (Java Lane's goal record must be wrong)" (o Java Lane, 3-13-3 e 15-58, tem "[?? - cf. Hyline]": os gols repetem os do Hyline); ficam os números da RSSSF; dos jogos da fase de liga a RSSSF só tem uns 30 ("[others unknown]"); Primeira fase: a RSSSF não tem todos os jogos; a tabela é a publicada; 8 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246)
- 1999/00: a RSSSF (página "1999/2000", "Premier League") só dá o campeão e o 3º ("Champions: Ratnams; Second: unknown; Third: Jupiter")
- 2000/01: 22 clubes em turno único; a RSSSF dá a tabela final ("Source for final table: AFC Media Guide") e uns 50 jogos, a maioria sem a data certa; a liga de 2001/02 ficou com 16 clubes (os 14 primeiros e os dois promovidos, Victory e Premil): os 8 últimos estão na 2ª divisão de 2001/02 da RSSSF e ficam rebaixados; jogo fora dos jogos (abandonado): Saunders SC "abd" Ratnam SC (2001-01-27) [abd at 1-0 in 65' after Ratnams players attacked the referee]
- 2001/02: a liga ficou com 14 clubes em turno único depois da exclusão do Wanathamulla Youth e da desistência do Premil; a RSSSF dá só parte da tabela final (os números completos só do Saunders) e uns 40 jogos; o Cooray e o Ratnam foram ao playoff do rebaixamento (o Ratnam ficou); jogo fora dos jogos (sem placar): Jupiters SC "-" Cooray SC (dates unknown) [to be ruled on, probably Jupiter win]; 8 jogo(s) da lista da RSSSF sem o placar ("-": não jogados ou com o resultado não conhecido) ficam fora dos jogos; 2 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246); 1 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228)
- 2002: rótulo da lista de campeões da RSSSF: "2002/03"; a "Premier League" de 2002 (a página e a lista de campeões da RSSSF dizem "2002/03"; rótulo "2002", o ano civil, decisão do Guilherme de 23/12/2026), 14 clubes em turno e returno, de julho de 2002 a março de 2003; a RSSSF só dá o topo da tabela final (Negombo Youth 26 18 3 5 57; Police 51 pontos, "(41?)") e os números do Pettah United (26 2 12 12, 18 pontos), além de tabelas do meio do campeonato; o primeiro título de um clube de fora de Colombo; na classificação, só os dois primeiros; jogo fora dos jogos (abandonado): Saunders SC "abd" Pettah United SC (Oct 7?) [abd in 84' due to heavy rain]; jogo fora dos jogos (abandonado): Negombo Youth SC "abd" Victory SC (Colombo) (2002-12-04) [abd at 1-1 in 45' due to rain]; jogo fora dos jogos (abandonado): Victory SC (Colombo) "abd" Navy Sea Hawks FC (Dec ?); 5 jogo(s) da lista da RSSSF sem o placar ("-": não jogados ou com o resultado não conhecido) ficam fora dos jogos; 8 jogo(s) adiados ("ppd") na lista da RSSSF; os que foram jogados depois aparecem mais adiante; Blue Eagles SC (Colombo) 1-0 Sri Lanka Police SC, fora dos jogos: a lista "[Dec ?]" do fim da página dá "Police 1-0 Air Force" e, oito linhas depois, "Air Force 1-0 Police"; o primeiro encontro foi o Air Force 2-1 Police da 6ª rodada, e o segundo (adiado em setembro, "Police ppd Air Force") é o Police 1-0 Air Force; o "Air Force 1-0 Police" é a mesma partida com os lados trocados e fica de fora; Negombo Youth SC 2-0 Navy Sea Hawks FC, fora dos jogos: na lista "[Oct 7?]" a RSSSF dá "Negombo Y. 2-0 Navy" e, quatro linhas depois, "Navy 2-0 Negombo Youth" (o mesmo 2-0, com o vencedor trocado), e em 28/10 ainda "Negombo Y. 1-0 Navy": seriam três jogos do par num turno e returno; os dois 2-0 ficam de fora (um deles está errado, e a página não diz qual) e fica o 1-0; a lista "[Dec ?]" do fim da página (depois do "Top of table: 1.Negombo Youth 16 12 2 2 38") repete jogos já listados com a data ("Negombo Y. 2-1 Renown", "Java Lane 3-3 Saunders", "Army 3-1 Old Bens", "Navy 1-1 Saunders", "Ratnams 5-1 Old Bens", "Java Lane 1-0 Air Force", "Air Force 1-0 Victory", "Blue Star 0-0 Java Lane"): o jogo do mesmo par com o mesmo placar fica uma vez só, o de antes; os outros jogos da lista entram, sem a data; 39 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246); 11 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228)
- 2003: o "Dialog Premier League" 2003 (a página da RSSSF se chama "2003/04"; a lista, "2003"), 15 clubes em turno e returno (o Pettah United desistiu antes do início, por falta de dinheiro), de junho a dezembro de 2003; a RSSSF lista as 28 rodadas, mas 69 jogos sem o placar ("-") e 2 só com o empate ("drw", que entram sem gols); alguns placares são deduzidos por ela ("[inferred]"), e entram com a nota; a tabela final só com a linha do campeão completa; do 10º ao 13º lugar a RSSSF não dá a ordem (Java Lane, Old Bens, Renown e Victory, nessa ordem na classificação); a RSSSF dá Matara e Hyline "Relegated": os dois ficam rebaixados; o Matara jogou a 1ª divisão de 2004/05 (a liga foi a 16 e o Pettah United desistiu), com a nota (D-319); 69 jogo(s) da lista da RSSSF sem o placar ("-": não jogados ou com o resultado não conhecido) ficam fora dos jogos; 8 jogo(s) adiados ("ppd") na lista da RSSSF; os que foram jogados depois aparecem mais adiante; 6 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246); 57 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228)
- 2004/05: o "Kit Premier League" 2004/05, 16 clubes em turno e returno (240 jogos); os 6 últimos foram para o Segment B de 2005/06; jogo fora dos jogos (abandonado): Victory SC (Colombo) "abd" Renown SC (Colombo) (2004-11-24) [abandoned due to rain]; 2 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228)
- 2005/06: só o Segment A (os 10 primeiros de 2004/05, turno e returno); o Segment B era a 2ª divisão; os 3 primeiros foram ao Champions of Champions (fora do escopo); os jogos só com o vencedor ou o empate, sem o placar ("bt", "drw", quase todos "[inferred]"), entram sem gols, no fim da temporada; jogo fora dos jogos (abandonado): Sri Lanka Police SC "abd" Ratnam SC (2005-09-25) [abandoned at 1-0?]; com os 8 jogos sem placar ("bt"/"drw") a tabela da RSSSF fecha em jogos, vitórias, empates e derrotas; os gols dos clubes desses jogos não (o placar não é conhecido); 29 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228)
- 2006/07: só o Segment A (9 clubes em turno e returno; o Navy desistiu e foi para o Segment B de 2007); os rebaixamentos não valeram ("Relegations not effective due to extension first and second level"); a RSSSF dá entre colchetes o saldo de gols da federação, diferente em 4 clubes (Blue Star "[26-21?]", Negombo Youth "[36-19?]", Saunders "[23-16?]", Army "[23-23?]"); fica o número principal, que fecha com os 72 jogos; jogo fora dos jogos (abandonado): Ratnam SC "abd" Blue Star SC (2006-10-22); 7 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246); 1 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228)
- 2007: o "Kit Premier League" 2007 (a página da RSSSF se chama "2007/08"; a lista de campeões, "2007/08"; rótulo "2007", o ano civil da liga, decisão do Guilherme de 23/12/2026): o Segment A em dois grupos de 6 (turno e returno), semifinais dos dois primeiros de cada grupo e final (07/11/2007); jogo fora dos jogos (abandonado): York SC (Kandy) "abd" Ratnam SC (2007-09-09) [abandoned at 1-0 in 10' due to rain]; 5 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246)
- 2008: o "Dialog Premier League" 2008 (a página da RSSSF se chama "2008/09"; rótulo "2008", decisão do Guilherme de 23/12/2026): o Segment A em dois grupos de 6 (turno e returno; o Pelicans no lugar do Navy, que desistiu pela situação de segurança do país), semifinais e final (16/12/2008); jogo fora dos jogos (abandonado): Ratnam SC "abd" Java Lane SC (2008-10-11) [abandoned at 1-0 due to bad weather]; jogo fora dos jogos (abandonado): Saunders SC "abd" Ratnam SC (2008-11-15) [abandoned at 0-0 in 43' due to crowd trouble]; 4 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246); 7 jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação (a página não dá o dia do jogo; D-228)
- 2009: a Dialog Champions League 2009 (a página da RSSSF e a lista de campeões dizem "2009/10"; rótulo "2009", decisão do Guilherme de 23/12/2026): dois grupos de 6 (turno e returno), semifinais e final; a final de 22/11 foi abandonada aos 73' com 1-0 para o Renown, pela chuva, e repetida em 27/11 (2-2, 3-1 nos pênaltis, sem prorrogação); jogo fora dos jogos (abandonado): Renown SC (Colombo) "abd" Blue Eagles SC (Colombo) (2009-11-22) [abandoned at 1-0 in 73' due to heavy rain]; 9 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246)
- 2010/11: 12 clubes em turno e returno; a RSSSF dá a tabela final duas vezes, com os gols do New Young's e do Blue Star diferentes: fica a segunda, a do fim da página, que fecha com os jogos; a RSSSF dá a tabela final duas vezes: a primeira, do começo da página, com o New Young's 40-34 e o Blue Star 21-18, e a segunda, do fim, com 43-38 e 25-21; a diferença é o Blue Star 4-5 New Young's da 22ª rodada (a primeira tabela corresponde a um 0-2, o placar do ogol); fica a segunda, que fecha com os 132 jogos e é igual à da Wikipédia; o ogol dá outro placar em mais 4 jogos (Police 6-1 New Young's: 6-0; New Young's 0-2 Kalutara Park: 1-2; Jupiters 2-5 Ratnam e Saunders 1-2 Police: o vencedor trocado), e a tabela da RSSSF e a da Wikipédia confirmam a RSSSF; o ogol grava a data um dia antes em 112 jogos (e a data da rodada programada em outros 17); fica a da RSSSF; jogo fora dos jogos (abandonado): Renown SC (Colombo) "abd" Defenders FC (2010-11-20) [abandoned at 1-0 in 70' due to rain]; jogo fora dos jogos (abandonado): Sri Lanka Police SC "abd" Blue Eagles SC (Colombo) (2010-11-20) [abandoned at 3-0 in 67' due to rain]; jogo fora dos jogos (abandonado): Saunders SC "abd" Java Lane SC (2010-11-20) [abandoned at 1-0 in 65' due to rain]; 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246)
- 2011/12: 12 clubes em turno e returno; a RSSSF só dá a tabela final, e os 132 jogos vêm do ogol (edição "2012"; o Champions of Champions de março de 2012, na mesma edição do ogol, fica de fora); os 4 primeiros foram ao Champions of Champions; os 132 jogos do ogol não fecham a tabela da RSSSF (igual à da Wikipédia) em 2 clubes: Air Force 6-10-6 e 22-24 (RSSSF 7-10-5 e 24-20) e New Young's 4-8-10 e 26-40 (3-8-11 e 22-42); a diferença bate com um New Young's x Air Force de 16/10/2011 que o ogol dá 4-1 e teria sido 0-3 (um jogo dado?), mas nenhuma fonte diz (o Sunday Times de 16 e 23/10/2011 não tem o jogo); ficam os jogos do ogol e a tabela da RSSSF na classificação; o Navy x Don Bosco de 14/01/2012 (o ogol dá 1-0) foi dado ao Navy (Sunday Times de 15/01/2012) e entra com o 3-0, que fecha a tabela dos dois; Navy Sea Hawks FC x Don Bosco SC (Negombo): corrigido: o jogo de 14/01/2012 em Welisara foi abandonado aos 35' com 1-0 para o Navy (os jogadores do Don Bosco saíram de campo depois de um cartão vermelho) e a vitória foi dada ao Navy (Sunday Times de 15/01/2012, "Army, Blue Star victorious, Navy awarded win": "the match official awarded the win to the hosts"); o ogol dá o 1-0 de campo; o placar dado 3-0 é o que fecha a tabela da RSSSF (Navy 31-12, Don Bosco 27-20)
- 2013: a Dialog Champions League 2013 (a página da RSSSF se chama "2012/13"; a Wikipédia, "2013–14"; rótulo "2013", o da lista): a FFSL não fez a liga de 2012/13 e aumentou a 1ª divisão para 20 clubes em dois grupos de 10 (turno e returno); os 4 primeiros de cada grupo nas quartas de final; no grupo A os jogos que faltavam não foram jogados ("remaining (abandoned) matches apparently not played due to irrelevance"); a tabela da Wikipédia ("2013–14 Sri Lanka Football Premier League") é diferente da RSSSF em 12 dos 20 clubes (Colombo 11-4-3, Army 11-4-3, Don Bosco 10-3-5...); a da RSSSF fecha com os 184 jogos dela, e fica; a lista de campeões da Wikipédia dá o Ratnam como vice, mas a final foi Renown 0-1 Air Force (22/12/2013, RSSSF): o vice é o Renown; jogo fora dos jogos (abandonado): Super Sun SC "abd" Negombo Youth SC (2013-05-29); jogo fora dos jogos (abandonado): Matara City SC "abd" Negombo Youth SC (2013-11-03) [abandoned in 18' due to waterlogged pitch]; jogo fora dos jogos (abandonado): Saunders SC "abd" Java Lane SC (2013-11-23) [abandoned in 66' due to darkness]; 1 jogo(s) da lista da RSSSF sem o placar ("-": não jogados ou com o resultado não conhecido) ficam fora dos jogos
- 2014/15: 21 clubes em turno único (o Ratnam desistiu antes do início, "withdrew for financial reasons"); alguns jogos não foram jogados ("-"); ninguém caiu ("eventually no clubs were relegated"); a tabela da Wikipédia conta como jogados os 6 jogos que a RSSSF dá sem placar ("-", não jogados: Kalutara Park x Air Force, Saunders x Super Sun, Army x Upcountry Lions, Pelicans x Colombo, Upcountry Lions x Super Sun e o replay Kalutara Park x New Young's), quase todos como vitória de 3-0, e por isso difere em 9 clubes (Colombo 20 jogos e 48-24; RSSSF 19 e 45-24); a tabela da RSSSF, sem esses jogos, fecha com os 203 jogos dela, e fica; jogo fora dos jogos (abandonado): Super Sun SC "abd" Pelicans SC (2014-09-06) [abandoned in 51' due to bad weather]; jogo fora dos jogos (abandonado): Kalutara Park SC "abd" Saunders SC (2014-12-06) [abandoned in 34' as Kalutara Park coach entered field to "question" the referee]; jogo fora dos jogos (abandonado): Kalutara Park SC "abd" New Young's FC (2014-12-18) [abandoned at 1-0 in 24']; jogo fora dos jogos (sem placar): Kalutara Park SC "-" New Young's FC (2015-02-01) [replay]; 5 jogo(s) da lista da RSSSF sem o placar ("-": não jogados ou com o resultado não conhecido) ficam fora dos jogos; 4 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246); 1 jogo(s) suspensos e completados depois do minuto em que pararam: um jogo só, com a data do início (D-259)
- 2015: a Dialog Champions League 2015 (a página da RSSSF se chama "2015/16"; a Wikipédia, "2015–16"; rótulo "2015", o da lista): dois grupos (A com 11 clubes, B com 10 depois da exclusão do Don Bosco, turno único) e o Super 8 dos 4 primeiros de cada grupo (turno único), com os pontos de bônus da primeira fase pela posição no grupo ("[3]" na tabela; ajuste_pontos); o Don Bosco foi desclassificado por escalar jogadores irregulares ("record at exclusion: 4 2 0 2 3-4 6"), e os jogos dele ficam de fora; jogo fora dos jogos (não jogado): Don Bosco SC (Negombo) "n/p" Navy Sea Hawks FC (2015-09-06); jogo fora dos jogos (não jogado): Super Sun SC "n/p" Don Bosco SC (Negombo) (2015-09-13); jogo fora dos jogos (não jogado): Don Bosco SC (Negombo) "n/p" Thihariya Youth SC (2015-09-19); jogo fora dos jogos (não jogado): Colombo FC "n/p" Don Bosco SC (Negombo) (2015-09-30); jogo fora dos jogos (não jogado): Don Bosco SC (Negombo) "n/p" Java Lane SC (2015-10-03); jogo fora dos jogos (não jogado): Don Bosco SC (Negombo) "n/p" Blue Star SC (2015-10-11); o Don Bosco foi desclassificado por escalar jogadores irregulares ("disqualified for using ineligible players; record at exclusion: 4 2 0 2 3-4 6"); os 4 jogos dele ficam de fora, como a tabela da RSSSF; jogo fora dos jogos (abandonado): Defenders FC "abd" Blue Star SC (2015-11-01) [abandoned at 2-0 at half-time due to heavy rain]; 7 jogo(s) suspensos e completados depois do minuto em que pararam: um jogo só, com a data do início (D-259)
- 2016/17: a Dialog Champions League 2016/17: dois grupos de 9 (turno único) e o Super 8 dos 4 primeiros de cada grupo (turno único, sem bônus; "competition interrupted for four months" depois da 1ª rodada); depois da temporada a federação rebaixou só dois clubes, e não quatro; a tabela do Super 8 da Wikipédia dá ao Army 25-9 de gols (a RSSSF 25-12, que fecha com os jogos); na matriz da Wikipédia, Saunders 3-2 Super Sun é o placar de campo do jogo dado ao Super Sun ("awarded 0-3; originally 3-2"), Super Sun 0-0 Police (RSSSF 0-1) e Renown 0-2 Blue Star com o mando trocado; fica a RSSSF; jogo fora dos jogos (abandonado): Blue Star SC "abd" Colombo FC (2017-02-19) [abandoned at 1-0 at half-time due to torrential rain]; artilheiro fora (D-75: uma fonte só para os gols): o Sunday Times de 05/03/2017 ("Colombo FC for the second successive time") dá Job Michael (Renown) e M.N.M. Izzadeen (Army) com 18 gols cada; o artigo da temporada da Wikipédia dá os dois nomes sem o número ("Job Michael and M.N.M. Izzadeen"), e a lista do artigo da liga dá 11 ao Job Michael; procurado em 02/01/2027 no Sunday Times de 12/03/2017, no Daily FT e na RSSSF (srilanka2017, sem artilheiro)
- 2017/18: 18 clubes em turno único; artilheiro fora: só a lista do artigo da liga na Wikipédia dá o Job Michael (Renown), 19 gols, sem uma segunda fonte (D-75; procurado no Sunday Times, no Daily FT e no ThePapare); a tabela da Wikipédia dá ao Solid 26-18 (RSSSF 26-28) e ao Upcountry Lions 32-51 (RSSSF 36-51); a da RSSSF fecha com os 153 jogos; o ogol tem os 144 jogos jogados com os mesmos placares (os 9 dados ficam de fora da conta), mas grava a data da rodada programada (96 datas diferentes) e o ano 2017 nos 9 jogos de janeiro de 2018; fica a data da RSSSF
- 2018/19: 17 clubes em turno único (o Super Sun foi excluído e os jogos dele anulados); a Army e a Navy com os nomes novos (Defenders FC e Navy Sea Hawks); a reforma da liga deixou na 1ª divisão só os 8 primeiros, o Air Force (como Blue Eagles) e o New Young's: os outros cinco (Matara City, Solid, Java Lane, Pelicans e Saunders) ficam rebaixados, além do Crystal Palace e do Negombo Youth, que caíram na tabela; o ogol tem os 136 jogos com os mesmos placares, mas grava a data da rodada programada (97 datas diferentes, até 50 dias); fica a data da RSSSF; jogo fora dos jogos (abandonado): Crystal Palace SC (Gampola) "abd" Navy Sea Hawks FC (2018-11-18) [abandoned at 0-2 at half-time]; jogo fora dos jogos (abandonado): Blue Star SC "abd" Colombo FC (2018-12-02) [abandoned at 1-1 in 75' due to crowd trouble]; jogo fora dos jogos (não jogado): Saunders SC "n/p" Renown SC (Colombo) (2019-01-05) [no referees]; o Super Sun foi excluído e todos os resultados dele foram anulados ("excluded; all results annulled", depois de abandonar o jogo contra o Renown na 13ª rodada); os 12 jogos dele ficam de fora, como a tabela da RSSSF (e como Hong Kong 2019/20); 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"): fica o dia, com a nota (D-246); 4 jogo(s) suspensos e completados depois do minuto em que pararam: um jogo só, com a data do início (D-259)
- 2021: rótulo da lista de campeões da RSSSF: "2021/22"; a Super League de 2021 (a lista de campeões da RSSSF diz "2021/22"; rótulo "2021", o ano civil, decisão do Guilherme de 23/12/2026), a primeira edição da liga profissional: 10 clubes em turno único (pela covid), de abril de 2021 a janeiro de 2022 (as rodadas 8 e 9); a matriz de resultados da Wikipédia não tem o mando (cada par uma vez, na linha do clube que vem antes na ordem alfabética; todos os jogos em Colombo, no Sugathadasa e no Racecourse); pelo par e pelo placar, 43 de 45 batem: o Navy 1-0 Upcountry Lions é o placar de campo do jogo dado ao Upcountry Lions ("awarded 0-3; originally 1-0") e o Blue Eagles 3-2 Blue Star tem o vencedor trocado (a RSSSF dá Blue Star 3-2 Blue Eagles em 11/01/2022, e a tabela da RSSSF e a da Wikipédia dão 0 vitórias ao Blue Eagles); as caixas de jogo dão o mesmo placar em 43 jogos (um com o mando trocado); os autores dos gols vêm das caixas, quando o placar é o mesmo e a caixa tem o autor de todos os gols; o ogol grava a data da rodada programada em 21 jogos; jogo fora dos jogos (abandonado): Blue Eagles SC (Colombo) "abd" Navy Sea Hawks FC (2021-04-20) [abandoned at 0-1 at half-time due to bad weather]

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Saunders SC: 12
- Ratnam SC: 5
- Renown SC (Colombo): 4
- Colombo FC: 3
- Negombo Youth SC: 2
- Blue Star SC: 2
- Defenders FC: 2
- Old Bens SC: 1
- Pettah United SC: 1
- Don Bosco SC (Negombo): 1
- Blue Eagles SC (Colombo): 1
- Solid SC: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1985 | Saunders SC | York SC (Colombo) |
| 1986 | Saunders SC | — |
| 1987 | Saunders SC | — |
| 1988 | Old Bens SC | Saunders SC |
| 1989 | Saunders SC | Renown SC (Colombo) |
| 1990 | Renown SC (Colombo) | — |
| 1991 | Saunders SC | Ratnam SC |
| 1992 | Saunders SC | — |
| 1993 | Renown SC (Colombo) | — |
| 1994 | Renown SC (Colombo) | — |
| 1995 | Pettah United SC | — |
| 1996 | Saunders SC | — |
| 1997 | Saunders SC | Renown SC (Colombo) |
| 1997/98 | Ratnam SC | Saunders SC |
| 1998/99 | Saunders SC | Ratnam SC |
| 1999/00 | Ratnam SC | — |
| 2000/01 | Saunders SC | Negombo Youth SC |
| 2001/02 | Saunders SC | Negombo Youth SC |
| 2002 | Negombo Youth SC | Sri Lanka Police SC |
| 2003 | Blue Star SC | Ratnam SC |
| 2004/05 | Saunders SC | Ratnam SC |
| 2005/06 | Negombo Youth SC | Ratnam SC |
| 2006/07 | Ratnam SC | Blue Star SC |
| 2007 | Ratnam SC | Saunders SC |
| 2008 | Defenders FC | Ratnam SC |
| 2009 | Renown SC (Colombo) | Blue Eagles SC (Colombo) |
| 2010/11 | Don Bosco SC (Negombo) | Defenders FC |
| 2011/12 | Ratnam SC | Defenders FC |
| 2013 | Blue Eagles SC (Colombo) | Renown SC (Colombo) |
| 2014/15 | Solid SC | Colombo FC |
| 2015 | Colombo FC | Renown SC (Colombo) |
| 2016/17 | Colombo FC | Renown SC (Colombo) |
| 2017/18 | Colombo FC | Renown SC (Colombo) |
| 2018/19 | Defenders FC | Colombo FC |
| 2021 | Blue Star SC | Navy Sea Hawks FC |

**Rebaixados marcados na classificação:** 48 em 15 edições (só onde a tabela publicada marca a queda); quem mais caiu: Pelicans SC (5), Java Lane SC (4), York SC (Kandy) (3), Matara City SC (3), Old Bens SC (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2015: Colombo FC +3
- 2015: Defenders FC +3
- 2015: Blue Eagles SC (Colombo) +2
- 2015: Crystal Palace SC (Gampola) +1
- 2015: Blue Star SC +2
- 2015: Java Lane SC +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sri-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **1997/98 · 1:** «Saunders SC (Colombo) 
Ratnams SC (Colombo) won 3-0 on penalties» → «Saunders SC (Colombo)   [3-0 pen]»: final de 1997/98: a linha "Ratnams SC (Colombo) won 3-0 on penalties", embaixo do 0-0, vira a nota "[3-0 pen]" do jogo (só a forma: o leitor lia a linha como outro jogo)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 11)

- **1988:** a RSSSF anota na tabela do grupo B "total GD +4; presumably error at CTB" (os gols pró passam os contra em 4); ficam os números da RSSSF
- **1998/99:** a tabela da RSSSF não fecha: "8 more wins than losses; 12 more goals conceded than scored (Java Lane's goal record must be wrong)" (o Java Lane, 3-13-3 e 15-58, tem "[?? - cf. Hyline]": os gols repetem os do Hyline); ficam os números da RSSSF; dos jogos da fase de liga a RSSSF só tem uns 30 ("[others unknown]")
- **2006/07:** a RSSSF dá entre colchetes o saldo de gols da federação, diferente em 4 clubes (Blue Star "[26-21?]", Negombo Youth "[36-19?]", Saunders "[23-16?]", Army "[23-23?]"); fica o número principal, que fecha com os 72 jogos
- **2010/11:** a RSSSF dá a tabela final duas vezes: a primeira, do começo da página, com o New Young's 40-34 e o Blue Star 21-18, e a segunda, do fim, com 43-38 e 25-21; a diferença é o Blue Star 4-5 New Young's da 22ª rodada (a primeira tabela corresponde a um 0-2, o placar do ogol); fica a segunda, que fecha com os 132 jogos e é igual à da Wikipédia; o ogol dá outro placar em mais 4 jogos (Police 6-1 New Young's: 6-0; New Young's 0-2 Kalutara Park: 1-2; Jupiters 2-5 Ratnam e Saunders 1-2 Police: o vencedor trocado), e a tabela da RSSSF e a da Wikipédia confirmam a RSSSF; o ogol grava a data um dia antes em 112 jogos (e a data da rodada programada em outros 17); fica a da RSSSF
- **2011/12:** os 132 jogos do ogol não fecham a tabela da RSSSF (igual à da Wikipédia) em 2 clubes: Air Force 6-10-6 e 22-24 (RSSSF 7-10-5 e 24-20) e New Young's 4-8-10 e 26-40 (3-8-11 e 22-42); a diferença bate com um New Young's x Air Force de 16/10/2011 que o ogol dá 4-1 e teria sido 0-3 (um jogo dado?), mas nenhuma fonte diz (o Sunday Times de 16 e 23/10/2011 não tem o jogo); ficam os jogos do ogol e a tabela da RSSSF na classificação; o Navy x Don Bosco de 14/01/2012 (o ogol dá 1-0) foi dado ao Navy (Sunday Times de 15/01/2012) e entra com o 3-0, que fecha a tabela dos dois
- **2013:** a tabela da Wikipédia ("2013–14 Sri Lanka Football Premier League") é diferente da RSSSF em 12 dos 20 clubes (Colombo 11-4-3, Army 11-4-3, Don Bosco 10-3-5...); a da RSSSF fecha com os 184 jogos dela, e fica; a lista de campeões da Wikipédia dá o Ratnam como vice, mas a final foi Renown 0-1 Air Force (22/12/2013, RSSSF): o vice é o Renown
- **2014/15:** a tabela da Wikipédia conta como jogados os 6 jogos que a RSSSF dá sem placar ("-", não jogados: Kalutara Park x Air Force, Saunders x Super Sun, Army x Upcountry Lions, Pelicans x Colombo, Upcountry Lions x Super Sun e o replay Kalutara Park x New Young's), quase todos como vitória de 3-0, e por isso difere em 9 clubes (Colombo 20 jogos e 48-24; RSSSF 19 e 45-24); a tabela da RSSSF, sem esses jogos, fecha com os 203 jogos dela, e fica
- **2016/17:** a tabela do Super 8 da Wikipédia dá ao Army 25-9 de gols (a RSSSF 25-12, que fecha com os jogos); na matriz da Wikipédia, Saunders 3-2 Super Sun é o placar de campo do jogo dado ao Super Sun ("awarded 0-3; originally 3-2"), Super Sun 0-0 Police (RSSSF 0-1) e Renown 0-2 Blue Star com o mando trocado; fica a RSSSF
- **2017/18:** a tabela da Wikipédia dá ao Solid 26-18 (RSSSF 26-28) e ao Upcountry Lions 32-51 (RSSSF 36-51); a da RSSSF fecha com os 153 jogos; o ogol tem os 144 jogos jogados com os mesmos placares (os 9 dados ficam de fora da conta), mas grava a data da rodada programada (96 datas diferentes) e o ano 2017 nos 9 jogos de janeiro de 2018; fica a data da RSSSF
- **2018/19:** o ogol tem os 136 jogos com os mesmos placares, mas grava a data da rodada programada (97 datas diferentes, até 50 dias); fica a data da RSSSF
- **2021:** a matriz de resultados da Wikipédia não tem o mando (cada par uma vez, na linha do clube que vem antes na ordem alfabética; todos os jogos em Colombo, no Sugathadasa e no Racecourse); pelo par e pelo placar, 43 de 45 batem: o Navy 1-0 Upcountry Lions é o placar de campo do jogo dado ao Upcountry Lions ("awarded 0-3; originally 1-0") e o Blue Eagles 3-2 Blue Star tem o vencedor trocado (a RSSSF dá Blue Star 3-2 Blue Eagles em 11/01/2022, e a tabela da RSSSF e a da Wikipédia dão 0 vitórias ao Blue Eagles); as caixas de jogo dão o mesmo placar em 43 jogos (um com o mando trocado); os autores dos gols vêm das caixas, quando o placar é o mesmo e a caixa tem o autor de todos os gols; o ogol grava a data da rodada programada em 21 jogos

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 1)

- **2011/12 · Navy Sea Hawks FC · Don Bosco SC (Negombo) · 1-0:** [gm = 3, gv = 0, awd = True, campo = (1, 0)] o jogo de 14/01/2012 em Welisara foi abandonado aos 35' com 1-0 para o Navy (os jogadores do Don Bosco saíram de campo depois de um cartão vermelho) e a vitória foi dada ao Navy (Sunday Times de 15/01/2012, "Army, Blue Star victorious, Navy awarded win": "the match official awarded the win to the hosts"); o ogol dá o 1-0 de campo; o placar dado 3-0 é o que fecha a tabela da RSSSF (Navy 31-12, Don Bosco 27-20)

### Identidade dos clubes

Regras em `coleta/sri-1/clubes_sri.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da liga do Sri Lanka: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade.

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são a lista de
campeões da RSSSF (srilankachamp.html, de 11/08/2026: "Defenders FC (Colombo) [includes Army SC]"), a lista de datas de
fundação da RSSSF (srilankafound.html, de 29/10/2025), as notas das páginas de temporada ("[*1] SL Army SC were renamed
Defenders FC", 2018/19), os artigos dos clubes na Wikipédia em inglês (wikipedia/clubes/) e as tabelas da Wikipédia. As
regras foram conferidas casando a tabela da RSSSF com os jogos, e com a tabela da Wikipédia pelos números.

Os casos (decisões do agente pela D-29 a):
- Defenders FC = Army SC = SL Army SC = Sri Lanka Army: "Defenders FC Colombo [founded as Army FC]", 1963 (lista de
  fundação); "[*1] SL Army SC were renamed Defenders FC" (RSSSF 2018/19); "Formed in 1963 as Sri Lanka Army SC, it was
  renamed to Defenders FC in 2018" (Wikipédia). A lista de campeões soma os títulos (2008 e 2018/19). O ogol usa o nome
  atual (Defenders FC) também em 2010/11 e 2011/12. O "Army Bullets" de 1988 (Colombo FL) fica à parte: na copa de
  1998/99 o "Army Bullets SC (Colombo)" e o Army jogaram ao mesmo tempo (grupos 5 e 3/4).
- Blue Eagles SC (Colombo) = Air Force SC = SL Air Force SC: "Air Force (as Blue Eagles)" (RSSSF 2018/19); a Wikipédia
  liga o "Blue Eagles" de 2021 ao artigo do Air Force SC. O "Sri Lanka SC" do ogol (código 66119) é o Air Force: os
  jogos casam com os do SL Air Force da RSSSF (2010/11, rodada 1: Java Lane 2-2 SL Air Force; ogol: Java Lane 2-2 Sri
  Lanka SC) e o ogol não tem outro Air Force; o "Blue Eagle" do ogol em 2021 também.
- Navy Sea Hawks FC = Navy SC = SL Navy SC = Sri Lanka Navy SC = Sea Hawks FC (2021, 2026): "[*2] SL Navy SC were
  renamed Navy Sea Hawks SC" (RSSSF 2018/19); "In 2018, Sri Lanka Navy SC was renamed to Navy Sea Hawks FC"
  (Wikipédia); o ogol usa o mesmo código (66039) para "Navy SC" e "Navy Sea Hawks".
- Sri Lanka Police SC = Police SC = SL Police SC: "Police SC Colombo", 1897 (lista de fundação).
- Civil Security SC = Nandimithra SC: "[*] Nandimithra SC were renamed Civil Security SC" (RSSSF 2016/17; a Wikipédia
  diz "Civil Security Force"); "Nandrimithra" no ogol.
- Ratnam SC = Ratnams SC = Ratnam: de Kotahena, Colombo (1950). "Ratman" (Champions of Champions de 2012, fora) é grafia.
- Old Bens SC = Old Benedictans (1989): "Old Benedictans SC Colombo", 1958 (lista de fundação).
- Matara City SC = Matara SC (2003 a 2004/05): o artigo "Matara SC" da Wikipédia redireciona para o "Matara City Club";
  "Matara SC", 1944 (lista de fundação, sem outro clube de Matara).
- New Young's FC = New Young's SC = New Young SC = New Youngs (Wennappuwa, 1986).
- Jupiters SC = Jupiter SC = Jupiter's SC (Negombo, 1952).
- Upcountry Lions SC = Up Country Lions (Nawalapitiya, 2011).
- Red Star FC (Ratmalana) = Red Stars SC (2018/19): "Red Stars FC Ratmalana", 2010 (lista de fundação; há também um
  "Red Star SC Ratmalana" de 1997, que não jogou a 1ª divisão no escopo).
- Colombo FC: o de 2008 ("not identical with 1880 founded club", lista de fundação).
- York SC: há dois. O da Colombo Football League (1985, 1988 e a Super League de 1989, organizada por ela) é o de
  Colombo ("York SC Colombo", 1985, lista de fundação; "York SC (Colombo)" na copa de 1998/99). O da Bristol League e da
  Premier League (1998/99: "York SC (Kandy)"; 2000/01; 2004/05 a 2007: "Kandy York", "York SC (Kandy)") é o de Kandy
  ("Kandy York SC (Kandy)" na copa de 1998/99, no mesmo torneio do de Colombo). O "York" de 1996 fica com o de Kandy (o
  Bristol League; a confirmar). O vice de 1985 é o de Colombo.
- Youngsters SC (Kandana): o "Young Stars"/"Young Star" de 2000/01 (dois jogos) é o Youngsters SC: não há Young Stars
  na tabela de 22 clubes, e o Youngsters SC está nela (21º); o "Young Stars SC (Kandana)" da copa de 1998/99 é de outra
  divisão. O "XI Youngsters" de 1985 é outro clube ("Eleven Youngsters SC" na copa de 1985/86).
- Renown SC = Renown (Colombo, 1960 na lista de fundação; 1981 na Wikipédia): a página de 1997/98 diz "Renown SC
  (Kandy)" na semifinal, por engano (a lista de campeões: "Renown SC (Colombo)").
- Wanathamulla Youth SC = Wanathamulia Youth SC (2000/01, grafia; a lista de fundação também escreve "Wanathamulia").
- Java Lane SC = "Jave Lane" (2008) e "Jaca Lane" (2002), grafias.
- Blue Star SC (Kalutara, 1978) = Blue Stars.
Nome de exibição: o nome atual sem o patrocínio, com o "SC" ou o "FC" da RSSSF ("Saunders SC", "Colombo FC"). Leva a
cidade entre parênteses, como a RSSSF escreve, o nome que já existe no banco ou em outro pacote: Renown (NZL), Don Bosco
(HAI, PUR), Victory (HAI, MDV), Red Star (FRA, VAN), Crystal Palace (ENG), Blue Eagles (MWI), Municipal (GUA); e os
dois York SC. Conferido no banco (só leitura) e nos clubes.csv dos pacotes em 23/12/2026.

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região (província), país).
```

## 8. O que não deu para coletar

- **Fora do pacote:** os anos não disputados (2019/20, 2020/21, 2022/23 a 2024/25); a I-League de 2025 (torneio de convite); a Champions League desde 2021/22 (a 2ª divisão); o Segment B de 2005/06 e 2006/07 (a 2ª divisão); o Champions of Champions (2003/04, 2005/06, 2006/07, 2011/12); as copas (FA Cup e outras); as ligas regionais (a Colombo City League de antes de 1985, a liga de Kandy); a Super League de 2026 (em andamento).
- **Edições sem jogos:** 11 (1985, 1986, 1987, 1990, 1991, 1992, 1993, 1994, 1995, 1997, 1999/00).
- **Edições sem jogos** (11): 1985, 1986, 1987, 1990, 1991, 1992, 1993, 1994, 1995, 1997, 1999/00.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Super League 2026 fora por decisão do Guilherme: está em andamento (grupo, Super 6 e rodada do rebaixamento; ogol 221143 e RSSSF srilanka2026.html). Entra quando acabar.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/sri-1.md`):

- SRI1-001 (alta) B rebaixados (D-269) — 2003: RSSSF srilanka04, Final Table de 2003: "14.Matara SC 28 ... 21 Relegated", "15.Hyline SC ... Relegated"; a página não diz que o rebaixamento foi anulado (não há "annulled"/"revoked"); a liga foi de 15 (o Pettah United "w
- SRI1-002 (media) A vice (pergunta SRI1-D1) — 1997: RSSSF srilanka97 (Bristol League 1997): "Playoff Semifinals Saunders 2-1 Police, Renown 1-0 Ratnams; Final [Mar 1] Saunders SC bt Renown SC"; "Top of table: 1.Saunders 46, 2.Ratnams 45, 3.Renown 42, 4.Police 42"; "Relega
- SRI1-003 (media) B ordem (D-295, RC5-597) — 2007: sem isento, vale a campanha toda com os mata-matas (D-295): Negombo 10 jogos 22 pts 22-9 + semifinal 2-2 com o Saunders (4-5 nos pênaltis) = 11 jogos, 23 pts, 24-11 (+13); New Young's 23 pts 23-11 + semifinal 1-3 com o R
- SRI1-004 (baixa) C awd sem placar — 1989; 2003: o plano de coleta (Jogos especiais): em "awd" os gols vazios são a "derrota para os dois"; aqui a página dá a vitória a um lado ("awarded to Saunders as Ratnam refused to (continue?) play"; "awarded to Saunders due to in

## 10. Arquivos e comandos

Código em `coleta/sri-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Pesquisa de escopo no ogol da liga do Sri Lanka ("liga-sri-lanka"): guarda em data/coleta/sri-1/ogol/ a página da |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Sri Lanka para data/coleta/sri-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/sri-1/wikipedia/: |
| `campeoes.py` | Campeão de cada edição da liga do Sri Lanka. |
| `clubes_sri.py` | Clubes da liga do Sri Lanka: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade. |
| `explicacoes.py` | Correções e casos especiais da liga do Sri Lanka, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Sri Lanka, já com o nome de exibição dos clubes (clubes_sri.py). |
| `importar.py` | Monta o pacote do Campeonato Cingalês (sri-1) em data/coleta/sri-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Sri Lanka (data/coleta/sri-1/rsssf/, pasta tabless/ da RSSSF). |
| `parte2.py` | Temporadas da liga do Sri Lanka em fases, pela página da RSSSF. |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/sri-1.md) a partir do pacote e de data/coleta/sri-1/conferencia_detalhe.json. |
| `wiki.py` | Tabelas, matrizes de resultados e caixas de jogo dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/sri-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-sri-1/`.
- Pacote: `data/coleta/sri-1/pacote/`; relatório: `docs/coleta/sri-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sri-1/baixar_ogol.py
python coleta/sri-1/baixar_rsssf.py
python coleta/sri-1/baixar_wikipedia.py
python coleta/sri-1/importar.py
python coleta/sri-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py sri-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

