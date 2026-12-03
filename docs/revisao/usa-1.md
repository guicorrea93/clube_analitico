# Revisão: Campeonato Norte-Americano (`usa-1`)

Revisão da 4ª rodada (grupo CCA), 03/12/2026. Prefixo dos achados: `USA1-`. Agente dono: coleta CONCACAF.

**Resumo.** Os 63 campeões estão certos (MLS = vencedor da MLS Cup, NASL = playoffs, ASL = lista da RSSSF) e os placares
da MLS batem com o transfermarkt em todas as amostras. Os erros estão na leitura das páginas: vice errado em 1926/27,
clubes sumidos das tabelas da ASL, mando invertido em toda a MLS 1996, datas e fases dos playoffs, artilheiros com os gols
dos playoffs. 16 achados abertos: 2 altos, 10 médios, 4 baixos (mais 1 `nao-e-erro`).

Pacote, banco e site iguais: 63 edições, 8.708 jogos, 134 clubes; `painel/dados/usa-1.js` = arquivo publicado.

## A. Edições e títulos

- **Escopo** (o que a coleta escolheu, documentado em `docs/coleta/usa-1.md` e em `coleta/comum-concacaf/COMECE-AQUI.md`,
  seção 6): a "Division I" da RSSSF: ASL I 1921/22-1932/33 (14 títulos, com as meias-temporadas de 1929, 1930 e 1932),
  1967 em duas edições (United Soccer Association e NPSL), NASL 1968-1984, MLS 1996-2025; sem edição de 1985 a 1995. ASL II,
  ISL, APSL/A-League, indoor, US Open Cup e Leagues Cup fora. Escolha coerente com a RSSSF e a Wikipédia en.
- **Campeão dos EUA = MLS Cup:** confere nas 30 edições da MLS (pacote e painel). A Supporters' Shield fica na observação e
  aparece logo abaixo do campeão e do vice (no Pódio do Resumo vira o "3º": ex. 2025 Philadelphia Union).
- **Campeões e vices (63):** contra `usachamp.html` e a Wikipédia en (ASL, NASL, MLS Cup): 63/63 campeões certos; vice
  errado em **1926/27** (Fall River no lugar do Boston Wonder Workers) — **USA1-001** (alto, no ar).
- Nomes de época: o painel usa o nome atual (2000 "Sporting Kansas City" = Kansas City Wizards; 1921/22 "Bethlehem Steel" =
  Philadelphia FC, decisão documentada). Confuso só na ASL: **USA1-013**.

## B. Classificação

- **ASL (14 edições, todas conferidas)** contra a RSSSF e a Wikipédia en de cada temporada: o leitor descarta toda linha em
  que J ≠ V+E+D (erro de soma da página) e some com clubes do meio da tabela em 8 edições — **USA1-002** (alto); a ordem é
  refeita por pontos e não pela publicada (aproveitamento) — causa do USA1-001; "punições" que são erro de digitação
  (Fall River 1923/24 com 14 pts e ajuste -30) — **USA1-003**.
- **NASL:** 1968 e 1984 conferidas com a Wikipédia en (24 de 25 clubes iguais; Detroit 1968 com os gols trocados —
  **USA1-014**). Divisões juntas e ordenadas por pontos, com campeão e vice em cima: ok como convenção.
- **MLS:** 1999 e 2002 calculadas com os jogos dos playoffs e (1999) shootout contado como empate — **USA1-008**; os outros
  anos usam a tabela da fase regular (2025 conferida: 30 clubes, Philadelphia 66, Cincinnati 65, Miami 65...).
- 2020 (pandemia, MLS is Back): fase de grupos na liga e mata-mata fora, como a RSSSF; ok.

## C. Jogos

- **Amostra por década** contra o transfermarkt (`gesamtspielplan`, uma página por temporada):
  - 1990s: 1996 (160 jogos: placares iguais, **mando invertido em 160/160** — **USA1-004**); 1999 (191: placares iguais fora
    do shootout, que o transfermarkt soma ao placar; 184 datas com ±1 dia de fuso);
  - 2000s: 2000 (191), 2001 (158), 2002 (140), 2003 (149), 2004 (149), 2005 (192): placares 100% iguais; jogos
    remarcados com a data errada em 1999-2002 (**USA1-006**); 2005: o transfermarkt erra o dia (-1) em todos;
  - 2010s: 2010 (210), 2015 (306); 2020s: 2023 (459): placares iguais, datas 99% exatas.
  - 1920s-1980s: sem jogos no pacote (só tabelas): nada a comparar.
- **Playoffs:** data do título da fase ignorada — 115 de 369 jogos (2002-2025) com data errada contra a ESPN — **USA1-005**;
  MLS Cup em outra fase em 2001, 2002 e 2010 — **USA1-007** (tela 2010: a final está em "Final de conferência"); fases
  genéricas em 1996 e 2020 — **USA1-016**.
- **2004:** faltam 2 jogos (NY x DC da fase regular e a final do Leste DC 3-3 NE) — **USA1-009**.
- Varredura (`revisao/CCA/varredura.py`): os "jogo repetido" e "clube com 2 jogos no mesmo dia" da MLS vêm das datas dos
  playoffs e dos jogos remarcados; "Final de conferência com 4 clubes" é o normal (duas finais).

## D. Gols e artilheiros

- Autores que passam do placar: nenhum. 1996: 417 de 570 autores com o nome quebrado pela assistência — **USA1-011**.
- Artilheiro: contado com os gols dos playoffs; bate com a Chuteira de Ouro em 7 de 22 anos; faltam 1997-2002, 2006 e
  2007 — **USA1-010** (no ar: "Artilheiro 34 gols", Messi 2025).

## E. Clubes e escudos

- Identidades da coleta conferidas: MetroStars = Red Bulls, Wiz/Wizards = Sporting KC, Clash = Earthquakes (o de 2008 como
  continuação, como a MLS), Dallas Burn = FC Dallas, Montreal Impact = CF Montréal; mudança de cidade = outro clube
  (Earthquakes x Houston Dynamo; Toros; Strikers); NASL x MLS com o mesmo nome separados ("(NASL)"). Certas.
- **Toronto Metros-Croatia e Toronto Blizzard** separados, mas são a mesma franquia em Toronto — **USA1-012** (decisão).
- ASL: nomes de época confusos (NY Giants / NY Soccer Club / NY Nationals) e três identidades a conferir — **USA1-013**.
- País: os 13 clubes canadenses com CAN (Toronto, Vancouver, Montreal, Edmonton, Calgary): ok. Homônimos: nenhum nome
  repetido no banco; o Vancouver Whitecaps (MLS) é o mesmo cadastro do `can-1` (86ers), como decidido.
- Escudos: 31 de 134; os 31 olhados um a um, todos certos (`SCRATCH/CCA/escudos.png`); faltam NASL/ASL e MLS extintos —
  **USA1-015**.

## F. Painel (site)

Telas no site (Chrome sem janela): História/Pódio, 1926/27 Classificação, 2010 Jogos, 1999 Classificação, 2025 Resumo.
Sem erro de tela além dos achados. Já conhecidos e não repetidos: Por clube quebra em clube sem jogos (Fall River Marksmen,
**PN4-003**); rótulos repetidos de edições do mesmo ano (PN4-011); jogos sem placar fora da lista (PN4-014).

## Perguntas ao Guilherme

1. **D-CCA-1:** Toronto Metros-Croatia (1971-78) e Toronto Blizzard (1979-84) são o mesmo clube? (Recomendo sim: mesma
   franquia, mesma cidade.)
2. **D-CCA-3:** nomes de época na ASL: exibir "New York Giants (1923)" e "New York Nationals" no lugar de "New York Soccer
   Club" e "New York Giants"? (Recomendo sim.)
3. **D-CCA-4:** artilheiro da MLS: só a fase regular (Chuteira de Ouro) ou com os playoffs? (Recomendo a fase regular.)

Fontes: RSSSF (`usachamp`, `asli`, `nasl`, `usaAA`), Wikipédia en (ASL, temporadas da ASL e NASL, MLS 2001/2004, MLS Golden
Boot, Toronto Blizzard), transfermarkt.us (`/major-league-soccer/gesamtspielplan/wettbewerb/MLS1/saison_id/AAAA`, 1995-2022),
ESPN guardada pela coleta (datas dos playoffs). Scripts em `revisao/CCA/`.
