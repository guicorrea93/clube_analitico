# Fontes avaliadas — grupo EUB (tur-1, gre-1, cyp-1), 03/12/2026

### transfermarkt — calendário completo da temporada
- endereço: https://www.transfermarkt.com/super-lig/gesamtspielplan/wettbewerb/TR1/saison_id/2011 (GR1 = Grécia, ZYP1 = Chipre, slug "protathlima-cyta"; saison_id = ano de início)
- cobre: placar, data, hora e rodada de todos os jogos; Turquia desde 1988/89 pelo menos (1965/66 só 6 jogos); Grécia desde 1995/96 pelo menos; Chipre desde 2005/06 (2005/06 com 150 de 182 jogos). Temporada sem página redireciona para a atual (Chipre 1995).
- como baixar: em lote, uma página HTML por temporada (leitor em revisao/EUB/tm.py)
- amostra: placares 2.823/2.826 (tur), 2.001/2.001 (gre), 696/696 (cyp); datas 2.785/2.826, 1.886/2.001, 635/696 (quase tudo 1 dia)
- serve a: coleta-europa; buscar: data dos jogos com clube em 2 jogos no mesmo dia, terceira opinião em placar/mando contestado, temporadas novas

### Wikipédia em turco — lista de campeões e artigos de temporada
- endereço: https://tr.wikipedia.org/wiki/Türkiye_futbol_şampiyonları_listesi ; https://tr.wikipedia.org/wiki/1975-76_Türkiye_1._Futbol_Ligi
- cobre: campeão, vice, 3º e artilheiro de todas as edições (Şampiyonası, Millî Küme, Federasyon Kupası, liga); matriz de resultados (cita TFF e Mackolik), caixa com rebaixados, notas de tribunal (1963/64)
- como baixar: em lote (API parse, wikitexto; módulo "Spor sonuçları" com match_X_Y)
- amostra: campeão/vice/3º 97/97; artilheiros 65/68 da era da liga; matriz 1.908/1.922 (as 14 diferenças = matriz inglesa: mesma linhagem)
- serve a: coleta-europa; buscar: artilheiros da era antiga (TUR1-008), explicações de tribunal

### Wikipédia em grego — lista de campeões e artigos de temporada (Grécia)
- endereço: https://el.wikipedia.org/wiki/Πρωτάθλημα_Ελλάδας_ποδοσφαίρου_ανδρών ; https://el.wikipedia.org/wiki/Α΄_Εθνική_ποδοσφαίρου_ανδρών_1975-1976 ; https://el.wikipedia.org/wiki/Πανελλήνιο_πρωτάθλημα_ποδοσφαίρου_ανδρών_1945-1946
- cobre: campeão, vice e 3º; ordem final do play-off europeu (2007/08-2016/17); matrizes das temporadas; na era antiga, fichas com data, estádio e autores dos gols citando jornais da Biblioteca Nacional (efimeris.nlg.gr); artilheiros
- como baixar: em lote (API parse); títulos "Α΄ Εθνική ποδοσφαίρου ανδρών AAAA-AAAA" e "Πανελλήνιο πρωτάθλημα ποδοσφαίρου ανδρών AAAA-AAAA"
- amostra: matrizes 1.569/1.572 (3 erros da própria matriz grega); datas de 1945/46 corrigem 3 da Wikipédia inglesa; artilheiros confirmam a RSSSF em 3 de 3
- serve a: coleta-europa; buscar: datas e autores dos gols da era antiga (1927/28-1958/59), vices do play-off, ordem de 1957/58

### Wikipédia em grego — artigos de temporada (Chipre)
- endereço: https://el.wikipedia.org/wiki/Α΄_κατηγορία_ποδοσφαίρου_ανδρών_Κύπρου_1974-75
- cobre: sistema de pontos (cita a publicação da federação, ΚΟΠ 2013), matriz de resultados, artilheiro, data de início, rebaixados
- como baixar: em lote (API parse)
- amostra: matrizes 1.079/1.079 (mesma linhagem da inglesa: não é prova independente de placar); sistema 3-2-1 confirmado em 1960/61, 1965/66, 1969/70 e 2-1-0 em 1970/71
- serve a: coleta-europa; buscar: sistema de pontos e notas de cada temporada; não serve para conferir placar

### RSSSF — página de temporada do Chipre
- endereço: https://www.rsssf.org/tablesc/cyp47.html (cypAA.html até 2009; cypAAAA.html depois)
- cobre: tabela, notas de retirada ("withdrew"), "No relegation", estádios; sem matriz antes de 2009/10
- como baixar: em lote (a coleta já tem as 89 páginas em data/coleta/cyp-1/rsssf/)
- amostra: notas de retirada explicam 10 marcas de rebaixado erradas (CYP1-004)
- serve a: coleta-europa; buscar: retiradas, fusões e quem caiu de fato

### Fontes testadas e descartadas
- mackolik.com (arquivo de temporadas): o endereço antigo redireciona para outra competição; não serve.
- transfermarkt para temporadas antigas (Turquia antes de 1988, Grécia antes de 1995, Chipre antes de 2005): quase vazio.
