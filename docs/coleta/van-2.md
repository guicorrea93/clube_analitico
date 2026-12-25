# Coleta: Liga de Port Vila (`van-2`)

Gerado por `python coleta/van-2/importar.py`. Pacote em `data/coleta/van-2/pacote/`.

## Resumo

- 17 edições (2009/10 a 2025/26), 17 com jogos; 1067 jogos, 3386 gols, 107 com autor; 20 clubes (10 novos: Mauriki, Mauwia, Naka, Narak Tegapu, North Efate United, Pango Green Bird, Penama, Siaraga Port Vila, Westtan Broncos, Yatel).
- Escopo aprovado pelo Guilherme em 23/12/2026: a recomendação da pesquisa de 22/12 (`coleta/comum-oceania/pesquisa-fase3-2026-12-22.md`, seção "Vanuatu", opção A), inclusive as decisões menores (docstring de `coleta/van-2/edicoes.py`):
  - Vanuatu nunca teve 2ª divisão nacional; o 2º nível é a 1ª divisão da liga de Port Vila (Premia Divisen; Super League desde 2024/25), que classifica para o campeonato nacional (`van-1`), de 2009/10 a 2025/26;
  - campeão pela lista da RSSSF (temporada regular); o Top-4 de 2016 a 2019/20 como fase "Desempate da vaga (Top-4)", fora da tabela, sem mudar o campeão; repescagens com a 2ª divisão de Port Vila fora;
  - a Super League (2024/25 em diante) é a mesma competição; Port Vila de 1975 a 2009 fica para a fase 4; a 2ª divisão de Port Vila, Luganville e as províncias ficam de fora.
- Pontuação: 3 por vitória, 1 por empate.
- Conferência: a soma dos jogos fecha com a tabela final publicada em todas as edições com jogos completos (e com a tabela do Top-4 de 2016).

## Fontes

- **RSSSF**, só as páginas já baixadas para a van-1 (`data/coleta/van-1/rsssf/`): a lista de campeões (`vanuatuchamp`, "Port Vila Football League" e "Top-4 Competition") e as páginas de temporada (`vanuatu09`, `vanuatu2011` a `vanuatu2026`; a página tem o nome do ano em que a temporada termina).
- O campeão de cada edição é o 1º da tabela final da página e o da lista (os dois da RSSSF); a Wikipédia ("Port Vila Football League") tem a lista com títulos trocados e não foi usada.

## Correções e decisões

- `vanuatu09`, linha 239: "[Sep-Nov]" -> "Round 99": jogos de rodadas desconhecidas, entre setembro e novembro de 2009: sem isso o leitor os punha na 1ª rodada, com a data dela, e o "Sep-Nov" ia para os autores do jogo de cima.
- `vanuatu09`, linha 246: "[date?]" -> "[date unknown]": data desconhecida: sem isso o "[date?]" ia para os autores do jogo de cima e o jogo de baixo herdava a data anterior.
- `vanuatu09`, linha 272: "[date?]" -> "[date unknown]": data desconhecida: sem isso o "[date?]" ia para os autores do jogo de cima e o jogo de baixo herdava a data anterior.
- `vanuatu09`, linha 287: "Moved Match [Mar 2]" -> "Round 99 [Mar 2]": jogo remarcado, de rodada desconhecida (o leitor o punha na 13ª).
- `vanuatu2018`, linha 149: "[Mar 2,3?]" -> "[Mar 2 or 3]": dois dias possíveis: os jogos ficam sem data, com "data: 2 ou 3/03" na observação (antes ficavam com 02/03).
- `ogol`, linha 1977244: o ogol dá 4-0; a tabela da RSSSF conta 3-0 (o Spirit 08 com 18 gols pró e o Teouma com 36 contra).
- `vanuatu2019`, linha 171: placar e data do ogol (jogo 6893651, rodada 14); a RSSSF dá só quem venceu, em "[Feb 9?]", e a tabela dela conta o jogo sem os gols.
- `vanuatu2019`, linha 167: data do ogol (jogo 6893650, rodada 13); a RSSSF põe o jogo em 30/03, o dia da rodada 14, em que o Tupuji Imere jogou com o ABM Galaxy.
- `vanuatu2019`, linha 156: data do ogol (jogo 6893645, rodada 12); a RSSSF põe o jogo em 23/03, o dia em que o Ifira jogou com o Tupuji Imere (rodada 13, ogol 6893650).
- `vanuatu2018`, linha 154: W.O. dado ao Shepherds United por 0-3, não 0-1: a decisão de 17/04 deu 0-1 e a de 17/05 mudou para 0-3 (regulamento), o que deu o título ao Tupuji Imere no saldo (nota da página; a tabela final conta o 0-3).
- 2009/10: Seveners United rebaixado: caiu na repescagem com a 2ª divisão ("Challengers Battle", fora daqui; nota da RSSSF).
- 2009/10: Westtan Broncos rebaixado: caiu na repescagem com a 2ª divisão ("Challengers Battle", fora daqui; nota da RSSSF).
- 2010/11: Yatel rebaixado: "Relegated: Yatel FC" (nota da RSSSF).
- 2011/12: Teouma Academy rebaixado: "Relegated: Teouma Academy" (nota da RSSSF).
- 2012/13: Seveners United rebaixado: jogou a 2ª divisão de Port Vila em 2013/14 (RSSSF vanuatu2014: "PVFA Lik - Fes Divisen"); a página de 2012/13 não diz como caiu (talvez na repescagem, como em 2009/10).
- 2013/14: Yatel rebaixado: "Yatel relegated" (nota da RSSSF).
- 2017/18: Siaraga Port Vila rebaixado: perdeu a repescagem com o Yatel, da 2ª divisão (0-1 e 2-2, fora daqui; nota da RSSSF).
- 2018/19: Shepherds United rebaixado: caiu, provavelmente na repescagem ("presumably after playoff against Shepherds, who were relegated", nota da RSSSF).
- 2020/21: Seveners United rebaixado: perdeu a repescagem com o Mauriki, da 2ª divisão (2-5 e 0-1, fora daqui; nota da RSSSF).
- 2024: Erakor Golden Star rebaixado: foi para a Premier League, o novo 2º nível de Port Vila, na reforma de 2024/25 (só os 6 primeiros formaram a Super League; nota da RSSSF).
- 2024: Pango Green Bird rebaixado: foi para a Premier League, o novo 2º nível de Port Vila, na reforma de 2024/25 (só os 6 primeiros formaram a Super League; nota da RSSSF).
- 2024: Tafea rebaixado: foi para a Premier League, o novo 2º nível de Port Vila, na reforma de 2024/25 (só os 6 primeiros formaram a Super League; nota da RSSSF).
- 2024: Seveners United rebaixado: foi para a Premier League, o novo 2º nível de Port Vila, na reforma de 2024/25 (só os 6 primeiros formaram a Super League; nota da RSSSF).
- 2024: Yatel rebaixado: foi para a Premier League, o novo 2º nível de Port Vila, na reforma de 2024/25 (só os 6 primeiros formaram a Super League; nota da RSSSF).
- Jogos "A bt B" / "A lt B" (só o vencedor): vitória sem placar (`vit_m`/`vit_v`), com a nota; a tabela conta o jogo sem os gols ("[*] missing goals").
- Jogo abandonado e jogado de novo: o primeiro como `abd`; jogo anulado ("annulled") e jogado de novo: `n/p`; os dois com o placar de campo na observação e o replay como jogo normal.
- Repescagens com a 2ª divisão ("Promotion/Relegation Playoff", "Challengers Battle") fora; fica `rebaixado` quem a tabela marca "Relegated" e quem a nota da página dá como rebaixado (inclusive na repescagem), acima.

## Divergências que ficam

- **2018/19:** o Tupuji Imere 0-1 ABM Galaxy da rodada 14 tem o placar do ogol (VAN2-004); a tabela da RSSSF conta o jogo sem os gols ("[*] missing goals of match round 14"): 1 gol a menos para os dois na tabela.
- **2011/12:** os jogos são do ogol; a tabela da RSSSF difere em 1 gol no Spirit 08 e no Teouma Academy, do mesmo jogo (Spirit 08 4-0 Teouma Academy, 26/11/2011: a tabela conta 3-0); pontos e V/E/D iguais nos 8 clubes.

## Edição a edição

| Edição | Formato | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Top-4 | Observação |
|---|---|---|---|---|---|---|---|---|---|
| 2009/10 | jogos incompletos: pontos corridos (turno e returno, 8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 27 | 55 | 74 | 26 | Amicale | Tafea |  | os 5 primeiros foram ao campeonato nacional de 2010 (National Soccer League); Teouma Academy é a seleção de base do país (provavelmente sub-17), admitida na liga; a RSSSF só tem parte dos jogos (a 1ª rodada e as rodadas 10 a 14) |
| 2010/11 | pontos corridos (turno e returno, 8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 56 | 56 | 196 | 79 | Amicale | Tafea |  | os 5 primeiros foram ao campeonato nacional de 2011 |
| 2011/12 | pontos corridos (turno e returno, 8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 56 | 56 | 184 | 0 | Amicale | Tafea |  | os 5 primeiros foram ao campeonato nacional de 2012; os 56 jogos são do ogol (a RSSSF só tem a tabela final), conferidos com ela (VAN2-002) |
| 2012/13 | pontos corridos (turno e returno, 8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 56 | 56 | 158 | 0 | Amicale | Erakor Golden Star |  | os 3 primeiros foram ao campeonato nacional de 2013 (National Super League); a liga foi toda jogada de setembro a dezembro de 2012 |
| 2013/14 | pontos corridos (turno e returno, 8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 56 | 56 | 163 | 0 | Amicale | Erakor Golden Star |  | os 4 primeiros foram ao campeonato nacional de 2014; a 1ª rodada foi jogada em dezembro, depois da 7ª |
| 2014/15 | pontos corridos (turno e returno, 8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 56 | 56 | 150 | 0 | Amicale | Erakor Golden Star |  | os 4 primeiros foram ao campeonato nacional de 2015; rodadas fora de ordem (ciclone Pam e a Liga dos Campeões da OFC) |
| 2016 | pontos corridos (turno e returno, 9 clubes) + Top-4 (vaga na Liga dos Campeões da OFC; fora da tabela, não muda o campeão); 3 pontos por vitória, 1 por empate e 0 por derrota | 78 | 78 | 255 | 0 | Erakor Golden Star | Amicale | Erakor Golden Star | não houve campeonato nacional em 2016 com os clubes de Port Vila; o Top-4 (dezembro, turno único) foi do Erakor Golden Star, que foi à Liga dos Campeões da OFC de 2017 e à decisão do título geral (VFF TVL Cup) com o campeão nacional |
| 2017 | pontos corridos (turno e returno, 8 clubes) + Top-4 (vaga na Liga dos Campeões da OFC; fora da tabela, não muda o campeão); 3 pontos por vitória, 1 por empate e 0 por derrota | 60 | 60 | 171 | 0 | Ifira Black Bird | Erakor Golden Star | Erakor Golden Star | o Top-4 ("AFIC Top 4 Competition", junho e julho) foi do Erakor Golden Star (2-0 na final sobre o Ifira Black Bird), que foi à Liga dos Campeões da OFC de 2018 |
| 2017/18 | pontos corridos (turno e returno, 8 clubes) + Top-4 (vaga na Liga dos Campeões da OFC; fora da tabela, não muda o campeão); 3 pontos por vitória, 1 por empate e 0 por derrota | 62 | 62 | 158 | 2 | Tupuji Imere | Erakor Golden Star | Erakor Golden Star | título no saldo de gols: o Erakor Golden Star se via campeão até 17/05, quando o W.O. da 6ª rodada contra o Shepherds United passou de 0-1 a 0-3; o Top-4 ("Super League", maio e junho) foi do Erakor Golden Star (2-0 na final sobre o Ifira Black Bird), que foi à Liga dos Campeões da OFC de 2019 e à final do título geral com o campeão nacional |
| 2018/19 | pontos corridos (turno e returno, 8 clubes) + Top-4 (vaga na Liga dos Campeões da OFC; fora da tabela, não muda o campeão); 3 pontos por vitória, 1 por empate e 0 por derrota | 60 | 60 | 220 | 0 | Tafea | ABM Galaxy | ABM Galaxy | o Ifira Black Bird perdeu 1 ponto (jogador irregular na 2ª rodada); com a desistência do Amicale, o Yatel escapou do rebaixamento; o Top-4 ("Super League", abril e maio) foi do Galaxy (2-1 na final sobre o Tafea), que foi à Liga dos Campeões da OFC de 2020 e à final do título geral com o campeão nacional |
| 2019/20 | pontos corridos (turno e returno, 8 clubes) + Top-4 (vaga no campeonato nacional; fora da tabela, não muda o campeão); 3 pontos por vitória, 1 por empate e 0 por derrota | 59 | 59 | 165 | 0 | Ifira Black Bird | ABM Galaxy | ABM Galaxy | a liga parou de dezembro de 2019 a setembro de 2020 (ciclone Harold e covid-19); ninguém caiu (a liga passou a 10 clubes); o Top-4 ("Super League", outubro de 2020) foi do Galaxy (3-1 na final sobre o Ifira Black Bird), que foi ao campeonato nacional de 2020 |
| 2020/21 | pontos corridos (turno e returno, 10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 90 | 90 | 311 | 0 | ABM Galaxy | Tafea |  | o Galaxy ganhou os 18 jogos |
| 2021/22 | pontos corridos (turno e returno, 10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 90 | 90 | 294 | 0 | Ifira Black Bird | Mauriki |  | a liga parou seis meses (de novembro de 2021 a maio de 2022) pela covid-19; ninguém caiu (a liga passou a 12 clubes) |
| 2022/23 | pontos corridos (turno e returno, 12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 135 | 135 | 420 | 0 | Ifira Black Bird | ABM Galaxy |  | de outubro de 2022 a outubro de 2023 |
| 2024 | pontos corridos (turno único, 12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 66 | 66 | 250 | 0 | Ifira Black Bird | ABM Galaxy |  | de março a julho de 2024, em turno único; na reforma de 2024/25 os 6 primeiros formaram a Super League e os outros, menos o Penama (rebaixado), foram para a Premier League (o novo 2º nível de Port Vila) |
| 2024/25 | pontos corridos (turno e returno, 6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 30 | 30 | 104 | 0 | ABM Galaxy | Ifira Black Bird |  | a primeira Super League (6 clubes); Galaxy e Ifira Black Bird empataram em pontos: campeão o Galaxy pelo confronto direto |
| 2025/26 | pontos corridos (turno e returno, 6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 30 | 30 | 113 | 0 | ABM Galaxy | Yatel |  |  |

## O que não deu para coletar

- 2009/10: só 27 dos 55 jogos (a RSSSF tem a 1ª rodada, 4 jogos de rodada desconhecida e as rodadas 10 a 14); 2011/12: só a tabela final.
- Autores dos gols (só em parte de 2009/10 e 2010/11, e na final do Top-4 de 2017/18), artilheiros, cartões, estádio e público.
- Segunda fonte independente do campeão: o ogol ("Liga Vanuatu", 1748) não foi baixado (o escopo manda usar só a RSSSF); os escudos ficam sem a grafia do ogol.
