# Segunda Divisão Venezuelana (`ven-2`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/ven-2/pacote/`, do código `coleta/ven-2/` e do relatório `docs/coleta/ven-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 48, de 1944 a 2026; 21 sem jogos.
- **Jogos:** 4295 (4280 com placar); **gols:** 11724; **gols com autor:** 2669 (23%); **cartões:** 0.
- **Clubes:** 147; **artilheiros:** 7 edições com artilheiro (7 linhas, com empates).
- **Classificação final:** 30 edições; **tabelas publicadas guardadas para conferência:** 682 linhas.
- **No banco:** sim; **último commit do pacote:** 9b13dd49c.
- **Observação da competição:** 2ª divisão venezuelana (Segunda División, hoje Liga FUTVE 2) de 1944 a 2026: a Segunda División amadora de 1944 e o título de 1962 (só o campeão), e a profissional desde 1979, uma edição por título da lista da RSSSF (1983, 1995/96 e 1999/00 sem torneio); 2025 e 2026 pela Wikipédia em espanhol. Times reservas dos clubes da 1ª entram como clube à parte ("<clube> (reservas)"). Jogos de 2000/01 em diante (2010/11 sem o Clausura; 2015, 2016, 2018, 2019, 2024 e 2025 só com as fases finais); antes, o campeão e o vice, com as tabelas de 1991/92 a 1993/94.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 2ª divisão venezuelana (ven-2, Segunda División, hoje Liga FUTVE 2): o 2º nível de cada época (escopo A,
aprovado pelo Guilherme em 16/12/2026), 48 edições de 1944 a 2026.

- 1944: a "Segunda División 1944" da era amadora (RSSSF, venez43.html: só o campeão, La Salle);
- 1962: o Unión Deportiva Canarias, campeão pela Wikipédia em espanhol (historial do artigo "Segunda División de
  Venezuela"; sem outra fonte e sem detalhe);
- 1979 a 2024: uma edição por título da lista de campeões da RSSSF (venez2champ.html, que diz que 1979 foi a primeira
  edição profissional); 1983, 1995/96 e 1999/00 sem torneio (a Wikipédia dá o Llaneros de Guanare campeão de 1995/96, mas
  o Llaneros jogou a 1ª divisão de 1995/96: página venez96.html da RSSSF; fica a lista da RSSSF);
- 2025 e 2026: pela Wikipédia em espanhol (a lista da RSSSF vai até 2024; D-30: edição terminada entra).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção "Second Level" / "Segunda División A" das páginas
  anuais da ven-1 (data/coleta/ven-1/rsssf/, só leitura), com as linhas do texto puro (rsssf_sul.texto): 2000/01 a 2010/11.
  A Segunda División B (o 3º nível de 2006/07 a 2011/12) fica de fora.
- wiki: chave da página da Wikipédia em espanhol (data/coleta/ven-2/wikipedia/es_<chave>.txt): 2011/12 a 2026.
- tabelas: trechos da RSSSF lidos só pelas tabelas (1991/92 a 1993/94, edições sem jogos).
```

**Fontes:** RSSSF (seção da 2ª divisão das páginas anuais em `data/coleta/ven-1/rsssf/`): base de jogos de 2000/01 a 2010/11, com fases, grupos, rodadas, datas e autores dos gols, e tabelas publicadas (conferência). Wikipédia em espanhol (páginas "Segunda División de Venezuela <ano>", `data/coleta/ven-2/wikipedia/`): jogos e tabelas de 2011/12 a 2026; a ficha de cada página é a segunda fonte do campeão e do vice. A ESPN e o ogol não têm a 2ª divisão venezuelana.

**Clubes:** a identidade segue a da ven-1 (`coleta/ven-1/clubes_ven.py`): nome novo na mesma cidade é o mesmo clube; licença comprada ou mudança de cidade é outro clube (detalhe em `coleta/ven-2/clubes_ven2.py`).

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da classificação. A classificação é a tabela publicada que fecha com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista ficam em 1º e 2º. Pontos por vitória: 2 até 1994/95 e 3 a partir de 1995/96.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 16.
- **Edições com alguma tabela divergente** (10; motivo no relatório, na edição): 2007/08, 2011/12, 2012/13, 2013/14, 2014/15, 2015, 2016, 2017, 2023, 2026.
- **Edições sem tabela para conferir** (22): 1944, 1962, 1979, 1980, 1981, 1982, 1984, 1985, 1986, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1996/97, 1997/98, 1998/99, 2020.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): 2009/10 (257 de 256).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1940s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1960s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 8 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 10 | 1789 | 99% | 0% | 99% | 0% | 0% | 0% | 52% | 0.0 |
| 2010s | 10 | 1521 | 23% | 0% | 12% | 3% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 985 | 100% | 0% | 90% | 8% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1944 a 1990/91:  clubes
- 1991/92: 8 clubes
- 1992/93: 6 clubes
- 1993/94: 8 clubes
- 1994/95 a 1998/99:  clubes
- 2000/01: 9 clubes
- 2001/02: 10 clubes
- 2002/03: 12 clubes
- 2003/04: 13 clubes
- 2004/05: 11 clubes
- 2005/06 a 2006/07: 16 clubes
- 2007/08: 12 clubes
- 2008/09: 16 clubes
- 2009/10: 17 clubes
- 2010/11: 20 clubes
- 2011/12: 24 clubes
- 2012/13 a 2013/14: 20 clubes
- 2014/15: 19 clubes
- 2015: 18 clubes
- 2016 a 2017: 24 clubes
- 2018: 21 clubes
- 2019: 20 clubes
- 2020: 12 clubes
- 2021: 18 clubes
- 2022: 20 clubes
- 2023 a 2025: 16 clubes
- 2026: 17 clubes

**Pontos por vitória:**

- 1944 a 1994/95: 2
- 1996/97 a 2026: 3

**Nome oficial:**

- 1944 a 1991/92: Segunda División <ano>
- 1992/93 a 1993/94: Segunda División A <ano>
- 1994/95 a 2014/15: Segunda División <ano>
- 2015: Segunda División <ano> (Torneo de Adecuación)
- 2016 a 2024: Segunda División <ano>
- 2025 a 2026: Liga FUTVE 2 <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1944 a 1998/99: sem jogos (só a tabela final)
- 2000/01: pontos corridos
- 2001/02: pontos corridos + mata-mata + pontos corridos + desempate
- 2002/03: pontos corridos + mata-mata + desempate
- 2003/04: pontos corridos + mata-mata + pontos corridos + mata-mata + desempate
- 2004/05: pontos corridos + mata-mata + desempate
- 2005/06: pontos corridos + mata-mata + pontos corridos
- 2006/07: 2 grupos + mata-mata + pontos corridos
- 2007/08: pontos corridos + mata-mata + pontos corridos + mata-mata
- 2008/09 a 2009/10: pontos corridos + mata-mata
- 2010/11: 2 grupos + pontos corridos
- 2011/12: 3 grupos + pontos corridos
- 2012/13 a 2014/15: 2 grupos + pontos corridos
- 2015: pontos corridos
- 2016: 2 grupos + mata-mata
- 2017: 2 grupos + 3 grupos + mata-mata
- 2018 a 2019: mata-mata
- 2020: pontos corridos + mata-mata
- 2021: 2 grupos + pontos corridos + mata-mata
- 2022: 2 grupos + mata-mata
- 2023: 2 grupos + mata-mata + 2 grupos + mata-mata
- 2024 a 2025: mata-mata
- 2026: 2 grupos + pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 2001/02: Apertura (liga); Apertura: Final (mata_mata, ida_volta); Clausura (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2002/03: Apertura (liga); Clausura (liga); Apertura: Final (mata_mata, jogo_unico); Clausura: Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2003/04: Apertura (liga); Apertura: Final (mata_mata, ida_volta); Clausura (liga); Clausura: Final (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2004/05: Apertura (liga); Clausura (liga); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2005/06: Apertura (liga); Apertura: Final (mata_mata, ida_volta); Clausura (liga)
- 2006/07: Primeira fase (grupos, 2 grupos); Apertura: Final (mata_mata, jogo_unico); Clausura (liga)
- 2007/08: Apertura (liga); Apertura: Final (mata_mata, jogo_unico); Clausura (liga); Clausura: Final (mata_mata, jogo_unico)
- 2008/09: Apertura (liga); Clausura (liga); Final (mata_mata, jogo_unico)
- 2009/10: Apertura (liga); Clausura (liga); Final (mata_mata, jogo_unico)
- 2010/11: Clausura (grupos, 2 grupos); Apertura (liga); Fase final (liga)
- 2011/12: Apertura (grupos, 3 grupos); Clausura (liga)
- 2012/13: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2013/14: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2014/15: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2016: Quadrangulares finais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2017: Hexagonal final (grupos, 2 grupos); Grupo do rebaixamento (grupos, 3 grupos); Final (mata_mata, ida_volta)
- 2020: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2021: Primeira fase (grupos, 2 grupos); Fase preliminar (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2022: Primeira fase (grupos, 2 grupos); Fase final (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2023: Apertura (grupos, 2 grupos); Apertura: Quartas de final (mata_mata, ida_volta); Apertura: Semifinal (mata_mata, ida_volta); Apertura: Final (mata_mata, ida_volta); Clausura (grupos, 2 grupos); Clausura: Quartas de final (mata_mata, ida_volta); Clausura: Semifinal (mata_mata, ida_volta); Clausura: Final (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2024: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2025: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2026: Primeira fase (grupos, 2 grupos); Fase preliminar (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 26 edições
- RSSSF: 4 edições

**Observações das edições:**

- 1944: era amadora: a RSSSF (venez43.html) só dá o campeão, La Salle
- 1962: campeão pela Wikipédia em espanhol (historial do artigo "Segunda División de Venezuela"), sem outra fonte; a lista da RSSSF começa em 1979
- 1979: primeira edição profissional (RSSSF); só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1980: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1981: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1982: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1984: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1985: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1986: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1986/87: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1987/88: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1988/89: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1989/90: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1990/91: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1991/92: só a tabela da liguilla final e o desempate do 2º lugar (RSSSF)
- 1992/93: só as tabelas da primeira fase e da fase final (RSSSF)
- 1993/94: só as tabelas do Torneo Apertura e do Torneo Oficial (RSSSF)
- 1994/95: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1996/97: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1997/98: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 1998/99: só o campeão e o vice (lista da RSSSF); sem jogos nem tabelas nas fontes
- 2010/11: Apertura pela RSSSF; Clausura e quadrangular final ("Serie Final") pela Wikipédia em espanhol
- 2015: Torneo de Adecuación: semestre de transição para o calendário anual
- 2025: campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2024)
- 2026: campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2024; D-30: a temporada terminou em 06/12/2026)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Deportivo Galicia: 3
- Llaneros de Guanare: 3
- Falcón FC (Venezuela): 2
- Universidad de Los Andes: 2
- Trujillanos: 2
- Portuguesa FC: 2
- Atlético Venezuela: 2
- Ureña SC: 2
- Yaracuyanos: 2
- La Salle: 1
- Unión Deportiva Canarias: 1
- Atlético San Cristóbal: 1
- Mineros de Guayana: 1
- Caracas FC: 1
- CS Marítimo: 1
- Pepeganga Margarita: 1
- Valencia FC: 1
- Salineros de Araya: 1
- El Vigía FC: 1
- Unión Deportiva Lara: 1
- Nacional Táchira: 1
- Nueva Cádiz: 1
- Zulianos: 1
- Unión Atlético El Vigía: 1
- UD Marítimo: 1
- Aragua FC: 1
- Atlético El Vigía: 1
- Zulia FC: 1
- Unión Atlético Trujillo: 1
- Tucanes de Amazonas: 1
- Monagas SC: 1
- Metropolitanos: 1
- Estudiantes de Caracas SC: 1
- Hermanos Colmenárez: 1
- Titanes FC: 1
- Angostura FC: 1
- Barquisimeto SC: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1944 | La Salle | — |
| 1962 | Unión Deportiva Canarias | — |
| 1979 | Falcón FC (Venezuela) | Atlético Portuguesa |
| 1980 | Falcón FC (Venezuela) | Unión Deportiva Valera |
| 1981 | Atlético San Cristóbal | Petroleros del Zulia |
| 1982 | Mineros de Guayana | Atlético Portuguesa |
| 1984 | Caracas FC | Atlético Anzoátegui |
| 1985 | CS Marítimo | Atlético Portuguesa |
| 1986 | Universidad de Los Andes | Deportivo Galicia |
| 1986/87 | Pepeganga Margarita | Peninsulares de Araya |
| 1987/88 | Deportivo Galicia | Minervén |
| 1988/89 | Trujillanos | Maracaibo FC |
| 1989/90 | Valencia FC | Monagas SC |
| 1990/91 | Salineros de Araya | Industriales del Caroní |
| 1991/92 | Deportivo Galicia | Llaneros de Guanare |
| 1992/93 | El Vigía FC | Maracaibo FC |
| 1993/94 | Unión Deportiva Lara | Marinos de Sucre |
| 1994/95 | Universidad de Los Andes | Atlético Zamora |
| 1996/97 | Nacional Táchira | Valencia FC |
| 1997/98 | Nueva Cádiz | Atlético Zamora |
| 1998/99 | Llaneros de Guanare | Trujillanos |
| 2000/01 | Deportivo Galicia | Portuguesa FC |
| 2001/02 | Zulianos | Carabobo FC |
| 2002/03 | Unión Atlético El Vigía | Unión Lara |
| 2003/04 | UD Marítimo | Deportivo Anzoátegui |
| 2004/05 | Aragua FC | Deportivo Maracaibo |
| 2005/06 | Portuguesa FC | Atlético Zamora |
| 2006/07 | Atlético El Vigía | Guaros de Lara |
| 2007/08 | Zulia FC | Minervén |
| 2008/09 | Unión Atlético Trujillo | SD Centro Ítalo |
| 2009/10 | Atlético Venezuela | Caracas FC (reservas) |
| 2010/11 | Llaneros de Guanare | Tucanes de Amazonas |
| 2011/12 | Atlético Venezuela | Portuguesa FC |
| 2012/13 | Tucanes de Amazonas | Carabobo FC |
| 2013/14 | Portuguesa FC | Metropolitanos |
| 2014/15 | Ureña SC | Estudiantes de Caracas SC |
| 2015 | Monagas SC | Deportivo JBL Zulia |
| 2016 | Metropolitanos | Atlético Socopó |
| 2017 | Estudiantes de Caracas SC | GV Maracay |
| 2018 | Llaneros de Guanare | LALA FC |
| 2019 | Yaracuyanos | GV Maracay |
| 2020 | Hermanos Colmenárez | Universidad Central |
| 2021 | Titanes FC | Atlético La Cruz |
| 2022 | Angostura FC | Anzoátegui FC |
| 2023 | Ureña SC | Bolívar SC |
| 2024 | Yaracuyanos | Anzoátegui FC |
| 2025 | Trujillanos | Titanes FC |
| 2026 | Barquisimeto SC | Deportivo Lara |

**Rebaixados marcados na classificação:** 38 em 11 edições (só onde a tabela publicada marca a queda); quem mais caiu: Deportivo Anzoátegui (reservas) (2), Caracas FC (reservas) (2), Zamora FC (reservas) (2), Atlético Turén (1), América FC (Venezuela) (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1993/94: Unión Deportiva Lara +2
- 1993/94: Deportivo Tuy +1
- 1993/94: Minervén (reservas) +1
- 2023: Yaracuyanos -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ven-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 12)

- **2020 · wiki-es_2020:440:** [gm = 2, gv = 1] VEN2-012: 2-1 pelo Soccerway (data/coleta/ven-2/soccerway/) e pela tabela do grupo A da página (a lista da Wikipédia dá 2-0)
- **2020 · wiki-es_2020:468:** [gm = 2, gv = 0] VEN2-012: 2-0 pelo Soccerway (data/coleta/ven-2/soccerway/) e pela tabela do grupo A da página (a lista da Wikipédia dá 1-0)
- **2020 · wiki-es_2020:473:** [gm = 1, gv = 1] VEN2-012: 1-1 pelo Soccerway (data/coleta/ven-2/soccerway/) e pela tabela do grupo A da página (a lista da Wikipédia dá 0-1)
- **2010/11 · wiki-es_2010-11:1058:** [data = 2011-05-29] VEN2-014: data da 3.ª jornada (29/05/2011); a página repete a da 2.ª (22/05), dia em que os dois clubes já têm outro jogo
- **2010/11 · wiki-es_2010-11:1088:** [data = 2011-06-05] VEN2-014: data da 4.ª jornada (05/06/2011); a página repete a da 1.ª (15/05), dia em que os dois clubes já têm outro jogo
- **2026 · wiki-es_2026:1941:** [descartado] VEN2-002: Atlético El Vigía 1-1 Barquisimeto SC (rodada 32, 30/09/2026); não está no Soccerway (data/coleta/ven-2/soccerway/), e sem ele a tabela oficial do grupo (Liga FUTVE) fecha nas 9 linhas
- **2026 · wiki-es_2026:1947:** [descartado] VEN2-002: Real Frontera 1-2 Atlético Barinas (rodada 32, 30/09/2026); não está no Soccerway (data/coleta/ven-2/soccerway/), e sem ele a tabela oficial do grupo (Liga FUTVE) fecha nas 9 linhas
- **2026 · wiki-es_2026:1953:** [descartado] VEN2-002: Deportivo Lara 0-1 Ureña SC (rodada 32, 30/09/2026); não está no Soccerway (data/coleta/ven-2/soccerway/), e sem ele a tabela oficial do grupo (Liga FUTVE) fecha nas 9 linhas
- **2026 · wiki-es_2026:1970:** [descartado] VEN2-002: Atlético El Vigía 2-4 Barquisimeto SC (03/10/2026) está com o mando invertido: no Soccerway (data/coleta/ven-2/soccerway/) é Barquisimeto SC 2-4 Atlético El Vigía, que fecha a tabela oficial; entra o do Soccerway
- **2026 · wiki-es_2026:1977:** [descartado] VEN2-002: Deportivo Lara 4-0 Real Frontera é da 32ª rodada, em 30/09/2026 (Soccerway (data/coleta/ven-2/soccerway/)); a página o põe na 33ª, em 04/10; entra o do Soccerway
- **2026 · wiki-es_2026:2561:** [data = 2026-11-28] VEN2-006: data pelo Soccerway (data/coleta/ven-2/soccerway/)
- **2026 · wiki-es_2026:2576:** [data = 2026-12-06, pen_m = 6, pen_v = 5] VEN2-006: data pelo Soccerway (data/coleta/ven-2/soccerway/); pênaltis 6-5 para o Barquisimeto SC pela Liga FUTVE (data/coleta/ven-2/ligafutve/) ("VUELTA: Barquisimeto 1-0 Lara (p. 6-5)") e pela notícia da liga de 06/12/2026 ("sellaron el 6-5 final")

### Tabelas da página que não são da edição (`TABELAS_FORA`, 4)

- **2024 · wiki-es_2024:218:** VEN2-001: a tabela "Apertura" (14 jogos) é a 1ª metade da fase regular, que a tabela "Clausura" (28 jogos) já tem inteira
- **2024 · wiki-es_2024:264:** VEN2-001: a tabela "Apertura" (14 jogos) é a 1ª metade da fase regular, que a tabela "Clausura" (28 jogos) já tem inteira
- **2025 · wiki-es_2025:230:** VEN2-017: a fase regular vai pela tabela oficial da Liga FUTVE (data/coleta/ven-2/ligafutve/); a da Wikipédia tem erros de digitação (Angostura FC com 27 pontos, são 22)
- **2025 · wiki-es_2025:332:** VEN2-017: a fase regular vai pela tabela oficial da Liga FUTVE (data/coleta/ven-2/ligafutve/); a da Wikipédia tem erros de digitação (Real Frontera com 2 derrotas, são 12; Ureña SC 5-10-13, é 4-10-14)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 39)

- **1944:** Era amadora: a página da RSSSF de 1943/44 (venez43.html) diz só "Segunda División 1944 — Champions: La Salle". Entra pelo escopo A (o 2º nível de cada época).
- **1962:** O Unión Deportiva Canarias campeão vem só do historial do artigo "Segunda División de Venezuela" da Wikipédia em espanhol (sem vice, sem página da temporada); a lista da RSSSF começa em 1979 ("the 1979 edition was the first"). Entra pelo escopo A, com a fonte única anotada.
- **1979:** A RSSSF (venez79.html) dá os 8 participantes e só o primeiro jogo (Aragua FC 1-1 "Lara", sem dizer se é o Endeca-Lara ou o Polisport-Lara): o jogo fica de fora. Sem jogos nem tabelas nas fontes: o campeão e o vice são os da lista da RSSSF (venez2champ.html).
- **1980:** O vice é o Unión Deportiva Valera na lista da RSSSF; a Wikipédia em espanhol dá a Unión Deportiva Lara: fica a RSSSF. Sem jogos nem tabelas nas fontes: o campeão e o vice são os da lista da RSSSF (venez2champ.html).
- **1986/87:** VEN2-023 (D-129 A, 16/12/2026): o Peninsulares de Araya (vice) e o Salineros de Araya (campeão de 1990/91) seguem como clubes separados até uma 2ª fonte (só a Wikipédia em inglês os junta).
- **1990/91:** VEN2-023 (D-129 A, 16/12/2026): o Salineros de Araya (campeão) e o Peninsulares de Araya (vice de 1986/87) seguem como clubes separados até uma 2ª fonte (só a Wikipédia em inglês os junta).
- **1991/92:** Só a tabela da liguilla final e o desempate do 2º lugar (Llaneros x UD Falcón) na RSSSF (venez92.html).
- **1992/93:** Só as tabelas da primeira fase e da fase final (venez93.html).
- **1992/93:** VEN2-009 (D-127 A, 16/12/2026): o El Vigía FC (campeão) e o Unión Atlético El Vigía (campeão de 2002/03) seguem separados até uma 2ª fonte; o Atlético El Vigía (2006/07 em diante) comprou outra licença (RSSSF venez07). Na ven-copa, o "El Vigía" de 2014 em diante passou a ser o Atlético El Vigía, como na ven-1 e na ven-2.
- **1993/94:** Só as tabelas do Torneo Apertura (com jogos não disputados) e do Torneo Oficial (venez94.html).
- **1994/95:** A página da RSSSF de 1994/95 traz o "Torneo Ascenso y Permanencia", que mistura clubes da 1ª e da 2ª divisão (a final ULA x Atlético Zamora é a do título da lista): fica de fora. Sem jogos nem tabelas nas fontes: o campeão e o vice são os da lista da RSSSF (venez2champ.html).
- **1996/97:** O "Torneo de Promoción 1997" da página da RSSSF mistura clubes da 1ª e da 2ª divisão (o Nacional Táchira, campeão da lista, ganhou o triangular): fica de fora. Sem jogos nem tabelas nas fontes: o campeão e o vice são os da lista da RSSSF (venez2champ.html).
- **2004/05:** Os "Aspirantes 2004-05 (Third Level)" da página (linha 1401 em diante) são o 3º nível: ficam de fora. A tabela do Clausura (venez05:1033) dá 20 jogos ao Aragua FC e ao Deportivo Maracaibo, que têm 22 na página (a final do Clausura): a tabela é só da fase de pontos.
- **2004/05:** VEN2-015 (parte 3b): a 1ª fase se chama "Ascenso" na página, mas é o Torneo Apertura ("Apertura Champions: Deportivo Maracaibo", venez05:1026): fase "Apertura"; a final do ano ("Ascenso Final 2004-05", Aragua FC 2-0 e 3-2 Deportivo Maracaibo, 08 e 14/05/2005) é a fase "Final" (antes ficava na 22ª rodada do Clausura).
- **2003/04:** VEN2-015 (parte 3b): a "Final" de dezembro de 2003 (venez04:826, UD Marítimo x Unión Lara FC, "Apertura winners: UD Marítimo") é a final do Torneo Apertura: fase "Apertura: Final"; a "Final" do ano é a de maio de 2004 ("Final 2003-04", UD Marítimo x Deportivo Anzoátegui).
- **2006/07:** VEN2-015 (parte 3b): a "Final" de 29/11/2006 ("Apertura Final", venez07:1040, Deportivo Anzoátegui 2-1 Llaneros) é a final do Apertura: fase "Apertura: Final". VEN2-022: os grupos da 1ª fase com o nome da página ("Centro-Occidental" e "Centro-Oriental"; antes "A" e "B").
- **2006/07:** VEN2-010 (parte 3b): o título e o acesso saem da tabela do Clausura (a última fase de liga, 10 clubes, venez07:1061): abaixo do campeão e do vice, a ordem dela, e depois os que não jogaram o Clausura; a final do Apertura não passa mais à frente.
- **2006/07:** VEN2-016 (D-75, parte 3b): o artilheiro (22 gols) fica com a grafia da ficha da Wikipédia, "Zamir Valoyes" (o nome do jogador colombiano); a RSSSF escreve "Samir Baloyes" na lista (venez07:1358) e nos gols.
- **2005/06:** O "Torneo de Ascenso y Permanencia" (venez06, linha 1295 em diante) junta os últimos da 2ª divisão com os primeiros dos Aspirantes (3º nível): fica de fora (como os playoffs contra a 3ª divisão da 2ª argentina). O "Trujillanos FC" desta temporada é o time B (o Trujillanos jogou a 1ª divisão).
- **2005/06:** VEN2-010 (parte 3b): o título e o acesso saem da tabela do Clausura ("Championship Zone", 10 clubes, venez06:1009): abaixo do campeão e do vice, a ordem dela, e depois os que não jogaram o Clausura; a final do Apertura (UPEL Nacional x Deportivo Galicia) não passa mais à frente.
- **2007/08:** Os jogos do América FC (a EF San Tomé levada a Barcelona) e do Caracas FC B com W.O. contam na tabela da RSSSF de outro jeito (sem o jogo ou com os gols do campo); as outras linhas que não fecham são de 1 gol ou de um resultado entre a tabela e os jogos da página: a tabela da RSSSF não bate com os resultados da própria página (sem outra fonte com os jogos).
- **2010/11:** A página da RSSSF de 2010/11 só tem o Torneo Apertura (o Clausura e a final ficam só no título): o Clausura e o quadrangular final ("Serie Final", campeão Llaneros de Guanare) vêm da Wikipédia em espanhol. Na matriz do Clausura há jogos sem placar ("PC"), que ficam de fora.
- **2011/12:** Diferenças de gols em 5 linhas do Apertura: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (diferenças de 1 gol ou de um resultado; sem outra fonte com os jogos).
- **2012/13:** A "Serie de Promoción y Permanencia" (os últimos da 2ª com os primeiros da Segunda División B, o 3º nível) fica de fora. O "Mineros de Guayana" da Serie de Ascenso é o time B (o Mineros jogou a 1ª). a tabela da Wikipédia em espanhol não bate com os resultados da própria página (diferenças de 1 gol ou de um resultado; sem outra fonte com os jogos).
- **2013/14:** A "Serie de Promoción y Permanencia" fica de fora (como em 2012/13). a tabela da Wikipédia em espanhol não bate com os resultados da própria página (diferenças de 1 gol ou de um resultado; sem outra fonte com os jogos).
- **2014/15:** O "Torneo de Promoción y Permanencia 2015" fica de fora (como em 2012/13). a tabela da Wikipédia em espanhol não bate com os resultados da própria página (diferenças de 1 gol ou de um resultado; sem outra fonte com os jogos); faltam na página 2 jogos do grupo Centro-Occidental (Atlético Socopó e Policía de Lara).
- **2015:** Torneo de Adecuación: a fase de grupos só tem as tabelas na Wikipédia (os números delas entram na campanha); os jogos são os da Serie de Ascenso. A "Permanencia" (playoff com a Segunda B) fica de fora.
- **2015:** VEN2-024 (D-128 A, 16/12/2026): o Torneo de Adecuación conta título na 2ª divisão (Monagas SC campeão, Deportivo JBL Zulia vice): a lista da RSSSF, a Wikipédia em espanhol e a em inglês contam, e o torneio deu acesso; a D-47 (a Adecuación 2015 sem título) vale só para a 1ª divisão.
- **2015:** VEN2-021 (parte 3b): a tabela da Serie de Ascenso (es_2015:492) agora é lida: Monagas SC 25, Deportivo JBL Zulia 17 (saldo +7) e UCV 17 (+4); o JBL é o vice e foi ao playoff de promoção contra o penúltimo da 1ª. Os jogos da página dão 18 pontos à UCV: a diferença é o Atlético Socopó 1-1 UCV de 14/11/2015 (es_2015:894), que a tabela conta como vitória de 1-0 do Socopó (fecham as duas linhas; sem outra fonte com os jogos, fica o placar da lista): a ordem fica JBL 2º (vice da lista e da tabela) e UCV 3º. O playoff do JBL não está na página nem na ven-1.
- **2016:** A fase de grupos só tem a tabela na Wikipédia; os jogos são os dos quadrangulares finais e da final.
- **2016:** VEN2-005 (parte 3b): a fase de grupos vai pela "Tabla acumulada 2016" de cada grupo (Apertura + Clausura, 28 jogos; Occidental, Central e Oriental, 24 clubes; antes não era lida e a classificação tinha só os 8 dos quadrangulares); a tabela geral de 24 clubes da mesma seção repete as três e fica de fora.
- **2017:** As tabelas dos hexagonais finais da Wikipédia param na 9ª rodada; os jogos da página têm as 10 rodadas (cada clube tem um jogo a mais que a tabela). O "Atlético Falcón" dos jogos é o UA Falcón das tabelas e o "Zamora FC" do grupo do rebaixamento é o time B. A fase de grupos só tem as tabelas.
- **2018:** A Wikipédia só tem as tabelas da fase de grupos e a final (os números das tabelas entram na campanha).
- **2019:** A Wikipédia só tem as tabelas do Apertura e do Clausura e a final.
- **2023:** Duas tabelas da Wikipédia diferem de 1 gol ou de um resultado dos jogos da página; a outra tabela da mesma fase fecha com os jogos.
- **2024:** A Wikipédia só tem as tabelas e o mata-mata. VEN2-001 (parte 3b): a tabela "Clausura" de cada grupo é a fase regular inteira (28 jogos), igual clube a clube à tabela oficial da Liga FUTVE nas 14 linhas que a página da liga mostra (ela perdeu as dos dois promovidos, Yaracuyanos e Anzoátegui FC; revisao/VEN2/oficial_x_pacote.txt); a "Apertura" (14 jogos) é a 1ª metade dela e sai. Antes as duas eram somadas (48 jogos para os finalistas).
- **2025:** A Wikipédia só tem as tabelas da fase regular e parte do mata-mata. Parte 3b: a fase regular vai pelas tabelas oficiais da Liga FUTVE (as da Wikipédia têm 3 linhas com erro de digitação: VEN2-017) e o mata-mata pelo quadro da fase final da Liga FUTVE (14 jogos: 8 das quartas, 4 das semifinais e a final), com as datas do Soccerway (VEN2-003). A Wikipédia lia as semifinais como quartas, não lia as quartas (moldes numa linha só) e dava a final 1-0 e 3-1 sem datas; a Liga FUTVE e o Soccerway dão Titanes FC 1-2 Trujillanos (08/11/2025) e Trujillanos 2-1 Titanes FC (16/11/2025). O campeão (Trujillanos) e o vice (Titanes FC) são os mesmos.
- **2026:** Final Absoluta: Deportivo Lara 1-0 Barquisimeto SC (28/11/2026) e Barquisimeto SC 1-0 Deportivo Lara (06/12/2026), 6-5 nos pênaltis para o Barquisimeto SC (Liga FUTVE e Soccerway; VEN2-006). Antes, sem datas nem pênaltis (a Wikipédia não dá).
- **2026:** VEN2-002 (parte 3b): a fase regular vai pelos jogos da Wikipédia (que vêm sem grupo e param antes do fim) e por 31 jogos do Soccerway (as rodadas que a página não tem; 10 deles W.O. contra o CS Marítimo, 0-3), com o grupo de cada jogo pelas tabelas oficiais da Liga FUTVE (Centro-Occidental, 9 clubes, 32 jogos; Centro-Oriental, 8 clubes, 28 jogos). No Centro-Occidental, as rodadas 32 e 33 da página estão trocadas (5 jogos saem, ver as correções) e o grupo fecha com a tabela oficial nas 9 linhas. No Centro-Oriental faltam 4 jogos do CS Marítimo (contra Monagas SC B, Aragua FC, Deportivo Miranda e Atlético Ávila: derrotas pela tabela oficial, que dá ao Marítimo 28 jogos, 5-5-18, 16-55; nenhuma fonte baixada tem o mando e a data): ficam de fora, e as 5 linhas desses clubes não fecham por um jogo. As tabelas da Wikipédia (es_2026:2025 e 2140) são de antes da última rodada (31 e 27 jogos) e não entram.

### Identidade dos clubes

Regras em `coleta/ven-2/clubes_ven2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da 2ª divisão venezuelana (ven-2): as regras daqui vêm antes das da Copa Venezuela (coleta/ven-copa/clubes_copa.py) e
da 1ª divisão (coleta/ven-1/clubes_ven.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de anos.

Times reservas de clubes da 1ª ("Deportivo Táchira B", "Caracas FC B", "Caracas "B"") entram como clube à parte,
"<clube> (reservas)", como na 2ª divisão argentina e na colombiana.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Venezuela)"; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (21):** 1944 a 1998/99: o campeão e o vice da lista; 1991/92 a 1993/94 com as tabelas da RSSSF.
- **Edições sem jogos** (21): 1944, 1962, 1979, 1980, 1981, 1982, 1984, 1985, 1986, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1996/97, 1997/98, 1998/99.
- **Décadas com menos da metade dos gols com autor:** 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 16/12/2026 (fase 3 do plano único, 2ª divisão da Venezuela; escopo A: o 2º nível de cada época, 1944-2026). Ainda não está no banco.
- Sem jogos: 1944-1998/99 (só o campeão e o vice; 1991/92 a 1993/94 com as tabelas). Jogos parciais: 2010/11 (Clausura pela Wikipédia, com jogos sem placar), 2015, 2016, 2018, 2019, 2024 e 2025 (a fase regular só com tabelas). Fonte que resolveria: jornais da época (Meridiano, El Nacional) e a FVF.
- Terceira fonte pedida: como foi decidido o título de 2026 (1-1 no agregado da final, sem pênaltis na Wikipédia); o campeão de 1962 (só a Wikipédia); o vice de 1980 (RSSSF Unión Deportiva Valera, Wikipédia Unión Deportiva Lara).
- Artilheiros só de 2002/03 a 2016 (ficha da Wikipédia); de 2017 em diante a ficha não traz.
- Sem autores dos gols de 2008/09 em diante (a RSSSF e a Wikipédia não trazem); a ESPN e o ogol não têm a 2ª divisão.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/ven-2.md`):

- VEN2-001 (alta) B classificação (fase regular contada duas vezes) — 2024: A tabela 'Clausura' da es_2024 (linhas 310 e 356) é a fase regular inteira (28 jogos) e é igual, clube a clube, à tabela oficial da Liga FUTVE (14 de 14 linhas iguais; ex.: Trujillanos 28 10-15-3 35-24 45; CS Marítimo 28
- VEN2-002 (alta) B classificação + C jogos (fase regular de 2026 incompleta) — 2026: Tabelas oficiais da fase regular (Liga FUTVE): Occidental Lara 32 21-7-4 56-24 70, Barquisimeto 32 16-8-8 56, Yaracuyanos 55, Ureña 48, Zamora B 46, El Vigía 44, Puerto Cabello B 34, Atl. Barinas 32, Real Frontera 15; Ce
- VEN2-003 (alta) A/C mata-mata e final de 2025 — 2025: Liga FUTVE (fase final 2025): quartas Aragua 0-0 Miranda / Miranda 2-1 Aragua; Titanes 1-0 Barquisimeto / Barquisimeto 2-1 Titanes (pên. 2-4); Real Frontera 0-1 Trujillanos / Trujillanos 0-0 Real Frontera; Dynamo 1-0 Mar
- VEN2-004 (alta) B rebaixados — 2005/06; 2008/09 a 2018: Wikipédia es (ficha 'Descendidos' e tabelas 'Descendidos a la Tercera División' da temporada seguinte; revisao/VEN2/descensos_wiki.txt) e a ausência na temporada seguinte do próprio pacote (revisao/VEN2/acesso_queda.txt)
- VEN2-005 (alta) B classificação de 2016 só com 8 clubes — 2016: es_2016: 'Tabla acumulada 2016' por grupo (linhas 407-968: Occidental, Central, Oriental, 24 clubes, 28 jogos) e a ficha 'descendidos = Deportivo La Guaira B, Arroceros de Calabozo, Mineros de Guayana B, Policía de Lara'
- VEN2-006 (media) C final de 2026: pênaltis e datas — 2026: Liga FUTVE: 'IDA: Lara 1-0 Barquisimeto / VUELTA: Barquisimeto 1-0 Lara (p. 6-5)'; notícia de 06/12/2026 'Barquisimeto se impuso en penales' ('sellaron el 6-5 final'); Soccerway: 28/11/2026 e 06/12/2026 | SUGESTÃO: datas
- VEN2-007 (media) E identidade: Deportivo Miranda = Deportivo Italia — 2021-2026: Wikipédia es, artigo 'Deportivo Miranda Fútbol Club': 'fundado el 18 de agosto de 1948 en Caracas bajo el nombre «Deportivo Italia» ... transferido en 2010 a ... Petare, en el estado Miranda ... «Deportivo Petare» ... En
- VEN2-008 (media) E nome único: Falcón FC x Falcon FC (Brasil) — 1979; 1980: Pela D-35 o painel compara os nomes sem acento, caixa e pontuação: 'falconfc' junta os dois (caso do 'Nautico'); no banco, clube_id 8531 (VEN) e 1294 (BRA) | SUGESTÃO: nome único 'Falcón FC (Venezuela)' (como 'América FC
- VEN2-009 (media) E identidade: os 'El Vigía' — 1992/93; 2001/02-2005/06; 2017-2025 (ven-copa): RSSSF venez07: 'Atlético El Vigía FC [*2] bought the license of Deportivo ItalMaracaibo' (separado pela D-29 a, certo); o El Vigía FC some da ven-1 depois de 2000/01 e o 'El Vigía' aparece na 2ª de 2001/02 (venez02); a W
- VEN2-010 (media) B ordem abaixo do pódio (D-02) — 2005/06; 2006/07: RSSSF: o título e o acesso saem da tabela do Clausura ('Championship Zone'), a última fase de liga: 2005/06 1 Portuguesa, 2 Zamora, 3 Unión Lara 37, 4 Anzoátegui 30, 5 UPEL Nacional 23, 6 Caracas B, 7 UCLA, 8 Italchacao,
- VEN2-011 (media) B punição — 2023: es_2023 (linha 260): 'Las resoluciones 039-2022 y 016-2023 del Consejo de Honor de la FVF establecen la deducción de 6 puntos al club Yaracuyanos'; Liga FUTVE 1ª etapa: Yaracuyanos 13 6-4-3 16 pts (6 a menos) | SUGESTÃO:
- VEN2-012 (media) C placares — 2020: Soccerway: 1-1, 2-0 e 2-1; a tabela do grupo A da própria es_2020 fecha com o Soccerway (Academia Rey 3-3-4 7-8, Angostura 1-5-4 6-9, UCV 10-4, Llaneros 14-8) e não com o pacote (3-2-5 5-8; 2-4-4 6-8; 9-4; 14-6); a mesma
- VEN2-013 (media) C datas '[Mês ?]' herdadas — 2001/02; 2002/03; 2005/06: RSSSF: '[Dec ?]' (venez02 linha 455), '[Sep ?]' (venez06 linha 673) e '[Oct ?]' (venez03 linha 604): mês sem o dia; o leitor herdou a data do bloco anterior (mês errado nos dois primeiros). '[date?]' já fica sem data (ce
- VEN2-014 (media) C datas impossíveis — 2010/11: es_2010-11: os dois jogos estão na '3.ª Jornada' (29/05) e na '4.ª Jornada' (05/06), mas com a data das jornadas 2 e 1 (erro de cópia da página) | SUGESTÃO: 2011-05-29 e 2011-06-05 (datas das jornadas), com observação, o
- VEN2-015 (media) B/C nomes de fase das finais — 2003/04; 2004/05; 2006/07: RSSSF venez04: 'Final ... Apertura winners: UD Marítimo' e 'Final 2003-04 ... Champions and promoted: UD Marítimo'; venez05: 'Apertura Champions: Deportivo Maracaibo', 'Ascenso Final 2004-05 ... Champions: Aragua FC'; ve
- VEN2-016 (media) D artilheiros com uma fonte — 2007/08; 2010/11 a 2016: Batem com o 'Topscorers' da RSSSF: 2002/03 Morr 12, 2003/04 J. F. Gutiérrez 26, 2004/05 Carneiro 27, 2005/06 Heiber Díaz 19, 2006/07 Baloyes 22, 2008/09 Copete 15, 2009/10 Ripley 17. Sem 2ª fonte: 2007/08 (a RSSSF só dá 
- VEN2-017 (baixa) B tabelas publicadas com erro de digitação — 2018; 2019; 2025: Os erros são da Wikipédia (V+E+D != J); Liga FUTVE 2025: Real Frontera 28 11-5-12 38; Angostura 28 5-7-16 22 | SUGESTÃO: 2025 pela tabela oficial; 2018/2019: corrigir pelo que fecha (pontos e saldo) e anotar; fonte: http
- VEN2-018 (baixa) B ordem das fases — 2001/02; 2005/06; 2007/08; 2010/11; 2017; 2023: Pelas datas: Apertura (ago-dez) antes do Clausura (jan-mai) e a final do Apertura (dez) antes do Clausura (revisao/VEN2/varredura_saida.txt, 'fase fora de ordem') | SUGESTÃO: ordenar as fases pela data do 1º jogo (Apertu
- VEN2-019 (baixa) C datas que faltam (o Soccerway tem) — 2022; 2024; 2025: Soccerway: 2022 semis 28/09, 29/09 e 02/10; 2024 quartas 26-27/10 e 30/10-03/11, semis 09-10/11 e 16-17/11; 2025 quartas 10-19/10, semis 25/10-02/11, final 08 e 16/11 (revisao/VEN2/sw_x_pacote2.txt); 2011-2015 sem fonte 
- VEN2-020 (baixa) C mando — 2021: Soccerway: 20/10 AIFI 2-1 Real Frontera ('1/8-finals'), 28/08 Yaracuy 2-1 Llaneros, 16/10 Llaneros 1-2 Yaracuy: o mesmo resultado com o mando trocado; a Wikipédia (base do pacote) dá o outro mando; sem 3ª fonte | SUGESTÃ
- VEN2-021 (baixa) B tabela da fase final de 2015 — 2015: es_2015 (linha 491): 1 Monagas 25, 2 JBL 10 5-2-3 14-7 17, 3 UCV 10 5-2-3 15-11 17 (vice pelo saldo; o JBL foi ao playoff de promoção contra o penúltimo da 1ª); a tabela não fecha com os jogos da página da UCV (1 resulta
- VEN2-022 (baixa) C grupos com nome genérico (PAR2-007 herdado) — 2006/07: RSSSF venez07: 'Group Centro-Occidental' e 'Group Centro-Oriental' (os clubes do pacote estão certos em cada grupo; não há grupo falso como no PAR2-007) | SUGESTÃO: o nome do grupo da página; mexer em: coleta/ven-2/impor
- VEN2-023 (baixa) E identidade: Peninsulares x Salineros de Araya — 1986/87; 1990/91: Wikipédia en, 'Titles by team': 'Peninsulares 1 título (1990–91), vice 1986–87' (trata como um clube); a RSSSF e a Wikipédia es dão os dois nomes sem dizer se é o mesmo | SUGESTÃO: pergunta VEN2-D3 (recomendação: separad
- VEN2-024 (baixa) A título do Torneo de Adecuación 2015 (D-47) — 2015: Para a 2ª divisão, a RSSSF (venez2champ), a Wikipédia es (historial, '36.º') e a en (nº 36) contam o título do Monagas | SUGESTÃO: pergunta VEN2-D2 (recomendação: manter o título, com nota de que a D-47 é da 1ª)

## 10. Arquivos e comandos

Código em `coleta/ven-2/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas das temporadas da 2ª divisão venezuelana (2000/01 a 2026; os |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da ven-2: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_ven2.py` | Clubes da 2ª divisão venezuelana (ven-2): as regras daqui vêm antes das da Copa Venezuela (coleta/ven-copa/clubes_copa.py) e |
| `conferir.py` | Conferência de cada edição da ven-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 2ª divisão venezuelana (ven-2, Segunda División, hoje Liga FUTVE 2): o 2º nível de cada época (escopo A, |
| `explicacoes.py` | Correções e explicações da coleta da 2ª divisão venezuelana (ven-2), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes da 2ª divisão venezuelana (Segunda División, hoje Liga FUTVE 2) e grava o pacote em |
| `ler_rsssf.py` | Lê os jogos de cada edição da ven-2: trechos da seção da 2ª divisão ("Second Level", "Segunda División A") das páginas |
| `ligafutve.py` | Liga FUTVE (ligafutve.org, a liga oficial), fonte da ven-2 achada pela revisão de 16/12/2026 (VEN2-002, VEN2-003, |
| `soccerway.py` | Soccerway (fonte da ven-2 achada pela revisão de 16/12/2026: VEN2-002, VEN2-003, VEN2-006, VEN2-019): o feed de |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da ven-2 (data/coleta/ven-2/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/ven-2/wikipedia/es_<chave>.txt): cópia do leitor da col-2 com as fases da |

- Fontes baixadas: `data/coleta/ven-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/ven-2/pacote/`; relatório: `docs/coleta/ven-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ven-2/baixar_wikipedia.py
python coleta/ven-2/importar.py
python coleta/ven-2/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py ven-2 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

