# Inventário: ordem de importância (30/12/2026)

Pedido do Guilherme (30/12/2026): pôr as competições do inventário em ordem de importância, para guiar a coleta. A lista
completa está em `ordem-de-importancia.csv`, nesta pasta. Ela é gerada pelo `futebol/montar_inventario.py` (funções
`camada` e `escrever_ordem`) a cada vez que as páginas são geradas, então acompanha o inventário.

O guia para quem coleta, com cada campo explicado, está em `GUIA-PARA-COLETA.md`.

## Como ler o CSV

- Uma linha por competição. As partes (turnos, ligas antecessoras já contadas, fases) não entram, porque vão com o pai.
- `conf` e `pos_conf`: a confederação e a posição na ordem dela (1 = a mais importante). É a coluna que os agentes de
  coleta seguem.
- `pais` e `pos_pais`: o país e a posição dentro dele.
- `camada` e `nome_camada`: o grupo de importância (tabela abaixo).
- `coleta`: `temos` quando a competição já tem pacote no projeto (coletada, no banco ou no site), `falta` quando não tem.
- `id`, `slug` e `fonte`: o id da linha no inventário, o slug do pacote, quando há, e a fonte do inventário, para começar.

## O critério

A ordem segue as fases do plano único de coleta (`docs/coleta/plano-de-coleta.md`, seção 1): 1ª divisão, copa nacional,
2ª divisão e o resto. As continentais ativas vêm na frente, e o histórico vem depois do que está vivo. Dentro de cada camada,
o nível (divisão) vem primeiro: todos os 3ºs níveis antes dos 4ºs. Depois vem o ranking dos países do plano, que é a ordem
das páginas, e por fim a competição mais longa.

| Camada | O que entra |
|---|---|
| 1 | Continentais e internacionais ativas da confederação (as do Mundo ficam na lista MUNDO). |
| 2 | 1ª divisão nacional de cada país, inclusive a dos países que não existem mais. |
| 3 | Copa nacional principal (a do slug `<pais>-copa` ou, sem ela, a mais antiga ativa). |
| 4 | 2ª divisão nacional. |
| 5 | 3ª divisão e abaixo, e as ligas regionais e estaduais ativas (a fase 4a do plano). |
| 6 | Outros torneios nacionais ativos: supercopa, copa da liga e outras copas (fase 4b). |
| 7 | Copas regionais e estaduais ativas (fase 4c). |
| 8 | Históricas de alcance amplo: continentais, nacionais e regionais extintas. |
| 9 | Históricas estaduais e locais. |
| 10 | Campeonatos entre seleções regionais. |
| 11 | Times reservas. |

## Quanto há em cada camada

Total por camada e, entre parênteses, quantas já temos (30/12/2026).

| Camada | O que entra | MUNDO | CONMEBOL | UEFA | OFC | CONCACAF | AFC | CAF |
|---|---|---|---|---|---|---|---|---|
| 1 | continentais e internacionais ativas | 3 (0) | 3 (0) | 5 (0) | 2 (0) | 7 (0) | 10 (0) | 4 (0) |
| 2 | 1ª divisão nacional | 0 (0) | 10 (10) | 59 (58) | 13 (12) | 40 (39) | 47 (46) | 55 (54) |
| 3 | copa nacional principal | 0 (0) | 10 (8) | 59 (0) | 6 (6) | 28 (0) | 38 (0) | 50 (0) |
| 4 | 2ª divisão nacional | 0 (0) | 10 (10) | 54 (0) | 4 (3) | 24 (0) | 44 (0) | 47 (0) |
| 5 | 3ª divisão e abaixo, ligas regionais e estaduais ativas | 0 (0) | 603 (38) | 450 (0) | 55 (2) | 121 (0) | 116 (0) | 355 (0) |
| 6 | outros torneios nacionais ativos (supercopa, copa da liga, outras copas) | 0 (0) | 13 (3) | 64 (0) | 8 (0) | 22 (0) | 50 (0) | 42 (0) |
| 7 | copas regionais e estaduais ativas | 0 (0) | 36 (0) | 194 (0) | 7 (0) | 4 (0) | 16 (0) | 26 (0) |
| 8 | históricas de alcance amplo (continentais, nacionais e regionais extintas) | 13 (0) | 127 (3) | 464 (0) | 49 (7) | 198 (2) | 175 (1) | 209 (0) |
| 9 | históricas estaduais e locais | 0 (0) | 100 (0) | 260 (0) | 43 (0) | 50 (0) | 43 (0) | 103 (0) |
| 10 | seleções regionais | 0 (0) | 9 (0) | 14 (0) | 17 (1) | 12 (0) | 12 (0) | 21 (0) |
| 11 | times reservas | 0 (0) | 11 (0) | 24 (0) | 2 (0) | 2 (0) | 7 (0) | 0 (0) |
| | **Total** | **16 (0)** | **932 (72)** | **1647 (58)** | **206 (31)** | **508 (41)** | **558 (47)** | **912 (54)** |

No Brasil, a ordem da camada 5 é a dos estaduais (todos de divisão 1 antes dos de divisão 2). A seção 1.2 do plano de
coleta tem a ordem própria do agente 2 (o ranking da CBF), e ela vale acima desta.

## Recados aos agentes de coleta

- Oceania (30/12/2026): `recado-coleta-oceania.md`, nesta pasta.
