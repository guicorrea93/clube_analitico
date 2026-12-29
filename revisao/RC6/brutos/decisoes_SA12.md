# Decisões do grupo SA12 (Uruguai e Argentina), reconferência de 29/12/2026

### SA12-D1 Jogo suspenso e completado depois: que data fica (QU-005)?
- **Hoje:** a coleta usa uma regra só na arg-1, na arg-2 e na arg-3: o jogo fica com a data em que **começou**, com a nota
  "suspenso em DD/MM/AAAA e completado em DD/MM/AAAA" (196 jogos com a nota; 170 mudaram de data no commit c91955e2: 64 na
  arg-1, 88 na arg-2, 18 na arg-3). Conferi os 196: em todos a data é a do início e o fim vem depois do início, e nenhum
  clube ficou com 2 jogos no mesmo dia. Não há regra escrita no plano nem nas decisões. As outras ligas ainda não seguem
  um padrão.
- **Opções:**
  - A) a data do início, com a nota "suspenso em ... e completado em ..." (o que está no pacote), como regra comum de
    todas as coletas;
  - B) a data em que o jogo terminou (o resultado só sai nesse dia), com a mesma nota.
- **Prova:** a RSSSF põe o jogo na rodada e na data do início, com o resto na nota (ex.: arg90, "[Oct 22] Argentinos
  Juniors 0-0 Boca Juniors ... Suspended in 43'; continued Mar 14, 1990", https://www.rsssf.org/tablesa/arg90.html ;
  arg2-36, "Suspended in 42'; continued Jun 29", https://www.rsssf.org/tablesa/arg2-36.html); a Wikipédia es faz o mesmo
  na fecha de origem (ex.: https://es.wikipedia.org/wiki/Campeonato_de_Primera_B_2019-20_(Argentina), fecha 8). Amostra em
  projeto/revisao/RC6/SA12/regressao_arg-1.txt, regressao_arg-2.txt e regressao_arg-3.txt ("outras datas mudadas").
- **Recomendação:** A. É como as fontes listam (o jogo pertence à rodada em que começou), e a nota guarda a data do fim.
  Como regra comum, vale para as outras coletas daqui para a frente (sem refazer o que já está no ar). Ajuste pequeno:
  tirar o texto em inglês que sobra antes da nota (SA12-N06).
- **Ids:** QU-005; SA12-N06.

### SA12-D2 uru-3 2026: vice Bella Italia, agora que a última rodada saiu?
- **Hoje:** vice vazio com a nota "falta a última rodada do Torneo Final e o Segundo Ascenso" (sua resposta de 25/12). O
  pacote usa a página da RSSSF de 19/11/2026: 146 de 153 jogos do Torneo Final, Deportivo Colonia 2º, Bella Italia 3º.
- **Opções:**
  - A) vice Bella Italia (2º do Torneo Final com 35 pontos e vencedor do Segundo Ascenso: 2-0 no Deutscher FK, 13/12),
    Colonia 3º, com a página nova e os 8 jogos que faltam;
  - B) manter o vice vazio com nota.
- **Prova:** https://www.rsssf.org/tablesu/uru2026.html (atualizada em 22/12/2026: "1. CA Bella Vista 17 ... 40 Promoted",
  "2. Sportivo Bella Italia 17 ... 35 [Segundo Ascenso]", "3. CD Colonia 17 ... 34"; "[Dec 13] Bella Italia 2-0 Deutscher
  FK ... Sportivo Bella Italia promoted"); https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_Amateur_de_Uruguay#Ediciones_disputadas
  (2026: campeón Bella Vista, subcampeón Bella Italia).
- **Recomendação:** A. Os dois critérios possíveis (o 2º do Torneo Final e o vencedor do Segundo Ascenso) dão o mesmo
  clube, e as duas fontes concordam.
- **Ids:** URU3-005; SA12-N01.
