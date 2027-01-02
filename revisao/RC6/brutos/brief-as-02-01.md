# Ásia (02/01/2027): reconferência do lote 1 (2º parecer de 30/12) e do bloco de regras comuns nas ligas do site

Siga o roteiro projeto/revisao/RC6/brutos/brief-as-29-12.md (regras, pastas, saídas, fontes, formato), com estas trocas.
Hoje é 02/01/2027. Faça o trabalho VOCÊ MESMO, sem lançar subagentes. Nada de bancos de teste (disco quase cheio); se usar
coleta/comum/testar_carga.py, numa pasta SUA no SCRATCH, e apague o banco na hora.

- **Pacote no commit de agora de cada liga** (`git log -1 --format=%h origin/main -- data/coleta/<slug>/pacote`; `git show
  <commit>:...`), não o disco (o HEAD local diverge do GitHub). Escreva o commit no relatório.
- O que a coleta diz ter feito: docs/coleta/pedidos-asia.md (no origin/main), seções "2º parecer de 30/12 (lote 1) e pendências
  de fonte dos lotes 4 a 7 (parte 3)", "Fechados por falta de prova (D-266), 30/12" e as das partes 1 (8e065d36) e 2 (4b1c85b8)
  do recado de 30/12 (o bloco de regras comuns nas 47). O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, as seções da
  Ásia de 29/12 e 30/12. Decisões D-01 a D-305; em especial D-02, D-74, D-75, D-247, D-262, D-263, D-266, D-268, D-269, D-285 a
  D-290, D-292, D-295.
- Entrada: SCRATCH/RC6/abertos_<G>.csv. Saídas: SCRATCH/RC6/reconf_<G>.csv (uma linha por id da entrada; situação corrigido,
  aberto, nao-e-erro ou sem-prova, com a prova) e novos_<G>.csv (situacao "aberto"), e decisoes_<G>.md se houver escolha do
  Guilherme. Os "fechados por falta de prova" da coleta: aceite "sem-prova" só se ela procurou de verdade em fonte nova (D-266).
- Campeões: nenhum pode mudar. Vices só os das decisões e altos: tkm-1 1997/98 Dagdan (D-285); sgp-1 1987 Tampines Rovers, 1988
  Balestier Khalsa, 1990 Jurong FC (D-286); kuw-1 2017/18 Al-Qadsia (KUW1-002). Todo 3º e rebaixado que mudou: com id ou decisão.
  Regressão de jogos (entraram, saíram, placar, data; partida_id que mudaram de jogo: a coleta diz "nenhum; só jogos novos no fim
  da temporada").

## Grupos
- **AS20: idn-1, kuw-1, irq-1, vie-1, cam-1** (os ids de abertos_AS20.csv). Base da regressão: o commit que a 1ª revisão viu
  (docs/revisao/<slug>.md: idn e025d6539, kuw 38c81fa11, irq 163fa383c, vie 3b733cb9c, cam 8cc9b2b6f). Em especial os altos
  (rebaixados de IDN1-001 a 006, KUW1-001 e 002, IRQ1-001, VIE1-004, CAM1-001 e 002) e as decisões D-287, D-289, D-290.
  **Perguntas da coleta ao Guilherme deste grupo:** vie-1 1987 grupos A e C (as tabelas impressas da VFF não fecham: A) D-287
  assim mesmo; B) Wikipédia com nota; ela recomenda B): confira e escreva em decisoes_AS20.md com a sua recomendação.
- **AS21: sgp-1, oma-1, jor-1, bhr-1, tkm-1** (abertos_AS21.csv). Base: o commit da 1ª revisão (sgp 825d66321, oma db3f88213,
  jor 99cf6ae9f; bhr-1 e tkm-1: ache em docs/revisao/bhr-1.md e tkm-1.md ou no git log do pacote até 30/12 de manhã). Em especial
  D-285, D-286, D-288 e os altos de rebaixamento. **Perguntas deste grupo:** sgp-1 1996 o 3º (A) soma das séries, D-32, Balestier
  Khalsa; B) só a última série, Tanjong Pagar; ela recomenda A); e "para a revisão olhar": jor-1 2004/05 artilheiro Ala'a Ibrahim 14;
  kuw-1 KUW1-011 Faraj Laheeb com uma fonte só; bhr-1 BHR1-005 (Wikipédia en e ar valem como duas fontes?). Escreva em
  decisoes_AS21.md o que for do Guilherme.
- **AS22: as ligas da Ásia que estão no site e o bloco de regras comuns** (aus-1, irn-1, jpn-1, kor-1, ksa-1, mas-1, qat-1, tha-1,
  uae-1, uzb-1 e a chn-1, que espera; os ids de abertos_AS22.csv: os RC5 e AUS1/UZB1 da Ásia). Base: o que está no site (o commit
  de cada liga no painel: veja docs/revisao/pedidos-painel.md e o último commit do agente 1 que a carregou) e o commit que a revisão
  viu por último. As partes 1 e 2 (8e065d36, 4b1c85b8: D-247 no parte2.py, D-246, D-228 lotes 4-7, a ordem D-263) mudaram alguma
  dessas ligas? Toda mudança com id ou decisão; nenhum campeão ou vice; a chn-1 (RC5-301, D-249 e o 01042c98d): pode subir?
  **Perguntas deste grupo:** uae-1 2003/04 o vice (A) Shabab Al-Ahli pela tabela do grupo do título, D-74; B) fica o Al-Shabab;
  ela recomenda A) e chn-1 1961 (A) os 19 dos torneios de cidade pela D-263; B) só os 9 do grupo final com nota; ela recomenda
  B); e "para a revisão olhar": chn-1 1977 os 4 times de juventude rebaixados; irn-1 Anis (RSSSF) ou Enes Mešanović (Wikipédia en);
  as grafias entre temporadas (ksa 7, uae 2). Escreva em decisoes_AS22.md o que for do Guilherme.

## Resposta final (curta, em português)
Por liga: ids corrigidos/abertos/nao-e-erro/sem-prova (os altos um a um); campeões, vices, terceiros e rebaixados que mudaram e
com que autorização; regressões; achados novos por gravidade; as perguntas com a recomendação; pode subir (lote 1) ou ser
recarregada (as do site) pelo commit de agora? Caminhos dos CSVs. No fim, apague SCRATCH/RC6/<G>/.
