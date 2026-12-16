# Fontes avaliadas — Campeonato Malaio (`mas-1`), 16/12/2026

### transfermarkt (Malaysia Super League, MYS1)
- endereço: https://www.transfermarkt.com/malaysia-super-league/gesamtspielplan/wettbewerb/MYS1/saison_id/2018 (saison_id N = temporada N+1 até 2022 = 2023; 2005 = 2005/06, 2006 = 2006/07, 2007 = 2007/08, 2008 = 2009; 2024 = 2024/25, 2025 = 2025/26; 2010 = 2011 está vazio; 2023 é um resto de 6 jogos)
- cobre: calendário completo de 2003 a 2025/26 (sem 2011), com data, hora (Europa central), placar e rodada; ids de clube estáveis (servem para a identidade)
- como baixar: em lote (1 página por temporada); HTML (leitor `revisao/MAS1/tm.py`)
- amostra: 2.829 jogos casados (2003 a 2025/26 menos 2011 e 2012); 2.751 iguais em tudo. Em 2010 troca o Johor FA com o Johor FC (com a troca, 170/181). Afora isso, 0 placares diferentes; 15 datas em que ele e a RSSSF corrigem o ogol. 2012 (que o pacote não tem): 182 jogos, mas só 8 dos 14 clubes fecham com a tabela da RSSSF
- serve a: coleta-asia; buscar: jogos de 2012, datas para conferir o ogol, artilheiros (torschuetzenliste), identidade de clubes (verein)

### Soccerway (Super League)
- endereço: https://int.soccerway.com/malaysia/super-league-2001/results/ (arquivo: /malaysia/super-league/archive/, de 2000 a 2025-2026)
- cobre: ~2º turno de cada temporada (2000: 108, 2001: 108, 2002: 112, 2011: 113, 2019: 104 jogos), data (UTC+8 no leitor) e placar
- como baixar: em lote; feed embutido no formato Flashscore (leitor `revisao/MAS1/sw_ler.py`)
- amostra: 2000-2002 328/328 casados, 327 iguais (o outro resolve a tabela de 2001: MAS1-006); 2019 100/104 (as 4 são datas do ogol). "DPMM" de 2000 = Brunei FA; "Johor DT II" até 2001 = Johor FA
- serve a: coleta-asia; buscar: 2011 (sem jogos no pacote), 3ª opinião em datas e placares de 2000 a 2002

### Wikipédia em malaio (ms)
- endereço: https://ms.wikipedia.org/wiki/Senarai_pemenang_Liga_Super ; https://ms.wikipedia.org/wiki/Liga_Super_Malaysia ; https://ms.wikipedia.org/wiki/Liga_Super_Malaysia_2004 (2004 a 2025–26; não há artigos de 2006–07 e 2007–08 nem das eras antigas)
- cobre: campeão de 1982 a 2024/25 (com a linha da tabela do campeão de 1989 em diante: confirmou 1990 com 2 pontos por vitória, 1991 e 1995); campeão, vice e 3º de 2004 a 2025/26; artilheiros de 1997 a 2025/26; rebaixados ("Diturunkan") e punições de algumas temporadas
- como baixar: API parse (wikitext), um artigo por temporada
- amostra: campeões 44/44; vices 2004-2025/26 21/22 (2015 trocado na ms); artilheiros 2002, 2003 e 2005 iguais à soma dos autores, 2004 aponta o MAS1-011
- serve a: coleta-asia; buscar: artilheiros (D-75), rebaixados e punições de 2004 em diante

### malaysiafootball-dimos.blogspot.com (arquivo de futebol malaio)
- endereço: https://malaysiafootball-dimos.blogspot.com/2011/10/liga-semi-pro-1990.html (índice: /2007/10/malaysia-football-league-league.html; 1986: /2011/11/piala-malaysia-1986.html; 1987: /2011/10/piala-malaysia-1987.html; 1988: /2011/09/piala-malaysia-1988.html; 1989: /2011/10/liga-semi-pro-1989.html; 1991: /2011/12/liga-semi-pro-1991.html; 1992: /2012/03/liga-semi-pro-1992.html)
- cobre: tabelas completas (J V E D GP GC SG Pts) das divisões 1 e 2 e jogos com data, placar e estádio de 1986 a 1992; técnicos e estrangeiros; notas (desistência do Sabah em 1986, jogo de 1988 dado 2-0, rebaixados de 1989 e 1991)
- como baixar: uma página por temporada; HTML de blog (leitor `revisao/MAS1/dimos.py`)
- amostra: pontos iguais à RSSSF em 1987 (17/17), 1988, 1989, 1991 e 1992; 1990 com 2 pontos por vitória, como a RSSSF; 1989: 23/25 jogos iguais ao pacote; os jogos refazem as tabelas (1989 8/9 clubes; 1990 8/10; 1992 7/10)
- serve a: coleta-asia; buscar: jogos de 1986 a 1992 (decisão MAS1-D3), tabelas de 1987 e 1991, identidade do ATM (MAS1-D1)

### Bloqueadas ou não usadas
- worldfootball, weltfussball, fbref, zerozero, kicker: bloqueiam (não tentadas, como pedido). footballdatabase.eu: não foi preciso.
- malaysianfootballleague.com: não testada (o transfermarkt e o Soccerway cobriram o que ela cobriria).
