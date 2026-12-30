# América do Sul (30/12/2026): reconferência do 95cd0159 (os ids do parecer de 29/12)

Siga o roteiro projeto/revisao/RC6/brutos/brief-sa-29-12.md (regras, pastas, saídas, fontes, formato), com estas trocas.
Hoje é 30/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar subagentes.

- **Pacote no commit 95cd0159e.** **Base da regressão: c91955e24** (o que está no site para as 45 liberadas e o que a revisão de
  29/12 viu para as 8 que esperavam: per-1, col-2, chi-copa, ven-copa, ven-2, ven-3, arg-2, uru-3).
- O que a coleta diz ter feito: docs/coleta/pedidos-sulamerica.md, seção "Recado — reconferência de 29/12" (no fim, linha ~3116).
  O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, seção "Agente 4, coleta América do Sul (29/12)" e o recado junto.
  Decisões: D-01 a D-265; em especial D-257 (ven-copa, intervalo no título da fase = as duas datas), D-258 (coluna "Día"), D-259
  (jogo suspenso: data do início e a nota), D-260 (uru-3 2026 vice Bella Italia), D-247 e D-263 (a D-247 só no caso dela: fase
  alcançada primeiro; pontos por jogo só entre os eliminados na mesma fase com grupos de tamanhos diferentes; desempate pelo
  critério oficial; a tabela da página quando houver; D-263 foi escrita para o Brasil mas é a regra comum), D-262 (a D-247 não
  vale para o vice), D-59, D-75, D-228.
- Entrada: SCRATCH/RC6/abertos_<G>.csv. Saídas: SCRATCH/RC6/reconf_<G>.csv e novos_<G>.csv (e decisoes_<G>.md só se houver
  escolha do Guilherme).

## O que fazer
1. Cada id: corrigido, aberto ou nao-e-erro, com a prova; os altos primeiro.
2. Regressão contra c91955e24: toda mudança explicada por id, decisão ou recado. ATENÇÃO à ordem da classificação: a coleta diz
   que o 3º mudou em 12 edições "pela D-247, sem pergunta" (arg-1 1976 Nacional, ven-1 2020, col-2 2009 e 2017, bol-2 2008, 2020
   e 2024, ven-3 2011/12, per-3 2026, bol-3 2015) e chi-2 2024 e 2025 (RC5-389). Confira cada uma contra a tabela da página e a
   D-263 (no Brasil, a mesma regra aplicada larga demais pôs no pódio clubes com poucos jogos: veja se não aconteceu o mesmo
   aqui; nenhum rebaixado pode ter mudado sem id). O "wo" do RC5-407 entrou em 152 jogos de 13 ligas: amostra grande, cada um
   com vencedor dado pela página. Liste os partida_id que mudaram de jogo (a coleta diz: col-1 173 + 1 novo, per-1 125 + 4,
   ven-copa 8 + 1, uru-3 8 novos; as outras 26 nenhum).
3. Por competição: pode subir (as 8 que esperam) ou ser recarregada (as do site) pelo 95cd0159e? Só altos abertos e regressões
   impedem.

## Grupos
- **SA13: Venezuela, Colômbia e Equador** (ven-1, ven-2, ven-3, ven-copa, col-1, col-2, ecu-1, ecu-3; os ids de abertos_SA13.csv;
  2 altos: VEN2-002, VEN2-004). Em especial: D-257 na ven-copa (as notas "data entre" de 376 para 165; 2019 sem data; os 18 do
  site que perderam a data voltaram?), VEN2-002 (a classificação de 2026 pela tabela oficial), RC5-414 (col-2 2002 El Cerrito),
  RC5-410, 411, 413 (col-1 1995/96 e os 14 jogos adiados), ven-copa 2008-0035 (0-0 com 4 autores: a coleta diz que achou).
- **SA14: Peru, Chile e Bolívia** (per-1, per-2, per-3, chi-1, chi-2, chi-3, chi-copa, chi-supercopa, bol-1, bol-2, bol-3; os ids de
  abertos_SA14.csv). Em especial: RC5-395 e 396 (per-1 1984 e 1986: o Sport Boys fica 4º pela ordem da Liguilla do
  Descentralizado, peru86:287-292), RC5-388 (chi-copa: as 9 linhas), RC5-389 (chi-2 2024 e 2025), RC5-408 (bol-2 2020 D-247),
  CHI2-025.
- **SA15: Argentina, Uruguai e Paraguai** (arg-1, arg-2, arg-3, arg-copa, arg-copa-superliga, uru-1, uru-2, uru-3, par-1, par-2,
  par-3; os ids de abertos_SA15.csv; 2 altos: RC5-417, URU3-005). Em especial: RC5-417 (arg-2 1994/95 Deportivo Italiano
  rebaixado, agora pela regra "rebaixado é quem não joga a fase regular da edição seguinte": confira que a regra nova não
  marcou nem tirou outros rebaixados na arg-1, arg-2, arg-3 sem motivo), URU3-005 e RC5-416 (D-260 e os jogos novos de 2026),
  uru-3 1998 (a coleta diz que corrigiu com o ok do Guilherme: veja o que mudou), RC5-418 (arg-2 1963), RC5-404 (par-2 2011 D-258),
  RC5-405 (par-1 desempates), RC5-419 (arg-copa 1969: o nome "Copa Argentina 1969").

## Resposta final (curta, em português)
Por competição: ids corrigidos/abertos/nao-e-erro (os altos um a um); vices, campeões, terceiros e rebaixados que mudaram e com
que autorização; regressões; achados novos por gravidade; pode subir ou recarregar pelo 95cd0159e? Caminhos dos CSVs. No fim,
apague SCRATCH/RC6/<G>/.
