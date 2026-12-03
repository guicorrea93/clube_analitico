"""Gera SCRATCH/achados_CCC.csv (revisão 4ª rodada, grupo CCC: jam-1, cuw-1, hai-1, tri-1, sur-1).
Uso: python -I revisao/CCC/achados_ccc.py <caminho do csv>"""
import csv, sys
from collections import Counter

R = 'https://www.rsssf.org/'
W = 'https://en.wikipedia.org/wiki/'
CHK = ("e uma conferência no importar.py: todo clube com jogo na fase de liga tem de estar na classificação "
       "(parar a importação se não estiver)")
A = []


def a(*x):
    A.append(x)


# ---------------- jam-1
a('JAM1-001', 'jam-1', 'B classificação (clube perdido)', '1998/99', 'Olympic Gardens',
  'Olympic Gardens jogou 20 jogos da fase de liga e não está na classificação (11 clubes); do 7º para baixo as posições sobem uma (Constant Spring 7º, Montego Bay United 8º...).',
  f'RSSSF jam99, linha 22: " 7.Olympic Gardens (Kingston?) 22 8 4 10 25-33 28" (12 clubes); a "?" dentro dos parênteses derruba a linha | SUGESTÃO: Olympic Gardens 7º (22 j, 8-4-10, 25-33, 28 pts), Constant Spring 8º ... Legend 12º; fonte: {R}tablesj/jam99.html; mexer em: coleta/jam-1/ler_rsssf.py linhas() (tirar o "?" de "(Kingston?)") {CHK}',
  f'{R}tablesj/jam99.html', 'alta', 'coleta-concacaf', 'aberto')
a('JAM1-002', 'jam-1', 'A/B pódio (3º e 4º lugar)', '2009/10; 2012/13; 2018/19; 2021; 2022; 2023/24 (e semifinalista abaixo do 4º em 1999/00 e 2017/18)', "Cavalier; Tivoli Gardens; Arnett Gardens; Mount Pleasant; Waterhouse; Saint George's",
  "No ar (bronze no Pódio): a disputa do 3º lugar não decide o 3º. 2018/19: 3º Mount Pleasant, 4º Cavalier; 2021: 3º Mount Pleasant, 4º Tivoli; 2022: 3º Waterhouse, 4º Arnett, e o Cavalier (semifinalista, ganhou o 3º lugar) em 6º; 2023/24: 3º Tivoli, 4º Portmore, Arnett 5º e Waterhouse 6º (os dois semifinalistas); 2009/10: 4º Boys' Town; 2012/13: 4º Boys' Town. Semifinalista em 5º (Tivoli 1999/00) e em 6º (Cavalier 2017/18).",
  f"Wikipédia en \"Jamaica Premier League\", tabela \"Finalists by Season\" (3º/4º): 2009/10 Waterhouse/St. George's; 2012/13 Portmore/Arnett; 2018/19 Cavalier 1-0 Mount Pleasant; 2021 Tivoli 1-1 (4-3 pen) Mount Pleasant; 2022 Cavalier 4-1 Waterhouse; 2023/24 Arnett 5-1 Waterhouse (RSSSF jam2024 linhas 380-381) | SUGESTÃO: ordem do D-02: campeão, vice, vencedor e perdedor da disputa do 3º lugar (ou os semifinalistas), depois os quartas-finalistas, depois o resto pela fase de liga; 2009/10 e 2012/13: conferir a ordem do grupo final; fonte: {W}Jamaica_Premier_League#By_season; mexer em: coleta/jam-1/importar.py classificacao() (ordem das fases: incluir \"Disputa do 3º lugar\")",
  f'{W}Jamaica_Premier_League', 'alta', 'coleta-concacaf', 'aberto')
a('JAM1-003', 'jam-1', 'B classificação (calculada com resultados parciais)', '1997/98', 'Arnett Gardens; Harbour View; Hazard United; Waterside de Kingston',
  'Classificação "calculada" com os resultados conhecidos (só parte dos jogos): Waterhouse 1º 65 pts (30 j), Montego Bay United 2º, Arnett 3º 57 pts, Tivoli 4º, Hazard United 5º, Constant Spring 6º ... Harbour View 9º; e um 15º clube, "Waterside de Kingston" (1 jogo), que não é da liga.',
  f'RSSSF jam98, linhas 13-30, "Table [only points totals of top-4 confirmed]": Arnett 54, Waterhouse 51, Tivoli 49, Seba United 44, Constant Spring 42, Harbour View 39, Wadadah 36, Hazard 35, Legend 34, Olympic Gardens 30, Black Stars 30, Galaxy 23, Mile Gully 17, Brazil 4 (14 clubes); "Waterside" só aparece em "Moved Matches: Constant 3-0 Waterside" (linha 256) | SUGESTÃO: D-02: Waterhouse (campeão), Montego Bay United (vice), Arnett e Tivoli (semifinalistas), depois a tabela publicada (só pontos) do 5º ao 14º; o Waterside sai da classificação (provável erro da página; confirmar no Gleaner); fonte: {R}tablesj/jam98.html; mexer em: coleta/jam-1/importar.py classificacao() e clubes_jam.py',
  f'{R}tablesj/jam98.html', 'alta', 'coleta-concacaf', 'aberto')
a('JAM1-004', 'jam-1', 'C fases e jogos repetidos', '1997/98', '—',
  'Os 146 jogos da liga estão na fase "Final" (aba Jogos: "Final" com 148 jogos); as semifinais (4 jogos) e o 2º jogo da final aparecem duas vezes (jam98 linhas 37-41 e 290-294); o "Mid-season Final [not league match]" (Arnett x Waterhouse, abandonado) está entre os jogos da liga; playoffs sem data.',
  f'RSSSF jam98: "Championship Playoff" no alto (linhas 32-41) e repetido no fim (285-294); "Available results" = liga; linha 156 "Mid-season Final [not league match]"; datas "[Apr 15 ...; Apr 22 ...]" e "[Apr 25 ...; May 3 ...]" | SUGESTÃO: fase "Primeira fase" nos jogos da liga; o playoff lido uma vez só (semis e final em ida e volta, 6 jogos), com as datas; sem o jogo do meio da temporada; fonte: {R}tablesj/jam98.html; mexer em: coleta/jam-1/edicoes.py FINAIS (trecho do playoff) e ler_rsssf.FASES',
  f'{R}tablesj/jam98.html', 'media', 'coleta-concacaf', 'aberto')
a('JAM1-005', 'jam-1', 'C jogos de outra competição', '2000/01', 'Harbour View; Constant Spring; Bull Bay; Real Mona; Cooreville Gardens; Shortwood United; Whitfield Town',
  'Nove jogos da "Jackie Bell Knockout Competition" (copa de Kingston e St. Andrew) estão na edição como fases da liga: "Final" com 5 jogos (3 da copa, entre eles Harbour View 3-1 Constant Spring e Arnett 8-1 Cooreville Gardens), 4 de "Quartas de final" e 2 de "Semifinal"; cinco clubes que não jogaram a liga (Bull Bay, Cooreville Gardens, Real Mona, Shortwood United, Whitfield Town) viram participantes.',
  f'RSSSF jam01, linhas 449-478: "\\"Jackie Bell Knockout Competition\\" 2000/01 [cup tournament for the Kingston and St. Andrew district]", logo depois de "Arnett Gardens (Kingston) Champions 2000/01" | SUGESTÃO: cortar o trecho no título "Jackie Bell" (a liga termina na final Arnett x Waterhouse); fonte: {R}tablesj/jam01.html; mexer em: coleta/jam-1/edicoes.py (fim do trecho: "Jackie Bell", "National Federation Cup")',
  f'{R}tablesj/jam01.html', 'media', 'coleta-concacaf', 'aberto')
a('JAM1-006', 'jam-1', 'C datas (ano errado)', '2007/08 (150 jogos); 2018/19 (100); 2023/24 (143); 2025/26 (231, 223 deles com data em 2027)', '—',
  'Datas com o ano trocado: depois de um jogo adiado de janeiro listado no meio de dezembro, o resto da temporada ganha +1 ano (2025/26 vai até 2027-12-29; 2023/24 até 2025-12-31); adiados de janeiro no começo da página ficam com o ano anterior (2025-01-29). Na aba Jogos a ordem sai errada.',
  f'RSSSF jam2026, linhas 142-163: "Round 10 [Dec 7] [Dec 8] [Jan 1] / Round 11 [Dec 10] ..." (o leitor faz dezembro->janeiro duas vezes); Wikipédia en "2025–26 Jamaica Premier League": temporada de set/2025 a mai/2026 | SUGESTÃO: datas da coluna data_proposta de revisao/CCC/datas_ano_errado.csv; fonte: {R}tablesj/jam2026.html; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler().fixa_data (o ano não passa de ano_fim; ano pelo mês em relação ao mês de início da temporada, não pela sequência) e reimportar as ligas',
  f'{R}tablesj/jam2026.html', 'media', 'coleta-concacaf', 'aberto')
a('JAM1-007', 'jam-1', 'C datas do mata-mata (herdadas)', '1998/99; 2001/02 a 2004/05; 2015/16; 2018/19; 2021; 2022; 2022/23; 2023/24; 2025/26', '—',
  'Quartas, semifinais, 3º lugar e final ficam com a data (e a rodada) do último jogo da liga: em 2022 os 10 jogos do mata-mata em 2022-06-12, rodada 22; em 2025/26 todos em 2027-05-06, rodada 39; a final de 2015/16 em 2016-04-18.',
  f'RSSSF jam2022, linhas 300-326: "First Legs [Jun 20]", "Second Legs [Jun 23]", "Third Place Match [Jul 3]", "Final [Jul 3]"; Wikipédia en "2015–16 National Premier League": final em 01/05/2016 | SUGESTÃO: data do título da perna ("First Legs [May 15]", "Final [Jun 11]") e sem rodada no mata-mata; lista em revisao/CCC/datas_mata_mata_herdadas.csv; fonte: {R}tablesj/jam2022.html; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler() (data no título) ou coleta/jam-1/ler_rsssf.py linhas()',
  f'{R}tablesj/jam2022.html', 'media', 'coleta-concacaf', 'aberto')
a('JAM1-008', 'jam-1', 'C fase fora da tabela sem "Desempate"', '2000/01 a 2012/13', '—',
  'A fase "Final de turno" (finais de meio de temporada com pontos de bônus) não conta na tabela, mas o nome não começa por "Desempate": o painel a trata como jogo comum (Corrida, Por clube, Jogos).',
  'Plano de coleta, seção 2.2: "os jogos extras ... que não contam na tabela ficam numa fase cujo nome começa por \\"Desempate\\"" | SUGESTÃO: renomear para "Desempate - final de turno" (ou o agente 1 aceitar uma lista de fases fora da tabela); fonte: docs/coleta/plano-de-coleta.md 2.2; mexer em: coleta/jam-1/ler_rsssf.py FASES',
  'docs/coleta/plano-de-coleta.md', 'baixa', 'coleta-concacaf', 'aberto')
a('JAM1-009', 'jam-1', 'C cobertura (fonte nova)', '2011/12', '—',
  '2011/12 entra só com a tabela (0 jogos).',
  'ogol tem o calendário da National Premier League 2011/2012 (edição 52890; página 2 baixada, com jogos desde 02/11/2011) | SUGESTÃO: completar os jogos pelo ogol (em lote, página a página; o ogol às vezes devolve a página de outra edição: conferir o título); fonte: https://www.ogol.com.br/edicao/national-premier-league-2011-2012/52890 ; mexer em: coleta/jam-1/edicoes.py (Edicao.ogol, como no can-1)',
  'https://www.ogol.com.br/edicao/national-premier-league-2011-2012/52890', 'baixa', 'coleta-concacaf', 'aberto')
a('JAM1-010', 'jam-1; cuw-1; tri-1; sur-1', 'F edições sem classificação somem do painel', 'jam-1 1978/79; cuw-1 1923/24, 1939, 1946; tri-1 1971; sur-1 1941/42, 1955', '—',
  'As edições abandonadas ou não terminadas, sem jogos e sem classificação, estão no banco mas não no painel: jam-1 52 edições no banco e 51 em EDS ("51 edições"); cuw-1 96 x 93; tri-1 113 x 112; sur-1 89 x 87. Some também o "abandonado, sem campeão".',
  'painel/dados/<slug>.js (EDS) x db/futebol.db (edicao) | SUGESTÃO: levar ao painel toda edição do banco (como o PN4-001 pede para o ED), com a nota "torneio abandonado, sem campeão" no lugar da tabela; mexer em: gerar_dashboard_v2.py edicoes_detalhe() e campeoes()',
  'painel/dados/jam-1.js', 'baixa', 'banco-painel', 'aberto')
a('JAM1-011', 'jam-1', 'F ordem das fases', '2000/01; 2004/05', '—',
  'No seletor de fases da aba Jogos, a "Terceira fase" vem antes da "Segunda fase" (ordem 3 e 4 no fases.csv).',
  'data/coleta/jam-1/pacote/fases.csv: "2000/01,3,Terceira fase" e "2000/01,4,Segunda fase" (o mesmo em 2004/05); pelas datas, a Segunda fase (2000-11-29 a 2001-01-07) vem antes da Terceira (2001-01-31 a 2001-04-25) | SUGESTÃO: ordem Primeira, Final de turno, Segunda, Terceira, mata-mata; mexer em: coleta/jam-1/importar.py (ordem das fases pela primeira linha/data de cada uma)',
  'data/coleta/jam-1/pacote/fases.csv', 'baixa', 'coleta-concacaf', 'aberto')
# ---------------- cuw-1
a('CUW1-001', 'cuw-1', 'B classificação (clube perdido)', '2009/10; 2010/11; 2013; 2014; 2015; 2016; 2017; 2018/19; 2019/20; 2021; 2022; 2025/26', 'S.U.B.T.',
  'No ar: o S.U.B.T. joga a fase regular inteira (18 a 20 jogos) e não está na classificação de 12 edições; quem vinha abaixo sobe uma posição (2013: Hubentut Fortuna 7º, Sithoc 8º, Vesta 9º) e os rebaixamentos do S.U.B.T. (10º em 2017 e 2025/26) somem. Não é repescagem contra a 2ª divisão, como o aviso do painel supunha.',
  f'RSSSF curacao2013, linha 27: " 7.SV SUBT (Kintjan, Willemstad) 18 4 8 6 15-17 20"; curacao2026: "10.SV SUBT (Kintjan, Willemstad) 18 1 2 15 16-61 5 Relegated"; nedant2010: " 8.SUBT (Kintjan, Willemstad) 20 5 5 10 22-43 20". A linha é lida pelo rsssf_concacaf.linha_tabela, mas some do tabelas_publicadas.csv (provável: a vírgula de "Kintjan, Willemstad") | SUGESTÃO: S.U.B.T. na classificação com os números da tabela (2013 7º; 2017 e 2025/26 10º, rebaixado...) e as posições de baixo corrigidas; fonte: {R}tablesc/curacao2013.html; mexer em: coleta/cuw-1/ler_rsssf.py linhas() (trocar "(Kintjan, Willemstad)" por "(Kintjan)") {CHK}',
  f'{R}tablesc/curacao2013.html', 'alta', 'coleta-concacaf', 'aberto')
a('CUW1-002', 'cuw-1', 'A/B classificação de edição abandonada', '2023/24', 'Undeba; Atlétiko Saliña; Centro Barber; Jong Colombia',
  'No ar: 2023/24 (abandonado, sem campeão) mostra só 3 clubes, Undeba 1º (ouro), Atlétiko Saliña 2º (prata; situação "vice" no pacote) e Centro Barber 3º (bronze); os outros 7 aparecem com "—".',
  f'RSSSF curacao2024, linhas 18-29, "Table at abandonment": 1.Jong Colombia 14 j 29, 2.Scherpenheuvel 28, 3.Centro Dominguito 27, 4.Inter Willemstad 26, 5.Jong Holland 23, 6.Victory Boys 18, 7.SUBT 16, 8.Undeba 15, 9.Saliña 8, 10.Barber 7; o pacote ficou só com as 3 linhas depois do SUBT | SUGESTÃO: a tabela inteira (10 clubes) sem campeão nem vice (situação vazia), com a nota "tabela no abandono"; e o painel não pintar pódio em edição sem campeão; fonte: {R}tablesc/curacao2024.html; mexer em: coleta/cuw-1/importar.py classificacao() (situação "vice" só com vice da lista) e o mesmo conserto do CUW1-001',
  f'{R}tablesc/curacao2024.html', 'alta', 'coleta-concacaf', 'aberto')
a('CUW1-003', 'cuw-1', 'C datas (ano errado)', '2003/04 (59 jogos); 2006/07 (90); 2010/11 (102)', '—',
  'Datas com o ano trocado (o defeito do JAM1-006): 2010/11 vai de 2010-11 a 2012-12 (98 jogos em 2012); 2006/07 até 2008-06; 2003/04 até 2005-12.',
  f'RSSSF curacao2011, nedant07 e nedant04 (datas sem ano; uma temporada por ano) | SUGESTÃO: lista revisao/CCC/datas_ano_errado.csv; fonte: {R}tablesc/curacao2011.html; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler().fixa_data e reimportar',
  f'{R}tablesc/curacao2011.html', 'media', 'coleta-concacaf', 'aberto')
a('CUW1-004', 'cuw-1', 'C data da final (herdada)', '2015; 2017; 2025/26 (provável também 2002/03, 2004/05, 2010/11)', '—',
  'A final fica com a data do último jogo do Kaya 4: 2015 Centro Dominguito 4-2 Centro Barber em 2015-10-03; 2017 Centro Dominguito 2-0 Scherpenheuvel em 2017-09-10; 2025/26 Scherpenheuvel 0-1 Inter Willemstad em 2026-05-25.',
  f'RSSSF curacao2015 linha 362 "[Oct 25, Stadion Ergilio Hato, Willemstad]"; curacao2017 linha 355 "[Sep 17, Stadion dr. Antoine Maduro, ...]"; curacao2026 "[May 31, Stadion Ergilio Hato]" (data com estádio no colchete não é lida) | SUGESTÃO: 2015-10-25, 2017-09-17, 2026-05-31; fonte: {R}tablesc/curacao2026.html; mexer em: coleta/comum-concacaf/rsssf_concacaf.py achar_data/_linha_de_data (aceitar "[Mon D, estádio]")',
  f'{R}tablesc/curacao2026.html', 'media', 'coleta-concacaf', 'aberto')
a('CUW1-005', 'cuw-1', 'B classificação incompleta (fonte com J e pontos)', '1980 (e 1993, 1994)', 'Jong Holland; Undeba; Victory Boys',
  '1980 tem só campeão (S.U.B.T.) e vice (Sithoc); os semifinalistas Jong Holland e Undeba ficam "fora da classificação" e os outros quatro clubes não aparecem.',
  f'RSSSF nedant80, linhas 38-48: tabela da fase regular com J e pontos dos 8 (Jong Holland 32, S.U.B.T. 27, Undeba 23, Sithoc 22, Victory Boys 19, Jong Colombia 18, Scherpenheuvel 17, Centro Dominguito 10, rebaixado) | SUGESTÃO: classificação pelo D-02 (S.U.B.T., Sithoc, Jong Holland, Undeba, depois a tabela) com J e pontos (como o par-1; exibição: PN4-006); o mesmo em 1993 e 1994 se a página tiver a tabela; fonte: {R}tablesn/nedant80.html; mexer em: coleta/cuw-1/importar.py classificacao() (aceitar tabela só com J e pontos)',
  f'{R}tablesn/nedant80.html', 'media', 'coleta-concacaf', 'aberto')
a('CUW1-006', 'cuw-1', 'A campeões (fontes divergem)', '1946 a 1980', 'S.U.B.T.; Jong Holland; Jong Colombia',
  'Banco = lista atual da RSSSF (92 títulos: S.U.B.T. 18, Jong Holland 17, Jong Colombia 11).',
  'Wikipédia en "Curaçao Promé Divishon" (cópia da RSSSF de 2011) e nl "Sekshon Pagá" dão outras temporadas e atribuições entre 1946 e 1980 (ex.: en 1975–76 SUBT, 1977–78 SUBT, 1978–79 Jong Colombia; nl SUBT 19 e Jong Holland 13). A RSSSF foi revista depois (Amigoe di Curaçao) e é a fonte mais trabalhada | SUGESTÃO: manter; nada a mexer',
  f'{W}Curaçao_Promé_Divishon', 'baixa', 'coleta-concacaf', 'nao-e-erro')
# ---------------- hai-1
a('HAI1-001', 'hai-1', 'C datas (ano errado)', '2005/06 Ouverture (56 jogos); 2005/06 Troisième phase (122); 2025/26 Ouverture (54, com datas em 2027)', '—',
  'A Troisième phase de 2005/06 está toda em ago-nov/2005 (foi jogada em ago-nov/2006, depois do Fermeture de mar-mai/2006); o Ouverture 2005/06 vai até 2007-02; o Ouverture 2025/26 até 2027-12-25.',
  f'RSSSF haiti06, linhas 524-528: "Deuxième Phase (Third Phase) ... two seasons are compressed into one season of three phases ... 2007 championship to start in January"; haiti2026 (datas sem ano) | SUGESTÃO: lista revisao/CCC/datas_ano_errado.csv; fonte: {R}tablesh/haiti06.html; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler().fixa_data e, na Troisième phase, coleta/hai-1/edicoes.py TORNEIOS (ano de início do trecho = 2006)',
  f'{R}tablesh/haiti06.html', 'media', 'coleta-concacaf', 'aberto')
a('HAI1-002', 'hai-1', 'C datas do mata-mata (herdadas)', '2015 Clôture; 2017 Ouverture; 2018 Clôture', '—',
  'Quartas, semifinais e finais com a data do último jogo da fase de liga (ex.: 2017 Ouverture, 10 jogos em 2017-06-04).',
  f'RSSSF haiti2017, linhas 249-262: "Quarterfinals / First Legs [Jun 7]", "Semifinals / First Legs [Jun 14]" | SUGESTÃO: datas do título da perna; lista em revisao/CCC/datas_mata_mata_herdadas.csv; fonte: {R}tablesh/haiti2017.html; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler() (o conserto do JAM1-007)',
  f'{R}tablesh/haiti2017.html', 'media', 'coleta-concacaf', 'aberto')
a('HAI1-003', 'hai-1', 'A edição faltando (a confirmar)', '2025/26 Clôture', 'Violette',
  'O banco tem só o 2025/26 Ouverture (Violette); não há o Clôture 2025/26.',
  f'Wikipédia en "Ligue Haïtienne", "Previous winners": "2025–26 C Violette AC" (Violette com 9 títulos, o último "2025–26 C"); a página da RSSSF guardada (haiti2026, atualizada em 17/02/2026) e a lista haitichamp não têm o Clôture | SUGESTÃO: confirmar numa 2ª fonte (ogol, FHF, Le Nouvelliste) e baixar de novo a haiti2026; se confirmado, edição "2025/26 Clôture", campeão Violette; fonte: {W}Ligue_Haïtienne; mexer em: coleta/hai-1/edicoes.py lista()/TORNEIOS',
  f'{W}Ligue_Haïtienne', 'alta', 'coleta-concacaf', 'aberto')
a('HAI1-004', 'hai-1', 'A campeão (fontes divergem) — decisão', '1996', 'Aigle Noir; Racing des Gonaïves',
  'Campeão de 1996: Aigle Noir (lista da RSSSF).',
  "RSSSF haitichamp, nota [*2]: \"according to other sources Racing FC (Gonaïves) won the 1996 title by beating Tempête in the final but this appears incorrect\"; Wikipédia en \"Ligue Haïtienne\" e fr \"Championnat d'Haïti de football\": 1996 Racing FC (Gonaïves) | SUGESTÃO: decisão do Guilherme (D-CCC-02); recomendação: manter a RSSSF e pôr a divergência na observação da edição; mexer em: coleta/hai-1/explicacoes.py",
  f'{R}tablesh/haitichamp.html', 'baixa', 'coleta-concacaf', 'aberto')
a('HAI1-005', 'hai-1', 'E identidade (cidade)', '2013; 2014', 'Victory',
  'Um cadastro "Victory" (Port-au-Prince) de 1954 a 2014.',
  f'RSSSF haiti2013 e haiti2014: "Victory SC (Jacmel)"; as páginas de 2008 a 2012 e a lista de campeões: "Victory SC (Port-au-Prince)". Pela regra do plano, mudança de cidade = outro clube | SUGESTÃO: confirmar (FHF, imprensa); se o de 2013-2014 for de Jacmel, cadastro próprio ("Victory de Jacmel"); fonte: {R}tablesh/haiti2014.html; mexer em: coleta/hai-1/clubes_hai.py REGRAS',
  f'{R}tablesh/haiti2014.html', 'baixa', 'coleta-concacaf', 'aberto')
# ---------------- tri-1
a('TRI1-001', 'tri-1', 'A/B vice e classificação (clube perdido)', '1999; 2004; 2006; 2007; 2008; 2009; 2010/11', 'W Connection',
  'No ar: o W Connection joga a temporada inteira e não está na classificação de 7 edições; o vice sai errado em 2004 (San Juan Jabloteh), 2006 (San Juan Jabloteh) e 2008 (Caledonia AIA), e as posições de baixo sobem (em 2007, 2009 e 2010/11 o W Connection foi 4º).',
  f'RSSSF trin04 linha 219 " 2.Vibe CT 105 W Connection (Couva) 26 15 6 5 67-26 51"; trin06 linha 17 " 2.Vibe CT 105 W Connection 27 16 6 5 51-20 54"; trin08 linha 19 " 1.Vibe CT 105 W Connection 27 19 4 4 53-18 61"; Wikipédia en "List of Trinidad and Tobago football champions": vice 2004 W Connection (41), 2006 W Connection (54), 2008 W Connection (72) | SUGESTÃO: W Connection na classificação; vice 2004, 2006 e 2008 = W Connection; fonte: {W}List_of_Trinidad_and_Tobago_football_champions; mexer em: coleta/tri-1/ler_rsssf.py linhas() (patrocinador "Vibe CT 105" com número) e clubes_tri.py {CHK}',
  f'{W}List_of_Trinidad_and_Tobago_football_champions', 'alta', 'coleta-concacaf', 'aberto')
a('TRI1-002', 'tri-1', 'B classificação (tabela agregada)', '2004; 2006; 2007; 2008; 2009', 'Joe Public; Caledonia AIA; W Connection',
  'A classificação usa a tabela da fase regular (27 jogos) e só o campeão com a soma (2006: Joe Public 32 j 65 pts, os outros 27 j); o vice de 2007 sai Caledonia AIA.',
  f'RSSSF trin07, linhas 354-363, "Big Six / Final Table": San Juan Jabloteh 62 (campeão), Joe Public 57, W Connection 55, Caledonia AIA 55...; trin06 linha 303 e trin09 linha 277 "Aggregate Final Table"; trin04 linha 217; Wikipédia en (lista): vice 2007 Joe Public 57, 2008 W Connection 72 | SUGESTÃO: classificação = tabela agregada (fase regular + Big Six/Super Six) quando a página a traz (ou a soma dos jogos), na ordem dela; vice 2007 Joe Public; fonte: {R}tablest/trin07.html; mexer em: coleta/tri-1/importar.py classificacao() (preferir a tabela "Aggregate"/"Big Six Final Table" de 32 jogos)',
  f'{R}tablest/trin07.html', 'alta', 'coleta-concacaf', 'aberto')
a('TRI1-003', 'tri-1', 'A/B vice e classificação (tabela parcial)', '1999', 'San Juan Jabloteh; Joe Public; W Connection',
  'Vice San Juan Jabloteh; classificação de 7 clubes com 10 a 12 jogos (a tabela do meio da temporada).',
  f"RSSSF trin99, linhas 10-22 e 112-116, \"Final Table\": Defence Force 28 j 64, Joe Public 55, Williams Connection 55, San Juan Jabloteh 53, Doc's Khelwalaas 41, Police 23, Futgof 18, Point Fortin CC 13 (excluído); a \"Table:\" das linhas 99-108 é parcial; Wikipédia en (lista): vice Joe Public | SUGESTÃO: classificação = Final Table (J e pontos; Point Fortin no fim, excluído); vice Joe Public; fonte: {R}tablest/trin99.html; mexer em: coleta/tri-1/importar.py classificacao() (preferir a tabela de mais jogos, mesmo só com pontos)",
  f'{R}tablest/trin99.html', 'alta', 'coleta-concacaf', 'aberto')
a('TRI1-004', 'tri-1', 'A/B vice e punição inventada', '1908', 'Local Forces; Casuals',
  'No ar: vice Local Forces, 2º com 19 pontos e "ajuste de pontos +10" (punição/bônus que não existe); Casuals em 3º.',
  f'RSSSF trin1908: " 1.Clydesdale 11 9 1 1 23- 4 19 / 2.Casuals 11 8 1 2 39- 8 17 / 3.Local Forces 10 4 1 5 19- ? 9" (gols contra desconhecidos; o leitor tomou 19 por pontos) e "[*] includes championship play-off between Clydesdale and Casuals"; Wikipédia en (lista): vice Casuals | SUGESTÃO: 2º Casuals (17), 3º Local Forces (9, GC vazio, sem ajuste); fonte: {R}tablest/trin1908.html; mexer em: coleta/tri-1/ler_rsssf.py CONSERTA_TEXTO ("19- ?") ou a tabela à mão em importar.py',
  f'{R}tablest/trin1908.html', 'alta', 'coleta-concacaf', 'aberto')
a('TRI1-005', 'tri-1', 'B classificação (clube perdido)', '2023/24; 2024/25; 2025/26', '1976 FC Phoenix',
  'O 1976 FC Phoenix joga as 20-22 rodadas e não está na classificação (2023/24: era 6º com 27 pts; do 6º para baixo as posições sobem).',
  f'RSSSF trin2024 linha 23: " 6.1976 FC Phoenix 20 8 3 9 33-37 27 [P]"; rsssf_concacaf.linha_tabela devolve None para nome que começa por número | SUGESTÃO: o clube nas três edições; fonte: {R}tablest/trin2024.html; mexer em: coleta/tri-1/ler_rsssf.py linhas() (o "ano no fim do nome" também nas linhas de tabela) {CHK}',
  f'{R}tablest/trin2024.html', 'alta', 'coleta-concacaf', 'aberto')
a('TRI1-006', 'tri-1', 'C jogo da 2ª divisão na 1ª', '2023', '1976 FC Phoenix; Petit Valley/Diego Martin United',
  'A edição 2023 tem uma fase "Final" com 1976 FC Phoenix 2-1 Petit Valley/Diego Martin United; os dois clubes não jogaram a 1ª divisão em 2023.',
  f'RSSSF trin2023, linhas 266-272: seção "Tier 2": "Final / 1976 FC Phoenix 2-1 Petit Valley/Diego Martin United / NB: 1976 FC Phoenix promoted" | SUGESTÃO: tirar o jogo (fim do trecho no título "Tier 2"); fonte: {R}tablest/trin2023.html; mexer em: coleta/tri-1/edicoes.py (fim do trecho)',
  f'{R}tablest/trin2023.html', 'media', 'coleta-concacaf', 'aberto')
a('TRI1-007', 'tri-1', 'A/B classificação e vice (a fonte tem a tabela)', '1998', "Caledonia AIA; Queen's Park de Port of Spain",
  'Só o campeão (Joe Public); sem vice; os outros 11 clubes aparecem "fora da classificação".',
  f"RSSSF trin98, linhas 11-24, \"Final Table\": 1.Joe Public 51, 2.Caledonia AIA 45, 3.Queen's Park 44, 4.San Juan Jabloteh 36, depois a ordem do 5º ao 12º (Defence Force, Uprising Youths, United Petrotrin, Point Fortin, Superstar Rangers, Carib, Fire Services, Central Falcons); Wikipédia en (lista): vice Caledonia AIA | SUGESTÃO: classificação com as 12 posições (pontos dos 4 primeiros), vice Caledonia AIA; fonte: {R}tablest/trin98.html; mexer em: coleta/tri-1/importar.py classificacao()",
  f'{R}tablest/trin98.html', 'media', 'coleta-concacaf', 'aberto')
a('TRI1-008', 'tri-1', 'A campeão (liga rival x liga da federação) — decisão', '1982; 1983', 'ASL Sports; Defence Force',
  'Campeão de 1982 e 1983: ASL Sports (campeão da TTPSL, liga profissional rival).',
  f'RSSSF trin82: "TTFA National League 1982" (participantes, entre eles Defence Force) e, à parte, "Trinidad and Tobago Premier Soccer League (TTPSL) 1982 / NB: rival league / ASL Sports [champions]"; trinchamp nota [*3] "champions of rival professional league"; Wikipédia en "List of Trinidad and Tobago football champions": 1982 e 1983 Defence Force (vice Forest Reserve Estate Police) | SUGESTÃO: decisão do Guilherme (D-CCC-01): a liga da federação (Defence Force; a ASL na observação) ou manter a RSSSF; mexer em: coleta/tri-1/edicoes.py lista()',
  f'{W}List_of_Trinidad_and_Tobago_football_champions', 'alta', 'coleta-concacaf', 'aberto')
a('TRI1-009', 'tri-1', 'C datas (ano errado)', '2003 (24 jogos); 2010/11 (100); 2012/13 (61); 2015/16 (110); 2025/26 (96, com datas em 2027)', '—',
  'Datas com ano trocado: 2010/11 inteira um ano à frente (2011-04-23 a 2012-02-01); 2025/26 até 2027-04-06; em 2003, jogos de nov-dez/2003 gravados em 2004.',
  f'Wikipédia en "2010–11 TT Pro League": "season began on 23 April 2010 and ended on 1 February 2011"; RSSSF trin03: "Round 26 [Oct 29] [Dec 3] [Jan 25] / Round 27 [Nov 2]" | SUGESTÃO: lista revisao/CCC/datas_ano_errado.csv; fonte: {W}2010–11_TT_Pro_League; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler().fixa_data (inclusive a regra "começa a página já no ano seguinte", que jogou 2010/11 para 2011)',
  f'{W}2010–11_TT_Pro_League', 'media', 'coleta-concacaf', 'aberto')
a('TRI1-010', 'tri-1', 'A vices antigos (fonte nova)', '1908 a 1998 (81 edições sem vice)', '—',
  '81 edições sem vice (a lista da RSSSF não traz o vice).',
  f'Wikipédia en "List of Trinidad and Tobago football champions" traz vice e 3º de quase todos os anos (ex.: 1913 Clydesdale, 1946 Sporting Club, 1965 Shamrock, 1997 Joe Public; "Unknown" em 1912 e 1919-1930) | SUGESTÃO: preencher o vice pela lista da Wikipédia, conferindo com as páginas trinAAAA da RSSSF quando houver; fonte: {W}List_of_Trinidad_and_Tobago_football_champions; mexer em: coleta/tri-1/edicoes.py lista()',
  f'{W}List_of_Trinidad_and_Tobago_football_champions', 'baixa', 'coleta-concacaf', 'aberto')
a('TRI1-011', 'tri-1', 'A nome da época', '2023 a 2025/26', '—',
  'Edições de 2023 em diante com o nome "Professional League 2023" etc.',
  f'Wikipédia en "TT Premier Football League": a liga é a TT Premier Football League (TTPFL) desde 2023 | SUGESTÃO: nome_oficial "TT Premier Football League 2023" etc.; mexer em: coleta/tri-1/edicoes.py (nome por época)',
  f'{W}TT_Premier_Football_League', 'baixa', 'coleta-concacaf', 'aberto')
# ---------------- sur-1
a('SUR1-001', 'sur-1', 'A vice', '1966', 'Robinhood; Leo Victor',
  'No ar: vice Robinhood (2º, prata no Pódio).',
  f'RSSSF suri66, linhas 61-65: "Top Final Table: 1.Transvaal Champions / . / 6.Robinhood 16 6 4 6 36-28 16" (o Robinhood foi 6º; o pacote renumerou a linha como 2º); Wikipédia en "SVB Eerste Divisie": 1966 Transvaal, runner-up Leo Victor | SUGESTÃO: vice Leo Victor (confirmar numa 2ª fonte: De West / De Ware Tijd) ou sem vice; Robinhood 6º; fonte: {W}SVB_Eerste_Divisie; mexer em: coleta/sur-1/importar.py classificacao() (manter a posição da página, sem renumerar)',
  f'{R}tabless/suri66.html', 'alta', 'coleta-concacaf', 'aberto')
a('SUR1-002', 'sur-1', 'B classificação (clube perdido)', '1999/00; 2025/26', 'SV Moengotapoe; De Rest; Transvaal de Paramaribo',
  '1999/00: SV Moengotapoe (8º) e De Rest (14º, rebaixado) jogam a temporada e não estão na classificação (12 de 14). 2025/26: o Transvaal (5º da fase regular) não está na classificação (8 de 9).',
  f'RSSSF suri00, linhas 18-25: " 8. SV Moengotapoe 26 9 7 9 34-37 34", "14. De Rest 26 1 3 21 35-97 6 Relegated" (espaço depois do ponto); suri2026: " 5.Transvaal 24 8 5 10 31-32 30" (V+E+D = 23: erro da página; 30 pts = 8-6-10) | SUGESTÃO: incluir os três com os números da página (Transvaal 24 j 8-6-10, 31-32, 30, correção anotada); fonte: {R}tabless/suri00.html e suri2026.html; mexer em: coleta/sur-1/ler_rsssf.py linhas() e CORRECOES (linha do Transvaal) {CHK}',
  f'{R}tabless/suri00.html', 'alta', 'coleta-concacaf', 'aberto')
a('SUR1-003', 'sur-1', 'B classificação menor que a tabela da página', '1963/64; 1973/74; 1975/76 (talvez 1956, 1957/58, 1961, 1969, 1976/77)', 'Coronie Boys; N.A.K.S.; Tuna; Fortuna; Shanti Del; Santos de Nickerie',
  '1963/64 (73 de 73 jogos) tem só 3 clubes na classificação, e Coronie Boys e N.A.K.S., rebaixados, ficam sem posição; 1975/76 tem 6 de 10 (os 4 do Groep B ficam fora); 1973/74 tem 5 de 10.',
  f'RSSSF suri63, linhas 156-209 ("Reported Table (Dec 16)" com os 9, "Top Final Table" com os 3 de cima, "Relegated: Coronie Boys, N.A.K.S."); suri75, linhas 136-147 (tabela de 10 da 1ª fase; os 4 de baixo foram à promoção/rebaixamento); suri73 "Table (Jan 8, 1974)" com 10 | SUGESTÃO: D-02: os de cima pela tabela final, os outros pela tabela completa da página (ou pela soma dos jogos, quando completos), com o rebaixamento; fonte: {R}tabless/suri63.html; mexer em: coleta/sur-1/importar.py classificacao() e _PARCIAIS',
  f'{R}tabless/suri63.html', 'media', 'coleta-concacaf', 'aberto')
a('SUR1-004', 'sur-1', 'C datas (ano errado)', '2006/07 (92 jogos); 2007/08 (114); 2018/19 (238); 2019/20 (60)', '—',
  'Datas com ano trocado: 2018/19 quase inteira em 2020 (232 jogos de jan a dez/2020); 2019/20 (parada pela pandemia em mar/2020) vai até 2021-03; 2007/08 até 2009-12.',
  f'RSSSF suri2019, linhas 42-60: "Round 1 [Nov 1] ... [Mar 16] / Round 2 [Nov 10] ..." (o adiado de março faz a virada cedo); Wikipédia en "SVB Eerste Divisie": 2019–20 "not finished due to COVID-19" | SUGESTÃO: lista revisao/CCC/datas_ano_errado.csv; fonte: {R}tabless/suri2019.html; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler().fixa_data',
  f'{R}tabless/suri2019.html', 'media', 'coleta-concacaf', 'aberto')
a('SUR1-006', 'sur-1', 'C jogo-exibição dentro da edição', '1976/77; 1977/78', 'Robinhood; Leo Victor; Voorwaarts',
  'Dois jogos do "Wedstrijd van het Jaar" (repetição festiva de um jogo da temporada anterior, antes da temporada seguinte) entram como jogos da liga: 1976/77 Robinhood 0-1 Leo Victor (1978-05-27, "Fase única") e 1977/78 Robinhood 2-1 Voorwaarts (1979-05-07, como fase "Grupo do rebaixamento"). Em 1977/78 a final (ida e volta) ficou com a data 1979-03-12 nos dois jogos.',
  f'RSSSF suri77, linhas 140-147: "Wedstrijd van het Jaar 1978 / NB: as curtain raiser for the new season, a match from the 1977 season was selected as \\"match of the year\\" and replayed ... may be compared to later \\"Super Cup\\" matches / [May 7] Robinhood 2-1 Voorwaarts"; suri76, linhas 99-108 (o de 1977); final de 1977/78: "First Leg [Mar 22]", "Second Leg [Mar 29]" (linhas 127-135) | SUGESTÃO: tirar os dois jogos (fim do trecho no título "Wedstrijd van het Jaar"; o mesmo título existe em suri66, 75, 78, 79, 83 e 84) e datar a final 1979-03-22 e 1979-03-29; fonte: {R}tabless/suri77.html; mexer em: coleta/sur-1/edicoes.py (fim do trecho)',
  f'{R}tabless/suri77.html', 'media', 'coleta-concacaf', 'aberto')
a('SUR1-005', 'sur-1', 'A campeão (fontes divergem)', '2007/08', 'Inter Moengotapoe; Boskamp',
  'Campeão 2007/08: Inter Moengotapoe.',
  'Wikipédia en "SVB Eerste Divisie" dá Boskamp; a RSSSF (lista e suri08, linha 19: " 1.Inter Moengotapoe 22 12 7 3 38-27 43 Champions"; Boskamp 3º) confirma o banco | SUGESTÃO: manter',
  f'{R}tabless/suri08.html', 'baixa', 'coleta-concacaf', 'nao-e-erro')

with open(sys.argv[1], 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte',
                'gravidade', 'quem_corrige', 'situacao'])
    w.writerows(A)
print(len(A), Counter(x[8] for x in A if x[10] == 'aberto'), Counter(x[1].split(';')[0] for x in A))
