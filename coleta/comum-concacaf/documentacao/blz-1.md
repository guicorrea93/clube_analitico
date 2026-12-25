# Campeonato Belizenho (`blz-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/blz-1/pacote/`, do código `coleta/blz-1/` e do relatório `docs/coleta/blz-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 55, de 1991 a 2026 Apertura; 4 sem jogos.
- **Jogos:** 2909 (2860 com placar); **gols:** 8729; **gols com autor:** 2098 (24%); **cartões:** 0.
- **Clubes:** 61; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 55 edições; **tabelas publicadas guardadas para conferência:** 409 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d253.
- **Observação da competição:** Liga nacional de Belize de 1991 (Semi-Pro League; depois BPFL, Premier Football League e Premier League of Belize) ao Apertura 2026, uma edição por título da lista de campeões da RSSSF (53 títulos, com o vice), e 2011 e 2020 Clausura, abandonados sem campeão. De 2009 em diante dois torneios por temporada (Apertura e Clausura). Até 1997/98 quase só o campeão; de 1998/99 em diante os jogos das páginas da RSSSF.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Belize (blz-1), uma por título, como na lista de campeões da RSSSF (tablesb/belizechamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): a liga nacional de 1991 (a 1ª temporada semiprofissional, "Belize
Semi-Pro Football League") ao Opening 2026/27, 53 títulos, e os 2 torneios abandonados (2011 Spring e 2019/20 Spring):

- 1991 a 2001/02 ("National Division"); 2002/03 a 2004 a BPFL ("BPFL Regent Challenge Champions Cup", a liga dissidente, com
  os clubes da liga nacional; o torneio "A" da federação fica de fora); 2005 a 2006 a "National League"; 2006 (a BPFL de
  agosto a dezembro de 2006, página belize07: aqui "2006/07", para não repetir o "2006" da National League) a 2011 a "RFG
  Insurance League/Belize Premier Football League"; 2012 em diante a "Premier League of Belize"; 2021/22 o "FFB Top League
  Tournament", que a substituiu (a RSSSF soma os títulos no total desde 2006);
- dois torneios por temporada de 2009 em diante (Spring e Fall; depois Opening e Closing): o Fall/Opening é "AAAA Apertura"
  (o ano em que começa) e o Spring/Closing é "AAAA Clausura", como as outras ligas da CONCACAF;
- a liga de Belize City (1919/20 a 1978/79), a Inter-District (1952 a 1979/80), os participantes da Copa dos Campeões (1984/85
  a 1990/91), o torneio "A" de 2002/03 e 2003/04, a Super League of Belize (liga não filiada à federação, de 2006 a 2011,
  que a lista da RSSSF não conta; D-221 B) e o Closing 2026/27 (em andamento) ficam de fora;
- o Opening de 2010/11, 2013/14 e 2014/15 termina no ano seguinte: ano_fim = o ano do último jogo (BLZ1-011; o rótulo fica).
```

**Edições:** 55, uma por título da liga nacional, como a lista de campeões da RSSSF (`belizechamp.html`, 53 títulos de 1991 ao Opening 2026/27, com o vice), e 2011 e 2020 Clausura, abandonados sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): de 2002/03 a 2004 a BPFL (a liga dissidente, com os clubes da liga nacional); 2021 Apertura e 2022 Clausura o FFB Top League, que substituiu a Premier League; de 2009 em diante o Fall/Opening é "AAAA Apertura" e o Spring/Closing "AAAA Clausura"; o "2006" da BPFL (agosto a dezembro) é "2006/07", como a página. Ficam de fora a liga de Belize City (1919/20 a 1978/79), a Inter-District (1952 a 1979/80), o torneio "A" da federação (2002/03 e 2003/04), as copas, a Super League of Belize (liga não filiada à federação, de 2006 a 2011; D-221 B) e o Clausura 2026/27, em andamento.

**Clubes:** nomes e identidades no começo de `coleta/blz-1/clubes_blz.py` (Verdes = Real Verdes = Hankook Verdes; Belmopan Bandits = Internacional FC = Belmopan FC; Griga United = Dangriga Jaguars = Grigamandala; San Pedro Sea Hawks = Ambergris Turquoise...; decisões de 24/12/2026: Nizhee Corozal = La Victoria (D-222), Benque Viejo DC United = o Benque Viejo United de 2005/06 e 2006, com o de 2022 em diante à parte (D-223), Freedom Fighters = Toledo Ambassadors, que a RSSSF dá como "possibly" o mesmo (D-224)).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 42.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 2000/01, 2003, 2005/06.
- **Edições sem tabela para conferir** (10): 1991, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 2012 Clausura, 2020 Clausura.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 5): 1991, 1995/96, 1996/97, 1997/98, 2012 Clausura.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2010 Clausura (64 de 63), 2018 Clausura (65 de 64), 2023 Clausura (64 de 62), 2026 Apertura (48 de 47).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 10 | 258 | 64% | 0% | 87% | 0% | 0% | 0% | 4% | 0.0 |
| 2000s | 14 | 1074 | 88% | 0% | 92% | 0% | 0% | 0% | 56% | 0.0 |
| 2010s | 19 | 1024 | 100% | 0% | 89% | 0% | 0% | 0% | 11% | 0.0 |
| 2020s | 12 | 553 | 100% | 0% | 90% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1991: 3 clubes
- 1991/92 a 1994/95: 0 clubes
- 1995/96: 7 clubes
- 1996/97: 5 clubes
- 1997/98: 6 clubes
- 1998/99 a 1999/00: 10 clubes
- 2000/01: 12 clubes
- 2001/02: 10 clubes
- 2002/03 a 2005: 8 clubes
- 2005/06: 14 clubes
- 2006: 10 clubes
- 2006/07: 6 clubes
- 2007: 12 clubes
- 2007/08: 9 clubes
- 2008: 10 clubes
- 2009 Clausura: 12 clubes
- 2009 Apertura: 6 clubes
- 2010 Clausura a 2010 Apertura: 8 clubes
- 2011 Clausura: 4 clubes
- 2012 Clausura a 2012 Apertura: 12 clubes
- 2013 Clausura: 8 clubes
- 2013 Apertura a 2014 Clausura: 7 clubes
- 2014 Apertura a 2015 Clausura: 9 clubes
- 2015 Apertura a 2016 Clausura: 6 clubes
- 2016 Apertura: 9 clubes
- 2017 Clausura a 2019 Apertura: 8 clubes
- 2020 Clausura: 7 clubes
- 2021 Apertura a 2022 Clausura: 6 clubes
- 2022 Apertura a 2024 Clausura: 8 clubes
- 2024 Apertura a 2025 Clausura: 6 clubes
- 2025 Apertura a 2026 Apertura: 7 clubes

**Pontos por vitória:**

- 1991 a 2026 Apertura: 3

**Nome oficial:**

- 1991 a 2008: Campeonato Belizenho <ano>
- 2009 Clausura: Campeonato Belizenho <ano> Clausura
- 2009 Apertura: Campeonato Belizenho <ano> Apertura
- 2010 Clausura: Campeonato Belizenho <ano> Clausura
- 2010 Apertura: Campeonato Belizenho <ano> Apertura
- 2011 Clausura a 2012 Clausura: Campeonato Belizenho <ano> Clausura
- 2012 Apertura: Campeonato Belizenho <ano> Apertura
- 2013 Clausura: Campeonato Belizenho <ano> Clausura
- 2013 Apertura: Campeonato Belizenho <ano> Apertura
- 2014 Clausura: Campeonato Belizenho <ano> Clausura
- 2014 Apertura: Campeonato Belizenho <ano> Apertura
- 2015 Clausura: Campeonato Belizenho <ano> Clausura
- 2015 Apertura: Campeonato Belizenho <ano> Apertura
- 2016 Clausura: Campeonato Belizenho <ano> Clausura
- 2016 Apertura: Campeonato Belizenho <ano> Apertura
- 2017 Clausura: Campeonato Belizenho <ano> Clausura
- 2017 Apertura: Campeonato Belizenho <ano> Apertura
- 2018 Clausura: Campeonato Belizenho <ano> Clausura
- 2018 Apertura: Campeonato Belizenho <ano> Apertura
- 2019 Clausura: Campeonato Belizenho <ano> Clausura
- 2019 Apertura: Campeonato Belizenho <ano> Apertura
- 2020 Clausura: Campeonato Belizenho <ano> Clausura
- 2021 Apertura: FFB Top League <ano> Apertura
- 2022 Clausura: FFB Top League <ano> Clausura
- 2022 Apertura: Campeonato Belizenho <ano> Apertura
- 2023 Clausura: Campeonato Belizenho <ano> Clausura
- 2023 Apertura: Campeonato Belizenho <ano> Apertura
- 2024 Clausura: Campeonato Belizenho <ano> Clausura
- 2024 Apertura: Campeonato Belizenho <ano> Apertura
- 2025 Clausura: Campeonato Belizenho <ano> Clausura
- 2025 Apertura: Campeonato Belizenho <ano> Apertura
- 2026 Clausura: Campeonato Belizenho <ano> Clausura
- 2026 Apertura: Campeonato Belizenho <ano> Apertura

**Formato** (fases na ordem, do edicoes.csv):

- 1991: jogos incompletos; mata-mata
- 1991/92: só o campeão e o vice
- 1992/93: só o campeão
- 1993/94 a 1994/95: só o campeão e o vice
- 1995/96: jogos incompletos; pontos corridos + mata-mata
- 1996/97: jogos incompletos; pontos corridos
- 1997/98: jogos incompletos; pontos corridos + mata-mata
- 1998/99 a 2006/07: pontos corridos + mata-mata
- 2007: 2 grupos + mata-mata
- 2007/08 a 2008: pontos corridos + mata-mata
- 2009 Clausura: 2 grupos + mata-mata
- 2009 Apertura a 2011 Clausura: pontos corridos + mata-mata
- 2012 Clausura: jogos incompletos; mata-mata
- 2012 Apertura a 2019 Apertura: pontos corridos + mata-mata
- 2020 Clausura a 2022 Clausura: pontos corridos
- 2022 Apertura a 2026 Apertura: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1991: Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 1995/96: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 1997/98: Fase final (liga); Final (mata_mata, ida_volta)
- 1998/99: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 1999/00: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2000/01: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2001/02: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2002/03: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2003: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2004: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2005: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2005/06: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2006: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2006/07: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2007: Primeira fase (grupos, 2 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2007/08: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2008: Primeira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2009 Clausura: Primeira fase (grupos, 2 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2009 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2010 Clausura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2010 Apertura: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2011 Clausura: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2012 Clausura: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2012 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2013 Clausura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2013 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2014 Clausura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2014 Apertura: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2015 Clausura: Primeira fase (liga); Fase final (liga); Final (mata_mata, ida_volta)
- 2015 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2016 Clausura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2016 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2017 Clausura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2017 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2018 Clausura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2018 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2019 Clausura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2019 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2022 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2023 Clausura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2023 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2024 Clausura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2024 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2025 Clausura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2025 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2026 Clausura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2026 Apertura: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 48 edições
- lista de campeões da RSSSF: 7 edições

**Observações das edições:**

- 1991: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1991/92: só o campeão (lista da RSSSF, belizechamp.html): a RSSSF não tem os jogos desta temporada
- 1992/93: só o campeão (lista da RSSSF, belizechamp.html): a RSSSF não tem os jogos desta temporada
- 1993/94: só o campeão e o vice (lista da RSSSF, belizechamp.html): a RSSSF não tem os jogos desta temporada
- 1994/95: só o campeão e o vice (lista da RSSSF, belizechamp.html): a RSSSF não tem os jogos desta temporada
- 1995/96: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1996/97: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1997/98: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2011 Clausura: campeonato abandonado (lista da RSSSF: "abandoned"), sem título; a classificação é a tabela da página no momento da parada
- 2012 Clausura: jogos incompletos: a página da RSSSF tem só as tabelas finais das zonas e os jogos dos playoffs (sem os jogos da fase regular)
- 2020 Clausura: campeonato abandonado (lista da RSSSF: "abandoned"), sem título; a classificação é a tabela da página no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Verdes FC: 11
- Belmopan Bandits: 9
- Juventus (Belize): 5
- Nizhee Corozal: 4
- Sagitún: 3
- Kulture Yabra: 3
- Belize Defence Force: 3
- Acros: 2
- New Site Erei: 2
- FC Belize: 2
- Police United (Belize): 2
- Altitude: 2
- Port Layola: 2
- Ilagulei: 1
- Placencia Assassins: 1
- San Pedro Pirates: 1
- Sem campeão: 2011 Clausura, 2020 Clausura

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1991 | Nizhee Corozal | Cemcol Milpros |
| 1991/92 | Nizhee Corozal | Kulture Yabra |
| 1992/93 | Acros | — |
| 1993/94 | Nizhee Corozal | Juventus (Belize) |
| 1994/95 | Acros | Juventus (Belize) |
| 1995/96 | Juventus (Belize) | Verdes FC |
| 1996/97 | Juventus (Belize) | — |
| 1997/98 | Juventus (Belize) | Acros |
| 1998/99 | Juventus (Belize) | San Pedro Dolphins |
| 1999/00 | Sagitún | Griga United |
| 2000/01 | Kulture Yabra | Belmopan Bandits |
| 2001/02 | Kulture Yabra | Juventus (Belize) |
| 2002/03 | Sagitún | Belmopan Bandits |
| 2003 | Kulture Yabra | Belmopan Bandits |
| 2004 | Sagitún | Juventus (Belize) |
| 2005 | Juventus (Belize) | Sagitún |
| 2005/06 | New Site Erei | Boca FC (Belize) |
| 2006 | New Site Erei | Verdes FC |
| 2006/07 | FC Belize | Wagiya |
| 2007 | FC Belize | Revolutionary Conquerors |
| 2007/08 | Verdes FC | Belize Defence Force |
| 2008 | Ilagulei | Nizhee Corozal |
| 2009 Clausura | Nizhee Corozal | Verdes FC |
| 2009 Apertura | Belize Defence Force | FC Belize |
| 2010 Clausura | Belize Defence Force | Georgetown Ibayani |
| 2010 Apertura | Belize Defence Force | Freedom Fighters |
| 2011 Clausura | — | — |
| 2012 Clausura | Placencia Assassins | Police United (Belize) |
| 2012 Apertura | Belmopan Bandits | Police United (Belize) |
| 2013 Clausura | Police United (Belize) | FC Belize |
| 2013 Apertura | Belmopan Bandits | FC Belize |
| 2014 Clausura | Belmopan Bandits | Police United (Belize) |
| 2014 Apertura | Belmopan Bandits | Police United (Belize) |
| 2015 Clausura | Verdes FC | Belmopan Bandits |
| 2015 Apertura | Police United (Belize) | Verdes FC |
| 2016 Clausura | Belmopan Bandits | Placencia Assassins |
| 2016 Apertura | Belmopan Bandits | Belize Defence Force |
| 2017 Clausura | Belmopan Bandits | Verdes FC |
| 2017 Apertura | Verdes FC | Belmopan Bandits |
| 2018 Clausura | Belmopan Bandits | Belize Defence Force |
| 2018 Apertura | Belmopan Bandits | Verdes FC |
| 2019 Clausura | San Pedro Pirates | Belmopan Bandits |
| 2019 Apertura | Verdes FC | Belmopan Bandits |
| 2020 Clausura | — | — |
| 2021 Apertura | Verdes FC | Altitude |
| 2022 Clausura | Verdes FC | Altitude |
| 2022 Apertura | Altitude | Verdes FC |
| 2023 Clausura | Verdes FC | San Pedro Pirates |
| 2023 Apertura | Altitude | Port Layola |
| 2024 Clausura | Port Layola | Verdes FC |
| 2024 Apertura | Port Layola | San Pedro Pirates |
| 2025 Clausura | Verdes FC | San Pedro Pirates |
| 2025 Apertura | Verdes FC | Progresso |
| 2026 Clausura | Verdes FC | Progresso |
| 2026 Apertura | Verdes FC | Napoles |

**Rebaixados marcados na classificação:** 7 em 4 edições (só onde a tabela publicada marca a queda); quem mais caiu: Jacintoville United (2), Southern United (Belize) (1), Juventud Benqueña (1), San Pedro Dolphins (1), Lazio (Belize) (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2000/01: Sagitún +3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/blz-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 18)

- **belize99 · 334:** «Championship Playoff» → «Championship Final»: a final, com o título do quadrangular
- **belize01 · 331:** «Championship Playoff» → «Championship Final»: a final, com o título do quadrangular
- **belize99 · 343:** «win 3-2 on aggregate» → «win 3 to 2 on aggregate»: frase lida como jogo
- **belize06a · 212:** «ew Site Erei» → «New Site Erei»: erro de digitação
- **belize99 · 43:** «(Sep 6)» → «[Sep 6]»: data entre parênteses
- **belize99 · 50:** «(Sep 13)» → «[Sep 13]»: data entre parênteses
- **belize99 · 71:** «(Oct 3)» → «[Oct 3]»: data entre parênteses
- **belize99 · 78:** «(Oct 11)» → «[Oct 11]»: data entre parênteses
- **belize99 · 85:** «(Oct 18)» → «[Oct 18]»: data entre parênteses
- **belize99 · 92:** «(Oct 25)» → «[Oct 25]»: data entre parênteses
- **belize99 · 99:** «(Nov 8)» → «[Nov 8]»: data entre parênteses
- **belize99 · 207:** «[all awarded matches apparently had a 0-0 score for the goal difference]» → «NB: all forfeits apparently counted 0-0 for the goal difference»: nota lida como nota do jogo de cima
- **belize00 · 210:** «Playoff First Round» → «[date unknown]»: rodada sem data
- **belize01 · 260:** «Playoff First Round» → «[date unknown]»: rodada sem data
- **belize07a · 227:** «o/w» → «l-w»: W.O. para o visitante ("o/w")
- **belize2019 · 265:** «[possibly awarded 3-0]» → «[possibly changed to 3-0]»: a tabela conta o placar de campo
- **belize09a · 329:** «record at withdrawal» → «(record at withdrawal:»: campanha de quem desistiu lida como linha da tabela
- **belize09a · 429:** «record at withdrawal» → «(record at withdrawal:»: campanha de quem desistiu lida como linha da tabela

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 15)

- **1998/99 · belize99:44:** [wo_v, gm = None, gv = None] pontos dados ao Juventud ("awarded to Juventud; originally 3-2")
- **1998/99 · belize99:52:** [wo_v, gm = None, gv = None] pontos dados ao Acros ("awarded to Acros; originally 2-2")
- **1998/99 · belize99:198:** [wo_m, gm = None, gv = None] W.O. para o Southern United ("Verdes dns due to transport problems")
- **1998/99 · belize99:202:** [wo_m, gm = None, gv = None] W.O. para o Juventus ("Juventus won by default")
- **2005/06 · belize06:133:** [wo_v] o Juventus desistiu: pontos ao Mango Creek
- **2005/06 · belize06:146:** [wo_m] o Juventus desistiu: pontos ao New Site Erei
- **2005/06 · belize06:159:** [wo_m] o Juventus desistiu: pontos ao Calcutta Bulls
- **2005/06 · belize06:172:** [wo_m] o Juventus desistiu: pontos ao San Pedro Seahawks
- **2005/06 · belize06:182:** [wo_m] o Juventus desistiu: pontos ao Wagiya
- **2005/06 · belize06:200:** [wo_m] o Juventus desistiu: pontos ao Belmopan United
- **2005/06 · belize06:222:** [wo_m] o Juventus desistiu: pontos ao Mango Creek
- **2005/06 · belize06:238:** [wo_m] o Juventus desistiu: pontos ao New Site Erei
- **2015 Apertura · belize2016:54:** [descartado] o FC Belize foi excluído antes de jogar ("excluded before playing a match"): o jogo marcado não conta
- **2005 · belize05:141:** [wo_v, gm = None, gv = None] vitória dada ao Calcutta Bulls ("awarded win to Bulls, originally 2-2"); a tabela da página conta o jogo sem gols
- **2009 Apertura · belize09a:374:** [anulado] o Nizhee Corozal desistiu e os jogos dele foram anulados ("Verdes walked off at 1-0; result stood; annulled")

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2022 Clausura · belize2022:227:** tabela das duas temporadas do FFB Top League juntas ("Overall Table", 20 jogos)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 30)

- **1991:** a 1ª temporada semiprofissional: a página tem só a semifinal e a final
- **1991:** o La Victoria (hoje Nizhee Corozal, D-222) é campeão de 1991 (final com o Cemcol Milpros, 15/12/1991) e de 1991/92 (final com o Yabra SC), como a RSSSF (belizechamp e belize91: duas finais, com adversários diferentes); a Wikipédia en (Belize Premier Football League) tem um título só, "1991–92"; ficam as duas edições da RSSSF (BLZ1-009; falta conferir no Amandala de dez/1991 e de 1992)
- **1991/92:** o La Victoria campeão de 1991 e de 1991/92, como a RSSSF; a Wikipédia en conta um título só ("1991–92"): ver 1991 (BLZ1-009)
- **1997/98:** a página tem só os jogos conhecidos do quadrangular e a final ("Championship Decider", melhor de três); a "Belize League Cup 1998", no fim da página, é uma copa e fica de fora
- **1998/99:** o empate sem placar "Southern U. drw Juventud (0-0?)" entra como empate sem placar conhecido ("emp"; a conferência conta o empate sem gols), e a tabela da página fecha com os jogos
- **1998/99:** a página avisa que a sua tabela tem erros nos gols ("there is an obvious mistake in the goals against"): fica a tabela calculada pela página ("Overall Table"), que fecha com os jogos
- **1998/99:** "La Victoria Dolphins" é o San Pedro Dolphins, que mudou para Corozal; "Midsouth FC" é o Sagitún da 1ª rodada (as notas da página)
- **1999/00:** o Belmopan Bandits tem dois jogos em 18/11/1999 na página (o adiado da 6ª rodada e o da 7ª): ficam as datas da página
- **1999/00:** o quadrangular final ("Playoffs", 10 jogos por clube) dá 3 pontos à vitória no tempo normal, 2 na morte súbita e 1 nos pênaltis (a página); a final teve um 3º jogo ("Playoff [Jun 18]") depois de 2-0 e 0-2
- **2000/01:** a linha do Sagitún na tabela tem 22 jogos e 12-6-3 (21 jogos): com os 45 pontos, são 13 vitórias, como nos jogos
- **2002/03:** a BPFL ("BPFL Regent Challenge Champions Cup"), a liga dissidente, com os clubes da liga nacional; o torneio "A" da federação (campeão New Erei FC), no começo da página, fica de fora
- **2003:** a página chama a temporada de "2003/04"; a lista, de "2003"
- **2003:** Jacintoville United x San Pedro Sea Hawks (o adiado da 1ª rodada) e o returno da 8ª rodada saem os dois em 31/08/2003 na página: ficam as datas da página
- **2003:** a tabela da fase regular diverge dos jogos em um gol para Sagitún, Verdes e Griga United (nenhum jogo sozinho explica): ficam os jogos
- **2004:** os jogos do Hankook Verdes, que saiu da BPFL no meio do torneio, foram anulados ("their record is expunged")
- **2005/06:** o Juventus desistiu e os jogos que faltavam foram dados aos adversários, sem gols na tabela
- **2005/06:** a linha do FC Belize na tabela tem 12 jogos e 6-5-2 (13 jogos): o 13º é o jogo entre os grupos com o San Pedro Seahawks (0-0)
- **2005/06:** um jogo com o adversário em dúvida na página ("San Pedro Seahawks (New Site Erei (?))"): fica o nome que a página dá primeiro, que fecha com as tabelas
- **2006/07:** a lista da RSSSF chama de "2006" (a BPFL de agosto a dezembro de 2006); aqui "2006/07", como a página (belize07), para não repetir o "2006" da National League
- **2009 Apertura:** o Nizhee Corozal desistiu depois de 4 jogos, que foram anulados (a página: "record at withdrawal")
- **2010 Apertura:** o vice "Toledo Ambassadors" é o Freedom Fighters (D-224 A): a página diz "possibly new name for Paradise Freedom Fighters" (provável, não certo), e na Wikipédia en o nome redireciona para o Valley Pride Freedom Fighters
- **2011 Clausura:** campeonato abandonado: a Belize Premier Football League saiu da federação e os jogos que faltavam não foram jogados (a página); sem campeão
- **2012 Clausura:** a página tem só as tabelas finais das duas zonas e os jogos dos playoffs: a classificação é a das tabelas, com o campeão e o vice da final no topo
- **2015 Apertura:** o FC Belize foi excluído antes de jogar ("excluded before playing a match"): fica fora da edição
- **2018 Clausura:** a 2ª semifinal Verdes 3-0 BDF foi anulada (erro do árbitro num pênalti) e jogada de novo (0-0); a final que já tinha começado (Verdes 1-1 Belmopan Bandits) foi anulada e a de volta não foi jogada; a final que vale é BDF x Belmopan Bandits (a página: "Final (annulled)" e "Final")
- **2019 Clausura:** Police United 3-2 Wagiya "possibly awarded 3-0" (a página): fica o 3-2, que é o que a tabela conta
- **2020 Clausura:** campeonato abandonado (pandemia de covid-19; "no spring season champions declared"): a classificação é a tabela da parada ("Table at abandonment")
- **2021 Apertura:** o FFB Top League, que substituiu a Premier League em 2021/22 (todos os jogos no estádio Isidoro Beaton, em Belmopan): campeão o 1º da tabela, sem final
- **2022 Clausura:** o FFB Top League (2º torneio de 2021/22): campeão o 1º da tabela, sem final; a tabela das duas temporadas juntas ("Overall Table") fica fora da conferência
- **2026 Apertura:** o Belmopan FC desistiu antes do torneio ("apparently withdrew"); Benque Viejo United x San Pedro Pirates não foi jogado ("remaining match declared void"): os dois ficam com 11 jogos

### Identidade dos clubes

Regras em `coleta/blz-1/clubes_blz.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Belize: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesb/belizechamp.html, em data/coleta/blz-1/rsssf/), as notas de troca de nome das páginas das temporadas e os diretórios
de clubes de 2007 e 2008 (belize07a, belize08). Os nomes de patrocinador saem ("Acros", "Hankook", "Builders Hardware",
"Esso", "Pepsi", "Suga Boys", "Benny's", "Print Belize", "Jumex"...):
- Verdes: Real Verdes (Benque Viejo; "aka Leslie's Verdes") = Acros Real Verdes (2001/02) = Hankook Real Verdes = Hankook
  Verdes (de volta a San Ignacio, 2004) = Hankook Verdes United = Verdes (a lista conta o título de 2007/08 do Hankook Verdes
  como "Verdes (San Ignacio)"; o diretório de 2008: "Founded: 1976");
- Belmopan Bandits = Builders Bandits = Builders Hardware Bandits = Bandits = Internacional FC (2023: "Belmopan Bandits
  changed name to Internacional FC") = Belmopan FC (de novembro de 2024: "Belmopan Bandits were renamed Belmopan FC");
  "Belmopan" sozinho (1998/99, 1999/00, 2025 em diante) é ele;
- Juventus (Orange Walk) = Juventus Caribbean = Juventus Pepsi = Juventus Esso = Juventus Stars = Suga Boys Juventus (o
  diretório de 2008 chama o "Suga Boys Juventus" das tabelas de "Juventus [Orange Walk]", "Founded: 1978");
- Kulture Yabra = Yabra SC = Yabra Tropical = Yabra Kulture = Benny's Kulture Yabra (a lista: "Yabra SC were founded 1983,
  later renamed Yabra Tropical, and since 1999/00 Kulture Yabra");
- Acros (Belize City) = Acros Carib = Acros Crystal = Acros Bombers = Acros Brown Bombers = Bombers (2001/02); o Acros Real
  Verdes (2001/02 a 2003) é o Verdes e o Acros Lake (2006/07) é outro clube;
- Nizhee Corozal (Corozal; 2008 a 2009 Apertura) = La Victoria (1991 a 2002/03) = Corozal FC = FC Corozal = Corozál
  Victory = Victory = Victoria (as notas: "Corozal FC has become La Victoria (Corozal)", "Corozal FC are also known as La
  Victoria", "La Victoria were renamed Corozál Victory"); La Victoria e Nizhee juntos pela D-222 A (24/12/2026; BLZ1-003): a
  lista de fundações da RSSSF ("1985 Nishee Corozal FC (Corozal Town) [founded as La Victoria FC]") e a Wikipédia en
  (Nizhee Corozal: "founded as La Victoria FC in 1985"; títulos "1991–92, 1993–94 as La Victoria FC, 2009"); nome de
  exibição "Nizhee Corozal", La Victoria como nome de época (nomes_fonte);
- Sagitún = Sagitun = Midsouth FC (1998/99: "Midsouth FC is former Corozal FC, loaned out for a year. After one round they were
  renamed Sagitún"; a lista conta os títulos do Sagitún à parte dos do La Victoria, e os dois jogam juntos de 1999/00 em
  diante);
- La Victoria Dolphins (1998/99) é o San Pedro Dolphins ("San Pedro Dolphins had problems with their home field, so they have
  moved to Corozal and will be known as La Victoria Dolphins"): em 1998/99 "La Victoria" sozinho é ele;
- Griga United (Dangriga) = Dangriga Jaguars = Jaguars = Grigamandala = Griga Tropical = Print Belize Griga (as notas de
  1999/00, 2000/01, 2001/02 e 2005);
- San Pedro Sea Hawks = San Pedro Turquoise = Ambergris Turquoise = Turquoise = San Pedro FC (2001/02 a 2005: "Ambergris
  Turquoise become San Pedro FC", "San Pedro Turquoise FC were renamed San Pedro Sea Hawks");
- San Pedro Dolphins = Dolphins = FC San Pedro ("FC San Pedro changed name to Dolphins", 1997/98); até 1999/00 "San Pedro"
  sozinho é ele, de 2001/02 em diante é o San Pedro Sea Hawks;
- Juventud Benqueña = Juventud = "JuBe-Santa Elena"; New Site Erei = New Erei; Georgetown Ibayani; Freedom
  Fighters = Paradise Freedom Fighters = FF Valley Pride = Valley Pride ("Freedom Fighters were renamed FF Valley Pride");
  Altitude = Altitude Assassins (separado do Placencia Assassins: "Altitude Assassins were renamed Altitude upon the
  readmission of Placencia Assassins"); Belmopan Blaze = BRC Blaze; Pickstock Lake = Lake I ("formerly: Lake 1", "Formed:
  March 2007"); Kremandala = Kremandala Lake United = Kremandala Penta (2005 a 2006);
- Toledo Ambassadors (vice de 2010 Apertura) = Freedom Fighters (D-224 A, 24/12/2026; BLZ1-005): a página de 2010/11 diz
  "Toledo Ambassadors (possibly new name for Paradise Freedom Fighters)" ("possibly": a ligação é provável, não certa), e na
  Wikipédia en "Toledo Ambassadors" redireciona para Valley Pride Freedom Fighters (Punta Gorda, distrito de Toledo);
- Benque Viejo DC United (2008) = o Benque Viejo United de 2005/06 e 2006 (D-223 A, 24/12/2026; BLZ1-004: Wikipédia en,
  Benque D.C. United, "founded in July, 2004 as Benque Viejo Del Carmen UNITED ... During the 2005–06 season ... and in 2008
  they played in the Super League"); o Benque Viejo United de 2022 Apertura em diante (com a licença do Police United) fica
  à parte, sem prova de continuidade (a lista de fundações da RSSSF dá ainda "1990 Benque DC United [founded as Benque FC]");
- separados por falta de fonte que os ligue: Placencia Pirates (2005/06 e 2006) e Placencia Assassins; Police United
  (Belmopan) e CD Benque Police;
- a lista de fundações da RSSSF (belizefound.html) diz outra coisa em três casos, e ficam as notas diretas das páginas de
  temporada (BLZ1-012): ela dá "1982 San Pedro Dolphins FC [founded as San Pedro Turquoise]" (as páginas: "San Pedro
  Turquoise FC were renamed San Pedro Sea Hawks"), "1992 Corozal Victory FC (Independence Village) [founded as Sagitun FC]"
  (as páginas: "La Victoria were renamed Corozál Victory"; Sagitún e La Victoria jogam juntos de 1999/00 a 2002/03) e
  "1974 Kulture Yabra SC [founded on Nov 16 as Yabra FC; dissolved 2004]" (a belizechamp: "Yabra SC were founded 1983"; o
  Kulture Yabra joga 2005);
- homônimo de clube do banco leva o país: Juventus, Lazio, Southern United, Police United e Boca FC (Belize).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (4) e com parte dos jogos (5):** 1991/92 a 1994/95 só o campeão (e o vice); 1991 e 1995/96 a 1997/98 com parte dos jogos.
- **Edições sem jogos** (4): 1991/92, 1992/93, 1993/94, 1994/95.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1991/92 a 1994/95 só o campeão (e o vice); 1991 e 1995/96 a 1997/98 com parte dos jogos; 2012 Clausura só com as tabelas das zonas e os playoffs. Fonte que resolveria: a FFB (Football Federation of Belize) ou o Amandala / The Reporter da época (a RSSSF usa o Amandala e o Belize Times).
- Tabelas da página que não fecham com os jogos, explicadas no relatório: 2000/01 e 2005/06 (uma linha com o número de jogos errado) e 2003 (um gol para três clubes). A 1998/99 fecha desde 24/12: o "drw" Southern U. x Juventud entra como empate sem placar conhecido. 2005: o Kremandala x Calcutta Bulls vai como W.O. sem gols (CORRIGE), como a tabela conta, com o 2-2 de campo na observação.
- Identidades das notas da RSSSF: Verdes = Real Verdes = Hankook Verdes; Belmopan Bandits = Internacional FC = Belmopan FC; Griga United = Dangriga Jaguars = Grigamandala; San Pedro Sea Hawks = Ambergris Turquoise = San Pedro FC (de 2001/02); La Victoria Dolphins (1998/99) = San Pedro Dolphins. Decididas em 24/12: Nizhee Corozal = o La Victoria de 1991 a 2002/03 (também Corozal FC / Corozál Victory; 4 títulos; D-222 A); Benque Viejo DC United = o Benque Viejo United de 2005/06 e 2006 (o de 2022 Apertura em diante fica à parte; D-223 A); Freedom Fighters = Toledo Ambassadors, o vice de 2010 Apertura (a RSSSF diz "possibly"; D-224 A). Separados por falta de fonte: Placencia Pirates e Placencia Assassins.
- Fora: a liga de Belize City (1919/20 a 1978/79) e a Inter-District (1952 a 1979/80), que podem virar competições próprias (só os campeões na lista); o torneio "A" da federação (2002/03 e 2003/04); a Super League of Belize (2006 a 2011), liga não filiada à federação (D-221 B); o Clausura 2026/27, em andamento. A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-blz-1/, só o Opening).
- Abertos, à espera do Amandala: BLZ1-007 (o mando de 4 jogos de 2016 Apertura e 2017 Clausura: fica o da RSSSF, e a observação diz que a Wikipédia en dá o inverso) e BLZ1-009 (1991 e 1991/92: a Wikipédia en conta um título só).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/blz-1.md`):

- BLZ1-001 (alta) B rebaixados — 2003: belize04a l.29 (página da temporada SEGUINTE): "Jacintoville United (Punta Gorda) Relegated 2003;". O leitor só procura na página da própria edição. | SUGESTÃO: marcar rebaixado; fonte: https://www.rsssf.org/tablesb/beli
- BLZ1-002 (media) B rebaixados — 2001/02: belize02 l.21-32 e 286-306: "7.Lazio ... Relegation Playoff", "8.Acros Bombers ... Relegation Playoff", "League to be reduced to 8 teams 2002/03"; no "Relegation Tournament" o Lazio eliminou o Acros (3-2 e 3-0) e perdeu 
- BLZ1-003 (media) E clubes — 1991-2002/03; 2008-2009 Apertura: RSSSF, lista de fundações: "1985 Nishee Corozal FC (Corozal Town) [founded as La Victoria FC]"; Wikipédia en, Nizhee Corozal: "La Victoria/Corozal Football Club ... was founded as La Victoria FC in 1985", títulos "1991–9
- BLZ1-004 (media) E clubes — 2005/06; 2006; 2008; 2022 Apertura em diante: Wikipédia en, Benque D.C. United: "Benque Viejo del Carmen United ... founded in July, 2004 as Benque Viejo Del Carmen UNITED ... During the 2005–06 season, Benque DC UNITED competed in the RFG Insurance Cup and in 2008 
- BLZ1-005 (media) E clubes — 2010 Apertura: RSSSF (página de 2010/11): "Toledo Ambassadors (possibly new name for Paradise Freedom Fighters)"; Wikipédia en: "Toledo Ambassadors" redireciona para Valley Pride Freedom Fighters (Punta Gorda, distrito de Toledo; funda
- BLZ1-006 (media) D artilheiros — 2003; 2007; 2007/08: D-75 (duas fontes que se conferem). Em 2007/08 a página belize08 (l.283) dá "Topscorer: 16 Jeromy James (FC Belize)" (a contagem dá 17) e a Wikipédia en (Belize Premier Football League, "Top scorers") dá 2007–08 Daniel J
- BLZ1-007 (media) C jogos — 2016 Apertura; 2017 Clausura: Wikipédia en, 2016–17 Premier League of Belize (matriz de resultados): Freedom Fighters 1-6 FC Belize e FC Belize 2-0 Freedom Fighters; Police 1-1 Belmopan e Belmopan 0-0 Police: o mando dos dois jogos de cada par está t
- BLZ1-008 (baixa) A escopo — 2011 Clausura (e 2007 a 2011): Wikipédia en, Super League of Belize: liga de 2006 a 2011 "no affiliation with the national federation", com clubes semiprofissionais, que se fundiu com a BPFL para criar a Premier League of Belize; campeões 2007 Tex Mar
- BLZ1-009 (baixa) A títulos — 1991; 1991/92: A Wikipédia en (Belize Premier Football League, "BPFL Champions") tem um título só, "1991–92: La Victoria", ligado à temporada de 1991, e começa a sequência com ele (o artigo Nizhee Corozal também conta 1991–92 e 1993–94
- BLZ1-010 (baixa) D autores — 2004; 2011 Clausura: Nos outros jogos o mesmo jogador está como "Orlando Pinelo" e "Delwin Jones" (gols.csv); a página da RSSSF escreve "39 pk" e "[pen" depois do nome. | SUGESTÃO: "Orlando Pinelo", minuto 39, pênalti; "Delwin Jones", pênalt
- BLZ1-011 (baixa) A edições — 2010 Apertura; 2013 Apertura; 2014 Apertura: partidas.csv do pacote (varredura: "data fora dos anos da edição", 27 jogos) | SUGESTÃO: ano_fim pelo último jogo (2011, 2014, 2015), sem mudar o rótulo; mexer em: coleta/blz-1/edicoes.py
- BLZ1-012 (baixa) E clubes — vários: A lista de fundações da RSSSF diz outra coisa: "1982 San Pedro Dolphins FC [founded as San Pedro Turquoise]", "1992 Corozal Victory FC (Independence Village) [founded as Sagitun FC]" e "1974 Kulture Yabra SC [founded on 

## 10. Arquivos e comandos

Código em `coleta/blz-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Belize para data/coleta/blz-1/rsssf/: a lista de campeões |
| `clubes_blz.py` | Identidade dos clubes da 1ª divisão de Belize: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Belize (blz-1), uma por título, como na lista de campeões da RSSSF (tablesb/belizechamp.html). |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Belize, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Belize e grava o pacote em data/coleta/blz-1/pacote/ e o relatório em docs/coleta/blz-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Belize nas páginas da RSSSF (data/coleta/blz-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Antígua e Barbuda não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/blz-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-blz-1/`.
- Pacote: `data/coleta/blz-1/pacote/`; relatório: `docs/coleta/blz-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/blz-1/baixar_rsssf.py
python coleta/blz-1/importar.py
python coleta/blz-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py blz-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

