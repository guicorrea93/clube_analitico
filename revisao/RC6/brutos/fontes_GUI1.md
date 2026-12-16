# Fontes avaliadas: Campeonato Guineense (`gui-1`), 16/12/2026

### Soccerway (Ligue 1 da Guiné)
- endereço: https://www.soccerway.com/guinea/ligue-1-2013-2014/results/ (rótulos de 2013-2014 a 2025-2026, pela página
  https://www.soccerway.com/guinea/ligue-1/archive/)
- cobre: o fim de cada temporada (~105 jogos de 132-183), data, mando e placar, 2013/14 a 2025/26
- como baixar: em lote (uma página por temporada); feed embutido formato Flashscore (`revisao/GUI1/sw_ler.py`, UTC+0)
- amostra: 1.321 jogos casados, 1.315 placares iguais, 1.236 datas iguais (`revisao/GUI1/sw_x_pacote.txt`)
- serve a: coleta-africa; buscar: datas de 2022/23 (rodada 22), as 2 sem data de 2018/19, o 3º voto nos placares
  divergentes

### Wikipédia fr (artigos de temporada)
- endereço: https://fr.wikipedia.org/wiki/Championnat_de_Guin%C3%A9e_de_football_2013-2014 (e 1992, 2008-2009 a
  2025-2026; "2011" = 2010/11, "2013" = 2012/13)
- cobre: tabela final ("Foot classement"), artilheiro na infobox, promovidos/rebaixados
- como baixar: em lote, API parse (wikitext)
- amostra: 249 linhas de 19 temporadas, 226 iguais; 23 diferentes: 10 incoerentes na própria fr (V+E+D ≠ J ou pontos),
  12 com 1 a 3 gols de diferença e 1 de pontos (2021/22 Flamme Olympique 24 x 21) (`revisao/GUI1/comparar_frwiki.txt`).
  Em boa parte copia a RSSSF (cita a página).
- serve a: coleta-africa; buscar: artilheiros (2014/15, 2016/17, 2020/21 batem com a en: GUI1-015)

### Wikipédia fr e en (artigo da liga)
- endereço: https://fr.wikipedia.org/wiki/Championnat_de_Guin%C3%A9e_de_football ;
  https://en.wikipedia.org/wiki/Guin%C3%A9e_Championnat_National
- cobre: palmarès (fr = en), "Top goalscorers" (en, 11 temporadas)
- como baixar: em lote, API parse
- amostra: 50 de 54 campeões iguais à RSSSF; os 4 diferentes são os da decisão (GUI1-D1)
- serve a: coleta-africa

### Wikipédia (clubes)
- endereço: https://en.wikipedia.org/wiki/Acad%C3%A9mie_SOAR , https://en.wikipedia.org/wiki/Hafia_FC ,
  https://fr.wikipedia.org/wiki/Horoya_Athletic_Club
- cobre: nomes anteriores, cidade, história
- serve a: coleta-africa; buscar: CO Coyah = Académie SOAR (Ratoma), continuidade do Hafia/Horoya

### transfermarkt
- endereço: https://www.transfermarkt.com/horoya-ac/erfolge/verein/8474
- cobre: só os títulos do clube (rótulos de temporada deslocados; 20 títulos do Horoya, sem 1986 e 2025/26); a liga da
  Guiné não tem página de competição
- serve a: não recomendado para jogos

### Não testadas (tempo)
- guineefoot.info, footballdatabase.eu (limite diário), liguepro-gn.com.
