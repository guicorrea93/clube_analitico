"""Revisão do grupo de copas da Oceania (23/12/2026): grava os 5 CSVs de achados (COKC, SAMC, ASAC, TGAC, TUVC).
Uso (raiz): python -I revisao/COKC/gera_csv.py <SCRATCH/RC6>"""
import csv
import os
import sys

OUT = sys.argv[1]
CAB = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
       'quem_corrige', 'situacao']
CIN11 = 'https://cookislandsnews.com/?p=113280'
SN14 = ('https://web.archive.org/web/20160201172145/http://www.samoanews.com/content/en/'
        'utulei-youth-wins-president%E2%80%99s-cup-2-1-thriller')
SN13 = 'https://web.archive.org/web/20140911001935/http://www.samoanews.com/node/79714'
VSP = 'o mesmo código de "vitória sem placar" do COKC-002, não "wo"'
A = {}
A['COKC'] = [
    ('cok-copa', 'C placares (semifinais)', '2011', 'Nikao Sokattak; Titikaveka; Tupapa Maraerenga; Takuvaine',
     'pacote (não está no banco nem no site): as 2 semifinais de 10/12/2011 sem placar, resultado_especial "wo" (o painel '
     'mostraria "W.O."): Nikao Sokattak x Titikaveka (vitória do Nikao) e Takuvaine x Tupapa Maraerenga (vitória do Tupapa)',
     'Cook Islands News, "Sokattak and Tupapa head to cup final" (segunda-feira 12/12/2011): "Premier Men-Tupapa 5 vs '
     'Takuvaine 1" (Matavera School grounds) e "Premier Men-Nikao Sokattak 4 vs Titikaveka 0" (Victoria Park), jogos do fim '
     'de semana; a RSSSF cook2011 só tem "bt"/"lt" [Dec 10]. Jogos disputados, não W.O. | SUGESTÃO: Nikao Sokattak 4-0 '
     'Titikaveka e Takuvaine 1-5 Tupapa Maraerenga (mando da RSSSF), sem resultado_especial, com a nota "placar do Cook '
     'Islands News (12/12/2011)"; autores no gols_texto se quiser (Tupapa: Campbell Best 2, Twin Tiro, Temaeva Smith, '
     'Steven Hiro; Takuvaine: Ronnie Sakai; Nikao: Teariki Mateariki, Jonathan Rowe, John Bartilard 2); fonte: ' + CIN11 +
     ' ; mexer em: coleta/cok-copa/importar.py (CORRIGE)',
     CIN11, 'media', 'coleta-oceania', 'aberto'),
    ('cok-copa', 'C W.O. (texto)', '1998/99; 2007; 2011', 'Avatiu; Nikao Sokattak; Titikaveka',
     'resultado_especial "wo" em jogos que a RSSSF dá só como vitória sem placar ("bt"/"lt"): finais de 1998/99 (Avatiu x '
     'Tupapa Maraerenga) e 2007 (Nikao Sokattak x Tupapa Maraerenga), quartas de 2011 (Titikaveka x Puaikura) e as 2 '
     'semifinais de 2011 (ver COKC-001); o painel escreve "W.O." para "wo" (painel/index.html, SEM_PLACAR)',
     'RSSSF cook99 ("Avatiu FC bt Tupapa FC"), cook07 ("Nikao Sokattak bt Tupapa"), cook2011 ("Titikaveka bt Arorangi"): '
     'bt = venceu, placar não conhecido; jogo disputado. É o defeito CIV1-014/LCA1-007, aqui em duas finais | SUGESTÃO: um '
     'código próprio de "vitória sem placar" no pacote e no painel (ex.: resultado_especial "vsp", rótulo "vitória (placar '
     'desconhecido)"), nunca "wo"; a observação já diz "vitória do X sem placar conhecido"; fonte: '
     'https://www.rsssf.org/tablesc/cook2011.html ; mexer em: coleta/cok-copa/ler.py (_JOGO, bt/lt) e no código comum '
     'coleta/comum-oceania/rsssf_oce.py (especial), com o rótulo novo em painel/index.html (SEM_PLACAR)',
     'https://www.rsssf.org/tablesc/cook99.html ; https://www.rsssf.org/tablesc/cook07.html ; '
     'https://www.rsssf.org/tablesc/cook2011.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('cok-copa', 'C jogo repetido em duas competições', '1984', 'Titikaveka; Puaikura',
     'a final de 1984 Titikaveka 6-1 Puaikura está no pacote da cok-copa (rsssf:cook84:34) e também na cok-1 de 1984 '
     '(Final da Round Cup, rsssf:cook84:33, já no banco e no site): o mesmo jogo duas vezes, nas duas competições',
     'RSSSF cook84: "Round Cup (championship) ... Final: Titikaveka 6-1 Arorangi" e logo abaixo "Cup Final 1984: '
     'Titikaveka 6-1 Arorangi" (mesmo par, mesmo placar, sem data); o recado de fim de coleta (item 7) já desconfia que a '
     '"Cup" de 1984 foi o playoff dos 4 primeiros da liga | SUGESTÃO: decisão COKC-D1 (recomendação: cok-copa 1984 só com o '
     'campeão, sem o jogo, e a nota "a RSSSF dá a mesma final 6-1 da Round Cup"); fonte: '
     'https://www.rsssf.org/tablesc/cook84.html ; mexer em: coleta/cok-copa/ler.py (TRECHOS e TROCA de 1984) e importar.py (OBS)',
     'https://www.rsssf.org/tablesc/cook84.html', 'media', 'coleta-oceania', 'aberto'),
    ('cok-copa', 'C data (final abandonada)', '2016', 'Puaikura; Avatiu',
     'final abandonada Puaikura x Avatiu em 2016-12-16 ("abd"), repetida em 21/12 (6-2)',
     'Cook Islands News, 19/12/2016 ("Extreme wet weather on Saturday forced a decision on the referee to stop play in the '
     '30th minute of the premier men\'s final between Puaikura and Avatiu") e 20/12/2016 ("abandoned after heavy downpour on '
     'Saturday. It will be replayed tomorrow at 5pm"): sábado = 17/12/2016; a repetição em 21/12 bate. A RSSSF cook2016 diz '
     '[Dec 16] | SUGESTÃO: data 2016-12-17 na final abandonada, com a nota "RSSSF: 16/12; Cook Islands News: sábado, 17/12, '
     'parado aos 30 min"; fonte: https://cookislandsnews.com/?p=108897 ; mexer em: coleta/cok-copa/importar.py (CORRIGE)',
     'https://cookislandsnews.com/?p=108897 ; https://cookislandsnews.com/?p=108895', 'baixa', 'coleta-oceania', 'aberto'),
    ('cok-copa', 'C datas que faltam', '2013; 2017', 'vários',
     'sem data: semifinais e final de 2013, final de 2017',
     'Cook Islands News 09/12/2013 ("Puaikura, Tupapa in knockout cup final"): Puaikura 2-1 Nikao "on Saturday" '
     '(07/12/2013), Tupapa 5-0 Matavera "on Friday" (06/12/2013), final "on Saturday December 14"; 18/12/2017 ("Puaikura '
     'claim Knockout Cup title"): 2-1 sobre o Takuvaine "on Saturday" (16/12/2017); os placares batem com a RSSSF | '
     'SUGESTÃO: semifinais de 2013 em 2013-12-06 (Matavera x Tupapa) e 2013-12-07 (Puaikura x Nikao), final em 2013-12-14; '
     'final de 2017 em 2017-12-16; fonte: https://cookislandsnews.com/?p=111249 ; mexer em: coleta/cok-copa/importar.py '
     '(CORRIGE: data)',
     'https://cookislandsnews.com/?p=111249 ; https://cookislandsnews.com/soccer/puaikura-claim-knockout-cup-title',
     'baixa', 'coleta-oceania', 'aberto'),
    ('cok-copa', 'D autor do gol', '2011', 'Nikao Sokattak',
     'final de 2011 Nikao Sokattak 1-0 Tupapa Maraerenga com gols_texto "Romeo Keu"',
     'Cook Islands News 19/12/2011 ("Sokattak win KO Cup"): "a throw in by Kunda Tom found an unmarked Jonathon Rowe to nod '
     'the ball past Tupapa\'s goalkeeper"; Romeo Keu é o capitão citado depois. A RSSSF cook2011 dá [Romeo Keu] | SUGESTÃO: '
     'gols_texto "Jonathon Rowe" com a nota "RSSSF: Romeo Keu"; fonte: https://cookislandsnews.com/?p=113238 ; mexer em: '
     'coleta/cok-copa/importar.py (CORRIGE)',
     'https://cookislandsnews.com/?p=113238', 'baixa', 'coleta-oceania', 'aberto'),
    ('cok-copa', 'C data (final)', '2024', 'Tupapa Maraerenga; Nikao Sokattak',
     'final de 2024 em 2024-12-14 (Tupapa Maraerenga 3-3 Nikao Sokattak, 4-3 pên.)',
     'Cook Islands News, sexta-feira 20/12/2024 ("Tupapa-Maraerenga FC creates history"): "The final match of the 2024 CIFA '
     'Knockout Competition, played on Wednesday" (= 18/12/2024), placar e pênaltis iguais; a RSSSF cook2024 diz [Dec 14]. '
     'Uma fonte contra outra | SUGESTÃO: manter 14/12 com a nota "o Cook Islands News diz que a final foi numa quarta-feira '
     '(18/12)"; procurar 3ª fonte (página da CIFA no Facebook) antes de trocar; fonte: https://cookislandsnews.com/?p=275520 ; '
     'mexer em: coleta/cok-copa/importar.py (OBS)',
     'https://cookislandsnews.com/?p=275520', 'baixa', 'coleta-oceania', 'aberto'),
    ('cok-copa', 'B classificação (edições sem fase)', '1950-1997; 2000; 2001; 2004; 2005; 2008', 'vários',
     'classificação final: 2 linhas nas edições só com a final tiradas das páginas do ano (1984, 1999, 2002, 2003, 2007, '
     '2009), nenhuma nas finais tiradas da lista (2000, 2001, 2004) e nenhuma nas 17 edições só com o campeão (1950-1983, '
     '1985, 1991-1997, 2005, 2008)',
     'regra que o roteiro dá para a Oceania (D-31): edição só com o campeão = uma linha na classificação; a tuv-copa faz '
     'assim (2016, 2017, 2019, 2024); dentro da própria cok-copa as finais têm tratamento diferente conforme a origem | '
     'SUGESTÃO: uma linha (o campeão) nas 17 edições só com o campeão; nas 9 edições só com a final, a mesma regra para todas '
     '(2 linhas, campeão e vice, como 1984/1999/2002); fonte: docs/revisao/decisoes-guilherme.md (D-31) e '
     'data/coleta/tuv-copa/pacote/classificacao_final.csv; mexer em: coleta/cok-copa/importar.py (montagem do '
     'classificacao_final.csv)',
     'data/coleta/cok-copa/pacote/classificacao_final.csv', 'baixa', 'coleta-oceania', 'aberto'),
    ('cok-copa', 'A ficha gerada (documentação)', 'todas', '',
     'coleta/comum-oceania/documentacao/cok-copa.md (e sam-copa, asa-copa, tga-copa, tuv-copa): "Número de clubes: 1950 a '
     '1997:  clubes", "Pontos por vitória: 1950 a 2026: " (vazios) e "Identidade dos clubes" com a docstring vazia, porque '
     'aponta coleta/cok-copa/clubes_cok.py, que não existe (os clubes vêm de coleta/cok-1/clubes_cok.py)',
     'coleta/comum-oceania/documentar.py, linhas 471 e 534 (PAIS[slug] -> coleta/<slug>/clubes_<sufixo>.py) | SUGESTÃO: '
     'pular a linha quando num_clubes/pontos_vitoria estão vazios; nas copas, ler a docstring do clubes_<pais>.py da 1ª '
     'divisão (coleta/<pais>-1/); fonte: a própria ficha; mexer em: coleta/comum-oceania/documentar.py',
     'coleta/comum-oceania/documentacao/cok-copa.md', 'baixa', 'coleta-oceania', 'aberto'),
    ('cok-copa', 'C 1ª fase de 2025 (Wikipédia x RSSSF)', '2025', 'Matavera; Titikaveka; Avatiu; Puaikura',
     'pacote pela RSSSF: Matavera 2-0 Titikaveka, Avatiu 2-1 Puaikura (01/11), semifinal Tupapa 2-1 Avatiu',
     'a Wikipédia en "2025 Cook Islands Cup" (marcada "refimprove", cita só a RSSSF) dá Puaikura 1-0 Titikaveka, Avatiu 1-2 '
     'Matavera e Tupapa 2-1 Puaikura; a RSSSF cook-wom2025 (copa feminina, mesmos dias) tem Puaikura 1-0 Matavera e Tupapa '
     '2-1 Avatiu: a Wikipédia parece ter misturado jogos femininos. Sem 3ª fonte (o Cook Islands News de 2025 não foi '
     'achado) | SUGESTÃO: nada (fica a RSSSF, como a coleta fez); fonte: https://www.rsssf.org/tablesc/cook2025.html ; '
     'https://rsssf.org/tablesc/cook-wom2025.html',
     'https://en.wikipedia.org/wiki/2025_Cook_Islands_Cup', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('cok-copa', 'C pênaltis da final', '2022', 'Nikao Sokattak; Tupapa Maraerenga',
     'final de 2022 Tupapa Maraerenga 1-1 Nikao Sokattak, 3-5 nos pênaltis',
     'Cook Islands News 19/12/2022 ("Nikao, Titikaveka crowned champs"): 1-1 e "to end the match 6-4 in Nikao\'s favour"; o '
     '6-4 é a soma (1+5 x 1+3), não o placar dos pênaltis: bate com o 5-3 da RSSSF | SUGESTÃO: nada; fonte: '
     'https://cookislandsnews.com/?p=252293',
     'https://cookislandsnews.com/?p=252293', 'baixa', 'coleta-oceania', 'nao-e-erro'),
]
A['SAMC'] = [
    ('sam-copa', 'C W.O. (texto)', '1999', "Moaula United; Moata'a; Maagao; Vaivase-Tai",
     'resultado_especial "wo" (o painel mostraria "W.O.") nos 4 jogos das quartas (Moata\'a x Fa\'atoia United, Vaitoloa x '
     'Maagao, Vaivase-Tai x Sogi, Togafuafua x Moaula United) e na FINAL (Moata\'a x Moaula United, 08/12/1999)',
     'RSSSF samoa99: "Moataa bt Faatoia", "Vaitoloa lt Maagao", "Vaivase-tai bt Sogi", "Toafuafua lt Moaula", "Final [Dec 8] '
     'Moataa lt Moaula": vitória sem placar conhecido, jogo disputado (os W.O. de verdade, "w/o" de 2005, estão certos) | '
     'SUGESTÃO: ' + VSP + '; fonte: https://www.rsssf.org/tabless/samoa99.html ; mexer em: coleta/sam-copa/importar.py '
     '(_JOGO, bt/lt) e coleta/comum-oceania/rsssf_oce.py',
     'https://www.rsssf.org/tabless/samoa99.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('sam-copa', 'B classificação (edições só com o campeão)', '1998; 2002; 2014', 'Togafuafua; Lepea; Kiwi',
     'nenhuma linha na classificação final nas 3 edições só com o campeão',
     'regra que o roteiro dá para a Oceania (D-31): edição só com o campeão = uma linha; a tuv-copa faz assim | SUGESTÃO: '
     'uma linha (o campeão) em 1998, 2002 e 2014; fonte: data/coleta/tuv-copa/pacote/classificacao_final.csv; mexer em: '
     'coleta/sam-copa/importar.py (CAMPEAO_SO e a montagem do classificacao_final.csv)',
     'data/coleta/sam-copa/pacote/classificacao_final.csv', 'baixa', 'coleta-oceania', 'aberto'),
    ('sam-copa', 'A escopo (Champ of Champs)', '2000-2003', '',
     'a lista de copas da RSSSF põe o "Champ of Champs" 2000-2003 (Gold Star, Strickland Brothers, Vaivase-tai, Strickland '
     'Brothers) no bloco "Upolu"; o pacote não tem essas edições',
     'escopo aprovado pelo Guilherme em 22/12 (coleta/comum-oceania/COMECE-AQUI.md, "Samoa: escopo da copa"): o Champ of '
     'Champs fica para a fase 4; sem prova nova (a lista é a mesma que a coleta leu) | SUGESTÃO: nada; fonte: '
     'https://www.rsssf.org/tabless/samoacuphist.html',
     'https://www.rsssf.org/tabless/samoacuphist.html', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('sam-copa', 'C W.O. contraditório', '2005', 'Lupe ole Soaga; Vaivase-Tai',
     '1ª fase: Lupe ole Soaga x Vaivase-Tai "wo" (W.O. a favor do Lupe), e o Vaivase-Tai joga a 2ª fase (0-0, 1-2 pên. com o '
     'Central United)',
     'RSSSF samoa05: "Lupe ole Soaga w/o Vaivase-tai (?!)" e "AST Central U. 0-0 Vaivase-tai [2-1 pen]": a própria RSSSF marca '
     'a contradição; sem 2ª fonte. Os semifinalistas (Konica, Lupe ole Soaga, Fa\'atoia, AST Central United) e a "Grand Final '
     '[Sep 24]" sem resultado batem com o pacote (D-31: sem campeão) | SUGESTÃO: nada (como está, com a nota); fonte: '
     'https://www.rsssf.org/tabless/samoa05.html',
     'https://www.rsssf.org/tabless/samoa05.html', 'baixa', 'coleta-oceania', 'nao-e-erro'),
]
A['ASAC'] = [
    ('asa-copa', 'C data (final)', '2014', 'Utulei Youth; Lion Heart',
     'final de 2014 Utulei Youth 2-1 Lion Heart sem data (a observação diz que a FFAS dá "sábado, 28/11" e o sábado foi 29/11)',
     'Samoa News, 05/12/2014, "Utulei Youth wins President\'s Cup in 2-1 thriller" (FFAS Media): o texto repete "Saturday, '
     'Nov. 28", mas as duas legendas das fotos dizem "on Saturday, November 29, 2014 at Pago Park Soccer Stadium" (a do troféu '
     'do Utulei Youth e a do PanSa feminino); 29/11/2014 foi sábado | SUGESTÃO: data 2014-11-29, com a nota "a FFAS escreve '
     'sábado, 28/11; as legendas e o calendário dão 29/11"; fonte: ' + SN14 + ' ; mexer em: coleta/asa-copa/importar.py '
     '(FINAL_2014)',
     SN14, 'baixa', 'coleta-oceania', 'aberto'),
    ('asa-copa', 'C estádio e autores (final)', '2013', 'FC SKBC; Taputimu Youth',
     'final de 2013 FC SKBC 3-2 Taputimu Youth em 14/12/2013, sem estádio e sem autores',
     'Samoa News 17/12/2013, "FC SKBC wins thrilling President\'s Cup final" (FFAS Media): 3-2 em 14/12 no Pago Park Soccer '
     'Stadium; Gun Kang fez os 3 gols do SKBC, todos de pênalti (o Taputimu empatou 2-2 antes do intervalo); placar e data '
     'batem | SUGESTÃO: estadio "Pago Park", cidade "Pago Pago" e gols_texto "Gun Kang (3, pên.)"; fonte: ' + SN13 +
     ' ; mexer em: coleta/asa-copa/importar.py (EDICOES/OBS de 2013)',
     SN13, 'baixa', 'coleta-oceania', 'aberto'),
    ('asa-copa', 'C final de 2014 (copa x Cup Match da liga)', '2014', 'Utulei Youth; Lion Heart',
     'campeão Utulei Youth, vice Lion Heart, final 2-1 pela FFAS',
     'Samoa News 05/12/2014: "Utulei Youth hoisted the men\'s FFAS President\'s Perpetual Cup after beating Lion Heart in a '
     'thrilling 2-1 match"; é a final da copa (troféu e MVP da final), não o "Cup Match" da liga; a lista da RSSSF não '
     'confundiu | SUGESTÃO: nada; fonte: ' + SN14,
     SN14, 'baixa', 'coleta-oceania', 'nao-e-erro'),
]
A['TGAC'] = [
    ('tga-copa', 'C oitavas (vencedor nos pênaltis)', '2020', "Lotoha'apai United; Nukuhetulu",
     'oitavas (28/11/2020): Lotoha\'apai United x Nukuhetulu "emp", pênaltis 5-4 para o Lotoha\'apai; mas o Nukuhetulu joga '
     'as quartas (Navutoka 1-0 Nukuhetulu, 05/12) e a classificação o põe em 8º ("alcançou: quartas") e o Lotoha\'apai em 9º '
     '("oitavas"): o pacote se contradiz (o jogo dá a vaga a um, a tabela ao outro)',
     'RSSSF tonga2020: "Lotoha\'apai drw Nukuhetulu [5-4 pen]", mas depois "Navutoka 1-0 Nukuhetulu" (quartas), "Ha\'amoko '
     '1-2 Nukuhetulu" (semifinal de 5º-8º) e "Fifth Place Match: Folaha - Nukuhetulu": três linhas dizem que quem passou foi '
     'o Nukuhetulu; sem 2ª fonte (a fonte da RSSSF é o Facebook da TFA) | SUGESTÃO: decisão TGAC-D1 (recomendação: pênaltis '
     '4-5, vitória do Nukuhetulu, com a nota "a RSSSF escreve 5-4 para o Lotoha\'apai, mas o Nukuhetulu jogou as quartas e a '
     'disputa de 5º-8º"); fonte: https://www.rsssf.org/tablest/tonga2020.html ; mexer em: coleta/tga-copa/importar.py (CORRIGE)',
     'https://www.rsssf.org/tablest/tonga2020.html', 'media', 'coleta-oceania', 'aberto'),
    ('tga-copa', 'C placar da final (pênaltis?)', '2011', "Marist (Tonga); Lotoha'apai United",
     'final da Challenge Cup 2011 (16/07): Marist 4-3 Lotoha\'apai United como placar do jogo (7 gols na conta), com a nota '
     '"o 4-3 da RSSSF pode incluir os pênaltis"',
     'TFA (tongafootball.to/archives-285, "Marist Men and Toa Girls Claims Cup"), pelo trecho que a busca mostra: "Maufanga '
     'Club, Marist, proved too good at the penalty shoot out, ending Lotohaapai\'s winning streak", com o 4-3; a página não '
     'abriu hoje (DNS), a coleta já a tinha lido. Se o 4-3 é dos pênaltis, o jogo terminou empatado com placar desconhecido | '
     'SUGESTÃO: reler a archives-285 (e a archives-395) e, se o 4-3 for dos pênaltis, gravar "emp" com pênaltis 4-3 para o '
     'Marist e a nota; fonte: https://www.tongafootball.to/archives-285 ; mexer em: coleta/tga-copa/importar.py (CORRIGE da '
     'final de 2011)',
     'https://www.tongafootball.to/archives-285', 'media', 'coleta-oceania', 'aberto'),
    ('tga-copa', 'C data (final)', '1988', "Ngele'ia; Navutoka",
     'final de 1988 Ngele\'ia x Navutoka (3-3, taça dada ao Ngele\'ia) sem data',
     'RSSSF tonga88: "1988 Tonga Chronicle Cup / Final /  6- 8-1988 Ngele\'ia 3-3 Navutoka": a data está na linha '
     '(dd-mm-aaaa); o leitor só lê "[Mon d]" e o TROCA da linha 20 a tira | SUGESTÃO: data 1988-08-06; fonte: '
     'https://www.rsssf.org/tablest/tonga88.html ; mexer em: coleta/tga-copa/importar.py (CORRIGE de 1988: data)',
     'https://www.rsssf.org/tablest/tonga88.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('tga-copa', 'C W.O. (texto)', '1985; 2002', "Ngele'ia",
     'finais de 1985 (Ngele\'ia x Houmakelikao) e 2002 (Ngele\'ia x Ma\'ufanga, 26/10) com resultado_especial "wo" (o painel '
     'mostraria "W.O.")',
     'RSSSF tonga85 "Ngele\'ia bt Houmakelikao" e tonga02 "Final [Oct 26] Ngele\'ia bt Ma\'ufanga": vitória sem placar '
     'conhecido, jogo disputado (o "w/o" de 2009, Ha\'amoko United 2 x Longoteme, é W.O. de verdade e está certo) | '
     'SUGESTÃO: ' + VSP + '; fonte: https://www.rsssf.org/tablest/tonga02.html ; mexer em: coleta/tga-copa/importar.py '
     '(_JOGO, bt/lt) e coleta/comum-oceania/rsssf_oce.py',
     'https://www.rsssf.org/tablest/tonga85.html ; https://www.rsssf.org/tablest/tonga02.html', 'baixa', 'coleta-oceania',
     'aberto'),
    ('tga-copa', 'B classificação (edições só com o campeão)', '1981-1984; 1986; 1987; 1989; 2003', "Ngele'ia; Veitongo; Navutoka",
     'nenhuma linha na classificação final nas 8 edições só com o campeão',
     'regra que o roteiro dá para a Oceania (D-31): edição só com o campeão = uma linha; a tuv-copa faz assim | SUGESTÃO: '
     'uma linha (o campeão) nessas 8 edições; fonte: data/coleta/tuv-copa/pacote/classificacao_final.csv; mexer em: '
     'coleta/tga-copa/importar.py (CAMPEAO e a montagem do classificacao_final.csv)',
     'data/coleta/tga-copa/pacote/classificacao_final.csv', 'baixa', 'coleta-oceania', 'aberto'),
    ('tga-copa', 'C copa e liga de 2025 com o mesmo jogo?', '2024/25', 'Nukuhetulu',
     'final da Challenge Cup 2024/25 (26/04/2025) Nukuhetulu 1-1 Lavengatonga, 4-2 pên.; a tga-1 de 2025 tem só o campeão '
     '(Nukuhetulu), sem jogos',
     'nenhum jogo está nas duas competições (a tga-1 2025 não tem jogos); a dúvida do recado (a RSSSF conta o mesmo jogo como '
     'título da liga?) é da tga-1, não da copa; a Wikipédia en "Nukuhetulu FC" (com a TFA) dá ainda a semifinal Nukuhetulu '
     '1-0 Veitongo, que pode entrar numa próxima coleta | SUGESTÃO: nada na copa; fonte: https://en.wikipedia.org/wiki/Nukuhetulu_FC',
     'https://en.wikipedia.org/wiki/Nukuhetulu_FC', 'baixa', 'coleta-oceania', 'nao-e-erro'),
]
A['TUVC'] = [
    ('tuv-copa', 'D artilheiros (D-75)', '2020', "Ha'apai United; Nauti",
     'artilheiros.csv 2020: Kelesoma (Ha\'apai United) 5 e Nathan (Nauti) 5, pela linha "Topscorers" da RSSSF',
     'fonte única (D-75: artilheiro só com duas fontes que se conferem) e a própria página se contradiz: os autores dos jogos '
     'da tuvalu2020 dão Kelesoma 6 (19, 33 contra Nanumea; 48, 54 contra Nukufetau; 47, 62 contra Vaitupu na semifinal) e '
     'Nathan 5 (15, 41; 18, 40; 13); a final ("bt") não tem autores | SUGESTÃO: tirar os artilheiros de 2020 (D-75); os '
     'autores ficam no gols_texto; fonte: https://www.rsssf.org/tablest/tuvalu2020.html ; mexer em: coleta/tuv-copa/importar.py '
     '(bloco "2020: artilheiros da Divisão A", linha 325)',
     'https://www.rsssf.org/tablest/tuvalu2020.html', 'media', 'coleta-oceania', 'aberto'),
    ('tuv-copa', 'C W.O. (texto)', '2020; 2023', "Tofaga; Ha'apai United",
     'finais de 2020 (Tofaga x Manu Laeva, 10/10) e 2023 (Ha\'apai United x Tofaga, 30/09) com resultado_especial "wo" (o '
     'painel mostraria "W.O.")',
     'RSSSF tuvalu2020 "Final [Oct 10] Vaitupu bt Nukulaelae" e tuvalu2023 "Haapai bt Tofaga": vitória sem placar conhecido, '
     'finais disputadas | SUGESTÃO: ' + VSP + '; fonte: https://www.rsssf.org/tablest/tuvalu2020.html ; mexer em: '
     'coleta/tuv-copa/importar.py e coleta/comum-oceania/rsssf_oce.py (especial)',
     'https://www.rsssf.org/tablest/tuvalu2020.html ; https://www.rsssf.org/tablest/tuvalu2023.html', 'baixa',
     'coleta-oceania', 'aberto'),
    ('tuv-copa', 'F mando nas finais em campo neutro', '1988-2011; 2015', 'vários',
     '16 finais tiradas da lista (1988, 1990, 1998-2001, 2003-2011, 2015) com o vencedor como mandante e a nota "mando '
     'desconhecido"; a de 2002 (tuvalucup02) também tem o vencedor à esquerda. O modelo não tem campo "neutro": o cartão '
     '"Mando de campo" do painel (painel/index.html, cu-mando) contaria essas 17 finais como 17 vitórias do mandante, e a '
     'página do clube as mostraria "em casa"',
     'RSSSF tuvalucuphist põe sempre o vencedor à esquerda; todos os jogos são em Funafuti (times das ilhas, sem mando). A '
     'coleta não inventou data nem estádio e escreveu a ressalva | SUGESTÃO: na coleta, nada além da nota (já existe); no '
     'banco/painel, uma marca de campo neutro (coluna ou leitura da nota "mando desconhecido"/"campo neutro") para tirar esses '
     'jogos do cartão "Mando de campo" e do "em casa/fora" do clube; vale para as finais neutras das outras copas; fonte: '
     'https://www.rsssf.org/tablest/tuvalucuphist.html ; mexer em: futebol/carregar_pacotes.py e painel/index.html (mando)',
     'https://www.rsssf.org/tablest/tuvalucuphist.html', 'baixa', 'banco-painel', 'aberto'),
    ('tuv-copa', 'A "Vaitupu" de 2015 = Tofaga', '2015', 'Tofaga',
     'campeão de 2015 Tofaga (a lista diz "Vaitupu 2-1 Manu Laeva"), com a dúvida do "All White (Vaitupu)" da NBT Cup na '
     'observação',
     'escopo b) aprovado em 23/12; prova a favor: a própria RSSSF, na tuvalu2021, escreve os times da Independence Cup pelo '
     'nome da ilha com o clube entre colchetes ("Vaitupu [Tofaga]", "Nukulaelae [Manu Laeva]"...); sem 2ª fonte para 2015 (a '
     'tuvalu2015 da RSSSF não tem a copa; as páginas de clube da Wikipédia en copiam a lista e não somam os anos com nome de '
     'ilha) | SUGESTÃO: nada; fonte: https://www.rsssf.org/tablest/tuvalu2021.html',
     'https://www.rsssf.org/tablest/tuvalu2021.html', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('tuv-copa', 'A campeão de 2018 só pela lista', '2018', 'Manu Laeva',
     'campeão Manu Laeva (lado "A" de Funafuti), sem vice, uma linha na classificação; 4 jogos da 1ª rodada; a observação '
     'explica a "Overall Final" e as Outer Islands',
     'RSSSF tuvalucuphist: "Independence Cup 2018 Manu Laeva" e "Overall 2018 Manu Laeva"; a tuvalu2018 tem as rodadas 2-3, '
     'semifinais e final sem resultado. Lista da fonte com aviso (D-44); sem 2ª fonte (a Wikipédia en "F.C. Manu Laeva" copia '
     'a lista) | SUGESTÃO: nada; fonte: https://www.rsssf.org/tablest/tuvalu2018.html',
     'https://www.rsssf.org/tablest/tuvalu2018.html', 'baixa', 'coleta-oceania', 'nao-e-erro'),
]
for p, rows in A.items():
    with open(os.path.join(OUT, f'achados_{p}.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(CAB)
        for i, r in enumerate(rows, 1):
            assert len(r) == 10, (p, i)
            w.writerow([f'{p}-{i:03d}', *r])
    print(p, len(rows))
