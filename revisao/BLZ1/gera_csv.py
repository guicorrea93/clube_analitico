"""Revisão BLZ1 (24/12/2026): grava os achados da 1ª revisão da blz-1 em <SCRATCH>/RC6/achados_BLZ1.csv.
Uso (raiz): python -I revisao/BLZ1/gera_csv.py <SCRATCH>"""
import csv, sys

CAB = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
       'quem_corrige', 'situacao']
R = 'https://www.rsssf.org/tablesb/'
W = 'https://en.wikipedia.org/wiki/'
A = [
    ('B rebaixados', '2003', 'Jacintoville United',
     'Jacintoville United 7º em 2003 (BPFL) sem a marca de rebaixado; não joga 2004. No ar: não (a blz-1 não está no site).',
     'belize04a l.29 (página da temporada SEGUINTE): "Jacintoville United (Punta Gorda) Relegated 2003;". O leitor só procura na página da '
     'própria edição. | SUGESTÃO: marcar rebaixado; fonte: ' + R + 'belize04a.html; mexer em: coleta/blz-1/explicacoes.py '
     '(REBAIXADOS_OUTRAS_FONTES["2003"] = ("Jacintoville United", "RSSSF belize04a: Relegated 2003"))',
     R + 'belize04a.html', 'alta', 'coleta-concacaf', 'aberto'),
    ('B rebaixados', '2001/02', 'Lazio (Belize); Acros',
     'Só o Jacintoville United (10º) marcado como rebaixado em 2001/02; Lazio (7º) e Acros (8º) sem marca e fora de 2002/03.',
     'belize02 l.21-32 e 286-306: "7.Lazio ... Relegation Playoff", "8.Acros Bombers ... Relegation Playoff", "League to be reduced to 8 '
     'teams 2002/03"; no "Relegation Tournament" o Lazio eliminou o Acros (3-2 e 3-0) e perdeu a final para o San Pedro (1-0, 0-1, 2-5 pen): '
     '"NB: San Pedro qualified for 1st level 2002/03". A página não escreve "relegated" para os dois (por isso a gravidade média), mas só '
     'o San Pedro ficou. | SUGESTÃO: marcar Lazio e Acros rebaixados (perdedores da repescagem); fonte: ' + R + 'belize02.html; mexer em: '
     'coleta/comum-concacaf/classificacao_comum.py (_perdedor_playoff com "Relegation Tournament" de 3 clubes e amador) ou '
     'coleta/blz-1/explicacoes.py (REBAIXADOS_OUTRAS_FONTES)',
     R + 'belize02.html', 'media', 'coleta-concacaf', 'aberto'),
    ('E clubes', '1991-2002/03; 2008-2009 Apertura', 'La Victoria; Nizhee Corozal',
     'Dois clubes: La Victoria (Corozal; 1991 a 2002/03, 3 títulos) e Nizhee Corozal (Corozal; 2008 a 2009 Apertura, 1 título).',
     'RSSSF, lista de fundações: "1985 Nishee Corozal FC (Corozal Town) [founded as La Victoria FC]"; Wikipédia en, Nizhee Corozal: '
     '"La Victoria/Corozal Football Club ... was founded as La Victoria FC in 1985", títulos "1991–92, 1993–94 as La Victoria FC, 2009 '
     '(Spring)". Os anos não se sobrepõem. | SUGESTÃO: decisão BLZ1-D2 (rec.: juntar, nome de exibição "Nizhee Corozal" com La Victoria '
     'como nome de época); fonte: ' + R + 'belizefound.html ; ' + W + 'Nizhee_Corozal ; mexer em: coleta/blz-1/clubes_blz.py (REGRAS)',
     R + 'belizefound.html', 'media', 'coleta-concacaf', 'aberto'),
    ('E clubes', '2005/06; 2006; 2008; 2022 Apertura em diante', 'Benque Viejo United; Benque Viejo DC United',
     'Benque Viejo United (2005/06, 2006 e de 2022 Apertura em diante) e Benque Viejo DC United (2008) separados.',
     'Wikipédia en, Benque D.C. United: "Benque Viejo del Carmen United ... founded in July, 2004 as Benque Viejo Del Carmen UNITED ... '
     'During the 2005–06 season, Benque DC UNITED competed in the RFG Insurance Cup and in 2008 they played in the Super League" (o '
     'clube de 2005/06 é o de 2008); a RSSSF (lista de fundações) dá "1990 Benque DC United [founded as Benque FC]" (a origem diverge da '
     'en). O Benque Viejo United de 2022 em diante jogou com a licença do Police United (Wikipédia en, 2022–23 Premier League of Belize); '
     'nenhuma fonte o liga ao de 2004. | SUGESTÃO: decisão BLZ1-D3 (rec.: Benque Viejo DC United = Benque Viejo United de 2005/06 e '
     '2006; o de 2022 em diante fica separado, sem prova de continuidade); mexer em: coleta/blz-1/clubes_blz.py (REGRAS)',
     W + 'Benque_D.C._United', 'media', 'coleta-concacaf', 'aberto'),
    ('E clubes', '2010 Apertura', 'Toledo Ambassadors; Freedom Fighters',
     'Toledo Ambassadors (vice de 2010 Apertura) separado do Freedom Fighters (Paradise Freedom Fighters, 2010 Clausura e de 2012 em diante).',
     'RSSSF (página de 2010/11): "Toledo Ambassadors (possibly new name for Paradise Freedom Fighters)"; Wikipédia en: "Toledo '
     'Ambassadors" redireciona para Valley Pride Freedom Fighters (Punta Gorda, distrito de Toledo; fundado em 2008 como Freedom Fighters, '
     'como na lista de fundações da RSSSF). Os anos não se sobrepõem. | SUGESTÃO: decisão BLZ1-D4 (rec.: juntar, com "Toledo Ambassadors" '
     'como nome de época de 2010/11); mexer em: coleta/blz-1/clubes_blz.py (REGRAS)',
     W + 'Toledo_Ambassadors', 'media', 'coleta-concacaf', 'aberto'),
    ('D artilheiros', '2003; 2007; 2007/08', 'Kulture Yabra; Wagiya; FC Belize',
     'Artilheiros da "contagem dos gols com autor" (fonte única): 2003 Norman Nunez 14, 2007 Harrison Roaches 9, 2007/08 Jeromy James 17.',
     'D-75 (duas fontes que se conferem). Em 2007/08 a página belize08 (l.283) dá "Topscorer: 16 Jeromy James (FC Belize)" (a contagem dá '
     '17) e a Wikipédia en (Belize Premier Football League, "Top scorers") dá 2007–08 Daniel Jimenez (Hankook Verdes) 19; a en dá 2006–07 '
     'Deon McCaulay 19 e 2003–04 Kenton Galvez 11, sem bater com a contagem. Nenhuma edição tem duas fontes que se conferem. | SUGESTÃO: '
     'apagar as 3 linhas; mexer em: coleta/blz-1/importar.py (bloco da contagem de artilheiros)',
     R + 'belize08.html', 'media', 'coleta-concacaf', 'aberto'),
    ('C jogos', '2016 Apertura; 2017 Clausura', 'Freedom Fighters; FC Belize; Police United (Belize); Belmopan Bandits',
     '2016 Apertura: Freedom Fighters 0-2 FC Belize (09/10) e FC Belize 6-1 Freedom Fighters (04/12); 2017 Clausura: Police United 0-0 '
     'Belmopan Bandits (08/02) e Belmopan 1-1 Police (18/03).',
     'Wikipédia en, 2016–17 Premier League of Belize (matriz de resultados): Freedom Fighters 1-6 FC Belize e FC Belize 2-0 Freedom '
     'Fighters; Police 1-1 Belmopan e Belmopan 0-0 Police: o mando dos dois jogos de cada par está trocado (as tabelas ficam iguais). Os '
     'outros 124 jogos das duas fases batem. Sem 3ª fonte. | SUGESTÃO: manter a RSSSF (dá data e rodada) até conferir no Amandala '
     '(amandala.com.bz) ou no plbd1.com; mexer em: nada por ora (se a 3ª fonte der a en: coleta/blz-1/explicacoes.py, CORRIGE)',
     W + '2016%E2%80%9317_Premier_League_of_Belize', 'media', 'coleta-concacaf', 'aberto'),
    ('A escopo', '2011 Clausura (e 2007 a 2011)', 'Placencia Assassins',
     'O código chama a Super League de "a 2ª divisão (Super League)" (coleta/blz-1/importar.py l.558, no texto do relatório) e a deixa '
     'fora; 2011 Clausura (a BPFL, 4 clubes, abandonada antes da final) fica sem campeão.',
     'Wikipédia en, Super League of Belize: liga de 2006 a 2011 "no affiliation with the national federation", com clubes semiprofissionais, '
     'que se fundiu com a BPFL para criar a Premier League of Belize; campeões 2007 Tex Mar Boys, 2008 Valley Renaissance, 2009 Tex Mar Boys, '
     '2010 City Boys United, 2011 Placencia Assassin; 2011 Super League of Belize: 8 clubes, 68 jogos, completa. Não é 2ª divisão: era uma '
     'liga paralela, como a BPFL dissidente de 2002/03 a 2004, que entrou. A RSSSF (belizechamp) não a lista. | SUGESTÃO: decisão '
     'BLZ1-D1 (rec.: B, fora, como a lista da RSSSF e a federação; trocar o texto para "a Super League of Belize, liga não filiada de 2006 a '
     '2011"); mexer em: coleta/blz-1/importar.py (texto) e coleta/blz-1/edicoes.py (docstring)',
     W + 'Super_League_of_Belize', 'baixa', 'coleta-concacaf', 'aberto'),
    ('A títulos', '1991; 1991/92', 'La Victoria',
     'Duas edições com o La Victoria campeão: 1991 (final 0-0 e 3-1 com o Cemcol Milpros, 15/12/1991) e 1991/92 (3-2 com o Yabra SC).',
     'A Wikipédia en (Belize Premier Football League, "BPFL Champions") tem um título só, "1991–92: La Victoria", ligado à temporada de '
     '1991, e começa a sequência com ele (o artigo Nizhee Corozal também conta 1991–92 e 1993–94); a RSSSF (belizechamp e belize91) dá as '
     'duas finais, com adversários diferentes. Pode ser um título contado duas vezes, mas a en é pouco confiável aqui (mistura nomes do '
     'Sagitún e do Dolphins na história do clube). | SUGESTÃO: manter as duas edições da RSSSF e conferir no Amandala de dez/1991 e de 1992; '
     'mexer em: nada por ora',
     W + 'Belize_Premier_Football_League', 'baixa', 'coleta-concacaf', 'aberto'),
    ('D autores', '2004; 2011 Clausura', 'San Pedro Sea Hawks; FC Belize',
     'Autores com lixo no nome: "Orlando Pinelo 39 pk" (2004, jogo 2004-0011) e "Delwin Jones [pen" (2011 Clausura, jogo 2011-clausura-0003), '
     'sem minuto.',
     'Nos outros jogos o mesmo jogador está como "Orlando Pinelo" e "Delwin Jones" (gols.csv); a página da RSSSF escreve "39 pk" e '
     '"[pen" depois do nome. | SUGESTÃO: "Orlando Pinelo", minuto 39, pênalti; "Delwin Jones", pênalti; mexer em: coleta/blz-1/autores.py '
     '(minuto colado ao nome com "pk" e colchete aberto)',
     R + 'belize04.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('A edições', '2010 Apertura; 2013 Apertura; 2014 Apertura', '',
     'edicoes.csv com ano_fim = ano_inicio (2010, 2013, 2014), mas os jogos vão até 13/02/2011, 08/02/2014 e 18/01/2015.',
     'partidas.csv do pacote (varredura: "data fora dos anos da edição", 27 jogos) | SUGESTÃO: ano_fim pelo último jogo (2011, 2014, '
     '2015), sem mudar o rótulo; mexer em: coleta/blz-1/edicoes.py',
     R + 'belize2011.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('E clubes', 'vários', 'San Pedro Dolphins; San Pedro Sea Hawks; Sagitún; La Victoria; Kulture Yabra',
     'Identidades da coleta pelas notas das páginas de temporada: San Pedro Turquoise = San Pedro Sea Hawks; Corozál Victory = La Victoria; '
     'Kulture Yabra até 2005.',
     'A lista de fundações da RSSSF diz outra coisa: "1982 San Pedro Dolphins FC [founded as San Pedro Turquoise]", "1992 Corozal Victory FC '
     '(Independence Village) [founded as Sagitun FC]" e "1974 Kulture Yabra SC [founded on Nov 16 as Yabra FC; dissolved 2004]" (a '
     'belizechamp: "Yabra SC were founded 1983"). As notas das temporadas são diretas ("San Pedro Turquoise FC were renamed San Pedro Sea '
     'Hawks"; "La Victoria were renamed Corozál Victory"), e Sagitún e La Victoria jogam juntos de 1999/00 a 2002/03. | SUGESTÃO: manter as '
     'identidades da coleta e anotar a divergência na observação dos clubes; mexer em: coleta/blz-1/clubes_blz.py (docstring)',
     R + 'belizefound.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('A títulos', 'todas', '',
     '53 campeões e os vices da lista da RSSSF, mais 2011 e 2020 Clausura sem campeão.',
     'Wikipédia en, Premier League of Belize ("League champions", 2012 a 2025–26): 26 campeões e 26 vices iguais e 2019–20 Closing '
     'abandonado; Belize Premier Football League ("Previous winners", 1991–92 a 2010–11): os 20 campeões iguais na sequência (fora a dúvida '
     'BLZ1-009), inclusive a BPFL dissidente de 2002/03 a 2004 e o "2006–07" do FC Belize (o mesmo rótulo do pacote); 2021–22 FFB Top '
     'League: Verdes 1º e Altitude 2º nas duas tabelas. Os rótulos "AAAA Apertura" (Opening de AAAA/AA+1) e "AAAA Clausura" (Closing) '
     'batem com as temporadas da en. Sem 2ª fonte: 2026 Apertura (Verdes x Napoles; a busca só achou a pré-temporada e a liga feminina). '
     '| nada a mudar',
     W + 'Premier_League_of_Belize', 'alta', 'coleta-concacaf', 'nao-e-erro'),
    ('C jogos', '2010 Apertura; 2013 Apertura; 2014 Clausura; 2016 Apertura; 2017 Clausura; 2018 Apertura; 2019 Clausura; 2021 Apertura; 2022 Clausura; 2022 Apertura; 2023 Clausura', '',
     'Jogos e tabelas da fase regular.',
     'Wikipédia en (páginas de temporada 2010–11, 2013–14, 2016–17, 2018–19, 2021–22 e 2022–23): 414 jogos casados pela matriz, 408 '
     'iguais (4 no BLZ1-007; 2 de 2023 Clausura que a en dá com placar e o pacote como abandonado e não jogado, com os jogos refeitos no '
     'pacote: a tabela da en fecha com o pacote); 76 de 83 linhas de tabela iguais: as 5 de 2010 Apertura diferem só nos 3 gols dos W.O. '
     'contra o San Pedro Sea Dogs (a en conta W.O. sem gols; a RSSSF com 3-0) e as 2 de 2014 Clausura em 1 gol (Belmopan x FC Belize, sem '
     '3ª fonte). Script e saída: revisao/BLZ1/wiki_temporadas.py e .txt. | nada a mudar',
     W + '2018%E2%80%9319_Premier_League_of_Belize', 'media', 'coleta-concacaf', 'nao-e-erro'),
    ('E clubes', 'vários', 'Altitude; Placencia Assassins; Belmopan Bandits; Verdes FC',
     'Altitude (= Altitude Assassins de 2018 Apertura) separado do Placencia Assassins; Belmopan Bandits = Internacional FC = Belmopan FC; '
     'Verdes = Real Verdes = Hankook Verdes.',
     'Wikipédia en, Altitude FC: fundado em 2013, jogou 2018–19 como "Altitude Assassins" com a franquia arrendada do Placencia Assassins e '
     'entrou na PLB com franquia própria em 2019; Belmopan FC: "founded in 1986 as the Builders Hardware Bandits", "rebranded as '
     'Bandits-Internacional FC" (2023) e "rebranded as Belmopan FC" (11/2024); Verdes FC: "established in 1976 as Real Verdes", '
     '"previously Hankook Verdes"; RSSSF, lista de fundações: "1976 Hankook Verdes FC [founded as Real Verdes]". Nenhum nome do pacote '
     'colide com clube do banco ou de outro pacote (revisao/BLZ1/clubes_e_gols.txt). | nada a mudar',
     W + 'Altitude_FC_(Belize)', 'media', 'coleta-concacaf', 'nao-e-erro'),
]
saida = sys.argv[1].rstrip('/\\') + '/RC6/achados_BLZ1.csv'
with open(saida, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for i, (item, ed, cl, painel, fonte_diz, fonte, grav, quem, sit) in enumerate(A, 1):
        w.writerow([f'BLZ1-{i:03d}', 'blz-1', item, ed, cl, painel, fonte_diz, fonte, grav, quem, sit])
print(saida, len(A))
