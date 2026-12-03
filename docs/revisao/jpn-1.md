# Revisão — Campeonato Japonês (`jpn-1`) — 03/12/2026

**Resumo:** 60 edições (JSL 1965–1991/92 e J1 1993–2025), conferidas contra a Wikipédia em japonês (que cita o livro oficial
da JSL, 日本サッカーリーグ全史) e o transfermarkt. Campeões, vices, rebaixados, artilheiros e 2.098 jogos da J1 batem.
Achados: 0 altos, 1 médio (tabelas da JSL de 1980 e 1981, 1–2 gols), 2 baixos (1 decisão sobre 2026 e 1 `nao-e-erro`).

Revisor: grupo ASI (4ª rodada). Ids `JPN1-xxx` em `SCRATCH/achados_ASI.csv`. Scripts em `revisao/ASI/`.

## A. Edições e títulos
- **Conferido:** 60 campeões e 60 vices contra a Wikipédia ja (`日本サッカーリーグ`, tabela 優勝/準優勝 da JSL; `J1リーグ`, seção 結果).
  JSL x J.League: a coleta conta as duas como uma linhagem (decisão do Guilherme, 23/11), como a RSSSF e a ja. 1992 sem liga: ok.
- **Resultado:** 120/120 certos. Clubes de empresa = clube atual (Toyo/Mazda = Sanfrecce, Mitsubishi = Urawa, Furukawa = JEF,
  Yomiuri = Verdy, Yanmar = Cerezo, Fujita = Shonan...): um cadastro cada, certo.
- **JPN1-003** (baixa, decisão D-ASI-02): o torneio especial J1 百年構想リーグ (1º semestre de 2026) já terminou (Vissel Kobe) e
  não está no pacote; a ja o lista como "J1特別".

## B. Classificação
- **JSL (27 edições):** tabela final de cada ano contra o 年間順位 da ja (`revisao/ASI/jsl_tabelas.py`). 25 iguais (posição,
  V/E/D, GP/GC, pontos; 1977–1979 com as vitórias e derrotas nos pênaltis batendo com o `ajuste_pontos`).
  **JPN1-001** (média): 1980 (Fujita 34-20 → 33-19, Furukawa 27-22 → 26-21) e 1981 (Hitachi GP 23 → 22, Mazda GC 28 → 27):
  o banco segue a RSSSF; o total de gols do 全史 (263 e 214, médias 2,92 e 2,38) só fecha com a ja. Posições e pontos não mudam.
  Os casos já explicados pela coleta (1966, 1971, 1973) batem com a ja na tabela (os jogos é que não fecham).
- **Anos de dois turnos (13 edições: 1993–1995, 1997–2004, 2015, 2016):** ordem da classificação final contra a tabela anual
  oficial (年間総合順位, ja; 2015/16 pelo `team_order` da J.League): 13/13 iguais (campeão e vice pela final, depois a tabela).
- **Rebaixados:** JSL contra a coluna "降格" da ja (todas as quedas de 1966 a 1990/91 certas; Eidai 1976 e Flügels 1998 sem
  marca, por decisão da coleta) e J1 1998–2025 (repescagem fora): certos.

## C. Jogos
- **Amostra:** transfermarkt, temporada inteira: 1996 (188 dos 240), 2007, 2010, 2013, 2020, 2021 e 2023 — 2.098 jogos,
  **0 diferenças** de placar, data ou mando (inclusive o awd de 2021, Urawa 0-3 Shonan).
- **JSL (1965–1991/92):** sem fonte independente jogo a jogo (só a tabela de confrontos da RSSSF, sem data); conferência feita
  pela tabela (bloco B). Limite de fonte, como a coleta diz.
- Varredura e datas repetidas: nada.

## D. Artilheiros
- JSL 27/27 iguais à lista de 得点王 da ja (inclusive 1978 dividido). **JPN1-002** (`nao-e-erro`): 1986/87 Matsuura 17 — a ja
  confirma os 17 (a RSSSF dá 14); a pendência pode sair da ficha.
- J1 33/33 conferidos de memória contra a lista oficial (sem divergência; Will 24 em 2001 como a coleta corrigiu).

## E. Clubes e escudos
- 40 clubes; nenhum homônimo no banco. Escudos: 33 com escudo; sem escudo os 7 só da JSL (NKK, Nippon Steel Yawata, Honda FC,
  Nagoya Bank, Toyoda ALW, Eidai Industries, Tanabe Pharmaceuticals), como a coleta avisou. Folha de contato:
  `SCRATCH/ASI/escudos.html`.

## F. Painel (site)
- Telas olhadas: Classificação de 1980 (site). Sem erro visível além do JPN1-001.

## Perguntas ao Guilherme
- D-ASI-02: o torneio J1 百年構想リーグ de 2026 entra? (recomendação: com aviso, sem contar título, até a J.League dizer).

## Fontes
- https://ja.wikipedia.org/wiki/日本サッカーリーグ ; https://ja.wikipedia.org/wiki/J1リーグ ; https://ja.wikipedia.org/wiki/1980年のJSL ;
  https://ja.wikipedia.org/wiki/1993年のJリーグ (e demais anos de dois turnos)
- https://www.transfermarkt.com/j1-league/gesamtspielplan/wettbewerb/JAP1/saison_id/2009 (saison_id N = J1 de N+1)
