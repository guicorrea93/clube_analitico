# Plano: guy-1 (1ª revisão, 16/12/2026), em ordem de prioridade

## coleta-concacaf
1. coleta/comum-concacaf/rsssf_concacaf.py (código comum): nota de várias linhas. Juntar à nota as linhas de continuação, que vêm
   indentadas e sem "[", antes de oficial() e _continuados(). Casos: GUY1-003 (1995/96: dois jogos dados viraram "abd" e um terceiro
   virou "jogo repetido") e GUY1-004 (notas cortadas em 2000/01 e 2019; o "dns" com n/p deve virar W.O.). Depois do conserto, comparar
   os pacotes das outras ligas da CONCACAF antes e depois, porque vale para todas.
2. coleta/guy-1/conferir.py, eh_mata(): o "Finale" de 2015/16 virou mata-mata (GUY1-005). Ver se outra liga copiada tem fase cujo
   nome começa por "Final..." e não é final.
3. coleta/guy-1/clubes_guy.py: GUY1-001 (Pouderoyen = Seawall, decisão GUY1-D1), GUY1-002 (nome do Beacons de Bartica e o clube do
   NBIC de 1998, decisão GUY1-D2), GUY1-012 (cidade do Den Amstel).
4. coleta/guy-1/ler_rsssf.py e importar.py: GUY1-006 (1992 e 1998 com "Round 1" de mata-mata; grupos de 1994/95 e 1995/96).
5. coleta/guy-1/importar.py, TOPS: GUY1-007 (artilheiros de 2000/01 e 2019, que têm duas fontes; os outros só com uma 2ª fonte nos
   jornais).
6. coleta/guy-1/explicacoes.py e edicoes.py: GUY1-008 (nota dos rebaixados da Wikipédia em 2010 e 2016/17), GUY1-009 (Paradise "(?)"),
   GUY1-010 (clubes fora da tabela parcial), GUY1-011 (nome "GFF Super League 2009").
7. coleta/comum-concacaf/documentar.py: GUY1-013 (o mesmo do DOM1-015).

## banco-painel
1. GUY1-014: publicar o painel/dados/guy-1.js regerado, que já não tem o grupo "Final Table" (o site ainda tem); a decisão de manter
   a guy-1 na LIBERADAS fica com o Guilherme (GUY1-D3).
2. GUY1-015: bandeira da Guiana e os 18 escudos com nome do ogol.
