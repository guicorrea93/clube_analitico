# Campeonato Samoano-Americano (`asa-1`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/asa-1/pacote/`, do código `coleta/asa-1/` e do relatório `docs/coleta/asa-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 30, de 1976 a 2025; 9 sem jogos.
- **Jogos:** 1068 (1064 com placar); **gols:** 6336; **gols com autor:** 9 (0%); **cartões:** 0.
- **Clubes:** 40; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 30 edições; **tabelas publicadas guardadas para conferência:** 253 linhas.
- **No banco:** sim; **último commit do pacote:** 4fb09f4e.
- **Observação da competição:** 1ª divisão da Samoa Americana: a liga da federação (ASFA Soccer League; FFAS Senior League desde 2008, com a Divisão 1 de 2012 a 2015; FFAS National League desde 2016), de 1976 a 2025, uma edição por título, como na lista de campeões da RSSSF (os anos sem campeão conhecido não entram; 2000 tem o título dividido e fica sem campeão). Até 2005 quase só o campeão; jogos completos em 2007, 2009, 2010, de 2012 a 2014 e de 2018 a 2024 (2025 só a tabela).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão da Samoa Americana (asa-1): a liga da FFAS (ASFA Soccer League até 2007; FFAS Senior League
de 2008 a 2015, com a Divisão 1 de 2012 a 2015; FFAS National League desde 2016), uma edição por título, como na lista
de campeões da RSSSF (amsamoachamp.html). Escopo aprovado pelo Guilherme em 15/12/2026, depois de pesquisa a fundo:
- 1976 a 2025; fora os anos sem campeão conhecido (1977-80, 1984-91, 1993-96, 1998, 2004 e 2006), 2020 (não houve), 2026
  (sem resultado), a Divisão 2 (2012-2015), a President's Cup, o torneio de 7 contra 7 de 2006 (a Wikipédia dá o Tafuna
  Jets; a RSSSF não conta como título), a liga dissidente de 2002 e as ligas escolares e de base;
- 2000 (1999/2000): título dividido entre PanSa e Wild Wild West: dois campeões, sem vice (D-167, 23/12/2026, como a D-07;
  antes a edição ficava sem campeão);
- temporadas que cruzam o ano com a barra: "1996/97", "1999/2000" e "2004/05", as de 1997, 2000 e 2005 da lista de campeões
  (revisão de 23/12/2026, ASA1-001: antes "1997" com ano_inicio 1996, e o site mostrava "1996");
- 2025: os 110 jogos da plataforma de resultados da federação (Comet), conferidos com a tabela da RSSSF (ASA1-002);
- 1976 (Tafuna Jets: a RSSSF dá o clube como fundado em 1987) e 2003 (Manumea: "assumed" pela RSSSF) ficam, com a
  observação.

O nome da página da RSSSF nem sempre é o ano da edição: amsamoa97 = 1996/97 (a de 1997), amsamoa00 = 1999/2000 (a de
2000), amsamoa05 = 2004/05 (a de 2005), amsamoa07a = 2007 (amsamoa07 é o torneio de 7 contra 7 de 2006). Pontuação
3-1-0 em todas as edições com tabela.

Cada trecho é (página, linha inicial, linha final, fase, grupo), em linhas do texto lido (ler.linhas).
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 14.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (16): 1976, 1981, 1982, 1983, 1992, 1996/97, 1999, 1999/2000, 2001, 2002, 2003, 2004/05, 2008, 2011, 2015, 2017.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 3 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 4 | 3 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 7 | 154 | 100% | 0% | 97% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 416 | 100% | 0% | 95% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 495 | 100% | 0% | 100% | 22% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1976 a 1992: 1 clubes
- 1996/97: 4 clubes
- 1999: 1 clubes
- 1999/2000: 3 clubes
- 2001: 1 clubes
- 2002: 2 clubes
- 2003: 1 clubes
- 2004/05: 3 clubes
- 2007: 16 clubes
- 2008: 13 clubes
- 2009: 10 clubes
- 2010: 15 clubes
- 2011: 18 clubes
- 2012 a 2013: 8 clubes
- 2014: 5 clubes
- 2015: 6 clubes
- 2016: 10 clubes
- 2017 a 2018: 12 clubes
- 2019: 11 clubes
- 2021: 10 clubes
- 2022 a 2025: 11 clubes

**Pontos por vitória:**

- 1976 a 2004/05: não se aplica (mata-mata ou sem tabela)
- 2007 a 2025: 3

**Nome oficial:**

- 1976 a 1992: ASFA Soccer League <ano>
- 1996/97: PYSO League <ano>
- 1999 a 2007: ASFA Soccer League <ano>
- 2008 a 2011: FFAS Senior League <ano>
- 2012 a 2015: FFAS Senior League <ano> Division 1
- 2016 a 2025: FFAS National League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1976 a 1992: só o campeão (sem jogos nem tabela)
- 1996/97: jogos incompletos: pontos corridos
- 1999: só o campeão (sem jogos nem tabela)
- 1999/2000: jogos incompletos: pontos corridos
- 2001: só o campeão (sem jogos nem tabela)
- 2002: só o campeão e o vice (sem jogos nem tabela)
- 2003: só o campeão (sem jogos nem tabela)
- 2004/05: jogos incompletos: semifinais + final
- 2007: fase de grupos (16 clubes) + semifinais + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2008: jogos incompletos: pontos corridos (13 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2009: pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2010: fase de grupos (15 clubes) + fase preliminar + quartas de final + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2011: jogos incompletos: fase de grupos (18 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2012 a 2013: pontos corridos (8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2014: pontos corridos (5 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2015: jogos incompletos: pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2016: jogos incompletos: fase regular (10 clubes) + grupo do título (5 clubes) + grupo inferior; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2017: jogos incompletos: pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2018: fase regular (12 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2019: fase regular (11 clubes) + grupo do título (5 clubes) + grupo inferior (4 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2021: pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2022: pontos corridos (11 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2023: fase regular (11 clubes) + grupo do título (5 clubes) + grupo inferior (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2024 a 2025: pontos corridos (11 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota

**Fases e grupos de cada edição com mais de uma fase:**

- 2004/05: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007: Fase de grupos (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010: Fase de grupos (liga); Fase preliminar (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2011: Fase de grupos (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016: Fase regular (liga); Grupo do título (liga); Grupo inferior (liga)
- 2018: Fase regular (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Fase regular (liga); Grupo do título (liga); Grupo inferior (liga)
- 2023: Fase regular (liga); Grupo do título (liga); Grupo inferior (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 18 edições
- lista de campeões da RSSSF: 12 edições

**Observações das edições:**

- 1976: a RSSSF dá o Tafuna Jets como fundado em 1987 (e, em 2006, fala no "clube de vinte anos"); fica o campeão da lista da RSSSF e da Wikipédia
- 1981: só o campeão na RSSSF
- 1982: só o campeão na RSSSF
- 1983: só o campeão na RSSSF
- 1992: só o campeão na RSSSF
- 1996/97: a liga de 1996/97 ("PYSO League"), a 1997 da lista de campeões; a RSSSF só tem 2 jogos (dezembro de 1996)
- 1999: só o campeão na RSSSF
- 1999/2000: título dividido entre PanSa e Wild Wild West (RSSSF e Wikipédia): dois campeões, sem vice (D-167); o Wild Wild West não está entre os 8 participantes que a RSSSF lista; a RSSSF só tem um jogo (a última rodada)
- 2001: só o campeão na RSSSF
- 2002: a liga oficial (o PanSa perdeu um jogo só; o Utulei ficou 8 pontos atrás); fora a liga dissidente dos 14 clubes impedidos de jogar a oficial; só o campeão e o vice na RSSSF
- 2003: campeão "assumed" pela RSSSF, a partir de um anúncio do primeiro-ministro de Samoa, Tuilaepa Sailele Malielegaoi (feriado se o Manumea ganhasse o título da Oceania); fica o campeão da lista da RSSSF e da Wikipédia
- 2004/05: 17 clubes em três grupos; os 2 primeiros de cada num turno único; os 2 primeiros à final (RSSSF); a RSSSF só tem uma semifinal e a final
- 2007: dois grupos de 8 (turno único); os 2 primeiros de cada às semifinais
- 2008: 13 clubes, turno único; Utulei Youth excluído depois de 3 ausências (o resto foi dado 0-3); a RSSSF só tem parte dos jogos
- 2009: interrompida depois da 7ª rodada (de 9) pelo tsunami de 29/09/2009, que estragou o único campo de Pago Pago; os playoffs dos 4 primeiros também foram cancelados e o líder foi declarado campeão
- 2010: dois grupos (turno único); os 6 primeiros de cada ao mata-mata (os 2 primeiros direto às quartas)
- 2011: dois grupos de 9 (turno único); os 2 primeiros de cada às semifinais; a RSSSF só tem as tabelas dos grupos e o mata-mata
- 2012: Divisão 1, 8 clubes, turno e returno; o 7º e o 8º ao playoff de rebaixamento (sem dados); o Vaitogi United (6º) e o Kiwi Soccers (8º) não estão na Divisão 1 de 2013, "replaced" pelo FC SKBC e pelo Taputimu Youth (OFC, 09/08/2013, sem a causa); o Kiwi não teve time masculino em 2013, o Vaitogi jogou a Divisão 2 e o Pago Youth B (7º) ficou
- 2013: Divisão 1, 8 clubes, turno único; o Black Roses (7º) perdeu o playoff de rebaixamento para o Vaiala Tongan (3-1) e o Pago Youth B (8º) caiu direto
- 2014: Divisão 1, 5 clubes, turno e returno (o Pago Youth estava suspenso, o Tafuna Jets desistiu e o Taputimu Youth saiu da federação)
- 2015: Divisão 1, 6 clubes, turno e returno; o Vaiala Tongan foi excluído (os jogos dele no 2º turno foram anulados) e o PanSa, depois do 2º W.O.; a RSSSF só tem parte dos jogos com placar (as rodadas 9 e 10 só com o resultado)
- 2016: fase regular (10 clubes, turno único), depois o grupo dos 5 primeiros (o título) e o dos 5 últimos; o grupo inferior não terminou: 3 jogos sem placar na RSSSF e a classificação final sem os números
- 2017: 12 clubes, turno único; Ilaoa & To'omata e Tafuna Jets excluídos depois de 2 W.O.; a RSSSF só tem parte dos jogos (faltam as rodadas 4, 5, 7, 8 e 10 e quase toda a 6ª); a tabela final, sem os gols
- 2018: fase regular (12 clubes, turno único) e mata-mata dos 4 primeiros; Lion Heart e Tafuna Jets excluídos depois de 2 W.O. (o resto foi dado 0-3)
- 2019: fase regular (11 clubes, turno único), depois os 5 primeiros (o título) e o 6º ao 9º, somando os pontos da fase regular; Green Bay e Tafuna Jets excluídos depois de 2 W.O. (o resto foi dado 0-3); as últimas rodadas foram canceladas (surto de sarampo e jogos sem importância)
- 2021: 10 clubes, turno e returno
- 2022: 11 clubes, turno e returno
- 2023: fase regular (11 clubes, turno único), depois os 5 primeiros (o título) e os 5 seguintes, somando os pontos da fase regular (o Tafuna Jets não jogou a 2ª fase); a plataforma de resultados da federação mostra a 2ª metade como um returno de todos contra todos, com placares repetidos em datas diferentes e jogos até 09/12 (a liga acabou em 04/11): fica a RSSSF, cujos 55 jogos da fase regular batem com a plataforma (ASA1-004)
- 2024: 11 clubes, turno e returno
- 2025: 11 clubes, turno e returno; os jogos da plataforma de resultados da federação (Comet), conferidos com a tabela da RSSSF

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Pago Youth: 9
- PanSa: 4
- Pago Eagles: 3
- Nuu'uli: 2
- Utulei Youth: 2
- Royal Puma: 2
- Tafuna Jets: 1
- Konica Machine: 1
- Manumea: 1
- Konica (Samoa Americana): 1
- Black Roses: 1
- FC SKBC: 1
- Vaiala Tongan: 1
- Ilaoa & To'omata: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1976 | Tafuna Jets | — |
| 1981 | Pago Eagles | — |
| 1982 | Pago Eagles | — |
| 1983 | Nuu'uli | — |
| 1992 | Nuu'uli | — |
| 1996/97 | Pago Eagles | — |
| 1999 | Konica Machine | — |
| 1999/2000 | PanSa | — |
| 2001 | PanSa | — |
| 2002 | PanSa | Utulei Youth |
| 2003 | Manumea | — |
| 2004/05 | PanSa | Konica Machine |
| 2007 | Konica (Samoa Americana) | Peace Brothers |
| 2008 | Pago Youth | Black Roses |
| 2009 | Black Roses | Ilaoa & To'omata |
| 2010 | Pago Youth | Black Roses |
| 2011 | Pago Youth | Vailoatai Youth |
| 2012 | Pago Youth | Black Roses |
| 2013 | FC SKBC | Pago Youth |
| 2014 | Utulei Youth | Lion Heart |
| 2015 | Utulei Youth | Lion Heart |
| 2016 | Pago Youth | Utulei Youth |
| 2017 | Pago Youth | Lion Heart |
| 2018 | Pago Youth | Utulei Youth |
| 2019 | Pago Youth | Utulei Youth |
| 2021 | Vaiala Tongan | Pago Youth |
| 2022 | Ilaoa & To'omata | Pago Youth |
| 2023 | Royal Puma | Pago Youth |
| 2024 | Pago Youth | PanSa |
| 2025 | Royal Puma | Pago Youth |

**Rebaixados marcados na classificação:** 2 em 1 edições (só onde a tabela publicada marca a queda); quem mais caiu: Black Roses (1), Pago Youth B (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/asa-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 18)

- **amsamoa2023 · 121:** ({'data': '2023-10-10', 'nota': ''}, 'data da plataforma de resultados da federação (Comet); a RSSSF dá "Oct 9?"')
- **amsamoa2023 · 122:** ({'data': '2023-10-10', 'nota': ''}, 'data da plataforma de resultados da federação (Comet); a RSSSF dá "Oct 9?"')
- **amsamoa2021 · 151:** ({}, 'data da RSSSF; a plataforma de resultados da federação (Comet) dá 06/12/2021')
- **amsamoa2021 · 170:** ({}, 'data da RSSSF; a plataforma de resultados da federação (Comet) dá 16/10/2021')
- **amsamoa2023 · 54:** ({}, 'data da RSSSF; a plataforma de resultados da federação (Comet) dá 19/08/2023')
- **amsamoa2023 · 55:** ({}, 'data da RSSSF; a plataforma de resultados da federação (Comet) dá 19/08/2023')
- **amsamoa2024 · 81:** ({}, 'data da RSSSF; a plataforma de resultados da federação (Comet) dá 31/08/2024')
- **amsamoa00 · 24:** ({'data': '2000-03-25', 'nota': ''}, 'a data está no fim da linha ("[Mar 25]"), onde o leitor não pega')
- **amsamoa08 · 82:** ({'nota': 'awarded 3-0; originally awarded 0-0 loss against both'}, 'a nota continua na linha de baixo, ao lado do jogo seguinte')
- **amsamoa08 · 83:** ({'nota': ''}, 'o fim da nota do jogo de cima ("loss against both]") está nesta linha')
- **amsamoa08 · 129:** ({'gm': 2, 'gv': 3, 'nota': "awarded 3-0; abandoned at 2-3 in 85', Peace Brothers had 6 players left"}, "abandonado aos 85' com 2-3 (o Peace Brothers ficou com 6 jogadores) e dado 3-0 ao FC SKBC; a nota continua na linha de baixo")
- **amsamoa08 · 130:** ({'nota': ''}, 'o fim da nota do jogo de cima ("Peace Brothers had 6 players left]") está nesta linha')
- **amsamoa2010 · 144:** ({'gm': None, 'gv': None}, '"3-0 [awarded 3-0, forfeit Tafuna]": W.O. do Tafuna Jets B, não placar de campo')
- **amsamoa2019 · 46:** ({'nota': 'Black Roses showed with 9 players'}, 'a nota continua na linha de baixo (o resto é do troféu de desafio)')
- **amsamoa2012 · 120:** ({'especial': 'derrota_ambos'}, 'W.O. dos dois ("double forfeit"): derrota para os dois, como a tabela conta ("2 more losses than wins due to double forfeit round 14")')
- **amsamoa2017 · 57:** None
- **amsamoa2024 · 149:** ({'especial': 'derrota_ambos', 'gm_of': None, 'gv_of': None}, '"awarded 0-0 loss to both; both dns": derrota para os dois, como a tabela conta ("four more losses than wins as two matches were awarded a 0-0 loss against both")')
- **amsamoa2024 · 225:** ({'especial': 'derrota_ambos', 'gm_of': None, 'gv_of': None}, '"apparently awarded 0-0 loss to both": derrota para os dois, como a tabela conta ("four more losses than wins as two matches were awarded a 0-0 loss against both")')

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **amsamoa2016 · 186:** tabela do grupo inferior depois da 3ª rodada (falta o Green Bay 3-2 Ilaoa & To'omata, da 5ª)

### Vice dado pela página sem jogos nem tabela (`VICES`, 1)

- **2002:** Utulei Youth: RSSSF (amsamoa02): "runners-up: Utulei, 8 points behind"

### Ordem final de uma fase sem a tabela final (`ORDEM_FINAL`, 1)

- **2016:** Green Bay, Ilaoa & To'omata, Black Roses, Royal Puma, PanSa: posição final do grupo inferior pela RSSSF ("Final Standings", sem os números: o grupo não terminou)

### Situação do clube que a tabela não diz (`SITUACOES`, 1)

- **2013 · Black Roses:** rebaixado: perdeu o playoff de rebaixamento para o Vaiala Tongan, 3-1 (RSSSF: "Vaiala Tongan promoted, Black Roses relegated")

### Conferência dos jogos com o ogol (`OGOL`, 7)

- **2009:** 35 jogos iguais (o ogol tem também as 2 rodadas canceladas, sem placar)
- **2013:** 28 placares iguais, mas em 12 o ogol inverte o mando, e as datas vêm de 1 a 6 dias diferentes (quase sempre a sexta-feira antes); ficam o mando e a data da RSSSF
- **2014:** 15 iguais; em 5 o ogol tem outro placar (3-0, 1-0, 0-4, 0-3 e 0-1, como de W.O.); ficam os da RSSSF, que fecham com a tabela da própria página
- **2018:** 62 iguais; em 8 o ogol tem 1-0 ou 0-0 (placar de preenchimento); ficam os da RSSSF, que fecham com a tabela
- **2021:** 90 jogos iguais
- **2022:** 110 jogos iguais
- **2023:** 75 jogos iguais (o ogol põe as datas em 2022)

### Conferência com outras fontes (`OUTRAS_FONTES`, 2)

- **2011:** as tabelas dos dois grupos são iguais às do artigo "2011 FFAS Senior League" da Wikipédia em inglês (que cita a RSSSF)
- **2025:** a tabela do Sofascore (torneio 21134, "FFAS Senior League" 2025) é igual em posição, jogos, saldo e pontos nas 11 linhas; ele não dá vitórias, empates, derrotas nem os gols pró e contra

### Identidade dos clubes

Regras em `coleta/asa-1/clubes_asa.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Samoa Americana (asa-1): todos de Tutuila (a ilha principal); cada grafia da RSSSF vira um
clube, com a vila (cidade) e a ilha (região).

Decisões aprovadas pelo Guilherme em 15/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol):
- times B (e "2") são clubes separados: Pago Youth B, Lion Heart B, Atu'u Broncos B, Vaiala Tongan B, Tafuna Jets B
  ("Tafuna Jets 2" em 2007, "Tafuna Jets B" em 2010); o time A fica com o nome do clube ("Pago Youth A" = Pago Youth);
- "Konica" ganha o país entre parênteses ("Konica (Samoa Americana)", o Konica FC campeão de 2007), porque há um Konica
  em Samoa (sam-1); o Konica Machine (campeão de 1999; "Konica" em 2000 e 2005, "Konika Machine" em 1996/97) e o Konica
  Airbase (2007) são outros clubes, como na lista de campeões da RSSSF (que conta Konica FC e Konica Machine FC à parte);
- "PanSa" = PanSa Soccer Club = PanSa SC = Pansa Men's = PanSa East; "Pago Youth" = Pago Youth A = Pago Pago Youth
  (2004/05); "Fagatogo" (2008) = Fagatogo Blue; "Fagasa Youth" = Fagasa CCCAS Youth; o Tupulaga Fagasa (2024, novo na
  liga pela RSSSF) é outro clube; "Utulei" (2002) = Utulei Youth; "Kiwi Soccers" (Faga'alu) não é o Kiwi de Samoa;
- o "Pago Boys" do ogol de 2013 é o Pago Youth B da RSSSF (mesmos jogos); o Pago Boys de 1996/97 é anterior ao Pago Youth
  (fundado em 2002) e fica como outro clube.

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (9): 1976, 1981, 1982, 1983, 1992, 1999, 2001, 2002, 2003.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1976, 1981-1983, 1992, 1999, 2001-2003 só com o campeão (2002 com o vice); 1997, 2000 e 2005 com um ou dois jogos; 2008, 2015 e 2017 com parte dos jogos; 2011 só as tabelas dos grupos e o mata-mata; 2025 só a tabela; 1977-80, 1984-91, 1993-96, 1998, 2004 e 2006 sem campeão conhecido (não entram); 2020 não houve.
- Campeões duvidosos, com a observação: 1976 Tafuna Jets (a RSSSF dá o clube como fundado em 1987) e 2003 Manumea ("assumed" pela RSSSF, por um anúncio do primeiro-ministro de Samoa).
- 2000: título dividido entre PanSa e Wild Wild West: sem campeão (como a D-31); o Wild Wild West não está entre os 8 participantes que a RSSSF lista.
- 2016: o grupo inferior não terminou (3 jogos sem placar; a ordem final da RSSSF, sem os números).
- Cidade (vila) desconhecida de alguns clubes; autores dos gols só no mata-mata de 2018; artilheiros, cartões, estádio e público não coletados.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/asa-1.md`):

- ASA1-001 (alta) F aba História/Pódio e Por campeonato — 1997, 2000, 2005: RSSSF amsamoa97 = "American Samoa 1996-97"; amsamoa00 = 1999/2000; amsamoa05 = 2004/05; a lista amsamoachamp e a Wikipédia en/de dão os títulos como 1997, 2000 e 2005 | SUGESTÃO: temporada "1996/97", "1999/2000" e "2004/
- ASA1-002 (media) C jogos (cobertura) — 2025: a plataforma de resultados da FFAS (Comet, no site da Fiji FA) tem os 110 jogos de 2025 com placar e data; os 108 que o script lê somam exatamente a tabela da RSSSF em 8 dos 11 clubes, e os 2 que faltam (PanSa 19-1 Lion 
- ASA1-003 (baixa) C datas — 2021, 2023, 2024: a plataforma da FFAS dá 16/10/2021, 06/12/2021, 19/08/2023 (os dois da rodada 3), 10/10/2023 (os dois da rodada 11) e 31/08/2024. Nos outros jogos de 2021, 2022 e 2024 (307 de 310) e da fase regular de 2023 as datas bate
- ASA1-004 (baixa) B formato / C jogos — 2023: a plataforma da FFAS tem a 2ª metade como um returno de todos contra todos (tabela de 20 jogos por clube, a mesma do artigo "2023 FFAS Senior League" da Wikipédia en), mas repete placares em datas diferentes (Vaiala Tong
- ASA1-005 (media) B campeão / D-07 — 2000: título dividido entre PanSa e Wild Wild West (RSSSF amsamoachamp; Wikipédia en; Wikipédia de: "PanSa East FC und Wild Wild West (geteilt)"). A D-07 manda registrar o título dividido com co_campeao, e a própria coleta Oce

## 10. Arquivos e comandos

Código em `coleta/asa-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Separa os autores dos gols do texto da RSSSF ("Mark Elrick 78', 95' - Jeremy Seales 1'") em gols, um por linha. |
| `baixar_ogol.py` | Baixa os calendários do ogol da liga da Samoa Americana ("Liga Samoa Americana", competição 753) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da Samoa Americana para data/coleta/asa-1/rsssf/ (lista de campeões e páginas por temporada). |
| `baixar_wikipedia.py` | Baixa o wikitexto da página "FFAS Senior League" da Wikipédia em inglês (lista de campeões, seção "Winners") para |
| `clubes_asa.py` | Identidade dos clubes da Samoa Americana (asa-1): todos de Tutuila (a ilha principal); cada grafia da RSSSF vira um |
| `conferir.py` | Confere a soma dos jogos de cada fase (e grupo) com as tabelas publicadas pela RSSSF no mesmo trecho. |
| `edicoes.py` | Edições da 1ª divisão da Samoa Americana (asa-1): a liga da FFAS (ASFA Soccer League até 2007; FFAS Senior League |
| `explicacoes.py` | Correções e decisões da coleta da Samoa Americana (asa-1), sempre com o motivo. |
| `importar.py` | Junta as fontes da 1ª divisão da Samoa Americana (a liga da FFAS) e grava o pacote em data/coleta/asa-1/pacote/ e o |
| `ler.py` | Lê os jogos e as tabelas de cada edição nas páginas da RSSSF (data/coleta/asa-1/rsssf/), trecho a trecho (edicoes.py), |

- Fontes baixadas: `data/coleta/asa-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`, do ogol em `data/cache/ogol-asa-1/`.
- Pacote: `data/coleta/asa-1/pacote/`; relatório: `docs/coleta/asa-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/asa-1/baixar_ogol.py
python coleta/asa-1/baixar_rsssf.py
python coleta/asa-1/baixar_wikipedia.py
python coleta/asa-1/importar.py
python coleta/asa-1/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py asa-1 <scratchpad>
python coleta/comum-oceania/documentar.py
```

