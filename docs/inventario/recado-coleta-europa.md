# Recado do inventário para o agente de coleta da Europa (30/12/2026)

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

- `docs/inventario/ordem-de-importancia.csv`, filtrando `conf` = UEFA, `coleta` = falta e
  `marca` vazia, na ordem da coluna `pos_conf`. Pule as camadas 1 e 2.
- **A UEFA tem 1647 competições no inventário:**
  - Já temos 58.
  - Faltam 1589. Delas:
    - 81 têm marca (conjunto, sem fonte, em andamento ou aguarda decisão) e ficam para depois;
    - 6 são continentais (do agente "continentais e mundo").
  - **Sobram 1502 para você.**
- Não repesquise o que já está com `coleta` = temos.
- As partes (turnos, ligas antecessoras, fases classificatórias e os anos já coletados de uma linha partida) não estão na
  lista: vão com o pai.

## O que vale para você

- **Onde você está:** fase 1 completa; a fase 2 (copas) começa pelo `eng-copa` (FA Cup), como manda o plano (seção 3).
  A camada 4 da lista é a fase 2, na ordem do ranking da UEFA.
- **Sobra da fase 1:** a Ehrenliga do Sarre (1948-1950, `saa-nac-ehrenliga`), camada 3, que o inventário dá como `falta`.
  Confira se ela não está num pacote com outro slug; se não estiver, ela entra no 1º lote, como está abaixo.

## O primeiro lote (só quando o Guilherme mandar)

| Posição | Camada | Competição | id no inventário | Começo |
|---|---|---|---|---|
| 12 | 3 | Ehrenliga (SAA, 1ª divisão, 1948-1950) | `saa-nac-ehrenliga` | https://de.wikipedia.org/wiki/Ehrenliga_Saarland |
| 66 | 4 | FA Cup (ENG, 1871-) | `eng-nac-fa-cup` | https://en.wikipedia.org/wiki/FA_Cup |
| 67 | 4 | Coppa Italia (ITA, 1922-) | `ita-nac-coppa-italia` | https://it.wikipedia.org/wiki/Coppa_Italia |
| 68 | 4 | Copa del Rey (ESP, 1903-) | `esp-nac-copa-del-rey` | https://es.wikipedia.org/wiki/Copa_del_Rey_de_fútbol |
| 69 | 4 | DFB-Pokal (GER, 1935-) | `ger-nac-dfb-pokal` | https://en.wikipedia.org/wiki/DFB-Pokal |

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
   - recado de fim de coleta no fim de `docs/coleta/pedidos-europa.md` (os 8 itens) e o mesmo texto ao Guilherme;
   - no recado, o item "Para o inventário" (seção 8 do guia): o `id` de cada linha, o slug do pacote novo e o que a
     pesquisa mostrou de diferente do inventário.
4. **Passe pela revisão** quantas vezes forem necessárias, até ela fechar sem achado aberto.
5. Só então pegue os 5 seguintes.
6. Se uma delas não tiver fonte que dê para coletar, anote como limite de fonte, diga no recado e passe para a próxima da
   lista, para o lote continuar com 5.

Se você notar uma inconsistência no inventário, não siga o inventário: faça o certo, explique no recado (item "Para o
inventário") e o agente do inventário corrige. O Guilherme pode mudar a ordem a qualquer momento; vale o que ele disser.
