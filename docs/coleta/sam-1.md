# Coleta: Campeonato Samoano (`sam-1`)

Gerado por `python coleta/sam-1/importar.py`. Pacote em `data/coleta/sam-1/pacote/`.

## Resumo

- 36 edições (1979 a 2026), 23 com jogos; 1451 jogos, 7306 gols, 23 com autor.
- Escopo aprovado pelo Guilherme em 02/12/2026, depois de pesquisa a fundo (docstrings de `coleta/sam-1/edicoes.py` e `coleta/sam-1/clubes_sam.py`):
  - a Samoa National League (Upolu), de 1979 a 2026; 1986-1996 sem campeão conhecido; fora a liga de Savai'i, as copas, a 2ª divisão, a liga feminina e os torneios entre ilhas;
  - campeões pela lista da RSSSF (bate com a Wikipédia): 1997-1999 pelo playoff entre campeões, 2000 Titavi, 2001 Sogi, 2003 Lepea (ANZ Cup), 2006 e 2007 pela final, 2019 Lupe (temporada interrompida), 2024 Vaipuna (tabela somada); 1981 dividido (Vaivase-tai e SCOPA);
  - o Tuanaimoto Breeze (2005) é o Lepea com outro nome.
- Pontuação: 2 por vitória em 1984, 1985, 1999, 2000 e 2002; 3 nos demais.

## Fontes

- **RSSSF** (`data/coleta/sam-1/rsssf/`, `baixar_rsssf.py`): lista de campeões e páginas por temporada.
- **Wikipédia em inglês** (`data/coleta/sam-1/wikipedia/`, `baixar_wikipedia.py`): segunda fonte do campeão.
- **ogol** (`data/coleta/sam-1/ogol/`, cache em `data/cache/ogol-sam-1/`, `baixar_ogol.py`): datas e a grafia dos times para os escudos (2010/11 e 2018-2023).

## Correções e decisões

- `samoa04 / 176`: abandonado com 4-0 para o Kiwi; o resultado ficou (a tabela o conta).
- `samoa00 / 38`: abandonado aos 45' com 1-1.
- `samoa2017 / 131`: abandonado com 1-5, faltando 20 minutos.
- `samoa2017 / 132`: abandonado com 0-0 no intervalo.

## Divergências que ficam

- **2009/10:** 8 jogos do 2º turno estão na página só com o resultado, sem placar ("bt", "lt", "drw"); a tabela os conta e eles ficam de fora dos jogos.

## Edição a edição

| Temporada | Formato | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Observação |
|---|---|---|---|---|---|---|---|---|
| 1979 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Vaivase-Tai |  | só o campeão na RSSSF |
| 1980 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Vaivase-Tai |  | só o campeão na RSSSF |
| 1981 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Vaivase-Tai e SCOPA |  | título dividido entre Vaivase-tai e SCOPA (Samoa College Old Pupils Association) |
| 1982 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Alafua |  | só o campeão na RSSSF |
| 1983 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Vaivase-Tai |  | só o campeão na RSSSF |
| 1984 | só a tabela final (sem jogos); 2 pontos por vitória | 0 | 0 | 0 | 0 | Kiwi | Lotopa | 12 clubes, turno único; só a tabela final na RSSSF |
| 1985 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Kiwi |  | 12 clubes, turno único; só a tabela final na RSSSF, sem os gols |
| 1997 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Kiwi |  | campeão do playoff entre campeões ("Champ of Champions") |
| 1998 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Vaivase-Tai |  | campeão do playoff entre campeões ("Championship of Champions") |
| 1999 | jogos incompletos: grupo do título; 2 pontos por vitória, 1 por empate e 0 por derrota | 12 | 12 | 40 | 0 | Moata'a |  | grupos Norte e Sul (sem dados) e o torneio final dos 8 primeiros ("Championship of Champions"); a RSSSF só tem parte dos jogos |
| 2000 | jogos incompletos: pontos corridos (1 clubes); 2 pontos por vitória, 1 por empate e 0 por derrota | 43 | 43 | 119 | 0 | Titavi |  | o Titavi era um combinado de elite quase igual à seleção, e jogou também a seleção sub-20; depois a liga, a "Cup Championship" (sem os dois) foi do Sogi; a RSSSF só tem parte dos jogos |
| 2001 | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 6 | 6 | 31 | 0 | Sogi |  | campeão o líder da liga (Sogi); o Lepea ganhou o playoff entre campeões; a RSSSF só tem parte dos jogos |
| 2002 | jogos incompletos: pontos corridos (2 clubes); 2 pontos por vitória, 1 por empate e 0 por derrota | 19 | 19 | 98 | 0 | Lepea | Sogi | ANZ Premier League; a RSSSF só tem parte dos jogos |
| 2003 | jogos incompletos: pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 33 | 33 | 123 | 0 | Lepea | Sinamoga | a ANZ Cup, que a RSSSF e a Wikipédia contam como o título; a Premier League (GM Bakery Trophy) foi do Sogi; a RSSSF só tem parte dos jogos (faltam as rodadas 4 e 5) |
| 2004 | pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 45 | 45 | 134 | 23 | Lepea | Lupe ole Soaga | turno único (9 rodadas) |
| 2005 | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 30 | 30 | 80 | 0 | Lepea |  | campeão o Tuanaimoto Breeze, o Lepea com outro nome (Wikipédia e nota da RSSSF de 2004); a RSSSF só tem parte dos jogos |
| 2006 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Vaivase-Tai |  | da liga só se conhece a final do playoff entre campeões, vencida pelo Vaivase-tai (sem placar) |
| 2007 | jogos incompletos: pontos corridos + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 14 | 14 | 58 | 0 | Cruz Azul (Samoa) | Lepea | campeão o vencedor da final do playoff entre campeões ("Champ of Champs"); a RSSSF só tem parte dos jogos |
| 2008 | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 5 | 5 | 11 | 0 | Sinamoga |  | a RSSSF só tem parte dos jogos |
| 2009/10 | pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 103 | 111 | 522 | 0 | Moaula United | Cruz Azul (Samoa) | Central United e USP excluídos na metade (os resultados continuaram valendo) |
| 2010/11 | pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 90 | 90 | 490 | 0 | Kiwi | Moaula United |  |
| 2011/12 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Kiwi |  | só o campeão na RSSSF |
| 2012/13 | só a tabela final (sem jogos); 3 pontos por vitória | 0 | 0 | 0 | 0 | Lupe ole Soaga | Moaula United | só a tabela final na RSSSF (falta um clube) |
| 2013/14 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Kiwi |  | só o campeão na RSSSF |
| 2014/15 | jogos incompletos: pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 46 | 46 | 194 | 0 | Lupe ole Soaga | Vaimoso | o Leauvaa desistiu depois de 4 jogos (o resto foi dado 0-3); a RSSSF só tem parte dos jogos com placar (as rodadas 8 a 11 só com o resultado) |
| 2016 | jogos incompletos: pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 52 | 52 | 347 | 0 | Lupe ole Soaga | Vaimoso | a RSSSF só tem parte dos jogos com placar (15 sem placar) |
| 2017 | jogos incompletos: pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 57 | 57 | 299 | 0 | Lupe ole Soaga | Lepea | a RSSSF só tem parte dos jogos (faltam as rodadas 4 e 8) |
| 2018 | pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 121 | 121 | 708 | 0 | Kiwi | Lupe ole Soaga | Vaimoso excluído depois de 3 ausências (o resto foi dado 0-3); Kiwi campeão pelo saldo sobre o Lupe ole Soaga |
| 2019 | pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 95 | 95 | 458 | 0 | Lupe ole Soaga | Kiwi | interrompida depois de 16 rodadas pelo estado de emergência do sarampo; o líder foi declarado campeão |
| 2020 | fase regular (12 clubes) + quartas de final + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 74 | 74 | 390 | 0 | Lupe ole Soaga | Vaipuna | turno único e mata-mata dos 8 primeiros; o Lupe ole Soaga ganhou as duas fases |
| 2021 | pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 132 | 132 | 665 | 0 | Lupe ole Soaga | Vaipuna | Moata'a excluído depois da 19ª rodada (o resto foi dado 0-3) |
| 2022 | pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 66 | 66 | 320 | 0 | Vaivase-Tai | Vaipuna |  |
| 2023 | pontos corridos (12 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 131 | 131 | 678 | 0 | Vaipuna | Lupe ole Soaga | Togafuafua e Alamagoto saíram (o resto foi dado 0-3) |
| 2024 | fase regular (12 clubes) + fase de grupos (8 clubes) + semifinais + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 93 | 93 | 512 | 0 | Vaipuna | Lupe ole Soaga | fase regular, dois grupos dos 8 primeiros e mata-mata; o Vaipuna é o campeão pela tabela somada de todas as fases (RSSSF); o Lupe ole Soaga ganhou a final, nos pênaltis; Faleasi'u, Kiwi e Sogi excluídos por W.O. |
| 2025 | fase regular (12 clubes) + grupo do título (8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 94 | 94 | 535 | 0 | Vaipuna | Lupe ole Soaga | fase regular e o turno único dos 8 primeiros; Moata'a excluído |
| 2026 | pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 90 | 90 | 494 | 0 | Vaipuna | Lupe ole Soaga | 10 clubes, turno e returno |

## O que não deu para coletar

- 1979-1983, 1997, 1998, 2006, 2011/12 e 2013/14: só o campeão; 1984, 1985 e 2012/13: só a tabela; 1999-2003, 2005, 2007, 2008 e 2014/15-2017: parte dos jogos.
- Autores dos gols (poucos), artilheiros, cartões, estádio e público.
