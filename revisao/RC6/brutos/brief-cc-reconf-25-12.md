# Reconferência CONCACAF (25/12/2026): parecer de 24/12 (1ª revisão das 21 ligas e RC5-153 a RC5-161)

Leia e siga à RISCA o arquivo C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\revisao\RC5\brief-reconf5.md, com
<G> = o grupo da sua tarefa, MAS com estas trocas (o brief foi escrito para 10/12; hoje é 25/12/2026). Faça o trabalho VOCÊ
MESMO, sem lançar subagentes.

- SCRATCH = C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad
- Pastas: SCRATCH/RC6/ no lugar de SCRATCH/RC5/ (entrada SCRATCH/RC6/abertos_<G>.csv; saídas SCRATCH/RC6/reconf_<G>.csv e
  SCRATCH/RC6/novos_<G>.csv); scripts e saídas pequenas em projeto/revisao/RC6/<G>/ (crie; NUNCA crie uma pasta chamada
  "projeto" dentro do repositório, nem pastas como C:\c\...: "projeto" é a raiz C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico);
  páginas baixadas em projeto/data/cache/revisao/RC6/<G>/ (reaproveite antes o cache da 1ª revisão em data/cache/revisao/<PREFIXO>/).
  Não altere arquivos de revisao/RC5/.
- DISCO quase cheio: não crie bancos de teste (o testar_carga já foi rodado pela coleta; se precisar, passe uma pasta SUA no
  SCRATCH e apague o banco na hora); no fim, apague SCRATCH/RC6/<G>/ (prints, rascunhos), deixando só os 2 CSVs de saída.
- O que a coleta diz ter feito: commits cfdf9236 (código comum de coleta/comum-concacaf/, as decisões D-210 a D-226, os altos
  por liga e os ids RC5-153 a RC5-161) e 8f156ec4 (recado em dia). O recado com TODOS os ids (feito / não feito / não é erro,
  com o motivo) está no fim de docs/coleta/pedidos-concacaf.md, seção "Parecer da revisão de 24/12 (1ª revisão das 21 ligas e
  reconferência de 56be6d25) — 24/12/2026"; a seção 4 dele lista o que conferir com atenção. O recado que ela recebeu:
  docs/revisao/recado-rc6-2026-12-15.md, seção "Agente CONCACAF (24/12)". Decisões: docs/revisao/decisoes-guilherme.md
  (D-01 a D-227; as da CONCACAF de 24/12 são D-210 a D-226). Ids que a coleta deixa abertos de propósito (do agente 1, sem
  fonte, sem 3ª fonte): confira só se o motivo é verdadeiro (até 10 minutos de 3ª fonte por id).
- Regressão (parte B): compare o pacote atual com o da 1ª revisão (o pacote no commit 78959d9d:
  `git show 78959d9d:data/coleta/<slug>/pacote/<arquivo>.csv`). Toda mudança tem de ser explicada por um id, uma decisão ou
  pelo recado. Atenção às mudanças do código comum (rebaixados: 1.258 -> 1.408 nas 41 ligas; jogos +320; "drw" como empate
  sem placar; "awd" sem placar e "loss to both"; datas com intervalo, "[Oct]", "ppd to", "not played"; artilheiros pela
  contagem saíram; rebaixado sem posição no fim da classificação, sem números, D-38/D-134): confira por amostra que cada
  rebaixado novo está na página, que nenhum rebaixado certo sumiu, e que nenhum campeão mudou.
- O banco e o site: só a nca-1, a dom-1, a guy-1, a pur-1 e as outras 1ªs antigas estão (ou estiveram) no site; a nca-1 saiu da
  LIBERADAS em 24/12. Veja com `git log --oneline -3 -- painel/dados/<slug>.js` se houve recarga depois de cfdf9236. Para
  corrigido ainda não recarregado, termine com "banco/site: falta recarga"; para os altos, "no ar: sim|não".
- Termine com a resposta final curta pedida no brief.
