#!/bin/sh
# Revisão SAB: baixa as páginas da Wikipédia es das temporadas da amostra da arg-2 (cache em data/cache/revisao/SAB/)
for t in "Campeonato de Primera División B 1928 (Argentina)" "Campeonato de Segunda División 1938 (Argentina)" "Campeonato de Segunda División 1945 (Argentina)" "Campeonato de Primera División B 1955 (Argentina)" "Campeonato de Primera División B 1965 (Argentina)" "Campeonato de Primera División B 1975 (Argentina)" "Campeonato de Primera División B 1985 (Argentina)" "Campeonato Nacional B 1990-91" "Campeonato Nacional B 1995-96" "Campeonato de Primera B Nacional 2005-06" "Campeonato de Primera B Nacional 2015" "Campeonato de Primera Nacional 2023" "Campeonato de Primera B Nacional 2014"; do
  u=$(python -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1].replace(' ','_')))" "$t")
  f=$(python -I revisao/SAB/baixar.py "https://es.wikipedia.org/w/api.php?action=parse&page=$u&prop=wikitext&format=json&redirects=1")
  echo "$t|$f"
done
