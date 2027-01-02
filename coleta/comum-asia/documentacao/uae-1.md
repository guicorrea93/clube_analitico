# Campeonato dos Emirados Árabes Unidos (`uae-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/uae-1/pacote/`, do código `coleta/uae-1/` e do relatório `docs/coleta/uae-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 53, de 1973/74 a 2025/26; 20 sem jogos.
- **Jogos:** 4701 (4701 com placar); **gols:** 14969; **gols com autor:** 11693 (78%); **cartões:** 5209.
- **Clubes:** 23; **artilheiros:** 21 edições com artilheiro (21 linhas, com empates).
- **Classificação final:** 52 edições; **tabelas publicadas guardadas para conferência:** 528 linhas.
- **No banco:** sim; **último commit do pacote:** 9b8f6fc4.
- **Observação da competição:** UAE Football League (1973/74-2007/08) e UAE Pro League (2008/09 em diante); 1973/74 declarado oficial em 2001

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 53, de 1973/74 a 2025/26 (escopo aprovado pelo Guilherme em 25/11/2026): UAE Football League até 2007/08 e UAE Pro League depois. O título de 1973/74 (Al-Oroba, hoje Sharjah) era "experimental" e foi declarado oficial pela federação em 2001. 1990/91 (Guerra do Golfo) e 2019/20 (covid) sem campeão. Os torneios regionais de antes de 1973 ficam de fora. Campeão e vice: a lista da Wikipédia em inglês ("UAE Pro League"), igual à da RSSSF (`uaechamp.html`) nas 53 temporadas; em 2003/04 o vice é o Shabab Al-Ahli, 2º do grupo do título (D-309, 02/01/2027; a lista dá o Al-Shabab). Títulos: Al-Ain 15, Shabab Al-Ahli 9, Al-Wasl 8, Sharjah 6, Al-Wahda 4, Al-Nasr 3, Al-Shabab 3, Al-Jazira 3.

**Fontes:** RSSSF (`data/coleta/uae-1/rsssf/`, pasta `tablesu/` do site: tabelas de vários anos de 1973/74 a 1996/97, a tabela de confrontos de 1993/94 e os jogos de 1996/97 a 2024/25 (1996/97: as 18 rodadas da 1ª fase, sem o dia, e as 10 da 2ª, que fecham as duas tabelas; RC5-605), com autores dos gols até 2005/06); ogol (competição "liga-emiradense", jogos de 2006/07 a 2025/26: `data/coleta/uae-1/ogol/` e `data/cache/ogol-uae-1/`, para os escudos); Wikipédia em inglês (campeões e vices; identidade dos clubes); site oficial da liga (uaeproleague.ae, 2008/09 em diante: `data/coleta/uae-1/uaepl/` e `data/cache/uaepl-uae-1/`, `baixar_uaepl.py`): estádio dos jogos de 2020/21 em diante (até 2019/20 o site repete em todos os jogos o estádio de hoje de cada clube, como o Hazza bin Zayed, inaugurado em 2014, para o Al-Ain de 2008/09: fica sem), gols com autor e cartões de 2018/19 em diante (a linha do tempo de cada jogo; antes as páginas vêm vazias) e conferência de placares, mandos e datas; transfermarkt (datas, `data/coleta/uae-1/transfermarkt/<ano>.json`, e as rodadas, `gols_<ano>.json` e `baixar_tm_gols.py`: autores dos gols de 2010/11 a 2017/18; o transfermarkt não tem a liga antes de 2010/11). A ESPN não tem a liga; o FBref e o worldfootball bloqueiam o download (403), e o Kooora novo não tem os anos antigos.

**Clubes:** 23. Nome árabe com hífen, na grafia do ogol; homônimos com a cidade (Al-Wahda de Abu Dhabi, Al-Nasr de Dubai, Al-Shabab de Dubai, Al-Arabi de Umm Al Quwain, Al-Urooba de Fujairah). Identidade (decisão do Guilherme, 25/11): o Shabab Al-Ahli continua o Al-Ahli de Dubai (fusão de 2017 com o Al-Shabab e o Dubai CSC, que ficam separados); Sharjah = Al-Oroba; Emirates Club = Oman Club (Ras Al Khaimah, 1969); Khor Fakkan = Al-Khaleej (1981); o Al-Shaab fica separado. Regras em `coleta/uae-1/clubes_uae.py`.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação. Jogos: da RSSSF até 2005/06 e do ogol de 2006/07 em diante; onde os dois discordam, fica o placar que fecha a tabela da RSSSF (e o `awd` da RSSSF vale sobre o ogol); mando corrigido onde o ogol põe o mesmo clube em casa nos dois turnos e o site oficial dá o outro (`OGOL_MANDO`: 1 jogo em 2008/09 e 5 em 2009/10; a RSSSF confirma 5); data do ogol trocada pela do site oficial quando a RSSSF dá a mesma (26 jogos de 2008/09). Rodada com intervalo de datas na RSSSF ("[Sep 11-15]", "[Dec 5,6]"; 1997/98 e 1999/00): jogo sem data, com "data entre ... (a página dá só o intervalo)" (D-228, 25/12/2026). Classificação: a tabela da RSSSF, com o campeão e o vice oficiais em cima (1997/98: a 2ª fase e depois a 1ª; 2003/04: o grupo final e os playoffs de classificação). Pontos por vitória tirados da tabela: 2 até 1994/95 (a tabela de 1987/88 fecha com 3) e 3 de 1995/96 em diante; bônus e punições em `ajuste_pontos`. Desempate do título (fase "Desempate do título", fora da tabela) em 1989/90, 1993/94 e 2005/06. Rebaixado (RC5-601, 02/01/2027): a linha "Relegated" da tabela da RSSSF (a "Relegation Playoff" não conta), o perdedor da repescagem e quem ficou na 2ª divisão pela 2ª fase de 1996/97 (`explicacoes.REBAIXADO`); sem a marca quem ganhou a repescagem (`explicacoes.NAO_REBAIXADO`), com a prova na observação. Autores: as grafias do mesmo jogador que só diferem por acento, hífen, espaço, apóstrofo ou maiúscula ficam juntas no mesmo clube e temporada e em temporadas seguidas no mesmo clube (D-313). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor, conferida com a ficha da temporada na Wikipédia en (2008/09 em diante; a diferença vai para a observação da edição); em 2011/12, 2016/17, 2020/21, 2022/23 e 2025/26, o do site oficial da liga (notícia "Golden Boot Legends"), que confere com a Wikipédia en (D-75, `ARTILHEIRO_OFICIAL`). 1998/99: a tabela da RSSSF dá 58 gols contra ao Sharjah e não soma (657 pró, 655 contra); a classificação fica com os 60 dos jogos (`TABELA_RSSSF`).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 32.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (21): 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1990/91, 1991/92, 1992/93, 1994/95, 1995/96, 2003/04.
- **Edições com menos jogos que o esperado:** 1989/90 (1 de 182), 1993/94 (91 de 90), 1996/97 (120 de 90), 2004/05 (160 de 182), 2005/06 (133 de 132), 2019/20 (133 de 182).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 7 | 3 | 0% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 687 | 45% | 0% | 87% | 0% | 0% | 0% | 47% | 0.0 |
| 2000s | 10 | 1297 | 100% | 0% | 95% | 0% | 0% | 0% | 51% | 0.0 |
| 2010s | 10 | 1621 | 100% | 0% | 100% | 0% | 0% | 0% | 99% | 0.6 |
| 2020s | 6 | 1092 | 100% | 0% | 100% | 100% | 0% | 0% | 100% | 3.9 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1973/74: 3 clubes
- 1974/75: 6 clubes
- 1975/76 a 1982/83:  clubes
- 1983/84: 9 clubes
- 1984/85:  clubes
- 1985/86: 10 clubes
- 1986/87:  clubes
- 1987/88 a 1988/89: 12 clubes
- 1989/90: 14 clubes
- 1990/91:  clubes
- 1991/92: 16 clubes
- 1992/93: 12 clubes
- 1993/94 a 1997/98: 10 clubes
- 1998/99 a 2003/04: 12 clubes
- 2004/05: 14 clubes
- 2005/06 a 2011/12: 12 clubes
- 2012/13 a 2016/17: 14 clubes
- 2017/18: 12 clubes
- 2018/19 a 2025/26: 14 clubes

**Pontos por vitória:**

- 1973/74 a 1974/75: 2
- 1975/76 a 1982/83: 
- 1983/84: 2
- 1984/85: 
- 1985/86: 2
- 1986/87: 
- 1987/88: 3
- 1988/89 a 1989/90: 2
- 1990/91: 
- 1991/92 a 1994/95: 2
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1973/74 a 2007/08: UAE Football League <ano>
- 2008/09 a 2025/26: UAE Pro League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1973/74: pontos corridos, 3 clubes
- 1974/75: pontos corridos, 6 clubes (sem jogos: só a tabela final)
- 1975/76 a 1981/82: só campeão e vice
- 1982/83: pontos corridos (sem jogos; a RSSSF só dá os 2 primeiros da tabela)
- 1983/84: pontos corridos, 9 clubes (sem jogos: só a tabela final)
- 1984/85: só campeão e vice
- 1985/86: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1986/87: só campeão e vice
- 1987/88 a 1988/89: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1989/90: pontos corridos, 14 clubes (jogos incompletos); desempate do título
- 1990/91: só campeão e vice
- 1991/92: pontos corridos, 16 clubes (sem jogos: só a tabela final)
- 1992/93: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1993/94: pontos corridos, 10 clubes; desempate do título
- 1994/95 a 1995/96: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1996/97: duas fases de pontos corridos (10 clubes e depois 6, com bônus)
- 1997/98: duas fases de pontos corridos (10 clubes e depois 8, com bônus)
- 1998/99 a 2002/03: pontos corridos, 12 clubes
- 2003/04: dois grupos de 6, grupo final de 4 e playoffs de classificação
- 2004/05: pontos corridos, 14 clubes (jogos incompletos)
- 2005/06: pontos corridos, 12 clubes; desempate do título
- 2006/07 a 2011/12: pontos corridos, 12 clubes
- 2012/13 a 2016/17: pontos corridos, 14 clubes
- 2017/18: pontos corridos, 12 clubes
- 2018/19: pontos corridos, 14 clubes
- 2019/20: pontos corridos, 14 clubes (jogos incompletos)
- 2020/21 a 2025/26: pontos corridos, 14 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1993/94: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1996/97: Primeira fase (liga); Segunda fase (liga)
- 1997/98: Primeira fase (liga); Segunda fase (liga)
- 2003/04: Primeira fase (grupos, 2 grupos); Grupo final (liga); Disputa do 5º lugar (mata_mata, ida_volta); Disputa do 7º lugar (mata_mata, ida_volta); Disputa do 9º lugar (mata_mata, ida_volta); Disputa do 11º lugar (mata_mata, ida_volta)
- 2005/06: Liga (liga); Desempate do título (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 43 edições
- lista oficial de campeões: 9 edições

**Observações das edições:**

- 1973/74: 1973/74: título "experimental", declarado oficial pela federação em 2001
- 1988/89: a RSSSF tem só 2 jogo(s) da liga: ficam de fora
- 1990/91: temporada cancelada (sem campeão)
- 1995/96: a "Super League" dos 6 primeiros, disputada depois da liga e ganha pelo Al-Nasr, é outro torneio: o campeão oficial de 1995/96 é o Sharjah, 1º da liga (lista oficial)
- 1996/97: duas fases: a 1ª com 10 clubes; os 6 primeiros foram à 2ª (o Al-Wahda com 3 pontos de bônus, no ajuste_pontos); os 4 últimos foram à 2ª fase da 2ª divisão (fora da edição). Ordem (D-02/D-74, bloco de 30/12/2026): a tabela da 2ª fase e depois os 4 últimos da 1ª; Al-Wahda de Abu Dhabi: +3 ponto(s) na tabela da RSSSF (bônus da 1ª fase)
- 1997/98: duas fases: a 1ª com 10 clubes; os 8 primeiros foram à 2ª com bônus de 3, 2 e 1 ponto aos três primeiros da 1ª fase (o bônus está no ajuste_pontos); Al-Ain: +1 ponto(s) na tabela da RSSSF (bônus da 1ª fase); Sharjah: +2 ponto(s) na tabela da RSSSF (bônus da 1ª fase); Al-Wahda de Abu Dhabi: +3 ponto(s) na tabela da RSSSF (bônus da 1ª fase)
- 1999/00: Al-Ain: +1 ponto(s) na tabela da RSSSF (punição ou bônus); Al-Nasr de Dubai: +4 ponto(s) na tabela da RSSSF (punição ou bônus); Al-Wahda de Abu Dhabi: +3 ponto(s) na tabela da RSSSF (punição ou bônus); Al-Wasl: +2 ponto(s) na tabela da RSSSF (punição ou bônus)
- 2000/01: Ittihad Kalba: -1 ponto(s) na tabela da RSSSF (punição ou bônus)
- 2003/04: fase de grupos (2 grupos de 6), grupo final dos 2 primeiros de cada grupo e playoffs de ida e volta pelo 5º, 7º, 9º e 11º lugares; sem rebaixamento; vice: Shabab Al-Ahli (D-309, 02/01/2027), 2º da tabela do grupo do título na RSSSF (uae04: 13 pontos contra 7 do Al-Shabab; D-74) e um dos dois clubes da vaga na Liga dos Campeões da AFC de 2005 na Wikipédia en (2003–04 UAE Football League), com o Al-Ain; a lista de campeões da Wikipédia en dá o Al-Shabab
- 2004/05: a RSSSF tem 160 dos 182 jogos da fase de liga
- 2007/08: Hatta x Al-Dhafra: placar da RSSSF (o ogol dá 2-1)
- 2008/09: Al-Wahda de Abu Dhabi x Al-Jazira: mando corrigido (o ogol dá Al-Jazira 1-1 Al-Wahda de Abu Dhabi em 2008-09-19); Al-Shabab de Dubai x Al-Wasl: placar da RSSSF (o ogol dá 3-2); site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 92, a 1 dia em 11 e a 2 ou 3 dias em 3 (o pacote fica com as suas); 26 data(s) do ogol trocadas pela do site, igual à da RSSSF
- 2009/10: Ajman x Al-Dhafra: mando corrigido (o ogol dá Al-Dhafra 1-4 Ajman); Al-Shabab de Dubai x Al-Jazira: mando corrigido (o ogol dá Al-Jazira 2-1 Al-Shabab de Dubai); Sharjah x Emirates Club: mando corrigido (o ogol dá Emirates Club 1-1 Sharjah); Al-Nasr de Dubai x Al-Ain: mando corrigido (o ogol dá Al-Ain 2-0 Al-Nasr de Dubai); Baniyas x Al-Wasl: mando corrigido (o ogol dá Al-Wasl 1-2 Baniyas); Emirates Club x Al-Wasl: placar da RSSSF (o ogol dá 4-0); site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 120, a 1 dia em 8 e a 2 ou 3 dias em 0 (o pacote fica com as suas)
- 2010/11: site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 132, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas); transfermarkt (rodadas): autores dos gols em 132 jogos; artilheiro: a soma dos gols com autor dá 18 a André Senghor; a ficha da Wikipédia en dá André Senghor, 16
- 2011/12: site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 131, a 1 dia em 0 e a 2 ou 3 dias em 1 (o pacote fica com as suas); transfermarkt (rodadas): autores dos gols em 127 jogos; 2 sem o jogo ou com outro placar; 3 em que os gols não somam o placar; artilheiro: Asamoah Gyan, 22 gols, pelo site oficial da liga (uaeproleague.ae, "Golden Boot Legends") e pela Wikipédia en; a soma dos gols com autor (431 de 449) dá 19 a Asamoah Gyan; o transfermarkt dá 21
- 2012/13: 1 jogo(s) que faltam no ogol entraram pela RSSSF; 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 181, a 1 dia em 1 e a 2 ou 3 dias em 0 (o pacote fica com as suas); transfermarkt (rodadas): autores dos gols em 180 jogos; 1 em que os gols não somam o placar
- 2013/14: 1 jogo(s) que faltam no ogol entraram pela RSSSF; 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 181, a 1 dia em 1 e a 2 ou 3 dias em 0 (o pacote fica com as suas); transfermarkt (rodadas): autores dos gols em 179 jogos; 1 sem o jogo ou com outro placar; 1 em que os gols não somam o placar
- 2014/15: site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 182, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas); transfermarkt (rodadas): autores dos gols em 182 jogos
- 2015/16: site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 182, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas); transfermarkt (rodadas): autores dos gols em 181 jogos; 1 em que os gols não somam o placar
- 2016/17: 3 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 180, a 1 dia em 2 e a 2 ou 3 dias em 0 (o pacote fica com as suas); transfermarkt (rodadas): autores dos gols em 182 jogos; artilheiro: Ali Mabkhout, 33 gols, pelo site oficial da liga (uaeproleague.ae, "Golden Boot Legends") e pela Wikipédia en; a soma dos gols com autor (571 de 571) dá 31 a Ali Mabkhout; o transfermarkt dá 31, como a soma (os autores de 2016/17 são os do transfermarkt)
- 2017/18: site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 132, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas); transfermarkt (rodadas): autores dos gols em 132 jogos
- 2018/19: site oficial (uaeproleague.ae): estádio em 0 jogos (antes de 2020/21 o site repete o estádio de cada clube em todos os jogos dele: fica sem); datas iguais às do pacote em 182, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas); site oficial: linha do tempo em 182 jogos; gols com autor em 182 (onde a soma fecha com o placar) e cartões em 138 (onde todos têm o clube); gols com autor do site oficial: o site não marca o gol de pênalti (só gol e gol contra), então nenhum pênalti fica marcado e o pênalti conta como gol normal (não há outra fonte por jogo baixada para marcar)
- 2019/20: temporada cancelada (sem campeão); gols com autor do site oficial: o site não marca o gol de pênalti (só gol e gol contra), então nenhum pênalti fica marcado e o pênalti conta como gol normal (não há outra fonte por jogo baixada para marcar)
- 2020/21: site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 182, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas); site oficial: linha do tempo em 182 jogos; gols com autor em 181 (onde a soma fecha com o placar) e cartões em 173 (onde todos têm o clube); gols com autor do site oficial: o site não marca o gol de pênalti (só gol e gol contra), então nenhum pênalti fica marcado e o pênalti conta como gol normal (não há outra fonte por jogo baixada para marcar); artilheiro: Ali Mabkhout, 25 gols, pelo site oficial da liga (uaeproleague.ae, "Golden Boot Legends") e pela Wikipédia en; a soma dos gols com autor (564 de 567) dá 24 a Ali Mabkhout; o transfermarkt também dá 25
- 2021/22: 1 jogo(s) que faltam no ogol entraram pela RSSSF; 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 181, a 1 dia em 1 e a 2 ou 3 dias em 0 (o pacote fica com as suas); site oficial: linha do tempo em 182 jogos; gols com autor em 181 (onde a soma fecha com o placar) e cartões em 173 (onde todos têm o clube); gols com autor do site oficial: o site não marca o gol de pênalti (só gol e gol contra), então nenhum pênalti fica marcado e o pênalti conta como gol normal (não há outra fonte por jogo baixada para marcar)
- 2022/23: 1 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 181, a 1 dia em 1 e a 2 ou 3 dias em 0 (o pacote fica com as suas); site oficial: linha do tempo em 182 jogos; gols com autor em 181 (onde a soma fecha com o placar) e cartões em 172 (onde todos têm o clube); gols com autor do site oficial: o site não marca o gol de pênalti (só gol e gol contra), então nenhum pênalti fica marcado e o pênalti conta como gol normal (não há outra fonte por jogo baixada para marcar); artilheiro: Laba Kodjo, 28 gols, pelo site oficial da liga (uaeproleague.ae, "Golden Boot Legends") e pela Wikipédia en; a soma dos gols com autor (548 de 551) dá 27 a Ali Mabkhout e Laba Kodjo; o transfermarkt também dá 28 a ele e 27 ao Ali Mabkhout
- 2023/24: 28 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 154, a 1 dia em 19 e a 2 ou 3 dias em 9 (o pacote fica com as suas); site oficial: linha do tempo em 182 jogos; gols com autor em 181 (onde a soma fecha com o placar) e cartões em 173 (onde todos têm o clube); gols com autor do site oficial: o site não marca o gol de pênalti (só gol e gol contra), então nenhum pênalti fica marcado e o pênalti conta como gol normal (não há outra fonte por jogo baixada para marcar); artilheiro: a soma dos gols com autor dá 18 a Omar Khribin; a ficha da Wikipédia en dá Omar Khribin, 19
- 2024/25: 4 data(s) do transfermarkt no lugar das do ogol (o dia seguinte nos jogos da noite ou a data da rodada seguinte); site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 178, a 1 dia em 4 e a 2 ou 3 dias em 0 (o pacote fica com as suas); site oficial: linha do tempo em 182 jogos; gols com autor em 182 (onde a soma fecha com o placar) e cartões em 175 (onde todos têm o clube); gols com autor do site oficial: o site não marca o gol de pênalti (só gol e gol contra), então nenhum pênalti fica marcado e o pênalti conta como gol normal (não há outra fonte por jogo baixada para marcar)
- 2025/26: site oficial (uaeproleague.ae): estádio em 182 jogos; datas iguais às do pacote em 182, a 1 dia em 0 e a 2 ou 3 dias em 0 (o pacote fica com as suas); site oficial: linha do tempo em 182 jogos; gols com autor em 182 (onde a soma fecha com o placar) e cartões em 171 (onde todos têm o clube); gols com autor do site oficial: o site não marca o gol de pênalti (só gol e gol contra), então nenhum pênalti fica marcado e o pênalti conta como gol normal (não há outra fonte por jogo baixada para marcar); artilheiro: Laba Kodjo, 25 gols, pelo site oficial da liga (uaeproleague.ae, "Golden Boot Legends") e pela Wikipédia en; a soma dos gols com autor (513 de 513) dá 25 a Laba Kodjo; o transfermarkt dá 23

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Ain: 15
- Shabab Al-Ahli: 9
- Al-Wasl: 8
- Sharjah: 6
- Al-Wahda de Abu Dhabi: 4
- Al-Nasr de Dubai: 3
- Al-Shabab de Dubai: 3
- Al-Jazira: 3
- Sem campeão: 1990/91, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1973/74 | Sharjah | Shabab Al-Ahli |
| 1974/75 | Shabab Al-Ahli | Sharjah |
| 1975/76 | Shabab Al-Ahli | Al-Ain |
| 1976/77 | Al-Ain | Sharjah |
| 1977/78 | Al-Nasr de Dubai | Al-Ain |
| 1978/79 | Al-Nasr de Dubai | Sharjah |
| 1979/80 | Shabab Al-Ahli | Al-Shaab |
| 1980/81 | Al-Ain | Al-Nasr de Dubai |
| 1981/82 | Al-Wasl | Al-Ain |
| 1982/83 | Al-Wasl | Sharjah |
| 1983/84 | Al-Ain | Al-Wasl |
| 1984/85 | Al-Wasl | Al-Shaab |
| 1985/86 | Al-Nasr de Dubai | Al-Wasl |
| 1986/87 | Sharjah | Al-Wasl |
| 1987/88 | Al-Wasl | Sharjah |
| 1988/89 | Sharjah | Al-Wasl |
| 1989/90 | Al-Shabab de Dubai | Al-Wasl |
| 1990/91 | — | — |
| 1991/92 | Al-Wasl | Sharjah |
| 1992/93 | Al-Ain | Al-Wasl |
| 1993/94 | Sharjah | Al-Ain |
| 1994/95 | Al-Shabab de Dubai | Al-Ain |
| 1995/96 | Sharjah | Al-Wasl |
| 1996/97 | Al-Wasl | Al-Nasr de Dubai |
| 1997/98 | Al-Ain | Sharjah |
| 1998/99 | Al-Wahda de Abu Dhabi | Al-Ain |
| 1999/00 | Al-Ain | Al-Nasr de Dubai |
| 2000/01 | Al-Wahda de Abu Dhabi | Shabab Al-Ahli |
| 2001/02 | Al-Ain | Al-Jazira |
| 2002/03 | Al-Ain | Al-Wahda de Abu Dhabi |
| 2003/04 | Al-Ain | Shabab Al-Ahli |
| 2004/05 | Al-Wahda de Abu Dhabi | Al-Ain |
| 2005/06 | Shabab Al-Ahli | Al-Wahda de Abu Dhabi |
| 2006/07 | Al-Wasl | Al-Wahda de Abu Dhabi |
| 2007/08 | Al-Shabab de Dubai | Al-Jazira |
| 2008/09 | Shabab Al-Ahli | Al-Jazira |
| 2009/10 | Al-Wahda de Abu Dhabi | Al-Jazira |
| 2010/11 | Al-Jazira | Baniyas |
| 2011/12 | Al-Ain | Al-Nasr de Dubai |
| 2012/13 | Al-Ain | Shabab Al-Ahli |
| 2013/14 | Shabab Al-Ahli | Al-Wahda de Abu Dhabi |
| 2014/15 | Al-Ain | Al-Jazira |
| 2015/16 | Shabab Al-Ahli | Al-Ain |
| 2016/17 | Al-Jazira | Al-Wasl |
| 2017/18 | Al-Ain | Al-Wahda de Abu Dhabi |
| 2018/19 | Sharjah | Shabab Al-Ahli |
| 2019/20 | — | — |
| 2020/21 | Al-Jazira | Baniyas |
| 2021/22 | Al-Ain | Sharjah |
| 2022/23 | Shabab Al-Ahli | Al-Ain |
| 2023/24 | Al-Wasl | Shabab Al-Ahli |
| 2024/25 | Shabab Al-Ahli | Sharjah |
| 2025/26 | Al-Ain | Shabab Al-Ahli |

**Rebaixados marcados na classificação:** 67 em 34 edições (só onde a tabela publicada marca a queda); quem mais caiu: Emirates Club (9), Ittihad Kalba (7), Al-Shaab (5), Al-Fujairah (5), Baniyas (5).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1996/97: Al-Wahda de Abu Dhabi +3
- 1997/98: Al-Ain +1
- 1997/98: Sharjah +2
- 1997/98: Al-Wahda de Abu Dhabi +3
- 1999/00: Al-Ain +1
- 1999/00: Al-Nasr de Dubai +4
- 1999/00: Al-Wahda de Abu Dhabi +3
- 1999/00: Al-Wasl +2
- 2000/01: Ittihad Kalba -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/uae-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 3)

- **1999 · Sharjah:** [gc = 60] a tabela da RSSSF (e a da Wikipédia en, cópia dela) dá 58 gols contra, mas soma 657 gols pró e 655 contra; os 198 jogos da RSSSF dão 60, e os outros 11 clubes fecham com a tabela: erro de digitação na tabela (pendências de fonte, 25/12/2026)
- **2023 · Al-Wasl:** [gp = 53] a RSSSF conta o 2-0 de campo contra o Al-Nasr de Dubai; com o 3-0 dado, 53 gols pró, como na tabela da Wikipédia en (UAE1-004)
- **2023 · Al-Nasr de Dubai:** [gc = 43] a RSSSF conta o 2-0 de campo contra o Al-Wasl; com o 3-0 dado, 43 gols contra, como na tabela da Wikipédia en (UAE1-004)

### Jogos decididos fora de campo (placar oficial; o de campo no gols_texto) (`AWD`, 1)

- **2023 · Al-Wasl · Al-Nasr de Dubai:** [gm = 3, gv = 0, campo = (2, 0)] a comissão disciplinar deu 3-0 ao Al-Wasl porque o Al-Nasr violou a regra de substituições (Emirates 24|7, 22/02/2023); pontos e posições não mudam (UAE1-004)

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 1)

- **2011 · Ittihad Kalba · Al-Nasr de Dubai:** [gm = 1, gv = 2] o ogol dá 1-3; o transfermarkt (gesamtspielplan UAE1 2010) dá 1-2 e com ele a tabela da RSSSF fecha: Al-Nasr 34-30, Kalba 39-56 (UAE1-005)

### Identidade dos clubes

Regras em `coleta/uae-1/clubes_uae.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga dos Emirados: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome árabe com hífen, na grafia do ogol (o nome pelo qual o clube é conhecido no Brasil). Homônimo
de clube de outro país leva a cidade (plano único, 2.2): Al-Wahda de Abu Dhabi, Al-Nasr de Dubai, Al-Shabab de Dubai
(o Al-Shabab puro é o saudita), Al-Arabi de Umm Al Quwain, Al-Urooba de Fujairah.

Identidade (decisão do Guilherme, 25/11/2026):
- Shabab Al-Ahli = Al-Ahli de Dubai (a fusão de 2017 com o Al-Shabab e o Dubai CSC continua o Al-Ahli, que conta os
  títulos dele); o Al-Shabab de Dubai (Al-Shabab Al-Arabi de 2012 a 2017) e o Dubai CSC são clubes separados;
- Sharjah = Al-Oroba (o campeão de 1973/74; troca de nome na mesma cidade);
- Al-Shaab (Sharjah) é separado (fechou em 2017, juntando-se ao Sharjah);
- Emirates Club = Oman Club (Ras Al Khaimah, 1969; Al Qadsia em 1982; Emirates em 1984): mesma linhagem e cidade; o Ras Al
  Khaimah Club, que se juntou a ele em 2011, fica separado (como na fusão de Dubai);
- Khor Fakkan = Al-Khaleej de Khor Fakkan (1981; novo nome em 2017);
- Al-Urooba de Fujairah (Mirbah e Qidfa, 1972) não é o Al-Oroba do Sharjah;
- Dibba Al-Fujairah (Dibba FC, 1967) e Dibba Al-Hisn (1980, emirado de Sharjah) são clubes diferentes;
- Ittihad Kalba = Kalba Union (a RSSSF dos anos 1990 traduz o nome); Al-Fujairah = Al-Ahli de Fujairah.
Fonte das identidades: os artigos dos clubes na Wikipédia em inglês (consulta de 02/12/2026).

CLUBES: nome de exibição -> (cidade, emirado). REGRAS: (regex sobre a grafia, sem "Al"/"Al-"/"Club"/"FC"/"SC", em
minúsculas) -> nome. Grafia sem regra é erro (de propósito).
```

## 8. O que não deu para coletar

- **Fora do pacote:** a Copa do Presidente, a Copa da Liga, a Supercopa, a 2ª divisão, a repescagem e a "Super League" de 1995/96 (torneio dos 6 primeiros depois da liga, ganho pelo Al-Nasr; o campeão oficial é o Sharjah, 1º da liga).
- **Edições sem jogos:** 20 (1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1990/91, 1991/92, 1992/93, 1994/95, 1995/96).
- **Edições sem jogos** (20): 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1990/91, 1991/92, 1992/93, 1994/95, 1995/96.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- 21 temporadas sem jogos (1974/75-1992/93, menos 1989/90, e 1994/95-1996/97): a RSSSF só tem a tabela, e em 1975/76-1982/83, 1984/85, 1986/87 e 1990/91 nem a página. O ogol só tem jogos de 2006/07 em diante e o transfermarkt de 2010/11. A Wikipédia ar tem só fichas, algumas com tabela sem fonte. Nessas, só campeão e vice ou a tabela. Fonte que resolveria: o arquivo da federação ou da UAE Pro League, ou jornais da época (procurado em 25/12: RSSSF, ogol, Wikipédia ar e en, transfermarkt, Kooora; FBref e worldfootball bloqueados).
- 2004/05: a RSSSF tem 160 dos 182 jogos; o ogol, o transfermarkt e o site oficial não têm o ano, e a Wikipédia só a tabela. A tabela não é conferida (procurado em 25/12).
- Autores dos gols só de 1997/98 a 2005/06 (RSSSF) e de 2010/11 em diante (transfermarkt até 2017/18, site oficial depois). Faltam 2006/07 a 2009/10: o transfermarkt não tem esses anos e o site oficial tem a página vazia. Faltam também 15 jogos de 2010/11-2025/26 em que os gols não somam o placar. Cartões só de 2018/19 em diante (156 jogos sem, por cartão sem clube); estádio só de 2020/21 em diante. Sem público (o site oficial esconde). O artilheiro da soma difere da Wikipédia en em 6 temporadas (anotado). Fonte que resolveria: o arquivo da liga ou o Kooora antigo para 2006/07-2009/10.
- 2009/10 Shabab Al-Ahli x Al-Wahda de Abu Dhabi: o site oficial e a RSSSF põem o 3-1 em casa do Al-Wahda (28/09/2009) e o 2-1 em casa do Shabab Al-Ahli; o ogol e a matriz da Wikipédia en, o contrário. Fica o do ogol, a tabela é a mesma; sem 3ª fonte. 2011/12 Al-Ain x Ajman: o ogol e o site põem o Al-Ain em casa nos dois turnos, e só a matriz da Wikipédia en dá o outro mando.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/uae-1.md`):

- RC5-601 (alta) B rebaixados (repescagem não lida) — 1991/92, 1997/98, 1999/00, 2000/01: RSSSF uae92 ('Relegation Playoff: Kalba Utd. 1-1 Al Emirates [aet, 5-4 pen]': o Kalba fica, o Emirates cai), uae98 ('Promoted: Al-Khaleej, Bani Yas (remain in first division)', pela Promotion/Relegation League), uae00 (E
- RC5-605 (media) C jogos (edição sem jogos) — 1996/97: a RSSSF uae97 (data/coleta/uae-1/rsssf/uae97.html) tem as 18 rodadas da 1ª fase (90 jogos) e as 10 da 2ª fase (30 jogos, com os dias das rodadas), que fecham as duas tabelas; algumas marcadas '[inferred]' | SUGESTÃO: imp
- RC5-609 (baixa) D autores (acento e hífen) — 1998/99 a 2025/26: revisao/RC6/AS22/grafias.txt; a regra do RC5-344 não compara sem acento e hífen | SUGESTÃO: comparar também sem acento, hífen e espaço; fonte: https://www.rsssf.org/tablesu/uae99.html ; mexer em: coleta/uae-1/importar.py

## 10. Arquivos e comandos

Código em `coleta/uae-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga dos Emirados no ogol ("liga-emiradense", |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão dos Emirados Árabes Unidos para data/coleta/uae-1/rsssf/: a lista de campeões |
| `baixar_tm_gols.py` | Baixa as rodadas ("spieltag") da liga dos Emirados no transfermarkt (UAE1) e tira de cada jogo os autores dos gols, |
| `baixar_uaepl.py` | Baixa do site oficial da liga (uaeproleague.ae, a UAE Pro League) os jogos da 1ª divisão de 2008/09 em diante e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês a página da liga dos Emirados ("UAE Pro League": lista de campeões e vices de 1973/74 em |
| `campeoes_wiki.py` | Campeão e vice de cada temporada da liga dos Emirados pela Wikipédia em inglês (página "UAE Pro League", seção "List of |
| `clubes_uae.py` | Identidade dos clubes da liga dos Emirados: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga dos Emirados, com a prova de cada um (revisão de 03/12/2026). |
| `fontes.py` | Jogos e tabelas de cada fonte da liga dos Emirados, já com o nome de exibição dos clubes (clubes_uae.py). |
| `importar.py` | Monta o pacote do Campeonato dos Emirados Árabes Unidos (uae-1) em data/coleta/uae-1/pacote/ e o relatório |
| `ler_rsssf.py` | Lê as páginas da RSSSF dos Emirados (data/coleta/uae-1/rsssf/uaeNN.html e uaeNNNN.html, uma por temporada; o nome |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/uae-1.md) a partir do pacote e de data/coleta/uae-1/conferencia_detalhe.json. |

- Fontes baixadas: `data/coleta/uae-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-uae-1/`.
- Pacote: `data/coleta/uae-1/pacote/`; relatório: `docs/coleta/uae-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/uae-1/baixar_ogol.py
python coleta/uae-1/baixar_rsssf.py
python coleta/uae-1/baixar_tm_gols.py
python coleta/uae-1/baixar_uaepl.py
python coleta/uae-1/baixar_wikipedia.py
python coleta/uae-1/importar.py
python coleta/uae-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py uae-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

