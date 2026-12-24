# Campeonato Tonganês (`tga-1`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/tga-1/pacote/`, do código `coleta/tga-1/` e do relatório `docs/coleta/tga-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 43, de 1969/70 a 2025; 25 sem jogos.
- **Jogos:** 237 (235 com placar); **gols:** 1147; **gols com autor:** 3 (0%); **cartões:** 0.
- **Clubes:** 46; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 42 edições; **tabelas publicadas guardadas para conferência:** 75 linhas.
- **No banco:** sim; **último commit do pacote:** 4fb09f4e.
- **Observação da competição:** 1ª divisão de Tonga: o campeonato de clubes da federação (Lion Shield e A Grade nos anos 1970 e 1980; Tongatapu Inter Club Championship de 1984 a 1991; Tonga Club Championship nos anos 1990; Major League desde 2002), de 1969/70 a 2025, uma edição por título, como na lista de campeões da RSSSF (os anos sem campeão conhecido e os não disputados não entram; 1971/72 tem o título dividido e 1991 o campeão desconhecido: ficam sem campeão). Quase sempre só o campeão ou parte dos jogos; jogos completos da liga em 2013, 2021 e 2022.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Tonga (tga-1): o campeonato de clubes da federação (Lion Shield e A Grade nos anos 1970 e 1980;
Tongatapu Inter Club Championship de 1984 a 1991; Tonga Club Championship nos anos 1990; Major League desde 2002; TFA
Major League Premier Division desde 2010/11), uma edição por título, como na lista de campeões da RSSSF
(tongachamp.html). Escopo aprovado pelo Guilherme em 15/12/2026, depois de pesquisa a fundo:
- 1969/70 a 2025; fora os anos sem campeão conhecido (1972-73, 1976-77, 1979, 1992-93, 1995-97), os não disputados (2010;
  2020, com a Challenge Cup no lugar da liga; 2024) e 2026 (o Folaha foi campeão da "stage one" em 05/12; não está claro
  se há uma 2ª etapa, e a RSSSF ainda não tem 2026);
- 1971/72: título dividido entre Kolofo'ou, Veitongo e Ngele'ia: três campeões, sem vice (D-168, 23/12/2026, como a D-07;
  antes a edição ficava sem campeão, com a observação, como a
  D-31); 1991: a RSSSF não sabe o campeão, mas tem 11 jogos: edição sem campeão, como o 2000 da Samoa Americana;
- 1984 a 1991: o campeonato de clubes de Tongatapu, que a RSSSF e a Wikipédia contam como o título nacional;
- 1994: só o campeão (a RSSSF só tem a final da Coca-Cola Trophy, que é um torneio de copa);
- 2021: só a Premier League da 2ª etapa (a 1ª etapa juntou 24 clubes de todas as divisões para separar as divisões);
- 2022: a final ("Veitongo bt Navutoka" na RSSSF) com o 9-1 do Oceania Football Center (explicacoes.CORRIGE);
- 2025: só o campeão (Nukuhetulu), como na RSSSF e na Wikipédia (a federação fala em temporada "2024-25").
Ficam de fora as copas (Tonga Chronicle Cup, BP Cup, Challenge Cup, TFA Cup), a Divisão B (1970/71), as divisões de baixo,
as ligas de Vava'u e 'Eua e os torneios de pré-temporada.

O nome da página da RSSSF nem sempre é o ano da edição (ver baixar_rsssf.py). Pontuação: 2 por vitória nas tabelas dos
anos 1970 e 1980 (1970/71, 1984, 1985), 3 desde 2002.

Cada trecho é (página, linha inicial, linha final, fase, grupo), em linhas do texto lido (ler.linhas).
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 3.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (40): 1969/70, 1970/71, 1971/72, 1974, 1975, 1977/78, 1980/81, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1994, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010/11, 2011/12, 2013/14, 2015, 2016, 2017, 2018, 2019, 2023, 2025.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 5 | 13 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 5 | 25 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 42 | 74% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 9 | 54 | 96% | 0% | 85% | 0% | 0% | 0% | 1% | 0.0 |
| 2020s | 4 | 103 | 98% | 0% | 89% | 35% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1969/70: 1 clubes
- 1970/71: 12 clubes
- 1971/72: 3 clubes
- 1974: 1 clubes
- 1975: 2 clubes
- 1977/78: 1 clubes
- 1980/81: 2 clubes
- 1982 a 1983: 1 clubes
- 1984 a 1985: 14 clubes
- 1986 a 1989: 1 clubes
- 1990: 12 clubes
- 1991: 8 clubes
- 1994: 1 clubes
- 1998: 3 clubes
- 1999: 2 clubes
- 2000 a 2001: 1 clubes
- 2002: 2 clubes
- 2003: 10 clubes
- 2004 a 2005: 1 clubes
- 2006: 2 clubes
- 2007 a 2008: 1 clubes
- 2009: 5 clubes
- 2010/11: 7 clubes
- 2011/12: 1 clubes
- 2013: 4 clubes
- 2013/14: 5 clubes
- 2015 a 2018: 2 clubes
- 2019 a 2023: 8 clubes
- 2025: 1 clubes

**Pontos por vitória:**

- 1969/70: não se aplica (mata-mata ou sem tabela)
- 1970/71: 2
- 1971/72 a 1983: não se aplica (mata-mata ou sem tabela)
- 1984 a 1985: 2
- 1986 a 2001: não se aplica (mata-mata ou sem tabela)
- 2002 a 2003: 3
- 2004 a 2009: não se aplica (mata-mata ou sem tabela)
- 2010/11: 3
- 2011/12: não se aplica (mata-mata ou sem tabela)
- 2013 a 2013/14: 3
- 2015 a 2018: não se aplica (mata-mata ou sem tabela)
- 2019 a 2023: 3
- 2025: não se aplica (mata-mata ou sem tabela)

**Nome oficial:**

- 1969/70 a 1974: Lion Shield <ano>
- 1975: Class I <ano>
- 1977/78: A Grade <ano>
- 1980/81: Senior Division <ano>
- 1982 a 1983: A Grade <ano>
- 1984 a 1990: Tongatapu Inter Club Championship <ano>
- 1991: Tongatapu Inter Club Championship <ano> (Winfield Trophy)
- 1994 a 2001: Tonga Club Championship <ano>
- 2002 a 2009: Tonga Major League <ano>
- 2010/11: Spare-Parts Zone Major League Premier Division <ano>
- 2011/12 a 2018: TFA Major League Premier Division <ano>
- 2019: Tonga Premier League <ano>
- 2021: TFA Major League <ano> (Premier League)
- 2022 a 2025: TFA Major League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1969/70: só o campeão (sem jogos nem tabela)
- 1970/71: jogos incompletos: pontos corridos; 2 pontos por vitória, 1 por empate e 0 por derrota
- 1971/72 a 1974: só o campeão (sem jogos nem tabela)
- 1975: só o campeão e o vice (sem jogos nem tabela)
- 1977/78: só o campeão (sem jogos nem tabela)
- 1980/81: só o campeão e o vice (sem jogos nem tabela)
- 1982 a 1983: só o campeão (sem jogos nem tabela)
- 1984 a 1985: só a tabela final (sem jogos); 2 pontos por vitória
- 1986 a 1989: só o campeão (sem jogos nem tabela)
- 1990 a 1991: jogos incompletos: pontos corridos
- 1994: só o campeão (sem jogos nem tabela)
- 1998: só o campeão e o vice (sem jogos nem tabela)
- 1999: jogos incompletos: final
- 2000 a 2001: só o campeão (sem jogos nem tabela)
- 2002: só a tabela final (sem jogos); 3 pontos por vitória
- 2003: jogos incompletos: pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2004 a 2005: só o campeão (sem jogos nem tabela)
- 2006: jogos incompletos: pontos corridos
- 2007 a 2008: só o campeão (sem jogos nem tabela)
- 2009: jogos incompletos: pontos corridos
- 2010/11: jogos incompletos: fase regular (7 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2011/12: só o campeão (sem jogos nem tabela)
- 2013: pontos corridos (4 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2013/14: jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2015: jogos incompletos: pontos corridos
- 2016 a 2018: jogos incompletos: final
- 2019: jogos incompletos: pontos corridos (8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota
- 2021: jogos incompletos: fase regular (8 clubes) + quartas de final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2022: jogos incompletos: fase regular (8 clubes) + quartas de final + final; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2023: jogos incompletos: semifinais + 3º lugar + final + fase regular; 3 pontos por vitória, 1 por empate e 0 por derrota
- 2025: só o campeão (sem jogos nem tabela)

**Fases e grupos de cada edição com mais de uma fase:**

- 2010/11: Fase regular (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2021: Fase regular (liga); Quartas de final (mata_mata, jogo_unico)
- 2022: Fase regular (liga); Quartas de final (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2023: Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico); Fase regular (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 33 edições
- RSSSF: 9 edições

**Observações das edições:**

- 1969/70: o 1º campeonato (1970)
- 1970/71: Divisão A (Kalasi "A"), 12 clubes; jogos de 1 hora no Teufaiva Sportsground; a RSSSF dá as rodadas de 17 e 24/11/1970 como sábados (no calendário, terças-feiras): fica a data da página; a RSSSF só tem parte dos jogos
- 1971/72: título dividido entre Kolofo'ou, Veitongo e Ngele'ia (RSSSF e Wikipédia): três campeões, sem vice (D-168); sem os jogos (a RSSSF tem jogos da temporada, mas sem separar as divisões)
- 1974: só o campeão na RSSSF
- 1975: Class I (1ª divisão), 8 clubes; só o campeão e o vice na RSSSF
- 1977/78: começou em 17/12/1977, 7 clubes; a lista de campeões da RSSSF dá o título como de 1978; só o campeão na RSSSF
- 1980/81: a RSSSF não sabe a que temporada o título se refere exatamente (dado em fevereiro de 1982 como de 1980 e da "última temporada"); só o campeão e o vice na RSSSF
- 1982: 13 clubes; jogos de 55 minutos aos sábados no Mala'e Pangai; só o campeão na RSSSF
- 1983: 13 clubes; só o campeão na RSSSF
- 1984: 1ª divisão (Class 1), 14 clubes, turno único; tabela publicada pelo Tonga Chronicle de 05/10/1984; só a tabela final, sem os gols
- 1985: 14 clubes, turno único; só a tabela final, sem os gols (com 2 derrotas a mais que vitórias)
- 1986: só o campeão na RSSSF
- 1987: só o campeão na RSSSF
- 1988: só o campeão na RSSSF
- 1989: só o campeão na RSSSF
- 1990: a RSSSF só tem parte dos jogos
- 1991: a RSSSF não sabe o campeão: a edição fica sem campeão; a RSSSF só tem parte dos jogos
- 1994: fica o campeão da lista da RSSSF e da Wikipédia; a página da RSSSF só tem a final da Coca-Cola Trophy (Navutoka 1-0 Ngele'ia), que é um torneio de copa; só o campeão na RSSSF
- 1998: 1ª divisão; só os 3 primeiros na RSSSF, sem os números
- 1999: 1ª divisão, decidida numa final; só a final na RSSSF
- 2000: só o campeão na RSSSF
- 2001: só o campeão na RSSSF
- 2002: turno único (o campeão jogou 9 vezes: 10 clubes); a última rodada em agosto; só os 2 primeiros da tabela na RSSSF (o 2º sem os gols)
- 2003: 10 clubes, turno único; parada de 15/06 a 19/07 pelos Jogos do Pacífico Sul; nas rodadas de dois dias (3 e 4/05, 14 e 15/06) fica o 1º dia; a tabela é a da RSSSF (entre colchetes, os gols que o site da OFC dava); a RSSSF só tem parte dos jogos (falta a 6ª rodada e um jogo da 5ª)
- 2004: só o campeão na RSSSF
- 2005: só o campeão na RSSSF
- 2006: Premiers Division; a RSSSF só tem parte dos jogos (1, da última rodada)
- 2007: só o campeão na RSSSF
- 2008: só o campeão na RSSSF
- 2009: Premier Division, 5 clubes; começou em março; o título do Marist encerrou 11 anos seguidos do Lotoha'apai; a RSSSF só tem parte dos jogos (2, da 9ª rodada) e a ordem final, sem os números
- 2010/11: fase regular (7 clubes) e mata-mata dos 4 primeiros; a final em 09/04/2011 no Tonga's Home of Football, 'Atele; a RSSSF só tem parte dos jogos (falta a 1ª rodada; a tabela é a dos jogos conhecidos)
- 2011/12: só o campeão na RSSSF
- 2013: 4 clubes, turno e returno; as 2 últimas rodadas foram canceladas
- 2013/14: 7 clubes; a RSSSF só tem parte dos jogos (2, da 5ª rodada)
- 2015: 6 clubes; o começo, marcado para 21/03, foi adiado pelo mau tempo; a RSSSF só tem parte dos jogos (1)
- 2016: decidida numa final; só a final na RSSSF
- 2017: decidida numa final; só a final na RSSSF
- 2018: decidida numa final; só a final na RSSSF
- 2019: 8 clubes, três turnos; o Veitongo ganhou os 21 jogos; a RSSSF só tem parte dos jogos; a tabela final só com o saldo de gols
- 2021: a Premier League da 2ª etapa: 8 clubes, turno único, e playoff de todos (o 1º direto às semifinais); o Fahefa desistiu depois do 1º jogo (o resto foi dado 0-3); fora a 1ª etapa (24 clubes de todas as divisões, que serviu para separar as divisões); o playoff só com o vencedor na RSSSF, salvo as quartas de final (sem placar nas semifinais, no 3º lugar e na final)
- 2022: fase regular (8 clubes, turno único; o Popua foi excluído depois de 3 W.O.) e mata-mata (o 1º direto às semifinais); faltam as semifinais na RSSSF; a final só com o vencedor (o placar vem do Oceania Football Center)
- 2023: fase regular (7 clubes, turno e returno; o Fasi moe Afi desistiu antes de jogar) e mata-mata dos 4 primeiros; a fase regular só com a ordem na RSSSF (os números só do 1º, o Navutoka: 14 vitórias em 14 jogos)
- 2025: fica o campeão da RSSSF e da Wikipédia; a federação fala em temporada "2024-25" e no título da "Senior Men's Division" da Major League; só o campeão na RSSSF

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Lotoha'apai United: 16
- Veitongo: 8
- Ngele'ia: 8
- Kolofo'ou: 5
- Navutoka: 2
- 'Atenisi United: 1
- Marist (Tonga): 1
- Nukuhetulu: 1
- Sem campeão: 1991

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1969/70 | Kolofo'ou | — |
| 1970/71 | Kolofo'ou | — |
| 1971/72 | Kolofo'ou | — |
| 1974 | Kolofo'ou | — |
| 1975 | Kolofo'ou | Navutoka |
| 1977/78 | Veitongo | — |
| 1980/81 | 'Atenisi United | Veitongo |
| 1982 | Ngele'ia | — |
| 1983 | Ngele'ia | — |
| 1984 | Ngele'ia | Navutoka |
| 1985 | Ngele'ia | Navutoka |
| 1986 | Ngele'ia | — |
| 1987 | Ngele'ia | — |
| 1988 | Ngele'ia | — |
| 1989 | Navutoka | — |
| 1990 | Ngele'ia | Navutoka |
| 1991 | — | — |
| 1994 | Navutoka | — |
| 1998 | Lotoha'apai United | Vaolongolongo |
| 1999 | Lotoha'apai United | Kolofo'ou |
| 2000 | Lotoha'apai United | — |
| 2001 | Lotoha'apai United | — |
| 2002 | Lotoha'apai United | Navutoka |
| 2003 | Lotoha'apai United | Ngele'ia |
| 2004 | Lotoha'apai United | — |
| 2005 | Lotoha'apai United | — |
| 2006 | Lotoha'apai United | — |
| 2007 | Lotoha'apai United | — |
| 2008 | Lotoha'apai United | — |
| 2009 | Marist (Tonga) | Lotoha'apai United |
| 2010/11 | Lotoha'apai United | Marist (Tonga) |
| 2011/12 | Lotoha'apai United | — |
| 2013 | Lotoha'apai United | Ha'amoko United |
| 2013/14 | Lotoha'apai United | — |
| 2015 | Veitongo | — |
| 2016 | Veitongo | Marist (Tonga) |
| 2017 | Veitongo | Ha'amoko United |
| 2018 | Lotoha'apai United | Veitongo |
| 2019 | Veitongo | Lotoha'apai United |
| 2021 | Veitongo | Folaha |
| 2022 | Veitongo | Navutoka |
| 2023 | Veitongo | Navutoka |
| 2025 | Nukuhetulu | — |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tga-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **tonga2022 · 117:** «bt» → «9-1»: a final sem placar na RSSSF ("bt" = venceu) ganha o 9-1 do Oceania Football Center (ver CORRIGE)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 14)

- **plataforma · 2697596570:** ({'especial': 'awd'}, 'provável placar dado: a RSSSF diz que o Fasi moe Afi desistiu antes de jogar, e a plataforma da federação dá os outros jogos dele como W.O. ("WBD") ou sem placar')
- **tonga90 · 19:** ({'especial': 'wo_m', 'nota': ''}, '"awarded to Houmakelikao; \'Atenisi fielded 2 unregistered players": vitória dada ao Houmakelikao (o \'Atenisi usou 2 jogadores sem registro); em campo, 2-4')
- **tonga90 · 27:** ({'especial': 'wo_m'}, '"w/o": W.O. a favor do Muniao')
- **tonga03 · 41:** ({'nota': 'a RSSSF tem dúvida do placar (talvez 3-0 ou 4-0)'}, 'nota da página traduzida')
- **tonga03 · 51:** ({'nota': 'placar deduzido pela RSSSF'}, 'nota da página ("inferred") traduzida')
- **tonga09 · 17:** ({'nota': 'a 1ª derrota do Marist'}, 'nota da página traduzida')
- **tonga2011 · 84:** ({'gols_texto': 'Lafaele Moala 28, Kilifi Uele 87; Kaneti Felela 65pen', 'nota': 'o minuto do pênalti do Marist é aproximado na RSSSF ("~65")'}, 'o "~" do minuto aproximado entrava no nome do autor')
- **tonga2013 · 33:** ({'nota': 'outra fonte dá 2-1 (RSSSF)'}, 'nota da página traduzida')
- **tonga2014 · 22:** ({'nota': "a RSSSF estranha o adversário (talvez seja o Ahi 'o Ulakai, que é o próprio 'Ahau)"}, 'nota da página traduzida')
- **tonga2021 · 174:** ({'nota': 'outra fonte dá 9-0 (RSSSF)'}, 'nota da página traduzida')
- **tonga03 · 47:** None
- **tonga03 · 63:** None
- **tonga2021 · 207:** ({'data': None}, 'W.O. do Fahefa (que desistiu da liga): o jogo não foi disputado; a data da página (13/11) é a do bloco da rodada, o mesmo dia em que o Navutoka jogou com o Popua (7-3)')
- **tonga2022 · 117:** ({'gm': 9, 'gv': 1}, 'a RSSSF só diz que o Veitongo venceu ("bt"); o placar, 9-1, é do Oceania Football Center (10/02/2023: "hammered Navutoka in the final match of the national league"), sem a data')

### 3º lugar de disputa sem placar na página (`TERCEIROS`, 2)

- **1998:** Ma'ufanga: RSSSF (tonga98): "Top of Final Table", 3º lugar, sem os números
- **2009:** Manuka: RSSSF (tonga09): "Final Table", 3º lugar, sem os números

### Vice dado pela página sem jogos nem tabela (`VICES`, 6)

- **1975:** Navutoka: RSSSF (tonga75): "Top Final Table", 2º lugar, sem os números
- **1980/81:** Veitongo: RSSSF (tonga81): "Runner-up (senior division): Veitongo"
- **1990:** Navutoka: RSSSF (tonga90): "Runner-up: Navutoka"
- **1998:** Vaolongolongo: RSSSF (tonga98): "Top of Final Table", 2º lugar, sem os números
- **2009:** Lotoha'apai United: RSSSF (tonga09): "Final Table", 2º lugar, sem os números
- **2021:** Folaha: perdeu a final para o Veitongo ("Folaha lt Veitongo", sem placar na RSSSF)

### Ordem final de uma fase sem a tabela final (`ORDEM_FINAL`, 3)

- **2009:** Marist (Tonga), Lotoha'apai United, Manuka, Ngele'ia, 'Ahau: ordem final pela RSSSF ("Final Table", sem os números)
- **2022:** Veitongo, Navutoka, Folaha, Lotoha'apai United, Nukuhetulu, Lavengatonga, Fasi moe Afi: classificação final pela RSSSF ("Final Ranking", sem os números); o Popua, excluído depois de 3 W.O. seguidos, fica em último, como nas outras ligas (a "Final Ranking" da RSSSF tem só os 7 outros)
- **2023:** Navutoka, Veitongo, Nukuhetulu, Folaha, Lavengatonga, Lotoha'apai United, Marist (Tonga): ordem da fase regular pela RSSSF ("Final Ranking", sem os números, salvo os do Navutoka: 14 jogos, 14 vitórias, 42 pontos)

### Identidade dos clubes

Regras em `coleta/tga-1/clubes_tga.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Tonga (tga-1): todos de Tongatapu (a ilha principal); cada grafia da RSSSF vira um clube, com a
vila (cidade) e a ilha (região).

Decisões aprovadas pelo Guilherme em 15/12/2026, depois de pesquisa a fundo (RSSSF, Wikipédia, ogol):
- Lotoha'apai: um clube só, com o nome atual "Lotoha'apai United" (SC Lotoha'apai, Loto Ha'apai FC, Lotoha'apai SC,
  "Loto Ha'apai FC (Veitongo)" na lista de campeões: o clube é da vila de Veitongo, fundado em 1970); separado do Veitongo
  FC (os dois jogam a mesma liga em 2019, 2021-2023); o "Lotoha'apai Dragon" (2003) é outro clube;
- times da mesma vila: Kolofo'ou No.1 = Kolofo'ou e Kolofo'ou No.2 = Kolofo'ou B (o Kolofo'ou United, 1984-85, é outro
  clube); Veitongo A, No.1 e I = Veitongo (o II, 1977/78, seria o Veitongo B); Houmakelikao B e Navutoka B (1990) separados;
  Ha'ateiho No.1, Mu'a No.1, Peau Ma'a No.1 e Langi Leka No.1 (1970/71, Divisão A) = o clube (os No.2 jogavam a
  Divisão B, fora);
- Ngele'ia = "Ngele'ia (Kolofou)" = Ngele'ia FC = Ngele'ia Warlords; Navutoka = "Nautoka" (2002, 2003: erro de
  digitação); 'Ahau = Ahi 'o Ulakai = "Ahi 'o Ulakai (Ahau)" = Ahi-'o-Ulakai; Ha'amoko United = Ha'amoko United Youth
  (2013); Marist = Marist FC = Marist Prems ("Marist FC (Ma'ufanga)" na lista de campeões), separado do Folaha (Kauvai,
  "Folaha Marist Kauvai"); Fasi moe Afi = Fasi & Afi; Kolomotu'a = 'Ikale Kolomotu'a; Halafuoleva = Halafualeva;
  Fahefa = Hihifo Gents (2021);
- homônimos ganham o país entre parênteses: "Marist (Tonga)" (há um Marist nas Ilhas Salomão, sol-1) e "Satellite
  (Tonga)" (1985; há um Satellite FC na Costa do Marfim).

Uso: clube(nome, ano) -> nome de exibição (ou None).
```

## 8. O que não deu para coletar

- **Edições sem jogos** (25): 1969/70, 1971/72, 1974, 1975, 1977/78, 1980/81, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1994, 1998, 2000, 2001, 2002, 2004, 2005, 2007, 2008, 2011/12, 2025.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Sem jogos nem tabela em 22 edições (só o campeão; 1975, 1980/81 e 1998 com o vice ou o 3º; 1971/72 sem campeão); 1984 e 1985 só a tabela, sem os gols; 2002 só os 2 primeiros; parte dos jogos em 1970/71, 1990, 1991, 2003, 2006, 2009, 2010/11, 2013/14, 2015 e 2019; só a final em 1999 e 2016-2018; jogos completos da liga só em 2013, 2021 e 2022.
- Sem campeão: 1971/72 (título dividido entre Kolofo'ou, Veitongo e Ngele'ia) e 1991 (a RSSSF não sabe o campeão); fora 1972-73, 1976-77, 1979, 1992-93, 1995-97 (sem campeão conhecido), 2010, 2020, 2024 (não houve) e 2026.
- 2022: o placar da final (9-1) é do Oceania Football Center (a RSSSF só diz que o Veitongo venceu); 2021, 2022 e 2023 com parte do mata-mata sem placar na RSSSF.
- Lotoha'apai United ("Loto Ha'apai FC (Veitongo)" na lista de campeões) separado do Veitongo FC; a RSSSF de 2010/11 diz que o Veitongo da 1ª divisão talvez seja o próprio Lotoha'apai.
- Cidade (vila) desconhecida de vários clubes; autores dos gols só na final de 2010/11; artilheiros, cartões, estádio e público não coletados.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tga-1.md`):

- TGA1-001 (media) B campeão / D-07 — 1971/72: título dividido entre Kolofo'ou, Veitongo A e Ngele'ia (RSSSF tongachamp: "(shared)", e conta o título para os três: "9 Ngele'ia [one title shared]"; Wikipédia de: "(geteilt)"). A D-07 manda registrar o título dividido c
- TGA1-002 (baixa) C jogos (cobertura) — 2023: a plataforma de resultados da TFA (Comet, no site da Fiji FA) tem a fase regular de 2023 ("TFA Major League 2023 - Round Robin"): 42 jogos marcados, 35 com placar (o Fasi mo e Afi aparece com W.O. nas primeiras rodadas);
- TGA1-003 (baixa) B classificação — 2022: RSSSF tonga2022: "-.Popua 7 0 0 7 0-37 0" e "Popua were excluded after three successive forfeits"; a "Final Ranking" tem só 7 clubes | SUGESTÃO: escolher uma das duas e alinhar o texto (o costume das outras ligas é o exc

## 10. Arquivos e comandos

Código em `coleta/tga-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Separa os autores dos gols do texto da RSSSF ("Mark Elrick 78', 95' - Jeremy Seales 1'") em gols, um por linha. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF de Tonga para data/coleta/tga-1/rsssf/ (lista de campeões e páginas por temporada). |
| `baixar_wikipedia.py` | Baixa o wikitexto da página "Tonga Major League" da Wikipédia em inglês (lista de campeões) para |
| `clubes_tga.py` | Identidade dos clubes de Tonga (tga-1): todos de Tongatapu (a ilha principal); cada grafia da RSSSF vira um clube, com a |
| `conferir.py` | Confere a soma dos jogos de cada fase (e grupo) com as tabelas publicadas pela RSSSF no mesmo trecho. |
| `edicoes.py` | Edições da 1ª divisão de Tonga (tga-1): o campeonato de clubes da federação (Lion Shield e A Grade nos anos 1970 e 1980; |
| `explicacoes.py` | Correções e decisões da coleta de Tonga (tga-1), sempre com o motivo. |
| `importar.py` | Junta as fontes da 1ª divisão de Tonga (o campeonato de clubes da federação) e grava o pacote em |
| `ler.py` | Lê os jogos e as tabelas de cada edição nas páginas da RSSSF (data/coleta/tga-1/rsssf/), trecho a trecho (edicoes.py), |

- Fontes baixadas: `data/coleta/tga-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/tga-1/pacote/`; relatório: `docs/coleta/tga-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tga-1/baixar_rsssf.py
python coleta/tga-1/baixar_wikipedia.py
python coleta/tga-1/importar.py
python coleta/tga-1/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py tga-1 <scratchpad>
python coleta/comum-oceania/documentar.py
```

