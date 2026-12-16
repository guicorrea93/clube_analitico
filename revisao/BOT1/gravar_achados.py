"""Revisão BOT1: grava SCRATCH/RC6/achados_BOT1.csv (achados da 1ª revisão da bot-1, 16/12/2026).
Uso (raiz): python -I revisao/BOT1/gravar_achados.py <arquivo_csv>"""
import csv, sys

R = 'https://www.rsssf.org/tablesb/'
FR = 'https://fr.wikipedia.org/wiki/Championnat_du_Botswana_de_football_'
SW = 'https://int.soccerway.com/botswana/premier-league-'
C = 'bot-1'

# (item, edição, clube, o que está no pacote, prova | SUGESTÃO ..., fonte, gravidade, quem corrige, situação)
A = [
    ('B rebaixados (faltam)',
     '1990; 1992; 1993; 1996; 2000/01; 2004/05; 2005/06; 2008/09; 2009/10; 2010/11; 2011/12',
     'Nico United; Jwaneng Comets; Mogoditshane Fighters; Prisons XI; TASC; Boteti Young Fighters; Gilport Lions; '
     'FC Satmos; Union Flamengo Santos; Killer Giants; Motlakase Power Dynamos; Police XI',
     '14 rebaixados sem a marca. Com tabela completa: 1992 Jwaneng Comets (12º); 2000/01 Gilport Lions (11º) e FC Satmos '
     '(12º); 2004/05 Union Flamengo Santos (14º, perdeu a repescagem); 2005/06 Mogoditshane Fighters (14º, repescagem); '
     '2008/09 Mogoditshane Fighters (14º, repescagem); 2009/10 Killer Giants (14º, repescagem); 2010/11 Motlakase Power '
     'Dynamos (14º, repescagem); 2011/12 Police XI (10º, rebaixado fora de campo). Fora da classificação incompleta: 1990 '
     'Nico United; 1993 Mogoditshane Fighters e Prisons XI; 1996 TASC e Boteti Young Fighters. Nenhum deles joga a edição '
     'seguinte do pacote',
     'Wikipédia fr, "Tableau d\'honneur" (relégué1..3): 2004/05 Union Flamengo Santos; 2005/06 e 2008/09 Mogoditshane '
     'Fighters; 2009/10 Killer Giants; 2010/11 Motlakase; 2011/12 Police XI (6 temporadas; as outras 15 batem: '
     'revisao/BOT1/fr_relegues.txt). RSSSF: bots05 "Promotion/Relegation Playoff ... 1.Naughty Boys Promoted"; bots06 '
     '"1.Jwaneng Comets ... Promoted"; bots2010 "2.Killer Giants ... Relegated"; bots2012 "NB: Notwane were later '
     'reinstated as both Police XI and ... were refused admission for failure to pay subscription fees" e "thanks to '
     'demotion Police XI"; bots01 (linha de corte antes de BMC e Satmos); bots92 (linha de corte antes do Comets; '
     '"Promoted: Fighters"); bots93 "Relegated: Fighters, Prisons"; bots90 "NB: Nico United were relegated"; bots96 '
     '"Relegated: Tasc and Boteti Young Fighters". É o LBY1-001 (a marca só sai da palavra "Relegated" na linha da '
     'tabela) | SUGESTÃO: marcar "rebaixado" nos 9 das tabelas completas (Police XI 2011/12 com a nota "rebaixado fora de '
     'campo: não pagou a inscrição") e acrescentar os 5 das classificações incompletas no fim, sem posição, com '
     '"rebaixado" (como pede o GUI1-001); fonte: ' + FR + '2004-2005 a ' + FR + '2011-2012 ; ' + R + 'bots01.html , '
     'bots92.html , bots93.html , bots90.html , bots96.html ; mexer em: coleta/bot-1/importar.py, SITUACAO_FIXA (e '
     'parcial_class para 1990, 1993 e 1996)',
     FR + '2004-2005 ; ' + R + 'bots2012.html', 'alta', 'coleta-africa', 'aberto'),
    ('B rebaixados (a mais)', '2011/12', 'Notwane FC',
     'Notwane FC 14º marcado "rebaixado" e joga a 2012/13 do pacote',
     'RSSSF bots2012: "14.Notwane FC ... Relegated" e "NB: Notwane were later reinstated as both Police XI and promoted '
     'side Security Systems ... were refused admission"; Wikipédia fr 2011-2012, Tableau d\'honneur: relégués FC Satmos, '
     'Great North Tigers e Police XI (não o Notwane). É o LBY1-002 ("reprieved" marcado) | SUGESTÃO: Notwane sem a '
     'marca, com a nota "reintegrado (vaga do Police XI)"; fonte: ' + R + 'bots2012.html ; ' + FR + '2011-2012 ; mexer '
     'em: coleta/bot-1/importar.py, SITUACAO_FIXA ("2011/12": {"Notwane FC": "", "Police XI": "rebaixado"})',
     R + 'bots2012.html', 'alta', 'coleta-africa', 'aberto'),
    ('B classificação (tabela reportada)', '2003/04', 'TASC; Jwaneng Comets; Mochudi Centre Chiefs',
     'classificação = "Reported Table" (20 a 22 jogos por clube, não é a final) com BDF XI (38 pts) e Police XI (33) '
     'puxados para 1º e 2º: TASC 3º com 39 pts; Jwaneng Comets 9º "rebaixado" acima de TAFIC (10º), Prisons XI (11º) e '
     'Mochudi Centre Chiefs (12º), que não caíram',
     'RSSSF bots04: "Reported Table (progressed with known results since May 10)"; "Champions: Botswane Defence Force / '
     'Runners-Up: Police XI / Relegation Playoff: Comets, Centre Chiefs"; "NB: obviously there must be a mistake in '
     'either Comets\' or TAFIC\'s record". A ordem final do 3º ao 10º não é conhecida; os dois da repescagem foram os dois '
     'últimos (Comets e Centre Chiefs), logo o Prisons XI terminou acima do Comets | SUGESTÃO: classificação incompleta '
     '(pergunta BOT1-D2, opção A): 1º BDF XI, 2º Police XI e, no fim, Jwaneng Comets (rebaixado, perdeu a repescagem) e '
     'Mochudi Centre Chiefs (repescagem, ficou), sem posição para os outros; os números da tabela reportada na '
     'observação; fonte: ' + R + 'bots04.html ; mexer em: coleta/bot-1/importar.py, ORDEM_FINAL, SITUACAO_FIXA e '
     'parcial_class (como 1994)',
     R + 'bots04.html', 'alta', 'coleta-africa', 'aberto'),
    ('C jogos (repetidos)', '1999/00; 2001/02; 2004/05',
     'FC Satmos; Jwaneng Comets; Mogoditshane Fighters; Extension Gunners; BDF XI; Mochudi Centre Chiefs; Township Rollers',
     '1999/00 com 5 confrontos de 3 jogos num turno e returno (FC Satmos x Mochudi Centre Chiefs; Extension Gunners x '
     'Mogoditshane Fighters; BDF XI x Mogoditshane Fighters; Jwaneng Comets x Township Rollers, com "0-0" duas vezes; '
     'Extension Gunners x Jwaneng Comets): FC Satmos e Jwaneng Comets ficam com 23 jogos (a tabela dá 22) e nenhum dos 12 '
     'clubes da 1999/00 fecha com a tabela (revisao/BOT1/jogos_x_tabela.txt). Também 2001/02 (TASC x Township Rollers; '
     'Jwaneng Comets x TAFIC, "home/away unclear") e 2004/05 (Mochudi x Rollers "inferred, before Jun 28"; Orapa '
     'Wanderers x Prisons XI "inferred")',
     'RSSSF bots00: blocos "Other Matches" sem data (Chiefs 2-0 Fighters, Fighters 3-2 Gunners, Satmos drw GU, Fighters '
     'bt BDF, Comets 0-0 Rollers, Comets 2-1 Gunners) que repetem jogos das rodadas (Round 7 "Comets 0-0 Rollers"; Round 9 '
     '"Gunners 1-2 Comets [inferred]"; Round 3 "Satmos 0-0 Chiefs"). Sem 3ª fonte para os anos 2000 | SUGESTÃO: tirar os '
     'jogos de "Other Matches" que repetem um jogo da rodada (ao menos o 2º "Comets 0-0 Rollers") e conferir a 1999/00 '
     'com a tabela final; nos outros, manter com a nota "jogo possivelmente repetido"; fonte: ' + R + 'bots00.html ; '
     'mexer em: coleta/bot-1/explicacoes.py, CORRIGE (anular a linha) ou ler_rsssf.IGNORAR',
     R + 'bots00.html', 'media', 'coleta-africa', 'aberto'),
    ('C datas (mês errado na página)', '2013/14', 'vários (rodada 28)',
     '8 jogos da rodada 28 com 11 e 12/03/2014, entre a rodada 27 (05/04) e a 29 (18/04): Nico United 2-0 Police XI, '
     'Extension Gunners 0-2 Gaborone United, Township Rollers 3-1 TAFIC, Miscellaneous 0-2 Mochudi Centre Chiefs, ECCO '
     'City Greens 2-2 Orapa United, Motlakase Power Dynamos 1-2 Union Flamengo Santos, FC Satmos 0-1 BDF XI, Notwane FC '
     '1-0 Gilport Lions',
     'Soccerway: os 8 jogos da "Round 28" em 11 e 12/04/2014, com os mesmos placares; RSSSF bots2014 "Round 28 [Mar 11] '
     '... [Mar 12]" (erro de digitação da página; o ogol não casou esses jogos: 232 de 240) | SUGESTÃO: 2014-04-11 (Nico '
     'x Police) e 2014-04-12 (os outros 7); fonte: ' + SW + '2013-2014/results/ ; mexer em: coleta/bot-1/explicacoes.py, '
     'CONSERTA_TEXTO ("[Mar 11]" -> "[Apr 11]" e "[Mar 12]" -> "[Apr 12]" na rodada 28 da bots2014)',
     SW + '2013-2014/results/', 'media', 'coleta-africa', 'aberto'),
    ('C datas (cabeçalho com texto)', '1999; 2000/01; 2004/05', 'vários',
     '1999: 8 jogos com 16/05/1999 (Fighters 2-0 Comets, Notwane 2-1 Comets, Chiefs 2-1 Satmos, GU 2-1 Police, BDF 2-1 '
     'Rollers, BDF 0-0 Prisons, GU 4-3 Rollers, Comets 3-2 Prisons), sem a nota "inferred" e com o mando dado como certo '
     '(o Comets joga 3 vezes no dia); 2000/01: TASC 5-1 FC Satmos com 25/02/2001 (o TASC joga 2 vezes no dia); 2004/05: '
     'Township Rollers 1-1 Mochudi Centre Chiefs com 26/06/2005 e sem "inferred"',
     'RSSSF bots99 "[May 16-29; inferred scores (home/away unclear)]"; bots01 "[between Feb 26 and Mar 9]"; bots05 '
     '"[inferred, before Jun 28]". O leitor toma o 1º dia do intervalo ou herda a data de cima (é o RC5-083/LBY1-017) | '
     'SUGESTÃO: os 10 jogos sem data, com a nota da página ("entre 16 e 29/05, placar inferido, mando incerto"; "entre '
     '26/02 e 09/03, inferido"; "antes de 28/06, inferido"); fonte: ' + R + 'bots99.html , ' + R + 'bots01.html , ' + R +
     'bots05.html ; mexer em: coleta/comum-africa/rsssf_africa.py, data_com_texto e cabecalho_sem_dia (intervalo "May '
     '16-29", "between ... and ...", "before ...")',
     R + 'bots99.html', 'media', 'coleta-africa', 'aberto'),
    ('C jogos (placares inferidos)', '1999; 1999/00; 2000/01; 2003/04; 2004/05; 2005/06', 'vários',
     '49 jogos com placar ou resultado "inferred" (deduzido pela RSSSF para fechar a tabela) gravados como jogos; o aviso '
     'fica só na observação do jogo e o formato diz só "jogos incompletos"; em 1999, 17 jogos "home/away unclear" com o '
     'mando dado como certo',
     'RSSSF bots99 "[inferred scores (home/away unclear)]"; bots04 "Table (based on known and inferred results)"; bots05 '
     '"[inferred]" | SUGESTÃO: manter, mas pôr na observação da edição "parte dos placares é inferida pela RSSSF (N '
     'jogos)" e, nos de mando incerto, a nota "mando incerto"; fonte: ' + R + 'bots99.html ; mexer em: '
     'coleta/bot-1/importar.py (observação da edição) e explicacoes.py',
     R + 'bots99.html', 'baixa', 'coleta-africa', 'aberto'),
    ('C datas e mandos x Soccerway', '2010/11 a 2025/26', 'vários',
     '1.600 jogos casados com o Soccerway: 15 datas diferentes (2010/11 4; 2011/12 2; 2013/14 1; 2014/15 6, de '
     '01/04/2015, que o Soccerway dá em 30-31/03; 2015/16 1; 2017/18 1), 6 mandos invertidos e 1 placar (2025/26 Township '
     'Rollers 2-1 Police XI; o Soccerway e a Wikipédia en dão 2-0). 2011/12 (jogos do ogol): Mogoditshane Fighters x '
     'Gaborone United em 07/07/2012, mesmo dia do Mogoditshane x Union Flamengo Santos (o Soccerway dá 03/07), e Township '
     'Rollers x Gilport Lions em 04/07 (Soccerway 03/07). 2015/16: o desempate foi em campo neutro (Lobatse); o pacote dá '
     'o Centre Chiefs como mandante',
     'Soccerway (feed da página de resultados) x pacote: revisao/BOT1/sw_x_pacote.txt; RSSSF bots2016 "[Aug 11, Lobatse '
     'Sports Complex]" | SUGESTÃO: 2011/12 Mogoditshane x Gaborone United e Rollers x Gilport em 2012-07-03 (Soccerway); '
     'desempate de 2015/16 com a nota "campo neutro (Lobatse)"; os outros ficam como a RSSSF (sem 3ª fonte); fonte: ' +
     SW + '2011-2012/results/ ; mexer em: coleta/bot-1/explicacoes.py, CORRIGE',
     SW + '2011-2012/results/', 'baixa', 'coleta-africa', 'aberto'),
    ('C rodada (desempate)', '2003; 2015/16', 'Mogoditshane Fighters; Police XI; Township Rollers; Mochudi Centre Chiefs',
     'os desempates do título com rodada 5 (2003) e 30 (2015/16), herdadas da última rodada lida',
     'RSSSF bots03 "Championship Playoff [Aug 6]"; bots2016 "Championship Playoff" (sem rodada). É o CGO1-023/GUI1-012 | '
     'SUGESTÃO: rodada vazia nos jogos da fase "Desempate do título"; fonte: ' + R + 'bots03.html ; mexer em: '
     'coleta/bot-1/ler_rsssf.py (rodada ao mudar de fase)',
     R + 'bots03.html', 'baixa', 'coleta-africa', 'aberto'),
    ('A pontos por vitória', '1993; 1994; 1995', '',
     'pontos_vitoria = 3 de 1993 a 1995, sem fonte (a ficha: "1993 a 1995 sem tabela com as vitórias")',
     'RSSSF bots93 "Top Final Table: 1.Lobatse Extension Gunners 22 29 / 2.Gaberone United 22 29": 29 pontos em 22 jogos '
     'é número de 2 por vitória (1988: 31; 1992: 30); com 3 seria um campeão com 8 ou 9 vitórias. A 1ª tabela com 3 por '
     'vitória é a do meio de 1996 | SUGESTÃO: 2 pontos em 1993 (e 1994-1995 sem fonte: 2 até a 1ª prova de 3, ou vazio); '
     'fonte: ' + R + 'bots93.html , ' + R + 'bots96.html ; mexer em: coleta/bot-1/edicoes.py (pontos por temporada)',
     R + 'bots93.html', 'baixa', 'coleta-africa', 'aberto'),
    ('A num_clubes', '1967 a 1996 (parciais); 2003', '',
     'num_clubes = 1 ou 2 nas edições só com o campeão ou o topo, 5 em 1994 e 2 em 2003 (a mini liga teve 12 clubes, que '
     'jogam no pacote)',
     'RSSSF bots03 (12 clubes na Mini-League: BMC, Gunners, Fighters, Notwane, Satmos, TASC, Comets, BDF, Prisons, Police, '
     'Tafic, Chiefs); bots93 e bots94 (liga de 12: "11.Centre Chiefs / 12.Comets"). É o ZAM1-023/GUI1-014 | SUGESTÃO: '
     '2003 = 12; 1993 e 1994 = 12; nas só com o campeão, vazio; fonte: ' + R + 'bots03.html ; mexer em: '
     'coleta/bot-1/importar.py (num_clubes = len(final) or len(clubes))',
     R + 'bots03.html', 'baixa', 'coleta-africa', 'aberto'),
    ('C resultado (bt/lt como W.O.)', '1999/00; 2003; 2003/04; 2004/05', 'vários',
     '14 jogos "bt"/"lt" (venceu, sem placar conhecido) gravados com resultado_especial "wo"',
     'RSSSF bots00 "Comets lt Police", bots04 "Comets lt Police": é só o vencedor, não W.O. É o CIV1-014/GUI1-011 | '
     'SUGESTÃO: o código que a coleta adotar no CIV1-014 (vitória sem placar, não W.O.); fonte: ' + R + 'bots04.html ; '
     'mexer em: coleta/bot-1/importar.py, especial()',
     R + 'bots04.html', 'baixa', 'coleta-africa', 'aberto'),
    ('E país novo (nome)', 'todas', '',
     'país "Botswana" (competicao.json pais_nome; banco, pais 104) e menu "Botswana · 1ª divisão"',
     'os outros países da CAF estão em português ("Zâmbia", "Guiné", "Líbia", "Costa do Marfim"); em português do Brasil o '
     'país é "Botsuana" (a própria competição se chama "Campeonato Botsuanês") | SUGESTÃO: pais_nome "Botsuana" e '
     'menu_painel "Botsuana · 1ª divisão"; fonte: https://pt.wikipedia.org/wiki/Botsuana ; mexer em: '
     'coleta/bot-1/importar.py (competicao.json)',
     'https://pt.wikipedia.org/wiki/Botsuana', 'baixa', 'coleta-africa', 'aberto'),
    ('F bandeira', 'todas', '',
     'sem painel/bandeiras/bw.png (país novo BOT)',
     'painel/bandeiras/ tem 74 bandeiras e não tem bw.png (como o ZAM1-027 e o GUI1-018) | SUGESTÃO: acrescentar '
     'painel/bandeiras/bw.png antes de a bot-1 entrar no site; fonte: '
     'https://commons.wikimedia.org/wiki/File:Flag_of_Botswana.svg ; mexer em: painel/bandeiras/',
     'https://commons.wikimedia.org/wiki/File:Flag_of_Botswana.svg', 'baixa', 'banco-painel', 'aberto'),
    ('E clubes (cidade)', '1988; 2023/24; 2024/25', 'VTM FC; W/Chiefs',
     'VTM FC e W/Chiefs sem região e cidade no clubes.csv',
     'Wikipédia en 2023-24 Botswana Premier League, tabela "Club / City / Town": "VTM FC | Gaborone | Promoted"; W/Chiefs '
     '(1988) sem fonte | SUGESTÃO: VTM FC: South-East, Gaborone; W/Chiefs fica sem cidade, com a nota "nome como na '
     'RSSSF (bots88)"; fonte: https://en.wikipedia.org/wiki/2023%E2%80%9324_Botswana_Premier_League ; mexer em: '
     'coleta/bot-1/clubes_bot.py (cidades)',
     'https://en.wikipedia.org/wiki/2023%E2%80%9324_Botswana_Premier_League', 'baixa', 'coleta-africa', 'aberto'),
    ('E clubes (nome de época)', '2013/14', 'Police XI',
     'Police XI em toda a 2013/14, sem nota; até 28/01/2014 o clube era o Wonder Sporting (o que subiu da 1ª divisão sul)',
     'RSSSF bots2014 "[*] Wonder Sporting were renamed Police XI on Jan 29"; Wikipédia en Wonder Sporting Club: "merged on '
     '28 January 2014 with Botswana Police XI SC to Police XI FC"; o Soccerway chama o clube de Wonder Sporting a '
     'temporada inteira. Pela D-29 a 4 é continuação do Police XI (o clube resultante fica com a história dele: título de '
     '2006 e a 1ª divisão norte de 2024/25 no artigo do Police XI), então o cadastro único está certo | SUGESTÃO: nome de '
     'época "Wonder Sporting" nos jogos até 28/01/2014 (D-03) e nota no clube "fusão com o Wonder Sporting em '
     '28/01/2014"; fonte: https://en.wikipedia.org/wiki/Wonder_Sporting_Club ; mexer em: coleta/bot-1/clubes_bot.py '
     '(REGRAS, nome de época)',
     'https://en.wikipedia.org/wiki/Wonder_Sporting_Club', 'baixa', 'coleta-africa', 'aberto'),
    ('A título 1999 (mini liga)', '1999', 'Mogoditshane Fighters',
     '1999 (mini liga de transição, turno único, sem acesso nem rebaixamento) com título do Mogoditshane Fighters e a nota '
     '"o título talvez não seja oficial"; a "decisão do Guilherme de 16/12, opção A" não está em decisoes-guilherme.md nem '
     'em pedidos-africa.md (só no COMECE-AQUI da coleta)',
     'RSSSF botschamp "[*1] includes 1999 transitional mini league without promotion/relegation; this title may not be '
     'official"; as Wikipédias en, fr, es, pt e de contam o título (copiam a RSSSF); prova nova: na Liga dos Campeões da '
     'CAF de 2000 o Botswana mandou o Notwane FC (campeão de 1998), não o Mogoditshane (Wikipédia en "2000 CAF Champions '
     'League": "Notwane FC|BOT"); pela D-10, edição não oficial entra com aviso e sem título | SUGESTÃO: pergunta BOT1-D1 '
     '(rec. A: manter o título com a nota, como a lista da RSSSF); fonte: ' + R + 'botschamp.html ; '
     'https://en.wikipedia.org/wiki/2000_CAF_Champions_League ; mexer em: (se B) coleta/bot-1/edicoes.py (1999 sem título, '
     'oficial = 0)',
     R + 'botschamp.html', 'alta', 'coleta-africa', 'aberto'),
    ('A escopo e edições só com o campeão', '1967 a 2025/26', '',
     'escopo (lista da RSSSF, 51 edições) e 1967, 1969 e 1970 sem jogos, "aprovados pelo Guilherme em 16/12", sem '
     'registro em decisoes-guilherme.md nem em pedidos-africa.md',
     'a lista da RSSSF é a base, como na D-44 A; as 5 Wikipédias (en, fr, es, pt, de) dão os mesmos 51 campeões; 42 deles '
     'têm 2ª fonte (tabelas das Wikipédias de 1992, 1997-1999 e 2004/05-2025/26, e o representante do país na Copa/Liga '
     'dos Campeões da CAF de 1981 a 2003); edição só com o campeão é o padrão das outras ligas (zam-1, gui-1) | SUGESTÃO: '
     'nada a mudar; registrar no decisoes-guilherme.md; fonte: ' + R + 'botschamp.html',
     R + 'botschamp.html', 'baixa', 'coleta-africa', 'nao-e-erro'),
    ('B classificação (2011/12 e desempates)', '2011/12; 2015/16; 2003; 1994; 2023/24; 2014/15', '',
     '2011/12: a tabela da RSSSF não fecha com os jogos do ogol (6 clubes, 1 a 4 gols); 2015/16 e 2003 com o campeão do '
     'desempate em 1º; 1994 com as posições 1, 2, 3, 11 e 12; 2023/24 com 12 "derrotas para os dois"',
     'Soccerway: os 105 jogos de 2011/12 que ele tem (rodadas 17 a 30) têm o placar do ogol (105 de 105), inclusive o '
     'Mogoditshane 2-1 Union Flamengo Santos de 07/07/2012 que a coleta apontou como provável; a diferença fica no 1º '
     'turno, sem 3ª fonte; a tabela da Wikipédia fr 2011-2012 é igual à do pacote. 2015/16: "Centre Chiefs 1-5 Township '
     'Rollers ... NB: Township Rollers champions" (bots2016). 2003: "Championship Playoff Fighters 2-1 Police" (bots03). '
     '1994: posições da página (bots94). 2023/24: as tabelas en e fr são iguais às do pacote. 2014/15: a en conta o 1-0 '
     'de campo de Extension Gunners x MR Highlanders; a fr e a RSSSF, o 0-2 dado | SUGESTÃO: nada a mudar; fonte: ' + SW +
     '2011-2012/results/ ; ' + FR + '2011-2012',
     SW + '2011-2012/results/', 'baixa', 'coleta-africa', 'nao-e-erro'),
    ('E identidade de clubes', 'várias',
     'Extension Gunners; Gilport Lions; Police XI; Molepolole City Stars; MR Highlanders; Security Systems; Union Flamengo '
     'Santos; Mochudi Centre Chiefs; Orapa United; Orapa Wanderers; Masitaoka FC',
     'juntados: Extension Gunners = LCS Gunners = Lobtrans Gunners; Gilport Lions = BMC; Police XI = Wonder Sporting; '
     'Molepolole City Stars = Sharps Shooting Stars; MR Highlanders = BR Highlanders; Security Systems = Tsholofelo Rolling '
     'Boys; Union Flamengo Santos = Gabane Santos; Mochudi Centre Chiefs = Pitse Centre Chiefs; Black Peril = Liverpool; '
     'separados: Orapa Wanderers e Orapa United, Boteti e Mokgosi Young Fighters, Masitaoka e Mochudi Centre Chiefs '
     '(2024/25)',
     'certos pelas notas da RSSSF (bots05, bots08, bots2010, bots2014, bots2016, bots2017, bots2020, bots2022, bots94) e '
     'pela Wikipédia en (Gilport Lions F.C.: "previously called Botswana Meat Commission"; Mahalapye Railway Highlanders: '
     '"previously Botswana Railway Highlanders"; Extension Gunners FC: "founded as the Lobatse CS Gunners"; Security '
     'Systems F.C.: "merged with ... Tsholofelo Rolling Boys ... changed their name back"; Orapa United F.C.: "founded ... '
     'in 2012 by merging five football clubs" = clube novo pela D-29 a 4; Mochudi Centre Chiefs SC: "after acquiring the '
     'license from Masitaoka": o comprador é um clube que já existia, não um time novo, e o Masitaoka seguiu na 1ª divisão, '
     'Mmegi 06/08/2024). Police XI = Wonder Sporting: fusão de 28/01/2014 que fica com a história do Police XI (D-29 a 4), '
     'diferente do Pas Hamedan e da D-90 (lá a vaga foi vendida e o time mudou de dono e de cidade); ver BOT1-016 para o '
     'nome de época. Nenhum nome colide com clube de outro país (revisao/BOT1/clubes_colisao.py) | SUGESTÃO: nada a mudar; '
     'fonte: https://en.wikipedia.org/wiki/Mochudi_Centre_Chiefs_SC ; https://en.wikipedia.org/wiki/Wonder_Sporting_Club',
     'https://en.wikipedia.org/wiki/Wonder_Sporting_Club', 'baixa', 'coleta-africa', 'nao-e-erro'),
]

CAB = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
       'quem_corrige', 'situacao']
with open(sys.argv[1], 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for i, (item, ed, cl, pac, prova, fonte, grav, quem, sit) in enumerate(A, 1):
        w.writerow([f'BOT1-{i:03d}', C, item, ed, cl, pac, prova, fonte, grav, quem, sit])
print(len(A), 'achados')
