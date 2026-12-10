# Campeonato Maliano (`mli-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/mli-1/pacote/`, do código `coleta/mli-1/` e do relatório `docs/coleta/mli-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 57, de 1966 a 2025/26; 33 sem jogos.
- **Jogos:** 4554 (4412 com placar); **gols:** 9569; **gols com autor:** 440 (5%); **cartões:** 0.
- **Clubes:** 52; **artilheiros:** 9 edições com artilheiro (10 linhas, com empates).
- **Classificação final:** 56 edições; **tabelas publicadas guardadas para conferência:** 387 linhas.
- **No banco:** ainda não; **último commit do pacote:** fa64f1cd.
- **Observação da competição:** Campeonato nacional do Mali de 1966 a 2025/26, como a lista de campeões da RSSSF: de 1966 a 1980 entre os clubes de Bamako; desde 1980/81, o Championnat National (Ligue 1 desde 2021/22). 1990/91 (golpe de Estado) e 2017 (abandonado) sem campeão; 1977, 1978, 1993/94 e 2018 sem campeonato.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Mali (mli-1): de 1966 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 02/12/2026, aprovada pelo Guilherme; registrada em coleta/comum-africa/COMECE-AQUI.md): o campeonato
nacional desde 1966, como a lista da RSSSF: de 1966 a 1980, entre os clubes de Bamako (só o campeão); desde 1980/81, o
Championnat National (Ligue 1 desde 2021/22). 1977, 1978, 1993/94 e 2018 não tiveram campeonato; 1990/91 (anulado pelo
golpe de Estado) e 2017 (abandonado) ficam sem campeão. Ficam de fora a era colonial (o "Soudan" dos anos 1950), 1960 e
1964 (só numa fonte), 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.

Temporadas como na lista da RSSSF: "1966" ... "1980" (ano civil), "1980/81" ... e os anos jogados num ano só ("2002",
"2004", "2005", "2007", "2016", "2017", "2021").

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão (as
  páginas de 2009/10 em diante repetem o título no índice do topo); linha final None: a copa ou outra divisão
  (FIM_PADRAO).
- parcial: anos em que a página só tem a ordem dos primeiros colocados (1980/81 a 1997/98).
- ogol: o calendário do ogol (liga-maliana), conferência.
Pontos: como as tabelas da RSSSF contam (Edicao.pontos).
```

**Edições:** 57, de 1966 a 2025/26, como a lista de campeões da RSSSF (`malichamp.html`): de 1966 a 1980, o campeonato entre os clubes de Bamako; desde 1980/81, o Championnat National (Ligue 1 desde 2021/22). 1977, 1978, 1993/94 e 2018 sem campeonato; 1990/91 (anulado pelo golpe de Estado) e 2017 (abandonado) sem campeão. Pesquisa de 02/12/2026, aprovada pelo Guilherme.

**Fontes:** RSSSF (lista de campeões, sem o vice; páginas por ano: os primeiros colocados de alguns anos de 1980/81 a 1997/98, os jogos de 1998/99 em diante); ogol (conferência, rodada e data); Wikipédia em inglês (tabela das temporadas que têm artigo). A ESPN não tem a liga.

**Clubes:** o nome curto mais usado, com a sigla ("AS Réal", "Djoliba AC", "CO Bamako"); "Stade Malien" é o de Bamako e o de Sikasso é "Stade Malien de Sikasso". Regras em `coleta/mli-1/clubes_mli.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") fica de fora.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 19.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 2009/10, 2023/24.
- **Edições sem tabela para conferir** (36): 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1979, 1980, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2010/11, 2011/12.
- **Edições com menos jogos que o esperado:** 2009/10 (181 de 182).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 11 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 151 | 85% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1757 | 100% | 0% | 100% | 0% | 0% | 0% | 11% | 0.0 |
| 2010s | 8 | 1298 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1348 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1966 a 1980: 1 clubes
- 1980/81: 4 clubes
- 1981/82 a 1982/83: 1 clubes
- 1983/84: 3 clubes
- 1984/85 a 1987/88: 1 clubes
- 1988/89: 4 clubes
- 1989/90: 1 clubes
- 1990/91: 0 clubes
- 1991/92: 4 clubes
- 1992/93 a 1994/95: 1 clubes
- 1995/96: 5 clubes
- 1996/97: 1 clubes
- 1997/98: 4 clubes
- 1998/99 a 1999/00: 12 clubes
- 2000/01 a 2010/11: 14 clubes
- 2011/12 a 2014/15: 16 clubes
- 2016: 20 clubes
- 2017: 18 clubes
- 2019/20: 23 clubes
- 2021: 20 clubes
- 2021/22: 18 clubes
- 2022/23 a 2023/24: 16 clubes
- 2024/25 a 2025/26: 14 clubes

**Pontos por vitória:**

- 1966 a 1980: 2
- 1980/81: 3
- 1981/82 a 1991/92: 2
- 1992/93 a 2025/26: 3

**Nome oficial:**

- 1966 a 1979: Championnat de Bamako
- 1980 a 2021: Championnat National Première Division
- 2021/22 a 2025/26: Ligue 1

**Formato** (fases na ordem, do edicoes.csv):

- 1966 a 1980: sem jogos (só o campeão)
- 1980/81: sem jogos (só a classificação incompleta)
- 1981/82 a 1982/83: sem jogos (só o campeão)
- 1983/84: sem jogos (só a classificação incompleta)
- 1984/85 a 1987/88: sem jogos (só o campeão)
- 1988/89: sem jogos (só a classificação incompleta)
- 1989/90: sem jogos (só o campeão)
- 1990/91: temporada não terminada
- 1991/92: sem jogos (só a classificação incompleta)
- 1992/93 a 1994/95: sem jogos (só o campeão)
- 1995/96: sem jogos (só a classificação incompleta)
- 1996/97: sem jogos (só o campeão)
- 1997/98: sem jogos (só a classificação incompleta)
- 1998/99 a 1999/00: jogos incompletos (parte sem placar ou sem resultado)
- 2000/01: jogos incompletos (faltam as rodadas 2 a 4 e parte dos resultados)
- 2002 a 2009/10: pontos corridos
- 2010/11 a 2011/12: sem jogos (só a tabela final)
- 2012/13 a 2014/15: pontos corridos
- 2016: 2 grupos + fase final
- 2017: temporada não terminada
- 2019/20: 2 grupos + grupos do título e do rebaixamento
- 2021: 2 grupos + fase final
- 2021/22 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2016: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2019/20: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 2021: Primeira fase (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 32 edições
- lista de campeões da RSSSF: 23 edições
- FIFA: 1 edições

**Observações das edições:**

- 1966: a RSSSF só traz o campeão
- 1967: a RSSSF só traz o campeão
- 1968: a RSSSF só traz o campeão
- 1969: a RSSSF só traz o campeão
- 1970: a RSSSF só traz o campeão
- 1971: a RSSSF só traz o campeão
- 1972: a RSSSF só traz o campeão
- 1973: a RSSSF só traz o campeão
- 1974: a RSSSF só traz o campeão
- 1975: a RSSSF só traz o campeão
- 1976: a RSSSF só traz o campeão
- 1979: a RSSSF só traz o campeão
- 1980: a RSSSF só traz o campeão
- 1980/81: a RSSSF só traz os primeiros colocados; pontos 3-2-1 (vitória, empate, derrota)
- 1981/82: a RSSSF só traz o campeão
- 1982/83: a RSSSF só traz o campeão
- 1983/84: a RSSSF só traz os primeiros colocados
- 1984/85: a RSSSF só traz o campeão
- 1985/86: a RSSSF só traz o campeão
- 1986/87: a RSSSF só traz o campeão
- 1987/88: a RSSSF só traz o campeão
- 1988/89: a RSSSF só traz os primeiros colocados
- 1989/90: a RSSSF só traz o campeão
- 1990/91: anulado (golpe de Estado de março de 1991), sem campeão; a RSSSF só traz o campeão
- 1991/92: a RSSSF só traz os primeiros colocados
- 1992/93: a RSSSF só traz o campeão
- 1993/94: só o campeão: a lista da RSSSF dá a temporada como não disputada (Copa Africana de 1994); o título do Stade Malien vem da contagem da FIFA (o de 2024/25 é o 24º do clube) e das Wikipédias en e fr (decisão D-45 do Guilherme)
- 1994/95: a RSSSF só traz o campeão
- 1995/96: a RSSSF só traz os primeiros colocados
- 1996/97: a RSSSF só traz o campeão
- 1997/98: a RSSSF só traz os primeiros colocados
- 2010/11: a RSSSF só traz a tabela final
- 2011/12: a RSSSF só traz a tabela final
- 2017: abandonado, sem campeão

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Djoliba AC: 25
- Stade Malien: 24
- AS Réal: 6
- Sem campeão: 1990/91, 2017

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1966 | Djoliba AC | — |
| 1967 | Djoliba AC | — |
| 1968 | Djoliba AC | — |
| 1969 | AS Réal | — |
| 1970 | Stade Malien | — |
| 1971 | Djoliba AC | — |
| 1972 | Stade Malien | — |
| 1973 | Djoliba AC | — |
| 1974 | Djoliba AC | — |
| 1975 | Djoliba AC | — |
| 1976 | Djoliba AC | — |
| 1979 | Djoliba AC | — |
| 1980 | AS Réal | — |
| 1980/81 | AS Réal | Stade Malien |
| 1981/82 | Djoliba AC | — |
| 1982/83 | AS Réal | — |
| 1983/84 | Stade Malien | Djoliba AC |
| 1984/85 | Djoliba AC | — |
| 1985/86 | AS Réal | — |
| 1986/87 | Stade Malien | — |
| 1987/88 | Djoliba AC | — |
| 1988/89 | Stade Malien | Djoliba AC |
| 1989/90 | Djoliba AC | — |
| 1990/91 | — | — |
| 1991/92 | Djoliba AC | Stade Malien |
| 1992/93 | Stade Malien | — |
| 1993/94 | Stade Malien | — |
| 1994/95 | Stade Malien | — |
| 1995/96 | Djoliba AC | AS Réal |
| 1996/97 | Djoliba AC | — |
| 1997/98 | Djoliba AC | Centre Salif Keita |
| 1998/99 | Djoliba AC | USFAS |
| 1999/00 | Stade Malien | Djoliba AC |
| 2000/01 | Stade Malien | Djoliba AC |
| 2002 | Stade Malien | Djoliba AC |
| 2002/03 | Stade Malien | Djoliba AC |
| 2004 | Djoliba AC | Stade Malien |
| 2005 | Stade Malien | CO Bamako |
| 2005/06 | Stade Malien | Djoliba AC |
| 2007 | Stade Malien | Djoliba AC |
| 2007/08 | Djoliba AC | Stade Malien |
| 2008/09 | Djoliba AC | CO Bamako |
| 2009/10 | Stade Malien | Djoliba AC |
| 2010/11 | Stade Malien | Djoliba AC |
| 2011/12 | Djoliba AC | Stade Malien |
| 2012/13 | Stade Malien | AS Réal |
| 2013/14 | Stade Malien | CO Bamako |
| 2014/15 | Stade Malien | Onze Créateurs |
| 2016 | Stade Malien | AS Réal |
| 2017 | — | — |
| 2019/20 | Stade Malien | Yeelen Olympique |
| 2021 | Stade Malien | Onze Créateurs |
| 2021/22 | Djoliba AC | AS Bakaridjan |
| 2022/23 | AS Réal | Djoliba AC |
| 2023/24 | Djoliba AC | Stade Malien |
| 2024/25 | Stade Malien | Djoliba AC |
| 2025/26 | Djoliba AC | Stade Malien |

**Rebaixados marcados na classificação:** 59 em 24 edições (só onde a tabela publicada marca a queda); quem mais caiu: Débo Club (5), AS Sigui (4), Mamahira AC (3), AS Tata National (2), AS Nianan (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2007/08: Djoliba AC +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mli-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **mali05 · 295:** «Débo            1t  Sigui» → «Débo            l-w Sigui»: "1t" é "lt" (derrota do Débo, sem placar), erro de digitação; a tabela conta a vitória do Sigui

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 14)

- **2002 · mali02:75:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois (boicote dos clubes)] "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- **2002 · mali02:76:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois (boicote dos clubes)] "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- **2002 · mali02:78:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois (boicote dos clubes)] "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- **2002 · mali02:79:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois (boicote dos clubes)] "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- **2002 · mali02:82:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois (boicote dos clubes)] "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- **2002 · mali02:83:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois (boicote dos clubes)] "apart from Nianan, none of the teams showed ... All clubs were awarded a loss" (boicote por apoio da federação): derrota para os dois
- **2009/10 · mali2010:246:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois] "awarded 0-2 against both" ("5 matches in round 14 were awarded 0-2 losses against both clubs"): derrota para os dois (o leitor tinha lido vitória do visitante)
- **2009/10 · mali2010:249:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois] "awarded 0-2 against both" ("5 matches in round 14 were awarded 0-2 losses against both clubs"): derrota para os dois (o leitor tinha lido vitória do visitante)
- **2009/10 · mali2010:250:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois] "awarded 0-2 against both" ("5 matches in round 14 were awarded 0-2 losses against both clubs"): derrota para os dois (o leitor tinha lido vitória do visitante)
- **2009/10 · mali2010:253:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois] "awarded 0-2 against both" ("5 matches in round 14 were awarded 0-2 losses against both clubs"): derrota para os dois (o leitor tinha lido vitória do visitante)
- **2009/10 · mali2010:255:** [decidido fora de campo, gm = None, gv = None, nota = derrota dada aos dois] "awarded 0-2 against both" ("5 matches in round 14 were awarded 0-2 losses against both clubs"): derrota para os dois (o leitor tinha lido vitória do visitante)
- **2005 · mali05:91:** [wo_v, gm = None, gv = None, nota = vitória dada ao Commune II, sem gols] "0-0 awarded; originally 1-0": a tabela conta vitória do Commune II (é o 0-0 de vitória dada, como o "awarded 0-0 win to" das outras páginas), não empate
- **2005 · mali05:112:** [wo_v, gm = None, gv = None, nota = vitória dada ao Commune II, sem gols] "0-0 awarded; originally 1-0": a tabela conta vitória do Commune II (é o 0-0 de vitória dada, como o "awarded 0-0 win to" das outras páginas), não empate
- **2002 · mali02:80:** [wo_v, gm = None, gv = None, nota = o Sigui não compareceu; vitória dada ao Nianan] o Nianan foi a Kayes e não houve jogo; a tabela conta a vitória do Nianan, sem gols

### Divergências entre fontes já explicadas (`EXPLICACOES`, 3)

- **2000/01:** Faltam as rodadas 2 a 4 ("Rounds 2-4 missing") e parte dos resultados; a classificação é a tabela final da página. Na rodada 5, "CESFA 0-1 Nianan" tem um clube que não existe na tabela (erro de digitação sem como saber qual): o jogo fica de fora.
- **2002:** Na rodada 4 os clubes boicotaram (pediam apoio de 10 milhões de FCFA cada à federação): todos levaram derrota, menos o Nianan, que foi a Kayes e ganhou os pontos do Sigui. A página traz os jogos como "n/p"; no pacote são derrota para os dois (e vitória do Nianan, sem gols).
- **2009/10:** Na rodada 14 só o Onze Créateurs, o USFAS e o Djoliba não boicotaram: os outros cinco jogos foram dados como derrota para os dois ("awarded 0-2 losses against both clubs"). A tabela conta os 2 gols sofridos de cada lado; o pacote, sem placar, não conta gols nesses jogos (as linhas de gols sofridos dos dez clubes ficam com 2 a menos). O AS Police x ASKO da rodada 21 está como "drw" (empate sem placar) e fica de fora.

### Identidade dos clubes

Regras em `coleta/mli-1/clubes_mli.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes malianos: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome curto mais usado, com a sigla do clube ("AS Réal", "Djoliba AC", "CO Bamako");
- as páginas abreviam ("Réal", "Stade", "COB", "CSK", "ESD", "Tata"): cada abreviação na regra do clube;
- "Stade Malien" é o de Bamako; o de Sikasso é "Stade Malien de Sikasso" ("SM Sikasso", "Stade Sikasso");
- o mesmo clube com outro nome, na mesma cidade, é um só, com o nome atual:
  - ASKO = AS Korofina (Bamako) ("Association Sportive de Korofina [aka ASKO]");
  - Centre Salif Keita = JS Centre Salif Kéïta = CSK (Bamako);
  - Cercle Olympique = Club Olympique = COB (Bamako);
  - ES Darsalam = Etoile Sportive Darsalam = ESD (Bamako).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial (o "Soudan" dos anos 1950), 1960 e 1964 (só numa fonte), 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.
- **Edições sem jogos** (33): 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1979, 1980, 1980/81, 1981/82, 1982/83, 1983/84, 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 2010/11, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1966 a 1997/98: só o campeão da RSSSF (a lista não dá o vice); de 1980/81 a 1997/98, em seis anos, a ordem dos primeiros colocados. Os poucos jogos soltos dessas páginas ficaram de fora. Fonte que resolveria: jornais de Bamako (L'Essor) ou o arquivo da FEMAFOOT.
- 1998/99 a 2000/01: jogos incompletos (resultados sem placar, "bt"/"lt"/"drw", e rodadas que faltam); a classificação é a tabela da página. 2010/11 e 2011/12: só a tabela final.
- Lista de campeões: 1993/94 entra só com o campeão, o Stade Malien (a RSSSF dá a temporada como não disputada; a FIFA conta o título de 2024/25 como o 24º do clube, e as Wikipédias en e fr contam 1993/94; decisão D-45). 1990/91 fica sem campeão (anulado pelo golpe de Estado), embora a Wikipédia dê o AS Réal. O título do AS Réal em 1980 é "não confirmado" na RSSSF.
- 2009/10: a tabela conta 2 gols sofridos por clube nas derrotas dadas aos dois da rodada 14 (o pacote não tem esses gols) e um Police x ASKO sem placar. 2023/24: um placar (AFE x Black Stars) que só a tabela indica.
- Autores dos gols só em parte de 2007/08 a 2009/10; cartões, nenhum. O ogol só tem jogos das temporadas mais recentes (conferência). Artilheiros só onde a página da RSSSF traz (9 temporadas, de 1998/99 a 2021/22).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/mli-1.md`):

- MLI1-002 (media) C datas (ano errado) — 1999/00; 2007/08; 2013/14; 2014/15: RSSSF mali2000, mali08, mali2014 e mali2015 (rodadas em ordem; jogos do fim da temporada) | SUGESTÃO: esses meses no ano de fim (2000, 2008, 2014, 2015); fonte: https://www.rsssf.org/tablesm/mali2014.html ; mexer em: o a
- MLI1-003 (alta) A títulos de 1990/91 e 1993/94 — 1990/91; 1993/94: Prova nova: a FIFA (FIFA+, 'The path of Stade Malien to the Ligue 1 Pro Orange 2024/25 title', vista pelo resultado de busca; a página deu 503) chama o título de 2024/25 de 24º do Stade Malien, empatado com o Djoliba (24
- MLI1-004 (baixa) D artilheiros — 2002/03; 2007; 2008/09; 2021/22: A RSSSF tem 'Topscorer' em mali03, mali07, mali09 e mali2022 | SUGESTÃO: preencher artilheiros.csv onde a fonte tem; fonte: https://www.rsssf.org/tablesm/mali2022.html ; mexer em: coleta/mli-1/importar.py

## 10. Arquivos e comandos

Código em `coleta/mli-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição da 1ª divisão do Mali no ogol para data/coleta/mli-1/ogol/<id>.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Mali para data/coleta/mli-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês (wikitexto, pela API) o artigo da liga ("Malian Première Division") e o de cada temporada |
| `clubes_mli.py` | Identidade dos clubes malianos: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Mali (mli-1): de 1966 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão do Mali, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Mali e grava o pacote em data/coleta/mli-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/mli-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/mli-1/wikipedia/en_<temporada>.txt). A lista de campeões vem do artigo da liga (2ª fonte do campeão); a de artilheiros fica vazia. |

- Fontes baixadas: `data/coleta/mli-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-mli-1/`.
- Pacote: `data/coleta/mli-1/pacote/`; relatório: `docs/coleta/mli-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/mli-1/baixar_ogol.py
python coleta/mli-1/baixar_rsssf.py
python coleta/mli-1/baixar_wikipedia.py
python coleta/mli-1/importar.py
python coleta/mli-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py mli-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

