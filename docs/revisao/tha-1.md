# Revisão: Campeonato Tailandês (`tha-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo THA1. Achados com prefixo `THA1` (22: 1 alto, 9 médios, 7 baixos,
5 `nao-e-erro`). Coleta Ásia, commit 68fa7a24 (16/12); o pacote revisado é o desse commit (sem mudança depois).

**Resumo.** Os 29 campeões e os 29 vices batem com a lista da Wikipédia th, e os placares batem quase todos com duas fontes
novas: transfermarkt (2013 a 2025/26, 3.527 jogos, nenhum placar diferente) e Soccerway (2000 a 2025/26, cerca de metade
de cada temporada, 2.625 jogos). Os erros sérios são de identidade de clube: o Uthai Thani herdou os 2 títulos do Royal
Thai Air Force, que vendeu a vaga (THA1-001); Sinthana e BBCU, SET/BMA e Rattana Bundit, e Sisaket FC e o "Sisaket
United" são o mesmo clube separado em dois (THA1-002 a 004). Depois vêm 24 jogos com o mando invertido, a troca de placar
de 2011 que pôs dois placares no jogo errado, 5 datas do ogol e 13 rebaixados sem a marca. Nada está no ar: a `tha-1`
está no banco local (carregado em 16/12, igual ao pacote) e não está no site (`/dados/tha-1.js` devolve a página inicial).

## Pacote (números da ficha)
- 29 edições, 5.866 jogos, 15.908 gols (167 com autor), 56 clubes, 441 linhas de classificação e de tabelas publicadas,
  0 artilheiros: conferem com os CSVs. Banco local = pacote em edições, pódio, classificação e jogos
  (`revisao/THA1/pacote_x_banco.py`: nenhuma diferença).
- Varredura de tela adaptada ao pacote (`revisao/THA1/varredura_pacote.py`, cópia da CIV1; saída `varredura.txt`): nenhum
  clube contra ele mesmo, jogo repetido, posição repetida ou V+E+D que não fecha. Avisos: "mesmo mando repetido" em 23
  pares (são os THA1-006/007), "data fora dos anos da edição" nos 14 jogos de janeiro de 2012 da 2011 (adiados pelas
  enchentes de 2011: certo, o Soccerway dá as mesmas datas), Port e Navy com 2 jogos em 23/01/1997 (THA1-013), 1997 e 1998
  "na classificação sem jogar" (sem jogos, esperado).
- País novo THA (Tailândia, AFC) no banco; falta a bandeira `painel/bandeiras/th.png` (THA1-022). Nenhum dos 56 nomes
  colide com clube de outra competição do banco.

## A. Edições e títulos
- Campeões e vices das 29 edições contra a lista da Wikipédia th ("ทำเนียบสโมสรชนะเลิศ", fonte que a coleta não usou):
  29/29 e 29/29 (THA1-020). 2016 interrompida pela morte do rei, Muangthong campeão pela tabela de 13/10: igual na th.
- O título é o certo; o clube a que ele vai é que está em discussão: 1997 e 1999 (Royal Thai Air Force, hoje no cadastro
  do Uthai Thani, THA1-001) e 1998 (Sinthana, que é o BBCU, THA1-002).
- Fase final de 1996/97 (semifinais 23/02 e final 16/03/1997): placares e datas iguais na th, que tem os autores
  (THA1-014).

## B. Classificação
- Amostra: as tabelas da Wikipédia th de 26 temporadas (1996/97 a 2023/24; a de 2020/21 está parada no meio, 2024/25 e
  2025/26 não têm), 381 linhas casadas pelos números (`revisao/THA1/th_tabelas.py`, saída `th_tabelas.txt`): ordem e pontos
  iguais, menos o 1996/97 (fase final e THA1-018) e diferenças de 1-2 gols já conhecidas (2010, 2011, 2016, 2017; THA1-019).
  2013 Police United x Chainat (38 pontos): o pacote segue o confronto direto, a th e a en o saldo; o pacote está certo
  pelo critério da época.
- **THA1-018** (média) 1996/97: a linha do Royal Thai Air Force é a do Army (a RSSSF avisa); en e th dão 48-35, e
  Singha-Thamrongthai 26-101.
- **THA1-015** (média) 13 rebaixados sem a marca (só no banco; a tela não mostra o rebaixado): 1996/97 13º-18º (redução para
  12), 1997 Police e Navy, 1999 Army, 2001/02 Navy, Police e Rattana Bundit (redução para 10), 2010 Bangkok United
  (repescagem). Prova: nota da RSSSF thai97, tabelas th, infobox en. As outras 23 edições com marca conferem com a
  temporada seguinte (`revisao/THA1/rebaixados.txt`).
- **THA1-016** (baixa) saídas sem nota: Thai Farmers Bank 2000, Krung Thai Bank 2008 (vaga para o Bangkok Glass),
  Saraburi 2015, PTT Rayong 2019. **THA1-017** (baixa) punições sem motivo: Customs -3 (2008; a th não tem o -3),
  Muangthong e Port -9 (2014).
- Temporadas com fases (D-02, D-74): só a 1996/97, campeão e vice pela final, semifinalistas em 3º e 4º, o resto pela
  tabela da liga; certo.

## C. Jogos
- **transfermarkt** (fonte nova, calendário completo de 2013 a 2025/26): 3.527 jogos casados, 3.510 iguais em placar, mando
  e data; 0 placares diferentes; 7 mandos invertidos e 6 datas (`revisao/THA1/comparar_jogos.txt`). **Soccerway** (2000 a
  2025/26, ~2º turno; 2002/03 e 2003/04 inteiras): 2.625 casados, 2.580 iguais; as diferenças de placar são jogos que o
  próprio Soccerway põe na data errada (31/12 como data desconhecida) ou repescagens, menos o 2011 TOT x Esan.
- Amostra por década: 1990s só a fase final de 1996/97 (3 jogos, Wikipédia th): os 41 jogos de 1996/97 e os 58 de 1999
  não têm outra fonte; 2000s 923 jogos (Soccerway, 2000 a 2009); 2010s 3.157 (Soccerway + transfermarkt); 2020s 2.072
  (transfermarkt + Soccerway). Ao todo, perto de 4.900 dos 5.866 jogos conferidos com uma fonte que a coleta não usou.
- **THA1-006** (média) 11 jogos da RSSSF com o mando invertido (2002/03 7, 2003/04, 2004/05, 2006 2): o par fica com o
  mesmo mandante duas vezes; o Soccerway dá o outro mando na mesma data. **THA1-007** (média) 13 jogos do ogol com o mando
  invertido (2011 5, 2012, 2014 4, 2018, 2019 2): são as "diferenças com a matriz da Wikipédia" do relatório da coleta;
  transfermarkt, RSSSF e matriz concordam entre si.
- **THA1-008** (média) a troca de placar de 2011 pela Wikipédia (item do recado): 4 das 5 conferíveis estão certas pelo
  Soccerway; a do TOT x Esan United pôs o 2-0 e o 0-0 nos jogos trocados (o ogol tinha errado o mando, não o placar).
- **THA1-009** (média) 5 datas do ogol contra RSSSF + transfermarkt + Soccerway: 3 de 2014 (30-31/08 → 23-24/08), 2018
  Chiangrai x Uthai Thani (08/08, dia da FA Cup → 04/08) e 2020/21 Nakhon Ratchasima x Ratchaburi (05/07/2020, no meio da
  parada da covid → 10/02/2021).
- Datas das temporadas de dois anos (JANELA, 2020/21) e as 7 datas trocadas de 2014 (itens do recado): sem ano trocado,
  nenhum jogo a mais de 120 dias da mediana da rodada fora dos adiados conhecidos, os 7 adiados de 2014 batem 7/7 com o
  transfermarkt e 23 das 24 datas trocadas pela RSSSF batem com uma 2ª fonte (THA1-010, `nao-e-erro`; a regressão de
  10/12 da Ásia não aparece aqui).
- **THA1-011** (baixa) 58 rodadas: 2016 com as rodadas 1-3 escritas 2-4; jogos de ida e volta do ogol com a rodada
  trocada (2021/22 16 e outros). **THA1-012** (baixa) hora do ogol no horário de Brasília (também no `qat-1`).
  **THA1-013** (baixa) 1996/97 Bangkok Bank x TOT em dois dias seguidos (RSSSF "known results").

## D. Gols e artilheiros
- O pacote não tem artilheiros (167 gols com autor, só de jogos da RSSSF). **THA1-021** (baixa): a en tem o artilheiro
  das 29 temporadas e a th a lista de cada uma; o transfermarkt de 2013 em diante: dá para entrar pela D-75 onde duas
  fontes conferem (ex.: 1996/97 Ampon Ampansuwan, TOT, 21 nas duas).

## E. Clubes
- Conferidos os 56 cadastros pelos `nomes_fonte`, pelas Wikipédias th e en, pelo transfermarkt e pelo Soccerway. Certos
  (THA1-005): Buriram United = PEA, Samut Prakan City = Pattaya United, Super Power = Osotspa, Police Tero = BEC Tero,
  Police United e Krung Thai Bank separados, Sriracha (só 2009-2011, nenhum outro clube da tha-1 na mesma linhagem; o
  segundo artigo que a coleta viu é de um time que comprou a vaga dele em 2015), Songkhla United = Wuachon United.
- **THA1-001** (alta, decisão THA1-D1) Uthai Thani x Royal Thai Air Force: a th e a imprensa (Thai PBS) dizem que o Air
  Force United vendeu o direito de jogar ao dono do Uthai Thani em 2019; transfermarkt e Soccerway separam.
- **THA1-002** (média, THA1-D2) Sinthana = BBCU: o "Bangtoey 1976" que a coleta usou para separar é a origem do Sinthana.
- **THA1-003** (média, THA1-D3) BMA (SET) = Rattana Bundit: a th do RBAC põe 1996/97 a 2001/02 no mesmo clube.
- **THA1-004** (média, THA1-D4) o "Sisaket United" de 2014-2017 é o Sisaket FC (o Esan United de 2012-2013); o Sisaket United
  verdadeiro nunca jogou a 1ª divisão. As fontes da própria coleta dizem isso.
- Escudos: o pacote não tem (agente 1, na carga).

## F. Painel
- Não há telas: a `tha-1` não está no site. Quando entrar: conferir os títulos por clube depois das decisões THA1-D1 e D2.

## Perguntas ao Guilherme
1. **THA1-D1** Uthai Thani = Royal Thai Air Force? Recomendação: B, separar (venda da vaga, como o Krung Thai Bank / Bangkok
   Glass); os títulos de 1997 e 1999 ficam com o Royal Thai Air Force.
2. **THA1-D2** Sinthana = BBCU? Recomendação: A, juntar (o BBCU assumiu a história do Sinthana).
3. **THA1-D3** SET/BMA = Rattana Bundit (RBAC)? Recomendação: A, juntar.
4. **THA1-D4** "Sisaket United" 2014-2017 = Esan United (Sisaket FC)? Recomendação: A, juntar.

Detalhes, opções e provas: entregas do grupo THA1 no scratchpad da sessão (`RC6/achados_THA1.csv`, `RC6/decisoes_THA1.md`,
`RC6/fontes_THA1.md`, `RC6/plano_THA1.md`) e `revisao/THA1/`.

## Fontes
- Wikipédia th: lista de campeões https://th.wikipedia.org/wiki/ไทยลีก ; temporadas (ex.:
  https://th.wikipedia.org/wiki/ไทยแลนด์ซอกเกอร์ลีก_ฤดูกาล_2539/40 ,
  https://th.wikipedia.org/wiki/ไทยพรีเมียร์ลีก_ฤดูกาล_2554); clubes: https://th.wikipedia.org/wiki/สโมสรฟุตบอลแอร์ฟอร์ซ_ยูไนเต็ด ,
  https://th.wikipedia.org/wiki/สโมสรฟุตบอลอุทัยธานี , https://th.wikipedia.org/wiki/สโมสรฟุตบอลบีบีซียู ,
  https://th.wikipedia.org/wiki/สโมสรฟุตบอลอาร์แบค , https://th.wikipedia.org/wiki/สโมสรฟุตบอลศรีสะเกษ
- transfermarkt: https://www.transfermarkt.com/thai-league/gesamtspielplan/wettbewerb/THA1/saison_id/2023 (saison_id 2012 =
  2013 ... 2018 = 2019; 2020 = 2020/21 ... 2025 = 2025/26)
- Soccerway: https://int.soccerway.com/thailand/thai-league-1-2011/results/ (2000, 2001-2002 ... 2025-2026)
- Wikipédia en (artigos que a coleta baixou, lidos para o que ela não usou: rebaixados e artilheiros) e
  https://en.wikipedia.org/wiki/Sisaket_United_F.C. ; RSSSF (páginas da coleta, para ler as notas): https://www.rsssf.org/tablest/thai97.html
