"""RC6 AF8 (25/12): grava SCRATCH/RC6/reconf_AF8.csv e SCRATCH/RC6/novos_AF8.csv. Só escreve nesses dois arquivos."""
import csv
from pathlib import Path

SCRATCH = Path(r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad")
F = "banco/site: falta recarga"

R = [
    ("COD1-009", "nao-e-erro", "D-75 A (respondida 16/12: artilheiros só onde duas fontes se conferem): artilheiros.csv com 2003, 2006/07, 2007/08, 2013 e 2015/16 (Wikipédia fr conferida); a linha de 1988 'Mongwale 1 gol (contagem)' saiu no e7c6e094; os outros anos da fr ficam fora pela D-75. D-75 aplicada: sim. no ar: sim (o site ainda tem a linha de 1988)"),
    ("EGY1-001", "corrigido", "2018/19 r34 Al-Ahly 1-0 Zamalek agora 2019-07-28 (era 2018-07-28; egy2019 l.599); 2018/19 começa em 2018-07-31; 0 jogo fora da janela nas 16 edições. " + F),
    ("EGY1-008", "corrigido", "2000/01: Sohag 0-1 Al-Ittihad de Alexandria em 2000-09-28 (mando do transfermarkt e do ogol, com a observação do que a RSSSF dá); a volta Al-Ittihad 3-1 Sohag em 2001-01-18; os outros 2 já estavam em 16/12. " + F),
    ("CMR1-004", "nao-e-erro", "prova nova da coleta (0f66d140): Soccerway 2017 e 2008/09 e Betexplorer 2018 no Internet Archive dão a data da RSSSF em 64 dos 73 (39/45 cmr, 25/28 nga) e nenhuma a do ogol; pacote com as datas da RSSSF. Não deu para reconferir hoje (Internet Archive 'Temporarily Offline'; Betexplorer bloqueia o Brasil; as páginas não foram guardadas no projeto), mas a Wikipédia en 2017 já batia com a RSSSF nos 6 jogos conferidos em 10 e 16/12. Os 9 sem 3ª fonte ficam com a RSSSF. no ar: não (o site tem as datas da RSSSF)"),
    ("RC5-080", "corrigido", "tun 2010/11 Olympique Béja 2-1 AS Marsa com Nidhal Nefzi 70, Fakhreddine Galbi 71 (Béja) e Amir Bouzgarou 7 (Marsa); cod: nenhum gols_texto com nota (os 5 de 16/12 limpos); 0 'result stood'/'revoked'/'missing'/colchete como jogador em alg, tun, cod, ang e egy. " + F),
    ("RC5-085", "corrigido", "gha 2004/05: rodadas 1-14 em 2004 (2004-05-23 a 2004-11-21), desempate Okwahu 1-0 Hasaacas 2004-12-19, Final Hearts 1-0 Kotoko 2005-04-03, jogos de classificação King Faisal 3-2 Heart of Lions 2005-03-13. " + F),
    ("RC5-121", "corrigido", "o mesmo do RC5-085: os 117 jogos de 2004/05 com o ano certo (114 em 2004, a final e o 3º lugar em 2005); rodada herdada 14 nos 3 jogos de mata-mata (sem efeito na tela). " + F),
    ("RC5-122", "corrigido", "as 4 observações sem o autor: tun 2010/11 AS Marsa awd Stade Tunisien 'awarded 0-2; actual score 1-1 but Marsa used ineligible player (Hassene Bejaoui)'; rsa 2006/07 Wits x Celtic '... due to rain and threat of lightning' (Moses Spandeel 14 nos autores); cod 2006/07 Kabasha awd Vita '... fielded ineligible player Ikuku Ajiribonda'; tan 2007/08 Simba x Coastal '... fielded suspended players'. " + F),
    ("RC5-123", "corrigido", "egy 1999/00 El-Mansoura 3-1 Dina Farms (1999-11-17): o 3º gol do El-Mansoura sem jogador; 0 'missing' no gols.csv. " + F),
    ("RC5-124", "corrigido", "cod 2006/07 r9 AS Kabasha x DC Motema Pembe: 2007-08-12 n/p com a nota inteira ('...due to a delay with their flight; Kabasha refused to play on Aug 13') e 2007-10-03 n/p 'remarcado para 3/10/2007, em Lukala, com portões fechados; de novo não jogado'. " + F),
    ("RC5-125", "corrigido", "cmr 2001: Coton Sport 61 (46-19) e Olympic Mvolyé 29 (34-41) pelos jogos, com a tabela oficial (58 e 28) e o motivo na observação; Unisport -3 com a nota; opção A confirmada pelo Guilherme (recado de 24/12; não está em decisoes-guilherme.md). " + F),
    ("GUI1-001", "corrigido", "2004/05 Etoile de Guinée 10º, ASM Sangarédi 12º, Gangan FC 13º e CI Kamsar 16º 'rebaixado' (classificação de 18); 2008 CO Kakandé 13º e AS Kaloum Star 14º 'rebaixado' com a nota (posição desconhecida/excluído); 2015/16 Flamme Olympique 12º 'rebaixado' e o desempate Ashanti GB 2-0 Flamme (2016-08-03). " + F + " (no ar: não; gui-1 fora do site)"),
    ("GUI1-002", "corrigido", "2007: 1 AS Kaloum Star 62, 2 Fello Star 57, 15 Soumba FC e 16 Sifo FC 'rebaixado' (posição da página); sem 3º. " + F + " (no ar: não; gui-1 fora do site)"),
    ("GUI1-003", "corrigido", "vices 2001 Satellite FC de Conakry, 2002 AS Kaloum Star, 1980 Gbessia FC, 1982 Kakimbo FC, 1983 Horoya AC, com a final na observação; 1965 sem vice, com nota. D-115 aplicada: sim. " + F),
    ("GUI1-004", "corrigido", "2004/05 fase final r9 (2005-11-10): Horoya AC x Fello Star e AS Kaloum Star x Hafia FC 'vit_v' com a nota, mais ASFAG x Satellite 'emp'. " + F),
    ("GUI1-005", "corrigido", "2002: os 12 jogos da 1ª fase do Satellite no grupo A; 2004/05 r5: os 4 jogos no grupo B (sem data, '[Feb ?]'). " + F),
    ("GUI1-006", "corrigido", "sem data: 1999/00 os 18 'Other known results', 2002 os 17 do Satellite, 2008 ASFAG x Fello Star e x Hafia, 2010/11 Hafia x Ashanti GB e Baté x Ashanti GB; clube com 2 jogos no dia 34 -> 10. " + F),
    ("GUI1-007", "corrigido", "0 gol com jogador 'tba'/'??' e 0 gols_texto 'tba'/'Mmm ??'. " + F),
    ("GUI1-008", "corrigido", "2017/18 Hafia FC 3-2 Fello Star (2017-12-03), sem 'awd', nota 'possibly later awarded 2-0 (a página não confirma...)'. " + F),
    ("GUI1-009", "corrigido", "2022/23 r22: 1 jogo em 2023-05-26, 3 em 05-27 e 3 em 05-28 (Soccerway); Wakriya sem 2 jogos no dia. " + F),
    ("GUI1-010", "corrigido", "2006, 7º a 20º como a sugestão: UC Kankan 24, CO Kakandé 22, ASM Sangarédi 19, Milo 19, Sifo 18, CI Kamsar 17, Horoya 17, Etoile 16, Baraka 16, ASFAG 15, Soumba 13, Simandou 12, Friguiagbé 11, Gangan 11. " + F),
    ("GUI1-011", "corrigido", "0 'wo'; 46 jogos 'vit_m'/'vit_v' (2003 1, 2004/05 4, 2006 11, 2007 1, 2008 1, 2009/10 22, 2011/12 7). " + F),
    ("GUI1-012", "corrigido", "rodada vazia em 2002 (Fase final e Final) e 2003 (os 2 do Satellite); 2008 rodada 18 sem data (6 jogos); 1999/00 'Primeira fase'. " + F),
    ("GUI1-013", "corrigido", "2018/19 Eléphant Coléah x AS Kaloum Star e ASFAG x Satellite em 2019-05-02 com 'data do Soccerway (a página: \"[dates?]\")'; o resto fica como a RSSSF (sem 3ª fonte), como a sugestão. " + F),
    ("GUI1-014", "corrigido", "num_clubes vazio nas edições só com o campeão; 1998 12, 2004/05 18, 2007 16, 2008 14; pontos_vitoria vazio de 1993 a 1997. " + F),
    ("GUI1-015", "corrigido", "artilheiros 2014/15 Aboubacar Kilé Bangoura 13, 2016/17 Momo Yansané 14, 2020/21 Elhadj Bah 21, fonte 'Wikipédia (en) e Wikipédia (fr)' (D-75). " + F),
    ("GUI1-016", "corrigido", "Académie SOAR: observação 'CO Coyah (Coyah) até 2018; Académie SOAR (Ratoma, Conakry) desde 2019'. " + F),
    ("GUI1-017", "corrigido", "Hafia FC e Horoya AC um cadastro cada, com a nota da dissolução de 1980 e refundação de 1983. D-116 aplicada: sim. " + F),
    ("GUI1-020", "corrigido", "2004 e 2019/20 com a nota da federação e das Wikipédias na observação. D-114 aplicada: sim. " + F),
    ("BOT1-001", "corrigido", "rebaixados com a marca: 1992 Jwaneng Comets; 1993 Mogoditshane Fighters e Prisons XI; 1996 TASC e Boteti Young Fighters (11º/12º, 'posição desconhecida'); 2000/01 Gilport Lions e FC Satmos; 2004/05 Union Flamengo Santos; 2005/06 e 2008/09 Mogoditshane; 2009/10 Killer Giants; 2010/11 Motlakase; 2011/12 Police XI (fora de campo); 1990 Nico United só na observação da edição (opção A confirmada pelo Guilherme, recado de 24/12). " + F + " (no ar: não; bot-1 fora do site)"),
    ("BOT1-002", "corrigido", "2011/12 Notwane FC 14º sem a marca, 'reintegrado (vaga do Police XI)'; Police XI 10º rebaixado. " + F + " (no ar: não; bot-1 fora do site)"),
    ("BOT1-003", "corrigido", "2003/04 classificação incompleta (D-142 A): 1 BDF XI, 2 Police XI, 11 Jwaneng Comets (rebaixado), 12 Mochudi Centre Chiefs; a tabela reportada nas tabelas publicadas e na observação da edição; sem TASC em 3º. " + F + " (no ar: não; bot-1 fora do site)"),
    ("BOT1-004", "corrigido", "1999/00: os 'Other Matches' que repetiam jogo da rodada saíram (2º Comets 0-0 Rollers, Comets 2-1 Gunners, Fighters bt BDF; 129 -> 126 jogos); os confrontos que seguem com 3 jogos (Satmos x Chiefs, Gunners x Fighters) e os de 2001/02 e 2004/05 com 'jogo possivelmente repetido'. " + F),
    ("BOT1-005", "corrigido", "2013/14 r28: Nico United x Police XI 2014-04-11 e os outros 7 em 2014-04-12. " + F),
    ("BOT1-006", "corrigido", "1999: os 8 de 16/05 sem data (58 sem data na edição); 2000/01 TASC 5-1 FC Satmos sem data com 'data entre 26/02/2001 e 09/03/2001'; 2004/05 Rollers x Chiefs sem data ('played before Jun 28; inferred'). " + F),
    ("BOT1-007", "corrigido", "observação da edição 'parte dos resultados é inferida pela RSSSF (N jogos)' (1999 17, 2003/04 16...) e 'mando incerto' nos 17 de 1999. " + F),
    ("BOT1-008", "corrigido", "2011/12 Mogoditshane x Gaborone United e Rollers x Gilport em 2012-07-03; desempate de 2015/16 com 'campo neutro: Lobatse Sports Complex'. " + F),
    ("BOT1-009", "corrigido", "2003 e 2015/16: 'Desempate do título' sem rodada. " + F),
    ("BOT1-010", "corrigido", "pontos_vitoria 2 de 1992 a 1995; 3 desde 1996. " + F),
    ("BOT1-011", "corrigido", "num_clubes 1993, 1994 e 2003 = 12; vazio nas edições só com o campeão (nenhum 1, 2 ou 5). " + F),
    ("BOT1-012", "corrigido", "0 'wo' nesses 'bt'/'lt': 1999/00 2, 2003 3, 2003/04 7, 2004/05 1 'vit_m'/'vit_v'. " + F),
    ("BOT1-013", "corrigido", "competicao.json: pais_nome 'Botsuana', menu 'Botsuana · 1ª divisão'. " + F + " e o carregador renomear o país (o banco segue com 'Botswana'; pedido ao agente 1 no recado de 24/12)"),
    ("BOT1-015", "corrigido", "VTM FC South-East/Gaborone; W/Chiefs sem cidade com 'nome como na RSSSF (bots88); cidade desconhecida'. " + F),
    ("BOT1-016", "corrigido", "Police XI com a nota 'fusão com o Wonder Sporting em 28/01/2014' e os 19 jogos até 28/01/2014 com 'o Police XI jogava como Wonder Sporting'. " + F),
    ("BOT1-017", "nao-e-erro", "D-141 A (respondida 16/12, registrada em decisoes-guilherme.md): 1999 com o título do Mogoditshane Fighters e a nota 'may not be official'. D-141 aplicada: sim. no ar: não (bot-1 fora do site)"),
]

N = [
    ("AF8-N01", "rsa-1", "C data (regressão do ccb16f58)", "1998/99", "AmaZulu; Santos (África do Sul); Moroka Swallows; Jomo Cosmos",
     "pacote: AmaZulu 4-2 Santos (r10, zaf99 l.140) em 1998-11-04 sem observação (em 16/12, no banco e no site: 1998-10-24); Moroka Swallows 2-2 Jomo Cosmos (l.139) sem data, 'abandoned at 0-2 in 78' due to lightning; replayed Nov 4; data entre 24/10/1998 e 25/10/1998'",
     "zaf99 l.135-140: 'Round 10 [Oct 24,25]' / 'Swallows 2-2 Cosmos [abandoned at 0-2 in 78' due to lightning;' / 'Amazulu 4-2 Santos  replayed Nov 4]': o 'replayed Nov 4' fecha a nota do jogo de cima, que foi rejogado (2-2) em 4/11. A regra nova '[replayed on ...]' = data do jogo deu o dia ao jogo da linha onde a nota termina | SUGESTÃO: AmaZulu 4-2 Santos sem data com 'data entre 24/10/1998 e 25/10/1998 (a página dá só o intervalo)'; Swallows 2-2 Cosmos em 1998-11-04 (o replay), com a nota do abandono; fonte: https://www.rsssf.org/tablesz/zaf99.html ; mexer em: coleta/comum-africa/rsssf_africa.py (nota '[played/replayed ...]' aberta na linha de cima: a data vai para o jogo da nota, não para o da linha de baixo)",
     "https://www.rsssf.org/tablesz/zaf99.html", "media"),
    ("AF8-N02", "alg-1", "C data (intervalo errado, D-228)", "1997/98", "WA Boufarik; USM Blida",
     "pacote: Relegation Playoff WA Boufarik 0-2 USM Blida (alg98 l.335, ogol:10688579) sem data, 'data entre 11/06/1998 e 12/06/1998'; em 16/12 (no site) 1998-06-11",
     "alg98 l.334: 'Relegation Playoff Group B [Jun 18] !!' (o cabeçalho com o '!!' não foi lido como data e o jogo herdou o intervalo da rodada de cima); o ogol guardado (10688579) dá 1998-06-18, 0-2 | SUGESTÃO: 1998-06-18, sem 'data entre'; fonte: https://www.rsssf.org/tablesa/alg98.html ; mexer em: coleta/comum-africa/rsssf_africa.py (rótulo com data seguido de texto, rotulo_com_data) ou coleta/alg-1/explicacoes.py (CORRIGE)",
     "https://www.rsssf.org/tablesa/alg98.html", "baixa"),
    ("AF8-N03", "nga-1", "C data (intervalo errado, D-228)", "2001", "Ifeanyi Ubah; Jasper United; Sharks; Plateau United; Nigerian Ports Authority; Wikki Tourists; Gombe United; Lobi Stars",
     "pacote: r14, os 4 jogos de nig01 l.239-242 (Ifeanyi Ubah 2-1 Jasper, Sharks 1-0 Plateau, NPA 2-0 Wikki, Gombe 2-1 Lobi) sem data com 'data entre 10/02/2001 e 11/02/2001'; em 16/12 (no site) 2001-02-10",
     "nig01 l.233-242: '[Feb 10,11]' (4 jogos) e depois '[ca. Feb 14?]' (os 4 de baixo): o cabeçalho aproximado não foi lido e eles herdaram o intervalo de cima | SUGESTÃO: os 4 sem data, com a observação 'data aproximada: ca. 14/02/2001 (a página)' e sem o 'data entre 10/02 e 11/02'; fonte: https://www.rsssf.org/tablesn/nig01.html ; mexer em: coleta/comum-africa/rsssf_africa.py (cabecalho_sem_dia: '[ca. Feb 14?]')",
     "https://www.rsssf.org/tablesn/nig01.html", "baixa"),
    ("AF8-N04", "tan-1; nga-1; tun-1", "C data (D-228 em jogo cuja nota dá o dia)", "tan-1 2002; nga-1 2000; tun-1 1998/99", "Simba; Polisi Morogoro; Sharks; Enyimba; Espérance de Tunis; US Monastir; Stade Tunisien; Étoile du Sahel; CS Sfaxien; ES Zarzis; Olympique Béja; Club Africain",
     "pacote: tan 2002 Simba bt Polisi Morogoro (tanz02 l.144) sem data, obs '... May 25; by 1 goal; data entre 11/05/2002 e 14/05/2002'; nga 2000 Sharks 1-0 Enyimba (nig00 l.316) sem data, obs 'replay June 14; data entre 13/05/2000 e 14/05/2000'; tun 1998/99 Espérance x Monastir, Stade Tunisien x Sahel, Sfaxien x Zarzis ('played later (Sep 23?); data entre 19/09/1998 e 20/09/1998') e Béja x Espérance, Club Africain x Sfaxien ('Oct 14(?); data entre 10/10/1998 e 11/10/1998'). Em 16/12 os 7 tinham o 1º dia do cabeçalho",
     "tanz02 l.144 'Simba bt Police Morogoro [May 25; by 1 goal]'; nig00 l.316 'Sharks 1-0 Enyimba [replay June 14]'; tun99 '[played later (Sep 23?)]' e '[Oct 14(?)]': a nota do jogo dá o dia (ou diz que foi depois), então o intervalo do cabeçalho não é a data do jogo. Também fora do texto da D-228: bot 2000/01 (4 jogos, obs 'Mar 10-16'/'Mar 17-23'), rsa 2000/01 Orlando Pirates x Tembisa ('Oct 1-14?') e tan 2005 Arusha x Transit Camp ('Sep 2-6, inferred'), sem data mas sem o 'data entre ...' | SUGESTÃO: tan 2002-05-25 e nga 2000-06-14 (a nota da página); nos 5 da tun sem data, sem o 'data entre' (fica 'played later (Sep 23?)' / 'Oct 14(?)'); nos 6 de intervalo cru, o texto 'data entre ...' da D-228; fonte: https://www.rsssf.org/tablest/tanz02.html , https://www.rsssf.org/tablesn/nig00.html , https://www.rsssf.org/tablest/tun99.html ; mexer em: coleta/comum-africa/rsssf_africa.py (texto_intervalo/D-228: a nota do jogo com dia, 'replay <dia>' e 'played later' vencem o intervalo do cabeçalho)",
     "https://www.rsssf.org/tablest/tanz02.html", "baixa"),
    ("AF8-N05", "ang-1", "C data (ogol contra a página)", "2000", "Bravos do Maqui; FC Cabinda",
     "pacote: r9 Bravos do Maqui 2-1 FC Cabinda (ango00 l.123, ogol:7372852) em 2000-06-03, obs 'played later' (em 16/12, no site, 2000-06-04)",
     "ango00 l.121-123: 'Round 9 [Jun 4]' / 'Onze Bravos 2-1 FC Cabinda [played later]': jogado depois de 04/06; o ogol dá 03/06, antes da rodada, o que a página contradiz. A regra do ccb16f58 ('[played later]' sem data, o ogol preenche) aceitou um dia anterior | SUGESTÃO: sem data, com 'played later (depois de 04/06/2000; o ogol dá 03/06, antes da rodada)'; ou aceitar o dia do ogol só se for depois da rodada; fonte: https://www.rsssf.org/tablesa/ango00.html ; mexer em: coleta/ang-1/importar.py (dia do ogol em jogo 'played later': só depois da data da rodada) ou explicacoes.py",
     "https://www.rsssf.org/tablesa/ango00.html", "baixa"),
    ("AF8-N06", "alg-1; cod-1; sdn-1; gha-1; tan-1", "B classificação (ordem dos eliminados, D-02, grupos de tamanhos diferentes)", "alg-1 1963/64; cod-1 2008/09, 2010, 2015/16, 2016/17, 2017/18; sdn-1 2025; gha-1 1970; tan-1 2007", "ES Sétif; USM Sétif; MO Constantine; AS Dauphin Noir; DC Virunga; Umm Mughad",
     "pacote (ccb16f58): os eliminados da 1ª fase em ordem de pontos crus entre grupos com número de jogos diferente: alg 1963/64 o grupo de Constantine (14 jogos) inteiro do 34º ao 40º (ES Sétif, 2º do grupo, 34 pts, era 7º) abaixo do WA Tlemcen (último do grupo de Oran, 32 jogos, 38 pts); cod 2016/17 AS Dauphin Noir 3º do Est (10 jogos) 9º -> 15º, DC Virunga 12º -> 21º; sdn 2025 Umm Mughad 2º do grupo 3 (6 jogos) 10º -> 17º; gha 1970 grupos de 10 e 14 jogos. Lista: revisao/RC6/AF8/grupos_desiguais.txt",
     "D-02 A: 'dentro da mesma fase, pelos pontos da campanha toda'; ela não trata grupos de tamanhos diferentes (no 16/12 a ordem intercalava pela posição no grupo). Campeão, vice, 3º e rebaixados não mudam | SUGESTÃO: pergunta ao Guilherme (rec.: na mesma fase, com grupos de número de jogos diferente, pontos por jogo, depois saldo por jogo; com grupos iguais, como está); fonte: https://www.rsssf.org/tablesa/alg64.html ; mexer em: coleta/comum-africa/rsssf_africa.py (ordena_eliminados)",
     "https://www.rsssf.org/tablesa/alg64.html", "baixa"),
]

with open(SCRATCH / "RC6" / "reconf_AF8.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(R)
with open(SCRATCH / "RC6" / "novos_AF8.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                "gravidade", "quem_corrige", "situacao"])
    for n in N:
        w.writerow(list(n[:8]) + [n[8], "coleta-africa", "aberto"])
ent = [x["id"] for x in csv.DictReader(open(SCRATCH / "RC6" / "abertos_AF8.csv", encoding="utf-8"))]
assert [r[0] for r in R] == ent, (set(ent) ^ {r[0] for r in R})
print(len(R), len(N))
