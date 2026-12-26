# Campeonato Andorrano (`and-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/and-1/pacote/` e do importador `coleta/and-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/and-1.md`.

## 1. O que temos

- **Edições:** 32, de 1994/95 a 2025/26.
- **Jogos:** 2810; **gols:** 10044; **gols com autor:** 0 (0%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 31; **artilheiros:** 22 temporadas com artilheiro (25 linhas, com empates).
- **Classificação final:** 31 temporadas; **rodada a rodada:** 29 temporadas.
- **Tabelas publicadas guardadas para conferência:** 884 linhas, de 62 tabelas.
- **Observação da competição:** A Primera Divisió, a liga da federação andorrana (FAF), desde 1995/96, e o título amador de 1994/95 que a FAF reconhece (a lista de campeões da RSSSF): outono-primavera, com a fase regular e, de 2000/01 a 2021/22, os grupos do título e do rebaixamento.

## 2. Fontes e regras

**Fontes:**

- Wikipédia (en): a matriz de resultados de cada fase (a base dos jogos de 1996/97 a 2025/26) e as tabelas (ordem oficial, punições, notas); para os artilheiros, a ficha e a tabela "Top scorers" de cada artigo e a tabela "Top scorers" do artigo da liga ("Primera Divisió");
- Artilheiros (ajuste de 25/12/2026): votam a Wikipédia em inglês, a RSSSF (a linha "Topscorer" de 1996/97, 1997/98 e 2003/04), a Wikipédia em espanhol (a ficha e a tabela "Máximos goleadores" de cada temporada e a coluna "Goleador" do artigo "Primera División de Andorra", em `data/coleta/and-1/wikipedia-es/`), as estatísticas de cada edição do ogol (desde 2016/17; antes ele não tem os autores dos gols) e a lista do transfermarkt (só desde 2022/23: nas temporadas do split ela é só da fase regular). Duas fontes de sites diferentes que concordam valem contra uma (PE-T2; o artigo da temporada e o da liga na mesma Wikipédia contam como um site); com o mesmo jogador em dois números de dois sites cada, fica o do artigo da temporada em inglês; o clube é o que mais fontes dão, entre os da classificação (`artilheiros`, `coleta/and-1/artilheiros_fontes.py`);
- RSSSF: a página de cada temporada (tablesa/ando96.html a ando09.html, ando2010.html a ando2026.html): as tabelas de cada fase e os jogos rodada a rodada (a rodada e a data, `casar_rsssf`: em 1996/97 a data da rodada quando a página a dá, em 1997/98 só as rodadas 12 a 22, desde 1998/99 todas; 2011/12 só com as tabelas cruzadas e 2025/26 só com a tabela, sem as rodadas); o 3º placar, quando a matriz não fecha com as tabelas; a lista de campeões (andochamp.html) e as tabelas de 1995/96 a 1998/99 (andohist.html). Páginas em cp1252 (as antigas) ou UTF-8;
- ogol (zerozero, "liga-andorra"): desde 2008/09, a data, a hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e a rodada, pelo par e pelo placar (`casar_ogol`), e a conferência dos placares; em 2008/09 e 2009/10 o ogol só tem a 1ª fase, e as edições de 1995/96 a 2007/08 vêm vazias. Em 2017/18 o artigo da Wikipédia não tem as matrizes dos grupos finais: os 24 jogos deles vêm do ogol. Calendários em `data/cache/ogol-and-1/`.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. A matriz é a base também nos anos do ogol (como no mda-1 desde 2022/23), porque o ogol não separa as fases (a 1ª fase em três turnos de 2016/17 a 2021/22; os grupos finais como "POff" e "POut", sem rodada). Placar diferente: fica o da RSSSF (`casar_rsssf`) ou o do ogol (`testar_ogol`) só quando fecha melhor com as tabelas. Mando invertido na matriz: fica o do ogol quando as rodadas da RSSSF o confirmam (2022/23, 2023/24); com a RSSSF ao contrário da matriz e sem o ogol (1996/97, 2001/02, 2003/04), fica o da matriz, com a rodada e a data da RSSSF. Jogo a mais na matriz (2025/26, as células repetidas): sai quando o ogol tem a fase inteira sem ele e as tabelas fecham sem ele. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda; `NAO_REBAIXADOS`, com a fonte); até 1998/99 não havia rebaixamento (a Segona Divisió é de 1999). Os resultados anulados (1999/00 CE Benito, 2025/26 Pas de la Casa) ficam fora do pacote, como na tabela oficial (`FORA_ANULADOS`), com a nota na edição. 2024/25 Penya Encarnada x Atlètic Club: derrota para os dois (`DERROTA_DOIS`), com os 3 gols contra de cada um, que as tabelas contam. 3 pontos por vitória em todas as edições.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 70 tabelas, confronto direto em 4, número de vitórias em 0).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 144 tabelas fecham com os jogos e 4 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1994/95, 1995/96.
- Temporadas com alguma tabela divergente: 2014/15, 2015/16, 2019/20, 2025/26.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 416 | 75% | 0% | 87% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 816 | 100% | 10% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 900 | 100% | 79% | 97% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 678 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 0% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1994/95:  clubes
- 1995/96: 10 clubes
- 1996/97: 12 clubes
- 1997/98: 11 clubes
- 1998/99: 12 clubes
- 1999/00: 7 clubes
- 2000/01 a 2001/02: 8 clubes
- 2002/03: 9 clubes
- 2003/04 a 2022/23: 8 clubes
- 2023/24 a 2024/25: 10 clubes
- 2025/26: 9 clubes

**Pontos por vitória:**

- 1994/95: 
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1994/95: Lliga andorrana (amadora, antes da FAF)
- 1995/96 a 2025/26: Primera Divisió

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 2000/01: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2001/02: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2002/03: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2003/04: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2004/05: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2005/06: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2006/07: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2007/08: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2008/09: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2009/10: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2010/11: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2011/12: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2012/13: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2013/14: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2014/15: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2015/16: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2016/17: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2017/18: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2018/19: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2019/20: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2020/21: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2021/22: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 41 temporadas
- pontos, saldo de gols, gols marcados: 29 temporadas
- pontos, confronto direto, saldo de gols: 3 temporadas
- pontos (a ordem da tabela publicada): 1 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1994/95: só o campeão (lista de campeões da RSSSF, andochamp.html): o título amador de antes da criação da Primera Divisió pela FAF em 1995, que a federação reconhece (artigo "Primera Divisió" da Wikipédia em inglês e em catalão); a RSSSF não tem página da temporada (nem a tabela em andohist.html), a Wikipédia não tem artigo e o ogol não tem a edição; sem a tabela nem os jogos
- 1995/96: só a tabela final (RSSSF, ando96.html e andohist.html; Wikipédia, "1995–96 Primera Divisió"): nenhuma fonte tem os jogos (a Wikipédia não tem a matriz, a RSSSF só a tabela e a final da copa, o ogol vem vazio); Aldosa -3 pontos na tabela da RSSSF (a Wikipédia não tira os pontos; sem o motivo)
- 1998/99: punições: Engolasters -3 pontos
- 1999/00: resultados anulados, fora do pacote: Benito (o CE Benito desistiu na parada de inverno e os jogos dele foram anulados (RSSSF, ando00.html: "CE Benito withdrew during the winter break; their matches were annulled; their record at the time of withdrawal: 7 1 0 6 5-27 3"); os 7 jogos ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026))
- 2000/01: pontos de bônus da 1ª fase nos grupos finais (um terço dos pontos, arredondado para cima; no grupo de rebaixamento, mais 1; RSSSF, ando01.html) (em ajuste_pontos): FC Santa Coloma 11; Sant Julià 12; Inter Club d'Escaldes 7; Principat 7; Lusitanos 5; Sporting Club d'Escaldes 4; Encamp 7; Deportivo La Massana 5
- 2014/15: a tabela do grupo de rebaixamento da RSSSF (ando2015.html) tira 3 pontos do FC Encamp ("[-3]", sem o motivo: 21 pontos com 7 vitórias e 3 empates); a da Wikipédia não (24), e fecha com os jogos: fica a da Wikipédia
- 2015/16: punições: Penya Encarnada d'Andorra -3 pontos; a tabela da Wikipédia tira 3 pontos da Penya Encarnada (3 pontos com 1 vitória e 3 empates) e fecha com os jogos; a da RSSSF (ando2016.html) dá 6, sem punição: fica a da Wikipédia
- 2016/17: punições: Jenlai -3 pontos
- 2019/20: a RSSSF (ando2020.html, 24ª rodada) dá Atlètic Club 4-0 FC Ordino, e a tabela dela conta esse placar; a matriz da Wikipédia e o ogol dão 5-0, que fecha com a tabela da Wikipédia: fica o 5-0
- 2024/25: punições: Penya Encarnada d'Andorra -3 pontos
- 2025/26: a tabela da RSSSF (ando2026.html, sem os jogos) dá à UE Santa Coloma 14-6-4 e 42-16 gols e ao Esperança 3-5-16 e 18-44; a da Wikipédia, a matriz e o ogol dão 15-6-3 e 45-13, e 2-5-17 e 15-47 (a diferença equivale a um 3-0 ao contrário num jogo entre os dois; o único 3-0 entre eles no ogol é Esperança 0-3 UE Santa Coloma, em 10/05/2026); fica a Wikipédia, que fecha com os jogos; resultados anulados, fora do pacote: Pas de la Casa (o FC Pas de la Casa saiu da liga e os jogos dele foram anulados (RSSSF, ando2026.html: "withdrew before start of season"; Wikipédia: "On 5 November 2025, the competition committee expelled Pas de la Casa from the league after they missed their first match and played the following two with only 13 players officially registered"); os 27 jogos dele no ogol vêm como "ANU" e ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026))

## 6. Campeões, rebaixados e punições

**Títulos:**

- FC Santa Coloma: 13
- Inter Club d'Escaldes: 5
- Principat: 3
- Encamp: 2
- Sant Julià: 2
- Rànger's: 2
- Lusitanos: 2
- Constel·lació Esportiva: 1
- Atlètic Club d'Escaldes: 1
- UE Santa Coloma: 1

**Rebaixamentos:** 35 no total; quem mais caiu: Engordany (4), Encamp (4), Extremenya (3), Penya Encarnada d'Andorra (3), Deportivo La Massana (2).

**Punições em pontos:**

- 1998/99: Engolasters -3
- 2015/16: Penya Encarnada d'Andorra -3
- 2016/17: Jenlai -3
- 2024/25: Penya Encarnada d'Andorra -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/and-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1995/96 · Construccions Emprim:** desistiu da liga depois da temporada (Wikipédia, "1995–96 Primera Divisió": "Construccions Emprim withdrew from the league after the season"); não havia rebaixamento
- **1996/97 · Aldosa:** não havia rebaixamento (a Segona Divisió só foi criada em 1999: "No teams were relegated, as the Segona Divisió was introduced in 1999", Wikipédia, "1995–96 Primera Divisió"); o clube não está na temporada seguinte, sem o motivo nas fontes
- **1996/97 · Les Bons:** não havia rebaixamento (a Segona Divisió só foi criada em 1999: "No teams were relegated, as the Segona Divisió was introduced in 1999", Wikipédia, "1995–96 Primera Divisió"); o clube não está na temporada seguinte, sem o motivo nas fontes
- **1996/97 · Spordany Juvenil:** não havia rebaixamento (a Segona Divisió só foi criada em 1999: "No teams were relegated, as the Segona Divisió was introduced in 1999", Wikipédia, "1995–96 Primera Divisió"); o clube não está na temporada seguinte, sem o motivo nas fontes
- **1997/98 · Veterans d'Andorra:** não houve rebaixamento (RSSSF, ando98.html: "NB: no relegation"); o clube não está em 1998/99, sem o motivo nas fontes
- **1999/00 · Constel·lació Esportiva:** a FAF o proibiu de jogar 2000/01 e, em 21/11/2000, o rebaixou e suspendeu por sete anos, por compra de votos e irregularidades financeiras (RSSSF, ando00.html: "the Andorran FA first forbade Constel-lació to participate in the 2000/01 competition and on November 21, 2000, relegated the club and suspended it for seven (7!) years"); o Sporting d'Escaldes, 7º e último, ficou na 1ª divisão por isso
- **2025/26 · UE Santa Coloma:** 2º colocado, não caiu em campo: a tabela da Wikipédia o marca como rebaixado à Segona Divisió de 2026/27 ("Relegation to the 2026–27 Segona Divisió"), com a nota "UE Santa Coloma and Rànger's failed to obtain a UEFA license"; o calendário de 2026/27 do ogol não o tem (e tem o Sporting Club d'Escaldes, 2º da Segona Divisió, no lugar); nenhuma fonte dá o motivo inteiro (a licença?), a confirmar

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1996/97:** Principat 1-0 FC Santa Coloma (20ª rodada): resultado dado ao Principat, porque o Santa Coloma escalou um jogador irregular (RSSSF, ando97.html: "awarded 1-0, S Coloma used ineligible player"; nota da matriz da Wikipédia: "Match rated due to the use of an unauthorized player")
- **1998/99:** o FC Engolasters perdeu 3 pontos por não comparecer contra o Francfurt Cerni na 22ª rodada (RSSSF, ando99.html: "3 points deducted for not showing up against Francfurt Cerni in round 22"), além do W.O. por 0-3
- **2002/03:** o Sporting Club d'Escaldes, 9º e último da 1ª fase, caiu direto, sem jogar os grupos finais (a tabela da 1ª fase da Wikipédia: "Relegation to Segona Divisió"; a RSSSF, ando03.html, põe a linha dele abaixo do corte); a marca de rebaixado da Wikipédia nos grupos é só a do FC Cerni (Extremenya)
- **2017/18:** a ficha do artigo da Wikipédia dá 104 jogos, mas a RSSSF (ando2018.html) tem as 21 rodadas da fase regular (84 jogos) e os dois grupos finais (12 e 12), o ogol também, e as tabelas fecham com os 108
- **2019/20:** temporada encurtada pela covid: parada em março, depois da 18ª rodada, e retomada em 05/07/2020; a fase regular foi até a 21ª rodada e os grupos finais tiveram um turno só (RSSSF, ando2020.html: "played as a single round robin"); a temporada terminou (sem a marca de interrompida, escopo aprovado em 23/12/2026) / Atlètic Club x UE Engordany (16ª rodada): abandonado aos 66 minutos, 0-0, em 23/02/2020, e completado em 04/03 (os 24 minutos que faltavam), 1-1 (RSSSF: "abandoned at 0-0 in 66'", "remaining 24'"); fica o 1-1, na data em que terminou
- **2022/23:** a UE Engordany, 7ª, perdeu a barragem (Partit de Promoció, fora do pacote) para o CE Carroi (RSSSF, ando2023.html: "CE Carroi promoted, UE Engordany relegated"); a marca de rebaixado da Wikipédia é só a do 8º

## 8. O que não deu para coletar

- **1994/95:** só o campeão; nenhuma fonte tem a tabela nem os jogos. **1995/96:** só a tabela final (RSSSF e Wikipédia).
- **Datas:** 1996/97, 49 jogos sem data, 1997/98, 56 jogos sem data (em 1996/97, a RSSSF não dá a data de algumas rodadas; em 1997/98, ela só tem as rodadas 12 a 22). A hora só vem do ogol, desde 2008/09 (em 2008/09 e 2009/10, só na 1ª fase).
- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** 6 jogos com só o intervalo de datas na RSSSF (a rodada 5 de 1996/97, "Round 5 [Dec 17-20]"): 6 sem data, com "data entre 17 e 20/12 (a página dá só o intervalo)" na observação, 0 com a data exata de outra fonte (0 fora do intervalo); não há outra fonte de datas em 1996/97. Os outros intervalos das páginas da RSSSF ("[Nov 21-22]" em ando00.html, "[Mar 30 and Apr 6]" em ando2011.html) são da copa e da 2ª divisão.
- **Duas datas possíveis (PE-61, Guilherme, 26/12/2026):** 6 jogos com duas datas possíveis da rodada na RSSSF (uma das duas, não um intervalo: a rodada 12 de 1996/97, "[Mar 9 or 16]"): 6 sem data, com "data 9 ou 16/03 (a página dá as duas)" na observação, 0 com a data exata de outra fonte (0 em outro dia); não há outra fonte de datas em 1996/97. O outro "or" das páginas da RSSSF ("First Legs [Mar 9 or 12]" em ando00.html) é das quartas de final da copa.
- **Hora de manhã (conferida em 25/12/2026):** os 3 jogos antes das 11:00 são UE Santa Coloma x FC Santa Coloma (25/10/2009, 10:30), Inter Club d'Escaldes x Penya Encarnada (16/05/2025, 10:30) e Rànger's x Carroi (12/10/2025, 10:00); nenhum é de 2023/24. O calendário do transfermarkt (gesamtspielplan AND1, na hora da Europa Central) dá as mesmas horas nos dois de 2024/25 e 2025/26; o de 2009/10 fica com a hora do ogol, sem outra fonte (o transfermarkt só tem a liga desde 2014/15). Ficam como estão.
- **Autores dos gols:** a RSSSF não os traz na liga, a ESPN não tem a liga e o ogol só tem fichas parciais: nenhum gol com o autor. Sem cartões.
- **Artilheiros:** sem nenhuma fonte em 1994/95, 1995/96, 1998/99, 1999/00, 2000/01, 2001/02, 2002/03, 2004/05, 2005/06, 2007/08 (a RSSSF só tem a linha "Topscorer" em 1996/97, 1997/98 e 2003/04, as Wikipédias deixam essas temporadas em branco, o ogol não tem os autores dos gols antes de 2016/17 e o transfermarkt não tem a liga antes de 2014/15).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Ficam sem data 49 jogos de 1996/97, das rodadas a que a RSSSF não dá a data, e 56 de 1997/98, porque a RSSSF só tem as rodadas 12 a 22. Pela D-228, 6 jogos de 1996/97 ('Round 5 [Dec 17-20]') levam 'data entre 17 e 20/12 (a página dá só o intervalo)'. Pela PE-61 (Guilherme, 26/12/2026), os 6 jogos da rodada 12 de 1996/97 ('Round 12 [Mar 9 or 16]', uma das duas datas) levam 'data 9 ou 16/03 (a página dá as duas)', no texto do módulo comum (intervalos.py). A hora só existe nos jogos do ogol, desde 2008/09 (em 2008/09 e 2009/10, só na 1ª fase), convertida do horário de Brasília para o de Andorra; 6 jogos de 2012/13 e 2013/14 ficam sem hora, porque a do ogol cai depois da meia-noite local. Não há autores dos gols nem cartões: a RSSSF não os traz na liga, a ESPN e o football-data não têm a liga, e as fichas do ogol são parciais. Os artilheiros (ajuste de 25/12/2026) existem em 22 temporadas, pelo voto das fontes. Ficam sem artilheiro as 10 que nenhuma fonte traz: 1994/95, 1995/96, 1998/99 a 2002/03, 2004/05, 2005/06 e 2007/08.
- 1994/95 tem só o campeão e 1995/96 só a tabela final: nenhuma fonte tem os jogos dessas duas edições. Em 1995/96, a RSSSF dá 25 pontos ao Aldosa (Montanbaldosa), 3 a menos que as 9 vitórias e o empate, sem dar o motivo; fica o número da RSSSF.
- Mando sem uma 3ª fonte: em 7 jogos, a RSSSF dá o mando ao contrário do da matriz da Wikipédia (1 em 1996/97, 5 em 2001/02 e 1 em 2003/04, sem o ogol nesses anos). Fica o mando da matriz, com a rodada e a data da RSSSF.
- Fora do escopo (opção B, decisão do Guilherme de 23/12/2026): a barragem com a Segona Divisió (Partit de Promoció) e 2026/27. Os jogos anulados ficam fora, como na tabela oficial: os do CE Benito em 1999/2000 e os do Pas de la Casa em 2025/26.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: a matriz da Wikipédia em todas as temporadas com jogos (1996/97 a 2025/26), fase a fase. A rodada e a data vêm das rodadas da RSSSF (casar_rsssf, que também dá o 3º placar). Desde 2008/09, a data, a hora e a rodada vêm do ogol pelo par e pelo placar (casar_ogol). A matriz é a base também nos anos do ogol porque o ogol não separa as fases (ele dá a fase regular de três turnos como uma só, e os grupos como POff e POut, sem rodada). Placar diferente: fica o da RSSSF ou o do ogol (testar_ogol) só quando fecha melhor com as tabelas (9 trocas pela RSSSF e 1 pelo ogol). 3 pontos por vitória em todas as edições.
- Correções com fonte. Mando: 12 jogos de 2022/23 e 1 de 2023/24 ficam com o mando do ogol e das rodadas da RSSSF, que a matriz inverte. Em 2011/12, um jogo fica com o mando da matriz, que a tabela cruzada da RSSSF confirma, e com a data do ogol. Em 2025/26 saem dois jogos repetidos na matriz. Em 2017/18, os 24 jogos dos grupos finais vêm do ogol, porque o artigo não tem a matriz; são 108 jogos, não os 104 da ficha da Wikipédia. Em 2024/25 há uma derrota para os dois (Penya Encarnada x Atlètic), com o 0-3 de cada um que as tabelas contam. Em 2000/01 entra o bônus de um terço dos pontos nos grupos finais. Não caíram (D-18): Construccions Emprim (1995/96); Aldosa, Les Bons e Spordany Juvenil (1996/97, quando não havia rebaixamento); Veterans d'Andorra (1997/98); Constel·lació (1999/2000, suspenso pela FAF); UE Santa Coloma (2025/26, 2º colocado, com o rebaixamento administrativo a confirmar).
- Identidade 1 (23/12/2026): 31 clubes pelos links e redirecionamentos da Wikipédia. Os nomes de patrocínio e os nomes só de patrocínio de 1997/98 foram casados pelos números com a tabela da Wikipédia. O Sporting Engordany vai para o Sporting Club d'Escaldes, pelo artigo do clube. O Spordany Juvenil fica separado, ao contrário da nota da RSSSF. O Francfurt Cerni e o FC Cerni vão para a UE Extremenya, pelo redirecionamento. O Veterans d'Andorra tem chave própria, embora a Wikipédia o ligue ao FC Andorra. O FC Santa Coloma e o UE Santa Coloma ficam com a sigla na chave.
- Artilheiros (ajuste de 25/12/2026): saem do voto das fontes (PE-T2, um voto por site; `artilheiros` e coleta/and-1/artilheiros_fontes.py). As fontes: a Wikipédia em inglês (ficha e tabela de cada temporada e a lista "Top scorers" do artigo da liga), a RSSSF ("Topscorer" de 1996/97, 1997/98 e 2003/04), a Wikipédia em espanhol (ficha, tabela "Máximos goleadores" e o "Historial"), as estatísticas do ogol (desde 2016/17) e o transfermarkt (só nas temporadas de fase única; nas do split, a lista dele é só da fase regular). Mudaram 7 das 10 temporadas que já tinham artilheiro: 2011/12 (Victor Bernat, 14, no lugar de "Victor Cuadros", 13, que é o mesmo Victor Bernat Cuadros), 2014/15 (Cristian Martínez, 22, não 20), 2019/20 (Genís Soldevila, 16, não 14), 2021/22 (Guillaume Lopez, 21, no lugar do empate a 14 com Jaime Grondona), 2022/23 (Lopez, 15, no lugar de Faysal Chouaib, 19, que só a Wikipédia em inglês dá), 2023/24 (Lopez, 20, no lugar de Domi Berlanga, 14) e 2024/25 (Lopez, 20, não 24). Entraram 12 temporadas novas, e as que não tinham o clube ganharam o clube. Onde olhar: 2025/26, em que Borja Arellano tem 17 gols na Wikipédia em inglês e no transfermarkt e 18 na espanhola e no ogol; fica o 17, da fonte preferida, e o clube Inter Club d'Escaldes, embora ele tenha jogado também pelo UE Santa Coloma. Também 2015/16, em que o Aguilar Gómez, empatado a 12 só na ficha espanhola, fica de fora, e 2018/19, com três empatados a 10.
- Hora: os 3 jogos antes das 11:00 foram conferidos em 25/12/2026: 25/10/2009 às 10:30, 16/05/2025 às 10:30 e 12/10/2025 às 10:00. A nota da seção 3a das pendências diz 2023/24, mas nenhum é dessa temporada. O calendário do transfermarkt (gesamtspielplan AND1, hora da Europa Central) dá as mesmas horas nos de 2024/25 e 2025/26; o de 2009/10 não tem outra fonte, porque o transfermarkt só tem a liga desde 2014/15. Ficam como estão.

## 10. Arquivos

- Código: `coleta/and-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_and.py`.
- Fontes baixadas: `data/coleta/and-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-and-1/`.
- Pacote: `data/coleta/and-1/pacote/`; relatório: `docs/coleta/and-1.md`.
- Refazer do zero: `python coleta/and-1/baixar.py ...` (ver o docstring), `python coleta/and-1/importar.py`, `python coleta/comum-europa/testar_carga.py and-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

