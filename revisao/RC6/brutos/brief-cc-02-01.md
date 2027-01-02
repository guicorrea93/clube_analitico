# CONCACAF (02/01/2027): reconferência do 430c1fe4 (parecer de 26/12) e varredura dos defeitos comuns

Siga o roteiro projeto/revisao/RC6/brutos/brief-cc-reconf-25-12.md (regras, pastas, saídas, fontes, formato), com estas trocas.
Hoje é 02/01/2027. Faça o trabalho VOCÊ MESMO, sem lançar subagentes. Nada de bancos de teste.

- **Pacote no commit de agora de cada liga** (`git log -1 --format=%h origin/main -- data/coleta/<slug>/pacote`; quase todas no
  430c1fe4b). **Base da regressão:** e0e2d069f (o que a revisão reconferiu em 26/12) e o que está no site (docs/revisao/pedidos-painel.md).
- O que a coleta diz: docs/coleta/pedidos-concacaf.md, a seção do parecer de 26/12 (430c1fe4). O que ela recebeu: docs/revisao/
  recado-rc6-2026-12-15.md, as seções "Agente CONCACAF" de 26/12 e 30/12 (D-280: a liga conjunta das Antilhas de 1996/97 só na mtq-1;
  na glp-1 só o campeão da ilha). Decisões D-01 a D-320.
- Entrada: SCRATCH/RC6/abertos_CC20.csv (os 6 abertos da CONCACAF). Saídas: reconf_<G>.csv (uma linha por id da entrada; o CC21
  escreve só o cabeçalho) e novos_<G>.csv; decisoes_<G>.md só se houver escolha do Guilherme.

## Grupos
- **CC20: os ids e a regressão, nas 41 ligas.** Cada um dos 6 ids (BRB1-022, BLZ1-007, BLZ1-009, RC5-227, RC5-228, RC5-231); as regras
  D-245 a D-247 aplicadas; a D-280 (feita ou não: se não, registre como achado alto, porque há 83 jogos em dois pacotes); regressão
  contra o e0e2d069f e o site (campeões, vices, 3º, rebaixados, jogos, partida_id); por liga, pode ser recarregada pelo commit de agora?
- **CC21: a varredura dos defeitos que as outras confederações repetiram**, nas 41 ligas (registre um achado por liga, com exemplos,
  sem gastar tempo em cada posição; o foco é o que muda pódio, rebaixados, jogos e gols):
  1. a ordem pela D-263 e D-295 (a D-268 SÓ quando há isento; sem isento, a campanha toda; a disputa do 3º decide o 3º antes; a
     tabela de soma de pontos não é classificação, D-296; a tabela da página só quando é a da edição, D-74);
  2. rebaixamento edição a edição contra a página (repescagem, "Relegated:", "no relegation", reforma da liga, readmitido com a marca
     e a nota pela D-319, rebaixado fora da tabela sem número inventado);
  3. resultado sem placar ("bt", "lt", "drw", "w/o goals"): vit_m, vit_v ou emp, nunca "awd" (que é derrota dos dois) nem vazio;
  4. artilheiros pela D-75 (duas fontes que batem; D-312 para duas Wikipédias);
  5. grafias do mesmo jogador (D-313) e nomes de época e cidade (D-29 a);
  6. jogo suspenso (D-259), intervalo de datas (D-228), "data aproximada" (D-246).
  Dê, no fim, a lista das ligas que ficam prontas para a coleta nova (sem alto) e as que não.

## Resposta final (curta, em português)
Por liga: ids corrigidos/abertos; regressões; achados novos por gravidade (os altos um a um); pode ser recarregada (as do site) ou
subir? As perguntas com a recomendação. Caminhos dos CSVs. No fim, apague SCRATCH/RC6/<G>/.
