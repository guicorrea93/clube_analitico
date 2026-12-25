# Campeonato São-Cristovense (`skn-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/skn-1/pacote/`, do código `coleta/skn-1/` e do relatório `docs/coleta/skn-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 50, de 1951/52 a 2025/26; 22 sem jogos.
- **Jogos:** 2329 (2308 com placar); **gols:** 7305; **gols com autor:** 970 (13%); **cartões:** 0.
- **Clubes:** 34; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 50 edições; **tabelas publicadas guardadas para conferência:** 336 linhas.
- **No banco:** sim; **último commit do pacote:** cfdf9236b.
- **Observação da competição:** 1ª divisão de São Cristóvão e Névis (a liga de São Cristóvão, da SKNFA) de 1951/52 a 2025/26, uma edição por título, como a lista de campeões da RSSSF (50 títulos): até 1998 quase só o campeão (os anos sem campeão conhecido sem edição); de 1999 em diante a temporada com a fase final e a final em dois ou três jogos. A liga regional de Névis fica de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de São Cristóvão e Névis (skn-1), uma por título, como na lista de campeões da RSSSF
(tabless/stkittschamp.html, "Saint Kitts"). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: os 50 títulos da lista):

- 1951/52 a 1998: um campeão por ano (os anos "unknown" sem edição); só o campeão, com o vice quando a lista dá; 1976 com a
  tabela da página (stkitts76); 1978 com a tabela e os jogos (stkitts78, SKN1-017); 1996 e 1997 com o jogo que a página traz.
- 1999 a 2025/26: a página de cada temporada (Premier Division, Premier League, Super League), com a fase final ("Super Four",
  "Final Four", "Super Six") e a final em dois ou três jogos; 2008/09 só a Super League 2009 (a Premier League da temporada
  foi anulada); 2018/19 abandonada e 2020/21 não disputada não têm edição.
- A liga regional de Névis fica de fora; a 2026/27 (stkitts2027.html) fica para depois da final.
```

**Edições:** 50, uma por título, como a lista de campeões da RSSSF (`stkittschamp.html`, "Saint Kitts"). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: os 50 títulos): 1951/52 a 1998 um campeão por ano (os "unknown" sem edição), quase só o campeão; de 1999 a 2025/26 a página de cada temporada (fase de liga, fase final e a final em dois ou três jogos). 2008/09 só a Super League 2009 (a Premier League da temporada foi anulada); 2018/19 (abandonada) e 2020/21 (não disputada) sem edição. A liga regional de Névis fica de fora; a 2026/27 (`stkitts2027.html`) fica para depois da final.

**Clubes:** nomes e identidades no começo de `coleta/skn-1/clubes_skn.py` (Superstars = Village Superstars; Cayon FC = Cayon Rockets; Strikers / Trinity Strikers = St. Thomas Trinity Strikers; SPD United = Saddlers United, D-210 A: "SPD United were renamed Saddlers United", stkitts2018; Electrofab Soho = Soho, 1978). Homônimos de clubes do banco levam o país: Rovers FC, Manchester United, Blackpool, Santos, Benfica e Chelsea (São Cristóvão e Névis).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 17.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (33): 1951/52, 1963, 1964, 1965, 1974, 1975, 1976, 1977, 1978, 1980, 1981, 1984, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000/01, 2001/02, 2002/03, 2004/05, 2005/06, 2007/08, 2011/12.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 11): 1978, 1996, 1997, 1999, 2000/01, 2001/02, 2002/03, 2004/05, 2005/06, 2007/08, 2011/12.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2006/07 (81 de 80), 2008/09 (85 de 84).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1950s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 3 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 5 | 33 | 97% | 0% | 0% | 0% | 0% | 0% | 62% | 0.0 |
| 1980s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 6 | 33% | 0% | 17% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 609 | 97% | 0% | 47% | 0% | 0% | 0% | 34% | 0.0 |
| 2010s | 9 | 1088 | 100% | 0% | 88% | 0% | 0% | 0% | 9% | 0.0 |
| 2020s | 5 | 593 | 100% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1951/52 a 1975: 0 clubes
- 1976: 9 clubes
- 1977: 0 clubes
- 1978: 9 clubes
- 1980 a 1995: 0 clubes
- 1996 a 1997: 2 clubes
- 1998: 0 clubes
- 1999: 3 clubes
- 2000/01 a 2005/06: 7 clubes
- 2006/07 a 2007/08: 9 clubes
- 2008/09: 13 clubes
- 2009/10: 10 clubes
- 2010/11 a 2011/12: 9 clubes
- 2012/13 a 2017/18: 10 clubes
- 2019/20 a 2023: 12 clubes
- 2024 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1951/52 a 2000/01: 2
- 2001/02 a 2025/26: 3

**Nome oficial:**

- 1951/52 a 1998: Campeonato São-Cristovense <ano>
- 1999 a 2006/07: Premier Division <ano>
- 2007/08: SKNFA Premier League <ano>
- 2008/09 a 2025/26: SKNFA Super League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1951/52: só o campeão
- 1963: só o campeão e o vice
- 1964 a 1975: só o campeão
- 1976: sem jogos (só a tabela final)
- 1977: só o campeão
- 1978: jogos incompletos; pontos corridos
- 1980 a 1989: só o campeão
- 1990 a 1991: só o campeão e o vice
- 1992 a 1993: só o campeão
- 1994: só o campeão e o vice
- 1995: só o campeão
- 1996 a 1997: jogos incompletos; pontos corridos
- 1998: só o campeão
- 1999 a 2002/03: jogos incompletos; pontos corridos + mata-mata
- 2003/04: pontos corridos + mata-mata
- 2004/05 a 2005/06: jogos incompletos; pontos corridos + mata-mata
- 2006/07: pontos corridos + mata-mata
- 2007/08: jogos incompletos; pontos corridos + mata-mata
- 2008/09 a 2010/11: pontos corridos + mata-mata
- 2011/12: jogos incompletos; pontos corridos + mata-mata
- 2012/13 a 2025/26: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1999: Primeira fase (liga); Final (mata_mata, ida_volta)
- 2000/01: Primeira fase (liga); Final (mata_mata, ida_volta)
- 2001/02: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2002/03: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2003/04: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2004/05: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2005/06: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2006/07: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2007/08: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2008/09: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2009/10: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2010/11: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2011/12: Fase final (liga); Final (mata_mata, ida_volta)
- 2012/13: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2013/14: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2014/15: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2015/16: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2016/17: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2017/18: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2019/20: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2021/22: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2023: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2024: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2025: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2025/26: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 25 edições
- RSSSF: 25 edições

**Observações das edições:**

- 1951/52: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1963: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1964: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1965: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1974: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1975: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1976: só a tabela da página ("final standings or almost"), sem os jogos
- 1977: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1978: jogos incompletos: a página da RSSSF não tem 3 resultados e 9 placares ("table missing three results and nine scores"); a classificação é a tabela da página
- 1980: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1981: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1984: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1986: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1987: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1988: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1989: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1990: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1991: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1992: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1993: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1994: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1995: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1996: jogos incompletos: a página da RSSSF tem só um jogo da temporada
- 1997: jogos incompletos: a página da RSSSF tem só um jogo da temporada
- 1998: só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada
- 1999: jogos incompletos: a página da RSSSF não tem todos os jogos da fase de liga; a classificação é a tabela publicada
- 2000/01: jogos incompletos: a página da RSSSF não tem todos os jogos da fase de liga; a classificação é a tabela publicada
- 2001/02: jogos incompletos: a página da RSSSF não tem alguns jogos da fase de liga e não tem a tabela final (a classificação fica com o campeão, o vice e o rebaixado); a página dá o Blackburns como rebaixado, mas ele jogou 2002/03 na 1ª divisão
- 2002/03: jogos incompletos: a página da RSSSF não tem alguns jogos da fase de liga (a tabela publicada tem mais); a classificação é a tabela publicada
- 2004/05: jogos incompletos: a página da RSSSF não tem todos os jogos da fase de liga; a classificação é a tabela publicada
- 2005/06: jogos incompletos: a página da RSSSF não tem alguns jogos da fase de liga (a tabela publicada tem mais); a classificação é a tabela publicada
- 2007/08: jogos incompletos: a página da RSSSF não tem alguns jogos da fase de liga (a tabela publicada tem mais); a classificação é a tabela publicada
- 2011/12: jogos incompletos: a página da RSSSF não tem todos os jogos da fase de liga; a classificação é a tabela publicada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Newtown United: 16
- Village Superstars: 9
- St. Paul's United: 8
- Garden Hotspurs: 4
- Santos (São Cristóvão e Névis): 3
- Cayon Rockets: 3
- Manchester United (São Cristóvão e Névis): 2
- Rivals: 2
- Rovers FC (São Cristóvão e Névis): 1
- Conaree: 1
- United Old Road Jets: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1951/52 | Rovers FC (São Cristóvão e Névis) | — |
| 1963 | Manchester United (São Cristóvão e Névis) | Blackpool (São Cristóvão e Névis) |
| 1964 | Santos (São Cristóvão e Névis) | — |
| 1965 | Manchester United (São Cristóvão e Névis) | — |
| 1974 | Santos (São Cristóvão e Névis) | — |
| 1975 | Rivals | — |
| 1976 | Santos (São Cristóvão e Névis) | Village Superstars |
| 1977 | Rivals | — |
| 1978 | Village Superstars | Newtown United |
| 1980 | Village Superstars | — |
| 1981 | Newtown United | — |
| 1984 | Newtown United | — |
| 1986 | Garden Hotspurs | — |
| 1987 | Newtown United | — |
| 1988 | Newtown United | — |
| 1989 | Newtown United | — |
| 1990 | Garden Hotspurs | Newtown United |
| 1991 | Village Superstars | Newtown United |
| 1992 | Newtown United | — |
| 1993 | Newtown United | — |
| 1994 | Garden Hotspurs | Newtown United |
| 1995 | Newtown United | — |
| 1996 | Newtown United | — |
| 1997 | Newtown United | — |
| 1998 | Newtown United | — |
| 1999 | St. Paul's United | Garden Hotspurs |
| 2000/01 | Garden Hotspurs | Village Superstars |
| 2001/02 | Cayon Rockets | Garden Hotspurs |
| 2002/03 | Village Superstars | Newtown United |
| 2003/04 | Newtown United | Village Superstars |
| 2004/05 | Village Superstars | St. Peter's |
| 2005/06 | Village Superstars | St. Paul's United |
| 2006/07 | Newtown United | Village Superstars |
| 2007/08 | Newtown United | Village Superstars |
| 2008/09 | St. Paul's United | Washington Archibald High School |
| 2009/10 | Newtown United | St. Peter's |
| 2010/11 | Village Superstars | St. Paul's United |
| 2011/12 | Newtown United | Conaree |
| 2012/13 | Conaree | St. Paul's United |
| 2013/14 | St. Paul's United | Village Superstars |
| 2014/15 | St. Paul's United | Conaree |
| 2015/16 | Cayon Rockets | Conaree |
| 2016/17 | Cayon Rockets | Garden Hotspurs |
| 2017/18 | Village Superstars | Conaree |
| 2019/20 | St. Paul's United | Village Superstars |
| 2021/22 | St. Paul's United | Conaree |
| 2023 | Village Superstars | St. Paul's United |
| 2024 | St. Paul's United | St. Peter's |
| 2025 | St. Paul's United | Village Superstars |
| 2025/26 | United Old Road Jets | St. Peter's |

**Rebaixados marcados na classificação:** 41 em 23 edições (só onde a tabela publicada marca a queda); quem mais caiu: Cayon Rockets (4), St. Thomas Trinity Strikers (4), Mantab (3), Sandy Point (3), Security Forces United (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2004/05: St. Paul's United -2
- 2025/26: Village Superstars -2
- 2025/26: St. Paul's United -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/skn-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 33)

- **stkitts07 · 187:** «3  2  0  2  5- 1» → «3  2  0  1  5- 1»: derrotas da tabela: 2 no lugar de 1 (3 jogos)
- **stkitts2011 · 228:** «[abandoned at 4-2 in 42'» → «[abandoned at 4-2 in 42' as St Peters keeper was sent off but refused to go; result stood]»: nota quebrada em quatro linhas
- **stkitts2011 · 229:** «as St Peters keeper was» → «»: pedaço da nota ao lado dos autores
- **stkitts2011 · 230:** «sent off but refused to» → «»: pedaço da nota ao lado dos autores
- **stkitts2011 · 231:** «go; result stood]» → «»: pedaço da nota
- **stkitts09 · 231:** «[abandoned at 2-1 in 74'» → «[abandoned at 2-1 in 74' after attack on referee by Conaree player; result apparently stood]»: nota quebrada em quatro linhas
- **stkitts09 · 232:** «after attack on referee» → «»: pedaço da nota ao lado dos autores
- **stkitts09 · 233:** «by Conaree player;» → «»: pedaço da nota ao lado dos autores
- **stkitts09 · 234:** «result apparently stood]» → «»: pedaço da nota ao lado da data
- **stkitts2020 · 341:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 344:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 348:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 351:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 355:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 357:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 362:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 365:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 369:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 371:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 387:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 390:** «]» → «, 2020]»: Super Six e final em 2020 (a data sem o ano ia para 2019)
- **stkitts2020 · 393:** «[Dec 19, if necessary]» → «[Dec 19, 2020, if necessary]»: final em 2020
- **stkitts02 · 55:** «Playoff First Round» → «Playoff First Round [date unknown]»: rodada do Final Four sem data
- **stkitts06 · 156:** «[Mar 12]» → «[date unknown]»: a 15ª rodada repete a data e os jogos da 14ª
- **stkitts02 · 60:** «Cayon  Rockets» → «Cayon Rockets»: dois espaços no nome do visitante
- **stkitts96 · 14:** «[Cayon had beaten Newtown in the first half of the season;» → «[Cayon had beaten Newtown in the first half of the season; red card for Mickey Dunrod who thereby was suspended for first match 1997 season]»: nota quebrada em três linhas
- **stkitts96 · 15:** «red card for Mickey Dunrod who thereby was suspended for» → «»: pedaço da nota
- **stkitts96 · 16:** «first match 1997 season]» → «»: pedaço da nota
- **stkitts97 · 15:** «[match temporarily awarded to Cayon due to suspension of» → «[match temporarily awarded to Cayon due to suspension of Mickey Dunrod, fielded by Cayon; later points awarded to Cayon anyway]»: nota quebrada em três linhas
- **stkitts97 · 16:** «Mickey Dunrod, fielded by Cayon; later points awarded to» → «»: pedaço da nota
- **stkitts97 · 17:** «Cayon anyway]» → «»: pedaço da nota
- **stkitts78 · 42:** «Livingstone Ward,» → «Livingstone Ward, Christopher Dasent, Phillip, ?, ?]»: autores em duas linhas
- **stkitts78 · 43:** «Christopher Dasent, Phillip, ?, ?]» → «»: pedaço dos autores

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **2001/02 · stkitts02:21:** [descartado] jogo de pré-temporada ("Pre-Season Match ? [Sep 23]"), fora da liga
- **2008/09 · stkitts09:266:** [decidido fora de campo] não disputado; os pontos (3-0) aparentemente dados ao Challengers United ("not played; apparently awarded")

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2001/02 · stkitts02:33:** tabela depois da 3ª rodada, só com o 1º colocado (não é a final)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 27)

- **1963:** campeão e vice pela lista da RSSSF; a página (stkitts63) dá também o 3º, Rivals: entra em 3º, sem números (SKN1-017)
- **1978:** a página stkitts78 ("St Kitts league championship 1978 (Carib football league) - First Division") tem a tabela de 9 clubes e os jogos de 10/08 a 25/10/1978: 27 com placar, 6 só com o vencedor ("bt") e 3 sem resultado (ficam de fora); a própria página avisa "table missing three results and nine scores": a classificação é a tabela (2 pontos por vitória), com Electrofab Soho e Sun Island Chelsea rebaixados (SKN1-017)
- **1978:** datas no começo da linha ("10- 8-78"); o Newtown United 4-3 Santos vem sem data ("  -  -78")
- **1978:** clubes: Del Monte Rovers = Rovers FC; Sun Island Chelsea = Chelsea; Electrofab Soho = Soho (clube novo, de Sandy Point: "Electrofab Soho (Sandy Point league champions)", stkitts78)
- **1999:** Premier Division interrompida por um furacão; a página só tem alguns resultados da fase de liga ("only known results") e a final em três jogos (St. Paul's United x Garden Hotspurs)
- **1999:** St. Peter's rebaixado pela página de 2000/01 ("Relegated to First Division: St. Peter's FC"): entra no fim da classificação, sem posição (SKN1-003)
- **1976:** a classificação é a tabela da página ("final standings or almost"; uma tabela com um gol a menos que os sofridos), sem os jogos; 2 pontos por vitória
- **1996:** a página só tem um jogo da fase final (Newtown 1-1 Cayon); campeão Newtown pela página e pela lista
- **1997:** a página só tem a 1ª rodada (Cayon 5-0 Newtown, "temporarily awarded to Cayon"); campeão Newtown
- **2000/01:** 2 pontos por vitória; "Championship Playoff" é o turno entre os quatro primeiros, e a final é em três jogos; a Division 1 da página fica de fora
- **2001/02:** os "Playoffs" são o turno do Final Four (a 3ª rodada sem placar na página); final em dois jogos
- **2001/02:** o jogo de pré-temporada ("Pre-Season Match ? [Sep 23]", Cayon Rockets 1-1 Garden Hotspurs) fica de fora (SKN1-006); os jogos de fevereiro ficam sem rodada e a "Round 1" do Final Four com a rodada 1 (SKN1-009)
- **2001/02:** a tabela " 1.Garden Hotspurs 3 3 0 0 10- 2 9" é a da 3ª rodada (só o 1º): campeão e vice pela lista, sem números; a Premier Division tinha 7 clubes (o Blackburns não tem jogo na página); rebaixados pela página ("Relegated: Blackburns FC and St. Peter's FC"): o St. Peter's entra no fim, sem posição; o Blackburns jogou 2002/03 na 1ª divisão e fica sem a marca (SKN1-003, SKN1-005)
- **2001/02:** Cayon Rockets bt Village Superstars e Garden Hotspurs bt Newtown United: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- **2004/05:** 1º jogo da final St Peter's bt Village Superstars: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- **2004/05:** o jogo extra da final ("Final Playoff") vem com "[0-3?]" na página: fica o placar de campo (1-2)
- **2004/05:** St. Paul's United com 13 pontos na tabela (3 V, 6 E: seriam 15) e sem nota na página: o ajuste de -2 fica
- **2005/06:** "Championship Playoff" é o turno entre os quatro primeiros; o 3º jogo da final não foi jogado (Village Superstars já tinha vencido os dois)
- **2005/06:** a 15ª rodada repete os dois jogos da 14ª com a mesma data (St Paul's x St Peter's "inferred; reported 0-1" e Newtown x Garden Hotspurs): ficam os dois, e a data da 15ª fica desconhecida; a classificação é a tabela
- **2006/07:** a tabela da fase final dá ao Newtown United 3 jogos e "2 0 2" (os jogos: 2 vitórias e 1 derrota): consertada
- **2006/07:** 28/03/2007: a página põe o Cayon em dois jogos (St Peters 2-1 Cayon e WAHS x Cayon, abandonado): ficam os dois
- **2019/20:** a temporada parou em março de 2020 (pandemia); o Super Six e a final foram jogados em novembro e dezembro de 2020 (a página dá as datas sem o ano)
- **2008/09:** só a SKNFA Digicel Super League 2009: a Premier League da temporada (sem os clubes rebeldes) foi anulada depois da eleição da federação, e a "Continuation of Premier League" ficou de fora
- **2010/11:** St Pauls 4-2 St Peters, abandonado aos 42' (o goleiro do St Peters, expulso, não quis sair): "result stood", o placar vale
- **2011/12:** a página só tem a tabela da fase de liga, o Final Four e a final: a classificação é a tabela publicada
- **2023:** o playoff de acesso e descenso vem no meio da página (antes do Super Six e da final) e fica de fora
- **2025/26:** pontos tirados na tabela: Village Superstars 2 e St. Paul's United 6 (nota da página)

### Identidade dos clubes

Regras em `coleta/skn-1/clubes_skn.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de São Cristóvão e Névis: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tabless/stkittschamp.html, em data/coleta/skn-1/rsssf/) e as tabelas das páginas de temporada (o nome completo de cada ano):
- o mesmo clube com outro nome: Superstars (Champsville) = Village Superstars ("Village Superstars were originally called
  Superstars", nota da lista; "Village Cokes" na fase final de 2001/02, o patrocinador); New Town = Newtown = Newtown United;
  Hotspurs = Garden Hotspurs; Rockets (Cayon) = Cayon Rockets = Cayon FC (as tabelas de 2006/07 a 2017/18 dizem "Cayon FC" e
  nunca têm os dois no mesmo ano; a lista dá os títulos de 2015/16 e 2016/17 ao Cayon Rockets); St Pauls = St. Paul's
  United = St. Pauls United Strikers FC; St Peters = Elco St Peters = St. Peters Strikers FC (2007/08, o único St. Peter's do
  ano); Trinity Strikers = Strikers FC (National Bank Strikers, 2002/03 e 2003/04, sem o outro no mesmo ano) = St. Thomas
  Trinity Strikers = St. Thomas/Trinity Strikers = St. Thomas Trinity United FC (2017/18); Challengers United = KFC
  Trinity/Challengers United (o St. Thomas/Trinity Strikers joga nos mesmos anos); Conaree United = Conaree FC; Mantab United =
  Mantab FC (Tabernacle); WAHS = Washington Archibald High School; CCC Bath United = Bath United (Névis); Patriots FC (Lodge) =
  Lodge Patriots; Parsons FC = Parsons United; Old Road United FC = Old Road FC; CFBC = Clarence Fitzroy Bryant College;
- SPD United (2012/13 a 2016/17) = Saddlers United (2017/18 em diante): um clube só, "Saddlers United", com "SPD United"
  como nome de época (D-210 A, 24/12/2026: "[*] SPD United were renamed Saddlers United", stkitts2018; mesmo cadastro na
  SKNFA, team id 144); a origem é a fusão de 2010 ("SPD = Saddler Parsons and Dieppe Bay", stkitts2011);
- separados (sem fonte de continuidade): Old Road United (2000/01, 2004/05) e United Old Road Jets (2016/17); Saddlers FC
  (2000/01) e Saddlers United (não há prova que ligue os dois por cima da fusão de 2010); Parsons United e Saddlers United;
- 1978 (stkitts78): Del Monte Rovers = Rovers FC; Sun Island Chelsea = Chelsea; Electrofab Soho = Soho (clube novo, de
  Sandy Point);
- homônimo de clube do banco leva o país: Rovers FC, Manchester United, Blackpool, Santos, Benfica e Chelsea (São Cristóvão e
  Névis).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (22) e com parte dos jogos (11):** de 1951/52 a 1998 só o campeão (1976 com a tabela da página; 1978 com a tabela e os jogos da página, faltando 3 resultados e 9 placares; 1996 e 1997 com um jogo).
- **Edições sem jogos** (22): 1951/52, 1963, 1964, 1965, 1974, 1975, 1976, 1977, 1980, 1981, 1984, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1998.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 21 edições só com o campeão (4 delas com o vice: 1963, 1990, 1991 e 1994), de 1951/52 a 1998, menos 1976 (só a tabela), 1978, 1996 e 1997 (os anos "unknown" sem edição), e 11 com parte dos jogos (1978, 1996, 1997, 1999, 2000/01, 2001/02, 2002/03, 2004/05, 2005/06, 2007/08, 2011/12: a classificação é a tabela publicada). A 1978 entrou em 24/12 (SKN1-017): a tabela de 9 clubes e 33 jogos, vice Newtown United. Fonte que resolveria: SKNFA, The Democrat / SKN Observer da época.
- 2 pontos por vitória até 2000/01.
- Identidades pelas tabelas: Superstars = Village Superstars; Cayon FC = Cayon Rockets; Strikers / Trinity Strikers = St. Thomas Trinity Strikers; SPD United = Saddlers United, um clube só (D-210 A, "SPD United were renamed Saddlers United"); em 1978, Del Monte Rovers = Rovers FC, Sun Island Chelsea = Chelsea e o clube novo Soho (Electrofab Soho, de Sandy Point). Separados sem fonte: Old Road United e United Old Road Jets; o Saddlers FC de 2000/01 e o Saddlers United.
- Aberto: SKN1-013 (banco e painel: bandeira e escudos da SKN). Na próxima carga, o SPD United sai do banco (o teste de carga avisa "1 clubes ... apagados").
- A ESPN e o ogol não cobrem a liga (sem escudos pelo ogol).
- A 2026/27 (stkitts2027.html) entra depois da final.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/skn-1.md`):

- RC5-186 (media) B classificação (linha sem posição) — 2001/02: A linha só existe porque o comum põe no fim o rebaixado da frase "Relegated: Blackburns FC and St. Peter's FC" (stkitts02 l.78), pela linha_sem_posicao; o NAO_REBAIXADOS tirou a marca, mas deixou a linha. Sem a marca, na
- RC5-187 (baixa) A nome oficial — 2019/20 a 2025/26: As páginas da RSSSF de 2019/20 a 2026/27 têm o título "SKNFA Digicel Super League <ano>" (stkitts2020, 2021, 2023, 2024, 2025, 2026 e 2027, l.14). A SKNFA (sknfa.com) chama a liga 19 de "Premier League" desde 2015, então

## 10. Arquivos e comandos

Código em `coleta/skn-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de São Cristóvão e Névis para data/coleta/skn-1/rsssf/: a lista de campeões |
| `clubes_skn.py` | Identidade dos clubes da 1ª divisão de São Cristóvão e Névis: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de São Cristóvão e Névis (skn-1), uma por título, como na lista de campeões da RSSSF |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de São Cristóvão e Névis, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de São Cristóvão e Névis e grava o pacote em data/coleta/skn-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de São Cristóvão e Névis nas páginas da RSSSF (data/coleta/skn-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em São Cristóvão e Névis não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/skn-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`.
- Pacote: `data/coleta/skn-1/pacote/`; relatório: `docs/coleta/skn-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/skn-1/baixar_rsssf.py
python coleta/skn-1/importar.py
python coleta/skn-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py skn-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

