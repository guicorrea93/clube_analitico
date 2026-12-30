"""Revisão OMA1 (30/12/2026): grava SCRATCH/RC6/achados_OMA1.csv (1ª revisão da oma-1, pacote do commit db3f88213).
Uso (raiz): python -I revisao/OMA1/gera_csv.py <SCRATCH/RC6>"""
import csv, sys
CAB = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
R = 'https://www.rsssf.org/tableso/'
L = [
 ['OMA1-001', 'oma-1', 'B rebaixados sem marca', '2000/01; 2007/08; 2010/11; 2012/13; 2015/16; 2016/17',
  "Muscat e Bosher (2000/01); Al-Wahda de Sur (2007/08); Muscat (2010/11); Al-Tali'aa (2012/13); Al-Musannah (2015/16); Al-Khaburah (2016/17)",
  'pacote (commit db3f88213): os 7 sem marca de rebaixado (situacao vazia; nos 5 da repescagem só a observação "foi à repescagem contra a 1ª divisão"); nenhum deles joga a temporada seguinte no pacote',
  'RSSSF: oman01 "Relegated: Rowi and Boshar" (a tabela não marca); oman08 "NB: Al-Wahda lost promotion/relegation playoff against Sohar"; oman2011 "Fanja 0-1 Muscat / Muscat 1-2 Fanja [aet] NB: Muscat relegated"; oman2013 "Sohar 0-0 Talee\'a / Talee\'a 1-1 Sohar NB: Sohar promoted on away goal"; oman2016 "Jalan 2-1 Masnaah NB: Jalan promoted, Masnaah relegated"; oman2017 "Khabourah 1-1 Mirbat NB: Mirbat promoted, Al-Khabourah relegated". Causa: importar.py (~l. 634-643) só marca o "Relegated" da linha da tabela e não lê as linhas "Relegated: ..." nem "NB: X relegated" depois da repescagem (que fica fora, plano 2.2); mesmo defeito da IRQ1/JOR1 e UZB1-012 | SUGESTÃO: situacao = rebaixado nos 7, com a nota "perdeu a repescagem contra o <clube> (2ª divisão)" nos 5 da repescagem e "RSSSF: Relegated: Rowi and Boshar" em 2000/01; mexer em: coleta/oma-1/importar.py (dicionário REBAIXADOS como o do coleta/kuw-1/importar.py, ou ler "Relegated:"/"NB: ... relegated" no código comum)',
  R + 'oman01.html; ' + R + 'oman08.html; ' + R + 'oman2011.html; ' + R + 'oman2013.html; ' + R + 'oman2016.html; ' + R + 'oman2017.html (saída: revisao/OMA1/rebaixados_rsssf.txt)',
  'alta', 'coleta-asia', 'aberto'],
 ['OMA1-002', 'oma-1', 'B rebaixado a mais', '2011/12', 'Al-Musannah',
  'pacote: 11º Al-Musannah com situacao "rebaixado"; o próprio pacote tem o Al-Musannah em 2012/13 (9º) e a ficha diz que ele "ficou na 1ª divisão"',
  'RSSSF oman2012: "NB: afterwards it was decided to extend the top level to 14 clubs; due to this, Salalah and Al-Masnaa regained their place at the top level". No kuw-1 o caso igual (Kazma 2012/13, "not relegated as top level eventually extended") fica sem a marca | SUGESTÃO: situacao vazia no Al-Musannah 2011/12, com a nota "terminou na zona de rebaixamento e ficou pela ampliação da liga a 14 clubes"; fonte: ' + R + 'oman2012.html ; mexer em: coleta/oma-1/importar.py (a marca vem do "Relegated" da tabela; precisa de uma exceção por temporada)',
  R + 'oman2012.html', 'alta', 'coleta-asia', 'aberto'],
 ['OMA1-003', 'oma-1', 'D artilheiro de um jogo só', '1994/95', 'Sur; Al-Seeb',
  'pacote: artilheiros 1994/95 = Mohamed Khamis, Yousef Saleh (Sur) e Hammoud Khalfan (Al-Seeb) com 1 gol, "soma dos gols com autor (3 de 3)"',
  'A edição tem 26 jogos por clube e o pacote só tem o desempate do título (Sur 2-1 Al-Seeb): os 3 gols são os do desempate. A regra dos 95% (importar.py, "if gols_ed and autores_ed >= 0.95 * gols_ed") conta só os gols dos jogos que estão no pacote, não os da temporada. Nenhuma fonte dá o artilheiro de 1994/95 (a RSSSF oman95 não tem lista). Mesmo defeito da JOR1-002 (1996/97) | SUGESTÃO: sem artilheiro em 1994/95; a regra deve exigir que os jogos da edição estejam completos (ou comparar com os gols da tabela final); mexer em: coleta/oma-1/importar.py (bloco dos artilheiros, ~l. 766 e 832) e o modelo comum de onde ele foi copiado',
  R + 'oman95.html', 'media', 'coleta-asia', 'aberto'],
 ['OMA1-004', 'oma-1', 'D grafias do mesmo jogador', '1998/99 a 2004/05', 'vários',
  'pacote: 21 pares de grafias do mesmo jogador no mesmo clube e temporada, guardados como jogadores diferentes (lista em revisao/OMA1/variantes_nomes.txt). Ex.: 1999/00 Al-Seeb "Hmoud Khalfan" (4), "Mahmoud Khalfan" (1) e "Hmood Khlfan" (2); 1998/99 Sohar "Dawood Suleyman" (4), "Dawood Soleyman" (1), "Dawood Sleyman" (1); 2004/05 Al-Nasr "Majdi Shaaban" (3) e "Majdi Shaabane" (1)',
  'Na página da RSSSF o mesmo jogador aparece com grafias diferentes de uma rodada para outra; a artilharia por clube no painel vai dividir o jogador (como na QAT1-005) | SUGESTÃO: dicionário de grafias (variante -> nome) por temporada e clube, aplicado antes de gravar gols.csv; fonte: as próprias páginas da RSSSF (oman99, oman00, oman05); mexer em: coleta/oma-1/explicacoes.py (dicionário novo) e importar.py',
  R + 'oman99.html; ' + R + 'oman00.html; ' + R + 'oman05.html', 'media', 'coleta-asia', 'aberto'],
 ['OMA1-005', 'oma-1', 'E identidade de clubes (D-29 a)', '1977/78 a 2025/26', 'Muscat; Ahli Sidab; Al-Nahda de Buraimi',
  'pacote: Muscat = Rowi (com os títulos de 1977/78 e 2002/03); Ahli Sidab = Al-Ahli (título de 1981/82); Al-Nahda separado do Buraimi',
  'Wikipédia ar: "نادي مسقط ... تأسس النادي في خريف عام 2004 بعد دمج ناديين هما نادي روي ونادي البستان" e conta os títulos do Rowi (1977/78, 2002/03) como do Muscat; "أهلي سداب ... تأسس في 18 أبريل 2004 بعد دمج ناديا الأهلي وسداب", e a lista de campeões da ar dá 1981/82 ao Ahli Sidab; Al-Nahda "تأسس عام 2003" em Buraimi. Fusão em que o clube novo assume a história de um dos dois = continuação (D-29 a, item 4). O Salalah = Al-Hilal não dá para confirmar: a ar só diz "تأسس في 1981", sem o Al-Hilal | SUGESTÃO: nenhuma (está certo); fonte: https://ar.wikipedia.org/wiki/نادي_مسقط ; https://ar.wikipedia.org/wiki/أهلي_سداب',
  'https://ar.wikipedia.org/wiki/نادي_مسقط; https://ar.wikipedia.org/wiki/أهلي_سداب; https://ar.wikipedia.org/wiki/نادي_النهضة_(عمان); https://ar.wikipedia.org/wiki/الدوري_العماني',
  'baixa', 'coleta-asia', 'nao-e-erro'],
]
with open(sys.argv[1].rstrip('/') + '/achados_OMA1.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(CAB); w.writerows(L)
print(len(L), 'achados')
