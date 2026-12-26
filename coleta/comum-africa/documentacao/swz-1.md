# Campeonato Essuatiniano (`swz-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/swz-1/pacote/`, do código `coleta/swz-1/` e do relatório `docs/coleta/swz-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 51, de 1971 a 2025/26; 22 sem jogos.
- **Jogos:** 4454 (4403 com placar); **gols:** 10782; **gols com autor:** 2174 (20%); **cartões:** 0.
- **Clubes:** 58; **artilheiros:** 9 edições com artilheiro (10 linhas, com empates).
- **Classificação final:** 51 edições; **tabelas publicadas guardadas para conferência:** 435 linhas.
- **No banco:** ainda não; **último commit do pacote:** 541ed9fe4.
- **Observação da competição:** Campeonato nacional de Essuatíni, a ex-Suazilândia (National Football League, Premier League, MTN Premier League), de 1971 a 2025/26, como a lista de campeões da RSSSF: 51 campeões. Ficam de fora 1969/70 (sem informação), 1973 e 1978-79 (campeão desconhecido) e 1998 (não houve campeonato: a troca de calendário). De 1971 a 1996 só o campeão ou a tabela final; jogos em 1997 e de 1999/00 em diante (os da 2011/12 pelo Soccerway).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional de Essuatíni (swz-1): de 1971 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): a 1ª divisão nacional (National Football League em 1971 e 1972, depois Premier
League, MTN Premier League desde 2003/04), como a lista da RSSSF (tabless/swazchamp.html, "Number of Known Titles
(51)"): 51 edições, todas com campeão. Ficam de fora 1969/70 ("no information available"), 1973 e 1978-79 (campeão "not
known"), 1998 (não houve campeonato: a troca de calendário) e 2026/27 (em andamento); as copas, a 2ª divisão (First
Division) e os play-offs de acesso (Promotion/Relegation Playoff de 2016/17, 2024/25 e 2025/26).

Temporadas como a RSSSF: ano civil de 1971 a 1997, menos a 1975/76; duas metades de 1998/99 em diante. O ogol rotula
até 1996/97 um ano antes ("1996/97" é o 1997) e é igual de 1998/99 em diante.

Dados por período (escopo):
- só o campeão: 1974, 1977 e 1980 a 1991; e, pela decisão do Guilherme (opção A), 1975/76 e 1993 (as tabelas da página
  são do meio da temporada) e 1994 e 1995 (a página só tem os 3 primeiros);
- tabela final, sem jogos: 1971, 1972, 1992 e 1996;
- 1997: a tabela de confrontos (240 jogos, com os 3 resultados dados) e a tabela final;
- 1998/99: a tabela final e um jogo só (o da última rodada que a página traz);
- os jogos rodada a rodada de 1999/00 a 2025/26; os da 2011/12 vêm do Soccerway (a página da RSSSF só tem a tabela
  final, que continua a classificação; soccerway.py, pesquisa de pendências de fonte de 25/12/2026); 2019/20
  abandonada (Covid-19) depois de 18 das 26 rodadas, com o Young Buffaloes campeão declarado (decisão do Guilherme,
  opção A).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (swaz71, swaz72, swaz92, swaz96, swaz97, swaz99, swaz00
a swaz09, swaz2010 a swaz2026; a swaz2010 é a 2009/10). trechos: [(página, linha inicial, linha final)]; linha inicial
0: logo depois do título da 1ª divisão ("Premier League", "MTN Premier League"; ler_rsssf.secao); linha final None: a
copa ou outra competição (FIM_PADRAO / FIM_SEMPRE). O ogol ("Campeonato de Essuatini") tem os jogos de 2014/15 e de
2017/18 em diante: 2ª fonte (data e placar), casado em outras_fontes. O Soccerway (soccerway.py) é a base dos jogos da
2011/12 e a 2ª fonte da pesquisa de 25/12 de 2004/05 a 2025/26 (só no relatório, explicacoes.py).
```

**Edições:** 51, de 1971 a 2025/26, como a lista de campeões da RSSSF (`swazchamp.html`, "Number of Known Titles (51)"): todas com campeão. Temporadas: ano civil de 1971 a 1997 (menos a 1975/76), duas metades de 1998/99 em diante. Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: a tabela final em 1971, 1972, 1992, 1996 e 2011/12, a tabela de confrontos em 1997, a tabela final e um jogo em 1998/99, os jogos rodada a rodada de 1999/00 em diante); ogol (Campeonato de Essuatini: os jogos de 2014/15 e de 2017/18 em diante, para conferir data, placar e mando); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão, conferida também com as listas fr e pt; a de artilheiros do artigo en; as tabelas dos artigos de temporada en e fr, 3ª fonte); Soccerway (os 132 jogos da 2011/12, que a RSSSF não traz, conferidos com a tabela final da RSSSF; de 2004/05 a 2025/26, 2ª fonte da pesquisa de pendências de fonte de 25/12/2026, com as diferenças no relatório de cada edição: fica a RSSSF).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas ("renamed", "formerly", "reverted"); fusão vira clube novo; vaga vendida não é o mesmo clube. Regras em `coleta/swz-1/clubes_swz.py`.

**Regras:** o placar é o da RSSSF (na 2011/12, o do Soccerway). A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar. Artilheiros só onde duas fontes se conferem (COD1-009).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 26.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 1999/00, 2000/01.
- **Edições sem tabela para conferir** (23): 1971, 1972, 1974, 1975/76, 1977, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1998/99.
- **Edições com menos jogos que o esperado:** 1999/00 (126 de 133), 2000/01 (124 de 132).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 5 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 367 | 33% | 0% | 33% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1328 | 98% | 0% | 100% | 0% | 0% | 0% | 56% | 0.0 |
| 2010s | 10 | 1482 | 100% | 0% | 90% | 0% | 0% | 0% | 12% | 0.0 |
| 2020s | 6 | 1277 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1971: 6 clubes
- 1972: 9 clubes
- 1974 a 1991: 1 clubes
- 1992: 12 clubes
- 1993 a 1995: 1 clubes
- 1996 a 1997: 16 clubes
- 1998/99: 14 clubes
- 1999/00 a 2009/10: 12 clubes
- 2010/11: 14 clubes
- 2011/12 a 2016/17: 12 clubes
- 2017/18 a 2019/20: 14 clubes
- 2020/21 a 2021/22: 16 clubes
- 2022/23 a 2024/25: 14 clubes
- 2025/26: 16 clubes

**Pontos por vitória:**

- 1971 a 1993: 2
- 1994 a 2025/26: 3

**Nome oficial:**

- 1971 a 1972: Swaziland National Football League
- 1974: Premier League
- 1975/76: National League (Castle Lager)
- 1977 a 1992: Premier League
- 1993: Castle League
- 1994 a 2002/03: Premier League
- 2003/04 a 2025/26: MTN Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1971 a 1972: sem jogos (só a tabela final)
- 1974 a 1991: sem jogos (só o campeão)
- 1992: sem jogos (só a tabela final)
- 1993 a 1995: sem jogos (só o campeão)
- 1996: sem jogos (só a tabela final)
- 1997: pontos corridos
- 1998/99: jogos incompletos (só um jogo da última rodada, o que a página traz)
- 1999/00 a 2001/02: pontos corridos
- 2002/03: pontos corridos + desempate
- 2003/04 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2002/03: Primeira fase (liga); Desempate do título (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 33 edições
- lista de campeões da RSSSF: 18 edições

**Observações das edições:**

- 1972: a tabela final ("Times of Swaziland", 22/12/1972) é a da Division 1, com o Mbabane City em 8 jogos (os outros 8 clubes, em 15)
- 1975/76: a página só traz a tabela publicada em 10/10/1975, do meio da temporada ("table columns do not add up correctly"): fica só o campeão (decisão do Guilherme, 23/12)
- 1985: a lista de campeões cita um jogo solto da temporada, que fica de fora (decisão do Guilherme, 23/12: um jogo isolado não descreve a edição)
- 1986: a lista de campeões cita um jogo solto da temporada, que fica de fora (decisão do Guilherme, 23/12: um jogo isolado não descreve a edição)
- 1990: a lista de campeões cita um jogo solto da temporada, que fica de fora (decisão do Guilherme, 23/12: um jogo isolado não descreve a edição)
- 1992: a tabela da página tem 13 gols de saldo a mais ("possibly error Mbabane City?"); o Mhlume FC e o Mhlume Peacemakers se fundiram no Mhlume United depois da temporada
- 1993: a página (swazcup93) só traz a tabela da Castle League publicada em 01/07/1993, do meio da temporada, e a linha "Champions: Mbabane Swallows": fica só o campeão (decisão do Guilherme, 23/12)
- 1994: a página só traz os 3 primeiros (XI Men in Flight, Mbabane Swallows e Mbabane Highlanders): fica só o campeão (decisão do Guilherme, 23/12)
- 1995: a página só traz os 3 primeiros (Mbabane Highlanders, XI Men in Flight e Manzini Wanderers): fica só o campeão (decisão do Guilherme, 23/12)
- 1997: os jogos são os da tabela de confrontos da página (240), sem data; "whether matches were home or away is not known": o mandante é o da linha, como a página põe; o título foi decidido no replay do Swallows x Highlanders, que acabou 0-0 e foi dado 0-2 ao Highlanders (jogador irregular do Swallows)
- 1998/99: a temporada começou tarde (troca de calendário: não houve campeonato em 1998); a tabela é a final ("According to Thembi's Sportscheduler")
- 2011/12: a página da RSSSF só traz a tabela final, sem os jogos: os 132 jogos vêm do Soccerway e fecham com ela
- 2019/20: temporada abandonada pela Covid-19 depois de 18 das 26 rodadas ("Table at abandonment"); a federação declarou o Young Buffaloes campeão e ninguém caiu ("no clubs relegated, top level extended to 16 clubs")

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Mbabane Highlanders: 13
- Mbabane Swallows: 8
- Royal Leopards: 8
- Manzini Wanderers: 6
- Green Mamba: 3
- Milling Hotspurs: 2
- Manzini Sundowns: 2
- Eleven Men in Flight: 2
- Young Buffaloes: 2
- Nsingizini Hotspurs: 2
- Juventus Kwaluseni: 1
- Peacemakers (Mhlume): 1
- Mhlambanyatsi Rovers: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1971 | Milling Hotspurs | Midas Mbabane City |
| 1972 | Milling Hotspurs | Hhohho Red Lions |
| 1974 | Mbabane Highlanders | — |
| 1975/76 | Mbabane Highlanders | — |
| 1977 | Juventus Kwaluseni | — |
| 1980 | Mbabane Highlanders | — |
| 1981 | Peacemakers (Mhlume) | — |
| 1982 | Mbabane Highlanders | — |
| 1983 | Manzini Wanderers | — |
| 1984 | Mbabane Highlanders | — |
| 1985 | Manzini Wanderers | — |
| 1986 | Mbabane Highlanders | — |
| 1987 | Manzini Wanderers | — |
| 1988 | Mbabane Highlanders | — |
| 1989 | Manzini Sundowns | — |
| 1990 | Manzini Sundowns | — |
| 1991 | Mbabane Highlanders | — |
| 1992 | Mbabane Highlanders | Manzini Sundowns |
| 1993 | Mbabane Swallows | — |
| 1994 | Eleven Men in Flight | — |
| 1995 | Mbabane Highlanders | — |
| 1996 | Eleven Men in Flight | Manzini Sundowns |
| 1997 | Mbabane Highlanders | Eleven Men in Flight |
| 1998/99 | Manzini Wanderers | Mbabane Highlanders |
| 1999/00 | Mbabane Highlanders | Green Mamba |
| 2000/01 | Mbabane Highlanders | Manzini Wanderers |
| 2001/02 | Manzini Wanderers | Mhlambanyatsi Rovers |
| 2002/03 | Manzini Wanderers | Mhlambanyatsi Rovers |
| 2003/04 | Mhlambanyatsi Rovers | Mbabane Highlanders |
| 2004/05 | Mbabane Swallows | Green Mamba |
| 2005/06 | Royal Leopards | Young Buffaloes |
| 2006/07 | Royal Leopards | Green Mamba |
| 2007/08 | Royal Leopards | Mbabane Highlanders |
| 2008/09 | Mbabane Swallows | Royal Leopards |
| 2009/10 | Young Buffaloes | Mbabane Swallows |
| 2010/11 | Green Mamba | Manzini Wanderers |
| 2011/12 | Mbabane Swallows | Royal Leopards |
| 2012/13 | Mbabane Swallows | Malanti Chiefs |
| 2013/14 | Royal Leopards | Mbabane Swallows |
| 2014/15 | Royal Leopards | Mbabane Swallows |
| 2015/16 | Royal Leopards | Mbabane Highlanders |
| 2016/17 | Mbabane Swallows | Young Buffaloes |
| 2017/18 | Mbabane Swallows | Young Buffaloes |
| 2018/19 | Green Mamba | Royal Leopards |
| 2019/20 | Young Buffaloes | Mbabane Swallows |
| 2020/21 | Royal Leopards | Young Buffaloes |
| 2021/22 | Royal Leopards | Mbabane Highlanders |
| 2022/23 | Green Mamba | Young Buffaloes |
| 2023/24 | Mbabane Swallows | Green Mamba |
| 2024/25 | Nsingizini Hotspurs | Royal Leopards |
| 2025/26 | Nsingizini Hotspurs | Manzini Sea Birds |

**Rebaixados marcados na classificação:** 62 em 27 edições (só onde a tabela publicada marca a queda); quem mais caiu: Midas Mbabane City (4), Umbelebele (4), Malanti Chiefs (4), Tambankulu Callies (3), Moneni Pirates (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1971: Swazi Rail Hawks -2
- 2000/01: Manzini Wanderers -3
- 2000/01: Manzini Sundowns +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/swz-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **swaz04 · 235:** «[abandoned at 0-0 early in» → «[abandoned at 0-0 early in 2nd half due to rain]»: a nota continuava na linha de baixo, ao lado de outro jogo
- **swaz04 · 236:** «2nd half due to rain]» → «»: o fim da nota de cima, que voltou para a linha dela

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 4)

- **2002/03 · swaz03:310:** [data = None, rodada = None] o play-off do título vem sem data na página (herdava a data e a rodada da última rodada da liga); a data é a do ogol
- **1999/00 · swaz00:161:** [descartado] a linha "[played later]" da rodada 12 é o mesmo jogo do "Moved Match [Mar 22]" (Leopards 1-0 Swallows): fica o de data
- **2006/07 · swaz07:248:** [oficial = (0, 2)] o "awarded 2-0" é a favor do Manzini Sundowns (o Swallows escalou um jogador irregular); a tabela conta 0-2 (placar em campo 1-1)
- **2016/17 · swaz2017:273:** [oficial = None] a nota diz "possibly later awarded 0-3", mas a tabela conta o 0-1 de campo

### Tabelas da página que não são da edição (`TABELAS_FORA`, 4)

- **2002/03 · swaz03:32:** a "Reported Final Table" tem erros que a própria página marca ("[??]": o Eleven Men in Flight soma 23 jogos em 22, o Royal Leopards tem 18 pontos com 4-7-11) e não fecha com os jogos; a classificação é a tabela da página "based on known and inferred results", que fecha
- **2002/03 · swaz03:41:** a "Reported Final Table" tem erros que a própria página marca ("[??]": o Eleven Men in Flight soma 23 jogos em 22, o Royal Leopards tem 18 pontos com 4-7-11) e não fecha com os jogos; a classificação é a tabela da página "based on known and inferred results", que fecha (a parte de baixo, separada pela linha que não se lê)
- **2002/03 · swaz03:295:** a "Reported Final Table" tem erros que a própria página marca ("[??]": o Eleven Men in Flight soma 23 jogos em 22, o Royal Leopards tem 18 pontos com 4-7-11) e não fecha com os jogos; a classificação é a tabela da página "based on known and inferred results", que fecha (repetida no fim da liga)
- **2002/03 · swaz03:304:** a "Reported Final Table" tem erros que a própria página marca ("[??]": o Eleven Men in Flight soma 23 jogos em 22, o Royal Leopards tem 18 pontos com 4-7-11) e não fecha com os jogos; a classificação é a tabela da página "based on known and inferred results", que fecha (repetida no fim da liga, a parte de baixo)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 40)

- **1977:** A lista da Wikipédia fr diz "De 1977 à 1979 : Inconnu"; a RSSSF, a Wikipédia en e a pt dão o Juventus (Kwaluseni): fica a RSSSF.
- **1999/00:** A tabela final da página "does not fit results" (a nota da própria RSSSF): a página traz 125 resultados e um jogo abandonado, dos 132 jogos, e alguns confrontos aparecem duas vezes com o mesmo mando enquanto outros faltam. As divergências com a tabela ficam, sem terceira fonte (a tabela da Wikipédia fr é a mesma da RSSSF); a classificação é a tabela final.
- **2000/01:** A tabela final ("according to African Soccer, in November 2001") não fecha com os 124 jogos que a página traz ("records of Swallows, Leopards, Rovers, Pirates (!), Mhlume, Delta and Nkomazi cannot be reconciled with reported results"); faltam 8 jogos, 7 deles listados como adiados ("ppd") sem o resultado depois. A tabela da RSSSF com os jogos conhecidos ("Table:", linha 277) fecha. A classificação é a tabela final.
- **2002/03:** O Manzini Wanderers e o Mhlambanyatsi Rovers empataram em 45 pontos na tabela informada e decidiram o título num play-off (Wanderers 1-0); a tabela da RSSSF com os jogos conhecidos e deduzidos dá 45 e 42. Cinco jogos são "inferred" (deduzidos da tabela pela RSSSF: Mhlume United x Mbabane Highlanders, Mhlambanyatsi Rovers x Mbabane Swallows, Mhlume United x Green Mamba, Mhlume United x Umbelebele e Manzini Wanderers x Green Mamba) e entram como a página põe.
- **2008/09:** O "Manchester United" da RSSSF (12º e rebaixado) é o "Mshingishingini" do Soccerway (os mesmos jogos): fica o nome da RSSSF, "Manchester United (Essuatíni)", sem localidade (pesquisa de 25/12/2026).
- **2008/09:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2011/12:** Os jogos do Soccerway vêm sem rodada (o feed não a dá); a classificação é a tabela final da RSSSF, que fecha com eles. Em 6 confrontos o Soccerway põe o mesmo mandante nos dois jogos (Mbabane Swallows x Malanti Chiefs, x Mbabane Highlanders, x Moneni Pirates e x Masibini Red Lions; Manzini Sundowns x Manzini Wanderers; Manzini Wanderers x Moneni Pirates): o mando desses 12 jogos é incerto (um dos dois está errado, sem outra fonte para dizer qual) e vai na observação de cada um; a tabela não depende do mando.
- **2006/07:** Mbabane Swallows x Mbabane Highlanders de 6/5/2007: abandonado aos 70' com 1-0 ("result allowed to stand"); a linha de 12/5 ("remaining 20'; Highlanders dns") é o resto do mesmo jogo, que não foi jogado: fica como não jogado, sem valer na tabela.
- **2006/07:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2014/15:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 5 jogos (Young Buffaloes x Manzini Sundowns, nos dois turnos; Moneni Pirates x Mbabane Highlanders; Manzini Sea Birds x Manzini Wanderers; Malanti Chiefs x Young Buffaloes); fica o mando da RSSSF.
- **2014/15:** Mbabane Swallows x Mbabane Highlanders (7/12/2014): a RSSSF dá 4-1 ("abandoned at 4-1 in 83' due to crowd trouble; match originally awarded to Swallows", depois um replay mandado e revogado) e o ogol 3-0 (o placar dado); a tabela da RSSSF conta o 4-1: fica a RSSSF.
- **2014/15:** Green Mamba x RSSC United (RSSSF 12/12/2014, ogol 3/10) e Moneni Pirates x Manzini Sundowns (RSSSF 25/10/2014, ogol 24/1/2015) ficam sem casar: as datas diferem em mais de 10 dias.
- **2014/15:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2017/18:** O ogol põe os 7 jogos da rodada de 23/12/2017 em 23/12/2018 (o ano errado), e o Mbabane Highlanders x Tambuti em 27/9 (a RSSSF: 25/10): ficam sem casar; os placares são os mesmos.
- **2017/18:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2018/19:** Quatro jogos do ogol têm outra data, a mais de 10 dias da RSSSF, e ficam sem casar (Matsapha United x Young Buffaloes, Matsapha United x Royal Leopards, Young Buffaloes x Tambuti e Mbabane Swallows x Manzini Sundowns, os mesmos placares); o ogol põe o 0-1 do Malanti Chiefs x Green Mamba no dia do jogo abandonado (25/4; o replay da RSSSF é de 5/5) e não tem o Tambuti x Vovovo de 24/3/2019.
- **2018/19:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2022/23:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Young Buffaloes x Royal Leopards, nos dois turnos); fica o mando da RSSSF.
- **2022/23:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2023/24:** Nove placares diferentes no ogol, sete deles na última rodada (4 e 5/5/2024); a tabela da RSSSF fecha com os placares dela: fica a RSSSF.
- **2023/24:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2024/25:** O ogol dá 0-0 em 35 jogos de setembro de 2024 a fevereiro de 2025 que a RSSSF tem com outro placar (o placar não preenchido do ogol, que tem 54 jogos 0-0 na edição); a tabela da RSSSF fecha com os placares dela: fica a RSSSF.
- **2024/25:** O ogol tem um Young Buffaloes 0-0 Mbabane Swallows em 6/11/2024, onde a RSSSF tem Young Buffaloes 1-2 Mbabane Highlanders, e não tem o Young Buffaloes 2-1 Ezulwini United de 5/2/2025: fica a RSSSF.
- **2024/25:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2025/26:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Royal Leopards x Amawele); fica o mando da RSSSF.
- **2025/26:** Ezulwini United x Mbabane Swallows (12/4/2026): a RSSSF dá 0-1 (vitória do Swallows) e o ogol "Mbabane Swallows 0-1 Ezulwini United" (o mando e o vencedor trocados); a tabela da RSSSF fecha: fica a RSSSF.
- **2025/26:** Ezulwini United x Royal Leopards (RSSSF 19/11/2025, ogol 29/10) fica sem casar; o ogol não tem o Rangers 0-1 Tabankulu Celtics de 11/2/2026.
- **2025/26:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2004/05:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): um placar diferente: Mbabane Highlanders x Manzini Sundowns de 30/10/2004, 1-1 na RSSSF e 1-0 no Soccerway (a tabela da RSSSF fecha com o 1-1). Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2005/06:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): Malanti Chiefs x RSSC United de 15/01/2006: o Soccerway troca o mando e o vencedor (RSSSF: Malanti Chiefs 0-1 RSSC United). Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2007/08:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2009/10:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2010/11:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2012/13:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): um placar diferente: Young Buffaloes x Masibini Red Lions de 20/04/2013, 4-3 na RSSSF e 3-1 no Soccerway (a tabela da RSSSF fecha com o 4-3). Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2013/14:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2015/16:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2016/17:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): o Young Buffaloes x Green Mamba (RSSSF 0-1 em 20/05/2017, "possibly later awarded 0-3") está 0-3 no Soccerway, em 25/05: apoia a nota de que o jogo foi dado 0-3 depois; a tabela da RSSSF conta o 0-1 de campo, que fica. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2019/20:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): um placar diferente: Manzini Sea Birds x Young Buffaloes de 25/01/2020, 0-1 na RSSSF (e no ogol) e 1-3 no Soccerway. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2020/21:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- **2021/22:** Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).

### Identidade dos clubes

Regras em `coleta/swz-1/clubes_swz.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Essuatíni: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Mbabane Highlanders", "Royal Leopards",
  "Manzini Sundowns"); as formas curtas das páginas ("Highlanders", "Wanderers", "D Sundowns", "XI MiF", "Happy Stars",
  1999/00; os nomes cortados em 10 letras da tabela de confrontos de 1997, "Mbabane Sw", "Midas MbaC") e os erros de
  digitação ("Mbababe Highlanders", "Mbanane Swallows", "Mblambanyatsi Rovers", "Monemi Pirates") vão para o mesmo clube.
- Os que mudaram de nome são um só, pelas notas da RSSSF:
  Manzini Sundowns = Denver Sundowns ("Denver Sundowns were renamed Manzini Sundowns", 2005/06; "Manzini Sundowns
  reverted to their former name Denver Sundowns", 2019/20; "Denver Sundowns were renamed Manzini Sundowns", 2025/26; a
  lista de campeões: "Denver Sundowns (Manzini) [renamed Manzini Sundowns in 2005]");
  Eleven Men in Flight = XI Men in Flight (o CK Survivors das divisões de baixo: "formerly Eleven Men in Flight");
  Umbelebele = Umbelebele FC = Umbelebele/Jomo Cosmos; Ubombo Sugar = Illovo FC ("Illovo were renamed Ubombo Sugar",
  2025/26); Sidvwashini United = Seven Dreams ("Seven Dreams were renamed Sidvwashini United", 2024/25); Tambankulu
  Callies (o "Callies" de 1996, rebaixado: o mesmo apelido); Royal Leopards = Leopards (1992); Young Buffaloes =
  Buffaloes (1996 e as formas curtas de 1999/00); Midas Mbabane City = Mbabane City (1971, 1972, 1992) = Midas City =
  Mbabane Midas City; Bhunya Black Aces = Bhunya Aces (1972); Masibini Red Lions = Red Lions (2012/13 em diante); Rangers
  (Shiselweni) = Rangers FC ("formerly known as Izigi Zendoda"); Vovovo = Vovovo FC (Motshane); Milling Hotspurs (1971,
  1972 e 2019/20 a 2021/22: o mesmo nome, sem nota que os separe).
- Fusões viram clube novo (como no ken-1): o Mhlume FC e o Peacemakers (Mhlume) se fundiram depois de 1992 no Mhlume
  United (= Mhlume FP United, 1996 e 1997), que em 2005 se fundiu com o Simunye FC no RSSC United ("Mhlume United and
  Simunye FC merged into RSSC United FC"); o Illovo saiu de uma fusão com o Ubombo Flyers ("formed in 2001 or 2002 out of
  a merger involving Ubombo Flyers"): o Ubombo Flyers (1996, 1997) fica à parte.
- Separados (decisão do Guilherme, 23/12, opção A): o Peacemakers (Mhlume), campeão de 1981 e fundido em 1992, e o Mhlume
  Peacemakers de 2019/20 e 2020/21, que é o Matsapha United de 2017/18 e 2018/19 com outro nome ("Matsapha United were
  bought by Mhlume Peacemakers"; "Matsapha United were renamed Mhlume Peacemakers"). Pela regra de 2019 em diante,
  "Mhlume Peacemakers" é o novo; o de 1992 é o "Peacemakers (Mhlume)" (o nome da lista de campeões).
- Vaga vendida não é o mesmo clube: o Nsingizini Hotspurs (comprou a vaga do Vovovo, 2022/23) e o Ezulwini United
  (comprou a do Tambuti, 2023/24) ficam à parte. O Hub Sundowns fica à parte do Manzini Sundowns (a fusão de 2005 só foi
  falada: os dois jogam juntos a liga de 2009/10 e 2010/11). O Black Swallows (Pigg's Peak) não é o Mbabane Swallows; o
  Hhohho Red Lions (1971, 1972) não é o Masibini Red Lions; o Mbabane Citizens (2018/19) não é o Midas Mbabane City.
- Nomes que se repetem em outros países ficam com o país, a região ou o bairro: "Manchester United (Essuatíni)",
  "Rangers (Shiselweni)", "Hellenic (Mangwaneni)" (o Hellenic da rsa-1 é o da Cidade do Cabo).
- Conferidos com o Soccerway (pesquisa de pendências de fonte de 25/12/2026): Umbelebele = Umbelebele Jomo Cosmos;
  Eleven Men in Flight = XI Men in Flight; Ubombo Sugar = Illovo; Manzini Sundowns = Denver Sundowns (coerente com as
  notas da RSSSF). O Soccerway separa o Seven Dreams do Sidvwashini United: fica a RSSSF ("renamed"). O "Manchester
  United (Essuatíni)" de 2008/09 é o "Mshingishingini" do Soccerway: só nota (o nome continua o da RSSSF, sem
  localidade). As grafias do Soccerway na 2011/12 ("Tambankulu", "Red Lions", "Hellenic") vão pelo soccerway.NOMES.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1969/70 ("no information available"), 1973 e 1978-79 (campeão "not known"), 1998 (não houve campeonato), 2026/27 (em andamento), as copas, a 2ª divisão (First Division), as ligas regionais e os play-offs de acesso ("Promotion/Relegation Playoff" de 2016/17, 2024/25 e 2025/26).
- **Edições sem jogos** (22): 1971, 1972, 1974, 1975/76, 1977, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1971 a 1996 pela lista de campeões e pelas poucas páginas de temporada da RSSSF: a tabela final em 1971, 1972, 1992 e 1996; só o campeão de 1974 a 1991 (sem página) e, pela decisão do Guilherme, em 1975/76, 1993 (tabelas do meio da temporada), 1994 e 1995 (só os 3 primeiros). 1997 pela tabela de confrontos (sem datas e sem o mando: "whether matches were home or away is not known"); 1998/99 com a tabela final e um jogo; 2011/12 só com a tabela. Fonte que resolveria: o Times of Swaziland, o Swazi Observer ou o arquivo da EFA/PLS.
- Decisões do Guilherme (23/12, opção A em todas): 1969/70, 1973 e 1978-79 fora (1998 não teve campeonato); 2019/20 (abandonada pela Covid-19) com o Young Buffaloes campeão declarado e a tabela da interrupção; os rótulos da RSSSF (o ogol rotula até 1996/97 um ano antes); os jogos soltos das notas da lista (1985, 1986, 1990) fora; 1997 pela tabela de confrontos com os resultados dados; o Peacemakers (Mhlume) de 1981 separado do Mhlume Peacemakers de 2019/20. Fora também as copas, a First Division e os play-offs de acesso (2016/17, 2024/25, 2025/26).
- 1999/00 ("does not fit results") e 2000/01 ("cannot be reconciled with reported results"; 8 jogos faltam) com a tabela final que não fecha com os jogos (sem terceira fonte); 2002/03 com a classificação pela tabela da RSSSF "based on known and inferred results" (a "Reported Final Table" tem erros que a página marca) e o título no play-off.
- Artilheiros com duas fontes em 6 anos (COD1-009: 2000/01, 2002/03, 2003/04, 2004/05, 2005/06 e 2013/14; 2011/12, 2012/13 e 2021/22 só na Wikipédia); autores dos gols em quase todos os jogos de 2003/04 a 2010/11 e em nenhum depois; cartões, nenhum.
- Identidade a conferir: Manzini Sundowns = Denver Sundowns; Eleven Men in Flight = XI Men in Flight; Ubombo Sugar = Illovo (o Ubombo Flyers separado); Sidvwashini United = Seven Dreams; Umbelebele = Umbelebele/Jomo Cosmos; Mhlume Peacemakers (2019/20) = Matsapha United, separado do Peacemakers (Mhlume) de 1992; Mhlume United e RSSC United, das fusões, à parte; Midas Mbabane City = Mbabane City de 1971, 1972 e 1992; Tambankulu Callies = Callies (1996); Young Buffaloes = Buffaloes (1996); Milling Hotspurs de 1971/72 = o de 2019/20 a 2021/22. O ogol chama o Mhlume Peacemakers de "Mhlume United", troca o mando em 8 jogos, põe uma rodada de 2017/18 no ano seguinte e dá 0-0 em 35 jogos de 2024/25. Nomes com a região: Hellenic (Mangwaneni) (o Hellenic da rsa-1), Rangers (Shiselweni), Manchester United (Essuatíni).
- Pendências de fonte (pesquisa de 25/12/2026) aplicadas em 26/12: a 2011/12 com os 132 jogos do Soccerway (soccerway.py), que fecham com a tabela da RSSSF; 12 jogos de 6 confrontos ficam com mando incerto. Artilheiros de 2021/22, 2023/24 e 2025/26 com duas fontes (imprensa e Wikipédia). Continuam abertos: os artilheiros de 2011/12, 2012/13, 2020/21, 2022/23 e 2024/25 (uma fonte só ou duvidosos); 1999/00, 2000/01 e 1971-1996 sem 2ª fonte (o Internet Archive estava fora do ar); e a 2021/22, em que a lista da liga na Wikipédia dá 23 gols e o artigo da temporada dá 26.

## 10. Arquivos e comandos

Código em `coleta/swz-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato de Essuatíni no ogol ("Campeonato de Essuatini", Premier League) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato de Essuatíni (ex-Suazilândia) para data/coleta/swz-1/rsssf/: a lista de |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Essuatíni, em inglês ("Premier League of Eswatini"), |
| `clubes_swz.py` | Identidade dos clubes de Essuatíni: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional de Essuatíni (swz-1): de 1971 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato de Essuatíni, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional de Essuatíni e grava o pacote em data/coleta/swz-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato de Essuatíni: trechos das páginas da RSSSF (data/coleta/swz-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF do campeonato de Essuatíni com o ogol (sem a ESPN, que não tem a liga). |
| `soccerway.py` | Soccerway (base Flashscore): os jogos da 2011/12, que a RSSSF não traz, e a 2ª fonte das temporadas de 2004/05 a |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/swz-1/wikipedia/en_<temporada>.txt, "Sports table"; |

- Fontes baixadas: `data/coleta/swz-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/swz-1/pacote/`; relatório: `docs/coleta/swz-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/swz-1/baixar_ogol.py
python coleta/swz-1/baixar_rsssf.py
python coleta/swz-1/baixar_wikipedia.py
python coleta/swz-1/importar.py
python coleta/swz-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py swz-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

