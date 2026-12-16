# Fontes avaliadas: Campeonato Botsuanês (`bot-1`), 16/12/2026

### Soccerway (resultados)
- endereço: https://int.soccerway.com/botswana/premier-league-2013-2014/results/ (rótulos 2010-2011 a 2025-2026; 2005-2006 a
  2009-2010 dão 404)
- cobre: o fim de cada temporada (cerca de 105 jogos por página, das rodadas 17 a 30): data, mandante e placar
- como baixar: em lote, 15 páginas; o feed embutido (formato Flashscore) é lido por `revisao/BOT1/sw_ler.py`
- amostra:
  - 1.600 de 1.609 jogos casados, 1.596 placares iguais e 1.585 datas iguais (`revisao/BOT1/sw_x_pacote.txt`);
  - achou o mês errado da rodada 28 de 2013/14 (BOT1-005);
  - é a 3ª fonte de 2011/12: confirma os 105 jogos do ogol da 2ª metade.
- serve a: coleta-africa; buscar: datas e placares de 2010/11 em diante; o jogo "Final" Notwane x Satmos de 10/06/2015,
  que não está na RSSSF.

### Wikipédia fr (artigos de temporada)
- endereço: https://fr.wikipedia.org/wiki/Championnat_du_Botswana_de_football_2008-2009 (2004-2005 a 2025-2026)
- cobre: a tabela final ("Foot classement") e o "Tableau d'honneur" (campeão, promovidos e rebaixados, incluindo os da
  repescagem e os rebaixados fora de campo)
- como baixar: em lote (API, 50 títulos por pedido)
- amostra:
  - tabelas: 21 temporadas, 336 linhas; as diferenças são erros de digitação da própria fr (`revisao/BOT1/wiki_x_pacote.txt`);
  - rebaixados: 15 temporadas iguais às do pacote; nas outras 6 faltam os rebaixados no pacote (BOT1-001 e BOT1-002;
    `revisao/BOT1/fr_relegues.txt`).
- serve a: coleta-africa; buscar: os rebaixados de 2004/05 a 2011/12.

### Wikipédia en (artigos de temporada)
- endereço: https://en.wikipedia.org/wiki/2018%E2%80%9319_Botswana_Premier_League (1992, 1997, 1998, 1999 e de 2014-15 a
  2025-26)
- cobre: a tabela final (Sports table), o "status" (C, R) e a cidade dos clubes (2023-24)
- como baixar: em lote (API)
- amostra: 208 linhas; as diferenças são as da en:
  - em 2014/15 e 2015/16 a en conta o placar de campo dos jogos decididos fora de campo;
  - em 2018/19 falta a punição do Gaborone United;
  - em 2025/26, um jogo dado 2-0, como no Soccerway.
- serve a: coleta-africa; buscar: a cidade do VTM FC (BOT1-015).

### Wikipédia en (Copa e Liga dos Campeões da CAF)
- endereço: https://en.wikipedia.org/wiki/1989_African_Cup_of_Champions_Clubs ,
  https://en.wikipedia.org/wiki/2000_CAF_Champions_League
- cobre: o clube que representou o Botswana em cada edição (o campeão do ano anterior)
- como baixar: em lote (API)
- amostra: confirma 20 campeões de 1980 a 2001/02. Em 2000 o representante foi o Notwane, campeão de 1998, e não o campeão
  da mini liga de 1999 (BOT1-D1).
- serve a: revisão; buscar: o campeão dos anos sem tabela.

### Wikipédia en (artigos de clubes)
- endereço: https://en.wikipedia.org/wiki/Wonder_Sporting_Club , https://en.wikipedia.org/wiki/Mochudi_Centre_Chiefs_SC ,
  https://en.wikipedia.org/wiki/Security_Systems_F.C.
- cobre: fusões, trocas de nome, compras de vaga e cidade dos clubes
- como baixar: em lote (API)
- amostra: confirma todas as identidades da coleta (BOT1-020)
- serve a: coleta-africa; buscar: nome de época do Wonder Sporting (BOT1-016)

### Wikipédia es, pt, de (lista de campeões)
- endereço: https://es.wikipedia.org/wiki/Liga_Premier_de_Botsuana
- cobre: os campeões (a es também dá vices)
- amostra: 51 de 51 iguais, mas as três copiam a RSSSF. A es dá vices de 1995 e 1996 que não têm fonte.
- serve a: nada (não é independente)

### Mmegi (imprensa de Gaborone)
- endereço: https://www.mmegi.bw/sports/masitaoka-to-play-in-division-one-league/news (citado pela Wikipédia en)
- cobre: notícias de 2000 em diante (vendas de vaga, punições, tabelas)
- como baixar: jogo a jogo / notícia a notícia (não testado em lote)
- serve a: coleta-africa; buscar: a tabela final de 2003/04, os jogos de 1999 a 2004/05 e a repescagem de 2010/11

### Testadas sem uso
- transfermarkt: a busca acha clubes (BDF XI 16500, BMC 16501), mas não a liga com o código BOT1; não houve tempo de achar a
  liga.
- Bloqueadas (não tentadas, como pede a tarefa): worldfootball, weltfussball, fbref, kicker, fussballdaten, zerozero.
