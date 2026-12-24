"""Revisão SKN1 (24/12/2026, 2º revisor do grupo): junta os achados deste revisor ao achados_SKN1.csv que o outro revisor
do grupo já entregou (completa SKN1-004 e SKN1-011 e acrescenta SKN1-017 a SKN1-021). Roda uma vez só.
Uso (raiz): python -I revisao/SKN1/juntar_achados.py <SCRATCH>/RC6/achados_SKN1.csv"""
import csv
import sys
from collections import Counter

f = sys.argv[1]
rows = list(csv.DictReader(open(f, encoding='utf-8')))
if any(r['id'] == 'SKN1-017' for r in rows):
    sys.exit('já juntado')
cab = list(rows[0].keys())
for r in rows:
    if r['id'] == 'SKN1-004':
        r['edicao'] = '2008/09; 2006/07; 2003/04; 2002/03; 2009/10'
        r['clube'] += ('; Cayon Rockets (2003/04); Blackburns (2002/03); Clarence Fitzroy Bryant College e Washington Archibald '
                       'High School (2009/10)')
        r['o_que_esta_no_painel'] += (' Também sem marca (juntado em 24/12): 2002/03 Blackburns 7º e último; 2003/04 Cayon 7º e '
                                      'último; 2009/10 CFBC 9º e WAHS 10º (os dois últimos).')
        r['o_que_a_fonte_diz'] = r['o_que_a_fonte_diz'].replace(' | SUGESTÃO:', (
            ' | COMPLEMENTO (24/12): a página do ano seguinte põe esses clubes na 2ª divisão, como no caso do St. Thomas: '
            '2002/03 Blackburns na "Division I" de 2003/04 ("7.Blackburns FC 12 0 0 12", stkitts04 l.281); 2003/04 Cayon no '
            'Final Four da Division I de 2004/05 e "Cayon promoted" (stkitts05 l.228 e l.245); 2009/10 WAHS na Division One de '
            '2010/11 ("14.Washington Archibald High School FC", stkitts2011 l.685) e o CFBC ("CFB United withdrew", stkitts2011 '
            'l.693). Nos três anos a liga seguinte tem o mesmo número de clubes, com os promovidos no lugar. | SUGESTÃO:'), 1)
        r['o_que_a_fonte_diz'] = r['o_que_a_fonte_diz'].replace('mexer em: REBAIXADOS_OUTRAS_FONTES', (
            'os de 2002/03, 2003/04 e 2009/10 pela 2ª divisão do ano seguinte; mexer em: REBAIXADOS_OUTRAS_FONTES (hoje aceita '
            '1 clube por temporada: passar a lista)'))
        r['fonte'] += (' ; https://www.rsssf.org/tabless/stkitts04.html ; https://www.rsssf.org/tabless/stkitts05.html ; '
                       'https://www.rsssf.org/tabless/stkitts2011.html')
    if r['id'] == 'SKN1-011':
        r['o_que_a_fonte_diz'] = r['o_que_a_fonte_diz'].replace(' | SUGESTÃO:', (
            ' | COMPLEMENTO (24/12): a própria RSSSF diz, na tabela de 2017/18: "[*] SPD United were renamed Saddlers United" '
            '(stkitts2018 l.38 e l.308); e na SKNFA os dois nomes são o MESMO cadastro (team id 144, '
            'https://sknfa.com/team/fast-cash-spd-united/, hoje "MBT/Fast Cash Saddlers United"). Pela D-29 a (3), troca só de '
            'nome = mesmo clube. | SUGESTÃO:'), 1)
        r['fonte'] += ' ; https://www.rsssf.org/tabless/stkitts2018.html ; https://sknfa.com/team/fast-cash-spd-united/'

novos = [
    dict(id='SKN1-017', item='A/B edição só com o campeão (a página tem a tabela e os jogos)', edicao='1978; 1963',
         clube='Village Superstars; Newtown United; Santos (São Cristóvão e Névis); Rivals; Electrofab Soho; Sun Island Chelsea',
         o_que_esta_no_painel=('1978 só com o campeão (Village Superstars), sem vice e sem jogos, com a observação "a RSSSF não '
                               'tem os jogos desta temporada"; 1963 com campeão e vice, sem o 3º.'),
         o_que_a_fonte_diz=(
             'A página da coleta stkitts78.html ("St Kitts league championship 1978 (Carib football league) - First Division") '
             'tem 37 linhas de jogo (28 com placar, 6 "bt", 3 sem resultado) de 10/08 a 25/10/1978 e a tabela de 9 clubes: '
             '1 Superstars 8 6 1 1 19-8 13 [champions], 2 Newtown United 12, 3 Santos 11, 4 Rivals 8, 5 Del Monte Rovers 6, '
             '6 Blackburns 6, 7 Benfica 5, 8 Electrofab Soho 3 [relegated], 9 Sun Island Chelsea 2 [relegated] ("table missing '
             'three results and nine scores"). A stkitts63 dá "Rivals 3rd". | SUGESTÃO: 1978 com o trecho stkitts78 (First '
             'Division até "Note: table missing...") como edição incompleta: classificação = a tabela da página (2 pontos por '
             'vitória), vice Newtown United, rebaixados Soho e Chelsea, e os jogos (datas "dd- m-yy"; "bt" como nas outras '
             'edições); clube novo Soho ("Electrofab Soho", campeão da liga de Sandy Point, stkitts78 l.117); 1963 com o '
             'Rivals em 3º sem números. Mexer em: coleta/skn-1/edicoes.py (_ANTIGOS: 1978 como 1976/1996, com trechos), '
             'coleta/skn-1/ler_rsssf.py (data "10- 8-78") e explicacoes.py (1963).'),
         fonte='https://www.rsssf.org/tabless/stkitts78.html ; https://www.rsssf.org/tabless/stkitts63.html',
         gravidade='media', quem_corrige='coleta-concacaf', situacao='aberto'),
    dict(id='SKN1-018', item='C jogos fora do pacote (empates "drw")', edicao='2004/05',
         clube="Newtown United; St. Peter's; St. Paul's United",
         o_que_esta_no_painel='Os dois empates sem placar da fase de liga ficaram de fora (o pacote tem 14 jogos da 1ª fase).',
         o_que_a_fonte_diz=(
             'stkitts05 l.55-58 "[Feb 19, inferred] Newtown U. drw St Peter\'s" e l.64-65 "[Feb 27] St Paul\'s drw St '
             'Peter\'s". O ler_rsssf.py da skn-1 (copiado do guy-1) ainda diz "Os empates sem placar (drw) ficam de fora" '
             '(l.101): o conserto do ATG1-006 (corrigido) ficou só em coleta/atg-1/ler_rsssf.py (l.125-133 e 484-486); '
             'aru-1, bah-1, ber-1 e aia-1 têm o mesmo comentário. | SUGESTÃO: os dois jogos como empate sem placar (como no '
             'atg-1: placar vazio, resultado "emp", observação "empate sem placar conhecido (drw)"); mexer em: '
             'coleta/skn-1/ler_rsssf.py (copiar o tratamento do atg-1) e, de uma vez, nas outras ligas que copiaram o leitor '
             'do guy-1.'),
         fonte='https://www.rsssf.org/tabless/stkitts05.html', gravidade='media', quem_corrige='coleta-concacaf',
         situacao='aberto'),
    dict(id='SKN1-019', item='D autores de gols', edicao='2009/10; 2008/09', clube="Newtown United; Garden Hotspurs; St. Paul's United",
         o_que_esta_no_painel=('2009/10 Newtown United 9-0 WAHS (21/01/2010): autor \'Orlando "Mitchum\' (2 gols, aspas no '
                               'nome). 2008/09 Garden Hotspurs 0-3 St. Paul\'s United (16/07/2009): nenhum autor.'),
         o_que_a_fonte_diz=(
             'stkitts2010 l.161-162 \'[Orlando "Mitchum 9, 84, ...\' (aspas da página); stkitts09 l.428-430 "[Javien '
             'Blanchette (also credited to Rasheed Hodge) 2, / Rasheed Hodge 25, George Isaac 66]": o parêntese e a quebra '
             'de linha fizeram o leitor descartar os 3 gols. | SUGESTÃO: "Orlando Mitchum"; no jogo de 2009 os 3 autores '
             '(Blanchette 2, com a nota "também creditado a Rasheed Hodge"; Hodge 25; Isaac 66); mexer em: '
             'coleta/skn-1/autores.py (tirar aspas soltas; aceitar "(also credited to X)").'),
         fonte='https://www.rsssf.org/tabless/stkitts2010.html ; https://www.rsssf.org/tabless/stkitts09.html',
         gravidade='baixa', quem_corrige='coleta-concacaf', situacao='aberto'),
    dict(id='SKN1-020', item='A qual é a 1ª divisão nacional (São Cristóvão x Névis)', edicao='2004/05; 2015/16; 2021/22 a 2025/26',
         clube='Village Superstars; Bath United',
         o_que_esta_no_painel=('Escopo A: a lista de campeões de São Cristóvão; a liga de Névis fora; o Bath United (Névis) '
                               'nas edições em que jogou a liga de São Cristóvão.'),
         o_que_a_fonte_diz=(
             'Houve UM playoff entre os campeões das duas ilhas: "Champion of Champions Cup 2005 - NB: first edition of playoff '
             'between champions of Saint Kitts and champions of Nevis" (stkitts05 l.149-158): Bath United 0-3 Village '
             'Superstars (24/04/2005, Grove Park), volta em Warner Park sem resultado. Não há outra edição nas páginas de '
             '2005/06 a 2026/27, a lista de campeões não a conta e o Village já é o campeão de 2004/05 no pacote. A Wikipédia '
             'en chama a liga de "the Saint Kitts top division"; a de Névis (N1 League / Nevis Premier Division) tem lista '
             'própria (stkittschamp, "Nevis"). Os clubes de Névis entram pela 2ª divisão de São Cristóvão (Bath United: '
             'Division I 2007/08, 2012/13 a 2014/15 e 2019/20; Premier 2015/16 e 2021/22 a 2025/26) e nunca foram campeões '
             'nem vices. Bath United com país SKN e região Saint John Figtree (Névis): certo. Nenhum título saiu de torneio '
             'com clubes de Névis, então não há pergunta ao Guilherme. | SUGESTÃO: nenhuma mudança; opcional, uma nota na '
             'edição 2004/05 sobre o Champion of Champions de 2005 (coleta/skn-1/explicacoes.py).'),
         fonte=('https://www.rsssf.org/tabless/stkitts05.html ; https://www.rsssf.org/tabless/stkittschamp.html ; '
                'https://en.wikipedia.org/wiki/SKNFA_Premier_League'),
         gravidade='baixa', quem_corrige='coleta-concacaf', situacao='nao-e-erro'),
    dict(id='SKN1-021', item='A campeões e finais pela imprensa e pela SKNFA (fonte independente)',
         edicao='2008/09; 2009/10; 2015/16; 2019/20; 2024; 2025', clube='',
         o_que_esta_no_painel=("Campeões St. Paul's United (2008/09, 2019/20, 2024, 2025) e Cayon Rockets (2015/16); jogos do "
                               'Final Four de 2009/10.'),
         o_que_a_fonte_diz=(
             'SKNVibes 30/12/2009 ("St. Pauls United FC securing the inaugural Super League Championship trophy"); SKNVibes '
             '17/05/2010 (Newtown 3-0 Conaree em 15/05 e St. Peters 1-0 St. Pauls em 16/05/2010, iguais ao pacote); SKNFA, '
             'evento 5980 (Conaree x Cayon, 17/06/2016, "Premier League - Best of 3": pênaltis 1-3, igual ao pacote); SKN Pulse '
             '18/12/2020 (St. Paul\'s campeão de 2019/20, 2-1 no Village no jogo 2, dois gols de Keithroy Freeman, "Golden '
             'Boot"); SportsMax (St. Paul\'s campeão de 2024 contra o St. Peters); SKNVibes 07/09/2025 (St. Paul\'s 2-0 '
             'Village, série 2-0). Tudo bate. O artilheiro de 2019/20 (Freeman) tem 2 fontes para o nome (Wikipédia en e SKN '
             'Pulse), mas o número (38) só a Wikipédia: pela D-75 fica sem. | SUGESTÃO: nenhuma; para os artilheiros de '
             '2017/18 a 2025/26, testar a API de jogadores da SKNFA (https://sknfa.com/wp-json/sportspress/v2/players) como 2ª '
             'fonte do número.'),
         fonte=('https://www.sknvibes.com/news/newsdetails.cfm/12585 ; https://www.sknvibes.com/news/newsdetails.cfm/14155 ; '
                'https://sknfa.com/wp-json/sportspress/v2/events/5980 ; https://sknpulse.com/?p=29157 ; '
                'https://sportsmax.tv/football/item/150858-s-l-horsfords-st-paul-s-united-crowned-2024-national-bank-premier-league-champions ; '
                'https://www.sknvibes.com/news/newsdetails.cfm/126522'),
         gravidade='baixa', quem_corrige='coleta-concacaf', situacao='nao-e-erro'),
]
for n in novos:
    n['competicao'] = 'skn-1'
    rows.append({k: n.get(k, '') for k in cab})
w = csv.DictWriter(open(f, 'w', encoding='utf-8', newline=''), fieldnames=cab)
w.writeheader()
w.writerows(rows)
print(len(rows), Counter((r['situacao'], r['gravidade']) for r in rows))
