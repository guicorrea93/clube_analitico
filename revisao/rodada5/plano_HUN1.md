# Plano de correção — HUN1 (hun-1), 10/12/2026

Tudo é da **coleta-europa** (a hun-1 ainda não está no banco nem no site: nada "no ar"). Ordem: gravidade x tamanho x custo.
Provas e listas em `revisao/HUN1/*.txt` (comparar_mf, comparar_tm, comparar_huwiki, comparar_podio_artilheiros, datas_3fontes).

## Antes da próxima coleta (método que se repete em outras ligas)
1. **Rebaixado = ausente no ano seguinte** (HUN1-004): antes de marcar, procurar o motivo de cada saída (fusão, extinção,
   vaga vendida, exclusão) numa fonte com notas (aqui o magyarfutball; em geral a Wikipédia do país) e preencher
   `NAO_REBAIXADOS`. 12 casos certos na hun-1, inclusive 2º e 3º colocados "rebaixados".
2. **Mando do ogol** (HUN1-007): quando a matriz da Wikipédia tem o par invertido com o mesmo placar, vale a matriz (hoje o
   importador só anota "placar diferente"). 9 jogos na hun-1, um deles mexe na tabela de 2023/24.
3. **Punição só na RSSSF** (HUN1-011): quando a Wikipédia não tem e a RSSSF tem, conferir numa 3ª fonte antes de descartar.
4. **Fases**: grupo final só de clubes da 1ª divisão não é "grupo com a 2ª divisão" (HUN1-003); classificação final = tabela
   publicada da última fase, não soma das fases (HUN1-001, HUN1-002).

## coleta-europa — `coleta/hun-1/importar.py`
1. HUN1-003 (alta) `liga_ogol` e `liga_wiki_fases`: trazer o grupo de rebaixamento de 2001/02 (15 j), 2002/03 e 2003/04
   (30 j cada; matriz da Wikipédia + datas do ogol ou transfermarkt); 7º-12º pela tabela publicada (RSSSF hong02/03/04).
2. HUN1-001 (alta) `liga_wiki_fases` 1945/46: classificação pelas tabelas publicadas dos grupos finais (18 j) e da 1ª fase
   (21º-28º); sem ajuste negativo. Junto com HUN1-005 (Zuglói MADISZ num cadastro só) e a decisão HUN1-D5.
3. HUN1-002 (alta) `liga_wiki_fases` 2000/01: 1º-12º pela 2ª fase (22 j + bônus), 13º-16º pela 1ª.
4. HUN1-004 (alta) `NAO_REBAIXADOS`: os 12 casos certos (1904 BTC, 1905 Postás, 1938/39 Phöbus, 1939/40 MTK, 1948/49
   Szentlőrinci AC, 1949/50 Gamma FC, 1953 Szegedi Honvéd, 1973/74 Vörös Meteor, 1998/99 Gázszer, 2003/04 Siófok; 1920/21
   e 1976/77 somem com HUN1-005) e conferir os "a confirmar" (1902, 1925/26 BEAC, 1945, 1946/47) na Wikipédia húngara.
5. HUN1-007 (media) `liga_ogol`: inverter o mando de 9 jogos (2006/07 x2, 2009/10, 2010/11 x2, 2014/15 x3, 2023/24).
6. HUN1-016 (media) `mata_mata_wiki` 1970: o 2º jogo dos confrontos está do ponto de vista do time 1 (inverter 7 placares);
   datas da final; formato ida_volta; contar os confrontos de colocação de forma igual.
7. HUN1-006 (media) 1910/11 (33 FC <-> Újpest) e 1916/17 (BAK <-> MAC): trocar os nomes na matriz.
8. HUN1-009 e HUN1-010 (media): 8 placares da matriz pela 3ª fonte (Wikipédia húngara e transfermarkt); números
   publicados quando Wikipédia e magyarfutball concordam (1936/37 MTK 43 pts; 1970 Diósgyőr/Tatabánya).
9. HUN1-011 (media): punições 1983/84 (Honvéd -5 e 2 jogos 0-0 sem pontos), 1994/95 Sopron -3, 1998/99 BVSC -1,
   1999/00 Siófok -3; 1971/72 Ferencváros sem dedução (36).
10. HUN1-012 (media) 1988/89: não zerar o ponto dos pênaltis quando usa a tabela publicada (5 clubes).
11. HUN1-013 e HUN1-014 (media): fase nacional fora dos números da liga (decisão HUN1-D3); 1925/26 VAC em 12º.
12. HUN1-015 (media) 1999/00: jogos do Szeged LC como "n/p" (ou fora); Gázszer conforme a decisão HUN1-D1.
13. HUN1-008 (media): 10 datas do ogol (2013/14 x4, 2004/05, 2007/08, 2008/09, 2015/16 x3).
14. HUN1-017 (media) e HUN1-018 (baixa) `artilheiros`: 2007/08 Róbert Waltner (ZTE) 18; nomes quebrados (1963 "fall",
    1925/26 "Ii", 1923/24, a vírgula de 2007/08).
15. HUN1-020 (baixa): textos "punições" para bônus e ajuste de fase; 2001/02 Dunaújváros (pontos devolvidos).
16. HUN1-022, HUN1-021, HUN1-019 (baixa): rodadas de 2020/21; rebaixados de 1943/44 e 1955; divergências de um gol (só com 3ª fonte).

## coleta-europa — `coleta/comum-europa/`
- `clubes_hun.py`: HUN1-005 (VII. Kerületi SC 1920/21-1921/22; SZEOL = Szegedi EAC; Zuglói MADISZ = Zuglói SE).
- `documentar.py`: HUN1-020 (checagem "número de jogos diferente" diz "nenhuma" com 5 temporadas fora; seção 6 lista bônus
  e ajustes de fase como punição).

## Fontes novas a usar
- magyarfutball.hu (tabelas e notas de todas as temporadas; espaçar 5 s, recusou conexão depois de ~250 páginas);
- transfermarkt UNG1 (datas de 1980/81 a 1999/00, que o pacote não tem: ~5.000 jogos em 19 páginas);
- Wikipédia húngara (matrizes por temporada e lista de campeões/artilheiros).
