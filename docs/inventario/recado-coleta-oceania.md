# Recado do inventário para o agente de coleta da Oceania (30/12/2026, refeito depois da revisão)

Ordem do Guilherme (30/12/2026): a coleta da Oceania recomeça pelo inventário de competições, por ordem de importância,
em lotes de 5. Esta ordem substitui a fase 4 do plano, que estava parada. Ela vale até o Guilherme pedir outra (decisão
D-279: depois das fases 1 a 3, cada agente segue a ordem do inventário da sua confederação).

**Atualização de 30/12/2026, à noite:** o inventário foi conferido pela revisão em 5 rodadas e está pronto. O Guilherme
parou a coleta da Oceania no mesmo dia: **não comece o 1º lote** até ele mandar. Até lá, faça só os ajustes que ele já
liberou. A regra da D-279 agora está no plano de coleta (seção 1.4). O 1º lote abaixo continua valendo; os números foram
conferidos de novo (210 competições, 115 para você).

Este recado foi refeito depois da revisão a fundo do inventário de 30/12 (INVO-001, INVO-018 e INVO-032). O 1º lote mudou:
a Central League e as outras ligas regionais da Nova Zelândia já estão em grande parte no nzl-2, e a KIFF Pro League ainda
está na 1ª edição.

**Leia antes `docs/inventario/GUIA-PARA-COLETA.md`:** ele explica cada campo do inventário, a marca, o que ficou de fora
de propósito, as partes (que não se coletam à parte), as linhas partidas e como evitar retrabalho.

## De onde sai a lista

- `docs/inventario/ordem-de-importancia.csv`, filtrando `conf` = OFC, `coleta` = falta e `marca` vazia, na ordem da coluna
  `pos_conf`. **Pule as camadas 1 e 2** (as continentais): pela D-276, elas são de um agente próprio, "continentais e mundo",
  quando o Guilherme mandar começar.
- **A Oceania tem 210 competições no inventário** (depois da 2ª reconferência de 30/12):
  - Já temos 31.
  - Faltam 179. Delas:
    - 61 têm marca (conjunto, sem fonte ou em andamento) e ficam para depois;
    - 3 são continentais.
  - **Sobram 115 para você.**
- Não repesquise o que já está com `coleta` = temos.
- As partes (turnos, ligas antecessoras, fases classificatórias e os anos já coletados de uma linha partida) não estão na
  lista, porque vão com o pai.
- **Linha partida (D-271):** quando parte dos anos já está num pacote, a linha da lista tem só os anos que faltam. Os
  anos já coletados viraram uma parte com os anos no nome. Exemplos: `Central League (1970-2020)`, parte do nzl-2;
  `Championnat de Lifou (desde 2022)`, parte do ncl-2. Colete só os anos da linha da lista.
- Cada linha traz o `id` do inventário e uma `fonte` para começar. A observação diz os outros nomes, o organizador e os
  níveis de cada época (`docs/inventario/competicoes.csv` e a página `inventario-ofc.html`).

## Como trabalhar

1. Pegue as 5 próximas da lista, na ordem, pulando as que têm marca.
2. **Escopo antes, como manda o plano** (`docs/coleta/plano-de-coleta.md`, 1.3): pesquise a fundo as 5 e mande ao
   Guilherme uma proposta curta, com a sua recomendação para cada uma (desde quando, que eras entram, o que a federação
   reconhece). Comece só com o ok dele.
3. Colete as 5 do jeito de sempre:
   - pacote, `documentar.py`, COMECE-AQUI e teste de carga;
   - recado de fim de coleta no fim de `docs/coleta/pedidos-oceania.md` (os 8 itens), e o mesmo texto ao Guilherme;
   - no recado, o item "Para o inventário" (seção 8 do guia): o `id` de cada linha, o slug do pacote novo e o que a pesquisa
     mostrou de diferente do inventário.
4. **Passe pela revisão** quantas vezes forem necessárias, até ela fechar sem achado aberto.
5. Só então pegue os 5 seguintes.
6. Se uma delas não tiver fonte que dê para coletar, anote como limite de fonte, diga no recado e passe para a próxima da
   lista, para o lote continuar com 5.

O Guilherme pode mudar a ordem a qualquer momento. Se ele mandar, vale o que ele disser.

## O primeiro lote

| Posição | Competição | id no inventário | Começo |
|---|---|---|---|
| 17 | Niue Soccer Tournament (Niue, 1ª divisão, 1985-) | `niu-nac-niue-soccer-tournament` | https://www.rsssf.org/tablesn/niuechamp.html |
| 18 | Palau Soccer League (Palau, 1ª divisão, 2004-2018) | `plw-nac-palau-soccer-league` | https://www.rsssf.org/tablesp/palauchamp.html |
| 31 | Ligue 2 Moorea (Taiti, liga da ilha de Moorea, 2º nível, 1968-) | `tah-moo-ligue-2-moorea` | https://www.rsssf.org/tablest/tahiti69.html |
| 42 | VFF Cup (Vanuatu, o campeonato nacional de 2005 a 2010) | `van-nac-vff-cup` | https://www.rsssf.org/tablesv/vanuatuchamp.html |
| 43 | Papua New Guinea National Club Championship (1976-2006) | `png-nac-papua-new-guinea-national-club-championship` | https://en.wikipedia.org/wiki/Papua_New_Guinea_National_Club_Championship |

Depois vêm, nesta ordem, as ligas regionais antigas da Nova Zelândia que foram o topo antes da National League:
- a Northern League de 1965-1969 (linha nova, `Northern League (1965-1969)`);
- a Central League e a Southern League de 1968-1969;
- a Central Districts League de 1967;
- a Western League de 1966;
- o Wellington Championship (1891-1967);
- e assim por diante, pela lista.

Notas sobre o primeiro lote:
- **Niue e Palau** entraram pela D-282, na cauda das 1ªs divisões. O nome da competição de Niue ainda está "a confirmar":
  confirme no escopo. A edição de 2025 de Niue foi de sete jogadores (seven-a-side): o escopo decide se conta. Palau vai
  até 2018 (a última com campeão conhecido é 2017).
- **VFF Cup e o campeonato nacional de clubes de Papua-Nova Guiné** são 1ªs divisões de outra época, antes das ligas de
  hoje (`van-1` e `png-1`). Veja no escopo se o pacote do país já conta algum desses anos. Se contar, diga no recado, para
  a linha ser partida.
- **Slugs novos:** siga o plano (seção 1, fase 4: `<pais>-1`, `<pais>-3`, `<pais>-supercopa`...) e combine com o agente 1 os
  de liga de ilha e de campeonato antigo.
