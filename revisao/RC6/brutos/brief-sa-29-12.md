# América do Sul (29/12/2026): reconferência do parecer de 23/12 (partes 1 a 4: 8c115538, e9465198, 9b13dd49, c91955e2)

Você é revisor do projeto Clube Analítico (tudo em português). Hoje é 29/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar
subagentes.

- Projeto ("projeto"): C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico. NUNCA crie uma pasta "projeto" dentro do
  repositório, nem C:\c\...: use caminhos absolutos do Windows.
- SCRATCH = C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad
- Você NÃO corrige nada e NÃO usa git para escrever (só log/show/diff). Outros agentes trabalham na mesma pasta: nunca mude
  de ramo nem mexa em arquivo que não seja seu. O db/futebol.db é só leitura. DISCO quase cheio: nada de bancos de teste.
  Temporários com nomes únicos, nunca x.txt em C:\tmp ou Temp.
- Siga o roteiro projeto/revisao/RC5/brief-reconf5.md (formato das saídas, gravidades, notas), com: entrada
  SCRATCH/RC6/abertos_<G>.csv; saídas SCRATCH/RC6/reconf_<G>.csv e SCRATCH/RC6/novos_<G>.csv (ids provisórios <G>-N01...).
  Scripts e saídas que valem guardar: projeto/revisao/RC6/<G>/. Cache: reaproveite antes data/cache/revisao/<PREFIXO>/ e
  revisao/<PREFIXO>/ da 1ª revisão (CHI2, CHI3, PER2, PER3, VEN2, VEN3, ECU3, COL3, BOL2, BOL3, PAR2, PAR3, URU3, ARG3...) e
  revisao/RC6/SA3..SA6/; o novo vai em data/cache/revisao/RC6/<G>/.
- **Revise o pacote NO COMMIT** de agora (`git log -1 --format=%h origin/main -- data/coleta/<slug>/pacote`;
  `git show <commit>:data/coleta/<slug>/pacote/<arquivo>.csv`), não o disco. **Base da regressão: 06582ab0** (o pacote que a
  revisão de 23/12 viu; `git show 06582ab0:data/coleta/<slug>/pacote/<arquivo>.csv`). Para as que estão no site (LIBERADAS em
  gerar_dashboard_v2.py: arg-1, arg-2, arg-copa, bol-1, chi-1, chi-copa, col-1, col-2, col-copa, ecu-1, ecu-2, ecu-copa, par-1,
  par-copa, per-1, uru-1, uru-2, uru-copa, ven-1, ven-copa), compare também com o site
  (https://clubeanalitico.pages.dev/dados/<slug>.js): campeão, vice e o que mudou.
- O que a coleta diz ter feito: docs/coleta/pedidos-sulamerica.md, seções "Recado — parecer de 23/12, parte 1" a "parte 4" e
  "Perguntas ao Guilherme" (25 e 26/12). O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md (seções da América do Sul de
  23/12 e 16/12). Relatórios da 1ª revisão: docs/revisao/<slug>.md.
- Decisões: docs/revisao/decisoes-guilherme.md (D-01 a D-256): em especial D-195 a D-209 (América do Sul, 23/12), D-145, D-146,
  D-02, D-07, D-15, D-29 a, D-31, D-59, D-74, D-75, D-228 (intervalo = sem data com "data entre ..."), D-245, D-246, D-247.
  A coleta diz que vários vices mudaram com o ok do Guilherme (perguntas de 25/12 e 26/12 no pedidos-sulamerica.md): para
  cada vice ou campeão que mudou, ache o id, a decisão ou a pergunta aprovada; se não houver, registre como achado ALTO.
- Fontes: use fontes diferentes das da coleta (Wikipédia es/en, RSSSF, sites das federações, imprensa, ogol, transfermarkt,
  Soccerway). Bloqueiam (403, não tente): worldfootball, weltfussball, livefutbol, fbref, kicker, fussballdaten, zerozero.
  1 pedido a cada 2 s, User-Agent "clube-analitico-revisao/1.0 (uso pessoal)", 429 = espere 45 s.

## O que fazer
1. Cada id do abertos_<G>.csv: corrigido, aberto ou nao-e-erro, com a prova. Os ALTOS primeiro. Os "não feitos" e "não é
   erro" da coleta: confira se o motivo é verdadeiro (até 10 minutos de 3ª fonte por id).
2. Regressão contra 06582ab0: toda mudança tem de ser explicada por um id, uma decisão, uma pergunta aprovada ou pelo recado.
   Nenhum campeão, vice, pódio, rebaixado ou acesso pode mudar sem isso; nenhum jogo certo pode sumir; nenhum jogo com data
   simples na página pode perder a data (D-228: 2.694 jogos ficaram sem data; confira numa amostra de cada liga que estão sob
   um intervalo na página; atenção: "[May 20-27]" sobre uma linha de ida e volta são as duas datas); liste os partida_id que
   mudaram de jogo e clubes com 2 jogos no mesmo dia novos.
3. Diga, por competição, se pode subir (as que não estão no site) ou ser recarregada (as que estão) pelo commit: só altos
   abertos e regressões impedem.

## Grupos
- **SA7, Chile:** chi-1, chi-2, chi-3, chi-copa, chi-copa-liga, chi-supercopa (48 ids, 14 altos). Onde olhar: a ordem nova da
  chi-3 em 1994-1998 e 2003; os 6 jogos de playoff da chi-2 que voltaram; CHI2-025 (3 datas com o ano errado na página).
- **SA8, Peru:** per-1, per-2, per-3, per-copa-liga, per-copa-bicentenario, per-supercopa, per-torneo-inca (43 ids, 8 altos).
  Onde olhar: os 16 de 17 jogos de ida e volta da per-1; per-1 1996 (Cienciano x Melgar, Sporting Cristal x La Loretana).
- **SA9, Venezuela:** ven-1, ven-2, ven-3, ven-copa, ven-supercopa (41 ids, 8 altos). Onde olhar: VEN2-002 em parte (2026,
  faltam 4 jogos do CS Marítimo: o motivo é verdadeiro?); a ven-2 de 2024 a 2026; "Falcón FC (Venezuela)" campeão em 1979 e
  1980; os rebaixados da ven-3 em 2016 (16) e 2017 (8).
- **SA10, Bolívia e Paraguai:** bol-1, bol-2, bol-3, bol-copa-liga, bol-torneo-play-off, par-1, par-2, par-3, par-copa,
  par-supercopa (49 ids, 2 altos). Onde olhar: os 22 mandos trocados da bol-2 2026; PAR3-002 (não é erro?); BOL2-011; BOL3-006.
- **SA11, Equador e Colômbia:** ecu-1, ecu-2, ecu-3, ecu-copa, ecu-supercopa, col-1, col-2, col-3, col-copa, col-supercopa (46
  ids, 5 altos). Onde olhar: as 232 datas da col-2 2011 tiradas da coluna "Día"; CO-015 (Medellín 2-2 Tolima pelo El
  Comercio); COL3-011; ECU2-006 em parte; os homônimos da ecu-3 (ECU3-002).
- **SA12, Uruguai e Argentina:** uru-1, uru-2, uru-3, uru-copa, uru-supercopa, arg-1, arg-2, arg-3, arg-copa, arg-copa-liga,
  arg-copa-superliga (competição NOVA, D-195: a parte de 2019 e 2020 que estava na arg-copa-liga: confira que nada se perdeu
  nem ficou nas duas), arg-copa-campeonato, arg-supercopa, arg-supercopa-internacional, arg-trofeo-campeones (43 ids, 5 altos).
  Onde olhar: os 33 campeões e vices da uru-3 (cada um contra 2ª fonte); uru-2 1998 Frontera Rivera; ARG2-012 (os 27 placares
  sem 3ª fonte; as 52 datas do site do Almagro e da ESPN); arg-2 1963 vice Sarmiento (pelo saldo do desempate seria o Unión:
  diga qual a fonte manda e se é caso de pergunta ao Guilherme); QU-005, o critério da coleta para jogo suspenso e completado
  depois (data do início e a nota "suspenso em ... e completado em ...", 171 jogos na arg-1, arg-2 e arg-3): confira numa
  amostra e diga se o critério é bom; se for escolha do Guilherme, escreva a pergunta em SCRATCH/RC6/decisoes_SA12.md
  ("### SA12-D1 título", Hoje, Opções A/B, Prova com URL, Recomendação, Ids).
- Perguntas ao Guilherme em qualquer grupo: SCRATCH/RC6/decisoes_<G>.md, no mesmo formato, só o que for escolha dele.

## Resposta final (curta, em português)
Por competição: ids corrigidos/abertos/nao-e-erro (os altos um a um); vices e campeões que mudaram e com que autorização;
regressões; achados novos por gravidade (os altos com uma linha cada); pode subir ou recarregar pelo commit? Caminhos dos
CSVs. No fim, apague SCRATCH/RC6/<G>/ (deixe só os CSVs e o arquivo de decisões).
