# Campeonato Antiguano (`atg-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/atg-1/pacote/`, do código `coleta/atg-1/` e do relatório `docs/coleta/atg-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 53, de 1961 a 2025/26; 26 sem jogos.
- **Jogos:** 2433 (2353 com placar); **gols:** 7921; **gols com autor:** 1367 (17%); **cartões:** 0.
- **Clubes:** 46; **artilheiros:** 7 edições com artilheiro (7 linhas, com empates).
- **Classificação final:** 53 edições; **tabelas publicadas guardadas para conferência:** 329 linhas.
- **No banco:** sim; **último commit do pacote:** 56be6d253.
- **Observação da competição:** 1ª divisão de Antígua e Barbuda (Premier Division) de 1961 a 2025/26, uma edição por título da lista de campeões da RSSSF (52 títulos), e o campeonato de 2019/20, abandonado sem campeão. Até 1996/97 só o campeão (1974/75 com a tabela final); de 1997/98 em diante os jogos das páginas da RSSSF.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Antígua e Barbuda (atg-1), uma por título, como na lista de campeões da RSSSF
(tablesa/antigchamp.html, 52 títulos de 1961 a 2025/26). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A):

- 1961 a 1996/97: só o campeão (a lista; as páginas de 1961, 1969/70, 1984/85, 1985/86 e 1994/95 só dizem o campeão), menos
  1974/75, com a tabela final da página (antig74). Anos "not known" e 1968 ("not awarded", sem dados) sem edição.
- 1997/98 a 2025/26: a Premier Division de cada página (as copas, a 2ª e a 3ª divisões, as ligas regionais e as
  repescagens de acesso e queda ficam de fora). 2019/20: abandonado (pandemia de covid-19), com os jogos e sem campeão.
  2020/21 e 2021/22 não houve; 2026/27, em andamento, fica de fora.
```

**Edições:** 53, uma por título, como a lista de campeões da RSSSF (`antigchamp.html`, 52 títulos de 1961 a 2025/26; os anos "not known", 1968 "not awarded" e 2020/21 e 2021/22 "not held" sem edição), e o campeonato de 2019/20, abandonado sem campeão. Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página só a Premier Division (as copas, a 2ª e a 3ª divisões, as ligas regionais e as repescagens de acesso e queda ficam de fora). 2026/27, em andamento, fica de fora.

**Clubes:** nomes e identidades no começo de `coleta/atg-1/clubes_atg.py` (Parham FC = J and J Construction; Pan Am Jets = Arsenal; Liberta FC dos anos 1980 x Liberta Black Hawks; Goldsmitty = Smitty = Celtics, D-137; Villa Lions = Aston Villa (Antígua), D-138).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 20.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 2004/05, 2005/06.
- **Edições sem tabela para conferir** (31): 1961, 1962, 1967, 1969/70, 1970/71, 1971, 1972, 1973, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1983, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1991/92, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 2000/01, 2001/02, 2011/12.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 4): 1997/98, 1998/99, 2000/01, 2001/02.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2005/06 (91 de 90), 2006/07 (91 de 90), 2008/09 (91 de 90), 2015/16 (91 de 90), 2022/23 (144 de 143), 2023/24 (136 de 135).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 8 | 114 | 23% | 0% | 74% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 883 | 81% | 0% | 98% | 0% | 0% | 0% | 42% | 0.0 |
| 2010s | 10 | 891 | 90% | 0% | 90% | 0% | 0% | 0% | 9% | 0.0 |
| 2020s | 4 | 545 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1961 a 1973: 0 clubes
- 1974/75: 10 clubes
- 1975/76 a 1996/97: 0 clubes
- 1997/98 a 1999/00: 10 clubes
- 2000/01 a 2001/02: 12 clubes
- 2002/03: 10 clubes
- 2003/04 a 2004/05: 8 clubes
- 2005/06 a 2019/20: 10 clubes
- 2022/23: 16 clubes
- 2023/24: 15 clubes
- 2024/25: 14 clubes
- 2025/26: 12 clubes

**Pontos por vitória:**

- 1961 a 1973: 
- 1974/75: 2
- 1975/76 a 1996/97: 
- 1997/98 a 2025/26: 3

**Nome oficial:**

- 1961 a 2025/26: Campeonato de Antígua e Barbuda <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1961 a 1973: só o campeão
- 1974/75: sem jogos (só a tabela final)
- 1975/76 a 1978/79: só o campeão
- 1983: só o campeão e o vice
- 1983/84 a 1996/97: só o campeão
- 1997/98 a 1998/99: jogos incompletos; pontos corridos
- 1999/00: pontos corridos + mata-mata
- 2000/01 a 2001/02: jogos incompletos; pontos corridos
- 2002/03 a 2019/20: pontos corridos
- 2022/23: pontos corridos + 4 grupos
- 2023/24: pontos corridos + 3 grupos
- 2024/25: pontos corridos + 2 grupos
- 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1999/00: Primeira fase (liga); Segunda fase (liga); Final (mata_mata, ida_volta)
- 2022/23: Primeira fase (liga); Fase final (grupos, 4 grupos)
- 2023/24: Primeira fase (liga); Fase final (grupos, 3 grupos)
- 2024/25: Primeira fase (liga); Fase final (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 27 edições
- lista de campeões da RSSSF: 26 edições

**Observações das edições:**

- 1961: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1962: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1967: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1969/70: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1970/71: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1971: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1972: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1973: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1974/75: só a tabela final da página (antig74), sem os jogos; o Aston Villa da tabela fica no mesmo clube do Villa Lions / Aston Villa (Antígua) de hoje (D-138 b), com dúvida: a Wikipédia en dá o clube como fundado em 1968, como Villa Lions, mas nenhuma fonte liga o Aston Villa de 1974/75 a ele (ATG1-003)
- 1975/76: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1976/77: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1977/78: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1978/79: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1983: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1983/84: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada; o Empire caiu (lista de campeões, [*5]: "they were first relegated in 1984 but immediately returned"), em posição que a página não dá
- 1984/85: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1985/86: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1986/87: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1987/88: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1988/89: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1989/90: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1991/92: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1993/94: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1994/95: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada; o Tryum caiu (antig95: "Tryum FC were relegated in spite of winning their first three matches"), em posição que a página não dá
- 1995/96: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1996/97: só o campeão (lista da RSSSF, antigchamp.html): a RSSSF não tem os jogos desta temporada
- 1997/98: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1998/99: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2000/01: Police e Lion Hill Spliff sem a marca de rebaixado: a página diz "after the season, the relegation of Police and Lion Hill was annulled; they remain at the 1st level", mas a 1ª de 2001/02 (antig02) não tem os dois e diz "Promoted: Liberta and Lion Hill" (D-140); jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2001/02: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2011/12: a classificação é a tabela final da página (antig2012), que não tem os jogos; os 90 jogos vêm do ogol, só com o placar (D-139; as datas do ogol nas temporadas antigas erram um dia); a soma deles dá a tabela em 7 dos 10 clubes, e All Saints United, Willikies e Empire diferem em um gol
- 2019/20: campeonato abandonado (pandemia de covid-19), sem título (lista da RSSSF: "abandoned"); a classificação é a tabela da página no momento da parada ("Table at abandonment")

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Empire: 13
- Parham FC: 6
- Bassa: 5
- SAP: 4
- English Harbour: 3
- Pan Am Jets: 2
- Supa Stars: 2
- Lion Hill Spliff: 2
- Aston Villa (Antígua): 2
- Liberta FC: 2
- Old Road: 2
- Hoppers: 2
- Grenades: 2
- All Saints United: 2
- Atomic: 1
- Five Islands: 1
- Liberta Black Hawks: 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1961 | Atomic | — |
| 1962 | Pan Am Jets | — |
| 1967 | Pan Am Jets | — |
| 1969/70 | Empire | — |
| 1970/71 | Empire | — |
| 1971 | Empire | — |
| 1972 | Empire | — |
| 1973 | Empire | — |
| 1974/75 | Empire | Supa Stars |
| 1975/76 | Supa Stars | — |
| 1976/77 | Supa Stars | — |
| 1977/78 | Five Islands | — |
| 1978/79 | Empire | — |
| 1983 | Lion Hill Spliff | Empire |
| 1983/84 | Aston Villa (Antígua) | — |
| 1984/85 | Liberta FC | — |
| 1985/86 | Aston Villa (Antígua) | — |
| 1986/87 | Liberta FC | — |
| 1987/88 | Empire | — |
| 1988/89 | SAP | — |
| 1989/90 | Parham FC | — |
| 1991/92 | Empire | — |
| 1993/94 | Lion Hill Spliff | — |
| 1994/95 | English Harbour | — |
| 1995/96 | English Harbour | — |
| 1996/97 | English Harbour | — |
| 1997/98 | Empire | English Harbour |
| 1998/99 | Empire | Parham FC |
| 1999/00 | Empire | English Harbour |
| 2000/01 | Empire | Bassa |
| 2001/02 | Parham FC | Empire |
| 2002/03 | Parham FC | SAP |
| 2003/04 | Bassa | SAP |
| 2004/05 | Bassa | Hoppers |
| 2005/06 | SAP | Hoppers |
| 2006/07 | Bassa | SAP |
| 2007/08 | Bassa | Hoppers |
| 2008/09 | SAP | Hoppers |
| 2009/10 | Bassa | Old Road |
| 2010/11 | Parham FC | Hoppers |
| 2011/12 | Old Road | All Saints United |
| 2012/13 | Old Road | Hoppers |
| 2013/14 | SAP | Parham FC |
| 2014/15 | Parham FC | Hoppers |
| 2015/16 | Hoppers | Grenades |
| 2016/17 | Parham FC | Hoppers |
| 2017/18 | Hoppers | Five Islands |
| 2018/19 | Liberta Black Hawks | Hoppers |
| 2019/20 | — | — |
| 2022/23 | Grenades | All Saints United |
| 2023/24 | All Saints United | Grenades |
| 2024/25 | All Saints United | Grenades |
| 2025/26 | Grenades | All Saints United |

**Rebaixados marcados na classificação:** 66 em 28 edições (só onde a tabela publicada marca a queda); quem mais caiu: Empire (5), Liberta Black Hawks (5), Tryum (3), Old Road (3), Bullets (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2004/05: Parham FC -3
- 2004/05: English Harbour -3
- 2022/23: Liberta Black Hawks -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/atg-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 27)

- **antig05 · 72:** «Arnold James 4-3 (pen), Everton Gonsalves 5-3;» → «Arnold James (pen), Everton Gonsalves;»: linha de autores lida como jogo
- **antig05 · 31:** «Empire          0-3 Hoppers» → «(Empire v Hoppers: the Round 5 match, listed there)»: jogo repetido
- **antig99 · 33:** «» → «[date unknown]»: jogos sem data
- **antig99 · 31:** «[originally 2-1, awarded 0-2 to English» → «[originally 2-1, awarded 0-2 to English Harbour for ineligible player Liberta]»: nota de várias linhas (continua na linha de baixo)
- **antig99 · 32:** «Harbour for ineligible player Liberta]» → «»: continuação da nota do jogo de cima
- **antig99 · 35:** «[awraded 2-0» → «[awarded 2-0»: erro de digitação ("awraded")
- **antig00 · 143:** «[players of Liberta were mostly in dressing» → «[players of Liberta were mostly in dressing room at time of kick-off, claiming to have been informed of other kick-off time]»: nota de várias linhas (continua nas duas linhas de baixo)
- **antig00 · 144:** «room at time of kick-off, claiming to have» → «»: continuação da nota do jogo de cima
- **antig00 · 145:** «been informed of other kick-off time]» → «»: continuação da nota do jogo de cima
- **antig05 · 239:** «[awarded 0-3; English Harbour did not» → «[awarded 0-3; English Harbour did not show up in uniforms]»: nota de várias linhas (continua na linha de baixo)
- **antig05 · 240:** «show up in uniforms]» → «»: continuação da nota do jogo de cima
- **antig07 · 202:** «[awarded 3-0; abandoned at 2-1 in» → «[awarded 3-0; abandoned at 2-1 in 79'; referee felt threatened by Parham coach]»: nota de várias linhas (continua nas duas linhas de baixo)
- **antig07 · 203:** «79'; referee felt threatened by» → «»: continuação da nota do jogo de cima
- **antig07 · 204:** «Parham coach]» → «»: continuação da nota do jogo de cima
- **antig09 · 199:** «[awarded 3-0; originally 1-3, Empire» → «[awarded 3-0; originally 1-3, Empire fielded ineligible player Cahijah Simon]»: nota de várias linhas (continua na linha de baixo)
- **antig09 · 200:** «fielded ineligible player Cahijah Simon]» → «»: continuação da nota do jogo de cima
- **antig09 · 219:** «[abandoned at 3-2 in 81' due to» → «[abandoned at 3-2 in 81' due to crowd trouble]»: nota de várias linhas (continua na linha dos autores)
- **antig09 · 220:** «crowd trouble]» → «»: continuação da nota do jogo de cima
- **antig2011 · 193:** «[abandoned at 3-4 in injury» → «[abandoned at 3-4 in injury time after All Saints walked off; result apparently stood]»: nota de várias linhas (continua nas linhas dos autores)
- **antig2011 · 194:** «time after All Saints walked» → «»: continuação da nota do jogo
- **antig2011 · 195:** «off; result apparently stood]» → «»: continuação da nota do jogo
- **antig2015 · 166:** «[awarded 0-3; originally 3-0, Grenades» → «[awarded 0-3; originally 3-0, Grenades fielded suspended player]»: nota de várias linhas (continua na linha da data de baixo)
- **antig2015 · 167:** «fielded suspended player]» → «»: continuação da nota do jogo de cima (a linha é a data "[Jan 25]")
- **antig2015 · 169:** «[awarded 3-0; originally 3-1, Urlings» → «[awarded 3-0; originally 3-1, Urlings fielded suspended player]»: nota de várias linhas (continua na linha de baixo)
- **antig2015 · 170:** «fielded suspended player]» → «»: continuação da nota do jogo de cima
- **antig2017 · 137:** «[awarded 3-0; originally 1-2,» → «[awarded 3-0; originally 1-2, Liberta fielded suspended player]»: nota de várias linhas (continua na linha de baixo)
- **antig2017 · 138:** «Liberta fielded suspended player]» → «»: continuação da nota do jogo de cima

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **1999/00 · antig00:143:** [wo_m] "Parham awd Liberta" sem placar: vitória do Parham (a tabela do grupo B conta a vitória, sem gols)
- **2014/15 · antig2015:120:** [obs_extra = o ogol e a tabela da Wikipédia en de 2014-15 dão 3-2; fica o 4-2 da RSSSF, com que a tabela da página fecha (falta uma 3ª fonte)] placar divergente entre as fontes (ATG1-020)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **1998/99 · antig99:40:** tabela de 20/11/1998, com 6 das 18 rodadas: não é a classificação (a página dá o campeão, o vice, os rebaixados e os promovidos)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 34)

- **1961:** a lista de campeões dá o Atomic ("[*0] Atomic's title in 1961 reportedly was their sixth successive one")
- **1962:** campeão "Arsenal" na lista ("Arsenal renamed Pan Am Jets between 1962 and 1965"): o Pan Am Jets, com o nome da época
- **1974/75:** só a tabela final da página (antig74), com os nomes dos patrocinadores (Instrade Empire, National Supastars, Seejay Hoppers...); 2 pontos por vitória
- **1974/75:** o Aston Villa da tabela fica no mesmo clube do Villa Lions / Aston Villa de hoje (D-138 b, opção A): a Wikipédia en dá o clube como fundado em 1968, como Villa Lions; nenhuma fonte cita o de 1974/75
- **1983:** vice: Empire ("[*4] Empire finished runners-up 1983, losing out to Lion Hill Spliff on goal difference", lista de campeões)
- **1983/84:** a lista de campeões diz que o Empire caiu pela primeira vez em 1984 ("[*5] ... they were first relegated in 1984 but immediately returned"): entra rebaixado no fim da classificação, sem posição nem números (a posição não é conhecida; ATG1-010)
- **1984/85:** 3º: Tryum (antig85, "Tryum FC finished third in their first ever top flight season")
- **1985/86:** Tryum 9º de 10, rebaixado (antig86, "Tryum FC finished ninth (from 10) and were relegated")
- **1994/95:** a página diz que o Tryum caiu (antig95, "Tryum FC were relegated in spite of winning their first three matches"): entra rebaixado no fim da classificação, sem posição nem números (a posição não é conhecida; ATG1-010)
- **1997/98:** a página começa na 11ª rodada: só parte dos jogos; a classificação é a tabela final da página, com as linhas que têm posição (1º a 4º, 9º e 10º; o English Harbour, 2º, e o Swamp e o Hoppers só com jogos e pontos); Parham, Liberta, Glanvilles e Old Road, entre a 5ª e a 8ª posições sem número, ficam na lista dos que jogaram fora da classificação (D-38); Swamp e Hoppers rebaixados ("Relegated")
- **1997/98:** o Parham x English Harbour da 12ª rodada foi adiado ("Ppd") e não entra; os 9 jogos depois da 12ª rodada ficam sem rodada (a página não diz qual é)
- **1998/99:** "Partial Results": só parte dos jogos e uma tabela de 20/11 (6 das 18 rodadas, fora da classificação); campeão Empire e vice Parham ("Runners-up" da página); rebaixados Attackers e Glanvilles ("Relegated: Attackers, Glanvilles"), em 9º e 10º (a página não dá a ordem entre os dois)
- **1998/99:** Parham 2-0 Liberta dado pelo tribunal ("awarded 2-0 to Parham, originally draw"; a página escreve "awraded")
- **2000/01:** a página tem 104 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)
- **2000/01:** Police e Lion Hill Spliff, 11º e 12º, sem a marca de rebaixado (D-140): a página diz "after the season, the relegation of Police and Lion Hill was annulled; they remain at the 1st level", mas a 1ª de 2001/02 (antig02) não tem os dois e diz "Promoted: Liberta and Lion Hill" (o Lion Hill voltou pela 2ª em 2002)
- **2001/02:** a página tem 90 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)
- **2001/02:** os jogos de dezembro depois da "Round 15?" e os de depois da "Round 18? [Jan 4-7]" ficam sem rodada (a página só dá a data)
- **1999/00:** 1ª fase em dois grupos de cinco, com jogos entre os grupos ("inter-group"); a página dá algumas rodadas sem os gols ("[*i] w/o goals rd i": vitórias "bt"/"lt" e empates "drw"): as vitórias entram sem placar e os 7 empates "drw" como empate sem placar conhecido
- **1999/00:** 2ª fase ("Second Stage") entre os quatro primeiros e três finais (a 1ª abandonada duas vezes, por falta de luz; o 3-0 dado ao English Harbour foi revogado), com o Empire campeão
- **1999/00:** Parham x Liberta (06/11): "Parham awd Liberta", sem placar: vitória do Parham por W.O. (a tabela do grupo B conta 5 vitórias do Parham)
- **1999/00:** rebaixados: a página diz "Bassa and Liberta relegated"; o Bassa voltou pela "Qualifying Playoff 2000" (antig01) e jogou a 1ª de 2000/01, por isso fica sem a marca de rebaixado (com a nota)
- **2002/03:** Freemansville x English Harbour e Bassa x Villa Lions "drw": empates sem placar conhecido (a tabela, que os conta, fecha com eles, menos os gols que a página não dá: "[*i] missing goals of i matches")
- **2002/03:** rebaixados os quatro abaixo da linha (7º a 10º): a antig02 diz "both in 2001/02 and 2002/03, 4 teams will be relegated"; a repescagem ("Promotion/Relegation Playoff") só manteve o Bassa (6º), e a 1ª de 2003/04 (antig04) não tem os quatro
- **2004/05:** o jogo de abertura (Empire 0-3 Hoppers) é o da 5ª rodada, que a página repete: entra uma vez
- **2004/05:** Villa Lions e SAP divergem da tabela em um gol (a página não diz qual placar está errado)
- **2005/06:** a tabela diverge dos jogos nos gols de Empire, Parham, Villa Lions e Hoppers ("missing goals Dec 30" e placares da página que não fecham com a tabela)
- **2011/12:** a página (antig2012) só tem a tabela final, que é a classificação; os 90 jogos vêm do ogol (D-139: edição 2011/12 da Premier Division, cache data/cache/ogol-atg-1/40804.json), só com o placar (as datas do ogol nas temporadas antigas erram um dia: ficam na observação de cada jogo, a coluna da data fica vazia)
- **2011/12:** a soma dos jogos do ogol dá a tabela da RSSSF em 7 dos 10 clubes; All Saints United, Willikies e Empire diferem em um gol (a página não tem os jogos para mostrar em quais placares)
- **2014/15:** SAP 4-2 Urlings (20/12/2014): o ogol e a tabela da Wikipédia en dão 3-2; fica o 4-2 da RSSSF, com que a tabela da página fecha (falta uma 3ª fonte; ATG1-020)
- **2019/20:** abandonado em 2020 (pandemia de covid-19) com 16 rodadas jogadas, sem campeão; a classificação é a "Table at abandonment" da página
- **2022/23:** fase regular (15 rodadas) e fase final ("Final Stage": quatro grupos, rodadas 16 a 18, que levam a campanha da fase regular); a classificação é a "Overall Final Table" (D-74 A)
- **2022/23:** Liberta 16º, rebaixado: a página diz "the bottom-2 are relegated" (só a linha do Five Islands, 15º, tem "Relegated")
- **2023/24:** fase regular (15 rodadas) e fase final ("Final Stage": três grupos, rodadas 16 a 20, que levam a campanha da fase regular); a classificação é a "Overall Final Table"
- **2024/25:** fase regular (13 rodadas) e fase final ("Final Stage": grupos 1 e 2, rodadas 14 a 20, que levam a campanha da fase regular); a classificação é a "Overall Final Table"

### Identidade dos clubes

Regras em `coleta/atg-1/clubes_atg.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Antígua e Barbuda: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesa/antigchamp.html, em data/coleta/atg-1/rsssf/), a contagem de títulos e as notas dela e as tabelas das páginas (a
cidade vem delas, entre colchetes ou parênteses; sem cidade na página, fica vazia):
- como a RSSSF conta: Parham FC = Parham = J and J Construction ("Parham FC (includes J and J Construction)"); Pan Am Jets =
  Arsenal ("Arsenal renamed Pan Am Jets between 1962 and 1965"); o Liberta FC dos títulos de 1984/85 e 1986/87 é outro clube,
  separado do Liberta (Black Hawks) de hoje, fundado em 1991 ("apparently not related"): Liberta até 1990, Liberta Black Hawks
  de 1991 em diante; Empire = Realto Sports Club (o nome até 1962);
- pelas páginas: Goldsmitty = Smitty ("Goldsmitty were renamed Smitty", antig2011) = Celtics (2012/13: "Promoted: Celtics
  (formerly Goldsmitty and Smitty)", antig2012; o ogol: "Goldsmitty Celtic"; D-137 A, ATG1-002); Jennings Grenades
  (2013/14) = Grenades (Grenades FC, St. John's), separado do Jennings United; Potters = Potters Tigers; Villa Lions = FC
  Villa Lions = "Villa" = Aston Villa (St. John's: "[*] Villa Lions were renamed Aston Villa", antig2017; a Wikipédia en,
  "Football Club Aston Villa or Villa Lions ... founded in 1968 ... as the Villa Lions"; o ogol: "Aston Villa Lions"; D-138
  a A, ATG1-003), com o Aston Villa de 1974/75 no mesmo clube (D-138 b A: a en dá o clube de 1968; nenhuma fonte cita o de
  1974/75, a dúvida vai na observação da edição); Lion Hill = Lion Hill Spliff; Sap = SAP (Bolans); English H = English Harbour;
- cidades das páginas e da en (ATG1-016): Swamp (Old Road), West Ham (Point: "West Ham (from Point)", antig05), Aston Villa
  (St. John's);
- 1974/75 (antig74, nomes com o patrocinador): Instrade Empire = Empire, National Supastars = Supa Stars, Seejay Hoppers =
  Hoppers, Club Caribbee Five Islands = Five Islands; os outros (Joe MiRe's United, Rolce Jets, Brother B's Pares Village, La
  Valbonne Antejets, Benjies Freeman's Village) com o nome da página, sem o patrocinador que não dá para separar;
- homônimo de clube do banco leva o país: Aston Villa, Police e West Ham (Antígua).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos da RSSSF (27) e com parte dos jogos (4):** até 1996/97 só o campeão (1974/75 só a tabela final; 1983, 1984/85, 1985/86 com o vice, o 3º ou o rebaixado das notas); 1997/98, 1998/99, 2000/01 e 2001/02 com parte dos jogos; 2011/12 com a tabela da RSSSF e os 90 jogos do ogol (D-139).
- **Edições sem jogos** (26): 1961, 1962, 1967, 1969/70, 1970/71, 1971, 1972, 1973, 1974/75, 1975/76, 1976/77, 1977/78, 1978/79, 1983, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1991/92, 1993/94, 1994/95, 1995/96, 1996/97.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1961 a 1996/97 só o campeão (1974/75 só a tabela final); 1997/98, 1998/99, 2000/01 e 2001/02 com parte dos jogos; 2011/12 só a tabela. Fonte que resolveria: a ABFA (Antigua and Barbuda Football Association) ou o Antigua Sun / Antigua Observer da época.
- 2004/05 e 2005/06: tabelas que divergem dos jogos nos gols (placares que a página não fecha), explicadas. Em 1999/00 e 2002/03 os "drw" entram como empate sem placar conhecido, e as tabelas fecham. 2019/20: abandonado, sem campeão.
- Empire (1983/84) e Tryum (1994/95) entram rebaixados no fim da classificação, sem posição nem números (ATG1-010).
- Identidades (como a RSSSF): Parham FC = J and J Construction; Pan Am Jets = Arsenal; Liberta FC dos anos 1980 separado do Liberta Black Hawks (1991); Goldsmitty = Smitty = Celtics, um clube só, "Smitty" (D-137, 23/12); Villa Lions = Aston Villa, "Aston Villa (Antígua)" (D-138). Os "drw" entram como empate sem placar ("emp", ATG1-006).
- Fora 1968 ("not awarded", sem dados) e 2026/27 (em andamento). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-atg-1/).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/atg-1.md`):

- ATG1-003 (media) E clubes (identidade) — 1974/75; 1983/84 a 2010/11; 2018/19 a 2025/26: antig2017 (First Division 2016/17, nota da tabela): "[*] Villa Lions were renamed Aston Villa"; Wikipédia en "F.C. Aston Villa (Antigua and Barbuda)": "Football Club Aston Villa or Villa Lions ... founded in 1968 ... as 
- ATG1-010 (media) A vices, 3º e rebaixados (edições só com o campeão) — 1983; 1983/84; 1984/85; 1985/86; 1994/95: antigchamp [*4]: "Empire finished runners-up 1983, losing out to Lion Hill Spliff on goal difference"; [*5]: Empire "were first relegated in 1984 but immediately returned after winning promotion in 1985" (fim de 1983/84)
- RC5-153 (baixa) C datas (intervalo) nos W.O. 'bt/lt' — 2000/01; 2002/03: antig01 l.136 'Round 10 [Nov 17-20]', l.244 'Round 22 [Feb 17,18]' (e as rodadas 9, 13 e 17 com intervalo); antig03 '[Dec 7,8]' e '[Dec 14,15]': pela regra de 23/12 (decisão do Guilherme, ATG1-013) a data sai e entra 'da

## 10. Arquivos e comandos

Código em `coleta/atg-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Antígua e Barbuda para data/coleta/atg-1/rsssf/: a lista de campeões |
| `clubes_atg.py` | Identidade dos clubes da 1ª divisão de Antígua e Barbuda: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Antígua e Barbuda (atg-1), uma por título, como na lista de campeões da RSSSF |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Antígua e Barbuda, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Antígua e Barbuda e grava o pacote em data/coleta/atg-1/pacote/ e o relatório em docs/coleta/atg-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Antígua e Barbuda nas páginas da RSSSF (data/coleta/atg-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Antígua e Barbuda não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/atg-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-atg-1/`.
- Pacote: `data/coleta/atg-1/pacote/`; relatório: `docs/coleta/atg-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/atg-1/baixar_rsssf.py
python coleta/atg-1/importar.py
python coleta/atg-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py atg-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

