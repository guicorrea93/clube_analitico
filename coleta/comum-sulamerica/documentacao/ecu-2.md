# Segunda Divisão Equatoriana (`ecu-2`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/ecu-2/pacote/`, do código `coleta/ecu-2/` e do relatório `docs/coleta/ecu-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 76, de 1967 Costa a 2026; 44 sem jogos.
- **Jogos:** 5403 (5399 com placar); **gols:** 13536; **gols com autor:** 0 (0%); **cartões:** 0.
- **Clubes:** 88; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 40 edições; **tabelas publicadas guardadas para conferência:** 551 linhas.
- **No banco:** ainda não; **último commit do pacote:** c2307357.
- **Observação da competição:** 2ª divisão equatoriana de 1967 a 2025, com o torneio de cada época: Segunda División (1967-1970, 1973 e 1983-1988) e Serie B (1971-1972, 1974-1982 e 1989 em diante). Uma edição por título da lista da RSSSF: as etapas com campeão próprio (1972, 1974, 1976-1982, 1989-1992, 2005, 2006) são edições à parte. Jogos de 1971, 1972, 1982 (parcial), 2000, 2002-2010 e 2012-2025; os outros anos com o campeão e o vice (e a tabela, quando há).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 2ª divisão equatoriana (ecu-2): o 2º nível de cada época, 1967-2025 (escopo A, ok do Guilherme em 02/12/2026),
uma edição por título da lista da RSSSF (ecua2champ.html, até 2024; 2025 pela Wikipédia em espanhol):
- Segunda División: 1967 (Sierra e Costa, dois campeões), 1968-1970 (só torneios provinciais para definir o acesso), 1973
  e 1983-1988 (anos em que a Serie B foi unificada com a Segunda);
- Serie B: 1971-1972, 1974-1982 e 1989-2025. Quando o ano teve duas etapas com título (1972, 1974, 1976-1982, 1989-1992,
  2005 Apertura e Clausura, 2006), cada etapa é uma edição (Edicao.etapa filtra os jogos e as tabelas dela); de 2007 em
  diante as etapas são fases da edição anual.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção "Serie B"/"Second Level" das páginas anuais da ecu-1
  (data/coleta/ecu-1/rsssf/, só leitura): 2000, 2002-2010;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/ecu-2/wikipedia/es_<chave>.txt): jogos de 1971, 1972, 1982
  (parcial), 2012-2025; tabelas (conferência) e, sem jogos, a tabela como classificação (2001, 2011, Segunda 1983-1988);
- tabelas: trechos da RSSSF lidos só pelas tabelas (2011, 2012, 2018).
As páginas da Wikipédia de 1973-2008 têm os moldes de resultados e de tabela vazios: essas edições entram só com o campeão.
```

**Fontes:** RSSSF (seção da Serie B das páginas anuais em `data/coleta/ecu-1/rsssf/`): jogos de 2000 e 2002-2010, tabelas e a lista de campeões e vices. Wikipédia em espanhol (`data/coleta/ecu-2/wikipedia/`, páginas "Campeonato Ecuatoriano de Fútbol Serie B <ano>", "Serie B de Ecuador <ano>" e "Segunda Categoría de Ecuador <ano>"): jogos de 1971, 1972, 1982 (parcial) e 2012-2025, tabelas e segunda fonte do campeão. A liga `ecu.2` da ESPN não tem jogos; o ogol não tem a 2ª divisão.

**Clubes:** a identidade segue a ecu-1, a ecu-copa e o artigo da Wikipédia em espanhol linkado nas páginas: River Plate Ecuador é o Guayaquil City; Independiente José Terán, o Independiente del Valle; Puerto Quito, o Atlético Santo Domingo; Centro Juvenil Deportivo, o Juvenil de Esmeraldas. O Independiente Juniors (filial do Independiente del Valle, vice em 2022) é clube à parte.

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão e os desempates começam por "Desempate" e não contam na tabela; quem só joga desempates fica fora da classificação. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 14.
- **Edições com alguma tabela divergente** (14; motivo no relatório, na edição): 1971, 1982 1ª etapa, 1982 2ª etapa, 2000, 2002, 2005 Clausura, 2009, 2012, 2013, 2014, 2015, 2017, 2018, 2025.
- **Edições sem tabela para conferir** (48): 1967 Costa, 1967 Sierra, 1968, 1969, 1970, 1972 1ª etapa, 1972 2ª etapa, 1973, 1974 1ª etapa, 1974 2ª etapa, 1975, 1976 1ª etapa, 1976 2ª etapa, 1977 1ª etapa, 1977 2ª etapa, 1978 1ª etapa, 1978 2ª etapa, 1979 1ª etapa, 1979 2ª etapa, 1980 1ª etapa, 1980 2ª etapa, 1981 1ª etapa, 1981 2ª etapa, 1983, 1984, 1985, 1986, 1987, 1988, 1989 1ª etapa, 1989 2ª etapa, 1990 1ª etapa, 1990 2ª etapa, 1991 1ª etapa, 1991 2ª etapa, 1992 1ª etapa, 1992 2ª etapa, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2001, 2011, 2019, 2020.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): 2003 (180 de 177), 2010 (265 de 264).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 16 | 178 | 6% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 14 | 76 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 13 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 12 | 1680 | 90% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 2279 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 1190 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1967 Costa a 1970: 0 clubes
- 1971 a 1972 2ª etapa: 8 clubes
- 1973 a 1981 2ª etapa: 0 clubes
- 1982 1ª etapa: 8 clubes
- 1982 2ª etapa a 1985: 5 clubes
- 1986: 4 clubes
- 1987 a 1988: 6 clubes
- 1989 1ª etapa a 1999: 0 clubes
- 2000 a 2009: 10 clubes
- 2010 a 2018: 12 clubes
- 2019 a 2024: 10 clubes
- 2025 a 2026: 12 clubes

**Pontos por vitória:**

- 1967 Costa a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1967 Costa: Segunda División <ano> – Costa
- 1967 Sierra: Segunda División <ano> – Sierra
- 1968 a 1970: Segunda División <ano>
- 1971: Serie B <ano>
- 1972 1ª etapa: Serie B <ano> – Primera Etapa
- 1972 2ª etapa: Serie B <ano> – Segunda Etapa
- 1973: Segunda División <ano>
- 1974 1ª etapa: Serie B <ano> – Primera Etapa
- 1974 2ª etapa: Serie B <ano> – Segunda Etapa
- 1975: Serie B <ano>
- 1976 1ª etapa: Serie B <ano> – Primera Etapa
- 1976 2ª etapa: Serie B <ano> – Segunda Etapa
- 1977 1ª etapa: Serie B <ano> – Primera Etapa
- 1977 2ª etapa: Serie B <ano> – Segunda Etapa
- 1978 1ª etapa: Serie B <ano> – Primera Etapa
- 1978 2ª etapa: Serie B <ano> – Segunda Etapa
- 1979 1ª etapa: Serie B <ano> – Primera Etapa
- 1979 2ª etapa: Serie B <ano> – Segunda Etapa
- 1980 1ª etapa: Serie B <ano> – Primera Etapa
- 1980 2ª etapa: Serie B <ano> – Segunda Etapa
- 1981 1ª etapa: Serie B <ano> – Primera Etapa
- 1981 2ª etapa: Serie B <ano> – Segunda Etapa
- 1982 1ª etapa: Serie B <ano> – Primera Etapa
- 1982 2ª etapa: Serie B <ano> – Segunda Etapa
- 1983 a 1988: Segunda División <ano>
- 1989 1ª etapa: Serie B <ano> – Primera Etapa
- 1989 2ª etapa: Serie B <ano> – Segunda Etapa
- 1990 1ª etapa: Serie B <ano> – Primera Etapa
- 1990 2ª etapa: Serie B <ano> – Segunda Etapa
- 1991 1ª etapa: Serie B <ano> – Primera Etapa
- 1991 2ª etapa: Serie B <ano> – Segunda Etapa
- 1992 1ª etapa: Serie B <ano> – Primera Etapa
- 1992 2ª etapa: Serie B <ano> – Segunda Etapa
- 1993 a 2004: Serie B <ano>
- 2005 Apertura: Serie B <ano> – Torneo Apertura
- 2005 Clausura: Serie B <ano> – Torneo Clausura
- 2006 1ª etapa: Serie B <ano> – Primera Etapa
- 2006 2ª etapa: Serie B <ano> – Segunda Etapa
- 2007 a 2026: Serie B <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1967 Costa a 1970: sem jogos (só a tabela final)
- 1971: pontos corridos + desempate
- 1972 1ª etapa a 1972 2ª etapa: pontos corridos
- 1973 a 1981 2ª etapa: sem jogos (só a tabela final)
- 1982 1ª etapa a 1982 2ª etapa: pontos corridos
- 1983 a 1999: sem jogos (só a tabela final)
- 2000: pontos corridos
- 2001: sem jogos (só a tabela final)
- 2002 a 2010: pontos corridos
- 2011: sem jogos (só a tabela final)
- 2012 a 2018: pontos corridos
- 2019: pontos corridos + mata-mata
- 2020 a 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1971: Primeira fase (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2000: Apertura (liga); Clausura (liga)
- 2004: Apertura (liga); Finalización (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 2005 Apertura: Apertura (liga); Apertura: Fase final (liga)
- 2005 Clausura: Clausura (liga); Clausura: Fase final (liga)
- 2007: Primera etapa (liga); Segunda etapa (liga); Fase final (liga)
- 2008: Primera etapa (liga); Segunda etapa (liga); Fase final (liga)
- 2009: Primera etapa (liga); Segunda etapa (liga)
- 2012: Primera etapa (liga); Segunda etapa (liga); Hexagonal final (liga)
- 2013: Primera etapa (liga); Segunda etapa (liga)
- 2014: Primera etapa (liga); Segunda etapa (liga)
- 2015: Primera etapa (liga); Segunda etapa (liga)
- 2016: Primera etapa (liga); Segunda etapa (liga)
- 2017: Primera etapa (liga); Segunda etapa (liga)
- 2018: Primera etapa (liga); Segunda etapa (liga)
- 2019: Primera etapa (liga); Segunda etapa (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2021: Primera etapa (liga); Segunda etapa (liga)
- 2022: Primera etapa (liga); Segunda etapa (liga)
- 2023: Primera etapa (liga); Segunda etapa (liga)
- 2024: Primera etapa (liga); Segunda etapa (liga)
- 2025: Primeira fase (liga); Grupo Descenso (liga); Grupo Ascenso (liga)
- 2026: Primeira fase (liga); Grupo Descenso (liga); Grupo Ascenso (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 26 edições
- Wikipédia: 7 edições
- RSSSF: 7 edições

**Observações das edições:**

- 1967 Costa: Segunda División (2º nível neste ano); zona Costa; só o campeão e o vice (lista da RSSSF)
- 1967 Sierra: Segunda División (2º nível neste ano); zona Sierra; só o campeão e o vice (lista da RSSSF)
- 1968: Segunda División (2º nível neste ano); de 1968 a 1974 só torneios provinciais para definir o acesso (RSSSF); só o campeão e o vice
- 1969: Segunda División (2º nível neste ano); de 1968 a 1974 só torneios provinciais para definir o acesso (RSSSF); só o campeão e o vice
- 1970: Segunda División (2º nível neste ano); de 1968 a 1974 só torneios provinciais para definir o acesso (RSSSF); só o campeão e o vice
- 1973: Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só o campeão e o vice (lista da RSSSF)
- 1974 1ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1974 2ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1975: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1976 1ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1976 2ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1977 1ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1977 2ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1978 1ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1978 2ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1979 1ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1979 2ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1980 1ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1980 2ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1981 1ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1981 2ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1983: Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos
- 1984: Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos
- 1985: Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos
- 1986: Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos
- 1987: Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos
- 1988: Segunda División (2º nível neste ano): a Serie B foi unificada com a Segunda; só as tabelas das zonas e do grupo final (Wikipédia em espanhol, "Segunda Categoría de Ecuador"), sem jogos
- 1989 1ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1989 2ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1990 1ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1990 2ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1991 1ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1991 2ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1992 1ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1992 2ª etapa: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1993: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1994: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1995: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1996: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1997: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1998: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 1999: só o campeão e o vice (lista da RSSSF): as páginas da Wikipédia deste ano têm os moldes de resultados e de tabela vazios
- 2001: só a tabela (Wikipédia em espanhol): nenhuma fonte tem os jogos
- 2011: só as tabelas (RSSSF e Wikipédia em espanhol): nenhuma fonte tem os jogos

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Macará: 6
- Técnico Universitario: 6
- LDU de Portoviejo: 5
- Aucas: 4
- LDU de Quito: 3
- Deportivo Quevedo: 3
- Universidad Católica de Quito: 3
- Olmedo: 3
- Deportivo Quito: 2
- 9 de Octubre: 2
- Deportivo Cuenca: 2
- Manta Sport: 2
- El Nacional: 2
- Juventus de Esmeraldas: 2
- Delfín: 2
- Espoli: 2
- Everest: 1
- Inecel: 1
- Brasil de Ambato: 1
- Audaz Octubrino: 1
- Carmen Mora: 1
- LDU de Cuenca: 1
- Bonita Banana: 1
- América de Quito: 1
- Emelec: 1
- Filanbanco: 1
- Esmeraldas Petrolero: 1
- 9 de Octubre de Manta: 1
- Juvenil de Esmeraldas: 1
- Green Cross: 1
- Santos de El Guabo: 1
- Panamá: 1
- Deportivo Azogues: 1
- Imbabura: 1
- Manta FC: 1
- Independiente del Valle: 1
- LDU de Loja: 1
- Mushuc Runa: 1
- Orense: 1
- Cumbayá: 1
- Vinotinto: 1
- Guayaquil City: 1
- Atlético Rojiblanco: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1967 Costa | Everest | Estibadores Navales |
| 1967 Sierra | Deportivo Quito | Politécnico |
| 1968 | Inecel | Estibadores Navales |
| 1969 | 9 de Octubre | Macará |
| 1970 | Brasil de Ambato | Olmedo |
| 1971 | Macará | Olmedo |
| 1972 1ª etapa | LDU de Portoviejo | Deportivo Quito |
| 1972 2ª etapa | Deportivo Cuenca | Universidad Católica de Quito |
| 1973 | LDU de Quito | Aucas |
| 1974 1ª etapa | LDU de Quito | América de Quito |
| 1974 2ª etapa | Aucas | Deportivo Quito |
| 1975 | Audaz Octubrino | 9 de Octubre |
| 1976 1ª etapa | Carmen Mora | Deportivo Quito |
| 1976 2ª etapa | LDU de Portoviejo | América de Quito |
| 1977 1ª etapa | LDU de Cuenca | Manta Sport |
| 1977 2ª etapa | Técnico Universitario | Deportivo Quito |
| 1978 1ª etapa | Bonita Banana | UD Valdez |
| 1978 2ª etapa | América de Quito | LDU de Quito |
| 1979 1ª etapa | Manta Sport | Aucas |
| 1979 2ª etapa | El Nacional | Everest |
| 1980 1ª etapa | Deportivo Quito | LDU de Cuenca |
| 1980 2ª etapa | LDU de Portoviejo | Deportivo Cuenca |
| 1981 1ª etapa | Emelec | 9 de Octubre |
| 1981 2ª etapa | Técnico Universitario | LDU de Portoviejo |
| 1982 1ª etapa | Deportivo Quevedo | Aucas |
| 1982 2ª etapa | Manta Sport | América de Quito |
| 1983 | Filanbanco | Esmeraldas Petrolero |
| 1984 | Esmeraldas Petrolero | Everest |
| 1985 | Macará | Juventus de Esmeraldas |
| 1986 | Aucas | Juvenil de Esmeraldas |
| 1987 | Juventus de Esmeraldas | Calvi |
| 1988 | 9 de Octubre de Manta | LDU de Cuenca |
| 1989 1ª etapa | Delfín | Universidad Católica de Quito |
| 1989 2ª etapa | Juventus de Esmeraldas | River Plate de Riobamba |
| 1990 1ª etapa | Universidad Católica de Quito | LDU de Portoviejo |
| 1990 2ª etapa | Juvenil de Esmeraldas | LDU de Loja |
| 1991 1ª etapa | Green Cross | LDU de Portoviejo |
| 1991 2ª etapa | Aucas | Espoli |
| 1992 1ª etapa | LDU de Portoviejo | Espoli |
| 1992 2ª etapa | Santos de El Guabo | Calvi |
| 1993 | Espoli | LDU de Portoviejo |
| 1994 | Olmedo | 9 de Octubre |
| 1995 | Deportivo Cuenca | Técnico Universitario |
| 1996 | Deportivo Quevedo | Calvi |
| 1997 | Panamá | Delfín |
| 1998 | Macará | Audaz Octubrino |
| 1999 | Técnico Universitario | LDU de Portoviejo |
| 2000 | LDU de Portoviejo | Delfín |
| 2001 | LDU de Quito | Deportivo Cuenca |
| 2002 | Técnico Universitario | Manta FC |
| 2003 | Olmedo | Macará |
| 2004 | Deportivo Quevedo | LDU de Loja |
| 2005 Apertura | Espoli | Manta FC |
| 2005 Clausura | Macará | Universidad Católica de Quito |
| 2006 1ª etapa | Deportivo Azogues | Universidad Católica de Quito |
| 2006 2ª etapa | Imbabura | Universidad Católica de Quito |
| 2007 | Universidad Católica de Quito | Espoli |
| 2008 | Manta FC | LDU de Portoviejo |
| 2009 | Independiente del Valle | Universidad Católica de Quito |
| 2010 | LDU de Loja | Imbabura |
| 2011 | Técnico Universitario | Macará |
| 2012 | Universidad Católica de Quito | Deportivo Quevedo |
| 2013 | Olmedo | Mushuc Runa |
| 2014 | Aucas | Guayaquil City |
| 2015 | Delfín | Fuerza Amarilla |
| 2016 | Macará | Clan Juvenil |
| 2017 | Técnico Universitario | Aucas |
| 2018 | Mushuc Runa | América de Quito |
| 2019 | Orense | LDU de Portoviejo |
| 2020 | 9 de Octubre | Manta FC |
| 2021 | Cumbayá | Gualaceo |
| 2022 | El Nacional | Independiente Juniors |
| 2023 | Macará | Imbabura |
| 2024 | Vinotinto | Manta FC |
| 2025 | Guayaquil City | Leones de Atuntaqui |
| 2026 | Atlético Rojiblanco | Vinotinto |

**Rebaixados marcados na classificação:** 13 em 8 edições (só onde a tabela publicada marca a queda); quem mais caiu: LDU de Portoviejo (1), Esmeraldas Petrolero (1), UD Juvenil (1), Audaz Octubrino (1), Deportivo Saquisilí (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1983: Santos de El Guabo -3
- 1984: Deportivo Cotopaxi +1
- 2006 1ª etapa: Esmeraldas Petrolero -4
- 2018: LDU de Loja -1
- 2018: Clan Juvenil -8

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ecu-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Divergências entre fontes já explicadas (`EXPLICACOES`, 14)

- **1971:** 4 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado); única fonte com os jogos.
- **1982 1ª etapa:** 3 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado); única fonte com os jogos.
- **1982 2ª etapa:** A Wikipédia traz 20 jogos da Segunda Etapa (parcial); Manta Sport: 1 gol a mais nos jogos que na tabela.
- **2000:** Clausura: a página da RSSSF lista os 90 confrontos, mas 30 sem placar ("X vs. Y"): entram os 60 com resultado; a tabela do Clausura (ecua00:654) conta os 18 jogos de cada clube. A tabela da página dá a cidade entre colchetes ("Deportivo [Quevedo]", "LDU [Portoviejo]"): os nomes se resolvem por ela.
- **2002:** Universidad Católica e Deportivo Saquisilí: a página tem 37 e 35 jogos (a tabela, 36 e 36): um jogo atribuído ao clube errado na página; Técnico Universitario e UD Juvenil: um resultado diferente da tabela.
- **2005 Clausura:** Delfín e Santa Rita: um resultado (vitória x empate) diferente entre os jogos e a tabela da página.
- **2009:** a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado); o Atlético Audaz tem "237" gols sofridos na tabela da 2ª etapa (erro de digitação de 27). A tabela da RSSSF fecha com os jogos.
- **2012:** Espoli, na tabela da 2ª etapa: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado); a outra tabela da página fecha.
- **2013:** UT Cotopaxi x Espoli (um resultado invertido) e Grecia (1 gol): a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado).
- **2014:** Aucas e UT Cotopaxi, na tabela da 2ª etapa: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado); a outra tabela da página fecha.
- **2015:** Tabela da 2ª etapa: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado) (falta um jogo de Gualaceo e Manta FC); a outra tabela da página fecha.
- **2017:** América de Quito: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado).
- **2018:** LDU de Portoviejo e Clan Juvenil: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado).
- **2025:** Gualaceo: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (1 gol ou um resultado).

### Identidade dos clubes

Regras em `coleta/ecu-2/clubes_ecu2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da 2ª divisão equatoriana (ecu-2): as regras daqui vêm antes das da Copa Ecuador (coleta/ecu-copa/clubes_copa.py) e da
1ª divisão (coleta/ecu-1/clubes_ecu.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de anos.

Times filiais de clubes da 1ª (o Independiente Juniors, do Independiente del Valle, vice em 2022) entram como clube à parte.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Equador)"; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (44):** as páginas da Wikipédia de 1973-2008 têm os moldes de resultados e de tabela vazios e a RSSSF só tem a Serie B de 2000 em diante: 1967-1970, 1973-1981, 1983-1999 e 2001 entram com o campeão e o vice (a Segunda de 1983-1988 e 2001 também com a tabela; 2011 só com as tabelas).
- **Fora do pacote:** as zonas provinciais da Segunda de 1983-1988 (clubes amadores; fica a fase final), a Segunda Categoría dos outros anos (3º nível) e a repescagem para a Copa Sul-Americana (2017, 2018).
- **Edições sem jogos** (44): 1967 Costa, 1967 Sierra, 1968, 1969, 1970, 1973, 1974 1ª etapa, 1974 2ª etapa, 1975, 1976 1ª etapa, 1976 2ª etapa, 1977 1ª etapa, 1977 2ª etapa, 1978 1ª etapa, 1978 2ª etapa, 1979 1ª etapa, 1979 2ª etapa, 1980 1ª etapa, 1980 2ª etapa, 1981 1ª etapa, 1981 2ª etapa, 1983, 1984, 1985, 1986, 1987, 1988, 1989 1ª etapa, 1989 2ª etapa, 1990 1ª etapa, 1990 2ª etapa, 1991 1ª etapa, 1991 2ª etapa, 1992 1ª etapa, 1992 2ª etapa, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2001, 2011.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 02/12/2026 (fase 3 do plano único, 2ª divisão do Equador, 5º no ranking FIFA da CONMEBOL; escopo A: o 2º nível de cada época). Ainda não está no banco.
- Sem jogos: 1967-1970, 1973-1981, 1983-1999 e 2001 (as páginas da Wikipédia de 1973-2008 têm os moldes de resultados e de tabela vazios; a RSSSF só tem a Serie B de 2000 em diante): entram com o campeão e o vice (a Segunda de 1983-1988 e 2001 também com a tabela; 2011 só com tabelas). 2000: o Clausura tem 30 dos 90 confrontos sem placar na RSSSF.
- Os promoções contra a 1ª divisão das etapas de 1974-1981 (2 a 3 jogos na Wikipédia) ficaram de fora: a página não diz de qual etapa são. Fonte que resolveria: jornais da época (El Universo, El Comercio).
- Sem autores dos gols (a RSSSF não traz na Serie B); a liga ecu.2 da ESPN não tem jogos; o ogol não tem a 2ª divisão.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/ecu-2.md`):

- ECU2-001 (alta) B classificação — 2000; 2014; 2015; 2016; 2017; 2018; 2021; 2022; 2023; 2024: A Wikipédia es usa a 'Tabla acumulada' (soma das etapas) para campeão, vice e acessos; somando os jogos do próprio pacote: 2018 Mushuc Runa 80, América 74 (+28), Fuerza Amarilla 74 (+8), Olmedo 72; 2022 El Nacional 63, I
- ECU2-002 (alta) A vice — 2018: Wikipédia es da temporada (ficha e texto): subcampeón América de Quito, que subiu como 2º da tabela acumulada; os 44 jogos do pacote dão América 74 pts e SG +28 contra Fuerza Amarilla 74 e +8; a lista es 'Serie B de Ecua
- ECU2-003 (alta) A campeão / E identidade — 1988: RSSSF ecua2champ: '1988 Delfín Sporting Club (Nueve de Octubre)'; Wikipédia es do Delfín: fundado em 01/03/1989 'tras la cesión de la franquicia del Club Deportivo 9 de Octubre de Manta'. O 1º da tabela é o 9 de Octubre 
- ECU2-004 (media) A vices que faltam — 1974-1981 (etapas), 1975, 1989-1992 (etapas), 1993-1999: A própria lista da RSSSF (ecua2champ, base da coleta) traz o vice dessas edições (ex.: 1974 1ª etapa América de Quito; 1993 LDU de Portoviejo; 1997 Delfín) e a Wikipédia es ('Serie B de Ecuador', Historial) também. | SUG
- ECU2-005 (media) C placar (amostra) — 2009: Wikipédia es 2009: 2-0. Amostra de 2009: 180 jogos casados, 179 iguais. | SUGESTÃO: conferir numa 3ª fonte (jornal El Universo/El Comercio) antes de mexer; fonte: https://es.wikipedia.org/wiki/Campeonato_Ecuatoriano_de_F
- ECU2-006 (baixa) E cidades — vários: Vários têm artigo na Wikipédia es (Audaz Octubrino: Machala; Chacaritas: Pelileo; Independiente Juniors: Sangolquí; Leones del Norte: Ibarra; Vargas Torres: Esmeraldas; Atlético Vinotinto: Quito). | SUGESTÃO: completar p
- ECU2-007 (baixa) A edição que falta — 2026: Wikipédia es 'Serie B de Ecuador', Historial: 2026 campeão Atlético Rojiblanco, vice Vinotinto Ecuador. | SUGESTÃO: incluir (D-01); mexer em: coleta/ecu-2/edicoes.py

## 10. Arquivos e comandos

Código em `coleta/ecu-2/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas da 2ª divisão equatoriana para data/coleta/ecu-2/wikipedia/: |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da ecu-2: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_ecu2.py` | Clubes da 2ª divisão equatoriana (ecu-2): as regras daqui vêm antes das da Copa Ecuador (coleta/ecu-copa/clubes_copa.py) e da |
| `conferir.py` | Conferência de cada edição da ecu-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 2ª divisão equatoriana (ecu-2): o 2º nível de cada época, 1967-2025 (escopo A, ok do Guilherme em 02/12/2026), |
| `explicacoes.py` | Correções e explicações da coleta da 2ª divisão equatoriana (ecu-2), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes da 2ª divisão equatoriana e grava o pacote em data/coleta/ecu-2/pacote/ e o relatório em docs/coleta/ecu-2.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da ecu-2: trechos da seção da 2ª divisão das páginas anuais da RSSSF (data/coleta/ecu-1/rsssf/, |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da col-2 (data/coleta/col-2/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/col-2/wikipedia/es_<chave>.txt): cópia do leitor da col-1 com as fases da |

- Fontes baixadas: `data/coleta/ecu-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/ecu-2/pacote/`; relatório: `docs/coleta/ecu-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ecu-2/baixar_wikipedia.py
python coleta/ecu-2/importar.py
python coleta/ecu-2/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py ecu-2 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

