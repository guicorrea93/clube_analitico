# Coleta: Campeonato Vanuatuense (`van-1`)

Gerado por `python coleta/van-1/importar.py`. Pacote em `data/coleta/van-1/pacote/`.

## Resumo

- 16 edições (2010 a 2026), 14 com jogos; 259 jogos, 1230 gols, 57 com autor.
- Escopo: recomendação mandada ao Guilherme em 26/11/2026, depois de pesquisa a fundo, aceita com o "continue" de 02/12/2026 (docstrings de `coleta/van-1/edicoes.py` e `coleta/van-1/clubes_van.py`):
  - o campeonato nacional (2010 em diante), o título que a federação reconhece e que leva à Liga dos Campeões da OFC; a liga de Port Vila (desde 1975) fica para depois, como torneio regional;
  - fora a Bred Cup e a VFF Cup (2004-2009) e a VFF National League de seleções (2020-2021); 2017 e 2022 não houve; em 2023, duas edições (2022/23 e 2023/24);
  - 2016, 2018 e 2019: campeão o da lista da RSSSF e da Wikipédia; a decisão do título geral com o campeão de Port Vila entra como "Desempate do título", fora da tabela.
- Pontuação: 3 por vitória, 1 por empate.

## Fontes

- **RSSSF** (`data/coleta/van-1/rsssf/`, `baixar_rsssf.py`): lista de campeões e uma página por temporada.
- **Wikipédia em inglês** (`data/coleta/van-1/wikipedia/`, `baixar_wikipedia.py`): segunda fonte do campeão (bate em todos os anos).
- **ogol** (`data/coleta/van-1/ogol/`, cache em `data/cache/ogol-van-1/`, `baixar_ogol.py`): datas e a grafia dos times para os escudos (2013, 2014, 2018, 2020-2023).

## Correções e decisões

- `vanuatu2015`, linha 94: "Final Table (Jul 18):" -> "Final Table:": a data ao lado da tabela final do grupo fazia o leitor tomá-la por tabela do meio da fase.
- `vanuatu2017`, linha 116: "Final Table (Jul 18):" -> "Final Table:": data errada (copiada do grupo B de 2015) ao lado da tabela final do grupo C; o leitor a tomava por tabela do meio da fase.
- `vanuatu2017 / 184`: a decisão do título geral da edição de 2016 (VFF TVL Cup) foi jogada em 17/02/2017, como diz a página ("[Feb 17, 2017; ...]").

## Divergências que ficam

- **2013:** um jogo da 1ª rodada do grupo A está na página só como vitória, sem placar ("Santos FC bt Green Perrut FC [inferred]"); a tabela o conta ("missing goals rd 1") e ele fica de fora dos jogos.

## Edição a edição

| Edição | Formato | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Observação |
|---|---|---|---|---|---|---|---|---|
| 2010 | pontos corridos (5 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 19 | 19 | 67 | 32 | Amicale | Tafea | os 5 primeiros da liga de Port Vila, em turno e returno |
| 2011 | só a tabela final (sem jogos); 3 pontos por vitória | 0 | 0 | 0 | 0 | Amicale | Tafea | os 5 primeiros da liga de Port Vila, em turno e returno; a RSSSF só tem a tabela final |
| 2012 | só a tabela final (sem jogos); 3 pontos por vitória | 0 | 0 | 0 | 0 | Amicale | Tafea | os 5 primeiros da liga de Port Vila, em turno e returno; a RSSSF só tem a tabela final |
| 2013 | fase de grupos (12 clubes) + semifinais + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 32 | 33 | 171 | 1 | Tafea | Amicale | clubes de Port Vila e das províncias |
| 2014 | jogos incompletos: fase de grupos (4 clubes) + quartas de final + semifinais + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 15 | 15 | 57 | 4 | Tafea | Amicale | 18 clubes em 4 grupos, cada um numa ilha; a RSSSF não traz os resultados dos grupos A e B (só o calendário, sem placar) nem as tabelas deles |
| 2015 | jogos incompletos: fase de grupos (8 clubes) + quartas de final + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 27 | 27 | 84 | 15 | Amicale | Malampa Revivors | a RSSSF só tem parte dos resultados dos grupos A e B ("known results") e dá dois jogos das quartas só com o vencedor, sem placar |
| 2016 | fase de grupos (14 clubes) + grupo do título (6 clubes) + decisão do título geral; 3 pontos por vitória, 1 por empate e 0 por derrota | 41 | 41 | 209 | 0 | Nalkutan | Vaum United | sem os clubes de Port Vila; a decisão do título geral (VFF TVL Cup, 17/02/2017, em Lenakel) foi do Erakor Golden Star, campeão de Port Vila, 1-0 sobre o Nalkutan |
| 2018 | pontos corridos (5 clubes) + decisão do título geral; 3 pontos por vitória, 1 por empate e 0 por derrota | 11 | 11 | 49 | 0 | Malampa Revivors | Vaum United | sem os clubes de Port Vila; a decisão do título geral ("VFF NSL Grand Final", 09/06) foi do Erakor Golden Star, vencedor do Top-4 de Port Vila, nos pênaltis sobre o Malampa Revivors |
| 2019 | jogos incompletos: semifinais + final + decisão do título geral; 3 pontos por vitória, 1 por empate e 0 por derrota | 4 | 4 | 14 | 0 | Malampa Revivors | Fenua Temanu Bakou | sem os clubes de Port Vila; o Malampa Revivors ganhou também a decisão do título geral ("VFF NSL Grand Final", 3-1 sobre o Galaxy, vencedor do Top-4 de Port Vila); a RSSSF só tem a fase final |
| 2020 | fase de grupos (8 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 17 | 17 | 88 | 0 | ABM Galaxy | Malampa Revivors |  |
| 2021 | fase de grupos (8 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 16 | 16 | 68 | 0 | ABM Galaxy | RueRue |  |
| 2022/23 | fase de grupos (8 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 16 | 16 | 85 | 0 | Ifira Black Bird | Siaraga | a da temporada 2022/23, jogada em fevereiro de 2023 (a RSSSF a chama de 2023) |
| 2023/24 | fase de grupos (8 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 16 | 16 | 85 | 2 | Ifira Black Bird | Classic | a da temporada 2023/24, jogada em novembro de 2023 (a RSSSF também a chama de 2023) |
| 2024 | fase de grupos (8 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 16 | 16 | 99 | 0 | Ifira Black Bird | Classic Kapalpal |  |
| 2025 | fase de grupos (7 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 13 | 13 | 63 | 3 | ABM Galaxy | M3 United |  |
| 2026 | fase de grupos (8 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 16 | 16 | 91 | 0 | ABM Galaxy | Classic |  |

## O que não deu para coletar

- 2011 e 2012: só a tabela final; 2019: só a fase final; 2014 e 2015: parte dos grupos e das quartas sem placar.
- Autores dos gols (poucos), artilheiros, cartões, estádio e público.
