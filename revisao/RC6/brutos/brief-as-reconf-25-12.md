# Reconferência Ásia (25/12/2026): consertos das 1ªs revisões de 16/12 (tha-1, mas-1, aus-1, uzb-1, chn-1, irn-1)

Leia e siga à RISCA o arquivo C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\revisao\RC5\brief-reconf5.md, com
<G> = o grupo da sua tarefa, MAS com estas trocas (o brief foi escrito para 10/12; hoje é 25/12/2026). Faça o trabalho VOCÊ
MESMO, sem lançar subagentes.

- SCRATCH = C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad
- Pastas: SCRATCH/RC6/ no lugar de SCRATCH/RC5/ (entrada SCRATCH/RC6/abertos_<G>.csv; saídas SCRATCH/RC6/reconf_<G>.csv e
  SCRATCH/RC6/novos_<G>.csv); scripts e saídas pequenas em projeto/revisao/RC6/<G>/ (crie; NUNCA crie uma pasta "projeto" dentro do
  repositório, nem C:\c\...: "projeto" = C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico); páginas baixadas em
  projeto/data/cache/revisao/RC6/<G>/ (reaproveite antes o cache da 1ª revisão em data/cache/revisao/<PREFIXO>/: THA1, MAS1, AUS1,
  UZB1, CHN1). Não altere revisao/RC5/. DISCO quase cheio: não crie bancos de teste; no fim, apague SCRATCH/RC6/<G>/, deixando só
  os 2 CSVs.
- O que a coleta diz ter feito: as correções das 1ªs revisões de 16/12 (commits a6e699ee tha-1, 8cf6ba8c mas-1, d7fa6843 aus-1,
  3feee63a uzb-1, abc0ee78 chn-1, todos de 24/12) e os consertos de 25/12 (03959f53 uzb-1 e e6a333ca aus-1: D-228; d008a76e tha-1:
  THA1-007, 017, 018, 021; docs b6413386). Detalhe: seção "Consertos da revisão — 25/12/2026" no fim de docs/coleta/pedidos-asia.md
  e as seções das correções de 24/12 logo antes. O que ela recebeu: as 1ªs revisões de 16/12 (docs/revisao/<slug>.md) e as
  decisões de docs/revisao/decisoes-guilherme.md (D-01 a D-229; da Ásia de 16/12: veja as seções "Decisões novas (16/12/2026...)").
  A coleta dá como "não é erro" vários ids porque "a própria revisão escreveu certo": confira, na nota de cada um, se é isso
  mesmo. Ids não feitos (MAS1-018, MAS1-022 em parte, AUS1-004 em parte, AUS1-018 em parte, UZB1-016, UZB1-017, THA1-021
  2025/26): confira só se o motivo é verdadeiro (até 10 minutos de 3ª fonte por id).
- Regressão (parte B): compare o pacote atual com o da 1ª revisão de 16/12 (commits: tha-1 68fa7a247, mas-1 f3bef587c, aus-1
  480d940d7, uzb-1 8f85e2e70, chn-1 eaf5088ad; para a irn-1 use `git log --until=2026-12-16T23:59 -1 -- data/coleta/irn-1/pacote`):
  `git show <commit>:data/coleta/<slug>/pacote/<arquivo>.csv`. Toda mudança tem de ser explicada por um id, uma decisão ou pelo
  recado. Atenção: campeões e vices que mudaram (THA1-001 Air Force United x Uthai Thani; MAS1-001/002; AUS1-001/002 pela D-02 e
  D-74; CHN1-001 com as punições da CFA de 2026); os jogos sem data pela D-228 (uzb-1 215, aus-1 161): que a página dá mesmo só o
  intervalo; nenhum rebaixado certo sumido.
- O banco e o site: tha-1, mas-1, aus-1, uzb-1 e chn-1 estão no site desde 16/12? Veja a LIBERADAS em gerar_dashboard_v2.py e
  `git log --oneline -3 -- painel/dados/<slug>.js`. Para corrigido ainda não recarregado, termine com "banco/site: falta recarga";
  para os altos, "no ar: sim|não".
- Termine com a resposta final curta pedida no brief.
