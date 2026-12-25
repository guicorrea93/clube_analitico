"""RC6/CC12: grava SCRATCH/RC6/reconf_CC12.csv e novos_CC12.csv (notas conferidas no pacote de cfdf9236)."""
import csv
import io
import os

SCRATCH = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
F = "banco/site: falta recarga"
R = [
("BER1-001", "corrigido", f"2006/07: PHC Zebras 6º sem 'rebaixado'; rebaixados só Paget Lions e St. David's (berm07 l.15-24), por FIM_REBAIXADOS em coleta/ber-1/ler_rsssf.py; campeão e vice iguais. {F}"),
("BER1-002", "corrigido", f"1995/96 Somerset Trojans (9º) e Somerset Eagles (10º) 'rebaixado' (linha de corte, CORTE_REBAIXA); 1998/99 Devonshire Cougars (8º, REBAIXADOS_OUTRAS_FONTES, nota berm00/bermlowchamp) e Hamilton Parish (10º) 'rebaixado'; Trojans -7 fica na 1ª; obs da edição 1998/99 diz tabela parcial e ordem do 8º ao 10º desconhecida. {F}"),
("BER1-003", "corrigido", f"1997/98: 10 clubes: 1 Vasco, 2 Dandy Town, 3 Boulevard Blazers (nota berm98 l.102), os 5 que jogaram sem números com 'posição desconhecida', e Hotels International e PHC Zebras 'rebaixado' no fim (linha_sem_posicao; posições 4-10 numeradas em sequência, como na lca-1 2016, D-38/D-134); num_clubes 10. {F}"),
("BER1-004", "corrigido", f"1999/00: Southampton Rangers 8º sem 'rebaixado', obs 'não rebaixado: ficou na 1ª divisão com a saída do Vasco (berm00 l.108; berm01 l.126)'; rebaixados Boulevard Blazers e St. David's. {F}"),
("BER1-005", "corrigido", f"2010/11: 90 jogos (eram 81); os 9 do St. David's em casa entraram com placar, rodada e data da página (berm2011:51 a :174, ex. 10/10/2010 2-0 Southampton Rangers); formato 'pontos corridos'; conferência 1 tabela ok, 0 divergente. {F}"),
("BER1-006", "corrigido", f"1969/70: vice St. George's Colts (bermchamp l.113 'St George's Cricket Club'), em edicoes.csv e na classificação; a regra de clubes_ber.py aceita 'cricket club'/'cc'. {F}"),
("BER1-007", "corrigido", f"artilheiros.csv 0 -> 11 linhas em 8 edições (1974/75 Darrell e Horton 10; 1976/77 Ralph Bean e Michael Williams 14; 2002/03 Beach 20; 2003/04 Beach 17; 2005/06 Zuill 11; 2007/08 Steede 15; 2008/09 Beach 16; 2010/11 Beach e Steede 13), fonte RSSSF + Wikipédia en; conferi as 8 nas páginas e na Wikipédia (cache BER1); 1999/00, 2004/05, 2006/07 e 2024/25 fora (D-75). {F}"),
("BER1-008", "corrigido", f"2007/08: PHC 9-3-2 30 e North Village 8-5-1 29, ajuste 0, obs 'a tabela da página dá 10-2-2/7-6-1, que não fecha'; 1966/67 (Colts -2, Pembroke +2), 1970/71 (YMSC +1), 1973/74 (NV -1) e 1995/96 (Blazers +1) com obs 'os números da página não fecham com os pontos (a página não fala em punição)'; o ajuste fica nessas 4 para manter os pontos publicados (como no BRB1-016), sem chamar de punição; 1998/99 Trojans -7 segue punição. {F}"),
("BER1-009", "corrigido", f"1974/75: 34 jogos (eram 36): a linha repetida 'YMSC 1-1 1-1 PHC' saiu; os dois pares YMSC x Devonshire Cougars (berm75:42 e :47) com obs 'um dos pares é provavelmente contra o Devonshire Colts'. {F}"),
("BER1-010", "corrigido", f"1974/75 classificação com os números da página: Hotels 39-25, Trojans 43-30, YMSC 8-3-7 30-28, PHC 5-8-5 32-22, BAA 0-0-18 11-67 (CLASSIF_CORRIGE). {F}"),
("BER1-011", "corrigido", f"os 7 'drw' entraram como 'emp' com obs 'empate sem placar conhecido (a página diz só drw)': 1999/00 Southampton x St. David's (R6); 2000/01 Wolves x PHC (R3), PHC x Wolves (R10), Dev. Colts x PHC e Wolves x Cougars (R12, 18/02/2001); 2001/02 Cougars x Wolves (R3) e PHC x Dev. Colts (R8), com 'inferred'. {F}"),
("BER1-012", "corrigido", f"D-211 aplicada: sim. 1963/64: o 3º é Somerset Trojans com obs 'West End Rovers; fundiu-se com o Somerset Colts em 1964 (Somerset Cricket Club) (D-211)'; os jogos passam ao Trojans; clubes.csv sem West End Rovers (nome da fonte 'rsssf:West End Rovers:1963'); sem clube duplicado na edição. {F}"),
("BER1-013", "corrigido", f"D-212 aplicada: sim. Devonshire Recreation Club -> Devonshire Cougars: 1964/65 12º rebaixado com obs 'Devonshire Recreation Club (Devonshire Lions) nos anos 1960 (D-212)' e vice de 1978/79 com obs 'Devonshire Recreation Club na lista da RSSSF (D-212)'; clubes 34 -> 32; sem duplicado. {F}"),
("BER1-014", "corrigido", f"2019/20 rodada 18: os 5 jogos (awd 0-0) sem data (antes 22/03/2020), obs 'não jogado; 0-0 dado em 27/05/2020'. {F}"),
("BER1-015", "corrigido", f"1996/97 rodada 14: os 5 jogos sem data com 'data entre 28/02/1997 e 02/03/1997 (a página dá só o intervalo)'. {F}"),
("BER1-016", "corrigido", f"2001/02 R7 Dandy Town x Devonshire Cougars (wo): obs 'vitória do Devonshire Cougars sem placar conhecido (...); data entre 24/11/2001 e 25/11/2001 (...)'. {F}"),
("BER1-017", "corrigido", f"2013/14: rodada 13 com os 5 jogos de 31/01-02/02/2014 e rodada 18 com os 5 de 30/03/2014; rodadas 1 a 18 com 5 jogos cada. {F}"),
("BER1-018", "corrigido", f"1995/96 R14: Somerset Trojans 1-3 Somerset Eagles e Somerset Eagles 1-4 North Village com obs 'a página põe o Somerset Eagles duas vezes ... provavelmente St. George's Colts x North Village'; nenhum clube trocado. {F}"),
("BER1-019", "corrigido", f"edicoes.csv: as 7 (1965/66, 1966/67, 1967/68, 1970/71, 1973/74, 1976/77, 1998/99) com 'jogos incompletos; pontos corridos (só a tabela)' e as 22 (1968/69 ... 1994/95, 1969/70 incluída) com 'só o campeão e o vice'; nenhuma 'mata-mata'. {F}"),
("BER1-020", "corrigido", f"1990/91: obs da edição 'vice duvidoso na lista da RSSSF (\"Hamilton International (?)\")'; clubes.csv Hamilton International 'rsssf:Hamilton International:1990' (o Devonshire RC foi para Devonshire Cougars, D-212). {F}"),
("BER1-021", "corrigido", f"2020/21: classificação com fonte 'RSSSF (berm2021)' (11 clubes), tabelas_publicadas com 2020/21, conferência 1 tabela ok (46 jogos, 2 abandonados não contam: 44 esperados); continua sem campeão e vice (D-31). {F}"),
("BER1-022", "corrigido", f"gols.csv 2003-04-0016: 'Shannon Burgess', tipo penalti, sem minuto, e obs no jogo 'gol de pênalti do Shannon Burgess sem o minuto (a página: \"?pen\")'. {F}"),
("BER1-030", "corrigido", f"2001/02: Dev. Colts 1-0 St. George's Colts (R1) sem data com 'outubro de 2001 (a página dá só o mês)' e PHC 3-3 Dandy Town (R13) sem data com 'fevereiro de 2002 (a página dá só o mês)'. {F}"),
("BER1-031", "corrigido", f"notas inteiras no jogo certo e pedaços tirados dos de baixo: 1996/97 PHC x St. George's ('...deducted; later decision reversed'), 2003/04 Eagles x Hamilton Parish, 2013/14 Wolves x Southampton, 2019/20 Southampton x X'roads ('...ineligible player (Kieshon Wilson)') e Trojans x Southampton, 2021/22 (2 jogos), também 2014/15 e 2016/17; Dev. Colts x Vasco, Cougars x Blazers, PHC x Cougars, Eagles x Dandy Town, NV x Eagles, Cougars x Robin Hood e Trojans x Dev. Colts ficaram sem o pedaço. {F}"),
("BRB1-001", "corrigido", f"2001: 9 clubes da 'Final Table' (barb01 l.14-24): 1 Paradise 43, 2 Youth Milan 41 (vice), 3 Notre Dame 35 ... 9 Pinelands 7 'rebaixado' (REBAIXADOS_OUTRAS_FONTES, 'Promoted: BDF'); ajuste = pontos dos pênaltis (Paradise +2, Youth Milan +1...), conferi as contas; formato 'pontos corridos' (72/72), conferência 1 tabela ok. {F}"),
("BRB1-002", "corrigido", f"1999: Clarke's Hill (8º) e Empire (9º) 'rebaixado' (barb99 l.78 'Relegated: Mike's Trading (Clarke's Hill) and World of Nature Empire'). {F}"),
("BRB1-003", "corrigido", f"D-213 aplicada: sim. 1999: 1 Notre Dame 27, 2 Youth Milan 26 (vice), 3 Paradise 24 pelo 'Top of table' depois de 16/05 (barb99), 4º a 9º na ordem da 'Table (mid-April)' (Gall Hill 21, Pinelands 17, Benfica, Brittons Hill 12, Clarke's Hill 9, Empire 9), obs em cada linha. {F}"),
("BRB1-004", "corrigido", f"1951: 1 Spartan, 2 Notre Dame SC (vice), 3 Carlton, na ordem da 'Final Table' (goal average); o mesmo conserto pôs 1966 (Combermere 8º, College 9º) e 1967 (Everton 3º, Empire 4º) na ordem das páginas barb66/barb67 (conferido). {F}"),
("BRB1-005", "corrigido", f"1964: classificação de 10 clubes só com pontos (barb64 l.11-20): 1 Notre Dame 29, 2 Everton 28 (vice), 3 Empire 24 ... 7 Pickwick Rovers 11 'rebaixado', escolas sem marca; ressalva: edicoes.csv 1964 continua com num_clubes 0 (achado novo CC12-N01). {F}"),
("BRB1-006", "corrigido", f"2007: Haggatt Hall 9º sem 'rebaixado', obs 'não rebaixado: a página diz que foi mantido na divisão' (barb07 l.314, barb08 l.27); 2007 fica com Eden Stars; o de 2008 (10º 'Relegated') continua rebaixado. {F}"),
("BRB1-007", "corrigido", f"2019: ano_inicio 2018 (o rótulo '2019' fica); os 36 jogos de out-dez passaram de 2019 para 2018 (ex.: 2018-10-21 Porey Springs 2-2 Brittons Hill). {F}"),
("BRB1-008", "corrigido", f"2011: Sonnets 1-2 Bagatelle em 2011-03-15, Notre Dame 3-1 Ellerton em 2011-03-22 e Paradise 2-1 Brittons Hill em 2011-03-29; o texto do adiamento saiu das observações de Gall Hill x Youth Milan e Ellerton x Bagatelle. {F}"),
("BRB1-009", "corrigido", f"2018: Rendezvous 12º com pontos -5 e ajuste -12, fonte 'RSSSF (barb2018)', e em tabelas_publicadas (grupo 2, 6º, -5); obs genérica 'punição/bônus de pontos (tabela publicada)' (é punição real; a nota '12 points deducted' da página não foi copiada, o dado está certo). {F}"),
("BRB1-010", "corrigido", f"2016: Notre Dame SC 6º (21) e Brittons Hill 7º (20). {F}"),
("BRB1-011", "corrigido", f"artilheiros.csv da brb-1 vazio (saíram 2002 Ryan Lucas 4 e 2011 Armando Lashley 12, da contagem dos gols); TOPS vazio (sem 2ª fonte, D-75). {F}"),
("BRB1-012", "corrigido", f"2000 Paradise x Notre Dame (barb00:41, 30/01/2000) entrou como 'emp' com 'decidido nos pênaltis: venceu o Notre Dame'; barb99:38 Brittons Hill x Paradise, barb00:70 Brittons Hill x Gall Hill e barb00:77 Notre Dame x Paradise passaram de 'wo' a 'emp' com 'empate sem placar conhecido; decidido nos pênaltis: venceu o X'. {F}"),
("BRB1-013", "aberto", "48 dos 51 resolvidos (gols.csv 1.752 -> 1.961; own goal, 'Nome N' de 2001, 'one scorer not known' como gol sem autor, nota de 2008-0096 separada). Faltam 3, e o motivo da coleta só vale em parte: 2010-0008 Paradise 1-1 Silver Sands 'Karl Cole 51, Carlos Ward 90+2' dá para dividir pela própria página (barb2010 l.111: Karl Cole marca pelo Paradise; l.113: Carlos Ward pelo Silver Sands); 2011-0086 é awd 3-0 'originally 1-2' e os autores são do 1-2 original (Lashley 8 do Paradise; Odle 10, 18 do Gall Hill): o ';' está certo e ficar sem gols é aceitável; 2003-0009 tem a nota do abandono no gols_texto e não na observação ('abd at 2-1 in 84' after Rondell Pollard (BDF) collapsed and died'). no ar: não"),
("BRB1-014", "corrigido", f"os 12 jogos com '?' (1999: 5, inclusive o Britton's Hill x Paradise 'emp'; 2000: 4; 2003: 1; 2004: 2) sem data com 'data provável dd/mm/aaaa (a página põe \"?\")'; os 2 de 2024 com 'data entre 22/02/2024 e 12/03/2024'. {F}"),
("BRB1-015", "corrigido", f"2000 Paradise x Spooners Hill: 'awd' -> 'wo', obs 'W.O.: vitória do Paradise (Barbados) (...); Spooners Hill dns'. {F}"),
("BRB1-016", "corrigido", f"1966 Weymouth Wales -1, Beverley Hills +1, Notre Dame -4; 2003 Ivy Rovers -1; 2005 Oxley United -1: obs 'os números da página não fecham com os pontos (a página não fala em punição)'. {F}"),
("BRB1-017", "corrigido", f"2004: os 58 jogos de '[Apr 15]' ao fim sem rodada (rodadas 1-4 com 6 jogos cada); 2000 os 2 adiados de maio (barb00:106, :107) e 2003 a disputa do 3º (barb03:200) sem rodada. {F}"),
("BRB1-018", "corrigido", f"1961, 1964, 1966, 1967 (e 1998) 'jogos incompletos; pontos corridos (só a tabela)'; fases.csv 2019 Final 'melhor_de_3' (era 'ida_volta'). {F}"),
("BRB1-019", "corrigido", f"EXPLICACOES['2019'] diz que a tabela do começo é anterior ao jogo de 07/05/2019; as 2 tabelas intermediárias em TABELAS_FORA; conferência 2019: 3 tabelas ok, 0 divergentes (eram 2). {F}"),
("BRB1-020", "corrigido", f"2018-05-20 Silver Sands 1-6 Weymouth Wales (era Weymouth 6-1 Silver Sands), obs 'mando trocado pelo ogol (...)'. {F}"),
("BRB1-021", "corrigido", f"2020: classificação com fonte 'RSSSF (barb2020)' e tabelas_publicadas com 2020 (12 clubes); conferência 1 tabela ok; sem campeão (D-31). {F}"),
("BRB1-022", "aberto", "a coleta deixou aberto por falta de fonte, e o motivo é verdadeiro: barb03 só diz 'Promoted: Beverley Hills and Eden Stars'; 3ª fonte por 10 min: busca web sem resultado, Wikipédia en Brittons Hill FC não fala de 2003/2004, national-football-teams (2003) devolveu 429; o pacote não marca pela ausência (certo). no ar: não"),
("BRB1-023", "corrigido", f"2004: os 7 'Inferred Results' (barb04:106-112) com obs 'resultado deduzido pela página (\"Inferred Results\"); data entre 10/04 e 02/05/2004 e mando desconhecidos' e, nos 2, 'adversário em dúvida (...): Ellerton ou Eden Stars'. {F}"),
]

raw = open(os.path.join(SCRATCH, "abertos_CC12.csv"), "rb").read()
try:
    txt = raw.decode("utf-8")
except UnicodeDecodeError:
    txt = raw.decode("cp1252")
ent = [r["id"] for r in csv.DictReader(io.StringIO(txt))]
ids = [r[0] for r in R]
assert sorted(ent) == sorted(ids), set(ent) ^ set(ids)
with open(os.path.join(SCRATCH, "reconf_CC12.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    for i in ent:
        w.writerow(next(r for r in R if r[0] == i))

N = [
("CC12-N01", "brb-1", "A num_clubes", "1964", "",
 "pacote: edicoes.csv 1964 com num_clubes 0 e 10 clubes na classificação (entraram pelo BRB1-005); em 78959d9d era 0 com 1 linha. É a única edição das duas ligas com num_clubes diferente da classificação",
 "barb64 l.11-20 dá 10 clubes (Notre Dame ... Lodge School) | SUGESTÃO: num_clubes 10 na edição 1964; fonte: https://www.rsssf.org/tablesb/barb64.html ; mexer em: coleta/brb-1/importar.py (num_clubes das edições com tabela só de pontos, tabela_so_pontos) ou coleta/brb-1/edicoes.py",
 "https://www.rsssf.org/tablesb/barb64.html", "baixa", "coleta-concacaf", "aberto"),
("CC12-N02", "ber-1", "C observação", "2020/21", "PHC Zebras; North Village Community Club",
 "pacote: 2020-21-0046 (05/12/2020) PHC Zebras 3-1 North Village Community Club com observacao 'not played' (já estava em 78959d9d)",
 "berm2021 l.124-127: 'PHC Zebras 3-1 North Village Rams' e, na linha de baixo, '[not played]', que é o cabeçalho dos jogos seguintes sem placar (Saint George's Colts - Somerset Eagles, X'roads Warriors - Robin Hood): o 3-1 foi jogado e conta na tabela | SUGESTÃO: tirar 'not played' da observação desse jogo (colchete sozinho antes de jogos sem placar não é nota do jogo de cima); fonte: https://www.rsssf.org/tablesb/berm2021.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (nota em linha sozinha) ou coleta/ber-1/explicacoes.py",
 "https://www.rsssf.org/tablesb/berm2021.html", "baixa", "coleta-concacaf", "aberto"),
]
with open(os.path.join(SCRATCH, "novos_CC12.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                "gravidade", "quem_corrige", "situacao"])
    w.writerows(N)
print(len(R), "ids;", len(N), "novos")
