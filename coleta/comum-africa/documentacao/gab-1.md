# Campeonato Gabonês (`gab-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/gab-1/pacote/`, do código `coleta/gab-1/` e do relatório `docs/coleta/gab-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 47, de 1977/78 a 2026; 7 sem jogos.
- **Jogos:** 3588 (3516 com placar); **gols:** 8317; **gols com autor:** 79 (1%); **cartões:** 0.
- **Clubes:** 67; **artilheiros:** 5 edições com artilheiro (6 linhas, com empates).
- **Classificação final:** 47 edições; **tabelas publicadas guardadas para conferência:** 488 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional do Gabão (Championnat National, Championnat National Professionnel, National Foot 1) de 1977/78 a 2026, como a lista de campeões da RSSSF: 47 edições, 44 com campeão (1997, 2020 e 2022/23 abandonadas, sem campeão). A era regional do Championnat de l'Estuaire (1966/67 a 1976/77) fica de fora. De 1977/78 a 1983/84, a fase final entre os campeões provinciais.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Gabão (gab-1): de 1977/78 a 2026, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o Championnat National desde a primeira edição jogada (1977/78), como a parte
"Championnat National" da lista da RSSSF (tablesg/gabchamp.html, "Number of Titles (since 1977; 44)"): 47 edições, 44
com campeão e três sem (1997, 2020 e 2022/23, abandonadas). Decisões do Guilherme (23/12, opção A em todas):
- a era regional do "Championnat de l'Estuaire" (1966/67 a 1976/77, a liga da província de Libreville) fica de fora, e o
  torneio nacional de 1976/77, anunciado e nunca jogado ("cancelled"), também;
- 1997 (liga abandonada após 9 rodadas) entra sem campeão, com a ordem dos três primeiros na interrupção (as Wikipédias
  dão o FC 105); 1999, 2000 e 2004, interrompidas, entram com o campeão que a RSSSF e a federação deram;
- 2003: o US Bitam campeão (o título primeiro foi negado por corrupção e depois dado sob pressão da CAF);
- os rótulos das temporadas são os da RSSSF (duas metades de 1977/78 a 1991/92, ano civil de 1993 a 2006, duas metades de
  2006/07 a 2013/14, depois 2015, 2015/16, 2016/17, 2018, 2019, 2020, 2022, 2022/23, 2024/25 e 2026);
- de 1977/78 a 1983/84 (torneio entre os campeões provinciais), só a fase final nacional, sem as ligas provinciais;
- os resultados anulados seguem a tabela oficial (1996: 6 clubes desclassificados; 2016/17: o 2º turno do Port-Gentil FC).
Ficam de fora as copas, a supercopa, a 2ª divisão, as ligas regionais e os play-offs de acesso contra os clubes da 2ª
divisão (como o play-off de acesso da moz-1), 2021 e 2023/24 ("not held") e a 2026/27, em andamento.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (gab78 ... gab99, gab00 ... gab09, gab2010 ...
gab2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão
("Championnat National", "Championnat National de D1", "Championnat National Professionnel", "Gabon Oil National Foot
1", "LINAF National Foot 1"); linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Liga do Gabão") tem os
jogos de 2013/14, 2016/17, 2017/18 (= 2018), 2018/19 (= 2019), 2019/20 (= 2020), 2021/22 (= 2022), 2024/25 e 2025/26
(= 2026): 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 47, de 1977/78 a 2026, como a parte "Championnat National" da lista de campeões da RSSSF (`gabchamp.html`, "Number of Titles (since 1977; 44)"): 44 com campeão e 3 sem (1997, 2020 e 2022/23, abandonadas). Temporadas com os rótulos da RSSSF: duas metades de 1977/78 a 1991/92, ano civil de 1993 a 2006, duas metades de 2006/07 a 2013/14, depois 2015, 2015/16, 2016/17, 2018, 2019, 2020, 2022, 2022/23, 2024/25 e 2026. Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12.

**Fontes:** RSSSF (lista de campeões, com o vice só nas finais de 1978/79 a 1981/82; as páginas de temporada: a fase final de 1977/78 a 1983/84, só a tabela ou parte dos jogos de 1984/85 a 2000, a temporada quase inteira de 2001 em diante, com lacunas); ogol (Liga do Gabão: os jogos de 2013/14 em diante, com falhas, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; a lista de artilheiros; as tabelas dos artigos de temporada, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/gab-1/clubes_gab.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1991/92; 3-2-1-0 em 1993 e 1994, com os empates decididos nos pênaltis; 3 depois). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 25.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2001, 2002, 2006.
- **Edições sem tabela para conferir** (19): 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2009/10, 2010/11, 2011/12.
- **Edições com menos jogos que o esperado:** 2001 (238 de 240), 2002 (184 de 185).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 3 | 40 | 100% | 0% | 25% | 0% | 0% | 0% | 4% | 0.0 |
| 1980s | 10 | 130 | 86% | 0% | 60% | 0% | 0% | 0% | 1% | 0.0 |
| 1990s | 9 | 185 | 92% | 0% | 90% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 11 | 1597 | 98% | 0% | 100% | 0% | 0% | 0% | 2% | 0.0 |
| 2010s | 9 | 1054 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 582 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1977/78: 5 clubes
- 1978/79 a 1979/80: 8 clubes
- 1980/81 a 1981/82: 10 clubes
- 1982/83 a 1983/84: 4 clubes
- 1984/85 a 1986/87: 10 clubes
- 1987/88 a 1988/89: 12 clubes
- 1989/90: 11 clubes
- 1990/91: 9 clubes
- 1991/92: 8 clubes
- 1993: 7 clubes
- 1994: 8 clubes
- 1995: 10 clubes
- 1996: 6 clubes
- 1997: 5 clubes
- 1998 a 2000: 15 clubes
- 2001: 16 clubes
- 2002: 14 clubes
- 2003 a 2004: 12 clubes
- 2005 a 2006: 14 clubes
- 2006/07: 13 clubes
- 2007/08 a 2008/09: 12 clubes
- 2009/10 a 2013/14: 14 clubes
- 2015: 13 clubes
- 2015/16 a 2022/23: 14 clubes
- 2024/25: 13 clubes
- 2026: 14 clubes

**Pontos por vitória:**

- 1977/78 a 1991/92: 2
- 1993 a 2026: 3

**Nome oficial:**

- 1977/78 a 1982/83: Championnat National
- 1983/84: Championnat National Expérimental
- 1984/85 a 2011/12: Championnat National
- 2012/13 a 2018: Championnat National Professionnel
- 2019 a 2020: Gabon Oil National Foot 1
- 2022 a 2026: LINAF National Foot 1

**Formato** (fases na ordem, do edicoes.csv):

- 1977/78: pontos corridos
- 1978/79 a 1981/82: 2 grupos + mata-mata
- 1982/83 a 1983/84: pontos corridos
- 1984/85 a 1986/87: sem jogos (só a tabela final)
- 1987/88 a 1988/89: jogos incompletos (só as rodadas que a página traz)
- 1989/90 a 1990/91: sem jogos (só a classificação incompleta)
- 1991/92: jogos incompletos (só as rodadas 8 e 9)
- 1993 a 1996: jogos incompletos (só os resultados que a página traz)
- 1997: temporada não terminada (só a 1ª rodada)
- 1998 a 2000: jogos incompletos (só os resultados que a página traz)
- 2001 a 2004: pontos corridos
- 2005: 2 grupos + fase final
- 2006 a 2008/09: pontos corridos
- 2009/10: jogos incompletos (a página não traz o placar de 26 jogos das rodadas 14 a 20)
- 2010/11: sem jogos (só a classificação incompleta)
- 2011/12: sem jogos (só a tabela final)
- 2012/13 a 2016/17: pontos corridos
- 2018: pontos corridos + jogos de classificação + mata-mata
- 2019: 4 grupos + fase final
- 2020: temporada não terminada
- 2022: 2 grupos + fase final
- 2022/23: temporada não terminada
- 2024/25 a 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1978/79: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1979/80: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1980/81: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1981/82: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2018: Primeira fase (liga); Jogos de classificação (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Primeira fase (grupos, 4 grupos); Fase final (liga)
- 2022: Primeira fase (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 47 edições

**Observações das edições:**

- 1977/78: torneio nacional entre os campeões provinciais, em Libreville (só a fase final)
- 1978/79: torneio nacional entre os campeões provinciais, em Libreville (só a fase final)
- 1979/80: torneio nacional entre os campeões provinciais, em Libreville (só a fase final)
- 1980/81: torneio nacional entre os campeões provinciais, em Libreville (só a fase final)
- 1981/82: torneio nacional entre os campeões provinciais, em Libreville (só a fase final)
- 1982/83: torneio nacional entre os campeões provinciais, em Libreville (só a fase final)
- 1983/84: só a fase final; a 1ª fase por zonas (a Zona A, ganha pelo AS Sogara, com o USM em 2º, e as zonas B e C, ganhas pelo USO e pelo ENSP) fica de fora: a página só traz o topo da Zona A; torneio nacional entre os campeões provinciais, em Libreville (só a fase final)
- 1984/85: a página só traz a tabela de 10 de junho ("Table (Jun 10)"), com a Ndella Energie e o CSB com 17 jogos e o Sogara com 16; o CSB perdeu jogos no tribunal (jogador irregular)
- 1988/89: o play-off do rebaixamento (Mangasport, 11º, x Mach 2, vice da 2ª divisão: 5-0 e 2-2) fica de fora, como a 2ª divisão; os dois ficaram onde estavam
- 1989/90: a página só traz a tabela final sem os gols, com 11 dos 12 clubes ("Vautour Club (Mangoungou) apparently were excluded"); sem rebaixamento nem acesso
- 1990/91: a página só traz a tabela final sem os gols, com 9 dos 11 clubes ("unclear whether Mangasport and AS Douanes were excluded")
- 1991/92: a página só traz as rodadas 8 e 9 e os quatro primeiros da tabela final, com pontos de bônus (o Sogara 6, o Shellsport 9, o Pétrosport 8 e o Delta 4); o CSB caiu
- 1993: pontos 3-2-1-0 ("points 3-2(win pen)-1-0"): 3 pela vitória, 2 pelo empate com vitória nos pênaltis, 1 pelo empate com derrota nos pênaltis; a tabela final da página só traz os pontos; sem rebaixamento
- 1994: pontos 3-2-1-0 ("points 3-2(win pen)-1-0"): 3 pela vitória, 2 pelo empate com vitória nos pênaltis, 1 pelo empate com derrota nos pênaltis; a tabela final da página só traz os pontos; o Sogara foi excluído da liga de 1995 por irregularidades financeiras ("AS Sogara ... were excluded from 1995 league due to financial irregularities")
- 1995: a tabela final da página só traz os pontos
- 1996: 6 clubes desclassificados com três W.O. e todos os resultados anulados (Aigles Verts, Anges ABC, Ndzimba FC, Stade d'Akébé, USM e Wongosport): a tabela é a dos 5 que ficaram, com 2 dos 20 jogos na página
- 1997: liga de 5 clubes abandonada após 9 rodadas ("League ... abandoned after 9 rounds of matches"; a lista da RSSSF: "championship abandoned"): sem campeão; a ordem dos três primeiros na interrupção é a da página (ela definiu as vagas na CAF)
- 1998: a página só traz parte dos jogos (rodadas 6, 7, 9, 11, 12, 13, 15 a 17 e um jogo da 27ª) e o 1º e o 2º da tabela final (FC 105 e Ndzimba FC); o Anges ABC e o Mbilinga caíram ("probably as punishment")
- 1999: liga interrompida em setembro por falta de dinheiro; o Pétrosport, 1º, não continuou ("Champions, because Petrosport dns") e o título foi para o FC 105, 2º; a classificação é a tabela na interrupção, com o campeão em cima
- 2000: liga parada no meio, em 11 de julho, por decisão do ministro dos Esportes; o Mangasport, 1º, ficou com o título ("Mangasport were awarded the 2000 title"); a tabela da página (14 rodadas) só traz o saldo de gols; o AS Scolaire, rebaixado, foi readmitido ("later readmitted after renewed government interference")
- 2001: temporada de novembro de 2000 a 2001; a classificação é a tabela do jornal ("Table given by paper"); a RSSSF dá também a tabela dos resultados conhecidos e deduzidos ("Table based on known and inferred results")
- 2010/11: a página só traz a tabela final com o saldo de gols ("Reported Final Table") e a tabela com nove jogos por fazer; duas derrotas a mais que vitórias ("presumably one match awarded loss to both clubs")
- 2020: liga parada pela Covid-19 e abandonada em 9 de julho ("league suspended due to Covid-19 pandemic and abandoned on Jul 9"), na 1ª fase em dois grupos; a fase final não foi jogada: sem campeão; a classificação são as tabelas dos grupos na interrupção
- 2022/23: liga suspensa em 13 de maio de 2023 ("league suspended as of May 13"; a lista da RSSSF: "championship abandoned"): sem campeão; a classificação é a tabela na suspensão

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Mangasport: 11
- FC 105: 10
- AS Sogara: 6
- O'Mbilia Nzami: 4
- US Bitam: 3
- CF Mounana: 3
- Stade Mandji: 2
- Anges ABC: 1
- JAC: 1
- Mbilinga FC: 1
- Missile FC: 1
- Cercle Mbéri Sportif: 1
- Sem campeão: 1997, 2020, 2022/23

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1977/78 | FC 105 | Pétrosport |
| 1978/79 | Anges ABC | O'Mbilia Nzami |
| 1979/80 | O'Mbilia Nzami | FC 105 |
| 1980/81 | O'Mbilia Nzami | FC 105 |
| 1981/82 | FC 105 | CAP Owendo |
| 1982/83 | FC 105 | CAP Owendo |
| 1983/84 | AS Sogara | O'Mbilia Nzami |
| 1984/85 | FC 105 | AS Sogara |
| 1985/86 | FC 105 | O'Mbilia Nzami |
| 1986/87 | FC 105 | AS Sogara |
| 1987/88 | O'Mbilia Nzami | JAC |
| 1988/89 | AS Sogara | O'Mbilia Nzami |
| 1989/90 | JAC | Delta Téléstar |
| 1990/91 | AS Sogara | FC 105 |
| 1991/92 | AS Sogara | Mbilinga FC |
| 1993 | AS Sogara | Mbilinga FC |
| 1994 | AS Sogara | Mbilinga FC |
| 1995 | Mangasport | Mbilinga FC |
| 1996 | Mbilinga FC | FC 105 |
| 1997 | — | — |
| 1998 | FC 105 | Ndzimba FC |
| 1999 | FC 105 | Pétrosport |
| 2000 | Mangasport | AO Evizo |
| 2001 | FC 105 | Mangasport |
| 2002 | O'Mbilia Nzami | FC 105 |
| 2003 | US Bitam | FC 105 |
| 2004 | Mangasport | Delta Téléstar |
| 2005 | Mangasport | US Bitam |
| 2006 | Mangasport | FC 105 |
| 2006/07 | FC 105 | Mangasport |
| 2007/08 | Mangasport | US Bitam |
| 2008/09 | Stade Mandji | Sogéa FC |
| 2009/10 | US Bitam | Mangasport |
| 2010/11 | Missile FC | Mangasport |
| 2011/12 | CF Mounana | US Bitam |
| 2012/13 | US Bitam | CF Mounana |
| 2013/14 | Mangasport | CF Mounana |
| 2015 | Mangasport | Missile FC |
| 2015/16 | CF Mounana | Mangasport |
| 2016/17 | CF Mounana | Mangasport |
| 2018 | Mangasport | Cercle Mbéri Sportif |
| 2019 | Cercle Mbéri Sportif | AS Pélican |
| 2020 | — | — |
| 2022 | Stade Mandji | Mangasport |
| 2022/23 | — | — |
| 2024/25 | Mangasport | FC 105 |
| 2026 | Mangasport | Stade Mandji |

**Rebaixados marcados na classificação:** 48 em 26 edições (só onde a tabela publicada marca a queda); quem mais caiu: O'Mbilia Nzami (3), Delta Téléstar (3), Nguen'Asuku FC (3), JS Libreville (2), AS Scolaire (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1988/89: CSB -1
- 1991/92: AS Sogara +6
- 1991/92: Mbilinga FC +7
- 1991/92: Pétrosport +6
- 1991/92: Delta Téléstar +2
- 1999: O'Mbilia Nzami +1
- 1999: Ndzimba FC -1
- 2006/07: US Bitam -5
- 2008/09: Delta Téléstar -6
- 2010/11: Mangasport -1
- 2010/11: US Oyem -2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/gab-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 8)

- **gab93 · 132:** «(Libreville)15» → «(Libreville)  15»: os pontos colados no nome ("(Libreville)15")
- **gab99 · 28:** «24   5  3 17» → «25   5  3 17»: jogos digitados errados na tabela (5 + 3 + 17 = 25, não 24; a nota "2 more wins than losses" conta as 17 derrotas)
- **gab99 · 214:** «24   5  3 17» → «25   5  3 17»: jogos digitados errados na tabela (5 + 3 + 17 = 25, não 24; a nota "2 more wins than losses" conta as 17 derrotas)
- **gab2017 · 34:** «-.Port-Gentil FC» → «14.Port-Gentil FC»: o clube excluído vem sem posição ("-."); fica em 14º, no fim da tabela, como na página
- **gab2017 · 371:** «-.Port-Gentil FC» → «14.Port-Gentil FC»: o clube excluído vem sem posição ("-."); fica em 14º, no fim da tabela, como na página
- **gab01 · 32:** «30  9  8 12 43-44» → «30  9  8 13 43-44»: derrotas digitadas erradas na tabela do jornal (9 + 8 + 12 = 29 jogos, não 30; a tabela da RSSSF dos jogos conhecidos: 9 8 13)
- **gab01 · 503:** «30  9  8 12 43-44» → «30  9  8 13 43-44»: derrotas digitadas erradas na tabela do jornal (9 + 8 + 12 = 29 jogos, não 30; a tabela da RSSSF dos jogos conhecidos: 9 8 13)
- **gab01 · 208:** «unk Pétrosport        [table suggests awarded 0-2 against both]» → «awd Pétrosport        [awarded 0-2 against both; table suggests]»: resultado desconhecido ("unk"): a RSSSF deduz da tabela a derrota dada aos dois ("table suggests awarded 0-2 against both")

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 9)

- **2008/09 · gab09:127:** [oficial = (0, 3)] derrota de 0-3 dada pela LINAF em 24/02/2009 (jogador estrangeiro irregular); a FEGAFOOT revogou em 12/05, mas a LINAF não reconheceu ("award of 0-3 revoked"): a tabela final da LINAF, a da lista de campeões (Stade Mandji campeão), conta a derrota
- **2008/09 · gab09:133:** [oficial = (0, 3)] derrota de 0-3 dada pela LINAF em 24/02/2009 (jogador estrangeiro irregular); a FEGAFOOT revogou em 12/05, mas a LINAF não reconheceu ("award of 0-3 revoked"): a tabela final da LINAF, a da lista de campeões (Stade Mandji campeão), conta a derrota
- **2008/09 · gab09:146:** [oficial = (3, 0)] derrota de 0-3 dada pela LINAF em 24/02/2009 (jogador estrangeiro irregular); a FEGAFOOT revogou em 12/05, mas a LINAF não reconheceu ("award of 0-3 revoked"): a tabela final da LINAF, a da lista de campeões (Stade Mandji campeão), conta a derrota
- **2008/09 · gab09:158:** [oficial = (3, 0)] derrota de 0-3 dada pela LINAF em 24/02/2009 (jogador estrangeiro irregular); a FEGAFOOT revogou em 12/05, mas a LINAF não reconheceu ("award of 0-3 revoked"): a tabela final da LINAF, a da lista de campeões (Stade Mandji campeão), conta a derrota
- **2008/09 · gab09:175:** [oficial = (3, 0)] derrota de 0-3 dada pela LINAF em 24/02/2009 (jogador estrangeiro irregular); a FEGAFOOT revogou em 12/05, mas a LINAF não reconheceu ("award of 0-3 revoked"): a tabela final da LINAF, a da lista de campeões (Stade Mandji campeão), conta a derrota
- **2005 · gab05:165:** [anulado] jogo mandado repetir ("match to replay"); vale a repetição, 2-3 (a tabela do grupo conta 12 jogos de cada clube)
- **2002 · gab02:72:** [oficial = None] vitória de 3-0 dada ao USM e depois revogada ("temporarily awarded 0-3, revoked"): vale o 0-0 de campo, como na tabela
- **2006 · gab06:299:** [decidido fora de campo] W.O. do Munadji 76 ("awarded 3-0; Munadji 76 dns"): a tabela conta a vitória de 3-0 do Franceville
- **2016/17 · gab2017:278:** [anulado] W.O. do 2º turno do Port-Gentil FC, anulado com a exclusão do clube ("annulled"; a tabela final não o conta)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2008/09 · gab09:323:** tabela da FEGAFOOT, invalidada ("Final Table (FEGAFOOT - invalidated)"), sem as derrotas dadas ao Mangasport: fecha com os placares de campo

### Divergências entre fontes já explicadas (`EXPLICACOES`, 13)

- **1977/78:** Artilheiros: a RSSSF dá dois, com 5 gols (Tapoyo, do FC 105, e Endeng, do Sogara); a lista da Wikipédia en junta os dois num jogador só ("Tapoyo Endeng"): fica sem artilheiro (só os de duas fontes, COD1-009).
- **1991/92:** Os pontos de bônus da página não fecham com as vitórias e os empates (o Shellsport, com 13 vitórias e 5 empates, tem 38 pontos e "9 bonus points"): ficam os pontos da página, com a diferença no ajuste.
- **1997:** As Wikipédias (en, fr e pt) dão o FC 105 campeão (a fr e a pt contam 11 títulos do FC 105); a lista da RSSSF diz "championship abandoned" e não conta o título: sem campeão (decisão do Guilherme, 23/12, opção A).
- **1999:** O Pétrosport, 1º na interrupção, fica em 2º: o título foi para o FC 105 ("Champions, because Petrosport dns"; a lista da RSSSF e a Wikipédia dão o FC 105). Na tabela da página, o USM tem 1 ponto a mais e o Ndzimba FC 1 a menos que as vitórias e os empates (ficam no ajuste).
- **2001:** A tabela do jornal (a classificação) não fecha com os jogos da página em 10 clubes, quase todos por 1 a 5 gols, e nem consigo mesma ("2 more wins than losses; 6 more goals scored than conceded"). A tabela da RSSSF dos resultados conhecidos e deduzidos fecha com os jogos menos em 4 clubes: o Pétrosport e o USM (ela não conta a derrota dada aos dois no jogo entre eles, que a própria página deduz da tabela: "table suggests awarded 0-2 against both"), o AS Scolaire (1 gol pró e 1 contra) e o Stade Mbombey (3 gols contra). Sem terceira fonte para os placares.
- **2002:** Divergências que ficam (sem terceira fonte): a tabela conta um jogo a mais do US Bitam (derrota por 1-2) e do JS Libreville (vitória por 2-1), o 2º jogo entre os dois, que a página não traz (só o 1-1 da rodada 4); o AO Evizo e o Aigles de Bélinga têm 2 gols pró e 2 contra de diferença cada um, em jogos diferentes.
- **2003:** O título primeiro não foi dado (o Bitam ganharia no saldo de gols): o jogo US Bitam x JS Libreville de 13/9 foi comprado, e dirigentes do FC 105 tentaram subornar o árbitro do jogo com o TP Akwembé; "following pressure of CAF, the title was awarded to US Bitam after all". Fica o US Bitam campeão (decisão do Guilherme, 23/12, opção A; a lista da RSSSF e a Wikipédia também).
- **2004:** Liga parada depois da 15ª rodada para começar mais cedo a temporada seguinte ("championship stopped after 15th round, in order to have the 2004/05 championship started earlier"); o Mangasport, 1º, ficou com o título.
- **2006:** Divergências que ficam (sem terceira fonte): a página traz um jogo a mais do Stade Mandji (as derrotas por 0-1 para o Delta Téléstar e para o US Oyem) e um a menos do Sogéa FC (os dois jogos com o Wongosport vêm sem resultado, "---") do que a tabela conta; a diferença dos dois é uma derrota por 0-1.
- **2016/17:** O ogol traz 38 jogos, de fevereiro a julho de 2017, com a data 4 a 18 dias diferente da RSSSF (rodadas inteiras deslocadas); fica a da RSSSF. Os jogos são casados pelo par de clubes com o mesmo mando, que só se repete uma vez na temporada.
- **2024/25:** O ogol traz 3 placares diferentes da RSSSF (Stade Mandji x US Bitam: 2-0, a RSSSF 3-1; Bouenguidi x Vautour Club e US Bitam x AS Pélican: 0-0, a RSSSF 0-1 e 1-0); fica o da RSSSF, com que a tabela final fecha.
- **2019:** O ogol dá 1-9 no Stade Mandji x US Bitam de 25/5 (a RSSSF: 1-0; a tabela da fase final fecha com o 1-0).
- **2026:** O ogol junta o Oyem AC e o US Oyem num clube só ("US Oyem", com o mesmo código, 54239, nos jogos dos dois): os jogos do Oyem AC casam pelo outro nome (outras_fontes.OUTRO_NOME). Na última rodada (4/7) o ogol traz 4 placares diferentes da RSSSF (três 0-0 e um 1-1); fica o da RSSSF, com que a tabela final fecha.

### Identidade dos clubes

Regras em `coleta/gab-1/clubes_gab.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Gabão: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF ("FC 105", "Mangasport", "Stade Mandji", "O'Mbilia Nzami").
- Os que mudaram de nome são um só, pelas notas da lista de campeões da RSSSF (gabchamp.html) e das páginas de
  temporada:
  FC 105 = ASMO / AS Militaire Omnisports = Football Canon 105 ("Army club FC 105 were temporarily known as ASMO"; "On
  this season FC 105 plays under name of ASMO", 1989/90 a 1993); JAC = AS OPRAG ("At the end of the season AS OPRAG
  changed name to Jeunesse Athletic Club", 1987/88; a lista: "JAC ... were also known at times as AS Douanes and AS
  Oprag"); Mbilinga FC = Shellsport FC = Shell FC ("Mbilinga was the team of the Shell Oil Company and were known as
  Shell FC until 1992"; 1991/92: "Shellsport Mbilinga FC"; 1993: "Shellsport desappeared from it name"); O'Mbilia Nzami =
  USM ("USM (Union Sportive Mbila Nzambi), now known as OM (O'Mbilia Nzami)"); Delta Téléstar = Delta Sports FC = Delta
  FC = AS OPT ("AS OPT (aka Delta FC)", 1986/87; "Promoted: Delta FC (sponsored by Gabon Télécom)", 2003; "Delta
  Téléstar Gabon Télécom FC is the team from Société Gabonaise des Télécommunications", 2006) = En Avant Estuaire FC
  ("Téléstar were supposedly forcibly relegated by FIFA decision but reappeared 2009/10 as En Avant Estuaire FC",
  2008/09); Stade Mandji = Royal FC ("On Jan 20 Royal FC changed name to Stade Mandji", 2005); Sogéa FC = Faucons FC
  ("Sogéa FC renamed Faucons FC", 2013/14); AS Pélican = Lambaréné AC ("AS Pélican were renamed Lambaréné AC",
  2022/23); JS Libreville = Ndella Energie ("Jeunesse Sportive de Libreville is the new name of promoted Ndella
  Energie", 2002); Vautour Club Mangoungou = V. Club = Vautour Club (Libreville) (o mesmo nome, da mesma cidade: Mangoungou é
  um bairro de Libreville).
- Separados (sem nota que os ligue): o AS Douanes de 1989/90 e 1990/91 e o JAC (os dois jogam a liga de 1989/90 e a de
  1990/91); o ASCM (AS des Commerçants de Mounana, de Moanda, 2007/08 a 2008/09) e o CF Mounana (Centre de Formation de
  Mounana, de Libreville, na 2ª divisão em 2007/08 e na 1ª de 2009/10 em diante); o Stade Mandji e o Olympique de Mandji
  (2015 a 2018); o POG FC (2013/14 e 2015) e o Port-Gentil FC (2016/17); o US Oyem e o Oyem AC (2018 em diante); o
  Royal FC de 2005 (o Stade Mandji) e o Royal SC de Mouila (2010/11); o Franceville FC (2006/07) e os outros clubes de
  Franceville.
- Nomes curtos que dependem do ano: "Delta" é o Delta Téléstar; "Oyem" sozinho (2012/13 a 2015) é o US Oyem; "OM"
  (2012/13) é o O'Mbilia Nzami; "Royal" (2005) é o Stade Mandji; "Mounana" sozinho (2012/13 em diante) é o CF Mounana.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** o Championnat de l'Estuaire, 1976/77 ("cancelled"), 2021 e 2023/24 ("not held"), 2026/27 (em andamento), as ligas provinciais da fase final antiga, os play-offs de acesso contra a 2ª divisão, as copas, a supercopa e a 2ª divisão.
- **Edições sem jogos** (7): 1984/85, 1985/86, 1986/87, 1989/90, 1990/91, 2010/11, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1977/78 a 1983/84 só com a fase final entre os campeões provinciais (sem as ligas provinciais). Só a tabela final em 1984/85 a 1986/87, 1989/90 e 1990/91 (essas duas sem os gols), 2010/11 (só com o saldo) e 2011/12. Parte dos jogos de 1987/88 a 2000 e em 2009/10 (26 jogos sem placar). Classificação incompleta da página em 1991/92 (o topo), 1993 a 1995 (só os pontos), 1997 (a ordem dos 3 primeiros), 1998 (o 1º e o 2º) e 2000 (sem os gols). Fonte que resolveria: o arquivo da FEGAFOOT ou da LINAF, ou o jornal L'Union.
- Decisões do Guilherme (23/12, opção A em todas): a era do Championnat de l'Estuaire (1966/67 a 1976/77) fica fora; 1997 sem campeão (as Wikipédias dão o FC 105); 1999, 2000 e 2004 com o campeão atribuído; 2003 com o US Bitam (título primeiro negado por corrupção, depois dado sob pressão da CAF); os rótulos são os da RSSSF; de 1977/78 a 1983/84 só a fase final; os resultados anulados seguem a tabela oficial (1996 com 5 clubes; 2016/17 sem o 2º turno do Port-Gentil FC). 2020 e 2022/23 sem campeão (abandonadas).
- Divergências que ficam (sem terceira fonte): 2001 (a tabela do jornal não fecha com os jogos em 10 clubes; a tabela da RSSSF dos jogos conhecidos e deduzidos não fecha em 4), 2002 (falta o 2º jogo JS Libreville x US Bitam; gols do AO Evizo e do Aigles de Bélinga) e 2006 (um jogo a mais do Stade Mandji e um a menos do Sogéa FC). 2008/09 pela tabela da LINAF: as 5 derrotas de 0-3 dadas ao Mangasport, que a FEGAFOOT revogou; a tabela da FEGAFOOT fica fora.
- Artilheiros com duas fontes em 5 anos: 1985/86, 1987/88, 2001, 2007/08 e 2015/16 (COD1-009; 1977/78 diverge). Autores em 79 gols; cartões, nenhum. A lista de campeões da Wikipédia en bate com a da RSSSF nos 44 anos com campeão (1997 diverge). O ogol casa 765 jogos em 8 edições, sem nenhum com o mando trocado.
- Identidade a conferir: FC 105 = ASMO = Football Canon 105; JAC = AS OPRAG (o AS Douanes de 1989/90 e 1990/91 separado); Mbilinga FC = Shellsport FC; O'Mbilia Nzami = USM; Delta Téléstar = Delta Sports FC = AS OPT = Gabon Télécom FC = En Avant Estuaire FC; JS Libreville = Ndella Energie; Stade Mandji = Royal FC (2005); Sogéa FC = Faucons FC; AS Pélican = Lambaréné AC; Vautour Club Mangoungou (o de 1977/78 a 1988/89 e o de 2022/23 em diante, ligados só pelo nome); separados o CF Mounana (Libreville) e o ASCM (Moanda), o Stade Mandji e o Olympique de Mandji, o US Oyem e o Oyem AC (o ogol junta os dois em 2025/26). Nome com o país: AS Douanes (Gabão), porque o da mtn-1 e o da nig-1 já existem.

## 10. Arquivos e comandos

Código em `coleta/gab-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato do Gabão no ogol ("Liga do Gabão") para data/coleta/gab-1/ogol/<id>.json. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Gabão para data/coleta/gab-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Gabão, em inglês ("National Foot 1"; "Gabon Championnat |
| `clubes_gab.py` | Identidade dos clubes do Gabão: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Gabão (gab-1): de 1977/78 a 2026, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional do Gabão, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Gabão e grava o pacote em data/coleta/gab-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato do Gabão: trechos das páginas da RSSSF (data/coleta/gab-1/rsssf/) com o leitor |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py, sem a ESPN, que não tem a liga do Gabão). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/gab-1/wikipedia/en_<temporada>.txt), a |

- Fontes baixadas: `data/coleta/gab-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-gab-1/`.
- Pacote: `data/coleta/gab-1/pacote/`; relatório: `docs/coleta/gab-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/gab-1/baixar_ogol.py
python coleta/gab-1/baixar_rsssf.py
python coleta/gab-1/baixar_wikipedia.py
python coleta/gab-1/importar.py
python coleta/gab-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py gab-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

