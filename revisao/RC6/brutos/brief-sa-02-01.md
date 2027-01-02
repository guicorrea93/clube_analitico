# América do Sul (02/01/2027): reconferência do 76d1f5d49 (recado de 30/12, 3º) e do 29166d9b6 (RC5-564)

Siga o roteiro projeto/revisao/RC6/brutos/brief-sa-29-12.md (regras, pastas, saídas, fontes, formato), com estas trocas.
Hoje é 02/01/2027. Faça o trabalho VOCÊ MESMO, sem lançar subagentes. Nada de bancos de teste (disco quase cheio).

- **Pacote no commit 29166d9b6** (`git show 29166d9b6:data/coleta/<slug>/pacote/<arquivo>.csv`), não o disco. **Base da
  regressão: d7c683376** (o que está no site desde o 970b66785 do agente 1; a ven-3 também).
- O que a coleta diz ter feito: docs/coleta/pedidos-sulamerica.md, as duas últimas seções "Recado — ..." (linha ~3389 em diante).
  O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, "Agente 4, coleta América do Sul (30/12, 3)" e "(30/12, 4)".
  Decisões D-01 a D-305; em especial D-74, D-229, D-247, D-263, D-267, D-268, D-291 a D-293, D-295.
- Entrada: SCRATCH/RC6/abertos_<G>.csv. Saídas: SCRATCH/RC6/reconf_<G>.csv (uma linha por id da entrada) e novos_<G>.csv
  (situacao "aberto"), e decisoes_<G>.md se houver escolha do Guilherme.
- Campeões, vices e rebaixados: a coleta diz que nenhum mudou. Terceiros que mudam (contra o d7c683376): arg-1 1919 Amateurs
  Atlanta, arg-2 1932 Sportivo Acassuso, arg-2 1959 Unión, per-1 1931 Alianza Frigorífico, per-1 1933 Ciclista Lima. Confira cada
  um e o diff completo de posições contra o d7c683376 (toda mudança com id ou decisão); os partida_id ("nenhum trocou, sumiu ou é
  novo"); jogos que entraram, saíram ou mudaram de placar ou data.
- **A coleta pede à revisão que confirme ou decida (responda cada um no seu grupo, com a recomendação; o que for regra nova ou
  mudar pódio vai em decisoes_<G>.md para o Guilherme):**
  1. D-267: o bônus fracionário ficou na observação (o banco guarda pontos como inteiro; como o CO-016 do agente 1). (SA19)
  2. Gols de campo nos W.O. com "goal records unchanged"/"goals stood" (~25 jogos na uru-1, uru-2, uru-3): gravar contraria a
     D-229; hoje a classificação segue a tabela da página. (SA18)
  3. Média de gols: estender a toda a arg-1 de 1891 a 1955 e aos critérios de 1956-1966 e 1967-1970? (SA18)
  4. D-74 na arg-2: a ordem da página nas edições que só diferem nos gols (ex.: 1960)? (SA18)
  5. As duas datas do RC5-499 pela RSSSF (arg-2 2009-10-0361 11/05/2010, a ESPN dá 12/05; arg-3 2006-07-0066 27/09/2006). (SA18)
  6. bol-2 2024: a D-268/D-292 mudou 8 posições fora do caso citado. (SA19)
  7. chi-3 2008: pontos por jogo da campanha toda ou só da 1ª fase? (SA18; e o RC5-503 que ela dá como não-é-erro)
  E a trava que ela pôs na D-268/D-292 ("só quando as fases que nem todos jogaram ficam abaixo das que contam"): está certa pela
  D-295 (a D-268 só com isento)?

## Grupos
- **SA18: Argentina, Uruguai e Chile** (arg-1, arg-2, arg-3, uru-1, uru-2, uru-3, chi-1, chi-2, chi-3, chi-copa; os ids de
  abertos_SA18.csv). Em especial: RC5-474, 475 (altos), 477, 498 (as edições com "goal average"), 499 (as notas em várias linhas e
  o "de graça": 15 notas, 4 estádios, 21 jogos sem a nota falsa "jogo repetido", as 2 datas), 500, 502, 503.
- **SA19: Peru, Bolívia e Venezuela** (per-1, per-3, bol-2, ven-2, ven-3, ven-copa; os ids de abertos_SA19.csv). Em especial:
  RC5-476 e D-267, 494 (bol-2 2026: 20 posições), 495, 496, 497 (per-3 2025 e 2026; o grupo C de 2026 que não fecha), 501, 504,
  564 (os 4 nomes; os 4 cadastros que sobram no banco devem ser 12401, 8670, 8686, 8691; Orinoco SC x FC e Deportivo x Atlético
  La Fría são mesmo clubes diferentes?).

## Resposta final (curta, em português)
Por competição: ids corrigidos/abertos/nao-e-erro (os altos um a um); terceiros e posições que mudaram e com que autorização;
regressões; achados novos por gravidade; as respostas às perguntas da coleta; pode ser recarregada pelo 29166d9b6? Caminhos dos
CSVs. No fim, apague SCRATCH/RC6/<G>/.
