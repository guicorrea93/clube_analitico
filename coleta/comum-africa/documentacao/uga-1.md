# Campeonato Ugandense (`uga-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/uga-1/pacote/`, do código `coleta/uga-1/` e do relatório `docs/coleta/uga-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 59, de 1968/69 a 2025/26; 21 sem jogos.
- **Jogos:** 5993 (5926 com placar); **gols:** 12988; **gols com autor:** 1454 (11%); **cartões:** 0.
- **Clubes:** 137; **artilheiros:** 9 edições com artilheiro (12 linhas, com empates).
- **Classificação final:** 59 edições; **tabelas publicadas guardadas para conferência:** 836 linhas.
- **No banco:** ainda não; **último commit do pacote:** 541ed9fe4.
- **Observação da competição:** Campeonato nacional de Uganda de 1968/69 a 2025/26, como a lista de campeões oficiais da RSSSF (National League, Super League, Premier League): 57 campeões, e 1972 e 1973 (anulados) sem campeão. Antes de 1968, a liga de Kampala e os títulos não oficiais de 1966 e 1967 ficam de fora. Em 2012/13 houve duas ligas: vale a oficial, da federação (FUFA Super League).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional de Uganda (uga-1): de 1968/69 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 22/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional (National League, Super League, Premier League), como as "official championships" da lista da
RSSSF (tableso/oegchamp.html): 57 títulos, de 1968 a 2025/26. Decisões do Guilherme (22/12, opção A nas três):
- antes de 1968 (a Kampala and District Football League, 1949 a 1964, e os títulos não oficiais de 1966 e 1967) fica de
  fora;
- 1972 e 1973 ("both the 1972 and 1973 league championships were annulled"; algumas fontes dão o Simba) entram sem
  campeão, com a classificação na interrupção ("Standings at abandonment", só o topo): 59 edições;
- 2012/13: só a liga oficial (FUFA Super League, ganha pelo KCCA); a liga rebelde dos patrocinadores (Bell Uganda Super
  League, ganha pelo Maroons) fica de fora.
1991 e 2019/20 pararam com mais de 75% dos jogos e o líder foi declarado campeão (a RSSSF conta). Ficam de fora a 2026/27
(em andamento), as copas e as divisões de baixo.

Temporadas como as páginas da RSSSF: o "1968" da lista é a 1968/69 (começou em novembro de 1968; a 1969 é outra
edição), o "2003" a 2002/03, o "2007" a 2006/07 ... o "2026" a 2025/26 (ROTULO_LISTA). 2002 e 2002/03, 2006 e 2006/07 são
edições diferentes (a federação mudou o calendário duas vezes).

Fontes dos jogos por edição:
- de 1968/69 a 1991, a página "Various Data 1925-1991" (oeghist): a tabela final de quase todos os anos e alguns jogos;
  1972, 1973 e 1988 só com o topo da classificação (parcial).
- de 1992 em diante, a página de cada temporada (oeg92 ... oeg99, oeg00 ... oeg09, oeg2010 ... oeg2026). trechos: [(página,
  linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("Super League", "FUFA Super
  League", "StarTimes Uganda Premier League") ou do cabeçalho ("Uganda 2000"); linha final None: a copa ou outra divisão
  (FIM_PADRAO).
- o ogol (Uganda Premier League) tem os jogos de 2016/17 a 2025/26: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 59, de 1968/69 a 2025/26, como as "official championships" da lista de campeões da RSSSF (`oegchamp.html`): 57 campeões, e 1972 e 1973 sem campeão. Temporadas como as páginas: ano civil de 1969 a 2006 (fora 1968/69 e 2002/03), duas metades de 2006/07 em diante; a lista usa o ano do fim nesses anos (o "1968" é a 1968/69). Pesquisa de 22/12/2026, aprovada pelo Guilherme em 22/12.

**Fontes:** RSSSF (lista de campeões, sem vice; a página "Various Data 1925-1991", com as tabelas finais e alguns jogos de 1968/69 a 1991; as páginas de temporada de 1992 em diante: até 1999 quase só as tabelas, a temporada inteira de 2000 em diante); ogol (Uganda Premier League: os jogos de 2016/17 a 2025/26, para conferir data e placar); Wikipédia em francês (o palmarès, 2ª fonte do campeão: bate nos 57 anos) e em inglês (artilheiros) e as tabelas dos artigos de temporada (3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/uga-1/clubes_uga.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 14.
- **Edições com alguma tabela divergente** (8; motivo no relatório, na edição): 2004, 2009/10, 2014/15, 2017/18, 2019/20, 2021/22, 2022/23, 2025/26.
- **Edições sem tabela para conferir** (37): 1968/69, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2002/03, 2011/12.
- **Edições com menos jogos que o esperado:** 2004 (235 de 237).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 2 | 7 | 86% | 0% | 57% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 6 | 50% | 0% | 17% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 106 | 59% | 0% | 27% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 11 | 2437 | 98% | 0% | 29% | 0% | 0% | 0% | 24% | 0.0 |
| 2010s | 10 | 2065 | 100% | 0% | 71% | 0% | 0% | 0% | 3% | 0.0 |
| 2020s | 6 | 1372 | 100% | 0% | 100% | 0% | 0% | 0% | 3% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1968/69: 8 clubes
- 1969 a 1970: 11 clubes
- 1971: 8 clubes
- 1972: 2 clubes
- 1973: 1 clubes
- 1974: 8 clubes
- 1975: 10 clubes
- 1976: 12 clubes
- 1977: 13 clubes
- 1978: 15 clubes
- 1979: 14 clubes
- 1980: 16 clubes
- 1981: 17 clubes
- 1982: 10 clubes
- 1983 a 1984: 16 clubes
- 1985: 14 clubes
- 1986: 15 clubes
- 1987: 12 clubes
- 1988: 2 clubes
- 1989: 12 clubes
- 1990: 11 clubes
- 1991: 12 clubes
- 1992: 14 clubes
- 1993: 15 clubes
- 1994: 14 clubes
- 1995 a 1996: 15 clubes
- 1997: 16 clubes
- 1998: 8 clubes
- 1999: 20 clubes
- 2000: 17 clubes
- 2001 a 2002/03: 15 clubes
- 2004: 16 clubes
- 2005 a 2006: 15 clubes
- 2006/07: 17 clubes
- 2007/08 a 2009/10: 18 clubes
- 2010/11: 14 clubes
- 2011/12: 15 clubes
- 2012/13 a 2021/22: 16 clubes
- 2022/23: 15 clubes
- 2023/24 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1968/69 a 1993: 2
- 1994 a 2025/26: 3

**Nome oficial:**

- 1968/69 a 1981: Uganda National League
- 1982 a 2015/16: Uganda Super League
- 2016/17 a 2025/26: Uganda Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1968/69 a 1969: jogos incompletos (só os resultados que a página traz)
- 1970 a 1971: sem jogos (só a tabela final)
- 1972 a 1973: temporada não terminada
- 1974 a 1977: sem jogos (só a tabela final)
- 1978: sem jogos (só a classificação incompleta)
- 1979: sem jogos (só a tabela final)
- 1980: jogos incompletos (só os resultados que a página traz)
- 1981 a 1982: sem jogos (só a tabela final)
- 1983 a 1984: jogos incompletos (só os resultados que a página traz)
- 1985: sem jogos (só a tabela final)
- 1986: jogos incompletos (só os resultados que a página traz)
- 1987: sem jogos (só a tabela final)
- 1988: sem jogos (só a classificação incompleta)
- 1989: jogos incompletos (só os resultados que a página traz)
- 1990 a 1992: sem jogos (só a tabela final)
- 1993: jogos incompletos (só os resultados que a página traz)
- 1994 a 1995: sem jogos (só a tabela final)
- 1996 a 2002/03: jogos incompletos (só os resultados que a página traz)
- 2004: pontos corridos
- 2005: 3 grupos + grupo do rebaixamento + mata-mata
- 2006 a 2010/11: pontos corridos
- 2011/12: sem jogos (só a tabela final)
- 2012/13 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2005: Primeira fase (grupos, 3 grupos); Grupo do rebaixamento (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 59 edições

**Observações das edições:**

- 1968/69: a 1ª liga nacional, de novembro de 1968 a 1969 (a lista da RSSSF a dá como "1968"; a 1969 é outra edição)
- 1970: a RSSSF só traz a tabela final
- 1971: a RSSSF só traz a tabela final
- 1972: campeonato anulado ("both the 1972 and 1973 league championships were annulled"; algumas fontes dão o Simba como campeão, talvez por ter jogado a Copa dos Campeões da África com o título de 1971), sem campeão; a classificação é a da interrupção ("Standings at abandonment", só o topo; decisão do Guilherme, 22/12/2026)
- 1973: campeonato anulado ("both the 1972 and 1973 league championships were annulled"; algumas fontes dão o Simba como campeão, talvez por ter jogado a Copa dos Campeões da África com o título de 1971), sem campeão; a classificação é a da interrupção ("Standings at abandonment", só o topo; decisão do Guilherme, 22/12/2026)
- 1974: a RSSSF só traz a tabela final
- 1975: a RSSSF só traz a tabela final
- 1976: a RSSSF só traz a tabela final
- 1977: a RSSSF só traz a tabela final; o Express Red Eagles foi excluído ("banned for allegedly being involving in anti-government activities", só voltou em 1979), sem a campanha na tabela
- 1978: a RSSSF só traz a tabela final; nas linhas do Nytil FC e do Black Rhino as vitórias, empates e derrotas não somam os 28 jogos (ficam só os jogos e os pontos)
- 1979: a RSSSF só traz a tabela final
- 1981: a RSSSF só traz a tabela final
- 1982: a RSSSF só traz a tabela final ("Super Ten"; falta um jogo, aparentemente não jogado)
- 1985: a RSSSF só traz a tabela final
- 1987: a RSSSF só traz a tabela final
- 1988: a RSSSF só traz os dois primeiros (SC Villa e Express) e alguns dos outros participantes (Kampala City Council, Nsambya Old Timers, Coffee SC, Airlines, Nile Breweries, Tobacco, State House, UCI), sem ordem; o site da FUFA dá a mesma tabela em 1988 e 1989
- 1990: a RSSSF só traz a tabela final, sem a linha de um clube (o 8º, segundo a página)
- 1991: temporada não terminada: com mais de 75% dos jogos, a classificação na interrupção valeu como final e o líder, o KCC, foi declarado campeão
- 1992: a RSSSF só traz a tabela final
- 1993: a classificação é a tabela final "as reported by FUFA"; a página traz uma tabela de agosto
- 1994: a RSSSF só traz a tabela final "as reported by FUFA" (sem a linha de um clube)
- 1995: a RSSSF só traz a tabela final
- 1997: a classificação é a tabela final (da revista African Soccer: "3 more wins than losses"); a página traz as rodadas até abril e a tabela depois de 12 rodadas
- 1999: o Umeme e o Idudi FC foram desclassificados durante a temporada, com os resultados anulados (não estão na tabela)
- 2011/12: a RSSSF só traz a tabela final; o Fire Masters foi expulso por não ir a três jogos, com os resultados anulados (não está na tabela)
- 2012/13: duas ligas em paralelo: a oficial (FUFA Super League, da federação e da FIFA, ganha pelo KCCA) e a dos patrocinadores (Bell Uganda Super League, ganha pelo Maroons, fora do pacote; decisão do Guilherme, 22/12/2026)
- 2019/20: temporada não terminada (pandemia): com mais de 75% dos jogos, o líder, o Vipers, foi declarado campeão

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- SC Villa: 17
- KCCA FC: 13
- Vipers SC: 8
- Express FC: 7
- URA FC: 4
- Maroons FC: 2
- Simba FC: 2
- Coffee SC: 1
- Uganda Commercial Bank: 1
- Nile Breweries: 1
- Uganda Police FC: 1
- Sem campeão: 1972, 1973

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1968/69 | Maroons FC | Simba FC |
| 1969 | Maroons FC | Express FC |
| 1970 | Coffee SC | Uganda Police FC |
| 1971 | Simba FC | Maroons FC |
| 1972 | — | — |
| 1973 | — | — |
| 1974 | Express FC | KCCA FC |
| 1975 | Express FC | KCCA FC |
| 1976 | KCCA FC | Express FC |
| 1977 | KCCA FC | Simba FC |
| 1978 | Simba FC | KCCA FC |
| 1979 | Uganda Commercial Bank | KCCA FC |
| 1980 | Nile Breweries | Nytil FC |
| 1981 | KCCA FC | SC Villa |
| 1982 | SC Villa | KCCA FC |
| 1983 | KCCA FC | Coffee SC |
| 1984 | SC Villa | KCCA FC |
| 1985 | KCCA FC | Express FC |
| 1986 | SC Villa | Tobacco |
| 1987 | SC Villa | Express FC |
| 1988 | SC Villa | Express FC |
| 1989 | SC Villa | Express FC |
| 1990 | SC Villa | Coffee SC |
| 1991 | KCCA FC | SC Villa |
| 1992 | SC Villa | Express FC |
| 1993 | Express FC | SC Villa |
| 1994 | SC Villa | Express FC |
| 1995 | Express FC | Uganda Electricity Board |
| 1996 | Express FC | KCCA FC |
| 1997 | KCCA FC | Uganda Electricity Board |
| 1998 | SC Villa | Express FC |
| 1999 | SC Villa | Express FC |
| 2000 | SC Villa | KCCA FC |
| 2001 | SC Villa | KCCA FC |
| 2002 | SC Villa | Express FC |
| 2002/03 | SC Villa | Express FC |
| 2004 | SC Villa | KCCA FC |
| 2005 | Uganda Police FC | SC Villa |
| 2006 | URA FC | Uganda Police FC |
| 2006/07 | URA FC | SC Villa |
| 2007/08 | KCCA FC | SC Villa |
| 2008/09 | URA FC | KCCA FC |
| 2009/10 | Vipers SC | Express FC |
| 2010/11 | URA FC | KCCA FC |
| 2011/12 | Express FC | Vipers SC |
| 2012/13 | KCCA FC | URA FC |
| 2013/14 | KCCA FC | SC Victoria University |
| 2014/15 | Vipers SC | SC Villa |
| 2015/16 | KCCA FC | Vipers SC |
| 2016/17 | KCCA FC | SC Villa |
| 2017/18 | Vipers SC | KCCA FC |
| 2018/19 | KCCA FC | Vipers SC |
| 2019/20 | Vipers SC | KCCA FC |
| 2020/21 | Express FC | URA FC |
| 2021/22 | Vipers SC | KCCA FC |
| 2022/23 | Vipers SC | KCCA FC |
| 2023/24 | SC Villa | Vipers SC |
| 2024/25 | Vipers SC | NEC FC |
| 2025/26 | Vipers SC | KCCA FC |

**Rebaixados marcados na classificação:** 155 em 46 edições (só onde a tabela publicada marca a queda); quem mais caiu: Mbale Heroes (6), Maji FC (5), Bell FC (4), Maroons FC (4), Arua Municipal Council (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1969: Masaka -2
- 1977: Uganda Police FC +1
- 1977: Nytil FC -1
- 1981: Uganda Commercial Bank -6
- 1981: AT Millers +4
- 1985: Tobacco -1
- 1987: Uganda Commercial Bank +4
- 1989: Resistance -1
- 1990: Uganda Airlines -1
- 1996: Iganga Town Council -1
- 2002/03: Mbarara United +1
- 2004: Moyo Town Council +4
- 2009/10: SC Villa -6
- 2009/10: Boroboro Tigers -3
- 2009/10: Arua Municipal Council -6
- 2014/15: URA FC -3
- 2014/15: Kiira Young -3
- 2017/18: SC Villa -2
- 2017/18: Busoga United -1
- 2019/20: Uganda Police FC -3
- 2019/20: Proline FC -6
- 2021/22: Onduparaka FC -2
- 2021/22: SC Villa -1
- 2022/23: SC Villa -2
- 2022/23: Busoga United -3
- 2022/23: Onduparaka FC -2
- 2025/26: Buhimba United Saints -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/uga-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **oeghist · 941:** «28   8 15 15» → «28   8  5 15»: a linha do Buikwe traz 15 empates (8+15+15 = 38 jogos); os 21 pontos (2 por vitória) e os 28 jogos dão 5 empates

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 3)

- **2004 · oeg04:358:** [anulado, gm = None, gv = None] a vitória dada ao Moyo (2-0, "Mityana dns") foi anulada ("annulled; was awarded 2-0"); a tabela não conta o jogo (Moyo: 15 jogos, 0-0-15, 9-41)
- **2006/07 · oeg07:473:** [oficial = (0, 2)] jogo não disputado (o Mbale Heroes conseguiu na justiça o bloqueio do estádio) e dado ao Kanoni Mukono United por 0-2 ("awarded 0-2, Heroes obtained a court order"); a tabela conta o 0-2 nas linhas dos dois
- **2009/10 · oeg2010:440:** [oficial = (3, 0)] jogo abandonado no 1-0 (o Victors saiu de campo) e dado ao Iganga Town Council por 3-0 ("awarded 3-0; abandoned at 1-0, Victors walked off"); a tabela conta o 3-0 nas linhas dos dois

### Divergências entre fontes já explicadas (`EXPLICACOES`, 25)

- **1972:** A página só traz o topo da classificação na interrupção ("Standings at abandonment": 1. Army, 2. Lint Marketing Board); o Army é o Simba FC ("Army renamed Simba FC", 1975). Sem campeão (decisão do Guilherme, 22/12/2026).
- **1973:** A página só traz o líder na interrupção (Army, o Simba FC). O artilheiro da Wikipédia (Joy Ssebuliba, Lint, 17) não entra: a temporada não terminou. Sem campeão (decisão do Guilherme, 22/12/2026).
- **1986:** A linha do Buikwe foi consertada (15 empates para 5; ver CONSERTA_TEXTO): sem isso ela não era lida.
- **1988:** O site da FUFA dá a mesma tabela para 1988 e 1989 (a RSSSF a põe em 1989); para 1988 só o campeão (SC Villa) e o 2º (Express).
- **2000:** As marcas de data sem dia na linha de baixo do jogo ("Feb/Mar", "Mar", "Apr") saem da coluna dos autores (não são autores). Os jogos que faltam na página não têm outra fonte (pesquisa de 25/12/2026).
- **2001:** Duas linhas de data sem dia na linha de baixo do jogo ("[Mar/Apr ?]", depois de Iganga x Police, e "[tba]", depois de Military Police x SC Villa) eram lidas como autores de gol e saíram (e o "Apr" de SCOUL x Mbale Heroes, da coluna dos autores).
- **2001:** O artilheiro (Hassan Mubiru, Express, 27) tem a 2ª fonte no Kawowo ("The legends: Uganda Super League top scorers since league inception", 16/04/2012, cópia do Internet Archive); a Wikipédia dá 24.
- **2001:** Os jogos que faltam na página não têm outra fonte (pesquisa de 25/12/2026).
- **2002:** A pesquisa de 25/12/2026 não achou fonte segura para os jogos que faltam na página (entre eles 7 jogos sem placar conhecido): nada entra.
- **2002/03:** Os jogos do Akol FC no returno foram anulados ("all matches Akol in 2nd half of season annulled"): ficam no pacote como anulados, com o placar original na observação; a tabela não os conta.
- **2002/03:** Os jogos que faltam na página não têm outra fonte (pesquisa de 25/12/2026).
- **2004:** Moyo Town Council x Mityana UTODA (11/08) foi anulado ("annulled; was awarded 2-0 as Mityana dns"; ver CORRIGE): com isso a linha do Moyo fecha com a tabela (15 jogos, 0-0-15, 9-41).
- **2004:** As linhas do Mityana UTODA, Mbale Heroes, Ruhinda FC e Old Timers FC ainda não fecham com a tabela (faltam 2 jogos na página e algum placar difere); a pesquisa de 25/12/2026 não achou fonte que feche: fica a tabela.
- **2004:** Os artilheiros (David Kiwanuka, URA, e Robert Ssentongo, Simba, 10; a lista da RSSSF é de 11 de outubro) têm a 2ª fonte no Kawowo (16/04/2012, cópia do Internet Archive); a Wikipédia dá Osborn Mundia (Kinyara), 13.
- **2006:** Os 3 últimos jogos da página (Express 0-1 URA, 12/08; Victors 2-0 KB Lions, dado, 13/08; KB Lions 0-2 Kinyara, dado, sem data) ficavam de fora: a linha do Express x URA traz na coluna da direita o fim da nota do jogo de cima ("Tusker Cup]") e o leitor tomava o "Cup" pelo título da copa. O leitor foi consertado (ler_rsssf.fim_padrao) e a soma dos jogos fecha com a tabela.
- **2006/07:** Mbale Heroes x Kanoni Mukono United (12/07) não foi disputado (o Heroes conseguiu na justiça o bloqueio do estádio) e foi dado ao Kanoni Mukono United por 0-2 (ver CORRIGE): a soma dos jogos fecha com a tabela.
- **2007/08:** Os artilheiros (Bruno Olobo, Simba, e Brian Omwony, KCC, 15) têm a 2ª fonte no Kawowo (16/04/2012, cópia do Internet Archive); a Wikipédia dá os mesmos 15 gols, mas o Olobo no Police.
- **2009/10:** A tabela tira 3 gols por jogo em que o clube não foi ("3 points and 3 goals deducted for no show"): o SC Villa (6), o Arua Central (6) e o Boroboro Tigers (3); por isso os gols pró da tabela são menores que os dos jogos.
- **2009/10:** Iganga Town Council x Victors (26/02) foi abandonado no 1-0 (o Victors saiu de campo) e dado ao Iganga por 3-0 (ver CORRIGE): as linhas dos dois fecham com a tabela.
- **2014/15:** A tabela soma 3 gols contra ao URA FC e ao Kiira Young pelo jogo da rodada 18 a que não foram ("3 points deducted and 3 goals against added for failure to honour fixtures in round 18"): por isso os gols contra da tabela são maiores que os dos jogos.
- **2017/18:** A tabela tira 2 gols pró do SC Villa (violência da torcida na rodada 3) e 1 do Kirinya-Jinja, hoje Busoga United (ofensas da comissão técnica ao árbitro na rodada 8) ("2 points and 2 goals deducted", "1 point and 1 goal deducted"): por isso os gols pró da tabela são menores que os dos jogos.
- **2019/20:** A tabela tira 3 gols pró do Uganda Police FC (33 para 30; não foi ao jogo da rodada 1) e 6 do Proline FC (24 para 18; não foi ao da rodada 3) ("3 points and 3 goals scored deducted for no show"): por isso os gols pró da tabela são menores que os dos jogos.
- **2021/22:** A tabela tira 2 gols pró do Onduparaka FC pelo jogo abandonado da rodada 13 ("2 points and 2 goals scored deducted"): por isso os gols pró da tabela são menores que os dos jogos.
- **2022/23:** A tabela tira gols pró por confusão da torcida ("points and goals deducted"): 2 do Onduparaka FC (antes da temporada, pelo jogo de 06/05/2022 contra o Arua Hill), 2 do SC Villa (rodada 7) e 3 do Busoga United (rodada 8): por isso os gols pró da tabela são menores que os dos jogos.
- **2025/26:** A tabela tira 3 gols pró do Buhimba United Saints (16 para 13; não foi ao jogo da rodada 28: "3 points and 3 goals deducted because of their no show"): por isso os gols pró da tabela são menores que os dos jogos.

### Identidade dos clubes

Regras em `coleta/uga-1/clubes_uga.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Uganda: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("KCCA FC", "SC Villa", "Vipers SC").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (oegchamp.html: "includes ...") e pelas notas das
  páginas ("renamed", "aka", "formerly"):
  SC Villa = Nakivubo Boys = Nakivubo Villa ("Nakivubo Boys were renamed Nakivubo Villa", 1980; "Nakivubo Villa were
  renamed SC Villa", 1981); KCCA FC = Kampala City Council ("KCC was rebranded KCCA", 2011/12); Vipers SC = Bunamwaya
  ("Bunamwaya were renamed Vipers SC", 2012/13); Express FC = Express Red Eagles; Simba FC = Army ("Army renamed Simba
  FC", 1975; a lista: "includes Army"); Maroons FC = Prisons ("Prisons renamed Maroons FC", 1977); URA FC = Lyantonde/URA
  ("Lyantonde FC merged with URA", 2001); Uganda Electricity Board = UCI = UEB = Umeme ("UCI apparently renamed UEB",
  1993; "aka Umeme SC"); Mbale Heroes = Mbale Dairy-Heroes = Dairy Heroes (fusão com a Dairy Corporation depois de
  1995); AT Millers = UT Mills = Millers = Uganda Grain Milling (notas de 1979, 1982 e 1984); Maji FC = Water ("aka
  Water"); SCOUL = Lugazi United ("Lugazi are the new name for SCOUL", 2002/03); Gulu United = Black Rangers ("Black
  Rangers changed name to Gulu United", 2005); KB Lions = Kajjansi Boys; Arua Municipal Council = Arua Central ("Arua
  Central FC (formerly Arua Municipal Council)", 2008/09); Proline FC = Nalubaale ("Nalubaale were renamed Proline",
  2010/11); Entebbe FC = Entebbe Young; BUL FC = BIDCO; SC Victoria University = SCVU; UPDF FC = The Saints ("The Saints
  FC were renamed UPDF FC", 2017/18); Tooro United = Soana ("Soana FC were renamed Tooro United FC", 2018/19); Busoga
  United = Kirinya-Jinja SS (2019/20); Blacks Power = Bukedea Town Council; Entebbe UPPC = Gaddafi Modern FC
  (2025/26; o ogol o chama de "Entebbe Young"); Mbale Heroes = Kiboga Young ("Kiboga Young aka Mbale Heroes", 2019/20;
  o ogol, 2024/25; confirmado pelo Daily Monitor de outubro de 2020, "Mbale Heroes look to better times after Kiboga
  takeover", cópia do Internet Archive: https://web.archive.org/web/20201002164428/https://www.monitor.co.ug/uganda/
  sports/soccer/mbale-heroes-look-to-better-times-after-kiboga-takeover-2452980); Kiira Young = "Kira Young" (2013/14
  e 2014/15; a Wikipédia: Kiira Young; de Kampala, região Central, pelo artigo do clube na Wikipédia en; confiança
  média: até 25/12/2026 o cadastro o punha em Jinja, Eastern); Uganda Police FC =
  Police FC = Police (Jinja) (os nomes não se cruzam em nenhuma edição); Victors FC = Victor FC; Coffee SC = Coffee
  United (Kakira) = Coffee-Kakira SC (até 1996).
- Erros de nome do ogol: em 2022/23 o Blacks Power é "Black Angels"; em 2023/24 o Busoga United é "Police Jinja" (a
  RSSSF e a Wikipédia dão o Busoga United; o Police estava na 2ª divisão).
- Nomes que já existiam no banco: "Pamba de Lira" (o Pamba da Tanzânia está na tan-1) e "Uganda Police FC"
  (o Police FC de Trinidad, tri-1).
- Separados: o UPDF de Bombo de 2000 (o exército; joga a mesma edição que o Simba) e o UPDF de 2017/18 em diante (o The
  Saints); o Masaka de 1968/69 a 1987 e o Masaka Local Council de 2001 em diante; o Mbale de 1968/69 e o Mbale Heroes;
  o Mbarara de 1968/69 a 1983, o Old Timers of Mbarara (1997), o Mbarara United (1999 a 2009) e o Mbarara City (2017/18
  em diante); o Gulu United de 1999 e o de 2005 (ex-Black Rangers); o Buikwe de 1985 a 1987 e o Buikwe Red Stars
  (2002/03, "first ever promotion"); o Nile Breweries e o Nile FC/Military Police de 2002 (fusão do Nile FC promovido com
  o Military Police rebaixado); o Arua Garage de 2002 (fusão do Arua United com o Garage FC de Mbale); o SCOUL (Lugazi
  United) e o Lugazi FC de 2024/25; o Kakira Sugar Works (2000 em diante) e o Coffee SC; o Villa International e o SC
  Villa; o Black Rhino de 1978 e o de Lira (2001).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** antes de 1968, a liga da Bell de 2012/13, a 2026/27 (em andamento), as copas e as divisões de baixo.
- **Edições sem jogos** (21): 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1981, 1982, 1985, 1987, 1988, 1990, 1991, 1992, 1994, 1995, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1968/69 a 1991 pela página "Various Data 1925-1991" da RSSSF: quase só a tabela final (1972 e 1973 só com o topo na interrupção; 1978 com duas linhas que não fecham na página; 1988 só com os dois primeiros; 1990 sem a linha de um clube) e alguns jogos; 1992 a 1999 quase só as tabelas (1997 com as rodadas até abril). Fonte que resolveria: o arquivo da FUFA, o New Vision ou o Monitor.
- Jogos que faltam na página de 2000 a 2002/03 (as tabelas contam mais jogos; 2000 só com metade); 1 a 3 jogos em 2006, 2006/07 e 2009/10. Divergências pequenas de gols (sem terceira fonte) em 2004, 2014/15, 2017/18, 2019/20, 2021/22, 2022/23 e 2025/26.
- Decisões do Guilherme (22/12, opção A nas três): antes de 1968 fora (a liga de Kampala e os títulos não oficiais de 1966 e 1967); 1972 e 1973 (anulados) sem campeão, com o topo na interrupção; 2012/13 só com a FUFA Super League (KCCA campeão), sem a liga da Bell. Pela RSSSF: 1991 (KCC) e 2019/20 (Vipers), parados com mais de 75%.
- O palmarès da Wikipédia fr bate com a lista da RSSSF nos 57 anos. Artilheiros com duas fontes em 1998, 1999, 2002, 2002/03, 2005 e 2006 (COD1-009; 2001, 2004 e 2007/08 divergem); autores dos gols em parte dos jogos de 2004 em diante; cartões, nenhum.
- Identidade a conferir: SC Villa = Nakivubo Villa; KCCA FC = KCC; Vipers SC = Bunamwaya; Simba FC = Army; Maroons FC = Prisons; Uganda Electricity Board = UCI = Umeme; Mbale Heroes = Dairy Heroes = Kiboga Young; AT Millers = UT Mills = Uganda Grain Milling; Maji FC = Water; SCOUL = Lugazi United; Proline FC = Nalubaale; UPDF FC = The Saints (o UPDF de Bombo de 2000 separado); Tooro United = Soana; Busoga United = Kirinya-Jinja SS; Entebbe UPPC = Gaddafi; Uganda Police FC = Police (Jinja); Kiira Young = Kira Young. Erros de nome do ogol: "Black Angels" (2022/23, o Blacks Power), "Police Jinja" (2023/24, o Busoga United), "Entebbe Young" (2025/26, o Entebbe UPPC). Nomes com a cidade: Pamba de Lira (tan-1) e Uganda Police FC (o Police FC da tri-1).
- Pendências de fonte (pesquisa de 25/12/2026) aplicadas em 26/12: os 3 últimos jogos de 2006 entram (leitor consertado), placares dados em 2006/07 e 2009/10, W.O. anulado em 2004 (Moyo), artilheiros de 2001, 2004 e 2007/08 com a 2ª fonte do Kawowo, Kiira Young em Kampala. 2006 e 2006/07 agora fecham com a tabela. Ficam abertos: 2004, com as linhas de Mityana UTODA, Mbale Heroes, Ruhinda e Old Timers sem fechar (faltam 2 jogos na página); 2002, com 7 jogos sem placar conhecido; e os jogos que faltam em 2000, 2001, 2002 e 2002/03, sem outra fonte.

## 10. Arquivos e comandos

Código em `coleta/uga-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição da 1ª divisão de Uganda no ogol ("Uganda Premier League") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional de Uganda para data/coleta/uga-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Uganda, em inglês ("Uganda Premier League") e em |
| `clubes_uga.py` | Identidade dos clubes de Uganda: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional de Uganda (uga-1): de 1968/69 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Uganda, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional de Uganda e grava o pacote em data/coleta/uga-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/uga-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/uga-1/wikipedia/en_<temporada>.txt; sem ele, o |

- Fontes baixadas: `data/coleta/uga-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/uga-1/pacote/`; relatório: `docs/coleta/uga-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/uga-1/baixar_ogol.py
python coleta/uga-1/baixar_rsssf.py
python coleta/uga-1/baixar_wikipedia.py
python coleta/uga-1/importar.py
python coleta/uga-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py uga-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

