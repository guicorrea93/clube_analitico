"""Revisão LCA1: grava os achados da 1ª revisão da lca-1 (16/12/2026, pacote do commit d131a004) em <SCRATCH>/RC6/achados_LCA1.csv.
Uso (raiz): python -I revisao/LCA1/gera_csv.py <SCRATCH>"""
import csv, os, sys

S = sys.argv[1]
RS = 'https://www.rsssf.org/tabless/'
WEN = 'https://en.wikipedia.org/wiki/SLFA_First_Division'
A = []


def a(item, edicao, clube, painel, fonte_diz, fonte, grav, quem='coleta-concacaf', sit='aberto'):
    A.append([item, edicao, clube, painel, fonte_diz, fonte, grav, quem, sit])


# 001
a('B rebaixados', '2010; 2016', 'Roots Alley Ballers, GSYO (2010); Ciceron Seagulls, Rovers United (2016)',
  'nenhum rebaixado em 2010 e 2016: a classificação de 2010 tem só os 4 semifinalistas e a de 2016 só os 3 primeiros; Rovers United e '
  'Challengers (2010) e Ciceron Seagulls, Platinum FC, RV Juniors e Young Roots (2016) jogaram e estão fora; o Rovers United de 2016 '
  'nem aparece (só jogos sem placar)',
  'RSSSF stlucia2011 (2010), linha 92 do HTML: "Relegated: Roots Alley Ballers FC, GSYO FC"; RSSSF stlucia2016, linha 53: "Relegated: '
  'Ciceron Seagulls, Rovers United". Os 4 não jogam a edição seguinte (2011: os 8 da stlucia2012, com Square United e Lancers '
  'promovidos; 2017: os 7 da stlucia2017). É o defeito do CUB1-002/LBY1-001 (só lê o "Relegated" da linha da tabela) | SUGESTÃO: '
  '2010: completar pela D-02 (1º-4º pelo mata-mata, como está; 5º-8º os eliminados na 1ª fase pela tabela de 23/08: Rovers United 9, '
  'Challengers 7, Roots Alley Ballers 3, GSYO 1, com a nota "tabela parcial") e marcar Roots Alley Ballers e GSYO rebaixados; 2016: '
  'Ciceron Seagulls e Rovers United rebaixados, sem posição (D-38: lista embaixo), decisão LCA1-D2; fonte: ' + RS + 'stlucia2011.html ; '
  + RS + 'stlucia2016.html ; mexer em: coleta/comum-concacaf/classificacao_comum.py (rebaixados_do_ano: ler a linha "Relegated: a, b" '
  'do trecho da edição) e coleta/lca-1/importar.py (classificação de 2010 e 2016)',
  RS + 'stlucia2011.html ; ' + RS + 'stlucia2016.html', 'alta')
# 002
a('D artilheiros', '2021; 2018', 'Sherwin Simon (Northern United); Randolph Peltier',
  'artilheiros.csv sem 2021 e sem 2018 (o TOPS do importar.py está vazio; as linhas "Topscorer(s):" da RSSSF não são lidas)',
  '2021: RSSSF stlucia2021, linha 116: "Topscorer: 7 Sherwin Simon (Northern United)"; Wikipédia en (SLFA First Division, Top '
  'goalscorers): 2021 Sherwin Simon, Northern United, 7: duas fontes que se conferem (D-75). 2018: RSSSF "6 Randolph Peltier (Northern '
  'United), Lincoln Phillip (Big Players)"; Wikipédia en (2018 SLFA First Division) Peltier 7, Phillip 6: não se conferem | SUGESTÃO: '
  'incluir 2021 Sherwin Simon, Northern United (Santa Lúcia), 7 (fonte: RSSSF e Wikipédia en); 2018 fica fora (D-75), com a '
  'divergência na observação; as outras temporadas da Wikipédia (2007/08 a 2011, 2019, 2022, 2023) só têm uma fonte; fonte: ' + RS +
  'stlucia2021.html ; ' + WEN + ' ; mexer em: coleta/lca-1/importar.py (TOPS e TOPS_FONTE)',
  RS + 'stlucia2021.html ; ' + WEN + ' ; https://en.wikipedia.org/wiki/2018_SLFA_First_Division', 'media')
# 003
a('D artilheiros', '2017', 'Teran John (Ti Rocher)',
  'artilheiro de 2017: Teran John, 3 gols, fonte "contagem dos gols com autor"',
  'a página stlucia2017 tem só 2 jogos da temporada (RV Junior 1-4 Ti Rocher, 04/11; Northern United 0-0 Platinum, 21/11); os 3 gols '
  'são de um jogo só. A regra do importar.py conta quando 95% dos gols têm autor, mas não olha se a edição tem todos os jogos; nenhuma '
  'fonte dá artilheiro em 2017 (D-75) | SUGESTÃO: tirar a linha; só contar os gols com autor em edição com todos os jogos (jogos = '
  'esperados e sem "jogos incompletos"); fonte: ' + RS + 'stlucia2017.html ; mexer em: coleta/lca-1/importar.py (bloco "artilheiros", '
  'elif gols_ed and autor_ed >= 0.95 * gols_ed)',
  RS + 'stlucia2017.html', 'media')
# 004
a('E clubes', '2000; 2001; 2003/04', 'Orion',
  'clube "Orion" (Santa Lúcia, Gros Islet), sem o país no nome',
  'no banco já existe "Orión" (CRC, crc-1); pela chave sem acento e caixa (D-35) os dois nomes são o mesmo, e o painel junta clubes '
  'pelo nome (caso "Nautico") | SUGESTÃO: "Orion (Santa Lúcia)", como Northern United, Police e Juventus; fonte: banco local '
  '(revisao/LCA1/clubes_e_gols.txt); mexer em: coleta/lca-1/clubes_lca.py (REGRAS "(cimpex )?orion" e CLUBES)',
  'db/futebol.db (clube Orión, CRC) ; revisao/LCA1/clubes_e_gols.txt', 'media')
# 005
a('C jogos', '2003/04', 'Northern United x Nyabinghi; Orion x Pakis; Pioneers FC x VSADC',
  '2003/04 com os mesmos jogos duas ou três vezes: Northern United 4-0 Nyabinghi (29/11/2003 e sem data), Orion 3-0 Pakis (29/11/2003 '
  'e sem data), Pioneers 1-1 VSADC (19/11, 03/12) e VSADC 1-1 Pioneers (sem data)',
  'RSSSF stlucia03: o bloco "[Dec ?]" (linhas 69-79) repete placar e mando de jogos já listados em "[Nov 29,30]" (linhas 55-56) e o '
  '1-1 de Pioneers x VSADC aparece em 19/11, 03/12 e no "[Dec ?]". Turno e returno não repetem mando; o mais provável é a página ter '
  'juntado relatos repetidos. Sem 2ª fonte (ogol sem jogos de 2003; a Wikipédia não tem a temporada) | SUGESTÃO: deixar só a '
  'primeira ocorrência de Northern United 4-0 Nyabinghi e de Orion 3-0 Pakis (as cópias do "[Dec ?]") e pôr na observação do 1-1 sem '
  'data "pode ser repetição do 1-1 de 19/11 ou de 03/12"; a classificação não muda (só o campeão); fonte: ' + RS + 'stlucia03.html ; '
  'mexer em: coleta/lca-1/explicacoes.py (CORRIGE/EXTRAS)',
  RS + 'stlucia03.html', 'media')
# 006
a('E clubes', '2005/06 | 2015-2023', 'FC Platinum (Babonneau) / Platinum FC',
  'dois cadastros: "FC Platinum (Babonneau)" (2005/06, zona Norte, rebaixado) e "Platinum FC" (Vieux Fort; 2015 a 2023, campeão de '
  '2018, 2019 e 2021)',
  'as fontes discordam. Pelo de Vieux Fort: lista de campeões da RSSSF ("Platinum FC (Vieux Fort North)"), RSSSF 2015 (Platinum FC na '
  'Southern Zone), Wikipédia en (Platinum FC "based in Vieux Fort", Philip Marcellin Grounds; 2016: George Odlum Stadium, Vieux '
  'Fort), The Voice 20/07/2017 (Platinum FC campeão da competição de Vieux Fort South, no Marcellin Grounds). Pelo de Babonneau: RSSSF '
  'stluciafound ("2005 Platinum FC (Babonneau)") e o ogol (equipe 29125 "FC Platinum Babonneau", fundação 2005, cidade Babonneau, mas '
  'com os jogos de 2018 a 2023 do campeão). O "FC Platinum" da liga de Babonneau (2005/06) e da Silver Division de 2010 e 2011 '
  '(stlucia2011, stlucia2012) joga com clubes de Castries | SUGESTÃO: manter separados (hoje), com a divergência na observação dos '
  'dois; decisão LCA1-D1; fonte: ' + RS + 'stluciachamp.html ; ' + RS + 'stluciafound.html ; '
  'https://en.wikipedia.org/wiki/Platinum_FC ; https://thevoiceslu.com/2017/07/platinum-fc-wins-o-b-sadoo-football-competition/ ; '
  'mexer em: coleta/lca-1/clubes_lca.py (só a observação)',
  RS + 'stluciafound.html ; https://www.ogol.com.br/equipe/fc-platinum-babonneau/29125 ; https://en.wikipedia.org/wiki/Platinum_FC',
  'media')
# 007
a('C jogos', '2000; 2003/04; 2011', '8 jogos',
  'resultado_especial "wo" em 8 jogos que a página dá só como vitória sem placar (bt/lt/w-l): 2000 Square United x Orion, '
  'Northern United x Square United, Roots Alley Ballers x Nyabinghi; 2003/04 GSYO x VSADC (15/11/2003), Roots Alley Ballers x '
  'Nyabinghi; 2011 Pakis x Big Players (11/09), Northern United x Square United (02/10), VSADC x Square United (08/10)',
  'RSSSF stlucia00 (linhas 36, 40, 41), stlucia03 (36, 77), stlucia2012 (92, 120, 133): bt/lt = venceu/perdeu, placar não '
  'conhecido, não W.O. É o CIV1-014/CGO1-021 herdado | SUGESTÃO: um código próprio de "vitória sem placar" (como o conserto do '
  'CIV1-014), não "wo"; fonte: ' + RS + 'stlucia00.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (leitura de bt/lt) ou '
  'coleta/lca-1/ler_rsssf.py',
  RS + 'stlucia00.html ; ' + RS + 'stlucia03.html ; ' + RS + 'stlucia2012.html', 'baixa')
# 008
a('C jogos', '2016', 'Platinum FC x Ciceron Seagulls',
  '13/11/2016 Platinum FC x Ciceron Seagulls "n/p" (não jogado)',
  'RSSSF stlucia2016, linha 34: "Platinum FC n/p Ciceron Seagulls [Ciceron dns]": o Ciceron não apareceu, W.O. para o Platinum (como '
  'o GUY1-004) | SUGESTÃO: W.O. a favor do Platinum FC, sem placar; fonte: ' + RS + 'stlucia2016.html ; mexer em: '
  'coleta/lca-1/explicacoes.py (CORRIGE) ou a leitura de "dns" no rsssf_concacaf.py',
  RS + 'stlucia2016.html', 'baixa')
# 009
a('B classificação (texto)', '2000; 2005/06; 2003/04; 1999', '26 linhas',
  'observação das linhas com ajuste de pontos em 2000 (7) e 2005/06 (19): "pontos dos pênaltis nos empates (o ajuste é a diferença '
  'para 3 por vitória e 1 por empate; HON1-005)"; edição 2003/04: "(a classificação é a tabela publicada)", mas a classificação é só o '
  'campeão; 1999 sem a nota dos 2 pontos',
  'RSSSF stlucia00/stlucia05: "score draws yield 2 points" (empate com gols), não pênaltis; stlucia99 linha 28: "it is assumed score '
  'draws gave 2 points" | SUGESTÃO: observação "empate com gols vale 2 pontos e 0-0 vale 1 (o ajuste é a diferença para 3-1-0)"; tirar '
  '"(a classificação é a tabela publicada)" de 2003/04; pôr a nota de 1999 na edição; fonte: ' + RS + 'stlucia05.html ; mexer em: '
  'coleta/lca-1/importar.py (texto da observação do ajuste e da pontuação por edição) e edicoes.py',
  RS + 'stlucia00.html ; ' + RS + 'stlucia05.html ; ' + RS + 'stlucia99.html', 'baixa')
# 010
a('C jogos (rodada)', '2011; 2016', '13 jogos',
  'rodada herdada do bloco anterior: 2011, os 7 jogos de "Round ? [Sep 11]" a 25/09 com rodada 10; 2016, os 6 jogos de "[Nov ?]" a '
  '14/12 com rodada 2',
  'RSSSF stlucia2012 linha 90 ("Round ? [Sep 11]") e stlucia2016 linhas 27-45 ("Round 2 [Oct 26]" sem jogos, depois só datas) | '
  'SUGESTÃO: rodada vazia nesses jogos; fonte: ' + RS + 'stlucia2012.html ; ' + RS + 'stlucia2016.html ; mexer em: '
  'coleta/lca-1/ler_rsssf.py (rodada: "Round ?" zera; bloco de data sem "Round" depois de rodada vazia não herda)',
  RS + 'stlucia2012.html ; ' + RS + 'stlucia2016.html', 'baixa')
# 011
a('C datas', '2011', 'Big Players x Square United; Lancers x Rovers United',
  'os 4 jogos da rodada 4 em 09/07/2011',
  'RSSSF stlucia2012 linha 36: "Round 4 [Jul 9-10]"; a Wikipédia en (2011 Saint Lucia Gold Division, Round 4) separa: 9 July Northern '
  'United 5-2 Pakis e VSADC 2-1 Challengers; 10 July Big Players 1-1 Square United e Lancers 3-2 Rovers United | SUGESTÃO: '
  '10/07/2011 nos dois últimos; fonte: https://en.wikipedia.org/wiki/2011_Saint_Lucia_Gold_Division ; mexer em: '
  'coleta/lca-1/explicacoes.py (CORRIGE) ou a leitura de "[Jul 9-10]"',
  'https://en.wikipedia.org/wiki/2011_Saint_Lucia_Gold_Division', 'baixa')
# 012
a('C datas', '2016', 'Survivals FC x Young Roots; Platinum FC x RV Juniors',
  'dois jogos em 14/12/2016 (Survivals 2-1 Young Roots; Platinum 3-0 RV Juniors), os últimos da temporada',
  'RSSSF stlucia2016 linha 43 "[Dec 14]"; a Wikipédia en (2016 SLFA First Division) diz que a temporada "concluded on 8 December 2016" '
  'e dá "Platinum 3-0 RV Juniors (8 Dec 2016)"; a nota da SLFA do campeão é de 08/12/2016 (citada lá) | SUGESTÃO: manter a RSSSF até '
  'uma 3ª fonte; anotar a divergência na observação dos dois jogos; fonte: https://en.wikipedia.org/wiki/2016_SLFA_First_Division ; '
  'mexer em: coleta/lca-1/explicacoes.py',
  'https://en.wikipedia.org/wiki/2016_SLFA_First_Division ; ' + RS + 'stlucia2016.html', 'baixa')
# 013
a('B classificação', '2017', 'Ti Rocher, VSADC; Young Roots',
  'Ti Rocher 3º e VSADC 4º; Young Roots 7º sem marca',
  'RSSSF stlucia2017 linhas 29-30: " .Ti Rocher" e " .VSADC" (3º lugar dividido, como a própria coleta escreveu no CONSERTA_TEXTO); '
  'o Young Roots está abaixo da linha de corte (linha 33) e não joga a 2018 (os 8 da stlucia2018), mas a página não escreve '
  '"Relegated" | SUGESTÃO: os dois em 3º (posição repetida, com a nota); Young Roots sem marca e com a nota "abaixo da linha; não '
  'joga 2018" (sem fonte que diga rebaixado); fonte: ' + RS + 'stlucia2017.html ; mexer em: coleta/lca-1/importar.py (posição de '
  'tabela com só a ordem) e explicacoes.py',
  RS + 'stlucia2017.html', 'baixa')
# 014
a('B fases', '2002', 'Group A / Group B',
  '2002: o único jogo (Northern United 3-1 Challengers, 25/08) está na "Fase única", tipo liga, sem grupo',
  'RSSSF stlucia02 linhas 12-38: "Qualifying Rounds", Group A e Group B ("top-2 qualify for league stage"); Northern United e '
  'Challengers são do Group B | SUGESTÃO: fase "Primeira fase", grupo "Grupo B"; fonte: ' + RS + 'stlucia02.html ; mexer em: '
  'coleta/lca-1/edicoes.py ou ler_rsssf.py (fases de 2002)',
  RS + 'stlucia02.html', 'baixa')
# 015
a('E clubes (cidade)', 'vários', '1987 All Starz, Allez, B1 FC, T-Valley FC, Fire Strikers, GMC United, Knights SC, Victory Eagles SC',
  'cidade vazia em 11 clubes (1987 All Starz, Allez, B1 FC, El Niños FC, Fire Strikers, GMC United, Juventus, Knights SC, T-Valley FC, '
  'Ti Rocher, Victory Eagles SC)',
  'RSSSF stluciafound: 1987 All Stars (Anse-la-Raye), Allez (Anse-la-Raye), B1 FC (Marchand), T-Valley FC (Bois Dinde Jacmel), '
  'Fire Strikers (Desruisseaux); RSSSF stlucia2019 linhas 349-350: GMC United (Gros Islet), Knights SC (Vieux Fort); Wikipédia en, '
  'List of football clubs in Saint Lucia: Victory Eagles S.C. (Vieux Fort), GMC United (Gros Islet) | SUGESTÃO: preencher essas 8 '
  'cidades; El Niños, Juventus e Ti Rocher ficam vazias; fonte: ' + RS + 'stluciafound.html ; mexer em: coleta/lca-1/clubes_lca.py '
  '(CLUBES)',
  RS + 'stluciafound.html ; ' + RS + 'stlucia2019.html ; https://en.wikipedia.org/wiki/List_of_football_clubs_in_Saint_Lucia', 'baixa')
# 016
a('E escudos e bandeira', 'todas', '52 clubes',
  'banco local: 52 clubes da LCA, 0 com escudo; sem bandeira em painel/bandeiras/ (pedido da coleta: 19 escudos do ogol)',
  'o escudo do Platinum FC viria da equipe 29125 do ogol ("FC Platinum Babonneau", que junta os dois Platinum; ver LCA1-006); o '
  'nome do ogol tem caractere quebrado em El Niños FC e Challengers Soufrière nos JSON da coleta | SUGESTÃO: baixar a bandeira; no '
  'Platinum FC conferir o escudo do ogol com o logo da Wikipédia en (Platinum_FC_logo.png) antes de usar; fonte: '
  'https://en.wikipedia.org/wiki/Platinum_FC ; mexer em: baixar_escudos.py --ogol e painel/bandeiras/',
  'db/futebol.db ; https://www.ogol.com.br/equipe/fc-platinum-babonneau/29125', 'baixa', 'banco-painel')
# 017 nao-e-erro
a('A títulos', 'todas (25 + 2020)', '-',
  '25 campeões de 1997 a 2023 e 2020 sem campeão',
  'Wikipédia en (SLFA First Division, Champions): 25 de 25 iguais, e 2020 "abandoned due to the COVID-19 pandemic"; ogol (página de '
  'cada edição, cache da coleta): 21 de 21 iguais onde mostra o vencedor (1997 a 2017, menos 2007 e 2015). 1998: a Wikipédia dá '
  '"Rovers United (? VSADC?)" e o artigo do VSADC conta 1998; o pacote segue a lista com a nota "outra fonte dá o VSADC": certo. 2015 = '
  "President's Cup: a Wikipédia en também dá o Young Roots (St. Lucia News Online, 15/12/2015). Vices com 2ª fonte: 2006/07 (ogol: "
  'final GYSO 2-1 Challengers, 25/02/2007), 2016 (Wikipédia: os 3 primeiros), 2018, 2019 (Wikipédia: tabela), 2021 a 2023 (ogol: os '
  'jogos da tabela) | SUGESTÃO: nada; fonte: ' + WEN + ' ; revisao/LCA1/ogol_vencedores.txt',
  WEN + ' ; revisao/LCA1/ogol_vencedores.txt', 'baixa', sit='nao-e-erro')
# 018 nao-e-erro
a('C jogos', '2006/07; 2018-2023', '200 jogos',
  '200 jogos com par no ogol',
  'ogol (cache da coleta, data/cache/ogol-lca-1/, que só foi usado para os escudos): 200 de 200 placares e mandos iguais; datas '
  'iguais em 176; nas 24 outras o ogol dá a data da rodada e a RSSSF a do jogo adiado (2018: 2 com 3 dias; 2019: 22, até 42 dias, '
  'como "[Apr 28]" da rodada 5) | SUGESTÃO: nada; fonte: revisao/LCA1/comparar_ogol.txt e comparar_ogol_60dias.txt',
  'https://www.ogol.com.br/jogo/2018-02-11-northern-united-ti-rocher/6057660 (modelo) ; revisao/LCA1/comparar_ogol_60dias.txt',
  'baixa', sit='nao-e-erro')
# 019 nao-e-erro
a('E clubes', 'vários', 'identidades da opção A',
  'Northern United = Northern United All Stars = Super J Northern United; GSYO = GYSO = Anse Chastanet GYSO = Ghetto Stars; Elite '
  'Challengers (2005/06) = Challengers; NYAH separado de Nyabinghi; Roseau Valley Juniors = RV Juniors; VSADC = VSDAC',
  'Wikipédia en: "Titles by club" põe 2004/05, 2010 e 2017 no Northern United All Stars; lista de campeões dá "Anse Chastanet GYSO" '
  'em 2006/07 e 2007/08 (RSSSF stlucia05: "GSYO = Ghetto Stars Youth Organization"); "Elite Challengers" redireciona para "Challengers '
  'FC" (Soufrière) e a lista de clubes tem "Elite Challengers (Soufrière)"; R.V. Juniors: "Roseau Valley Juniors or more commonly, '
  'R.V. Juniors", fundado em 2001; NYAH x Nyabinghi: a RSSSF stluciafound tem "Nyabinghai (Marchand)" de 1998 e "NYAH FC (Castries)" '
  "de 2005, e os dois jogaram a President's Cup de 2023 (The Voice 22/04/2023: Nyabinghi FC 4-0 Garrand; The Voice 05/2023: DCYO "
  '1-0 NYAH FC na semifinal) | SUGESTÃO: nada; fonte: ' + WEN + ' ; https://en.wikipedia.org/wiki/Challengers_FC ; '
  'https://en.wikipedia.org/wiki/R.V._Juniors ; ' + RS + 'stluciafound.html ; https://thevoiceslu.com/?p=114408 ; '
  'https://thevoiceslu.com/2023/05/dcyo-to-play-faith-united-in-presidents-cup-finals/',
  WEN + ' ; ' + RS + 'stluciafound.html ; https://thevoiceslu.com/?p=114408', 'baixa', sit='nao-e-erro')
# 020 nao-e-erro
a('B classificação', '1997; 2000; 2001; 2005/06; 2006/07; 2010; 2015; 2018-2023', 'código comum',
  'D-02, ajustes, rebaixados marcados e código comum',
  'D-02 conferida nas 7 edições com mata-mata (3º lugar pelo jogo do 3º lugar em 1997, 2001, 2006/07 e 2010, pênaltis iguais à página; '
  '2000 e 2005/06 semifinalistas e depois os eliminados nas quartas pelos pontos; 2015 a ordem final da página). Ajustes: 2000 e '
  '2005/06 = empate com gols a 2 pontos (conta V/E/D confere), 2022 VSADC -14 ("deducted all points"). Os 21 rebaixados marcados têm '
  '"Relegated" na página. Código comum: rebaixados_do_ano() não marcou o GMC United de 2022 ("escaped relegation") nem os "Relegated" '
  'da 2ª divisão (RC5-107 a 110, 114: não aparecem); não há fase "Desempate" (RC5-111, 113); NIVEL_FASE sem caso concreto (DOM1-002, '
  'CUB1-003); a única nota de várias linhas da liga é a de pontuação de 1999 (GUY1-003, CUB1-006: não aparecem); sem "Finale" '
  '(GUY1-005); a falta de rebaixado por frase (CUB1-002) aparece: LCA1-001 | SUGESTÃO: nada além do LCA1-001; fonte: RSSSF das '
  'temporadas',
  RS + 'stlucia05.html ; ' + RS + 'stlucia2022.html', 'baixa', sit='nao-e-erro')

os.makedirs(os.path.join(S, 'RC6'), exist_ok=True)
with open(os.path.join(S, 'RC6', 'achados_LCA1.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
                'quem_corrige', 'situacao'])
    for i, r in enumerate(A, 1):
        w.writerow([f'LCA1-{i:03d}', 'lca-1'] + r)
from collections import Counter
print(len(A), Counter((r[6], r[8]) for r in A))
