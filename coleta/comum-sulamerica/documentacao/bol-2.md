# Segunda Divisão Boliviana (`bol-2`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/bol-2/pacote/`, do código `coleta/bol-2/` e do relatório `docs/coleta/bol-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 38, de 1989 a 2026; 9 sem jogos.
- **Jogos:** 2487 (2484 com placar); **gols:** 8593; **gols com autor:** 957 (11%); **cartões:** 0.
- **Clubes:** 223; **artilheiros:** 9 edições com artilheiro (9 linhas, com empates).
- **Classificação final:** 29 edições; **tabelas publicadas guardadas para conferência:** 813 linhas.
- **No banco:** sim; **último commit do pacote:** e9465198d.
- **Observação da competição:** 2ª divisão boliviana de 1989 a 2026: a Copa Simón Bolívar como torneio de acesso (1989-2010 e de 2016/17 em diante; o campeão sobe à 1ª divisão) e a Nacional B (2011/12 a 2015/16). Antes de 1989 não houve 2º nível nacional. Uma edição por título da lista da RSSSF (2026 pela Wikipédia em espanhol). Jogos da etapa nacional de 1998 em diante (em parte dos anos só as fases finais); 1989-1997 só com o campeão e o vice. As ligas departamentais (Primera A) e a Copa Bolivia ficam de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 2ª divisão boliviana (bol-2): o 2º nível nacional (escopo A, aprovado pelo Guilherme em 16/12/2026), 38 edições
de 1989 a 2026, uma por título da lista da RSSSF (bolcuphist.html, na pasta da bol-1):

- Copa Simón Bolívar como torneio de acesso (1989-2010 e 2016/17 a 2026; o campeão sobe à 1ª divisão);
- Nacional B (2011/12 a 2015/16), quando a Simón Bolívar não foi disputada.
Antes de 1989 não houve 2º nível nacional (as ligas departamentais eram a base da 1ª; a Copa Simón Bolívar de 1960-1976 foi
o campeonato nacional e está na bol-1). Ficam de fora a Copa Bolivia de 2012-2016 (acesso à Nacional B, o 3º nível) e as
ligas departamentais que as páginas da RSSSF trazem antes da etapa nacional (Primera A, liga de La Paz). 2026 pela
Wikipédia em espanhol (a lista da RSSSF vai até 2025; D-30: a temporada terminou em 05/12/2026).

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na etapa nacional das páginas anuais da bol-1
  (data/coleta/bol-1/rsssf/, só leitura);
- wiki: chave da página da Wikipédia em espanhol (data/coleta/bol-2/wikipedia/es_<chave>.txt); wiki_fases "*": a Wikipédia
  é a base e da RSSSF ficam só as fases que ela não tem.
```

**Fontes:** RSSSF (etapa nacional da 2ª divisão nas páginas anuais em `data/coleta/bol-1/rsssf/`): jogos de 1998 a 2025, com fases, grupos, datas e autores dos gols, e tabelas publicadas. Wikipédia em espanhol (`data/coleta/bol-2/wikipedia/`): jogos de 2009 em diante; em cada fase fica a fonte com mais jogos, e o jogo que as duas trazem com outro nome de fase entra uma vez; a ficha é a segunda fonte do campeão e do vice.

**Clubes:** a identidade segue a da bol-1 (`coleta/bol-1/clubes_bol.py`); os clubes que só jogaram a 2ª divisão estão em `coleta/bol-2/clubes_bol2.py`. Times reservas como "<clube> (reservas)".

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nas fases dela). A promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da classificação. A classificação é a calculada pela fase alcançada e pelos pontos (com as tabelas das fases que só têm tabela); o campeão e o vice da lista ficam em 1º e 2º. 3 pontos por vitória.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 18.
- **Edições com alguma tabela divergente** (7; motivo no relatório, na edição): 2001, 2016/17, 2017, 2018, 2019, 2023, 2026.
- **Edições sem tabela para conferir** (13): 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2002.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 83 | 96% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 547 | 93% | 0% | 67% | 0% | 0% | 0% | 41% | 0.0 |
| 2010s | 10 | 1016 | 99% | 0% | 88% | 10% | 0% | 0% | 5% | 0.0 |
| 2020s | 7 | 841 | 100% | 0% | 49% | 6% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1989 a 1997:  clubes
- 1998 a 2001: 18 clubes
- 2002: 8 clubes
- 2003 a 2007: 18 clubes
- 2008: 17 clubes
- 2009 a 2010: 18 clubes
- 2011/12: 13 clubes
- 2012/13 a 2014/15: 15 clubes
- 2015/16 a 2016/17: 14 clubes
- 2017: 20 clubes
- 2018 a 2019: 21 clubes
- 2020: 29 clubes
- 2021: 35 clubes
- 2022: 34 clubes
- 2023: 40 clubes
- 2024: 65 clubes
- 2025: 24 clubes
- 2026: 69 clubes

**Pontos por vitória:**

- 1989 a 2026: 3

**Nome oficial:**

- 1989 a 2010: Copa Simón Bolívar <ano>
- 2011/12 a 2015/16: Nacional B <ano>
- 2016/17 a 2026: Copa Simón Bolívar <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1989 a 1997: sem jogos (só a tabela final)
- 1998 a 2000: mata-mata + desempate
- 2001: 2 grupos + mata-mata + desempate
- 2002: mata-mata + desempate
- 2003 a 2005: 3 grupos + mata-mata + desempate
- 2006: 3 grupos + pontos corridos + desempate
- 2007 a 2008: 3 grupos + mata-mata + desempate
- 2009: 3 grupos + pontos corridos + mata-mata + desempate
- 2010: 3 grupos + mata-mata
- 2011/12: 2 grupos + pontos corridos + desempate
- 2012/13 a 2014/15: 3 grupos + pontos corridos + desempate
- 2015/16 a 2016/17: 3 grupos + 2 grupos + mata-mata + desempate
- 2017: 3 grupos + mata-mata
- 2018: 3 grupos + pontos corridos + mata-mata + desempate
- 2019: 3 grupos + pontos corridos + mata-mata
- 2020: pontos corridos + mata-mata
- 2021: pontos corridos + mata-mata + desempate
- 2022: mata-mata + desempate
- 2023: 9 grupos + 8 grupos + mata-mata + desempate
- 2024 a 2025: mata-mata + desempate
- 2026: 18 grupos + 9 grupos + 6 grupos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1998: Primeira fase (mata_mata, ida_volta); Segunda fase (mata_mata, ida_volta); Terceira fase (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 1999: Primeira fase (mata_mata, ida_volta); Segunda fase (mata_mata, ida_volta); Terceira fase (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2000: Primeira fase (mata_mata, ida_volta); Segunda fase (mata_mata, ida_volta); Terceira fase (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2001: Primeira fase (grupos, 2 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2002: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2003: Primeira fase (grupos, 3 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2004: Primeira fase (grupos, 3 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2005: Primeira fase (grupos, 3 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2006: Primeira fase (grupos, 3 grupos); Fase final (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2007: Primeira fase (grupos, 3 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2008: Primeira fase (grupos, 3 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2009: Primeira fase (grupos, 3 grupos); Segunda fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2010: Primeira fase (grupos, 3 grupos); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2011/12: Primeira fase (grupos, 2 grupos); Quadrangulares finais (liga); Desempate do título (mata_mata, jogo_unico); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2012/13: Primeira fase (grupos, 3 grupos); Hexagonal final (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2013/14: Primeira fase (grupos, 3 grupos); Hexagonal final (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2014/15: Primeira fase (grupos, 3 grupos); Hexagonal final (liga); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2015/16: Primeira fase (grupos, 3 grupos); Quadrangulares finais (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2016/17: Primeira fase (grupos, 3 grupos); Quadrangulares finais (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2017: Primeira fase (grupos, 3 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2018: Primeira fase (grupos, 3 grupos); Segunda fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2019: Primeira fase (grupos, 3 grupos); Segunda fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2020: Segunda fase (liga); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2021: Segunda fase (liga); Terceira fase (liga); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2022: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2023: Primeira fase (grupos, 9 grupos); Segunda fase (grupos, 8 grupos); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2024: Mata-mata departamental (mata_mata, ida_volta); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2025: Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2026: Primeira fase (grupos, 18 grupos); Quadrangular departamental (grupos, 9 grupos); Segunda fase (grupos, 6 grupos); Oitavas de final (mata_mata, ida_volta); Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 29 edições

**Observações das edições:**

- 1989: só o campeão e o vice (lista da RSSSF); o campeão renunciou ao acesso à 1ª divisão (Wikipédia em espanhol, lista de campeões da Copa Simón Bolívar)
- 1990: só o campeão e o vice (lista da RSSSF); o campeão renunciou ao acesso à 1ª divisão (Wikipédia em espanhol, lista de campeões da Copa Simón Bolívar)
- 1991: só o campeão e o vice (lista da RSSSF); o campeão renunciou ao acesso à 1ª divisão (Wikipédia em espanhol, lista de campeões da Copa Simón Bolívar)
- 1992: só o campeão e o vice (lista da RSSSF); o campeão renunciou ao acesso à 1ª divisão (Wikipédia em espanhol, lista de campeões da Copa Simón Bolívar)
- 1993: só o campeão e o vice (lista da RSSSF)
- 1994: só o campeão e o vice (lista da RSSSF)
- 1995: só o campeão e o vice (lista da RSSSF)
- 1996: só o campeão e o vice (lista da RSSSF)
- 1997: só o campeão e o vice (lista da RSSSF)
- 2017: torneio curto para o acesso de mais um clube (a 1ª divisão passou a 14 clubes)
- 2026: campeão pela Wikipédia em espanhol (a lista da RSSSF vai até 2025; D-30: a temporada terminou em 05/12/2026)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Guabirá: 4
- Enrique Happ: 3
- Real Potosí: 2
- Aurora: 2
- Nacional Potosí: 2
- Universidad Cruceña: 1
- Real Santa Cruz: 1
- Stormers: 1
- Municipal de La Paz: 1
- Blooming: 1
- Unión Central: 1
- Atlético Pompeya: 1
- Iberoamericana: 1
- San José: 1
- La Paz FC: 1
- Destroyers: 1
- Universitario de Sucre: 1
- Real Mamoré: 1
- Petrolero de Yacuiba: 1
- Universitario de Pando: 1
- Ciclón: 1
- Royal Pari: 1
- Always Ready: 1
- Palmaflor: 1
- Real Tomayapo: 1
- Universitario de Vinto: 1
- Vaca Díez: 1
- Gualberto Villarroel: 1
- ABB: 1
- Integración del Norte San Juan: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1989 | Enrique Happ | Universidad Cruceña |
| 1990 | Universidad Cruceña | Naval Mamoré |
| 1991 | Enrique Happ | Guabirá |
| 1992 | Enrique Happ | Universidad Católica (Bolívia) |
| 1993 | Real Santa Cruz | Estudiantes Frontanilla |
| 1994 | Stormers | Always Ready |
| 1995 | Municipal de La Paz | Chaco Petrolero |
| 1996 | Blooming | Universidad Cruceña |
| 1997 | Real Potosí | Universitario de Cochabamba |
| 1998 | Unión Central | Atlético Pompeya |
| 1999 | Atlético Pompeya | Mariscal Braun |
| 2000 | Iberoamericana | Aurora |
| 2001 | San José | Primero de Mayo de Trinidad |
| 2002 | Aurora | Fancesa |
| 2003 | La Paz FC | Real Santa Cruz |
| 2004 | Destroyers | Primero de Mayo de Trinidad |
| 2005 | Universitario de Sucre | Guabirá |
| 2006 | Real Mamoré | Ciclón |
| 2007 | Guabirá | Nacional Potosí |
| 2008 | Nacional Potosí | Primero de Mayo de Trinidad |
| 2009 | Guabirá | Ciclón |
| 2010 | Nacional Potosí | Real América |
| 2011/12 | Petrolero de Yacuiba | Destroyers |
| 2012/13 | Guabirá | Sport Boys Warnes |
| 2013/14 | Universitario de Pando | Petrolero de Yacuiba |
| 2014/15 | Ciclón | Atlético Bermejo |
| 2015/16 | Guabirá | Universitario de Beni |
| 2016/17 | Aurora | Destroyers |
| 2017 | Royal Pari | Deportivo Kala |
| 2018 | Always Ready | Avilés Industrial |
| 2019 | Palmaflor | Real Santa Cruz |
| 2020 | Real Tomayapo | Independiente Petrolero |
| 2021 | Universitario de Vinto | Universitario de Sucre |
| 2022 | Vaca Díez | Libertad Gran Mamoré |
| 2023 | Gualberto Villarroel | San Antonio Bulo Bulo |
| 2024 | ABB | Real Oruro |
| 2025 | Real Potosí | Integración del Norte San Juan |
| 2026 | Integración del Norte San Juan | Mineros Potosí |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2012/13: Sport Boys Warnes +2
- 2012/13: Flamengo de Sucre -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bol-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 10)

- **bol2025 · 1357:** «4.3 der Febrero» → «4.3 de Febrero»: "3 der Febrero" (erro de digitação): a linha da tabela não era lida (revisão de 23/12, item 3)
- **bol99 · 930:** «Second Leg [Dec 15 or 16]» → «Second Leg»: a data da volta da promoção é incerta (15 ou 16/12): fica sem data, e não com a da ida
- **bol01 · 979:** «» → «Promotion Playoff»: a página não põe título antes da promoção contra o Iberoamericana (24/11 e 01/12): sem ele, os dois jogos iam para a Final
- **bol03 · 1122:** «3.1º de Mayo» → «3.Primero de Mayo»: "3.1º de Mayo": o número do clube grudado na posição partia a tabela do grupo C em duas
- **bol2021 · 913:** «Round 2» → «Third Round»: a segunda rodada da Segunda Fase (as llaves da "Tercera fase" da Wikipédia) vem só como "Round 2"
- **bol2023 · 1371:** «Gropo B» → «Grupo B»: erro de digitação
- **bol09 · 1235:** «[awarded to Guabirá;» → «[awarded to Guabirá]»: nota em duas colunas (BOL2-022)
- **bol09 · 1236:** «originally 3-2,» → «»: nota em duas colunas (BOL2-022)
- **bol09 · 1237:** «Ciclón fielded 5» → «»: nota em duas colunas (BOL2-022)
- **bol09 · 1238:** «foreigners]» → «»: nota em duas colunas (BOL2-022)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 11)

- **2012/13 · wiki-es_2012-13:832:** [gm = 1, gv = 2, obs = placar da RSSSF e do Soccerway; a Wikipédia em espanhol dá 3-1] RSSSF (1-2) e Soccerway contra a Wikipédia (3-1); a tabela do grupo B da RSSSF fecha com 1-2 (BOL2-004)
- **2012/13 · wiki-es_2012-13:1124:** [gm = 2, gv = 2, obs = placar da RSSSF e do Soccerway; a Wikipédia em espanhol dá 0-0] RSSSF (2-2) e Soccerway contra a Wikipédia (0-0); a tabela do grupo C da RSSSF fecha com 2-2 (BOL2-004)
- **2020 · wiki-es_2020:1639:** [gm = 2, gv = 1, obs = placar da RSSSF e dos gols da própria Wikipédia, que dá 0-1 no resultado] RSSSF 2-1 [5-4 pen] e os três gols da Wikipédia contra o "0:1" do campo resultado dela (BOL2-005)
- **2019 · wiki-es_2019:2834:** [x = {'pen_m': 2, 'pen_v': 4}, obs = pênaltis 2-4 (RSSSF e a lista de cobranças da Wikipédia; o campo do resultado dos pênaltis da Wikipédia dá 3-4)] pênaltis 2-4 da RSSSF (bol2019:1285) e das cobranças da Wikipédia, contra o 3:4 do campo "resultado penalti" (BOL2-012)
- **2020 · bol2020:678:** [x = {'pen_m': None, 'pen_v': None, 'nota': ''}] a página repete na ida os pênaltis da volta (a série foi decidida nos pênaltis só na volta; o Soccerway dá os pênaltis só na volta) (BOL2-012)
- **2021 · bol2021:888:** [x = {'pen_m': None, 'pen_v': None, 'nota': ''}] a página repete na ida os pênaltis da volta (a série foi decidida nos pênaltis só na volta; o Soccerway dá os pênaltis só na volta) (BOL2-012)
- **2022 · bol2022:1243:** [x = {'pen_m': None, 'pen_v': None, 'nota': ''}] a página repete na ida os pênaltis da volta (a série foi decidida nos pênaltis só na volta; o Soccerway dá os pênaltis só na volta) (BOL2-012)
- **2012/13 · wiki-es_2012-13:1528:** [obs = o empate conta na tabela, mas os 3 pontos foram dados ao Sport Boys (o Flamengo usou estrangeiros demais) e o Flamengo perdeu mais 2 pontos (RSSSF bol2013:1050)] pontos do Flamengo x Sport Boys dados ao Sport Boys (BOL2-003)
- **2013/14 · wiki-es_2013-14:544:** [x = {'data': '2013-11-16'}, obs = data do Soccerway (16/11/2013); a Wikipédia dá 15/11, o mesmo dia do Universitario de Pando 4-0 PSJ La Palmera] o PSJ La Palmera com 2 jogos no mesmo dia; o Soccerway dá 16/11 (BOL2-010)
- **2000 · bol00:972:** [obs = pênaltis 4-2 pela RSSSF (bol00 e bolcuphist); a Wikipédia em espanhol dá 6-5 (sem 3ª fonte, fica a RSSSF)] divergência dos pênaltis da final (BOL2-022)
- **2009 · bol09:1235:** [x = {'nota': ''}, obs = o Ciclón venceu 3-2 em campo; a vitória foi dada ao Guabirá porque o Ciclón escalou 5 estrangeiros (RSSSF bol09:1235; Wikipédia es e en)] nota da vitória dada ao Guabirá em português (BOL2-022)

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 1)

- **2024:** Real Oruro 3-0 Royal Pari (Desempate da promoção (contra a 1ª divisão), rsssf:bol2024:1110) abandonado aos 81' com 3-0, o Royal Pari saiu de campo; o Real Oruro subiu (RSSSF bol2024 e Wikipédia em espanhol, que dá os gols de Bravo 9', Pérez 34' contra e Gustavo Ribeiro 38')

### Divergências entre fontes já explicadas (`EXPLICACOES`, 12)

- **2012/13:** Fase de grupos: os jogos são os da Wikipédia (ela tem os 60; a RSSSF, 56). Dois placares divergem entre as fontes, e a própria RSSSF marca a dúvida: Universitario de Cochabamba x Guabirá, 1-2 na RSSSF ("[3-1?]") e 3-1 na Wikipédia; Ciclón x García Agreda, 2-2 na RSSSF ("[0-0?]") e 0-0 na Wikipédia. O Soccerway dá os da RSSSF, e com eles as tabelas dos grupos B e C da RSSSF fecham: ficam 1-2 e 2-2 (BOL2-004, 23/12/2026; antes ficava o da Wikipédia).
- **2012/13:** Mandos que o Soccerway dá ao contrário (BOL2-011, 25/12/2026): Vaca Díez x Universitario de Beni e Real Mamoré x Real Santa Cruz (07/11), Vaca Díez x Real Santa Cruz (05/11), Universitario de Beni x Real Santa Cruz e Vaca Díez x Sport Boys (01/11/2012): a RSSSF (bol2013:914-929, Serie A) dá o mesmo mando da Wikipédia; ficam (duas fontes contra uma). A data do Flamengo x Oruro Royal do hexagonal (Wikipédia 23/03/2013, Soccerway 04/04; BOL2-010) fica a da Wikipédia, que traz a data na linha do jogo (sem 3ª fonte).
- **2012/13:** Sport Boys Warnes +2 e Flamengo de Sucre -3 na classificação (BOL2-003): o Flamengo x Sport Boys de 09/03/2013 (1-1) contou como empate, mas os 3 pontos foram dados ao Sport Boys (o Flamengo usou estrangeiros demais) e o Flamengo perdeu mais 2 pontos (RSSSF bol2013:1043-1052, "[+2]" e "[-3]" na tabela do hexagonal).
- **2013/14:** Datas da 1ª fase que o Soccerway dá diferentes (BOL2-010, 25/12/2026): Universidad Cruceña 9-0 Municipalidad de Yacuiba (Wikipédia 18/11/2013, Soccerway 29/11) e PSJ La Palmera 0-2 Universitario de Pando (29/11 e 18/11): as duas datas parecem trocadas entre as duas linhas da Fecha 1, mas nenhuma 3ª fonte decide e a Wikipédia dá a data na linha de cada jogo (coluna "Fecha"): ficam as da Wikipédia; o mesmo no Municipalidad de Yacuiba 1-7 PSJ La Palmera (11/11 e 13/11). O PSJ La Palmera tinha 2 jogos em 15/11/2013 na Wikipédia (Universitario de Pando 4-0 e 2-2 Municipalidad de Yacuiba): o 2º vai para 16/11, a data do Soccerway (um clube não joga duas vezes no dia). O mando do García Agreda x Ciclón (20/10, o Soccerway dá o García Agreda em casa; BOL2-011) fica o da Wikipédia: a RSSSF (bol2014) só tem as tabelas desta fase.
- **2014/15:** Universitario de Beni 3-0 Real Mapajo (Wikipédia, 30/11/2014): o Soccerway dá 1-0 em 05/11 (BOL2-010 e BOL2-012); pode ser o outro jogo do par; sem 3ª fonte, fica a Wikipédia.
- **2017:** Flamengo de Sucre 1-11 Ciclón: Wikipédia 12/11/2017, Soccerway 10/11 (BOL2-010); fica a Wikipédia (sem 3ª fonte). A final extra Deportivo Kala x Royal Pari (20/12): o Soccerway dá o Royal Pari em casa em 21/12 (BOL2-011); a RSSSF (bol2017:1488, "Deportivo Kala 2-6 Royal Pari FC") dá o mesmo mando da Wikipédia: fica.
- **2018:** Final extra Always Ready x Avilés Industrial (18/12): o Soccerway dá o Avilés em casa (BOL2-011); a RSSSF (bol2018:1190, "Always Ready 3-0 Avilés Industrial") dá o mesmo mando da Wikipédia: fica.
- **2022:** Final única Vaca Díez 2-2 Libertad Gran Mamoré (24/11, 4-2 nos pênaltis): o Soccerway dá o Libertad como mandante (BOL2-011); fica a RSSSF (bol2022:1291-1292).
- **2023:** Huayna Potosí Palcoco (grupo 4, La Paz): a tabela da RSSSF (bol2023:1322) dá "-2 [-3]" com 0 vitórias e 0 empates: os pontos não fecham com a punição (0 - 3 = -3) e o leitor de tabela comum perde o sinal (grava 2): a punição fica de fora da classificação (BOL2-003; o sinal é do código comum). O River 66 1-2 Universidad Cruceña de 18/06 não é o jogo de 16/07 que o Soccerway dá (2-2, com o mando ao contrário): é o outro jogo do par (BOL2-011).
- **2024:** Mata-mata departamental (Cochabamba, La Paz, Potosí e Tarija): fase da 1ª etapa, que conta na campanha de todos os clubes dela (era "Desempate departamental", que não contava para quem só jogou a 1ª etapa; BOL2-002). Quartas, semifinais e final com a data da Wikipédia ("{{fecha|6|11|}}", sem o ano: BOL2-009), que bate com o Soccerway.
- **2025:** Mata-mata (oitavas à final): a RSSSF não dá as datas; ficam as do Soccerway, jogo a jogo pelo par e pelo placar (BOL2-009).
- **2026:** Mata-mata (oitavas à final, 30 jogos): o chaveamento da Wikipédia não dá data nem mando; data e mando são os do Soccerway (o mesmo placar nos 30; 22 com o mando trocado em relação ao presumido; BOL2-008).

### Identidade dos clubes

Regras em `coleta/bol-2/clubes_bol2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da 2ª divisão boliviana (bol-2): as regras daqui vêm antes das da 1ª divisão (coleta/bol-1/clubes_bol.py), que
valem para os clubes que já estão nela. Casam o nome inteiro, por faixa de anos: primeiro com o que vem entre parênteses
("Universitario (Tarija)", "Municipal Potosí (Potosí)", a cidade ou o departamento da RSSSF), depois sem ele.

A Copa Simón Bolívar junta os campeões departamentais: muitos clubes de nome igual em departamentos diferentes
("Universitario", "Municipal", "Libertad", "Primero de Mayo", "Stormers"). Quando a página escreve só o nome, o leitor põe
o departamento pelo grupo ou pela fase (CONTEXTO, abaixo) ou pela nota da tabela ("[Tarija]"). As regras da bol-1 casam
por prefixo e mandavam esses nomes para o clube da 1ª divisão ("Municipal Braniff" -> Municipal de La Paz): as daqui
cobrem todos eles.

Times reservas de clubes da 1ª ("Bolívar B") entram como clube à parte, "<clube> (reservas)", como nas outras 2ªs
divisões. Nome único no mundo (plano de coleta): cidade antes; sem cidade, o departamento; conferido com todos os pacotes
e o banco. Cidade e departamento: as tabelas de clubes das páginas da Wikipédia em espanhol (2011/12 em diante) e as
notas da RSSSF ("(Beni)", "[Tarija]"); sem fonte para a cidade, só o departamento.
```

## 8. O que não deu para coletar

- **Edições sem jogos (9):** 1989 a 1997: o campeão e o vice da lista.
- **Edições sem jogos** (9): 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 16/12/2026 (fase 3 do plano único, 2ª divisão da Bolívia; escopo A: o 2º nível nacional, 1989-2026, com todas as fases da Copa Simón Bolívar). Ainda não está no banco.
- Sem jogos: 1989-1997 (só o campeão e o vice da lista da RSSSF). Jogos parciais: as etapas departamentais de 2020-2025 só têm as tabelas (os números entram na campanha); 2026: o mata-mata final só pelo chaveamento da Wikipédia (mando presumido, sem data) e a promoção ainda não jogada (16 e 20/12).
- Clubes: 174 novos, 48 só com o departamento (a fonte não dá a cidade). A conferir com uma 3ª fonte: Universidad Cruceña (bol-2) e Universidad Santa Cruz (bol-1, 1969-1972) podem ser o mesmo clube; o vice de 1996 ("Universidad") e o de 1992 ("Universidad Católica") ficaram sem cidade na lista; o 31 de Octubre de 2010 ("-Huanuni", Oruro) ficou como o de La Paz da bol-1 (mudança de cidade).
- Na bol-1, três dados que a bol-2 contradiz: Atlético Pompeya é de Trinidad (Beni) na RSSSF de 1998-1999 (a bol-1 põe Santa Cruz); ABB é de La Paz (a bol-1 põe Sucre); Gualberto Villarroel é de Oruro (a bol-1 põe San José de Chiquitos). E o "Francesa" da bol-1 pode ser a Fancesa.
- Artilheiros só onde a ficha da Wikipédia traz (3 edições); autores dos gols da RSSSF de 1998 a 2010.
- Fora do escopo: a Copa Bolivia de 2012-2016 (o 3º nível) e as ligas departamentais (Primera A).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/bol-2.md`):

- BOL2-001 (alta) B classificação (fase contada duas vezes) — 2012/13; 2013/14; 2014/15: A tabela 'Hexagonal Final' da RSSSF (bol2013 l.1041, bol2014 l.908, bol2015 l.905) é exatamente a soma dos 30 jogos da fase 'Hexagonal final' do pacote (revisao/BOL2: as 18 linhas fecham). 1ª fase (8 J) + hexagonal (10 J
- BOL2-002 (media) B classificação (desempates somados, RC5-137) — 2011/12; 2024: Plano de coleta 2.2 (docs/coleta/plano-de-coleta.md): fase 'Desempate' fica fora da tabela; RC5-137 (recado-rc6-2026-12-15.md, Agente 4). | SUGESTÃO: soma() sem as fases 'Desempate' (como na par-2); em 2024 os mata-matas
- BOL2-003 (media) B classificação (punições e bônus) — 2012/13; 2013/14; 2014/15; 2016/17; 2021; 2023; 2024: RSSSF bol2013 l.1041-1051: 'the match Flamengo-Sport Boys finished 1-1 and counted as a draw but Sport Boys were awarded 3 points and Flamengo 0 as Flamengo used too many foreign players; in addition, Flamengo had 2 more
- BOL2-004 (media) C placar (2012/13, dúvida resolvida pela 3ª fonte) — 2012/13: Soccerway (Nacional B 2012/13, resultados): Universitario Cochabamba 1-2 Guabira e Ciclon 2-2 Garcia Agreda, iguais à RSSSF (bol2013 l.958 '1-2 [3-1?]' e l.1004 '2-2 [0-0?]'); com 1-2 e 2-2 as tabelas dos grupos B e C da
- BOL2-005 (media) C placar (semifinal de 2020) — 2020: RSSSF bol2020 l.705 'Real Tomayapo 2-1 Fancesa [5-4 pen]'; Soccerway 20/12/2020 Tomayapo 3-1 Fancesa (o feed soma 1 gol ao vencedor dos pênaltis); a própria página da Wikipédia dá os gols Javier Martínez 67' e Matías Vic
- BOL2-006 (media) C jogo faltando (promoção de 2024) — 2024: RSSSF bol2024 l.1100-1107: 'Second Leg [Dec 23] Totora Real Oruro abd Royal Pari [abandoned at 3-0 in 81', Royal Pari walked off] ... NB: CD Totora Real Oruro promoted, Royal Pari relegated'; Wikipédia es 2024 (Play-off 
- BOL2-007 (media) C jogo faltando (2019) — 2019: Soccerway (Copa Simón Bolívar 2019, rodada 5, 18/08/2019): Deportivo Fortaleza 2-1 Independiente Petrolero. Com ele as duas linhas da RSSSF fecham (bol2019 l.1247: Independiente 14 J 7 V 43-21; Fortaleza 14 J 1 V 10 D 14
- BOL2-008 (media) C mando e data (mata-mata de 2026) — 2026: Soccerway (Copa Simón Bolívar 2026, resultados) tem os 30 jogos com data e mando (10/10 a 05/12/2026); os placares batem em 30 de 30. Lista em revisao/BOL2/sw_saida.txt (linhas '2026 mando' e '2026 sem data no pacote'). 
- BOL2-009 (media) C datas (leitor da Wikipédia e mata-mata sem data) — 2024; 2025: Wikipédia es 2024 l.834-1001 ('fecha = {{fecha|6|11|}}' ... final {{fecha|1|12|}}); Soccerway 2024 e 2025 dão as 44 datas (ex.: final de 2024 Real Oruro 2-0 ABB em 28/11 e ABB 3-0 Real Oruro em 01/12/2024). | SUGESTÃO: e
- BOL2-010 (baixa) C datas diferentes do Soccerway — 2012/13; 2013/14; 2014/15; 2017: Soccerway: Universidad Cruceña 9-0 Yacuiba em 29/11/2013, PSJ 0-2 Universitario de Pando em 18/11/2013, Yacuiba 1-7 PSJ em 13/11/2013; 2012/13 Flamengo 0-0 Oruro Royal 04/04/2013 (pacote 23/03); 2014/15 Universitario de 
- BOL2-011 (baixa) C mandos diferentes do Soccerway (fora de 2026) — 2012/13; 2013/14; 2017; 2018; 2022; 2023: Soccerway (lista em revisao/BOL2/sw_saida.txt, linhas 'mando'). Uma fonte contra outra; nos jogos extras e na final única o campo pode ser neutro. | SUGESTÃO: conferir os 5 de 2012/13 na RSSSF (bol2013, grupo A) antes de
- BOL2-012 (baixa) C placares e pênaltis (fonte única x Soccerway) — 2012/13 a 2024: Soccerway (lista em revisao/BOL2/sw_saida.txt); RSSSF bol2018 l.1155, bol2019 l.1263 e l.1277, bol2020 l.670 e 678. | SUGESTÃO: os 3 pênaltis que faltam pela RSSSF; tirar os pênaltis da ida nas 3 séries; os 16 placares s
- BOL2-013 (media) E clube (homônimo juntado) — 2021: Wikipédia es 2021 (l.143 e nota l.408): 'San José es Oruro de Caracollo ... El Club es un equipo amateur perteneciente a la localidad de Caracollo y que no forma parte del equipo liguero, el Club San José, ni es de su pr
- BOL2-014 (media) E clube (cidade errada, dado da bol-1) — várias: ABB: sempre no grupo de La Paz (RSSSF bol04 Group A '[La Paz]', bol2023 Grupo 4 (La Paz), bol2024 Grupo 4 (La Paz)); Wikipédia es 2024 'ABB de la Paz', final no Municipal de Villa Ingenio, El Alto. Atlético Pompeya: 'Atl
- BOL2-015 (media) E clube (31 de Octubre de 2010) — 2010: RSSSF bol2010 l.1189: '31 de Octubre-Huanuni ... [Oruro]'; Wikipédia es 2010 liga o clube a 'Club Empresa Minera Huanuni'; o artigo desse clube: 'hasta el año 2012 conocido bajo el nombre de 31 de Octubre ... sede en Hua
- BOL2-016 (media) E clube (mesmo clube com dois nomes?) — 1989-2023 (bol-2); 1969-1972 (bol-1): Wikipédia es 'Club Deportivo Universidad Cruceña' (clube da UAGRM, Santa Cruz de la Sierra, fundado em 24/04/1954): 'Temporadas en Primera División: 1 (1972)' e participações na Copa Simón Bolívar 1989, 1990, 1996, 2011-
- BOL2-017 (baixa) E clube (nome errado na fonte, bol-1) — 1975 (bol-1): RSSSF bolhist l.807 '5. Francesa Sucre'; a mesma RSSSF escreve 'Francesa' para a Fancesa em 2013/14 (bol2014 l.892), que a própria coleta já trata como erro (REGRAS_2 'francesa' -> Fancesa, só de 2011 em diante). A Fance
- BOL2-018 (baixa) E clube (sem cidade) — 1992; várias: Wikipédia es (ascenso), 1992: 'Departamento de La Paz' Universidad Católica. | SUGESTÃO: região La Paz (cidade em branco até uma 2ª fonte); os 48: tentar a ficha dos clubes nas páginas da Wikipédia es das temporadas (tab
- BOL2-019 (media) D artilheiros — várias: Wikipédia es (ascenso), coluna 'Goleador': 1996 Víctor Hugo Antelo 14; 2003 Ronald Justiniano 14; 2006 Juan Maraude 15; 2009 Gonzalo Acosta 16; 2010 Derlis Paredes 8; 2011/12 Gróber Cuéllar 9; 2012/13 Juan Maraude; 2013/
- BOL2-020 (baixa) A finais de 1989-1997 (fonte nova) — 1989-1997: Wikipédia es (ascenso) dá o placar das duas partidas da final de cada ano (1989 2:0 0:0; 1990 2:0 0:0; 1991 2:4 2:0 e 3:0 na prorrogação; 1992 4:0 3:1; 1993 6:0 3:1; 1994 0:3 5:0; 1995 2:1 5:1; 1996 2:2 4:2; 1997 6:2 2:1
- BOL2-021 (baixa) C fases e grupos — 1998-2000; 2006-2010; 2024: RSSSF bol98 l.768-798, bol09 (Group A com as tabelas 'Grupo A1' e 'Grupo A2'), bol08. Mesmo tipo do PAR2-007 (acerta_grupos). | SUGESTÃO: 1998-2000 como mata_mata ida_volta; 2006-2010 grupo 'A' (e 'B') para os 18 jogos d
- BOL2-022 (baixa) C detalhes das finais — 2000; 2009: Wikipédia es (ascenso): 2000 '(6:5 pen.)' (a RSSSF bolcuphist também diz [4-2 pen]: fica a RSSSF, sem 3ª fonte); 2009 '2:1 2:3* ... Ciclón perdió el partido de vuelta por hacer actuar cinco jugadores extranjeros' (Wikipé
- BOL2-023 (baixa) F ficha e textos — : db/futebol.db (só leitura) x pacote: edições, campeões, jogos e classificação iguais (revisao/BOL2/pacote_x_banco.py). | SUGESTÃO: rodar de novo documentar.py depois do commit e da carga; trocar 'per-2' por 'bol-2' nas d

## 10. Arquivos e comandos

Código em `coleta/bol-2/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas das temporadas da 2ª divisão boliviana para |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da bol-2 (docstring corrigida em 25/12/2026, BOL2-023; o código veio da per-2): a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_bol2.py` | Clubes da 2ª divisão boliviana (bol-2): as regras daqui vêm antes das da 1ª divisão (coleta/bol-1/clubes_bol.py), que |
| `conferir.py` | Conferência de cada edição da bol-2 (código copiado da per-2; BOL2-023): nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 2ª divisão boliviana (bol-2): o 2º nível nacional (escopo A, aprovado pelo Guilherme em 16/12/2026), 38 edições |
| `explicacoes.py` | Correções e explicações da coleta da 2ª divisão boliviana (bol-2), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes da 2ª divisão boliviana (Copa Simón Bolívar como torneio de acesso, Nacional B) e grava o pacote em |
| `ler_rsssf.py` | Lê os jogos de cada edição da bol-2: trechos da etapa nacional da 2ª divisão ("Copa Simón Bolívar", "Nacional B") das |
| `soccerway.py` | Soccerway (3ª fonte da bol-2, achada pela revisão em 16/12/2026; BOL2-008, BOL2-009, BOL2-010): o feed de resultados |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da bol-2 (código copiado da per-2; BOL2-023) (data/coleta/bol-2/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol da 2ª divisão boliviana (data/coleta/bol-2/wikipedia/es_<chave>.txt; BOL2-023: o texto abaixo é o |

- Fontes baixadas: `data/coleta/bol-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/bol-2/pacote/`; relatório: `docs/coleta/bol-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/bol-2/baixar_wikipedia.py
python coleta/bol-2/importar.py
python coleta/bol-2/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py bol-2 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

