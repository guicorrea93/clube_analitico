# Revisão: Campeonato de Sint Maarten (`sxm-1`)

Data: 24/12/2026 (1ª revisão). Grupo SXM1. Pacote revisado: `81bd364e` (23/12: "Apertura 2026 da Nicarágua e ogol de São
Martinho", que deu o nome do ogol a 13 clubes). **Não está no banco local nem no site**.

**Resumo.** Liga de dado mínimo até 2015.
- Os campeões batem com a Wikipédia en em 13 de 14 e com a nl em 7 de 7.
- Os 2 títulos a mais que as Wikipédias dão (2001 Sporting Club e 2004 Juventus) são de clubes de Saint-Martin, e o pacote está
  certo.
- Os 190 jogos que o ogol tem são iguais.
- Achados: 1 médio (**SXM1-001**, Hot Spurs = Hotspurs de Gana pela D-35), 2 baixos e 3 `nao-e-erro`.

## Pacote
- Os números são os da ficha: 15 edições, 344 jogos (323 com placar), 24 clubes (23 SXM e 1 SMN), 1 gol com autor e 70 linhas
  de classificação.
- Teste de carga: `sxm-1: 15 edições, 344 jogos, 24 clubes novos -> OK`.
- Varredura (`revisao/SXM1/varredura.txt`): só os casos do recado:
  - edições só com o campeão ou só com as tabelas;
  - o Funmakers de 2018/19, com os jogos anulados;
  - 2018/19 pela fase alcançada (D-02).
- Os 29 pontos do Young Strikers em 2018/19 (8-4-6 dá 28) são os da tabela da página, com ajuste +1 e a nota.

## A. Edições e títulos (SXM1-004, `nao-e-erro`)
- Wikipédia en: 13 de 14. Em 2006/07 a en dá o C&D, mas a RSSSF e a nl dão o D&P Connection, como o pacote. A nl bate em 7 de 7.
- 2001: as Wikipédias dão o Sporting Club. Ele venceu o "Club Tournament Saint Martin/Sint Maarten" (stmaarten01), um torneio
  misto, e não está entre os 7 da SMSF League. A edição segue com o campeão desconhecido, como a lista.
- 2004: o Juventus das Wikipédias é o Juventus de Saint-Martin, campeão de Saint-Martin em 2003/04 (Wikipédia en, 2004 CFU Club
  Championship). Fica fora, certo.
- 2005 e 2005/06 (C&D) aparecem separados na en e na nl. Ficam, como no escopo; não há prova de que são o mesmo título.
- 2001 está sem vice (D-31).

## C. Jogos (SXM1-006, `nao-e-erro`)
- ogol (`revisao/SXM1/comparar_ogol.txt`): 190 de 190 placares iguais, e as datas também, menos 1 jogo de 2020/21. As edições
  são 2016/17, 2020/21, 2021/22 e 2 jogos de 2018/19.
- **SXM1-003** (baixa): o "Veendam FC" do ogol (16 jogos de 2016/17) é o Veendam (Sint Maarten), e falta o nome dele no
  clubes.csv.

## D. Artilheiros
- Nenhum no pacote. A Wikipédia en tem 2016-17, 2017-18, 2023-24 e 2024-25, uma fonte só (D-75).

## E. Clubes, sxm-1 x smn-1 e países novos
- **SXM1-001** (médio): o "Hot Spurs" fica igual ao "Hotspurs" de Gana (no banco) pela D-35. Sugestão: "Hot Spurs (Sint
  Maarten)", como o da vin-1.
- **Clubes de Saint-Martin na sxm-1** (SXM1-005, `nao-e-erro`):
  - A.R.C. e Shell têm um cadastro cada, com o mesmo nome e o país SXM nos dois pacotes;
  - **SXM1-002** (baixa): a cidade dos dois é "Cul de Sac" na smn-1 e fica vazia na sxm-1;
  - o Flamingo de 1975/76 (país SMN) fica separado do FC Flamingo da smn-1, que só aparece em 2008/09. Nenhuma fonte liga os
    dois (regra do caso Pas Hamedan).
- **Países:** SXM (Sint Maarten) e SMN (Saint-Martin), CONCACAF, estão iguais no `paises.csv` dos dois pacotes. Nenhum dos dois
  está no banco nem tem bandeira (é do agente 1).
- O banco não tem clube nenhum destes territórios nem as copas do Caribe, então não há identidade a conferir contra outras
  competições.

## F. Painel
- Não se aplica.

## Fontes
- RSSSF:
  - https://www.rsssf.org/tabless/stmaartenchamp.html ;
  - stmaarten01 (`data/coleta/sxm-1/rsssf/`).
- Wikipédia (`data/cache/revisao/SXM1/`):
  - https://en.wikipedia.org/wiki/Sint_Maarten_Premier_League ;
  - https://nl.wikipedia.org/wiki/Kampioenschap_van_Sint_Maarten ;
  - https://en.wikipedia.org/wiki/2004_CFU_Club_Championship .
- ogol: https://www.ogol.com.br/competicao/campeonato-de-sao-martinho-paises-baixos/2998 (cache da coleta).
