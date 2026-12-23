# Campeonato Serra-Leonês (`sle-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/sle-1/pacote/`, do código `coleta/sle-1/` e do relatório `docs/coleta/sle-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 38, de 1980 a 2025/26; 17 sem jogos.
- **Jogos:** 2384 (2329 com placar); **gols:** 4330; **gols com autor:** 172 (4%); **cartões:** 0.
- **Clubes:** 43; **artilheiros:** 1 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 38 edições; **tabelas publicadas guardadas para conferência:** 227 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Liga nacional de Serra Leoa (National League, Premier League) de 1980 a 2025/26, como a lista de campeões da RSSSF: 38 edições, 37 campeões e a 2019/20 (abandonada pela Covid-19) sem campeão. Ficam de fora os nacionais não oficiais de 1967/68, 1975 e 1977, os títulos regionais do Western Area (1923 a 1980), a liga rebelde de 2016 e as temporadas não disputadas (2002 a 2004, 2007, 2015, 2017 e 2018). Até 2014 a RSSSF só tem parte dos jogos; de 1983 a 1999 quase só o campeão.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional de Serra Leoa (sle-1): de 1980 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): a liga nacional desde
1980 (National League, Premier League, Salone Premier League, Leone Rock Premier League), como a lista da RSSSF
(tabless/sierchamp.html, "Championships (37; since 1980)"): 38 edições, 37 com campeão e a 2020 (2019/20, abandonada
pela Covid-19) sem campeão. Decisões do Guilherme (23/12, opção A):
- começa em 1980: os nacionais não oficiais de 1967/68 (Blackpool) e 1975 (Mammy Yoko), o de 1977 (cancelado) e os
  títulos regionais do Western Area (1923 a 1980, a era colonial inclusive) ficam de fora;
- 1986 com o Old Edwardians e 1995 com o Ports Authority, como a lista da RSSSF (a Wikipédia diverge: relatório);
- a liga rebelde de 2016 (Breakaway League, sem a SLFA) e a 2002/03 (um só jogo antes do boicote; "not played" na
  lista) ficam de fora;
- os rótulos são os da lista da RSSSF (ano civil até 2020, duas metades de 2021/22 em diante); as páginas com título de
  duas metades ganham o período real na observação (1995/96 = "1996", 1999/2000 = "2000", 2000/01 = "2001", 2005/06 =
  "2006", 2007/08 = "2008", 2008/09 = "2009", 2009/10 = "2010", 2011/12 = "2012", 2019/20 = "2020").
Entram com o campeão declarado (precedente do Essuatíni): 1991 e 1996 (abandonadas, Blackpool), 2013 (boicote, Diamond
Stars) e 2014 (abandonada pelo ebola, East End Lions). Ficam de fora 2002 a 2004, 2007, 2015 a 2018 (não disputadas), a
2026/27 (em andamento), as copas, a 2ª divisão e os torneios regionais. Pelas regras dos precedentes: os grupos de
qualificação de 2000/01 e o play-off deles ficam de fora (a classificação para a Premier League, como o "Qualifying
Tournament" da moz-1 1999/00); a Southern Province League de 1981 (qualificação provincial) também.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (sier80 ... sier99, sier00 ... sier09, sier2010 ...
sier2026). trechos: [(página, linha inicial, linha final)], linhas do texto da página (rsssf_africa.texto); de 2019 em
diante, linha inicial 0: logo depois do título da 1ª divisão (o último "Premier League" dos 40 primeiros: as páginas
repetem o título no índice do topo); linha final None: a outra competição (FIM_PADRAO). O ogol ("Liga da Serra Leoa")
tem os jogos de 2019 e de 2021/22 em diante: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 38, de 1980 a 2025/26, como a lista de campeões da RSSSF (`sierchamp.html`, "Championships (37; since 1980)"): 37 com campeão e a 2020 (2019/20, abandonada pela Covid-19) sem campeão. Rótulos da lista: ano civil até 2020 (as páginas de duas metades com o rótulo de um ano: o período real vai na observação) e duas metades de 2021/22 em diante. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: até 2010 parte dos jogos e das tabelas, de 1983 a 1999 quase só o campeão; a temporada inteira em 2011, 2014 e de 2019 em diante); ogol (Liga da Serra Leoa: os jogos da 2019 e de 2021/22 a 2025/26, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; a tabela do artigo da 2019, 3ª fonte; os artilheiros).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/sle-1/clubes_sle.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1994). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 11.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2013.
- **Edições sem tabela para conferir** (26): 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2005, 2006, 2008, 2010, 2012.
- **Edições com menos jogos que o esperado:** 2013 (53 de 50).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 10 | 8 | 75% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 11 | 23 | 52% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 6 | 341 | 87% | 0% | 17% | 0% | 0% | 0% | 7% | 0.0 |
| 2010s | 6 | 476 | 100% | 0% | 0% | 0% | 0% | 0% | 17% | 0.0 |
| 2020s | 5 | 1536 | 100% | 0% | 90% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1980: 2 clubes
- 1981: 4 clubes
- 1982: 6 clubes
- 1983: 1 clubes
- 1984: 3 clubes
- 1985 a 1988: 1 clubes
- 1989: 2 clubes
- 1990: 15 clubes
- 1991: 3 clubes
- 1992: 8 clubes
- 1993: 2 clubes
- 1994: 4 clubes
- 1995: 1 clubes
- 1996: 15 clubes
- 1997 a 1999: 1 clubes
- 2000: 14 clubes
- 2001: 10 clubes
- 2005: 5 clubes
- 2006: 2 clubes
- 2008 a 2009: 14 clubes
- 2010: 3 clubes
- 2011 a 2014: 14 clubes
- 2019: 13 clubes
- 2020: 14 clubes
- 2021/22 a 2025/26: 18 clubes

**Pontos por vitória:**

- 1980 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1980 a 2000: National League
- 2001 a 2025/26: Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1980 a 1981: jogos incompletos (só os resultados que a página traz)
- 1982: mata-mata
- 1983: sem jogos (só o campeão)
- 1984: sem jogos (só a classificação incompleta)
- 1985 a 1988: sem jogos (só o campeão)
- 1989: sem jogos (só o campeão e o vice)
- 1990 a 1991: sem jogos (só a classificação incompleta)
- 1992: 2 grupos
- 1993: sem jogos (só a classificação incompleta)
- 1994: sem jogos (só a tabela final)
- 1995: sem jogos (só o campeão)
- 1996: sem jogos (só a tabela final)
- 1997 a 1999: sem jogos (só o campeão)
- 2000 a 2008: jogos incompletos (só os resultados que a página traz)
- 2009: pontos corridos
- 2010: jogos incompletos (só os resultados que a página traz)
- 2011: pontos corridos
- 2012: sem jogos (só a tabela final)
- 2013 a 2019: pontos corridos
- 2020: temporada não terminada
- 2021/22 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1981: Jogos de classificação (liga); Final (mata_mata, jogo_unico)
- 1982: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2000: Eliminatórias (mata_mata, ida_volta); Fase final (grupos, 2 grupos)
- 2005: Primeira fase (liga); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 23 edições
- lista de campeões da RSSSF: 10 edições
- calculada com os jogos que a página traz: 4 edições
- calculada: 1 edições

**Observações das edições:**

- 1980: a página só traz a final ("East End Lions bt Real Republicans", sem placar), a decisão do primeiro campeonato nacional
- 1981: a página só traz a final e a disputa do 3º lugar; a Southern Province League (a qualificação provincial) fica de fora
- 1982: mata-mata de seis clubes (as seleções distritais de Port Loko, Bo e Kenema e três clubes do Western Area); três jogos só com o vencedor ("bt")
- 1983: a RSSSF não tem a página da temporada: só o campeão da lista
- 1984: a página só traz os três primeiros; o Mighty Blackpool foi suspenso por um ano depois de uma agressão ao árbitro no último jogo da temporada
- 1985: a página só traz o campeão
- 1986: a RSSSF não tem a página da temporada: só o campeão da lista
- 1987: a RSSSF não tem a página da temporada: só o campeão da lista
- 1988: a RSSSF não tem a página da temporada: só o campeão da lista
- 1989: a página só traz o campeão e o vice (Real Republicans); o Mighty Blackpool abandonou a liga e a copa ("unsatisfactory performance of the SLAFA")
- 1990: a página só traz a tabela final com os pontos (sem jogos nem gols)
- 1991: temporada abandonada pela guerra civil; a ordem dos três primeiros foi decidida pelo comitê interino da SLFA em novembro de 1991 (o comitê anterior tinha declarado campeão o Kamboi Eagles)
- 1992: a 1ª rodada (as classificações provinciais) não tem jogos; a 2ª rodada em dois grupos (Makeni e Bo) com os jogos; a fase final (27 a 29 de novembro, em Freetown) só com a ordem dos quatro
- 1993: a página só traz os dois primeiros, com os pontos
- 1994: competição restrita ("restricted competition due to qualifying for African Nations Cup; format not clear"): só a tabela de quatro clubes, sem jogos
- 1995: a RSSSF não tem a página da temporada: só o campeão da lista
- 1996: temporada 1995/96 (página sier95); liga abandonada na metade (14 jogos de cada clube) e o Mighty Blackpool declarado campeão; a tabela tem 5 gols marcados a mais que sofridos (nota da página)
- 1997: a RSSSF não tem a página da temporada: só o campeão da lista
- 1998: a RSSSF não tem a temporada: só o campeão da lista (Mighty Blackpool); a página sier98 diz "Champions: East End Lions (?)"
- 1999: a página só traz o campeão ("Champions: East End Lions (?)", como a lista)
- 2000: temporada 1999/2000 (página sier00): os dois grupos de Freetown (só as tabelas), a 2ª fase entre os quatro primeiros de cada grupo e a fase final em dois grupos com os dois clubes do interior (o torneio provincial de Bo não tem dados); não se conhece jogo entre os vencedores dos grupos: o campeão vem da lista ("given as league champions by African Soccer")
- 2001: temporada 2000/01 (página sier01): só a National Premier League (turno único de março a agosto de 2001); os grupos de qualificação (outubro a dezembro de 2000) e o play-off ficam de fora; a tabela final da página tem 2 vitórias a mais que derrotas e 4 gols a mais ("presumably 2 losses by Wellington and Republicans not added to table")
- 2005: a página só traz cinco jogos e a final (0-0, 6-5 nos pênaltis); a fase de grupos ("Group 2": East End Lions, Kallon FC e Mighty Blackpool) não tem a tabela
- 2006: temporada 2005/06 (página sier06): só um jogo, o campeão (Kallon FC) e o vice (East End Lions)
- 2008: temporada 2007/08 (página sier07, de março de 2007 a abril de 2008): a tabela final só com jogos e pontos (o Old Edwardians, 9º, com 42 pontos: "[?!]")
- 2009: página sier09 (título 2008/09); turno único de março a julho de 2009; a tabela da página não conta os gols dos jogos que só têm o vencedor ("[*i] missing goals i matches")
- 2010: temporada 2009/10 (página sier2010, de outubro de 2009 a julho de 2010): só os três primeiros da tabela final; rebaixados o Golden Dragons e o Gem Stars
- 2012: temporada 2011/12 (página sier2012): só a tabela final, sem jogos
- 2013: liga parada pelo boicote de 10 dos 14 clubes (protesto contra a exclusão de cinco candidatos às eleições da SLFA); retomada em 14 de setembro com a maior parte dos jogos cancelada; o Diamond Stars campeão ("title decided in final league match (possibly a playoff)", 2-1 no RSLAF em 20 de outubro); sem rebaixamento
- 2014: liga suspensa pelo surto de ebola depois do turno e abandonada; o East End Lions declarado campeão
- 2019: a primeira competição oficial depois de mais de quatro anos; o FC Johansen não se inscreveu; o Mighty Blackpool x RSLAF não foi jogado; ninguém caiu nem subiu
- 2020: temporada 2019/20 (página sier2020) suspensa em 18 de março de 2020 pela Covid-19 e abandonada em 15 de julho: sem campeão, sem rebaixamento

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- East End Lions: 13
- Mighty Blackpool: 6
- Bo Rangers: 4
- Real Republicans de Freetown: 3
- FC Kallon: 3
- Ports Authority de Freetown: 3
- Old Edwardians: 2
- Diamond Stars: 2
- Freetown City: 1
- Sem campeão: 2020

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1980 | East End Lions | Real Republicans de Freetown |
| 1981 | Real Republicans de Freetown | Kamboi Eagles |
| 1982 | FC Kallon | Bai Bureh Warriors |
| 1983 | Real Republicans de Freetown | — |
| 1984 | Real Republicans de Freetown | Old Edwardians |
| 1985 | East End Lions | — |
| 1986 | Old Edwardians | — |
| 1987 | FC Kallon | — |
| 1988 | Mighty Blackpool | — |
| 1989 | Freetown City | Real Republicans de Freetown |
| 1990 | Old Edwardians | Freetown City |
| 1991 | Mighty Blackpool | East End Lions |
| 1992 | East End Lions | Diamond Stars |
| 1993 | East End Lions | Mighty Blackpool |
| 1994 | East End Lions | Mighty Blackpool |
| 1995 | Ports Authority de Freetown | — |
| 1996 | Mighty Blackpool | Diamond Stars |
| 1997 | East End Lions | — |
| 1998 | Mighty Blackpool | — |
| 1999 | East End Lions | — |
| 2000 | Mighty Blackpool | — |
| 2001 | Mighty Blackpool | Old Edwardians |
| 2005 | East End Lions | FC Kallon |
| 2006 | FC Kallon | East End Lions |
| 2008 | Ports Authority de Freetown | FC Kallon |
| 2009 | East End Lions | Wilberforce Strikers |
| 2010 | East End Lions | FC Kallon |
| 2011 | Ports Authority de Freetown | FC Kallon |
| 2012 | Diamond Stars | FC Kallon |
| 2013 | Diamond Stars | — |
| 2014 | East End Lions | East End Tigers |
| 2019 | East End Lions | FC Kallon |
| 2020 | — | — |
| 2021/22 | Bo Rangers | East End Lions |
| 2022/23 | Bo Rangers | Mighty Blackpool |
| 2023/24 | Bo Rangers | Bhantal |
| 2024/25 | East End Lions | Bhantal |
| 2025/26 | Bo Rangers | Star Sport Academy |

**Rebaixados marcados na classificação:** 23 em 9 edições (só onde a tabela publicada marca a queda); quem mais caiu: Golf Leopards (2), East End Tigers (2), Real Republicans de Freetown (2), Bo Rangers (1), Mount Aureol (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sle-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 8)

- **sier2010 · 235:** «Bo  Rangers» → «Bo Rangers»: dois espaços no meio do nome ("Bo  Rangers")
- **sier2019 · 142:** «[Mar 11|» → «[Mar 11]»: "|" no lugar do "]" no cabeçalho de data
- **sier2019 · 144:** «[Mar 12|» → «[Mar 12]»: "|" no lugar do "]" no cabeçalho de data
- **sier05 · 31:** «Championship Final [Aug 7 or 14]» → «Championship Final»: a data da final não é certa ("[Aug 7 or 14]"): o jogo fica sem data (CORRIGE)
- **sier01 · 165:** «[abandoned at 1-2 at half-time due» → «[abandoned at 1-2 at half-time due to waterlogged pitch]»: a nota do jogo continua na linha de baixo
- **sier01 · 166:** «to waterlogged pitch]» → «»: a continuação da nota vai para a linha de cima
- **sier2010 · 126:** «(pen=]» → «(pen)]»: "=" no lugar do ")" na marca de pênalti
- **sier07 · 138:** «Kallon  FC» → «Kallon FC»: dois espaços no meio do nome ("Kallon  FC")

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 5)

- **2005 · sier05:32:** [data = None, nota = data: 7 ou 14 de agosto] a final foi em 7 ou 14 de agosto ("[Aug 7 or 14]"): fica sem data
- **2010 · sier2010:214:** [descartado] o mesmo jogo escrito duas vezes na página (mesmo mandante, mesmo placar, 1-2, sem data); fica o primeiro (linha 116, dezembro de 2009), numa liga de turno e returno em que cada clube recebe o outro uma vez
- **2010 · sier2010:208:** [descartado] o mesmo jogo escrito duas vezes na página (mesmo mandante, mesmo placar, 1-0, em 17 de março como Kakua Rangers); fica o primeiro (linha 196, 12 de março, como Bo Rangers), numa liga de turno e returno em que cada clube recebe o outro uma vez
- **2010 · sier2010:309:** [descartado] o mesmo jogo escrito duas vezes na página (mesmo mandante, mesmo placar, 0-0, em 16 de maio); fica o primeiro (linha 296, 9 de maio), numa liga de turno e returno em que cada clube recebe o outro uma vez
- **2010 · sier2010:313:** [descartado] o mesmo jogo escrito duas vezes na página (mesmo mandante, mesmo placar, 0-1, em 17 de maio); fica o primeiro (linha 303, 14 de maio), numa liga de turno e returno em que cada clube recebe o outro uma vez

### Divergências entre fontes já explicadas (`EXPLICACOES`, 19)

- **1986:** Campeão divergente: a lista da RSSSF dá o Old Edwardians; a Wikipédia (en, fr e pt) e o ogol dão o Sierra Fisheries (FC Kallon). Não há página da temporada para desempatar; fica a RSSSF (decisão do Guilherme, 23/12, opção A), que conta 37 títulos com o Old Edwardians.
- **1995:** Campeão divergente: a RSSSF e o ogol dão o Ports Authority; a Wikipédia (en, fr e pt) dá o Mighty Blackpool (que levou a 1995/96, rotulada 1996). Fica a RSSSF (decisão do Guilherme, 23/12, opção A).
- **1998:** A lista da RSSSF (e a Wikipédia e o ogol) dá o Mighty Blackpool; a página da temporada diz "Champions: East End Lions (?)", com a interrogação: fica a lista.
- **2008:** A página põe o mesmo mandante nos dois turnos em quatro pares (Mighty Blackpool x FC Kallon, Diamond Stars x East End Lions, Old Edwardians x Golf Leopards e East End Lions x Mighty Blackpool) e em Wilberforce Strikers x East End Tigers; sem outra fonte (o ogol não tem a temporada), fica o mando da página.
- **2010:** A página (só com parte dos jogos, de notícias) põe o mesmo mandante duas vezes em oito pares, com placares diferentes (Wilberforce Strikers x Golden Dragons, Ports Authority x East End Lions, Ports Authority x Wilberforce Strikers, Old Edwardians x Wilberforce Strikers, East End Lions x FC Kallon, Bo Rangers x Old Edwardians, Bo Rangers x Ports Authority, Kamboi Eagles x East End Lions); sem outra fonte, ficam os dois. Quatro jogos escritos duas vezes com o mesmo placar saem (CORRIGE).
- **2013:** A tabela da página é a de 22 de setembro: os três jogos de depois (Diamond Stars 1-1 FC Johansen "[?!]" e RSLAF 3-0 FC Kallon em 25 de setembro e Diamond Stars 2-1 RSLAF em 20 de outubro, o jogo do título) não estão nela; por isso as linhas do RSLAF, do Diamond Stars, do FC Johansen e do FC Kallon têm 1 ou 2 jogos a menos que a soma. A classificação é a tabela da página, com o campeão em cima e sem vice.
- **2013:** O Diamond Stars x FC Johansen aparece duas vezes com o mesmo mando (0-0 em 22/09 e 1-1 em 25/09, este com "[?!]" na página): ficam os dois.
- **2019:** O ogol põe a temporada um ano depois (janeiro a julho de 2020; a RSSSF e a Wikipédia: 2019): as datas do ogol são lidas com o ano corrigido (outras_fontes.DESLOCA_ANO).
- **2019:** O ogol tem Mighty Blackpool 0-0 RSLAF em 21 de julho; a RSSSF diz que o jogo não foi jogado ("RSLAF dns", 26 de junho, "apparently not refixtured") e a tabela conta 23 jogos do Mighty Blackpool: fica a RSSSF.
- **2019:** A página e o ogol põem o East End Lions como mandante nos dois jogos com o Freetown City (0-0 em 21/03 e 4-0 em 06/07); a tabela fecha com os dois: fica o mando da página.
- **2021/22:** O ogol põe o turno (de abril a dezembro de 2021, antes e depois da parada pela Covid-19) em 2022: 75 jogos com o mesmo dia e mês e o ano 2022; a RSSSF lista os jogos em ordem, de 23 de abril de 2021 a 29 de maio de 2022 (a liga de 2021 começou depois da Division One de março de 2021, que dava o acesso a ela): fica a data da RSSSF (ler_rsssf.ANO_SEQUENCIAL). As rodadas "R1" e "R2" do ogol nesses jogos não valem (importar.OGOL_SEM_RODADA).
- **2021/22:** Dois jogos do ogol ficam sem par: Bai Bureh Warriors 3-0 East End Lions e Kallon FC 3-0 Bo Rangers, os placares dados fora de campo (a RSSSF: abandonados em 0-1 e 2-0, "awarded 3-0"), com o ano 2022 no lugar de 2021.
- **2021/22:** A página e o ogol põem o mesmo mandante nos dois jogos de Sierra Leone Police x Old Edwardians e de RSLAF x Sierra Leone Police; a tabela fecha com eles: fica o mando da página.
- **2023/24:** O ogol tem 0-0 em 4 jogos em que a RSSSF tem outro placar (jogos sem o resultado no ogol); a tabela da RSSSF fecha com os placares da RSSSF: ficam eles. No Diamond Stars x Bhantal (12/11/2023) a RSSSF tem 0-0 e o ogol 1-1; a tabela fecha com o 0-0.
- **2024/25:** O ogol tem 0-0 em 11 jogos em que a RSSSF tem outro placar (jogos sem o resultado no ogol); a tabela da RSSSF fecha com os placares da RSSSF: ficam eles.
- **2024/25:** Seis jogos de abril de 2025 têm no ogol a data marcada antes do adiamento (13 dias antes; em um, 26 dias): fica a da RSSSF.
- **2024/25:** O ogol tem Old Edwardians 0-0 Abacha City em 1º de março: é o jogo abandonado com 1-0 aos 77 minutos e completado no dia seguinte (1-0, "[remaining 13']"), que a RSSSF traz nas duas linhas.
- **2025/26:** Seis jogos do ogol ficam sem par: os adiados ("ADI", sem placar) de 4 e 6 de julho de 2026, que a RSSSF traz jogados nas datas novas.
- **2025/26:** Bai Bureh Warriors x Kamboi Eagles (22/11/2025): a RSSSF tem 2-0 e o ogol 2-1; a tabela da RSSSF fecha com o 2-0. O East End Lions x Bullom Stars tem no ogol a data de 4 de julho (adiado) e na RSSSF a de 16 de julho.

### Identidade dos clubes

Regras em `coleta/sle-1/clubes_sle.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Serra Leoa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("FC Kallon", "Bo Rangers", "Wilberforce
  Strikers").
- Os que mudaram de nome são um só, pela lista de campeões da RSSSF (sierchamp.html: "Kallon FC (includes Sierra
  Fisheries)") e pelas notas das páginas:
  FC Kallon = Sierra Fisheries ("Kallon FC (Sierra Fisheries)", "[ex- Sierra Fisheries]", 2000/01; "[formerly Sierra
  Fisheries]", 2005); Bo Rangers = Kakua Rangers (a mesma temporada chama o clube de Bo dos dois nomes: "Kakua Rangers
  0-1 Ports Authority" na 1ª rodada de 2000/01 e "Bo Rangers" na tabela; "8.Kakua Rangers [Bo]" nas tabelas de 2007/08 e
  "Bo Rangers" nos jogos; o mesmo em 2008/09 e 2009/10); Wilberforce Strikers = Central Parade = Cenegal FC ("Cenegal FC
  were renamed Central Parade FC", 2007/08; "Central Parade renamed Wilberforce Strikers at the halfway stage",
  2022/23); East End Tigers = Gem Stars ("Gem Stars were renamed East End Tigers", 2019); Freetonians SLIFA = Mount
  Aureol SLIFA ("Mount Aureol SLIFA were renamed Freetonians SLIFA", 2022/23); Bullom Stars = Lamboi ("Lamboi were
  renamed Bullom Stars", 2024/25); Mount Aureol = Mount Aureol Strikers = Mount Aureol Galaxy (a tabela e os jogos da
  mesma temporada, 2007/08 e 2008/09).
- Freetown City = Freetown United: a Wikipédia en ("Freetown City (includes Freetown United)", e o campeão de 1989 como
  Freetown City), a pesquisa de escopo e o ogol (que chama o Freetown City de 2021/22 a 2025/26 de "Freetown United" em
  parte dos jogos); a RSSSF não liga os dois (pendência no documentar.py).
- Nomes do ogol: "Kallon FC", "Bullom Stars FC", "Central Parade" (o Wilberforce Strikers, também depois da troca de
  nome), "Mount Aureol SLIFA" (o Freetonians SLIFA, também depois da troca), "Real Republicans Freetown".
- As seleções distritais de 1982 com o nome do clube que a página dá: "Port Loko District "Bai Bureh Warriors"" e
  "Kenema District "Kamboi Eagles"" (os mesmos clubes da tabela de 1990); "Bo District "Kakua Warriors"" fica como
  Kakua Warriors (a página não o liga ao Kakua Rangers).
- Separados (sem nota que os ligue): o Mount Aureol (1995/96 a 2008/09) e o Mount Aureol SLIFA (de 2021/22); o
  Kahunla Rangers de Kenema e o Bo Rangers; o Eastern Rangers (1995/96) e o Easton Rangers (os grupos de qualificação de
  2000/01, fora do escopo).
- Erros de digitação: "Kambul Eagles" (1995/96) é o Kamboi Eagles (o clube de Kenema que joga os anos de antes e de
  depois); "Gold Leopards" (1999/2000) é o Golf Leopards; "Napean Stars" é o Nepean Stars; "Ports Authroity" e "Port
  Authority" são o Ports Authority.
- Nomes com a cidade (nome igual ou genérico): Real Republicans de Freetown (o de Gana é o "Real Republicans" da
  gha-1), Ports Authority de Freetown (há o Gambia Ports Authority e o Nigerian Ports Authority); com o país: Young
  Professionals (Serra Leoa).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** antes de 1980, 2002 a 2004, 2007, 2015 a 2018 (não disputadas; 2016 a liga rebelde), a 2026/27 (em andamento), os grupos de qualificação de 2000/01 e o play-off deles, a Southern Province League de 1981, as copas (FA Cup, Super Cup), a 2ª divisão e os torneios regionais.
- **Edições sem jogos** (17): 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2012.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1980 a 2010 pela página de cada temporada da RSSSF, com parte dos jogos: só a final em 1980, a final e o 3º lugar em 1981, cinco jogos e a final em 2005, um jogo em 2005/06, cerca de 100 de 182 em 2007/08 e 112 em 2009/10. De 1983 a 1999 quase só o campeão (1983, 1985 a 1988, 1995, 1997 a 1999) ou o topo da tabela (1984, 1990, 1991, 1993); só a tabela em 1994, 1995/96 e 2011/12. Fonte que resolveria: o arquivo da Sierra Leone Football Association ou a imprensa de Freetown.
- Decisões do Guilherme (23/12, opção A): começa em 1980 (fora os nacionais não oficiais de 1967/68, 1975 e 1977 e os títulos do Western Area); 1986 com o Old Edwardians e 1995 com o Ports Authority (a Wikipédia dá o Sierra Fisheries e o Mighty Blackpool); fora a liga rebelde de 2016 e a 2002/03; rótulos da lista da RSSSF. Pelos precedentes, fora os grupos de qualificação de 2000/01 e a Southern Province League de 1981.
- 2013: a classificação é a tabela de 22/09 (os três jogos de depois, com o do título, não estão nela), sem vice; 2000: os dois grupos da fase final emendados, sem vice (não se conhece jogo entre os vencedores). 2009/10: quatro jogos repetidos saem; a página põe o mesmo mandante duas vezes em oito pares (e em cinco de 2007/08, um de 2013, um de 2019 e dois de 2021/22), sem outra fonte.
- Artilheiros com duas fontes só em 2000/01 (COD1-009; a 2007/08 tem o artilheiro nas duas fontes, mas sem o clube); autores dos gols quase só em 2011 (137 de 149); cartões, nenhum.
- Identidade a conferir: Freetown City = Freetown United (Wikipédia en e ogol; a RSSSF não liga os dois); Bo Rangers = Kakua Rangers; o Kakua Warriors (Bo District, 1982) separado; "Kambul Eagles" (1995/96) = Kamboi Eagles; Mount Aureol (até 2008/09) separado do Freetonians SLIFA (Mount Aureol SLIFA); "Maes" e "Kono" (1981) só com o nome da página. O ogol põe a 2019 um ano depois e o turno da 2021/22 em 2022, e tem 0-0 em jogos sem resultado (2023/24 e 2024/25).

## 10. Arquivos e comandos

Código em `coleta/sle-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato de Serra Leoa no ogol ("Liga da Serra Leoa") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional de Serra Leoa para data/coleta/sle-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Serra Leoa, em inglês ("Sierra Leone National Premier |
| `clubes_sle.py` | Identidade dos clubes de Serra Leoa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato de Serra Leoa: nomes reconhecidos e soma dos jogos x tabelas publicadas |
| `edicoes.py` | Edições do campeonato nacional de Serra Leoa (sle-1): de 1980 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional de Serra Leoa, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional de Serra Leoa e grava o pacote em data/coleta/sle-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato de Serra Leoa: trechos das páginas da RSSSF (data/coleta/sle-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (2ª fonte do campeonato de Serra Leoa; a ESPN não tem a liga). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Wikipédia do campeonato de Serra Leoa: a lista de campeões do artigo em inglês ("Sierra Leone National Premier |

- Fontes baixadas: `data/coleta/sle-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-sle-1/`.
- Pacote: `data/coleta/sle-1/pacote/`; relatório: `docs/coleta/sle-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sle-1/baixar_ogol.py
python coleta/sle-1/baixar_rsssf.py
python coleta/sle-1/baixar_wikipedia.py
python coleta/sle-1/importar.py
python coleta/sle-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py sle-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

