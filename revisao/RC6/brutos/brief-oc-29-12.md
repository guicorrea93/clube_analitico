# Oceania (29/12/2026): reconferência do parecer de 26/12 (22231585 parte 1, 16520fc9 parte 2)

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
  Scripts e saídas que valem guardar: projeto/revisao/RC6/<G>/. Cache: reaproveite antes revisao/RC6/OC8/, OC9/ e
  data/cache/revisao/ (FTF, RSSSF, Wikipédia já baixadas); o novo vai em data/cache/revisao/RC6/<G>/.
- **Revise o pacote NO COMMIT** de agora (`git log -1 --format=%h origin/main -- data/coleta/<slug>/pacote`; tah-2 em
  222315857, as outras em 16520fc98), não o disco. **Base da regressão = o que está no site**: tah-1, tah-2, tah-copa e nzl-1
  em 6f89ec133; nzl-2, nzl-copa, tga-1, fij-1, cok-1, ncl-1 em fcad2ea49; fij-copa e sam-1 em 66d93b539; ncl-copa em
  ea6b1c5a1; sol-1 e png-1 em fe0dc4e07 (`git show <commit>:data/coleta/<slug>/pacote/<arquivo>.csv`).
- O que a coleta diz ter feito: docs/coleta/pedidos-oceania.md, seções "Revisão de 26/12, parte 1" e "parte 2" (no fim). O
  que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, seções "Agente Oceania (26/12)" (fcad2ea4) e "Agente Oceania (26/12):
  reconferência dos ajustes de 6f89ec13". Provas da revisão anterior: revisao/RC6/OC8/ e OC9/.
- Decisões: docs/revisao/decisoes-guilherme.md (D-01 a D-256); em especial D-75, D-228 (intervalo = sem data com "data
  entre ..."), D-245 (dia de fonte independente dentro do intervalo fica, com nota), D-246 (dia "?" = "data incerta").
- Fontes: FTF (tps.ftf.pf), RSSSF, Wikipédia, Ultimate NZ Soccer, ogol. 1 pedido a cada 2 s, User-Agent
  "clube-analitico-revisao/1.0 (uso pessoal)".

## O que fazer
1. Cada id do abertos_<G>.csv: corrigido, aberto ou nao-e-erro, com a prova.
2. Regressão contra a base: toda mudança tem de ser explicada por um id, uma decisão ou pelo recado. Nenhum campeão, vice,
   pódio, rebaixado ou número de jogos pode mudar sem motivo; nenhum jogo com data simples pode perder a data; liste os
   partida_id que mudaram de jogo.
3. Diga, por liga, se pode ser recarregada pelo commit (só altos e regressões impedem).

## Grupos
- **OC10 (parte 1, 22231585): tah-1, tah-2, tah-copa e nzl-1.** Os 10 ids (RC5-245 a 253, NZL1-004). Confira: o casar() novo
  (com mando trocado só até 3 dias; o Manu-Ura 0-8 Mira de 21/09/2024 sem autores; o Mira 8-0 Manu-Ura de 21/12 com os da
  página 17524); os 7 jogos com "-1" sem autores; a 2ª conferência pelo resumo da página (10.477 gols); os acréscimos
  (tah-1 78, tah-2 21, tah-copa 17; acima de 20 só o minuto); os nomes; os 93 jogos novos com autores; os 7 mandos e 11 datas
  da tah-1 e os 2 mandos da tah-copa pela FTF (com a RSSSF na observação); a soma dos autores = placar em todo jogo; os
  totais (tah-1 4.884, tah-2 4.411, tah-copa 967); RC5-252 (o motivo novo de 1996/97 e de 2026 é verdadeiro?).
- **OC11 (parte 2, 16520fc9): as datas nas 15 ligas** (nzl-1, nzl-2, nzl-copa, tga-1, fij-1, fij-copa, cok-1, tah-1, tah-2,
  tah-copa, ncl-1, ncl-copa, sam-1, sol-1, png-1; e asa-1, van-1, van-2 com pacote igual: confirme). Os 8 ids (RC5-209, 210,
  224, 225, 226 e os não feitos NZL2-009, NZLC-005, FIJC-002: só se o motivo é verdadeiro). Confira, numa amostra grande de
  cada liga, contra a página: o intervalo de 3 dias ou mais e o que atravessa o mês; "Round 7? [Mar 25, 26]"; os 62 jogos das
  ligas, os 8 de 2007 e os 32 de 2008 da nzl-copa; o "[Nov 18,19]" que não perde o 2º dia; a data do ogol só dentro do
  intervalo (cok-1 2018, sol-1 2019/20); os 162 jogos da Wikipédia na nzl-copa (quando a RSSSF dá o dia, o dia dela); a
  nzl-2 2001-0219 de volta (rodada 14, rsssf:nz01:1428); as notas na ncl-copa (37), fij-copa (25), tah-copa (13). E que
  NENHUM jogo com data simples na página perdeu a data.

## Resposta final (curta, em português)
Por liga: ids corrigidos/abertos/nao-e-erro; regressões; achados novos por gravidade (os altos com uma linha cada); se pode
ser recarregada pelo commit. Caminhos dos CSVs. No fim, apague SCRATCH/RC6/<G>/ (deixe só os CSVs).
