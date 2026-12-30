# 2ª divisão equatoriana — coleta de dados

Gerado por `python coleta/ecu-2/importar.py`. Pacote em `data/coleta/ecu-2/pacote/`.

**Escopo (ok do Guilherme, 02/12/2026, opção A):** o 2º nível de cada época, de 1967 a 2025. **Edições:** 76, uma por título da lista da RSSSF (`ecua2champ.html`, até 2024; 2025 pela ficha da Wikipédia): Segunda División (1967 Sierra e Costa, 1968-1970, 1973 e 1983-1988, anos em que a Serie B não existiu ou foi unificada com a Segunda) e Serie B (1971-1972, 1974-1982 e 1989-2025). As etapas com campeão próprio (1972, 1974, 1976-1982, 1989-1992, 2005 Apertura e Clausura, 2006) são edições à parte; de 2007 em diante as etapas são fases da edição anual.

**Edições sem jogos (44):** as páginas da Wikipédia de 1973-2008 têm os moldes de resultados e de tabela vazios e a RSSSF só tem a Serie B de 2000 em diante: 1967-1970, 1973-1981, 1983-1999 e 2001 entram com o campeão e o vice (a Segunda de 1983-1988 e 2001 também com a tabela; 2011 só com as tabelas).

**Fontes:** RSSSF (seção da Serie B das páginas anuais em `data/coleta/ecu-1/rsssf/`): jogos de 2000 e 2002-2010, tabelas e a lista de campeões e vices. Wikipédia em espanhol (`data/coleta/ecu-2/wikipedia/`, páginas "Campeonato Ecuatoriano de Fútbol Serie B <ano>", "Serie B de Ecuador <ano>" e "Segunda Categoría de Ecuador <ano>"): jogos de 1971, 1972, 1982 (parcial) e 2012-2025, tabelas e segunda fonte do campeão. A liga `ecu.2` da ESPN não tem jogos; o ogol não tem a 2ª divisão.

**Fora do pacote:** as zonas provinciais da Segunda de 1983-1988 (clubes amadores; fica a fase final), a Segunda Categoría dos outros anos (3º nível) e a repescagem para a Copa Sul-Americana (2017, 2018).

**Clubes:** a identidade segue a ecu-1, a ecu-copa e o artigo da Wikipédia em espanhol linkado nas páginas: River Plate Ecuador é o Guayaquil City; Independiente José Terán, o Independiente del Valle; Puerto Quito, o Atlético Santo Domingo; Centro Juvenil Deportivo, o Juvenil de Esmeraldas. O Independiente Juniors (filial do Independiente del Valle, vice em 2022) é clube à parte.

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão e os desempates começam por "Desempate" e não contam na tabela; quem só joga desempates fica fora da classificação. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1967 Costa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Everest | - |
| 1967 Sierra | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Quito | - |
| 1968 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Inecel | - |
| 1969 | 0 | 0 (0) | 0 | 0 | 0 / 0 | 9 de Octubre | - |
| 1970 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Brasil de Ambato | - |
| 1971 | 8 | 66 (66) | 206 | 0 | 0 / 1 | Macará | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1972 1ª etapa | 8 | 56 (56) | 193 | 0 | 0 / 0 | LDU de Portoviejo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1972 2ª etapa | 8 | 56 (56) | 193 | 0 | 0 / 0 | Deportivo Cuenca | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1973 | 0 | 0 (0) | 0 | 0 | 0 / 0 | LDU de Quito | - |
| 1974 1ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | LDU de Quito | - |
| 1974 2ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aucas | - |
| 1975 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Audaz Octubrino | - |
| 1976 1ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Carmen Mora | - |
| 1976 2ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | LDU de Portoviejo | - |
| 1977 1ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | LDU de Cuenca | - |
| 1977 2ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Técnico Universitario | - |
| 1978 1ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Bonita Banana | - |
| 1978 2ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | América de Quito | - |
| 1979 1ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Manta Sport | - |
| 1979 2ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | El Nacional | - |
| 1980 1ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Quito | - |
| 1980 2ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | LDU de Portoviejo | - |
| 1981 1ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Emelec | - |
| 1981 2ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Técnico Universitario | - |
| 1982 1ª etapa | 8 | 56 (56) | 150 | 0 | 0 / 1 | Deportivo Quevedo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1982 2ª etapa | 5 | 20 (20) | 59 | 0 | 0 / 1 | Manta Sport | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 1983 | 5 | 0 (0) | 0 | 0 | 0 / 0 | Filanbanco | Wikipédia (es) (es_1983-seg) |
| 1984 | 5 | 0 (0) | 0 | 0 | 0 / 0 | Esmeraldas Petrolero | Wikipédia (es) (es_1984-seg) |
| 1985 | 5 | 0 (0) | 0 | 0 | 0 / 0 | Macará | Wikipédia (es) (es_1985-seg) |
| 1986 | 4 | 0 (0) | 0 | 0 | 0 / 0 | Aucas | Wikipédia (es) (es_1986-seg) |
| 1987 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Juventus de Esmeraldas | Wikipédia (es) (es_1987-seg) |
| 1988 | 6 | 0 (0) | 0 | 0 | 0 / 0 | 9 de Octubre de Manta | Wikipédia (es) (es_1988-seg) |
| 1989 1ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Delfín | - |
| 1989 2ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus de Esmeraldas | - |
| 1990 1ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Universidad Católica de Quito | - |
| 1990 2ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juvenil de Esmeraldas | - |
| 1991 1ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Green Cross | - |
| 1991 2ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aucas | - |
| 1992 1ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | LDU de Portoviejo | - |
| 1992 2ª etapa | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santos de El Guabo | - |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Espoli | - |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Olmedo | - |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Cuenca | - |
| 1996 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Deportivo Quevedo | - |
| 1997 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Panamá | - |
| 1998 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Macará | - |
| 1999 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Técnico Universitario | - |
| 2000 | 10 | 150 (150) | 383 | 0 | 1 / 1 | LDU de Portoviejo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2001 | 10 | 0 (0) | 0 | 0 | 0 / 0 | LDU de Quito | Wikipédia (es) (es_2001) |
| 2002 | 10 | 180 (180) | 450 | 0 | 0 / 1 | Técnico Universitario | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2003 | 10 | 180 (177) | 558 | 0 | 1 / 0 | Olmedo | RSSSF (ecua03) |
| 2004 | 10 | 204 (204) | 570 | 0 | 4 / 0 | Deportivo Quevedo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005 Apertura | 10 | 102 (102) | 310 | 0 | 2 / 0 | Espoli | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2005 Clausura | 10 | 102 (102) | 316 | 0 | 1 / 1 | Macará | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2006 1ª etapa | 10 | 90 (90) | 259 | 0 | 1 / 0 | Deportivo Azogues | RSSSF (ecua06) |
| 2006 2ª etapa | 10 | 90 (90) | 237 | 0 | 1 / 0 | Imbabura | RSSSF (ecua06) |
| 2007 | 10 | 210 (210) | 557 | 0 | 4 / 0 | Universidad Católica de Quito | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2008 | 10 | 192 (192) | 470 | 0 | 4 / 0 | Manta FC | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2009 | 10 | 180 (180) | 473 | 0 | 1 / 2 | Independiente del Valle | RSSSF (ecua09) |
| 2010 | 12 | 265 (264) | 708 | 0 | 1 / 0 | LDU de Loja | RSSSF (ecua2010) |
| 2011 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Técnico Universitario | RSSSF (ecua2011) |
| 2012 | 12 | 252 (252) | 603 | 0 | 3 / 1 | Universidad Católica de Quito | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2013 | 12 | 264 (264) | 657 | 0 | 0 / 2 | Olmedo | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2014 | 12 | 264 (264) | 641 | 0 | 1 / 1 | Aucas | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2015 | 12 | 264 (264) | 660 | 0 | 1 / 1 | Delfín | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2016 | 12 | 264 (264) | 645 | 0 | 2 / 0 | Macará | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2017 | 12 | 264 (264) | 594 | 0 | 1 / 1 | Técnico Universitario | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2018 | 12 | 264 (264) | 602 | 0 | 2 / 1 | Mushuc Runa | RSSSF (ecua2018) |
| 2019 | 10 | 186 (186) | 404 | 0 | 0 / 0 | Orense | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2020 | 10 | 90 (90) | 196 | 0 | 0 / 0 | 9 de Octubre | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2021 | 10 | 180 (180) | 429 | 0 | 2 / 0 | Cumbayá | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2022 | 10 | 180 (180) | 384 | 0 | 2 / 0 | El Nacional | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2023 | 10 | 180 (180) | 433 | 0 | 2 / 0 | Macará | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2024 | 10 | 180 (180) | 385 | 0 | 2 / 0 | Vinotinto | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2025 | 12 | 192 (192) | 439 | 0 | 1 / 1 | Guayaquil City | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |
| 2026 | 12 | 192 (192) | 405 | 0 | 2 / 0 | Atlético Rojiblanco | calculada (todos os jogos; fase alcançada, ordem da fase final, pontos) |

## Conferência e correções, edição a edição

### 1967 Costa

- Segunda División (2º nível neste ano); zona Costa; só o campeão e o vice (lista da RSSSF)

### 1967 Sierra

- Segunda División (2º nível neste ano); zona Sierra; só o campeão e o vice (lista da RSSSF)

### 1968

- Segunda División (2º nível neste ano); de 1968 a 1974 só torneios provinciais para definir o acesso (RSSSF); só o campeão e o vice

### 1969

- Segunda División (2º nível neste ano); de 1968 a 1974 só torneios provinciais para definir o acesso (RSSSF); só o campeão e o vice

### 1970

- Segunda División (2º nível neste ano); de 1968 a 1974 só torneios provinciais para definir o acesso (RSSSF); só o campeão e o vice

### 1971

- 4 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado); única fonte com os jogos.
- tabela publicada x jogos — wiki-es_1971:645: Macará tabela [14, 7, 4, 3, 23, 12] jogos [14, 7, 4, 3, 22, 12] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1971:645: 9 de Octubre tabela [14, 7, 3, 4, 23, 18] jogos [14, 6, 4, 4, 23, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1971:645: Politécnico tabela [14, 5, 3, 6, 29, 27] jogos [14, 5, 3, 6, 29, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1971:645: Norte América tabela [14, 5, 2, 7, 14, 22] jogos [14, 5, 3, 6, 14, 21] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1972 1ª etapa

- sem ocorrências

### 1972 2ª etapa

- sem ocorrências

### 1973

- Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só o campeão e o vice (lista da RSSSF)

### 1974 1ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1974 2ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1975

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1976 1ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1976 2ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1977 1ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1977 2ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1978 1ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1978 2ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1979 1ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1979 2ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1980 1ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1980 2ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1981 1ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1981 2ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1982 1ª etapa

- 3 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado); única fonte com os jogos.
- tabela publicada x jogos — wiki-es_1982:622: Deportivo Quevedo tabela [14, 9, 1, 4, 24, 17] jogos [14, 9, 1, 4, 23, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1982:622: Aucas tabela [14, 7, 2, 5, 19, 13] jogos [14, 7, 2, 5, 21, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_1982:622: América de Quito tabela [14, 6, 2, 6, 15, 20] jogos [14, 6, 2, 6, 16, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1982 2ª etapa

- A Wikipédia traz 20 jogos da Segunda Etapa (parcial); Manta Sport: 1 gol a mais nos jogos que na tabela.
- tabela publicada x jogos — wiki-es_1982:1041: Manta Sport tabela [8, 5, 1, 2, 16, 11] jogos [8, 5, 1, 2, 17, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1983

- Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos

### 1984

- Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos

### 1985

- Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos

### 1986

- Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos

### 1987

- Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos

### 1988

- Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos
- campeão 9 de Octubre de Manta (D-29 f): a lista da RSSSF dá o Delfín, que nasceu em 1989 da franquia do 9 de Octubre de Manta

### 1989 1ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1989 2ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1990 1ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1990 2ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1991 1ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1991 2ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1992 1ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1992 2ª etapa

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1993

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1994

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1995

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1996

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1997

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1998

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 1999

- só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios

### 2000

- Clausura: a página da RSSSF lista os 90 confrontos, mas 30 sem placar ("X vs. Y"): entram os 60 com resultado; a tabela do Clausura (ecua00:654) conta os 18 jogos de cada clube. A tabela da página dá a cidade entre colchetes ("Deportivo [Quevedo]", "LDU [Portoviejo]"): os nomes se resolvem por ela.
- tabela publicada x jogos — ecua00:654: Audaz Octubrino tabela [18, 11, 3, 4, 25, 17] jogos [12, 7, 2, 3, 17, 14] — a outra tabela publicada (ecua00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — ecua00:654: LDU de Portoviejo tabela [18, 10, 4, 4, 28, 21] jogos [11, 7, 1, 3, 14, 12] — a outra tabela publicada (ecua00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — ecua00:654: Delfín tabela [18, 9, 2, 7, 24, 14] jogos [14, 7, 1, 6, 21, 13] — a outra tabela publicada (ecua00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — ecua00:654: Deportivo Saquisilí tabela [18, 9, 2, 7, 29, 24] jogos [12, 6, 1, 5, 19, 18] — a outra tabela publicada (ecua00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — ecua00:654: Deportivo Cuenca tabela [18, 8, 1, 9, 30, 28] jogos [11, 5, 1, 5, 22, 15] — a outra tabela publicada (ecua00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — ecua00:654: Universidad Católica de Quito tabela [18, 5, 7, 6, 23, 25] jogos [12, 5, 3, 4, 16, 15] — a outra tabela publicada (ecua00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — ecua00:654: Panamá tabela [18, 6, 3, 9, 21, 23] jogos [12, 5, 2, 5, 15, 14] — a outra tabela publicada (ecua00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — ecua00:654: Esmeraldas Petrolero tabela [18, 6, 3, 9, 22, 27] jogos [13, 5, 2, 6, 20, 19] — a outra tabela publicada (ecua00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — ecua00:654: Deportivo Quevedo tabela [18, 6, 1, 11, 13, 29] jogos [12, 2, 1, 9, 9, 27] — a outra tabela publicada (ecua00) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — ecua00:654: Santa Rita de Vinces tabela [18, 4, 6, 8, 16, 23] jogos [11, 2, 4, 5, 9, 15] — a outra tabela publicada (ecua00) fecha com os jogos: o erro é desta tabela

### 2001

- só a tabela (Wikipédia em espanhol): nenhuma fonte tem os jogos

### 2002

- Universidad Católica e Deportivo Saquisilí: a página tem 37 e 35 jogos (a tabela, 36 e 36): um jogo atribuído ao clube errado na página; Técnico Universitario e UD Juvenil: um resultado diferente da tabela.
- tabela publicada x jogos — ecua02:495: Técnico Universitario tabela [36, 17, 13, 6, 55, 36] jogos [36, 18, 12, 6, 55, 35] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — ecua02:495: Universidad Católica de Quito tabela [36, 16, 13, 7, 53, 35] jogos [37, 16, 13, 8, 52, 37] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — ecua02:495: Deportivo Saquisilí tabela [36, 13, 9, 14, 52, 56] jogos [35, 13, 9, 13, 52, 53] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — ecua02:495: UD Juvenil tabela [36, 9, 11, 16, 41, 53] jogos [36, 9, 10, 17, 40, 53] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: LDU de Portoviejo (fontes: RSSSF)
- decidido fora de campo — Esmeraldas Petrolero UD Juvenil (2002-09-21): awarded 0-2 as Esmeraldas are suspended due to debts to other Ecuadorian clubs

### 2003

- rebaixados: Esmeraldas Petrolero, UD Juvenil (fontes: RSSSF)
- decidido fora de campo — Audaz Octubrino Deportivo Quevedo (2003-07-12): awarded 2-0, match not played
- não jogado — Universidad Católica de Quito Deportivo Quevedo (2003-11-01)
- não jogado — Santa Rita de Vinces Macará (2003-11-01)
- não jogado — Deportivo Saquisilí UD Juvenil (2003-11-01)

### 2004

- rebaixados: Audaz Octubrino, Deportivo Saquisilí (fontes: RSSSF)
- decidido fora de campo — Deportivo Saquisilí Audaz Octubrino (2004-11-06): awarded 2-0, Audaz dns

### 2005 Apertura

- sem ocorrências

### 2005 Clausura

- Delfín e Santa Rita: um resultado (vitória x empate) diferente entre os jogos e a tabela da página.
- tabela publicada x jogos — ecua05:1119: Delfín tabela [18, 8, 2, 8, 29, 25] jogos [18, 7, 3, 8, 29, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — ecua05:1119: Santa Rita de Vinces tabela [18, 4, 7, 7, 21, 30] jogos [18, 4, 8, 6, 22, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Santa Rita de Vinces, Tungurahua SC (fontes: RSSSF)

### 2006 1ª etapa

- sem ocorrências

### 2006 2ª etapa

- sem ocorrências

### 2007

- rebaixados: Delfín (fontes: Wikipédia e RSSSF)

### 2008

- rebaixados: Brasilia (Equador), LDU de Cuenca (fontes: Wikipédia e RSSSF)

### 2009

- a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado); o Atlético Audaz tem "237" gols sofridos na tabela da 2ª etapa (erro de digitação de 27). A tabela da RSSSF fecha com os jogos.
- Deportivo Azogues 0-0 Imbabura (28/06/2009, rodada 18, ECU2-005): fica o 0-0 da RSSSF. A lista da Fecha 18 da Wikipédia em espanhol dá 2-0, mas a matriz de resultados da mesma página dá 0-0, e as duas tabelas publicadas da primeira etapa (RSSSF e Wikipédia em espanhol: Deportivo Azogues 18 8-3-7 26-21; Imbabura 18 7-6-5 23-22) só fecham com o 0-0 (com 2-0 seriam 9-2-7 28-21 e 7-5-6 23-24). Conferido 23/12/2026; jornal da época não achado.
- tabela publicada x jogos — wiki-es_2009:63: Independiente del Valle tabela [18, 9, 7, 2, 38, 18] jogos [18, 9, 7, 2, 39, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2009:63: Grecia de Chone tabela [18, 8, 5, 5, 24, 26] jogos [18, 8, 5, 5, 25, 27] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2009:743: Grecia de Chone tabela [18, 8, 5, 5, 28, 26] jogos [18, 7, 5, 6, 27, 27] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2009:743: Rocafuerte FC tabela [18, 6, 5, 7, 21, 20] jogos [18, 7, 5, 6, 21, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2009:743: Atlético Audaz tabela [18, 6, 4, 8, 17, 237] jogos [18, 6, 4, 8, 17, 27] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Aucas (fontes: Wikipédia e RSSSF)

### 2010

- rebaixados: Municipal Cañar, UT Equinoccial (fontes: RSSSF)
- abandonado/suspenso, sem valer — Municipal Cañar Deportivo Azogues (2010-03-13): abandoned in 79' due to fog

### 2011

- só as tabelas (RSSSF e Wikipédia em espanhol): nenhuma fonte tem os jogos
- rebaixados: Atlético Audaz, LDU de Portoviejo (fontes: Wikipédia)

### 2012

- Espoli, na tabela da 2ª etapa: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado); a outra tabela da página fecha.
- tabela publicada x jogos — wiki-es_2012:1911: Espoli tabela [10, 4, 2, 4, 12, 13] jogos [10, 4, 1, 5, 12, 13] — a outra tabela publicada (wiki-es_2012) fecha com os jogos: o erro é desta tabela
- rebaixados: Rocafuerte FC, Valle del Chota (fontes: Wikipédia)
- decidido fora de campo — Rocafuerte FC 2-0 Valle del Chota (2012-11-24): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2013

- UT Cotopaxi x Espoli (um resultado invertido) e Grecia (1 gol): a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado).
- tabela publicada x jogos — wiki-es_2013:276: UT Cotopaxi tabela [22, 7, 5, 10, 20, 25] jogos [22, 6, 5, 11, 18, 27] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013:276: Espoli tabela [22, 7, 4, 11, 22, 26] jogos [22, 8, 4, 10, 24, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — wiki-es_2013:1820: Grecia de Chone tabela [22, 5, 8, 9, 31, 36] jogos [22, 5, 8, 9, 30, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Ferroviarios de Durán, Grecia de Chone (fontes: Wikipédia)

### 2014

- Aucas e UT Cotopaxi, na tabela da 2ª etapa: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado); a outra tabela da página fecha.
- tabela publicada x jogos — wiki-es_2014:1964: Aucas tabela [22, 12, 7, 3, 32, 17] jogos [22, 12, 7, 3, 32, 18] — a outra tabela publicada (wiki-es_2014) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2014:1964: UT Cotopaxi tabela [22, 8, 4, 10, 34, 35] jogos [22, 8, 4, 10, 35, 36] — a outra tabela publicada (wiki-es_2014) fecha com os jogos: o erro é desta tabela
- rebaixados: Municipal Cañar, UT Cotopaxi (fontes: Wikipédia)

### 2015

- Tabela da 2ª etapa: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado) (falta um jogo de Gualaceo e Manta FC); a outra tabela da página fecha.
- tabela publicada x jogos — wiki-es_2015:2119: Fuerza Amarilla tabela [22, 10, 9, 3, 33, 19] jogos [22, 10, 9, 3, 34, 20] — a outra tabela publicada (wiki-es_2015) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2015:2119: Manta FC tabela [22, 9, 3, 10, 36, 20] jogos [22, 9, 3, 10, 33, 20] — a outra tabela publicada (wiki-es_2015) fecha com os jogos: o erro é desta tabela
- rebaixados: Deportivo Azogues, Deportivo Quevedo (fontes: Wikipédia)

### 2016

- rebaixados: Deportivo Quito, Espoli (fontes: Wikipédia)

### 2017

- América de Quito: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado).
- tabela publicada x jogos — wiki-es_2017:2036: América de Quito tabela [22, 8, 7, 7, 28, 22] jogos [22, 8, 7, 7, 27, 22] — a outra tabela publicada (wiki-es_2017) fecha com os jogos: o erro é desta tabela
- rebaixados: Colón de Portoviejo, Imbabura (fontes: Wikipédia)

### 2018

- LDU de Portoviejo e Clan Juvenil: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado).
- tabela publicada x jogos — wiki-es_2018:2022: LDU de Portoviejo tabela [22, 11, 5, 6, 28, 18] jogos [22, 11, 5, 6, 28, 19] — a outra tabela publicada (wiki-es_2018) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — wiki-es_2018:2022: Clan Juvenil tabela [22, 6, 5, 11, 23, 32] jogos [22, 6, 5, 11, 24, 32] — a outra tabela publicada (wiki-es_2018) fecha com os jogos: o erro é desta tabela
- rebaixado nas fontes (ficha da Wikipédia (es_2018)), mas joga a edição seguinte desta liga: Clan Juvenil, não marcado
- rebaixado nas fontes (ficha da Wikipédia (es_2018)), mas joga a edição seguinte desta liga: Gualaceo, não marcado

### 2019

- rebaixados: Clan Juvenil, LDU de Loja (fontes: Wikipédia)

### 2020

- rebaixados: Fuerza Amarilla, Santa Rita de Vinces (fontes: Wikipédia)

### 2021

- rebaixados: Atlético Porteño, LDU de Portoviejo (fontes: Wikipédia)

### 2022

- rebaixados: Atlético Santo Domingo, Olmedo (fontes: Wikipédia)
- decidido fora de campo — Libertad de Loja 0-3 América de Quito (2022-05-18): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2023

- rebaixados: América de Quito, Búhos ULVR (fontes: Wikipédia)

### 2024

- rebaixado nas fontes (ficha da Wikipédia (es_2024)), mas joga a edição seguinte desta liga: Chacaritas, não marcado
- rebaixado nas fontes (ficha da Wikipédia (es_2024)), mas joga a edição seguinte desta liga: Vargas Torres, não marcado
- decidido fora de campo — 9 de Octubre 0-3 Manta FC (2024-03-13): decidido fora de campo (W.O. ou mesa, nota da Wikipédia)

### 2025

- Gualaceo: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado).
- tabela publicada x jogos — wiki-es_2025:1888: Gualaceo tabela [32, 12, 10, 10, 39, 47] jogos [32, 12, 9, 11, 39, 47] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- rebaixados: Chacaritas, Imbabura (fontes: Wikipédia)

### 2026

- rebaixados: 22 de Julio, El Nacional (fontes: Wikipédia)

