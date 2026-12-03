# Fontes avaliadas — grupo ASI (jpn-1, kor-1, ksa-1, uae-1, irn-1) — 03/12/2026

### transfermarkt (com), "gesamtspielplan" da liga
- endereço: https://www.transfermarkt.com/saudi-pro-league/gesamtspielplan/wettbewerb/SA1/saison_id/2012 (J1: JAP1; K League: RSK1; UAE: UAE1; Irã: IRN1). Atenção: saison_id N = temporada N/N+1 nas ligas de calendário europeu e = ano N+1 na J1 e na K League (JAP1 saison 2009 = J1 2010). Temporada que não existe redireciona para a atual (checar a data do 1º jogo).
- cobre: data (dia local), hora (CET), mandante, visitante e placar de todos os jogos da temporada numa página só. J1 1996 (parcial), 2007-2025; K League 2000 (parcial), 2003-2025; Arábia 1999/00-2007/08 parcial (51 a 88 jogos), 2008/09-2025/26 completa; Emirados 2010/11-2025/26; Irã 2001/02-2025/26 completo. A ficha do jogo (spielbericht) marca "(uncontested)" nos jogos decididos fora de campo.
- como baixar: em lote (1 página por temporada, ~760 KB, HTML); ficha jogo a jogo.
- amostra: 13.900 jogos comparados (jpn 2.098, kor 1.404, ksa ~4.000, uae ~2.700, irn 6.000): placares iguais em todos menos 25; dos 25, o TM estava certo em 17 (confirmado por RSSSF, Wikipédia ou tabela) e errado em 4 (mando trocado; Al-Wasl x Al-Nasr 2022/23 com o lado do awd trocado).
- serve a: coleta-asia; buscar: datas (Irã, Arábia), placares que não fecham a tabela da RSSSF, jogos "uncontested". Script: revisao/ASI/comparar_tm.py e tm_lote.py.

### Wikipédia em japonês (temporadas da JSL e da J.League)
- endereço: https://ja.wikipedia.org/wiki/1980年のJSL ; https://ja.wikipedia.org/wiki/1993年のJリーグ ; https://ja.wikipedia.org/wiki/日本サッカーリーグ ; https://ja.wikipedia.org/wiki/J1リーグ (wikitexto: index.php?title=...&action=raw)
- cobre: tabela final (年間順位) de cada JSL 1965-1991/92 citando o livro oficial 日本サッカーリーグ全史; gols por temporada; campeão, vice e rebaixados; artilheiros; tabela anual oficial dos anos de dois turnos (1993-2004, 2015-2016).
- como baixar: em lote (uma página por temporada); wikitexto.
- amostra: 25 de 27 tabelas da JSL iguais ao banco (1980 e 1981 diferem: JPN1-001); 13 de 13 tabelas anuais iguais; 60/60 campeões.
- serve a: coleta-asia; buscar: tabelas da JSL, artilheiros, total de gols por ano.

### Wikipédia em coreano (temporadas e "경기 결과")
- endereço: https://ko.wikipedia.org/wiki/K리그1 ; https://ko.wikipedia.org/wiki/1997년_K리그의_경기_결과
- cobre: campeão e vice oficiais (seção 시즌별 우승 구단), jogos de cada ano com data, estádio e autores (1983-2012+), classificação final (최종 순위). Cuidado: a tabela "대회" da página K리그1 lista o 1º da fase de liga, não o campeão.
- como baixar: em lote (uma página por ano).
- amostra: 43/43 campeão e vice; 510 jogos (1985, 1989, 1991, 1993, 1997) 510 iguais.
- serve a: coleta-asia; buscar: autores dos 23 jogos sem autores, nomes dos estrangeiros.

### Wikipédia em árabe (temporadas da liga saudita e lista dos Emirados)
- endereço: https://ar.wikipedia.org/wiki/الدوري_السعودي_الممتاز_1994–95 ; https://ar.wikipedia.org/wiki/الدوري_السعودي_للمحترفين ; https://ar.wikipedia.org/wiki/الدوري_الإماراتي_للمحترفين
- cobre: campeões sauditas desde 1957 (iguais ao banco); jogos do "Golden Box" (semis, 3º lugar, final) com data, estádio, autores e público nas páginas de 1993/94 a 2006/07; lista de campeões e tabela de títulos dos Emirados (a lista tem 1992/93 e 1994/95 trocados; a tabela de títulos da mesma página está certa).
- como baixar: em lote (wikitexto).
- amostra: 69/69 campeões sauditas; 53/53 dos Emirados (pela tabela de títulos); finais de 1994/95 e 1995/96 que faltam no pacote; 1996/97 diverge da RSSSF em 2 placares.
- serve a: coleta-asia; buscar: finais e datas do playoff saudita 1990/91-2006/07.

### Wikipédia em persa (لیگ برتر خلیج فارس)
- endereço: https://fa.wikipedia.org/wiki/لیگ_برتر_خلیج_فارس
- cobre: campeões, vices e 3ºs da Pro League (2001/02 em diante), jogos não disputados/abandonados (seção بازی‌های برگزار نشده و نیمه تمام).
- como baixar: em lote.
- amostra: títulos da Pro League iguais (Persepolis 9, Sepahan 5, Esteghlal 4, Foolad 2).
- serve a: coleta-asia; buscar: jogos dados fora de campo, nomes dos clubes antigos ("Sha. Sari").

### Wikipédia em inglês (temporadas com tabela de resultados)
- endereço: https://en.wikipedia.org/wiki/2018–19_Saudi_Pro_League ; https://en.wikipedia.org/wiki/2022–23_UAE_Pro_League ; https://en.wikipedia.org/wiki/Paykan_F.C.
- cobre: matriz de resultados (match_XXX_YYY) e tabela final por temporada; artigos dos clubes (identidade).
- como baixar: em lote (wikitexto).
- amostra: 7 jogos da Arábia 2018/19 (desempatou RSSSF x ogol); tabela dos Emirados 2022/23 (confirma o awd 3-0).
- serve a: coleta-asia; buscar: desempate de placar quando RSSSF e ogol divergem.

### Emirates 24|7 (jornal)
- endereço: https://www.emirates247.com/sports/local/the-disciplinary-committee-decides-to-lose-al-nasr-0-3-to-al-wasl-2023-02-22-1.702184
- cobre: decisões disciplinares da UAE Pro League.
- como baixar: jogo a jogo (busca).
- amostra: 1 de 1 (Al-Wasl 3-0 Al-Nasr, 2022/23).
- serve a: coleta-asia; buscar: jogos dados fora de campo nos Emirados.
