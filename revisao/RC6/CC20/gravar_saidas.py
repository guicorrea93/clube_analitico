"""RC6 / CC20: grava SCRATCH/RC6/reconf_CC20.csv e SCRATCH/RC6/novos_CC20.csv.
Uso: python revisao/RC6/CC20/gravar_saidas.py"""
import csv

S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
R = [
    ("BRB1-022", "aberto",
     "RECONF 02/01 (CC20): pacote igual ao de e0e2d069 (430c1fe4): 2003 sem rebaixado (11 Brittons Hill 2-3-5 9 pts e "
     "12 Benfica 1-0-9 3 pts, sem marca); a coleta deixou aberto por falta de fonte e o motivo é verdadeiro: barb03 só diz "
     "'Promoted: Beverley Hills and Eden Stars'; 3ª busca (web, 02/01): nada novo (o national-football-teams põe os dois na "
     "First Division em 2003 e em 2004, o que não bate com a RSSSF de 2003, onde jogam a Premier: não serve de prova). "
     "Depois de três buscas sem fonte, recomendo a coleta fechar por falta de prova (D-266, 'sem-prova'), com o motivo e as "
     "fontes tentadas escritos; no ar: não"),
    ("BLZ1-007", "aberto",
     "RECONF 02/01 (CC20): pacote igual ao de e0e2d069: fica o mando da RSSSF (09/10/2016 Freedom Fighters 0-2 FC Belize, "
     "04/12/2016 FC Belize 6-1 Freedom Fighters, 08/02/2017 Police United 0-0 Belmopan Bandits, 18/03/2017 Belmopan 1-1 "
     "Police), com a obs 'a Wikipédia en dá o mando dos dois jogos do par trocado ... (sem 3ª fonte; BLZ1-007)'; motivo "
     "verdadeiro (falta 3ª fonte): a busca de 02/01 só acha a mesma Wikipédia en (artilheiros: 6-1 '(A)' em 04/12/2016) e o "
     "Soccerway (rodada 18, 04/12/2016, 6-1) sem o mando legível; recomendo fechar por falta de prova (D-266); no ar: não"),
    ("BLZ1-009", "aberto",
     "RECONF 02/01 (CC20): pacote igual: 1991 Nizhee Corozal x Cemcol Milpros e 1991/92 Nizhee Corozal x Kulture Yabra "
     "(só o campeão), a dúvida só nas EXPLICACOES; motivo verdadeiro (falta 3ª fonte para a final de 1991/92): o que achei "
     "de novo em 02/01 é a Wikipédia en do Kulture Yabra ('first BPFL National Championship final during the 1991-92 "
     "season, second place behind La Victoria'), que confirma a final de 1991/92 mas é da mesma família da en do BPFL e não "
     "diz se 1991 e 1991/92 são dois títulos; o Amandala confirma só 1991; recomendo fechar por falta de prova (D-266), "
     "as duas edições ficam; no ar: não"),
    ("RC5-227", "corrigido",
     "RECONF 02/01 (CC20): os 26 vit_m/vit_v do achado têm a nota da página na observação ('vitória do X sem placar "
     "conhecido (a página diz só quem venceu, com a nota \"[0-1?]\")'): sur-1 2005/06 os 9 (ex.: Boma Star x Inter "
     "Moengotapoe '[0-1?]', FCS Nacional x Transvaal '[2-0 or 3-1?]', Leo Victor x Boma Star '[inferred; reported 2-3]'); "
     "cub-1 2000/01 '[4-0?]', '[1-0?]', '[by 1 goal]', '[CHA did not score; by at least 2 goals]', 2001/02 '[0-1?]' e "
     "'[later]', 2002/03 '[Villa Clara scored at least 3 goals]' e 11/01/2003 Sancti Spíritus x Provincia de La Habana "
     "'[awarded 3-0?]' (segue vit_m, sem gols); atg-1 2003/04 '[Police scored 1 goal but lost]', 2005/06 '[by 2 goals]' x3 "
     "e '[by 4 goals?]'; vin-1 2018/19 '[0-1 or 0-2]', '[2-1?]', '[2-4?]'. Nas 41: 79 com a nota (75 + os 4 do RC5-231), "
     "79 de 79 achados na linha da página (revisao/RC6/CC20/notas_pagina.py; a nota de 2 linhas da dma-1 2011/12 "
     "inteira); nenhum com gols; vit_m/vit_v 430 -> 434; banco/site: falta recarga"),
    ("RC5-228", "corrigido",
     "RECONF 02/01 (CC20): vin-1 2017 Bequia United x Pride and Joy (stvin2017:68) e Volcanoes x Pride and Joy (:111): "
     "'jogado antes de 18/04/2017 (a página: \"[before Apr 18; inferred from standings for Apr 19]\")'; nas 41 só esses 2 "
     "com 'antes de'; os 3 'jogado até' da bah-1 ('[until Feb 9]') seguem 'até'; banco/site: falta recarga"),
    ("RC5-231", "corrigido",
     "RECONF 02/01 (CC20): os 4 viraram vit_m/vit_v sem gols, com a nota: blz-1 1998/99 Juventus x Acros vit_m '(4-1?)' "
     "(belize99:179), Kulture Yabra x San Pedro Dolphins vit_v '(0-4?)' (:180; o 'La Victoria' da página de 1998/99 é o "
     "San Pedro Dolphins, como na rodada 14), Verdes FC x Sagitún vit_v '(1-4?)' (:182); glp-1 2002/03 Red Star x Siroco "
     "vit_m '(1-0 or 2-0)' (guad03:187); W.O. 98 -> 94 nas 41; banco/site: falta recarga"),
]

D247 = "coleta/comum-concacaf/classificacao_comum.py (d02, ~l.773: pontos por jogo)"
N = [
    ("CC20-N01", "glp-1; mtq-1", "C jogos (D-280 não feita)", "1996/97", "liga conjunta das Antilhas",
     "pacote (430c1fe4, igual a e0e2d069, no ar): glp-1 1996/97 com 83 jogos (Fase única, todos rsssf:martinguad97) e "
     "classificação de 6 clubes (Etoile de Morne-à-l'Eau campeão, Red Star vice, Arsenal, Siroco, Racing Club, CS "
     "Bouillante); mtq-1 1996/97 com 107 jogos, 83 com o MESMO fonte_id dos da glp-1",
     "Decisão do Guilherme D-280 (30/12, depois do 430c1fe4; recado 'Agente CONCACAF (30/12)'): os 83 jogos da liga "
     "conjunta ficam só na mtq-1; na glp-1 a edição 1996/97 fica só com o campeão da ilha, sem jogos, com a nota. Hoje os "
     "83 jogos contam duas vezes | SUGESTÃO: glp-1 1996/97 sem partidas, classificação só com o campeão (Etoile de "
     "Morne-à-l'Eau), formato 'só o campeão', nota 'a liga de 1996/97 foi conjunta com a Martinica; os jogos estão na "
     "mtq-1 (D-280)'; mtq-1 como está; fonte: https://www.rsssf.org/tablesm/martinguad97.html ; mexer em: "
     "coleta/glp-1/importar.py e coleta/glp-1/edicoes.py",
     "https://www.rsssf.org/tablesm/martinguad97.html", "alta", "coleta-concacaf", "aberto"),
    ("CC20-N02", "crc-1", "A 3º (regressão; D-247 fora do caso)", "2025 Clausura", "Saprissa; Puntarenas FC",
     "pacote: 3º Puntarenas FC (24 j, 42 pts), 4º Saprissa (26 j, 43 pts); no site (e0e2d069) 3º Saprissa",
     "O d02 de 430c1fe4 pôs os dois como eliminados na mesma fase ('Fase final') e ordenou por pontos por jogo. Mas o "
     "Saprissa chegou mais longe: eliminou o Herediano (4-0 em 11/05 e 0-2 em 14/05/2025) e perdeu a final da fase final "
     "para o Alajuelense (3-3 em 18/05 e 0-1 em 21/05); o Puntarenas caiu na semifinal para o Alajuelense (0-0 e 0-1). "
     "Pela D-02/D-263 (fase alcançada primeiro) o 3º é o Saprissa; a D-247 vale só para grupos de tamanhos diferentes "
     "(D-263) | SUGESTÃO: 3º Saprissa, 4º Puntarenas FC (como o site); separar as rodadas da 'Fase final' (semifinal e "
     "final da fase) para contar a fase alcançada; fonte: https://www.rsssf.org/tablesc/cos2025.html ; mexer em: "
     + D247 + " e coleta/crc-1/importar.py (nome da fase)",
     "https://www.rsssf.org/tablesc/cos2025.html", "alta", "coleta-concacaf", "aberto"),
    ("CC20-N03", "hai-1", "A 3º (regressão; D-247 fora do caso)", "2025/26 Ouverture",
     "Cavaly; Racing des Gonaïves; Ouanaminthe; AS Capoise",
     "pacote: 3º Cavaly (11 j, 17 pts; era 6º), 4º Racing des Gonaïves (13 j, 20), 5º Ouanaminthe (13 j, 19), 6º AS "
     "Capoise (13 j, 19); no site 3º Racing des Gonaïves, Cavaly 6º",
     "Os quatro caíram na 'Fase final', dois grupos de 4 do MESMO tamanho (6 jogos cada; vencedores Violette e Baltimore "
     "na final); ninguém foi isento. A diferença de jogos vem só da 1ª fase (o grupo do Cavaly tinha 5 jogos, o dos outros "
     "7). Pela D-263 os pontos por jogo valem só entre eliminados da mesma fase em grupos de tamanhos diferentes, o que não "
     "é o caso da Fase final; pela D-295 (sem isento) vale a campanha toda: Racing 20, Ouanaminthe 19, AS Capoise 19, "
     "Cavaly 17 (a ordem do site). (Pela tabela da Fase final o Cavaly teria 9 pts contra 8, 8 e 7, mas não é o que a "
     "D-295 diz.) | SUGESTÃO: 3º Racing des Gonaïves, Cavaly 6º (como o site); fonte: "
     "https://www.rsssf.org/tablesh/haiti2026.html ; mexer em: " + D247 + ": só com grupos de tamanhos diferentes na fase "
     "em que pararam",
     "https://www.rsssf.org/tablesh/haiti2026.html", "alta", "coleta-concacaf", "aberto"),
    ("CC20-N04", "nca-1", "A 3º (regressão; D-247 fora do caso)", "2005/06; 2012/13; 2008/09",
     "Masatepe; Scorpión; Managua FC; Diriangén; Xilotepelt; VCP Chinandega",
     "pacote: 2005/06 3º Scorpión (34 j, 57), 4º Masatepe (36 j, 57); 2012/13 3º Diriangén (34 j, 53), 4º Managua FC "
     "(40 j, 55); 2008/09 5º VCP Chinandega (29 j, 48), 6º Xilotepelt (34 j, 49); no site: 3º Masatepe, 3º Managua FC, "
     "5º Xilotepelt",
     "Nenhum dos pares é de grupos de tamanhos diferentes; a diferença de jogos vem de fases a mais do de cima. 2012/13: "
     "Apertura e Clausura de 14 jogos para os dois; o Managua jogou as duas fases finais, o Diriangén só a do Clausura (não "
     "foi isento: não se classificou no Apertura): campanha toda (D-02 A, D-295) 55 x 53, Managua 3º. 2005/06: o Masatepe "
     "jogou a semifinal do Clausura e fez 7 pts na fase final do Clausura contra 5 do Scorpión; empate em 57 na campanha, "
     "saldo +20 x +13: Masatepe 3º pela D-02 A e pela D-268. 2008/09: Xilotepelt foi à fase final e à semifinal do "
     "Clausura, VCP à semifinal do Apertura: campanha 49 x 48, Xilotepelt 5º | SUGESTÃO: 2005/06 3º Masatepe, 2012/13 3º "
     "Managua FC, 2008/09 5º Xilotepelt (como o site); fonte: https://www.rsssf.org/tablesn/nica2013.html ; mexer em: "
     + D247,
     "https://www.rsssf.org/tablesn/nica2013.html", "alta", "coleta-concacaf", "aberto"),
    ("CC20-N05", "pan-1", "A 3º (regressão; D-247 fora do caso)", "2026 Clausura", "Umecit; Veraguas United",
     "pacote: 3º Veraguas United (18 j, 27 pts), 4º Umecit (19 j, 27 pts); no site 3º Umecit",
     "Os dois caíram na semifinal; o Umecit jogou a fase preliminar (1-1 e 3-2 nos pênaltis com o Unión Coclé) e o "
     "Veraguas foi isento dela (1º da Conferencia Oeste). Pela D-268/D-295 contam os pontos da última fase de liga que os "
     "dois jogaram (1ª fase, 16 jogos): 25 x 25 (tabelas_publicadas, RSSSF panama2026 linhas 32 e 42), saldo Umecit +8 "
     "(28:20) x Veraguas +3 (26:23): Umecit 3º; na campanha toda também 27 x 27, saldo do Umecit. Pontos por jogo não "
     "valem (conferências de 6 e 6) | SUGESTÃO: 3º Umecit, 4º Veraguas United (como o site); fonte: "
     "https://www.rsssf.org/tablesp/panama2026.html ; mexer em: " + D247 + " (D-268 com o isento: pontos da 1ª fase, "
     "depois o saldo)",
     "https://www.rsssf.org/tablesp/panama2026.html", "alta", "coleta-concacaf", "aberto"),
    ("CC20-N06", "tca-1", "A 3º (regressão; D-247 fora do caso)", "2023/24; 2019/20",
     "Flamingo FC; Teachers FC; Cheshire Hall; Blue Hills FC",
     "pacote: 2023/24 3º Flamingo FC (8 j, 6 pts; era 5º), 4º Teachers FC (14 j, 9), 5º Cheshire Hall (14 j, 8); 2019/20 "
     "4º Blue Hills FC (13 j, 15), 5º Flamingo FC (14 j, 16); no site 2023/24 3º Teachers FC e 2019/20 4º Flamingo",
     "2023/24: o Clausura (12 jogos, 06/04 a 01/05/2024) foi jogado só por Academy Eagles, SWA Sharks, Teachers e Cheshire "
     "Hall; o Flamingo jogou só o Apertura (8 jogos): chegou menos longe (D-02, fase alcançada) e, na campanha toda, tem 6 "
     "pts contra 9 e 8; os pontos por jogo o puseram em 3º. 2019/20: sem isento e sem grupos de tamanhos diferentes: "
     "campanha 16 x 15, Flamingo 4º | SUGESTÃO: 2023/24 3º Teachers FC, 4º Cheshire Hall, 5º Flamingo FC; 2019/20 4º "
     "Flamingo FC, 5º Blue Hills FC (como o site); fonte: https://www.rsssf.org/tablest/turkscaicos2024.html ; mexer em: "
     + D247 + " e a fase do Clausura da coleta/tca-1",
     "https://www.rsssf.org/tablest/turkscaicos2024.html", "alta", "coleta-concacaf", "aberto"),
    ("CC20-N07", "mex-1; usa-1; crc-1; hon-1", "A ordem (D-247 fora do caso; D-263, D-268, D-295)",
     "mex-1 1994/95; usa-1 2001, 2013, 2023, 2025; crc-1 1997/98; hon-1 2001 Clausura", "vários",
     "pacote (430c1fe4): o d02 ordena por pontos por jogo TODO eliminado na mesma fase (51 edições de 11 ligas mudaram de "
     "ordem contra o site; 27 terceiros). Faixas que ficaram piores que o site: mex-1 1994/95 5º Pumas (site Tecos); usa-1 "
     "2001 5º Columbus (site NY Red Bulls) e 9º DC United (site New England), 2013 7º New England (site Seattle), 2023 14º "
     "Vancouver (site FC Dallas), 2025 5º Philadelphia (site Cincinnati); crc-1 1997/98 9º Carmelita (site Ramonense)",
     "D-263 (29/12): pontos por jogo só entre eliminados da mesma fase em grupos de tamanhos diferentes; D-268/D-295 "
     "(30/12): com isento, os pontos da última fase de liga que todos jogaram; sem isento, a campanha toda. mex-1 1994/95: "
     "Tecos jogou a repescagem, Pumas isento: 1ª fase 42 x 41, Tecos 5º; usa-1 2001 séries de melhor de 3 (sem isento): 46 "
     "x 45, NY 5º, e 27 x 26, New England 9º; 2013 Seattle na repescagem, New England isento: 1ª fase 52 x 51, Seattle 7º; "
     "2023 séries (sem isento): 49 x 48, Dallas 14º; 2025 séries: 71 x 70, Cincinnati 5º; crc-1 1997/98 Ramonense foi às "
     "quartas do Clausura, 34 x 33, Ramonense 9º. Dos 27 terceiros mudados, 21 ficam CERTOS pela D-268 (o isento das "
     "quartas/repescagem tem mais pontos na 1ª fase): gua-1 2010 C, 2015 A, 2017 A, 2019 A, 2019 C; hai-1 2018 Clôture, "
     "2020/21 Ouverture; hon-1 2017 A, 2021 A; jam-1 2017/18; mex-1 1995/96, 1996 Invierno, 1997, 1998 e 1999 Verano, 2003 "
     "Apertura, 2020 Apertura, 2023 Apertura; pan-1 2020 C, 2025 C; usa-1 2020 (os 6 errados: CC20-N02 a N06). A conferir "
     "na varredura da ordem (CC21): hon-1 2001 Clausura (grupo do rebaixamento), hai-1 2025 Spécial (5º-7º), pan-1 1997/98 "
     "(6º-7º). Certos pelo caso da D-247: cub-1 2002/03 (11º-12º) e hai-1 2025/26 (11º-12º) | SUGESTÃO: trocar a regra do "
     "d02 pela D-263/D-268/D-295 (isento -> pontos da última fase de liga comum; sem isento -> campanha toda; pontos por "
     "jogo só com grupos de tamanhos diferentes): mantém os 21 terceiros novos e desfaz as 6 regressões de pódio e as "
     "faixas acima; fonte: revisao/RC6/CC20/d247_regra_saida.txt ; mexer em: " + D247,
     "revisao/RC6/CC20/d247_regra_saida.txt", "media", "coleta-concacaf", "aberto"),
    ("CC20-N08", "aru-1; glp-1; grn-1; cuw-1", "C data (D-246)", "aru-1 1999; glp-1 2003/04; grn-1 2003; cuw-1 2003/04",
     "vários",
     "pacote: aru-1 1999, sob '[Aug 18?]' (duas rodadas): só RCA x Nacional (aruba99:56) ficou com 18/08/1999; Estrella x "
     "Riverplate (:55), do MESMO bloco, ficou sem data; Riverplate x RCA Solito (:69), no bloco de 'Nacional 3-0 Estrella "
     "[Oct 21]', tem a nota 'data provável 18/09/1999'; nas notas dos 18 sem data o clube vai com o nome da página: 'o "
     "CSM', 'o QPR', 'o Inter', 'o Nacional'",
     "aruba99: '[Aug 18?]' vem antes de dois blocos (Estrella 5-3 Riverplate, RCA 2-0 Nacional / RCA 3-1 Riverplate, "
     "Nacional 0-1 Estrella): a data vale para o 1º bloco ou para nenhum, não para um jogo de cada; no '[Sep 18?]', que "
     "também cobre dois blocos, nenhum jogo ficou com data (certo); o jogo :69 está no bloco do '[Oct 21]' | SUGESTÃO: "
     "aru-1 1999, os dois jogos do 1º bloco depois de '[Aug 18?]' com 18/08/1999 e 'data incerta' (ou os quatro sem data, "
     "como no '[Sep 18?]'); :69 sem a nota de 18/09; o nome do pacote na nota ('o CS Moulien', 'o Queens Park Rangers', "
     "'o Inter Willemstad', 'o Deportivo Nacional'); fonte: https://www.rsssf.org/tablesa/aruba99.html ; mexer em: "
     "coleta/comum-concacaf/rsssf_concacaf.py (_incerta_dois_no_dia, ~l.887)",
     "https://www.rsssf.org/tablesa/aruba99.html", "baixa", "coleta-concacaf", "aberto"),
]

with open(S + r"\reconf_CC20.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(R)
with open(S + r"\novos_CC20.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                "gravidade", "quem_corrige", "situacao"])
    w.writerows(N)
print(len(R), len(N))
