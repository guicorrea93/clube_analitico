# Ásia (26/12/2026): reconferência dos ajustes de fonte de 25-26/12 e 1ª revisão da qat-1 e da chn-1 de 1951 a 1993

Você é revisor do projeto Clube Analítico (tudo em português). Hoje é 26/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar
subagentes.

- Projeto ("projeto"): C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico. NUNCA crie uma pasta "projeto" dentro do
  repositório, nem C:\c\...: use caminhos absolutos do Windows.
- SCRATCH = C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad
- Você NÃO corrige nada e NÃO usa git para escrever (só log/show/diff). Outros agentes trabalham na mesma pasta: nunca mude
  de ramo nem mexa em arquivo que não seja seu. O db/futebol.db é só leitura. DISCO quase cheio: nada de bancos de teste
  (se usar coleta/comum/testar_carga.py, numa pasta sua no SCRATCH, e apague o banco na hora). Arquivos temporários com
  nomes únicos, nunca x.txt em C:\tmp ou Temp.
- **Revise o pacote NO COMMIT indicado** (`git show <commit>:data/coleta/<slug>/pacote/<arquivo>.csv`), não o disco: a coleta
  pode ter mudanças sem commit. Commits (o último de cada pacote no GitHub em 26/12, 14h):
  tha-1 442788e34, mas-1 68f1a4f59, aus-1 ad8f8620b, uzb-1 75e72a94e, chn-1 f4b32e486, irn-1 2792ee37b, jpn-1 5e73b3118,
  kor-1 92a877e96, ksa-1 a7661e6c0, uae-1 c7c6d4385, qat-1 084313d39.
- Base da regressão (o pacote antes dos ajustes de 25/12, o que a revisão de 25-26/12 conferiu):
  tha-1 d008a76e0, mas-1 8cf6ba8ce, aus-1 e6a333ca9, uzb-1 03959f53d, chn-1 994407802, irn-1 a8e11a97f, jpn-1 69852980b,
  kor-1 fd24e3485, ksa-1 e0afcd3af, uae-1 e0afcd3af.
- O que a coleta diz ter feito: docs/coleta/pedidos-asia.md, seções "Pendências de fonte, lote 1 — 25/12/2026", "Pendências de
  fonte, lote 2, e D-228 pela página — 25/12/2026" e "Parecer da revisão de 26/12 — 26/12/2026". Guia: coleta/comum-asia/
  COMECE-AQUI.md; fichas: coleta/comum-asia/documentacao/<slug>.md. Use como pista, nunca como prova.
- Decisões do Guilherme valem e não se reabrem sem prova nova: docs/revisao/decisoes-guilherme.md (D-01 a D-248; em especial
  D-02, D-07, D-29 a, D-31, D-59, D-74, D-75 artilheiro com 2 fontes, D-78/D-139 jogos de fonte nova que fecham a tabela,
  D-98, D-124, D-228 intervalo = sem data com "data entre ...", D-245 dia de fonte independente dentro do intervalo fica com
  nota, D-246 dia "?" fica com "data incerta", D-247 D-02 com grupos de tamanhos diferentes por pontos por jogo).
- Fontes: use fontes DIFERENTES das da coleta para conferir (Wikipédia en/da língua do país, sites das ligas e federações,
  Soccerway, transfermarkt, ogol, RSSSF, kooora/goalzz, imprensa). Bloqueiam (403, não tente): worldfootball, weltfussball,
  livefutbol, fbref, kicker, fussballdaten, zerozero. Downloads educados (1 pedido a cada 2 s, User-Agent
  "clube-analitico-revisao/1.0 (uso pessoal)", 429 = espere 45 s). Cache em projeto/data/cache/revisao/RC6/<G>/ (reaproveite
  antes data/cache/revisao/<PREFIXO>/ da 1ª revisão: THA1, MAS1, AUS1, UZB1, CHN1, IRN1, JPN1, KOR1, KSA1, UAE1...).
- Scripts e saídas pequenas que valem guardar: projeto/revisao/RC6/<G>/ (crie). Rascunhos: SCRATCH/RC6/<G>/ (apague no fim).

## Grupos de reconferência (AS6, AS7, AS8, AS9)

Siga o roteiro projeto/revisao/RC5/brief-reconf5.md (formato das saídas, gravidades, notas), com estas trocas:
SCRATCH/RC6/ no lugar de SCRATCH/RC5/; entrada SCRATCH/RC6/abertos_<G>.csv (pode vir só com o cabeçalho); saídas
SCRATCH/RC6/reconf_<G>.csv e SCRATCH/RC6/novos_<G>.csv (ids provisórios <G>-N01...; quem_corrige coleta-asia ou banco-painel).

1. Os ids do abertos_<G>.csv: corrigido, aberto ou nao-e-erro, com a prova (a coleta dá alguns como feitos na seção
   "Parecer da revisão de 26/12").
2. Os ajustes de fonte (o principal): para cada liga, compare o pacote do commit com a base. Toda mudança tem de ser explicada
   pelo recado, por um id ou por uma decisão. Confira por amostra grande, em fonte independente: jogos novos (fecham a tabela
   da fonte? datas, mandos, placares), autores novos (a soma por jogo bate com o placar? nomes com lixo? autor no clube
   certo? gol contra e pênalti), artilheiros novos (D-75: 2 fontes), cartões, estádio, público e hora (fuso certo?).
   Nenhum campeão, vice, pódio, rebaixado ou acesso pode ter mudado sem id ou decisão; nenhum jogo certo pode ter sumido;
   os ids dos jogos (partida_id) mudaram? Liste o que mudou de número de jogos e gols por edição.
3. A D-228, a D-245 e a D-246 aplicadas pela página: os jogos que ficaram sem data estão mesmo sob um intervalo na página? os
   com dia de outra fonte têm a nota? algum jogo com data simples perdeu a data?
4. Banco e site: a liga está no site (LIBERADAS em gerar_dashboard_v2.py; https://clubeanalitico.pages.dev/dados/<slug>.js)? Se
   está, o site é igual à base (nada carregado do disco)? Termine dizendo se a liga pode ser recarregada (ou subir) pelo
   commit indicado, ou o que impede (só altos e regressões impedem).

Tarefas:
- **AS6, chn-1:** os 1.148 jogos de 1951 a 1988 do zuqiuziliao.cn (cada quadro fecha com a tabela da RSSSF do ano? sem mando
  e sem data, é isso mesmo?), 1963, os 11.007 autores do transfermarkt e a D-228 nos torneios. E a **1ª revisão dos anos
  de 1951 a 1993** (nunca revisados) no padrão de projeto/revisao/rodada4/briefing-revisao-v4.md: campeões e vices contra 2ª
  fonte em todos os anos, classificações, rebaixados e acessos, clubes (identidade pela D-29 a; nomes de época; times
  regionais e do exército: Ba Yi, provinciais), edições abandonadas ou sem campeão (D-31), anos com dois torneios. Os
  achados desses anos vão no novos_AS6.csv. **Pergunta pendente do Guilherme:** o vice de 1953 (A: North East China vice e
  East China 3º, RSSSF e a lista en; B: East China vice, zuqiuziliao 1953a.htm): procure uma 3ª fonte e dê a recomendação
  no formato de decisão (SCRATCH/RC6/decisoes_AS6.md: "### AS6-D1 título", Hoje, Opções A/B, Prova com URL, Recomendação,
  Ids).
- **AS7, aus-1 e uzb-1:** aus-1 1984 com os 336 jogos da fase regular do ozfootball (fecham a tabela da RSSSF nos 24 clubes?
  os 14 ids da fase final de 1984), os autores, cartões, estádio, público e hora; os 10 ids do abertos_AS7.csv. uzb-1:
  autores 10.030 -> 16.264, 6.108 cartões, estádio, público, os 12 artilheiros novos (2003 Idiatullin e os outros: D-75).
  **Pergunta pendente do Guilherme:** a hora de 2018 a 2026 pelo pfl.uz (de UTC para UTC+5; cerca de 85% bate com a
  Wikipédia en; 48 horas de lançamento em 2020): confira e dê a recomendação em SCRATCH/RC6/decisoes_AS7.md.
- **AS8, tha-1, mas-1 e irn-1:** tha-1 10.167 autores do transfermarkt (2013 a 2025/26), o jogo novo de 2001/02 (Police Tero
  1-0 Bangkok Bank), estádio e público; mas-1 2011 e 2012 com os 364 jogos (matrizes en e ms, D-98), datas, autores e
  público, os 4 mandos do MAS1-018; irn-1 11.160 autores (transfermarkt até 2011/12 e ogol), 20 artilheiros; os 6 ids do
  abertos_AS8.csv.
- **AS9, jpn-1, kor-1, ksa-1 e uae-1** (todas no site): jpn-1 587 pênaltis e 307 gols contra da ESPN, os 25 empates de 1977 a
  1979 com o vencedor dos pênaltis deduzido; kor-1 autores de 24 jogos, artilheiros de 1984, 1993 e 1997, nomes em inglês;
  ksa-1 8.100 autores do transfermarkt, 14 artilheiros, as 10 datas de finais, a D-228 e a D-245 (204 jogos); uae-1 8.535
  autores, 5.209 cartões, estádio, 17 artilheiros, os 6 mandos do ogol. **Pergunta pendente do Guilherme:** a rodada da
  kor-1 de 1984 a 2012 pela Wikipédia ko (874 jogos ganham rodada): confira numa amostra e dê a recomendação em
  SCRATCH/RC6/decisoes_AS9.md.

## Grupo de 1ª revisão (QAT1, qat-1)

Siga projeto/revisao/rodada4/briefing-revisao-v4.md (regras, formato, gravidades, relatório), com prefixo QAT1:
achados em SCRATCH/RC6/achados_QAT1.csv (ids QAT1-001...; mesmo cabeçalho de docs/revisao/achados.csv; quem_corrige
coleta-asia ou banco-painel; situacao aberto ou nao-e-erro); perguntas ao Guilherme em SCRATCH/RC6/decisoes_QAT1.md (só o
que for escolha dele); relatório projeto/docs/revisao/qat-1.md (data 26/12/2026; cite o commit 084313d39). Scripts em
projeto/revisao/QAT1/ (crie; copie de revisao/LCA1/ ou revisao/HUN1/varredura_pacote.py, não edite os de outros); cache em
projeto/data/cache/revisao/QAT1/.
- A qat-1 ESTÁ no site (carregada antes, sem revisão): diga o que o site mostra hoje e o que muda com o pacote de 084313d39.
- Confira: campeões e vices de todos os anos contra 2ª fonte (RSSSF, Wikipédia en/ar, qsl.qa); classificações (amostra
  grande) e a D-02 nas edições com fases; rebaixados e acessos; datas (D-228, D-245, D-246; 76 jogos sem data de 1996/97,
  1998/99 e 1999/00); os 6.782 autores do transfermarkt (2011/12 a 2025/26) e os 46 artilheiros (D-75); 2010/11 contra o
  qsl.qa; clubes (identidade pela D-29 a: trocas de nome Al-Arabi, Al-Rayyan, Al-Duhail/Lekhwiya e El Jaish, Al-Sailiya,
  Qatar SC/Al-Esteqlal; homônimos de outros países no banco), edições abandonadas ou sem campeão (D-31).
- Defeitos que as coletas repetiram e você deve procurar: linhas que o leitor não entende e somem; "bt"/"lt" gravado como
  W.O. (o certo é vit_m/vit_v); pênaltis e prorrogação; rebaixados a mais ou a menos; rebaixado "sem posição" com número;
  punições sem ajuste de pontos; data herdada de cabeçalho, ano errado em temporada que cruza o ano; jogo repetido e clube com
  2 jogos no dia; autores com lixo no nome; título dividido com "vice".

## Resposta final (curta, em português)
Por liga: o que conferiu e quanto bateu; ids corrigidos/abertos; achados novos por gravidade (os altos com uma linha cada);
as perguntas ao Guilherme com a sua recomendação; e se a liga pode subir ou ser recarregada pelo commit indicado. Caminhos
dos CSVs, relatório e decisões. No fim, apague SCRATCH/RC6/<G>/ (deixe só os CSVs e o arquivo de decisões).
