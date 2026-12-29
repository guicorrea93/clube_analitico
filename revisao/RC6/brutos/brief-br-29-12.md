# Reconferência Brasil (29/12/2026): consertos da D-254 (6121ddd97) e os lotes 1 a 4 (af0111b3c, 4bb9cb44b, bcd14e27b, a87cfb670)

Leia e siga à RISCA o arquivo C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\revisao\RC5\brief-reconf5.md, com
<G> = o grupo da sua tarefa, MAS com estas trocas (hoje é 29/12/2026). Faça o trabalho VOCÊ MESMO, sem lançar subagentes. Use
nomes de arquivo temporário próprios (nunca x.txt em C:\tmp ou no Temp).

- SCRATCH = C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad
- Pastas: entrada SCRATCH/RC6/abertos_<G>.csv; saídas SCRATCH/RC6/reconf_<G>.csv e SCRATCH/RC6/novos_<G>.csv (ids provisórios
  <G>-N01...); scripts e saídas pequenas em projeto/revisao/RC6/<G>/ (crie; NUNCA crie uma pasta "projeto" dentro do
  repositório: "projeto" = C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico); páginas baixadas em
  projeto/data/cache/revisao/RC6/<G>/ (reaproveite antes o cache das revisões: data/cache/revisao/<PREFIXO>/, revisao/<PREFIXO>/,
  revisao/RC6/BR6..BR10/ e os json do Futebol Nacional e da Bola n@ Área em revisao/BRA, BRB, BRC). DISCO quase cheio: não crie
  bancos de teste; no fim, apague SCRATCH/RC6/<G>/, deixando só os 2 CSVs.
- **Revise o pacote NO COMMIT** de agora (`git log -1 --format=%h origin/main -- data/coleta/<slug>/pacote`;
  `git show <commit>:data/coleta/<slug>/pacote/<arquivo>.csv`), não o disco: a coleta pode ter mudanças sem commit.
- O que a coleta diz ter feito: 6121ddd97 (29/12, os consertos que estão no ar, D-254: RC5-269 SC 1931 vice Caxias-SC; RC5-270
  punicoes.das_tabelas, o ajuste da classificação geral só com desconto ou bônus escrito na página, saem SP 2008, RS 2008, MG
  2021, GO 1971, BA 1951 e 1965, PE 1986, PR 1972, 1986 e 1988, GO 2007, AM 1977, 2009 e 2010, AL 2004, GO 1973, MG 2008, RN 1950 e
  1990, RS 2021; RC5-273 PA 2012; RC5-241 Série C 1992 final em 13/06) e os lotes do parecer de 23/12: af0111b3c (RN, PB, MA e o
  ano_fim das edições de todos os estaduais), 4bb9cb44b (SE, DF, MS e RC5-283 a 292), bcd14e27b (RR, RO, PI e RC5-257, 258,
  267), a87cfb670 (AC, ES, TO, AP e RC5-261 a 266, 268). Decisões aplicadas que ela diz: D-177, D-179, D-183, D-184, D-186, D-188,
  D-189, D-190, D-194 (D-191 e D-193 não mudam nada). Detalhe por id: as seções do fim de docs/coleta/pedidos.md (uma por lote;
  a última "Recado da revisão de 26/12 (2º, D-254)"). O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, seções "Agente
  2, coleta Brasil (26/12)" e "(26/12, 2)". Decisões: docs/revisao/decisoes-guilherme.md (D-01 a D-255; regras comuns D-07,
  D-15, D-75, D-228, D-245, D-246, D-247).
- Ela diz que deixou para o próximo bloco (confira só se o motivo é verdadeiro; não é regressão): RC5-242 a 244, 254 a 256,
  259, 271, 260, 272, 274 a 282, 293 a 297, D-245 a D-247, D-187, D-192, a cidade do Paraíso, RC5-014 e o rótulo das tabelas
  repetidas.
- Regressão (parte B): compare o pacote do commit com o que ESTÁ NO SITE, o de dfd9b513 (`git show dfd9b513:data/coleta/<slug>/pacote/<arquivo>.csv`).
  Toda mudança tem de ser explicada por um id, uma decisão ou pelo recado. Atenção: campeões, vices, pódios e rebaixados que
  mudaram (cada um com id ou decisão: liste todos); jogos que entraram ou saíram; punições (ajuste_pontos com a nota da página:
  depois do RC5-270, sobrou alguma falsa? alguma verdadeira sumiu?); datas (D-228, D-245, D-246); ano_fim das edições (af0111b3c:
  é o ano do último jogo? edição de um ano só ficou com ano_fim diferente por quê?); nenhum jogo certo sumido e nenhum clube com
  2 jogos no mesmo dia novo; partida_id que mudaram de jogo.
- O banco e o site: TODAS estas ligas estão no site pelo dfd9b513 (5a862453). No fim, diga por liga se pode ser recarregada pelo
  commit (só altos abertos e regressões impedem).
- Termine com a resposta final curta pedida no brief (por liga: corrigidos/abertos/nao-e-erro, decisões aplicadas, vices e
  campeões mudados, regressões, achados novos por gravidade, pode recarregar?).
