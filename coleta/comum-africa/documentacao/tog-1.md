# Campeonato Togolês (`tog-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/tog-1/pacote/`, do código `coleta/tog-1/` e do relatório `docs/coleta/tog-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 56, de 1961 a 2025/26; 35 sem jogos.
- **Jogos:** 3833 (3805 com placar); **gols:** 7204; **gols com autor:** 5 (0%); **cartões:** 0.
- **Clubes:** 41; **artilheiros:** 6 edições com artilheiro (6 linhas, com empates).
- **Classificação final:** 56 edições; **tabelas publicadas guardadas para conferência:** 356 linhas.
- **No banco:** ainda não; **último commit do pacote:** 4194eb400.
- **Observação da competição:** Campeonato nacional do Togo (Championnat National de 1ère Division) de 1961 a 2025/26, como a lista de campeões da RSSSF: 55 campeões e 2000 sem campeão (a Super-Division não foi disputada). A era colonial (1934 a 1960), 1963 (sem dados) e os anos sem competição (1977, 1991, 1998, 2008, 2010 e 2015) ficam de fora. Jogos só de 2001 em diante; antes, tabelas, classificações incompletas ou só o campeão.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Togo (tog-1): de 1961 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o campeonato nacional
desde a independência (Championnat National de 1ère Division), como a lista da RSSSF (tablest/togochamp.html,
"Championships (55; since independence (April 1960))"): 56 edições, 55 com campeão e 2000 sem campeão ("not finished": a
1ª fase foi jogada, a Super-Division não). Decisões do Guilherme (23/12, opção A):
- a era colonial (1934 a 1960, 17 títulos) fica de fora: começa em 1961;
- 1963 ("not known"; "not held" nas Wikipédias en e fr) fica de fora; os anos sem competição (1977, 1991, 1998, 2008,
  2010 e 2015) também;
- 2000 entra sem campeão, com a classificação parcial das duas poules (o top 4 com pontos; os outros só com o nome);
- o Lomé 1 (o superclube de 1974 a 1977, fusão de Etoile Filante, Modèle e Dynamic Togolais) é um clube próprio, com 3
  títulos; o AS Douane e o AS OTR são o mesmo clube (renomeado por volta de 2016);
- rótulos da RSSSF: "1980/81" (a 1980 do Agaza é outra edição) e "2021" (abril a junho de 2021); o "1999" da lista é a
  página "Togo 1998/99";
- 1979 e 1980 ("presumably knock-out or mini-group format, not as single nationwide league") entram com o campeão e o
  vice, como títulos nacionais.
Ficam de fora as copas (Coupe du Togo, Coupe de l'Indépendance, Royals Cup), as supercopas, a 2ª e a 3ª divisões e os
torneios de pré-temporada.

Temporadas: ano civil de 1961 a 1980; 1980/81; ano civil de 1982 a 2002 (a "1999" é a 1998/99); duas metades de 2003/04
a 2006/07; 2009 (ano civil, a página "togo09"); 2011/12; 2013 e 2014 (ano civil); duas metades de 2016/17 a 2019/20;
2021 (ano civil); duas metades de 2021/22 a 2025/26.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (togo79 ... togo99, togo00 ... togo09, togo2012 ...
togo2026); de 1961 a 1978, 1982, 1986 e 1987 não há página (só o campeão da lista). trechos: [(página, linha inicial,
linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("Première Division", "Championnat National de 1ère
Division"); linha final None: a copa ou outra competição (FIM_PADRAO). Os jogos só começam em 2001; antes, tabelas
(tabelas), classificações incompletas (parcial) ou só o campeão. O ogol ("Campeonato do Togo") tem os jogos de 2017/18
em diante: 2ª fonte (data e placar), casado em outras_fontes. A 2011/12, que a RSSSF só tem com a tabela final, tem os
jogos do Flashscore (flashscore.py; decisão do Guilherme, 26/12/2026): a classificação continua a da tabela da RSSSF.
```

**Edições:** 56, de 1961 a 2025/26, como a lista de campeões da RSSSF (`togochamp.html`, "Championships (55; since independence (April 1960))"): 55 com campeão e 2000 sem campeão ("not finished": a Super-Division não foi disputada). Temporadas: ano civil de 1961 a 1980, 1980/81, ano civil de 1982 a 2002 (a "1999" é a página 1998/99), duas metades de 2003/04 a 2006/07, 2009, 2011/12, 2013 e 2014, duas metades de 2016/17 a 2019/20, 2021 (ano civil) e duas metades de 2021/22 a 2025/26. Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12.

**Fontes:** RSSSF (lista de campeões, com o vice só em 1982; as páginas de temporada: de 1979 a 2000 só tabelas, classificações incompletas ou o campeão, e os jogos de 2001 em diante, alguns anos com rodadas sem resultado); ogol (Campeonato do Togo: os jogos de 2017/18 a 2025/26, para conferir data e placar); Flashscore (os 240 jogos da 2011/12, que a RSSSF só tem com a tabela final: decisão do Guilherme, 26/12/2026, com a classificação pela tabela da RSSSF; e a 2ª fonte dos jogos da 2016/17, todos com o mesmo placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; a lista de artilheiros; as tabelas dos artigos de temporada, 3ª fonte); togofoot (2ª fonte de artilheiros de 2017/18, 2021/22, 2022/23 e 2023/24).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas: AC Barracuda = AS Togo-Port (RSSSF, nota de 2023/24; republicoftogo.com, 02/07/2023); AS OTR = AS Douane (RSSSF, nota de 2016/17; OTR, 18/09/2015; decisão do Guilherme, 23/12); Kakadlé (Défalé, prefeitura de Doufelgou) = a grafia "Kakadl" das páginas (identidade de confiança média). Regras em `coleta/tog-1/clubes_tog.py`.

**Regras:** o placar é o da RSSSF (na 2011/12, o do Flashscore). A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993); sem ela, a classificação incompleta da página (os participantes sem posição vêm depois, na ordem da página). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 17.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 2004/05, 2011/12.
- **Edições sem tabela para conferir** (37): 1961, 1962, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1979, 1980, 1980/81, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1992, 1993, 1994, 1995, 1996, 1997, 1999, 2000, 2002.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 8 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 8 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 8 | 1365 | 86% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 7 | 1362 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1106 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1961 a 1978: 1 clubes
- 1979 a 1980: 2 clubes
- 1980/81: 11 clubes
- 1982: 2 clubes
- 1983: 10 clubes
- 1984: 9 clubes
- 1985 a 1987: 1 clubes
- 1988 a 1996: 10 clubes
- 1997: 12 clubes
- 1999: 1 clubes
- 2000 a 2003/04: 16 clubes
- 2004/05: 14 clubes
- 2005/06 a 2013: 16 clubes
- 2014: 12 clubes
- 2016/17: 14 clubes
- 2017/18: 16 clubes
- 2018/19 a 2019/20: 14 clubes
- 2021 a 2023/24: 16 clubes
- 2024/25 a 2025/26: 14 clubes

**Pontos por vitória:**

- 1961 a 1993: 2
- 1994 a 2025/26: 3

**Nome oficial:**

- 1961 a 2025/26: Championnat National de 1ère Division

**Formato** (fases na ordem, do edicoes.csv):

- 1961 a 1978: sem jogos (só o campeão)
- 1979 a 1980: sem jogos (só o campeão e o vice)
- 1980/81: sem jogos (só a tabela final)
- 1982: sem jogos (só o campeão e o vice)
- 1983 a 1984: sem jogos (só a classificação incompleta)
- 1985 a 1987: sem jogos (só o campeão)
- 1988 a 1994: sem jogos (só a classificação incompleta)
- 1995: sem jogos (só a tabela final)
- 1996: sem jogos (só a classificação incompleta)
- 1997: sem jogos (só a tabela final)
- 1999: sem jogos (só o campeão e as tabelas incompletas dos grupos da 1ª fase)
- 2000: temporada não terminada (jogos incompletos (só os dois jogos do play-off do rebaixamento))
- 2001: jogos incompletos (a 1ª fase sem as rodadas 4, 6 e 7; a Super Division inteira)
- 2002: jogos incompletos (a 16ª rodada e alguns jogos de outras sem resultado)
- 2003/04: pontos corridos
- 2004/05: 4 grupos + pontos corridos
- 2005/06 a 2019/20: pontos corridos
- 2021: 2 grupos + jogos de classificação + mata-mata
- 2021/22: 2 grupos + fase final
- 2022/23 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2001: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2004/05: Primeira fase (grupos, 4 grupos); Segunda fase (liga)
- 2021: Primeira fase (grupos, 2 grupos); Jogos de classificação (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2021/22: Primeira fase (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 33 edições
- lista de campeões da RSSSF: 23 edições

**Observações das edições:**

- 1961: a RSSSF não tem página da temporada: só o campeão da lista
- 1962: a RSSSF não tem página da temporada: só o campeão da lista
- 1964: a RSSSF não tem página da temporada: só o campeão da lista
- 1965: a RSSSF não tem página da temporada: só o campeão da lista
- 1966: a RSSSF não tem página da temporada: só o campeão da lista
- 1967: a RSSSF não tem página da temporada: só o campeão da lista
- 1968: a RSSSF não tem página da temporada: só o campeão da lista
- 1969: a RSSSF não tem página da temporada: só o campeão da lista
- 1970: a RSSSF não tem página da temporada: só o campeão da lista
- 1971: a RSSSF não tem página da temporada: só o campeão da lista
- 1972: a RSSSF não tem página da temporada: só o campeão da lista
- 1973: a RSSSF não tem página da temporada: só o campeão da lista
- 1974: a RSSSF não tem página da temporada: só o campeão da lista. O Lomé 1 é o superclube da reforma de 1974 (fusão de Etoile Filante, Modèle e Dynamic Togolais; depois Déma Club), desfeito em 1978
- 1975: a RSSSF não tem página da temporada: só o campeão da lista. O Lomé 1 é o superclube da reforma de 1974 (fusão de Etoile Filante, Modèle e Dynamic Togolais; depois Déma Club), desfeito em 1978
- 1976: a RSSSF não tem página da temporada: só o campeão da lista. O Lomé 1 é o superclube da reforma de 1974 (fusão de Etoile Filante, Modèle e Dynamic Togolais; depois Déma Club), desfeito em 1978
- 1978: a RSSSF não tem página da temporada: só o campeão da lista
- 1979: a página só traz o campeão e o vice ("Top Final Ranking"; "presumably played in knock-out or mini-group format, not as single nationwide league")
- 1980: a página só traz o campeão e o vice ("Top Final Ranking"; "presumably played in knock-out or mini-group format, not as single nationwide league")
- 1980/81: primeira liga nacional ("first ever nationwide league"); a página só traz a tabela final, sem jogos; o Tondja Sport (Lama-Kara) desistiu depois de 7 rodadas ("withdrew after 7 rounds") e não está na tabela
- 1982: a RSSSF não tem página da temporada: só o campeão e o vice da lista ("[runners-up: ASFOSA (Lomé)]")
- 1983: a página só traz a ordem e os pontos da tabela final, sem os jogos
- 1984: a página só traz os quatro primeiros com os pontos três rodadas antes do fim ("Table with 3 rounds left to play") e os outros participantes sem posição ("9 clubs in total, Agaza won title")
- 1985: a página só traz o campeão ("Champions: ASFOSA Lomé")
- 1986: a RSSSF não tem página da temporada: só o campeão da lista
- 1987: a RSSSF não tem página da temporada: só o campeão da lista
- 1988: a página só traz o campeão, o último (Modèle, rebaixado) e os outros participantes sem posição
- 1989: a página só traz a ordem, os jogos e os pontos da tabela final; o Gomido foi excluído no 2º turno ("had all matches declared losses"); a tabela de junho (9 rodadas) fica de fora
- 1990: a página só traz a ordem, os jogos e os pontos da tabela final
- 1992: a página só traz o campeão e os outros participantes sem posição; os dois abaixo da linha (Foadan e Sarasport) caíram (a página de 1993 não tem nenhum dos dois)
- 1993: a página só traz o campeão, os outros participantes sem posição e o rebaixado (ASFOSA)
- 1994: a página só traz os quatro primeiros (o 2º sem os pontos), os outros participantes sem posição e os dois rebaixados (Okiti e Foadan)
- 1995: a página só traz a tabela final, sem jogos
- 1996: a página só traz os três primeiros com os pontos (o 2º e o 3º sem o número da posição) e os outros participantes sem posição; o Semassi aparece como "suspended"
- 1997: a página só traz a tabela final, sem jogos; ninguém caiu ("No teams relegated")
- 1999: a página é "Togo 1998/99": as tabelas dos dois grupos da 1ª fase com 5 jogos por clube (a página não traz a 1ª fase inteira) e o campeão do playoff de 6 ("Top-3 of each group qualify for championship playoff (10 rounds)"), sem a tabela do playoff; o Dynamic Togolais foi o 5º do playoff
- 2000: temporada não terminada: a Super-Division (os 3 primeiros de cada poule) "was not played due to financial reasons" (RSSSF: "not finished"); classificação parcial das duas poules depois das 14 rodadas (só os 4 primeiros de cada uma com os jogos, os pontos e o saldo; os outros só com o nome), pela posição na poule e pelos pontos; entram os dois jogos do play-off do rebaixamento que a página traz; o Dumas e o Entente II caíram mesmo assim ("In spite of these results, Dumas and Entente II were relegated")
- 2001: as tabelas dos grupos da 1ª fase trazem o saldo no lugar dos gols (a classificação dos clubes que não foram à Super Division sai delas)
- 2002: a tabela final da página só traz a ordem e os pontos (e o saldo do AS Douane e do Maranatha, empatados com 63); a tabela depois da 15ª rodada fica de fora
- 2005/06: a temporada acabou com jogos não disputados (a tabela tem de 25 a 28 jogos por clube); o Kakadlé desistiu no começo ("Withdrew") e não está na tabela
- 2011/12: a página da RSSSF só traz a tabela final (a classificação); os 240 jogos são do Flashscore (decisão do Guilherme, 26/12/2026). 11 das 16 linhas da tabela fecham com os jogos; não fecham, nos resultados e nos gols, AS OTR (então AS Douane), Gomido, AC Barracuda (então AS Togo-Port) e Foadan, e, só nos gols, Okiti: quatro placares diferentes explicariam as cinco (nota nos jogos), sem 3ª fonte para dizer qual está certo
- 2019/20: parado pela Covid-19 depois da 20ª rodada (de 26) e encerrado em 26 de maio de 2020: "standings after round 20 considered final"; a federação declarou o ASKO campeão; ninguém caiu ("no clubs relegated; top level extended to 16 clubs")

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- AC Semassi: 10
- ASKO Kara: 9
- Etoile Filante de Lomé: 7
- Dynamic Togolais: 6
- Modèle de Lomé: 4
- Lomé 1: 3
- ASC Kara: 3
- OC Agaza: 2
- ASFOSA: 2
- AS OTR: 2
- Maranatha: 2
- Doumbé: 1
- Ifodjè: 1
- Anges de Notsè: 1
- AC Barracuda: 1
- US Koroki: 1
- Sem campeão: 2000

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1961 | Etoile Filante de Lomé | — |
| 1962 | Etoile Filante de Lomé | — |
| 1964 | Etoile Filante de Lomé | — |
| 1965 | Etoile Filante de Lomé | — |
| 1966 | Modèle de Lomé | — |
| 1967 | Etoile Filante de Lomé | — |
| 1968 | Etoile Filante de Lomé | — |
| 1969 | Modèle de Lomé | — |
| 1970 | Dynamic Togolais | — |
| 1971 | Dynamic Togolais | — |
| 1972 | Modèle de Lomé | — |
| 1973 | Modèle de Lomé | — |
| 1974 | Lomé 1 | — |
| 1975 | Lomé 1 | — |
| 1976 | Lomé 1 | — |
| 1978 | AC Semassi | — |
| 1979 | AC Semassi | Entente II |
| 1980 | OC Agaza | AC Semassi |
| 1980/81 | AC Semassi | Aiglons de Lomé |
| 1982 | AC Semassi | ASFOSA |
| 1983 | AC Semassi | ASFOSA |
| 1984 | OC Agaza | — |
| 1985 | ASFOSA | — |
| 1986 | ASFOSA | — |
| 1987 | Doumbé | — |
| 1988 | ASKO Kara | — |
| 1989 | ASKO Kara | Ifodjè |
| 1990 | Ifodjè | Entente II |
| 1992 | Etoile Filante de Lomé | — |
| 1993 | AC Semassi | — |
| 1994 | AC Semassi | ASKO Kara |
| 1995 | AC Semassi | Etoile Filante de Lomé |
| 1996 | ASKO Kara | Doumbé |
| 1997 | Dynamic Togolais | Etoile Filante de Lomé |
| 1999 | AC Semassi | — |
| 2000 | — | — |
| 2001 | Dynamic Togolais | Maranatha |
| 2002 | AS OTR | Maranatha |
| 2003/04 | Dynamic Togolais | Maranatha |
| 2004/05 | AS OTR | Dynamic Togolais |
| 2005/06 | Maranatha | Etoile Filante de Lomé |
| 2006/07 | ASKO Kara | US Masséda |
| 2009 | Maranatha | ASKO Kara |
| 2011/12 | Dynamic Togolais | AS OTR |
| 2013 | Anges de Notsè | AS OTR |
| 2014 | AC Semassi | AC Barracuda |
| 2016/17 | AC Barracuda | AC Semassi |
| 2017/18 | US Koroki | Gomido |
| 2018/19 | ASC Kara | Maranatha |
| 2019/20 | ASKO Kara | Unisport de Sokodé |
| 2021 | ASKO Kara | ASC Kara |
| 2021/22 | ASKO Kara | ASC Kara |
| 2022/23 | ASKO Kara | ASC Kara |
| 2023/24 | ASKO Kara | ASC Kara |
| 2024/25 | ASC Kara | Gbohloé-Su |
| 2025/26 | ASC Kara | ASKO Kara |

**Rebaixados marcados na classificação:** 50 em 23 edições (só onde a tabela publicada marca a queda); quem mais caiu: Sara Sport (4), Doumbé (3), Foadan (3), Kotoko de Lavié (3), Modèle de Lomé (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tog-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **togo97 · 24:** «22   3 10  8» → «22   3 10  9»: a linha soma 21 jogos (3 + 10 + 8) em 22; os pontos (19) e a tabela inteira (79 vitórias, 78 derrotas) pedem 9 derrotas

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 6)

- **2001 · togo01:226:** [oficial = (0, 3)] vitória de 3-0 dada ao Maranatha ("awarded 0-3 to Maranatha"; abandonado com 1-1 aos 89' por invasão de campo), como na tabela
- **2005/06 · togo06:309:** [oficial = (3, 0)] vitória de 3-0 dada ao Semassi ("3-0 awarded; Tchaoudjo dns"), como na tabela (28 jogos do Semassi)
- **2009 · togo09:282:** [oficial = None] o resultado dado foi revogado pelo CAS em fevereiro de 2010 ("awarded revoked by CAS in Feb 2010"): vale o placar de campo, como na tabela final (o Maranatha campeão)
- **2009 · togo09:295:** [oficial = None] o resultado dado foi revogado pelo CAS em fevereiro de 2010 ("awarded revoked by CAS in Feb 2010"): vale o placar de campo, como na tabela final (o Maranatha campeão)
- **2013 · togo2013:98:** [oficial = (0, 3), campo = (0, 1)] o 0-3 é o placar dado ("apparently awarded") e o 0-1 o de campo ("originally reported 0-1"); a tabela conta o 0-3
- **2014 · togo2014:255:** [gc_ambos = 3] derrota por 0-3 para os dois ("awarded 0-3 against both clubs"): a tabela conta um jogo, uma derrota e 3 gols contra para cada

### Divergências entre fontes já explicadas (`EXPLICACOES`, 28)

- **2017/18:** O ogol (2ª fonte) põe 15 jogos um ano depois (as rodadas de 23 a 30 de dezembro de 2017 em dezembro de 2018) e dá outra data, de dias ou semanas, a outros 4; fica a data da RSSSF (os jogos casam pelo par de clubes e pelo placar).
- **2017/18:** O jogo do ogol que não casa é Kotoko de Lavié x Maranatha (0-3): é o placar dado pelo tribunal; a RSSSF tem o 0-0 de campo, com o 0-3 dado ("awarded 0-3; originally 0-0").
- **2017/18:** Artilheiro com duas fontes: Koudagba Kossi (ASC Kara), 18 gols (RSSSF e togofoot, https://togofoot.tg/d1-asck-un-parcours-de-champion/; outro artigo do togofoot dá 13).
- **2018/19:** O ogol dá outra data (de 4 a 22 dias antes da RSSSF) a 20 jogos; fica a data da RSSSF.
- **2018/19:** Artilheiro de uma fonte só (não entra no pacote): Koudagba Kossi, 11 gols.
- **2023/24:** O ogol dá outra data, de 35 a 48 dias antes da RSSSF, a 39 jogos (31 deles em maio de 2024); fica a data da RSSSF. Dois jogos do ogol não casam: Gomido x Unisport de Sokodé (0-1, abandonado pela chuva na RSSSF) e Gbohloé-Su x Gbikinti de Bassar (0-0; 3-0 dado ao Gbohloé-Su na RSSSF, "Gbikinti forfeited").
- **2023/24:** Artilheiro com duas fontes: Bruno Kokou Avotor (AS OTR), 18 gols (togofoot, resumo da 30ª rodada de 08/07/2024, https://togofoot.tg/d1-lonato-j30-recapitulatif-resultats-buteurs-et-classement-2/, e Flashscore); a Wikipédia en dá 15.
- **2024/25:** O ogol dá 0-0 em 13 jogos que a RSSSF tem com outro placar (10 deles de janeiro de 2025: parece placar não lançado) e outro placar em 2 (ASKO Kara x Unisport de Sokodé, 1-0 no ogol e 1-1 na RSSSF; Espoir x Tambo, 0-1 e 1-1); fica o da RSSSF, que fecha com a tabela final. O ogol dá outra data (7 dias antes) a 6 jogos de maio de 2025; fica a da RSSSF.
- **2024/25:** Artilheiro de uma fonte só (não entra no pacote): Akoro Bilali, 12 gols.
- **2025/26:** O ogol dá outro placar em 3 jogos (Gomido x Entente II, 0-0 no ogol e 0-1 na RSSSF; AS OTR x AC Barracuda, 1-1 e 0-1; ASKO Kara x ASC Kara, 0-1 e 1-1); fica o da RSSSF, que fecha com a tabela final.
- **2025/26:** Artilheiro de uma fonte só (não entra no pacote): Souleymane Coulibaly, 13 gols.
- **1997:** Linha consertada (ver CONSERTA_TEXTO): o Gbohloé-Su tem 22 jogos e 3 vitórias, 10 empates e 8 derrotas na página (21); os 19 pontos e a tabela inteira (79 vitórias e 78 derrotas) pedem 9 derrotas. Mesmo assim a tabela não fecha nos gols (237 marcados e 234 sofridos).
- **2004/05:** Divergência que fica (erro da tabela da RSSSF): na poule A da 1ª fase a tabela dá 4-8 nos gols do OC Agaza, e a soma da poule não fecha (24 gols marcados e 23 sofridos); os seis jogos do Agaza dão 4-9.
- **2004/05:** Artilheiro de uma fonte só (não entra no pacote): Koumaï Madjabaou (AS Douane), sem os gols.
- **2004/05:** Sem fonte achada na pesquisa de 25/12/2026 (o Internet Archive estava fora do ar): os gols do OC Agaza na poule A.
- **2009:** Depois da temporada o Maranatha perdeu cerca de 20 jogos por 0-3 (fraude na licença de um jogador) e foi rebaixado, mas ganhou no CAS em fevereiro de 2010 e ficou campeão (RSSSF; a Wikipédia en cita a RFI: "Maranatha sacré champion du Togo sur décision du TAS"). A página marca como dados só dois jogos (com o Gomido e com o Etoile Filante), com "awarded revoked by CAS in Feb 2010": valem os placares de campo, como na tabela final (ver CORRIGE).
- **2011/12:** Jogos do Flashscore (decisão do Guilherme, 26/12/2026): a página da RSSSF (togo2012) só traz a tabela final, que continua a classificação (Dynamic Togolais campeão, AS Douane, hoje AS OTR, vice). Os 240 jogos (34 rodadas no Flashscore, de 22/10/2011 a 21/10/2012) são do feed da página de resultados do Flashscore (132 no HTML e o resto nas duas páginas seguintes do feed, com o cabeçalho x-fsign), guardado em data/coleta/tog-1/flashscore/ (flashscore.py). O Etoile Filante e o US Masséda, que desistiram ("WITHDREW"), não têm jogos no Flashscore nem números na tabela.
- **2011/12:** Divergência que fica: 11 das 16 linhas da tabela da RSSSF fecham com os jogos do Flashscore; não fecham AS OTR (então AS Douane), Gomido, AC Barracuda (então AS Togo-Port), Foadan e Okiti. Quatro placares, trocados, fazem as cinco fecharem (hipótese da pesquisa de 25/12, sem prova; não aplicada): Gomido 3-0 AS Douane (flashscore:GGGOOKHp) com 1-1, AS Togo-Port 1-0 AS Douane (vDrGH99O) com 0-1, Foadan 2-0 AS Douane (8juxB4iG) com 0-2 e Okiti 1-0 Foadan (E1idcft0, 20ª rodada) com 3-0. O Flashscore põe o Gomido mandante nos dois jogos com o AS Douane. Fica o placar do Flashscore, com a nota no jogo; a classificação é a da tabela.
- **2011/12:** Sem fonte achada na pesquisa de 25/12/2026 (o Internet Archive estava fora do ar): o artilheiro (Euloge Placca Fessou, OC Agaza, 19 gols, só nas Wikipédias).
- **2016/17:** Flashscore (2ª fonte, pesquisa de 25/12/2026): os 182 jogos com o mesmo placar da RSSSF; 22 com outra data, fica a da RSSSF. Nas outras temporadas conferidas no Flashscore (2009, 2013 e 2014) nada muda.
- **2016/17:** Artilheiro de uma fonte só (não entra no pacote): Ashraf Agoro (Unisport de Sokodé), 13 gols, só a Wikipédia en dá os gols.
- **2019/20:** Artilheiro de uma fonte só (não entra no pacote): Yéré e Akakpo, 7 gols cada.
- **2021:** Artilheiro de uma fonte só (não entra no pacote): Nane Richard, 14 gols.
- **2021/22:** Artilheiro com duas fontes: Abdoul Razak Coulibaly (ASC Kara), 14 gols (Wikipédia en e togofoot de 08/11/2022).
- **2022/23:** Artilheiro com duas fontes: Justin Yéré Barowheou (ASKO Kara), 17 gols (Wikipédia en e togofoot de 05/06/2023).
- **2006/07:** Artilheiro de uma fonte só (não entra no pacote): Mawuli Houedakor (Togo Telecom), sem os gols.
- **2001:** Sem fonte achada na pesquisa de 25/12/2026 (o Internet Archive estava fora do ar): as rodadas 4, 6 e 7 da 1ª fase.
- **2002:** Sem fonte achada na pesquisa de 25/12/2026 (o Internet Archive estava fora do ar): os resultados que faltam nas rodadas 16 e 20.

### Identidade dos clubes

Regras em `coleta/tog-1/clubes_tog.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Togo: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("ASKO Kara", "Dynamic Togolais", "AC Semassi").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (togochamp.html) e pelas notas das páginas:
  AS OTR = AS Douane ("AS Douanes were renamed AS de l'Office Togolaise des Recettes", nota [*] de 2016/17; decisão do
  Guilherme, 23/12/2026); AC Barracuda = AS Togo-Port ("[*] AS Togo-Port were renamed AC Barracuda", 2023/24); Dynamic
  Togolais = Dyto ("[aka Dyto]"); ASKO Kara = Association Sportive de la Kozah ("ASKO =
  Association Sportive de la Kozah"); OC Agaza = Agaza OS = Omnisports Club Agaza; Gbohloé-Su = Gbohloé-Su des Lacs.
  2ª fonte (pesquisa de pendências de fonte de 25/12/2026): AC Barracuda = AS Togo-Port também no republicoftogo.com
  (02/07/2023); AS OTR = AS Douane também no site do OTR (18/09/2015). O Kakadlé ("Kakadlé FC (Défalé)", 2005/06) e o
  "Kakadl" das páginas recentes ("Kakadi" no ogol) são o mesmo clube, de Défalé (prefeitura de Doufelgou): identidade de
  confiança média.
- O Lomé 1 (o superclube da reforma de 1974, fusão de Etoile Filante, Modèle e Dynamic Togolais; depois Déma Club;
  desfeito em 1978) é um clube próprio, com os 3 títulos de 1974 a 1976 (decisão do Guilherme, 23/12/2026).
- Separados (sem nota que os ligue): o ASKO Kara (Association Sportive de la Kozah, 1976) e o ASC Kara (Association
  Sportive des Conducteurs de la Kozah, promovido em 2017/18); o Entente II (Lomé) e o Entente de Lomé.
- Nome repetido em outro país: o Etoile Filante leva a cidade ("Etoile Filante de Lomé"; há o de Koutiala no mli-1 e o
  de Ouagadougou em Burkina Faso).
- Nomes do ogol: "ASKO", "AS OTR", "Dyto", "Semassi", "Gbohloé-Su", "Unisport", "Koroki" e outros curtos. Os do
  Flashscore (2011/12) vão para o nome de exibição em flashscore.NOMES.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial, 1963, os anos sem competição, a 2026/27, as copas (Coupe du Togo, Coupe de l'Indépendance, Royals Cup e outras), as supercopas, os torneios de pré-temporada, a 2ª e a 3ª divisões.
- **Edições sem jogos** (35): 1961, 1962, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1979, 1980, 1980/81, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1992, 1993, 1994, 1995, 1996, 1997, 1999.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (nenhuma fonte da África traz cartões em lote; ZAM1-028): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1961 a 2000 sem jogos (só 2 jogos do play-off do rebaixamento de 2000). As tabelas finais estão completas só em 1980/81, 1995, 1997 e 2011/12; a ordem e os pontos sem os jogos em 1983, 1989, 1990 e 2002. Só o topo e os outros participantes, sem posição, em 1984, 1988, 1992, 1993, 1994 e 1996. Só o campeão de 1961 a 1978, 1982, 1985, 1986 e 1987; o campeão e o vice em 1979 e 1980; 1999 com as tabelas incompletas dos grupos. Fonte que resolveria: o arquivo da Fédération Togolaise de Football ou a imprensa de Lomé (Togo-Presse).
- Decisões do Guilherme (23/12, opção A em todas): fica fora a era colonial (1934 a 1960); ficam fora 1963 e os anos sem competição (1977, 1991, 1998, 2008, 2010 e 2015). 2000 entra sem campeão, com as duas poules na interrupção. O Lomé 1 (fusão de 1974 a 1977) é um clube próprio, com 3 títulos; AS Douane = AS OTR. Rótulos da RSSSF (1980/81 e 2021); 1979 e 1980 com o campeão e o vice.
- Jogos incompletos em 2001 (a 1ª fase sem as rodadas 4, 6 e 7; a classificação dos que não foram à Super Division sai das tabelas dos grupos, com o saldo no lugar dos gols) e em 2002 (a 16ª rodada sem resultados; a classificação é a tabela final só com os pontos). 2009: dois jogos dados aos adversários do Maranatha e revogados pelo CAS (vale o placar de campo). 2019/20: parado pela Covid depois da 20ª rodada, ASKO campeão. Uma divergência que fica: o OC Agaza na poule A de 2004/05 (erro da tabela). 2 pontos por vitória até 1993 (1992 e 1993 sem números: a confirmar).
- Artilheiros com duas fontes só em 2000 (Mohamed Dini, OC Agaza, 8) e 2013 (Saibou Badarou, AS OTR, 14) (COD1-009). Os outros anos ficam de fora: 2004/05 e 2006/07 não têm os gols; 2017/18 está só na RSSSF; 2011/12, 2016/17, 2021/22, 2022/23 e 2023/24 estão só na Wikipédia. Autores dos gols em 5 gols; cartões, nenhum.
- Identidade a conferir: AS OTR = AS Douane (nota da RSSSF de 2016/17). AC Barracuda = AS Togo-Port ("AS Togo-Port were renamed AC Barracuda", 2023/24; o título de 2016/17 fica com o AC Barracuda). O Lomé 1 é separado do Etoile Filante, do Modèle e do Dynamic Togolais. O ASKO Kara e o ASC Kara são separados. Kakadlé = "Kakadl FC (Doufelgou)" e "Kakadi" no ogol. Nome com a cidade: Etoile Filante de Lomé (há o de Koutiala no mli-1). O ogol dá datas erradas: um ano depois em 15 jogos de 2017/18 e semanas antes em 39 de 2023/24. Ele também dá 0-0 em 13 jogos de 2024/25 que a RSSSF tem com outro placar.
- 2011/12: jogos do Flashscore (240; decisão do Guilherme, 26/12/2026), classificação pela tabela da RSSSF. 11 das 16 linhas fecham; AS OTR, Gomido, AC Barracuda, Foadan e Okiti não fecham. Quatro placares (GGGOOKHp, vDrGH99O, 8juxB4iG, E1idcft0) explicariam as cinco, mas ficam como no Flashscore, com nota no jogo, até aparecer uma 3ª fonte (súmula ou jornal da época). Sem fonte: artilheiro 2011/12 (Placca Fessou, só nas Wikipédias), 2001 rodadas 4/6/7, 2002 rodadas 16/20, gols do OC Agaza em 2004/05; tentar o Internet Archive (estava fora do ar em 25/12). Artilheiros de uma fonte só (2016/17, 2018/19 a 2021, 2024/25, 2025/26, 2004/05, 2006/07) esperam a 2ª fonte.
- 2004/05: a classificação pela tabela final da 2ª fase (AS OTR campeão, Dynamic Togolais vice; parecer da revisão de 26/12, decisão do Guilherme): a regra TABELAS_CLASS apontava a linha do título (169), não a da tabela (171), e valiam as poules da 1ª fase (vice AC Semassi).

## 10. Arquivos e comandos

Código em `coleta/tog-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato do Togo no ogol ("Campeonato do Togo") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Togo para data/coleta/tog-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Togo, em inglês ("Togolese Championnat National"), em |
| `clubes_tog.py` | Identidade dos clubes do Togo: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Togo (tog-1): de 1961 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional do Togo, edição a edição (entram no relatório). |
| `flashscore.py` | Flashscore (jogos da 2011/12, que a RSSSF não traz): o feed de resultados da página |
| `importar.py` | Junta as fontes do campeonato nacional do Togo e grava o pacote em data/coleta/tog-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato do Togo: trechos das páginas da RSSSF (data/coleta/tog-1/rsssf/) com o leitor |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (2ª fonte do campeonato do Togo; a ESPN não tem a liga togolesa). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/tog-1/wikipedia/en_<temporada>.txt: só |

- Fontes baixadas: `data/coleta/tog-1/` (uma pasta por fonte: `flashscore/`, `ogol/`, `rsssf/`, `wikipedia/`).
- Pacote: `data/coleta/tog-1/pacote/`; relatório: `docs/coleta/tog-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tog-1/baixar_ogol.py
python coleta/tog-1/baixar_rsssf.py
python coleta/tog-1/baixar_wikipedia.py
python coleta/tog-1/importar.py
python coleta/tog-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py tog-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

