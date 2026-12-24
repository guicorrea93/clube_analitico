# Campeonato Eritreu (1ª divisão) — coleta de dados

Gerado por `python coleta/eri-1/importar.py`. Pacote em `data/coleta/eri-1/pacote/`.

**Edições:** 25, de 1994/95 a 2025/26, como a lista de campeões da RSSSF (`eritchamp.html`, "since independence"; "Number of Titles (25, since 1995; 2015-18 and 2020-22 not known)") e a Wikipédia en ("Eritrean Premier League"): todas com campeão. Rótulos como as páginas da RSSSF (decisão 1): duas metades de 1994/95 a 2004/05 (1994/95, 2001/02, 2002/03 e 2003/04, sem página, deduzidos do ano final da lista), 2006, 2006/07, ano civil de 2008 a 2014, 2018/19, 2023, 2024, 2025 e 2025/26. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Decisões do Guilherme (24/12, opção A em todas):** rótulos como as páginas; 2006 com o campeão nacional (Al-Nasr de Keren) e sem jogos, sem o Central Region Championship (Adulis); 1994 ("First Division Champions in Agordat") e 2020 (4 resultados) fora, com o campeão "not known"; 2024, 2025 e 2025/26 só com o Eritrean Club Championship (sem a Maekel League e sem o play-off de qualificação de 2026); o Red Sea é o Key Baher do eth-1 (o mesmo nome de exibição); a era colonial e os títulos "as part of Ethiopia" fora.

**Fora do pacote:** a era colonial (1936 a 1950), os títulos regionais do GS Asmara de 1962/63 a 1973/74, 1994, 2015 e 2016 ("not played"), 2017 e 2018 ("not known"; a página erit2018 traz 3 jogos de competição e temporada incertas), 2020 a 2022, a 2026/27, o Central Region Championship de 2006, a Maekel League 2025/26, o play-off de qualificação de 2026, as copas (Eritrea Cup, Independence Cup, City Cup, Martyrs Cup) e a 2ª divisão.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: a temporada inteira só em 2004/05; tabelas e poucos jogos em 1995/96, 1996/97, 2006/07, 2008, 2009 e 2018/19; os torneios nacionais de 2024, 2025 e 2025/26; nos outros anos só o campeão ou os participantes); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão; as listas fr e pt, para conferir). O ogol não tem a liga (só a Taça da Eritrea).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas ("aka"); o Key Baher (Red Sea) e o Asmara Brewery com o mesmo nome do eth-1. Regras em `coleta/eri-1/clubes_eri.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem e pontos; 3 pontos por vitória em todas as tabelas); com os jogos incompletos, a tabela ou a classificação incompleta da página (como ela traz). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp".

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1994/95 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Key Baher | sem jogos (só o campeão) |
| 1995/96 | 9 | 45 (45) | 85 | 0 | 0 / 0 | Adulis | jogos incompletos (só os resultados que a página traz) |
| 1996/97 | 8 | 15 (15) | 18 | 0 | 0 / 0 | Al-Tahrir | jogos incompletos (só os resultados que a página traz) |
| 1997/98 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Key Baher | sem jogos (só o campeão) |
| 1998/99 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Key Baher | sem jogos (só o campeão) |
| 1999/00 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Key Baher | sem jogos (só o campeão) |
| 2000/01 | 10 | 5 (5) | 20 | 0 | 0 / 0 | Hintsa | jogos incompletos (só os resultados que a página traz) |
| 2001/02 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Key Baher | sem jogos (só o campeão) |
| 2002/03 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Anseba | sem jogos (só o campeão) |
| 2003/04 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Adulis | sem jogos (só o campeão) |
| 2004/05 | 14 | 182 (182) | 518 | 0 | 0 / 1 | Key Baher | pontos corridos |
| 2006 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Al-Nasr de Keren | sem jogos (só o campeão) |
| 2006/07 | 10 | 24 (24) | 71 | 0 | 0 / 0 | Al-Tahrir | jogos incompletos (só os resultados que a página traz) |
| 2008 | 12 | 9 (9) | 16 | 0 | 0 / 0 | Asmara Brewery | jogos incompletos (só os resultados que a página traz) |
| 2009 | 11 | 3 (3) | 12 | 0 | 0 / 0 | Key Baher | jogos incompletos (só os resultados que a página traz) |
| 2010 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Key Baher | sem jogos (só o campeão) |
| 2011 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Key Baher | sem jogos (só o campeão) |
| 2012 | 1 | 1 (1) | 5 | 0 | 0 / 0 | Key Baher | jogos incompletos (só os resultados que a página traz) |
| 2013 | 11 | 0 (0) | 0 | 0 | 0 / 0 | Key Baher | sem jogos (só o campeão) |
| 2014 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Key Baher | sem jogos (só o campeão) |
| 2018/19 | 10 | 6 (6) | 14 | 0 | 0 / 0 | Key Baher | jogos incompletos (só os resultados que a página traz) |
| 2023 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Key Baher | sem jogos (só o campeão) |
| 2024 | 10 | 7 (7) | 30 | 0 | 0 / 0 | Denden | jogos incompletos (só os resultados que a página traz) |
| 2025 | 9 | 9 (9) | 17 | 0 | 0 / 0 | Denden | jogos incompletos (só os resultados que a página traz) |
| 2025/26 | 12 | 32 (32) | 118 | 17 | 2 / 0 | Al-Tahrir | 2 grupos + jogos de classificação + mata-mata |

## Conferência e correções, edição a edição

### 1994/95

- a RSSSF não tem página da temporada: só o campeão da lista ("1995 Red Sea FC"); o rótulo de duas metades é deduzido (a página de 1994 diz "connection between seasons unclear")

### 1995/96

- A tabela da página é a soma dos jogos que ela traz (as rodadas que faltam não entram): os 45 jogos fecham com 8 das 9 linhas; o Awet tem 11 gols pró na tabela e 9 nos jogos (sem terceira fonte para dizer qual placar).
- jogos incompletos (só os resultados que a página traz)
- a Zoba Maakel First Division (a liga de Asmara): a página traz as rodadas 2 a 13 (a 11 só com um jogo; a 1 e de 14 a 18 faltam) e a tabela desses jogos, com os rebaixados (Lalimba, Beilul e Chemical) e o campeão (Adulis)
- sem vice: a tabela da página só tem os jogos conhecidos (faltam as rodadas 1, 11 e 14 a 18)

### 1996/97

- A tabela da página é a soma dos 14 jogos com placar (sem o Food Factory x Awet abandonado e sem o "Brewery - Dahlak" sem resultado): fecha em todas as linhas.
- jogos incompletos (só os resultados que a página traz)
- a página traz só as rodadas 1, 2, 4 e 6 e a tabela desses jogos; o campeão (Al-Tahrir) é o da página e da lista
- sem vice: a tabela da página só tem os jogos das rodadas 1, 2, 4 e 6
- corrigido — Food Factory x Awet (None): abandonado ("[abd]" na página) com 1-1; a tabela não conta o jogo (o Food Factory e o Awet com 3 jogos)
- abandonado/suspenso, sem valer — Food Factory 1-1 Awet (s/d): abd

### 1997/98

- a página só traz os participantes (Red Sea, campeão, Al-Tahrir, Adulis, Asmara Brewery, Awet, Food Factory, Berhan e Dahlak)

### 1998/99

- a página só traz os participantes (Red Sea, campeão, Food Factory, Adulis, Asmara Brewery, Al-Tahrir e Tesfa) e os rebaixados (Berhan e Awet); subiram o Hintsa e o Airforce (Kinfi)

### 1999/00

- a página só traz os participantes (Red Sea, campeão, Adulis, Hintsa, Asmara Brewery, Tesfa e Food Factory) e os dois últimos (Al-Tahrir e Airforce), que ficaram na 1ª divisão com a liga ampliada para 10 clubes; subiram o Haben e o CH-Star

### 2000/01

- jogos incompletos (só os resultados que a página traz)
- a página só traz 5 resultados, o topo da tabela depois de 4 rodadas (Adulis e Asmara Brewery com 10 pontos) e os outros participantes (Airforce, CH-Star, Haben, Hintsa, Red Sea, Al-Tahrir, Tesfa e F.P., o Food Factory); "Hintsa won championship"

### 2001/02

- a RSSSF não tem página da temporada: só o campeão da lista ("2002"); o rótulo de duas metades é deduzido do ano final da lista

### 2002/03

- a RSSSF não tem página da temporada: só o campeão da lista ("2003"); o rótulo de duas metades é deduzido do ano final da lista

### 2003/04

- a RSSSF não tem página da temporada: só o campeão da lista ("2004"); o rótulo de duas metades é deduzido do ano final da lista

### 2004/05

- Divergências que ficam (sem terceira fonte: o ogol não tem a liga, e a Wikipédia não tem a temporada): a própria tabela final da RSSSF não fecha consigo mesma (516 gols pró e 515 contra), e os 182 jogos somam 518 gols. Seis linhas diferem só nos gols (as vitórias, os empates e as derrotas batem em todas): Adulis (tabela 44-26, jogos 45-29), Mdlaw Megbi, Hintsa, Kinfi, Asmara e Eretro German (um gol cada). Para o Kinfi e o Eretro German e para o Asmara e o Hintsa há dois jogos candidatos cada (abaixo): nenhum é corrigido. A fonte da página é o Tesfa FC.
- o National Championship (First Division) de 14 clubes, a maior liga da Eritreia
- tabela publicada x jogos — erit05:17: Adulis tabela [26, 13, 7, 6, 44, 26] jogos [26, 13, 7, 6, 45, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — erit05:17: Mdlaw Megbi tabela [26, 10, 5, 11, 31, 31] jogos [26, 10, 5, 11, 31, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — erit05:17: Hintsa tabela [26, 9, 3, 14, 21, 32] jogos [26, 9, 3, 14, 20, 32] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — erit05:17: Kinfi tabela [26, 8, 5, 13, 31, 30] jogos [26, 8, 5, 13, 32, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — erit05:17: Asmara tabela [26, 6, 6, 14, 25, 43] jogos [26, 6, 6, 14, 25, 42] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — erit05:17: Eretro German tabela [26, 3, 5, 18, 25, 61] jogos [26, 3, 5, 18, 26, 62] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: Asmara 3-0 Hintsa (2004-11-04, erit05:35); com 3-1 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Asmara 0-1 Hintsa (2005-04-10, erit05:228); com 0-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Kinfi 2-3 Eretro German (2004-12-19, erit05:95); com 1-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Eretro German 1-3 Kinfi (2005-04-24, erit05:247); com 0-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar

### 2006

- o National Championship só tem o vencedor ("Winners: Alneser (Keren) [aka Al-Nasr] (Anseba Region)"); o Central Region Championship (8 clubes, Adulis campeão regional, "the first 4 teams will participate in the nationwide league") fica de fora (decisão 2 do Guilherme)
- campeão diferente na Wikipédia (fr): Adulis (RSSSF e Wikipédia en: Al-Nasr de Keren); fica a RSSSF
- campeão diferente na Wikipédia (pt): Adulis (RSSSF e Wikipédia en: Al-Nasr de Keren); fica a RSSSF

### 2006/07

- jogos incompletos (só os resultados que a página traz)
- o Central Region Championship, que a página chama de "National Championship (First Division)": uns 25 resultados (quase só os do Tesfa) e as tabelas de 4 de junho, da 6ª, da 10ª e da 11ª rodada; a classificação é a última tabela da página (11 de outubro, só jogos e pontos, 15 ou 16 jogos de 18), com o campeão (Al-Tahrir, empatado em pontos com o Denden) em 1º
- sem vice: a última tabela da página é a de 11 de outubro, com 15 ou 16 jogos de 18

### 2008

- A linha do Mdlaw Megbi ("8.Megbie 22 8 5 9 27-29 28") dá 29 pontos pelos resultados e a tabela diz 28, sem nota de punição: fica como a página traz (ajuste de -1 no pacote).
- jogos incompletos (só os resultados que a página traz)
- a página traz a tabela final de 12 clubes, com erros ("NB: total goal difference -1"; a linha do Al-Tahrir tem 22 jogos e 9+4+8 = 21 resultados), e 9 jogos do Tesfa; a classificação é essa tabela, como a página traz; o "Ghedem" e o "Hintsa", adversários do Tesfa, não estão nela (ficam com os jogos, fora da classificação)
- tabela erit08:57 fora da conferência: pedaço da tabela final (linhas 1 a 5): a tabela inteira é a classificação (a linha do Al-Tahrir não soma: 22 jogos, 9+4+8 = 21)
- tabela erit08:63 fora da conferência: pedaço da tabela final (linhas 7 a 12): a tabela inteira é a classificação (a linha do Al-Tahrir não soma: 22 jogos, 9+4+8 = 21)
- W.O./pontos para o mandante — Tesfa Key Baher (s/d): bt

### 2009

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final da página, só com os jogos, o saldo e os pontos; os jogos são 3 do Tesfa

### 2010

- a RSSSF não tem página da temporada: só o campeão da lista ("2010")

### 2011

- a página só traz o campeão ("Champions: Red Sea FC")

### 2012

- A data do jogo vem com interrogação na página ("Known results [Nov 11?]").
- jogos incompletos (só os resultados que a página traz)
- a página só traz o campeão e um resultado (Red Sea 4-1 Geza Banda); o "Al-Tahrir 0-0 [?]", sem o adversário, fica de fora

### 2013

- a página só traz os 11 participantes da Division A (Adulis, Akria, Al-Tahrir, Asmara Brewery, City Center, Denden, Edaga Hamus, Geza Banda, Maitemenai, Red Sea e Tesfa) e o campeão

### 2014

- a RSSSF não tem página da temporada: só o campeão da lista ("2014")

### 2018/19

- Os 5 jogos da "Round 10?" saíram na notícia de 5 de junho de 2019 ("results reported Jun 5"): ficam sem rodada e sem data (ver CONSERTA_TEXTO).
- jogos incompletos (só os resultados que a página traz)
- a Division A ("Eritrea Superdivision Zoba Meakel"): tabelas só com os pontos (30 de maio e 6 de junho) e 6 resultados; a classificação é a tabela de 6 de junho (o jogo de 30 de junho vem depois dela)
- sem vice: a última tabela da página é a de 6 de junho, antes do fim

### 2023

- a RSSSF não tem página da temporada: só o campeão da lista ("2023")

### 2024

- jogos incompletos (só os resultados que a página traz)
- o Eritrean Club Championship (10 clubes de todas as regiões, de 10 a 24 de março, em Asmara e em Keren): a página traz a 1ª rodada dos dois grupos, as semifinais e a final; o Nakfa e o Dankalia folgaram na 1ª rodada ("Nakfa bye Dankalia") e ficam sem jogos

### 2025

- jogos incompletos (só os resultados que a página traz)
- o Eritrean Club Championship (9 clubes, liga e depois semifinais): a página traz uns poucos jogos da liga, a tabela depois da 5ª rodada (só o saldo), a ordem final da liga ("Final Ranking", só a posição) e o mata-mata; a classificação é essa ordem, com o 3º e o 4º trocados pelo jogo do 3º lugar (Al-Tahrir 2-1 Asmara Brewery)
- W.O./pontos para o mandante — Denden Al-Tahrir (2025-05-16): bt
- W.O./pontos para o mandante — Key Baher Asmara Brewery (2025-05-16): bt

### 2025/26

- o Eritrean Club Championship 2026 (12 clubes, em Keren): os 30 jogos dos dois grupos (2 sem resultado na página: "Dankalia unk LaSalle" e "Anseba unk Senafe [1-1 or 0-2?]", fora do pacote), as semifinais, o 3º lugar e a final (Al-Tahrir x Red Sea, empate e 4-3 nos pênaltis); o play-off de qualificação de julho e a Maekel League 2025/26 (a liga da Zona Central, Red Sea campeão) ficam de fora
- W.O./pontos para o visitante — Dankalia Agordat (2026-08-24): lt; 1-4?

