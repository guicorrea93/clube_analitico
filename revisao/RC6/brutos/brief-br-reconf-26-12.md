# Reconferência Brasil (26/12/2026): parecer de 23/12 (partes 1 a 8 e os 17 altos)

Leia e siga à RISCA o arquivo C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\revisao\RC5\brief-reconf5.md, com
<G> = o grupo da sua tarefa, MAS com estas trocas (o brief foi escrito para 10/12; hoje é 26/12/2026). Faça o trabalho VOCÊ
MESMO, sem lançar subagentes. Use nomes de arquivo temporário próprios (nunca x.txt em C:\tmp ou no Temp).

- SCRATCH = C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad
- Pastas: SCRATCH/RC6/ no lugar de SCRATCH/RC5/ (entrada SCRATCH/RC6/abertos_<G>.csv; saídas SCRATCH/RC6/reconf_<G>.csv e
  SCRATCH/RC6/novos_<G>.csv); scripts e saídas pequenas em projeto/revisao/RC6/<G>/ (crie; NUNCA crie uma pasta "projeto" dentro do
  repositório, nem C:\c\...: "projeto" = C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico); páginas baixadas em
  projeto/data/cache/revisao/RC6/<G>/ (reaproveite antes o cache das revisões: data/cache/revisao/<PREFIXO>/ e revisao/<PREFIXO>/,
  com os json do Futebol Nacional e da Bola n@ Área). Não altere revisao/RC5/. DISCO quase cheio: não crie bancos de teste; no
  fim, apague SCRATCH/RC6/<G>/, deixando só os 2 CSVs.
- O que a coleta diz ter feito: o parecer de 23/12 (docs/revisao/recado-rc6-2026-12-15.md, seção "Agente 2, coleta Brasil
  (23/12)") em 8 partes de código comum (09984b23 parte 1: linhas não lidas, pênaltis e prorrogação; 7074a002 item 2:
  rebaixados pelo texto da página; 4ae9a3fa item 3: punições e bônus; d8d84365 item 5: datas; 3f5782ec parte 5: junção com o
  ogol; f416554f parte 6: fases e classificação; b1516f86 parte 7: vice; e9559478 parte 8: outros e a D-228) e os 17 altos
  (dfd9b513). Detalhe: seções no fim de docs/coleta/pedidos.md ("parte 1" a "parte 8" e "os 17 altos"). Decisões: D-176 a D-194
  (23/12) e as regras comuns D-228 (intervalo = sem data), D-245 (dia de fonte independente dentro do intervalo fica, com nota),
  D-246 (dia "?" fica, com a nota "data incerta"), D-247 (D-02 com grupos de tamanhos diferentes: pontos por jogo), em
  docs/revisao/decisoes-guilherme.md (D-01 a D-247).
- VICES MUDADOS que a coleta pede para o Guilherme confirmar (confira cada um: a regra e a fonte): título dividido sem vice
  (D-07; RC5-005/006, BRSE1-003): SE 1982 (sai o Confiança), CE 1992 (sai o Guarani de Juazeiro), PR 1980 (sai o Londrina); pela
  página: MA 1980 Maranhão (BRMA1-001), MA 1927 Sampaio Corrêa e 1928 Luso Brasileiro (BRMA1-007), RN 2002 Coríntians
  (BRRN1-001). Diga, para cada um, se está certo pela fonte e pela regra já decidida.
- Regressão (parte B): compare o pacote atual com o da revisão de 23/12 (`git show cbd8bd23:data/coleta/<slug>/pacote/<arquivo>.csv`).
  Toda mudança tem de ser explicada por um id, uma decisão ou pelo recado. Atenção: campeões, vices, pódios e rebaixados que
  mudaram (cada um com id ou decisão); jogos que entraram ou saíram (as linhas não lidas, "W0-0", "WO x 0", "[X won]", "1-WO",
  pênaltis entre parênteses); punições (ajuste_pontos com a nota da página); datas (D-228, D-245, D-246); a junção com o ogol (jogos
  em dobro e datas trocadas); fases e a D-02; nenhum jogo certo sumido e nenhum clube com 2 jogos no mesmo dia novo.
- O banco e o site: os estaduais antigos, as Séries C e D, a Copa do Brasil e a A2 estão no site (veja a LIBERADAS em
  gerar_dashboard_v2.py); os 13 estaduais novos não. Veja `git log --oneline -3 -- painel/dados/<slug>.js`. Para corrigido ainda
  não recarregado, termine com "banco/site: falta recarga"; para os altos, "no ar: sim|não". No fim, diga quais podem ser
  recarregadas ou subir (sem alto aberto).
- Termine com a resposta final curta pedida no brief.
