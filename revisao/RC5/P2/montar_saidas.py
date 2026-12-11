"""Monta SCRATCH/RC5/reconf_P2.csv e novos_P2.csv (reconferência dos abertos do agente 1, grupo P2, 11/12/2026)."""
import csv, os, sys

SCR = r'C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC5'
C, A = 'corrigido', 'aberto'
R = {
    'UY-021': (C, "Deportivo Colonia e Independencia agora sem escudo (lista ERRADOS; antes 'D. Italiano' e monograma FC); no ar: não"),
    'UY-022': (A, "River Plate de Montevideo e River Plate FC ganharam escudo; uru-1 ainda 50 de 84 sem escudo (Huracán Buceo, Paysandú Bella Vista, Frontera Rivera, Miramar...); no ar: sim"),
    'UY-025': (C, "jv-info: '12.359 jogos das 81 edições com jogos; as 45 edições só com a tabela final não entram' (tela História/Jogos); gl-info idem; col-1, par-1, per-1 também; no ar: não"),
    'UY-027': (C, "eixo da Corrida agora 1900, 1910, 1920, 1931, 1940... (marca na 1ª edição da década; não pula mais 1930); no ar: não"),
    'AR-035': (A, "arg-1 97 de 172 sem escudo (eram 103): entraram Belgrano Athletic, Lomas Athletic, Sportivo Dock Sud, Porteño...; faltam San Martín de Mendoza, Kimberley, Juventud Antoniana, Altos Hornos Zapla, Cipolletti...; no ar: sim"),
    'AR-041': (A, "selos ok (River '1975 M', '1975 N', Boca '16/17'), mas EDS.nome segue 'Argentino' em 2016, 2016/17 e 2018/19 (banco: 'Superliga Argentina 2018/19'): seletor sem o nome da época; no ar: sim"),
    'ES-011': (A, "notas no ar em 1979/80, 2003/04 e 2014/15 ('Punições: Almería -3 pontos.'), mas 1986/87 sai cortada '...Cádiz 1-1 Osasuna (28/06.' (nota_da_edicao tira o trecho com 'RSSSF' e perde 'caiu o Racing'); 1994/95 sem nota e Elche 2014/15 sem texto (não estão no banco); no ar: sim"),
    'ES-012': (C, "CD Málaga e AD Almería agora sem escudo (D-34; antes os do Málaga CF e da UD Almería); o da época do BDFutbol não entrou (recusa download); no ar: não"),
    'ES-013': (A, "painel pronto (D-03, campo ep), mas nenhuma edição das 100 competições tem 'ep' e o clubes.csv do esp-1 e do aut-1 não tem 'epoca:': 1939/40 segue 'Atlético de Madrid'; depende da coleta-europa; no ar: sim"),
    'ES-014': (C, "cartões 'de 1928/29 a 2025/26'; Curiosidades de campeões usam tDoAno() e 't' (ex. melhor campanha '2011/12'); eixos e aba Jogos seguem com ano de início, como aceito; no ar: não"),
    'EN-009': (A, "Participantes 1987/88: Chelsea, Watford e Oxford United 'já estava = —' e Portsmouth '— —' em 'No ano seguinte'; Derby e Portsmouth com '—' em 'Chegou': nem '↓ caiu' nem '↑ subiu'; no ar: sim"),
    'EN-010': (C, "EDS.nota: 1890/91 'Punições: Sunderland -2 pontos.', 1990/91 Arsenal -2/Man Utd -1, 1996/97, 2009/10, 2023/24 Everton -8/Forest -4; pontos com '(−N)'; no ar: não"),
    'EN-013': (C, "CSS .cu-jogo,.cu-um{flex-wrap:wrap} e .cu-escudos{flex-wrap:wrap} no index.html; no ar: não"),
    'IT-011': (A, "D-21 feito: 1945/46 com 0 estreantes, Pescara e Siena '—', curiosidade 'volta' agora Monza; mas Participantes mostra Palermo FC '9ª', Salernitana '4ª' e Ancona '5ª' (não contam; o agente 1 disse '—'); no ar: sim"),
    'IT-013': (C, "2005/06: Milan '58 (−30)', Fiorentina '44 (−30)', Lazio '32 (−30)' e nota 'Punições: ...'; falta só a frase da Juventus (20ª, 91 pts), que não está no pacote (P2-N03); no ar: não"),
    'CO-023': (C, "Huracán de Medellín agora sem escudo (ERRADOS); no ar: não"),
    'CO-024': (A, "os 8 clubes (Atlético Manizales, Centauros, Deportivo Barranquilla, Samarios, Leones, Libertad, Oro Negro, Unicosta) seguem sem escudo; no ar: sim"),
    'PY-016': (A, "Presidente Hayes ganhou escudo; seguem sem Sport Colombia, Colegiales, Cerro Corá, Atlántida e outros (21 de 49); 12 de Octubre com a mesma imagem (círculo azul); no ar: sim"),
    'PY-017': (A, "banco: 'Olimpia' (Paraguai, 5328) e 'Olímpia' (Brasil, 2072); D-25 e (Olímpia-SP) não aplicada: espera o pacote da coleta Brasil (aviso 6); no ar: sim"),
    'PY-023': (C, "1917: Olimpia 23 pts com '—' em J/V/E/D, Libertad '—'; 1991 Resumo só com Artilheiro (sem 'melhor ataque 0 gols'); no ar: não"),
    'PY-024': (C, "Olimpia '106ª' em 2025 Apertura (era 111ª; contagem por temporada) e aviso 'Algumas edições anteriores têm só parte da tabela...' na tela; no ar: não"),
    'EC-018': (A, "Everest ganhou escudo; 35 de 63 sem escudo (Espoli, Filanbanco, Valdez SC, Patria, Manta Sport, Deportivo Quevedo...); no ar: sim"),
    'EC-019': (C, "Participantes 2025: Barcelona de Guayaquil e Emelec '66ª' (era 67ª); no ar: não"),
    'PE-020': (A, "entraram Atlético Chalaco, Unión Huaral, Defensor Lima, Centro Iqueño, Lima Cricket; 121 de 161 sem escudo, entre eles campeões Mariscal Sucre, Sport Progreso, Deportivo San Agustín; no ar: sim"),
    'CH-026': (A, "Carlos Walker, Deportivo Alemán, Ferroviarios, Iberia e Santiago FC seguem sem escudo (e Green Cross perdeu o seu pela D-34); no ar: sim"),
    'ARGCOPA-002': (A, "pódio de 1970 agora só com a nota 'Sem campeão: inacabada...' (sem degraus); mas 'Como foi a disputa' segue 'Final · mata-mata · jogo único · 1 jogo' e Destaques 'Vélez Sarsfield · 1º colocado'; no ar: sim"),
    'CHICOPA-006': (A, "Copa Chile > Pontuação histórica segue com 'pontos das vitórias (3)', 'pontos perdidos', botões Corrida/Aproveitamento (Colo Colo 679 pontos); nada mudou nas 7 copas; no ar: sim"),
    'NZL1-005': (A, "entraram Central United, North Shore United, Waitakere City, AS Arue; nzl-1 52/99, ncl-1 41/63, sol-1 31/62, van-1 46/68 sem escudo (Mount Wellington, Gaïtcha FC, Central Realas...); no ar: sim"),
    'SAM1-004': (C, "Central United (Samoa) sem escudo; Moaula United com o escudo próprio (Wikipédia en, 'MOAULA FC'), sem o galo do Tottenham; no ar: não"),
    'SOL1-001': (A, "Kula (PNG) e Kula FC (Ilhas Salomão) ainda com a mesma imagem 'Kula FC'; agente 1 deixou aberto (sem fonte); no ar: sim"),
    'VAN1-001': (A, "Spirit 11 agora sem escudo; Uripiv e Torba United seguem com imagens tipo bandeira (agente 1 manteve); no ar: sim"),
    'BOL1-011': (A, "Chaco Petrolero ganhou escudo; 42 de 70 sem, entre eles campeões Municipal de La Paz, Litoral de La Paz, Universitario de La Paz, 31 de Octubre; no ar: sim"),
    'VEN1-008': (A, "entraram Unión SC, Unión Atlético Maracaibo, Atlético San Cristóbal; 73 de 108 sem escudo (Deportivo Galicia, Deportivo Portugués, CS Marítimo, Dos Caminos...); no ar: sim"),
    'TUR1-010': (C, "Eskişehirspor com o escudo próprio ('ES' 1965); Adalet e Şekerspor sem escudo (D-34); no ar: não"),
    'GRE1-008': (A, "AO Kerkyra com escudo próprio (1968), Pierikos e Fostiras entraram; seguem sem Panegialios, Korinthos, Vyzas Megara, EPA Larnaca (13 de 69); no ar: sim"),
    'CYP1-006': (A, "Pezoporikos Larnaca e Çetinkaya entraram; EPA Larnaca (3 títulos), APOP Paphos, Evagoras, AYMA, ASIL seguem sem (8 de 46); no ar: sim"),
    'NOR1-007': (C, "1987: nota 'Empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor.' no Pódio do Resumo; no ar: não"),
    'NOR1-008': (A, "Sandefjord BK com escudo da época (27-2 S-B 1917); Fram Larvik e Freidig entraram; 74 de 128 sem (Sparta Sarpsborg, Asker, Årstad...); no ar: sim"),
    'DEN1-005': (A, "KB entrou; 40 de 75 sem escudo (B 1913, Randers Freja, Skovshoved, Østerbro BK, Brønshøj...); no ar: sim"),
    'SUI1-009': (A, "Étoile-Sporting entrou; 22 de 66 sem (Old Boys, Brühl, Anglo-American, campeões); e a nota 1995/96 agora no ar diz 'Punições: Grasshopper +22 pontos...' (pontos de partida); no ar: sim"),
    'AUT1-008': (A, "Nicholson=FC Wien e Ostbahn=Reichsbahn mantidos pela D-34; Libertas Viena sem escudo: ogol 404, zerozero só a imagem genérica, de.wiki 'FC Libertas Wien' sem imagem; FC Ostmark sem; nomes da época (D-03) sem 'ep'; no ar: sim"),
    'NED1-002': (C, "2019/20 sem vice/3º no ED, Pódio só com a nota 'Sem campeão...'; AZ sem vice de 2019/20 (1892/93 e 1896/97 têm campeão pela D-40); resta o cartão 'Vantagem do campeão: Ajax' (P2-N04); no ar: não"),
    'NED1-007': (A, "39 de 93 sem escudo, igual a antes da recarga: HVV Den Haag (10 títulos), RAP, Koninklijke HFC, HBS, Be Quick...; no ar: sim"),
    'SCO1-006': (A, "ED 1890/91 sem vice e sem 3º (Pódio por clube ok), mas o Pódio do Resumo ainda põe Celtic no degrau '2º' e Cambuslang no '3º' (print sco006_resumo.png); falta 3º = Celtic; no ar: sim"),
    'SCO1-008': (C, "Port Glasgow Athletic sem escudo (D-34); Clydebank (1914) e Cowlairs com a bolinha, como a sugestão aceita; no ar: não"),
    'BEL1-003': (C, "2023/24 com a coluna Pts oficial: Club Brugge '50 (−25)', Union '49 (−35)' (print bel003_class.png); no ar: não"),
    'BEL1-007': (C, "notas no ar: 2019/20 (Club Brugge declarado campeão), 2002/03 Lommel, 2009/10 Mouscron; sco-1 1890/91 e 2019/20, ned-1 1914/15 e 1939/40 também; 2016/17 só tem a punição (o jogo parado não está no banco); no ar: não"),
    'BEL1-008': (A, "20 de 81 sem escudo (Racing Club de Bruxelles 6 títulos, Racing Gent, Léopold Club, Lyra...), e RAA Louviéroise perdeu o seu (D-34); no ar: sim"),
    'TCH1-003': (A, "Slovan Bratislava entrou; 47 de 66 sem (Spartak Trnava 5 títulos, Inter Bratislava, Tatran Prešov...); no ar: sim"),
    'POL1-005': (C, "1951: Pódio só com o Ruch 1º e a nota 'O título polonês foi para o vencedor da Copa da Polônia de 1950/51...'; vice vazio (D-EUC-05); no ar: não"),
    'HON1-007': (A, "Hispano entrou; 33 de 54 sem (Broncos, Real Maya, Atlético Indio, Atlético Olanchano...); no ar: sim"),
    'CRC1-015': (A, "Santos de Guápiles, Orión, Ramonense, Brujas entraram; 33 de 57 sem (Gimnástica Española, La Libertad, Municipal Puntarenas, Limonense...); no ar: sim"),
    'GUA1-010': (A, "Tipografía Nacional, Juventud Retalteca, Jalapa entraram; 35 de 68 sem (Escuintla, Galcasa, IRCA, Tally Juca...); no ar: sim"),
    'SLV1-011': (A, "Once Municipal e Vista Hermosa entraram; 43 de 73 sem (Juventud Olímpica, ADET, Sonsonate FC...); no ar: sim"),
    'COD1-006': (C, "ED sem vice nas 6 edições (ang 2019/20, cod 1969, 1970, 2022/23, sdn 2022/23, mli 2017); Pódio da Girabola 2019/20 só com a nota (print cod006_ang.png); no ar: não"),
    'MLI1-001': (C, "mli-1 com 57 edições; 1990/91 no seletor com 'Sem campeão: anulado (golpe de Estado de março de 1991)...'; no ar: não"),
    'EGY1-004': (C, "Pódio por clube: Al-Ahly 12 vices (era 13), Zamalek sem 89/90 e 12/13, Tersana sem o 3º de 89/90 (print egy004_podio.png); tun-1 1951/52 sem vice; no ar: não"),
    'EGY1-006': (C, "egy-1 73 edições (1954/55, 1971/72, 1973/74 com a nota) e mar-1 110 (1942/43); no ar: não"),
    'EGY1-009': (A, "os 10 clubes (Al-Ittihad de Suez, Al-Nasr Lel Taadin, Assiut Cement...) seguem sem escudo; no ar: sim"),
    'MAR1-008': (A, "entraram US Marocaine, Stade Marocain, RS Settat, Olympique de Casablanca, US Fès, EJS Casablanca (estrela genérica, P2-N01); 59 de 99 sem (USA Casablanca, Olympique Marocain, SA Marrakech...); no ar: sim"),
    'ALG1-006': (A, "Hamra Annaba entrou; 24 de 81 sem (OM Saint-Eugène, SCM Oran, RCG Oran, DNC Alger...); no ar: sim"),
    'TUN1-004': (A, "Sfax Railways e US Tunisienne entraram; Racing Club de Tunis com estrela vermelha genérica (P2-N01); 40 de 73 sem (Stade Gaulois, Italia de Tunis, Sporting Club de Tunis...); no ar: sim"),
    'GHA1-002': (C, "gha 2018, 2019/20 e nga 2018, 2019/20 com sc e ED sem vice/3º; nga 1995 e 1998 têm campeão no banco; no ar: não"),
    'RSA1-010': (A, "Manning Rangers, Oryx Douala, Eleven Wise, BCC Lions, Stationery Stores, Mighty Jets entraram; seguem sem Durban Bush Bucks, Lusitano, Julius Berger, Leventis, Racca Rovers, Udoji, Real Republicans, Diamant Yaoundé, Léopard Douala; no ar: sim"),
    'USA1-015': (A, "entraram 16 (Cosmos, Rowdies, Sting, Mutiny, Fusion, Bethlehem Steel...); 88 de 135 sem, entre eles Fall River Marksmen (campeão ASL), J&P Coats, Toronto Blizzard; no ar: sim"),
    'MEX1-009': (A, "entraram Real Club España, Marte, Zacatepec, Toros Neza, Reforma AC, Germania FV, Indios; 57 de 92 sem (Asturias, Oro, Club México, Tampico, Atlético Celaya...); no ar: sim"),
    'JAM1-010': (C, "jam-1 52, cuw-1 96, tri-1 113 e sur-1 89 edições no painel, iguais ao banco, com 'Sem campeão: ...'; no ar: não"),
}

ids = [r['id'] for r in csv.DictReader(open(os.path.join(SCR, 'abertos_P2.csv'), encoding='utf-8'))]
assert set(ids) == set(R), (set(ids) ^ set(R))
with open(os.path.join(SCR, 'reconf_P2.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'situacao_nova', 'nota'])
    for i in ids:
        w.writerow([i, *R[i]])

NOVOS = [
    ['P2-N01', 'tun-1; mar-1', 'E escudo genérico', '—', 'Racing Club de Tunis; EJS Casablanca',
     "Racing Club de Tunis com uma estrela vermelha lisa e EJS Casablanca com uma estrela amarela lisa (entraram na recarga de 10/12, lista PAGINAS 'campeões sem escudo')",
     "As duas imagens são ícones genéricos do Commons ('Red_star.svg' e 'Star*.svg') que a Wikipédia fr usa no campo logo da infobox, não escudos dos clubes (API pageimages de fr:Racing Club de Tunis e fr:Étoile jeunesse sportive de Casablanca (football)) | SUGESTÃO: tirar os dois (bolinha de cor) e pôr em ERRADOS até achar o escudo; fonte: https://fr.wikipedia.org/w/index.php?title=Racing_Club_de_Tunis&action=raw (logo = Red star.svg); mexer em: baixar_escudos.py (PAGINAS 'Racing Club de Tunis' e 'EJS Casablanca'; ERRADOS) e data/escudos/",
     'https://fr.wikipedia.org/wiki/Racing_Club_de_Tunis; https://fr.wikipedia.org/wiki/%C3%89toile_jeunesse_sportive_de_Casablanca_(football)',
     'baixa', 'banco-painel', 'aberto'],
    ['P2-N02', 'esp-1; sui-1; ven-copa (e bra-al-1, bra-am-1, bra-go-1, bra-mt-1, bra-pa-1, bra-sc-1, bra-sp-2)', 'F nota da edição cortada', 'esp-1 1986/87; sui-1 1902/03, 1904/05; ven-copa 1971', '',
     "Notas cortadas no meio pela regra nova (nota_da_edicao): esp-1 1986/87 termina em '...Cádiz 1-1 Osasuna (28/06.' (some o resto e 'caiu o Racing'); sui-1 1902/03 '...(empatados no grupo final; o jogo entre eles não foi disputado.' e 1904/05 '(empatados com 1 ponto no grupo final.' com parêntese aberto; ven-copa 1971 só 'D-57 c, 04/12/2026).' (id de decisão da revisão no site). 13 notas com parêntese desbalanceado no painel, 9 do Brasil (bra-al-1 1953 'D-07).', bra-go-1 1958 'BRAGO1-003).', bra-mt-1 1976 'Achado BRMT1-009 da revisão de 03/12).')",
     "banco (edicao.observacao) tem o texto inteiro: esp-1 1986/87 '...Cádiz 1-1 Osasuna (28/06; Cádiz 4-3 nos pênaltis) e Osasuna 2-0 Racing (30/06). Osasuna 3 pontos, Cádiz 2, Racing 1: caiu o Racing (cadizcf.com, racinguismo.com, RSSSF)'. A função parte a observação em ';' e descarta o pedaço inteiro que cita fonte (FONTE_NA_NOTA), mesmo quando o ';' está dentro de parênteses e o pedaço tem o fato | SUGESTÃO: tirar só o parêntese ou a frase que cita a fonte (ex. '(cadizcf.com, racinguismo.com, RSSSF)', '; RSSSF zwit1903'), sem partir dentro de parênteses; tirar também ids da revisão (D-xx, BRAGO1-003, 'achado ... da revisão'); conferir com projeto/revisao/RC5/P2/notas_cortadas.py (0 notas com parêntese desbalanceado); fonte: db/futebol.db edicao.observacao; mexer em: gerar_dashboard_v2.py nota_da_edicao() e FONTE_NA_NOTA",
     'projeto/revisao/RC5/P2/notas_cortadas.txt; https://clubeanalitico.pages.dev/?c=esp-1#campeonato/resumo/1986%2F87',
     'media', 'banco-painel', 'aberto'],
    ['P2-N03', 'ita-1', 'A observação da edição', '2005/06', 'Juventus',
     "Classificação 2005/06: Juventus em 20º com 91 pontos (27V 10E 1D) sem nenhuma explicação; a nota só fala das punições de Milan, Fiorentina e Lazio",
     "pacote ita-1 edicoes.csv 2005/06: observacao 'punições: Milan -30 pontos; Fiorentina -30 pontos; Lazio -30 pontos' (nada da Juventus); Wikipédia it: Juventus rebaixada ao último lugar pelo Calciopoli e o título dado à Inter | SUGESTÃO: observação 2005/06 + 'Juventus rebaixada ao último lugar (Calciopoli); título dado à Inter'; fonte: https://it.wikipedia.org/wiki/Serie_A_2005-2006 ; mexer em: coleta/ita-1/importar.py (observação da edição)",
     'https://it.wikipedia.org/wiki/Serie_A_2005-2006', 'baixa', 'coleta-europa', 'aberto'],
    ['P2-N04', 'ita-1; fra-1; gdr-1; ned-1', 'F cartão Vantagem do campeão em edição sem campeão', 'ita-1 2004/05; fra-1 1992/93; gdr-1 1955; ned-1 2019/20', 'Juventus; Olympique de Marseille; Erzgebirge Aue; Ajax',
     "Resumo das edições sem campeão (sc=1) mostra o cartão 'Vantagem do campeão' com o 1º da tabela: ned-1 2019/20 '0 pontos à frente Ajax 56 × 56 AZ Alkmaar'; o mesmo em ita-1 2004/05 (Juventus, título cassado), fra-1 1992/93 (Marseille, título cassado) e gdr-1 1955",
     "index.html: 'if (e.cor) cards.push(cartao('Vantagem do campeão', um(t[0][0], ...)' não olha e.sc; edição sem campeão não tem campeão para ter vantagem (D-31) | SUGESTÃO: só mostrar o cartão quando há campeão e ele é o 1º da tabela (!e.sc && !e.of); conferir com projeto/revisao/RC5/P2/vantagem_sem_campeao.py (lista vazia); fonte: painel/dados/<slug>.js (EDS sc, cor); mexer em: gerar_dashboard_v2.py (JS do Resumo, cartão 'Vantagem do campeão')",
     'https://clubeanalitico.pages.dev/?c=ned-1#campeonato/resumo/2019%2F20; projeto/revisao/RC5/P2/vantagem_sem_campeao.txt',
     'media', 'banco-painel', 'aberto'],
    ['P2-N05', 'den-1', 'E escudo do sucessor', '2000/01', 'Haderslev FK',
     "Haderslev FK (clube separado no banco, 2000/01) com o escudo do SønderjyskE ('SØNDERJYSKE ELITESPORT'), que entrou pelo --ogol na recarga de 10/12",
     "O banco tem Haderslev FK (2000/01) e SønderjyskE (2005/06 em diante) como clubes separados (D-64 c, DEN1-006; B 1901, Horsens fS e Helsingør IF, também separados, estão sem escudo); o ogol usa o escudo atual do sucessor para o Haderslev (data/escudos/ogol_auto.json: 5889_imgbank). D-34: clube separado fica sem o escudo do sucessor | SUGESTÃO: Haderslev FK sem escudo (ou o da época, se houver); fonte: data/escudos/ogol_auto.json; mexer em: baixar_escudos.py (ERRADOS 'Haderslev FK') e data/escudos/",
     'data/escudos/ogol_auto.json; SCRATCH/RC5/P2/folha2.png', 'baixa', 'banco-painel', 'aberto'],
]
with open(os.path.join(SCR, 'novos_P2.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao'])
    w.writerows(NOVOS)
from collections import Counter
print(len(ids), Counter(R[i][0] for i in ids), 'novos', len(NOVOS))
