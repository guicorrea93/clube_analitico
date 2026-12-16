"""Revisão AUS1: grava SCRATCH/RC6/achados_AUS1.csv (formato do briefing). Uso (raiz): python -I revisao/AUS1/gera_csv.py"""
import csv
import os

SCRATCH = r'C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6'
OZ = 'https://www.ozfootball.net/ark/NSL/'
RS = 'https://www.rsssf.org/tablesa/'
TM = 'https://www.transfermarkt.com/a-league-men/gesamtspielplan/wettbewerb/AUS1/saison_id/'
DE = 'https://de.wikipedia.org/wiki/Liste_der_Meister_der_National_Soccer_League'
C = 'aus-1'
A = []


def a(item, edicao, clube, painel, fonte_diz, fonte, grav, quem='coleta-asia', sit='aberto'):
    A.append(dict(id=f'AUS1-{len(A) + 1:03d}', competicao=C, item=item, edicao=edicao, clube=clube, o_que_esta_no_painel=painel,
                  o_que_a_fonte_diz=fonte_diz, fonte=fonte, gravidade=grav, quem_corrige=quem, situacao=sit))


a('B classificação (D-02)', '1984 a 2025/26 (26 temporadas) e 2002/03', 'vários',
  'Classificação = campeão e vice em cima e o resto pela tabela da fase regular, com os números só da fase regular. '
  '62 posições fora da ordem da D-02 em 26 temporadas (lista em revisao/AUS1/d02.txt), ex.: 2009/10 Gold Coast 3º e '
  'Wellington 4º; 2019/20 Wellington 3º, Brisbane 4º, Western United 5º, Perth 6º; 2020/21 Central Coast 3º, Brisbane 4º, '
  'Adelaide 5º, Macarthur 6º; 1994/95 Sydney United 3º e South Melbourne 6º; 1995/96 Sydney Olympic 3º e Adelaide City 5º. '
  '2002/03: depois do campeão e do vice, Parramatta 3º, Newcastle 4º, Adelaide City 5º, Northern Spirit 6º (fase regular), '
  'embora o "Grupo do título" (29 jogos no pacote) tenha outra ordem.',
  'D-02 A (22/11): campeão e vice; depois a última fase de liga; depois os eliminados por fase alcançada e, na mesma fase, '
  'pelos pontos da campanha toda; números = soma de todos os jogos da edição (a usa-1, MLS, já faz assim: "RSSSF + jogos da '
  'fase final"). 2002/03: tabela publicada do Championship Playoff (RSSSF aus03, com o bônus [3] Perth e [6] Olympic): 3 '
  'Adelaide City Force 17, 4 Parramatta 13, 5 Northern Spirit 8, 6 Newcastle United 7 (D-74). | SUGESTÃO: ordem pela fase '
  'alcançada (perdedor da Preliminar/semifinal 3º-4º, perdedor da semifinal menor e eliminatórias depois, cada grupo pelos '
  'pontos da campanha toda) e números com os jogos da fase final somados; 2002/03 com o Grupo do título logo depois do vice; '
  'fonte: https://www.rsssf.org/tablesa/aus03.html ; mexer em: coleta/aus-1/importar.py, classificacao() (hoje só puxa o '
  'campeão e o vice: "topo = [camp, vice]") e tabela() (só a fase "Liga").',
  'https://www.rsssf.org/tablesa/aus03.html ; https://www.rsssf.org/tablesa/aus2020.html ; docs/revisao/decisoes-guilherme.md (D-02, D-74)',
  'alta')
a('B classificação', '1994/95', 'os 13 clubes',
  'Tabela da Wikipédia lida sem as colunas de vitória e derrota nos pênaltis: Melbourne Knights 20 jogos 16-0-4 56-25 48 '
  'pts; Adelaide City 20 16-0-4 48; Sydney United 19 15-0-4 45; Falcons 2000 13 8-0-5 24... (jogos = só V+D; pontos = 3V); '
  'pontos_vitoria 3 em edicoes.csv.',
  'Vitória 4, vitória nos pênaltis 2, derrota nos pênaltis 1. RSSSF (aushist, 1994/95): "Melbourne Knights 24 16 2 2 4 56 25 '
  '70; Adelaide City 24 16 1 3 4 41 20 69; Sydney United 24 15 3 2 4 34 19 68; Morwell Falcons 24 8 4 7 5 41 37 47..." e "NB: '
  'wins give 4 points, draws won on shootouts 2, draws lost on shootouts 1"; a Wikipédia en tem as colunas OTwin/OTloss com os '
  'mesmos números. | SUGESTÃO: 24 jogos por clube, empates = vitórias + derrotas nos pênaltis (com os pênaltis na '
  'observação ou em ajuste_pontos), pontos 70, 69, 68, 47, 45, 44, 41, 38, 37, 35, 34, 33, 28; pontos_vitoria 4 e a regra na '
  'observação; fonte: https://www.rsssf.org/tablesa/aushist.html ; mexer em: coleta/aus-1/fontes.py wiki_tabela() (ler '
  'OTwin_/OTloss_) e importar.py tabela_da_wiki() ("pontos": 3 * v + e), ou ler a linha da aushist (8 números) em ler_rsssf.py.',
  'https://www.rsssf.org/tablesa/aushist.html ; https://en.wikipedia.org/wiki/1994%E2%80%9395_National_Soccer_League', 'alta')
a('C jogos (fase final)', '1997/98, 1998/99, 2000/01', 'vários',
  'Sem os jogos da fase final em 1997/98 e 1998/99 (fases só "Liga") e com 4 dos 9 em 2000/01 (só a "Eliminatória"): faltam '
  'as semifinais, a Preliminar e a Grand Final (South Melbourne 2-1 Carlton 16/05/1998; South Melbourne 3-2 Sydney United '
  '30/05/1999; Wollongong 2-1 South Melbourne 03/06/2001). Por isso essas edições não têm "campeão (venceu a Grand Final)" nem '
  'a nota de Premier (1998/99 Sydney United, 2000/01 South Melbourne). O relatório da coleta diz "fase final de todas".',
  'As páginas da RSSSF têm a fase final inteira (aus98 9 jogos, aus99 9, aus01 9); o leitor marca os jogos como "fora" porque '
  'a seção "Topscorers Regular Season" vem antes da "Finals Series" (em 2000/01, depois do "Minor Semifinal [May 19,20]"). O '
  'ozfootball (Playoff.html de cada temporada) confirma. | SUGESTÃO: importar os 23 jogos; fonte: '
  'https://www.rsssf.org/tablesa/aus98.html , aus99.html , aus01.html ; mexer em: coleta/aus-1/ler_rsssf.py pagina() (o '
  '"fora" que FORA_DA_LIGA liga e não desliga na "Finals Series"/"Championship Playoff") e conferir com fontes.rsssf_jogos().',
  'https://www.rsssf.org/tablesa/aus98.html ; https://www.rsssf.org/tablesa/aus99.html ; https://www.rsssf.org/tablesa/aus01.html',
  'media')
a('C datas', '1983, 1984, 1985, 1987, 1992/93, 1996/97, 1997/98, 1999/00', 'vários',
  '436 jogos sem data: 1996/97 (182) e 1997/98 (182) inteiras, 1987 (30), fases finais de 1984 (12), 1985 (12) e 1992/93 (8), '
  '1999/00 (9); 1983 St George 2-1 APIA Leichhardt com "0000-00-00". E 78 jogos de 1996/97 e 1997/98 com a data do grupo '
  'seguinte gravada em gols_texto (ex.: 1996/97 Newcastle Breakers 6-1 West Adelaide com "12 Oct 96"; 1997/98 Newcastle '
  'Breakers 3-2 Sydney Olympic com "20 Dec 97").',
  'A RSSSF de 1996/97 e 1997/98 escreve a data "[11 Oct 96]" (dia, mês, ano de 2 dígitos), que o leitor não lê; o ozfootball '
  'dá as datas dos jogos de 1983 a 1993/94 e das rodadas de 1996/97 a 2000/01 (ex.: St George 2-1 APIA em 30/09/1983, rodada '
  '20; final de 1984 em 24/10 e 28/10/1984). | SUGESTÃO: ler "[dd Mon yy]" e completar as outras pelo ozfootball (D da '
  'decisão AUS1-D1); fonte: https://www.rsssf.org/tablesa/aus97.html , https://www.ozfootball.net/ark/NSL/1983/1983NSLResults.html ; '
  'mexer em: coleta/aus-1/ler_rsssf.py _data() (formato "[11 Oct 96]") e explicacoes.py (data do jogo de 1983).',
  'https://www.rsssf.org/tablesa/aus97.html ; https://www.rsssf.org/tablesa/aus98.html ; https://www.ozfootball.net/ark/NSL/1983/1983NSLResults.html',
  'media')
a('D artilheiros', '1988, 1991/92, 1992/93, 1993/94', 'vários',
  'artilheiros.csv com 6 linhas, todas da soma dos gols com autor da FASE FINAL (6 a 9 jogos): 1988 Nastevski 3; 1991/92 '
  'Veart 3; 1992/93 S Maxwell, A Harper e D Mori 3; 1993/94 Brad Hassell 3. As outras 43 temporadas sem artilheiro.',
  'Artilheiro da temporada (ozfootball "Top Goalscorers" e infobox da Wikipédia en): 1988 Frank Farina (Marconi) 17; 1991/92 '
  'Tim Bredbury (Sydney Olympic) e Kimon Taliadoros (South Melbourne) 15; 1992/93 Francis Awaritefe (South Melbourne) 19; '
  '1993/94 Mark Viduka (Melbourne Knights) 17 no oz e 16 na en. Pela D-75 entram onde as duas fontes conferem: 1977 Deans 16, '
  '1978 Boden e Eaton 14, 1979 Jankovics 18, 1980 Cole 21, 1981 Cole 16, 1982 Kosmina 23, 1983 Brown 16, 1984 Brown 22, 1988, '
  '1989/90 Seal 15, 1990/91 Seal 19, 1991/92, 1992/93, 1994/95 Viduka 18, 1995/96 Mori 31, 1996/97 Zdrilic 21, 1997/98 Mori 19 '
  '(também RSSSF), 1998/99 Cardozo 18 (também RSSSF), 2002/03 Mori 24, 2003/04 Milicic 20 (lista em revisao/AUS1/artilheiros.txt; '
  '1985, 1986, 1987, 1989, 1993/94, 2000/01 divergem). | SUGESTÃO: apagar as 6 linhas e importar as 20 temporadas que '
  'conferem; fonte: https://www.ozfootball.net/ark/NSL/1988/1988NSLGoalscorers.html ; mexer em: coleta/aus-1/importar.py (a '
  'soma dos gols com autor que gera artilheiros.csv) e uma lista nova em explicacoes.py.',
  'https://www.ozfootball.net/ark/NSL/1988/1988NSLGoalscorers.html ; https://en.wikipedia.org/wiki/1988_National_Soccer_League',
  'media')
a('B classificação', '1990/91', 'Wollongong United',
  'Linha do Wollongong United (Wollongong Makedonia), 14º: 3 jogos, V/E/D e gols vazios, 9 pontos.',
  'RSSSF aushist: "Wollongong Makedonia26     3        9      14       23-53   15" (o nome colado no número de jogos); '
  'ozfootball: 26 jogos 3-9-14 23-53 15 pts. | SUGESTÃO: 26, 3, 9, 14, 23, 53, 15; fonte: '
  'https://www.ozfootball.net/ark/NSL/9091/199091NSLTable.html ; mexer em: coleta/aus-1/ler_rsssf.py (regex da tabela da '
  'aushist: aceitar o número colado ao nome) ou explicacoes.CONSERTA_TEXTO.',
  'https://www.rsssf.org/tablesa/aushist.html ; https://www.ozfootball.net/ark/NSL/9091/199091NSLTable.html', 'media')
a('B rebaixados', '1979, 1981, 1984, 1985, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94', 'vários',
  '12 rebaixados sem a marca (só 6 marcados em 49 edições: Mooroolbark 1977, St George 1980, Heidelberg 1987, Brunswick e '
  'Brisbane Lions 1988, Footscray e Heidelberg 1989). Faltam: 1979 Sydney Olympic; 1981 Blacktown City; 1984 Parramatta FC; '
  '1985 Penrith City; 1989/90 West Adelaide e Blacktown City; 1990/91 Sunshine George Cross, Wollongong United e St George; '
  '1991/92 APIA Leichhardt; 1992/93 Preston Lions; 1993/94 Newcastle Breakers. Herdado de THA1-015 / MAS1-003.',
  'RSSSF aushist: "Relegated: Blacktown" (1981), "Relegated: Blacktown and West Adelaide" (1989/90), "Relegated: Sunshine '
  'George Cross, Wollongong Makedonia and St. George" (1990/91); ozfootball (notas das tabelas): Sydney Olympic 1979, '
  'Parramatta Eagles 1984, Penrith 1985, APIA 1991/92 ("relegated ... after having financial issues"), Preston 1992/93, '
  'Newcastle Breakers 1993/94 ("relegated due to financial issues"). Em 1988 a aushist também põe o Footscray, que jogou a '
  '1989: o pacote está certo em não marcar. | SUGESTÃO: marcar os 12; fonte: as URLs ao lado; mexer em: '
  'coleta/aus-1/importar.py classificacao() ("caiu" só lê "relegat" na própria linha) e ler as linhas "Relegated:" da aushist.',
  'https://www.rsssf.org/tablesa/aushist.html ; https://www.ozfootball.net/ark/NSL/1979/1979NSLTable.html ; https://www.ozfootball.net/ark/NSL/9293/199293NSLTable.html',
  'media')
a('B saídas sem nota', 'várias (1978 a 2024/25)', 'vários',
  'Clubes que saem da liga sem nota na edição: 1978 Western Suburbs; 1986 onze clubes (Hakoah, Newcastle Rosebud, Wollongong, '
  'Brisbane Lions, Blacktown, West Adelaide, Canberra City, Brisbane City, Canterbury-Marrickville, Inter Monaro, Green Gully); '
  '1994/95 Brunswick, Parramatta e Heidelberg; 1996/97 Collingwood Warriors; 1998/99 West Adelaide; 1999/00 Newcastle Breakers; '
  '2000/01 Canberra Cosmos e Falcons 2000; 2002/03 Adelaide City; 2006/07 New Zealand Knights; 2010/11 North Queensland Fury; '
  '2011/12 Gold Coast United; 2024/25 Western United. Herdado de THA1-016 / MAS1-013.',
  'ozfootball 1978: "Western Suburbs amalgamated with APIA Leichhardt"; Wikipédia en NSL: em 1987 "the league dumped 11 '
  'teams"; RSSSF aus99: "West Adelaide Sharks withdrew after the season"; Wikipédia en Newcastle Jets: os Breakers "were '
  'dissolved when Soccer Australia revoked its NSL license" (1999/00); Wikipédia en Falcons 2000: "relegated from the NSL '
  'after finishing 15th (of 16) in 2000-01 and subsequently folded"; Northern Fury "removed from the league" em 01/03/2011; '
  'Gold Coast "FFA revoked Palmer\'s Gold Coast United A-League licence" (29/02/2012); transfermarkt "Western United FC (- 2026)". '
  '| SUGESTÃO: a nota na observação da edição (ou da linha); fonte: as do lado; mexer em: coleta/aus-1/importar.py '
  'TEXTO_TEMPORADA (ou explicacoes.py).',
  'https://www.ozfootball.net/ark/NSL/1978/1978NSLTable.html ; https://www.rsssf.org/tablesa/aus99.html ; https://en.wikipedia.org/wiki/Falcons_2000_SC',
  'baixa')
a('B classificação (clube excluído)', '2000/01', 'Carlton de Melbourne',
  'O Carlton (30 jogos no pacote: 8 jogados e todos dados 0-3) não está na classificação (15 linhas); a varredura acusa '
  '"jogou e não está na classificação".',
  'RSSSF aus01: tabela sem o Carlton e, embaixo, "-.Carlton Blues 8 3 4 1 13- 9 13"; "all matches vs Carlton awarded 3-0 to '
  'opponents, also those already played". Regra comum RSA1-006 (pedidos-africa.md): o clube fica no fim da classificação, '
  'com a fonte "fora da tabela publicada" e o motivo na observação. | SUGESTÃO: 16º Carlton de Melbourne com 0 pontos e a '
  'observação "desistiu depois da 8ª rodada; todos os jogos dados 3-0 aos adversários; fora da tabela publicada"; fonte: '
  'https://www.rsssf.org/tablesa/aus01.html ; mexer em: coleta/aus-1/importar.py classificacao() (como o ANULA_CLUBE da coleta '
  'África).', 'https://www.rsssf.org/tablesa/aus01.html ; docs/coleta/pedidos-africa.md (RSA1-006)', 'baixa')
a('B punições', '1992/93, 2000/01, 2006/07', 'Preston Lions; Falcons 2000; Sydney FC',
  'Três ajustes com o texto genérico "ponto(s) na tabela (RSSSF; punição ou bônus)": Preston -4 (1992/93), Falcons 2000 -20 '
  '(2000/01), Sydney FC -3 (2006/07). E o texto da edição de 2000/01 diz que o Eastern Pride "também saiu no meio da '
  'temporada", mas ele jogou as 30 rodadas (só o último jogo, 27/04/2001, foi dado ao Sydney Olympic).',
  'Wikipédia en das temporadas (hth_): "Preston Makedonia deducted 4 points for crowd disturbances"; "Eastern Pride were '
  'stripped of all their points following a breach of regulations" (também na RSSSF aus01); "Sydney FC were penalised three '
  'competition points following round 18 due to salary cap breaches". Herdado de THA1-017. | SUGESTÃO: o motivo de cada '
  'ajuste na observação e tirar "também saiu no meio da temporada"; fonte: https://www.rsssf.org/tablesa/aus01.html ; mexer '
  'em: coleta/aus-1/explicacoes.py TABELA_RSSSF["2000/01"] e uma lista de motivos para os ajustes.',
  'https://en.wikipedia.org/wiki/2006%E2%80%9307_A-League ; https://www.rsssf.org/tablesa/aus01.html', 'baixa')
a('C datas', '2010/11, 2013/14, 2018/19, 2021/22, 2023/24', 'vários',
  '9 datas erradas. 7 que a coleta trocou do ogol para a RSSSF (regra do "dia seguinte", aplicada também quando a RSSSF é a '
  'do dia seguinte): 2010/11 Gold Coast x Brisbane (07/08/2010; ogol e transfermarkt 08/08), 2013/14 Wellington 5-0 Victory '
  '(19/01/2014; 18/01), 2021/22 Newcastle 2-4 Melbourne City (09/02/2022; 08/02) e Western United 2-1 Newcastle (04/03; '
  '05/03), 2023/24 Adelaide 3-0 Central Coast (21/10/2023; 20/10), Western Sydney 0-0 Wellington e Perth 2-2 Newcastle (21/10; '
  '22/10). Uma do ogol contra duas: 2021/22 Melbourne City 3-3 Western Sydney (22/12/2021; RSSSF e transfermarkt 09/01/2022). '
  'Uma da RSSSF na fase final: 2018/19 eliminatória Adelaide 1-0 Melbourne City (04/05/2019; ogol e Wikipédia en 05/05).',
  'transfermarkt (gesamtspielplan, fonte nova) e as fontes da coleta; lista em revisao/AUS1/datas_rsssf_tm.txt e '
  'comparar_tm.txt. Herdado de THA1-009 / MAS1-007. | SUGESTÃO: as 9 datas das duas fontes que concordam; regra: data '
  'contra duas fontes não fica, venha do ogol ou da RSSSF; fonte: https://www.transfermarkt.com/a-league-men/gesamtspielplan/wettbewerb/AUS1/saison_id/2023 ; '
  'mexer em: coleta/aus-1/importar.py (bloco "data da RSSSF nos jogos do ogol quando difere de 1 dia") e explicacoes.JOGO_CORRIGE.',
  'https://www.transfermarkt.com/a-league-men/gesamtspielplan/wettbewerb/AUS1/saison_id/2023 ; https://www.transfermarkt.com/a-league-men/gesamtspielplan/wettbewerb/AUS1/saison_id/2021',
  'media')
a('C jogos decididos fora de campo', '1979, 1987', 'South Melbourne; Heidelberg United; Footscray JUST',
  '1979: South Melbourne 0-3 Sydney Olympic (19/03), Heidelberg 3-0 South Melbourne (26/03) e Newcastle KB 3-0 South '
  'Melbourne (11/03) com o placar dado mas sem "awd" e sem o placar de campo. 1987: Heidelberg United 3-0 Footscray JUST '
  '(rodada 2) com o placar de CAMPO; o relatório da coleta já mostra "Wikipédia 0-3".',
  'ozfootball: "Match awarded to Newcastle KB United 3-0 / Sydney Olympic 3-0 / Heidelberg United 3-0 as South Melbourne '
  'fielded an ineligible player (Tony Turner)" (de campo 2-1, 1-0 e 2-2); 1987: "Match awarded to Footscray JUST as '
  'Heidelberg United were found to have fielded an unregistered player - Scott Fraser" (campo 3-0), e a matriz da Wikipédia '
  'dá 0-3. | SUGESTÃO: 1987 Heidelberg 0-3 Footscray com awd e o 3-0 de campo na observação; 1979 os 3 com awd e o placar de '
  'campo; fonte: https://www.ozfootball.net/ark/NSL/1987/1987NSLResults.html ; mexer em: coleta/aus-1/explicacoes.py AWD.',
  'https://www.ozfootball.net/ark/NSL/1979/1979NSLResults.html ; https://www.ozfootball.net/ark/NSL/1987/1987NSLResults.html',
  'media')
a('C hora', '1977 a 2025/26 (jogos do ogol)', 'todos',
  '2.795 jogos com a hora do ogol no horário de Brasília (04:00, 03:00, 07:00, 05:45... = 19:30 a 20:00 em Sydney). Herdado '
  'de THA1-012 / MAS1-016.',
  'ogol (os JSON da coleta: Brisbane Roar x Melbourne Victory 07/10/2016 "05:50" = 19:50 AEST). | SUGESTÃO: converter para a '
  'hora local (AEST/AEDT, AWST em Perth, NZ nos clubes da Nova Zelândia) ou deixar vazia; fonte: '
  'https://www.ogol.com.br/jogo/2016-10-07-brisbane-roar-melbourne-victory/5187431 ; mexer em: coleta/aus-1/fontes.py ogol().',
  'https://www.ogol.com.br/jogo/2016-10-07-brisbane-roar-melbourne-victory/5187431', 'baixa')
a('A edições (pontos)', '1979', 'vários',
  'pontos_vitoria vazio; 9 clubes com pontos maiores que 2V+E sem ajuste nem explicação (Marconi 15V 6E = 36, tabela 40).',
  'ozfootball e Wikipédia en: "1 bonus point for a win of 4 or more goals" (1979). | SUGESTÃO: pontos_vitoria 2, a regra na '
  'observação e o bônus em ajuste_pontos (Marconi +4, Heidelberg +1...); fonte: https://www.ozfootball.net/ark/NSL/1979/1979NSLTable.html ; '
  'mexer em: coleta/aus-1/importar.py pontos_vitoria() / classificacao() e TEXTO_TEMPORADA.',
  'https://www.ozfootball.net/ark/NSL/1979/1979NSLTable.html', 'baixa')
a('A observação (Premier)', '1984, 1985, 1986, 1989/90, 1990/91, 1998/99, 2000/01', 'vários',
  'A nota "melhor campanha da fase regular (Premier)" só sai quando há jogo da "Final" no pacote: falta em 1986 (Sydney '
  'United no norte, Brunswick no sul), 1989/90 (Marconi), 1990/91 (Melbourne Knights), 1998/99 (Sydney United) e 2000/01 '
  '(South Melbourne). Em 1984 e 1985 só cita o Premier do norte (Hakoah).',
  'ozfootball (notas das tabelas): "Marconi were crowned 1989/90 National Soccer League Premiers", "Melbourne Croatia were '
  'crowned 1990/91 ... Premiers", "South Melbourne were crowned 1984 ... Southern Division Premiers", "Brunswick Juventus ... '
  '1985 Southern Division Premiers"; tabelas da RSSSF (1º lugar). | SUGESTÃO: a nota pelo 1º da tabela, sem depender dos '
  'jogos da final, e os dois Premiers nas conferências; fonte: https://www.ozfootball.net/ark/NSL/8990/198990NSLTable.html ; '
  'mexer em: coleta/aus-1/importar.py classificacao() ("if final: premier = ...").',
  'https://www.ozfootball.net/ark/NSL/8990/198990NSLTable.html ; https://www.ozfootball.net/ark/NSL/1984/1984NSLTable.html',
  'baixa')
a('A formato / fase pós-temporada', '1978, 1979, 1980, 1982, 1987', '',
  '1987 com o formato "pontos corridos, 13 clubes, e fase final (Grand Final) (jogos incompletos)"; 1978, 1979, 1980 e 1982 '
  'sem nota. O pacote não tem os jogos dessas fases (certo: não valiam título).',
  'Wikipédia en (National Soccer League): "In 1978, 1979 (two-legged Grand Final), 1980 and 1982 a finals series was '
  'conducted but the winner of the Grand Final did not determine who won the title"; "the league also dispensed with finals '
  'for the 1987 season"; ozfootball 1987: o "Post Season Grand Final" (St George 4-0 APIA) "did not count for the '
  'Championship". | SUGESTÃO: 1987 "pontos corridos, 13 clubes (jogos incompletos)" e, nas 5, a nota da fase pós-temporada '
  'sem título (vencedores: 1978 Eastern Suburbs, 1979 Sydney City, 1980 Heidelberg, 1982 St George, 1987 St George); fonte: '
  'https://en.wikipedia.org/wiki/National_Soccer_League_(Australia) ; mexer em: coleta/aus-1/importar.py formato() e '
  'TEXTO_TEMPORADA.', 'https://en.wikipedia.org/wiki/National_Soccer_League_(Australia) ; https://www.ozfootball.net/ark/NSL/1987/1987NSLTable.html',
  'baixa')
a('B classificação', '1983', 'APIA Leichhardt; West Adelaide',
  'Tabela da RSSSF: APIA 42 gols pró e West Adelaide 36 contra; os jogos do próprio pacote dão 43 e 37 (o relatório da '
  'coleta lista a diferença, sem decidir).',
  'ozfootball (tabela de 1983): APIA 43-36 e West Adelaide 25-37; a Wikipédia en também (43-36 e 25-37): três contra um. | '
  'SUGESTÃO: 43 e 37; fonte: https://www.ozfootball.net/ark/NSL/1983/1983NSLTable.html ; mexer em: '
  'coleta/aus-1/explicacoes.py CONSERTA_TEXTO (linha da tabela de aus1983).',
  'https://www.ozfootball.net/ark/NSL/1983/1983NSLTable.html', 'baixa')
a('C cobertura (fonte nova)', '1984 a 1993/94; fases finais de 1986, 1989/90, 1990/91', 'todos',
  'Sem os jogos da fase regular de 1984 a 1995/96 (menos 30 de 1987) e sem a fase final de 1986, 1989/90 e 1990/91 ("não '
  'deu" do recado; a coleta sugere o ozfootball).',
  'ozfootball.net (Punshon e Stock, fonte "National Soccer League Season Guide"), uma página por temporada com TODOS os '
  'jogos: 2.259 da fase regular de 1984 a 1993/94 (data, estádio, árbitro, público, escalações e autores) e 23 da fase final '
  'de 1986, 1989/90 e 1990/91; as tabelas do ozfootball batem com as da RSSSF em 279 de 287 linhas (nas 8 diferentes, 5 '
  'erros do ozfootball e 3 da RSSSF/pacote: AUS1-006, AUS1-017). 1994/95 e 1995/96 têm páginas por rodada. | SUGESTÃO: importar pela '
  'decisão AUS1-D1, só onde a tabela fecha com a RSSSF; fonte: https://www.ozfootball.net/ark/NSL/NSL.shtml ; mexer em: '
  'coleta/aus-1/ (leitor novo; revisao/AUS1/oz.py é um exemplo de leitura).',
  'https://www.ozfootball.net/ark/NSL/1984/1984NSLResults.html ; https://www.ozfootball.net/ark/NSL/NSL.shtml', 'media')
a('C datas (sem 3ª fonte)', '1977, 1979, 1981, 1982', 'vários',
  'Jogos do ogol com a data um dia depois da do ozfootball: 1977 em 158 de 182 jogos, 1979 em 16 (rodadas 1 a 6); e três '
  'diferenças grandes: 1981 Marconi 1-2 Newcastle KB (ogol 17/06, oz 17/05), Marconi 0-1 Blacktown (26/08 x 16/08), 1982 '
  'Canberra 0-1 Wollongong (23/03 x 28/03).',
  'ozfootball (Results de 1977, 1979, 1981, 1982). O infobox da Wikipédia en de 1977 fica com o ozfootball em 2 jogos e com o '
  'ogol em outros 2: não dá para decidir. | SUGESTÃO: não mudar até uma 3ª fonte (Trove, jornais do dia); fonte: '
  'https://www.ozfootball.net/ark/NSL/1977/1977NSLResults.html ; mexer em: nada por enquanto (explicacoes.JOGO_CORRIGE quando '
  'houver prova).', 'https://www.ozfootball.net/ark/NSL/1977/1977NSLResults.html ; https://trove.nla.gov.au', 'baixa')
a('C mando (fase final, sem 3ª fonte)', '1984, 1985, 1989, 1992/93', 'vários',
  'Mando da RSSSF em 5 jogos de mata-mata: 1984 Heidelberg 1-2 Melbourne Knights; 1985 Preston 2-1 Melbourne Knights; 1989 '
  'Sydney Olympic 3-2 Melbourne Knights; 1992/93 West Adelaide 1-0 Adelaide City e Adelaide City 2-1 West Adelaide.',
  'ozfootball dá o outro mando nos 5 (Melbourne Croatia 2-1 Heidelberg em 10/10/1984; Melbourne Croatia 1-2 Preston em '
  '21/08/1985; Melbourne Croatia 2-3 Sydney Olympic em 30/07/1989; Adelaide City 0-1 West Adelaide em 25/04/1993 e West '
  'Adelaide 1-2 Adelaide City em 28/04/1993). Herdado de THA1-006 (mando da RSSSF). | SUGESTÃO: só mudar com uma 3ª fonte; '
  'fonte: https://www.ozfootball.net/ark/NSL/9293/199293NSLResults.html ; mexer em: explicacoes.JOGO_CORRIGE.',
  'https://www.ozfootball.net/ark/NSL/1984/1984NSLResults.html ; https://www.ozfootball.net/ark/NSL/9293/199293NSLResults.html',
  'baixa')
a('E identidade', '1977 a 1988 (NSL) e 2005/06 em diante', 'Brisbane Lions / Brisbane Roar',
  'Dois clubes: "Brisbane Lions" (NSL 1977-1988) e "Brisbane Roar" (A-League). O próprio docstring de clubes_aus.py diz "a '
  'confirmar" e o recado diz "nada espera o Guilherme".',
  'Wikipédia en Brisbane Roar: "founded 1957 as Hollandia-Inala"; "Lions FC entered the A-League as Queensland Roar as a '
  'foundation member"; "Queensland Lions ... withdrew their senior men\'s team from local competition to enter it as '
  'Queensland Roar ... after three financially challenging years, Queensland Lions relinquished ownership of the Roar and '
  'reformed their men\'s team". Wikipédia en Lions FC: clube de 1957 ainda em atividade (NPL Queensland). O ogol junta os '
  'dois (põe "Brisbane Roar" na NSL de 1977 a 1983). | SUGESTÃO: decisão AUS1-D2; mexer em: coleta/aus-1/clubes_aus.py REGRAS.',
  'https://en.wikipedia.org/wiki/Brisbane_Roar_FC ; https://en.wikipedia.org/wiki/Lions_FC', 'media')
a('E identidade', '1991/92 a 1999/00 e 2000/01 em diante', 'Newcastle Breakers / Newcastle Jets',
  'Separados (Breakers 1991-2000; Newcastle Jets = Newcastle United da NSL desde 2000/01).',
  'RSSSF aus01: "Newcastle Breakers were renamed Newcastle United"; Wikipédia en Newcastle Jets: "formed in 2000 by Con '
  'Constantine from the remnants of the Newcastle Breakers. The Breakers were dissolved when Soccer Australia revoked its NSL '
  'license"; Wikipédia en Breakers: "dissolved 2000". | SUGESTÃO: decisão AUS1-D3 (recomendação: como está); mexer em: '
  'coleta/aus-1/clubes_aus.py.', 'https://www.rsssf.org/tablesa/aus01.html ; https://en.wikipedia.org/wiki/Newcastle_Jets_FC',
  'baixa')
a('E identidade', '1999/00 a 2003/04 e 2005/06 a 2006/07', 'Football Kingz / New Zealand Knights',
  'Separados.',
  'Wikipédia en New Zealand Knights: "formed from the Football Kingz Football Club in 2004", "founded 2004 (from '
  'disestablished Football Kingz FC)"; Football Kingz: "dissolved 2004 (replaced by New Zealand Knights FC)". | SUGESTÃO: '
  'decisão AUS1-D3 (recomendação: como está); mexer em: coleta/aus-1/clubes_aus.py.',
  'https://en.wikipedia.org/wiki/New_Zealand_Knights_FC ; https://en.wikipedia.org/wiki/Football_Kingz_FC', 'baixa')
a('E nome de exibição', '1992/93 a 2000/01', 'Falcons 2000',
  'O clube da NSL (Morwell Falcons, Gippsland Falcons, Eastern Pride) aparece como "Falcons 2000", nome do clube refundado em '
  '2001, que nunca jogou a NSL.',
  'Wikipédia en Falcons 2000 SC: "dissolved = 2001 as Eastern Pride"; "The club was re-established in 2001 as Falcons 2000 and '
  'rejoined the Tier 9 Latrobe Valley Soccer League". Pela D-29 a (2), refundação é outro clube; a regra da própria coleta é '
  '"nome atual (ou o último, se foi desfeito)". | SUGESTÃO: "Eastern Pride" (o último nome) ou "Gippsland Falcons", com os '
  'nomes de época; decisão AUS1-D3 (parte c); mexer em: coleta/aus-1/clubes_aus.py CLUBES e REGRAS.',
  'https://en.wikipedia.org/wiki/Falcons_2000_SC', 'baixa')
a('E identidade (troca no meio da temporada)', '1984', 'Newcastle Rosebud United / Newcastle KB United',
  'Toda a temporada de 1984 no Newcastle Rosebud United, sem nota.',
  'ozfootball 1984: "Adamstown Rosebud took over the running of Newcastle KB United and became Newcastle Rosebud United after '
  'round seven"; Wikipédia en KB United: jogou "from 1978 until early in the 1984 season". | SUGESTÃO: a linha fica no '
  'Rosebud (D-29 e B: a troca no meio da temporada fica no clube daquela temporada) com a nota das 7 rodadas do KB United; '
  'fonte: https://www.ozfootball.net/ark/NSL/1984/1984NSLTable.html ; mexer em: coleta/aus-1/importar.py TEXTO_TEMPORADA["1984"].',
  'https://www.ozfootball.net/ark/NSL/1984/1984NSLTable.html ; https://en.wikipedia.org/wiki/Newcastle_KB_United', 'baixa')
a('E clubes (conferidos)', 'todas', 'vários',
  'Hakoah Sydney City East = Eastern Suburbs = Sydney City; Melbourne City = Melbourne Heart; Brisbane Strikers = Brisbane '
  'United; Sydney United = Sydney Croatia; Melbourne Knights = Melbourne Croatia; Collingwood Warriors separado do Heidelberg; '
  'Newcastle KB ≠ Rosebud; Parramatta FC ≠ Parramatta Power; Canberra City ≠ Canberra Cosmos; North Queensland Fury; os 55 '
  'nomes sem colisão com o banco nem com outros pacotes (Wellington Phoenix e Auckland FC ≠ os "Reserves" da nzl-1; '
  'Western United e Central Coast com a cidade, por causa das Ilhas Salomão).',
  'Wikipédia en (artigos dos clubes da coleta): Sydney City SC "played ... as Eastern Suburbs (1977–1979) and Sydney City"; '
  'Melbourne City "Founded in 2009 as Melbourne Heart ... rebranded as Melbourne City following its acquisition by the City '
  'Football Group" (D-29 a 3); Collingwood Warriors "joint-venture between ... Collingwood and ... Heidelberg United", '
  '"dissolved 1997", e o Heidelberg seguiu (D-29 a 4: sem assumir a história, clube novo); Wollongong Wolves "debuted as '
  'Wollongong City". Banco (só leitura) e todos os clubes.csv conferidos.', 'data/coleta/aus-1/wikipedia/clubes/ ; db/futebol.db',
  'baixa', sit='nao-e-erro')
a('A campeões e vices (conferidos)', 'as 49', 'vários',
  'Campeões e vices das 49 edições; Premier (nota) da A-League.',
  'Wikipédia de ("Liste der Meister der National Soccer League", 1977 a 2003/04, e "A-League Men", Titelträger, 2005/06 a '
  '2023/24): 47/47 campeões e 47/47 vices; Wikipédia it ("A-League Men", Albo d\'oro): 2024/25 Melbourne City / Victory e '
  '2025/26 Auckland FC 1-0 Sydney FC; ozfootball (NSLchamps): 28/28 campeões da NSL. Premier da A-League 21/21 (de + it).',
  'https://de.wikipedia.org/wiki/Liste_der_Meister_der_National_Soccer_League ; https://de.wikipedia.org/wiki/A-League_Men ; '
  'https://it.wikipedia.org/wiki/A-League_Men ; https://www.ozfootball.net/ark/NSL/NSLchamps.shtml', 'baixa', sit='nao-e-erro')
a('C jogos A-League (conferidos)', '2005/06 a 2025/26', 'todos',
  '2.742 jogos da fase regular e 125 da fase final.',
  'transfermarkt (fonte nova): 2.742 casados, 2.718 iguais em placar, mando e data; 0 placares diferentes fora dos 2 W.O. de '
  '2021/22 (ver AUS1-029) e de 2008/09 Central Coast 3-0 Adelaide (o transfermarkt dá 2-0, ogol e RSSSF 3-0); 1 mando (2011/12 '
  'Gold Coast 1-2 Adelaide em 11/11/2011: a Wikipédia en e o ogol dão o Gold Coast em casa, como o pacote). Fase final '
  '(RSSSF) x ogol: 122 de 125 iguais (2006/07 Adelaide 1-1 Newcastle: a Wikipédia en dá 1-1; 2009/10 Wellington 3-1 Newcastle '
  'em Wellington: certo; a data de 2018/19 está no AUS1-011).', TM + '2023 ; revisao/AUS1/comparar_tm.txt ; revisao/AUS1/finais_ogol.txt',
  'baixa', sit='nao-e-erro')
a('C jogos decididos fora de campo (só uma fonte)', '2021/22', 'Western United de Melbourne; Sydney FC; Melbourne City',
  'Western United 3-0 Sydney FC (23/02/2022) e Sydney FC 0-3 Melbourne City (26/02/2022) como awd (placar de campo 1-0 e 1-2).',
  'Só a RSSSF (aus2022) diz "awarded"; ogol e transfermarkt dão o placar de campo e nenhum outro registro achado fala de W.O. '
  '(o vencedor é o mesmo; mudam só os gols). | SUGESTÃO: confirmar com uma 3ª fonte (aleagues.com.au, relatório da liga); '
  'se não houver, o placar de campo; fonte: https://www.rsssf.org/tablesa/aus2022.html ; mexer em: coleta/aus-1/explicacoes.py AWD.',
  'https://www.rsssf.org/tablesa/aus2022.html ; ' + TM + '2021', 'baixa')
a('F bandeira', '-', '',
  'País novo AUS (Austrália, AFC): falta painel/bandeiras/au.png (a nz.png existe).',
  'painel/bandeiras/ (só leitura). | SUGESTÃO: acrescentar au.png na carga; mexer em: painel/bandeiras/.',
  'painel/bandeiras/', 'baixa', quem='banco-painel')
a('C mando (RSSSF)', '1998/99, 2000/01, 2001/02', 'vários',
  '11 jogos da RSSSF com o mando invertido: o par fica com o mesmo mandante nos dois turnos (a varredura acusa "mesmo mando '
  'repetido"). 1998/99: South Melbourne 1-0 Brisbane Strikers, Newcastle Breakers 2-1 Wollongong, Marconi 2-1 Melbourne Knights '
  '(rodada 12); 2000/01: Northern Spirit 2-0 Falcons 2000 (28/10/2000), Canberra Cosmos 3-2 Wollongong (25/11), Sydney Olympic '
  '1-0 Newcastle, Perth 3-2 Parramatta e Marconi 4-1 Melbourne Knights (rodada 14), Melbourne Knights 5-1 Newcastle (19/01/2001), '
  'Sydney United 2-1 Northern Spirit (26/01/2001); 2001/02: Northern Spirit x Sydney United (sem a 2ª fonte baixada). Herdado de THA1-006.',
  'ozfootball (páginas das rodadas, fonte nova) dá o outro mando, com o mesmo placar, nos 10 de 1998/99 e 2000/01 (ex.: Round 12 '
  'de 1998/99 "Brisbane Strikers 0-1 South Melbourne", "Wollongong Wolves 1-2 Newcastle Breakers", "Melbourne Knights 1-2 '
  'Marconi"); com ele cada par fica com um jogo em cada casa. Em 1998/99 o ozfootball também inverte Canberra 1-5 Perth e '
  'Canberra 0-2 Melbourne Knights (sem repetição no pacote: só uma fonte). | SUGESTÃO: inverter os 10 (2 fontes: o '
  'ozfootball e o calendário de turno e returno); conferir o de 2001/02; fonte: '
  'https://www.ozfootball.net/ark/NSL/9899/Round12.html , https://www.ozfootball.net/ark/NSL/20002001/Round14.html ; mexer em: '
  'coleta/aus-1/explicacoes.py JOGO_CORRIGE (hoje vazio) ou CONSERTA_TEXTO.',
  'https://www.ozfootball.net/ark/NSL/9899/Round12.html ; https://www.ozfootball.net/ark/NSL/20002001/Round14.html ; revisao/AUS1/comparar_oz_rodadas.txt',
  'media')
a('C datas (cabeçalho de vários dias)', '2000/01 (e 1996/97, 1998/99, 1999/00, 2001/02)', 'vários',
  '2000/01: as 31 rodadas da RSSSF têm a data escrita com dois ou três dias ("Round 1 [Oct 14,15]", "Round 11 [Dec 22-24]") e '
  'o pacote põe todos os jogos no 1º dia: 133 de 214 datas diferem do ozfootball. O mesmo em 1998/99 "Round 12 [Dec 25-27]": '
  'os 7 jogos em 25/12/1998 (o ozfootball dá 27/12). Há cabeçalhos assim também em aus97 (1), aus00 (3) e aus02 (1). Herdado de RC5-129.',
  'RSSSF aus01 e aus99 (o próprio cabeçalho já diz que a data é "14 ou 15"); ozfootball, páginas das rodadas, com a data de '
  'cada jogo ("Played (15/10/2000)"). | SUGESTÃO: data do ozfootball quando ela cai dentro dos dias do cabeçalho; nos outros, '
  'deixar o 1º dia com a observação "rodada de 14 e 15/10"; fonte: https://www.rsssf.org/tablesa/aus01.html , '
  'https://www.ozfootball.net/ark/NSL/20002001/Round01.html ; mexer em: coleta/aus-1/ler_rsssf.py _data() / mes_dia() (o '
  'cabeçalho "[Oct 14,15]").',
  'https://www.rsssf.org/tablesa/aus01.html ; https://www.ozfootball.net/ark/NSL/20002001/Round01.html ; revisao/AUS1/comparar_oz_rodadas.txt',
  'media')

os.makedirs(SCRATCH, exist_ok=True)
with open(os.path.join(SCRATCH, 'achados_AUS1.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(A[0]))
    w.writeheader()
    w.writerows(A)
for x in A:
    print(x['id'], x['gravidade'], x['situacao'], x['item'], '|', x['edicao'])
