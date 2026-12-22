# Campeonato Iraquiano (`irq-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/irq-1/pacote/`, do código `coleta/irq-1/` e do relatório `docs/coleta/irq-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 41, de 1974/75 a 2025/26; 0 sem jogos.
- **Jogos:** 11053 (11053 com placar); **gols:** 25333; **gols com autor:** 1514 (6%); **cartões:** 0.
- **Clubes:** 64; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 41 edições; **tabelas publicadas guardadas para conferência:** 700 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** liga nacional desde 1974/75 (Iraqi National League, Iraqi Premier League e, desde 2023/24, Iraq Stars League); a liga de Bagdá (1948 a 1973) não entra

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 41. Parte 1 do escopo aprovado pelo Guilherme em 22/12/2026 (opção A: a liga nacional, de 1974/75 a 2025/26, criada em 18/08/1974, em duas partes): as temporadas de tabela única. A parte 2 traz as 12 temporadas em fases (grupos regionais e fase final): 1988/89, 2000/01, 2003/04 a 2010/11, 2014/15 e 2015/16. Campeão: a lista da RSSSF (`iraqchamp.html`); vice: o 2º da tabela. Sem campeão (abandonadas): 1984/85, 2002/03, 2013/14, 2019/20 e "2020" (a temporada curta de janeiro a junho de 2020), com a tabela no momento do abandono. Títulos (parte 1): Al-Zawraa 10, Al-Shorta 8, Al-Quwa Al-Jawiya 7, Al-Talaba 5, Al-Rasheed 2, Al-Minaa 1, Salahaddin 1, Al-Jaish 1, Erbil 1.

**Fontes:** RSSSF (`data/coleta/irq-1/rsssf/`, pasta `tablesi/`: uma página por temporada, com a tabela, as rodadas e, em muitos anos, a tabela de confrontos, a matriz de resultados lida em `ler_rsssf._cruzada`, por coluna; autores dos gols em parte); ogol (competição "liga-iraquiana", jogos de 2018/19 em diante, `data/coleta/irq-1/ogol/` e `data/cache/ogol-irq-1/`); Wikipédia em inglês (artigos das temporadas, quase todos com a tabela e a matriz de resultados, e os artigos dos clubes, em `data/coleta/irq-1/wikipedia/`).

**Clubes:** 64, todos do Iraque. Nome atual (ou o último), na grafia da Wikipédia em inglês, sem "SC"/"FC". Identidade pela regra D-29 a, pelos artigos dos clubes e pelas notas da RSSSF (motivos no `coleta/irq-1/clubes_irq.py`): Al-Quwa Al-Jawiya = Al-Tayaran; Al-Talaba = Al-Jami'a; Amanat Baghdad = Al-Amana = Al-Baladiyat = o "Nadi Baghdad" da RSSSF; Al-Tijara = Al-Iktisad; Kirkuk = Wahid Huzairan; separados: Al-Rasheed (1983-1990) ≠ Al-Karkh (ficou com a vaga), Al-Kahrabaa ≠ Al-Sina'at Al-Kahrabaiya, Naft Maysan ≠ Maysan, Babil ≠ Al-Hilla. Homônimos com a cidade: Al-Shabab de Baghdad e Al-Ittihad de Basra (há os da Arábia Saudita).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem placar dado fica de fora. Jogos: a RSSSF quando tem todos (as rodadas, com a data, e a tabela de confrontos, sem a data, juntas: o mesmo mando e o mesmo placar é o mesmo jogo; o mando e o placar invertidos corrigem o mando da lista; o resto da tabela de confrontos entra sem a data); o ogol em 2025/26; a matriz da Wikipédia em 1979/80, 1989/90 e 2011/12 (sem jogos na RSSSF nem no ogol), sem a data. Onde a lista da RSSSF não diz o mando (1974/75, 1975/76, 1981/82...), o mando pela matriz da Wikipédia. A data do ogol quando a da RSSSF põe um clube em dois jogos no dia. Correções com prova em `coleta/irq-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; os excluídos no meio da temporada (1990/91) no fim. Pontos por vitória tirados da tabela (2 até 1993/94, menos 1984/85; 3 depois; 1994/95 com bônus). Rebaixado: o marcado na tabela. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 27.
- **Edições com alguma tabela divergente** (6; motivo no relatório, na edição): 1991/92, 1992/93, 1993/94, 1996/97, 1999/00, 2024/25.
- **Edições sem tabela para conferir** (8): 1977/78, 1979/80, 1989/90, 1994/95, 2001/02, 2002/03, 2011/12, 2025/26.
- **Edições com menos jogos que o esperado:** 1977/78 (90 de 91), 1979/80 (118 de 132), 1989/90 (170 de 182), 1994/95 (551 de 552), 2001/02 (378 de 380), 2002/03 (269 de 270), 2011/12 (366 de 380), 2025/26 (371 de 380).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 6 | 598 | 21% | 0% | 80% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 9 | 1400 | 6% | 0% | 15% | 0% | 0% | 0% | 1% | 0.0 |
| 1990s | 10 | 4122 | 11% | 0% | 15% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2 | 647 | 100% | 0% | 97% | 0% | 0% | 0% | 89% | 0.0 |
| 2010s | 7 | 1982 | 82% | 0% | 82% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 2304 | 100% | 16% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1974/75: 10 clubes
- 1975/76: 13 clubes
- 1976/77: 12 clubes
- 1977/78: 14 clubes
- 1978/79: 13 clubes
- 1979/80 a 1982/83: 12 clubes
- 1983/84: 13 clubes
- 1984/85: 14 clubes
- 1985/86: 16 clubes
- 1986/87: 12 clubes
- 1987/88: 16 clubes
- 1989/90: 14 clubes
- 1990/91: 17 clubes
- 1991/92: 20 clubes
- 1992/93: 24 clubes
- 1993/94: 26 clubes
- 1994/95: 24 clubes
- 1995/96: 12 clubes
- 1996/97 a 1998/99: 16 clubes
- 1999/00: 26 clubes
- 2001/02 a 2011/12: 20 clubes
- 2012/13: 18 clubes
- 2013/14: 16 clubes
- 2016/17: 19 clubes
- 2017/18 a 2019/20: 20 clubes
- 2020: 15 clubes
- 2020/21 a 2025/26: 20 clubes

**Pontos por vitória:**

- 1974/75 a 1983/84: 2
- 1984/85: 3
- 1985/86 a 1993/94: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1974/75 a 2022/23: Iraqi Premier League <ano>
- 2023/24 a 2025/26: Iraq Stars League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1974/75: pontos corridos, 10 clubes
- 1975/76: pontos corridos, 13 clubes
- 1976/77: pontos corridos, 12 clubes
- 1977/78: pontos corridos, 14 clubes (jogos incompletos)
- 1978/79: pontos corridos, 13 clubes
- 1979/80: pontos corridos, 12 clubes (jogos incompletos)
- 1980/81 a 1982/83: pontos corridos, 12 clubes
- 1983/84: pontos corridos, 13 clubes
- 1984/85: pontos corridos, 14 clubes (abandonada)
- 1985/86: pontos corridos, 16 clubes
- 1986/87: pontos corridos, 12 clubes
- 1987/88: pontos corridos, 16 clubes
- 1989/90: pontos corridos, 14 clubes (jogos incompletos)
- 1990/91: pontos corridos, 17 clubes
- 1991/92: pontos corridos, 20 clubes
- 1992/93: pontos corridos, 24 clubes
- 1993/94: pontos corridos, 26 clubes
- 1994/95: pontos corridos, 24 clubes (jogos incompletos)
- 1995/96: pontos corridos, 12 clubes
- 1996/97 a 1998/99: pontos corridos, 16 clubes
- 1999/00: pontos corridos, 26 clubes
- 2001/02: pontos corridos, 20 clubes (jogos incompletos)
- 2002/03: pontos corridos, 20 clubes (abandonada) (jogos incompletos)
- 2011/12: pontos corridos, 20 clubes (jogos incompletos)
- 2012/13: pontos corridos, 18 clubes
- 2013/14: pontos corridos, 16 clubes (abandonada)
- 2016/17: pontos corridos, 19 clubes
- 2017/18 a 2018/19: pontos corridos, 20 clubes
- 2019/20: pontos corridos, 20 clubes (abandonada)
- 2020: pontos corridos, 15 clubes (abandonada)
- 2020/21 a 2024/25: pontos corridos, 20 clubes
- 2025/26: pontos corridos, 20 clubes (jogos incompletos)

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 41 edições

**Observações das edições:**

- 1974/75: primeira temporada da liga nacional de clubes (criada em 18/08/1974); a RSSSF não dá as datas dos jogos; 33 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 1975/76: 33 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 1977/78: a RSSSF põe dois jogos do Salahaddin no mesmo dia (25/10/1977, rodada 4); sem outra fonte, fica assim
- 1979/80: jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data
- 1980/81: 66 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1981/82: 52 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 1982/83: 119 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1983/84: 156 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1984/85: 120 jogo(s) só na tabela de confrontos da RSSSF (sem a data); sem campeão: campeonato abandonado (RSSSF: "abandoned"; "no official champions were declared"); a classificação é a tabela no momento do abandono
- 1985/86: 46 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1986/87: 263 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1987/88: 240 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1989/90: jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data
- 1990/91: no meio da temporada, os três clubes do Ministério da Defesa (Al-Tayaran, Al-Jaish e Al-Bahri) foram dissolvidos depois da Guerra do Golfo (o Al-Tayaran voltou como Al-Quwa Al-Jawiya) e o Erbil desistiu pelas revoltas de 1991 (os 4 jogos que faltavam do primeiro turno dados 0-3); a seleção sub-19 entrou no segundo turno; os excluídos ficam no fim da classificação (RSSSF: sem posição); 210 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1991/92: a RSSSF avisa que na lista de jogos o mando nem sempre segue a ordem dos times; os jogos da lista ficam a 22 pontos de erro da tabela da RSSSF (8 clubes) e a matriz de resultados da Wikipédia, a 96: ficam os da lista; 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 1992/93: três turnos (69 rodadas); depois da rodada 46, Al-Tijara, Al-Amana, Al-Shabab, Al-Salam e Al-Dawr Al-Ahli deram a vaga a Al-Umal, Nasiriya, Diyala, Karbala e Sulaymaniya, que ficaram com a campanha deles (RSSSF: "includes record"); os cinco que saíram não têm linha na classificação; 828 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1993/94: a seleção sub-19 do Iraque jogou no lugar do Babil numa parte da temporada (RSSSF: os jogos com "*"); a tabela da RSSSF junta o Babil e a seleção sub-19 numa linha só ("Babil/Iraq U-19"); os jogos separam os dois; 650 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1994/95: bônus de pontos por vitória por 3 gols ou mais de diferença (RSSSF: entre colchetes; fica como ajuste de pontos); a liga reduzida a 12 clubes: os 12 de baixo rebaixados, sem promovidos; 551 jogo(s) só na tabela de confrontos da RSSSF (sem a data); Al-Zawraa: +16 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Quwa Al-Jawiya: +12 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Najaf: +14 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Talaba: +8 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Naft: +11 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Shorta: +8 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Karkh: +6 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Jaish: +8 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Sinaa: +9 ponto(s) na tabela (RSSSF; punição ou bônus); Samarra: +5 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Minaa: +3 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Ramadi: +6 ponto(s) na tabela (RSSSF; punição ou bônus); Diyala: +3 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Kut: +4 ponto(s) na tabela (RSSSF; punição ou bônus); Karbalaa: +5 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Mosul: +2 ponto(s) na tabela (RSSSF; punição ou bônus); Babil: +5 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Nasiriya: +3 ponto(s) na tabela (RSSSF; punição ou bônus); Salahaddin: +1 ponto(s) na tabela (RSSSF; punição ou bônus); Al-Umal: +4 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1995/96: 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1996/97: 191 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1997/98: 240 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1998/99: 240 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1999/00: 447 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 2001/02: 38 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2002/03: a RSSSF põe dois jogos do Al-Zawraa no mesmo dia (21/03/2003, rodadas 28 e 29); sem outra fonte, fica assim; 14 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); sem campeão: campeonato abandonado pela guerra de 2003 (RSSSF: "abandoned"); a classificação é a tabela no momento do abandono
- 2011/12: jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data
- 2013/14: sem campeão: campeonato abandonado (RSSSF: "abandoned"); a classificação é a tabela no momento do abandono
- 2016/17: 5 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2017/18: Zakho: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2018/19: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019/20: sem campeão: campeonato abandonado depois de cinco semanas (RSSSF: "league abandoned after five weeks"); a classificação é a tabela no momento do abandono
- 2020: sem campeão: campeonato curto de 2020, suspenso pela covid e abandonado em 3 de junho (RSSSF: "season suspended due to Covid-19 pandemic and abandoned on Jun 3"); a classificação é a tabela no momento do abandono
- 2020/21: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2021/22: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2022/23: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2023/24: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Al-Qasim: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2024/25: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 11 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); Al-Zawraa x Al-Minaa: data do ogol (2025-06-25; a RSSSF dá 2025-06-21)
- 2025/26: Diyala x Al-Minaa: placar da Wikipédia (o ogol dá 0-0); Al-Kahrabaa x Al-Qasim: placar da Wikipédia (o ogol dá 2-0); Al-Shorta x Diyala: placar da Wikipédia (o ogol dá 2-1); Al-Shorta x Al-Naft: placar da Wikipédia (o ogol dá 1-1); Al-Naft x Al-Qasim: placar da Wikipédia (o ogol dá 0-2)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Zawraa: 10
- Al-Shorta: 8
- Al-Quwa Al-Jawiya: 7
- Al-Talaba: 5
- Al-Rasheed: 2
- Al-Minaa: 1
- Salahaddin: 1
- Al-Jaish: 1
- Erbil: 1
- Sem campeão: 1984/85, 2002/03, 2013/14, 2019/20, 2020

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1974/75 | Al-Quwa Al-Jawiya | Al-Naqil |
| 1975/76 | Al-Zawraa | Al-Quwa Al-Jawiya |
| 1976/77 | Al-Zawraa | Al-Talaba |
| 1977/78 | Al-Minaa | Al-Zawraa |
| 1978/79 | Al-Zawraa | Al-Shorta |
| 1979/80 | Al-Shorta | Al-Zawraa |
| 1980/81 | Al-Talaba | Al-Shorta |
| 1981/82 | Al-Talaba | Al-Quwa Al-Jawiya |
| 1982/83 | Salahaddin | Al-Talaba |
| 1983/84 | Al-Jaish | Al-Talaba |
| 1984/85 | — | — |
| 1985/86 | Al-Talaba | Al-Rasheed |
| 1986/87 | Al-Rasheed | Al-Jaish |
| 1987/88 | Al-Rasheed | Al-Jaish |
| 1989/90 | Al-Quwa Al-Jawiya | Al-Rasheed |
| 1990/91 | Al-Zawraa | Al-Talaba |
| 1991/92 | Al-Quwa Al-Jawiya | Al-Zawraa |
| 1992/93 | Al-Talaba | Al-Zawraa |
| 1993/94 | Al-Zawraa | Al-Quwa Al-Jawiya |
| 1994/95 | Al-Zawraa | Al-Quwa Al-Jawiya |
| 1995/96 | Al-Zawraa | Al-Najaf |
| 1996/97 | Al-Quwa Al-Jawiya | Al-Zawraa |
| 1997/98 | Al-Shorta | Al-Quwa Al-Jawiya |
| 1998/99 | Al-Zawraa | Al-Talaba |
| 1999/00 | Al-Zawraa | Al-Quwa Al-Jawiya |
| 2001/02 | Al-Talaba | Al-Quwa Al-Jawiya |
| 2002/03 | — | — |
| 2011/12 | Erbil | Duhok |
| 2012/13 | Al-Shorta | Erbil |
| 2013/14 | — | — |
| 2016/17 | Al-Quwa Al-Jawiya | Al-Naft |
| 2017/18 | Al-Zawraa | Al-Quwa Al-Jawiya |
| 2018/19 | Al-Shorta | Al-Quwa Al-Jawiya |
| 2019/20 | — | — |
| 2020 | — | — |
| 2020/21 | Al-Quwa Al-Jawiya | Al-Zawraa |
| 2021/22 | Al-Shorta | Al-Quwa Al-Jawiya |
| 2022/23 | Al-Shorta | Al-Quwa Al-Jawiya |
| 2023/24 | Al-Shorta | Al-Quwa Al-Jawiya |
| 2024/25 | Al-Shorta | Al-Zawraa |
| 2025/26 | Al-Quwa Al-Jawiya | Al-Shorta |

**Rebaixados marcados na classificação:** 62 em 26 edições (só onde a tabela publicada marca a queda); quem mais caiu: Karbalaa (3), Al-Diwaniya (3), Al-Karkh (3), Al-Sinaa (3), Al-Hudood (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1994/95: Al-Zawraa +16
- 1994/95: Al-Quwa Al-Jawiya +12
- 1994/95: Al-Najaf +14
- 1994/95: Al-Talaba +8
- 1994/95: Al-Naft +11
- 1994/95: Al-Shorta +8
- 1994/95: Al-Karkh +6
- 1994/95: Al-Jaish +8
- 1994/95: Al-Sinaa +9
- 1994/95: Samarra +5
- 1994/95: Al-Minaa +3
- 1994/95: Al-Ramadi +6
- 1994/95: Diyala +3
- 1994/95: Al-Kut +4
- 1994/95: Karbalaa +5
- 1994/95: Al-Mosul +2
- 1994/95: Babil +5
- 1994/95: Al-Nasiriya +3
- 1994/95: Salahaddin +1
- 1994/95: Al-Umal +4
- 2017/18: Zakho -3
- 2023/24: Al-Qasim -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/irq-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 4)

- **1977/78:** a RSSSF põe dois jogos do Salahaddin no mesmo dia (25/10/1977, rodada 4); sem outra fonte, fica assim
- **1991/92:** a RSSSF avisa que na lista de jogos o mando nem sempre segue a ordem dos times; os jogos da lista ficam a 22 pontos de erro da tabela da RSSSF (8 clubes) e a matriz de resultados da Wikipédia, a 96: ficam os da lista
- **1993/94:** a tabela da RSSSF junta o Babil e a seleção sub-19 numa linha só ("Babil/Iraq U-19"); os jogos separam os dois
- **2002/03:** a RSSSF põe dois jogos do Al-Zawraa no mesmo dia (21/03/2003, rodadas 28 e 29); sem outra fonte, fica assim

### Identidade dos clubes

Regras em `coleta/irq-1/clubes_irq.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga iraquiana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem "SC"/"FC".
As grafias variam muito (Al-Zawraa, Zawraa, Al-Zawra'a, Al-Zawra´a; Al-Mina'a, Al-Minaa; Arbil, Erbil, Arbeel; Nafit,
Naft, Nafat), e a RSSSF põe a cidade entre parênteses de 2011/12 em diante: a chave tira o "Al-", os apóstrofos e a cidade.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/irq-1/wikipedia/clubes/, consulta de 22/12/2026) e pelas notas da
lista de campeões da RSSSF (rsssf/iraqchamp.html, "Some notes on team names"):
- troca de nome, o mesmo clube: Al-Quwa Al-Jawiya = Al-Tayaran (1968-1991); Al-Talaba = Al-Jami'a (até 1978; "founded
  1969 as Jami'at Baghdad"); Al-Shorta = Quwat Al-Emen Al-Dakhili (1983/84); Amanat Baghdad = Al-Amana = Al-Baladiyat
  ("merged with Al-Baladiyat SC in 1977"; RSSSF: "Baladiyat renamed Amana in 1977"); Al-Tijara = Al-Iktisad ("founded in
  1974 as Al-Iktisad"); Amanat Baghdad = Nadi Baghdad Al-Riyadhi da RSSSF ("on 5 August 2009, Al-Amana SC was renamed
  to Baghdad SC; in 2014, Baghdad SC renamed to Amanat Baghdad SC"); Kirkuk = Wahid Huzairan ("founded as Wahid Huzairan in 1977; in 1991 the club changed its name to
  Kirkuk"); Naft Al-Basra = Naft Al-Junoob ("Nafit Al-Janob" da RSSSF); Al-Naft = Nafit Baghdad;
- separados: Al-Rasheed (1983-1990) ≠ Al-Karkh ("in 1990 the club was dissolved and all its properties as well as its
  place in the top division were transferred to Al-Karkh SC": vaga transferida, outro clube; a RSSSF também conta os 3
  títulos do Al-Rasheed à parte); Al-Kahrabaa (2001, Ministério da Eletricidade) ≠ Al-Sina'at Al-Kahrabaiya ≠ Al-Sinaa;
  Naft Maysan (2003) ≠ Maysan; Babil (1960) ≠ Al-Hilla (1953); Al-Muwasalat (a fusão de 1974/75 do Al-Minaa com o
  Al-Bareed, desfeita em 1975, com artigo próprio) ≠ Al-Minaa; Salahaddin (Tikrit, 1975) ≠ o Salah-Al-Deen do exército
  de 1973; Al-Difaa Al-Jawi ≠ Al-Quwa Al-Jawiya;
- 1993/94: a linha "Babil/Iraq U-19" da tabela de confrontos: os jogos marcados com "*" são da seleção sub-19 do Iraque
  (que ocupava a vaga) e os outros, do Babil (fontes.py).
```

## 8. O que não deu para coletar

- **Fora do pacote:** a liga de Bagdá (1948 a 1973) e a liga dos institutos de 1973/74, a copa, a supercopa, o Umm Al-Maarik e os torneios, a 2ª divisão, as ligas do Curdistão e a repescagem.
- **Edições sem jogos:** 0 ().
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Parte 1 (as 41 temporadas de tabela única) pronta; a parte 2 (as 12 em fases: 1988/89, 2000/01, 2003/04 a 2010/11, 2014/15 e 2015/16) fica para depois, no mesmo pacote.
- Muitos jogos sem data (os que só a tabela de confrontos da RSSSF tem, de 1980/81 a 1999/00; os da matriz da Wikipédia em 1979/80, 1989/90 e 2011/12); 1974/75 sem as datas na RSSSF. Fonte que resolveria: o arquivo da IFA ou o kooora.com.
- 1991/92: os jogos da lista da RSSSF não fecham a tabela dela (22 pontos de erro em 8 clubes; a própria RSSSF avisa que o mando nem sempre segue a ordem); 1992/93: cinco clubes saíram depois da rodada 46 e os que entraram ficaram com a campanha deles (sem linha na classificação para os que saíram).
- Autores dos gols só nos jogos da RSSSF que os têm (poucos); sem cartões e estádio.

## 10. Arquivos e comandos

Código em `coleta/irq-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga iraquiana no ogol ("liga-iraquiana", id 2569) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga iraquiana para data/coleta/irq-1/rsssf/: a lista de campeões (iraqchamp.html) e uma |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/irq-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga iraquiana pela lista da RSSSF (data/coleta/irq-1/rsssf/iraqchamp.html, partes |
| `clubes_irq.py` | Identidade dos clubes da liga iraquiana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga iraquiana, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga iraquiana, já com o nome de exibição dos clubes (clubes_irq.py). A temporada é a |
| `importar.py` | Monta o pacote do Campeonato Iraquiano (irq-1) em data/coleta/irq-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga iraquiana (data/coleta/irq-1/rsssf/iraqNN.html até 2009 e iraqNNNN.html de 2010 em |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/irq-1.md) a partir do pacote e de data/coleta/irq-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/irq-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-irq-1/`.
- Pacote: `data/coleta/irq-1/pacote/`; relatório: `docs/coleta/irq-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/irq-1/baixar_ogol.py
python coleta/irq-1/baixar_rsssf.py
python coleta/irq-1/baixar_wikipedia.py
python coleta/irq-1/importar.py
python coleta/irq-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py irq-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

