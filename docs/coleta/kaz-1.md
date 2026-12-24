# Campeonato Cazaque — coleta de dados

Gerado por `python coleta/kaz-1/importar.py`. Pacote em `data/coleta/kaz-1/pacote/`.

**Edições:** 35, de 1992 a 2026: a liga do Cazaquistão independente, os 35 títulos da RSSSF ("as independent championship", kazchamp.html), um por ano civil, com todas as fases de cada edição e os jogos de ouro pelo título de 1997, 2000 e 2008 (fase "Desempate"). 2020 foi interrompida pela covid e retomada, com o Kairat campeão reconhecido. Ficam de fora a liga da RSS Cazaque (1936 a 1991), as barragens com a 1ª Liga e 2027 (escopo A, Guilherme, 23/12/2026).

**Total:** 7958 jogos (4955 com data, 5342 com rodada), 20140 gols, 41 clubes. Sem a ESPN e sem o football-data (não têm a liga cazaque): sem autores dos gols nem cartões, menos nos 3 jogos de ouro (as fichas da Wikipédia).

**Fontes:**
- ogol (zerozero, "liga-cazaque"): base dos jogos desde 2007, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de 1992 a 2006 vêm vazias); calendários em `data/cache/ogol-kaz-1/`. 2020: os jogos "ANU" (a tabela cancelada pela covid e os 2 do Ertis) ficam fora; 2024: os 26 "ANU" do FK Aksu, que não jogou, também (`ANU_FORA`);
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2006, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); as fichas dos jogos de ouro; em 2010 e 2011, a tabela da 2ª fase vem inteira, com a linha que separa os grupos ("split6"), e o importador a divide nos dois grupos;
- RSSSF: a página de cada temporada (tablesk/kaz92.html a kaz09.html, kaz2010.html a kaz2026.html, umas em UTF-16): as tabelas; de 1992 a 1994, as matrizes ("Crosstable"), como 3ª fonte dos placares da matriz da Wikipédia (`casar_cruzada`); de 1997 a 2006, os jogos rodada a rodada (a rodada e a data dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas: `casar_rsssf`); desde 2007, o voto na conferência do ogol e os resultados dados fora de campo ("awd", "Technical result"); a lista de campeões (kazchamp.html). Não há lista de artilheiros da liga.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1); a troca de placar ou de mando em que a matriz e a RSSSF concordam contra o ogol fica quando não piora a conferência (2 fontes contra 1: 2009). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda). Clube com os resultados anulados (o Batyr em 2000, o Ertis em 2020): os jogos ficam fora e ele no fim da classificação, sem números. Pontos: 2 por vitória de 1992 a 1994, 3 desde 1995.

**Formatos:** pontos corridos na maior parte das edições. 1992: grupos A (11) e B (13) e depois o grupo do título (1º a 14º) e o de rebaixamento (15º a 24º), cada clube contra os do outro grupo, levando os jogos da 1ª fase contra os do mesmo grupo. 1993: grupos A (13) e B (12) e depois o grupo do título (12) e o de rebaixamento (13), que recomeçam do zero (a classificação final usa as tabelas publicadas dos grupos finais: `ULTIMA_FASE`). 2002, 2010, 2011 e 2013 a 2016: 1ª fase de 12 (22 rodadas) e os grupos do título e de rebaixamento (6 cada, mais 10 rodadas); em 2002 e 2010 os pontos inteiros, em 2011 e 2013 a 2016 a metade (arredondada para cima). 2017 a 2019: três turnos (33 rodadas). Jogos de ouro: 1997 (Irtysh 1-0 Taraz), 2000 (Zhenis 2-0 Access GoldenGrain) e 2008 (Aktobe 1-1 Tobol, 4-2 nos pênaltis).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 30 tabelas, confronto direto em 14, número de vitórias em 11).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1992 | 24 | 408 | 1199 | 0 | 2 / 6 | Kairat | — |
| 1993 | 25 | 565 | 1677 | 0 | 7 / 1 | Irtysh Pavlodar | — |
| 1994 | 16 | 240 | 655 | 0 | 0 / 2 | Yelimay | — |
| 1995 | 16 | 240 | 634 | 0 | 2 / 0 | Yelimay | — |
| 1996 | 18 | 306 | 742 | 0 | 0 / 2 | Taraz | — |
| 1997 | 14 | 183 | 463 | 1 | 2 / 0 | Irtysh Pavlodar | — |
| 1998 | 14 | 182 | 486 | 0 | 1 / 1 | Yelimay | — |
| 1999 | 16 | 240 | 635 | 0 | 0 / 2 | Irtysh Pavlodar | — |
| 2000 | 16 | 211 | 555 | 394 | 1 / 0 | Zhenis | CSKA Almaty -3 pontos |
| 2001 | 17 | 272 | 679 | 358 | 2 / 0 | Zhenis | — |
| 2002 | 12 | 192 | 464 | 440 | 2 / 4 | Irtysh Pavlodar | — |
| 2003 | 17 | 272 | 674 | 653 | 2 / 0 | Irtysh Pavlodar | Okzhetpes -6 pontos |
| 2004 | 19 | 342 | 797 | 365 | 2 / 0 | Kairat | Zhenis -3 pontos |
| 2005 | 16 | 240 | 567 | 567 | 2 / 0 | Aktobe | — |
| 2006 | 16 | 240 | 528 | 149 | 0 / 2 | Zhenis | — |
| 2007 | 16 | 240 | 529 | 55 | 0 / 2 | Aktobe | Zhenis -3 pontos |
| 2008 | 16 | 241 | 561 | 2 | 2 / 0 | Aktobe | Shakhter Karagandy -9 pontos; Kairat -3 pontos; Zhenis -3 pontos |
| 2009 | 14 | 182 | 502 | 0 | 2 / 0 | Aktobe | Vostok -3 pontos; Kazakhmys -3 pontos; Kyzylzhar -7 pontos |
| 2010 | 12 | 192 | 440 | 0 | 6 / 0 | Tobol | — |
| 2011 | 12 | 192 | 484 | 0 | 3 / 3 | Shakhter Karagandy | — |
| 2012 | 14 | 182 | 432 | 0 | 1 / 1 | Shakhter Karagandy | — |
| 2013 | 12 | 192 | 444 | 0 | 4 / 2 | Aktobe | Zhetysu -3 pontos; Akzhayik -6 pontos |
| 2014 | 12 | 192 | 467 | 0 | 5 / 1 | Astana | — |
| 2015 | 12 | 192 | 418 | 0 | 6 / 0 | Astana | — |
| 2016 | 12 | 192 | 491 | 0 | 6 / 0 | Astana | — |
| 2017 | 12 | 198 | 488 | 0 | 2 / 0 | Astana | Atyrau -3 pontos; Taraz -6 pontos |
| 2018 | 12 | 198 | 471 | 0 | 2 / 0 | Astana | Aktobe -6 pontos |
| 2019 | 12 | 198 | 513 | 0 | 2 / 0 | Astana | Aktobe -12 pontos |
| 2020 | 12 | 110 | 274 | 0 | 2 / 0 | Kairat | — |
| 2021 | 14 | 182 | 468 | 0 | 2 / 0 | Tobol | Zhetysu -3 pontos |
| 2022 | 14 | 182 | 478 | 475 | 2 / 0 | Astana | — |
| 2023 | 14 | 182 | 445 | 427 | 2 / 0 | Ordabasy | — |
| 2024 | 13 | 156 | 369 | 364 | 2 / 0 | Kairat | — |
| 2025 | 14 | 182 | 496 | 490 | 2 / 0 | Kairat | — |
| 2026 | 16 | 240 | 615 | 607 | 2 / 0 | Ordabasy | — |

## Conferência e ocorrências, temporada a temporada

### 1992

- grupo B: a tabela da Wikipédia dá ao CSKA Almaty 23 jogos (são 24, como na RSSSF; daí os 155 jogos esperados pela tabela dela); Ekibastuzets x Shakhter: as duas tabelas dão ao Ekibastuzets 35 gols e ao Shakhter 17 sofridos, um a mais que as matrizes (a da Wikipédia e a da RSSSF, de acordo nos dois jogos do par)
- grupos finais: as matrizes da Wikipédia e da RSSSF só têm os jogos contra o outro grupo, e incompletas (45 dos 48 do grupo de rebaixamento); a classificação usa as tabelas publicadas (ULTIMA_FASE)
- 408 jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data (ex.: Aktobe x Caspiy 2-0)
- Kyzylzhar x Ekibastuzets: fica 0-3 pela matriz da RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- Kyzylzhar x Kaisar: fica 0-3 (W.O.) pela matriz da RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- Azhar x Kaisar: fica 0-2 pela matriz da RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-0
- Azhar x Vostok: fica 0-3 (W.O.) pela matriz da RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-1
- Azhar x Ordabasy: a matriz da Wikipédia não tem o jogo; entra 0-3 pela matriz da RSSSF
- matriz da RSSSF como 3ª fonte: 266 jogos, 261 iguais aos da Wikipédia, 4 placares trocados, 1 jogos que só ela tem
- tabela (grupo B) da Wikipédia x jogos — Ekibastuzets tabela [24, 16, 2, 6, 35, 17, 34] jogos [24, 16, 2, 6, 34, 17, 34]
- tabela (grupo B) da Wikipédia x jogos — Shakhter Karagandy tabela [24, 13, 8, 3, 46, 17, 34] jogos [24, 13, 8, 3, 46, 16, 34]
- tabela (grupo B) da Wikipédia x jogos — CSKA Almaty tabela [23, 3, 0, 20, 27, 91, 6] jogos [24, 3, 0, 21, 27, 91, 6]
- tabela (grupo B) da RSSSF x jogos — Ekibastuzets tabela [24, 16, 2, 6, 35, 17, 34] jogos [24, 16, 2, 6, 34, 17, 34]
- tabela (grupo B) da RSSSF x jogos — Shakhter Karagandy tabela [24, 13, 8, 3, 46, 17, 34] jogos [24, 13, 8, 3, 46, 16, 34]
- tabela (grupo B) da RSSSF x jogos — CSKA Almaty tabela [24, 3, 0, 20, 27, 91, 6] jogos [24, 3, 0, 21, 27, 91, 6]
- 156 jogos (grupo B) para 13 clubes (esperados 155)
- tabela da Wikipédia x jogos — Ekibastuzets tabela [26, 14, 6, 6, 39, 24, 34] jogos [26, 14, 6, 6, 38, 23, 34]
- tabela da Wikipédia x jogos — Shakhter Karagandy tabela [26, 8, 12, 6, 24, 22, 28] jogos [26, 7, 12, 7, 25, 23, 26]
- tabela da Wikipédia x jogos — Aktobe tabela [26, 4, 12, 10, 12, 31, 20] jogos [26, 4, 12, 10, 11, 31, 20]
- tabela da Wikipédia x jogos — Tobol tabela [26, 7, 3, 16, 29, 45, 17] jogos [26, 8, 3, 15, 31, 46, 19]
- tabela da RSSSF x jogos — Ekibastuzets tabela [26, 14, 6, 6, 39, 24, 34] jogos [26, 14, 6, 6, 38, 23, 34]
- tabela da RSSSF x jogos — Shakhter Karagandy tabela [26, 8, 12, 6, 24, 22, 28] jogos [26, 7, 12, 7, 25, 23, 26]
- tabela da RSSSF x jogos — Aktobe tabela [26, 4, 12, 10, 12, 31, 20] jogos [26, 4, 12, 10, 11, 31, 20]
- tabela da RSSSF x jogos — Tobol tabela [26, 7, 3, 16, 29, 45, 17] jogos [26, 8, 3, 15, 31, 46, 19]
- tabela da Wikipédia x jogos — Caspiy tabela [18, 13, 1, 4, 48, 19, 27] jogos [17, 12, 1, 4, 48, 19, 25]
- tabela da Wikipédia x jogos — Akzhayik tabela [18, 13, 0, 5, 42, 17, 26] jogos [17, 12, 0, 5, 42, 17, 24]
- tabela da Wikipédia x jogos — Kyzylzhar tabela [18, 9, 2, 7, 43, 26, 20] jogos [17, 9, 2, 6, 43, 26, 20]
- tabela da Wikipédia x jogos — Zhetysu tabela [18, 8, 3, 7, 32, 20, 19] jogos [16, 8, 3, 5, 32, 20, 19]
- tabela da Wikipédia x jogos — Arman tabela [18, 6, 0, 12, 35, 41, 12] jogos [17, 5, 0, 12, 35, 41, 10]
- tabela da RSSSF x jogos — Caspiy tabela [18, 13, 1, 4, 48, 19, 27] jogos [17, 12, 1, 4, 48, 19, 25]
- tabela da RSSSF x jogos — Akzhayik tabela [18, 13, 0, 5, 42, 17, 26] jogos [17, 12, 0, 5, 42, 17, 24]
- tabela da RSSSF x jogos — Kyzylzhar tabela [18, 9, 2, 7, 43, 26, 7] jogos [17, 9, 2, 6, 43, 26, 20]
- tabela da RSSSF x jogos — Zhetysu tabela [18, 8, 3, 7, 32, 20, 19] jogos [16, 8, 3, 5, 32, 20, 19]
- tabela da RSSSF x jogos — Arman tabela [18, 6, 0, 12, 35, 41, 12] jogos [17, 5, 0, 12, 35, 41, 10]
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos
- Okzhetpes não está na temporada seguinte, mas não caiu: 20º, fora da zona de rebaixamento; não está em 1993: a RSSSF (kaz93.html: "Kokshetau Kokchetav to Azhar Kokchetav (?)") diz que ele virou o Azhar, que a Wikipédia liga a outro artigo (FC Azhar, o Zenit de 1992)

### 1993

- grupo de rebaixamento: a tabela da Wikipédia dá ao Zhetysu 23 jogos (são 24, como na RSSSF; daí os 155 jogos esperados pela tabela dela)
- 565 jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data (ex.: Aktobe x Dostyk (Almaty) 3-2)
- Shakhter-Bulat x Shakhter Karagandy: fica 0-0 pela matriz da RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-3
- Akzhayik x Kairat: a matriz da Wikipédia não tem o jogo; entra 3-0 pela matriz da RSSSF
- Kaisar x Zhetysu: a matriz da Wikipédia não tem o jogo; entra 0-3 pela matriz da RSSSF
- Zhetysu x Akzhayik: a matriz da Wikipédia não tem o jogo; entra 0-3 pela matriz da RSSSF
- Zhetysu x BGS: a matriz da Wikipédia não tem o jogo; entra 0-3 pela matriz da RSSSF
- Dinamo Alma-Ata x Namys Almaty: a matriz da Wikipédia não tem o jogo; entra 0-3 pela matriz da RSSSF
- Ordabasy x Irtysh Pavlodar: a matriz da Wikipédia não tem o jogo; entra 3-0 pela matriz da RSSSF
- Yelimay x BGS: a matriz da Wikipédia não tem o jogo; entra 3-0 pela matriz da RSSSF
- Caspiy x Ulytau: a matriz da Wikipédia não tem o jogo; entra 3-0 pela matriz da RSSSF
- Ulytau x Akzhayik: a matriz da Wikipédia não tem o jogo; entra 3-0 pela matriz da RSSSF
- Namys Almaty x Shakhter-Bulat: a matriz da Wikipédia não tem o jogo; entra 0-3 pela matriz da RSSSF
- BGS x Ulytau: a matriz da Wikipédia não tem o jogo; entra 0-3 pela matriz da RSSSF
- matriz da RSSSF como 3ª fonte: 576 jogos, 564 iguais aos da Wikipédia, 1 placares trocados, 11 jogos que só ela tem
- nenhum critério calculado reproduz a ordem oficial (grupo B); o mais próximo (confronto) difere em 2 posições (ex.: ['Vostok', 'Zhenis'])
- tabela da Wikipédia x jogos — Zhetysu tabela [23, 2, 3, 18, 16, 55, 7] jogos [24, 2, 3, 19, 16, 55, 7] (a tabela da RSSSF fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Namys Almaty', 'BGS'])
- 156 jogos para 13 clubes (esperados 155)
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos
- Dostyk (Almaty) não está na temporada seguinte, mas não caiu: desistiu antes de 1994 (RSSSF, kaz94.html: "Dostyk Alma-Ata withdrew.")

### 1994

- Aktobe x Irtysh Pavlodar: fica 3-0 (W.O.) pela matriz da RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá sem placar
- Aktobe x Kairat: fica 3-0 (W.O.) pela matriz da RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá sem placar
- Zhenis x Aktobe: fica 0-1 pela matriz da RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-2
- Turkestan x Tobol: fica 3-0 (W.O.) pela matriz da RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá sem placar
- matriz da RSSSF como 3ª fonte: 240 jogos, 236 iguais aos da Wikipédia, 4 placares trocados, 0 jogos que só ela tem
- 0 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas
- tabela da Wikipédia x jogos — Zhiger (Shymkent) tabela [30, 16, 8, 6, 63, 30, 40] jogos [30, 16, 8, 6, 61, 28, 40]
- tabela da Wikipédia x jogos — Shakhter-Bulat tabela [30, 13, 7, 10, 31, 34, 33] jogos [30, 13, 7, 10, 32, 34, 33]
- tabela da Wikipédia x jogos — Ekibastuzets tabela [30, 10, 8, 12, 36, 34, 28] jogos [30, 10, 8, 12, 36, 35, 28]
- tabela da Wikipédia x jogos — Zhenis tabela [30, 6, 7, 17, 24, 48, 19] jogos [30, 6, 7, 17, 26, 51, 19]
- tabela da Wikipédia x jogos — Turkestan tabela [30, 8, 1, 21, 22, 76, 17] jogos [30, 8, 1, 21, 25, 78, 17]
- tabela da RSSSF x jogos — Zhiger (Shymkent) tabela [30, 16, 8, 6, 63, 30, 40] jogos [30, 16, 8, 6, 61, 28, 40]
- tabela da RSSSF x jogos — Shakhter-Bulat tabela [30, 13, 7, 10, 31, 34, 33] jogos [30, 13, 7, 10, 32, 34, 33]
- tabela da RSSSF x jogos — Ekibastuzets tabela [30, 10, 8, 12, 36, 34, 28] jogos [30, 10, 8, 12, 36, 35, 28]
- tabela da RSSSF x jogos — Zhenis tabela [30, 6, 7, 17, 24, 48, 19] jogos [30, 6, 7, 17, 26, 51, 19]
- tabela da RSSSF x jogos — Turkestan tabela [30, 8, 1, 21, 22, 76, 17] jogos [30, 8, 1, 21, 25, 78, 17]
- tabela da RSSSF x jogos — Akzhayik tabela [30, 4, 9, 16, 20, 56, 17] jogos [30, 4, 9, 17, 20, 56, 17] (a tabela da Wikipédia fecha com os jogos)
- os jogos da matriz não fecham com as tabelas publicadas em 5 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Turkestan', 'Akzhayik'])

### 1995

- 5 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 5 com o vencedor pelas tabelas
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Zhetysu', 'Irtysh Pavlodar'])
- Gornyak não está na temporada seguinte, mas não caiu: desistiu depois da temporada (RSSSF, kaz95.html: "Apparently Gornyak Khromtau withdrew after this season")

### 1996

- tabela da Wikipédia x jogos — Taraz tabela [34, 23, 7, 4, 56, 14, 76] jogos [34, 22, 7, 5, 54, 15, 73]
- tabela da Wikipédia x jogos — Kaisar tabela [34, 15, 11, 8, 39, 25, 56] jogos [34, 15, 12, 7, 38, 22, 57]
- tabela da Wikipédia x jogos — Zhetysu tabela [34, 14, 6, 14, 35, 40, 48] jogos [34, 14, 6, 14, 34, 39, 48]
- tabela da Wikipédia x jogos — Aktobe tabela [34, 13, 6, 15, 42, 48, 45] jogos [34, 14, 5, 15, 43, 46, 47]
- tabela da Wikipédia x jogos — Zhenis tabela [34, 12, 3, 19, 44, 61, 39] jogos [34, 12, 3, 19, 43, 62, 39]
- tabela da Wikipédia x jogos — Zhiger (Shymkent) tabela [34, 9, 9, 16, 39, 50, 36] jogos [34, 9, 10, 15, 37, 47, 37]
- tabela da Wikipédia x jogos — Okzhetpes tabela [34, 2, 4, 28, 12, 77, 10] jogos [34, 2, 3, 29, 11, 77, 9]
- tabela da RSSSF x jogos — Taraz tabela [34, 23, 7, 4, 56, 14, 76] jogos [34, 22, 7, 5, 54, 15, 73]
- tabela da RSSSF x jogos — Kaisar tabela [34, 15, 11, 8, 39, 25, 56] jogos [34, 15, 12, 7, 38, 22, 57]
- tabela da RSSSF x jogos — Zhetysu tabela [34, 14, 6, 14, 35, 40, 48] jogos [34, 14, 6, 14, 34, 39, 48]
- tabela da RSSSF x jogos — Aktobe tabela [34, 13, 6, 15, 42, 48, 45] jogos [34, 14, 5, 15, 43, 46, 47]
- tabela da RSSSF x jogos — Zhenis tabela [34, 12, 3, 19, 44, 61, 39] jogos [34, 12, 3, 19, 43, 62, 39]
- tabela da RSSSF x jogos — Zhiger (Shymkent) tabela [34, 9, 9, 16, 39, 50, 36] jogos [34, 9, 10, 15, 37, 47, 37]
- tabela da RSSSF x jogos — Okzhetpes tabela [34, 2, 4, 28, 12, 77, 10] jogos [34, 2, 3, 29, 11, 77, 9]
- os jogos da matriz não fecham com as tabelas publicadas em 7 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Taraz', 'Yelimay'])

### 1997

- jogo de ouro pelo título: Irtysh Pavlodar 1-0 Taraz (1997-10-13; Wikipédia (ficha) + RSSSF), na fase "Desempate"
- Zhiger (Shymkent) x Shakhter Karagandy (rodada 7): fica 1-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- Zhenis x Irtysh Pavlodar (rodada 9): fica 0-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- RSSSF rodada a rodada: 156 de 182 jogos da matriz com a rodada (0 com a data)
- Kairat não está na temporada seguinte, mas não caiu: o CSKA Kairat ficou com o lugar dele em 1998 (Wikipédia, 1998: "Prior to the start of the season, Kairat were replaced by CSKA Kairat"; RSSSF, kaz98.html: "Kayrat CSKA Almaty" na tabela)
- Aktobe não está na temporada seguinte, mas não caiu: desistiu depois da 22ª rodada (RSSSF, kaz97.html: "Ulytau Jezkazgan and Aktobemunay Aktyubinsk withdrew after Round 14 and Round 22 respectively, and therefore are both relegated")
- Ulytau não está na temporada seguinte, mas não caiu: desistiu depois da 14ª rodada (RSSSF, kaz97.html: "Ulytau Jezkazgan and Aktobemunay Aktyubinsk withdrew after Round 14 and Round 22 respectively, and therefore are both relegated")
- rebaixados (—) diferentes da marca da Wikipédia (Aktobe, Ulytau)

### 1998

- RSSSF rodada a rodada: 182 de 182 jogos da matriz com a rodada (0 com a data)
- tabela da Wikipédia x jogos — Shakhter-Bulat tabela [26, 3, 3, 20, 10, 60, 12] jogos [26, 3, 3, 20, 10, 66, 12] (a tabela da RSSSF fecha com os jogos)
- Nasha Kampaniya não está na temporada seguinte, mas não caiu: dissolvido no fim da temporada (RSSSF, kaz98.html: "Nasha Kompaniya Akmola disbanded at end of season")
- rebaixados (Akzhayik, Shakhter-Bulat) diferentes da marca da Wikipédia (Akzhayik, Nasha Kampaniya, Shakhter-Bulat)

### 1999

- Vostok x Zhenis (rodada 5): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-0
- Zhetysu x Tobol (rodada 5): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-0
- Okzhetpes x Yelimay (rodada 31): fica 0-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-2
- RSSSF rodada a rodada: 96 de 240 jogos da matriz com a rodada (0 com a data)
- tabela da Wikipédia x jogos — Kairat tabela [30, 21, 1, 8, 62, 19, 64] jogos [30, 21, 1, 8, 61, 19, 64]
- tabela da Wikipédia x jogos — Ordabasy tabela [30, 17, 5, 8, 48, 31, 56] jogos [30, 17, 5, 8, 48, 30, 56]
- tabela da Wikipédia x jogos — Zhiger (Shymkent) tabela [30, 8, 4, 18, 33, 60, 28] jogos [30, 8, 4, 18, 34, 64, 28]
- tabela da Wikipédia x jogos — Taraz tabela [30, 6, 5, 19, 25, 64, 23] jogos [30, 6, 5, 19, 29, 65, 23]
- tabela da RSSSF x jogos — Kairat tabela [30, 21, 1, 8, 62, 19, 64] jogos [30, 21, 1, 8, 61, 19, 64]
- tabela da RSSSF x jogos — Ordabasy tabela [30, 17, 5, 8, 48, 31, 56] jogos [30, 17, 5, 8, 48, 30, 56]
- tabela da RSSSF x jogos — Zhiger (Shymkent) tabela [30, 8, 4, 18, 33, 60, 28] jogos [30, 8, 4, 18, 34, 64, 28]
- tabela da RSSSF x jogos — Taraz tabela [30, 6, 5, 19, 25, 64, 23] jogos [30, 6, 5, 19, 29, 65, 23]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)
- Ekibastuzets não está na temporada seguinte, mas não caiu: jogou 2000 (o Batyr desistiu depois de 15 jogos e os resultados dele foram anulados: RSSSF, kaz00.html, "Batyr Ekibastuz 15 ... Withdrew and relegated"; a Wikipédia o deixa fora da tabela de 2000)

### 2000

- 0 jogos do Ekibastuzets anulados (n/p, sem placar; o de campo na observação): o Batyr desistiu depois de 15 jogos e os resultados dele foram anulados: os outros clubes têm 28 jogos (RSSSF, kaz00.html: "Batyr Ekibastuz 15 3 1 11 5-26 4 [#] Withdrew and relegated"; a Wikipédia o deixa fora da tabela e da matriz)
- jogo de ouro pelo título: Zhenis 2-0 Kyzylzhar (2000-10-29; Wikipédia (ficha) + RSSSF), na fase "Desempate"
- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- RSSSF rodada a rodada: 196 de 210 jogos da matriz com a rodada (105 com a data); 84 jogos da RSSSF sem par na matriz (ex.: Zhiger 1-0 Batyr, rodada 1)
- CSKA Almaty não está na temporada seguinte, mas não caiu: fundiu-se com o SOPFK Kairat no Kairat Almaty (RSSSF, kaz01.html: "SOPFK Kairat and CSKA Kairat merged into Kairat Almaty")
- Zhiger (Shymkent) não está na temporada seguinte, mas não caiu: fundiu-se com o Tomiris no meio da temporada, no Dostyk, o Ordabasy de hoje (RSSSF, kaz00.html: "Zhiger Shymkent ... Ceased to be after 1st leg"; Wikipédia, artigo FC Ordabasy: "FC Dostyk was formed as the merger of FC Zhiger and FC Tomiris at the middle of 2000 season")

### 2001

- RSSSF rodada a rodada: 154 de 272 jogos da matriz com a rodada (154 com a data)

### 2002

- placar diferente na RSSSF — Okzhetpes x Kyzylzhar (rodada 8): matriz 4-2, RSSSF 2-1 (fica a matriz, que fecha melhor com as tabelas)
- Atyrau x Shakhter Karagandy (rodada 10): fica 4-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-0
- Okzhetpes x Yelimay (rodada 10): fica 4-2 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-1
- RSSSF rodada a rodada: 192 de 192 jogos da matriz com a rodada (192 com a data)
- tabela da Wikipédia x jogos — Atyrau tabela [22, 15, 3, 4, 28, 14, 48] jogos [22, 15, 3, 4, 30, 14, 48] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Aktobe tabela [22, 10, 4, 8, 25, 26, 34] jogos [22, 10, 4, 8, 27, 26, 34] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Vostok tabela [22, 6, 1, 15, 17, 31, 19] jogos [22, 6, 1, 15, 17, 35, 19] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Shakhter Karagandy tabela [32, 13, 7, 12, 37, 40, 46] jogos [32, 11, 10, 11, 45, 39, 43] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Aktobe tabela [32, 11, 10, 11, 45, 39, 43] jogos [32, 13, 7, 12, 37, 40, 46] (a tabela da RSSSF fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (vitorias) difere em 2 posições (ex.: ['Shakhter Karagandy', 'Aktobe'])
- tabela da Wikipédia x jogos — Kyzylzhar tabela [32, 10, 7, 15, 31, 35, 37] jogos [32, 10, 7, 15, 32, 37, 37]
- tabela da Wikipédia x jogos — Okzhetpes tabela [32, 6, 6, 20, 25, 56, 24] jogos [32, 6, 6, 20, 27, 57, 24]
- tabela da RSSSF x jogos — Kyzylzhar tabela [32, 10, 7, 15, 31, 35, 37] jogos [32, 10, 7, 15, 32, 37, 37]
- tabela da RSSSF x jogos — Okzhetpes tabela [32, 6, 6, 20, 25, 56, 24] jogos [32, 6, 6, 20, 27, 57, 24]
- Aktobe em 5º: 5º: a tabela do grupo do título da Wikipédia troca as linhas do Aktobe e do Shakhter (os números de um com o nome do outro); a RSSSF (kaz02.html) dá o Aktobe em 5º com 46 pontos e o Shakhtyor em 6º com 43, como os jogos

### 2003

- RSSSF rodada a rodada: 272 de 272 jogos da matriz com a rodada (272 com a data)

### 2004

- Kyzylzhar x Kaisar (rodada 29): fica 3-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-0
- RSSSF rodada a rodada: 186 de 342 jogos da matriz com a rodada (186 com a data)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Zhetysu', 'Ordabasy'])
- Kaisar não está na temporada seguinte, mas não caiu: expulso depois da 30ª rodada, com os jogos restantes dados por 0-3 (RSSSF, kaz04.html: "Qaysar were expelled from the championship after Round 30")
- Akzhayik não está na temporada seguinte, mas não caiu: expulso depois da 36ª rodada (RSSSF, kaz04.html: "Aq Jayiq Oral were expelled after Round 36 for repeated violations of the regulations")
- rebaixados (Turkestan, Yelimay) diferentes da marca da Wikipédia (Akzhayik, Kaisar, Turkestan, Yelimay)

### 2005

- Tobol x Kyzylzhar (rodada 21): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-0
- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (152 com a data)

### 2006

- placar diferente na RSSSF — Ordabasy x Ekibastuz (rodada 6): matriz 0-0, RSSSF 5-1 (fica a matriz, que fecha melhor com as tabelas)
- RSSSF rodada a rodada: 84 de 240 jogos da matriz com a rodada (67 com a data)
- tabela da Wikipédia x jogos — Shakhter Karagandy tabela [30, 15, 5, 10, 35, 24, 50] jogos [30, 15, 4, 11, 36, 29, 49]
- tabela da Wikipédia x jogos — Kairat tabela [30, 12, 10, 8, 39, 30, 46] jogos [30, 11, 10, 9, 36, 31, 43]
- tabela da Wikipédia x jogos — Kaisar tabela [30, 8, 4, 18, 29, 53, 28] jogos [30, 9, 4, 17, 32, 52, 31]
- tabela da Wikipédia x jogos — Ekibastuz tabela [30, 6, 8, 16, 28, 44, 26] jogos [30, 6, 9, 15, 27, 39, 27]
- tabela da RSSSF x jogos — Shakhter Karagandy tabela [30, 15, 5, 10, 35, 24, 50] jogos [30, 15, 4, 11, 36, 29, 49]
- tabela da RSSSF x jogos — Kairat tabela [30, 12, 10, 8, 39, 30, 46] jogos [30, 11, 10, 9, 36, 31, 43]
- tabela da RSSSF x jogos — Kaisar tabela [30, 8, 4, 18, 29, 53, 28] jogos [30, 9, 4, 17, 32, 52, 31]
- tabela da RSSSF x jogos — Ekibastuz tabela [30, 6, 10, 16, 28, 44, 26] jogos [30, 6, 9, 15, 27, 39, 27]
- os jogos da matriz não fecham com as tabelas publicadas em 3 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Atyrau', 'Kaisar'])

### 2007

- Zhenis (o FK Astana de 1964): a Wikipédia dá a punição de 3 pontos ("adjust_points"); a tabela da RSSSF (kaz07.html) não a tem e dá 41 pontos: fica a da Wikipédia, 38
- autores dos gols pela RSSSF (rodada a rodada) em 28 jogos
- placar diferente na matriz da Wikipédia — Atyrau x Kaisar: ogol 4-0; Wikipédia 4-1
- placar diferente na matriz da Wikipédia — Ekibastuzets x Alma-Ata: ogol 1-0; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Shakhter Karagandy x Atyrau: ogol 2-1; Wikipédia 1-0
- placar diferente na matriz da Wikipédia — Shakhter Karagandy x Zhetysu: ogol 3-1; Wikipédia 0-0
- placar diferente na matriz da Wikipédia — Shakhter Karagandy x Kaisar: ogol 2-0; Wikipédia 1-0
- tabela da Wikipédia x jogos — Taraz tabela [30, 3, 6, 21, 16, 50, 15] jogos [30, 3, 6, 21, 18, 50, 15] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Zhenis tabela [30, 11, 8, 11, 34, 25, 41] jogos [30, 11, 8, 11, 34, 25, 38] (a tabela da Wikipédia fecha com os jogos)
- Ekibastuzets não está na temporada seguinte, mas não caiu: expulso por manipulação de resultados (Wikipédia, 2007: "Ekibastuzets were expelled from the Premier League for Match fixing, and as a result Okzheptes spared relegation")
- rebaixados (Taraz) diferentes da marca da Wikipédia (Ekibastuzets, Taraz)

### 2008

- Vostok, expulso depois da 25ª rodada (os jogos restantes dados por 0-3 contra ele), fica em último na ordem oficial, abaixo de clubes com menos pontos (Wikipédia: posição "—"; RSSSF, kaz08.html: "-.Vostok Öskemen")
- Shakhter Karagandy x Vostok (2008-08-31): jogo anulado (2-1 em campo): declarado nulo por manipulação de resultado; o Shakhter perdeu 9 pontos e o Vostok foi excluído (RSSSF, kaz08.html: "Shakhtyor 2-1 Vostok [match declared void due to evidence of match fixing"; Wikipédia: "for playing a fixed match from 16 September 2008. Shakhter were docked nine points while Vostok were immediately expelled"; as tabelas dão 29 jogos aos dois)
- Shakhter Karagandy x Okzhetpes (2008-03-30): fica 3-0, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 2-1
- Vostok x Aktobe (2008-08-24): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-3, que fecha pior com as tabelas
- Vostok x Zhenis (2008-09-20): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- Tobol x Vostok (2008-09-28): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-1, que fecha pior com as tabelas
- Megasport x Zhetysu (2008-03-08): fica 2-1, o de campo (o 0-3 dado ao Zhetysu, por dois jogadores do MegaSport supostamente irregulares (Muminov e Kalmuratov), foi revogado e fica o 2-1 de campo (RSSSF, kaz08.html: "[award of 0-3 due to MegaSport fielding 2 supposedly ineligible players (Muminov and Kalmuratov) revoked]"; as tabelas da Wikipédia e da RSSSF contam o 2-1))
- Megasport x Zhenis (2008-03-15): fica 0-0, o de campo (o 0-3 dado ao Astana foi revogado, como o de Megasport x Zhetysu, e fica o 0-0 de campo (RSSSF, kaz08.html: "MegaSport 0-0 Astana [awarded 0-3 due to MegaSport ... revoked]"; as tabelas da Wikipédia e da RSSSF contam o 0-0))
- Vostok x Aktobe (2008-08-24): resultado dado fora de campo: 0-3 (RSSSF, rodada 21: "awarded 0-3, originally 2-3"); em campo 2-3
- Vostok x Zhenis (2008-09-20): resultado dado fora de campo: 0-3 (RSSSF, rodada 24: "awarded 0-3, originally 1-0"); em campo 1-0
- Tobol x Vostok (2008-09-28): resultado dado fora de campo: 3-0 (RSSSF, rodada 25: "awarded 3-0, originally 2-1"); em campo 2-1
- Vostok x Zhetysu (2008-10-16): resultado dado fora de campo: 0-3 (RSSSF, rodada 26: "awarded 0-3")
- Megasport x Vostok (2008-10-20): resultado dado fora de campo: 3-0 (RSSSF, rodada 27: "awarded 3-0")
- Kairat x Vostok (2008-10-25): resultado dado fora de campo: 3-0 (RSSSF, rodada 28: "awarded 3-0")
- Vostok x Irtysh Pavlodar (2008-11-01): resultado dado fora de campo: 0-3 (RSSSF, rodada 29: "awarded 0-3")
- Vostok x Okzhetpes (2008-11-05): resultado dado fora de campo: 0-3 (RSSSF, rodada 30: "awarded 0-3")
- placar diferente na matriz da Wikipédia — Aktobe x Tobol: ogol 1-1, 1-1; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Megasport x Zhenis: ogol 0-0; Wikipédia 0-3
- placar diferente na matriz da Wikipédia — Megasport x Zhetysu: ogol 2-1; Wikipédia 0-3
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 8 posições (ex.: ['Okzhetpes', 'Kairat'])
- Megasport não está na temporada seguinte, mas não caiu: fundiu-se com o FK Almaty e se mudou para Astana: o Lokomotiv Astana, o FC Astana de hoje (RSSSF, kaz08.html: "MegaSport Almati and FK Almati merged after the season and relocated to Astana, entering the Premier League 2009 as Lokomotiv Astana")
- Alma-Ata não está na temporada seguinte, mas não caiu: fundiu-se com o MegaSport e se mudou para Astana: o Lokomotiv Astana, o FC Astana de hoje (RSSSF, kaz08.html: "MegaSport Almati and FK Almati merged after the season and relocated to Astana")
- Kairat não está na temporada seguinte, mas não caiu: excluído de 2009 por problemas financeiros (RSSSF, kaz08.html: "Qayrat Almati and FK Astana excluded for the 2009 season for financial reasons and relegated to the second level")
- Zhenis não está na temporada seguinte, mas não caiu: excluído de 2009 por problemas financeiros (RSSSF, kaz08.html: "Qayrat Almati and FK Astana excluded for the 2009 season for financial reasons and relegated to the second level")

### 2009

- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Kyzylzhar x Astana (2009-09-29, 17:00 no ogol)
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- Tobol x Vostok (2009-03-21): fica 6-2 pela matriz da Wikipédia e pela RSSSF (as duas de acordo); o ogol dá 2-1
- Shakhter Karagandy x Atyrau (2009-04-19): fica 2-0 pela matriz da Wikipédia e pela RSSSF (as duas de acordo); o ogol dá 0-2
- Ordabasy x Okzhetpes (2009-06-15): fica Ordabasy 4-0 Okzhetpes (mando da matriz da Wikipédia e da RSSSF, de acordo); o ogol dá Okzhetpes 0-4 Ordabasy
- Astana x Okzhetpes (2009-06-28): fica Astana 2-1 Okzhetpes (mando da matriz da Wikipédia e da RSSSF, de acordo); o ogol dá Okzhetpes 1-2 Astana
- Atyrau x Shakhter Karagandy (2009-08-30): fica 2-0 pela matriz da Wikipédia e pela RSSSF (as duas de acordo); o ogol dá 0-2
- Vostok x Tobol (2009-09-27): fica 1-2 pela matriz da Wikipédia e pela RSSSF (as duas de acordo); o ogol dá 2-6

### 2010

- sem ocorrências

### 2011

- Aktobe x Astana (10/09/2011, grupo do título): o ogol e a matriz da Wikipédia dão 1-0; as tabelas da Wikipédia e da RSSSF (kaz2011.html, só as tabelas) contam um empate (o Aktobe com uma vitória a menos e um gol sofrido a mais, o Astana com um gol a mais): fica o 1-0, sem uma 3ª fonte jogo a jogo
- Vostok x Atyrau (2011-03-17): fica 2-2 pela matriz da Wikipédia; o ogol dá 2-1, que fecha pior com as tabelas
- Vostok x Taraz (2011-06-12): fica 1-1 pela matriz da Wikipédia; o ogol dá 1-2, que fecha pior com as tabelas
- tabela da Wikipédia x jogos — Aktobe tabela [32, 15, 9, 8, 53, 31, 34] jogos [32, 16, 8, 8, 53, 30, 36]
- tabela da Wikipédia x jogos — Astana tabela [32, 16, 7, 9, 50, 37, 33] jogos [32, 16, 6, 10, 49, 37, 32]
- tabela da RSSSF x jogos — Astana tabela [32, 16, 7, 9, 50, 37, 33] jogos [32, 16, 6, 10, 49, 37, 32]
- tabela da RSSSF x jogos — Aktobe tabela [32, 15, 9, 8, 53, 31, 34] jogos [32, 16, 8, 8, 53, 30, 36]
- tabela da RSSSF x jogos — Vostok tabela [32, 5, 11, 16, 23, 47, 14] jogos [32, 5, 11, 16, 23, 47, 17] (a tabela da Wikipédia fecha com os jogos)

### 2012

- Irtysh Pavlodar x Okzhetpes: placar corrigido para 3-0 (o ogol dá Irtysh 2-0 Okzhetpes; a matriz da Wikipédia dá 3-0, e com ele (e com o Kairat 2-1 Akzhayik de 23/09) as tabelas da Wikipédia e da RSSSF (kaz2012.html) fecham)
- Kairat x Akzhayik: placar corrigido para 2-1 (o ogol dá Kairat 1-0 Akzhayik; a matriz da Wikipédia dá 2-1, e com ele (e com o Irtysh 3-0 Okzhetpes de 01/07) as tabelas da Wikipédia e da RSSSF (kaz2012.html) fecham)
- Taraz x Irtysh Pavlodar (2012-09-15): fica 3-2 pela matriz da Wikipédia; o ogol dá 3-3, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Okzhetpes x Kairat: ogol 0-0; Wikipédia 1-1
- placar diferente na matriz da Wikipédia — Ordabasy x Okzhetpes: ogol 1-0; Wikipédia 1-1
- tabela da RSSSF x jogos — Akzhayik tabela [26, 10, 4, 12, 34, 39, 31] jogos [26, 10, 4, 12, 34, 39, 34] (a tabela da Wikipédia fecha com os jogos)
- Kaisar não está na temporada seguinte, mas não caiu: não se inscreveu para 2013 (RSSSF, kaz2012.html: "Qaysar Qizilorda do not enter 2013")

### 2013

- Shakhter Karagandy x Ordabasy (2013-07-19): fica 3-0, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 1-3
- tabela da Wikipédia x jogos — Ordabasy tabela [32, 11, 8, 13, 33, 34, 23] jogos [32, 11, 8, 13, 33, 37, 23]
- tabela da RSSSF x jogos — Ordabasy tabela [32, 11, 8, 13, 33, 37, 26] jogos [32, 11, 8, 13, 33, 37, 23]
- tabela da RSSSF x jogos — Irtysh Pavlodar tabela [32, 12, 8, 12, 41, 39, 24] jogos [32, 12, 8, 12, 41, 39, 27] (a tabela da Wikipédia fecha com os jogos)
- Irtysh Pavlodar em 6º: 6º com 24 pontos: a RSSSF (kaz2013.html) dá a punição de 3 pontos ao Yertis ("Yertis 3 points deducted on Oct 31"), atrás do Shakhtyor e do Ordabasi (26); a Wikipédia a dá ao Ordabasy e põe o Irtysh em 4º

### 2014

- Aktobe x Kairat (2014-11-01): fica 3-0 (W.O. dado ao Aktobe (3-0); em campo, 1-0, o placar do ogol e da matriz da Wikipédia (RSSSF, kaz2014.html, grupo do título: "Aqtöbe awd Qayrat [awarded 3-0, originally 1-0]"); a tabela da Wikipédia conta os gols de campo, a da RSSSF os do 3-0)
- placar diferente na matriz da Wikipédia — Taraz x Astana: ogol 1-2; Wikipédia 1-1
- tabela da RSSSF x jogos — Aktobe tabela [32, 17, 10, 5, 54, 31, 40] jogos [32, 17, 10, 5, 52, 31, 40] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Kairat tabela [32, 18, 5, 9, 58, 33, 38] jogos [32, 18, 5, 9, 58, 31, 38] (a tabela da Wikipédia fecha com os jogos)

### 2015

- Atyrau x Zhetysu (2015-06-24): fica 3-0 (W.O. dado ao Atyrau; em campo, 1-2, o placar do ogol (RSSSF, kaz2015.html: "Atirau awd Jetisu [awarded 3-0, originally 1-2]"; a matriz e a tabela da Wikipédia contam o 3-0))

### 2016

- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Taraz x Aktobe (2016-03-20, 21:00 no ogol)
- 7 jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data (ex.: Aktobe x Taraz 2-2)
- RSSSF rodada a rodada: 192 de 192 jogos da matriz com a rodada (192 com a data)

### 2017

- 1 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Akzhayik x Maktaaral (2017-11-09)

### 2018

- sem ocorrências

### 2019

- Irtysh Pavlodar x Tobol: data corrigida para 2019-08-11 (o ogol dá 17/08/2019 (e a 23ª rodada) ao Irtysh 0-2 Tobol; a RSSSF (kaz2019.html) dá a 22ª rodada, 11/08; o Irtysh 0-0 Tobol é o de 17/08)
- Irtysh Pavlodar x Tobol (2019-08-11): rodada 22, não R23 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (kaz2019.html) dá a 22ª rodada, 11/08)
- Irtysh Pavlodar x Tobol (2019-08-17): rodada 23, não R22 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (kaz2019.html) dá a 23ª rodada, 17/08)
- Taraz x Kairat: data corrigida para 2019-08-11 (o ogol dá 17/08/2019 ao Taraz 0-1 Kairat da 22ª rodada; a RSSSF (kaz2019.html) dá 11/08; o Taraz 0-2 Kairat é o de 17/08 (23ª rodada))

### 2020

- 2020 interrompida pela covid e depois retomada em turno e returno com 11 clubes: o Kairat, 1º, é o campeão reconhecido (RSSSF, kazchamp.html: "2020 Kairat Almaty"; Wikipédia: "Kairat won their third title")
- 88 jogos "ANU" do ogol fora do pacote: a tabela original, cancelada pela covid, e os 2 jogos do Ertis (Irtysh Pavlodar), anulados quando ele desistiu (RSSSF, kaz2020.html: "Yertis Pavlodar withdrew; all results annulled"; Wikipédia, 2020: 11 clubes)
- Irtysh Pavlodar: o Ertis desistiu depois de 2 jogos (1 empate e 1 derrota) e os resultados dele foram anulados (RSSSF, kaz2020.html: "Yertis Pavlodar withdrew; all results annulled"; os 2 jogos, Qaysar 1-0 Yertis e Yertis 1-1 Qiziljar, ficam fora do pacote); o ogol não tem os jogos dele, e ele fica no fim da classificação, sem números

### 2021

- sem ocorrências

### 2022

- Taraz (12º) não está em 2023 e a Wikipédia o marca como rebaixado ("R", sem nota); a RSSSF (kaz2022.html) só marca o Turan e o Akzhayik (13º e 14º): fica rebaixado, pela regra (não está na temporada seguinte)
- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Kyzylzhar x Astana (2022-10-29, 19:00 no ogol)
- Astana x Shakhter Karagandy (2022-03-05): DA no ogol; fica 0-3 pela matriz da Wikipédia
- autores dos gols pela RSSSF (rodada a rodada) em 166 jogos
- placar diferente na matriz da Wikipédia — Turan x Astana: ogol 2-2; Wikipédia 3-1

### 2023

- Kaisar x Caspiy (2023-09-23): SUSP no ogol; fica 3-1 pela matriz da Wikipédia
- Kairat x Tobol (2023-08-13): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-1, que fecha pior com as tabelas
- Kairat x Tobol (2023-08-13): resultado dado fora de campo: 3-0 (RSSSF, rodada 19: "Technical result. Tobıl awarded a defeat for fielding Igor Ivanović who also was fielded by FK Astana in the same round. Original score (2-1) canceled: [Artwr Şwşenaçev 5, Vyaçeslav Şvıryov 42 - Jovan Ilić 12. Att: 11,345. +22°C"); em campo 2-1
- autores dos gols pela RSSSF (rodada a rodada) em 163 jogos
- placar diferente na matriz da Wikipédia — Zhetysu x Atyrau: ogol 0-3; Wikipédia 0-2
- Maktaaral não está na temporada seguinte, mas não caiu: ficou sem a licença para 2024 e foi para a 3ª divisão (RSSSF, kaz2024.html: "Maqtaaral (Atakent) failed to obtain the license for 2024 and were relegated. Premier League runs with 13 club")

### 2024

- 26 jogos "ANU" do ogol fora do pacote: os 26 jogos do FK Aksu, que estava no calendário mas foi excluído antes do começo (RSSSF, kaz2024.html: "Maqtaaral (Atakent) and FK Aqsu who were excluded from Premier League"; "Premier League runs with 13 club")
- autores dos gols pela RSSSF (rodada a rodada) em 142 jogos

### 2025

- 1 jogo do ogol com a hora que ele põe quando não a tem (a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), sem hora: Atyrau x Astana (2025-07-25, 19:00 no ogol)
- Okzhetpes x Zhetysu (2025-08-09): fica 3-0, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 1-2
- autores dos gols pela RSSSF (rodada a rodada) em 165 jogos
- RSSSF — Kyzylzhar x Kaisar: ogol 2-1, RSSSF 1-0
- RSSSF — Ulytau x Yelimay: ogol 1-1, RSSSF 0-3
- RSSSF — Turan x Atyrau: ogol 1-0, RSSSF 2-0
- RSSSF — Tobol x Zhetysu: ogol 2-1, RSSSF 1-0
- RSSSF — Zhenis x Aktobe: ogol 0-1, RSSSF 1-0
- RSSSF — Okzhetpes x Astana: ogol 1-2, RSSSF 1-1
- RSSSF — Kyzylzhar x Yelimay: ogol 1-1, RSSSF 0-0
- RSSSF — Ordabasy x Kairat: ogol 0-1, RSSSF 1-0
- RSSSF — Turan x Tobol: ogol 1-2, RSSSF 0-2
- RSSSF — Zhenis x Astana: ogol 3-2, RSSSF 1-1
- ... e mais 1 diferenças com o RSSSF

### 2026

- Kairat x Caspiy (2026-04-18): rodada 6, não R25 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (kaz2026.html) dá a 6ª rodada, 18/04)
- Kairat 2-0 Caspiy (2026-09-05): fica Caspiy 0-3 Kairat (o ogol repete em 05/09/2026 (25ª rodada) o Kairat 2-0 Caspiy da 6ª rodada; a RSSSF (kaz2026.html, 25ª rodada: "Kaspi 0-3 Qairat", com os autores dos gols) e a tabela da Wikipédia dão Caspiy 0-3 Kairat)
- Caspiy x Kairat (2026-09-05): rodada 25, não R6 (o ogol troca a rodada deste jogo com a do outro jogo do par; a RSSSF (kaz2026.html) dá a 25ª rodada, 05/09)
- Altai x Kyzylzhar (2026-08-08): fica 3-0 (W.O. dado ao Altai; em campo, 2-2, o placar da matriz da Wikipédia ("DA" no ogol, sem placar) (RSSSF, kaz2026.html: "Altai 3-0 Qyzyljar [Technical result. Original score (2-2) canceled"; as tabelas da Wikipédia e da RSSSF contam o 3-0))
- autores dos gols pela RSSSF (rodada a rodada) em 221 jogos
- placar diferente na matriz da Wikipédia — Altai x Kyzylzhar: ogol 3-0; Wikipédia 2-2
- placar diferente na matriz da Wikipédia — Tobol x Yelimay: ogol 0-2; Wikipédia 0-3

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_kaz.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026: o FC Astana-1964 e o FC Astana-64 com o FC Zhenis (o "FK Astana (1964)" da RSSSF, campeão em 2000, 2001 e 2006, e o Zhenis/Jenis de 2024 a 2026); o FC Astana de 2009 (o Lokomotiv Astana) à parte; o Spartak Semey e o Elimai com o Yelimay; o Bolat com o Shakhter-Bulat; o Esil Bogatyr com o Kyzylzhar; o Energetik-2 com o Ekibastuz (o Ekibastuzets é outro artigo); o FC Almaty com o Alma-Ata; o Yassi com o Turkestan. O CSKA Kairat de 1998 a 2000 liga ao FC CSKA Almaty, à parte do Kairat.
- Exceção aprovada (Guilherme, 23/12/2026): o artigo FC Ordabasy cobre o Zhiger e a linha SKIF-Ordabasy/Tomiris, que jogaram juntos de 1992 a 2000 e se fundiram no Dostyk em 2000: o Ordabasy fica com a linha do SKIF e o Zhiger ganha a chave "Zhiger (Shymkent)" (com a observação no clubes.csv). O "FC Dostyk" de 1993 (link para a lista de finais da copa) é o "Dostyk (Almaty)"; o "FC Nasha Kampaniya" (1998) é link vermelho.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`, com as grafias da RSSSF: "Qayrat", "Tobil", "Yertis", "Oqjetpes" e, desde 2022, "Qızıljar", "Şaxtyor"); os nomes curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`); o "Kayrat" das rodadas de 1998 é o CSKA Kairat (`RSSSF_APELIDOS_T`).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes de época (D-03), pelas tabelas da Wikipédia, também ("epoca:").

## O que não deu para coletar

- **Datas de 1992 a 1999:** o ogol não tem os jogos, a matriz da Wikipédia não tem datas e a RSSSF não dá o dia (de 1992 a 1996 nem as rodadas; 1997 sem as rodadas 13, 14 e 20; 1999 só com as rodadas 1 a 11, 31 e 32). Em 2000, 2001, 2004, 2006 e 2007 (antes do ogol nesses jogos) a RSSSF tem só parte das datas.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores de 1997 a 2007 e de 2022 a 2026 (fonte possível para depois).
- **Matrizes que não fecham com as tabelas (1992 a 1996, 1999, 2002, 2006):** sem rodadas da RSSSF (ou com poucas), a classificação final fica com os números publicados nos clubes em que a soma dos jogos não fecha (observação na linha).
