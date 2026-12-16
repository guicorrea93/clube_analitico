# Fontes avaliadas na revisão da bol-2 (16/12/2026)

### Soccerway (feed da página de resultados), Bolívia 2ª divisão
- endereço: https://int.soccerway.com/bolivia/copa-simon-bolivar-<ano>/results/ (2016-2017, 2017 a 2026) e https://int.soccerway.com/bolivia/nacional-b-<aaaa-aaaa>/results/ (2013-2014 a 2015-2016; 2012/13 em https://int.soccerway.com/bolivia/nacional-b-2012-2013/results/). 2009, 2010 e nacional-b-2011-2012 dão 404.
- cobre: placar, data (hora unix), mando e rodada; 99 a 128 jogos por página (2012/13 a 2026), inclusive a etapa departamental de 2020-2025, que o pacote só tem em tabela (355 jogos a mais).
- como baixar: em lote, uma página por temporada; o feed vem duplicado na página (tirar repetidos) e soma 1 gol ao vencedor dos pênaltis.
- amostra: 1.145 jogos casados com o pacote: 1.122 placares iguais (98%, 11 deles só com o ajuste dos pênaltis), 1.057 datas iguais ou a 1 dia; 31 mandos contrários (21 no mata-mata de 2026). Leitor e comparação: revisao/BOL2/sw_ler.py, revisao/BOL2/sw_x_pacote.py.
- serve a: coleta-sulamerica; buscar: datas e mandos do mata-mata de 2026 e 2025, datas de 2024, o jogo que falta em 2019, os jogos da etapa departamental de 2020-2025, terceira opinião nos placares da Wikipédia.

### Wikipédia es "Copa Simón Bolívar (ascenso)"
- endereço: https://es.wikipedia.org/wiki/Copa_Sim%C3%B3n_Bol%C3%ADvar_(ascenso)
- cobre: campeão, placar da final, vice (com a marca de quem subiu na promoção), 3º da Nacional B, técnico e goleador, 1989-2026; "Renunció al ascenso" em 1989-1992.
- como baixar: em lote (uma página).
- amostra: 38 de 38 campeões e 38 de 38 vices iguais ao pacote; finais de 1998-2026 iguais (só os pênaltis de 2000 divergem, 6-5 x 4-2); goleadores conferem em 2010 e 2015/16.
- serve a: coleta-sulamerica; buscar: artilheiros (17 edições), finais de 1989-1997 (placar), departamento dos clubes da lista.

### Wikipédia en "Copa Simón Bolívar (Bolivia)" e "Liga Nacional B"
- endereço: https://en.wikipedia.org/wiki/Copa_Sim%C3%B3n_Bol%C3%ADvar_(Bolivia) ; https://en.wikipedia.org/wiki/Liga_Nacional_B
- cobre: campeão e vice 1989-2026 (e 3º da Nacional B).
- como baixar: em lote.
- amostra: 38 de 38 campeões e vices iguais.
- serve a: revisão (2ª fonte de campeão e vice).

### Wikipédia en das edições 2008, 2009 e 2010
- endereço: https://en.wikipedia.org/wiki/Copa_Simon_Bolivar_2008 (e 2009, 2010)
- cobre: tabelas e mata-mata.
- amostra: 2009 bate nos 12 placares do mata-mata; 2008 e 2010 não (final de 2008 2-1 e 1-1, quando a RSSSF e a Wikipédia es dão 3-0 e 4-0; grupos de 2008 diferentes da RSSSF; datas de 2010 em setembro). Páginas sem referência.
- serve a: nada (descartar 2008 e 2010; 2009 só como 3ª opinião).

### Artigos de clubes na Wikipédia es/en
- endereço: https://es.wikipedia.org/wiki/Club_Empresa_Minera_Huanuni ; https://es.wikipedia.org/wiki/Club_Deportivo_Universidad_Cruce%C3%B1a ; https://es.wikipedia.org/wiki/Club_Uni%C3%B3n_Tarija ; https://en.wikipedia.org/wiki/Academia_Deportiva_Fancesa
- cobre: fundação, refundação, cidade, temporadas na 1ª divisão.
- serve a: coleta-sulamerica (identidade: BOL2-D1 a D3, BOL2-024).
