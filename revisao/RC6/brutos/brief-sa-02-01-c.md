# América do Sul (02/01/2027, 3ª): reconferência do ec0e20ca

Siga o roteiro projeto/revisao/RC6/brutos/brief-sa-02-01.md (regras, pastas, saídas, formato), com <G> = SA21 e estas trocas.
- **Pacote no commit ec0e20ca**; **base da regressão: bcba5894** (o que a revisão viu por último; o site pode estar no 29166d9b6 ou no
  bcba5894: confira também contra o que está no site).
- O que a coleta diz: docs/coleta/pedidos-sulamerica.md, seção "Recado — recado da revisão de 02/01/2027 (2º)" (no fim). O que ela
  recebeu: docs/revisao/recado-rc6-2026-12-15.md, "Agente 4, coleta América do Sul (02/01/2027, 2)". Decisões até D-320.
- Entrada: SCRATCH/RC6/abertos_SA21.csv (RC5-498, 618, 619, 620, 621, 622). Competições que mudaram: arg-1, arg-2, chi-1, chi-2.

## O que conferir
1. Cada id. Em especial: RC5-621 (arg-1 1930: o jogo 0257 como W.O. do Sportivo BA; a Table da página virou a classificação, as 36
   linhas; e os 2 rebaixados novos, Honor y Patria e Argentino del Sud, pelo "[Relegated]" da Table: a coleta pede que a revisão
   confirme; é rebaixado que muda: com prova da página?), RC5-619 (244 jogos com o mando e os gols pelo solofutbol: amostra contra a
   página; os 2 da liguilla de 1969 que ficaram pela RSSSF porque o ogol concorda), RC5-618 (a final entra como 1970-0340, nenhum id
   renumerado), RC5-620 (chi-2 1967-0173; a Final Table virou a classificação sem mudar posição), RC5-622 (a, b, c, d), RC5-498 (arg-2
   1965: 4 posições, como a página).
2. Regressão: nenhum campeão, vice ou 3º mudou; rebaixados só os 2 da arg-1 1930; posições só arg-2 1965 e arg-1 1930; partida_id:
   nenhum trocou de jogo, 1 novo (chi-1 1970-0340); com os 244 mandos invertidos, nenhum clube fica com 2 jogos no dia.
3. Pode ser recarregada cada uma pelo ec0e20ca?
