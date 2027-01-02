# Recado do inventário para o agente de coleta do Brasil (agente 2, 30/12/2026)

Ordem do Guilherme (30/12/2026): o inventário de competições ficou pronto e foi conferido pela revisão em 5 rodadas,
no mesmo dia. Ele passa a ser a base da coleta nas 6 confederações e no MUNDO.

**Não comece nada novo agora.** Leia este recado e o guia e espere a ordem do Guilherme para pegar o 1º lote. Até lá,
termine só o que ele já mandou fazer (ajustes, pareceres da revisão).

**Leia antes `docs/inventario/GUIA-PARA-COLETA.md`.** Ele explica:
- cada campo do inventário e a marca;
- o que ficou de fora de propósito;
- as partes, que não se coletam à parte;
- as linhas partidas e como evitar retrabalho.

## A regra (plano de coleta, seções 1.2 e 1.4)

- As fases 1 a 3 do plano (1ª divisão, copa nacional, 2ª divisão) continuam como estão, pelo ranking.
- Depois delas, você segue a ordem do inventário da sua confederação.
- Nas fases 1 a 3, a lista do inventário traz as mesmas competições na mesma ordem (camadas 3, 4 e 5). Use o `id` dela no
  recado de fim de coleta.
- As camadas 1 e 2 (continentais) e o MUNDO são de um agente próprio, "continentais e mundo" (D-276, D-297): pule-as.
- A camada 6 (internacionais de zona, de entidades que não são a confederação) é sua, até o Guilherme dizer outra coisa.

- **Para o Brasil, a ordem é a da seção 1.2 do plano** (ranking das federações da CBF), não a da lista: ela vale acima
  da ordem do inventário. O inventário serve para você achar o `id` de cada competição, o que já está em pacote e as
  partes (turnos e títulos internos), e para não coletar nada em dobro.

## O que o inventário mostra do Brasil

- **208 competições do Brasil:** 33 já temos e 175 faltam (filtre `pais` = BRA no
  `ordem-de-importancia.csv`).
- **Os 27 estaduais de 1ª divisão estão todos como `temos`.** Pela seção 1.2, o próximo passo são os estaduais de 2ª
  divisão, pelo mesmo ranking da CBF.
- **Os estaduais de 2ª divisão que faltam são 24**, com o slug reservado `bra-<uf>-2` (seção 3 do guia, "slug").
  Use a ordem do ranking da CBF do seu COMECE-AQUI, não a da lista.
- Depois, pela seção 1.2: os torneios regionais (Copa do Nordeste, Copa Verde, Rio-São Paulo, Sul-Minas...) e os outros
  nacionais (Supercopa do Brasil, Copa dos Campeões...). Todos estão no inventário, com o `id`.
- **Os estaduais seguem a divisão do próprio estado** (seção 3 do guia, `divisao`), não o nível nacional.

## O primeiro lote (só quando o Guilherme mandar)

Os 5 primeiros estaduais de 2ª divisão que faltam, **pelo ranking da CBF** do seu COMECE-AQUI. Para cada um, o `id` está
no `ordem-de-importancia.csv` (exemplo: Campeonato Carioca - Série A2, `rj-campeonato-carioca-serie-a2`).

## Como trabalhar, quando o Guilherme mandar

1. Pegue os 5 próximos pela ordem da seção 1.2 do plano.
2. **Escopo antes, como manda o plano** (seção 1.3):
   - pesquise a fundo as 5;
   - mande ao Guilherme uma proposta curta, com a sua recomendação para cada uma (desde quando, que eras entram, o que a
     federação reconhece);
   - comece só com o ok dele.
3. Colete as 5 do jeito de sempre:
   - pacote, `documentar.py`, COMECE-AQUI e teste de carga;
   - recado de fim de coleta no fim de `docs/coleta/pedidos.md` (os 8 itens) e o mesmo texto ao Guilherme;
   - no recado, o item "Para o inventário" (seção 8 do guia): o `id` de cada linha, o slug do pacote novo e o que a
     pesquisa mostrou de diferente do inventário.
4. **Passe pela revisão** quantas vezes forem necessárias, até ela fechar sem achado aberto.
5. Só então pegue os 5 seguintes.
6. Se uma delas não tiver fonte que dê para coletar, anote como limite de fonte, diga no recado e passe para a próxima,, para o lote continuar com 5.

Se você notar uma inconsistência no inventário, não siga o inventário: faça o certo, explique no recado (item "Para o
inventário") e o agente do inventário corrige. O Guilherme pode mudar a ordem a qualquer momento; vale o que ele disser.
