# Campeonato Senegalês (`sen-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/sen-1/pacote/`, do código `coleta/sen-1/` e do relatório `docs/coleta/sen-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 64, de 1959/60 a 2025/26; 28 sem jogos.
- **Jogos:** 6232 (5971 com placar); **gols:** 10042; **gols com autor:** 331 (3%); **cartões:** 0.
- **Clubes:** 60; **artilheiros:** 11 edições com artilheiro (12 linhas, com empates).
- **Classificação final:** 63 edições; **tabelas publicadas guardadas para conferência:** 571 linhas.
- **No banco:** sim; **último commit do pacote:** e7c6e0946.
- **Observação da competição:** Campeonato nacional do Senegal desde a independência, de 1959/60 a 2025/26, como a lista de campeões da RSSSF (Division 1, Ligue 1): 62 campeões, e 1965 (título não atribuído) e 2019/20 (abandonado, covid-19) sem campeão. Sem o campeonato de antes da independência (1955/56 a 1958/59); 1961 a 1963 não tiveram campeonato.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Senegal (sen-1): de 1959/60 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde a independência, como a lista da RSSSF (tabless/senechamp.html, "since independence"): 62
títulos, de 1959/60 ("1960") a 2025/26. Decisões do Guilherme (16/12, opção A nas duas):
- o campeonato de antes da independência (1955/56 a 1958/59, "before independence") fica de fora, como na Guiné;
- 1965 ("not awarded") e 2019/20 ("abandoned", covid-19) entram como edições sem campeão: 64 edições.
1961 a 1963 ("not disputed") não são edição. 1966: a RSSSF dá a Saint-Louisienne ("some sources list Olympique (Thiès) as
1966 champions", como a Wikipédia en): vale a RSSSF, com a nota (como a D-44 e a gui-1). Ficam de fora a 2026/27 (em
andamento), as copas e as divisões de baixo.

Temporadas como as páginas da RSSSF (ano civil ou duas metades, como a página do ano); a lista usa o ano do fim: o
"1960" é a 1959/60, o "1989" a 1988/89, o "2001" a 2000/01 ... o "2026" a 2025/26 (ROTULO_LISTA).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão
  ("Championnat National de 1ère Division", "Championnat Professionnel Ligue 1", "Ligue 1"; as páginas de 2010 em diante
  repetem o título no índice do topo); linha final None: a copa ou outra divisão (FIM_PADRAO).
- o ogol (Ligue 1) tem os jogos de 2010/11 a 2025/26: a base dos jogos de 2010/11 e 2011/12 (a RSSSF só traz a tabela
  e poucos jogos) e a 2ª fonte (data e placar) dos outros anos, casado em outras_fontes.
Pontos: 3-2-1 em 1959/60 (a página: "3-2-1 points system"); 2-1-0 de 1964 a 1991/92 (as tabelas de 1981, 1990/91 e
1991/92 contam assim: ASEC Ndiambour 14-13-3 = 41 em 1991/92; a Wikipédia fr 1991-1992: "Victoire : 2 points", SEN1-003);
3-1-0 desde 1992/93 (a fr 1992-1993: "Victoire : 3 points").

Decisões da revisão (docs/revisao/decisoes-guilherme.md): D-149 A (SEN1-D1, escopo confirmado como está, com a nota de
1962 na observação de 1964); a temporada entre a 1988/89 e a 1990/91 é a "1989/90" (a lista diz "1990"; SEN1-016).
```

**Edições:** 64, de 1959/60 a 2025/26, como a lista de campeões da RSSSF (`senechamp.html`, "since independence"): 62 campeões, e 1965 e 2019/20 sem campeão. Temporadas como as páginas (ano civil ou duas metades); a lista usa o ano do fim (o "1960" é a 1959/60, o "2001" a 2000/01 ... o "2026" a 2025/26). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Fontes:** RSSSF (lista de campeões, com o vice em três anos; páginas de 1959/60, 1981, 1982, 1984 e de cada temporada de 1988/89 em diante, fora 1990: até 1999 jogos e tabelas incompletos; a temporada inteira de 2000 em diante, fora 2010/11 e 2011/12); ogol (Ligue 1: os jogos de 2010/11 a 2025/26, para conferir data e placar, e a base dos jogos de 2010/11 e 2011/12, em que a RSSSF só traz a tabela); Wikipédia em inglês (lista de campeões, que copia a da RSSSF; artilheiros) e as tabelas dos artigos de temporada em inglês e em francês (3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/sen-1/clubes_sen.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 24.
- **Edições com alguma tabela divergente** (5; motivo no relatório, na edição): 1995, 2000, 2005, 2006/07, 2010/11.
- **Edições sem tabela para conferir** (35): 1959/60, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1996, 1997, 1998.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1950s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 6 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 11 | 54 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 982 | 79% | 0% | 100% | 0% | 0% | 0% | 1% | 0.0 |
| 2000s | 10 | 2024 | 100% | 0% | 100% | 0% | 0% | 0% | 7% | 0.0 |
| 2010s | 11 | 1962 | 100% | 0% | 98% | 0% | 0% | 0% | 3% | 0.0 |
| 2020s | 6 | 1210 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1959/60 a 1964: 1 clubes
- 1965: 0 clubes
- 1966 a 1970: 1 clubes
- 1971: 2 clubes
- 1972 a 1978: 1 clubes
- 1979: 2 clubes
- 1980: 1 clubes
- 1981: 14 clubes
- 1982: 2 clubes
- 1983: 1 clubes
- 1984: 14 clubes
- 1985 a 1988: 1 clubes
- 1988/89: 16 clubes
- 1989/90: 2 clubes
- 1990/91 a 1991/92: 16 clubes
- 1992/93: 15 clubes
- 1993/94: 20 clubes
- 1995: 18 clubes
- 1996: 16 clubes
- 1997 a 1999: 14 clubes
- 2000: 12 clubes
- 2000/01 a 2002/03: 14 clubes
- 2003/04: 20 clubes
- 2005 a 2006/07: 18 clubes
- 2008: 20 clubes
- 2009 a 2010: 18 clubes
- 2010/11 a 2013: 16 clubes
- 2013/14 a 2016/17: 14 clubes
- 2017/18: 15 clubes
- 2018/19 a 2023/24: 14 clubes
- 2024/25 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1959/60: 3
- 1964 a 1991/92: 2
- 1992/93 a 2025/26: 3

**Nome oficial:**

- 1959/60 a 2008: Division 1
- 2009 a 2025/26: Ligue 1

**Formato** (fases na ordem, do edicoes.csv):

- 1959/60 a 1964: sem jogos (só o campeão)
- 1965: temporada não terminada
- 1966 a 1970: sem jogos (só o campeão)
- 1971: sem jogos (só o campeão e o vice)
- 1972 a 1978: sem jogos (só o campeão)
- 1979: sem jogos (só o campeão e o vice)
- 1980: sem jogos (só o campeão)
- 1981: sem jogos (só a tabela final)
- 1982: sem jogos (só a classificação incompleta)
- 1983: sem jogos (só o campeão)
- 1984: sem jogos (só a classificação incompleta)
- 1985 a 1988: sem jogos (só o campeão)
- 1988/89: jogos incompletos (só os resultados que a página traz)
- 1989/90: sem jogos (só o campeão e o vice)
- 1990/91: sem jogos (só a tabela final)
- 1991/92 a 1993/94: jogos incompletos (só os resultados que a página traz)
- 1995: 2 grupos + mata-mata
- 1996 a 1998: jogos incompletos (só os resultados que a página traz)
- 1999 a 2005: pontos corridos
- 2006 a 2006/07: 2 grupos + fase final
- 2008: 2 grupos + jogos de classificação + mata-mata
- 2009 a 2010: 2 grupos + mata-mata
- 2010/11: pontos corridos
- 2011/12: 2 grupos + fase final
- 2013 a 2018/19: pontos corridos
- 2019/20: temporada não terminada
- 2021 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1993/94: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 1995: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 1996: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2006: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2006/07: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2008: Primeira fase (grupos, 2 grupos); Jogos de classificação (liga); Final (mata_mata, jogo_unico)
- 2009: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2010: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2011/12: Primeira fase (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 40 edições
- lista de campeões da RSSSF: 23 edições

**Observações das edições:**

- 1959/60: a RSSSF só traz o campeão e uma tabela depois da 5ª rodada (3-2-1 pontos); pontos 3-2-1 (vitória, empate, derrota)
- 1964: a RSSSF só traz o campeão; "some sources list US Rail (Thiès) as 1962 champions but omit the 1964 title of Olympique (Thiès)" (a Wikipédia fr e o transfermarkt dão o US Rail campeão de 1962): vale a RSSSF (D-149 A)
- 1965: título não atribuído ("not awarded"), sem campeão; a RSSSF só diz que o título não foi atribuído (decisão do Guilherme, 16/12/2026, confirmada na D-149 A: entra sem campeão)
- 1966: a RSSSF só traz o campeão; "some sources list Olympique (Thiès) as 1966 champions" (a Wikipédia en também): vale a RSSSF (decisão do Guilherme, 16/12/2026, como a D-44)
- 1967: a RSSSF só traz o campeão
- 1968: a RSSSF só traz o campeão, com o nome Foyer France Sénégal (o ASC Jaraaf nasceu em 1969 da fusão do Foyer France com os Espoirs de Dakar, de quem é o herdeiro: "ASC Jaraaf (Dakar) [includes Foyer France]")
- 1969: a RSSSF só traz o campeão
- 1970: a RSSSF só traz o campeão
- 1971: a RSSSF só traz o campeão
- 1972: a RSSSF só traz o campeão
- 1973: a RSSSF só traz o campeão
- 1974: a RSSSF só traz o campeão
- 1975: a RSSSF só traz o campeão
- 1976: a RSSSF só traz o campeão
- 1977: a RSSSF só traz o campeão
- 1978: a RSSSF só traz o campeão
- 1979: a RSSSF só traz o campeão (com o nome ASF Police) e o vice
- 1980: a RSSSF só traz o campeão
- 1981: a RSSSF só traz a tabela final
- 1982: a RSSSF só traz os dois primeiros da tabela final
- 1983: a RSSSF só traz o campeão
- 1984: a RSSSF só traz a tabela final com os pontos (os números completos só do campeão)
- 1985: a RSSSF só traz o campeão
- 1986: a RSSSF só traz o campeão
- 1987: a RSSSF só traz o campeão
- 1988: a RSSSF só traz o campeão; a lista diz "1988": provavelmente a temporada 1987/88 (sem fonte que diga; a 1988/89 é a seguinte)
- 1988/89: a página começa na 10ª rodada; a classificação é a tabela final, só com os pontos
- 1989/90: a RSSSF só traz o campeão e o vice; a lista diz "1990": é a temporada entre a 1988/89 e a 1990/91, que as páginas dão em duas metades
- 1990/91: a RSSSF só traz a tabela final
- 1991/92: muitos jogos sem os gols ("missing goals for various matches"); a classificação é a tabela final reportada
- 1992/93: a classificação é a tabela final, só com os jogos e os pontos; o Dial Diop SC foi desclassificado depois de dois W.O., com os jogos anulados; não houve rebaixamento
- 1993/94: dois grupos de 10 e a final entre os vencedores (Ndiambour 0-0 Rail, 4-3 nos pênaltis); a página só traz a 1ª rodada e a final ("No more data"): a classificação é incompleta, só o campeão, o vice e os 4 rebaixados (2 de cada grupo, na ordem da página)
- 1996: dois grupos de 8 e a final entre os vencedores (Sonacos 3-0 e 0-1 ASC La Linguère); a página traz as tabelas depois da 13ª rodada (a 14ª sem resultados) e a fase final sem as semifinais
- 1997: a classificação é a tabela final, só com os jogos e os pontos
- 1998: a classificação é a tabela final "reportada", só com os jogos e os pontos; o ASC La Linguère e a ESO (US Ouakam) caíram (o protesto da Linguère foi recusado depois do fim da temporada)
- 2002/03: sem rebaixamento: depois da polêmica da queda da ASC Police (pelo jogo da 26ª rodada dado fora de campo), a federação passou a liga para 20 clubes e subiram 6 da 2ª divisão
- 2006: o CSS Richard-Toll caiu: a página diz que ele terminou em 9º do grupo A com 14 pontos ("source of error not clear"), embora a tabela dê 17 pontos e o 7º lugar; o ASEC Ndiambour, 9º da tabela, ficou
- 2006/07: 8 clubes foram excluídos de todas as competições nacionais no meio da temporada (ASC Jaraaf, ASC Jeanne d'Arc, Port Autonome, DUC, ASC Yakaar, Renaissance de Dakar, US Gorée e ASC HLM; Jaraaf, Port, DUC e Yakaar rebaixados pela comissão disciplinar): ficam na classificação dos grupos, sem a marca, porque todos voltam em 2008
- 2009: a página diz que, "apparently", o CSS Richard-Toll ganhou depois um jogo fora de campo e terminou em 2º do grupo A; a classificação fica com a tabela da página (4º do grupo)
- 2014/15: título no confronto direto: AS Douanes e ASC Niary Tally terminaram com 43 pontos, e os Douanes ganharam no confronto direto, com os mesmos 3 pontos e mais gols (6-4)
- 2016/17: a ASC La Linguère (13ª) escapou da queda porque o US Ouakam foi rebaixado como punição pelos incidentes da final da Copa da Liga de 2017 (8 mortos); o Ouakam foi readmitido depois, no recurso à CAS, e jogou a 2017/18
- 2017/18: 15 clubes: o US Ouakam, rebaixado à força em 2016/17, foi readmitido no recurso à CAS (a página dá a notícia depois da 8ª rodada)
- 2019/20: campeonato abandonado (covid-19), sem campeão

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- ASC Jaraaf: 13
- ASC Jeanne d'Arc: 10
- AS Douanes de Dakar: 6
- US Gorée: 4
- Sonacos: 4
- ASFA: 3
- Port Autonome: 3
- ASEC Ndiambour: 3
- Génération Foot: 3
- Teungueth FC: 3
- Casa Sports: 2
- Olympique de Thiès: 1
- Saint-Louisienne: 1
- Espoir de Saint-Louis: 1
- ASC Police de Dakar: 1
- ASC La Linguère: 1
- US Ouakam: 1
- Diambars: 1
- AS Pikine: 1
- Sem campeão: 1965, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1959/60 | ASC Jeanne d'Arc | — |
| 1964 | Olympique de Thiès | — |
| 1965 | — | — |
| 1966 | Saint-Louisienne | — |
| 1967 | Espoir de Saint-Louis | — |
| 1968 | ASC Jaraaf | — |
| 1969 | ASC Jeanne d'Arc | — |
| 1970 | ASC Jaraaf | — |
| 1971 | ASFA | ASC Jaraaf |
| 1972 | ASFA | — |
| 1973 | ASC Jeanne d'Arc | — |
| 1974 | ASFA | — |
| 1975 | ASC Jaraaf | — |
| 1976 | ASC Jaraaf | — |
| 1977 | ASC Jaraaf | — |
| 1978 | US Gorée | — |
| 1979 | ASC Police de Dakar | ASC Jaraaf |
| 1980 | Sonacos | — |
| 1981 | US Gorée | Sonacos |
| 1982 | ASC Jaraaf | Sonacos |
| 1983 | Sonacos | — |
| 1984 | US Gorée | Casa Sports |
| 1985 | ASC Jeanne d'Arc | — |
| 1986 | ASC Jeanne d'Arc | — |
| 1987 | Sonacos | — |
| 1988 | ASC Jeanne d'Arc | — |
| 1988/89 | ASC Jaraaf | ETICS de Mboro |
| 1989/90 | Port Autonome | ETICS de Mboro |
| 1990/91 | Port Autonome | ASEC Ndiambour |
| 1991/92 | ASEC Ndiambour | ASC Jeanne d'Arc |
| 1992/93 | AS Douanes de Dakar | ASC Jaraaf |
| 1993/94 | ASEC Ndiambour | US Rail |
| 1995 | ASC Jaraaf | US Ouakam |
| 1996 | Sonacos | ASC La Linguère |
| 1997 | AS Douanes de Dakar | ASC Jeanne d'Arc |
| 1998 | ASEC Ndiambour | ASC Jaraaf |
| 1999 | ASC Jeanne d'Arc | ASEC Ndiambour |
| 2000 | ASC Jaraaf | Port Autonome |
| 2000/01 | ASC Jeanne d'Arc | ASEC Ndiambour |
| 2001/02 | ASC Jeanne d'Arc | Sonacos |
| 2002/03 | ASC Jeanne d'Arc | ASC Jaraaf |
| 2003/04 | ASC Jaraaf | AS Douanes de Dakar |
| 2005 | Port Autonome | ASC Jaraaf |
| 2006 | AS Douanes de Dakar | ASC Jaraaf |
| 2006/07 | AS Douanes de Dakar | ASC Saloum |
| 2008 | AS Douanes de Dakar | Casa Sports |
| 2009 | ASC La Linguère | Casa Sports |
| 2010 | ASC Jaraaf | ASC Niary Tally |
| 2010/11 | US Ouakam | ASC Jaraaf |
| 2011/12 | Casa Sports | Diambars |
| 2013 | Diambars | Olympique de Ngor |
| 2013/14 | AS Pikine | ASC Jaraaf |
| 2014/15 | AS Douanes de Dakar | ASC Niary Tally |
| 2015/16 | US Gorée | ASC Jaraaf |
| 2016/17 | Génération Foot | Guédiawaye FC |
| 2017/18 | ASC Jaraaf | Génération Foot |
| 2018/19 | Génération Foot | ASC Jaraaf |
| 2019/20 | — | — |
| 2021 | Teungueth FC | Diambars |
| 2021/22 | Casa Sports | ASC Jaraaf |
| 2022/23 | Génération Foot | Casa Sports |
| 2023/24 | Teungueth FC | ASC Jaraaf |
| 2024/25 | ASC Jaraaf | US Gorée |
| 2025/26 | Teungueth FC | AJEL de Rufisque |

**Rebaixados marcados na classificação:** 79 em 33 edições (só onde a tabela publicada marca a queda); quem mais caiu: Sonacos (5), US Gorée (5), AS Pikine (4), Stade de Mbour (4), ETICS de Mboro (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1981: ASC Jeanne d'Arc +1
- 1981: ASC Mbosse +1
- 2005: ASC Jeanne d'Arc -2
- 2025/26: Stade de Mbour -2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sen-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 12)

- **sene08 · 514:** «Doaunes» → «Douanes»: final do título (AS Douanes 2-1 Casa Sport): "Doaunes" é erro de digitação (a escalação de baixo: "AS Douanes"); sem a troca a final ficava de fora
- **sene96 · 224:** «13  3  6  5   3-7  15» → «13  3  6  4   3-7  15»: ETICS na tabela do grupo B: 13 jogos, mas 3 vitórias, 6 empates e 5 derrotas somam 14; os 15 pontos fecham com 3 vitórias e 6 empates: as derrotas são 4 (sem a troca a linha não era lida)
- **sene99 · 239:** «Ndiambour 0-2» → «Niayes    0-2»: rodada 24 (05/09/1999): "Ndiambour 0-2 Gorée" é o ASC Niayes (o Ndiambour joga a outra linha da rodada, Sonacos 3-0 Ndiambour, e o Niayes ficava sem jogo); com o Niayes, Ndiambour (26 13-7-6 27-15) e Niayes (26 7-12-7 19-21) fecham com as tabelas da RSSSF e da Wikipédia fr
- **sene09 · 267:** «[Jun 13]» → «[Jul 13]»: rodada 10 do grupo B (11 a 14/07/2009): "[Jun 13]" é erro de digitação de Jul 13 (o ASC Jeanne d'Arc já joga em 13/06, na rodada 7); sem 3ª fonte (SEN1-008)
- **sene2013 · 354:** «Niary Tally          2-1 Jaraaf» → «Jaraaf               1-2 Niary Tally»: rodada 24 (10/07/2013): a página repete o mando da rodada 7 (Niary Tally 1-2 Jaraaf, 24/02); o ogol (jogo 10227243) e o Soccerway dão ASC Jaraaf 1-2 Niary Tally (SEN1-009)
- **sene08 · 228:** «[date? - between Aug 12 and 22]» → «[date?]»: cabeçalho de data desconhecida ("date? - between Aug 12 and 22") do Guédiawaye x CNEPS: o texto ia para os autores do jogo de cima e a data de cima ficava no de baixo; o "entre 12 e 22/08" vai na observação do jogo
- **sene03 · 309:** «originally» → «originally 1-1; Port contested the eligibility of René Charles Ndiaye, formerly known as Jean René Charles Ndiaye; as the license showing that name is unavailable, Douanes will appeal]»: nota do AS Douanes x Port Autonome em duas colunas: inteira na linha do jogo
- **sene03 · 310:** «1-1; Port contested the eligibility» → «»: resto da nota do Douanes x Port (vai na linha do jogo)
- **sene03 · 311:** «of René Charles Ndiaye, formerly» → «»: resto da nota do Douanes x Port (vai na linha do jogo)
- **sene03 · 312:** «known as Jean René Charles Ndiaye;» → «»: resto da nota do Douanes x Port (vai na linha do jogo)
- **sene03 · 313:** «as the license showing that name is» → «»: resto da nota do Douanes x Port (vai na linha do jogo)
- **sene03 · 314:** «unavailable, Douanes will appeal]» → «»: resto da nota do Douanes x Port (vai na linha do jogo)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 3)

- **1993/94 · sene94:69:** [data = None] a página não dá a data da final ("Championship Final", sem data); ficava com a da 1ª rodada, 19/12/1993 (SEN1-007)
- **2008 · sene08:229:** [nota = 1-2?; data desconhecida, entre 12 e 22/08/2008 (a página: "date? - between Aug 12 and 22")] data desconhecida ("date? - between Aug 12 and 22"): sem data, com a nota (SEN1-007)
- **2025/26 · sene2026:102:** [oficial = None] "initially awarded 0-2; on appeal the original result stood": vale o 1-2 de campo (a tabela da página fecha com ele: Guédiawaye 29 gols pró, Sonacos 39 contra); SEN1-005

### Divergências entre fontes já explicadas (`EXPLICACOES`, 4)

- **2013:** com o Touré Kunda no mesmo clube do Mbour Petite Côte (D-152 A), os jogos dele casam com o ogol (que já usa o nome de hoje); o placar diferente do DUC x Mbour Petite Côte (RSSSF 1-0, ogol 2-1) fica com a RSSSF, cuja tabela final fecha com os jogos
- **2006/07:** 9 jogos com derrota por 0-2 para os dois clubes ("both 0-2 awarded", os dois não foram): entram sem placar, como derrota dos dois; a tabela da página conta os 2 gols sofridos de cada lado, e por isso os gols sofridos de ASC Jeanne d'Arc, ASC HLM, ASC Jaraaf, US Gorée, DUC, Renaissance de Dakar e ASC Yakaar ficam abaixo da tabela; 8 clubes foram excluídos de todas as competições nacionais (ficam na classificação dos grupos) e jogaram o "Tournoi du CCPC", fora do pacote
- **2010/11:** os jogos vêm do ogol (a página da RSSSF só traz a tabela final); diferenças de 1 gol entre as duas fontes em vários clubes (a tabela da Wikipédia confirma ora uma, ora a outra)
- **2011/12:** os jogos vêm do ogol (a página da RSSSF só traz as tabelas): os 12 jogos da fase final ("Championship Playoff") estão nas rodadas 1 a 6 do ogol, depois do fim dos grupos (20/05/2012), e vão para a fase final pela data; o ogol dá o nome de hoje ("Mbour Petite Cote") ao Touré Kunda, que é o mesmo clube (D-152 A)

### Identidade dos clubes

Regras em `coleta/sen-1/clubes_sen.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Senegal: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome de hoje ou o mais usado pela RSSSF recente ("ASC Jaraaf", "Casa Sports", "US Gorée");
- as páginas abreviam os nomes nas rodadas ("Port", "Rail", "Douane", "Diaraf", "Jne d'Arc", "GFC", "USO"): cada grafia
  na regra do clube;
- o mesmo clube com outro nome é um só (decisão D-29 a), pela lista de títulos e pelas notas das páginas da RSSSF:
  ASC Jaraaf = ASC Diaraf = Foyer France ("ASC Jaraaf (Dakar) [includes Foyer France]"); Sonacos = Suneor ("ASC SONACOS
  changed name to SUNEOR", 2006/07); Port Autonome = UCST Port Autonome; Guédiawaye FC = GFC
  ("Guédiawaye Football Club (Gfc)", 2006/07) = Grand Yoff FC ("Guédiawaye FC changed name to Grand Yoff FC", 2006/07);
  US Ouakam = ESO ("US = Union Sportive; club formerly known as ESO",
  2002/03: a Entente Sotrac-Ouakam, de 1995, voltou ao nome do Ouakam); CSS = Assur ("CSS were renamed Assur", 2013);
  ASC Police = ASF Police = AS Police; ASFA = AS Forces Armées;
- nomes que já existiam no banco levam a cidade: "AS Douanes de Dakar" e "ASC Police de Dakar" (os da Mauritânia estão
  na mtn-1);
- decisões da revisão (docs/revisao/decisoes-guilherme.md):
  - D-150 C (SEN1-D2): o Sonacos de 1992/93 em diante continua o SEIB Diourbel (RSSSF "Sonacos (Diourbel) [includes
    SEIB; now called Suneor]"; Wikipédia fr "1941-1991 : SEIB Diourbel; 1991-2006 : Sonacos; 2006- Suneor"): um clube
    "Sonacos", com "SEIB" como nome da época até 1990/91 (4 títulos); o SONACOS que jogou a 1988/89 ao lado do SEIB é
    outro clube, à parte ("Sonacos (1988)");
  - D-151 A (SEN1-D3): ASC Niayes (Pikine) = AS Pikine (Wikipédia fr: "En 2006 ... le club change de nom, est prend
    celui de l'AS Pikine"): um clube "AS Pikine", com "ASC Niayes" / "ASC Niayes-Pikine" como nome da época até 2006
    (o ETICS de Mboro, que em 2023 virou "Niayes FC", é outro clube);
  - D-152 A (SEN1-D4): Touré Kunda = Mbour Petite Côte ("merger between Touré Kunda and several other clubs in Mbour":
    o Touré Kunda absorveu clubes das divisões de baixo, ficou com a vaga e com a data de fundação): um clube "Mbour
    Petite Côte", com "Touré Kunda" como nome da época até 2013/14;
- ficaram separados (sem fonte que os junte): Espoir de Saint-Louis (campeão de 1967) e ASC La Linguère; Olympique de
  Thiès e US Rail; SOTRAC e US Ouakam (a fusão de 1995); Renaissance de Dakar e Renaissance Sportive de Yoff (os dois
  na mesma tabela de 2010/11); Stade de Mbour e Mbour Petite Côte; "Le Luqator de Mbour" (8º em 1984; a Wikipédia fr põe
  o Stade de Mbour nesse lugar, mas sem 2ª fonte não se junta: SEN1-019);

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** o campeonato de antes da independência, 1961 a 1963 (sem campeonato), a 2026/27 (em andamento), as copas e as divisões de baixo.
- **Edições sem jogos** (28): 1959/60, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989/90, 1990/91.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1959/60 a 1988: quase só o campeão (a RSSSF não tem página da maioria dos anos; 1981 com a tabela final, 1982 e 1984 com o topo ou os pontos; 1971, 1979 e 1990 com o vice na lista). Fonte que resolveria: o arquivo da FSF ou a imprensa de Dakar (Le Soleil).
- 1988/89 a 1998: jogos incompletos (rodadas que faltam, jogos só com o vencedor, tabelas sem alguns gols); 1988/89, 1992/93, 1997 e 1998 com a classificação só com os pontos. 2010/11 e 2011/12: os jogos vêm do ogol (a RSSSF só traz as tabelas).
- Decisões do Guilherme (16/12, opção A nas duas): antes da independência fora; 1965 (not awarded) e 2019/20 (abandonado) sem campeão. 1966: vale a RSSSF (Saint-Louisienne), a Wikipédia dá o Olympique de Thiès (como a D-44). A lista de campeões da Wikipédia en copia a da RSSSF.
- Divergências que ficam (sem terceira fonte): 1995, 1999, 2000, 2005, 2010/11, 2023/24 e 2025/26 (1 a 2 gols); 2006/07: os 9 jogos com 0-2 para os dois (a tabela conta os gols). Artilheiros só nas 4 temporadas com duas fontes (COD1-009); autores dos gols em parte dos jogos; cartões, nenhum.
- Identidade a conferir: ASC Jaraaf = Diaraf = Foyer France; Sonacos = Suneor = SEIB Diourbel (D-150 C; o SONACOS de 1988/89 é o "Sonacos (1988)"); Guédiawaye FC = GFC = Grand Yoff FC; US Ouakam = ESO; CSS = Assur; o ogol chama de Mbour Petite Cote o Touré Kunda de 2010/11 e 2011/12; separados: Espoir de Saint-Louis e ASC La Linguère, Renaissance de Dakar e RS Yoff, Touré Kunda e Mbour Petite Côte. Nomes com a cidade: AS Douanes de Dakar e ASC Police de Dakar (os da Mauritânia estão na mtn-1).
- Revisão de 24/12 (SEN1-001 a 027): feita, menos o SEN1-017 (rebaixados de 1988/89, CSS e "Sonacos (1988)", só na Wikipédia fr, que copia a RSSSF e se contradiz; a pesquisa de 25/12 não achou 2ª fonte: sem a marca). 2013: com o Touré Kunda juntado ao Mbour Petite Côte, o ogol casa todos os jogos; o DUC x Mbour PC diverge (RSSSF 1-0, ogol 2-1), fica a RSSSF (a tabela fecha). Identidade pela D-150 C, D-151 A e D-152 A.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/sen-1.md`):

- SEN1-001 (alta) B rebaixados (faltam) — 1993/94; 1996: RSSSF sene94 l.73-83 "Relegated: Group A US Ouakam (Grand Dakar) and ASC Mbosse (Kaolack) ... Group B Dial Diop SC (Dakar) and Casa Sport (Ziguinchor)"; sene96 l.240-245 "Relegated: Group A ASC Niayes (Pikine) and ASFA (
- SEN1-002 (alta) B classificação (inventada) — 1993/94: RSSSF sene94: "Round 1 [Dec 19] ... No more data." e só "Winners Poule A: ASC Ndiambour; Winners Poule B: US Rail", a final e a lista dos rebaixados; não há tabela. A coleta faz o mesmo em outras ligas com SO_CAMPEAO (im
- SEN1-003 (media) B pontos por vitória — 1991/92: a tabela da RSSSF conta 2 pontos por vitória: ASEC Ndiambour 14-13-3 = 41 (2x14+13), Jeanne d'Arc 15-9-6 = 39, US Gorée 4-10-16 = 18; cada "ajuste" é igual a menos o número de vitórias. A Wikipédia fr "Championnat du Sén
- SEN1-004 (media) B classificação (tabela publicada não lida) — 2019/20: RSSSF sene2020 l.22 "Halfway Table (and at abandonment)": 2.ASC Jaraaf, 3.AS des Douanes, 10.Diambars de Saly, 11.ASEC Ndiambour, 12.Génération Foot, 13.ASC Niary Tally (os números são os mesmos do pacote). A Wikipédia f
- SEN1-005 (media) C placar (decisão revogada) — 2023/24; 2025/26: sene2024 l.157 "Jaraaf 2-2 Stade Mbour [awarded 0-3 in May(!), award revoked in June]"; sene2026 l.102 "Guédiawaye 1-2 Sonacos [abandoned at 1-2 in injury time ...; initially awarded 0-2; on appeal the original result st
- SEN1-006 (media) C clube errado no jogo — 1999: sene99 l.236-243 (rodada 24 sem o Niayes; "Ndiambour 0-2 Gorée" e "Sonacos 3-0 Ndiambour"). Trocando o Ndiambour pelo Niayes, as duas linhas fecham com a tabela da RSSSF (sene99 l.14) e da Wikipédia fr 1999: Ndiambour 26
- SEN1-007 (media) C datas (cabeçalho sem data ou com texto) — 1993/94; 2008: sene94 l.63-69 "No more data." ... "Championship Final" (sem data); sene08 l.227-229 "Gorée 0-0 Stade Mbour" / "[date? - between Aug 12 and 22]" / "GFC 0-1 CNEPS [1-2?]". É o BOT1-006 / LBY1-017 (cabeçalho com texto que 
- SEN1-008 (media) C data (erro da página) — 2009: sene09 l.254-268: a rodada 10 é de 11 a 14/07 ("[Jul 11]", "[Jul 13]", "[Jul 14]", "[Jul 12]") e o último cabeçalho do grupo B diz "[Jun 13]": erro de digitação de Jul 13 (a rodada 7 é a de 13/06, l.188-197). Não há 3ª f
- SEN1-009 (baixa) C mando — 2013: RSSSF sene2013 l.354 "Niary Tally 2-1 Jaraaf" (repete o mando de l.130); ogol (jogo 10227243, https://www.ogol.com.br/jogo/2013-07-10-asc-jaraaf-ngb-niary-tally/10227243) e Soccerway (2012-2013, rodada 24) dão ASC Jaraaf
- SEN1-010 (baixa) B ordem dos eliminados (D-02; como o CIV1-019) — 1995; 2006; 2006/07; 2008; 2009; 2010: D-02 A: "depois os eliminados por fase alcançada e, dentro da mesma fase, pelos pontos da campanha toda"; lista em revisao/SEN1/varredura.txt ("pontos fora de ordem"; o 2008 4º HLM x 5º Mbour está certo: o HLM jogou o 3º
- SEN1-011 (baixa) C resultado especial (bt/lt como W.O.) — 1991/92; 1992/93; 1995; 1996; 1997; 2003/04; 2010: a RSSSF usa "bt"/"lt" para vitória com placar desconhecido, não W.O. (ex.: sene92 l.65 "Douane  w-l  Damel  [bt]"). É o CIV1-014 / GUI1-011 / BOT1-012 | SUGESTÃO: o código de "vitória sem placar" que o conserto do CIV1-0
- SEN1-012 (baixa) C rodada herdada (mata-mata) — 1993/94; 1995; 1996; 2008; 2009; 2010: as páginas não dão rodada ao mata-mata ("Championship Final", "Final", "Third Place Match"; sene08 l.508-514, sene09 l.473, sene2010 l.467). Herdado: CGO1-023 | SUGESTÃO: rodada vazia no mata-mata; fonte: https://www.rss
- SEN1-013 (baixa) C observação (nota em duas colunas) — 2002/03: sene03 l.309-314: a nota do Douanes x Port corre na coluna da direita, ao lado de 5 jogos. Herdado: RC5-122 | SUGESTÃO: a nota inteira no Douanes x Port ("... as the license showing that name is unavailable, Douanes will
- SEN1-014 (baixa) D artilheiros (D-75) — 2013/14; 2015/16; 2016/17; 2017/18; 2018/19; 2021; 2022/23: outras temporadas com duas fontes que se conferem: 2013/14 Ibrahima Diop (Jaraaf) 16, 2015/16 Pape Ibnou Ba (Linguère) 17, 2016/17 Ibrahima Niane (Génération Foot) 19, 2017/18 Amadou Dia Ndiaye (Génération Foot) 16, 2018
- SEN1-015 (baixa) A nome da época do campeão — 1968; 1979: senechamp.html: "1968 Foyer France (Dakar)" e "13 ASC Jaraaf (Dakar) [includes Foyer France]"; Wikipédia fr do ASC Jaraaf: criado em 20/09/1969 "à la suite de la fusion du Foyer France Sénégal (FFS) et des Espoirs de Dak
- SEN1-016 (baixa) A rótulo da temporada — 1988; 1990: as páginas vizinhas são de duas metades ("Senegal 1988/89", sene89; "Senegal 1990/91", sene91), então a temporada entre elas é a 1989/90; a lista da RSSSF só dá o ano do fim ("1990", "1988"). O transfermarkt (lista de ca
- SEN1-017 (baixa) B rebaixados (uma fonte só) — 1988/89: Wikipédia fr "Championnat du Sénégal de football 1988-1989", Tableau d'honneur: relégué1 CSS, relégué2 Sonacos; a RSSSF (sene89) não diz. Os dois (e ASFA e Saltigue) não estão na 1990/91; a 1989/90 não tem página | SUGES
- SEN1-018 (baixa) A observação da edição (faltam notas) — 2002/03; 2006; 2006/07; 2009; 2014/15; 2016/17; 2017/18: sene03 (NB do rebaixamento e dos promovidos), sene06 l.33, sene07 l.79-87, sene09 (NB do CSS), sene2015 l.24 "[2 1 0 1 6-4 3]", sene2017 l.40-42, sene2018 l.132 "Ouakam were readmitted after a successful appeal" | SUGEST
- SEN1-019 (baixa) E clubes (cidade e nome) — 1981; 1984; 1988/89: sene89 l.26 "Saltigue (Rufisque)". sene84: "8.Le Luqator M bour 23"; a Wikipédia fr 1984 põe o Stade de Mbour nesse 8º lugar, e o Stade de Mbour (10º em 1981) não aparece de outro jeito em 1984; não há 3ª fonte | SUGESTÃ
- SEN1-021 (media) A escopo e títulos (pergunta SEN1-D1) — 1955/56-1958/59; 1962; 1965; 2019/20: senechamp.html: "before independence" (1956 Réveil, 1957 Saint-Louisienne, 1958 Réveil, 1959 Saint-Louisienne), "1961-63 not disputed [*1] some sources list US Rail (Thiès) as 1962 champions", "1965 not awarded", "2020 a
- SEN1-022 (media) E identidade (pergunta SEN1-D2) — 1980-2025/26: senechamp.html "4 ... Sonacos (Diourbel) [includes SEIB; now called Suneor]"; Wikipédia fr "ASC Sonacos": "1941-1991 : SEIB Diourbel; 1991-2006 : Sonacos; 2006- Suneor" (fundação 1941) e o palmarès da fr dá 1980, 1983, 1
- SEN1-023 (media) E identidade (pergunta SEN1-D3) — 1981-2000/01; 2010-2025/26: Wikipédia fr "Association sportive de Pikine": criado em 1970 por fusão (USAC de Pikine); "L'équipe des Niayes de 1982"; "L'équipe connut la descente en 1984" (o ASC Niayes cai em 1984 no pacote); "En 2006 ... le club ch
- SEN1-024 (media) E identidade (pergunta SEN1-D4) — 2010/11-2013/14; 2014/15-2023/24: sene2015 "[*] Mbour Petite Côte = merger between Touré Kunda and several other clubs in Mbour"; Wikipédia fr "Mbour Petite-Côte Football Club": fundação "1 octobre 1986 ... 2014 (fusion)" (a data do Touré Kunda), "l'ASC 
- SEN1-027 (baixa) D autores (escalação lida como gols) — 2008; 2009; 2010: sene08 l.514-516 "[Mor Diouf 26, Benoit Toupane 84; Alpha Oumar Sow 52]" e, na linha seguinte, "[AS Douanes: Issa Ndiaye, ..." (a escalação; é nela que está o "Doaunes" do CONSERTA_TEXTO); sene09 l.476-487 e l.490; sene2

## 10. Arquivos e comandos

Código em `coleta/sen-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição da 1ª divisão do Senegal no ogol ("Ligue 1") para data/coleta/sen-1/ogol/<id>.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Senegal para data/coleta/sen-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Senegal, em inglês ("Senegal Premier League") e em |
| `clubes_sen.py` | Identidade dos clubes do Senegal: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Senegal (sen-1): de 1959/60 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão do Senegal, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Senegal e grava o pacote em data/coleta/sen-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/sen-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/sen-1/wikipedia/en_<temporada>.txt; sem ele, o |

- Fontes baixadas: `data/coleta/sen-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/sen-1/pacote/`; relatório: `docs/coleta/sen-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sen-1/baixar_ogol.py
python coleta/sen-1/baixar_rsssf.py
python coleta/sen-1/baixar_wikipedia.py
python coleta/sen-1/importar.py
python coleta/sen-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py sen-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

