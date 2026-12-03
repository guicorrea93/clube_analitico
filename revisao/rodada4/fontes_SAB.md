# Fontes avaliadas — grupo SAB (arg-2, col-2, ecu-2, uru-2), 03/12/2026

### Wikipédia es — páginas de temporada da 2ª divisão argentina
- endereço: https://es.wikipedia.org/wiki/Campeonato_de_Primera_Divisi%C3%B3n_B_1970_(Argentina) (também "Campeonato de
  Segunda División 1938 (Argentina)", "Campeonato Nacional B 1990-91", "Campeonato de Primera B Nacional 2015",
  "Campeonato de Primera Nacional 2023")
- cobre: tabela, resultados rodada a rodada com data e estádio (1930s-2020s; 1928 sem resultados; 1995-96 e 2005-06 só as
  finais), ascensos/descensos, campeão
- como baixar: em lote pela API (action=parse&prop=wikitext), uma página por temporada; tabelas "Local | Resultado |
  Visitante | Estadio | Fecha" (script revisao/SAB/amostra_wiki.py lê)
- amostra: 4.045 jogos casados em 11 temporadas; 3.908 iguais ao pacote (RSSSF), 25 placares e 104 datas diferentes
- serve a: coleta-sulamerica; buscar: 2ª opinião de placar e data da arg-2 antes de 2008 (sem ESPN); atenção: cita a RSSSF
  em parte, não é linhagem totalmente independente

### Wikipédia es — "Primera B (Argentina)" e "Primera B Nacional"
- endereço: https://es.wikipedia.org/wiki/Primera_B_(Argentina) ; https://es.wikipedia.org/wiki/Primera_B_Nacional
- cobre: campeão, vice e 3º de 1934-1985 e 1986/87-2026; "Movilidad interdivisional" (quem subiu e caiu, 1937-1985)
- como baixar: em lote (uma página); tabelas wiki
- amostra: campeões 1934-2025 iguais ao pacote fora 1970 e 2014; acessos 1937-1985 iguais fora 1939 (Talleres RE)
- serve a: coleta-sulamerica; buscar: campeão/vice/acesso de cada edição; 2026 (Godoy Cruz)

### Wikipédia es — "Categoría Primera B" e "Anexo:Ascensos y descensos de la Categoría Primera A"
- endereço: https://es.wikipedia.org/wiki/Categor%C3%ADa_Primera_B ;
  https://es.wikipedia.org/wiki/Anexo:Ascensos_y_descensos_de_la_Categor%C3%ADa_Primera_A
- cobre: campeão, placar das finais e vice 1991-2026 ("homologados pela Dimayor"); subidos e caídos ano a ano
- como baixar: em lote (duas páginas)
- amostra: 37 de 37 campeões; diferenças só em 2025 (dois campeões) e no vice de 2002; acessos 1991-2025 iguais
- serve a: coleta-sulamerica; buscar: 2025-I/II, 2026-I/II, vice 2002

### Wikipédia es — "Serie B de Ecuador" (Historial)
- endereço: https://es.wikipedia.org/wiki/Serie_B_de_Ecuador#Historial
- cobre: campeão, vice, 3º e 4º de cada etapa, 1971-2026 (não cobre a Segunda de 1967-1970, 1973, 1983-1988)
- como baixar: em lote (uma página)
- amostra: campeões iguais em todas; vices iguais onde o pacote tem, fora 2018
- serve a: coleta-sulamerica; buscar: os 30 vices que faltam (1974-1999) e 2026

### Wikipédia es — "Segunda División Profesional de Uruguay" (Títulos de Liga por año)
- endereço: https://es.wikipedia.org/wiki/Segunda_Divisi%C3%B3n_Profesional_de_Uruguay
- cobre: campeão, vice (2º lugar de acesso), 3º, artilheiro, técnico e rebaixado, 1942-2026
- como baixar: em lote (uma página); script revisao/SAB/uru2_es_lista.py compara com o pacote
- amostra: campeões 1942-2025 iguais; vices diferentes em 2009/10-2025 (URU2-001) e 28 vices que o pacote não tem
- serve a: coleta-sulamerica; buscar: vices

### Wikipédia es — páginas de clubes (Ferro Carril Oeste, Deportivo Morón, Banfield, Delfín)
- endereço: https://es.wikipedia.org/wiki/Club_Ferro_Carril_Oeste ; .../Club_Deportivo_Mor%C3%B3n ;
  .../Club_Atl%C3%A9tico_Banfield ; .../Delf%C3%ADn_Sporting_Club
- cobre: palmarés e identidade (fundação, franquia)
- como baixar: jogo a jogo (uma página por clube)
- amostra: decidiu a prova das decisões D-26, D-30, D-31
- serve a: coleta-sulamerica; buscar: títulos e linhagem quando a lista diverge

### RSSSF — páginas da temporada (não só a lista de campeões)
- endereço: https://www.rsssf.org/tablesa/arg2-70.html (e arg2-39, arg2024; uru2022, uru2023; ecua2champ)
- cobre: fases, grupo final, grupo do rebaixamento, notas de tribunal
- como baixar: já está em data/coleta/<slug>/rsssf/ e data/coleta/<pais>-1/rsssf/
- amostra: mostrou o grupo final de 1970 (Ferro), o "Relegation Group" que falta, a linha "[R]" errada de 1939, as linhas
  repetidas de 2024 e as datas "[Apr 24, Estadio ...]" de 2022/2023
- serve a: coleta-sulamerica; buscar: conferir a lista de campeões contra a página da própria temporada

### Transfermarkt (gesamtspielplan)
- endereço: https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/ARG2/saison_id/2015 (URU2 também responde)
- cobre: jogos com data e placar, só temporadas recentes (ARG2 saison_id antigo cai na temporada atual); COL2, ECU2, KO2,
  CL2 e EC2 não existem
- como baixar: uma página por temporada; HTML
- amostra: não usada (cobertura curta)
- serve a: coleta-sulamerica; buscar: 3ª fonte de placar e data da uru-2 e arg-2 recentes, se precisar

### BDFA (bdfa.com.ar)
- endereço: https://www.bdfa.com.ar/
- cobre: base argentina de jogos e jogadores (não explorada a fundo)
- como baixar: responde 200 por curl; estrutura por torneio a mapear
- amostra: nenhuma (só teste de acesso)
- serve a: coleta-sulamerica; buscar: 3ª fonte para os 25 placares divergentes da arg-2 (ARG2-012)

### ogol
- endereço: https://www.ogol.com.br/edicao/primera-b-nacional-2005-06/
- cobre: responde com redirecionamento (302); a coleta já disse que não tem as 2ªs de Colômbia, Equador e Uruguai
- amostra: não usada
