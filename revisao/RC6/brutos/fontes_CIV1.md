# Fontes avaliadas na revisão da civ-1 (CIV1, 16/12/2026)

### Wikipédia fr, artigos de temporada ("Championnat de Côte d'Ivoire de football <ano>")
- endereço: https://fr.wikipedia.org/w/api.php?action=parse&format=json&formatversion=2&prop=wikitext&page=Championnat_de_C%C3%B4te_d%27Ivoire_de_football_2000
- cobre: 35 temporadas (1981, 1991, 1993-1995, 1997-2026): tabela final (e dos grupos), rebaixados e promovidos, vagas
  continentais, artilheiro (infobox); matriz de resultados (sem datas) em 1997-2003, 2014/15-2019/20 e 2025/26
- como baixar: em lote (API, 1 pedido por temporada; 35 pedidos); wikitexto (`revisao/CIV1/baixar_frwiki.py`,
  `fr_tabelas.py`, `comparar_frwiki.py`, `comparar_frmatriz.py`, `rebaixados.py`)
- amostra: tabelas 447 de 513 linhas iguais (as 66 diferentes são quase todas erro de digitação da fr: V+E+D ou pontos que
  não fecham; 11 de 2015/16 são a regra dos 0-5); vices 34 de 34; matrizes 2.060 de 2.139 células (as outras: placar
  inventado para "w-l"/"tie" de 1997, mando invertido em 14 jogos, Korhogo x Bassam 1999, erros dela em 2002, 2015/16
  e 2018/19)
- serve a: coleta-africa; buscar: mando dos jogos de 1998-2001, rebaixados e promovidos (2001, 1997), vagas continentais
  (2000), artilheiros que faltam, nomes de época
- cuidado: os artigos citam a RSSSF como fonte (linhagem RSSSF); matrizes de 2015/16 e 2018/19 com erros (o Soccerway
  confirma o pacote); matrizes de 2014/15 a 2019/20 com o nome do clube numa linha e as células na seguinte

### Wikipédia fr, palmarès ("Championnat de Côte d'Ivoire de football")
- endereço: https://fr.wikipedia.org/wiki/Championnat_de_C%C3%B4te_d%27Ivoire_de_football
- cobre: campeão de 1960 a 2026 (sem vice)
- como baixar: em lote (1 página)
- amostra: 67 de 67 campeões iguais ao pacote
- serve a: coleta-africa; buscar: 2ª fonte de campeão

### Soccerway (feed da página de resultados)
- endereço: https://int.soccerway.com/ivory-coast/ligue-1-<aaaa ou aaaa-aaaa>/results/ (2007 a 2012 no ano civil;
  2012-2013 a 2025-2026)
- cobre: ~2º turno de 2007 a 2025/26 (105-109 jogos por temporada) e quase toda a 2011 e a 2012 (105 e 106 jogos, que o
  pacote não tem): data, rodada, placar
- como baixar: em lote (1 página por temporada, ~570 KB; o feed repete a última rodada: tirar pelo id); leitor
  `revisao/CIV1/sw_ler.py` (cópia do da PAR2), comparação `revisao/CIV1/sw_x_pacote.py`
- amostra: 1.883 jogos casados (2007-2025/26): 1.872 placares iguais (99,4%), 1.844 datas iguais; as diferenças estão em
  `revisao/CIV1/sw_x_pacote.txt`
- serve a: coleta-africa; buscar: jogos de 2011 e 2012 (D-CIV1-3), 3ª opinião de datas e placares (2023/24 SOL x ASI)
- cuidado: não tem 2005 e 2006 (404); nomes curtos ("Sewe" = Séwé Sport; "San Pedro" = FC San-Pédro; "Bouake" =
  ASC Bouaké até 2013 e Bouaké FC depois); alguns 0-0 parecem jogo sem dado (2007 e 2008)

### abidjanshow.com (imprensa marfinense, palmarès)
- endereço: https://www.abidjanshow.com/news/actu/182775-football-le-palmares-complet-du-championnat-de-cote-divoire
- cobre: campeão de 1960 a 2018/19
- como baixar: 1 página HTML
- amostra: 59 de 59 iguais ao pacote
- serve a: coleta-africa; buscar: 3ª fonte de campeão (independente da RSSSF)

### Wikipédia fr, artigos de clube (USC Bassam, Alliance Bouaké, ASC Bouaké)
- endereço: https://fr.wikipedia.org/wiki/Union_sportive_des_clubs_de_Bassam ; https://fr.wikipedia.org/wiki/Alliance_Bouak%C3%A9
- cobre: história do clube (USC Bassam campeão da 2ª divisão em 1997, com fontes de jornal; Alliance finalista da Copa
  de 1977)
- como baixar: 1 página por clube (API)
- amostra: 3 artigos lidos
- serve a: coleta-africa; buscar: identidade (D-CIV1-1, D-CIV1-2)

### transfermarkt
- endereço: https://www.transfermarkt.com/wettbewerbe/national/wettbewerbe/38 (Costa do Marfim)
- cobre: não tem a liga marfinense (a página do país e a do ASEC não ligam a nenhuma liga; códigos testados ELF1, CI1,
  IC1 dão a página genérica)
- serve a: nada

### supersport.ci (palmarès)
- endereço: https://www.supersport.ci/autres/ligue-1-le-palmares-depuis-1960/
- cobre: a página responde, mas o conteúdo é montado no navegador (o HTML não traz a lista)
- serve a: nada por curl
