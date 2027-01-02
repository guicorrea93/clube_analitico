"""RC6 / CC21: grava SCRATCH/RC6/reconf_CC21.csv (só o cabeçalho: a entrada abertos_CC21.csv não tem ids) e
SCRATCH/RC6/novos_CC21.csv (varredura dos defeitos comuns nas 41 ligas da CONCACAF, pacote de 430c1fe4b).
Provas: sem_placar.py, sem_placar_solto.py, rebaixados.py, nao_rebaixados_saida.txt, ordem.py, suspensos.py, grafias.py
(saídas *_saida.txt nesta pasta).
Uso: python revisao/RC6/CC21/gravar_saidas.py"""
import csv
from pathlib import Path

SCRATCH = Path(r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub"
               r"\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6")
R = "https://www.rsssf.org/"
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
       "quem_corrige", "situacao"]
D259 = ("D-259 não aplicada: o jogo suspenso e completado depois está com a data do fim e a nota \"jogo repetido (o primeiro "
        "foi suspenso)\"; a D-259 manda um jogo só, com a data do início e a nota \"suspenso em ... e completado em ...\" (sem "
        "\"jogo repetido\", D-261)")
SUG259 = ("data do início (a linha \"abd\" de cima na página) e a nota \"suspenso em DD/MM/AAAA e completado em DD/MM/AAAA\"; "
          "mexer em: coleta/comum-concacaf/rsssf_concacaf.py (leitura do \"[remaining N']\") ou o importar.py da liga")
G313 = ("D-313: grafias do mesmo jogador no mesmo clube, separadas por acento, caixa ou pontuação (revisao/RC6/CC21/"
        "grafias_saida.txt)")
N = []


def add(comp, item, ed, clube, pacote, fonte_diz, sug, fonte, grav):
    N.append({"competicao": comp, "item": item, "edicao": ed, "clube": clube, "o_que_esta_no_painel": "pacote: " + pacote,
              "o_que_a_fonte_diz": f"{fonte_diz} | SUGESTÃO: {sug}", "fonte": fonte, "gravidade": grav,
              "quem_corrige": "coleta-concacaf", "situacao": "aberto"})


# ---------------- mex-1
add("mex-1", "B rebaixados (tabela de porcentagem)", "2004 Clausura; 2005 Clausura; 2006 Clausura; 2007 Clausura; 2009 Clausura; "
    "2010 Clausura; 2014 Clausura a 2019 Clausura", "San Luis FC; Puebla; Dorados; Querétaro; Necaxa; Indios; Atlante; Leones Negros; "
    "Jaguares de Chiapas; Lobos BUAP; Veracruz",
    "nenhum rebaixado de 2004 a 2010 nem de 2014 a 2019 (ex.: 2007 Clausura 14 Querétaro sem marca; 2014 Clausura 17 Atlante sem "
    "marca); só 2002 León, 2003 Colibríes, 2008 Veracruz, 2011 Necaxa, 2012 Tecos e 2013 Querétaro têm a marca",
    "a tabela de porcentagem da página dá o rebaixado do ano: mex04:1362 \"20.San Luis 0.9605 Relegated\"; mex05:1215 \"18.Puebla "
    "1.0454 Relegated\"; mex06:1158 \"18.Dorados 1.2059 Relegated\"; mex07:1157 \"18.Querétaro 1.0882 Relegated\"; mex2014:1089 "
    "\"Atlante 0.9608 relegated\"; mex2015:1068 \"Leones Negros 1.0294 relegated\"; mex2016:1083 \"Dorados 0.8529 relegated\"; "
    "mex2017:1087 \"Jaguares 1.1471 [-49] (relegated)\"; mex2018:1065 \"Lobos BUAP 0.9412 (relegated)\" e mex2018:2642 \"Lobos BUAP "
    "(relegated from first level) paid USD 6 million\"; mex2019:1092 \"Veracruz 0.7156 (relegated)\". 2009 (Necaxa) e 2010 (Indios): "
    "as páginas do pacote (mex09, mex2-2010) não têm a tabela de porcentagem da 1ª; conferir na Wikipédia en (Liga MX, relegation). "
    "12 rebaixados; antigo (igual em e0e2d069), no ar: sim",
    "marcar rebaixado no Clausura de cada ano (como 2008 e 2011 a 2013); 2018 Lobos BUAP e 2019 Veracruz ficaram pagando a multa: "
    "D-319, com a marca e a nota; mexer em: coleta/mex-1/importar.py (rebaixados_do_ano não lê a linha da tabela de porcentagem "
    "\"NN.Clube 0.9605 Relegated\")", R + "tablesm/mex07.html ; " + R + "tablesm/mex2014.html", "alta")
add("mex-1", "B ordem da classificação (D-295, D-268): 3º lugar", "1972/73; 2001 Verano", "Necaxa; Atlas; Puebla; América do México",
    "1972/73: 3 Necaxa (36j 38p), 4 Atlas (36j 44p); 2001 Verano: 3 Puebla (23j 38p), 4 América do México (21j 33p)",
    "1972/73: os dois caíram na semifinal (León x Necaxa 0-0 e 3-3, mais o 1-1 de 06/06/1973, que o pacote chama \"Desempate do "
    "título\" e que sobe o Necaxa de nível); sem isento, vale a campanha toda (D-295): Atlas 44 > Necaxa 38. 2001 Verano: o Puebla "
    "jogou a Liguilla (repescagem) e o América não (isento): D-268, pontos da 1ª fase, América 28 (mex01:693) x Puebla 27 "
    "(mex01:684). Muda o 3º; no ar: sim (o site mostra terceiro Necaxa em 1972/73)",
    "1972/73 3º Atlas; 2001 Verano 3º América do México; mexer em: coleta/mex-1/importar.py (o desempate da semifinal de 1972/73 "
    "como \"Semifinal\" ou com o nível da semifinal) e coleta/comum-concacaf/classificacao_comum.py d02() (D-268 quando os "
    "eliminados na mesma fase não jogaram as mesmas fases; D-295 sem isento)", R + "tablesm/mex73.html ; " + R + "tablesm/mex01.html", "alta")
add("mex-1", "D artilheiros; C jogos; B ordem; D grafias", "várias", "vários",
    "182 artilheiros com a fonte \"RSSSF (mextops.html)\", uma fonte só; 3 jogos completados com a data do fim (1977/78-0240 "
    "Puebla 1-0 Tigres 30/01/1978; 2006 Apertura Necaxa 1-3 Morelia 08/11/2006; 2017 Apertura Monterrey 1-1 Santos 09/11/2017); "
    "2007 Clausura Pachuca x Cruz Azul (volta das quartas) \"awd\" sem placar e sem lado; 1913/14 L'Amicale Française x Club México "
    "\"awd\" sem lado; ordem 5º-8º pela D-268 em 10 edições; 255 grafias",
    "D-75: artilheiro só com duas fontes que batem (a mextops é uma); " + D259 + "; mex07:1135 \"Pachuca w/o Cruz Azul\" e "
    "mex1914:157 (\"Club México did not show up\"): W.O. com vencedor; D-268 (isento da Liguilla/repescagem): ex. 2007 Clausura "
    "5º Tecos e 6º Atlas (hoje Atlas, Tecos), 2022 Apertura 5º Santos Laguna, 2025 Clausura 6º León (revisao/RC6/CC21/"
    "ordem_saida.txt); " + G313 + ": ex. Atlante \"Dionisio Mejía\" x \"Dionisio Méjía\" (1929/30), Reforma \"R. J. Blackmore\" x "
    "\"Robert J. Blackmore\"",
    "artilheiros: conferir a mextops com a Wikipédia es/en (lista de goleadores por torneio) e ficar só onde batem; datas pela "
    + SUG259 + "; \"wo_m\" nos dois W.O.; a ordem pela D-268; juntar as grafias", R + "tablesm/mextops.html", "media")
# ---------------- crc-1, hon-1
add("crc-1", "C data (D-259); D grafias", "2003/04; 2006/07; 2008 Apertura; 2010 Clausura; 2014 Clausura; 2018 Apertura; 2022 Clausura",
    "vários", "9 jogos completados com a data do fim e \"jogo repetido\": ex. 2003-04-0005 Santa Bárbara 1-1 Alajuelense 27/08/2003 "
    "(\"remaining 31'\"), 2003-04-0006 Carmelita 1-2 Saprissa 27/08/2003; 18 grafias",
    D259 + " (cos04:38 \"Santa Bárbara abd Alajuelense [abandoned at 1-1 in 59']\", cos04:41 \"[Aug 27] ... [remaining 31']\"); " + G313,
    SUG259, R + "tablesc/cos04.html", "media")
add("hon-1", "C data (D-259); D grafias", "2005 Apertura; 2006 Apertura; 2007 Apertura; 2008 Apertura; 2017 Apertura; 2022 Clausura; 2025 Clausura",
    "vários", "8 jogos completados com a data do fim e \"jogo repetido\" (ex. 2005 Apertura Real España 0-2 Olimpia 10/11/2005, "
    "\"remaining 32'\"); 11 grafias", D259 + "; " + G313, SUG259, R + "tablesh/hond06.html", "media")
# ---------------- gua-1
add("gua-1", "B ordem da classificação (D-268): 3º lugar", "2009 Clausura", "Suchitepéquez; Heredia",
    "3 Suchitepéquez (22j 33p), 4 Heredia (20j 30p)",
    "os dois caíram na semifinal; o Suchitepéquez jogou as quartas (Xelajú 3-1 e 4-0) e o Heredia foi direto à semifinal (isento): "
    "D-268/D-295, pontos da 1ª fase, que dão o Heredia à frente. Muda o 3º; no ar: sim (o site mostra terceiro Suchitepéquez)",
    "3º Heredia, 4º Suchitepéquez; mexer em: coleta/comum-concacaf/classificacao_comum.py d02() (D-268 com isento)",
    R + "tablesg/guat09.html", "alta")
add("gua-1", "C jogo perdido; B rebaixado (D-319); C data (D-259)", "1999 Apertura; 1972; várias", "Sacachispas; Cobán Imperial; USAC",
    "1999 Apertura sem o Sacachispas x Cobán Imperial da rodada 12 (guat00:150); 1972: 10 USAC sem marca e sem nota; 5 jogos "
    "completados com a data do fim (ex. 2003 Apertura Comunicaciones 4-1 Aurora 20/11/2003)",
    "guat00:150 \"Sacachispas bt Coban [Oct 13?]\": o leitor da gua-1 não lê \"bt\"/\"lt\" (não usa linha_so_vencedor; igual em "
    "e0e2d069); guat72:25 \"Universidad were also relegated but managed to buy their way back at the top level\": caiu e ficou "
    "comprando a vaga, D-319 (marca e nota, como o CAIU_E_FICOU da mex-1); " + D259,
    "jogo vit_m com \"data incerta\" 13/10/1999 (D-246); USAC 1972 rebaixado com a nota; datas pela " + SUG259 +
    "; mexer em: coleta/gua-1/ler_rsssf.py (bt/lt) e importar.py", R + "tablesg/guat00.html ; " + R + "tablesg/guat72.html", "media")
# ---------------- slv-1
add("slv-1", "C jogo perdido (semifinal); C data (D-259); B ordem; D grafias", "1997/98; várias", "FAS; Águila",
    "1997/98 sem a semifinal FAS x Águila (elsal98:298): FAS 27 jogos e Águila 26; 5 jogos completados com a data do fim (ex. 2005 "
    "Apertura Águila 1-1 FAS 04/09/2005); 2015 Clausura 4 FAS (20j 27p), 5 Juventud Independiente (20j 30p); 11 grafias e 10 "
    "prenomes abreviados (FAS \"W. Reyes\" x \"William Reyes\")",
    "elsal98:298 \"Semifinals [May 28] ... FAS bt Aguila\": o leitor da slv-1 não lê \"bt\" (o pódio não muda: Alianza 3º); " + D259 +
    "; 2015 Clausura sem isento: campanha toda (D-295); " + G313,
    "semifinal vit_m FAS x Águila em 28/05/1998; datas pela " + SUG259 + "; 4º Juventud Independiente; mexer em: coleta/slv-1/ler_rsssf.py",
    R + "tablese/elsal98.html", "media")
# ---------------- pan-1
add("pan-1", "B rebaixados", "1998/99; 2014 Clausura; 2015 Clausura", "Pan de Azúcar; Río Abajo; CAI La Chorrera",
    "sem rebaixado: 1998/99 10 Pan de Azúcar; 2013 Apertura e 2014 Clausura sem o Río Abajo; 2015 Clausura 10 CAI La Chorrera",
    "panama99:36 \"Worst team overall relegated (Pan de Azucar)\"; panama2014:496 \"10.Río Abajo FC 36 ... 35 Relegated\" "
    "(Aggregate Table); panama2015:460 \"10.C.A.I. FC 36 ... 35 Relegated\". Antigo; no ar: sim",
    "marcar os três (no Clausura, como 2016 a 2025); conferir também as repescagens de 2008 e 2009 (panama08:658, panama09:710); "
    "mexer em: coleta/pan-1/importar.py (rebaixados da Aggregate Table e da frase \"Worst team overall relegated\")",
    R + "tablesp/panama2014.html ; " + R + "tablesp/panama99.html", "alta")
add("pan-1", "B ordem da classificação (D-268): 3º lugar", "2018 Apertura; 2022 Apertura; 2022 Clausura (2026 Clausura a conferir)",
    "San Francisco; Árabe Unido; Tauro; Atlético Chiriquí; Sporting San Miguelito",
    "2018 Apertura 3 San Francisco (21j 31p), 4 Árabe Unido (20j 29p); 2022 Apertura 3 Tauro, 4 Atlético Chiriquí; 2022 Clausura "
    "3 Sporting San Miguelito, 4 Árabe Unido",
    "nos três, o 3º do pacote jogou as quartas/fase preliminar e o outro semifinalista foi isento: D-268/D-295, pontos da 1ª fase: "
    "2018 Apertura Árabe Unido 28 x San Francisco 25 (panama2019:28); 2022 Apertura Chiriquí 28 x Tauro 27; 2022 Clausura Árabe "
    "Unido 25 (1º da Conferencia Este) x Sporting 25 (2º). 2026 Clausura: Umecit e Veraguas 25 cada, em conferências diferentes "
    "(desempate oficial). Muda o 3º; no ar: sim",
    "3º Árabe Unido (2018 Apertura), Atlético Chiriquí (2022 Apertura), Árabe Unido (2022 Clausura); mexer em: "
    "coleta/comum-concacaf/classificacao_comum.py d02()", R + "tablesp/panama2019.html ; " + R + "tablesp/panama2022.html", "alta")
add("pan-1", "C jogo perdido; C data (D-259); B ordem; D grafias", "1996/97; 2017 Clausura; 2021 Apertura; 1997/98", "Árabe Unido; Cosmos",
    "1996/97 sem o Árabe Unido x Cosmos da rodada 17 (panama97:114); 2 jogos completados com a data do fim (2017 Clausura "
    "Atlético Veragüense 1-1 CD Universitario 30/04/2017; 2021 Apertura CD Universitario 0-3 CAI 04/05/2021); 1997/98 ordem 6º-8º; "
    "30 grafias e 10 prenomes abreviados",
    "panama97:114 \"Arabe Unido bt Cosmos\": o leitor da pan-1 não lê \"bt\"; " + D259 + "; 1997/98 quartas sem isento: campanha toda "
    "(D-295); " + G313, "jogo vit_m; datas pela " + SUG259 + "; mexer em: coleta/pan-1/ler_rsssf.py", R + "tablesp/panama97.html", "media")
# ---------------- jam-1, tri-1, hai-1
add("jam-1", "C jogos perdidos; C data (D-259); D grafias", "1997/98; 2000/01; 2002/03; várias", "vários",
    "5 jogos \"bt\"/\"lt\" fora do pacote: 1997/98 Black Stars x Wadadah (jam98:254); 2000/01 Hazard United x Olympic Gardens "
    "(jam01:80), Olympic Gardens x Reno (jam01:342), Reno x Harbour View (jam01:370); 2002/03 Seba United x Bull Bay (jam03:228); "
    "7 jogos completados com a data do fim (ex. 2006/07 Boys' Town 1-1 Reno 15/02/2007, \"remaining 43'\"); 6 grafias",
    "jam98:254 \"Black S bt Wadadah\"; jam01:80 \"Hazard bt Olympic G [inferred]\"; jam01:342 \"Olympic G. lt Reno [1-2?]\"; "
    "jam01:370 \"Reno lt Harbour View\"; jam03:228 \"Seba U. bt Bull Bay\": o leitor da jam-1 não lê \"bt\"/\"lt\" (igual em "
    "e0e2d069); " + D259 + "; " + G313,
    "os 5 jogos vit_m/vit_v com a nota da página (\"[inferred]\", \"[1-2?]\"); datas pela " + SUG259 + "; mexer em: coleta/jam-1/ler_rsssf.py",
    R + "tablesj/jam01.html", "media")
add("tri-1", "C jogos perdidos; C data (D-259); C resultado fora de campo", "1999; 2003; 2016/17; 2025/26", "Police FC; Defence Force; "
    "Tobago United; Joe Public; South West Institute of Football",
    "sem 1999 Police FC x Defence Force (trin99:53) e 2003 Tobago United x Joe Public (trin03:308); 2003-0005 Tobago United x SWIF "
    "\"awd\" sem placar; 2 jogos completados com a data do fim (2016/17 Club Sando 0-1 San Juan Jabloteh; 2025/26 Police 0-1 AC "
    "Port of Spain)",
    "trin99:53 \"Police FC bt Defence Force\"; trin03:308 \"[later] Tobago U. bt Joe Public\": o leitor da tri-1 não lê \"bt\"; "
    "trin03:34-35 \"[abandoned at 1-0 in 13' ... awarded 0-3]\": o placar dado é 0-3; " + D259,
    "os 2 jogos vit_m; 2003-0005 awd 0-3; datas pela " + SUG259 + "; mexer em: coleta/tri-1/ler_rsssf.py", R + "tablest/trin03.html", "media")
add("hai-1", "C data (D-259); D grafias", "2009 Ouverture; 2010/11 Clôture; 2017 Clôture", "vários",
    "4 jogos completados com a data do fim e \"jogo repetido\" (ex. 2017 Clôture AS Capoise 1-0 Baltimore 10/11/2017, \"remaining "
    "15'\"); 23 grafias", D259 + "; " + G313, SUG259, R + "tablesh/haiti2017.html", "media")
# ---------------- sur-1
add("sur-1", "B rebaixado; C datas (ano); C data (D-259); C resultado fora de campo", "1975/76; 1963/64; várias; 2022",
    "Shanti Del; vários",
    "1975/76 sem rebaixado (9 Shanti Del sem marca); 1963/64: 63 jogos de fevereiro a dezembro com o ano 1964 (1964-03-06 Sonny Boys "
    "1-2 Coronie Boys ...), e a edição 1964 tem jogos de 22/04 a 14/10/1964; 10 jogos completados com a data do fim (1963/64: "
    "0038 \"abd\" de 25/08 e 0071 Coronie Boys 4-2 Sonny Boys 1964-01-08 são dois registros); 2022-0122 e 0129 \"awd\" sem lado, com "
    "\"placar em campo 0-0\"",
    "suri75:245 \"NB: eventually Indramaju were promoted and Shanti Del relegated\"; suri63 começa em \"[Feb 17]\" e a página dá "
    "\"[Jan 5, 1964]\" e \"[Jan 8, 1964]\" depois de dezembro: os jogos de fevereiro a dezembro são de 1963 (igual em fd10782e); "
    + D259 + "; suri2022:446 \"awarded 0-0 win to SNL; Bintang Lahir dns\" (não é placar de campo)",
    "Shanti Del rebaixado; 1963/64 de fev a dez com o ano 1963; datas pela " + SUG259 + " (um registro só, como a D-261); wo_m nos dois "
    "de 2022; mexer em: coleta/sur-1/importar.py e explicacoes.py", R + "tabless/suri75.html ; " + R + "tabless/suri63.html", "media")
# ---------------- cuw-1, dom-1, cub-1, guy-1, pur-1
add("cuw-1", "C jogos perdidos", "2003/04; 2004/05", "Centro Dominguito; Santa Cruz de Curaçao; Victory Boys; Jong Colombia",
    "sem 2003/04 Centro Dominguito x Santa Cruz (rodada 16, nedant04:236) e 2004/05 Victory Boys x Jong Colombia (fase final, "
    "rodada 2, nedant05:390): Victory Boys e Jong Colombia com 25 jogos",
    "nedant04:236 \"C.Dominguito lt Santa Cruz\"; nedant05:390 \"Victory Boys bt Jong Colombia\" e nedant05:411 \"[*] w/o goals rd 2\" "
    "(a tabela da fase final conta a vitória): o leitor da cuw-1 não lê \"bt\"/\"lt\"; o pódio não muda",
    "os 2 jogos vit_v/vit_m; mexer em: coleta/cuw-1/ler_rsssf.py", R + "tablesn/nedant05.html", "media")
add("dom-1", "A 3º lugar fora da classificação; C data (D-259)", "2005; 2006; 2022", "Sporting (República Dominicana); Bayaguana (seleção provincial)",
    "2005 e 2006 com só campeão e vice na classificação, mas a disputa do 3º lugar está nos jogos: 2005 Sporting 3-2 La Romana, "
    "2006 Bayaguana 2-1 Nagua; 2022-0016 Cibao 3-1 Vega Real com a data do fim",
    "D-295: a disputa do 3º lugar decide o 3º (o vencedor é o 3º, mesmo em classificação parcial, D-38); " + D259,
    "3º Sporting (2005) e Bayaguana (2006), com a nota \"pela disputa do 3º lugar\"; data pela " + SUG259, R + "tablesd/domrep06.html", "media")
add("cub-1", "D grafias", "várias", "vários",
    "77 grafias do mesmo jogador no mesmo clube: Villa Clara \"Ariel Alvarez\" x \"Ariel Álvarez\"; Ciego de Ávila \"Lester Moré\" x "
    "\"Léster Moré\" (e o artilheiro \"Léster Moré\"); Pinar del Río \"José Ciprián Alfonso\" x \"Jose Ciprian Alfonso\"", G313,
    "juntar as grafias (o nome com acento); mexer em: coleta/cub-1/autores.py", R + "tablesc/cuba05.html", "baixa")
add("guy-1", "C resultado sem placar", "1998", "Uitvlugt; Wolves United",
    "1998-0006 Uitvlugt x Wolves United \"awd\" sem placar e sem lado", "guyana99:64 \"Uitvlugt FC w/o Wolves United (Bartica) [Wolves "
    "United withdrew]\": W.O. com vencedor", "wo_m; mexer em: coleta/guy-1/ler_rsssf.py", R + "tablesg/guyana99.html", "baixa")
add("pur-1", "B ordem da classificação (D-268): 3º lugar", "2014", "Isabela SC; Brazilian Soccer Academy",
    "3 Isabela SC (14j 26p), 4 Brazilian Soccer Academy (12j 22p)",
    "os dois caíram na semifinal; o Isabela jogou as quartas (Spartans 4-3 e 3-0) e o BSA foi direto (isento): D-268, pontos da 1ª "
    "fase, BSA 22 (3º) x Isabela 20 (5º) (p-rico2014:22). Muda o 3º; no ar: sim (o site mostra terceiro Isabela SC)",
    "3º Brazilian Soccer Academy; mexer em: coleta/comum-concacaf/classificacao_comum.py d02()", R + "tablesp/p-rico2014.html", "alta")
# ---------------- atg-1, vin-1, usa-1, aia-1
add("atg-1", "B rebaixado (D-319)", "1999/00", "Bassa",
    "10 Bassa sem marca (nota \"não rebaixado: ... voltou pela Qualifying Playoff de 2000\")",
    "antig00:47 \"Bassa and Liberta relegated\"; antig01:26 \"1.Bassa 3 2 0 1 6 Qualified for Premier Division\": caiu e voltou por "
    "um torneio de acesso; a D-319 só tira a marca na ampliação da liga ou no rebaixamento revogado",
    "Bassa rebaixado, com a nota da volta; mexer em: coleta/atg-1/explicacoes.py", R + "tablesa/antig00.html", "media")
add("vin-1", "C data (D-259); D grafias", "2019/20; 2018/19", "Bequia United; Greggs; vários",
    "2019/20-0114 Bequia United 3-5 Greggs 23/08/2020 (\"remaining 59'\") com a data do fim; 10 prenomes abreviados no mesmo clube "
    "e temporada (Jebelle \"C.Cupid\" x \"Cellus Cupid\"; Sion Hill \"D.Dallaway\" x \"Dorian Dallaway\", 2018/19)", D259 + "; " + G313,
    SUG259 + "; juntar as grafias", R + "tabless/stvin2020.html", "media")
add("usa-1", "C jogos em dobro (D-259); B ordem; D artilheiros", "2022; 2023; 2024; 2001; 2013-2017; 2020; 2024; 2025", "vários",
    "3 jogos suspensos em dois registros (\"abd\" + o completado, com \"jogo repetido\"): 2022-0309 Charlotte x Columbus 30/07 e 2022-0462 "
    "2-2 05/10/2022; 2023-0151 (06/05) e 2023-0154 FC Dallas 2-0 St. Louis (07/06/2023); 2024-0031 (09/03) e 2024-0044 Philadelphia "
    "2-3 Seattle (30/04/2024); ordem 5º-16º diferente da D-268/D-295 em 11 grupos; 25 artilheiros com a fonte \"contagem dos gols "
    "com autor\" e 10 só com a Wikipédia en",
    D259 + " e a D-261 (os dois registros viram um); ex. de ordem: 2017 Semifinal de conferência, isentos da Primeira fase dos "
    "playoffs: pela 1ª fase, 6º Portland, 8º New York Red Bulls (revisao/RC6/CC21/ordem_saida.txt); D-75: a contagem bate com a "
    "Chuteira de Ouro (RECONF de 10/12), mas a fonte não diz a 2ª fonte; 1996-2002, 2006, 2007 têm uma fonte só",
    "um jogo só, com a data do início e a nota; a ordem pela D-268/D-295; nos artilheiros, citar a 2ª fonte (MLS Golden Boot) ou "
    "tirar os de uma fonte só; mexer em: coleta/usa-1/importar.py", "https://en.wikipedia.org/wiki/MLS_Golden_Boot", "media")
add("aia-1", "B ordem", "2022", "Kicks United; Salsa Ballers",
    "5 Kicks United (12j 19p), 6 Salsa Ballers (12j 19p)", "eliminados nas quartas, sem isento: campanha toda (D-295), desempate por "
    "saldo e gols pró, que dá o Salsa Ballers à frente", "5º Salsa Ballers; mexer em: classificacao_comum.d02()", R + "tablesa/anguilla2022.html", "baixa")
# ---------------- aru-1, bon-1, sxm-1, smn-1, vir-1, mtq-1
add("aru-1", "C jogo perdido; C resultado fora de campo; C data (D-259); D grafias", "1990; 1947; 1983; 1985; 2000", "CD Rooi Afo; Jong San Nicolas; vários",
    "1990 Semifinale-ronde sem o CD Rooi Afo x Jong San Nicolas da rodada 3 (aruba90:88); 7 \"awd\" sem placar e sem lado, com \"pontos "
    "para o X\" (1947-0016, 0021, 0022; 1983-0003; 1985-0055; 2000-0023, 0024); 4 grafias e 6 prenomes abreviados",
    "aruba90:88 \"C.D.R.A. drw Jong San Nicolas\": o empate sem placar não entrou (o vit_v da linha de cima entrou); aruba47:61 "
    "\"awarded 0-0 win to Aruba Jrs.; Trappers dns\" (vencedor conhecido; a observação \"placar em campo 0-0\" não é de campo); " + G313,
    "o jogo \"emp\"; wo_m/wo_v nos 7 (como o RC5-496 da América do Sul); mexer em: coleta/aru-1/ler_rsssf.py", R + "tablesa/aruba90.html", "media")
add("bon-1", "C data (D-259); C resultado fora de campo", "2010; 2006/07", "Vitesse (Bonaire); Atlétiko Flamingo; Juventus (Bonaire); Real Rincon",
    "2010-0024 Vitesse 2-1 Atlétiko Flamingo 21/04/2010 (\"remaining 4'\") com a data do fim; 2006-07-0002 Juventus x Real Rincon \"awd\" "
    "sem lado (\"points awarded to Juventus\")", D259, SUG259 + "; wo_m no 2006-07-0002", R + "tablesn/nedant2010.html", "media")
add("sxm-1", "C jogos perdidos", "2018/19; 2022/23", "758 Boyz; Young Strikers; C&D Connection; SCSA Eagles",
    "sem 3 empates do 758 Boyz: 2018/19 758 Boyz x Young Strikers e 758 Boyz x C&D Connection (stmaarten2019:61-62, \"[dates?]\"); "
    "2022/23 758 Boyz x SCSA Eagles (rodada 6, 17/12/2022, stmaarten2023:56)",
    "\"758 Boyz drw Young Strikers\", \"758 Boyz drw C&D Connection\", \"758 Boyz drw SCSA Eagles\": o padrão do \"drw\" "
    "(rsssf_concacaf._DRW) exige nome que começa por letra; o vit_m do 758 Boyz da linha de cima entrou",
    "os 3 jogos \"emp\" (o de 2022/23 com a data 17/12/2022); mexer em: coleta/comum-concacaf/rsssf_concacaf.py (_DRW)",
    R + "tabless/stmaarten2019.html ; " + R + "tabless/stmaarten2023.html", "media")
add("smn-1", "C resultado fora de campo", "2020/21", "FC Flamingo; Orléans Attackers",
    "2020-21-0006 FC Flamingo x Orléans Attackers \"awd\" sem placar e sem lado", "frant2021:720 \"awarded win to Flamingo; originally "
    "1-1; goals stood\": vencedor conhecido", "wo_m (ou awd com o lado); mexer em: coleta/smn-1/ler_rsssf.py", R + "tablesf/frant2021.html", "baixa")
add("vir-1", "C resultado fora de campo", "2018/19", "Rovers (Ilhas Virgens Americanas); Raymix",
    "2018-19-0033 Rovers x Raymix \"awd\" sem placar", "usamaagd2019:87 \"awarded 0-3 win to Raymix; Rovers forfeited\": o placar dado é 0-3",
    "awd 0-3; mexer em: coleta/vir-1/ler_rsssf.py", R + "tablesu/usamaagd2019.html", "baixa")
add("mtq-1", "C resultado fora de campo", "2001/02", "Stade Spiritain; US Ducos; Emulation; US Robert",
    "2001-02-0025 e 0132 \"awd\" sem placar e sem lado, com \"placar em campo 0-0\"", "martin02:72 \"awarded 0-0 win to Stade, "
    "originally 0-0\"; martin02:217 \"awarded 0-0 win to Robert, originally 1-0\" (o 2º tinha 1-0 em campo)",
    "wo_m/wo_v (ou awd com o lado) e a observação com o placar de campo certo (1-0 no 0132); mexer em: coleta/mtq-1/ler_rsssf.py",
    R + "tablesm/martin02.html", "baixa")
# ---------------- cay-1, nca-1, blz-1, skn-1, ber-1, brb-1, dma-1
add("cay-1", "B rebaixado (D-319)", "2008/09", "Roma United",
    "8 Roma United sem marca (nota \"não rebaixado: ... Roma FC enter instead of Latinos FC\")",
    "cayman09:26 \"8.Roma FC ... Relegated\"; cayman2010: \"Roma FC enter instead of Latinos FC as the latter failed to meet certain "
    "requirements\": caiu e ficou pela exclusão de outro; D-319: com a marca e a nota",
    "Roma United rebaixado, com a nota; mexer em: coleta/cay-1/explicacoes.py", R + "tablesc/cayman09.html", "media")
add("nca-1", "C data (D-259); D grafias", "2025 Apertura; várias", "Walter Ferretti; Diriangén; vários",
    "2025 Apertura-0020 Walter Ferretti 1-1 Diriangén 27/08/2025 (\"remaining 70'\") com a data do fim; 122 grafias (Walter Ferretti "
    "\"Wilber Sánchez\" x \"Wilber Sanchez\"; Real Estelí \"Selvin Alvarez\" x \"Selvin Álvarez\")", D259 + "; " + G313,
    SUG259 + "; juntar as grafias", R + "tablesn/nica2026.html", "media")
add("blz-1", "C data (D-259)", "2006/07", "Verdes FC; FC Belize",
    "2006-07-0034 Verdes 0-0 FC Belize 08/11/2006 (\"remaining 16'\") com a data do fim", D259, SUG259, R + "tablesb/belize07.html", "media")
add("skn-1", "C data (D-259); C resultado fora de campo; D grafias", "2016/17; 2023; 1999", "Cayon Rockets; Garden Hotspurs; vários",
    "2016/17-0138 Cayon 4-0 Village Superstars 28/05/2017 e 2023-0024 Cayon 3-2 Saddlers 09/03/2023 com a data do fim; 1999-0001 "
    "Garden Hotspurs x Cayon Rockets \"awd\" sem lado; 3 grafias e 6 prenomes abreviados",
    D259 + "; stkitts99:42 \"Garden Hotspurs awd Rockets [2 points awarded to G.H.]\"; " + G313, SUG259 + "; wo_m no 1999-0001",
    R + "tabless/stkitts2017.html", "media")
add("ber-1", "B rebaixado (D-319)", "1999/00", "Southampton Rangers",
    "8 Southampton Rangers sem marca (nota \"ficou na 1ª divisão com a saída do Vasco\"; BER1-004)",
    "berm00:23 \"8.Southampton Rangers ... Relegated\" e \"Vasco later pulled out for 2000/01, giving Southampton Rangers a place\": "
    "caiu e ficou pela desistência de outro; a D-319 manda a marca e a nota e manda rever as correções pela D-18 d",
    "Southampton Rangers rebaixado, com a nota; mexer em: coleta/ber-1/explicacoes.py", R + "tablesb/berm00.html", "media")
add("brb-1", "C data (D-259); D grafias", "2009; 2011", "vários",
    "2009-0005 Pride of Gall Hill 2-0 Youth Milan (\"remaining 10'\") e 2011-0076 Bagatelle 2-5 Paradise 16/06/2011 com a data do fim; "
    "7 grafias", D259 + "; " + G313, SUG259, R + "tablesb/barb2011.html", "media")
add("dma-1", "C data (D-259)", "2018/19; 2023; 2024", "Mahaut Soca Strikers; Harlem United; Dublanc FC",
    "2018/19-0071 Mahaut 2-1 Harlem 28/03/2019 (\"remaining 19' from Feb 16\"), 2023-0045 Harlem 1-3 Dublanc 14/05/2023, 2024-0045 "
    "Harlem 3-1 Mahaut 24/07/2024 com a data do fim", D259, SUG259, R + "tablesd/domi2019.html", "media")

with open(SCRATCH / "reconf_CC21.csv", "w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerow(["id", "situacao_nova", "nota"])
with open(SCRATCH / "novos_CC21.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=CAB)
    w.writeheader()
    for k, r in enumerate(N, 1):
        w.writerow({"id": f"CC21-N{k:02d}", **r})
print(len(N), "achados;", sum(r["gravidade"] == "alta" for r in N), "altos")
