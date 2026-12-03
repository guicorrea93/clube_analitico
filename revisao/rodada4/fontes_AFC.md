# Fontes avaliadas — grupo AFC (tan-1, ang-1, cod-1, sdn-1, mli-1) — 03/12/2026

### Wikipédia pt — Girabola
- endereço: https://pt.wikipedia.org/wiki/Girabola (seção "Títulos por edição")
- cobre: campeão, vice, 3º, artilheiro e gols de todas as edições de 1979 a 2025/26 (e o Provincial colonial 1941-1974)
- como baixar: em lote (1 página); wikitexto pela API
- amostra: campeões 48 de 48; vices 46 de 46 (Desportivo da TAAG = "Sport Aviação"); 3º 43 de 45 (1994 e 1998 diferem); artilheiros 5 de 5 com a RSSSF
- serve a: coleta-africa; buscar: artilheiros (ANG1-008), 3º lugar, nomes de época (Benfica de Nova Lisboa = Mambroa)

### Wikipédia en — matrizes de resultados dos artigos de temporada (Module:Sports results)
- endereço: https://en.wikipedia.org/wiki/2016_Girabola (modelo: "AAAA Girabola", "AAAA–AA Tanzanian Premier League", "AAAA Sudan Premier League")
- cobre: placar de todos os jogos da temporada (sem data) onde há matriz: Angola 2003, 2008, 2012, 2016, 2021/22; Tanzânia 2022/23; Sudão 2009, 2015. Mali e RD Congo: os artigos só têm a tabela (sem matriz)
- como baixar: em lote (1 página por temporada); wikitexto; script revisao/AFC/wiki_matriz.py (mapa de siglas à mão quando o nome falta)
- amostra: ang-1 1.076 de 1.084; tan-1 240 de 240; sdn-1 248 de 250 (todas com a tabela da RSSSF fechando)
- serve a: coleta-africa; buscar: segunda leitura de placar (a coleta usou só as tabelas desses artigos). Não é totalmente independente da RSSSF

### Wikipédia fr — palmarès das ligas
- endereço: https://fr.wikipedia.org/wiki/Championnat_de_r%C3%A9publique_d%C3%A9mocratique_du_Congo_de_football ; https://fr.wikipedia.org/wiki/Coupe_de_r%C3%A9publique_d%C3%A9mocratique_du_Congo_de_football ; https://fr.wikipedia.org/wiki/Championnat_du_Mali_de_football ; https://fr.wikipedia.org/wiki/Championnat_du_Soudan_de_football ; https://fr.wikipedia.org/wiki/Championnat_d%27Angola_de_football ; https://fr.wikipedia.org/wiki/Championnat_de_Tanzanie_de_football
- cobre: campeão por ano (RD Congo: campeão e vice com placar da final 1958-1997 na página da Coupe du Congo; artilheiros 2000-2015); Mali, Sudão, Angola: só campeão; Tanzânia: mistura a Union League (1982-2003)
- como baixar: em lote; wikitexto
- amostra: cod-1 60 de 60; ang-1 48 de 48; mli-1 50 de 52 (1990/91 e 1993/94); sdn-1 diverge nos anos 1960-1970 e em 1988 e ainda dá o Al-Merreikh em 2026
- serve a: coleta-africa; buscar: vices da era da copa congolesa, artilheiros da LINAFOOT, contagem de títulos

### Wikipédia ar — الدوري السوداني الممتاز
- endereço: https://ar.wikipedia.org/wiki/%D8%A7%D9%84%D8%AF%D9%88%D8%B1%D9%8A_%D8%A7%D9%84%D8%B3%D9%88%D8%AF%D8%A7%D9%86%D9%8A_%D8%A7%D9%84%D9%85%D9%85%D8%AA%D8%A7%D8%B2
- cobre: campeões de 1965 a hoje
- como baixar: em lote; wikitexto
- amostra: diverge da RSSSF em 1966, 1967, 1970, 1975, 1977 e 1988, e da fr e da en em outros anos
- serve a: coleta-africa (decisão D-AFC-02); buscar: contagem local de títulos

### Imprensa (Africa Soccer, Goal árabe, FIFA+)
- endereço: https://africasoccer.com/?p=655441 (Sudão 2026, CAS); https://www.goal.com/ar/ (Al-Hilal 27º título, 07/10/2018); https://www.plus.fifa.com/en/showcase/b77003a0-2dd0-4000-880d-dcf126217b34 (Stade Malien 24º título)
- cobre: decisões recentes e contagem de títulos
- como baixar: página a página (WebFetch/WebSearch); a FIFA+ deu 503 (só o resultado de busca)
- amostra: 3 consultas, todas úteis para decisão
- serve a: coleta-africa; buscar: contagem oficial de títulos (testa escopos)

### Testadas e descartadas
- transfermarkt: não tem as ligas de Tanzânia, Angola, RD Congo, Sudão e Mali (busca e códigos de liga vazios; a página de títulos do clube não lista a liga).
- soccerway (int.soccerway.com) e globalsportsarchive: redirecionam para a página genérica.
- besoccer e kooora: não abriram (erro).
- Wikipédia sw (Ligi Kuu Tanzania Bara): listas de clubes copiadas de um ano para o outro; não serve.
- Wikipédia fr, artigos de temporada (Mali 2012-13 e 2022-23, RD Congo 2018-19): sem resultados jogo a jogo.
- linafoot.net (palmarès oficial citado pela fr): baixado (data/cache/revisao/AFC/), não lido a fundo; vale olhar para a RD Congo.
