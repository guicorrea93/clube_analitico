# América do Sul (02/01/2027, 2ª): reconferência do bcba5894

Siga o roteiro projeto/revisao/RC6/brutos/brief-sa-02-01.md (regras, pastas, saídas, formato), com <G> = SA20 e estas trocas.
- **Pacote no commit bcba5894**; **base da regressão: 29166d9b6** (o que está no site desde o 04a6f8bf do agente 1).
- O que a coleta diz: docs/coleta/pedidos-sulamerica.md, seção "Recado — recado da revisão de 02/01/2027" (no fim). O que ela
  recebeu: docs/revisao/recado-rc6-2026-12-15.md, "Agente 4, coleta América do Sul (02/01/2027)". Decisões até D-314.
- Entrada: SCRATCH/RC6/abertos_SA20.csv (7 ids). Competições que mudaram: arg-2, bol-2, chi-1, chi-2, per-1, per-3, uru-1.

## O que conferir
1. Cada id: RC5-498 (arg-2 1941, 1955, 1960, 1962 pela ordem da página; arg-1 1959 dado como não-é-erro pelo Art. 118.c da
   página: confira; arg-2 1965 e arg-1 1930 não feitos: os pontos de alguns clubes não batem com a página; a coleta oferece A)
   ordem da página só nos blocos empatados que batem, B) deixar: recomende), RC5-589, RC5-590 (chi-2 1967: a RSSSF põe
   Colchagua x Antofagasta duas vezes), RC5-591, RC5-592 (per-1 1931, 1933, 1934: J, V, E, D e gols da Final Table, com nota; as
   linhas "wo" sem gols, D-229), BOL2-003 (a parte do ajuste -3; o resto segue aberto), CH-028 (791 datas do solofutbol.cl pelo
   Wayback: só em jogo sem data, amostra contra a página; 1951-1957 e 1959 "sem-prova" com as fontes tentadas escritas: aceite pela
   D-266 se a busca foi de verdade).
2. Regressão contra 29166d9b6: nenhum campeão, vice, 3º ou rebaixado mudou; as posições que mudaram só as listadas (arg-2 1941,
   1955, 1960, 1962; uru-1 1965; chi-1 1964; chi-2 1960 e 1967); nenhum partida_id trocou; nenhuma data nova pôs clube com 2 jogos
   no dia.
3. Os achados que a coleta traz (não mexidos): chi-1 1970 a final de 27/01/1971 (Colo Colo 2-1 Unión Española) que falta; os 3
   placares RSSSF x solofutbol; a chi-1 1967 com 52 mandos trocados no site: registre como achados, com a gravidade.
4. Pode ser recarregada cada uma pelo bcba5894?
