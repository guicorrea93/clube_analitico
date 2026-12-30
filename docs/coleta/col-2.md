# 2ª divisão colombiana (Primera B) — coleta de dados

Gerado por `python coleta/col-2/importar.py`. Pacote em `data/coleta/col-2/pacote/`.

**Escopo (ok do Guilherme, 02/12/2026):** a Categoría Primera B de 1991 (a primeira temporada; antes não houve 2ª divisão nacional) a 2025. **Edições:** 40, uma por título da lista de campeões da RSSSF (`col2champ.html`): 1995 foi o torneio de transição; 1995/96 e 1996/97 seguiram o calendário europeu e o Torneo Adecuación de 1997 é edição à parte; 2021 e 2025 tiveram dois torneios (2021-I e 2021-II; 2025-I e 2025-II, D-48). Os torneios do ano (Copa Concasa I e II, Torneo I e II, Copa Premier I e II, Apertura e Finalización) são fases da edição anual, com o nome no prefixo da fase ("Apertura: Final"). A final extra de 2021 (Atlético Huila, campeão de 2020, x Deportes Quindío, campeão da 2021-I, ganha pelo Huila) é a fase "Desempate do título (final extra)" da 2021-I: não muda o campeão da lista.

**Edições sem jogos (2):** 1993 e 1994 (nem a RSSSF nem a Wikipédia têm os jogos): entram com a ordem final da RSSSF ("Final Ranking") e o campeão.

**2002:** a Primera B foi jogada junto com o Torneo Nacional de Reservas (Wikipédia em espanhol). Os times B dos clubes da 1ª entram como clube à parte, "<clube> (reservas)", como na 2ª divisão argentina; a final da RSSSF ("Final Second Level") foi Centauros x Deportes Tolima B.

**Fontes:** RSSSF (seção "Second Level" das páginas anuais em `data/coleta/col-1/rsssf/`): base de jogos de 1995/96, 1996/97 e 2000-2010, com fases, grupos, rodadas, datas e autores dos gols; tabelas publicadas (conferência) e o "Final Ranking" de 1991-1998 (ordem oficial da classificação). Wikipédia em espanhol (páginas "Primera B <ano> (Colombia)", `data/coleta/col-2/wikipedia/`): jogos de 1991, 1992, 1995, 1997-1999 e 2011-2025, a fase regular de 2003 (a RSSSF só traz as últimas rodadas) e a promoção de 2010; a ficha é a segunda fonte do campeão e do vice. A ESPN e o ogol não têm a Primera B.

**Clubes:** a identidade segue o artigo da Wikipédia em espanhol (o mesmo artigo é o mesmo clube, salvo quando ele diz que o clube desapareceu ou foi fundado de novo): Academia Bogotana é o Girardot FC; Bello FC, o Atlético Bello; Itagüí FC e Florida Soccer, o Deportivo Antioquia; Unión Soacha, o Pumas de Casanare; Depor FC, o Atlético FC de Cali; Deportivo Rionegro, o Leones FC; Chicó FC, o Boyacá Chicó. A RSSSF diz que o Atlético Buenaventura virou o Unicosta em 1995 (mudança para Barranquilla); a Wikipédia os trata como clubes diferentes: ficam separados.

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da classificação. A classificação é o "Final Ranking" da RSSSF quando existe (1991-1998); depois, a tabela publicada que fecha com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista da RSSSF ficam em 1º e 2º. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1991 | 10 | 112 (112) | 159 | 0 | 3 / 2 | Envigado | RSSSF (col91, Final Ranking) e jogos |
| 1992 | 12 | 144 (144) | 328 | 0 | 2 / 3 | Atlético Huila | RSSSF (col92, Final Ranking) e jogos |
| 1993 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Cortuluá | RSSSF (col93, Final Ranking) |
| 1994 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Deportes Tolima | RSSSF (col94, Final Ranking) |
| 1995 | 14 | 114 (114) | 222 | 0 | 0 / 3 | Atlético Bucaramanga | RSSSF (col95, Final Ranking) e jogos |
| 1995/96 | 14 | 201 (201) | 462 | 0 | 3 / 4 | Cúcuta Deportivo | RSSSF (col96, Final Ranking) e jogos |
| 1996/97 | 16 | 108 (108) | 233 | 0 | 0 / 3 | Unicosta | RSSSF (col97, Final Ranking) e jogos |
| 1997 | 16 | 30 (30) | 61 | 0 | 0 / 1 | Atlético Huila | RSSSF (col97, Final Ranking) e jogos |
| 1998 | 16 | 36 (36) | 81 | 0 | 0 / 0 | Deportivo Pasto | RSSSF (col98, Final Ranking) e jogos |
| 1999 | 8 | 33 (33) | 78 | 0 | 2 / 1 | Real Cartagena | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2000 | 16 | 196 (196) | 476 | 462 | 3 / 1 | Deportivo Pereira | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2001 | 16 | 196 (196) | 488 | 148 | 4 / 0 | Deportes Quindío | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2002 | 27 | 125 (125) | 293 | 4 | 2 / 1 | Centauros Villavicencio | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003 | 17 | 199 (199) | 478 | 0 | 3 / 0 | Boyacá Chicó | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2004 | 18 | 43 (43) | 111 | 0 | 2 / 0 | Real Cartagena | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005 | 18 | 332 (332) | 814 | 0 | 3 / 0 | Cúcuta Deportivo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006 | 18 | 352 (352) | 849 | 0 | 6 / 0 | Internacional de Bogotá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2007 | 18 | 378 (378) | 849 | 0 | 8 / 0 | Envigado | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008 | 19 | 380 (380) | 858 | 0 | 7 / 1 | Real Cartagena | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009 | 18 | 380 (380) | 900 | 0 | 8 / 0 | Cortuluá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2010 | 18 | 352 (352) | 863 | 0 | 3 / 0 | Águilas Doradas | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2011 | 18 | 356 (356) | 861 | 0 | 1 / 1 | Deportivo Pasto | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2012 | 19 | 380 (380) | 978 | 0 | 5 / 1 | Alianza FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013 | 18 | 380 (380) | 980 | 0 | 4 / 2 | Uniautónoma | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014 | 18 | 368 (368) | 887 | 0 | 4 / 0 | Jaguares de Córdoba | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015 | 16 | 282 (282) | 718 | 0 | 2 / 1 | Atlético Bucaramanga | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016 | 16 | 282 (282) | 645 | 0 | 1 / 2 | América de Cali | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 | 16 | 286 (286) | 685 | 0 | 2 / 0 | Boyacá Chicó | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 | 16 | 266 (266) | 645 | 0 | 2 / 1 | Cúcuta Deportivo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2019 | 17 | 294 (294) | 703 | 0 | 6 / 0 | Deportivo Pereira | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2020 | 16 | 162 (162) | 368 | 0 | 2 / 1 | Atlético Huila | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021-I | 16 | 148 (148) | 350 | 0 | 1 / 0 | Deportes Quindío | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021-II | 15 | 130 (130) | 311 | 0 | 1 / 0 | Unión Magdalena | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 | 16 | 289 (289) | 635 | 0 | 1 / 0 | Boyacá Chicó | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 | 17 | 310 (310) | 682 | 0 | 6 / 0 | Patriotas Boyacá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 16 | 310 (310) | 735 | 0 | 2 / 0 | Unión Magdalena | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025-I | 16 | 154 (154) | 370 | 0 | 1 / 0 | Jaguares de Córdoba | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025-II | 16 | 154 (154) | 357 | 0 | 1 / 0 | Cúcuta Deportivo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026-I | 16 | 146 (146) | 320 | 0 | 1 / 0 | Envigado | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026-II | 16 | 148 (148) | 323 | 0 | 1 / 0 | Deportes Quindío | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1991

- Divergências de 1 gol ou de um resultado em 4 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (sem outra fonte com os jogos).
- tabela publicada x jogos — wiki-es_1991:109: Deportes Dinastía tabela [8, 3, 2, 3, 6, 0] jogos [8, 3, 2, 3, 6, 6] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1991:109: Atlético Buenaventura tabela [8, 2, 4, 2, 8, 4] jogos [8, 2, 4, 2, 7, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1991:595: Atlético Huila tabela [10, 5, 3, 2, 14, 5] jogos [10, 5, 4, 1, 14, 4] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1991:595: Leones FC tabela [10, 3, 4, 3, 4, 7] jogos [10, 2, 5, 3, 3, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1992

- Copa Concasa II: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (ex.: pelos 12 jogos listados, o Alianza Llanos fez 8-3-1; a tabela dá 6-5-1). Na Concasa I, diferenças de 1 a 2 gols. Sem outra fonte com os jogos.
- tabela publicada x jogos — wiki-es_1992:309: Cortuluá tabela [10, 6, 3, 1, 15, 9] jogos [10, 6, 3, 1, 14, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1992:309: Atlético Buenaventura tabela [10, 3, 4, 3, 10, 7] jogos [10, 3, 4, 3, 9, 6] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1992:309: Deportes Dinastía tabela [10, 0, 2, 8, 6, 28] jogos [10, 0, 2, 8, 5, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1992:1163: Alianza Llanos tabela [12, 6, 5, 1, 17, 10] jogos [10, 7, 2, 1, 16, 8] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1992:1163: Cortuluá tabela [12, 7, 2, 3, 15, 6] jogos [10, 5, 3, 2, 13, 9] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1992:1163: Industrial Itagüí tabela [12, 4, 4, 4, 10, 11] jogos [10, 1, 4, 5, 8, 12] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1992:1163: Expreso Palmira tabela [12, 3, 5, 4, 12, 18] jogos [10, 2, 5, 3, 12, 16] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1992:1163: Deportes Dinastía tabela [12, 2, 4, 6, 7, 23] jogos [10, 2, 3, 5, 8, 12] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1992:1163: Girardot FC tabela [12, 3, 3, 6, 13, 16] jogos [10, 2, 5, 3, 11, 11] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1992:1244: Atlético Huila tabela [12, 6, 4, 2, 28, 18] jogos [10, 5, 2, 3, 19, 11] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1992:1244: Deportivo Armenia tabela [12, 5, 4, 3, 20, 14] jogos [10, 4, 4, 2, 12, 11] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1992:1244: El Cóndor tabela [12, 6, 1, 5, 16, 15] jogos [10, 4, 1, 5, 11, 15] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1992:1244: Atlético Buenaventura tabela [12, 4, 5, 3, 16, 17] jogos [10, 3, 3, 4, 14, 18] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1992:1244: Alianza FC tabela [12, 2, 6, 4, 11, 11] jogos [10, 3, 4, 3, 10, 8] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1992:1244: Leones FC tabela [12, 0, 5, 7, 8, 20] jogos [10, 1, 6, 3, 11, 14] — faltam 2 jogo(s) do clube na página
- rebaixados das fontes não reconhecidos como clube desta edição: Real Cartagena (Real Cartagena, fora da edição)

### 1993

- rebaixados das fontes não reconhecidos como clube desta edição: Deportes Tolima (Deportes Tolima, fora da edição)

### 1994

- rebaixados das fontes não reconhecidos como clube desta edição: Atlético Bucaramanga (Atlético Bucaramanga, fora da edição)

### 1995

- Diferenças de gols nos grupos e no hexagonal final: a tabela da Wikipédia em espanhol não bate com os resultados da própria página; a tabela do hexagonal é a mesma na RSSSF (col95:65), então o erro está nos placares da Wikipédia. Sem outra fonte com os jogos.
- torneio de transição para o calendário europeu
- tabela publicada x jogos — wiki-es_1995:144: Leones FC tabela [12, 4, 4, 4, 12, 13] jogos [12, 4, 4, 4, 12, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:144: Alianza FC tabela [12, 2, 3, 7, 8, 17] jogos [12, 2, 4, 6, 8, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:144: Atlético Bello tabela [12, 1, 5, 6, 5, 14] jogos [12, 1, 5, 6, 6, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:529: Lanceros Boyacá tabela [12, 6, 4, 2, 18, 9] jogos [12, 6, 4, 2, 15, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:529: El Cóndor tabela [12, 6, 4, 2, 9, 7] jogos [12, 6, 4, 2, 10, 6] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:529: Dimerco Popayán tabela [12, 5, 3, 4, 17, 10] jogos [12, 5, 3, 4, 18, 12] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:529: Santa Rosa de Cabal FC tabela [12, 4, 4, 4, 8, 9] jogos [12, 4, 4, 4, 6, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:923: Atlético Bucaramanga tabela [10, 8, 1, 1, 13, 2] jogos [10, 8, 1, 1, 14, 2] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:923: Lanceros Boyacá tabela [10, 6, 3, 1, 17, 9] jogos [10, 6, 3, 1, 14, 7] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:923: Alianza Llanos tabela [10, 5, 2, 3, 15, 15] jogos [10, 5, 2, 3, 13, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:923: Unicosta tabela [10, 3, 2, 5, 9, 11] jogos [10, 3, 2, 5, 8, 10] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:923: Real Cartagena tabela [10, 0, 5, 5, 7, 14] jogos [10, 0, 5, 5, 4, 12] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1995:923: El Cóndor tabela [10, 0, 3, 7, 4, 14] jogos [10, 0, 3, 7, 5, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela col95:65 fora da conferência: é a tabela do hexagonal final, quebrada em duas pela linha "3 Alianza Llanos" (sem ponto); a mesma tabela está na página da Wikipédia (wiki-es_1995:923), que entra na conferência
- tabela col95:68 fora da conferência: segunda metade da tabela do hexagonal final (ver col95:65)
- rebaixados das fontes não reconhecidos como clube desta edição: Cúcuta Deportivo (Cúcuta Deportivo, fora da edição)

### 1995/96

- A página da RSSSF traz 10 das 13 datas da Copa Concasa I (faltam 21 jogos), 23 dos 24 jogos dos quadrangulares e 4 dos 12 do quadrangular final; a Wikipédia não tem os jogos desta temporada. As linhas que não fecham vêm desses jogos que faltam.
- tabela publicada x jogos — col96:1116: Leones FC tabela [14, 7, 4, 3, 20, 12] jogos [9, 5, 1, 3, 14, 8] — a outra tabela publicada (col96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col96:1116: Deportivo Antioquia tabela [14, 7, 3, 4, 20, 14] jogos [8, 5, 0, 3, 11, 7] — faltam 6 jogo(s) do clube na página
- tabela publicada x jogos — col96:1116: Cúcuta Deportivo tabela [14, 6, 4, 4, 19, 14] jogos [10, 6, 2, 2, 16, 9] — a outra tabela publicada (col96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col96:1116: Atlético Bello tabela [14, 4, 6, 4, 18, 18] jogos [9, 2, 4, 3, 9, 13] — faltam 5 jogo(s) do clube na página
- tabela publicada x jogos — col96:1116: Unicosta tabela [14, 4, 4, 6, 19, 18] jogos [10, 3, 2, 5, 15, 13] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — col96:1116: Real Cartagena tabela [14, 4, 3, 7, 12, 16] jogos [8, 2, 1, 5, 7, 12] — a outra tabela publicada (col96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col96:1116: Alianza FC tabela [14, 4, 3, 7, 11, 23] jogos [10, 3, 2, 5, 7, 17] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — col96:1128: Dimerco Popayán tabela [14, 7, 4, 3, 15, 8] jogos [10, 5, 3, 2, 12, 6] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — col96:1128: River Plate de Buga tabela [14, 6, 7, 1, 16, 9] jogos [10, 4, 6, 0, 10, 5] — a outra tabela publicada (col96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col96:1128: Lanceros Boyacá tabela [14, 4, 8, 2, 17, 17] jogos [9, 1, 7, 1, 11, 10] — a outra tabela publicada (col96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col96:1128: Girardot FC tabela [14, 4, 4, 6, 13, 19] jogos [10, 2, 3, 5, 7, 14] — faltam 4 jogo(s) do clube na página
- tabela publicada x jogos — col96:1128: Alianza Llanos tabela [14, 3, 6, 5, 18, 19] jogos [9, 3, 4, 2, 13, 8] — faltam 5 jogo(s) do clube na página
- tabela publicada x jogos — col96:1128: El Cóndor tabela [14, 3, 6, 5, 16, 17] jogos [9, 2, 3, 4, 7, 12] — a outra tabela publicada (col96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col96:1128: Cartago FC tabela [14, 1, 6, 7, 10, 18] jogos [9, 1, 4, 4, 7, 12] — a outra tabela publicada (col96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col96:1335: Unicosta tabela [14, 7, 3, 4, 21, 17] jogos [14, 7, 3, 4, 23, 17] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — col96:1335: Alianza Llanos tabela [14, 5, 1, 8, 14, 18] jogos [13, 5, 1, 7, 14, 16] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col96:1497: Cúcuta Deportivo tabela [6, 4, 2, 0, 7, 2] jogos [2, 1, 1, 0, 1, 0] — a outra tabela publicada (col96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col96:1497: Girardot FC tabela [6, 2, 3, 1, 6, 4] jogos [2, 0, 1, 1, 0, 1] — a outra tabela publicada (col96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col96:1497: Dimerco Popayán tabela [6, 1, 3, 2, 4, 5] jogos [2, 1, 1, 0, 1, 0] — a outra tabela publicada (col96) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col96:1497: Leones FC tabela [6, 0, 2, 4, 2, 8] jogos [2, 0, 1, 1, 0, 1] — a outra tabela publicada (col96) fecha com os jogos: o erro é desta tabela
- tabela col96:1360 fora da conferência: reclassificação (soma da Copa Concasa I e II, com bônus), não é tabela de uma fase
- tabela col96:1365 fora da conferência: reclassificação (soma da Copa Concasa I e II, com bônus), não é tabela de uma fase
- rebaixados das fontes não reconhecidos como clube desta edição: Atlético Huila (Atlético Huila, fora da edição)

### 1996/97

- Copa Concasa I: a página da RSSSF dá alguns jogos sem placar ("Unk", só o resultado: "draw", "home win") e eles ficam de fora; a Copa Concasa II e a fase de playoff só têm tabelas, e os playoffs do título têm só 2 jogos ("Further results unknown"). A Wikipédia não tem os jogos desta temporada.
- tabela publicada x jogos — col97:1211: Leones FC tabela [14, 10, 2, 2, 20, 13] jogos [13, 10, 1, 2, 20, 13] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col97:1211: El Cóndor tabela [14, 5, 5, 4, 12, 10] jogos [13, 4, 5, 4, 12, 10] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col97:1211: Atlético Córdoba de Cereté tabela [14, 5, 5, 4, 9, 9] jogos [11, 5, 3, 3, 9, 9] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — col97:1211: Real Cartagena tabela [14, 3, 7, 4, 9, 9] jogos [12, 3, 5, 4, 9, 9] — faltam 2 jogo(s) do clube na página
- tabela publicada x jogos — col97:1211: Alianza FC tabela [14, 2, 7, 5, 11, 16] jogos [13, 2, 6, 5, 11, 16] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col97:1226: Girardot FC tabela [14, 7, 3, 4, 18, 12] jogos [13, 7, 3, 3, 18, 12] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col97:1226: Deportivo Pasto tabela [14, 5, 6, 3, 15, 12] jogos [13, 5, 5, 3, 15, 12] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col97:1226: Atlético Huila tabela [14, 4, 5, 5, 16, 17] jogos [13, 4, 4, 5, 16, 17] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col97:1226: Alianza Llanos tabela [14, 4, 5, 5, 12, 15] jogos [13, 3, 5, 5, 12, 15] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col97:1512: Unicosta tabela [6, 4, 1, 1, 15, 11] jogos [1, 0, 1, 0, 1, 1] — faltam 5 jogo(s) do clube na página
- tabela publicada x jogos — col97:1512: Lanceros Boyacá tabela [6, 2, 3, 1, 10, 8] jogos [1, 0, 1, 0, 1, 1] — faltam 5 jogo(s) do clube na página
- tabela publicada x jogos — col97:1512: Atlético Córdoba de Cereté tabela [6, 1, 2, 3, 8, 11] jogos [1, 0, 1, 0, 1, 1] — faltam 5 jogo(s) do clube na página
- tabela publicada x jogos — col97:1512: Deportivo Pasto tabela [6, 4, 1, 1, 11, 14] jogos [1, 0, 1, 0, 1, 1] — faltam 5 jogo(s) do clube na página
- rebaixados das fontes não reconhecidos como clube desta edição: Cúcuta Deportivo (Cúcuta Deportivo, fora da edição)

### 1997

- Diferenças de 1 a 3 gols no hexagonal: a tabela da Wikipédia em espanhol não bate com os resultados da própria página.
- Torneo Adecuación: torneio à parte, de transição de volta ao calendário anual
- tabela publicada x jogos — wiki-es_1997:319: Real Cartagena tabela [10, 4, 4, 2, 14, 10] jogos [10, 4, 4, 2, 13, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1997:319: Atlético Bello tabela [10, 3, 3, 4, 8, 10] jogos [10, 3, 3, 4, 9, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1997:319: Girardot FC tabela [10, 2, 4, 4, 9, 11] jogos [10, 2, 4, 4, 10, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1997:319: Cooperamos Tolima tabela [10, 1, 3, 6, 8, 15] jogos [10, 1, 3, 6, 7, 14] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados das fontes não reconhecidos como clube desta edição: Deportivo Pereira (Deportivo Pereira, fora da edição)

### 1998

- rebaixados das fontes não reconhecidos como clube desta edição: Deportivo Unicosta (Unicosta, fora da edição)

### 1999

- Quadrangulares semifinais: a página da Wikipédia traz 21 dos 24 jogos (faltam jogos do grupo A); a fase regular não tem jogos em nenhuma fonte (só os quadrangulares e o quadrangular final).
- tabela publicada x jogos — wiki-es_1999:273: Leones FC tabela [6, 4, 1, 1, 10, 7] jogos [5, 3, 1, 1, 6, 6] — a outra tabela publicada (wiki-es_1999) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_1999:273: Deportivo Antioquia tabela [6, 4, 0, 2, 10, 5] jogos [5, 3, 0, 2, 8, 5] — a outra tabela publicada (wiki-es_1999) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_1999:273: Atlético Córdoba de Cereté tabela [6, 1, 2, 3, 3, 7] jogos [3, 1, 1, 1, 2, 1] — faltam 3 jogo(s) do clube na página
- tabela publicada x jogos — wiki-es_1999:273: Girardot FC tabela [6, 1, 1, 4, 3, 7] jogos [5, 1, 0, 4, 3, 7] — faltam 1 jogo(s) do clube na página
- D-263/D-74: Tabla de reclasificación não usada (sem a tabela na página)
- rebaixados das fontes não reconhecidos como clube desta edição: Unión Magdalena (Unión Magdalena, fora da edição)

### 2000

- Girardot FC x El Cóndor (col00:1165): a página da RSSSF diz que a vitória de 0-2 dada ao El Cóndor foi anulada ("temporary award ... revoked") e fica o 1-0 do campo; a tabela da página ainda conta o 0-2.
- tabela publicada x jogos — col00:1135: Girardot FC tabela [20, 11, 4, 5, 28, 20] jogos [20, 12, 4, 4, 29, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — col00:1135: El Cóndor tabela [20, 8, 5, 7, 29, 29] jogos [20, 7, 5, 8, 27, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- D-263/D-74: Tabla de reclasificación não usada (sem a tabela na página)
- decidido fora de campo — Expreso Palmira Cooperamos Tolima (2000-04-02): awarded 2-0 to Palmira; originally 0-0
- decidido fora de campo — Atlético Bello Leones FC (2000-04-02): awarded 0-1 to Rionegro; originally 1-0
- decidido fora de campo — Leones FC Deportivo Antioquia (2000-04-09): awarded 2-0 to Rionegro; originally 1-1
- decidido fora de campo — Deportivo Antioquia Alianza FC (2000-06-25): awarded 2-0 to Itagüí; originally 1-1
- decidido fora de campo — Alianza FC Cúcuta Deportivo (2000-08-06): awarded 2-0 to Alianza Petrolera; originally 0-2

### 2001

- corrigido — Unión Magdalena x Cúcuta Deportivo (2001-05-27): abandonado aos 40' com 2-0 para o Unión Magdalena (5 expulsos do Cúcuta) e dado 2-0 ("apparently awarded 2-0", RSSSF); a tabela da página conta a vitória de 2-0
- D-263/D-74: Tabla de reclasificación não usada (sem a tabela na página)
- rebaixado nas fontes (nota da tabela publicada ("Relegated")), mas joga a edição seguinte desta liga: Deportivo Antioquia, não marcado
- decidido fora de campo — Atlético Bello Deportivo Antioquia (2001-04-08): awarded 2-0; originally 0-1, Itagüí failed to follow rules on fielding youth players
- decidido fora de campo — Unión Magdalena Cúcuta Deportivo (2001-05-27): abandoned after the expulsion of 5 players of Magdalena in 40' at 2-0; apparently awarded 2-0

### 2002

- Grupo Sul: a página da RSSSF tem 4 jogos por rodada para 10 clubes (falta um por rodada); a tabela dá 9 jogos ao Deportivo Pereira B (a página tem 8) e 8 ao El Cerrito (a página tem 9). Grupos Norte e Centro com rodadas incompletas pelo mesmo motivo. O vice da lista da RSSSF é o Deportes Tolima B (finalista); a Wikipédia dá a Alianza Petrolera, porque separa o título da Primera B do torneio de reservas: fica a Alianza Petrolera (D-57 a), com o Tolima B na nota.
- jogada junto com o Torneo Nacional de Reservas: os times B dos clubes da 1ª entram como reservas; vice o Alianza Petrolera, finalista da Primera B pela Dimayor (a RSSSF dá o Deportes Tolima B, D-57)
- tabela publicada x jogos — col02:1428: Deportivo Pereira (reservas) tabela [9, 2, 3, 4, 8, 7] jogos [8, 2, 3, 3, 7, 7] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — col02:1428: Escuela Carlos Sarmiento Lora tabela [9, 2, 2, 5, 4, 10] jogos [9, 2, 2, 5, 4, 9] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — col02:1428: Deportivo El Cerrito tabela [8, 1, 2, 5, 6, 14] jogos [9, 1, 2, 6, 6, 14] — sobram 1 jogo(s) do clube na página
- D-263/D-74: Tabla de reclasificación não usada (wiki-es_2002:488: clubes diferentes (fora da tabela: ['América de Cali (reservas)', 'Atlético Bello', 'Atlético Huila (reservas)', 'Atlético Nacional (reservas)', 'Chía FC', 'Cortuluá (reservas)', 'Deportes Tolima (reservas)', 'Deportivo Cali (reservas)', 'Deportivo El Cerrito', 'Deportivo Pereira (reservas)', 'El Cóndor', 'Escuela Carlos Sarmiento Lora', 'Girardot FC', 'Independiente Medellín (reservas)', 'Independiente Santa Fe (reservas)', 'Junior de Barranquilla (reservas)', 'Millonarios (reservas)', 'Once Caldas (reservas)', 'Real Cartagena (reservas)']; só na tabela: []))
- rebaixado nas fontes (ficha da Wikipédia (es_2002)), não marcado: Real Cartagena (reservas) (o "Descendidos = Real Cartagena" da ficha da Wikipédia é o Real Cartagena da 1ª divisão, que caiu para a B; o rebaixado da B para a Primera C foi o El Cerrito (Tabla del descenso, es_2002.txt:621) (RC5-414))
- rebaixados: Deportivo El Cerrito (fontes: Wikipédia)
- decidido fora de campo — Junior de Barranquilla (reservas) 2-0 Atlético Bello (2002-04-28): Awarded 2-0 to Junior; originally 1-1

### 2003

- fase regular pela Wikipédia em espanhol (a página da RSSSF só traz as últimas rodadas)
- D-263/D-74: Tabla de reclasificación não usada (sem a tabela na página)
- rebaixados das fontes não reconhecidos como clube desta edição: Centauros Villavicencio (Centauros Villavicencio, fora da edição)

### 2004

- D-263/D-74: Tabla de reclasificación não usada (sem a tabela na página)
- rebaixados das fontes não reconhecidos como clube desta edição: Cortuluá (Cortuluá, fora da edição)

### 2005

- D-263/D-74: Tabla de reclasificación não usada (sem a tabela na página)
- rebaixados das fontes não reconhecidos como clube desta edição: Unión Magdalena (Unión Magdalena, fora da edição)
- decidido fora de campo — Deportivo Antioquia Valledupar FC (2005-03-19): awarded 0-3, originally 0-0; Florida used ineligible player
- decidido fora de campo — Expreso Rojo Leones FC (2005-03-20): awarded 3-0, originally 0-2; Rionegro used ineligible player
- decidido fora de campo — Internacional de Bogotá Centauros Villavicencio (2005-04-02): awarded 0-3, originally 1-0; La Equidad used ineligible player
- decidido fora de campo — Centauros Villavicencio Expreso Rojo (2005-04-10): awarded 0-3, originally 2-1; Centauros used ineligible player
- decidido fora de campo — Academia FC Leones FC (2005-07-20): awarded 0-3, originally 1-0

### 2006

- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2006:730)
- rebaixados das fontes não reconhecidos como clube desta edição: Envigado F. C. (Envigado, fora da edição)

### 2007

- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2007:530)
- rebaixados das fontes não reconhecidos como clube desta edição: Real Cartagena (Real Cartagena, fora da edição)
- decidido fora de campo — Expreso Rojo Centauros Villavicencio (2007-02-10): awarded 0-3, originally 1-0
- decidido fora de campo — Atlético FC de Cali Academia FC (2007-03-31): awarded 0-3
- decidido fora de campo — Real Santander Atlético FC de Cali (2007-04-21): awarded 3-0

### 2008

- Copa Premier I, quadrangulares: diferença de 1 gol entre Leones FC (Deportivo Rionegro) e Valledupar FC num jogo da página da RSSSF.
- tabela publicada x jogos — col08:1442: Leones FC tabela [6, 3, 2, 1, 10, 5] jogos [6, 3, 2, 1, 11, 6] — a outra tabela publicada (col08) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col08:1442: Valledupar FC tabela [6, 2, 1, 3, 6, 8] jogos [6, 2, 1, 3, 5, 7] — a outra tabela publicada (col08) fecha com os jogos: o erro é desta tabela
- D-263/D-74: Tabla de reclasificación não usada (wiki-es_2008:549: clubes diferentes (fora da tabela: ['Bajo Cauca FC']; só na tabela: []))
- rebaixados das fontes não reconhecidos como clube desta edição: Atlético Bucaramanga (Atlético Bucaramanga, fora da edição)

### 2009

- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2009:1263)
- rebaixados das fontes não reconhecidos como clube desta edição: Deportivo Pasto (Deportivo Pasto, fora da edição)

### 2010

- D-263/D-74: Tabla de reclasificación não usada (sem a tabela na página)
- rebaixados das fontes não reconhecidos como clube desta edição: Cortuluá (Cortuluá, fora da edição)

### 2011

- Apertura: diferença de gols em 3 linhas (Academia, Centauros x Unión Magdalena): a tabela da Wikipédia em espanhol não bate com os resultados da própria página e da RSSSF (a tabela col2011 é igual à da Wikipédia).
- Datas (D-228 e a coluna "Día" da Wikipédia, 25/12/2026): o título de cada rodada dá só o intervalo ("Fecha 1 - 28 al 30 de enero de 2011") e a coluna "Día" de cada jogo dá o dia da semana ("vie", "sab", "dom", com rowspan). Dentro do intervalo de uma rodada (2 a 4 dias seguidos), cada dia da semana cai num dia só: o dia da semana dá a data exata (212 jogos). Quando a coluna traz dia e mês ("16/3"), é jogo adiado ou antecipado e vale essa data, também nas rodadas de data única (13 jogos; antes 6 ficavam sem data e 7 com a data da rodada). Com mais de um dia possível ou sem o dia na linha, o jogo ficaria sem data, com o intervalo: nenhum caso em 2011 (ler_rsssf.dia_pela_coluna).
- fase regular e promoção pela Wikipédia em espanhol; o mata-mata de cada torneio e a final do ano pela RSSSF
- tabela publicada x jogos — col2011:235: Academia FC tabela [18, 8, 5, 5, 18, 15] jogos [18, 8, 5, 5, 18, 16] — a outra tabela publicada (col2011) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col2011:235: Centauros Villavicencio tabela [18, 5, 3, 10, 21, 23] jogos [18, 5, 3, 10, 24, 25] — a outra tabela publicada (col2011) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — col2011:235: Unión Magdalena tabela [18, 4, 4, 10, 22, 36] jogos [18, 4, 4, 10, 24, 38] — a outra tabela publicada (col2011) fecha com os jogos: o erro é desta tabela
- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2011:1894)
- rebaixados das fontes não reconhecidos como clube desta edição: América de Cali (América de Cali, fora da edição); Deportivo Pereira (Deportivo Pereira, fora da edição)

### 2012

- Finalización, quadrangular B: falta na Wikipédia um jogo (Alianza Petrolera x Atlético Bucaramanga); a RSSSF só tem as tabelas. Fase regular do Finalización: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (um resultado).
- tabela publicada x jogos — wiki-es_2012:2394: Unión Magdalena tabela [18, 6, 3, 9, 19, 20] jogos [18, 5, 3, 10, 18, 21] — a outra tabela publicada (wiki-es_2012) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2012:2394: Real Santander tabela [18, 4, 4, 10, 22, 31] jogos [18, 5, 4, 9, 23, 30] — a outra tabela publicada (wiki-es_2012) fecha com os jogos: o erro é desta tabela
- D-263/D-74: Tabla de reclasificación não usada (wiki-es_2012:4577: clubes diferentes (fora da tabela: ['Academia FC']; só na tabela: []))
- rebaixados das fontes não reconhecidos como clube desta edição: Real Cartagena (Real Cartagena, fora da edição)
- decidido fora de campo — América de Cali 3-0 Deportivo Pereira (s/d): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Unión Magdalena 3-0 Fortaleza CEIF (2012-05-13): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Deportivo Pereira 0-3 Bogotá FC (s/d): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Leones FC 3-0 Deportivo Pereira (s/d): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Fortaleza CEIF 3-0 Universitario de Popayán (2012-07-21): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Llaneros FC 0-3 Alianza FC (2012-07-22): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Atlético Bucaramanga 3-0 Llaneros FC (2012-07-25): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2013

- Diferenças de 1 ou 2 gols em 5 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página.
- tabela publicada x jogos — wiki-es_2013:194: Bogotá FC tabela [18, 9, 3, 6, 32, 23] jogos [18, 9, 3, 6, 31, 22] — a outra tabela publicada (wiki-es_2013) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2013:194: Real Cartagena tabela [18, 7, 3, 8, 25, 19] jogos [18, 7, 3, 8, 23, 19] — a outra tabela publicada (wiki-es_2013) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2013:194: Deportivo Pereira tabela [18, 7, 2, 9, 28, 29] jogos [18, 7, 2, 9, 29, 28] — a outra tabela publicada (wiki-es_2013) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2013:1798: Uniautónoma tabela [6, 3, 2, 1, 15, 9] jogos [6, 3, 2, 1, 16, 9] — a outra tabela publicada (wiki-es_2013) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2013:1798: Valledupar FC tabela [6, 2, 2, 2, 8, 11] jogos [6, 2, 2, 2, 8, 12] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2013:3923)
- rebaixados das fontes não reconhecidos como clube desta edição: Cúcuta Deportivo (Cúcuta Deportivo, fora da edição); Deportes Quindío (Deportes Quindío, fora da edição)

### 2014

- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2014:3887)
- rebaixados das fontes não reconhecidos como clube desta edição: Fortaleza F. C. (Fortaleza CEIF, fora da edição)
- decidido fora de campo — Universitario de Popayán 0-3 América de Cali (2014-07-19): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2015

- Diferenças de gols em 2 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página.
- tabela publicada x jogos — wiki-es_2015:287: Atlético Bucaramanga tabela [32, 21, 8, 3, 55, 17] jogos [32, 21, 8, 3, 57, 17] — a diferença vem de Valledupar FC x Atlético Bucaramanga (2015-10-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — wiki-es_2015:287: Valledupar FC tabela [32, 10, 8, 14, 37, 44] jogos [32, 10, 8, 14, 38, 47] — a diferença vem de Valledupar FC x Atlético Bucaramanga (2015-10-03), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2015:2976)
- rebaixados das fontes não reconhecidos como clube desta edição: Cúcuta Deportivo (Cúcuta Deportivo, fora da edição); Uniautónoma (Uniautónoma, fora da edição)
- decidido fora de campo — Universitario de Popayán 3-0 Deportes Quindío (2015-07-12): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Valledupar FC 0-3 Atlético Bucaramanga (2015-10-03): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Unión Magdalena 0-3 Leones FC (2015-11-22): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2016

- A linha do Universitario de Popayán na tabela da Wikipédia não soma (14+7+10 = 31 para 32 jogos; no quadrangular, 0+3+2 = 5 para 6): o erro é da tabela.
- tabela publicada x jogos — wiki-es_2016:300: Universitario de Popayán tabela [32, 14, 7, 10, 37, 35] jogos [32, 14, 7, 11, 37, 35] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2016:2826: Universitario de Popayán tabela [6, 0, 3, 2, 3, 7] jogos [6, 0, 3, 3, 3, 7] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2016:3084)
- rebaixados das fontes não reconhecidos como clube desta edição: Boyacá Chicó (Boyacá Chicó, fora da edição); Fortaleza CEIF (Fortaleza CEIF, fora da edição)

### 2017

- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2017:3438)
- rebaixados das fontes não reconhecidos como clube desta edição: Cortuluá (Cortuluá, fora da edição); Tigres F. C. (Tigres FC, fora da edição)

### 2018

- A linha do Barranquilla FC na tabela da Wikipédia dá 9 vitórias e 10 empates com os mesmos gols dos jogos (que dão 8 e 11): o erro é da tabela.
- tabela publicada x jogos — wiki-es_2018:311: Barranquilla FC tabela [30, 9, 10, 11, 36, 45] jogos [30, 8, 11, 11, 36, 45] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2018:2916)
- rebaixados das fontes não reconhecidos como clube desta edição: Boyacá Chicó (Boyacá Chicó, fora da edição); Itagüí Leones (Leones FC, fora da edição)

### 2019

- D-263/D-74: Tabla de reclasificación não usada (wiki-es_2019:3427: clubes diferentes (fora da tabela: ['Universitario de Popayán']; só na tabela: []))
- rebaixados das fontes não reconhecidos como clube desta edição: Atlético Huila (Atlético Huila, fora da edição); Unión Magdalena (Unión Magdalena, fora da edição)
- decidido fora de campo — Deportes Quindío 0-3 Boyacá Chicó (2019-05-26): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2020

- As linhas do Real San Andrés e do Tigres na tabela da Wikipédia não somam (6+2+8 = 16 e 2+6+10 = 18 para 17 jogos): o erro é da tabela.
- sem acesso nem rebaixamento pela pandemia; o campeão jogou a final extra com o da 2021-I
- tabela publicada x jogos — wiki-es_2020:225: Real San Andrés tabela [17, 6, 2, 8, 19, 24] jogos [17, 6, 2, 9, 19, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2020:225: Tigres FC tabela [17, 2, 6, 10, 12, 20] jogos [17, 2, 6, 9, 12, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2020:1991)

### 2021-I

- A Wikipédia dá o título da 2021-I ao Atlético Huila, que ganhou a final extra contra o Deportes Quindío (campeão do torneio); a lista da RSSSF e o escopo dão o título ao Quindío, e a final extra entra como "Desempate do título (final extra)".
- a final extra (Huila, campeão de 2020, x Quindío, campeão da 2021-I) entra como fase de desempate
- D-263/D-74: Tabla de reclasificación não usada (wiki-es_2021-I:1738: jogos diferentes (Atlético FC de Cali 38 x 21; Atlético Huila 48 x 21; Barranquilla FC 32 x 15; Boca Juniors de Cali (refundado) 32 x 15; Bogotá FC 38 x 15; Cortuluá 48 x 23 ...))
- rebaixados das fontes não reconhecidos como clube desta edição: Boyacá Chicó (Boyacá Chicó, fora da edição)

### 2021-II

- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2021-II:1654)
- rebaixados das fontes não reconhecidos como clube desta edição: Atlético Huila (Atlético Huila, fora da edição); Deportes Quindío (Deportes Quindío, fora da edição)

### 2022

- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2022:3430)
- rebaixados das fontes não reconhecidos como clube desta edição: Cortuluá (Cortuluá, fora da edição); Patriotas (Patriotas Boyacá, fora da edição)
- decidido fora de campo — Valledupar FC 0-3 Leones FC (2022-09-24): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2023

- D-263/D-74: Tabla de reclasificación não usada (wiki-es_2023:3523: clubes diferentes (fora da tabela: ['Valledupar FC']; só na tabela: []))
- rebaixados das fontes não reconhecidos como clube desta edição: Atlético Huila (Atlético Huila, fora da edição); Unión Magdalena (Unión Magdalena, fora da edição)

### 2024

- D-263/D-74: ordem dentro da fase alcançada pela Tabla de reclasificación (wiki-es_2024:3655)
- rebaixados das fontes não reconhecidos como clube desta edição: Jaguares (Jaguares de Córdoba, fora da edição); Patriotas (Patriotas Boyacá, fora da edição)
- decidido fora de campo — Deportes Quindío 0-3 Atlético Huila (2024-02-02): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Real Cartagena 3-0 Atlético FC de Cali (2024-09-11): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)
- decidido fora de campo — Orsomarso 0-3 Llaneros FC (2024-09-24): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2025-I

- D-48 (04/12/2026): 2025 em duas edições, como 2021. A RSSSF (col2champ) dá um título só, do Jaguares, com o Cúcuta Deportivo de vice; a Dimayor e a Wikipédia dão dois campeões: Jaguares no Apertura (0-0 e 3-0 contra o Patriotas Boyacá) e Cúcuta no Finalización (contra o Real Cundinamarca). A grande final não foi jogada.
- Torneo Apertura (D-48): campeão Jaguares, vice Patriotas Boyacá; a grande final do ano não foi jogada porque os dois campeões subiram pela reclassificação
- D-263/D-74: Tabla de reclasificación não usada (wiki-es_2025:3634: jogos diferentes (Atlético FC de Cali 32 x 16; Atlético Huila 44 x 22; Barranquilla FC 32 x 16; Boca Juniors de Cali (refundado) 38 x 16; Bogotá FC 32 x 16; Cúcuta Deportivo 46 x 22 ...))
- rebaixados das fontes não reconhecidos como clube desta edição: Envigado F. C. (Envigado, fora da edição); Unión Magdalena (Unión Magdalena, fora da edição)
- decidido fora de campo — Cúcuta Deportivo 0-3 Atlético FC de Cali (2025-04-20): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2025-II

- D-48 (04/12/2026): o Finalización de 2025 é edição à parte; campeão Cúcuta Deportivo (final contra o Real Cundinamarca, 3-2 nos pênaltis).
- Torneo Finalización (D-48): campeão Cúcuta Deportivo, vice Real Cundinamarca; a grande final do ano não foi jogada porque os dois campeões subiram pela reclassificação
- D-263/D-74: Tabla de reclasificación não usada (wiki-es_2025:3634: jogos diferentes (Atlético FC de Cali 32 x 16; Atlético Huila 44 x 22; Barranquilla FC 32 x 16; Boca Juniors de Cali (refundado) 38 x 22; Bogotá FC 32 x 16; Cúcuta Deportivo 46 x 24 ...))
- rebaixados das fontes não reconhecidos como clube desta edição: Envigado F. C. (Envigado, fora da edição); Unión Magdalena (Unión Magdalena, fora da edição)

### 2026-I

- Torneo Apertura: campeão Envigado, vice Real Cartagena (Wikipédia em espanhol; a lista da RSSSF vai até 2025)
- D-263/D-74: Tabla de reclasificación não usada (wiki-es_2026:3407: jogos diferentes (Atlético FC de Cali 30 x 15; Barranquilla FC 36 x 21; Boca Juniors de Cali (refundado) 38 x 15; Bogotá FC 36 x 21; Deportes Quindío 44 x 21; Envigado 44 x 23 ...))
- rebaixados das fontes não reconhecidos como clube desta edição: Boyacá Chicó (Boyacá Chicó, fora da edição); Jaguares (Jaguares de Córdoba, fora da edição)

### 2026-II

- Torneo Finalización: campeão Deportes Quindío, vice Boca Juniors de Cali (Wikipédia em espanhol); subiram o Quindío (1º da reclassificação) e o Real Cartagena (repescagem contra o Envigado, 1-0 e 2-0 para o Real Cartagena, na fase "Desempate do acesso")
- D-263/D-74: Tabla de reclasificación não usada (wiki-es_2026:3407: jogos diferentes (Atlético FC de Cali 30 x 15; Barranquilla FC 36 x 15; Boca Juniors de Cali (refundado) 38 x 23; Bogotá FC 36 x 15; Deportes Quindío 44 x 23; Envigado 44 x 21 ...))
- rebaixados das fontes não reconhecidos como clube desta edição: Boyacá Chicó (Boyacá Chicó, fora da edição); Jaguares (Jaguares de Córdoba, fora da edição)

