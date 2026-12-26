# Campeonato Essuatiniano (1ª divisão) — coleta de dados

Gerado por `python coleta/swz-1/importar.py`. Pacote em `data/coleta/swz-1/pacote/`.

**Edições:** 51, de 1971 a 2025/26, como a lista de campeões da RSSSF (`swazchamp.html`, "Number of Known Titles (51)"): todas com campeão. Temporadas: ano civil de 1971 a 1997 (menos a 1975/76), duas metades de 1998/99 em diante. Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Decisões do Guilherme (23/12, opção A em todas):** 2019/20 (abandonada pela Covid-19 depois de 18 das 26 rodadas) entra com o Young Buffaloes campeão, declarado pela federação, e a tabela da interrupção; os rótulos são os da RSSSF (o ogol rotula até 1996/97 um ano antes); 1969/70, 1973 e 1978-79 ficam de fora; 1975/76, 1993, 1994 e 1995 só com o campeão (as tabelas da página são do meio da temporada ou só os 3 primeiros); os jogos soltos das notas da lista (1985, 1986, 1990) não entram; 1997 pela tabela de confrontos, com os resultados dados (o Highlanders campeão pelo replay dado 0-2); o Peacemakers (Mhlume) de 1981 e 1992 separado do Mhlume Peacemakers de 2019/20 (ex-Matsapha United).

**Fora do pacote:** 1969/70 ("no information available"), 1973 e 1978-79 (campeão "not known"), 1998 (não houve campeonato), 2026/27 (em andamento), as copas, a 2ª divisão (First Division), as ligas regionais e os play-offs de acesso ("Promotion/Relegation Playoff" de 2016/17, 2024/25 e 2025/26).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: a tabela final em 1971, 1972, 1992, 1996 e 2011/12, a tabela de confrontos em 1997, a tabela final e um jogo em 1998/99, os jogos rodada a rodada de 1999/00 em diante); ogol (Campeonato de Essuatini: os jogos de 2014/15 e de 2017/18 em diante, para conferir data, placar e mando); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão, conferida também com as listas fr e pt; a de artilheiros do artigo en; as tabelas dos artigos de temporada en e fr, 3ª fonte); Soccerway (os 132 jogos da 2011/12, que a RSSSF não traz, conferidos com a tabela final da RSSSF; de 2004/05 a 2025/26, 2ª fonte da pesquisa de pendências de fonte de 25/12/2026, com as diferenças no relatório de cada edição: fica a RSSSF).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas ("renamed", "formerly", "reverted"); fusão vira clube novo; vaga vendida não é o mesmo clube. Regras em `coleta/swz-1/clubes_swz.py`.

**Regras:** o placar é o da RSSSF (na 2011/12, o do Soccerway). A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar. Artilheiros só onde duas fontes se conferem (COD1-009).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1971 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Milling Hotspurs | sem jogos (só a tabela final) |
| 1972 | 9 | 0 (0) | 0 | 0 | 0 / 0 | Milling Hotspurs | sem jogos (só a tabela final) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mbabane Highlanders | sem jogos (só o campeão) |
| 1975/76 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mbabane Highlanders | sem jogos (só o campeão) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Juventus Kwaluseni | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mbabane Highlanders | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Peacemakers (Mhlume) | sem jogos (só o campeão) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mbabane Highlanders | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Manzini Wanderers | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mbabane Highlanders | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Manzini Wanderers | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mbabane Highlanders | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Manzini Wanderers | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mbabane Highlanders | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Manzini Sundowns | sem jogos (só o campeão) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Manzini Sundowns | sem jogos (só o campeão) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mbabane Highlanders | sem jogos (só o campeão) |
| 1992 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Mbabane Highlanders | sem jogos (só a tabela final) |
| 1993 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mbabane Swallows | sem jogos (só o campeão) |
| 1994 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Eleven Men in Flight | sem jogos (só o campeão) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mbabane Highlanders | sem jogos (só o campeão) |
| 1996 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Eleven Men in Flight | sem jogos (só a tabela final) |
| 1997 | 16 | 240 (240) | 587 | 0 | 1 / 0 | Mbabane Highlanders | pontos corridos |
| 1998/99 | 14 | 1 (1) | 5 | 0 | 0 / 0 | Manzini Wanderers | jogos incompletos (só um jogo da última rodada, o que a página traz) |
| 1999/00 | 12 | 126 (133) | 320 | 0 | 0 / 1 | Mbabane Highlanders | pontos corridos |
| 2000/01 | 12 | 124 (132) | 251 | 1 | 1 / 1 | Mbabane Highlanders | pontos corridos |
| 2001/02 | 12 | 132 (132) | 319 | 0 | 1 / 0 | Manzini Wanderers | pontos corridos |
| 2002/03 | 12 | 131 (131) | 327 | 0 | 1 / 0 | Manzini Wanderers | pontos corridos + desempate |
| 2003/04 | 12 | 133 (133) | 317 | 243 | 1 / 0 | Mhlambanyatsi Rovers | pontos corridos |
| 2004/05 | 12 | 136 (136) | 309 | 248 | 1 / 0 | Mbabane Swallows | pontos corridos |
| 2005/06 | 12 | 135 (135) | 326 | 288 | 1 / 0 | Royal Leopards | pontos corridos |
| 2006/07 | 12 | 135 (135) | 307 | 244 | 1 / 0 | Royal Leopards | pontos corridos |
| 2007/08 | 12 | 136 (136) | 294 | 238 | 1 / 0 | Royal Leopards | pontos corridos |
| 2008/09 | 12 | 133 (133) | 332 | 243 | 1 / 0 | Mbabane Swallows | pontos corridos |
| 2009/10 | 12 | 133 (133) | 295 | 232 | 1 / 0 | Young Buffaloes | pontos corridos |
| 2010/11 | 14 | 185 (185) | 501 | 437 | 1 / 0 | Green Mamba | pontos corridos |
| 2011/12 | 12 | 132 (132) | 363 | 0 | 1 / 0 | Mbabane Swallows | pontos corridos |
| 2012/13 | 12 | 136 (136) | 355 | 0 | 1 / 0 | Mbabane Swallows | pontos corridos |
| 2013/14 | 12 | 134 (134) | 331 | 0 | 1 / 0 | Royal Leopards | pontos corridos |
| 2014/15 | 12 | 135 (135) | 366 | 0 | 1 / 0 | Royal Leopards | pontos corridos |
| 2015/16 | 12 | 132 (132) | 327 | 0 | 1 / 0 | Royal Leopards | pontos corridos |
| 2016/17 | 12 | 136 (136) | 346 | 0 | 1 / 0 | Mbabane Swallows | pontos corridos |
| 2017/18 | 14 | 182 (182) | 442 | 0 | 1 / 0 | Mbabane Swallows | pontos corridos |
| 2018/19 | 14 | 184 (184) | 393 | 0 | 1 / 0 | Green Mamba | pontos corridos |
| 2019/20 | 14 | 126 (126) | 302 | 0 | 1 / 0 | Young Buffaloes | pontos corridos |
| 2020/21 | 16 | 240 (240) | 568 | 0 | 1 / 0 | Royal Leopards | pontos corridos |
| 2021/22 | 16 | 243 (243) | 653 | 0 | 1 / 0 | Royal Leopards | pontos corridos |
| 2022/23 | 14 | 188 (188) | 437 | 0 | 1 / 0 | Green Mamba | pontos corridos |
| 2023/24 | 14 | 182 (182) | 435 | 0 | 1 / 0 | Mbabane Swallows | pontos corridos |
| 2024/25 | 14 | 183 (183) | 452 | 0 | 1 / 0 | Nsingizini Hotspurs | pontos corridos |
| 2025/26 | 16 | 241 (241) | 522 | 0 | 1 / 0 | Nsingizini Hotspurs | pontos corridos |

## Conferência e correções, edição a edição

### 1971

- sem ocorrências

### 1972

- a tabela final ("Times of Swaziland", 22/12/1972) é a da Division 1, com o Mbabane City em 8 jogos (os outros 8 clubes, em 15)

### 1974

- sem ocorrências

### 1975/76

- a página só traz a tabela publicada em 10/10/1975, do meio da temporada ("table columns do not add up correctly"): fica só o campeão (decisão do Guilherme, 23/12)

### 1977

- A lista da Wikipédia fr diz "De 1977 à 1979 : Inconnu"; a RSSSF, a Wikipédia en e a pt dão o Juventus (Kwaluseni): fica a RSSSF.

### 1980

- sem ocorrências

### 1981

- sem ocorrências

### 1982

- sem ocorrências

### 1983

- sem ocorrências

### 1984

- sem ocorrências

### 1985

- a lista de campeões cita um jogo solto da temporada, que fica de fora (decisão do Guilherme, 23/12: um jogo isolado não descreve a edição)

### 1986

- a lista de campeões cita um jogo solto da temporada, que fica de fora (decisão do Guilherme, 23/12: um jogo isolado não descreve a edição)

### 1987

- sem ocorrências

### 1988

- sem ocorrências

### 1989

- sem ocorrências

### 1990

- a lista de campeões cita um jogo solto da temporada, que fica de fora (decisão do Guilherme, 23/12: um jogo isolado não descreve a edição)

### 1991

- sem ocorrências

### 1992

- a tabela da página tem 13 gols de saldo a mais ("possibly error Mbabane City?"); o Mhlume FC e o Mhlume Peacemakers se fundiram no Mhlume United depois da temporada

### 1993

- a página (swazcup93) só traz a tabela da Castle League publicada em 01/07/1993, do meio da temporada, e a linha "Champions: Mbabane Swallows": fica só o campeão (decisão do Guilherme, 23/12)

### 1994

- a página só traz os 3 primeiros (XI Men in Flight, Mbabane Swallows e Mbabane Highlanders): fica só o campeão (decisão do Guilherme, 23/12)

### 1995

- a página só traz os 3 primeiros (Mbabane Highlanders, XI Men in Flight e Manzini Wanderers): fica só o campeão (decisão do Guilherme, 23/12)

### 1996

- sem ocorrências

### 1997

- os jogos são os da tabela de confrontos da página (240), sem data; "whether matches were home or away is not known": o mandante é o da linha, como a página põe; o título foi decidido no replay do Swallows x Highlanders, que acabou 0-0 e foi dado 0-2 ao Highlanders (jogador irregular do Swallows)
- decidido fora de campo — Mbabane Swallows Mbabane Highlanders (s/d): awarded 0-2
- decidido fora de campo — Simunye FC Eleven Men in Flight (s/d): awarded 2-0
- decidido fora de campo — Usushwana Rhinos Green Mamba (s/d): awarded 0-2

### 1998/99

- jogos incompletos (só um jogo da última rodada, o que a página traz)
- a temporada começou tarde (troca de calendário: não houve campeonato em 1998); a tabela é a final ("According to Thembi's Sportscheduler")

### 1999/00

- A tabela final da página "does not fit results" (a nota da própria RSSSF): a página traz 125 resultados e um jogo abandonado, dos 132 jogos, e alguns confrontos aparecem duas vezes com o mesmo mando enquanto outros faltam. As divergências com a tabela ficam, sem terceira fonte (a tabela da Wikipédia fr é a mesma da RSSSF); a classificação é a tabela final.
- tabela publicada x jogos — swaz00:16: Mbabane Highlanders tabela [22, 15, 7, 0, 38, 12] jogos [21, 14, 7, 0, 37, 12] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz00:16: Green Mamba tabela [22, 12, 9, 1, 36, 15] jogos [21, 11, 9, 1, 35, 16] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz00:16: Mbabane Swallows tabela [22, 10, 7, 5, 28, 14] jogos [23, 10, 7, 6, 30, 16] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz00:16: Manzini Wanderers tabela [22, 10, 6, 6, 35, 21] jogos [21, 10, 6, 5, 37, 20] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz00:16: Young Buffaloes tabela [22, 9, 8, 5, 28, 18] jogos [21, 9, 7, 5, 28, 18] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz00:16: Mhlume United tabela [22, 9, 6, 7, 32, 23] jogos [20, 8, 5, 7, 28, 20] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz00:16: Mhlambanyatsi Rovers tabela [22, 7, 8, 7, 25, 21] jogos [21, 8, 7, 6, 26, 20] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz00:16: Manzini Sundowns tabela [22, 5, 12, 5, 25, 24] jogos [19, 3, 11, 5, 18, 22] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz00:16: Nkomazi Sundowns tabela [22, 6, 7, 9, 28, 28] jogos [21, 5, 7, 9, 28, 30] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz00:16: Royal Leopards tabela [22, 6, 3, 13, 26, 29] jogos [20, 6, 3, 11, 25, 26] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz00:16: Eleven Men in Flight tabela [22, 3, 6, 13, 17, 35] jogos [21, 3, 6, 12, 17, 32] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz00:16: Gege Happy Stars tabela [22, 0, 1, 21, 12, 91] jogos [21, 0, 1, 20, 11, 88] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- corrigido — Royal Leopards x Mbabane Swallows (None): a linha "[played later]" da rodada 12 é o mesmo jogo do "Moved Match [Mar 22]" (Leopards 1-0 Swallows): fica o de data
- abandonado/suspenso, sem valer — Manzini Wanderers Young Buffaloes (1999-09-18): abd in 85' at 1-0

### 2000/01

- A tabela final ("according to African Soccer, in November 2001") não fecha com os 124 jogos que a página traz ("records of Swallows, Leopards, Rovers, Pirates (!), Mhlume, Delta and Nkomazi cannot be reconciled with reported results"); faltam 8 jogos, 7 deles listados como adiados ("ppd") sem o resultado depois. A tabela da RSSSF com os jogos conhecidos ("Table:", linha 277) fecha. A classificação é a tabela final.
- tabela publicada x jogos — swaz01:16: Mbabane Highlanders tabela [22, 15, 3, 4, 33, 14] jogos [21, 15, 2, 4, 33, 14] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz01:16: Manzini Wanderers tabela [22, 12, 9, 1, 36, 15] jogos [22, 11, 9, 2, 35, 16] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz01:16: Mbabane Swallows tabela [22, 12, 4, 6, 26, 11] jogos [22, 12, 5, 5, 27, 12] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz01:16: Green Mamba tabela [22, 8, 8, 6, 21, 14] jogos [18, 7, 5, 6, 17, 12] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz01:16: Royal Leopards tabela [22, 8, 6, 8, 21, 22] jogos [22, 8, 6, 8, 22, 22] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz01:16: Young Buffaloes tabela [22, 8, 6, 8, 27, 33] jogos [20, 8, 5, 7, 24, 28] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz01:16: Manzini Sundowns tabela [22, 6, 8, 8, 16, 23] jogos [19, 4, 7, 8, 12, 18] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz01:16: Moneni Pirates tabela [22, 7, 3, 12, 14, 21] jogos [20, 5, 6, 9, 11, 19] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz01:16: Mhlambanyatsi Rovers tabela [22, 5, 7, 10, 21, 23] jogos [21, 5, 6, 10, 22, 24] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz01:16: Mhlume United tabela [22, 4, 9, 9, 17, 35] jogos [21, 4, 8, 9, 16, 32] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz01:16: Delta Stars tabela [22, 4, 7, 11, 14, 24] jogos [22, 4, 7, 11, 15, 23] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — swaz01:16: Nkomazi Sundowns tabela [22, 4, 7, 11, 19, 36] jogos [20, 5, 6, 9, 17, 31] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- provável jogo da diferença: Delta Stars 2-3 Manzini Wanderers (2000-10-15, swaz01:60); com 1-4 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- decidido fora de campo — Mbabane Highlanders Moneni Pirates (2000-10-22): awarded 2-0; Pirates assaulted referee
- decidido fora de campo — Manzini Wanderers Nkomazi Sundowns (2000-11-26): awarded 0-2, Wanderers fans threw can at referee

### 2001/02

- W.O./pontos para o mandante — Mhlume United Pastor Limited (2001-12-05): bt; 2-1?
- W.O./pontos para o visitante — Moneni Pirates Mbabane Swallows (2002-01-19): lt
- W.O./pontos para o mandante — Young Buffaloes Moneni Pirates (2002-02-03): bt
- decidido fora de campo — Pastor Limited Moneni Pirates (2002-03-16): awarded 0-2, originally 1-0, ineligible player

### 2002/03

- O Manzini Wanderers e o Mhlambanyatsi Rovers empataram em 45 pontos na tabela informada e decidiram o título num play-off (Wanderers 1-0); a tabela da RSSSF com os jogos conhecidos e deduzidos dá 45 e 42. Cinco jogos são "inferred" (deduzidos da tabela pela RSSSF: Mhlume United x Mbabane Highlanders, Mhlambanyatsi Rovers x Mbabane Swallows, Mhlume United x Green Mamba, Mhlume United x Umbelebele e Manzini Wanderers x Green Mamba) e entram como a página põe.
- ogol: 1 jogos casados (edição 92663 do ogol, 1 jogos)
- corrigido — Manzini Wanderers x Mhlambanyatsi Rovers (None): o play-off do título vem sem data na página (herdava a data e a rodada da última rodada da liga); a data é a do ogol
- tabela swaz03:32 fora da conferência: a "Reported Final Table" tem erros que a própria página marca ("[??]": o Eleven Men in Flight soma 23 jogos em 22, o Royal Leopards tem 18 pontos com 4-7-11) e não fecha com os jogos; a classificação é a tabela da página "based on known and inferred results", que fecha
- tabela swaz03:41 fora da conferência: a "Reported Final Table" tem erros que a própria página marca ("[??]": o Eleven Men in Flight soma 23 jogos em 22, o Royal Leopards tem 18 pontos com 4-7-11) e não fecha com os jogos; a classificação é a tabela da página "based on known and inferred results", que fecha (a parte de baixo, separada pela linha que não se lê)
- tabela swaz03:295 fora da conferência: a "Reported Final Table" tem erros que a própria página marca ("[??]": o Eleven Men in Flight soma 23 jogos em 22, o Royal Leopards tem 18 pontos com 4-7-11) e não fecha com os jogos; a classificação é a tabela da página "based on known and inferred results", que fecha (repetida no fim da liga)
- tabela swaz03:304 fora da conferência: a "Reported Final Table" tem erros que a própria página marca ("[??]": o Eleven Men in Flight soma 23 jogos em 22, o Royal Leopards tem 18 pontos com 4-7-11) e não fecha com os jogos; a classificação é a tabela da página "based on known and inferred results", que fecha (repetida no fim da liga, a parte de baixo)

### 2003/04

- abandonado/suspenso, sem valer — Young Buffaloes Green Mamba (2004-02-14): abandoned at 0-0 early in 2nd half due to rain

### 2004/05

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): um placar diferente: Mbabane Highlanders x Manzini Sundowns de 30/10/2004, 1-1 na RSSSF e 1-0 no Soccerway (a tabela da RSSSF fecha com o 1-1). Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- abandonado/suspenso, sem valer — Mbabane Swallows Royal Leopards (2004-11-07): abandoned at 1-0 due to thunderstorm
- abandonado/suspenso, sem valer — Hub Sundowns Mbabane Highlanders (2004-11-19): abandoned at 1-1 in 2nd half due to riots involving Swallows and Highlanders fans
- abandonado/suspenso, sem valer — Mhlambanyatsi Rovers Manzini Wanderers (2005-01-22): abandoned at 1-1 in 60'
- não jogado — Hub Sundowns Mhlambanyatsi Rovers (2005-04-02): annulled; originally 1-3; Rovers did not wear proper kit (with MTN logo) in first half
- decidido fora de campo — Mhlume United Green Mamba (2005-04-23): awarded 2-0; originally 0-2 but Mhlume won a protest on eligibility of Nkosingiphile Dlamini; Mamba appealed

### 2005/06

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): Malanti Chiefs x RSSC United de 15/01/2006: o Soccerway troca o mando e o vencedor (RSSSF: Malanti Chiefs 0-1 RSSC United). Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- decidido fora de campo — RSSC United Mbabane Highlanders (2005-12-03): awarded 2-0; abandoned at 1-0 in 85' after Highlanders fans attacked referees
- abandonado/suspenso, sem valer — RSSC United Manzini Sundowns (2006-03-25): abandoned at 0-0 due to failing floodlight
- abandonado/suspenso, sem valer — Young Buffaloes Royal Leopards (2006-04-22): abandoned at 0-0 in 20' due to failing floodlight
- abandonado/suspenso, sem valer — Mbabane Swallows Mhlambanyatsi Rovers (2006-05-06): abandoned at 1-0 in 80' due to failing floodlights

### 2006/07

- Mbabane Swallows x Mbabane Highlanders de 6/5/2007: abandonado aos 70' com 1-0 ("result allowed to stand"); a linha de 12/5 ("remaining 20'; Highlanders dns") é o resto do mesmo jogo, que não foi jogado: fica como não jogado, sem valer na tabela.
- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- corrigido — Mbabane Swallows x Manzini Sundowns (2007-01-27): o "awarded 2-0" é a favor do Manzini Sundowns (o Swallows escalou um jogador irregular); a tabela conta 0-2 (placar em campo 1-1)
- abandonado/suspenso, sem valer — Mbabane Highlanders Midas Mbabane City (2006-10-21): abandoned at 0-1 in 60' due to rain
- decidido fora de campo — Mbabane Swallows Manzini Sundowns (2007-01-27): awarded 2-0; originally 1-1; Swallows fielded Zimbabwean signing Stanford Ncube, whose work permit states he is at Highlanders
- abandonado/suspenso, sem valer — Eleven Men in Flight Manzini Wanderers (2007-04-21): abandoned at 0-0 in 80' due to poor light
- não jogado — Mbabane Swallows Mbabane Highlanders (2007-05-12): remaining 20'; Highlanders dns; charges against Highlanders dropped on Jun 21

### 2007/08

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- abandonado/suspenso, sem valer — Mbabane Swallows Midas Mbabane City (2007-11-24): abandoned at 0-0 in 54' due to fog
- anulado — Mbabane Swallows 2-1 Young Buffaloes (2008-01-16): annulled
- abandonado/suspenso, sem valer — Mbabane Highlanders Ubombo Sugar (2008-02-15): abandoned at 1-0 in 40' due to floodlight failure
- abandonado/suspenso, sem valer — Mhlambanyatsi Rovers Manzini Wanderers (2008-03-22): abandoned in 83' due to rain and lightning

### 2008/09

- O "Manchester United" da RSSSF (12º e rebaixado) é o "Mshingishingini" do Soccerway (os mesmos jogos): fica o nome da RSSSF, "Manchester United (Essuatíni)", sem localidade (pesquisa de 25/12/2026).
- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- abandonado/suspenso, sem valer — Mbabane Swallows Manzini Sundowns (2009-01-24): abandoned at 1-0 in 41' due to faulty lights
- decidido fora de campo — Umbelebele Manzini Wanderers (2009-04-22): awarded 0-2; Umbelebele dns

### 2009/10

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- abandonado/suspenso, sem valer — Eleven Men in Flight Hub Sundowns (2009-12-04)
- decidido fora de campo — Malanti Chiefs 2-0 Eleven Men in Flight (2009-12-12): match abandoned; either awarded 2-0 or replayed later with that score

### 2010/11

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- abandonado/suspenso, sem valer — Hub Sundowns Umbelebele (2010-11-16): abandoned at 0-0 in 20' due to waterlogged pitch
- decidido fora de campo — Moneni Pirates Hellenic (Mangwaneni) (2011-04-15): awarded 0-2 on May 19; originally 0-0; Pirates used ineligible player (Clenboy Dube)
- abandonado/suspenso, sem valer — Hellenic (Mangwaneni) Mhlambanyatsi Rovers (2011-05-07): abandoned at 0-0 in 20' due to heavy rain
- abandonado/suspenso, sem valer — Moneni Pirates Mbabane Highlanders (2011-05-13): abandoned at 0-0 in 18' due to faulty lighting system

### 2011/12

- Os jogos do Soccerway vêm sem rodada (o feed não a dá); a classificação é a tabela final da RSSSF, que fecha com eles. Em 6 confrontos o Soccerway põe o mesmo mandante nos dois jogos (Mbabane Swallows x Malanti Chiefs, x Mbabane Highlanders, x Moneni Pirates e x Masibini Red Lions; Manzini Sundowns x Manzini Wanderers; Manzini Wanderers x Moneni Pirates): o mando desses 12 jogos é incerto (um dos dois está errado, sem outra fonte para dizer qual) e vai na observação de cada um; a tabela não depende do mando.
- a página da RSSSF só traz a tabela final, sem os jogos: os 132 jogos vêm do Soccerway e fecham com ela
- Soccerway: base dos jogos (132 jogos, de 2011-09-10 a 2012-05-06), conferidos com a tabela final da RSSSF

### 2012/13

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): um placar diferente: Young Buffaloes x Masibini Red Lions de 20/04/2013, 4-3 na RSSSF e 3-1 no Soccerway (a tabela da RSSSF fecha com o 4-3). Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- abandonado/suspenso, sem valer — Young Buffaloes Green Mamba (2012-09-15): abandoned at 0-0
- abandonado/suspenso, sem valer — Royal Leopards Manzini Wanderers (2013-01-12): abandoned at 1-0 in 62' due to light failure
- abandonado/suspenso, sem valer — Moneni Pirates Green Mamba (2013-03-27): abandoned at 0-0 in 23' due to poor light
- decidido fora de campo — Masibini Red Lions Mbabane Highlanders (2013-04-28): awarded 0-2, Red Lions dns
- abandonado/suspenso, sem valer — Midas Mbabane City Royal Leopards (2013-04-28): abandoned at 0-0 in 84' due to high court injunction

### 2013/14

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- abandonado/suspenso, sem valer — Malanti Chiefs Umbelebele (2013-10-26): abandoned at 1-0 in 58'
- abandonado/suspenso, sem valer — Royal Leopards Mbabane Swallows (2014-02-26): abandoned at 0-0 in 3' due to malfunctioning floodlights
- decidido fora de campo — Umbelebele Malanti Chiefs (2014-03-29): awarded 0-2, field insufficiently prepared by home team; likely to be awarded 0-2

### 2014/15

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 5 jogos (Young Buffaloes x Manzini Sundowns, nos dois turnos; Moneni Pirates x Mbabane Highlanders; Manzini Sea Birds x Manzini Wanderers; Malanti Chiefs x Young Buffaloes); fica o mando da RSSSF.
- Mbabane Swallows x Mbabane Highlanders (7/12/2014): a RSSSF dá 4-1 ("abandoned at 4-1 in 83' due to crowd trouble; match originally awarded to Swallows", depois um replay mandado e revogado) e o ogol 3-0 (o placar dado); a tabela da RSSSF conta o 4-1: fica a RSSSF.
- Green Mamba x RSSC United (RSSSF 12/12/2014, ogol 3/10) e Moneni Pirates x Manzini Sundowns (RSSSF 25/10/2014, ogol 24/1/2015) ficam sem casar: as datas diferem em mais de 10 dias.
- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- ogol: 125 jogos casados (edição 93171 do ogol, 132 jogos)
- placar diferente no ogol — Mbabane Swallows x Mbabane Highlanders (2014-12-07): RSSSF 4-1, ogol 3-0; fica o da RSSSF
- abandonado/suspenso, sem valer — Mbabane Swallows Manzini Sea Birds (2014-09-13): abandoned at 1-1 in 81' due to faulty lights
- abandonado/suspenso, sem valer — Young Buffaloes Green Mamba (2014-10-03): abandoned at 1-0 in 53' due to floodlight failure
- abandonado/suspenso, sem valer — Manzini Wanderers Moneni Pirates (2014-11-30): abandoned at 0-0 at half-time due to heavy rain
- decidido fora de campo — Mbabane Highlanders Royal Leopards (2015-04-14): awarded 0-3; Highlanders showed late
- decidido fora de campo — RSSC United Young Buffaloes (2015-05-09): awarded 0-3, RSSC dns

### 2015/16

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).

### 2016/17

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): o Young Buffaloes x Green Mamba (RSSSF 0-1 em 20/05/2017, "possibly later awarded 0-3") está 0-3 no Soccerway, em 25/05: apoia a nota de que o jogo foi dado 0-3 depois; a tabela da RSSSF conta o 0-1 de campo, que fica. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- corrigido — Young Buffaloes x Green Mamba (2017-05-20): a nota diz "possibly later awarded 0-3", mas a tabela conta o 0-1 de campo
- abandonado/suspenso, sem valer — Masibini Red Lions Mbabane Swallows (2016-11-01): abandoned at 1-2 in 21' due to power failure
- abandonado/suspenso, sem valer — Royal Leopards Manzini Sea Birds (2016-11-05): abandoned at 1-1 in 63' due to power failure
- abandonado/suspenso, sem valer — Green Mamba Tambuti (2016-11-12): abandoned at 1-1 in 87' due to power failure
- abandonado/suspenso, sem valer — Masibini Red Lions Manzini Wanderers (2016-11-30): abandoned at 0-1 in 22' due to lightning

### 2017/18

- O ogol põe os 7 jogos da rodada de 23/12/2017 em 23/12/2018 (o ano errado), e o Mbabane Highlanders x Tambuti em 27/9 (a RSSSF: 25/10): ficam sem casar; os placares são os mesmos.
- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- ogol: 174 jogos casados (edição 125229 do ogol, 182 jogos)
- data diferente no ogol — Manzini Sundowns x Matsapha United: RSSSF 2018-02-08, ogol 2018-01-30; fica a da RSSSF

### 2018/19

- Quatro jogos do ogol têm outra data, a mais de 10 dias da RSSSF, e ficam sem casar (Matsapha United x Young Buffaloes, Matsapha United x Royal Leopards, Young Buffaloes x Tambuti e Mbabane Swallows x Manzini Sundowns, os mesmos placares); o ogol põe o 0-1 do Malanti Chiefs x Green Mamba no dia do jogo abandonado (25/4; o replay da RSSSF é de 5/5) e não tem o Tambuti x Vovovo de 24/3/2019.
- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- ogol: 177 jogos casados (edição 133900 do ogol, 182 jogos)
- data diferente no ogol — Malanti Chiefs x Young Buffaloes: RSSSF 2019-05-08, ogol 2019-04-28; fica a da RSSSF
- decidido fora de campo — Moneni Pirates Mbabane Citizens (2018-09-15): awarded 3-0; abandoned at 2-0 in 54'; Citizens had only six players left
- decidido fora de campo — Matsapha United Royal Leopards (2018-11-21): awarded 3-0; abandoned at half-time due to crowd trouble
- decidido fora de campo — Manzini Sea Birds Moneni Pirates (2018-11-10): awarded 3-0, originally 1-1
- abandonado/suspenso, sem valer — Tambuti Vovovo (2019-03-05): abandoned at 0-0 due to power failure
- abandonado/suspenso, sem valer — Malanti Chiefs Green Mamba (2019-04-25): abandoned in 65' after Malanti forward Papy Fatty collapsed and died on the way to hospital.  RIP

### 2019/20

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): um placar diferente: Manzini Sea Birds x Young Buffaloes de 25/01/2020, 0-1 na RSSSF (e no ogol) e 1-3 no Soccerway. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- temporada abandonada pela Covid-19 depois de 18 das 26 rodadas ("Table at abandonment"); a federação declarou o Young Buffaloes campeão e ninguém caiu ("no clubs relegated, top level extended to 16 clubs")
- ogol: 125 jogos casados (edição 160470 do ogol, 125 jogos)
- decidido fora de campo — Malanti Chiefs Manzini Wanderers (2019-11-02): awarded 3-0; originally 0-1, Wanderers fielded ineligible player
- abandonado/suspenso, sem valer — Young Buffaloes Black Swallows (2019-12-07): abandoned at 1-0 in 75' due to rain

### 2020/21

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- ogol: 240 jogos casados (edição 163921 do ogol, 240 jogos)
- decidido fora de campo — Mhlume Peacemakers Moneni Pirates (2020-12-12): not played; awarded 3-0
- decidido fora de campo — Manzini Sea Birds Black Swallows (2020-12-13): awarded 3-0, Black Swallows forfeited
- decidido fora de campo — Royal Leopards Mbabane Swallows (2021-04-11): awarded 3-0, Swallows showed without player cards

### 2021/22

- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- ogol: 240 jogos casados (edição 166133 do ogol, 240 jogos)
- decidido fora de campo — Tinyosi Tambuti (2022-01-22): awarded 3-0; not played due to colour clash shirts
- abandonado/suspenso, sem valer — Mbabane Highlanders Malanti Chiefs (2022-05-08): abandoned at 1-1 in 81' due to bad weather
- abandonado/suspenso, sem valer — Mbabane Swallows Tambankulu Callies (2022-05-08): abandoned at 2-0 in 48' due to bad weather
- abandonado/suspenso, sem valer — Green Mamba Moneni Pirates (2022-05-08): abandoned at 2-0 in 65' due to bad weather

### 2022/23

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Young Buffaloes x Royal Leopards, nos dois turnos); fica o mando da RSSSF.
- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- ogol: 180 jogos casados (edição 180008 do ogol, 182 jogos)
- abandonado/suspenso, sem valer — Nsingizini Hotspurs Tambuti (2022-10-25): abandoned at 0-0 in 13' due to light failure
- decidido fora de campo — Nsingizini Hotspurs Tambuti (2022-11-30): replay; awarded 3-0, Tambuti dns; jogo repetido (o primeiro foi suspenso)
- abandonado/suspenso, sem valer — Young Buffaloes Royal Leopards (2022-12-17): abandoned at 1-1 in 74' due to heavy rain
- abandonado/suspenso, sem valer — Tambuti Manzini Sundowns (2022-12-17): abandoned at 0-1 in second half due to heavy rain
- abandonado/suspenso, sem valer — Madlenya Manzini Sea Birds (2023-02-03): abandoned at 2-0 at half-time; no security and paramedics
- abandonado/suspenso, sem valer — Young Buffaloes Nsingizini Hotspurs (2023-02-26): abandoned at 0-0 at half-time due to heavy rain
- abandonado/suspenso, sem valer — Young Buffaloes Green Mamba (2023-04-29): abandoned at 1-1 in 49' due to rain

### 2023/24

- Nove placares diferentes no ogol, sete deles na última rodada (4 e 5/5/2024); a tabela da RSSSF fecha com os placares dela: fica a RSSSF.
- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- ogol: 182 jogos casados (edição 180009 do ogol, 182 jogos)
- placar diferente no ogol — Mbabane Highlanders x Manzini Wanderers (2023-12-16): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Manzini Sundowns x Moneni Pirates (2024-02-04): RSSSF 1-1, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Madlenya x Ezulwini United (2024-03-30): RSSSF 0-4, ogol 0-3; fica o da RSSSF
- placar diferente no ogol — Ubombo Sugar x Manzini Wanderers (2024-05-04): RSSSF 2-1, ogol 3-1; fica o da RSSSF
- placar diferente no ogol — Rangers (Shiselweni) x Moneni Pirates (2024-05-04): RSSSF 2-1, ogol 3-2; fica o da RSSSF
- placar diferente no ogol — Madlenya x Manzini Sundowns (2024-05-04): RSSSF 0-3, ogol 0-4; fica o da RSSSF
- placar diferente no ogol — Mbabane Highlanders x Mbabane Swallows (2024-05-05): RSSSF 2-3, ogol 2-4; fica o da RSSSF
- placar diferente no ogol — Nsingizini Hotspurs x Green Mamba (2024-05-05): RSSSF 2-1, ogol 3-1; fica o da RSSSF
- placar diferente no ogol — Royal Leopards x Young Buffaloes (2024-05-05): RSSSF 0-0, ogol 1-1; fica o da RSSSF

### 2024/25

- O ogol dá 0-0 em 35 jogos de setembro de 2024 a fevereiro de 2025 que a RSSSF tem com outro placar (o placar não preenchido do ogol, que tem 54 jogos 0-0 na edição); a tabela da RSSSF fecha com os placares dela: fica a RSSSF.
- O ogol tem um Young Buffaloes 0-0 Mbabane Swallows em 6/11/2024, onde a RSSSF tem Young Buffaloes 1-2 Mbabane Highlanders, e não tem o Young Buffaloes 2-1 Ezulwini United de 5/2/2025: fica a RSSSF.
- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- ogol: 181 jogos casados (edição 190378 do ogol, 182 jogos)
- placar diferente no ogol — Manzini Sea Birds x Sidvwashini United (2024-09-15): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Young Buffaloes x Manzini Sea Birds (2024-09-21): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Sisonkhe x Nsingizini Hotspurs (2024-09-22): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Ubombo Sugar x Madlenya (2024-09-28): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Green Mamba x Sisonkhe (2024-09-28): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Sidvwashini United x Moneni Pirates (2024-09-28): RSSSF 0-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Mbabane Highlanders x Royal Leopards (2024-09-28): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Nsingizini Hotspurs x Young Buffaloes (2024-09-28): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Mbabane Swallows x Manzini Sea Birds (2024-09-28): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Rangers (Shiselweni) x Ezulwini United (2024-09-29): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Madlenya x Mbabane Swallows (2024-10-02): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Ezulwini United x Green Mamba (2024-10-04): RSSSF 0-5, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Madlenya x Rangers (Shiselweni) (2024-10-05): RSSSF 0-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Royal Leopards x Ubombo Sugar (2024-10-05): RSSSF 4-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Nsingizini Hotspurs x Moneni Pirates (2024-10-05): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Young Buffaloes x Sisonkhe (2024-10-05): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Manzini Sea Birds x Mbabane Highlanders (2024-10-05): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Rangers (Shiselweni) x Sidvwashini United (2024-10-19): RSSSF 3-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Mbabane Highlanders x Sisonkhe (2024-10-20): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Sisonkhe x Rangers (Shiselweni) (2024-10-26): RSSSF 1-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Nsingizini Hotspurs x Madlenya (2024-11-06): RSSSF 4-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Green Mamba x Ubombo Sugar (2024-11-06): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Sidvwashini United x Royal Leopards (2024-11-06): RSSSF 2-4, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Madlenya x Green Mamba (2024-11-09): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Rangers (Shiselweni) x Young Buffaloes (2024-11-09): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Manzini Sea Birds x Nsingizini Hotspurs (2024-11-09): RSSSF 1-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Sidvwashini United x Ezulwini United (2024-11-09): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Royal Leopards x Sisonkhe (2024-11-09): RSSSF 4-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Manzini Sea Birds x Ubombo Sugar (2024-12-08): RSSSF 1-2, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Mbabane Swallows x Royal Leopards (2024-12-11): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Moneni Pirates x Rangers (Shiselweni) (2025-01-12): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Nsingizini Hotspurs x Sidvwashini United (2025-01-12): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Mbabane Swallows x Ubombo Sugar (2025-01-12): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Mbabane Highlanders x Ezulwini United (2025-01-12): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Green Mamba x Sidvwashini United (2025-02-07): RSSSF 5-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Manzini Sea Birds x Young Buffaloes (2025-02-08): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- abandonado/suspenso, sem valer — Young Buffaloes Ezulwini United (2024-12-13): abandoned at 0-0 in 65' due to heavy rain and lightning

### 2025/26

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Royal Leopards x Amawele); fica o mando da RSSSF.
- Ezulwini United x Mbabane Swallows (12/4/2026): a RSSSF dá 0-1 (vitória do Swallows) e o ogol "Mbabane Swallows 0-1 Ezulwini United" (o mando e o vencedor trocados); a tabela da RSSSF fecha: fica a RSSSF.
- Ezulwini United x Royal Leopards (RSSSF 19/11/2025, ogol 29/10) fica sem casar; o ogol não tem o Rangers 0-1 Tabankulu Celtics de 11/2/2026.
- Soccerway (2ª fonte, pesquisa de pendências de fonte de 25/12/2026; não baixado: só a conferência): nenhum placar diferente. Fica a RSSSF (placar e mando; o mando do Soccerway não é confiável).
- ogol: 237 jogos casados (edição 207436 do ogol, 240 jogos)
- placar diferente no ogol — Rangers (Shiselweni) x Manzini Sea Birds (2025-10-04): RSSSF 1-1, ogol 2-1; fica o da RSSSF
- data diferente no ogol — Ubombo Sugar x Manzini Sea Birds: RSSSF 2026-05-19, ogol 2026-05-23; fica a da RSSSF
- data diferente no ogol — Amawele x Tabankulu Celtics: RSSSF 2026-05-19, ogol 2026-05-23; fica a da RSSSF
- data diferente no ogol — Nsingizini Hotspurs x Royal Leopards: RSSSF 2026-05-19, ogol 2026-05-23; fica a da RSSSF
- abandonado/suspenso, sem valer — Rangers (Shiselweni) Tabankulu Celtics (2026-01-18): abandoned at 0-0 in 57' due to heavy fog

