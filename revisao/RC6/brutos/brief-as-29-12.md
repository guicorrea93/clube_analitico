# Ásia (29/12/2026): reconferência do "2º parecer da revisão de 26/12"

Você é revisor do projeto Clube Analítico (tudo em português). Hoje é 29/12/2026. Faça o trabalho VOCÊ MESMO, sem lançar
subagentes.

- Projeto ("projeto"): C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico. NUNCA crie uma pasta "projeto" dentro do
  repositório, nem C:\c\...: use caminhos absolutos do Windows.
- SCRATCH = C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad
- Você NÃO corrige nada e NÃO usa git para escrever (só log/show/diff). Outros agentes trabalham na mesma pasta: nunca mude
  de ramo nem mexa em arquivo que não seja seu. O db/futebol.db é só leitura. DISCO quase cheio: nada de bancos de teste.
  Temporários com nomes únicos, nunca x.txt em C:\tmp ou Temp.
- Siga o roteiro projeto/revisao/RC5/brief-reconf5.md (formato das saídas, gravidades, notas), com: SCRATCH/RC6/ no lugar de
  SCRATCH/RC5/; entrada SCRATCH/RC6/abertos_<G>.csv; saídas SCRATCH/RC6/reconf_<G>.csv e SCRATCH/RC6/novos_<G>.csv (ids
  provisórios <G>-N01...). Scripts e saídas que valem guardar: projeto/revisao/RC6/<G>/. Cache: reaproveite antes
  data/cache/revisao/RC6/AS6..AS9/ e QAT1/ (as páginas da revisão de 26/12); o novo vai em data/cache/revisao/RC6/<G>/.
- **Revise o pacote NO COMMIT** (`git show <commit>:data/coleta/<slug>/pacote/<arquivo>.csv`), não o disco. Commits de agora
  (o 2º parecer, 26/12 15:07 a 15:29): chn-1 153726db0, qat-1 3d0db7663, ksa-1 494ec3636, uae-1 0f77fe8f9, tha-1 10d57db5e,
  mas-1 a13bc84eb, aus-1 8a0cad34d, uzb-1 7951df409, irn-1 435fed5b6, kor-1 bf9fb8f96.
  Base da regressão (o que a revisão de 26/12 conferiu e o site tem): chn-1 f4b32e486, qat-1 084313d39, ksa-1 a7661e6c0,
  uae-1 c7c6d4385, tha-1 442788e34, mas-1 68f1a4f59, aus-1 ad8f8620b, uzb-1 75e72a94e, irn-1 2792ee37b, kor-1 92a877e96.
- O que a coleta diz ter feito: docs/coleta/pedidos-asia.md, seção "2º parecer da revisão de 26/12 — 26/12/2026" (e o
  commit e29e0baa2). O que ela recebeu: docs/revisao/recado-rc6-2026-12-15.md, seção "Agente Ásia (26/12, 2)". Relatórios
  da 1ª revisão: docs/revisao/qat-1.md e chn-1.md; provas de 26/12 em revisao/RC6/AS6..AS9/ e revisao/QAT1/.
- Decisões que valem: docs/revisao/decisoes-guilherme.md (D-01 a D-255); as desta rodada: D-249 (chn-1 1953 vice East
  China; North East China 3º; 1953-0003 East China 1-0 North East China; 1953-0002 East China 2-1 Railways), D-250 (Shanghai
  A de 1960 = Shanghai Shenhua; o Shanghai Sports Institute de 1956/57 à parte), D-251 (uzb-1 hora do pfl.uz só onde o
  transfermarkt dá a mesma; sem hora nos outros, com nota; fora de 12:00-23:00 sem hora), D-252 (kor-1 rodada de 1984 a
  2012 pelo calendário da Wikipédia ko; adiado na rodada original), D-253 (qat-1 artilheiro: o número da lista oficial, ou
  da soma se cobrir 95%+, com as outras fontes na observação). E D-228, D-245, D-246, D-247, D-75.
- Fontes: use fontes diferentes das da coleta para conferir (Wikipédia en/zh/ar/ko, sites das ligas, Soccerway,
  transfermarkt, RSSSF). Bloqueiam (403, não tente): worldfootball, weltfussball, livefutbol, fbref, kicker, fussballdaten,
  zerozero. 1 pedido a cada 2 s, User-Agent "clube-analitico-revisao/1.0 (uso pessoal)", 429 = espere 45 s.

## O que fazer
1. Cada id do abertos_<G>.csv: corrigido, aberto ou nao-e-erro, com a prova (a coleta pode dar alguns como "não é erro":
   confira se o motivo é verdadeiro).
2. As decisões aplicadas (as do seu grupo): estão aplicadas por inteiro e sem efeito colateral?
3. Regressão: compare o pacote do commit com a base, arquivo por arquivo. Toda mudança tem de ser explicada por um id, uma
   decisão ou pelo recado. Nenhum campeão, vice, pódio, rebaixado ou acesso pode mudar sem id ou decisão; nenhum jogo certo
   pode sumir; liste os partida_id que mudaram de jogo (o recado tinha de avisar).
4. Diga, por liga, se pode subir ou ser recarregada pelo commit (só altos abertos e regressões impedem).

## Grupos
- **AS10, chn-1:** os 11 ids (RC5-301 a 311; altos RC5-301 rebaixados de 1951 a 1993 e RC5-305 vice de 1953), D-249 e D-250.
  Rebaixados: conferir ano a ano contra a RSSSF chinahist e a zh (as quedas de 1957, 1978 a 1982, 1985, 1988 a 1992 e
  outras): nenhum a mais, nenhum a menos. A chn-1 não está no site: diga se pode subir.
- **AS11, qat-1, ksa-1 e uae-1:** os 21 ids (QAT1-001 a 014; RC5-327, 331, 333; RC5-328, 329, 330, 334) e D-253. qat-1: o
  alto QAT1-001 (Al-Markhiya rebaixado em 2023/24) e o awd do QAT1-002. As três estão no site: diga se podem ser
  recarregadas.
- **AS12, aus-1, uzb-1, tha-1, irn-1, mas-1 e kor-1:** os 20 ids (AUS1-019, 020, RC5-312 a 314; UZB1-016, 017, RC5-315 a 319;
  RC5-320, 322; RC5-321, 326; RC5-323 a 325; RC5-332), D-251 (conferir a hora numa amostra contra o transfermarkt e que as
  outras ficaram sem hora com a nota) e D-252 (a rodada numa amostra contra o transfermarkt). Todas no site: diga se podem
  ser recarregadas.

## Resposta final (curta, em português)
Por liga: ids corrigidos/abertos/nao-e-erro; decisões aplicadas?; regressões; achados novos por gravidade (os altos com uma
linha cada); se pode subir ou ser recarregada pelo commit. Caminhos dos CSVs. No fim, apague SCRATCH/RC6/<G>/ (deixe só os
CSVs).
