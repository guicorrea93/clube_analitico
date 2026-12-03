# Revisão: Campeonato Hondurenho (`hon-1`)

4ª rodada, grupo CCB, 03/12/2026. Achados em `SCRATCH/achados_CCB.csv` (ids `HON1-*`); scripts em `revisao/CCB/`.

**Resumo.** Campeão e vice das 89 edições batem com a Wikipédia es; placares batem com o transfermarkt (281 de 281) e com a ESPN (99%).
Os problemas são de leitura: 319 jogos de mata-mata com a data herdada (HON1-001), duas Super Copas dentro da "Final" (HON1-002) e
nenhum rebaixado marcado de 1997 em diante (HON1-003, só no banco). 7 achados: 1 alto, 3 médios, 3 baixos.

## A. Edições e títulos
- Conferido: campeão e vice das 89 edições contra a Wikipédia es (Historial) — **89 de 89 certos**; 1972/73 e 2020 Clausura sem
  campeão, como a Wikipédia ("declarado desierto", "cancelado").
- Rótulos: a RSSSF (e o pacote) usa "1973", "1974"... onde a Wikipédia diz "1973-74", "1974-75"; a ordem e os títulos batem (não registrado).
- Ordem Clausura/Apertura no painel: certa (Clausura jan-jun antes do Apertura jul-dez do mesmo ano).
- Fonte: https://es.wikipedia.org/wiki/Liga_Nacional_de_F%C3%BAtbol_Profesional_de_Honduras#Historial

## B. Classificação
- Campeão 1º e vice 2º em todas as edições; nenhum clube com jogos fora da tabela (sem aviso do painel).
- **HON1-003 (alta, só no banco):** rebaixados ausentes em 1982, 1989/90, 1995/96 e de 1997 Apertura a 2026 Clausura (a queda sai da tabela
  acumulada do ano, que o pacote não lê); 1967/68 Atlético Español e 1985 Tela Timsa marcados rebaixados por terem ido à repescagem (ganharam).
- **HON1-005 (baixa):** 1974 com 2 pontos por vitória; a RSSSF diz 3, com pontos de pênaltis nos empates.
- Fontes: RSSSF hondhist, hond2019 (Aggregate Table); Wikipédia es (coluna Descendido).

## C. Jogos
- Placares: transfermarkt, Apertura 2013, 2015, 2017 e 2023 — **281 de 281 iguais**; datas iguais com ±1 dia (fuso) em 276.
  ESPN (arquivos da coleta, usada só para hora e estádio): 3.336 jogos casados, 35 diferentes; onde há 3ª fonte, a ESPN é que erra.
- Anos 1990 e 2000-2012: sem fonte independente jogo a jogo (o transfermarkt começa em 2013; a Wikipédia es só tem páginas por torneio
  de 2011 em diante, sem jogos). As divergências do recado (1997 Ap, 2002 Ap/Cl, 2005 Ap, 2007 Cl) ficam sem 3ª opinião.
- **HON1-001 (média):** 319 jogos de mata-mata em 52 edições com a data e a rodada do último jogo anterior ("First Leg [Oct 18]" não é lido).
- **HON1-002 (média):** Super Copa 1997 (1996/97) e Super Copa 1997-98 (1998 Clausura) dentro da "Final" — no site, "Final · 3 clubes".
- Varredura (`revisao/CCB/varredura_saida.txt`, `datas_repetidas_saida.txt`): os "jogos repetidos" e "2 jogos no mesmo dia" são o HON1-001.

## D. Gols e artilheiros
- 2.564 gols com autor (18%); artilheiro só em 2010 Clausura (contagem). **HON1-006 (baixa):** 4 autores com lixo ("Denilson Costa (37",
  "80 pen", "Yerbi Hern?ez").

## E. Clubes e escudos
- 55 clubes, país e cidade preenchidos; nomes únicos no banco e nos pacotes (Olimpia de Tegucigalpa, Platense de Puerto Cortés...).
- **HON1-004 (média, decisão):** "Progreso" de 1969/70 é o Honduras de El Progreso renomeado (RSSSF), mas ficou cadastro à parte.
- Escudos: folha `SCRATCH/CCB/folha_hon-1_1.png` (40 clubes com mais temporadas) — os 19 que têm estão certos, fora o do Universidad
  (UCR, já no CL4-031). **HON1-007 (baixa):** 36 de 55 sem escudo.

## F. Painel
- Telas no site: Resumo de 1998 Clausura (mostra a Final com 3 clubes, HON1-002), Pódio da História. Sem erro de JavaScript.

## Perguntas ao Guilherme
- HON1-004: juntar o "Progreso" de 1969/70 ao Honduras Progreso (a RSSSF diz que é o mesmo clube renomeado)? Recomendo sim.
