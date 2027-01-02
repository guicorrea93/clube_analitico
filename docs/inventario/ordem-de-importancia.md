# Inventário: ordem de importância (30/12/2026)

Pedido do Guilherme (30/12/2026): pôr as competições do inventário em ordem de importância, para guiar a coleta. A lista
completa está em `ordem-de-importancia.csv`, nesta pasta. Ela é gerada pelo `futebol/montar_inventario.py` (funções
`camada` e `escrever_ordem`) a cada vez que as páginas são geradas, então acompanha o inventário. Foi refeita no mesmo dia
com as decisões D-272 a D-279 da revisão a fundo e outra vez com as D-297 a D-305 da 2ª reconferência
(`docs/revisao/decisoes-guilherme.md`).

O guia para quem coleta, com cada campo explicado, está em `GUIA-PARA-COLETA.md`. A seção 2 dele explica as colunas, as
camadas, a marca, de que fase em diante a lista vale e quem coleta as continentais e o MUNDO.

## O critério, em resumo

- **Ordem das camadas** (as fases do plano único de coleta, com as continentais na frente e o histórico depois do que está
  vivo): continentais oficiais ativas, continentais extintas, 1ª divisão, copa principal, 2ª divisão, internacionais de
  zona, 1ªs divisões de outra época, 2ªs divisões e copas principais de outra época (D-298), 3ª a 5ª divisão, outros
  nacionais, copas regionais, ligas do 6º nível para baixo, históricas, seleções e reservas: 16 camadas. A tabela completa
  está na seção 2.1 do guia.
- **O MUNDO** usa só as camadas 1, 2 e 6, com nomes próprios: os passos 1, 3 e 4 do agente "continentais e mundo" (D-297).
- **Escolhas à mão,** em `futebol/relacoes_inventario.py`:
  - `COPA_PRINCIPAL`: a copa da camada 4 de cada país (D-274);
  - `INTERNACIONAL`: a classe de cada internacional, continental (D-300), de zona ou menor (D-275);
  - `MARCAS`: as linhas que a coleta pula (D-273);
  - `ORDEM_MUNDO` e `PASSO_MUNDO`: a ordem e os passos do MUNDO (D-276, D-297);
  - `COPA_EPOCA`: as copas principais de outra época (D-298, RC5-560 e RC5-565: 58 copas);
  - `CAMADA_A_MAO`: a camada dada à mão (a ANFA National League do Nepal na 10, D-302).
- **Dentro de cada camada de liga:** o nível, depois o ranking do país, depois o escopo e a competição mais longa. Nas
  outras camadas, o ranking do país vem primeiro.
- **Marcas na lista:** conjunto 563, sem fonte 80, em andamento 12. A coleta pula a linha marcada e segue o lote.

## Quanto há em cada camada

Em cada célula: o total da camada e, entre parênteses, quantas já temos / quantas têm marca (30/12/2026).

| Camada | O que entra | MUNDO | CONMEBOL | UEFA | OFC | CONCACAF | AFC | CAF |
|---|---|---|---|---|---|---|---|---|
| 1 | continentais oficiais ativas | 3 (0/0) | 3 (0/0) | 4 (0/0) | 2 (0/0) | 4 (0/0) | 3 (0/0) | 3 (0/0) |
| 2 | continentais oficiais extintas | 8 (0/0) | 9 (0/0) | 2 (0/0) | 1 (0/0) | 3 (0/0) | 2 (0/0) | 3 (0/0) |
| 3 | 1ª divisão nacional | 0 (0/0) | 10 (10/0) | 59 (58/0) | 15 (12/1) | 40 (39/0) | 46 (46/0) | 55 (54/0) |
| 4 | copa nacional principal | 0 (0/0) | 8 (8/0) | 59 (0/0) | 10 (10/0) | 38 (0/0) | 44 (0/0) | 54 (0/0) |
| 5 | 2ª divisão nacional | 0 (0/0) | 10 (10/0) | 61 (0/1) | 13 (4/8) | 33 (0/1) | 56 (0/1) | 63 (0/2) |
| 6 | internacionais de zona | 6 (0/0) | 4 (0/0) | 12 (0/0) | 0 (0/0) | 7 (0/0) | 4 (0/0) | 15 (0/0) |
| 7 | 1ªs divisões de outra época | 0 (0/0) | 17 (0/0) | 271 (0/4) | 45 (0/16) | 52 (2/1) | 44 (1/0) | 119 (0/5) |
| 8 | 2ªs divisões e copas principais de outra época | 0 (0/0) | 5 (0/0) | 57 (0/4) | 10 (3/3) | 41 (0/0) | 40 (0/0) | 35 (0/2) |
| 9 | 3ª a 5ª divisão, ligas regionais e estaduais ativas | 0 (0/0) | 603 (38/452) | 373 (0/17) | 38 (1/29) | 112 (0/8) | 99 (0/8) | 342 (0/27) |
| 10 | outros torneios nacionais ativos (supercopa, copa da liga, outras copas) e internacionais menores | 0 (0/0) | 15 (12/0) | 65 (0/0) | 9 (0/0) | 26 (0/0) | 58 (0/1) | 43 (0/0) |
| 11 | copas regionais e estaduais ativas | 0 (0/0) | 36 (0/0) | 194 (0/3) | 7 (0/0) | 4 (0/0) | 16 (0/0) | 26 (0/0) |
| 12 | ligas ativas do 6º nível para baixo (níveis históricos) | 0 (0/0) | 0 (0/0) | 73 (0/32) | 0 (0/0) | 0 (0/0) | 5 (0/3) | 1 (0/1) |
| 13 | históricas de alcance amplo (nacionais e regionais extintas) | 0 (0/0) | 101 (8/0) | 274 (0/19) | 27 (0/1) | 110 (0/0) | 100 (0/0) | 107 (0/1) |
| 14 | históricas estaduais e locais | 0 (0/0) | 86 (0/0) | 105 (0/1) | 14 (0/1) | 28 (0/0) | 23 (0/0) | 28 (0/0) |
| 15 | seleções regionais | 0 (0/0) | 9 (0/0) | 14 (0/0) | 17 (1/2) | 12 (0/0) | 12 (0/0) | 21 (0/0) |
| 16 | times reservas | 0 (0/0) | 10 (0/0) | 24 (0/0) | 2 (0/0) | 2 (0/0) | 7 (0/0) | 0 (0/0) |
| | **Total** | **17 (0/0)** | **926 (86/452)** | **1647 (58/81)** | **210 (31/61)** | **512 (41/10)** | **559 (47/13)** | **915 (54/38)** |

No Brasil, a ordem da camada 9 é a dos estaduais. A seção 1.2 do plano de coleta tem a ordem própria do agente 2 (o
ranking da CBF), e ela vale acima desta.

## Recados aos agentes de coleta

Todos de 30/12/2026, nesta pasta. Cada um diz a lista do agente, os números e o 1º lote; ninguém começa sem a ordem do
Guilherme.
- América do Sul (sem o Brasil): `recado-coleta-sulamerica.md`.
- Europa: `recado-coleta-europa.md`.
- Oceania (refeito depois da revisão): `recado-coleta-oceania.md`.
- CONCACAF: `recado-coleta-concacaf.md`.
- Ásia: `recado-coleta-asia.md`.
- África: `recado-coleta-africa.md`.
- Brasil (agente 2, que segue a seção 1.2 do plano): `recado-coleta-brasil.md`.
- Continentais e MUNDO (o agente das camadas 1 e 2, D-276 e D-297): `recado-coleta-continentais.md`.
