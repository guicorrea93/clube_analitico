# Revisão — Campeonato Sul-Coreano (`kor-1`) — 03/12/2026

**Resumo:** 43 edições (K League 1983–2025), conferidas contra a Wikipédia em coreano e o transfermarkt. Campeões, vices,
rebaixados, ordem das classificações e 1.914 jogos batem. Achados: 0 altos, 0 médios, 3 baixos (nomes de artilheiros
estrangeiros, 2026 já terminado, e 1 `nao-e-erro`).

Revisor: grupo ASI (4ª rodada). Ids `KOR1-xxx` em `SCRATCH/achados_ASI.csv`.

## A. Edições e títulos
- **Conferido:** 43 campeões e 43 vices contra a seção 시즌별 우승 구단 da Wikipédia ko (`K리그1`), `revisao/ASI/kor_campeoes.py`:
  **43/43 certos** (1984 Daewoo/Yukong e 1986 POSCO/Lucky-Goldstar pela decisão do título). Atenção para quem for reconferir: a
  tabela "대회" da mesma página lista o 1º da fase de liga, não o campeão.
- Championship e playoffs (1984, 1986, 1995, 1996, 1998–2000, 2004–2011) e a divisão em grupos desde 2012 numa fase só: ok.
- **KOR1-002** (baixa, D-ASI-03): 2026 terminou ou está na última rodada (ko: FC Seoul campeão; transfermarkt: 222 de 228 jogos
  em 29/11/2026).

## B. Classificação
- **Amostra:** 1984, 1986, 1995, 1996, 1998, 2000, 2005, 2007 e 2010 contra o 최종 순위 da ko (onde há): ordem igual. Os números
  de 2003–2011 incluem o playoff (tabela oficial da K League), como a coleta explica.
- **Rebaixados 2012–2025** (com repescagem): 24/24 certos (inclusive Sangju Sangmu 2012 e 2020, rebaixados pela liga).

## C. Jogos
- **Wikipédia ko ("NNNN년 K리그의 경기 결과"):** 1985, 1989, 1991, 1993 e 1997 — 510 jogos, 510 iguais (placar, data, mando).
- **Transfermarkt:** 2000 (96 de 140), 2003, 2009, 2012 (240 de 352), 2016, 2022 e 2025 — 1.404 jogos, 0 diferenças do banco
  fora o **KOR1-003** (`nao-e-erro`: o TM inverte o mando de Gwangju x Jeonnam 2012; a ko confirma o banco).
- Varredura: Pohang com 2 jogos em 22/04/1987 (um sem rodada); sem fonte para decidir (portal oficial); fica registrado aqui.

## D. Artilheiros
- 43 artilheiros contra a lista da Wikipédia: gols iguais. **KOR1-001** (baixa): nomes dos estrangeiros pelo nome civil ou
  pela romanização do hangul — "Kkabore" (Caboré, 2007), "Eduardo Francisco da Silva" (Dudu, 2008), "Marcos" (Marcão, 2018),
  "Figueiredo Pinto" (Júnior Negrão, 2020); o próprio pacote guarda o nome da lista ("lá: ...").

## E. Clubes e escudos
- 25 clubes, um por código do portal (Yukong/Bucheon SK = Jeju United; Ilhwa = Seongnam; LG = FC Seoul): ok. Os quatro times do
  Exército separados ("Sangmu" de 1985 sem cidade). Escudos: 20 com escudo; sem: Hanil Bank, Hallelujah FC, Kookmin Bank,
  Sangmu, Chonbuk Buffalo (clubes antigos fora do ogol). Folha: `SCRATCH/ASI/escudos.html`.

## F. Painel (site)
- Tela História/Pódio olhada no site: ok.

## Perguntas ao Guilherme
- D-ASI-03: coletar a K League 2026 assim que acabar? (recomendação: sim).

## Fontes
- https://ko.wikipedia.org/wiki/K리그1 ; https://ko.wikipedia.org/wiki/1997년_K리그의_경기_결과 (e 1985, 1989, 1991, 1993, 2012)
- https://www.transfermarkt.com/k-league-1/gesamtspielplan/wettbewerb/RSK1/saison_id/2024 (saison_id N = ano N+1)
