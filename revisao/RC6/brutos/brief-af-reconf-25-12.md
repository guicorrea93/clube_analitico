# Reconferência África (25/12/2026): consertos das revisões de 16/12 e a D-228

Leia e siga à RISCA o arquivo C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\revisao\RC5\brief-reconf5.md, com
<G> = o grupo da sua tarefa, MAS com estas trocas (o brief foi escrito para 10/12; hoje é 25/12/2026). Faça o trabalho VOCÊ
MESMO, sem lançar subagentes.

- SCRATCH = C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad
- Pastas: SCRATCH/RC6/ no lugar de SCRATCH/RC5/ (entrada SCRATCH/RC6/abertos_<G>.csv; saídas SCRATCH/RC6/reconf_<G>.csv e
  SCRATCH/RC6/novos_<G>.csv); scripts e saídas pequenas em projeto/revisao/RC6/<G>/ (crie; NUNCA crie uma pasta "projeto" dentro do
  repositório, nem C:\c\...: "projeto" = C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico); páginas baixadas em
  projeto/data/cache/revisao/RC6/<G>/ (reaproveite antes o cache das revisões anteriores em data/cache/revisao/<PREFIXO>/ e
  data/cache/revisao/RC6/AF3, AF4). Não altere revisao/RC5/. DISCO quase cheio: não crie bancos de teste; no fim, apague
  SCRATCH/RC6/<G>/, deixando só os 2 CSVs.
- O que a coleta diz ter feito: e7c6e094 (24/12: os achados da revisão em 13 ligas, vit_m e leitor de tabela), ccb16f58 (sugestões
  dos agentes ao leitor comum, 39 ligas regeradas: mudam datas, rodadas e a ordem dos eliminados; "nenhum campeão, rebaixado ou
  tabela publicada mudou"; o vice só no ken-1 1997 e 2000), 0f66d140 (3ª fonte: CIV1-013, MTN1-011, CMR1-004, SEN1-017, CAS do
  Sudão) e 541ed9fe (D-228 nas ligas: 5.436 jogos com "data entre ...", 5.143 sem data e 293 com o dia do ogol ou do Soccerway
  dentro do intervalo). Detalhe: as duas últimas seções do docs/coleta/pedidos-africa.md (25/12) e a de e7c6e094 (24/12). O que
  ela recebeu: os recados e adendos da África de 16/12 em docs/revisao/recado-rc6-2026-12-15.md e os relatórios
  docs/revisao/<slug>.md. Decisões: docs/revisao/decisoes-guilherme.md (D-01 a D-229; as da África: D-96 a D-108, D-109 a D-157
  conforme a liga). Não feitos (CIV1-013 em parte, MTN1-011 em parte, SEN1-017, SDN1-001) e não-é-erro (CGO1-017, BOT1-017,
  MTN1-019, MTN1-022, CMR1-004): confira se o motivo ou a decisão citada é verdadeiro (até 10 minutos de 3ª fonte por id).
  ATENÇÃO à D-228: os 293 jogos com "o dia do ogol ou do Soccerway dentro do intervalo" saem da regra (a D-228 diz sem data):
  registre quantos e onde, e se a outra fonte é de fato independente e dá aquele jogo naquele dia.
- Regressão (parte B): compare o pacote atual com o da 1ª revisão de 16/12 (`git log --until=2026-12-16T23:59 -1 --format=%h --
  data/coleta/<slug>/pacote`; ex.: civ-1 1127f788c, lby-1 cc1fde253, cgo-1 d85d18d2a, zam-1 882db7c46, gui-1 529901ab5, bot-1
  1b976e589, mtn-1 eed56045a, sen-1 ecd6e9c8e): `git show <commit>:data/coleta/<slug>/pacote/<arquivo>.csv`. Toda mudança tem de ser
  explicada por um id, uma decisão ou pelo recado. Atenção: campeão, vice, rebaixados e tabelas que mudaram; datas e rodadas do
  ccb16f58 e da D-228 (amostra grande na página); ordem dos eliminados (D-02).
- O banco e o site: civ-1 e lby-1 estão NO AR com altos (publicadas em 16/12). Veja a LIBERADAS em gerar_dashboard_v2.py e
  `git log --oneline -3 -- painel/dados/<slug>.js`. Para corrigido ainda não recarregado, termine com "banco/site: falta recarga";
  para os altos, "no ar: sim|não". No fim, diga se a liga pode ser recarregada (sem alto aberto).
- Termine com a resposta final curta pedida no brief.
