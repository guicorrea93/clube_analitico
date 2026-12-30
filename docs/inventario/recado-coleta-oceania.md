# Recado do inventário para o agente de coleta da Oceania (30/12/2026)

Ordem do Guilherme (30/12/2026): a coleta da Oceania recomeça pelo inventário de competições, por ordem de importância,
em lotes de 5. Esta ordem substitui a fase 4 do plano, que estava parada. Ela vale até o Guilherme pedir outra.

**Leia antes `docs/inventario/GUIA-PARA-COLETA.md`:** ele explica cada campo do inventário, o que ficou de fora de
propósito, as partes (que não se coletam à parte) e como evitar retrabalho.

## De onde sai a lista

- `docs/inventario/ordem-de-importancia.csv`, filtrando `conf` = OFC e `coleta` = falta, na ordem da coluna `pos_conf`.
  O critério está em `docs/inventario/ordem-de-importancia.md`.
- A Oceania tem 206 competições no inventário. Já temos 31, que são os 31 pacotes que você coletou. **Faltam 175.**
- Não repesquise o que já está com `coleta` = temos.
- As partes (turnos, ligas antecessoras, fases classificatórias) não estão na lista, porque vão com o pai. Se uma parte
  não estiver no pacote do pai, isso é ajuste do pacote, não competição nova.
- Cada linha traz o `id` do inventário, a observação (outros nomes, organizador, níveis de cada época) e uma `fonte` para
  começar. Os detalhes de cada uma estão em `docs/inventario/competicoes.csv` e nas páginas `inventario-ofc.html`.

## Como trabalhar

1. Pegue as 5 próximas da lista, na ordem.
2. **Escopo antes, como manda o plano** (`docs/coleta/plano-de-coleta.md`, 1.3): pesquise a fundo as 5 e mande ao
   Guilherme uma proposta curta, com a sua recomendação para cada uma (desde quando, que eras entram, o que a federação
   reconhece). Comece só com o ok dele.
3. Colete as 5 do jeito de sempre: pacote, `documentar.py`, COMECE-AQUI, teste de carga, recado de fim de coleta no fim de
   `docs/coleta/pedidos-oceania.md` (os 8 itens) e o mesmo texto ao Guilherme. No recado, diga o slug de cada pacote e o
   `id` da linha do inventário, para o inventário ligar os dois.
4. **Passe pela revisão** quantas vezes forem necessárias, até ela fechar sem achado aberto.
5. Só então pegue os 5 seguintes.
6. Se uma delas não tiver fonte que dê para coletar, anote como limite de fonte, diga no recado e passe para a próxima da
   lista, para o lote continuar com 5.

O Guilherme pode mudar a ordem a qualquer momento. Se ele mandar, vale o que ele disser.

## O primeiro lote

| Posição | Competição | id no inventário | Começo |
|---|---|---|---|
| 1 | OFC Champions League (continental, 1987-) | `ofc-con-ofc-champions-league` | https://en.wikipedia.org/wiki/OFC_Champions_League |
| 2 | OFC Professional League (continental, 2026-) | `ofc-con-ofc-professional-league` | https://en.wikipedia.org/wiki/OFC_Professional_League |
| 15 | KIFF Pro League (Kiribati, 1ª divisão, 2026-) | `kir-nac-kiff-pro-league` | https://www.kiri.football/competitions/kiff-pro-league |
| 25 | KIFF Pro League League 2 (Kiribati, 2ª divisão, 2026-) | `kir-nac-kiff-pro-league-league-2` | https://www.kiri.football/competitions/kiff-pro-league |
| 27 | Central League (Nova Zelândia, regional, 1968-) | `nzl-reg-central-league` | https://www.ultimatenzsoccer.com/Central/id49.htm |

Depois vêm, nesta ordem: a Southern League e o NRFL Championship da Nova Zelândia, a Central League 2, as ligas
estaduais de 2º nível neozelandesas, as ligas das ilhas Lealdade (Nova Caledônia), a Ligue 2 de Moorea, as ligas das
províncias de Vanuatu, e assim por diante, pela lista.

Notas sobre o primeiro lote:
- As duas continentais são as primeiras da lista da OFC. O projeto ainda não tem nenhuma competição continental da
  Oceania. Se o Guilherme preferir deixar as continentais para outro momento, comece pela KIFF Pro League.
- A KIFF Pro League e a League 2 começaram em 2026, depois do Te Runga (`kir-1`). Veja no escopo se elas sucedem o
  Te Runga (aí podem ir como edições novas do `kir-1`) ou se são competições à parte.
- Para os slugs novos, siga o plano (seção 1, fase 4: `<pais>-3`, `<pais>-supercopa`...) e combine com o agente 1 os de
  liga regional e de continental (`ofc-cl`, por exemplo).
