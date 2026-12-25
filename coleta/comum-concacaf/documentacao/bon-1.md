# Campeonato Bonairiano (`bon-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/bon-1/pacote/`, do código `coleta/bon-1/` e do relatório `docs/coleta/bon-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 52, de 1960/61 a 2024/25; 28 sem jogos.
- **Jogos:** 1259 (1242 com placar); **gols:** 4696; **gols com autor:** 379 (8%); **cartões:** 0.
- **Clubes:** 15; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 52 edições; **tabelas publicadas guardadas para conferência:** 318 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d253.
- **Observação da competição:** Liga da B.V.B. (Bonairiaanse Voetbal Bond; F.F.B., Federashon di Futbòl Bonairiano, desde 1988) de 1960/61 a 2024/25, uma edição por título oficial da lista de campeões da RSSSF (51 títulos, com o vice desde 1967/68), e 2019/20, abandonado sem campeão (covid-19). Até 2012 muitos anos só com o campeão (e o vice), só com a tabela ou com parte dos jogos; de 1967 a 2010 a liga está nas páginas das Antilhas Holandesas; de 2003/04 em diante (menos 2004/05 e 2012) os jogos da RSSSF, rodada a rodada. Ficam de fora os três torneios de transição (2000/01, 2002/03 e 2005/06), a liga dissidente da FDF de 2008 e a 2025/26, suspensa sem campeão.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Bonaire (bon-1), uma por título, como na lista de campeões da RSSSF (tablesb/bonairechamp.html).
Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): os 51 títulos oficiais da liga da B.V.B. (Bonairiaanse Voetbal Bond,
fundada em 31/05/1960; F.F.B., Federashon di Futbòl Bonairiano, desde 1988), de 1960/61 a 2024/25, e o campeonato de
2019/20, abandonado sem campeão (pandemia de covid-19): 52 edições.

- 1960/61 a 1966: só o campeão (a RSSSF não tem os jogos);
- 1967 a 2010: a liga de Bonaire numa seção das páginas das Antilhas Holandesas (tablesn/nedantAA.html, "Bonaire
  <temporada>"; aruba67 e aruba68 também são páginas das Antilhas); lê-se só essa seção (Curaçao, Aruba e a Kopa Antiano
  ficam de fora);
- 2013 a 2024/25: uma página por temporada (tablesb/bonaireAAAA.html), a seção "Kampionato";
- ficam de fora os três torneios de transição que a lista não conta como título (2000/01, 2002/03 e 2005/06), os anos sem
  liga (1964/65, 1966/67, 1973/74, 1982 e 2011), a 2025/26 (suspensa em junho de 2026, sem campeão), a liga dissidente da
  FDF de 2008 (a Pre-Temporada e a Kompetensia di Liga Semi-Prof), as copas (Kopa MCB, Kopa FFB/FFB Cup, Super Cup, Day
  Cup, Torneo 60 Aña), a Kopa Antiano e as divisões de baixo (A-Klasse e B-Klasse dos anos 60).
```

**Edições:** 52, uma por título oficial da B.V.B./F.F.B., como a lista de campeões da RSSSF (`bonairechamp.html`, 51 títulos de 1960/61 a 2024/25, com o vice desde 1967/68), e 2019/20, abandonado sem campeão (covid-19). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A). De 1967 a 2010 a liga está numa seção "Bonaire <temporada>" das páginas das Antilhas Holandesas (`nedantAA.html`, `aruba67.html` e `aruba68.html`; lê-se só essa seção: Curaçao, Aruba e a Kopa Antiano ficam de fora); de 2013 em diante, a seção "Kampionato" das páginas `bonaireAAAA.html` (o rótulo do arquivo não é o da temporada: bonaire2015 = 2015/16, bonaire2017 = 2016/17, ..., bonaire2023 = 2023/24, bonaire2024 = 2024/25). Ficam de fora os três torneios de transição que a lista não conta como título (2000/01, 2002/03 e 2005/06), os anos sem liga (1964/65, 1966/67, 1973/74, 1982 e 2011), a 2025/26 (suspensa em junho de 2026, sem campeão), a liga dissidente da FDF de 2008 (Pre-Temporada e Kompetensia di Liga Semi-Prof), as copas (Kopa MCB, Kopa FFB/FFB Cup, Super Cup, Day Cup, Torneo 60 Aña), a Kopa Antiano e as divisões de baixo.

**Clubes:** nomes e identidades no começo de `coleta/bon-1/clubes_bon.py` (Real Rincon = Real (Rincon) = SV Real; Atlétiko Tera Corá = ATC = SV Atlético (Tera Kòrá); o Atlétiko Flamingo, clube novo em 2008, separado do Flamingo dos anos 60 a 80; Juventus, Vitesse, Uruguay, Young Boys, Independiente, Deportivo e Flamingo com o país no nome).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 16.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (36): 1960/61, 1961/62, 1962/63, 1963/64, 1965/66, 1967/68, 1969/70, 1970/71, 1971/72, 1973, 1974/75, 1976, 1977, 1978, 1979, 1980/81, 1983, 1984, 1984/85, 1986, 1987, 1988, 1989, 1990/91, 1992, 1993, 1994, 1995, 1996, 1997, 1998/99, 1999/00, 2001/02, 2004/05, 2012, 2019/20.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 7): 1976, 1977, 1983, 1988, 1997, 2001/02, 2004/05.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 1968/69 (19 de 18), 2018/19 (56 de 55), 2021 (53 de 52).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 8 | 19 | 74% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 8 | 14 | 71% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 8 | 3 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 6 | 321 | 92% | 0% | 90% | 0% | 0% | 0% | 35% | 0.0 |
| 2010s | 9 | 627 | 99% | 0% | 77% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 4 | 274 | 100% | 0% | 99% | 0% | 0% | 0% | 1% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1960/61 a 1967/68: 0 clubes
- 1968/69: 4 clubes
- 1969/70 a 1971/72: 0 clubes
- 1973 a 1974/75: 6 clubes
- 1976: 4 clubes
- 1977: 5 clubes
- 1978 a 1980/81: 0 clubes
- 1983: 7 clubes
- 1984 a 1987: 0 clubes
- 1988: 8 clubes
- 1989 a 1996: 0 clubes
- 1997: 2 clubes
- 1998/99: 0 clubes
- 1999/00 a 2006/07: 7 clubes
- 2007/08 a 2009: 9 clubes
- 2010: 8 clubes
- 2012: 0 clubes
- 2013 a 2017/18: 9 clubes
- 2018/19: 8 clubes
- 2019/20 a 2022: 10 clubes
- 2023/24 a 2024/25: 11 clubes

**Pontos por vitória:**

- 1960/61 a 1994: 2
- 1995 a 2024/25: 3

**Nome oficial:**

- 1960/61 a 2024/25: Campeonato Bonairiano <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1960/61 a 1965/66: só o campeão
- 1967/68: só o campeão e o vice
- 1968/69: pontos corridos
- 1969/70: só o campeão e o vice
- 1970/71: só o campeão
- 1971/72: só o campeão e o vice
- 1973 a 1974/75: sem jogos (só a tabela final)
- 1976: jogos incompletos; pontos corridos + desempate
- 1977: jogos incompletos; pontos corridos
- 1978 a 1980/81: só o campeão e o vice
- 1983: jogos incompletos; mata-mata
- 1984 a 1987: só o campeão e o vice
- 1988: jogos incompletos; mata-mata
- 1989 a 1996: só o campeão e o vice
- 1997: jogos incompletos; mata-mata
- 1998/99: só o campeão
- 1999/00: sem jogos (só a tabela final)
- 2001/02: jogos incompletos; pontos corridos + mata-mata
- 2003/04: pontos corridos + mata-mata
- 2004/05: jogos incompletos; pontos corridos + mata-mata
- 2006/07 a 2010: pontos corridos + mata-mata
- 2012: só o campeão e o vice
- 2013 a 2017/18: pontos corridos + mata-mata
- 2018/19 a 2019/20: pontos corridos
- 2021 a 2024/25: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1976: Primeira fase (liga); Desempate do título (mata_mata, ida_volta)
- 1977: Primeira fase (liga); Fase final (liga); Fase final (repetição) (liga); Fase final (2ª repetição) (liga)
- 2001/02: Fase final (liga); Final (mata_mata, jogo_unico)
- 2003/04: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2004/05: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2006/07: Primeira fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2007/08: Primeira fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2009: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2010: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2013: Primeira fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2014: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2015/16: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2016/17: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2017/18: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2021: Primeira fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2022: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2023/24: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)
- 2024/25: Primeira fase (liga); Segunda fase (liga); Fase final (liga); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 26 edições
- RSSSF: 26 edições

**Observações das edições:**

- 1960/61: só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1961/62: só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1962/63: só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1963/64: só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1965/66: só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1967/68: só a tabela: a página da RSSSF não tem os jogos
- 1969/70: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1970/71: só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1971/72: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1973: só a tabela: a página da RSSSF não tem os jogos
- 1974/75: só a tabela: a página da RSSSF não tem os jogos
- 1976: jogos incompletos: a página tem só o 1º jogo do campeonato e os dois jogos da decisão do título ("Championship Playoff")
- 1977: jogos incompletos: a página tem só duas tabelas da fase regular (sem os gols), os jogos da última rodada e os da decisão do título
- 1978: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1979: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1980/81: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1983: jogos incompletos: a página tem só uma tabela da fase regular do meio do campeonato (5 de outubro) e os dois jogos da final
- 1984: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1984/85: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1986: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1987: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1988: jogos incompletos: a página tem só as tabelas (fase regular e desempate do 2º lugar) e a final, sem placar
- 1989: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1990/91: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1992: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1993: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1994: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1995: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1996: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1997: jogos incompletos: a página tem só a final
- 1998/99: só o campeão (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 1999/00: só a tabela: a página da RSSSF não tem os jogos
- 2001/02: jogos incompletos: a página tem só uma tabela da fase regular do meio do campeonato (20 de agosto), o playoff e a final
- 2004/05: jogos incompletos: a página tem só parte dos jogos da fase regular e do playoff ("Known Results"), as tabelas e a final
- 2012: só o campeão e o vice (lista da RSSSF, bonairechamp.html): a RSSSF não tem os jogos desta temporada
- 2019/20: campeonato abandonado (pandemia de covid-19; lista da RSSSF: "abandoned"), sem título; a classificação é a tabela da página no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Real Rincon: 15
- Juventus (Bonaire): 14
- Estrellas: 10
- Vitesse (Bonaire): 7
- Vespo: 2
- Deportivo (Bonaire): 1
- Uruguay (Bonaire): 1
- Atlétiko Flamingo: 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1960/61 | Deportivo (Bonaire) | — |
| 1961/62 | Estrellas | — |
| 1962/63 | Estrellas | — |
| 1963/64 | Estrellas | — |
| 1965/66 | Estrellas | — |
| 1967/68 | Vitesse (Bonaire) | Estrellas |
| 1968/69 | Vitesse (Bonaire) | Real Rincon |
| 1969/70 | Vitesse (Bonaire) | Estrellas |
| 1970/71 | Vitesse (Bonaire) | — |
| 1971/72 | Real Rincon | Estrellas |
| 1973 | Real Rincon | Vitesse (Bonaire) |
| 1974/75 | Estrellas | Real Rincon |
| 1976 | Juventus (Bonaire) | Real Rincon |
| 1977 | Juventus (Bonaire) | Real Rincon |
| 1978 | Estrellas | Real Rincon |
| 1979 | Real Rincon | Juventus (Bonaire) |
| 1980/81 | Vitesse (Bonaire) | Real Rincon |
| 1983 | Uruguay (Bonaire) | Estrellas |
| 1984 | Juventus (Bonaire) | Real Rincon |
| 1984/85 | Juventus (Bonaire) | Vitesse (Bonaire) |
| 1986 | Real Rincon | Vitesse (Bonaire) |
| 1987 | Juventus (Bonaire) | Estrellas |
| 1988 | Estrellas | Juventus (Bonaire) |
| 1989 | Juventus (Bonaire) | Estrellas |
| 1990/91 | Vitesse (Bonaire) | Real Rincon |
| 1992 | Juventus (Bonaire) | Vespo |
| 1993 | Vitesse (Bonaire) | Vespo |
| 1994 | Juventus (Bonaire) | Vitesse (Bonaire) |
| 1995 | Vespo | Juventus (Bonaire) |
| 1996 | Real Rincon | Vespo |
| 1997 | Real Rincon | Estrellas |
| 1998/99 | Estrellas | — |
| 1999/00 | Estrellas | Uruguay (Bonaire) |
| 2001/02 | Estrellas | Real Rincon |
| 2003/04 | Real Rincon | Estrellas |
| 2004/05 | Juventus (Bonaire) | Estrellas |
| 2006/07 | Vespo | Real Rincon |
| 2007/08 | Juventus (Bonaire) | Real Rincon |
| 2009 | Juventus (Bonaire) | Real Rincon |
| 2010 | Juventus (Bonaire) | Real Rincon |
| 2012 | Juventus (Bonaire) | Estrellas |
| 2013 | Juventus (Bonaire) | Real Rincon |
| 2014 | Real Rincon | Estrellas |
| 2015/16 | Atlétiko Flamingo | Real Rincon |
| 2016/17 | Real Rincon | Juventus (Bonaire) |
| 2017/18 | Real Rincon | Juventus (Bonaire) |
| 2018/19 | Real Rincon | Estrellas |
| 2019/20 | — | — |
| 2021 | Real Rincon | Vespo |
| 2022 | Real Rincon | Atlétiko Flamingo |
| 2023/24 | Real Rincon | Vespo |
| 2024/25 | Real Rincon | Atlétiko Flamingo |

**Rebaixados marcados na classificação:** 4 em 2 edições (só onde a tabela publicada marca a queda); quem mais caiu: Flamingo (Bonaire) (1), Uruguay (Bonaire) (1), Vespo (1), Teach United (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1973: S.U.N.T. -2
- 2007/08: Juventus (Bonaire) +3
- 2009: Atlétiko Flamingo -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bon-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 35)

- **aruba68 · 380:** «[replay or homologation» → «[replay or homologation abandoned match?]»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **aruba68 · 381:** «abandoned match?]» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **aruba67 · 122:** «(Nikiboko/Tera Corà)» → «(Nikiboko-Tera Corà)»: a barra no bairro cortava a tabela só com a ordem
- **nedant05 · 432:** «[Mar]» → «[date unknown]»: só o mês ("Mar"): data desconhecida
- **nedant05 · 448:** «[Apr]» → «[date unknown]»: só o mês ("Apr"): data desconhecida
- **nedant07 · 568:** «[points awarded to Juventus; Rincon» → «[points awarded to Juventus; Rincon used ineligible player Juan Zuninga; goal record unchanged]»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **nedant07 · 569:** «used ineligible player Juan Zuninga;» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **nedant07 · 570:** «goal record unchanged]» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **nedant08 · 565:** «Moved Matches [Apr/May]» → «Moved Matches [date unknown]»: só os meses ("Apr/May"): data desconhecida
- **nedant08 · 692:** «[awarded 0-3 on Jul 29; award]» → «[result stood: the 0-3 award of Jul 29 was revoked on Aug 8]»: a decisão foi revogada ("award revoked on Aug 8"): vale o placar de campo
- **nedant08 · 693:** «revoked on Aug 8]» → «»: a linha dos autores sem o fim da nota do jogo
- **nedant08 · 736:** «[awarded 0-3; originally 0-0;» → «[awarded 0-3; originally 0-0; Vespo listed 7 (instead of 6) subsitute players]»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **nedant08 · 737:** «Vespo listed 7 (instead of 6)» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **nedant08 · 738:** «subsitute players]» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **nedant08 · 782:** «[Jul 29-Aug 3]» → «[date unknown]»: intervalo de datas ("Jul 29-Aug 3"): data desconhecida
- **nedant08 · 788:** «[Jul 29-Aug 3]» → «[date unknown]»: intervalo de datas ("Jul 29-Aug 3"): data desconhecida
- **nedant02 · 415:** «» → «[date unknown]»: o jogo depois da tabela revista não tem data na página
- **nedant09 · 790:** «[awarded 3-0; Flamingo showed with» → «[awarded 3-0; Flamingo showed with insufficiently many players]»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **nedant09 · 791:** «insufficiently many players}» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **nedant2010 · 727:** «[awarded 2-0; abandoned at 1-0» → «[awarded 2-0; abandoned at 1-0 in 90']»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **nedant2010 · 728:** «in 90']» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **nedant2010 · 735:** «[abandoned at 2-1 in 86' after» → «[abandoned at 2-1 in 86' after linesman was insulted]»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **nedant2010 · 736:** «linesman was insulted]» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **nedant2010 · 743:** «[remaining 4' (and 4' injury» → «[remaining 4' (and 4' injury time)]»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **nedant2010 · 744:** «time)]» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **nedant2010 · 749:** «[abandoned at 1-2 at half-time» → «[abandoned at 1-2 at half-time due to power failure]»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **nedant2010 · 750:** «due to power failure]» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **bonaire2014 · 205:** «[abandoned at 2-0 in 75' as Arriba Perú had» → «[abandoned at 2-0 in 75' as Arriba Perú had only 7 players left; result stood]»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **bonaire2014 · 206:** «only 7 players left; result stood]» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **bonaire2017 · 344:** «[awarded 0-3; abandoned at 0-2 at half-time,» → «[awarded 0-3; abandoned at 0-2 at half-time, Uruguay walked off]»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **bonaire2017 · 345:** «Uruguay walked off]» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **bonaire2024 · 114:** «[abandoned at 1-0 in 68' after attack» → «[abandoned at 1-0 in 68' after attack Vespo player on referee; result stood]»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **bonaire2024 · 115:** «Vespo player on referee; result stood]» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)
- **bonaire2024 · 116:** «[awarded 3-0; originally 2-3,» → «[awarded 3-0; originally 2-3, Independiente fielded ineligible player]»: a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo
- **bonaire2024 · 117:** «Independiente fielded ineligible player]» → «»: a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 3)

- **2006/07 · nedant07:568:** [wo_m] pontos para o Juventus: jogador irregular do Real Rincon ("points awarded to Juventus"); os gols do campo ficam na tabela ("goal record unchanged")
- **2001/02 · nedant02:395:** [anulado] o Uruguay foi excluído do playoff em 12/09 e os resultados dele foram anulados
- **2001/02 · nedant02:399:** [anulado] o Uruguay foi excluído do playoff em 12/09 e os resultados dele foram anulados

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2007/08 · nedant08:554:** tabela das três primeiras rodadas do campeonato da FFB (só com os quatro clubes que ficaram na FFB), antes da liga unificada; a tabela final soma esses jogos com os da liga unificada

### Divergências entre fontes já explicadas (`EXPLICACOES`, 29)

- **1960/61:** a 1ª liga da B.V.B. atual (fundada em 31/05/1960 por oito clubes; a lista: "its first league competition finished in 1961"); as federações de mesmo nome de 1933-37 e 1954 não deixaram dados
- **1967/68:** só a ordem dos quatro primeiros ("Top Final Table", sem números): a liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (aruba67); os outros três (Flamingo, Vespo e Uruguay) caíram para a nova B-Klasse ("the other 3 participants (Flamingo, Vespo, Uruguay) were relegated to the new B-Klasse") e entram no fim da classificação, sem posição conhecida entre eles, como rebaixados
- **1968/69:** A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (aruba68): os quatro clubes do Hoofdklasse em três turnos (18 jogos); S.U.N.T. x Vitesse foi abandonado com 1-1 ("due to darkness") e o 1-1 seguinte é o jogo de novo ou a homologação do placar (a página não sabe: "replay or homologation abandoned match?"), como a tabela conta; o A-Klasse, de baixo, fica fora
- **1969/70:** o vice é o Estrellas: o Real Rincon foi o 2º até um protesto do Estrellas ser aceito, os dois ficaram empatados e o Real Rincon não quis jogar o desempate (a nota da nedant70)
- **1973:** só a tabela: a liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant73); a tabela dá 6 pontos ao S.U.N.T. (3 vitórias e 2 empates dariam 8), sem nota na página: fica o publicado
- **1974/75:** só a tabela: a liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant75)
- **1976:** A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant76): só o 1º jogo do campeonato (Estrellas 1-0 Vespo) e a decisão do título entre o Juventus e o Real Rincon, empatados em pontos ("Championship Playoff": 3-2 e 2-1 para o Juventus); sem tabela, a classificação são o campeão e o vice da lista
- **1977:** A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant77): a tabela de 7 de outubro, os dois jogos que faltavam e a tabela final da fase regular (sem os gols); os três primeiros jogaram três triangulares pelo título: os dois primeiros só com empates (o "Real Rincon drw Juventus" do 2º, sem placar, entra como empate sem gols conhecidos e sem data: a página dá "[Nov 20?]"); o 3º, com prorrogação e pênaltis previstos para os empates, foi ganho pelo Juventus (duas vitórias); a classificação é a tabela do 3º triangular e, depois, a da fase regular
- **1983:** A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant83): só uma tabela de 5 de outubro (2 a 4 jogos por clube, turno único) e a final (Uruguay 2-0 e 3-0 Estrellas); a classificação é o campeão e o vice e, depois, a ordem dessa tabela
- **1988:** A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant88): a tabela da fase regular, a do desempate do 2º lugar ("Second Place Playoff", com o Flamingo admitido "for unclear reasons") e a final, sem placar ("Juventus lt Estrellas": o Estrellas venceu); a classificação é o campeão e o vice e, depois, a ordem da tabela da fase regular
- **1996:** a lista dá o placar da final (Real Rincon 0-0 e 1-0 Vespo), sem datas nem mando: os jogos ficam fora
- **1997:** A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant97, "Bonaire Championship"): só a final (Real Rincon 1-0 Estrellas)
- **1999/00:** só as tabelas: a liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant00, "Bonaire Championship 2000"): a fase regular, a 2ª fase ("Final di Playoff"; a página: "total GD -2") e a final ("Kampeonato", dois jogos, 4-1 no agregado); a classificação é a tabela da final, depois a da 2ª fase e, depois, a da fase regular; a Juventus foi à Kopa Antiano no lugar do campeão Estrellas ("following 'irregularities'")
- **2001/02:** A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant02, "Bonaire 2002"; o "Bonaire 2001" da mesma página é o torneio de transição 2000/01, fora): só uma tabela da fase regular de 20 de agosto, o playoff e a final (Estrellas 1-0 Real Rincon); o Uruguay foi excluído do playoff pelos incidentes de 25 de agosto e os resultados dele foram anulados; o ATC não apareceu contra o Real Rincon (dado por 0-3); a classificação é a tabela final do playoff e, depois, a ordem da tabela de 20 de agosto
- **2003/04:** Estrellas x Uruguay, da última rodada do playoff, não foi jogado ("-" na página; a tabela tem 5 jogos para os dois)
- **2004/05:** A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora) (nedant05): só os jogos conhecidos da fase regular e do playoff, as tabelas e a final, que teve três jogos (0-0, 0-0 e Juventus 1-0); a classificação é a tabela do playoff e, depois, a da fase regular
- **2006/07:** Juventus 1-2 Real Rincon deu os pontos ao Juventus (jogador irregular do Real Rincon), com os gols do campo na tabela; Uruguay x Estrellas foi dado ao Estrellas por 0-3 ("Uruguay dns"); a Super Cup de setembro fica fora
- **2007/08:** o campeonato da FFB começou com os quatro clubes que ficaram na federação (Juventus, Vitesse, Estrellas e ATC, três rodadas); os cinco clubes da FDF (Vespo, Real Rincon, Uruguay, Arriba Perú e Atlétiko Flamingo) voltaram à FFB em abril e entraram na liga unificada, em que os jogos de antes valeram ("matches played in FFB championship prior to unification remain valid"); a Pre-Temporada e a liga da FDF, abandonada, ficam fora
- **2007/08:** Uruguay 4-3 ATC foi dado ao ATC por 0-3 em 29/07, mas a decisão foi revogada em 08/08: vale o 4-3, como a tabela; Vespo x Uruguay (0-0 no campo) foi dado ao Uruguay por 0-3
- **2007/08:** a tabela final da página dá 34 pontos ao Juventus, 3 a mais do que as 10 vitórias e o empate (31), sem nota (a soma dos pontos da tabela passa em 3 a dos jogos): fica o publicado, e a ordem não muda
- **2009:** o Atlétiko Flamingo perdeu 3 pontos por não ter jogado a 1ª rodada (o jogo foi dado ao Arriba Perú por 3-0); a final teve dois jogos (Juventus 2-1 e 2-1)
- **2010:** dois jogos do Vitesse abandonados foram completados no mesmo dia, 21 de abril (os 4 minutos que faltavam contra o Atlétiko Flamingo e o 2º tempo contra o ATC), como a página põe; Juventus x ATC, abandonado com 1-0 aos 90', foi dado ao Juventus por 2-0; o 3º jogo da final não foi preciso
- **2012:** a lista dá o placar da final (Juventus 2-0 Estrellas), sem data nem mando: o jogo fica fora
- **2015/16:** o Estrellas desistiu (ou foi excluído) no fim do 1º turno e os oito jogos dele foram anulados: fica fora da classificação; a fase regular é seguida da Buelta di 6, da Buelta di 4 e da final; a Kopa MCB 2015, na mesma página, fica fora
- **2016/17:** Uruguay x Vespo, abandonado com 0-2 no intervalo (o Uruguay saiu de campo), foi dado ao Vespo por 0-3
- **2018/19:** turno e returno sem playoff (o campeão é o 1º da tabela); Atlétiko Flamingo x Juventus não foi jogado ("remaining match not played")
- **2019/20:** campeonato abandonado (pandemia de covid-19), sem campeão: a classificação é a tabela da parada ("Table at abandonment", 11 rodadas); o Torneo 60 Aña FFB 2020, na mesma página, fica fora
- **2021:** Young Boys 4-2 Estrellas, de 04/06, foi anulado e jogado de novo em 19/08 (2-2); dois jogos foram dados fora de campo (Juventus 4-2 ATC, dado ao ATC por 0-3; Vespo 1-1 Young Boys, dado ao Vespo por 3-0); a FFB Cup, na mesma página, fica fora
- **2024/25:** Young Boys x Independiente (2-3 no campo) foi dado ao Young Boys por 3-0 (jogador irregular do Independiente)

### Identidade dos clubes

Regras em `coleta/bon-1/clubes_bon.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Bonaire: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tablesb/bonairechamp.html, em data/coleta/bon-1/rsssf/: "Number of Championships" dá o nome e o bairro de cada campeão) e
as tabelas das páginas, que trazem o nome completo e o bairro ("SV Real (Rincon)", "SV Uruguay (Antriòl Pabou)"):
- Real Rincon (Rincon) = Real (Rincon) = SV Real = Real Rincón;
- Estrellas (Nort Saliña, Kralendijk) = SV Estrellas = Estrellas (Noord di Saliña) = Estrellas (Nort Saliña Kunuku Bieu);
- Atlétiko Tera Corá = ATC = A.T.C. = Atlétiko (Tera Corá) = Atlétiko Tera Kòrá = SV Atlético (Tera Kòrá) ("aka ATC" nas
  tabelas);
- Atlétiko Flamingo (Nikiboko) = Atlético Flamingo = SV Atlético Flamingo: clube novo em 2008 (a nedant08: "two new clubs
  (Arriba Perú and Atlétiko Flamingo di Nikiboko)"); o Flamingo (Nikiboko) dos anos 60 a 80 fica à parte, Flamingo (Bonaire),
  por falta de fonte que os ligue;
- Juventus, Uruguay e Vitesse (Antriol, Kralendijk) = SV Juventus, SV Uruguay, SV Vitesse; Vespo (Rincon) = SV Vespo; Arriba
  Perú = ASCD Arriba Perú; Young Boys = SV Young Boys;
- clubes só dos anos antigos: S.U.N.T. (Nikiboko/Tera Corà, 1967/68 a 1977), Teach United (1973), Deportivo (o campeão de
  1960/61);
- homônimo de clube do banco ou de outra liga leva o país: Juventus (Itália e outros), Vitesse (Holanda), Uruguay
  (Suriname), Young Boys (Suíça), Independiente (Argentina e outros), Deportivo e Flamingo.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (28) e com parte dos jogos (7):** 24 anos só com o campeão (17 deles com o vice, quando a lista dá); 4 só com as tabelas (1967/68, só a ordem dos quatro primeiros; 1973; 1974/75; 1999/00); 1976, 1977, 1983, 1988, 1997, 2001/02 e 2004/05 com parte dos jogos. As 17 edições com todos os jogos (1968/69, 2003/04, 2006/07 a 2010 e 2013 a 2024/25, com 2019/20 até a parada) fecham com as tabelas da página.
- **Edições sem jogos** (28): 1960/61, 1961/62, 1962/63, 1963/64, 1965/66, 1967/68, 1969/70, 1970/71, 1971/72, 1973, 1974/75, 1978, 1979, 1980/81, 1984, 1984/85, 1986, 1987, 1989, 1990/91, 1992, 1993, 1994, 1995, 1996, 1998/99, 1999/00, 2012.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Sem jogos na RSSSF, 24 anos ficam só com o campeão (17 deles com o vice): 1960/61 a 1965/66, 1969/70 a 1971/72, 1978 a 1980/81, 1984 a 1987, 1989 a 1996, 1998/99 e 2012. Para 1996 e 2012 a lista dá o placar da final, mas sem data nem mando. Fonte que resolveria: os jornais que a RSSSF usa (Amigoe di Curaçao, no Delpher) ou a F.F.B.
- Quatro edições têm só as tabelas: 1967/68 (só a ordem dos quatro primeiros), 1973, 1974/75 e 1999/00. Outras sete têm só parte dos jogos: 1976, 1977, 1983, 1988 (a final sem placar, 'lt'), 1997, 2001/02 e 2004/05. Nelas a classificação é a tabela da fase final, completada pela da fase regular (COMPLETA_COM no importar.py). As tabelas trazem ajustes de pontos sem nota: -2 para o S.U.N.T. em 1973 e +3 para o Juventus em 2007/08.
- Identidade decidida sem fonte que a ligue: o Flamingo (Nikiboko) dos anos 60 a 80 fica separado do Atlétiko Flamingo, que a nedant08 trata como clube novo em 2008. ATC = Atlétiko Tera Corá = SV Atlético (Tera Kòrá). Também ficam de fora os torneios de transição de 2000/01, 2002/03 e 2005/06, a liga dissidente da FDF de 2008 e a 2025/26, suspensa em junho de 2026 sem campeão.
- ogol: a liga é /competicao/liga-bonaire/2861 (edições de 1962 a 2013, 2014, 2016, 2017-18, 2018-19, 2021 e 2022; a /edicao/kampionato-2021/165052 é de Bonaire); só para os escudos, com poucos (na de 2021, só o Real Rincon tem escudo). 57 temporadas baixadas para os escudos (data/cache/ogol-bon-1/), 10 clubes com nome no ogol.

## 10. Arquivos e comandos

Código em `coleta/bon-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Bonaire para data/coleta/bon-1/rsssf/: a lista de campeões |
| `clubes_bon.py` | Identidade dos clubes da 1ª divisão de Bonaire: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Bonaire (bon-1), uma por título, como na lista de campeões da RSSSF (tablesb/bonairechamp.html). |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Bonaire, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Bonaire e grava o pacote em data/coleta/bon-1/pacote/ e o relatório em docs/coleta/bon-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Bonaire nas páginas da RSSSF (data/coleta/bon-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Bonaire não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/bon-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-bon-1/`.
- Pacote: `data/coleta/bon-1/pacote/`; relatório: `docs/coleta/bon-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/bon-1/baixar_rsssf.py
python coleta/bon-1/importar.py
python coleta/bon-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py bon-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

