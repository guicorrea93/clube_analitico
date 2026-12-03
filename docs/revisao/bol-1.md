# Revisão: Campeonato Boliviano (`bol-1`)

4ª rodada, 03/12/2026, grupo SAA. Ids BOL1-001 a BOL1-014 (achados em `SCRATCH/achados_SAA.csv`; o agente principal junta no `achados.csv`).

**Resumo.** Os 93 campeões batem com a Wikipédia es, e o banco, o pacote e o site estão iguais (8.563 jogos, 94 edições).
Os placares batem com as fontes independentes: 217 de 219 na amostra da Wikipédia es, 98,4% contra a ESPN.
Os problemas estão em quatro lugares: a classificação de 1994 (faltam 4 clubes, NO AR), as fases e o vice de 1982-1991, os 400 jogos de 1995-1998 com data congelada (defeito do leitor comum) e o ano errado de 2 torneios (264 jogos).

## A. Edições e títulos
- **Conferido:** as 94 edições, com campeão e vice, contra a tabela "Campeonatos por temporada" da Wikipédia es (fonte que a coleta não usou), a lista da RSSSF e a da Wikipédia en.
- **Resultado:**
  - campeões: 93 de 93 certos; 2022 Clausura sem campeão, como a es;
  - escopo de 1950 em diante e títulos do Bolívar (31): iguais à es e à en (decisão C2 de 24/11, não reaberta);
  - vices: 87 batem com a es. Os 6 que não batem:
    - **1968** (BOL1-005, alta): o banco dá Guabirá (lista da RSSSF). A página es do ano narra que a FBF decretou o Litoral de Cochabamba subcampeão em 17/01/1969, depois que o Guabirá se recusou a jogar o desempate. É prova nova;
    - **1963** (BOL1-006): RSSSF dá Municipal de La Paz; es e en dão Wilstermann;
    - **1981-1984** (BOL1-010): a es usa o "subcampeón" da FBF (2º representante na Libertadores); o banco usa o finalista perdedor (RSSSF e en). Mas em 1991 o banco segue a es (San José, vencedor da "definición del subcampeonato"): o critério está misturado.
- **Fontes:** https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Bolivia#Campeonatos_por_temporada ; https://www.rsssf.org/tablesb/bolchamp.html ; `revisao/SAA/campeoes_es.py`.

## B. Classificação final
- **Conferido:** as 94 edições (J da classificação x jogos de cada clube no banco, `revisao/SAA/class_x_jogos.py`) e, a fundo, 1982, 1983, 1990, 1993, 1994, 2002, 2010 Apertura e 2024.
- **Resultado:**
  - **1994 (BOL1-001, alta, NO AR):** só o Grupo A da 1ª fase, mais 3 "calculados", entre eles o Always Ready, da 2ª divisão. Faltam The Strongest, Oriente, Guabirá e Metalsan, e o "Championship Playoff" que decidiu o título é ignorado;
  - **classificação de uma fase só (BOL1-009, alta):**
    - 1990: The Strongest (37 pts) em 7º, empatado com o Always Ready (3 pts);
    - 1993: 8 clubes empatados em 7º;
    - 2002 e 2024: só a tabela do Clausura;
    - 2010 Apertura: só a 2ª fase.

    A D-02 ("vale também para Bolívia") pede a soma da edição. O `importar.classificacao()` descarta as "Aggregate Table" da RSSSF.
- **Avisos do painel:** o `avisos-do-painel.md` não tem aviso do `bol-1`. O caso antigo de clubes fora da classificação foi resolvido pela coleta em 24/11 (D4), mas a solução pôs todos na "mesma posição" (BOL1-009).

## C. Jogos
- **Amostra de placares contra a Wikipédia es** (páginas das temporadas, `revisao/SAA/amostra_es.py`): 219 jogos.

  | Edição | Jogos | Placares certos | Datas |
  |---|---|---|---|
  | 1977 | 25 | 24 | 15 de 16 |
  | 1997 | 25 | 25 | 9 de 21 (os 12 errados são o BOL1-007) |
  | 1999 | 25 | 25 | 20 de 20 |
  | 2003 Ap/Cl | 30 | 30 | 19 de 21 |
  | 2010 Ap/Cl | 30 | 29 (a es erra; ESPN = banco) | 30 de 30 |
  | 2011/12 | 30 | 30 | 25 de 25 (mês e dia) |
  | 2015/16 | 24 | 24 | 19 de 19 |
  | 2023 | 30 | 30 | 30 de 30 |

- **ESPN x banco** (2005-2025, a coleta guarda o placar da RSSSF): 4.747 de 4.824 placares iguais. Dos 77 diferentes, 14 são casamentos errados (BOL1-008); os outros 63 estão no BOL1-013 (`revisao/SAA/espn_diferencas_bol-1.txt`).
- **Sem fonte independente de jogos:** 1950-1953, 1960-1968 e as finais de 1978-1991. A base é a Wikipédia es, a única que tem esses jogos (a en só tem tabelas). É limite de fonte.
- **Datas:**
  - **1995-1998 (BOL1-007):** 322 jogos com a data congelada (88 jogos em 1995-07-30) e 78 sem data. O leitor comum (`rsssf_sul._DATA`) não lê mês por extenso com mais de 5 letras ("August 13");
  - **ano errado (BOL1-008):** "2011/12 Adecuación" (jogada em 2011) com datas de 2012, e "2016/17 Clausura" (jogado em 2017) com datas de 2016. Daí 33 jogos casados com eventos errados da ESPN (hora, estádio e 46 cartões de outros jogos).
- **Fases com nome errado (BOL1-002, BOL1-003, BOL1-004):**
  - 1982: a final está como "Segunda fase" e a definição do vice como "Desempate do título";
  - 1983: o desempate do 2º lugar e o do rebaixamento estão como "Desempate do título";
  - 1987: a final está como "Fase única";
  - 1989: o jogo do título está como "Primeira fase";
  - 1991: a definição do vice está como "Desempate do título";
  - 1992: a fase "Final" junta duas finais;
  - 1995: a "Final" é a final do Apertura.
- **Varredura** (`revisao/SAA/varredura.py`): os "jogos repetidos" e os "2 jogos no mesmo dia" de 1994-1998 e 2001 vêm das datas congeladas. As "fases fora de ordem" de 1977, 1983 e 1989 vêm dos nomes de fase. Em 2011/12 Apertura e 2018 Apertura, o "Desempate do 2º lugar" é jogado depois da fase final, e está certo.

## D. Gols e artilheiros
- Nenhum jogo tem mais gols com autor que o placar (8.563 jogos).
- Artilheiros: 16 edições comparadas com as páginas es. Diverge 2010 Apertura: es Cristian Díaz com 18 gols, banco 16 (BOL1-012). "Abdiel Arroyo" e "Adbiel Arroyo" aparecem em 2025.

## E. Clubes e escudos
- 70 clubes, sem colisão de nome com outros países e sem clube compartilhado com outra competição.
- País: Bolívia, CONMEBOL, bandeira certa.
- Identidades do item 7 do recado: "Litoral" de 1992 = Litoral de La Paz e "Universitario" = Universitario de Potosí, confirmados pela es 1992 (BOL1-014, não é erro).
- Escudos: folha de contato com os 27 que existem (`SCRATCH/SAA/folha_escudos.png`), nenhum errado à vista. 43 clubes estão sem escudo, entre eles campeões como Chaco Petrolero, Municipal e Litoral de La Paz (BOL1-011; lista em `revisao/SAA/escudos_faltando.txt`).

## F. Telas no site
- Pódio (`#historia/podio`): certo com os dados. Mostra "16/17" três vezes para o Bolívar e "11/12" para a Adecuación de 2011 (BOL1-008).
- Classificação de 1994: errada (`SCRATCH/SAA/tela2.png`).
- Jogos de 1995: datas repetidas.
- Site = `painel/dados/bol-1.js` local (arquivos idênticos).

## Perguntas ao Guilherme
- **D-SAA-01:** Bolívia 1977-1999, quem é o vice? O finalista que perdeu a final (RSSSF e en; hoje em 1981-1984), ou o "subcampeón" da FBF, que ia à Libertadores (es; hoje em 1991)?
- **D-SAA-02:** vice da Bolívia em 1968 e 1963.
  - 1968: Litoral de Cochabamba, decretado pela FBF (es e en), ou Guabirá (RSSSF)?
  - 1963: Wilstermann (es e en) ou Municipal (RSSSF)?
