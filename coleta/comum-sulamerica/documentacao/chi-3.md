# Terceira Divisão Chilena (`chi-3`) — documentação

Gerado por `python coleta/comum-sulamerica/documentar.py` a partir do pacote `data/coleta/chi-3/pacote/`, do código `coleta/chi-3/` e do relatório `docs/coleta/chi-3.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 48, de 1981 a 2026; 11 sem jogos.
- **Jogos:** 7564 (7555 com placar); **gols:** 23517; **gols com autor:** 6 (0%); **cartões:** 0.
- **Clubes:** 175; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 48 edições; **tabelas publicadas guardadas para conferência:** 1529 linhas.
- **No banco:** ainda não; **último commit do pacote:** e9465198d.
- **Observação da competição:** 3º nível chileno de cada época, de 1981 a 2026: a Tercera División (1981-2011; Tercera A de 2009 em diante) e a Segunda División Profesional (2012 em diante; Liga de Segunda em 2026). Uma edição por título (lista da RSSSF até 2011; historial da Wikipédia em espanhol de 2012 em diante); 1985 com Apertura e Clausura e os torneios de Transición de 2013 e 2017 à parte. Times B dos clubes da 1ª entram como clube à parte ("<clube> (reservas)"). Jogos de 1981-1982, 1997 e 1999-2026 (1983-1996 quase só as tabelas; 2012 e 2026 só as tabelas e a promoção).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do 3º nível chileno (chi-3): o 3º nível de cada época (escopo A, aprovado pelo Guilherme em 22/12/2026), 48 edições
de 1981 a 2026.

- Tercera División (1981-2011; Tercera A de 2009 em diante): uma edição por título da lista da RSSSF (chile3champ.html);
  1985 teve dois torneios com campeão (Apertura e Clausura). A "Tercera" de 2012 da lista (Trasandino) já era o 4º nível
  (a Segunda División Profesional foi criada em fevereiro de 2012) e fica de fora;
- Segunda División Profesional (2012 em diante; "Liga de Segunda" em 2026): uma edição por título do historial do artigo
  "Liga de Segunda" da Wikipédia em espanhol, com os torneios de Transición de 2013 e 2017 à parte.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)] na seção do 3º nível das páginas anuais da chi-1
  (data/coleta/chi-1/rsssf/, só leitura): 1981, 1982, 1994-2011;
- wiki: chave da página da Wikipédia em espanhol (data/coleta/chi-3/wikipedia/es_<chave>.txt): a base de 1983-1993 (quase
  só as tabelas) e de 2012 em diante; com trechos, wiki_fases=set(): da Wikipédia só a ficha (campeão, vice).
```

**Fontes:** RSSSF (seção do 3º nível das páginas anuais em `data/coleta/chi-1/rsssf/`): jogos e tabelas de 1981, 1982 e 1994 a 2011. Wikipédia em espanhol (`data/coleta/chi-3/wikipedia/`): tabelas de 1983 a 1993 e jogos e tabelas da Segunda División Profesional; o historial dos artigos é a fonte do vice.

**Clubes:** a identidade segue a chi-1, a chi-copa e a chi-2 (`coleta/chi-2/clubes_chi2.py`), com as regras da chi-3 antes (`coleta/chi-3/clubes_chi3.py`) e as abreviações da RSSSF por extenso ("Dep.", "Mun.", "G.", "U" de Unido); cidade e região pelas tabelas da RSSSF e pelas tabelas de participantes da Wikipédia. Times B dos clubes da 1ª como "<clube> (reservas)" (também "Colo Colo Junior", "Stgo. Wanderers", "U. Católica" e "O'Higgins" sem o "B" na Tercera de 1981 a 2011).

**Regras:** o placar é o da RSSSF (ou da Wikipédia, nos anos dela). Os playoffs pela vaga na Tercera A (2009, 2010) e contra a Tercera B são desempates: não contam na tabela. A classificação é a tabela publicada que fecha com todos os clubes, ou a calculada pela fase alcançada e pelos pontos; o campeão e o vice ficam em 1º e 2º. Pontos por vitória: 2 até 1994 e 3 a partir de 1995.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 34.
- **Edições com alguma tabela divergente** (9; motivo no relatório, na edição): 1981, 1999, 2001, 2003, 2006, 2007, 2008, 2024, 2025.
- **Edições sem tabela para conferir** (5): 1998, 2015/16, 2016/17, 2017 Transición, 2020.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates e jogos fora da tabela publicada): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 10 | 591 | 1% | 0% | 96% | 1% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 421 | 98% | 0% | 95% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 4180 | 93% | 0% | 96% | 1% | 6% | 0% | 0% | 0.0 |
| 2010s | 11 | 1453 | 100% | 0% | 99% | 0% | 2% | 0% | 0% | 0.0 |
| 2020s | 7 | 919 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na América do Sul: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1981 a 1982: 24 clubes
- 1983: 18 clubes
- 1984: 22 clubes
- 1985 Apertura: 23 clubes
- 1985 Clausura: 20 clubes
- 1986: 22 clubes
- 1987: 20 clubes
- 1988: 24 clubes
- 1989: 28 clubes
- 1990: 27 clubes
- 1991: 28 clubes
- 1992 a 1993: 31 clubes
- 1994: 30 clubes
- 1995: 28 clubes
- 1996: 31 clubes
- 1997: 28 clubes
- 1998 a 1999: 29 clubes
- 2000: 32 clubes
- 2001: 27 clubes
- 2002: 24 clubes
- 2003: 27 clubes
- 2004: 36 clubes
- 2005: 31 clubes
- 2006: 44 clubes
- 2007: 43 clubes
- 2008: 38 clubes
- 2009: 16 clubes
- 2010: 15 clubes
- 2011: 16 clubes
- 2012: 11 clubes
- 2013 Transición a 2014/15: 12 clubes
- 2015/16: 13 clubes
- 2016/17: 12 clubes
- 2017 Transición: 11 clubes
- 2018: 10 clubes
- 2019: 11 clubes
- 2020 a 2022: 12 clubes
- 2023 a 2024: 14 clubes
- 2025: 13 clubes
- 2026: 14 clubes

**Pontos por vitória:**

- 1981 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1981 a 1984: Tercera División <ano>
- 1985 Apertura: Tercera División <ano> (Torneo Apertura)
- 1985 Clausura: Tercera División <ano> (Torneo Clausura)
- 1986 a 2008: Tercera División <ano>
- 2009 a 2011: Tercera División A <ano>
- 2012: Segunda División Profesional <ano>
- 2013 Transición: Segunda División Profesional <ano> (Torneo de Transición)
- 2013/14 a 2016/17: Segunda División Profesional <ano>
- 2017 Transición: Segunda División Profesional <ano> (Torneo de Transición)
- 2018 a 2025: Segunda División Profesional <ano>
- 2026: Liga de Segunda <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1981: pontos corridos + desempate
- 1982: pontos corridos
- 1983: 2 grupos + pontos corridos
- 1984: 2 grupos + pontos corridos + mata-mata + desempate
- 1985 Apertura: 2 grupos + pontos corridos + desempate
- 1985 Clausura: 2 grupos + mata-mata + desempate
- 1986 a 1988: 2 grupos + pontos corridos
- 1989: 3 grupos + pontos corridos
- 1990: 4 grupos + 2 grupos + pontos corridos
- 1991: pontos corridos + 2 grupos + pontos corridos
- 1992 a 1993: 4 grupos + 2 grupos + pontos corridos
- 1994: 2 grupos + pontos corridos
- 1995: 2 grupos + pontos corridos + 2 grupos + pontos corridos + desempate
- 1996: 3 grupos + 4 grupos + 2 grupos + pontos corridos
- 1997: 4 grupos + 2 grupos + mata-mata + pontos corridos
- 1998: 2 grupos + mata-mata
- 1999: pontos corridos
- 2000: 3 grupos
- 2001: 2 grupos + mata-mata
- 2002: 2 grupos + pontos corridos + desempate
- 2003: pontos corridos + mata-mata + pontos corridos
- 2004: pontos corridos + 4 grupos + pontos corridos + mata-mata + pontos corridos + desempate
- 2005: pontos corridos + 2 grupos + pontos corridos + desempate
- 2006: 8 grupos + 6 grupos + pontos corridos + mata-mata + pontos corridos
- 2007: 2 grupos + mata-mata
- 2008: 4 grupos + 2 grupos + pontos corridos
- 2009 a 2010: 2 grupos + pontos corridos + desempate
- 2011: 2 grupos
- 2012 a 2016/17: pontos corridos
- 2017 Transición: pontos corridos + desempate
- 2018 a 2023: pontos corridos
- 2024: pontos corridos + desempate
- 2025: pontos corridos
- 2026: pontos corridos + desempate

**Fases e grupos de cada edição com mais de uma fase:**

- 1981: Primeira fase (liga); Segunda fase (liga); Desempate do título (mata_mata, jogo_unico)
- 1982: Primeira fase (liga); Segunda fase (liga)
- 1983: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 1984: Primeira fase (grupos, 2 grupos); Fase final (liga); Final (mata_mata, jogo_unico); Desempate do rebaixamento (mata_mata, ida_volta)
- 1985 Apertura: Primeira fase (grupos, 2 grupos); Fase final (liga); Desempate do rebaixamento (mata_mata, ida_volta)
- 1985 Clausura: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, jogo_unico)
- 1986: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 1987: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 1988: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga)
- 1989: Primeira fase (grupos, 3 grupos); Grupo do rebaixamento (grupos, 3 grupos); Fase final (liga)
- 1990: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (grupos, 2 grupos); Fase final (liga)
- 1991: Primeira fase (liga); Grupo do rebaixamento (grupos, 2 grupos); Fase final (liga)
- 1992: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 1993: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 1994: Grupo do rebaixamento (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 1995: Grupo do rebaixamento (grupos, 2 grupos); Liguilla final do rebaixamento (liga); Segunda fase (grupos, 2 grupos); Fase final (liga); Desempate do título (mata_mata, jogo_unico)
- 1996: Primeira fase (grupos, 3 grupos); Grupo do rebaixamento (grupos, 4 grupos); Segunda fase (grupos, 2 grupos); Fase final (liga)
- 1997: Primeira fase (grupos, 4 grupos); Segunda fase (grupos, 4 grupos); Quadrangulares semifinais (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Fase final (liga)
- 1998: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 1999: Primeira fase (liga); Segunda fase (liga)
- 2001: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2002: Primeira fase (grupos, 2 grupos); Segunda fase (liga); Fase final (liga); Desempate do título (mata_mata, jogo_unico)
- 2003: Apertura (liga); Clausura (liga); Apertura: Semifinal (mata_mata, ida_volta); Apertura: Final (mata_mata, ida_volta); Clausura: Fase final (liga)
- 2004: Apertura (liga); Apertura: Terceira fase (liga); Primeira fase (grupos, 4 grupos); Apertura: Segunda fase (liga); Segunda fase (liga); Apertura: Final (mata_mata, jogo_unico); Fase final (liga); Desempate do título (mata_mata, jogo_unico)
- 2005: Apertura (liga); Primeira fase (grupos, 2 grupos); Apertura: Segunda fase (liga); Segunda fase (liga); Apertura: Fase final (liga); Fase final (liga); Desempate do rebaixamento (mata_mata, ida_volta)
- 2006: Apertura (grupos, 8 grupos); Clausura (grupos, 6 grupos); Clausura: Terceira fase (liga); Clausura: Segunda fase (liga); Apertura: Quartas de final (mata_mata, jogo_unico); Apertura: Final (mata_mata, ida_volta); Apertura: Semifinal (mata_mata, jogo_unico); Clausura: Fase final (liga)
- 2007: Primeira fase (grupos, 2 grupos); Terceira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2008: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (grupos, 2 grupos); Segunda fase (liga); Fase final (liga)
- 2009: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga); Desempate da vaga (mata_mata, jogo_unico); Desempate do rebaixamento (mata_mata, ida_volta)
- 2010: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (liga); Fase final (liga); Desempate da vaga (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, ida_volta); Desempate do acesso e rebaixamento (contra a Tercera B) (mata_mata, ida_volta)
- 2015/16: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 2017 Transición: Primeira fase (liga); Desempate do acesso (mata_mata, ida_volta)
- 2018: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 2019: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 2024: Primeira fase (liga); Desempate do título (mata_mata, jogo_unico)
- 2026: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga); Desempate da vaga (mata_mata, ida_volta)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- calculada: 40 edições
- RSSSF: 8 edições

**Observações das edições:**

- 1983: sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- 1984: sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- 1986: sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- 1987: sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- 1988: sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- 1989: sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- 1990: sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- 1991: sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- 1992: sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- 1993: sem os jogos nas fontes (a Wikipédia em espanhol só tem as tabelas)
- 2024: o Deportes Melipilla ganhou o desempate do título (0-0, 4-2 nos pênaltis, 31/10/2024), mas foi desafiliado em 23/01/2025 pelo Tribunal da ANFP (perdeu o título e 3 pontos): campeão Deportes Concepción (Wikipédia em espanhol)
- 2026: a temporada terminou (campeão Trasandino, vice Colchagua; historial e ficha da Wikipédia em espanhol)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Ñublense: 3
- San Marcos de Arica: 3
- Iberia: 3
- Fernández Vial: 2
- Deportes Laja: 2
- Santiago Morning: 2
- Colchagua: 2
- Unión La Calera: 2
- Deportes Santa Cruz: 2
- Magallanes: 2
- Naval de Talcahuano: 2
- Deportes Barnechea: 2
- Deportes Puerto Montt: 2
- Super Lo Miranda: 1
- General Velásquez: 1
- Soinca Bata: 1
- Lozapenco: 1
- Deportes Ovalle: 1
- Deportes Linares: 1
- Universidad de Concepción: 1
- Lota Schwager: 1
- Deportes Copiapó: 1
- San Luis de Quillota: 1
- Curicó Unido: 1
- Deportes Iquique: 1
- Unión Temuco: 1
- Deportes Valdivia: 1
- Deportes Vallenar: 1
- Deportes Recoleta: 1
- Deportes Limache: 1
- Deportes Concepción: 1
- Trasandino: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1981 | Fernández Vial | Deportes Laja |
| 1982 | Deportes Laja | Lautaro de Buin |
| 1983 | Super Lo Miranda | Iván Mayo |
| 1984 | Santiago Morning | Ñublense |
| 1985 Apertura | Deportes Laja | Soinca Bata |
| 1985 Clausura | Ñublense | Soinca Bata |
| 1986 | General Velásquez | Iván Mayo |
| 1987 | Colchagua | Juventud Ferro |
| 1988 | Soinca Bata | Deportes Laja |
| 1989 | Lozapenco | Deportes Santa Cruz |
| 1990 | Unión La Calera | Deportes Santa Cruz |
| 1991 | Deportes Santa Cruz | San Luis de Quillota |
| 1992 | Ñublense | Deportes Ovalle |
| 1993 | Deportes Ovalle | Curicó Unido |
| 1994 | Deportes Linares | Santiago Morning |
| 1995 | Magallanes | General Velásquez |
| 1996 | Santiago Morning | Universidad de Concepción |
| 1997 | Universidad de Concepción | Deportes Barnechea |
| 1998 | Colchagua | Deportes Barnechea |
| 1999 | Naval de Talcahuano | Unión La Calera |
| 2000 | Unión La Calera | Deportes Copiapó |
| 2001 | Lota Schwager | Deportes Copiapó |
| 2002 | Deportes Copiapó | Malleco Unido |
| 2003 | San Luis de Quillota | Deportes Linares |
| 2004 | Ñublense | Curicó Unido |
| 2005 | Curicó Unido | Trasandino |
| 2006 | Deportes Iquique | Iberia |
| 2007 | San Marcos de Arica | Colchagua |
| 2008 | Naval de Talcahuano | Deportes Temuco |
| 2009 | Unión Temuco | Iberia |
| 2010 | Magallanes | Trasandino |
| 2011 | Deportes Barnechea | Fernández Vial |
| 2012 | Iberia | Deportes Temuco |
| 2013 Transición | Iberia | Trasandino |
| 2013/14 | Iberia | San Antonio Unido |
| 2014/15 | Deportes Puerto Montt | San Antonio Unido |
| 2015/16 | Deportes Valdivia | Deportes Santa Cruz |
| 2016/17 | Deportes Barnechea | Deportes Melipilla |
| 2017 Transición | Deportes Vallenar | Naval de Talcahuano |
| 2018 | Deportes Santa Cruz | General Velásquez |
| 2019 | San Marcos de Arica | Colchagua |
| 2020 | Fernández Vial | Lautaro de Buin |
| 2021 | Deportes Recoleta | Iberia |
| 2022 | San Marcos de Arica | General Velásquez |
| 2023 | Deportes Limache | Deportes Melipilla |
| 2024 | Deportes Concepción | Deportes Melipilla |
| 2025 | Deportes Puerto Montt | Deportes Linares |
| 2026 | Trasandino | Colchagua |

**Rebaixados marcados na classificação:** 65 em 30 edições (só onde a tabela publicada marca a queda); quem mais caiu: Ferroviarios (3), Juventud Puente Alto (3), Juventud O'Higgins (3), Deportes Linares (3), Luis Matte Larraín (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2002: San Luis de Quillota -3
- 2014/15: Naval de Talcahuano -3
- 2020: Lautaro de Buin -6
- 2020: Deportes Colina -3
- 2020: Deportes Vallenar -3
- 2021: Deportes Valdivia -3
- 2022: Deportes Limache -1
- 2023: Real San Joaquín -6
- 2023: Iberia -10
- 2023: Deportes Valdivia -9
- 2024: Deportes Melipilla -3
- 2024: Fernández Vial -11
- 2025: Provincial Osorno -3
- 2025: Deportes Melipilla -54
- 2025: San Antonio Unido -52
- 2026: Deportes Linares -3
- 2026: Santiago City -3
- 2026: Deportes Rengo -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/chi-3/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 11)

- **chile2010 · 2220:** «Playoff Tercera A |» → «»: índice da seção (links para as fases), não é título de fase
- **chile2010 · 2221:** «North Group | South Group |» → «»: índice da seção (links para as fases), não é título de fase
- **chile2010 · 2222:** «Championship Group | Relegation Group» → «»: índice da seção (links para as fases), não é título de fase
- **chile2011 · 1517:** «North Group | South Group |» → «»: índice da seção (links para as fases), não é título de fase
- **chile01 · 1677:** «2-1 1-3 2-0 Deportes Copiapó S.A.» → «2-1 Deportes Copiapó S.A.   [1-3, 2-0: os outros dois jogos]»: final de três jogos numa linha só (o leitor não lê); o 2º e o 3º jogos entram em EXTRAS
- **chile99 · 1984:** «(not played, awarded 0-0 to Temuco)» → «[not played; win awarded to UDE Temuco]»: jogo não disputado com os pontos para o UDE Temuco: a nota vira a forma que o leitor entende
- **chile00 · 1730:** «Ferroviarios» → «Ferroviarios V»: grupo Sul de 2000: é o Ferroviarios de Victoria
- **chile00 · 1736:** «Ferroviarios» → «Ferroviarios V»: grupo Sul de 2000: é o Ferroviarios de Victoria
- **chile00 · 1757:** «Ferroviarios» → «Ferroviarios V»: grupo Sul de 2000: é o Ferroviarios de Victoria
- **chile00 · 1770:** «Ferroviarios» → «Ferroviarios V»: grupo Sul de 2000: é o Ferroviarios de Victoria
- **chile00 · 1776:** «Ferroviarios» → «Ferroviarios V»: grupo Sul de 2000: é o Ferroviarios de Victoria

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 3)

- **2021 · wiki-es_2021:1649:** [gm = 3, gv = 3] o Soccerway (int.soccerway.com, Segunda División 2021) dá 3-3 (a página: 1-1), e com ele as tabelas da própria página fecham: duas fontes contra o placar da página (CHI3-009, revisão de 23/12/2026)
- **2022 · wiki-es_2022:1043:** [gm = 0, gv = 3] o Soccerway (int.soccerway.com, Segunda División 2022) dá 0-3 (a página: 3-0), e com ele as tabelas da própria página fecham: duas fontes contra o placar da página (CHI3-009, revisão de 23/12/2026)
- **2014/15 · wiki-es_2014-15:2908:** [descartado] a seção "Partido decisivo" repete o jogo da última rodada (Deportes Puerto Montt 4-0 San Antonio Unido, já na rodada 32)

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 4)

- **2001:** Deportes Copiapó 3-1 Lota Schwager (Final, rsssf:chile01:1677:2) 2º jogo da final; RSSSF chile01:1677 ("Lota Schwager 2-1 1-3 2-0 Deportes Copiapó S.A.", final de três jogos numa linha só)
- **2001:** Lota Schwager 2-0 Deportes Copiapó (Final, rsssf:chile01:1677:3) 3º jogo da final (o mando é o da ordem da linha); RSSSF chile01:1677 ("Lota Schwager 2-1 1-3 2-0 Deportes Copiapó S.A.", final de três jogos numa linha só)
- **2024:** Deportes Melipilla 0-0 Deportes Concepción (Desempate do título, wikipedia:es_2024:2271) desempate do título; Wikipédia em espanhol (Segunda División Profesional de Chile 2024, seção "Final"; o Soccerway tem o jogo); o Deportes Melipilla ganhou nos pênaltis, mas foi desafiliado em 23/01/2025 pelo Tribunal da ANFP e perdeu o título e 3 pontos: campeão Deportes Concepción
- **1995:** Magallanes 3-2 General Velásquez (Desempate do título, rsssf:chile95:511) desempate do título entre os dois primeiros da liguilla final (7 pontos cada); RSSSF chile95:511 ("FINAL CHAMPIONSHIP PLAY-OFF: Magallanes 3 - General Velasquez 2"), sem data nem local; o mando é o da ordem da linha

### Divergências entre fontes já explicadas (`EXPLICACOES`, 47)

- **1981:** Grand Prix e General Velásquez: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- **1983:** Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- **1987:** Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- **1988:** Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- **1989:** Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- **1989:** Grupo Norte da página: a ordem (orden_equipo) traz o Quintero Unido duas vezes e não traz o Estudiantes de Quilpué; a segunda vez é o Estudiantes (8º, 12 pontos), que caiu (ficha "descendidos").
- **1990:** Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- **1990:** As liguillas do descenso estão sob o título "Campeón" da página (os grupos com o mesmo nível do título "Liguillas de descenso"): entram como grupo do rebaixamento.
- **1991:** Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- **1991:** As liguillas do descenso estão sob o título "Campeón" da página: entram como grupo do rebaixamento.
- **1992:** Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- **1993:** Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- **1993:** O "Tricolor de Paine" da ficha ("descendidos") é o Tricolor Municipal de Paine.
- **1994:** Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- **1994:** CHI3-011 (parte 3b, 25/12/2026): fases pela seção da página (a segunda fase com as liguillas do acesso dos grupos Centro-Norte e Sul-Colchagua, os grupos do rebaixamento e a liguilla final) e a classificação pela D-02: a liguilla final, as liguillas do acesso (a posição no grupo, depois os pontos), e embaixo os grupos do rebaixamento; os quatro que foram ao "final play-off for relegation" (sem tabela nem jogos na página: Iberia e Deportes Maipo ficaram, Juventud O'Higgins e Defensor de Casablanca caíram, chile94:847-856) no fim. A primeira fase só dá os pontos (fica fora dos números).
- **1995:** Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- **1995:** CHI3-011 (parte 3b, 25/12/2026): fases pela seção da página e classificação pela D-02 (a liguilla final, as liguillas do acesso, os grupos do rebaixamento e, no fim, a liguilla final do rebaixamento, de onde caíram Unión Veterana e Deportes Maipo); o jogo do título (Magallanes 3-2 General Velásquez, entre os dois primeiros da liguilla final) entra como desempate do título (EXTRAS), fora da campanha. A primeira fase só dá os pontos.
- **1996:** Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas.
- **1996:** CHI3-011 (parte 3b, 25/12/2026): fases pela seção da página (as três zonas da primeira fase, as liguillas do acesso Norte e Sul, os grupos do rebaixamento e a liguilla final) e classificação pela D-02, com os grupos do rebaixamento abaixo de todos os do acesso (o Curicó Unido, que a RSSSF marca com "*" na zona Norte, joga o "P.O. Relegation Central").
- **1996:** O Mulchén Unido abandonou na primeira fase ("+ Quit the tournament", chile96:1223 e 1227): fica no fim da classificação (importar.ORDEM_FIM).
- **1997:** Só as séries da primeira fase (ida e volta numa linha só) e a liguilla final (RSSSF); a primeira e a segunda fase só com as tabelas.
- **1997:** CHI3-005 (parte 3b, 25/12/2026): a classificação tem os 28 clubes, pela D-02, com as tabelas da RSSSF (chile97:928-1038, que só dão os pontos): a liguilla final (a tabela da página), os outros seis das finais da segunda fase (ZONE 1 e 2: a posição no grupo, depois os pontos), e o resto pelos pontos das duas fases. Os números: só os pontos (as tabelas não dão jogos, vitórias nem gols), somados aos dos jogos (séries e liguilla). As tabelas da Wikipédia em espanhol (es_1997) não fecham com a RSSSF no Clausura (ex.: Trasandino 31 pontos x Deportes Los Andes 34 na RSSSF; a do grupo Sul do Apertura dá 13 jogos ao U. San Sebastián): ficam de fora. As "First Phase Finals" (as "Semifinales" da es) são mata-mata (fase "Semifinal").
- **1997:** Rebaixados: Juventud O'Higgins (ficha da es_1997 e "+ Relegated" da RSSSF), Arsenal de Recoleta e Deportes Rengo ("+ Relegated" da RSSSF e "Descendidos a Cuarta División 1998" da es_1998). O Malleco Unido também tem o "+", mas a queda foi anulada (recesso do Quintero Unido, nota da es_1998) e ele joga 1998: não marcado. O "San Bernardo Unido" das tabelas da RSSSF de 1997 e 1998 é o Deportes San Bernardo (es_1996 a es_1998).
- **1998:** Só a final (RSSSF): as tabelas da página só dão jogos, pontos e saldo.
- **1998:** CHI3-005 e CHI3-006 (parte 3b, 25/12/2026): a classificação tem os 29 clubes, pela D-02, com as tabelas da RSSSF (chile98:1004-1053, J, pontos e saldo): campeão e vice da final, os outros seis da liguilla final (a posição no grupo, depois os pontos) e o resto pelos pontos da primeira fase. Os números: J e pontos das tabelas mais os da final (V, E, D e gols ficam vazios: as tabelas não dão). Rebaixados: Luis Matte Larraín e Arturo Prat de Hualañé (ficha "descendidos" de es_1998; na es_1999 também, "Descendidos a Cuarta División", com o Juventud 2000 e o Malloco Atlético, que "retornó a su asociación de origen", e o Deportes San Bernardo; a RSSSF não marca queda). As tabelas da Wikipédia em espanhol (es_1998) não fecham com a RSSSF (Trasandino 21 jogos e 51 pontos x 27 e 70; Juventud 2000 13º e Arturo Prat 14º, ao contrário da RSSSF): ficam de fora.
- **1998:** CHI3-005 (parte 3b): a final tem dois jogos ("Barnechea - Deportes Colchagua 1-1 0-2", chile98:1057, ida e volta numa linha só, que o leitor lia como um jogo de 0-2): Barnechea 1-1 Colchagua e Colchagua 2-0 Barnechea, o mando da Wikipédia em espanhol. Sem data: a RSSSF dá a final entre 29/11 e 08/12/1998 e a Wikipédia, 25/11 e 29/11/1998 (as fontes não fecham).
- **1999:** A tabela da segunda fase do grupo Sul (RSSSF) é só de duas rodadas; os jogos dela entram inteiros.
- **2001:** As tabelas da segunda fase (RSSSF) têm jogos que a página não dá (ela traz só parte dos resultados). A final teve três jogos numa linha só ("2-1 1-3 2-0"): o 2º e o 3º entram à mão (EXTRAS).
- **2001:** CHI3-014: o Ferroviarios do grupo Sul é o de Victoria ("Ferroviarios (V)").
- **2003:** Iberia e Malleco Unido: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- **2003:** CHI3-013 (parte 3b, 25/12/2026): o Apertura é torneio preliminar (os quatro primeiros de cada zona ganham de 1 a 3 pontos de bônus para o Clausura, chile03:2471-2474) e o título sai da fase final do Clausura: as fases do Apertura (semifinais, finais) não contam como fase alcançada; a ordem é a da tabela da fase final do Clausura (chile03:3126) e depois a campanha. A Universidad Católica (reservas), semifinalista do Apertura, deixa de ficar acima de UNIACC e Constitución Unido, que jogaram a fase final.
- **2006:** Deportes Valdivia: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- **2007:** Deportes Santa Cruz e Graneros Unido: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- **2007:** CHI3-006 (parte 3b, 25/12/2026): o "Arturo Prat" dos playoffs da zona Norte (chile07:3154-3199, com Alto Hospicio, Tocopilla e San Marcos) é a Universidad Arturo Prat de Iquique, 2ª do grupo Norte na mesma página; antes caía no Arturo Prat de Punta Arenas, um cadastro a mais na edição.
- **2008:** Deportes Valdivia, Iberia e o grupo 2 (Juventud Puente Alto, Municipal Ñuñoa, Peñalolén, Graneros Unido): a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos); a tabela do grupo 2 tem um ou dois jogos que a página não dá.
- **2009:** O "Playoff Tercera A" do começo (clubes da Tercera B pela vaga que sobrou) e o playoff contra a Tercera B do fim são desempates (fora da campanha).
- **2010:** O "Playoff Tercera A" do começo (Provincial Talagante x Deportes Santa Cruz, da Tercera B, pela vaga) é desempate (fora da campanha).
- **2012:** A página da Wikipédia em espanhol traz os jogos numa matriz que o leitor não lê (comentários no meio das células): ficam as tabelas da Fase Nacional e dos pentagonais.
- **2014/15:** Deportes Puerto Montt e San Antonio Unido: a seção "Partido decisivo" repetia o jogo da última rodada (sai).
- **2024:** Deportes Melipilla: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- **2024:** CHI3-008: o desempate do título (Deportes Melipilla 0-0 Deportes Concepción, 4-2 nos pênaltis, 31/10/2024) entra à mão (EXTRAS), fora da campanha. O Melipilla foi desafiliado em 23/01/2025 (Tribunal da ANFP): perdeu o título e 3 pontos (o ajuste de -3: os 54 pontos da tabela da página, que dá 16V 6E 4D, sem nota); campeão Deportes Concepción.
- **2025:** Provincial Osorno, Trasandino e Deportes Rengo: a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos).
- **2026:** CHI3-003 (25/12/2026): a classificação pelas tabelas da página (zonas Norte e Sur, liguillas do acesso e do descenso, D-02); a "Promoción" entre os 4ºs das zonas (General Velásquez x Trasandino, pela 7ª vaga da liguilla do acesso) é desempate, fora da campanha; vice Colchagua (ficha e historial da es).
- **1985 Apertura:** D-201 A (Guilherme, 23/12/2026): 1985 com dois títulos, o Apertura (Deportes Laja, que subiu à Segunda de 1986) e o Clausura (Ñublense), como a lista da RSSSF e a Wikipédia em espanhol.
- **1985 Apertura:** CHI3-004 (25/12/2026): a classificação pelas tabelas da página (grupos Norte e Sur e a liguilla do acesso); vice Soinca Bata (ficha da es); os dois jogos Campos de Batalla x Deportivo Peumo são o desempate do rebaixamento (fora da campanha; o Peumo caiu).
- **1985 Clausura:** D-201 A: o segundo título de 1985 (Ñublense; vice Soinca Bata).
- **2000:** CHI3-014: o U.D. Ferroviarios de Victoria (grupo Sul) e o Ferroviarios de Santiago (grupo Norte) são clubes diferentes (RSSSF chile00: "Ferroviarios - Santiago", "U.D. Ferroviarios - Victoria").

### Identidade dos clubes

Regras em `coleta/chi-3/clubes_chi3.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Clubes do 3º nível chileno (chi-3): os da chi-2 (coleta/chi-2/clubes_chi2.py, que já inclui a chi-copa e a chi-1) mais os
que só jogaram o 3º nível (Tercera División, Segunda División Profesional). As regras daqui vêm antes e casam o nome
inteiro, por faixa de anos.

Times reservas de clubes da 1ª ("Colo-Colo B") entram como clube à parte, "<clube> (reservas)", como na chi-2. Nome único no
mundo (plano de coleta): cidade antes; sem cidade, "(Chile)"; conferido com todos os pacotes e o banco.
```

## 8. O que não deu para coletar

- **Edições sem jogos (0):** nenhuma sem tabela ou campeão: de 1983 a 1996 a Wikipédia e a RSSSF dão quase só as tabelas (e o campeão e o vice do historial).
- **Edições sem jogos** (11): 1983, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1996, 2012.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Coletada em 22/12/2026 (fase 4 do plano único, letra a: 3º nível do Chile; escopo A: o 3º nível de cada época, 1981-2026: Tercera División até 2011, Segunda División Profesional de 2012 em diante). Ainda não está no banco.
- De 1983 a 1996 quase só as tabelas (Wikipédia e RSSSF); 1997 e 1998 só parte dos jogos; 2012 e 2026 só as tabelas e a promoção (a matriz de 2012 não é lida).
- Divergências jogos x tabela em 12 edições, quase todas de 1 ou 2 gols na fonte (explicadas no relatório).
- Identidade a conferir: o Atlético Caupolicán como o Deportes Rengo (nota da RSSSF); "Unión Comercio" (1981-1982) como o Deportes Santa Cruz e "Deportes Los Náuticos" (1991) como o Naval (links da Wikipédia); o Green Cross da Tercera (1990-2010) como o UDE Temuco (RSSSF: "aka Green Cross"), e não o Deportes Temuco da chi-2; os times da 1ª sem o "B" na Tercera como reservas.
- 11 clubes sem cidade.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/chi-3.md`):

- CHI3-001 (alta) C placares (leitor da Wikipédia) — 2013/14: es_2013-14.txt: 22 fechas x 6 = 132 jogos; o placar vem depois do endereço ('[http://.../58-2da-division-20132014/5626-trasandino-_dep-linares.html 3 – 2]': 3-2) e 43 jogos estão dentro de {{Enlace roto|1=[url 1 - 1]|2=.
- CHI3-002 (media) C jogos que faltam (Enlace roto) — 2013 Transición: Os 3 jogos estão na página, dentro de {{Enlace roto}}: 27/02 Colo-Colo B 5-3 San Antonio Unido, 04/03 Ñublense B 3-0 Unión Española B, 18/03 Ñublense B 4-3 Audax Italiano B; a RSSSF (chile2013, seção Segunda División, fo
- CHI3-003 (alta) B classificação e vice (tabelas não lidas) — 2026: A página tem as 4 tabelas (zonas Norte e Sur, Liguilla de Ascenso, Liguilla de Descenso) em {{#invoke:Football table}}; o historial e a ficha (es) e a Wikipédia en dão vice Colchagua; o Soccerway 2026 tem 101 jogos das z
- CHI3-004 (alta) B classificação e vice (tabelas não lidas) — 1985 Apertura: Página es: 23 equipes, dois grupos e liguilla em {{#invoke:Football table}} (27 linhas); ficha: campeón Deportes Laja, subcampeón Soinca Bata, descendidos Deportivo Peumo (os 2 jogos Campos de Batalla x Peumo são o desem
- CHI3-005 (media) B classificação incompleta (tabelas do módulo não entram) — 1984; 1985 Clausura; 1986; 1997; 1998: As páginas es dessas edições têm as tabelas de todas as fases em {{#invoke:Football table}} (1984: 26 linhas, 1985 Clausura 20, 1986 26, 1997 63, 1998 37: revisao/CHI3/modulo_es_saida.txt); o leitor da coleta (wiki_tabel
- CHI3-006 (alta) B rebaixados que faltam — 1985 Apertura a 2026 (36 edições): A ficha ('descendidos') das páginas es dá os rebaixados de quase todas as edições: 1985 A Deportivo Peumo; 1985 C San Antonio Atlético; 1987 Ferroviarios; 1989 Juventud Puente Alto e Estudiantes de Quilpué; 1991 Comercio
- CHI3-007 (alta) B ajustes de pontos que faltam — 2020; 2021; 2022; 2024; 2025: Tabelas do módulo da Wikipédia es (ajustar_puntos_X): 2020 Deportes Concepción -3, Deportes Valdivia -3, Lautaro -6; 2021 Valdivia -3; 2022 Limache -1; 2024 Fernández Vial -11 (e -3 do Melipilla na desafiliação de 23/01/
- CHI3-008 (media) C desempate do título que falta — 2024: es_2024 'Final' (partido de desempate): 31/10 Deportes Melipilla 0-0 Deportes Concepción, pênaltis 4-2 Melipilla (estádio El Teniente); o Soccerway tem o jogo (Melipilla 1-0 no feed, que soma o gol dos pênaltis); a ANFP 
- CHI3-009 (media) C placares (Soccerway confirma a tabela) — 2021; 2022: Soccerway: 3-3 (2021) e 0-3 (2022); com eles as tabelas publicadas da Wikipédia (2021 Lautaro 32-30 e GV 33-33; 2022 GV 10V 25-20 e Limache 7V 26-28) fecham: são duas fontes contra o placar da página. | SUGESTÃO: 3-3 e 0
- CHI3-010 (media) C datas (ano da temporada que cruza o ano) — 2020: Soccerway: 12 e 13/02/2021 (a página es escreve '12 de febrero' sem ano). | SUGESTÃO: ano 2021 nos jogos de janeiro a junho da temporada 2020 (a temporada vai de 09/2020 a 02/2021); fonte: https://int.soccerway.com/chile
- CHI3-011 (media) B classificação 1983-1996 sem fases (D-02) — 1983; 1987-1996; 2012: RSSSF chile95 (Second Stage: Promotion play-off Central-North e South-Colchagua, Relegation play-off; Third Stage: Final promotion play-off e Final relegation play-off; 'FINAL CHAMPIONSHIP PLAY-OFF: Magallanes 3 - Genera
- CHI3-012 (media) B desempates na campanha (plano 2.2) — 1981; 2002; 2005; 2017 Transición: Plano de coleta 2.2: desempate, repescagem e promoção contra outra divisão ficam fora da tabela final; es_2017-T: 'Final por el ascenso' 1-0 e 1-2 (2-2), pênaltis repetidos por erro do árbitro, Melipilla sobe ('Ascendido
- CHI3-013 (baixa) B ordem do 3º/4º e acima da fase (D-02) — 2003: D-02: ordem pela fase alcançada (varredura e revisao/CHI3/d02.py). | SUGESTÃO: ordem pela fase alcançada do torneio que decide o título; fonte: https://www.rsssf.org/tablesc/chile03.html ; mexer em: coleta/chi-3/importar
- CHI3-014 (media) E clubes (dois clubes num só) — 2000; 2001: RSSSF chile00 l.1327 'Ferroviarios - Santiago' e l.1348 'U.D. Ferroviarios - Victoria' (grupos diferentes); chile01: 'Ferroviarios (V.)' no grupo Sul (tabela l.1628). | SUGESTÃO: clube novo 'Ferroviarios de Victoria' (Vi
- CHI3-015 (media) E clubes (o mesmo clube em dois cadastros) — 1988-1991; 2001-2002 x 1981-1982; 1999-2018: Wikipédia es 'Club de Deportes Santa Cruz': fundado em 1913 como Unión Comercio, 'se cambia el nombre a Club Unión Santa Cruz (2 de marzo de 1983)' e hoje Deportes Santa Cruz; as páginas es de 1989-1991 ligam 'Unión Sant
- CHI3-017 (baixa) C fase e rótulo do desempate — 2010: RSSSF chile2010 l.2725: 'Promotion/Relegation Playoff' entre o Deportes Quilicura (Tercera A) e o Deportes Rengo (Tercera B); 'both clubs remain at former level'. | SUGESTÃO: 'Desempate do acesso/rebaixamento (contra a T
- CHI3-018 (baixa) C local na observação — 1999-2011: Como na arg-3 (ARG3, estádio de 2014-2025): o painel tem coluna de cidade/estádio. | SUGESTÃO: '[in X]' na coluna cidade e '[at X]' no estádio; fonte: https://www.rsssf.org/tablesc/chile06.html ; mexer em: coleta/chi-3/l
- CHI3-020 (baixa) A 1985 Apertura e Clausura (pergunta) — 1985 Apertura; 1985 Clausura: Wikipédia en e pt (Almanaque) contam 1985 como um título só (Ñublense, vice Soinca Bata); a es e a RSSSF têm os dois torneios, e o Laja subiu à Segunda de 1986 pelo Apertura (ficha es). Decisão do Guilherme: CHI3-D1. | S

## 10. Arquivos e comandos

Código em `coleta/chi-3/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_wikipedia.py` | Baixa da Wikipédia em espanhol o texto-fonte das páginas do 3º nível chileno para data/coleta/chi-3/wikipedia/ |
| `campeoes_wiki.py` | Segunda fonte do campeão e do vice da chi-3 (Wikipédia em espanhol): |
| `clubes_chi3.py` | Clubes do 3º nível chileno (chi-3): os da chi-2 (coleta/chi-2/clubes_chi2.py, que já inclui a chi-copa e a chi-1) mais os |
| `conferir.py` | Conferência de cada edição da chi-3: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do 3º nível chileno (chi-3): o 3º nível de cada época (escopo A, aprovado pelo Guilherme em 22/12/2026), 48 edições |
| `explicacoes.py` | Correções e explicações da coleta do 3º nível chileno (chi-3), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do 3º nível chileno (Tercera División, Segunda División Profesional) e grava o pacote em |
| `ler_rsssf.py` | Lê os jogos de cada edição da chi-3: trechos da seção do 3º nível ("Third Division", "Third Level", "Tercera División A") |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas de classificação das páginas da Wikipédia em espanhol da chi-3 (data/coleta/chi-3/wikipedia/es_<chave>.txt), para |
| `wikipedia_jogos.py` | Jogos da Wikipédia em espanhol (data/coleta/chi-3/wikipedia/es_<chave>.txt): cópia do leitor da chi-2 (que veio da ven-2; 3º nível chileno: "Local / Resultado / Visita", data sem ano em temporada de dois |

- Fontes baixadas: `data/coleta/chi-3/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-sulamerica/`.
- Pacote: `data/coleta/chi-3/pacote/`; relatório: `docs/coleta/chi-3.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/chi-3/baixar_wikipedia.py
python coleta/chi-3/importar.py
python coleta/chi-3/conferir.py [-v temporada]   # divergências
python coleta/comum-sulamerica/testar_carga.py chi-3 <scratchpad>
python coleta/comum-sulamerica/documentar.py
```

