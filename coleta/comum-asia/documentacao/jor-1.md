# Campeonato Jordaniano (`jor-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/jor-1/pacote/`, do código `coleta/jor-1/` e do relatório `docs/coleta/jor-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 74, de 1944 a 2025/26; 34 sem jogos.
- **Jogos:** 4016 (4016 com placar); **gols:** 10241; **gols com autor:** 1836 (18%); **cartões:** 0.
- **Clubes:** 40; **artilheiros:** 6 edições com artilheiro (9 linhas, com empates).
- **Classificação final:** 54 edições; **tabelas publicadas guardadas para conferência:** 528 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** liga nacional desde 1944 (Jordan League e, desde 2020, Jordanian Pro League); de 1944 a 1966 só os campeões

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 74. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A: de 1944 a 2025/26, as edições da lista de campeões da RSSSF; 2026/27, em andamento, fica de fora). Campeão: a lista da RSSSF (`jordchamp.html`); vice: o 2º da tabela. Só o campeão de 1944 a 1966 e em 1992/93 e 1994/95 (nenhuma fonte confiável tem a tabela); 1944 com os quatro participantes; 1993/94 com os dois primeiros (só jogos e pontos). Sem campeão: 1998 (abandonado), com a tabela do abandono. Títulos: Al-Faisaly de Amman 35, Al-Wehdat 17, Al-Ahli de Amman 8, Al-Jazeera de Amman 3, Al-Ramtha 3, Al-Hussein de Irbid 3, Shabab Al-Ordon 2, Jordan Club 1, Amman 1.

**Fontes:** RSSSF (`data/coleta/jor-1/rsssf/`, pasta `tablesj/`: uma página por temporada, com a tabela; a tabela de confrontos de 1980 a 1990; as rodadas com as datas e os autores de 1998 em diante); ogol (competição "liga-jordania", jogos de 2017/18 em diante, `data/coleta/jor-1/ogol/` e `data/cache/ogol-jor-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela de 1970 em diante e, em parte, a matriz de resultados; os artigos dos clubes, em `data/coleta/jor-1/wikipedia/`).

**Clubes:** 40, todos da Jordânia. Nome na grafia da Wikipédia em inglês, sem "SC"/"FC", com a cidade quando o nome é também de um clube de outro país (Al-Faisaly de Amman, Al-Ahli de Amman, Al-Jazeera de Amman, Al-Arabi de Irbid, Al-Hussein de Irbid...). Identidade pela regra D-29 a, pelos artigos dos clubes e pela RSSSF (motivos no `coleta/jor-1/clubes_jor.py`): Al-Wehdat = Al-Deffatain (1986-1989); Al-Ahli = Koban Club (1944); Ittihad Al-Ramtha = "Ramtha Union"; Al-Sarhan = Sama Al-Sarhan; a confirmar: Shabab Al-Ordon = Al-Qadisiya; separados: Moghayer Al-Sarhan ≠ Al-Sarhan, Al-Hussein ≠ Shabab Al-Hussein, Al-Ramtha ≠ Ittihad Al-Ramtha.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem placar dado fica de fora. Jogos: a RSSSF (as rodadas, com a data, e a tabela de confrontos, sem a data, juntas: o mesmo mando e o mesmo placar é o mesmo jogo; o resto da tabela de confrontos entra sem a data); o ogol em 2025/26 e para conferir; a matriz da Wikipédia em 2011/12 (sem jogos na RSSSF nem no ogol), sem a data. O desempate do título (1972, 1977, 1996/97, 2011/12) na fase "Desempate do título". Correções com prova em `coleta/jor-1/explicacoes.py`. Classificação: a tabela final da RSSSF (a da Wikipédia em 1996/97, quando a RSSSF só tem os pontos), com o campeão em cima; 2003/04 em fases (`parte2.py`). Pontos por vitória tirados da tabela. Rebaixado: o marcado na tabela. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 34.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 1984, 1998.
- **Edições sem tabela para conferir** (38): 1944, 1945, 1946, 1947, 1949, 1950, 1951, 1952, 1954, 1955, 1956, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997, 2010/11, 2011/12.
- **Edições com menos jogos que o esperado:** 2011/12 (131 de 132).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1940s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1950s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 7 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 2 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 984 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 278 | 71% | 0% | 71% | 0% | 0% | 0% | 53% | 0.0 |
| 2000s | 10 | 902 | 100% | 0% | 100% | 0% | 0% | 0% | 53% | 0.0 |
| 2010s | 9 | 1055 | 87% | 0% | 87% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 795 | 100% | 33% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1944: 4 clubes
- 1945 a 1966:  clubes
- 1970 a 1978: 6 clubes
- 1979: 8 clubes
- 1980 a 1983: 10 clubes
- 1984 a 1985: 12 clubes
- 1986 a 1991/92: 10 clubes
- 1992/93:  clubes
- 1993/94: 2 clubes
- 1994/95:  clubes
- 1995/96: 12 clubes
- 1996/97 a 1998: 10 clubes
- 1999: 12 clubes
- 2000 a 2008/09: 10 clubes
- 2009/10: 12 clubes
- 2010/11: 10 clubes
- 2011/12 a 2024/25: 12 clubes
- 2025/26: 10 clubes

**Pontos por vitória:**

- 1944 a 1966: 
- 1970 a 1991/92: 2
- 1992/93 a 1994/95: 
- 1995/96 a 2025/26: 3

**Nome oficial:**

- 1944 a 2018/19: Jordan League <ano>
- 2020/21 a 2025/26: Jordanian Pro League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1944: pontos corridos, 4 clubes (só a lista dos clubes e o campeão)
- 1945 a 1966: pontos corridos (sem a tabela: só o campeão)
- 1970 a 1971: pontos corridos, 6 clubes (sem jogos: só a tabela final)
- 1972: pontos corridos, 6 clubes (sem jogos: só a tabela final), com desempate do título
- 1973 a 1976: pontos corridos, 6 clubes (sem jogos: só a tabela final)
- 1977: pontos corridos, 6 clubes (sem jogos: só a tabela final), com desempate do título
- 1978: pontos corridos, 6 clubes (sem jogos: só a tabela final)
- 1979: pontos corridos, 8 clubes (sem jogos: só a tabela final)
- 1980 a 1983: pontos corridos, 10 clubes
- 1984 a 1985: pontos corridos, 12 clubes
- 1986 a 1990: pontos corridos, 10 clubes
- 1991/92: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1992/93: pontos corridos (sem a tabela: só o campeão)
- 1993/94: pontos corridos (só os dois primeiros, com os jogos e os pontos)
- 1994/95: pontos corridos (sem a tabela: só o campeão)
- 1995/96: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 1996/97: pontos corridos, 10 clubes (sem jogos: só a tabela final), com desempate do título
- 1997: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1998: pontos corridos, 10 clubes (abandonada)
- 1999: pontos corridos, 12 clubes
- 2000 a 2002/03: pontos corridos, 10 clubes
- 2003/04: primeira fase, grupo do título
- 2004/05 a 2008/09: pontos corridos, 10 clubes
- 2009/10: pontos corridos, 12 clubes
- 2010/11: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 2011/12: pontos corridos, 12 clubes, com desempate do título (jogos incompletos)
- 2012/13 a 2024/25: pontos corridos, 12 clubes
- 2025/26: pontos corridos, 10 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1972: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1977: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1996/97: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 2003/04: Primeira fase (liga); Grupo do título (liga)
- 2011/12: Liga (liga); Desempate do título (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 53 edições
- Wikipédia: 1 edições

**Observações das edições:**

- 1944: primeira temporada da liga (RSSSF: só os quatro participantes e o campeão)
- 1980: 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1981: 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1982: 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1983: 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data); Al-Hussein de Irbid: +2 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1984: os jogos da tabela de confrontos dão ao Al-Nasr 4-9-9, 27-34 e ao Ain Karem 6-7-9, 19-28, e a tabela da RSSSF, 5-8-9, 27-33 e 6-6-10, 18-28 (um dos jogos entre os dois, empatado na tabela de confrontos, vale vitória do Al-Nasr na tabela); sem outra fonte, ficam os jogos; 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1985: 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1986: 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1987: 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1988: 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1989: 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1990: 81 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1993/94: a RSSSF só tem os dois primeiros, com os jogos e os pontos (a tabela da Wikipédia, sem fonte, dá outra ordem: não entra)
- 1996/97: o título decidido no desempate (Al-Wehdat 1-1 Al-Faisaly, 4-2 nos pênaltis); a tabela da RSSSF só tem os pontos: os números são os da tabela da Wikipédia, que bate com os pontos da RSSSF; tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)
- 1997: Al-Hussein de Irbid: +2 ponto(s) na tabela (RSSSF; punição ou bônus)
- 1998: campeonato abandonado (RSSSF: "apparently abandoned"); a tabela no momento do abandono; a tabela da RSSSF dá 13 jogos ao Shabab Al-Hussein com 3-4-5 (12); os jogos dão 3-5-5; a Wikipédia, 12 jogos; sem campeão: campeonato abandonado (RSSSF: "apparently abandoned"); a classificação é a tabela no momento do abandono; Shabab Al-Ordon: -2 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2001: a página da RSSSF começa pelo "League Shield" de pré-temporada (fica fora); a liga é a "League Championship 2001"
- 2003/04: fase preliminar em turno único (10 clubes), depois o grupo do título (os 4 primeiros) e o do rebaixamento (os 4 últimos; a RSSSF não tem os resultados: "relegated: Al-Jazeera and Al-Yarmouk"); classificação: cada fase, da última para a primeira, pela posição no grupo e pelos pontos; os números somam as tabelas das fases de grupos (sem o mata-mata)
- 2008/09: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2011/12: jogos da matriz de resultados da Wikipédia (a RSSSF e o ogol não têm os jogos), sem a data
- 2013/14: 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2017/18: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2018/19: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020/21: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2021: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2022: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2023/24: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2025/26: três turnos (27 rodadas): cada par joga três vezes, um dos clubes duas em casa; o ogol põe o Al-Baqa'a em dois jogos em 31/10/2025 (o da 9ª rodada, adiado, e o da 10ª)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Al-Faisaly de Amman: 35
- Al-Wehdat: 17
- Al-Ahli de Amman: 8
- Al-Jazeera de Amman: 3
- Al-Ramtha: 3
- Al-Hussein de Irbid: 3
- Shabab Al-Ordon: 2
- Jordan Club: 1
- Amman: 1
- Sem campeão: 1998

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1944 | Al-Faisaly de Amman | — |
| 1945 | Al-Faisaly de Amman | — |
| 1946 | Jordan Club | — |
| 1947 | Al-Ahli de Amman | — |
| 1949 | Al-Ahli de Amman | — |
| 1950 | Al-Ahli de Amman | — |
| 1951 | Al-Ahli de Amman | — |
| 1952 | Al-Jazeera de Amman | — |
| 1954 | Al-Ahli de Amman | — |
| 1955 | Al-Jazeera de Amman | — |
| 1956 | Al-Jazeera de Amman | — |
| 1959 | Al-Faisaly de Amman | — |
| 1960 | Al-Faisaly de Amman | — |
| 1961 | Al-Faisaly de Amman | — |
| 1962 | Al-Faisaly de Amman | — |
| 1963 | Al-Faisaly de Amman | — |
| 1964 | Al-Faisaly de Amman | — |
| 1965 | Al-Faisaly de Amman | — |
| 1966 | Al-Faisaly de Amman | — |
| 1970 | Al-Faisaly de Amman | Al-Ahli de Amman |
| 1971 | Al-Faisaly de Amman | Al-Jazeera de Amman |
| 1972 | Al-Faisaly de Amman | Al-Jazeera de Amman |
| 1973 | Al-Faisaly de Amman | Al-Ahli de Amman |
| 1974 | Al-Faisaly de Amman | Al-Jazeera de Amman |
| 1975 | Al-Ahli de Amman | Al-Faisaly de Amman |
| 1976 | Al-Faisaly de Amman | Al-Hussein de Irbid |
| 1977 | Al-Faisaly de Amman | Al-Jeel |
| 1978 | Al-Ahli de Amman | Al-Ramtha |
| 1979 | Al-Ahli de Amman | Al-Hussein de Irbid |
| 1980 | Al-Wehdat | Al-Ramtha |
| 1981 | Al-Ramtha | Al-Faisaly de Amman |
| 1982 | Al-Ramtha | Al-Wehdat |
| 1983 | Al-Faisaly de Amman | Al-Wehdat |
| 1984 | Amman | Al-Faisaly de Amman |
| 1985 | Al-Faisaly de Amman | Al-Wehdat |
| 1986 | Al-Faisaly de Amman | Al-Wehdat |
| 1987 | Al-Wehdat | Al-Ramtha |
| 1988 | Al-Faisaly de Amman | Al-Ramtha |
| 1989 | Al-Faisaly de Amman | Al-Ramtha |
| 1990 | Al-Faisaly de Amman | Al-Hussein de Irbid |
| 1991/92 | Al-Wehdat | Al-Faisaly de Amman |
| 1992/93 | Al-Faisaly de Amman | — |
| 1993/94 | Al-Faisaly de Amman | Al-Ramtha |
| 1994/95 | Al-Wehdat | — |
| 1995/96 | Al-Wehdat | Al-Ramtha |
| 1996/97 | Al-Wehdat | Al-Faisaly de Amman |
| 1997 | Al-Wehdat | Al-Faisaly de Amman |
| 1998 | — | — |
| 1999 | Al-Faisaly de Amman | Al-Wehdat |
| 2000 | Al-Faisaly de Amman | Al-Wehdat |
| 2001 | Al-Faisaly de Amman | Al-Wehdat |
| 2002/03 | Al-Faisaly de Amman | Al-Wehdat |
| 2003/04 | Al-Faisaly de Amman | Al-Hussein de Irbid |
| 2004/05 | Al-Wehdat | Al-Hussein de Irbid |
| 2005/06 | Shabab Al-Ordon | Al-Faisaly de Amman |
| 2006/07 | Al-Wehdat | Al-Faisaly de Amman |
| 2007/08 | Al-Wehdat | Al-Faisaly de Amman |
| 2008/09 | Al-Wehdat | Shabab Al-Ordon |
| 2009/10 | Al-Faisaly de Amman | Al-Wehdat |
| 2010/11 | Al-Wehdat | Al-Faisaly de Amman |
| 2011/12 | Al-Faisaly de Amman | Al-Ramtha |
| 2012/13 | Shabab Al-Ordon | Al-Wehdat |
| 2013/14 | Al-Wehdat | Al-Faisaly de Amman |
| 2014/15 | Al-Wehdat | Al-Jazeera de Amman |
| 2015/16 | Al-Wehdat | Al-Faisaly de Amman |
| 2016/17 | Al-Faisaly de Amman | Al-Jazeera de Amman |
| 2017/18 | Al-Wehdat | Al-Jazeera de Amman |
| 2018/19 | Al-Faisaly de Amman | Al-Jazeera de Amman |
| 2020/21 | Al-Wehdat | Al-Jazeera de Amman |
| 2021 | Al-Ramtha | Al-Wehdat |
| 2022 | Al-Faisaly de Amman | Al-Wehdat |
| 2023/24 | Al-Hussein de Irbid | Al-Faisaly de Amman |
| 2024/25 | Al-Hussein de Irbid | Al-Wehdat |
| 2025/26 | Al-Hussein de Irbid | Al-Faisaly de Amman |

**Rebaixados marcados na classificação:** 84 em 44 edições (só onde a tabela publicada marca a queda); quem mais caiu: Al-Baqa'a (10), Al-Arabi de Irbid (5), Sahab (5), Kfarsoum (5), Al-Jalil (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1983: Al-Hussein de Irbid +2
- 1997: Al-Hussein de Irbid +2
- 1998: Shabab Al-Ordon -2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/jor-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **2003/04 · 1:** «Hussein Al-Alawna 54}» → «Hussein Al-Alawna 54]»: grupo do título, rodada 3: o colchete dos autores fechado com "}" engolia o jogo de baixo (Al-Wahadat 1-2 Al-Faysali)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 3)

- **1984:** os jogos da tabela de confrontos dão ao Al-Nasr 4-9-9, 27-34 e ao Ain Karem 6-7-9, 19-28, e a tabela da RSSSF, 5-8-9, 27-33 e 6-6-10, 18-28 (um dos jogos entre os dois, empatado na tabela de confrontos, vale vitória do Al-Nasr na tabela); sem outra fonte, ficam os jogos
- **1998:** a tabela da RSSSF dá 13 jogos ao Shabab Al-Hussein com 3-4-5 (12); os jogos dão 3-5-5; a Wikipédia, 12 jogos
- **2025/26:** três turnos (27 rodadas): cada par joga três vezes, um dos clubes duas em casa; o ogol põe o Al-Baqa'a em dois jogos em 31/10/2025 (o da 9ª rodada, adiado, e o da 10ª)

### Identidade dos clubes

Regras em `coleta/jor-1/clubes_jor.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga jordaniana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome do clube na grafia da Wikipédia em inglês, sem "SC"/"FC"; com a cidade quando o nome já é de um
clube de outro país (Al-Faisaly de Amman, Al-Ahli de Amman, Al-Jazeera de Amman, Al-Arabi de Irbid, Al-Hussein de Irbid,
Al-Nasr de Amman, Al-Shabab de Amman, Al-Yarmouk de Amman, Homenetmen de Amman). As grafias variam (Al-Faysali,
Faysali, Al-Faisaly; Al-Wahdat, Wahadat, Al-Wehdat; Al-Buq'aa, Baqa'a): a chave tira o "Al-", os apóstrofos e a cidade.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/jor-1/wikipedia/clubes/, consulta de 22/12/2026), pelas tabelas
"Teams" dos artigos das temporadas e pela lista de campeões da RSSSF (rsssf/jordchamp.html):
- troca de nome, o mesmo clube: Al-Wehdat = Al-Deffatain (1986-1989; RSSSF: "Al-Wahdat [includes Al-Deffatain]";
  Wikipédia: "Al-Wehdat (Al-Deffatain)"); Al-Ahli = Koban Club (1944, RSSSF: "later called Al-Ahli"); Jordan Club = Al-Urdun
  (1944; o campeão "Jordan" de 1946); Ittihad Al-Ramtha = "Ramtha Union" (2002/03); Al-Karmel = Al-Karmal (1988-1997 e
  2009/10, o mesmo artigo); Al-Jalil = Al-Jaleel; Al-Sarhan = "Sama Al-Sarhan" ("also known as Sama Al-Sarhan");
  Shabab Al-Aqaba = "Al-Aqaba" da RSSSF; Al-Fuheis = "Al-Fahis" (2000); Al-Russeifa = "Al-Rusayfi" (1995/96);
- a confirmar: Shabab Al-Ordon = Al-Qadisiya ("established in 2002, but originated from its club Al-Qadisiyah"; a RSSSF
  conta os títulos sob um só nome, "Shabab Al-Ordon Al-Qadisiya", e o clube guarda o "Al-Qadisiya" no nome oficial);
- separados: Moghayer Al-Sarhan ≠ Al-Sarhan (dois artigos); Al-Hussein (Irbid) ≠ Shabab Al-Hussein (Amman) ≠ Al-Sheikh
  Hussein; Al-Ramtha ≠ Ittihad Al-Ramtha; Al-Shabab (1970-1971) ≠ Shabab Al-Hussein ≠ Shabab Al-Ordon.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a copa, a supercopa, o Shield (o "League Shield" de pré-temporada, 2001), a 2ª e a 3ª divisão; os anos sem liga (1948, 1953, 1957, 1958, 1967 a 1969 e 2019/20).
- **Edições sem jogos:** 34 (1944, 1945, 1946, 1947, 1949, 1950, 1951, 1952, 1954, 1955, 1956, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1970, 1971, 1973, 1974, 1975, 1976, 1978, 1979, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1997, 2010/11).
- **Edições sem jogos** (34): 1944, 1945, 1946, 1947, 1949, 1950, 1951, 1952, 1954, 1955, 1956, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1970, 1971, 1973, 1974, 1975, 1976, 1978, 1979, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1997, 2010/11.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Só o campeão de 1944 a 1966 (nenhuma fonte tem as tabelas) e em 1992/93 e 1994/95 (as tabelas da Wikipédia estão sem fonte e a de 1993/94 contradiz a RSSSF); 1993/94 só com os dois primeiros; 1970 a 1979, 1991/92, 1995/96, 1996/97, 1997 e 2010/11 só com a tabela (sem os jogos). Fonte que resolveria: o arquivo da federação jordaniana (JFA) ou o kooora.com.
- Jogos de 1980 a 1990 sem data (só a tabela de confrontos da RSSSF); 2011/12 da matriz da Wikipédia, sem data e com 2 jogos a menos; 2012/13, a rodada 15 sem data (a RSSSF repete a da 14).
- Identidade a confirmar: Shabab Al-Ordon = Al-Qadisiya (o clube é de 2002, "originated from" o Al-Qadisiya; a RSSSF conta os dois títulos sob um só nome); pares com o mesmo mando nos dois jogos em 1998 a 2006/07 (como na RSSSF).
- Diferenças da tabela da RSSSF com os jogos dela (1984: Al-Nasr e Ain Karem; 1998: Shabab Al-Hussein, 13 jogos com 3-4-5), sem outra fonte.

## 10. Arquivos e comandos

Código em `coleta/jor-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga jordaniana no ogol ("liga-jordania", id 592; as edições de 2017/18 em |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga jordaniana para data/coleta/jor-1/rsssf/: a lista de campeões (jordchamp.html) e as |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/jor-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga jordaniana pela lista da RSSSF (data/coleta/jor-1/rsssf/jordchamp.html: "1944 |
| `clubes_jor.py` | Identidade dos clubes da liga jordaniana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga jordaniana, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga jordaniana, já com o nome de exibição dos clubes (clubes_jor.py). A temporada é |
| `importar.py` | Monta o pacote do Campeonato Jordaniano (jor-1) em data/coleta/jor-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga jordaniana (data/coleta/jor-1/rsssf/, pasta tablesj/ da RSSSF; a temporada de cada |
| `parte2.py` | Temporadas da liga jordaniana em fases (2003/04: a fase preliminar em turno único, depois o grupo do título e o do |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/jor-1.md) a partir do pacote e de data/coleta/jor-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/jor-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-jor-1/`.
- Pacote: `data/coleta/jor-1/pacote/`; relatório: `docs/coleta/jor-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/jor-1/baixar_ogol.py
python coleta/jor-1/baixar_rsssf.py
python coleta/jor-1/baixar_wikipedia.py
python coleta/jor-1/importar.py
python coleta/jor-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py jor-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

