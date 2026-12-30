# Reconferência Brasil (30/12/2026, 3ª): o 2º parecer de 30/12 (b77996571, 26f48fa12, 596e7d9d7)

Siga o roteiro projeto/revisao/RC6/brutos/brief-br-30-12-b.md (regras, pastas, saídas, fontes, formato), com estas trocas.
Hoje é 30/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar subagentes. Nada de bancos de teste (disco quase cheio).

- **Pacote no commit 596e7d9d7** (`git show 596e7d9d7:data/coleta/<slug>/pacote/<arquivo>.csv`), não o disco.
- **Base da regressão = o que está no site:** f0a64d701 para as 22 recarregadas (ac, al, ap, ce, df, es, go, ms, mt, pb, pe, pi, pr,
  rj, ro, rr, sp, to, bra-sp-2, bra-serie-c, bra-serie-d, bra-copa-do-brasil); 6121ddd97 para am, ba, ma, mg, pa, rs, sc, se;
  dfd9b513 para rn. Compare também com 8e11eb4a8 (o que a revisão viu na 2ª rodada), para separar o que é novo.
- O que a coleta diz ter feito: o fim de docs/coleta/pedidos.md, seções "Parecer da revisão de 30/12 (2º, Brasil): parte 1",
  "parte 2", "parte 3" e "Fechados por falta de prova (D-266)". O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, seção
  "Agente 2, coleta Brasil (30/12, 2)". Decisões D-01 a D-305; em especial D-02, D-74, D-247, D-262, D-263, D-266, D-268, D-292,
  D-294 (ES 1977), D-295 (a D-268 só com isento; a disputa do 3º decide antes), D-296 (a tabela de soma de pontos não vale).
- Entrada: SCRATCH/RC6/abertos_<G>.csv. Saídas: SCRATCH/RC6/reconf_<G>.csv (uma linha por id da entrada) e novos_<G>.csv (situacao
  "aberto"), e decisoes_<G>.md só se houver escolha do Guilherme.
- Campeões e vices: nenhum pode mudar. A coleta lista 56 terceiros e 9 rebaixados que mudam contra o site: cada um tem de ter id
  ou decisão e bater com a página.

## Grupos
- **BR29 (jogos, ids e textos, todas):** RC5-429 (os 20 autores pelo Futebol Nacional), RC5-505 (SE 2006: 90 jogos; Sergipe 3º;
  Riachuelo e Boca Júnior rebaixados; a tabela da página dá Pirambu 38 e Lagartense 27, o pacote 36 e 28: explique), RC5-506 (CE
  1928), RC5-507 (RO 2005), RC5-508 (SE 2011: o lado dos autores trocado junto com o placar), RC5-509 (as notas da página fora dos
  autores: 91 de 103; nenhum autor certo perdido; nenhuma nota no jogo errado). **Pergunta da coleta ao Guilherme (2):** os 12 jogos
  com "cancelled"/"annulled" na nota (GO 1985-0153, MG 1920-0031, 1933-0060, 1955-0039, 1958-0177, PB 1931-0026, 1932-0019, 0023,
  0025, 0037, PE 1986-0071, RN 1986-0026): veja na página o que cada um é (anulado e não conta; anulado e jogado de novo; cancelado
  sem jogo; nota de outra coisa) e escreva a pergunta em decisoes_BR29.md com a recomendação, caso a caso se precisar. A lista de
  partida_id que mudam de jogo contra o site de HOJE (a base acima), liga por liga (a coleta só dá cada parte contra a anterior):
  é o que o agente 1 vai usar; e a regressão de jogos (jogos que entraram ou saíram, placares e datas, clube com 2 jogos no dia).
- **BR30 (a ordem: D-295 e os casos):** RC5-514 (os 11 terceiros de volta ao site), RC5-513 (CE 2014 Guarany, CE 2022 Ferroviário,
  BA 2001 Vitória, PA 2002 Remo, PB 2018 Treze, PE 2024 Retrô, RS 1936 Riograndense), RC5-512 (MT 2020 Luverdense, PE 2015 Sport,
  PE 2019 Afogados; a "Disputa do 3º lugar" no PE), RC5-511 (PR 1965 Londrina), RC5-510 (com o BR31), RC5-491 (D-294, ES 1977),
  RC5-515 (SC 2015 Metropolitano 5º, Criciúma 6º), RC5-516 (RJ 2018 América e Bonsucesso rebaixados). A definição de isento da
  coleta ("pulou uma fase ou o grupo de uma fase anterior à última que jogou; as fases de dentro de um turno não contam; o expulso
  que parou antes não é isento") contra a D-268 e a D-295. As consequências que ela pede para conferir: SC 1951 Hercílio Luz 3º;
  MA 2022 Moto Club 3º. **Pergunta da coleta ao Guilherme (1):** ES 1977, dentro de cada bloco, a ordem da campanha (Vitória 5º)
  ou a das tabelas dos grupos da página (Guarapari, Santo Antônio, Vitória...; Santos, Leão, III de Maio, Caxias)? Leia a página e
  escreva a pergunta em decisoes_BR30.md com a recomendação. E a lista dos 56 terceiros e dos 9 rebaixados contra o site: cada um
  com id ou decisão (repartam com o BR31: o BR30 confere os que vêm da ordem calculada; o BR31 os que vêm da tabela da página).
- **BR31 (a tabela final da página):** RC5-517 a 521 (a regra nova: só a classificação da EDIÇÃO, depois do último jogo, com o
  campeão entre os dois primeiros e todos os nomes ligados; RS 1988 Pelotas 3º, RS 1990 Internacional 3º; as 21 do RC5-517 e as 7
  da D-296 de volta ao site; a tabela partida que continua; o nome não ligado com aviso; MG 1987 e RS 1997 os vices e rebaixados;
  RJ 2002), RC5-482, 483 e 490 (não feitos: motivo verdadeiro?). As edições em que a tabela da página voltou a valer: amostra de 30
  contra a página; e as que ela deixou de usar com a regra nova (o campeão entre os dois primeiros): alguma tabela certa caiu?

## Resposta final (curta, em português)
Por grupo: ids corrigidos/abertos (um a um); campeões, vices, terceiros e rebaixados que mudaram contra o site e com que
autorização; regressões; achados novos por gravidade; as perguntas com a recomendação; por liga, pode ser recarregada pelo
596e7d9d7? (só altos abertos e regressões impedem). Caminhos dos CSVs. No fim, apague SCRATCH/RC6/<G>/.
