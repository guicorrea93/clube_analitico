"""Revisão NZL2 (23/12/2026): grava SCRATCH/RC6/achados_NZL2.csv (achados da 1ª revisão da nzl-2).
Uso (raiz): python -I revisao/NZL2/gera_csv.py"""
import csv
from pathlib import Path

SCR = Path(r'C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub'
           r'\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6')
R = 'https://www.rsssf.org/tablesn/'
CAB = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
       'quem_corrige', 'situacao']
A = [
    ['NZL2-001', 'C placar / B classificação (playoff de acesso)', '1971', 'Takapuna; Western Suburbs',
     'pacote: os 12 jogos do playoff da RSSSF dão Takapuna 6/3/2/1 18-11 8 pts (1º no saldo, à frente do New Brighton, '
     '8 pts, 11-6) e Western Suburbs 6/1/3/2 13-10 5; a classificação (tabela da RSSSF) dá Takapuna 3/1/2 18-14 7 e '
     'Western Suburbs 2/2/2 16-10 6; nenhuma observação no jogo',
     'RSSSF nz71 ("Promotion play-offs (1971)"): a própria tabela da RSSSF não fecha com os jogos dela; New Brighton '
     'subiu (Wikipédia en "1972 New Zealand National Soccer League", seção Promotion and relegation). A diferença é '
     'exatamente a de um Takapuna x Western Suburbs com vitória do Western Suburbs por 3 gols (o "Takapuna City 0-0 '
     'Western Suburbs" valeu 0-3, provável placar dado) | SUGESTÃO: manter a classificação (bate com quem subiu) e pôr no '
     'jogo Takapuna 0-0 Western Suburbs a observação "a tabela da RSSSF conta este jogo como vitória do Western Suburbs '
     'por 3 gols de diferença (provável placar dado); com o 0-0, o Takapuna seria o 1º no saldo"; confirmar na imprensa '
     '(Papers Past, The Press, set-out/1971) antes de mudar o placar; fonte: ' + R + 'nz71.html ; mexer em: '
     'coleta/nzl-2/importar.py (playoffs da RSSSF de 1970-1975: observação por jogo)',
     R + 'nz71.html', 'media', 'coleta-oceania', 'aberto'],
    ['NZL2-002', 'C placar (playoff de acesso)', '1974', 'Caversham; Porirua United',
     'pacote: Caversham 1-1 Porirua United (1º jogo do playoff); os jogos dão Caversham 5/3/1/1 8-4 7 e Porirua '
     '5/1/3/1 6-7 5; a classificação (tabela da RSSSF) dá Caversham 4/0/1 8-3 8 e Porirua 1/2/2 5-7 4',
     'RSSSF nz74 ("Promotion play-offs (1974)"): a tabela só fecha se esse jogo foi Caversham 1-0 Porirua; o resultado '
     'da série não muda (Caversham 1º; Wikipédia en "1975 New Zealand National Soccer League") | SUGESTÃO: observação '
     'no jogo "a tabela da RSSSF conta 1-0 para o Caversham"; fonte: ' + R + 'nz74.html ; mexer em: '
     'coleta/nzl-2/importar.py (playoffs da RSSSF)',
     R + 'nz74.html', 'baixa', 'coleta-oceania', 'aberto'],
    ['NZL2-003', 'B tabela publicada (erro de digitação da fonte)',
     '1983, 1985, 1991, 1995, 2001, 2003, 2008, 2017, 2023',
     'Green Island; East Coast Bays; Western AFC; Tararua United; Roslyn-Wakari; Mosgiel; Queenstown Rovers; Green '
     'Island; Dunedin Technical; Northern Rovers; Onehunga-Mangere United; Metro FC',
     'tabelas_publicadas.csv copia o erro da tabela do Ultimate NZ Soccer: 1983 Southern Sul Green Island GP 40; 1985 '
     'Northern East Coast Bays GC 2; 1991 Southern Western AFC GC 27; 1995 Central Tararua United GP 7; 2003 Football '
     'South Mosgiel GC 53; 2001 Football South Roslyn-Wakari 18 jogos = 4+2+11; 2008 Football South Queenstown Rovers '
     '15 = 6+2+6 e Green Island 15 = 4+2+8; 2017 Football South Dunedin Technical 16 = 8+5+5; 2023 NRFL Championship '
     'Northern Rovers 22 = 6+2+13, Onehunga-Mangere 22 = 3+5+13, Metro 22 = 2+4+15',
     'A RSSSF (tabela) e os jogos do pacote concordam no valor certo: Green Island GP 30, East Coast Bays GC 26, Western '
     'GC 28, Tararua GP 73, Mosgiel GC 54, Roslyn-Wakari 12 derrotas, Northern Rovers/Onehunga-Mangere 14 e Metro 16 '
     'derrotas (nz83, nz85, nz91, nz95, nz01, nz03, nz2023); 2008 e 2017 sem RSSSF, mas V+E+D = J só com os jogos '
     '(Queenstown 7 e Green Island 9 derrotas; Dunedin Technical 3) | SUGESTÃO: corrigir essas linhas da tabela '
     'publicada para o valor em que as duas fontes (RSSSF + jogos) concordam, com nota "erro de digitação no Ultimate '
     'NZ Soccer"; lista e comparação em revisao/NZL2/tres_vias.txt; fonte: ' + R + 'nz95.html ; mexer em: '
     'coleta/nzl-2/importar.py (tabela publicada: dicionário de correções por ano, grupo e clube)',
     R + 'nz85.html', 'baixa', 'coleta-oceania', 'aberto'],
    ['NZL2-004', 'C datas (data herdada do cabeçalho)', '2001', 'North Shore United; Caversham; Wellington United',
     'pacote: os 3 jogos da série de acesso em 2001-08-31 (varredura: os 3 clubes com 2 jogos no mesmo dia)',
     'RSSSF nz01 põe os 3 jogos sob um só "[Aug 31]"; a Wikipédia en ("2002 New Zealand National Soccer League") diz '
     '"played at Newtown Park, Wellington during August and September 2001": não foram no mesmo dia | SUGESTÃO: '
     'observação "data do cabeçalho da RSSSF (a série foi de 31/08 ao início de setembro)" ou as datas pela imprensa '
     '(Dominion Post); fonte: ' + R + 'nz01.html ; mexer em: coleta/nzl-2/importar.py (série de acesso de 2001)',
     R + 'nz01.html', 'baixa', 'coleta-oceania', 'aberto'],
    ['NZL2-005', 'D autores dos gols (fonte não aproveitada)', '2000, 2001, 2002', '',
     'gols.csv vazio: nenhum autor; o relatório diz que a fonte não tem autores',
     'A RSSSF dos playoffs que a coleta já usa traz os autores das finais de zona e da série de acesso (nz01: "North '
     'Shore Utd 2-0 Caversham [Steve Cullinan 16, Paul Seaman 44]"; o mesmo em nz00 e nz02), cerca de 20 jogos | '
     'SUGESTÃO: importar os autores desses jogos (uma fonte só vale para autor de jogo; artilheiro não, D-75); fonte: '
     + R + 'nz01.html ; mexer em: coleta/nzl-2/importar.py (playoffs 2000-2002: ler o colchete de autores)',
     R + 'nz01.html', 'baixa', 'coleta-oceania', 'aberto'],
    ['NZL2-006', 'C datas e rodadas (fonte nova)', '2000-2005', '',
     'pacote: nenhum jogo das ligas regionais tem data nem rodada (só os 20 dos playoffs)',
     'A RSSSF nz00 a nz05 (já em data/coleta/nzl-1/rsssf/) traz as ligas das federações rodada a rodada, com data: '
     'casei 1.342 jogos com a matriz do pacote (mesmo ano, grupo, mandante e visitante), 1.288 com o mesmo placar, '
     'todos com data e rodada (2000: 307; 2001: 303; 2002: 345; 2003: 201; 2004: 74; 2005: 58); as 53 diferenças estão '
     'em revisao/NZL2/rsssf_jogos.txt (a maioria erro de cópia na própria RSSSF, cuja tabela bate com o pacote) | '
     'SUGESTÃO: importar data e rodada da RSSSF nos jogos em que o placar bate (D-78/D-139: conferindo com a tabela), '
     'e anotar os de placar diferente; fonte: ' + R + 'nz00.html ; mexer em: coleta/nzl-2/importar.py (nova leitura '
     'das rodadas da RSSSF, casada pela matriz)',
     R + 'nz00.html', 'baixa', 'coleta-oceania', 'aberto'],
    ['NZL2-007', 'E identidade (nzl-copa x nzl-2)', '1987 (nzl-2); 1986-1987 (nzl-copa)', 'Waikato United / AFC Waikato',
     'nzl-2: o campeão da Northern League de 1987 ("Waikato" na matriz, "FC Waikato" na RSSSF, "AFC Waikato" no quadro '
     'de honra) é o Waikato United (certo); banco: a nzl-copa tem "AFC Waikato" (4 jogos, 1986-1987) separado do '
     '"Waikato United" (29 jogos, 1988-1996)',
     'Wikipédia en "Waikato United FC": "founded 1986 (as AFC Waikato) ... In 1988 the name was changed to Waikato '
     'United"; RSSSF nz87: o Waikato United entrou na NSL de 1988 no lugar do Dunedin City. A Wikipédia en "Northern '
     'League (New Zealand)" liga o título de 1987 ao "Waikato FC" (WaiBOP, fundado em 2004): erro da Wikipédia, não do '
     'pacote | SUGESTÃO: na nzl-copa, "AFC Waikato" (1986-1987) = Waikato United (nome de época); a nzl-2 fica como '
     'está; fonte: https://en.wikipedia.org/wiki/Waikato_United_FC ; mexer em: coleta/nzl-copa/clubes_copa.py',
     'https://en.wikipedia.org/wiki/Waikato_United_FC', 'media', 'coleta-oceania', 'aberto'],
    ['NZL2-008', 'E identidade (nzl-1 x nzl-2 x nzl-copa)', '1989-1992', 'New Plymouth Old Boys / New Plymouth Rangers',
     'nzl-2: New Plymouth Old Boys, campeão da Central League de 1989; nzl-1 (no banco e no site): "New Plymouth '
     'Rangers" na NSL de 1990 a 1995 (rsssf:New Plymouth:1990-1995, 134 jogos); a nzl-copa chama o mesmo clube de New '
     'Plymouth Old Boys até 1993 e de Rangers depois. No painel, o campeão de 1989 e o clube que subiu viram dois; a '
     'observação de 1989 não diz que ele subiu',
     'RSSSF nz89: "Promoted - New Plymouth Old Boys"; Wikipédia en "New Plymouth Rangers": "Founded as New Plymouth Old '
     'Boys in 1940 ... in 1989 won the Central League Division One and promotion to the 1990 National League ... '
     'amalgamating with Old Boys at the end of that year [1992] ... as New Plymouth Rangers" | SUGESTÃO: na nzl-1, '
     '1990-1992 = New Plymouth Old Boys (como a nzl-2 e a nzl-copa); se o Rangers de 1993 em diante continua o Old '
     'Boys é a pergunta NZL2-D3 (D-29 a); na nzl-2, observação de 1989 com o acesso; fonte: '
     'https://en.wikipedia.org/wiki/New_Plymouth_Rangers ; mexer em: coleta/nzl-1/clubes_nzl.py (e '
     'coleta/nzl-2/importar.py, observação)',
     R + 'nz89.html', 'media', 'coleta-oceania', 'aberto'],
    ['NZL2-009', 'E identidade (nomes diferentes dos da nzl-copa)', '1970-1974, 1979, 1996, 2004, 2023-2025',
     'Naenae Old Boys; Gisborne City Marist; Rangers AFC Blenheim; Papanui Working Mens Club; Parklands',
     'nzl-2 cria clubes que a nzl-copa já tem com outro nome: "Naenae Old Boys" (1970-1974; a nzl-copa junta '
     'rsssf:Naenae Old Boys:1970-1976 ao Naenae); "Gisborne City Marist" (2004; a nzl-copa junta '
     'rsssf:Gisborne City Marist:2005 ao Gisborne City); "Rangers AFC Blenheim" (2023-2025, RSSSF; na nzl-copa, Blenheim '
     'Rangers, com wikipedia:Rangers AFC e Rangers (Blenheim)). Prováveis: "Papanui Working Mens Club" (1979; "Papanui" na '
     'RSSSF nz79) x Papanui Suburbs da nzl-copa (rsssf:Papanui:1977-1985); "Parklands" (1996) x North Beach Parklands '
     '(nzl-copa 1984-1995)',
     'Regra comum: clube com outro nome continua o mesmo clube; o painel junta pelo nome, e o mesmo clube aparece com '
     'dois nomes (nzl-2 x nzl-copa) | SUGESTÃO: nas 3 certas, o nome da nzl-copa (Naenae, Gisborne City, Blenheim '
     'Rangers); nas 2 prováveis, conferir na página do clube no Ultimate NZ Soccer (ou na RSSSF da Chatham Cup do mesmo '
     'ano) antes de juntar; fonte: ' + R + 'nz70.html ; ' + R + 'nz04.html ; mexer em: coleta/nzl-2/clubes_nzl2.py '
     '(FIXOS / FIXOS_ANO)',
     R + 'nz79.html', 'media', 'coleta-oceania', 'aberto'],
    ['NZL2-010', 'A observação (acessos à NSL que faltam)', '1977-1982, 1987-1990', '',
     'observação das edições: só os campeões regionais; o acesso à NSL está em 1976, 1983-1986 e 1991, mas não em '
     '1977-1982 nem 1987-1990',
     'RSSSF, linha "Promoted -" da página do ano seguinte: nz78 "Courier Rangers, Waterside (Wgtn), Woolston WMC"; '
     'nz79 "Manurewa, Manawatu United, Dunedin City"; nz80 "Hamilton, Gisborne City, Rangers (Chch)"; nz81 "Takapuna '
     'City, Miramar Rangers, Woolston WMC"; nz88 (Waikato United no lugar do Dunedin City, nz87); nz89 "New Plymouth Old '
     'Boys"; nz90 "Nelson United"; todos batem com os clubes da nzl-1 do ano seguinte | SUGESTÃO: pôr na observação '
     'quem subiu (como em 1976); fonte: ' + R + 'nz80.html ; mexer em: coleta/nzl-2/importar.py (observação por ano)',
     R + 'nz80.html', 'baixa', 'coleta-oceania', 'aberto'],
    ['NZL2-011', 'A campeão (decisão sem registro)', '2000', 'Caversham',
     'campeão Caversham (venceu a série dos 3 campeões de zona, mas perdeu o jogo de acesso para o Metro, último da '
     'liga nacional, e não subiu); vice Tauranga City (que subiu no lugar do Nelson Suburbs); a coleta diz "confirmado '
     'pelo Guilherme em 23/12"',
     'RSSSF nz00 e Wikipédia en "2001 New Zealand National Soccer League" (série e jogo Metro 3-2 Caversham conferidos, '
     '4/4 jogos iguais); a confirmação está só em docs/coleta/pedidos-oceania.md e no COMECE-AQUI da coleta, não em '
     'docs/revisao/decisoes-guilherme.md | SUGESTÃO: registrar a resposta da pergunta NZL2-D1 (recomendação: manter '
     'Caversham); fonte: ' + R + 'nz00.html ; mexer em: nada (só o registro da decisão)',
     R + 'nz00.html', 'media', 'coleta-oceania', 'aberto'],
    ['NZL2-012', 'A vice (clube da 1ª divisão)', '1973, 1974, 1975 (e 3º em 1971 e 2002)',
     'Caversham; Wellington United; Wellington City; Western Suburbs; Waitakere City',
     'vice da edição = o último da NSL, que jogou o playoff (1973 Caversham, 1974 Wellington United, 1975 Wellington '
     'City); em 1971 (Western Suburbs) e 2002 (Waitakere City) o clube da liga nacional é o 3º da classificação; em 2000 '
     'o jogo com o último da liga nacional (Metro) fica fora da classificação',
     'O playoff era entre os campeões regionais e o último da 1ª divisão (RSSSF nz73-nz75; Wikipédia en das temporadas '
     '1974-1976); o plano de coleta (2.2) deixa fora da tabela a promoção contra outra divisão; decisão da coleta, sem '
     'registro do Guilherme | SUGESTÃO: pergunta NZL2-D2 (recomendação: só os clubes das ligas regionais na '
     'classificação; vices 1973 Christchurch Rangers, 1974 Porirua United, 1975 Christchurch Rangers; o clube da '
     'liga nacional na observação, como em 2000); fonte: ' + R + 'nz73.html ; mexer em: coleta/nzl-2/importar.py '
     '(classificação dos playoffs de 1971-1975 e 2002)',
     R + 'nz73.html', 'media', 'coleta-oceania', 'aberto'],
    ['NZL2-013', 'E times B (conferência com a nzl-1)', '1970-2026', '',
     'Nenhum clube joga a nzl-1 e a nzl-2 no mesmo ano sem ser B, salvo o último da liga nacional no playoff (1971, '
     '1973-1975, 2000, 2002) e 1996 (Napier City Rovers e Wellington United: a nzl-1 de 1996 foi de janeiro a maio, '
     'regra da coleta); nenhum time B é campeão ou vice da edição; os 34 times B/C têm o clube principal na nzl-1 do ano '
     '(ou na Northern/Central de 2021, sem nzl-1, e na RSSSF com o sufixo em 2023-2025)',
     'nzl-1 pacote (cb2070ad), ano a ano; RSSSF nz99 ("Christchurch Technical B", "Woolston WMC B"), nz01 ("Napier City '
     'Rovers (2nds) ... Reserve teams are not eligible for promotion") | conferido: revisao/NZL2/times_b.py',
     R + 'nz01.html', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['NZL2-014', 'A campeões regionais e nacionais', '1970-2026', '',
     'Campeões regionais (1º de cada grupo, na observação) e campeões/vices de 1970-1975 e 2000-2002',
     '118 campeões regionais iguais às listas da Wikipédia en (Northern League 1970-2019, Central League 1992-2020, '
     'Central Federation League 2000-2004 e 2021-2024, Mainland/Canterbury 1998-2025, NRFL Championship 2021-2026) e '
     'às tabelas da RSSSF; 2020 Northern sem título (certo); 1987 AFC Waikato = Waikato United (certo); os 9 campeões '
     'e os 22 jogos dos playoffs de 1970, 1972 e 2000-2002 iguais aos artigos das temporadas da Wikipédia en (que citam '
     'a RSSSF). A Wikipédia liga os títulos de "Hamilton" (1972, 1976, 1979, 1984) ao Hamilton Wanderers, mas a '
     'nzl-copa tem os dois clubes nos mesmos anos (o pacote, Hamilton AFC, está certo)',
     'https://en.wikipedia.org/wiki/Northern_League_(New_Zealand)', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['NZL2-015', 'B tabelas divergentes (casos fortes do recado)', '1989, 1993, 1995, 1999', '',
     '1989 Central: Wellington Olympic e Wellington United B com os números trocados pela RSSSF; 1993 Southern Norte e '
     '1999 Southern Sul: a tabela não fecha com os jogos; 1995 Central: Tararua com "7" gols',
     'RSSSF nz89: Wellington United B 22/9/4/9 39-43 31 e Wellington Olympic 22/7/8/7 42-36 29 = pacote e jogos (troca '
     'certa); RSSSF nz93 e nz99 dão a mesma tabela do Ultimate NZ Soccer (9/9 e 10/10 linhas iguais; a RSSSF remete à '
     'matriz do Ultimate NZ Soccer): o erro está na matriz, sem fonte independente para achar o jogo (limite da fonte); '
     'Tararua: ver NZL2-003 | conferido: revisao/NZL2/rsssf_tabelas.py e tres_vias.py',
     R + 'nz89.html', 'baixa', 'coleta-oceania', 'nao-e-erro'],
]
with open(SCR / 'achados_NZL2.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for a in A:
        w.writerow([a[0], 'nzl-2'] + a[1:])
print(len(A), 'achados')
