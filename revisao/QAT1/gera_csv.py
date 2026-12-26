"""Revisão QAT1 (26/12/2026): escreve SCRATCH/RC6/achados_QAT1.csv (1ª revisão da qat-1 no commit 084313d39).
Uso (raiz): python -I revisao/QAT1/gera_csv.py <caminho do csv>"""
import csv, sys

C = 'coleta-asia'
RS = 'https://www.rsssf.org/tablesq/'
A = [
    ('B rebaixados', '2023/24', 'Al-Markhiya',
     '11º sem marca de rebaixado (situacao vazia); só o Muaither (12º) cai. No ar: o banco e o site mostram o mesmo.',
     'A RSSSF (qat2024, "Promotion/Relegation Playoff [May 5] Markheya 1-3 Shahaniya ... NB: Shahaniya promoted, Markheya relegated"), '
     'a Wikipédia en (2023–24 Qatar Stars League, infobox "relegated = Al-Markhiya, Muaither") e o próprio pacote (o Al-Markhiya não está em '
     '2024/25; o Al-Shahania entra) dão o Al-Markhiya rebaixado no playoff contra o 2º da 2ª divisão. Única temporada em que o 11º perdeu o '
     'playoff (2017/18 a 2025/26: nas outras a RSSSF diz "both remain at former level") | SUGESTÃO: situacao = rebaixado no Al-Markhiya 2023/24, '
     'com a observação "perdeu o playoff contra o Al-Shahania (2ª divisão), 1-3 em 05/05/2024"; fonte: ' + RS + 'qat2024.html ; mexer em: '
     'coleta/qat-1/importar.py (rebaixado só do que a tabela da RSSSF marca "Relegated") e/ou coleta/qat-1/ler_rsssf.py: ler a linha "NB: ... relegated" '
     'da seção "Promotion/Relegation Playoff"',
     RS + 'qat2024.html ; https://en.wikipedia.org/wiki/2023%E2%80%9324_Qatar_Stars_League', 'alta', 'aberto'),
    ('C placar (awd)', '2003/04', 'Al-Sadd x Al-Khor',
     '2004-0008, 17/10/2003: Al-Sadd 3-0 Al-Khor "awd", com a nota do OUTRO jogo ("abandoned at 2-2 in 93\' when Khor had 5 players sent off") e '
     'gols_texto "Carlos Tenorio 23, Youssef Chippo 52" (os 2 autores saem do gols.csv). No ar.',
     'RSSSF qat2004: Round 2 [Oct 17] "Sadd 2-0 Khor [Carlos Tenorio 23, Youssef Chippo 52]" (jogo normal); o awd 3-0 é o da Round 11 [Feb 5] '
     '(2004-0051, já certo). Causa: em importar.py o laço "jogo decidido fora de campo na RSSSF" pega o 1º jogo do par mandante x visitante '
     '(next(...)) sem olhar a data, e a RSSSF dá o Al-Sadd mandante nos dois. Com 2-0, o Al-Sadd fica com 38 gols pró e o Al-Khor com 25 contra: '
     'é a tabela da RSSSF e da Wikipédia en; some a "tabela divergente" de 2003/04 (TABELA_RSSSF["2004"] e a nota da edição explicam errado) | '
     'SUGESTÃO: 2004-0008 = 2-0, sem resultado_especial, com os 2 autores; fonte: ' + RS + 'qat04.html ; mexer em: coleta/qat-1/importar.py '
     '(alvo do awd casado por par E data, como o casar()) e coleta/qat-1/explicacoes.py (tirar TABELA_RSSSF["2004"])',
     RS + 'qat04.html', 'media', 'aberto'),
    ('D artilheiro', '2002/03', 'Rachid Rouki (Al-Khor)',
     'artilheiro Fabrice Akwa (Qatar SC) 12, "soma dos gols com autor (222 de 226)"; a observação diz que a lista da RSSSF "deve contar outro '
     'torneio". No ar (banco e site: Akwa 12).',
     'RSSSF qattops.html ("2002/03 Rachid Rouki (Morocco) Al-Khor 15") e Wikipédia en (2002–03 Qatar Stars League, top_goalscorer "Rachid Rokki '
     '(15 goals)") concordam; e a própria soma dá 15 juntando as grafias da RSSSF: "Rachid Rouki" 10 + "Rachid Roki" 4 + "Rachid Rouky" 1 '
     '(revisao/QAT1/variantes_nomes.txt). Três fontes, D-75 | SUGESTÃO: artilheiro 2002/03 = Rachid Rouki, Al-Khor, 15 (RSSSF qattops; Wikipédia en '
     'igual; soma igual); tirar a nota do "outro torneio"; fonte: ' + RS + 'qattops.html ; mexer em: coleta/qat-1/importar.py (artilheiro pela soma '
     'antes de unificar os nomes) e o dicionário de grafias do QAT1-005',
     RS + 'qattops.html ; https://en.wikipedia.org/wiki/2002%E2%80%9303_Qatar_Stars_League', 'media', 'aberto'),
    ('D artilheiro', '2005/06', 'Sebastián Súria (Qatar SC) / Younes Mahmoud (Al-Khor)',
     'dois artilheiros empatados com 19 (soma dos gols com autor, 379 de 384); a Wikipédia en (Carlos Tenorio 21) na observação. No ar.',
     'Juntando as grafias da RSSSF a soma dá Sebastián Súria 20 sozinho ("Sebastián Súria" 19 + "Sebastian Suria" 1), Younes Mahmoud 19 e Carlos '
     'Tenorio 19 ("Carlos Tenorio" 16 + "Carlos Tenerio" 3). A Wikipédia en dá Carlos Tenorio 21: nenhuma das duas fontes confere com a outra | '
     'SUGESTÃO: sem artilheiro em 2005/06 (D-75: duas fontes que se conferem), com a soma (Súria 20) e a Wikipédia (Tenorio 21) na observação; '
     'fonte: https://en.wikipedia.org/wiki/2005%E2%80%9306_Qatar_Stars_League ; mexer em: coleta/qat-1/importar.py (artilheiro pela soma) e o '
     'dicionário de grafias do QAT1-005',
     'https://en.wikipedia.org/wiki/2005%E2%80%9306_Qatar_Stars_League ; ' + RS + 'qat06.html', 'media', 'aberto'),
    ('D autores (nomes)', '1996/97, 1999/00 a 2005/06', '(vários)',
     'o mesmo jogador com grafias diferentes no mesmo clube nos autores da RSSSF: 200 pares parecidos (lista em revisao/QAT1/variantes_nomes.txt), '
     'ex.: Al-Ahli "Meshal Abdullah" 26, "Meshal Abdulla" 8, "Meshel Abdullah" 7, "Meshal Abdulllah" 2 (o transfermarkt: "Meshaal Abdullah" 56); '
     'Al-Wakrah "Ma\'amoun Diop" 11 / "Mamoun Diop" 4, "Soumah Osman"/"Somah"/"Soman"/"Sonah Osman"; Al-Arabi "Messad Farhan" 11 / "Massad Farhan" 10; '
     'Al-Rayyan "Gilson Sousa"/"Gilson Souza"; Al-Sadd "Carlos Tenorio"/"Carlos Tenerio". No ar: a artilharia por clube do site (ARTC) divide o jogador '
     '(Al-Ahli: Meshal Abdullah 26, Meshal Abdulla 8, Meshel Abdullah 7).',
     'Grafias da própria página da RSSSF de cada temporada (qat00 a qat06). Elas mudam a artilharia somada: 2002/03 (QAT1-003), 2005/06 (QAT1-004), e '
     'as observações de 2000/01 ("a soma dá Sitora 12 e Diop 11": juntando, Diop 13) e 2001/02 ("Omran Rachid 9": 10) | SUGESTÃO: dicionário de grafias '
     'por clube (nome do transfermarkt quando o jogador está nele, senão a grafia mais frequente), aplicado antes da soma; refazer as observações dos '
     'artilheiros de 2000/01 a 2005/06; fonte: as páginas ' + RS + 'qat00.html ... qat06.html ; mexer em: coleta/qat-1/ler_rsssf.py (autores) ou '
     'coleta/qat-1/fontes.py (dicionário NOMES_JOGADOR novo)',
     RS + 'qat04.html ; revisao/QAT1/variantes_nomes.txt', 'media', 'aberto'),
    ('D autores (lixo no nome)', '2000/01 a 2004/05', '(vários)',
     '26 gols com caracteres de controle no nome (cp1252 lido como latin-1): "Ala\\x92a Hubail" 7, "Jose Carlos Pedro \\x93Kalou\\x94" 5, '
     '"Mojtaba Sayyed Ja\\x92afar" 4, "Calo\\x92 Carlos Pedro Silva Morais" 3, "Hussein Ka\\x92abi" 1, "Abdullah Abou-Zama\\x92a" 1 (e "Jose Carlos Pedro '
     '\\"Kalou\\"" com aspas retas em 2 gols: dois nomes para o mesmo). No ar (21 no banco).',
     'A RSSSF usa o apóstrofo e as aspas do cp1252 (0x92, 0x93, 0x94) | SUGESTÃO: ler as páginas da RSSSF como cp1252 (ou trocar 0x92 por \' e '
     '0x93/0x94 por aspas) e tirar as aspas do apelido ("Jose Carlos Pedro (Kalou)" ou só "Kalou"); fonte: ' + RS + 'qat05.html ; mexer em: '
     'coleta/qat-1/ler_rsssf.py (decodificação da página) ou coleta/qat-1/baixar_rsssf.py',
     RS + 'qat05.html', 'baixa', 'aberto'),
    ('C datas', '1999/00', 'Al-Rayyan x Al-Gharafa',
     '2000-0003, Al-Rayyan 1-1 Al-Gharafa (rodada 1) com data 1999-11-19, herdada do cabeçalho de cima. No ar.',
     'RSSSF qat00, Round 1: "[Nov 19] Taawun 2-1 Shamal / [later] Rayyan 1-1 Ittihad / [Dec 20] Sadd 1-0 Arabi": o jogo é "later" (depois de '
     '19/11/1999, antes da rodada seguinte não se sabe); nenhuma outra fonte tem o dia | SUGESTÃO: sem data, com "data desconhecida (a página: '
     'later, depois de 19/11/1999)" na observação (espírito da D-228/D-246); fonte: ' + RS + 'qat00.html ; mexer em: coleta/qat-1/ler_rsssf.py '
     '(cabeçalho "[later]" não pode manter a data anterior)',
     RS + 'qat00.html', 'media', 'aberto'),
    ('C mando', '2009/10', 'Al-Sailiya x Al-Kharaitiyat',
     '2010-0114, 20/02/2010: Al-Sailiya 0-0 Al-Kharaitiyat (ogol); o Al-Sailiya fica mandante nos dois jogos do par (o outro: 2010-0043, 23/11/2009, '
     '1-1). A varredura acusa "mesmo mando repetido". No ar.',
     'RSSSF qat2010: "[Nov 22/23] Siliya 1-1 Khritiyat" e "[Feb 19/20] Khritiyat 0-0 Siliya"; a matriz da Wikipédia en (2009–10 Qatar Stars League) '
     'também dá cada um mandante uma vez. É o mesmo caso do Al-Kharaitiyat x Al-Sadd de 2009/10 que a coleta já corrigiu em JOGO_CORRIGE | '
     'SUGESTÃO: 2010-0114 = Al-Kharaitiyat 0-0 Al-Sailiya (mandante Al-Kharaitiyat); fonte: ' + RS + 'qat2010.html ; mexer em: '
     'coleta/qat-1/explicacoes.py (JOGO_CORRIGE, chave 2010)',
     RS + 'qat2010.html ; https://en.wikipedia.org/wiki/2009%E2%80%9310_Qatar_Stars_League', 'media', 'aberto'),
    ('C datas', '2010/11', 'Al-Ahli de Doha x Al-Gharafa',
     '2011-0006, Al-Ahli de Doha 1-7 Al-Gharafa (rodada 1) com 2010-09-15, a data da rodada no ogol; a do qsl.qa (14/11/2010) só na observação '
     '("jogo adiado?: fica a do ogol"). No ar (o site tem a do ogol).',
     'O qsl.qa (arquivo 2010/2011, Week 1: "2010-11-14 17:30 Al Ahli 1-7 Al Gharafa") e o transfermarkt (gesamtspielplan QSL 2010: "Sun 14/11/10 '
     'Al-Ahli SC 1:7 Al-Gharafa") dão 14/11/2010 (jogo adiado da 1ª rodada); nenhum dos dois clubes joga a 1 dia disso | SUGESTÃO: data = '
     '2010-11-14, hora 17:30, com a do ogol na observação; fonte: https://www.transfermarkt.com/qatar-stars-league/gesamtspielplan/wettbewerb/QSL/saison_id/2010 ; '
     'mexer em: coleta/qat-1/explicacoes.py (JOGO_CORRIGE, chave 2011) ou a regra dos "mais de 3 dias" em coleta/qat-1/importar.py (vale a do qsl.qa '
     'quando outra fonte confirma). Os outros 3 jogos com "mais de 3 dias" (2011-0070, 2011-0077, 2011-0109) não estão no transfermarkt (só 14 '
     'jogos de 2010/11)',
     'data/coleta/qat-1/qsl/jogos_2011.json ; https://www.transfermarkt.com/qatar-stars-league/gesamtspielplan/wettbewerb/QSL/saison_id/2010', 'media', 'aberto'),
    ('D artilheiro (gols)', '2004/05, 2011/12, 2012/13, 2021/22', '(artilheiros)',
     'número de gols do artilheiro de uma fonte só, contra outras duas que concordam entre si ou discordam: 2011/12 Adriano 19 e 2012/13 '
     'Sebastián Soria 20 (qsl.qa); 2004/05 Sonny Anderson 24 (soma); 2021/22 Michael Olunga 24 (qsl.qa). O nome confere em todas.',
     '2011/12: Wikipédia en (tabela do goalzz de 13/04/2012, última rodada) 18 e a soma do transfermarkt 18 (373 de 373 gols); 2012/13: Wikipédia '
     'en (goalzz, 18/04/2013) 19 e soma 19 (376 de 378); 2004/05: Wikipédia en 20; 2021/22: Wikipédia en 25 (atualizada em 02/03/2022, antes do '
     'fim) e soma 22 (414 de 424) | SUGESTÃO: pergunta QAT1-D1 (decisoes_QAT1.md): manter o número da lista oficial (qsl.qa) ou da soma com a outra '
     'fonte na observação (como hoje em 2004/05) ou usar o número em que duas fontes concordam (2011/12 18, 2012/13 19); mexer em: '
     'coleta/qat-1/importar.py (artilheiros) e explicacoes.py',
     'https://en.wikipedia.org/wiki/2011%E2%80%9312_Qatar_Stars_League ; https://en.wikipedia.org/wiki/2012%E2%80%9313_Qatar_Stars_League ; '
     'data/coleta/qat-1/qsl/arquivo_2012.json', 'baixa', 'aberto'),
    ('C hora e estádio', '2009/10 a 2011/12', '(vários)',
     '2010/11: 55 jogos sem hora e 8 com hora diferente da do qsl.qa (2011-0094 Al-Arabi x Al-Wakrah 23:30 x 20:15; 2011-0090 Al-Sailiya x Umm Salal '
     '23:00 x 20:15; 2011-0089 21:00 x 18:00); 2011/12: 90 sem hora e 10 diferentes (2012-0129 Al-Gharafa x Al-Sadd 18:30 e 2012-0127 Al-Kharaitiyat x '
     'Al-Ahli 18:30 no mesmo dia; o qsl.qa dá 20:30 e 18:30); 2009/10: 4 jogos às 23:00 (13 a 19/09/2009). Estádio vazio em todos os jogos.',
     'O qsl.qa (data/coleta/qat-1/qsl/jogos_2011.json e jogos_2012.json, já baixados pela coleta) tem a hora local e o estádio de cada jogo de '
     '2010/11 e 2011/12 (revisao/QAT1/hora_qsl.txt) | SUGESTÃO: nessas duas temporadas, hora e estádio do qsl.qa em todos os jogos de mesma data '
     '(e a do ogol só onde o qsl.qa não tem); conferir as 23:00 de 2009/10 com o transfermarkt; fonte: https://www.qsl.qa (arquivo da temporada); '
     'mexer em: coleta/qat-1/importar.py (hora do qsl.qa só nos jogos em que a data mudou)',
     'data/coleta/qat-1/qsl/jogos_2011.json ; data/coleta/qat-1/qsl/jogos_2012.json', 'baixa', 'aberto'),
    ('D autores (sem minuto)', '1996/97', '(7 jogos)',
     '17 gols de 7 jogos ficam só no gols_texto (rodadas 10 e 17: "M Kubeiyisi (2), Alberto; J Jaber", "Ghazi Al Anizi (3)", "Franck Situra", "Ali Daei, '
     'M Piruvani", "Mubarak Mustafa", "F Adam; H Al Ameen", "A Sol (2), Y Nazmi; N Ghareeb"), mas o "Ali Daei (pen)" do 1997-0016, também sem minuto, '
     'entra no gols.csv. Também "Albouri Lah" x "Albouki Lah" (o mesmo, Al-Ahli).',
     'RSSSF qat97 (os nomes somam o placar dos 7 jogos) | SUGESTÃO: gravar os autores sem minuto (minuto vazio), como o 1997-0016: 1996/97 passa de '
     '16 para 33 dos 42 gols com autor; fonte: ' + RS + 'qat97.html ; mexer em: coleta/qat-1/ler_rsssf.py (autores sem minuto)',
     RS + 'qat97.html', 'baixa', 'aberto'),
    ('B classificação', '1995/96', 'Al-Gharafa, Al-Ahli de Doha, Al-Khor',
     'o painel mostra 16 jogos para o Al-Gharafa (4-4-7) e o Al-Ahli (4-2-9), que somam 15; o Al-Khor com +1 ponto ("punição ou bônus").',
     'A tabela da RSSSF (qat96, única fonte; a Wikipédia en não tem a tabela) tem 71 dos 72 jogos: falta um jogo entre o Al-Ittihad e o Al-Ahli, e o '
     'Al-Taawon (Khor) tem 3-2-11 e 12 pontos (deveria ter 11) | SUGESTÃO: jogos = V+E+D (15) nos dois, ou manter os 16 da página com a observação "a '
     'tabela da RSSSF dá 16 jogos e soma 15 (falta um jogo Al-Ittihad x Al-Ahli)"; fonte: ' + RS + 'qat96.html ; mexer em: coleta/qat-1/importar.py '
     '(observação da edição) ou coleta/qat-1/explicacoes.py',
     RS + 'qat96.html', 'baixa', 'aberto'),
    ('C observação (texto)', '2017/18', 'Al-Markhiya x Al-Sadd',
     '2018-0004 (awd 0-3): observação "originally 2-1, Markheya 1-3 Siliya used suspended player".',
     'RSSSF qat2018: "[Sep 16] Markheya awd Sadd [awarded 0-3; originally 2-1, Markheya / Arabi 1-3 Siliya used suspended player]": a 2ª linha do '
     'colchete divide a linha do jogo seguinte (Arabi 1-3 Siliya); o leitor juntou o placar do outro jogo | SUGESTÃO: "originally 2-1, Markheya used '
     'suspended player"; fonte: ' + RS + 'qat2018.html ; mexer em: coleta/qat-1/ler_rsssf.py (continuação do colchete do awd: pegar só o texto à '
     'direita da coluna dos jogos)',
     RS + 'qat2018.html', 'baixa', 'aberto'),
    ('B classificação (outras fontes)', '2009/10, 2010/11, 2013/14, 2017/18', '(vários)',
     'a ordem do pacote (a da RSSSF, que fecha com os jogos) difere da Wikipédia en ou do qsl.qa em 4 temporadas.',
     'Conferido: 2009/10 3º/4º (o qsl.qa põe o Qatar SC em 3º, 11-6-5; a tabela da Wikipédia en e a RSSSF contam o Al-Arabi 3-0 Qatar SC "awd", '
     'Qatar SC com jogador suspenso, e põem o Al-Arabi em 3º); 2010/11 9º/10º (o qsl.qa e a en põem o Umm Salal à frente; pelo critério da própria en, '
     'saldo, o Al-Khor fica à frente, -9 x -15, e ganhou o confronto 1-1 e 1-0) e 11º/12º (a en e o qsl.qa dão a ordem antes do desempate; o Al-Ahli '
     'ganhou o desempate do rebaixamento, 1-0); 2013/14 8º/9º e 2017/18 8º a 10º (a en tem números errados; o qsl.qa é igual ao pacote) | nada a '
     'corrigir',
     'revisao/QAT1/comparar_enwiki.txt ; revisao/QAT1/comparar_qsl.txt', 'baixa', 'nao-e-erro'),
    ('C mando (outras fontes)', '2009/10, 2011/12, 2014/15, 2020/21, 2021/22', '(vários)',
     '8 placares ou mandos diferentes da matriz da Wikipédia en (de 1.574 jogos comparados) e 2 pares com o mesmo mandante (2011/12 Al-Rayyan x Qatar SC; '
     '2014/15 El Jaish x Al-Shamal).',
     'Em todos o pacote é igual à RSSSF ou ao qsl.qa: 2009/10 Al-Sadd x Umm Salal e Al-Rayyan x Qatar SC (a en troca os mandos), 2011/12 Al-Duhail 4-1 '
     'Al-Khor e Al-Ahli 2-4 Al-Kharaitiyat e o Al-Rayyan mandante nos dois jogos com o Qatar SC (qsl.qa: 01/01 2-2 e 07/04 8-2), 2014/15 (RSSSF: Jaish '
     'mandante nos dois), 2020/21 Al-Wakrah 0-3 Al-Rayyan e 2021/22 Qatar SC 0-1 Al-Khor (RSSSF) | nada a corrigir',
     'revisao/QAT1/comparar_matriz.txt', 'baixa', 'nao-e-erro'),
]
with open(sys.argv[1], 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao'])
    for i, (item, ed, cl, pn, fd, fo, g, s) in enumerate(A, 1):
        w.writerow([f'QAT1-{i:03d}', 'qat-1', item, ed, cl, pn, fd, fo, g, C, s])
print(len(A), 'achados')
