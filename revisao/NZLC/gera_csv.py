"""Revisão NZLC (23/12/2026): grava <SCRATCH>/RC6/achados_NZLC.csv (achados da 1ª revisão da nzl-copa). Uso (raiz):
python -I revisao/NZLC/gera_csv.py <SCRATCH>"""
import csv, sys
from collections import Counter

S = sys.argv[1]
C = 'nzl-copa'
CO, BP = 'coleta-oceania', 'banco-painel'
R = []


def a(item, ed, clube, painel, fonte, url, grav, quem=CO, sit='aberto'):
    R.append([f'NZLC-{len(R) + 1:03d}', C, item, ed, clube, painel, fonte, url, grav, quem, sit])


a('E clubes (dois clubes juntados)', '1965; 1966; 1967', 'Wellington United',
  'O "Diamond" do Ultimate NZ Soccer de 1965-1967 foi juntado ao Wellington United (correção da parte 2, 89b2c888), mas o '
  'Wellington United (ex-Zealandia) também jogava: o mesmo clube tem 2 jogos na mesma fase (1965 2ª fase: Johnson Villa 4-1 '
  'Wellington United e Wellington United 3-2 Seatoun; 1966: Waterside 3-2 Wellington United na 2ª fase e Wellington United '
  '4-1 Wainuiomata na 3ª, depois de eliminado; 1967 2ª fase: Miramar Rangers 2-1 e Stop Out 3-0) e a classificação de 1965 dá '
  'ao Wellington United a semifinal que foi do Diamond (jogos dos dois somados)',
  'RSSSF nz65 (Round 2: "Wellington Diamond 3-2 Seatoun" e "Johnson Villa 4-1 Wellington United"; o Diamond vai à semifinal), '
  'nz66 ("Waterside 3-2 Wellington Diamond"; "Wellington United 4-1 Wainuiomata"; "Seatoun 5-1 Wellington United"), nz67 '
  '("Miramar Rangers 2-1 Wellington Diamond"; "Stop Out 3-0 Wellington United"); Wikipédia en "Wellington United": "Wellington '
  'Diamond United was the result of the merger of Diamond and Zealandia/Wellington United in 1968" | SUGESTÃO: separar os dois '
  'de 1965 a 1967 (o "Diamond"/"Wellington Diamond" num clube, o "Wellington United" de 1964-1967 noutro); qual dos dois continua '
  'como o Wellington United da nzl-1 é a pergunta NZLC-D1; mexer em: coleta/nzl-copa/clubes_copa.py, REGRAS_ANO (linha 227, '
  '(r"^diamonds?$", "Wellington United", 1965, 2100)) e ERROS ("wellington diamond")',
  'https://www.rsssf.org/tablesn/nz65.html ; https://www.rsssf.org/tablesn/nz66.html ; https://www.rsssf.org/tablesn/nz67.html ; '
  'https://en.wikipedia.org/wiki/Wellington_United', 'alta')
a('E clubes (homônimos de outras regiões juntados)', '1966-1968; 1969; 1999; 2008; 2009; 2019; 2023; 2025',
  'Western Suburbs; Shamrock (Christchurch); Eastern Suburbs; Western AFC; Central United',
  'Clubes de mesmo nome de outra região viraram um só (o sufixo de região da fonte se perde): o Western Suburbs de Wanganui '
  '(1966-0007, 1966-0023, 1967-0064, 1967-0078, 1967-0087, 1968-0060, 1968-0068, 1968-0081) somado ao Western Suburbs de '
  'Wellington; o Shamrock de Napier (1969-0016 Napier Rovers 3-1 Shamrock) no Shamrock (Christchurch), que no mesmo ano joga em '
  'Canterbury; o Eastern Suburbs de Whangarei (1999-0058 Whangarei 7-3 Eastern Suburbs) no de Auckland; o Western de Taranaki '
  '(2008-0065, 2009-0091) no Western AFC de Christchurch; o Central SC de Nelson (2019-0055, 2023-0007, 2023-0062) e o Central de '
  'Blenheim (2025-0015 Central United 1-10 FC Nelson) no Central United de Auckland. Efeito: o mesmo clube em 2 confrontos da '
  'mesma fase, eliminado que volta na fase seguinte e a classificação dessas edições somando dois clubes',
  'Ultimate NZ Soccer distingue "Western Suburbs (Well.)" (1966-1968), "Eastern Suburbs (Wi)" x "(Ak)" (1999), "Western (Taranaki)" '
  '(2008-2009), "Central (Blenheim)" (2025); RSSSF: nz66 seção Wanganui ("Western Suburbs 3-2 Wanganui United"; Wellington: '
  '"Miramar Rangers 4-0 Western Suburbs"), nz67 ("Western Suburbs of Wanganui" nos nomes da fonte), nz69 ("Napier Shamrock" na '
  'liga de Hawke\'s Bay; "Napier Rovers 3-1 Shamrock [aet]"), nz99 ("FC Whangarei 7-3 Meadowlea Eastern Suburbs"), nz09 ("Red Sox '
  'Manawatu 4-0 Western (Taranaki)"), nz2019 ("Tahuna 1-0 Central SC"), nz2023 ("Central SC 6-0 FC Wakefield" e "Central United '
  '2-8 Waitemata" na mesma fase) | SUGESTÃO: clubes à parte com a região no nome, como o pacote já faz com "Shamrock (Hawke\'s '
  'Bay)" (1965): "Western Suburbs (Wanganui)", "Shamrock (Hawke\'s Bay)" em 1969, "Eastern Suburbs (Whangarei)", "Western '
  '(Taranaki)", "Central SC (Nelson)", "Central (Blenheim)"; lista em revisao/NZLC/homonimos.py e varredura.txt ("2 confrontos"); '
  'mexer em: coleta/nzl-copa/clubes_copa.py (limpa() tira o sufixo de região; REGRAS/REGRAS_ANO para "(well.)", "(wi)", '
  '"(taranaki)", "(blenheim)", "central sc")',
  'https://www.rsssf.org/tablesn/nz66.html ; https://www.rsssf.org/tablesn/nz69.html ; https://www.rsssf.org/tablesn/nz99.html ; '
  'https://www.rsssf.org/tablesn/nz09.html ; https://www.rsssf.org/tablesn/nz2019.html ; https://www.rsssf.org/tablesn/nz2023.html ; '
  'http://www.ultimatenzsoccer.com (páginas do ano em data/coleta/nzl-copa/unzs/)', 'media')
a('C jogos (W.O. gravado como vitória 2-0)', '1965-2023 (16 edições)', '(30 jogos)',
  '30 jogos que a RSSSF dá como W.O. ("wbd", "lbd", "w/o") estão no pacote como jogo disputado, com o placar convencional do '
  'Ultimate NZ Soccer (2-0 ou 0-2; 3-0 em 2023) e sem resultado_especial: 1965-0018, 1967-0019, 1969-0030 (Christchurch Technical '
  'x Woolston, a divergência de 1969 do recado), 1970-0023/0028/0056/0064, 1971-0013/0076, 1976-0058, 1977-0123, 1978-0041, '
  '1979-0048, 1980-0033, 1985-0044, 1987-0002/0021/0080/0093, 2000-0028, 2001-0004, 2002-0005/0012/0016/0017/0021/0024/0047/0056, '
  '2023-0060 (West Auckland x Papakura City: a própria Wikipédia dá "w/o"; o Papakura ganhou nos pênaltis e foi desclassificado). '
  'Os gols entram nos totais',
  'RSSSF nz65 ... nz2023 (lista com a linha de cada um em revisao/NZLC/wo_como_placar.txt); RSSSF nz05: "Roslyn Wakari wbd '
  'Queenstown recorded as a 2-0 win" (o 2-0 é o registro do W.O.); Wikipédia "2023 Chatham Cup": score = w/o; D-15 e D-59 (W.O. '
  'sem gols) | SUGESTÃO: quando a linha da RSSSF do mesmo confronto for wbd/lbd/w/o (ou a Wikipédia der w/o), gravar '
  'resultado_especial "wo" com gols vazios e a observação "o Ultimate NZ Soccer dá 2-0"; em 2023-0060, "awd"/"wo" a favor do West '
  'Auckland com o 2-2 (8-9 nos pênaltis) de campo na observação; mexer em: coleta/nzl-copa/ler_moderno.py (casamento UNZS x RSSSF: '
  'hoje a linha "wbd" não vira jogo da RSSSF e o jogo fica só com o UNZS) e coleta/comum-oceania/rsssf_oce.py (_ESPECIAL não tem '
  '"wbd"/"lbd"/"bt")',
  'https://www.rsssf.org/tablesn/nz70.html ; https://www.rsssf.org/tablesn/nz02.html ; https://www.rsssf.org/tablesn/nz05.html ; '
  'https://en.wikipedia.org/wiki/2023_Chatham_Cup', 'media')
a('C jogos (W.O. invertido)', '1978', 'Mount Wellington; Courier Rangers',
  '1978-0121 (4ª fase): "W.O. a favor do Courier Rangers; placar em campo 1-0; o Mount Wellington usou jogador irregular e foi '
  'desclassificado", mas o Mount Wellington segue na copa até a semifinal (1978-0135, 0141, 0143) e o Courier Rangers ganha uma '
  'vitória que não teve',
  'RSSSF nz78: "Mt Wellington 1-0 Courier Rangers [replay after Courier Rangers played an ineligible player in a game they won '
  '1-0]"; Ultimate NZ Soccer 1978: "Mt. Wellington | result of replay after Courier fielded ineligible player | 1-0 | Courier '
  'Rangers" | SUGESTÃO: 1978 4ª fase: Courier Rangers 1-0 Mount Wellington anulado (n/p, "o Courier Rangers usou jogador '
  'irregular; jogado de novo") e Mount Wellington 1-0 Courier Rangers ("jogo repetido"); mexer em: coleta/nzl-copa/ler_moderno.py '
  '(tratamento das notas, ~linha 67: o ramo genérico "fielded ineligible" pega a nota antes do ramo "replay after (\\w+) fielded '
  'ineligible player" da linha 95; testar o "replay after" primeiro)',
  'https://www.rsssf.org/tablesn/nz78.html ; http://www.ultimatenzsoccer.com (data/coleta/nzl-copa/unzs/1978.htm)', 'media')
a('C jogos (vencedor que não bate com a fase seguinte)', '1979; 1987; 1989; 2000; 1964; 1972; 1999',
  'Porirua City; Massey University; Woodleigh Cosmos; Palmerston North End',
  '1979-0012 "Porirua United 1-13 Victoria University" (o Porirua United segue na 2ª, 3ª e 4ª fase); 1987-0056 "Massey University 1-2 '
  'Red Sox" (o Massey joga da 3ª fase às quartas, o Red Sox some); a conferir (só uma fonte ou fontes iguais): 1989-0017 New '
  'Plymouth United 2-2 Woodleigh Cosmos, 7-6 nos pênaltis (o Woodleigh joga a 2ª fase); 2000-0010 Palmerston North End 0-1 '
  'Brooklyn Northern United (o PN End joga a 2ª fase, 2000-0063); 1964-0006/0011 (Mount Wellington perde na 1ª fase e joga a '
  '2ª); 1972-0003 (Grey Lynn 2-1 Mt Albert-Ponsonby na 1ª fase, que joga a 4ª e a 5ª); 1999-0054/0076 (Otahuhu United eliminado na 2ª '
  'joga a 3ª)',
  'RSSSF nz79: "Porirua City 1-13 Victoria University"; RSSSF nz87: "Massey University bt Red Sox" (o UNZS dá 1-2) | SUGESTÃO: '
  '1979-0012 mandante "Porirua City" (clube à parte); 1987-0056 vitória do Massey sem placar conhecido (a regra da Oceania para '
  '"bt") com o 1-2 do UNZS na observação; os outros, conferir em Papers Past/Ultimate NZ Soccer antes de mexer; mexer em: '
  'coleta/nzl-copa/explicacoes.py (CORRIGE) e a regra do importar que já troca o placar quando só o vencedor do UNZS joga a fase '
  'seguinte (estender para a RSSSF "bt"); lista completa em revisao/NZLC/varredura.txt ("eliminado volta", "vencedor some")',
  'https://www.rsssf.org/tablesn/nz79.html ; https://www.rsssf.org/tablesn/nz87.html', 'media')
a('E clubes (nome automático duplicado: nota grudada ou grafia)', '1998; 2004; 2005; 2014; 2022',
  'Western Subrubs; Marist Palm. North; Petone Wests; Northern Heart; Island Bay United Marist',
  'Clubes automáticos que são outro clube do pacote com a nota da fonte grudada ou erro de grafia, cada um num jogo (o clube '
  'verdadeiro "some" depois de vencer e o falso aparece do nada): 1998-0105 "Western Subrubs" (= Western Suburbs, que venceu '
  '1998-0098); 2004-0089 "Marist Palm. North" (= Marist Palmerston North, que venceu 2004-0033); 2005-0095 "Petone Wests" (= Petone; '
  'nota "Wests won 3-0 but fielded an ineligible player"); 2014-0105 "Northern Heart" (= Northern Hearts, que venceu 2014-0084); '
  '2022-0068 "Island Bay United Marist" (= Island Bay United; nota "Marist won 4-3 but fielded ineligible player"). Prováveis, a '
  'conferir: Madhatters (2004) = Mad Hatters; South End United = Southend United; Fury (2008) = AFC Fury; Maycenvale = Maycenvale '
  'United; Kawerau = Kawerau Town; Selwyn = Selwyn United',
  'Ultimate NZ Soccer 2005 ("Western Suburbs | 0-2 | Petone | Wests won 3-0 but fielded an ineligible player"), 2022 ("Marist '
  'Palmerston North | 0-3* | Island Bay United | Marist won 4-3 but fielded ineligible player"); RSSSF nz2022 "Palmerston North '
  'Marist 0-3 Island Bay United"; RSSSF nz98/nz05/nz2014 com o nome certo | SUGESTÃO: ERROS += "western subrubs" -> "Western '
  'Suburbs", "marist palm north" -> "Marist Palmerston North", "northern heart" -> "Northern Hearts"; limpa() tirar a nota "<Nome> won '
  'N-N but fielded ..." do nome; mexer em: coleta/nzl-copa/clubes_copa.py (ERROS, limpa); lista em revisao/NZLC/identidades.txt',
  'https://www.rsssf.org/tablesn/nz2022.html ; https://www.rsssf.org/tablesn/nz05.html ; http://www.ultimatenzsoccer.com', 'media')
a('C fases (jogo regional na Final)', '1929', 'Auckland Thistle; Auckland YMCA',
  '1929-0022 Auckland Thistle 5-3 Auckland YMCA (08/06/1929, eliminatória de Auckland) está na fase "Final": a Final de 1929 tem 2 '
  'jogos e 4 clubes, e a classificação dá o Auckland Thistle em 3º e o Auckland YMCA em 4º com "alcançou: final" (os dois caíram na '
  'eliminatória de Auckland). Falta também "depois da prorrogação"',
  'Wikipédia "1929 Chatham Cup": o jogo é o 1º football box de "Results / Auckland Qualifiers" (logo depois do título "The 1929 '
  'final"); seção "Electric Soccer": "The first round fixture between Auckland Thistle and YMCA (Auckland) in extra time, was '
  'completed under floodlighting" | SUGESTÃO: fase "Fase regional", grupo "Auckland", observação "depois da prorrogação; o último '
  'quarto com iluminação artificial"; a classificação volta a ter só Tramways e Seacliff na final; mexer em: '
  'coleta/nzl-copa/wikipedia_cc.py (a fase vem do último título; "==Results==" / "===Auckland Qualifiers===" depois de "==The '
  '1929 final==" não troca a fase do 1º box) ou explicacoes.py',
  'https://en.wikipedia.org/wiki/1929_Chatham_Cup', 'alta')
a('A títulos (título dividido)', '1952', 'North Shore United; Western AFC',
  '1952 sem campeão, sem vice e sem classificação ("taça dividida ... a edição fica sem campeão (D-31)"); co_campeao vazio',
  'Todas as fontes dão o título dividido, não uma edição sem campeão: Wikipédia en "Chatham Cup" ("North Shore United and Western '
  '(title shared)"), fr ("titre partagé"), de (1952 nos títulos do North Shore, com nota), RSSSF nzcuphist ("1-1 *aet (Cup '
  'Shared)"), "1952 Chatham Cup" ("it was decided that the trophy would be shared"); D-07 a (Paulista 1973: dois campeões); o '
  'pacote tem a coluna co_campeao | SUGESTÃO: se o Guilherme aceitar (pergunta NZLC-D2): campeao North Shore United, co_campeao '
  'Western AFC, sem vice, classificação pela fase alcançada; mexer em: coleta/nzl-copa/edicoes.py (SEM_CAMPEAO) e importar.py',
  'https://en.wikipedia.org/wiki/Chatham_Cup ; https://fr.wikipedia.org/wiki/Coupe_de_Nouvelle-Z%C3%A9lande_de_football ; '
  'https://www.rsssf.org/tablesn/nzcuphist.html ; https://en.wikipedia.org/wiki/1952_Chatham_Cup', 'alta')
a('E clubes (troca de nome)', '1923-1940 (campeão 1935)', 'Hospital; Western Suburbs',
  '"Hospital" (Wellington, campeão de 1935) é um clube à parte do Western Suburbs (Wellington/Porirua, campeão de 1971 e 2006); a '
  'coleta deixou separado "na dúvida" (recado da parte 1)',
  'Wikipédia en "Western Suburbs FC": "founded 1906, as Mental Hospital AFC"; "established in 1906 as Mental Hospital AFC ... '
  'winning the Chatham Cup in 1935 ... In 1956 the name of the club changed to Western Suburbs"; a lista de vencedores da '
  'Wikipédia en liga o 1935 ao Western Suburbs FC | SUGESTÃO (pergunta NZLC-D3): juntar, pela regra de troca de nome (D-29 a 3); '
  'mexer em: coleta/nzl-copa/clubes_copa.py (REGRAS_ANO: ^hospital$ -> "Western Suburbs" até 1956)',
  'https://en.wikipedia.org/wiki/Western_Suburbs_FC', 'media')
a('E clubes (fusão que assume a história)', '1929; 1931; 1932', 'Tramways (Auckland); Tramurewa; Manurewa',
  '"Tramways (Auckland)" (campeão 1929) e "Tramurewa" (campeão 1931) são clubes à parte do Manurewa (campeão 1978 e 1984); o '
  '"Manurewa" do pacote junta o Manurewa de antes da fusão (1929) e o de 1959 em diante',
  'Wikipédia en "Manurewa AFC": "formed by the merger of Tramways (1929 Chatham Cup winner) and another club named Manurewa. The '
  'merged entity initially used the portmanteau name of Tramurewa, during which time the club won the 1931 Chatham Cup. Tramuwera '
  'reverted to the name of Manurewa in 1959"; "founded = 1929, re-formed 1959" | SUGESTÃO (pergunta NZLC-D4): Tramurewa = '
  'Manurewa (troca de nome, D-29 a 3); Tramways = continuação pela fusão (D-29 a 4: o clube conta o título de 1929); mexer em: '
  'coleta/nzl-copa/clubes_copa.py (REGRAS_ANO)',
  'https://en.wikipedia.org/wiki/Manurewa_AFC', 'media')
a('E clubes (fusão que assume a história)', '1968-2026 (campeão 1977)', 'Nelson United; FC Nelson',
  'Nelson United (1968-2009, campeão de 1977) e FC Nelson (2011-2026) são dois clubes (o FC Nelson foi separado do Nelson Suburbs '
  'em 23/12, certo)',
  'Wikipédia en "FC Nelson": "founded in 2011 through the amalgamation of Nelson United (founded 1968), Nelson Metro, Nelson City and '
  'Tahuna Juniors ... They were winners of the 1977 Chatham Cup"; a lista de vencedores da Wikipédia en liga o 1977 ao FC Nelson | '
  'SUGESTÃO (pergunta NZLC-D5): pela D-29 a 4 o FC Nelson é a continuação do Nelson United (assume o título de 1977); se o Guilherme '
  'concordar, mudar também a nzl-1 e a nzl-2 (Nelson United); mexer em: coleta/nzl-1/clubes_nzl.py e coleta/nzl-copa/clubes_copa.py',
  'https://en.wikipedia.org/wiki/FC_Nelson', 'media')
a('C finais (prorrogação)', '1947', 'Waterside; Christchurch Technical',
  'Final de 1947 (Waterside 2-1 Christchurch Technical) sem "depois da prorrogação"',
  'RSSSF nzcuphist: "1947 Waterside (Wellington) 2-1 Tech Old Boys (Christchurch) *aet"; Wikipédia fr "2-1 a.p."; "1947 Chatham Cup": '
  '"The only goal of extra time came through Waterside\'s Toby Janes" | SUGESTÃO: observação "depois da prorrogação"; mexer em: '
  'coleta/nzl-copa/explicacoes.py (o jogo wikipedia:1947:108) ou a leitura do "*aet" da nzcuphist',
  'https://www.rsssf.org/tablesn/nzcuphist.html ; https://en.wikipedia.org/wiki/1947_Chatham_Cup', 'baixa')
a('C datas (ano errado)', '2023', '(4 jogos das quartas)',
  'Quartas de final de 2023 com data 2022-07-29 (2023-0123 a 2023-0126), antes da 1ª fase do mesmo ano',
  'Wikipédia "2023 Chatham Cup" traz "29 July 2022" (erro da página: a 5ª fase é de 08-09/07/2023 e as semifinais de 19/08/2023) | '
  'SUGESTÃO: 2023-07-29; mexer em: coleta/nzl-copa/wikipedia_cc.py (_data: data fora do ano da edição -> trocar o ano ou avisar) '
  'ou explicacoes.py',
  'https://en.wikipedia.org/wiki/2023_Chatham_Cup', 'media')
a('C datas (finais e jogos sem a data que a fonte tem)', '1992; 1997; 2015; 2022; 2023; 2024', '(finais e ~10 jogos)',
  'Finais sem data: 2022, 2023, 2024 (a Wikipédia usa {{Start date|...}}), 1992 ("27 Sept. 1992") e 2015; jogos com "14 June", "22 '
  'June", "17 August", "15 July", "2 July" sem o ano (1992-0133, 1997-0120, 1997-0132 e outros) ficaram sem data',
  'Wikipédia 2022 ({{Start date|2022|9|11}}), 2023 ({{Start date|2023|9|10}}), "2024 Chatham Cup final" ({{Start date|2024|9|7}}), '
  '1992 ("27 Sept. 1992"); RSSSF nz2015: final "[Sep 20]"; nz2022 "Final [Sep 11]" | SUGESTÃO: ler {{Start date|a|m|d}}, '
  '"Sept." e dia+mês sem ano (com o ano da edição); final de 2015 = 2015-09-20; mexer em: coleta/nzl-copa/wikipedia_cc.py (_data)',
  'https://en.wikipedia.org/wiki/2022_Chatham_Cup ; https://en.wikipedia.org/wiki/2024_Chatham_Cup_final ; '
  'https://www.rsssf.org/tablesn/nz2015.html', 'baixa')
a('D autores (cartão lido como gol)', '2023 (e 1986, 2007)', '(104 jogos de 2023)',
  'Em 2023 o gols_texto traz os jogadores com cartão amarelo como autores (ex.: 2023-0060 "di Palma, M. Hearn, R. Wilcox, Riddoch; '
  'Sivan, Krishna, Kumar, Edwards" num 3-0), e por isso 104 jogos ficaram sem autores no gols.csv (2023: 103 gols com autor de 622; '
  '2021: 546 e 2022: 539); 1986-0142 (1ª final) "Ferris" do lado do North Shore (o gol foi do Mount Maunganui); 2007 final (0-0) com '
  '"Wrathall"',
  'Wikipédia "2023 Chatham Cup": goals1 com "*di Palma {{yel|22}}" (só cartão) e "*M. Hearn {{goal|74}}, {{yel|90}}"; RSSSF nz86 '
  '1st leg "North Shore United 0-1 Mt Maunganui [Ferris 22]" | SUGESTÃO: no box com {{goal}}, só contar como autor a linha que tem '
  '{{goal}}; mexer em: coleta/nzl-copa/wikipedia_cc.py (gols(): hoje tira o {{yel}} e deixa o nome) e o montador do gols_texto',
  'https://en.wikipedia.org/wiki/2023_Chatham_Cup ; https://www.rsssf.org/tablesn/nz86.html', 'baixa')
a('C jogos (decidido fora de campo sem "awd")', '2005; 2008; 2013; 2015; 2019; 2021; 2022 (e as desclassificações)', '(~20 jogos)',
  '6 jogos com "placar dado pela federação" sem resultado_especial "awd" (2005-0095, 2008-0087, 2015-0052, 2019-0087, 2021-0075, '
  '2022-0068: os gols do placar dado contam como gols de campo); as desclassificações com placar de campo gravadas como "wo" '
  '(1979-0040/0041/0080/0081, 1982-0095, 1984-0036, 1985-0050, 1987-0040, 2002-0122, 2004-0032/0067, 2013-0111, 2014-0076, '
  '2016-0021); 2013-0021 University of Canterbury 4-1 FC Twenty 11, com os dois desclassificados, fica como vitória de campo do '
  'University (classificação: 1 vitória)',
  'Plano de coleta, "Jogos especiais / Decidido fora de campo": "resultado_especial awd. Os gols são o placar oficial; ficam vazios '
  'na derrota para os dois"; RSSSF nz2013 "both sides used unregistered players and were disqualified" | SUGESTÃO: "awd" nesses jogos '
  '(2013-0021 com gols vazios); mexer em: coleta/nzl-copa/ler_moderno.py (ramos "won N-N but fielded" e "fielded ineligible")',
  'docs/coleta/plano-de-coleta.md ; https://www.rsssf.org/tablesn/nz2013.html', 'baixa')
a('C jogos (grupo herdado nas fases nacionais)', '1971; 1979-2007', '(266 jogos)',
  '266 jogos da 4ª fase às quartas de final (1979-2007) com o grupo da última eliminatória regional da página da RSSSF (ex.: 1979-0109 '
  'North Shore United x Eden "Southern"; 1979-0126 North Shore United x Napier City Rovers "Southern"; 1986-0086 Island Bay United x '
  'Mana United "Northern"; 1971-0056 Invercargill United x Caversham "Wellington")',
  'RSSSF nz79, nz86, nz71: os títulos regionais param antes das fases nacionais | SUGESTÃO: grupo vazio fora das eliminatórias '
  'regionais (ou só quando o UNZS também dá a região); mexer em: coleta/nzl-copa/ler_moderno.py (região do jogo da RSSSF)',
  'https://www.rsssf.org/tablesn/nz79.html', 'baixa')
a('C jogos (empate sem quem passou)', '1962; 1976', 'St Kilda; Nelson Rangers; Blockhouse Bay',
  '1962-0005 St Kilda 1-1 Roslyn-Wakari e 1962-0020 Nelson Rangers 2-2 Western AFC (quartas) sem "passou nos escanteios"; '
  '1976-0145 Blockhouse Bay 2-2 Christchurch United (semifinal) sem "houve jogo repetido" e o 0-1 (1976-0143) sem "jogo repetido"',
  'Wikipédia "1962 Chatham Cup": "* Won on corners by St. Kilda" e "*Won on corners by Nelson" (nota em linha à parte do box) | '
  'SUGESTÃO: observações "o St Kilda passou nos escanteios", "o Nelson Rangers passou nos escanteios"; 1976: empate + jogo repetido; '
  'mexer em: coleta/nzl-copa/wikipedia_cc.py (ler a nota "<small>* Won on corners by ...</small>" depois do box)',
  'https://en.wikipedia.org/wiki/1962_Chatham_Cup ; https://en.wikipedia.org/wiki/1976_Chatham_Cup', 'baixa')
a('banco/site (falta recarga)', '1964-2026', '(85 jogos de 8 clubes)',
  'O banco local tem a nzl-copa inteira (98 edições, 8360 jogos), mas na versão do pacote de 16/12 (14a3c3a7): faltam as correções '
  'de 22/12 e 23/12 (85 jogos: FC Nelson 28, Courier Rangers 26, Woolston 15 = 8 do Waterside Canterbury + 7 do Woolston WMC, '
  'Christchurch City 5, Red Sox Riverside 5, Tauranga City 3, Queenstown Rovers 3; 1.582 linhas de classificação, 88 com números e '
  'o resto só a posição); no banco ainda há 9 jogos do Nelson Suburbs contra ele mesmo. A competição não está no site (dados/nzl-copa.js '
  'devolve a página inicial) nem em painel/dados/',
  'pacote atual (cb2070ad) x db/futebol.db: revisao/NZLC/pacote_banco_site.py | SUGESTÃO: recarregar a nzl-copa (teste de carga de '
  '23/12: "nzl-copa: 98 edições, 8360 jogos, 2 clubes novos -> OK"; apaga Queenstown, Tauranga City United, Waterside Canterbury, '
  'Woolston WMC) depois dos consertos acima; mexer em: futebol/carregar_pacotes.py (só rodar)',
  'https://clubeanalitico.pages.dev/dados/nzl-copa.js', 'baixa', BP)
a('E clubes (correções de 23/12)', '1964-1968; 2000-2026',
  'FC Nelson; Woolston; Christchurch City; Queenstown Rovers; Red Sox Riverside; Tauranga City',
  'Conferidas no pacote: nenhum jogo de clube contra ele mesmo; FC Nelson com 28 jogos (2011-2026), o de 2014 "FC Nelson 0-3 '
  'Richmond Athletic" (11/05/2014) como na RSSSF; Waterside Canterbury (1964-1968) e Woolston WMC (2002-2006) no Woolston; Christchurch '
  'City de 2000-2001 com o nome da nzl-1; Queenstown Rovers, Red Sox Riverside e Tauranga City com os nomes da nzl-1 e da nzl-2 (o vice '
  'de 2002 é o Tauranga City, o "Tauranga City United" da Wikipédia fr)',
  'RSSSF nz2014 l. 203 "FC Nelson 0-3 Richmond Athletic"; Wikipédia en "Cashmere Technical": "Woolston Working Men\'s Club ... formed in '
  '1951 as Waterside, before the name was changed to Woolston Working Men\'s Club in 1969"; "FC Nelson" ("Not to be confused with Nelson '
  'Suburbs") | certo',
  'https://www.rsssf.org/tablesn/nz2014.html ; https://en.wikipedia.org/wiki/Cashmere_Technical', 'baixa', CO, 'nao-e-erro')
a('A finais (divergências conferidas)', '1923; 1963; 2005; 1969', '(finais e 1969)',
  'Final de 1963 3-1 (a Wikipédia de dá 4:1); final de 2005 2-1 (a Wikipédia fr dá 5-1); 1923 Oamaru Rangers 0-7 Seacliff na semifinal '
  '(o UNZS e a RSSSF dão folga ao Seacliff); 1969 Christchurch Technical x Woolston na 2ª fase (a RSSSF põe na "Round 1")',
  '1963: RSSSF nzcuphist e Wikipédia fr 3-1 (a coleta já explica); 2005: RSSSF nzcuphist e Wikipédia de 2:1; 1923: a Wikipédia cita '
  'o jornal (ODT 27/08/1923) e diz que os registros da NZFA omitem o jogo; 1969: é o mesmo confronto (a "Round 1" de Canterbury da '
  'RSSSF tem os mesmos jogos que o "Rd 2" nacional do UNZS), não dois jogos; o problema é o W.O. gravado 2-0 (NZLC-003) | certo',
  'https://www.rsssf.org/tablesn/nzcuphist.html ; https://de.wikipedia.org/wiki/Chatham_Cup ; https://www.rsssf.org/tablesn/nz69.html',
  'baixa', CO, 'nao-e-erro')

with open(S + '/RC6/achados_NZLC.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow('id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(','))
    w.writerows(R)
print(len(R), Counter((r[8], r[10]) for r in R))
