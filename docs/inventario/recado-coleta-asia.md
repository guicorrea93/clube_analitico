# Recado do inventário para o agente de coleta da Ásia (30/12/2026)

Ordem do Guilherme (30/12/2026): o inventário de competições ficou pronto e foi conferido pela revisão em 5 rodadas,
no mesmo dia. Ele passa a ser a base da coleta nas 6 confederações e no MUNDO.

**Não comece nada novo agora.** Leia este recado e o guia e espere a ordem do Guilherme para pegar o 1º lote. Até lá,
termine só o que ele já mandou fazer (ajustes, pareceres da revisão).

**Leia antes `docs/inventario/GUIA-PARA-COLETA.md`.** Ele explica:
- cada campo do inventário e a marca;
- o que ficou de fora de propósito;
- as partes, que não se coletam à parte;
- as linhas partidas e como evitar retrabalho.

## A regra (plano de coleta, seção 1.4, decisão D-279)

- As fases 1 a 3 do plano (1ª divisão, copa nacional, 2ª divisão) continuam como estão, pelo ranking.
- Depois delas, você segue a ordem do inventário da sua confederação.
- Nas fases 1 a 3, a lista do inventário traz as mesmas competições na mesma ordem (camadas 3, 4 e 5). Use o `id` dela no
  recado de fim de coleta.
- As camadas 1 e 2 (continentais) e o MUNDO são de um agente próprio, "continentais e mundo" (D-276, D-297): pule-as.
- A camada 6 (internacionais de zona, de entidades que não são a confederação) é sua, até o Guilherme dizer outra coisa.

## De onde sai a lista

- `docs/inventario/ordem-de-importancia.csv`, filtrando `conf` = AFC, `coleta` = falta e
  `marca` vazia, na ordem da coluna `pos_conf`. Pule as camadas 1 e 2.
- **A AFC tem 559 competições no inventário:**
  - Já temos 47.
  - Faltam 512. Delas:
    - 13 têm marca (conjunto, sem fonte, em andamento ou aguarda decisão) e ficam para depois;
    - 5 são continentais (do agente "continentais e mundo").
  - **Sobram 494 para você.**
- Não repesquise o que já está com `coleta` = temos.
- As partes (turnos, ligas antecessoras, fases classificatórias e os anos já coletados de uma linha partida) não estão na
  lista: vão com o pai.

## O que vale para você

- **Onde você está:** fase 1 concluída (47 ligas). A camada 4 da lista é a fase 2 (copas), na ordem do ranking da AFC.
- **Nepal:** a ANFA National League é competição própria, sem marca, na camada 10 (D-302).

## O primeiro lote (só quando o Guilherme mandar)

| Posição | Camada | Competição | id no inventário | Começo |
|---|---|---|---|---|
| 52 | 4 | King's Cup (KSA, 1966-) | `ksa-nac-king-s-cup` | https://en.wikipedia.org/wiki/King%27s_Cup_(Saudi_Arabia) |
| 53 | 4 | Emperor's Cup (JPN, 1921-) | `jpn-nac-emperor-s-cup` | https://en.wikipedia.org/wiki/Emperor%27s_Cup |
| 54 | 4 | Korea Cup (KOR, 1996-) | `kor-nac-korea-cup` | https://en.wikipedia.org/wiki/Korea_Cup_(domestic) |
| 55 | 4 | UAE President's Cup (UAE, 1974-) | `uae-nac-uae-president-s-cup` | https://www.rsssf.org/tablesu/uaecuphist.html |
| 56 | 4 | Hazfi Cup (IRN, 1976-) | `irn-nac-hazfi-cup` | https://en.wikipedia.org/wiki/Hazfi_Cup |

Depois vêm as seguintes da lista, na ordem de `pos_conf`.

## Como trabalhar, quando o Guilherme mandar

1. Pegue as 5 próximas da lista, na ordem, pulando as que têm marca.
2. **Escopo antes, como manda o plano** (seção 1.3):
   - pesquise a fundo as 5;
   - mande ao Guilherme uma proposta curta, com a sua recomendação para cada uma (desde quando, que eras entram, o que a
     federação reconhece);
   - comece só com o ok dele.
3. Colete as 5 do jeito de sempre:
   - pacote, `documentar.py`, COMECE-AQUI e teste de carga;
   - recado de fim de coleta no fim de `docs/coleta/pedidos-asia.md` (os 8 itens) e o mesmo texto ao Guilherme;
   - no recado, o item "Para o inventário" (seção 8 do guia): o `id` de cada linha, o slug do pacote novo e o que a
     pesquisa mostrou de diferente do inventário.
4. **Passe pela revisão** quantas vezes forem necessárias, até ela fechar sem achado aberto.
5. Só então pegue os 5 seguintes.
6. Se uma delas não tiver fonte que dê para coletar, anote como limite de fonte, diga no recado e passe para a próxima da
   lista, para o lote continuar com 5.

Se você notar uma inconsistência no inventário, não siga o inventário: faça o certo, explique no recado (item "Para o
inventário") e o agente do inventário corrige. O Guilherme pode mudar a ordem a qualquer momento; vale o que ele disser.
