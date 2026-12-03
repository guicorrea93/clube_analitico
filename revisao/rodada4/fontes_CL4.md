# Fontes do grupo CL4 (clubes e países, 03/12/2026)

### Códigos de clube nos calendários do ogol já guardados (data/cache/ogol*)
- endereço: data/cache/ogol-<slug>/calendario_<ano>_<edição>_p<n>.html (links `/equipe/<nome>/<código>` e a imagem `logos/equipas/<código>_...`)
- cobre: as 75 pastas de calendários guardadas pelas coletas (28.570 pares código x clube x ano ligados); não há pasta para hai-1, jam-1, pan-1, sur-1, tri-1, cuw-1 e gdr-1
- como baixar: nada a baixar (já está no disco); leitura em lote por revisao/CL4/ogol_ids.py (15 s)
- amostra: 37 códigos com mais de um cadastro e 48 cadastros com mais de um código; conferidos 12: 4 viraram achado (Ferroviário, Cabofriense, Omonia por outro caminho, Nancy), o resto é rótulo errado do ogol ou refundação já decidida
- serve a: banco-painel e todas as coletas; buscar: o mesmo código em dois cadastros (clube duplicado) e dois códigos no mesmo cadastro na mesma temporada (clubes juntados); o código da imagem do escudo contra o código do clube (escudo de outro clube)

### Cabeçalho de clubes das páginas da RSSSF Brasil já guardadas (data/coleta/bra-*-1/rsssfbrasil/)
- endereço: data/coleta/<slug>/rsssfbrasil/<uf><ano>.htm (linhas "NOME ... (Cidade)")
- cobre: cidade de cada clube por ano nos estaduais (onde a página traz a lista de participantes)
- como baixar: nada a baixar; grep por ano
- amostra: 18 clubes sem cidade com intervalo grande: 4 juntados, 1 duplicado, 3 certos, 10 sem cidade na página
- serve a: coleta-brasil; buscar: a cidade dos 485 clubes brasileiros sem cidade e a separação de homônimos (CL4-022)

### Wikipédia (pt, en, fr, es) pela API
- endereço: https://<lingua>.wikipedia.org/w/api.php?action=parse&prop=wikitext&format=json&redirects=1&page=<título>
- cobre: fundação, extinção, fusões e participações dos clubes (Cabofriense, Ferroviário do Recife, Barra de Teresópolis, EC Limoeiro, AA Colatina, Omonia, DFC Prag, FC Nancy, Neuchâtel Xamax, Uruguay Montevideo)
- como baixar: página a página; JSON (cache em data/cache/revisao/CL4/)
- amostra: 14 páginas; todas responderam (as de "CR Guará" e "AD Guará" não existem)
- serve a: todas as coletas; buscar: o artigo do clube quando dois cadastros parecem o mesmo (fundação e "não confundir com")

### Mapas de escudos do projeto (data/escudos/ogol_auto.json, espn_auto.json, paginas_auto.json)
- endereço: data/escudos/*.json e painel/index.html (const ESCUDOS, const CORES)
- cobre: de onde veio cada um dos 3.395 escudos do painel
- como baixar: nada a baixar; revisao/CL4/escudo_fora.py e escudo_fora_espn.py
- amostra: 2.814 escudos do ogol e 368 da ESPN conferidos contra os calendários/placares da própria competição: 1 errado em cada (Sanjoanense; USAC e Universidad); 10 + 7 entradas sem clube no banco
- serve a: banco-painel; buscar: escudo que só aparece no calendário de outra competição (homônimo) e entradas velhas que não saem do arquivo
