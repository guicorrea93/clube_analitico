# uf ano regex
while read uf ano rx; do
  echo "######## $uf $ano $rx"
  for f in $(ls data/coleta/bra-$uf-1/rsssfbrasil/ | grep -E "^$uf$ano|$ano" | head -2); do
    python revisao/RC6/BR11/linhas_tabela.py $uf $f "$rx" | grep -E ">>>|deduct|punid|descont|bonus|extra|perdeu|lost" | grep -vE "^\s*[0-9]+: >>> +[0-9]+/[0-9]+" | head -20
  done
done <<'L'
al 2004 Capela
am 1977 Libermorro
am 2009 Rio.Negro
am 2010 CDC|Sul.Am
go 1973 Novo.Horizonte
go 2007 Atl.tico
mg 2008 Cruzeiro
pe 1986 Sete
pr 1972 Coritiba
pr 1986 Cascavel
pr 1988 Apucarana|Pato
rn 1950 ABC
rn 1990 ABC
rs 2008 Inter|Santa.Maria
rs 2021 Internacional
L
