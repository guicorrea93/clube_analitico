# Segunda Divisão Colombiana (`col-2`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/col-2/pacote/`, do código `coleta/col-2/` e do relatório `docs/coleta/col-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 40, de 1991 a 2026-II; 2 sem jogos.
- **Jogos:** 8556 (8556 com placar); **gols:** 20156; **gols com autor:** 614 (3%); **cartões:** 0.
- **Clubes:** 91; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 40 edições; **tabelas publicadas guardadas para conferência:** 1057 linhas.
- **No banco:** sim; **último commit do pacote:** 95cd0159e.
- **Observação da competição:** Categoría Primera B, 2ª divisão colombiana, de 1991 (a primeira temporada) a 2025: uma edição por título da lista de campeões da RSSSF. 1995/96 e 1996/97 no calendário europeu, com o Torneo Adecuación de 1997 à parte; 2021 e 2025 com dois torneios (I e II). Em 2002 a Primera B foi jogada junto com o Torneo Nacional de Reservas: os times reservas dos clubes da 1ª entram como clube à parte ("<clube> (reservas)"). Jogos completos de 1995/96, 2000, 2001 e 2003 a 2025; parciais nos outros anos; 1993 e 1994 só com a ordem final.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 2ª divisão colombiana (col-2, Categoría Primera B): uma por título da lista da RSSSF (col2champ.html), 37 de
1991 a 2025 (escopo aprovado pelo Guilherme em 02/12/2026). Antes de 1991 não houve 2ª divisão nacional.

1995 foi o torneio de transição; 1995/96 e 1996/97 seguiram o calendário europeu e o Torneo Adecuación de 1997 é edição à
parte; 2021 teve dois torneios (2021-I e 2021-II). Os torneios dentro do ano (Copa Concasa I e II, Torneo I e II, Apertura e
Finalización) são fases da edição anual. A final extra de 2021 (Huila, campeão de 2020, x Quindío, campeão de 2021-I) é fase de
desempate da 2021-I, sem título à parte.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção "Second Level" das páginas anuais da col-1
  (data/coleta/col-1/rsssf/, só leitura), com as linhas do texto puro (rsssf_sul.texto).
- wiki: chave da página da Wikipédia em espanhol (data/coleta/col-2/wikipedia/es_<chave>.txt, "Primera B <ano> (Colombia)").
  Numa edição com trechos e wiki, a Wikipédia só entra nas fases de `wiki_fases` (as que a página da RSSSF não tem).
- tabelas: trechos da RSSSF lidos só pelas tabelas (conferência e classificação das edições da Wikipédia e das sem jogos).
```

**Fontes:** RSSSF (seção "Second Level" das páginas anuais em `data/coleta/col-1/rsssf/`): base de jogos de 1995/96, 1996/97 e 2000-2010, com fases, grupos, rodadas, datas e autores dos gols; tabelas publicadas (conferência) e o "Final Ranking" de 1991-1998 (ordem oficial da classificação). Wikipédia em espanhol (páginas "Primera B <ano> (Colombia)", `data/coleta/col-2/wikipedia/`): jogos de 1991, 1992, 1995, 1997-1999 e 2011-2025, a fase regular de 2003 (a RSSSF só traz as últimas rodadas) e a promoção de 2010; a ficha é a segunda fonte do campeão e do vice. A ESPN e o ogol não têm a Primera B.

**Clubes:** a identidade segue o artigo da Wikipédia em espanhol (o mesmo artigo é o mesmo clube, salvo quando ele diz que o clube desapareceu ou foi fundado de novo): Academia Bogotana é o Girardot FC; Bello FC, o Atlético Bello; Itagüí FC e Florida Soccer, o Deportivo Antioquia; Unión Soacha, o Pumas de Casanare; Depor FC, o Atlético FC de Cali; Deportivo Rionegro, o Leones FC; Chicó FC, o Boyacá Chicó. A RSSSF diz que o Atlético Buenaventura virou o Unicosta em 1995 (mudança para Barranquilla); a Wikipédia os trata como clubes diferentes: ficam separados.

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). A promoção contra a 1ª divisão é a fase "Desempate da promoção (contra a 1ª divisão)"; ela e os desempates não contam na tabela, e quem só joga desempates fica fora da classificação. A classificação é o "Final Ranking" da RSSSF quando existe (1991-1998); depois, a tabela publicada que fecha com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o campeão e o vice da lista da RSSSF ficam em 1º e 2º. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 20.
- **Edições com alguma tabela divergente** (17; motivo no relatório, na edição): 1991, 1992, 1995, 1995/96, 1996/97, 1997, 1999, 2000, 2002, 2008, 2011, 2012, 2013, 2015, 2016, 2018, 2020.
- **Edições sem tabela para conferir** (3): 1993, 1994, 1998.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 10 | 778 | 44% | 0% | 49% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 2581 | 100% | 0% | 99% | 0% | 0% | 0% | 10% | 0.0 |
| 2010s | 10 | 3246 | 100% | 0% | 89% | 3% | 0% | 0% | 0% | 0.0 |
| 2020s | 10 | 1951 | 100% | 0% | 82% | 2% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1991: 10 clubes
- 1992: 12 clubes
- 1993 a 1995/96: 14 clubes
- 1996/97 a 1998: 16 clubes
- 1999: 8 clubes
- 2000 a 2001: 16 clubes
- 2002: 27 clubes
- 2003: 17 clubes
- 2004 a 2007: 18 clubes
- 2008: 19 clubes
- 2009 a 2011: 18 clubes
- 2012: 19 clubes
- 2013 a 2014: 18 clubes
- 2015 a 2018: 16 clubes
- 2019: 17 clubes
- 2020 a 2021-I: 16 clubes
- 2021-II: 15 clubes
- 2022: 16 clubes
- 2023: 17 clubes
- 2024 a 2026-II: 16 clubes

**Pontos por vitória:**

- 1991 a 1994: 2
- 1995 a 2026-II: 3

**Nome oficial:**

- 1991 a 1996/97: Primera B <ano> (Copa Concasa)
- 1997: Primera B <ano> – Torneo Adecuación (Copa Concasa)
- 1998: Primera B <ano> (Copa Águila)
- 1999 a 2006: Primera B <ano>
- 2007 a 2009: Primera B <ano> (Copa Premier)
- 2010 a 2012: Primera B <ano> (Torneo Postobón)
- 2013 a 2017: Primera B <ano>
- 2018: Primera B <ano> (Torneo Águila)
- 2019 a 2020: Primera B <ano>
- 2021-I: Primera B <ano>-I
- 2021-II: Primera B <ano>-II
- 2022 a 2024: Primera B <ano>
- 2025-I: Primera B <ano>-I (Torneo Apertura)
- 2025-II: Primera B <ano>-II (Torneo Finalización)
- 2026-I: Primera B <ano>-I (Torneo Apertura)
- 2026-II: Primera B <ano>-II (Torneo Finalización)

**Formato** (fases na ordem, do edicoes.csv):

- 1991: 2 grupos + pontos corridos
- 1992: pontos corridos
- 1993 a 1994: sem jogos (só a tabela final)
- 1995 a 1995/96: 2 grupos + pontos corridos
- 1996/97: 2 grupos + mata-mata
- 1997: pontos corridos
- 1998 a 1999: 2 grupos + pontos corridos
- 2000 a 2001: pontos corridos + 2 grupos + pontos corridos
- 2002: 3 grupos + mata-mata
- 2003 a 2005: pontos corridos + 2 grupos + mata-mata
- 2006: pontos corridos + desempate
- 2007 a 2010: pontos corridos + 2 grupos + mata-mata + desempate
- 2011: pontos corridos + mata-mata + desempate
- 2012 a 2013: pontos corridos + 2 grupos + mata-mata + desempate
- 2014: pontos corridos + mata-mata + 2 grupos + mata-mata + desempate
- 2015 a 2016: pontos corridos + 2 grupos + mata-mata
- 2017: pontos corridos + mata-mata
- 2018: pontos corridos + 2 grupos + mata-mata
- 2019: pontos corridos + 2 grupos + mata-mata + desempate
- 2020: pontos corridos + 2 grupos + mata-mata
- 2021-I: pontos corridos + 2 grupos + mata-mata + desempate
- 2021-II: pontos corridos + 2 grupos + mata-mata
- 2022: pontos corridos + 2 grupos + mata-mata + desempate
- 2023 a 2026-I: pontos corridos + 2 grupos + mata-mata
- 2026-II: pontos corridos + 2 grupos + mata-mata + desempate

**Fases e grupos de cada edição com mais de uma fase:**

- 1991: Apertura (grupos, 2 grupos); Finalización (grupos, 2 grupos); Quadrangular final (liga)
- 1992: Copa Concasa I (liga); Copa Concasa II (liga); Quadrangular final (liga)
- 1995: Primeira fase (grupos, 2 grupos); Hexagonal final (liga)
- 1995/96: Copa Concasa I (grupos, 2 grupos); Copa Concasa II (grupos, 2 grupos); Quadrangulares semifinais (grupos, 2 grupos); Quadrangular final (liga)
- 1996/97: Copa Concasa I (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 1998: Quadrangulares semifinais (grupos, 2 grupos); Quadrangular final (liga)
- 1999: Quadrangulares semifinais (grupos, 2 grupos); Quadrangular final (liga)
- 2000: Primeira fase (liga); Segunda fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Quadrangular final (liga)
- 2001: Primeira fase (liga); Segunda fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Quadrangular final (liga)
- 2002: Primeira fase (grupos, 3 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2003: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2004: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2005: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2006: Torneo I (liga); Torneo II (liga); Torneo I: Quadrangular final (liga); Torneo II: Quadrangular final (liga); Desempate do 2º lugar (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2007: Torneo I (liga); Torneo II (liga); Torneo I: Quadrangulares semifinais (grupos, 2 grupos); Torneo II: Quadrangulares semifinais (grupos, 2 grupos); Torneo I: Final (mata_mata, ida_volta); Torneo II: Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2008: Copa Premier I (liga); Copa Premier II (liga); Copa Premier I: Quadrangulares semifinais (grupos, 2 grupos); Copa Premier II: Quadrangulares semifinais (grupos, 2 grupos); Copa Premier I: Final (mata_mata, ida_volta); Copa Premier II: Final (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2009: Copa Premier I (liga); Copa Premier II (liga); Copa Premier I: Quadrangulares semifinais (grupos, 2 grupos); Copa Premier II: Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2010: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2011: Apertura (liga); Finalización (liga); Apertura: Quartas de final (mata_mata, ida_volta); Finalización: Quartas de final (mata_mata, ida_volta); Apertura: Semifinal (mata_mata, ida_volta); Apertura: Final (mata_mata, ida_volta); Finalización: Semifinal (mata_mata, ida_volta); Finalización: Final (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2012: Apertura (liga); Finalización (liga); Apertura: Quadrangulares semifinais (grupos, 2 grupos); Finalización: Quadrangulares semifinais (grupos, 2 grupos); Apertura: Final (mata_mata, ida_volta); Finalización: Final (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2013: Apertura (liga); Finalización (liga); Apertura: Quadrangulares semifinais (grupos, 2 grupos); Finalización: Quadrangulares semifinais (grupos, 2 grupos); Apertura: Final (mata_mata, ida_volta); Finalización: Final (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2014: Apertura (liga); Finalización (liga); Apertura: Quartas de final (mata_mata, ida_volta); Finalización: Quadrangulares semifinais (grupos, 2 grupos); Apertura: Semifinal (mata_mata, ida_volta); Apertura: Final (mata_mata, ida_volta); Finalización: Final (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate da promoção (contra a 1ª divisão) (mata_mata, ida_volta)
- 2015: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2016: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2017: Apertura (liga); Finalización (liga); Apertura: Quartas de final (mata_mata, ida_volta); Finalización: Quartas de final (mata_mata, ida_volta); Apertura: Semifinal (mata_mata, ida_volta); Apertura: Final (mata_mata, ida_volta); Finalización: Semifinal (mata_mata, ida_volta); Finalización: Final (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2018: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2019: Apertura (liga); Finalización (liga); Apertura: Quadrangulares semifinais (grupos, 2 grupos); Finalización: Quadrangulares semifinais (grupos, 2 grupos); Apertura: Final (mata_mata, ida_volta); Finalización: Final (mata_mata, ida_volta); Desempate do acesso (mata_mata, ida_volta)
- 2020: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2021-I: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta); Desempate do título (final extra) (mata_mata, ida_volta)
- 2021-II: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2022: Apertura (liga); Finalización (liga); Apertura: Quadrangulares semifinais (grupos, 2 grupos); Finalización: Quadrangulares semifinais (grupos, 2 grupos); Apertura: Final (mata_mata, ida_volta); Finalización: Final (mata_mata, ida_volta); Final (mata_mata, ida_volta); Desempate do acesso (mata_mata, ida_volta)
- 2023: Apertura (liga); Finalización (liga); Apertura: Quadrangulares semifinais (grupos, 2 grupos); Finalización: Quadrangulares semifinais (grupos, 2 grupos); Apertura: Final (mata_mata, ida_volta); Finalización: Final (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2024: Apertura (liga); Finalización (liga); Apertura: Quadrangulares semifinais (grupos, 2 grupos); Finalización: Quadrangulares semifinais (grupos, 2 grupos); Apertura: Final (mata_mata, ida_volta); Finalización: Final (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2025-I: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2025-II: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2026-I: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2026-II: Primeira fase (liga); Quadrangulares semifinais (grupos, 2 grupos); Final (mata_mata, ida_volta); Desempate do acesso (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 31 edições
- RSSSF: 9 edições

**Observações das edições:**

- 1995: torneio de transição para o calendário europeu
- 1997: Torneo Adecuación: torneio à parte, de transição de volta ao calendário anual
- 2002: jogada junto com o Torneo Nacional de Reservas: os times B dos clubes da 1ª entram como reservas; vice o Alianza Petrolera, finalista da Primera B pela Dimayor (a RSSSF dá o Deportes Tolima B, D-57)
- 2003: fase regular pela Wikipédia em espanhol (a página da RSSSF só traz as últimas rodadas)
- 2011: fase regular e promoção pela Wikipédia em espanhol; o mata-mata de cada torneio e a final do ano pela RSSSF
- 2020: sem acesso nem rebaixamento pela pandemia; o campeão jogou a final extra com o da 2021-I
- 2021-I: a final extra (Huila, campeão de 2020, x Quindío, campeão da 2021-I) entra como fase de desempate
- 2025-I: Torneo Apertura (D-48): campeão Jaguares, vice Patriotas Boyacá; a grande final do ano não foi jogada porque os dois campeões subiram pela reclassificação
- 2025-II: Torneo Finalización (D-48): campeão Cúcuta Deportivo, vice Real Cundinamarca; a grande final do ano não foi jogada porque os dois campeões subiram pela reclassificação
- 2026-I: Torneo Apertura: campeão Envigado, vice Real Cartagena (Wikipédia em espanhol; a lista da RSSSF vai até 2025)
- 2026-II: Torneo Finalización: campeão Deportes Quindío, vice Boca Juniors de Cali (Wikipédia em espanhol); subiram o Quindío (1º da reclassificação) e o Real Cartagena (repescagem contra o Envigado, 1-0 e 2-0 para o Real Cartagena, na fase "Desempate do acesso")

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Cúcuta Deportivo: 4
- Envigado: 3
- Atlético Huila: 3
- Real Cartagena: 3
- Deportes Quindío: 3
- Boyacá Chicó: 3
- Cortuluá: 2
- Atlético Bucaramanga: 2
- Deportivo Pasto: 2
- Deportivo Pereira: 2
- Jaguares de Córdoba: 2
- Unión Magdalena: 2
- Deportes Tolima: 1
- Unicosta: 1
- Centauros Villavicencio: 1
- Internacional de Bogotá: 1
- Águilas Doradas: 1
- Alianza FC: 1
- Uniautónoma: 1
- América de Cali: 1
- Patriotas Boyacá: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1991 | Envigado | Alianza Llanos |
| 1992 | Atlético Huila | Alianza Llanos |
| 1993 | Cortuluá | Fiorentina de Florencia |
| 1994 | Deportes Tolima | Deportivo Antioquia |
| 1995 | Atlético Bucaramanga | Lanceros Boyacá |
| 1995/96 | Cúcuta Deportivo | Girardot FC |
| 1996/97 | Unicosta | Lanceros Boyacá |
| 1997 | Atlético Huila | Cúcuta Deportivo |
| 1998 | Deportivo Pasto | Deportivo Pereira |
| 1999 | Real Cartagena | Deportivo Antioquia |
| 2000 | Deportivo Pereira | Unión Magdalena |
| 2001 | Deportes Quindío | Leones FC |
| 2002 | Centauros Villavicencio | Alianza FC |
| 2003 | Boyacá Chicó | Pumas de Casanare |
| 2004 | Real Cartagena | Deportivo Antioquia |
| 2005 | Cúcuta Deportivo | Bajo Cauca FC |
| 2006 | Internacional de Bogotá | Valledupar FC |
| 2007 | Envigado | Academia FC |
| 2008 | Real Cartagena | Leones FC |
| 2009 | Cortuluá | Atlético Bucaramanga |
| 2010 | Águilas Doradas | Deportivo Pasto |
| 2011 | Deportivo Pasto | Patriotas Boyacá |
| 2012 | Alianza FC | América de Cali |
| 2013 | Uniautónoma | Fortaleza CEIF |
| 2014 | Jaguares de Córdoba | Deportes Quindío |
| 2015 | Atlético Bucaramanga | Fortaleza CEIF |
| 2016 | América de Cali | Tigres FC |
| 2017 | Boyacá Chicó | Leones FC |
| 2018 | Cúcuta Deportivo | Unión Magdalena |
| 2019 | Deportivo Pereira | Boyacá Chicó |
| 2020 | Atlético Huila | Cortuluá |
| 2021-I | Deportes Quindío | Cortuluá |
| 2021-II | Unión Magdalena | Cortuluá |
| 2022 | Boyacá Chicó | Atlético Huila |
| 2023 | Patriotas Boyacá | Fortaleza CEIF |
| 2024 | Unión Magdalena | Llaneros FC |
| 2025-I | Jaguares de Córdoba | Patriotas Boyacá |
| 2025-II | Cúcuta Deportivo | Real Cundinamarca |
| 2026-I | Envigado | Real Cartagena |
| 2026-II | Deportes Quindío | Boca Juniors de Cali (refundado) |

**Rebaixados marcados na classificação:** 4 em 4 edições (só onde a tabela publicada marca a queda); quem mais caiu: River Plate de Buga (1), Alianza Llanos (1), Real Floridablanca (1), Deportivo El Cerrito (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/col-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 1)

- **2001 · col01:1334:** [decidido fora de campo, gm = 2, gv = 0] abandonado aos 40' com 2-0 para o Unión Magdalena (5 expulsos do Cúcuta) e dado 2-0 ("apparently awarded 2-0", RSSSF); a tabela da página conta a vitória de 2-0

### Tabelas da página que não são da edição (`TABELAS_FORA`, 4)

- **1995/96 · col96:1360:** reclassificação (soma da Copa Concasa I e II, com bônus), não é tabela de uma fase
- **1995/96 · col96:1365:** reclassificação (soma da Copa Concasa I e II, com bônus), não é tabela de uma fase
- **1995 · col95:65:** é a tabela do hexagonal final, quebrada em duas pela linha "3 Alianza Llanos" (sem ponto); a mesma tabela está na página da Wikipédia (wiki-es_1995:923), que entra na conferência
- **1995 · col95:68:** segunda metade da tabela do hexagonal final (ver col95:65)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 21)

- **1991:** Divergências de 1 gol ou de um resultado em 4 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (sem outra fonte com os jogos).
- **1992:** Copa Concasa II: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (ex.: pelos 12 jogos listados, o Alianza Llanos fez 8-3-1; a tabela dá 6-5-1). Na Concasa I, diferenças de 1 a 2 gols. Sem outra fonte com os jogos.
- **1995:** Diferenças de gols nos grupos e no hexagonal final: a tabela da Wikipédia em espanhol não bate com os resultados da própria página; a tabela do hexagonal é a mesma na RSSSF (col95:65), então o erro está nos placares da Wikipédia. Sem outra fonte com os jogos.
- **1995/96:** A página da RSSSF traz 10 das 13 datas da Copa Concasa I (faltam 21 jogos), 23 dos 24 jogos dos quadrangulares e 4 dos 12 do quadrangular final; a Wikipédia não tem os jogos desta temporada. As linhas que não fecham vêm desses jogos que faltam.
- **1996/97:** Copa Concasa I: a página da RSSSF dá alguns jogos sem placar ("Unk", só o resultado: "draw", "home win") e eles ficam de fora; a Copa Concasa II e a fase de playoff só têm tabelas, e os playoffs do título têm só 2 jogos ("Further results unknown"). A Wikipédia não tem os jogos desta temporada.
- **1997:** Diferenças de 1 a 3 gols no hexagonal: a tabela da Wikipédia em espanhol não bate com os resultados da própria página.
- **1999:** Quadrangulares semifinais: a página da Wikipédia traz 21 dos 24 jogos (faltam jogos do grupo A); a fase regular não tem jogos em nenhuma fonte (só os quadrangulares e o quadrangular final).
- **2000:** Girardot FC x El Cóndor (col00:1165): a página da RSSSF diz que a vitória de 0-2 dada ao El Cóndor foi anulada ("temporary award ... revoked") e fica o 1-0 do campo; a tabela da página ainda conta o 0-2.
- **2002:** Grupo Sul: a página da RSSSF tem 4 jogos por rodada para 10 clubes (falta um por rodada); a tabela dá 9 jogos ao Deportivo Pereira B (a página tem 8) e 8 ao El Cerrito (a página tem 9). Grupos Norte e Centro com rodadas incompletas pelo mesmo motivo. O vice da lista da RSSSF é o Deportes Tolima B (finalista); a Wikipédia dá a Alianza Petrolera, porque separa o título da Primera B do torneio de reservas: fica a Alianza Petrolera (D-57 a), com o Tolima B na nota.
- **2008:** Copa Premier I, quadrangulares: diferença de 1 gol entre Leones FC (Deportivo Rionegro) e Valledupar FC num jogo da página da RSSSF.
- **2011:** Apertura: diferença de gols em 3 linhas (Academia, Centauros x Unión Magdalena): a tabela da Wikipédia em espanhol não bate com os resultados da própria página e da RSSSF (a tabela col2011 é igual à da Wikipédia).
- **2011:** Datas (D-228 e a coluna "Día" da Wikipédia, 25/12/2026): o título de cada rodada dá só o intervalo ("Fecha 1 - 28 al 30 de enero de 2011") e a coluna "Día" de cada jogo dá o dia da semana ("vie", "sab", "dom", com rowspan). Dentro do intervalo de uma rodada (2 a 4 dias seguidos), cada dia da semana cai num dia só: o dia da semana dá a data exata (212 jogos). Quando a coluna traz dia e mês ("16/3"), é jogo adiado ou antecipado e vale essa data, também nas rodadas de data única (13 jogos; antes 6 ficavam sem data e 7 com a data da rodada). Com mais de um dia possível ou sem o dia na linha, o jogo ficaria sem data, com o intervalo: nenhum caso em 2011 (ler_rsssf.dia_pela_coluna).
- **2012:** Finalización, quadrangular B: falta na Wikipédia um jogo (Alianza Petrolera x Atlético Bucaramanga); a RSSSF só tem as tabelas. Fase regular do Finalización: a tabela da Wikipédia em espanhol não bate com os resultados da própria página (um resultado).
- **2013:** Diferenças de 1 ou 2 gols em 5 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página.
- **2015:** Diferenças de gols em 2 linhas: a tabela da Wikipédia em espanhol não bate com os resultados da própria página.
- **2016:** A linha do Universitario de Popayán na tabela da Wikipédia não soma (14+7+10 = 31 para 32 jogos; no quadrangular, 0+3+2 = 5 para 6): o erro é da tabela.
- **2018:** A linha do Barranquilla FC na tabela da Wikipédia dá 9 vitórias e 10 empates com os mesmos gols dos jogos (que dão 8 e 11): o erro é da tabela.
- **2020:** As linhas do Real San Andrés e do Tigres na tabela da Wikipédia não somam (6+2+8 = 16 e 2+6+10 = 18 para 17 jogos): o erro é da tabela.
- **2021-I:** A Wikipédia dá o título da 2021-I ao Atlético Huila, que ganhou a final extra contra o Deportes Quindío (campeão do torneio); a lista da RSSSF e o escopo dão o título ao Quindío, e a final extra entra como "Desempate do título (final extra)".
- **2025-I:** D-48 (04/12/2026): 2025 em duas edições, como 2021. A RSSSF (col2champ) dá um título só, do Jaguares, com o Cúcuta Deportivo de vice; a Dimayor e a Wikipédia dão dois campeões: Jaguares no Apertura (0-0 e 3-0 contra o Patriotas Boyacá) e Cúcuta no Finalización (contra o Real Cundinamarca). A grande final não foi jogada.
- **2025-II:** D-48 (04/12/2026): o Finalización de 2025 é edição à parte; campeão Cúcuta Deportivo (final contra o Real Cundinamarca, 3-2 nos pênaltis).

### Identidade dos clubes

Regras em `coleta/col-2/clubes_col2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes da Primera B colombiana (col-2): as regras daqui vêm antes das da Copa Colombia (coleta/col-copa/clubes_copa.py) e da
1ª divisão (coleta/col-1/clubes_col.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de anos.

Times reservas de clubes da 1ª (a Primera B de 2002 teve os de Millonarios, Junior, Medellín, Tolima e outros) entram como
clube à parte, "<clube> (reservas)", como na 2ª divisão argentina.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Colômbia)"; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (2):** 1993 e 1994 (nem a RSSSF nem a Wikipédia têm os jogos): entram com a ordem final da RSSSF ("Final Ranking") e o campeão.
- **Edições sem jogos** (2): 1993, 1994.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 02/12/2026 (fase 3 do plano único, 2ª divisão da Colômbia, 3ª no ranking FIFA da CONMEBOL). Ainda não está no banco.
- Vices a confirmar com o Guilherme: 2002 (RSSSF: Deportes Tolima B, finalista; Wikipédia: Alianza Petrolera, que separa o título da Primera B do torneio de reservas) e 2025 (RSSSF: Cúcuta; Wikipédia: Patriotas). Ficaram os da RSSSF.
- Sem jogos: 1993 e 1994 (só a ordem final da RSSSF). Jogos parciais: 1991, 1992 e 1995 (Wikipédia, com tabelas que não fecham com os próprios resultados), 1995/96 (a RSSSF tem 10 das 13 datas da Copa Concasa I), 1996/97 (jogos "Unk" sem placar; a Concasa II só com tabelas), 1997-1999 (só as fases finais), 2002 e 2004 (rodadas incompletas). Fonte que resolveria: jornais da época (El Tiempo).
- Identidade dos clubes pelo artigo da Wikipédia em espanhol. A RSSSF diz que o Atlético Buenaventura virou o Unicosta em 1995; a Wikipédia os separa (ficaram separados). Pendência da col-copa: lá Depor FC e Atlético FC de Cali são dois clubes; o artigo é um só (na col-2 estão juntos); corrigir só com o ok do Guilherme.
- Em 2000 e 2001 a 1ª fase (cuadrangulares regionais) fica sem grupo: a página não marca os grupos.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/col-2.md`):

- RC5-455 (alta) B pódio: 3º trocado por pontos por jogo sem grupos desiguais (D-263) — 2009; 2017: Wikipédia es, 'Tabla de reclasificación' (soma do ano): 2009 '2. Itagüí Ditaires 85 (50 PJ), 3. Deportivo Rionegro 84 (48)' (data/coleta/col-2/wikipedia/es_2009.txt:1260-1290); 2017 '2. Cúcuta Deportivo 40 PJ 66, Dif 19 
- RC5-457 (media) B ordem fora do pódio contra a tabla de reclasificación (D-247 larga) — 2007; 2008; 2012; 2022; 2023; 2024: Wikipédia es 'Tabla de reclasificación': 2007 Patriotas, Valledupar, Depor Jamundí (= Atlético FC) nessa ordem; 2008 Depor Jamundí, Academia, Juventud Soacha; 2012 Cortuluá, Universitario, Deportivo Pereira: é a ordem de

## 10. Arquivos e comandos

Código em `coleta/col-2/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas das temporadas da Primera B colombiana (1991-2026, |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da col-2: a ficha ("campeón" ou "primero", "subcampeón" ou "segundo") da página de cada temporada |
| `clubes_col2.py` | Clubes da Primera B colombiana (col-2): as regras daqui vêm antes das da Copa Colombia (coleta/col-copa/clubes_copa.py) e da |
| `conferir.py` | Conferência de cada edição da col-2: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 2ª divisão colombiana (col-2, Categoría Primera B): uma por título da lista da RSSSF (col2champ.html), 37 de |
| `explicacoes.py` | Correções e explicações da coleta da 2ª divisão colombiana (col-2), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes da 2ª divisão colombiana (Primera B) e grava o pacote em data/coleta/col-2/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da col-2: trechos da seção "Second Level" das páginas anuais da RSSSF (data/coleta/col-1/rsssf/, |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da col-2 (data/coleta/col-2/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/col-2/wikipedia/es_<chave>.txt): cópia do leitor da col-1 com as fases da |

- Fontes baixadas: `data/coleta/col-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/col-2/pacote/`; relatório: `docs/coleta/col-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/col-2/baixar_wikipedia.py
python coleta/col-2/importar.py
python coleta/col-2/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py col-2 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

