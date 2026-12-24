# Campeonato Azerbaijano — coleta de dados

Gerado por `python coleta/aze-1/importar.py`. Pacote em `data/coleta/aze-1/pacote/`.

**Edições:** 33: a liga do Azerbaijão independente com campeão, a Top League de 1992 a 2006/07 e a Premier League desde 2007/08. Ficam de fora 2001/02 (abandonado, com os resultados anulados), 2002/03 (não houve), os campeonatos da república soviética do Azerbaijão (1928 a 1991, abaixo da liga soviética), as barragens com a 2ª divisão e 2026/27.

**Total:** 5937 jogos (3742 com data, 2443 com a hora local), 15254 gols, 55 clubes. Sem a ESPN e sem o football-data (não têm a liga azerbaijana): sem autores dos gols nem cartões.

**Fontes:**
- ogol (zerozero, "premyer-liqasi"): base dos jogos desde 2003/04, com data, hora (no horário de Brasília; no pacote, a hora local do Azerbaijão) e rodada; calendários em `data/cache/ogol-aze-1/` (as edições de antes vêm vazias);
- Wikipédia (en): matriz de resultados (base dos jogos de 1992 a 2000/01, sem datas; depois, conferência jogo a jogo), tabelas (ordem oficial, punições, notas), as fichas das semifinais e da final de 1993 e a lista de campeões do artigo da liga (com os artilheiros);
- RSSSF: a página de cada temporada (tablesa/azerYY.html; a tabela, conferida com a da Wikipédia) e a lista de campeões (azerchamp.html).

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Pontos 2-1-0 até 1993/94 e 3-1-0 desde 1994/95. Placar do ogol diferente da matriz da Wikipédia: fica o que fecha com as tabelas. W.O. sem placar na matriz ("–", com a nota de resultado dado fora de campo): o vencedor pelas tabelas publicadas, com o 3-0 sem os gols. Quando a matriz não fecha com as tabelas, a classificação fica com os números publicados. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (fusão, desistência e dissolução viram "não caiu"); em 2000/01, a marca da Wikipédia.

**Formatos:** 1992 em dois grupos e depois o grupo do título e o de rebaixamento (com os números da 1ª fase); 1993 em dois grupos, semifinais e final em jogo único; 1995/96 e 2009/10, fase regular e grupos finais com o confronto direto da fase regular; de 2010/11 a 2012/13, fase regular e grupos finais com os pontos dela; os outros anos em pontos corridos (de dois, três ou quatro turnos).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 34 tabelas, confronto direto em 9, número de vitórias em 7).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1992 | 26 | 468 | 1386 | 0 | 2 / 6 | Neftçi Bakı | — |
| 1993 | 20 | 183 | 476 | 0 | 4 / 0 | Qarabağ | — |
| 1993/94 | 16 | 240 | 674 | 0 | 0 / 2 | Turan Tovuz | — |
| 1994/95 | 13 | 156 | 471 | 0 | 0 / 1 | Kəpəz | — |
| 1995/96 | 11 | 159 | 486 | 0 | 0 / 6 | Neftçi Bakı | — |
| 1996/97 | 16 | 240 | 719 | 0 | 0 / 2 | Neftçi Bakı | — |
| 1997/98 | 15 | 181 | 483 | 0 | 0 / 2 | Kəpəz | — |
| 1998/99 | 14 | 230 | 654 | 0 | 6 / 2 | Kəpəz | — |
| 1999/00 | 12 | 129 | 313 | 0 | 0 / 2 | Şəmkir | — |
| 2000/01 | 11 | 110 | 346 | 0 | 0 / 2 | Şəmkir | — |
| 2003/04 | 14 | 182 | 531 | 0 | 2 / 0 | Neftçi Bakı | — |
| 2004/05 | 18 | 307 | 741 | 0 | 2 / 0 | Neftçi Bakı | — |
| 2005/06 | 14 | 182 | 423 | 0 | 2 / 0 | FK Bakı | — |
| 2006/07 | 13 | 156 | 364 | 0 | 2 / 0 | Xəzər Lənkəran | — |
| 2007/08 | 14 | 182 | 437 | 0 | 2 / 0 | Şamaxı | — |
| 2008/09 | 14 | 182 | 443 | 0 | 2 / 0 | FK Bakı | — |
| 2009/10 | 12 | 192 | 392 | 0 | 4 / 2 | Şamaxı | — |
| 2010/11 | 12 | 192 | 381 | 0 | 6 / 0 | Neftçi Bakı | — |
| 2011/12 | 12 | 192 | 448 | 0 | 5 / 1 | Neftçi Bakı | — |
| 2012/13 | 12 | 192 | 468 | 0 | 5 / 1 | Neftçi Bakı | — |
| 2013/14 | 10 | 180 | 432 | 0 | 1 / 1 | Qarabağ | — |
| 2014/15 | 10 | 144 | 354 | 0 | 2 / 0 | Qarabağ | — |
| 2015/16 | 10 | 180 | 390 | 0 | 2 / 0 | Qarabağ | Rəvan Bakı -6 pontos |
| 2016/17 | 8 | 112 | 251 | 0 | 2 / 0 | Qarabağ | — |
| 2017/18 | 8 | 112 | 255 | 0 | 2 / 0 | Qarabağ | — |
| 2018/19 | 8 | 112 | 285 | 0 | 2 / 0 | Qarabağ | — |
| 2019/20 | 8 | 80 | 203 | 0 | 2 / 0 | Qarabağ | — |
| 2020/21 | 8 | 112 | 266 | 0 | 2 / 0 | Neftçi Bakı | — |
| 2021/22 | 8 | 112 | 291 | 0 | 2 / 0 | Qarabağ | — |
| 2022/23 | 10 | 180 | 475 | 0 | 2 / 0 | Qarabağ | — |
| 2023/24 | 10 | 180 | 471 | 0 | 2 / 0 | Qarabağ | — |
| 2024/25 | 10 | 180 | 432 | 0 | 2 / 0 | Qarabağ | — |
| 2025/26 | 12 | 198 | 513 | 0 | 2 / 0 | Sabah Bakı | — |

## Conferência e ocorrências, temporada a temporada

### 1992

- 468 jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data (ex.: Avtomobilçi Yevlax x Çıraqqala Siyəzən 2-0)
- 24 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 24 com o vencedor pelas tabelas
- tabela (Grupo A) da Wikipédia x jogos — Xəzər Sumqayıt tabela [24, 21, 1, 2, 68, 6, 43] jogos [24, 21, 1, 2, 62, 6, 43]
- tabela (Grupo A) da Wikipédia x jogos — Ümid Cəlilabad tabela [24, 10, 3, 11, 34, 45, 23] jogos [24, 10, 3, 11, 34, 44, 23]
- tabela (Grupo A) da Wikipédia x jogos — Energetik Əli-Bayramlı tabela [24, 4, 3, 17, 18, 63, 11] jogos [24, 4, 3, 17, 18, 58, 11]
- tabela (Grupo A) da RSSSF x jogos — Xəzər Sumqayıt tabela [24, 21, 1, 2, 68, 6, 43] jogos [24, 21, 1, 2, 62, 6, 43]
- tabela (Grupo A) da RSSSF x jogos — Ümid Cəlilabad tabela [24, 10, 3, 11, 34, 45, 23] jogos [24, 10, 3, 11, 34, 44, 23]
- tabela (Grupo A) da RSSSF x jogos — Energetik Əli-Bayramlı tabela [24, 4, 3, 17, 18, 63, 11] jogos [24, 4, 3, 17, 18, 58, 11]
- 156 jogos (Grupo A) para 12 clubes (esperados 144)
- tabela da Wikipédia x jogos — Xəzər Sumqayıt tabela [36, 27, 3, 6, 100, 24, 57] jogos [36, 27, 3, 6, 94, 24, 57]
- tabela da Wikipédia x jogos — Qarabağ tabela [36, 24, 7, 5, 76, 26, 55] jogos [36, 24, 7, 5, 77, 26, 55]
- tabela da Wikipédia x jogos — Azneftyağ Bakı tabela [36, 13, 6, 17, 39, 49, 32] jogos [36, 13, 6, 17, 38, 53, 32]
- tabela da Wikipédia x jogos — Kürmük Qax tabela [36, 12, 7, 17, 57, 82, 31] jogos [36, 12, 7, 17, 58, 83, 31]
- tabela da Wikipédia x jogos — Ümid Cəlilabad tabela [36, 12, 5, 19, 48, 78, 29] jogos [36, 12, 5, 19, 48, 77, 29]
- tabela da RSSSF x jogos — Xəzər Sumqayıt tabela [36, 27, 3, 6, 100, 24, 57] jogos [36, 27, 3, 6, 94, 24, 57]
- tabela da RSSSF x jogos — Qarabağ tabela [36, 24, 7, 5, 76, 26, 55] jogos [36, 24, 7, 5, 77, 26, 55]
- tabela da RSSSF x jogos — Azneftyağ Bakı tabela [36, 13, 6, 17, 39, 49, 32] jogos [36, 13, 6, 17, 38, 53, 32]
- tabela da RSSSF x jogos — Kürmük Qax tabela [36, 12, 7, 17, 57, 82, 31] jogos [36, 12, 7, 17, 58, 83, 31]
- tabela da RSSSF x jogos — Ümid Cəlilabad tabela [36, 12, 5, 19, 48, 78, 29] jogos [36, 12, 5, 19, 48, 77, 29]
- tabela da Wikipédia x jogos — Avey Ağstafa tabela [38, 20, 2, 16, 49, 54, 42] jogos [36, 18, 2, 16, 49, 54, 38]
- tabela da Wikipédia x jogos — Viləş Masallı tabela [38, 19, 4, 15, 54, 41, 42] jogos [38, 19, 4, 15, 60, 41, 42]
- tabela da Wikipédia x jogos — Xəzər Lənkəran tabela [38, 17, 8, 13, 40, 44, 42] jogos [38, 17, 8, 13, 46, 44, 42]
- tabela da Wikipédia x jogos — Daşqın Zaqatala tabela [38, 19, 3, 16, 48, 52, 41] jogos [36, 17, 3, 16, 49, 50, 37]
- tabela da Wikipédia x jogos — ABN Bərdə tabela [38, 17, 7, 14, 42, 44, 41] jogos [36, 15, 7, 14, 42, 44, 37]
- tabela da Wikipédia x jogos — Azəri Bakı tabela [38, 17, 6, 15, 53, 49, 40] jogos [36, 15, 6, 15, 54, 50, 36]
- tabela da Wikipédia x jogos — Plastik Salyan tabela [38, 18, 2, 18, 44, 60, 38] jogos [36, 16, 2, 18, 54, 60, 34]
- tabela da Wikipédia x jogos — Şirvan Şamaxı tabela [38, 16, 2, 20, 42, 67, 34] jogos [38, 16, 2, 20, 48, 67, 34]
- tabela da RSSSF x jogos — Avey Ağstafa tabela [38, 20, 2, 16, 49, 54, 42] jogos [36, 18, 2, 16, 49, 54, 38]
- tabela da RSSSF x jogos — Viləş Masallı tabela [38, 19, 4, 15, 54, 41, 42] jogos [38, 19, 4, 15, 60, 41, 42]
- tabela da RSSSF x jogos — Xəzər Lənkəran tabela [38, 17, 8, 13, 40, 44, 42] jogos [38, 17, 8, 13, 46, 44, 42]
- tabela da RSSSF x jogos — Daşqın Zaqatala tabela [38, 19, 3, 16, 48, 52, 41] jogos [36, 17, 3, 16, 49, 50, 37]
- tabela da RSSSF x jogos — ABN Bərdə tabela [38, 17, 7, 14, 42, 44, 41] jogos [36, 15, 7, 14, 42, 44, 37]
- tabela da RSSSF x jogos — Azəri Bakı tabela [38, 17, 6, 15, 53, 49, 40] jogos [36, 15, 6, 15, 54, 50, 36]
- tabela da RSSSF x jogos — Plastik Salyan tabela [38, 18, 2, 18, 44, 60, 38] jogos [36, 16, 2, 18, 54, 60, 34]
- tabela da RSSSF x jogos — Şirvan Şamaxı tabela [38, 16, 2, 20, 42, 67, 34] jogos [38, 16, 2, 20, 48, 67, 34]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Avey Ağstafa', 'Xəzər Lənkəran'])

### 1993

- 180 jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data (ex.: Kəpəz x Turan Tovuz 2-2)

### 1993/94

- 25 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 23 com o vencedor pelas tabelas, 2 sem decidir (n/p)
- tabela da Wikipédia x jogos — Kəpəz tabela [30, 20, 7, 3, 74, 47, 47] jogos [30, 20, 7, 3, 74, 25, 47] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Xəzər Sumqayıt tabela [30, 13, 9, 8, 44, 28, 35] jogos [30, 13, 9, 8, 43, 25, 35]
- tabela da Wikipédia x jogos — Viləş Masallı tabela [30, 15, 2, 13, 28, 28, 32] jogos [28, 14, 2, 12, 28, 28, 30]
- tabela da Wikipédia x jogos — İnşaatçı Bakı tabela [30, 9, 10, 11, 25, 28, 28] jogos [28, 8, 10, 10, 19, 28, 26]
- tabela da Wikipédia x jogos — ABN Bərdə tabela [30, 11, 5, 14, 40, 27, 27] jogos [30, 11, 5, 14, 32, 40, 27] (a tabela da RSSSF fecha com os jogos)
- tabela da RSSSF x jogos — Xəzər Sumqayıt tabela [30, 13, 9, 8, 44, 28, 35] jogos [30, 13, 9, 8, 43, 25, 35]
- tabela da RSSSF x jogos — Viləş Masallı tabela [30, 15, 2, 13, 28, 28, 32] jogos [28, 14, 2, 12, 28, 28, 30]
- tabela da RSSSF x jogos — İnşaatçı Bakı tabela [30, 9, 10, 11, 18, 25, 28] jogos [28, 8, 10, 10, 19, 28, 26]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['Viləş Masallı', 'ANS Pivani Bakı'])
- 240 jogos para 16 clubes (esperados 240)

### 1994/95

- tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)
- tabela da Wikipédia x jogos — Kəpəz tabela [24, 19, 4, 1, 71, 19, 61] jogos [24, 19, 3, 2, 70, 19, 60]
- tabela da Wikipédia x jogos — Qarabağ tabela [24, 13, 6, 5, 42, 31, 45] jogos [24, 13, 6, 5, 42, 21, 45]
- tabela da Wikipédia x jogos — Viləş Masallı tabela [24, 12, 4, 8, 40, 28, 40] jogos [24, 12, 4, 8, 37, 26, 40]
- tabela da Wikipédia x jogos — Xəzri Buzovna tabela [24, 10, 7, 7, 35, 25, 37] jogos [24, 9, 7, 8, 32, 25, 34]
- tabela da Wikipédia x jogos — ANS Pivani Bakı tabela [24, 8, 7, 9, 36, 26, 31] jogos [24, 9, 6, 9, 36, 25, 33]
- tabela da Wikipédia x jogos — ABN Bərdə tabela [24, 5, 2, 17, 19, 53, 17] jogos [24, 6, 2, 16, 21, 50, 20]
- tabela da Wikipédia x jogos — İnşaatçı Bakı tabela [24, 4, 3, 17, 20, 50, 15] jogos [24, 4, 3, 17, 20, 52, 15]
- os jogos da matriz não fecham com as tabelas publicadas em 7 clubes: a classificação final fica com os números publicados (observação na linha)
- ABN Bərdə não está na temporada seguinte, mas não caiu: desistiu antes do fim do campeonato (RSSSF: "Pambygchi withdrew before the end of the championship")

### 1995/96

- a liga passou de 11 para 16 clubes em 1996/97: o MOİK Bakı e o Pambıqçı Neftçala, marcados como rebaixados na tabela da Wikipédia, jogaram 1996/97 (não houve rebaixamento)
- tabela da Wikipédia x jogos — Qarabağ tabela [20, 12, 4, 4, 38, 15, 40] jogos [20, 11, 5, 4, 36, 15, 38]
- tabela da Wikipédia x jogos — Viləş Masallı tabela [20, 6, 1, 13, 22, 46, 19] jogos [20, 6, 2, 12, 22, 44, 20]
- tabela da Wikipédia x jogos — MOİK Bakı tabela [20, 5, 1, 14, 16, 43, 16] jogos [20, 5, 1, 14, 17, 44, 16]
- tabela da RSSSF x jogos — Qarabağ tabela [20, 12, 4, 4, 38, 15, 40] jogos [20, 11, 5, 4, 36, 15, 38]
- tabela da RSSSF x jogos — Viləş Masallı tabela [20, 6, 1, 13, 22, 46, 19] jogos [20, 6, 2, 12, 22, 44, 20]
- tabela da RSSSF x jogos — MOİK Bakı tabela [20, 5, 1, 14, 16, 43, 16] jogos [20, 5, 1, 14, 17, 44, 16]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Qarabağ', 'Neftçi Bakı'])
- tabela da Wikipédia x jogos — Kəpəz tabela [20, 9, 5, 6, 34, 21, 32] jogos [20, 8, 5, 7, 32, 21, 29]
- tabela da Wikipédia x jogos — Turan Tovuz tabela [20, 9, 3, 8, 26, 30, 30] jogos [19, 9, 4, 6, 27, 27, 31]
- tabela da Wikipédia x jogos — Qarabağ tabela [20, 4, 9, 7, 25, 26, 21] jogos [19, 5, 8, 6, 26, 23, 23]
- tabela da RSSSF x jogos — Kəpəz tabela [10, 5, 3, 2, 24, 12, 18] jogos [20, 8, 5, 7, 32, 21, 29]
- tabela da RSSSF x jogos — Xəzri Buzovna tabela [10, 4, 5, 1, 12, 5, 17] jogos [20, 8, 9, 3, 22, 14, 33] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Neftçi Bakı tabela [10, 4, 4, 2, 14, 8, 16] jogos [20, 10, 6, 4, 32, 20, 36] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Turan Tovuz tabela [10, 4, 2, 4, 15, 17, 14] jogos [19, 9, 4, 6, 27, 27, 31]
- tabela da RSSSF x jogos — Qarabağ tabela [10, 3, 4, 3, 12, 11, 13] jogos [19, 5, 8, 6, 26, 23, 23]
- tabela da RSSSF x jogos — Energetik Mingəçevir tabela [10, 0, 2, 8, 5, 29, 2] jogos [20, 1, 4, 15, 12, 46, 7] (a tabela da Wikipédia fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Kəpəz', 'Turan Tovuz'])
- tabela da Wikipédia x jogos — MOİK Bakı tabela [16, 6, 2, 8, 14, 16, 20] jogos [16, 5, 2, 9, 12, 19, 17]
- tabela da Wikipédia x jogos — Pambıqçı Neftçala tabela [16, 4, 1, 11, 18, 34, 13] jogos [16, 5, 1, 10, 21, 32, 16]
- tabela da RSSSF x jogos — Viləş Masallı tabela [8, 6, 0, 2, 17, 10, 18] jogos [16, 9, 1, 6, 26, 29, 28] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — ANS Pivani Bakı tabela [8, 4, 1, 3, 10, 11, 13] jogos [16, 9, 2, 5, 26, 18, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Şəmkir tabela [8, 3, 3, 2, 11, 8, 12] jogos [16, 7, 4, 5, 31, 18, 25] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Pambıqçı Neftçala tabela [8, 2, 1, 5, 5, 9, 7] jogos [16, 5, 1, 10, 21, 32, 16]
- tabela da RSSSF x jogos — MOİK Bakı tabela [8, 2, 1, 5, 5, 10, 7] jogos [16, 5, 2, 9, 12, 19, 17]
- rebaixados (—) diferentes da marca da Wikipédia (MOİK Bakı, Pambıqçı Neftçala)

### 1996/97

- tabela da Wikipédia x jogos — Qarabağ tabela [30, 23, 2, 5, 61, 25, 71] jogos [30, 23, 2, 5, 61, 26, 71]
- tabela da Wikipédia x jogos — Azerbaijan U-18 tabela [30, 4, 1, 25, 38, 78, 13] jogos [30, 4, 1, 25, 39, 78, 13]
- tabela da RSSSF x jogos — Qarabağ tabela [30, 23, 2, 5, 61, 25, 71] jogos [30, 23, 2, 5, 61, 26, 71]
- tabela da RSSSF x jogos — Azerbaijan U-18 tabela [30, 4, 1, 25, 38, 78, 13] jogos [30, 4, 1, 25, 39, 78, 13]
- os jogos da matriz não fecham com as tabelas publicadas em 2 clubes: a classificação final fica com os números publicados (observação na linha)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 4 posições (ex.: ['MOİK Bakı', 'Şəmkir'])
- rebaixados (Fərid Bakı, Pambıqçı Neftçala) diferentes da marca da Wikipédia (Pambıqçı Neftçala)

### 1997/98

- rebaixados como na RSSSF ("Relegated: Kur Nur, U18 and Garabagh (Barda)"); a tabela da Wikipédia marca o Xəzri Buzovna, que desistiu depois de 8 rodadas
- tabela da Wikipédia x jogos — Turan Tovuz tabela [26, 9, 4, 13, 26, 45, 31] jogos [26, 9, 4, 13, 26, 44, 31]
- tabela da Wikipédia x jogos — Xəzər Sumqayıt tabela [26, 4, 2, 20, 15, 54, 14] jogos [25, 4, 2, 19, 15, 54, 14]
- tabela da Wikipédia x jogos — Azerbaijan U-18 tabela [26, 3, 0, 23, 16, 60, 9] jogos [26, 3, 0, 23, 16, 61, 9]
- tabela da Wikipédia x jogos — ABN Bərdə tabela [26, 1, 2, 23, 10, 65, 5] jogos [25, 1, 2, 22, 10, 65, 5]
- tabela da Wikipédia x jogos — Xəzri Buzovna tabela [8, 1, 0, 7, 6, 25, 3] jogos None
- tabela da RSSSF x jogos — Turan Tovuz tabela [26, 9, 4, 13, 26, 45, 31] jogos [26, 9, 4, 13, 26, 44, 31]
- tabela da RSSSF x jogos — Xəzər Sumqayıt tabela [26, 4, 2, 20, 15, 54, 14] jogos [25, 4, 2, 19, 15, 54, 14]
- tabela da RSSSF x jogos — Azerbaijan U-18 tabela [26, 3, 0, 23, 16, 60, 9] jogos [26, 3, 0, 23, 16, 61, 9]
- tabela da RSSSF x jogos — ABN Bərdə tabela [26, 1, 2, 23, 10, 65, 5] jogos [25, 1, 2, 22, 10, 65, 5]
- tabela da RSSSF x jogos — Xəzri Buzovna tabela [8, 1, 0, 7, 6, 25, 3] jogos None
- os jogos da matriz não fecham com as tabelas publicadas em 5 clubes: a classificação final fica com os números publicados (observação na linha)
- 181 jogos para 15 clubes (esperados 186)
- Xəzri Buzovna não está na temporada seguinte, mas não caiu: desistiu depois de 8 rodadas, e a seleção sub-18 ficou com a vaga (RSSSF: "Khazri withdrew after 8 rounds; their place was taken by U18")
- rebaixados (ABN Bərdə, Azerbaijan U-18, Energetik Mingəçevir) diferentes da marca da Wikipédia (ABN Bərdə, Azerbaijan U-18, Xəzri Buzovna)

### 1998/99

- tabela da Wikipédia x jogos — Qarabağ tabela [26, 17, 3, 6, 45, 21, 54] jogos [26, 17, 3, 6, 48, 24, 54]
- tabela da Wikipédia x jogos — FK Bakı tabela [26, 16, 4, 6, 46, 20, 52] jogos [26, 17, 3, 6, 48, 19, 54]
- tabela da Wikipédia x jogos — Neftçi Bakı tabela [26, 15, 7, 4, 57, 18, 52] jogos [26, 15, 7, 4, 58, 17, 52]
- tabela da Wikipédia x jogos — Şəmkir tabela [26, 16, 2, 8, 42, 24, 50] jogos [26, 16, 2, 8, 47, 25, 50]
- tabela da Wikipédia x jogos — ANS Pivani Bakı tabela [26, 15, 5, 6, 46, 25, 50] jogos [26, 15, 5, 6, 50, 26, 50]
- tabela da Wikipédia x jogos — Turan Tovuz tabela [26, 14, 7, 5, 42, 21, 49] jogos [26, 14, 7, 5, 45, 22, 49]
- tabela da Wikipédia x jogos — Viləş Masallı tabela [26, 14, 4, 8, 39, 25, 46] jogos [26, 15, 3, 8, 42, 25, 48]
- tabela da Wikipédia x jogos — Bakılı Bakı tabela [26, 7, 7, 12, 18, 33, 28] jogos [26, 7, 7, 12, 21, 33, 28]
- tabela da RSSSF x jogos — Qarabağ tabela [26, 17, 3, 6, 45, 21, 54] jogos [26, 17, 3, 6, 48, 24, 54]
- tabela da RSSSF x jogos — FK Bakı tabela [26, 16, 4, 6, 46, 20, 52] jogos [26, 17, 3, 6, 48, 19, 54]
- tabela da RSSSF x jogos — Neftçi Bakı tabela [26, 15, 7, 4, 57, 18, 52] jogos [26, 15, 7, 4, 58, 17, 52]
- tabela da RSSSF x jogos — Şəmkir tabela [26, 16, 2, 8, 42, 24, 50] jogos [26, 16, 2, 8, 47, 25, 50]
- tabela da RSSSF x jogos — ANS Pivani Bakı tabela [26, 15, 5, 6, 46, 25, 50] jogos [26, 15, 5, 6, 50, 26, 50]
- tabela da RSSSF x jogos — Turan Tovuz tabela [26, 14, 7, 5, 42, 21, 49] jogos [26, 14, 7, 5, 45, 22, 49]
- tabela da RSSSF x jogos — Viləş Masallı tabela [26, 14, 4, 8, 39, 25, 46] jogos [26, 15, 3, 8, 42, 25, 48]
- tabela da RSSSF x jogos — Bakılı Bakı tabela [26, 7, 7, 12, 18, 33, 28] jogos [26, 7, 7, 12, 21, 33, 28]
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Qarabağ', 'FK Bakı'])
- Şahdağ Qusar não está na temporada seguinte, mas não caiu: desistiu depois do 1º turno (Wikipédia: "withdrew after the first round fixtures"); os jogos que faltavam viraram W.O.

### 1999/00

- tabela da Wikipédia x jogos — Şəmkir tabela [22, 17, 4, 1, 46, 11, 55] jogos [21, 17, 4, 0, 46, 8, 55]
- tabela da Wikipédia x jogos — Neftçi Bakı tabela [22, 13, 4, 5, 35, 17, 43] jogos [21, 13, 4, 4, 35, 14, 43]
- tabela da Wikipédia x jogos — ANS Pivani Bakı tabela [22, 10, 2, 10, 24, 28, 32] jogos [21, 10, 2, 9, 24, 25, 32]
- tabela da Wikipédia x jogos — Qarabağ tabela [22, 5, 10, 7, 21, 25, 25] jogos [21, 5, 10, 6, 21, 22, 25]
- tabela da Wikipédia x jogos — Xəzər Sumqayıt tabela [22, 7, 1, 14, 23, 34, 22] jogos [21, 7, 1, 13, 23, 31, 22]
- tabela da Wikipédia x jogos — MOİK Bakı tabela [22, 3, 3, 16, 11, 41, 12] jogos [21, 3, 3, 15, 11, 38, 12]
- tabela da RSSSF x jogos — Şəmkir tabela [22, 17, 4, 1, 46, 11, 55] jogos [21, 17, 4, 0, 46, 8, 55]
- tabela da RSSSF x jogos — Neftçi Bakı tabela [22, 13, 4, 5, 35, 17, 43] jogos [21, 13, 4, 4, 35, 14, 43]
- tabela da RSSSF x jogos — ANS Pivani Bakı tabela [22, 10, 2, 10, 24, 28, 32] jogos [21, 10, 2, 9, 24, 25, 32]
- tabela da RSSSF x jogos — Qarabağ tabela [22, 5, 10, 7, 21, 25, 25] jogos [21, 5, 10, 6, 21, 22, 25]
- tabela da RSSSF x jogos — Xəzər Sumqayıt tabela [22, 7, 1, 14, 23, 34, 22] jogos [21, 7, 1, 13, 23, 31, 22]
- tabela da RSSSF x jogos — MOİK Bakı tabela [22, 3, 3, 16, 11, 41, 12] jogos [21, 3, 3, 15, 11, 38, 12]
- os jogos da matriz não fecham com as tabelas publicadas em 6 clubes: a classificação final fica com os números publicados (observação na linha)
- 129 jogos para 12 clubes (esperados 132)
- ANS Pivani Bakı não está na temporada seguinte, mas não caiu: dissolvido por problemas financeiros (RSSSF: "ANS Pivani ceased to be due to financial problems"), o que salvou do rebaixamento o Xəzər Universiteti
- rebaixados (MOİK Bakı, Xəzər Sumqayıt) diferentes da marca da Wikipédia (MOİK Bakı)

### 2000/01

- sem campeonato válido em 2001/02 (abandonado, resultados anulados) e em 2002/03 (não houve): os rebaixados são a marca da tabela da Wikipédia, não a ausência em 2003/04
- tabela da Wikipédia x jogos — Şəmkir tabela [20, 16, 3, 1, 60, 14, 51] jogos [20, 16, 3, 1, 64, 14, 51]
- tabela da Wikipédia x jogos — Turan Tovuz tabela [20, 9, 3, 8, 42, 28, 30] jogos [20, 9, 3, 8, 42, 29, 30]
- tabela da Wikipédia x jogos — Qarabağ tabela [20, 5, 4, 11, 19, 34, 19] jogos [20, 5, 3, 12, 21, 36, 18]
- tabela da Wikipédia x jogos — Araz-Naxçıvan tabela [20, 3, 3, 14, 14, 55, 12] jogos [20, 4, 2, 14, 16, 60, 14]
- tabela da RSSSF x jogos — Şəmkir tabela [20, 16, 3, 1, 60, 14, 51] jogos [20, 16, 3, 1, 64, 14, 51]
- tabela da RSSSF x jogos — Turan Tovuz tabela [20, 9, 3, 8, 42, 28, 30] jogos [20, 9, 3, 8, 42, 29, 30]
- tabela da RSSSF x jogos — Qarabağ tabela [20, 5, 4, 11, 19, 34, 19] jogos [20, 5, 3, 12, 21, 36, 18]
- tabela da RSSSF x jogos — Araz-Naxçıvan tabela [20, 3, 3, 14, 14, 55, 12] jogos [20, 4, 2, 14, 16, 60, 14]
- os jogos da matriz não fecham com as tabelas publicadas em 4 clubes: a classificação final fica com os números publicados (observação na linha)
- Şahdağ Qusar marcado como rebaixado na Wikipédia, mas não caiu: desistiu depois da pausa de inverno; os jogos que faltavam viraram W.O. (RSSSF: "Shahdagh withdrew after the winter break")

### 2003/04

- 72 jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou play-off com a 2ª divisão), fora do pacote; ex.: Gənclərbirliyi Sumqayıt x FK Bakı (2003-05-18)
- Bakılı Bakı x Qarabağ (2003-05-25): fica Qarabağ 4-0 Bakılı Bakı (mando da matriz da Wikipédia); o ogol dá Bakılı Bakı 0-4 Qarabağ
- Neftçi Bakı x Şamaxı: o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Neftçi Bakı x Xəzər Sumqayıt: o ogol não tem o jogo; entra 7-0 pela matriz da Wikipédia, sem data
- Neftçi Bakı x Lokomotiv İmişli: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Şəmkir x Şamaxı: o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Şəmkir x Xəzər Sumqayıt: o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Şəmkir x Lokomotiv İmişli: o ogol não tem o jogo; entra 5-1 pela matriz da Wikipédia, sem data
- Qarabağ x Şamaxı: o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Qarabağ x Xəzər Sumqayıt: o ogol não tem o jogo; entra 5-2 pela matriz da Wikipédia, sem data
- Qarabağ x Lokomotiv İmişli: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Şamaxı x Neftçi Bakı: o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Şamaxı x Şəmkir: o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Şamaxı x Qarabağ: o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Şamaxı x FK Bakı: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Şamaxı x Şəfa Bakı: o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Şamaxı x Bakılı Bakı: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Şamaxı x MOİK Bakı: o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Şamaxı x Adliyyə Bakı: o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Şamaxı x Şahdağ Qusar: o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Şamaxı x Kəpəz: o ogol não tem o jogo; entra 8-0 pela matriz da Wikipédia, sem data
- Şamaxı x Xəzər Sumqayıt: o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Şamaxı x Turan Tovuz: o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Şamaxı x Lokomotiv İmişli: o ogol não tem o jogo; entra 5-0 pela matriz da Wikipédia, sem data
- FK Bakı x Şamaxı: o ogol não tem o jogo; entra 4-0 pela matriz da Wikipédia, sem data
- FK Bakı x Xəzər Sumqayıt: o ogol não tem o jogo; entra 5-1 pela matriz da Wikipédia, sem data
- FK Bakı x Lokomotiv İmişli: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Şəfa Bakı x Şamaxı: o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Şəfa Bakı x Xəzər Sumqayıt: o ogol não tem o jogo; entra 4-1 pela matriz da Wikipédia, sem data
- Şəfa Bakı x Lokomotiv İmişli: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Bakılı Bakı x Şamaxı: o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Bakılı Bakı x Xəzər Sumqayıt: o ogol não tem o jogo; entra 8-2 pela matriz da Wikipédia, sem data
- Bakılı Bakı x Lokomotiv İmişli: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- MOİK Bakı x Şamaxı: o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- MOİK Bakı x Xəzər Sumqayıt: o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- MOİK Bakı x Lokomotiv İmişli: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Adliyyə Bakı x Şamaxı: o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Adliyyə Bakı x Xəzər Sumqayıt: o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Adliyyə Bakı x Lokomotiv İmişli: o ogol não tem o jogo; entra 2-3 pela matriz da Wikipédia, sem data
- Şahdağ Qusar x Şamaxı: o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Şahdağ Qusar x Xəzər Sumqayıt: o ogol não tem o jogo; entra 4-0 pela matriz da Wikipédia, sem data
- Şahdağ Qusar x Lokomotiv İmişli: o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Kəpəz x Şamaxı: o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Kəpəz x Xəzər Sumqayıt: o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Kəpəz x Lokomotiv İmişli: o ogol não tem o jogo; entra 1-3 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x Neftçi Bakı: o ogol não tem o jogo; entra 1-3 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x Şəmkir: o ogol não tem o jogo; entra 0-7 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x Qarabağ: o ogol não tem o jogo; entra 1-6 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x Şamaxı: o ogol não tem o jogo; entra 2-3 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x FK Bakı: o ogol não tem o jogo; entra 2-0 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x Şəfa Bakı: o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x Bakılı Bakı: o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x MOİK Bakı: o ogol não tem o jogo; entra 0-5 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x Adliyyə Bakı: o ogol não tem o jogo; entra 1-6 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x Şahdağ Qusar: o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x Kəpəz: o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x Turan Tovuz: o ogol não tem o jogo; entra 5-0 pela matriz da Wikipédia, sem data
- Xəzər Sumqayıt x Lokomotiv İmişli: o ogol não tem o jogo; entra 4-1 pela matriz da Wikipédia, sem data
- Turan Tovuz x Şamaxı: o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Turan Tovuz x Xəzər Sumqayıt: o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Turan Tovuz x Lokomotiv İmişli: o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x Neftçi Bakı: o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x Şəmkir: o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x Qarabağ: o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x Şamaxı: o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x FK Bakı: o ogol não tem o jogo; entra 2-3 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x Şəfa Bakı: o ogol não tem o jogo; entra 0-5 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x Bakılı Bakı: o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x MOİK Bakı: o ogol não tem o jogo; entra 2-3 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x Adliyyə Bakı: o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x Şahdağ Qusar: o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x Kəpəz: o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x Xəzər Sumqayıt: o ogol não tem o jogo; entra 0-3 pela matriz da Wikipédia, sem data
- Lokomotiv İmişli x Turan Tovuz: o ogol não tem o jogo; entra 3-1 pela matriz da Wikipédia, sem data

### 2004/05

- Neftçi Bakı e Xəzər Lənkəran empataram em pontos no 1º lugar: o título foi decidido num jogo extra (Neftçi 2-1)
- İmişli x Bakılı Bakı (2004-08-08): fica Bakılı Bakı 0-2 İmişli (mando da matriz da Wikipédia); o ogol dá İmişli 2-0 Bakılı Bakı
- Gənclərbirliyi Sumqayıt x Bakılı Bakı (2005-05-15): fica 3-1 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- FK Bakı x Şamaxı (2005-05-15): fica 2-0 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Neftçi Bakı x Xəzər Lənkəran: ogol 2-1, 2-1; Wikipédia 2-1
- Şəfa Bakı não está na temporada seguinte, mas não caiu: desistiu na pausa de inverno por razões financeiras; os jogos que faltavam viraram 0-3 (Wikipédia: "Safa withdrew during the winter break for financial reasons")

### 2005/06

- Göyəzən Qazax x Gənclərbirliyi Sumqayıt (2005-08-13): fica Gənclərbirliyi Sumqayıt 2-0 Göyəzən Qazax (mando da matriz da Wikipédia); o ogol dá Göyəzən Qazax 0-2 Gənclərbirliyi Sumqayıt
- Xəzər Lənkəran x Qarabağ (2006-04-01): fica 2-0 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- Şahdağ Qusar x Kəpəz (2006-04-29): fica 2-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- Kəpəz x MOİK Bakı (2006-05-29): fica 5-3 pela matriz da Wikipédia; o ogol dá 5-1, que fecha pior com as tabelas

### 2006/07

- placar diferente na matriz da Wikipédia — Şamaxı x Şahdağ Qusar: ogol 2-0; Wikipédia 2-1
- İmişli não está na temporada seguinte, mas não caiu: dissolvido: a UEFA declarou o MKT-Araz extinto em 13/08/2007 (Wikipédia, 2007/08)

### 2007/08

- Neftçi Bakı x FK Bakı (2007-10-20): fica FK Bakı 5-1 Neftçi Bakı (mando e placar da matriz da Wikipédia); o ogol dá Neftçi Bakı 5-1 FK Bakı
- Simurq Zaqatala x Neftçi Bakı (2007-10-28): fica Neftçi Bakı 2-1 Simurq Zaqatala (mando da matriz da Wikipédia); o ogol dá Simurq Zaqatala 1-2 Neftçi Bakı
- Neftçi Bakı x Simurq Zaqatala (2008-04-19): fica Simurq Zaqatala 0-0 Neftçi Bakı (mando da matriz da Wikipédia); o ogol dá Neftçi Bakı 0-0 Simurq Zaqatala
- FK Bakı x Viləş Masallı (2007-09-15): fica 2-1 pela matriz da Wikipédia; o ogol dá 1-2, que fecha pior com as tabelas
- Gənclərbirliyi Sumqayıt x Xəzər Lənkəran (2007-09-23): fica 1-2 pela matriz da Wikipédia; o ogol dá 0-1, que fecha pior com as tabelas
- Simurq Zaqatala x ABN Bərdə (2008-02-23): fica 3-1 pela matriz da Wikipédia; o ogol dá 3-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — FK Bakı x Şamaxı: ogol 0-0; Wikipédia 0-1
- placar diferente na matriz da Wikipédia — Gənclərbirliyi Sumqayıt x FK Bakı: ogol 0-3; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Neftçi Bakı x Viləş Masallı: ogol 4-0; Wikipédia 4-1
- placar diferente na matriz da Wikipédia — Qarabağ x Simurq Zaqatala: ogol 2-2; Wikipédia 2-0
- placar diferente na matriz da Wikipédia — Standard Sumqayıt x Gənclərbirliyi Sumqayıt: ogol 3-2; Wikipédia 3-1
- Viləş Masallı não está na temporada seguinte, mas não caiu: desistiu de 2008/09 em 08/07/2008, por problemas financeiros e de competição (Wikipédia, 2008/09)
- 9 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Xəzər Lənkəran x Qarabağ (2007-08-26, 20:00 no ogol); Xəzər Lənkəran x Turan Tovuz (2007-09-16, 20:00 no ogol); Xəzər Lənkəran x Qəbələ (2007-09-30, 20:00 no ogol); Xəzər Lənkəran x Standard Sumqayıt (2007-10-28, 21:00 no ogol); Xəzər Lənkəran x Neftçi Bakı (2007-11-10, 22:00 no ogol); e mais 4

### 2008/09

- sem ocorrências

### 2009/10

- placar diferente na matriz da Wikipédia — Karvan Yevlax x Şüvəlan: ogol 0-1, 2-3; Wikipédia 1-3, 0-1
- tabela da RSSSF x jogos — Şamaxı tabela [10, 5, 2, 3, 11, 10, 17] jogos [20, 7, 8, 5, 22, 19, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Xəzər Lənkəran tabela [10, 3, 6, 1, 8, 4, 15] jogos [20, 6, 9, 5, 19, 14, 27] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Qarabağ tabela [10, 3, 6, 1, 6, 4, 15] jogos [20, 6, 9, 5, 16, 18, 27] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — FK Bakı tabela [10, 3, 3, 4, 8, 9, 12] jogos [20, 7, 7, 6, 19, 15, 28] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Neftçi Bakı tabela [10, 2, 5, 3, 6, 6, 11] jogos [20, 4, 11, 5, 11, 12, 23] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Qəbələ tabela [10, 1, 4, 5, 6, 12, 7] jogos [20, 4, 8, 8, 18, 27, 20] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Simurq Zaqatala tabela [10, 6, 3, 1, 16, 7, 21] jogos [20, 8, 7, 5, 21, 21, 31] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Şüvəlan tabela [10, 5, 3, 2, 14, 10, 18] jogos [20, 10, 6, 4, 27, 15, 36] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Turan Tovuz tabela [10, 4, 4, 2, 15, 11, 16] jogos [20, 7, 8, 5, 27, 22, 29] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Muğan Salyan tabela [10, 2, 4, 4, 5, 7, 10] jogos [20, 7, 6, 7, 17, 16, 27] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Standard Sumqayıt tabela [10, 2, 3, 5, 7, 13, 9] jogos [20, 7, 4, 9, 26, 23, 25] (a tabela da Wikipédia fecha com os jogos)
- tabela da RSSSF x jogos — Karvan Yevlax tabela [10, 1, 3, 6, 9, 18, 6] jogos [20, 2, 7, 11, 14, 35, 13] (a tabela da Wikipédia fecha com os jogos)

### 2010/11

- o Simurq Zaqatala, marcado como rebaixado, jogou 2011/12 no lugar do Muğan Salyan, que desistiu (Wikipédia)
- Qəbələ x Kəpəz (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Qəbələ x MOİK Bakı (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Qəbələ x Muğan Salyan (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Qəbələ x Simurq Zaqatala (grupo de rebaixamento): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Qəbələ x Turan Tovuz (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Kəpəz x Qəbələ (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Kəpəz x MOİK Bakı (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Kəpəz x Muğan Salyan (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- Kəpəz x Simurq Zaqatala (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Kəpəz x Turan Tovuz (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- MOİK Bakı x Qəbələ (grupo de rebaixamento): o ogol não tem o jogo; entra 1-1 pela matriz da Wikipédia, sem data
- MOİK Bakı x Kəpəz (grupo de rebaixamento): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- MOİK Bakı x Muğan Salyan (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- MOİK Bakı x Simurq Zaqatala (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- MOİK Bakı x Turan Tovuz (grupo de rebaixamento): o ogol não tem o jogo; entra 4-1 pela matriz da Wikipédia, sem data
- Muğan Salyan x Qəbələ (grupo de rebaixamento): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Muğan Salyan x Kəpəz (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Muğan Salyan x MOİK Bakı (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Muğan Salyan x Simurq Zaqatala (grupo de rebaixamento): o ogol não tem o jogo; entra 3-0 pela matriz da Wikipédia, sem data
- Muğan Salyan x Turan Tovuz (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Simurq Zaqatala x Qəbələ (grupo de rebaixamento): o ogol não tem o jogo; entra 0-0 pela matriz da Wikipédia, sem data
- Simurq Zaqatala x Kəpəz (grupo de rebaixamento): o ogol não tem o jogo; entra 4-3 pela matriz da Wikipédia, sem data
- Simurq Zaqatala x MOİK Bakı (grupo de rebaixamento): o ogol não tem o jogo; entra 1-2 pela matriz da Wikipédia, sem data
- Simurq Zaqatala x Muğan Salyan (grupo de rebaixamento): o ogol não tem o jogo; entra 1-3 pela matriz da Wikipédia, sem data
- Simurq Zaqatala x Turan Tovuz (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Turan Tovuz x Qəbələ (grupo de rebaixamento): o ogol não tem o jogo; entra 0-2 pela matriz da Wikipédia, sem data
- Turan Tovuz x Kəpəz (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Turan Tovuz x MOİK Bakı (grupo de rebaixamento): o ogol não tem o jogo; entra 1-0 pela matriz da Wikipédia, sem data
- Turan Tovuz x Muğan Salyan (grupo de rebaixamento): o ogol não tem o jogo; entra 0-1 pela matriz da Wikipédia, sem data
- Turan Tovuz x Simurq Zaqatala (grupo de rebaixamento): o ogol não tem o jogo; entra 2-1 pela matriz da Wikipédia, sem data
- Muğan Salyan não está na temporada seguinte, mas não caiu: desistiu de 2011/12 por falta de patrocínio e foi substituído pelo Simurq (Wikipédia, 18/07/2011)
- rebaixados (MOİK Bakı) diferentes da marca da Wikipédia (MOİK Bakı, Simurq Zaqatala)

### 2011/12

- não houve rebaixamento: nenhum clube da 2ª divisão foi admitido na Premyer Liqası (RSSSF: "no relegation as no clubs from the 2nd level were admitted"); a tabela da Wikipédia marca o Sumqayıt e o Turan Tovuz
- Neftçi Bakı x Xəzər Lənkəran (2011-11-06): fica 5-0 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- tabela da Wikipédia x jogos — FK Bakı tabela [32, 15, 5, 12, 42, 37, 50] jogos [32, 15, 5, 12, 42, 36, 50] (a tabela da RSSSF fecha com os jogos)
- rebaixados (—) diferentes da marca da Wikipédia (Sumqayıt, Turan Tovuz)

### 2012/13

- Simurq Zaqatala x Rəvan Bakı (2012-12-20): fica 3-0 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas
- placar diferente na matriz da Wikipédia — Neftçi Bakı x Sumqayıt: ogol 8-1; Wikipédia 2-1
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['Sumqayıt', 'Rəvan Bakı'])
- tabela da Wikipédia x jogos — Rəvan Bakı tabela [32, 12, 4, 16, 46, 53, 40] jogos [32, 12, 4, 16, 46, 54, 40] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Kəpəz tabela [32, 5, 4, 23, 22, 64, 19] jogos [32, 5, 4, 23, 23, 64, 19] (a tabela da RSSSF fecha com os jogos)

### 2013/14

- Simurq Zaqatala x Şamaxı (2013-11-09): fica Şamaxı 0-0 Simurq Zaqatala (mando da matriz da Wikipédia); o ogol dá Simurq Zaqatala 0-0 Şamaxı
- Şamaxı x Simurq Zaqatala (2014-02-14): fica Simurq Zaqatala 0-1 Şamaxı (mando da matriz da Wikipédia); o ogol dá Şamaxı 1-0 Simurq Zaqatala
- Sumqayıt x Neftçi Bakı (2013-09-21): fica Neftçi Bakı 0-0 Sumqayıt (mando da matriz da Wikipédia); o ogol dá Sumqayıt 0-0 Neftçi Bakı
- Neftçi Bakı x Sumqayıt (2013-11-30): fica Sumqayıt 1-2 Neftçi Bakı (mando da matriz da Wikipédia); o ogol dá Neftçi Bakı 2-1 Sumqayıt
- Şamaxı x Rəvan Bakı (2014-03-30): fica 3-0 pela matriz da Wikipédia; o ogol dá 0-0, que fecha pior com as tabelas
- tabela da Wikipédia x jogos — Qarabağ tabela [36, 21, 9, 6, 65, 21, 72] jogos [36, 21, 9, 6, 66, 21, 72] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Neftçi Bakı tabela [36, 17, 9, 10, 47, 43, 60] jogos [36, 17, 9, 10, 48, 42, 60] (a tabela da RSSSF fecha com os jogos)

### 2014/15

- Araz-Naxçıvan: o Araz-Naxçıvan desistiu da liga em 03/11/2014 (oficialmente em 17/11/2014), alegando arbitragens tendenciosas; os resultados dele foram anulados e ele saiu da tabela (Wikipédia); o ogol não tem os jogos dele, e ele fica no fim da classificação, sem números
- Sumqayıt x Qarabağ (2014-08-10): fica 3-0 pela matriz da Wikipédia; o ogol dá 0-3, que fecha pior com as tabelas
- Simurq Zaqatala não está na temporada seguinte, mas não caiu: recusou-se a disputar 2015/16 por problemas financeiros e foi substituído pelo Rəvan Bakı (Wikipédia, 21/06/2015)
- 1 jogo com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Şüvəlan x Neftçi Bakı (2015-02-24, 20:00 no ogol)

### 2015/16

- Qarabağ x Rəvan Bakı (2015-08-15): fica Rəvan Bakı 1-2 Qarabağ (mando da matriz da Wikipédia); o ogol dá Qarabağ 2-1 Rəvan Bakı
- Rəvan Bakı x Qarabağ (2015-10-28): fica Qarabağ 1-0 Rəvan Bakı (mando da matriz da Wikipédia); o ogol dá Rəvan Bakı 0-1 Qarabağ
- Rəvan Bakı x Neftçi Bakı (2016-02-05): fica Neftçi Bakı 1-1 Rəvan Bakı (mando da matriz da Wikipédia); o ogol dá Rəvan Bakı 1-1 Neftçi Bakı
- Qəbələ x Neftçi Bakı (2016-05-04): fica 2-2 pela matriz da Wikipédia; o ogol dá 1-1, que fecha pior com as tabelas
- Rəvan Bakı não está na temporada seguinte, mas não caiu: teve a licença para 2016/17 negada, e nenhum clube da 2ª divisão ficou com a vaga (Wikipédia, 13/06/2016)

### 2016/17

- Zirə x Neftçi Bakı (2017-04-23): fica 3-0, decidido fora de campo (nota da matriz da Wikipédia); o ogol dá 2-2
- Qarabağ x Şamaxı (2016-08-07): fica Şamaxı 2-1 Qarabağ (mando da matriz da Wikipédia); o ogol dá Qarabağ 1-2 Şamaxı

### 2017/18

- Kəpəz x Şamaxı (2017-09-09): fica Şamaxı 3-2 Kəpəz (mando da matriz da Wikipédia); o ogol dá Kəpəz 2-3 Şamaxı
- Şamaxı x Kəpəz (2018-04-07): fica Kəpəz 1-1 Şamaxı (mando da matriz da Wikipédia); o ogol dá Şamaxı 1-1 Kəpəz
- Şamaxı x Neftçi Bakı (2018-03-10): fica Neftçi Bakı 3-2 Şamaxı (mando da matriz da Wikipédia); o ogol dá Şamaxı 2-3 Neftçi Bakı
- Qəbələ x Kəpəz (2017-11-25): fica Kəpəz 1-6 Qəbələ (mando da matriz da Wikipédia); o ogol dá Qəbələ 6-1 Kəpəz

### 2018/19

- Qəbələ x Zirə: data corrigida para 2018-12-03 (o ogol dá "SUSP" sem placar em 19/04/2019 (o dia do jogo da 25ª rodada entre os dois); data e placar da RSSSF (13ª rodada, 0-0), placar igual ao da matriz da Wikipédia)
- Səbail x Zirə (2018-09-15): fica 3-0 pela matriz da Wikipédia; o ogol dá 1-1, que fecha pior com as tabelas
- Qarabağ x Səbail (2018-10-20): fica 0-3 pela matriz da Wikipédia; o ogol dá 1-0, que fecha pior com as tabelas

### 2019/20

- Qarabağ x Qəbələ (2020-06-21, rodada 21): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Sabah Bakı x Şamaxı (2020-06-21, rodada 21): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Sumqayıt x Səbail (2020-06-21, rodada 21): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Zirə x Neftçi Bakı (2020-06-21, rodada 21): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Səbail x Şamaxı (2020-06-26, rodada 22): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Zirə x Sumqayıt (2020-06-26, rodada 22): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Qəbələ x Sabah Bakı (2020-06-26, rodada 22): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Neftçi Bakı x Qarabağ (2020-06-26, rodada 22): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Qarabağ x Zirə (2020-06-30, rodada 23): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Sabah Bakı x Sumqayıt (2020-06-30, rodada 23): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Qəbələ x Səbail (2020-06-30, rodada 23): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Şamaxı x Neftçi Bakı (2020-06-30, rodada 23): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Neftçi Bakı x Qəbələ (2020-07-05, rodada 24): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Səbail x Sabah Bakı (2020-07-05, rodada 24): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Sumqayıt x Qarabağ (2020-07-05, rodada 24): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Zirə x Şamaxı (2020-07-05, rodada 24): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Şamaxı x Sumqayıt (2020-07-09, rodada 25): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Sabah Bakı x Qarabağ (2020-07-09, rodada 25): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Qəbələ x Zirə (2020-07-09, rodada 25): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Səbail x Neftçi Bakı (2020-07-09, rodada 25): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Sumqayıt x Qəbələ (2020-07-17, rodada 26): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Zirə x Səbail (2020-07-17, rodada 26): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Qarabağ x Şamaxı (2020-07-17, rodada 26): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Sabah Bakı x Neftçi Bakı (2020-07-17, rodada 26): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Qəbələ x Qarabağ (2020-07-25, rodada 27): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Şamaxı x Sabah Bakı (2020-07-25, rodada 27): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Neftçi Bakı x Zirə (2020-07-25, rodada 27): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Səbail x Sumqayıt (2020-07-25, rodada 27): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Şamaxı x Qəbələ (2020-07-29, rodada 28): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Qarabağ x Səbail (2020-07-29, rodada 28): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Sabah Bakı x Zirə (2020-07-29, rodada 28): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote
- Sumqayıt x Neftçi Bakı (2020-07-29, rodada 28): "ANU" no ogol, sem o jogo na matriz da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote

### 2020/21

- placar diferente na matriz da Wikipédia — Qəbələ x Şamaxı: ogol 0-0, 2-0; Wikipédia 0-0, 2-1

### 2021/22

- Qəbələ x Zirə (2022-03-14): SUSP no ogol; fica 0-0 pela matriz da Wikipédia
- Neftçi Bakı x Zirə (2022-04-03): fica Zirə 1-1 Neftçi Bakı (mando da matriz da Wikipédia); o ogol dá Neftçi Bakı 1-1 Zirə
- Zirə x Neftçi Bakı (2022-05-15): fica Neftçi Bakı 0-1 Zirə (mando da matriz da Wikipédia); o ogol dá Zirə 1-0 Neftçi Bakı

### 2022/23

- sem ocorrências

### 2023/24

- 14 jogos com a hora da fonte depois da meia-noite na hora local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: Araz-Naxçıvan x Neftçi Bakı (2023-09-14, 19:00 no ogol); Kəpəz x Səbail (2023-09-14, 19:00 no ogol); Turan Tovuz x Qəbələ (2023-09-14, 19:00 no ogol); Neftçi Bakı x Sumqayıt (2023-11-09, 20:00 no ogol); Turan Tovuz x Sabah Bakı (2023-11-09, 20:00 no ogol); e mais 9

### 2024/25

- sem ocorrências

### 2025/26

- Qarabağ x Kəpəz: data corrigida para 2025-10-04 (o ogol dá 20/03/2026 (o dia do jogo da 25ª rodada entre os dois); data da RSSSF (7ª rodada))
- İmişli x Sumqayıt (2025-09-13): fica 0-3 (resultado técnico, 0-3; o placar de campo, 1-0, foi anulado (RSSSF: "Technical result. Original score (1-0) canceled"); as tabelas da Wikipédia e da RSSSF contam o 0-3, e a matriz da Wikipédia ainda dá o 1-0)

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_aze.py` (identidade 1, Guilherme, 16/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 16/12/2026. Şamaxı = Xəzər Universiteti, İnter Bakı e Keşla; FK Bakı = Dinamo Bakı; Kəpəz com o FK Gəncə; Şüvəlan = Olimpik e AZAL; İmişli = MKT-Araz; separados o Xəzər Sumqayıt (até 2003/04) e o Sumqayıt (desde 2011). A seleção sub-18 jogou a liga em 1996/97 e 1997/98.
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`; o código "Araz FK" do ogol é o MKT-Araz até 2006/07 e o Araz-Naxçıvan desde 2014/15).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época, nas entradas `epoca:`.

## O que não deu para coletar

- **Datas de 1992 a 2000/01:** o ogol não tem os jogos (só os de 1993, as fichas da Wikipédia); a RSSSF dá as datas de algumas rodadas, não de todas.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga. A RSSSF traz os autores nas páginas das temporadas recentes (fonte possível para depois).
