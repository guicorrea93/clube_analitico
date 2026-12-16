# Fontes avaliadas — Campeonato Chinês (`chn-1`), 1ª revisão de 16/12/2026 (grupo CHN1)

### transfermarkt (calendário e tabela final da Super League, código CSL)
- endereço: https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023 (saison_id N =
  temporada N+1) e https://www.transfermarkt.com/chinese-super-league/tabelle/wettbewerb/CSL/saison_id/2023
- cobre: jogos (data, mando, placar, rodada) e tabela final de 1994 a 2001 e de 2006 a 2026 (2002 a 2005 vazias; 2020 só a
  1ª fase); a tabela já desconta as punições (2009, 2013, 2022, 2026)
- como baixar: em lote, uma página por temporada (HTML); leitores revisao/AUS1/tm.py e revisao/CHN1/tabela_tm.py
- amostra: 6.110 jogos casados, 6.006 iguais em placar, mando e data (revisao/CHN1/comparar_tm.txt); 363 de 408 linhas de
  tabela iguais (tabela_tm.txt). Erros dele: 1994 com 3 pontos por vitória, ordem de empatados em 2009, 2015, 2016 e 2024,
  placares de 1999 e 2001 e datas erradas em 3 jogos de 2009 (2 com dia e mês trocados)
- serve a: coleta-asia; buscar: mando e datas (CHN1-008, CHN1-009), as 10 datas de 1999 (CHN1-014), pontos de 2026
  (CHN1-001), lista de artilheiros de cada temporada (D-75)

### Soccerway (feed da página de resultados)
- endereço: https://int.soccerway.com/china/super-league-2003/results/ (vale também para a Jia-A, 2002 e 2003)
- cobre: o 2º turno de cada temporada (cerca de 105 a 113 jogos): data (hora unix, ler em UTC+8), rodada, mando, placar
- como baixar: em lote, uma página por temporada; leitor revisao/CHN1/sw_ler.py (cópia do BOT1)
- amostra: 2002 a 2005, 430 jogos, 420 iguais (comparar_sw.txt); achou o jogo que falta em 2002 (CHN1-010), o mando de
  2005 (CHN1-008) e confirmou as datas de 2024 e 2025 (CHN1-009); em 2004 dá a rodada 22 um dia antes (RSSSF e ogol
  concordam entre si)
- serve a: coleta-asia; buscar: 3ª opinião em 2002-2005 (o transfermarkt não tem), mando do 1º turno de 2002

### Wikipédia zh (artigos das temporadas e da liga)
- endereço: https://zh.wikipedia.org/wiki/中国足球超级联赛 ("历届冠军", "历届金靴奖得主", "歷屆降級或取消資格的球隊"),
  https://zh.wikipedia.org/wiki/中国足球甲级A组联赛 (tabelas de 1994 a 1998), https://zh.wikipedia.org/wiki/1999年中国足球甲A联赛 ,
  https://zh.wikipedia.org/wiki/2001年中国足球甲级A组联赛 , .../2002年中国足球甲级A组联赛 , .../2003年中国足球甲A联赛 (atenção ao nome:
  1999, 2000 e 2003 "甲A联赛"; 2001 e 2002 "甲级A组联赛")
- cobre: campeão, vice e 3º (2004-2026), tabelas da Jia-A, artilheiros, rebaixados e clubes desfeitos, punições de 2013
  (resultados cassados de 1999 e 2003)
- como baixar: API parse (wikitext), em lote; tabelas em wikitable simples
- amostra: 33/33 campeões e vices; tabela de 1997 contra a RSSSF (CHN1-011); 2001 e 1999 a favor do pacote
- serve a: coleta-asia; buscar: CHN1-002, CHN1-004, CHN1-007, CHN1-012

### Wikipédia en (artigos de temporada; a coleta só usou a tabela e a matriz)
- endereço: https://en.wikipedia.org/wiki/2026_Chinese_Super_League , https://en.wikipedia.org/wiki/2002_Chinese_Jia-A_League
- cobre: "startpoints" (punições de 2026), notas das punições, rebaixados ("status", "result"), repescagens, artilheiros
- como baixar: já está em data/coleta/chn-1/wikipedia/temporadas/
- amostra: ordem da tabela de 31 temporadas: 29 iguais ao pacote (ordem_wiki.txt); 2014 a favor da en (CHN1-006); 2006
  a en erra
- serve a: coleta-asia; buscar: CHN1-001, CHN1-003, CHN1-005, CHN1-012
