# Inventário: ordem de importância (30/12/2026)

Pedido do Guilherme (30/12/2026): pôr as competições do inventário em ordem de importância, para guiar a coleta. A lista
completa está em `ordem-de-importancia.csv`, nesta pasta. Ela é gerada pelo `futebol/montar_inventario.py` (funções
`camada` e `escrever_ordem`) a cada vez que as páginas são geradas, então acompanha o inventário. Foi refeita no mesmo dia
com as decisões D-272 a D-279 da revisão a fundo (`docs/revisao/decisoes-guilherme.md`).

O guia para quem coleta, com cada campo explicado, está em `GUIA-PARA-COLETA.md`. A seção 2 dele explica as colunas, as
camadas, a marca, de que fase em diante a lista vale e quem coleta as continentais e o MUNDO.

## O critério, em resumo

- **Ordem das camadas** (as fases do plano único de coleta, com as continentais na frente e o histórico depois do que está
  vivo): continentais oficiais ativas, continentais extintas, 1ª divisão, copa principal, 2ª divisão, internacionais de
  zona, 1ªs divisões de outra época, 3ª a 5ª divisão, outros nacionais, copas regionais, ligas do 6º nível para baixo,
  históricas, seleções e reservas. A tabela completa está na seção 2.1 do guia.
- **Escolhas à mão,** em `futebol/relacoes_inventario.py`:
  - `COPA_PRINCIPAL`: a copa da camada 4 de cada país (D-274);
  - `INTERNACIONAL`: a classe de cada internacional, de zona ou menor (D-275);
  - `MARCAS`: as linhas que a coleta pula (D-273);
  - `ORDEM_MUNDO`: a ordem do MUNDO (D-276).
- **Dentro de cada camada de liga:** o nível, depois o ranking do país, depois o escopo e a competição mais longa. Nas
  outras camadas, o ranking do país vem primeiro.
- **Marcas na lista:** conjunto 563, sem fonte 80, em andamento 12, aguarda decisão 2. A coleta pula a linha marcada e segue o lote.

## Quanto há em cada camada

Em cada célula: o total da camada e, entre parênteses, quantas já temos / quantas têm marca (30/12/2026).

| Camada | O que entra | MUNDO | CONMEBOL | UEFA | OFC | CONCACAF | AFC | CAF |
|---|---|---|---|---|---|---|---|---|
| 1 | continentais oficiais ativas | 17 (0/0) | 3 (0/0) | 4 (0/0) | 2 (0/0) | 1 (0/0) | 3 (0/0) | 3 (0/0) |
| 2 | continentais oficiais extintas | 0 (0/0) | 9 (0/0) | 2 (0/0) | 1 (0/0) | 3 (0/0) | 2 (0/0) | 3 (0/0) |
| 3 | 1ª divisão nacional | 0 (0/0) | 10 (10/0) | 59 (58/0) | 15 (12/1) | 40 (39/0) | 47 (46/1) | 55 (54/0) |
| 4 | copa nacional principal | 0 (0/0) | 8 (8/0) | 59 (0/0) | 10 (10/0) | 38 (0/0) | 44 (0/0) | 55 (0/0) |
| 5 | 2ª divisão nacional | 0 (0/0) | 35 (11/0) | 62 (0/1) | 13 (4/8) | 33 (0/1) | 57 (0/1) | 73 (0/2) |
| 6 | internacionais de zona | 0 (0/0) | 4 (0/0) | 12 (0/0) | 0 (0/0) | 10 (0/0) | 4 (0/0) | 15 (0/0) |
| 7 | 1ªs divisões de outra época | 0 (0/0) | 16 (0/0) | 271 (0/4) | 44 (0/16) | 52 (2/1) | 44 (1/0) | 118 (0/5) |
| 8 | 3ª a 5ª divisão, ligas regionais e estaduais ativas | 0 (0/0) | 578 (37/452) | 372 (0/17) | 38 (1/29) | 112 (0/8) | 98 (0/8) | 332 (0/27) |
| 9 | outros torneios nacionais ativos (supercopa, copa da liga, outras copas) e internacionais menores | 0 (0/0) | 15 (12/0) | 65 (0/0) | 9 (0/0) | 26 (0/0) | 57 (0/1) | 43 (0/0) |
| 10 | copas regionais e estaduais ativas | 0 (0/0) | 36 (0/0) | 194 (0/3) | 7 (0/0) | 4 (0/0) | 16 (0/0) | 26 (0/0) |
| 11 | ligas ativas do 6º nível para baixo (níveis históricos) | 0 (0/0) | 0 (0/0) | 73 (0/32) | 0 (0/0) | 0 (0/0) | 5 (0/3) | 1 (0/1) |
| 12 | históricas de alcance amplo (nacionais e regionais extintas) | 0 (0/0) | 106 (8/0) | 330 (0/23) | 37 (3/4) | 151 (0/0) | 140 (0/0) | 141 (0/3) |
| 13 | históricas estaduais e locais | 0 (0/0) | 86 (0/1) | 105 (0/1) | 12 (0/1) | 27 (0/0) | 22 (0/0) | 27 (0/0) |
| 14 | seleções regionais | 0 (0/0) | 9 (0/0) | 14 (0/0) | 17 (1/2) | 12 (0/0) | 12 (0/0) | 21 (0/0) |
| 15 | times reservas | 0 (0/0) | 11 (0/0) | 24 (0/0) | 2 (0/0) | 2 (0/0) | 7 (0/0) | 0 (0/0) |
| | **Total** | **17 (0/0)** | **926 (86/453)** | **1646 (58/81)** | **207 (31/61)** | **511 (41/10)** | **558 (47/14)** | **913 (54/38)** |

No Brasil, a ordem da camada 8 é a dos estaduais. A seção 1.2 do plano de coleta tem a ordem própria do agente 2 (o
ranking da CBF), e ela vale acima desta.

## Recados aos agentes de coleta

- Oceania (30/12/2026, refeito depois da revisão): `recado-coleta-oceania.md`, nesta pasta.
