# América do Sul (30/12/2026, 2ª): reconferência do d7c68337 (o parecer de 30/12)

Siga o roteiro projeto/revisao/RC6/brutos/brief-sa-29-12.md (regras, pastas, saídas, fontes, formato), com estas trocas.
Hoje é 30/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar subagentes.

- **Pacote no commit d7c683376** (`git show d7c683376:data/coleta/<slug>/pacote/<arquivo>.csv`), não o disco (o HEAD local
  diverge do GitHub; leia sempre do commit). **Base da regressão: 95cd0159e** (o que a revisão viu e o que está no site para as
  liberadas). Para as 6 que esperavam (ven-1, ven-3, col-2, bol-2, per-3, chi-2) compare também com o site.
- O que a coleta diz ter feito: docs/coleta/pedidos-sulamerica.md, seções "Perguntas ao Guilherme do parecer de 30/12" e
  "Recado — parecer de 30/12" (linha ~3246). O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, seção "Agente 4, coleta
  América do Sul (30/12)" e o recado junto. Decisões: D-01 a D-290; em especial D-263 (a ordem), D-268 (o isento), D-74, D-262.
- ATENÇÃO, o recado 30/12 (2º) da revisão (3 pódios antigos: RC5-474 arg-2 1932, RC5-475 arg-1 1919 e arg-2 1959, RC5-476
  per-1 1931 e 1933 com a D-267, RC5-477 arg-2 1971) talvez não tenha chegado à coleta: confira se estão feitos ou não.
- Entrada: SCRATCH/RC6/abertos_<G>.csv. Saídas: SCRATCH/RC6/reconf_<G>.csv e novos_<G>.csv (e decisoes_<G>.md só se houver
  escolha do Guilherme).

## O que fazer
1. Cada id: corrigido, aberto ou nao-e-erro, com a prova; os altos primeiro (RC5-454, 455, 456, 461, 462, 474, 475).
2. A ordem restrita (D-263) no ordem_final: pontos por jogo só quando há fase de grupos completos de tamanhos diferentes e todos
   do nível jogaram essa fase; senão os números crus; a disputa do 3º decide o 3º; a tabela da página dentro da fase alcançada
   (col-2 reclasificación, per-3 Tabla Acumulada 2025 e 2026). Os terceiros que mudaram (ven-1 2020 Deportivo Lara; col-2 2009
   Águilas Doradas, 2017 Cúcuta; ven-3 2011/12 Policía de Lara; bol-2 2024 Universitario de Sucre; per-3 2026 Sporting Cristal B)
   contra a página. Procure em TODAS as 28 que mudaram outros terceiros, vices ou rebaixados que mudaram contra 95cd0159e: nenhum
   pode mudar sem id ou decisão. E as "leituras para confirmar" do item 9 do recado: desempate (a coleta usa saldo e depois gols
   pró, o oficial das ligas; a D-263 diz "critério oficial da competição": confira o regulamento de 2 ou 3 ligas); chi-3 2004,
   2006, 2007, bol-2 2023, bol-2 2026, ecu-3 2007, ven-3 2007/08 de volta à ordem crua; ven-2 2026 grupos de 9 e 8 com pontos por
   jogo; per-1 1991 o FBC Aurora fora da tabela (perdeu a marca de rebaixado: certo?); per-1 1997 os dois jogos do Unión Minas
   sem data; ven-2 2007-08-0102 "awd" ou "n/p"; os "wo_m"/"wo_v" do copa_rsssf.
3. Regressão contra 95cd0159e: toda mudança explicada; nenhum jogo certo sumiu (arg-1 1968 e 1976 Metropolitano: 3 jogos
   gravados duas vezes saíram: confira que eram mesmo duplicados); os W.O. novos (arg-1 1929, arg-3 1999-00-0297, uru-copa
   2022-0030, uru-1 1997-0072, per-1 1934 e 1987, chi-3 2008) com o vencedor dado pela página; per-1 1991-0030 (1-1, pênaltis
   4-2, decisão do Guilherme de 30/12); chi-copa 66 jogos com autores limpos; os partida_id que mudaram de jogo (a coleta diz:
   arg-1 508 e 3 sumidos; bol-2 64 e 3 novos; as outras 26 nenhum).
4. Por competição: pode subir ou ser recarregada pelo d7c683376? Só altos abertos e regressões impedem.

## Grupos
- **SA16: Venezuela, Colômbia, Equador e Bolívia** (ven-1, ven-2, ven-3, ven-copa, col-1, col-2, ecu-1, ecu-2, ecu-3, bol-1, bol-2,
  bol-3; os ids de abertos_SA16.csv).
- **SA17: Peru, Chile, Argentina, Uruguai e Paraguai** (per-1, per-2, per-3, chi-1, chi-2, chi-3, chi-copa, arg-1, arg-2, arg-3,
  uru-1, uru-2, uru-3, uru-copa, par-1, par-2, par-3; os ids de abertos_SA17.csv).

## Resposta final (curta, em português)
Por competição: ids corrigidos/abertos/nao-e-erro (os altos um a um); vices, campeões, terceiros e rebaixados que mudaram e com
que autorização; regressões; achados novos por gravidade; pode subir ou recarregar pelo d7c683376? Caminhos dos CSVs. No fim,
apague SCRATCH/RC6/<G>/.
