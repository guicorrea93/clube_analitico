"""BR31: grava SCRATCH/RC6/reconf_BR31.csv e novos_BR31.csv (as notas vêm de fontes.txt, filtro.txt, saidas_pag.txt,
geral.txt e amostra_pag.txt desta pasta)."""
import csv
S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
R = "https://rsssfbrasil.com/"
reconf = [
 ("RC5-517", "aberto",
  "596e7d9d7: das 21 edições, 20 voltam ao 3º do site (AC 1996 Independência, AL 1987 e 1997 ASA, AM 1996 Rio Negro, GO 1997 Jataiense, "
  "GO 2000 Anápolis, MA 2002 Moto Club, MG 1954 América, PE 2003 Náutico, PR 1938 Rio Branco, PR 1941 Jacarezinho, PR 1992 e 1998 Paraná, "
  "RJ 1996 Botafogo, RJ 2002 Bangu, RS 1988 Pelotas, RS 1990 Internacional, SC 1997 Chapecoense, SE 1987 Confiança, SE 2004 Riachuelo; "
  "RN 1974 Força e Luz também): a tabela de fase cai pela regra 'depois do último jogo e campeão entre os dois primeiros' "
  "(AM 1996, PR 1941/1992/1998 e SC 1997 mudam do 4º para baixo pela ordem calculada da D-295, parte do BR30). Das 7 da D-296, 5 voltam "
  "ao site (BA 2013, CE 2013, PA 2010, PA 2011, PE 2013); BA 2011 e MA 2013 NÃO (BR31-N02). Faltam: PA 2021 (a 'FIRST STAGE' de 12 "
  "clubes passa porque a página não tem os jogos do mata-mata: Castanhal, semifinalista, segue 7º, site 4º; regressão) e RJ 2022 (agora "
  "pelo ramo da 'classificação geral publicada', que não tem o teste do último jogo: a 'Final table' da Taça Guanabara dá Vasco 3º; "
  "pela D-295, sem isento, a campanha toda dá Botafogo 23 x Vasco 22, como o site; BR31-N01). RJ 2002: 3º Bangu certo; a classificação "
  "em português do fim da página (5 Botafogo 6 Flamengo 7 Vasco) não é lida, a ordem fica a do site (baixo). no ar: não (PA 2021 e RJ "
  "2022 ainda não estão no site; o site está certo)"),
 ("RC5-518", "corrigido",
  "596e7d9d7: as 8 voltam ao site (GO 1996 Anápolis, GO 2004 Goiás, GO 2007 Vila Nova, MG 1984 América, MS 2009 Itaporã, RJ 2007 Madureira, "
  "RO 1992 Vilhena, SC 1973 Figueirense 3º; ordem igual à do site), mas não pela junção dos pedaços: nas 8 a linha do corte é uma linha "
  "que o leitor não lê (GO 2004 '3. Goiás 19 14 1 3', RJ 2007 '3.Madureira 11 7 2 3': J<>V+E+D na página; MS 2009 '9.7 de Setembro'), "
  "a numeração não segue e a junção não age; o pedaço de baixo cai pelo teste do campeão entre os dois primeiros. A ordem da página do "
  "4º para baixo não é usada (como o site; RC5-490). banco/site: falta recarga"),
 ("RC5-519", "corrigido",
  "596e7d9d7: a tabela com nome não ligado fica de fora com 'AVISO a classificação final da página tem nome que não liga a clube' no "
  "relatório (BA 1959, 1960, 1966, CE 2004, MA 1986, MG 1980, MG 2013, MS 1980, PA 2004, PR 2022); MS 1980 3º EC Aquidauana (site e "
  "página), MG 1980 Esportiva Guaxupé 8º e Atlético Três Corações 11º (calculada), MG 1987 e 1993 pela página ligada (Atlético Três "
  "Corações 15º e 14º). Sem a ligação pelo apelido pedida na sugestão, o MA 1986 perde a tabela certa da página ('Vitória Do Mar', só a "
  "maiúscula): 3º Tupan como o site, página Imperatriz (BR31-N04). Nas outras 9 a ordem calculada é a da página. banco/site: falta recarga"),
 ("RC5-520", "corrigido",
  "596e7d9d7: MG 1987 Atlético-MG 2º 'vice' (antes 'rebaixado'), rebaixados Atlético Três Corações (15º) e Democrata-GV (16º), a ordem "
  "inteira = 'Final standings' da mg1987.htm (3 Uberlândia 4 Tupi 5 América; fonte 'classificação geral publicada'); 'Atlético/TC' do "
  "MG 1980 e 1993 também com o Atlético Três Corações. O vice não muda de clube (só ganha a marca). banco/site: falta recarga"),
 ("RC5-521", "corrigido",
  "596e7d9d7: RS 1997 Grêmio 2º 'vice'; rebaixados Grêmio Santanense (24º), Esportivo, SE São Borja e 14 de Julho: a rs1997.htm diz "
  "'Rebaixamento Série A: Os dois últimos estão rebaixados para a Série B 1998' (Grêmio (Santana/Livr.) e Esportivo 'Relegated to Group "
  "B') e 'Série B: os dois últimos estão rebaixados para a Série C 1998': o rebaixamento do Santanense é de verdade. 3º Brasil de Pelotas "
  "como o site; do 7º ao 22º a ordem muda pela D-295 (BR30). banco/site: falta recarga"),
 ("RC5-482", "aberto",
  "596e7d9d7: 1953 VOLTOU ao site: 3º Confiança, 4º ADM, 6º Sergipe (em 8e11eb4a8 estava feito: Sergipe 3º pela 'Final division "
  "standings'); a regra nova derruba a tabela de divisão porque ela vem antes da final Vasco x Riachuelo (BR31-N04); 1954 segue não "
  "feito: 3º Pirambu, 4º Paulistano-SE (página: Divisão Principal 1 Confiança 2 Paulistano 3 Olímpico; motivo verdadeiro: 'M W D L "
  "Pts' sem gols). no ar: sim (1953 e 1954)"),
 ("RC5-483", "aberto",
  "596e7d9d7: igual ao site e a 8e11eb4a8: SE 1989 3º Lagarto EC, 4º Vasco-SE, 5º Itabaiana (página: 3 Itabaiana 4 Lagarto 5 Vasco); "
  "motivo verdadeiro (a 'Final standings' tem a coluna D1/WP/LP que o leitor não lê; as finais seguem no 2º turno). Médio, conserto "
  "página a página. no ar: sim"),
 ("RC5-490", "aberto",
  "596e7d9d7: 48 edições com a fonte 'do 3º para baixo' (eram 127; 79 saíram) e 77 com a 'classificação geral publicada' que o site não "
  "tinha; campeão e vice iguais ao site em todas (MG 1987 e RS 1997 só ganham a marca de vice). Amostra: as 48 comparadas por script com "
  "a tabela da página (47 iguais; DF 1976 só o Canarinho, ausente da página, e o CEUB no fim), título e posição das 48 conferidos, e 28 "
  "edições lidas à mão na página (12 'do 3º para baixo', 16 'geral'; entre elas BA 2006, BA 2011, MA 2013 e PA 2021, erradas: BR31-N02, N03 e RC5-517). Das 11 conferidas em 8e11eb4a8, "
  "ficam como a página CE 1994 Guarany, AM 2006 Nacional, RJ 2012 Flamengo (geral), GO 1959 Goiás, MG 1952 Siderúrgica, PA 2008 Paysandu "
  "e CE 2004 Limoeiro (= calculada); PERDERAM a tabela certa e voltaram ao 3º errado do site: RO 1975 (Ypiranga; página Cruzeiro, "
  "RC5-439), PI 1961 (Auto Esporte; página Comercial, BRPI1-018), AL 2007 (CRB; página ASA), MA 1986 (Tupan; página Imperatriz) "
  "(BR31-N04). Não feitos, como o site (motivo verdadeiro, conferido): BA 1949 Vitória x Guarany, MG 1989 Esportivo x América, RS 1989 "
  "Juventude x Caxias, SE 1947 Vasco-SE x Cotinguiba, SE 1954, SE 1989. D-74/D-263 item 4 aplicada: parcial. no ar: sim (os 4 perdidos "
  "e os 6 não feitos)"),
]
ids_in = [r["id"] for r in csv.DictReader(open(S + r"\abertos_BR31.csv", encoding="utf-8"))]
assert [r[0] for r in reconf] == ids_in, ids_in
with open(S + r"\reconf_BR31.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(reconf)
novos = [
 ("BR31-N01", "bra-rj-1; bra-rn-1",
  "B ordem (regressão): o ramo da 'classificação geral publicada' toma tabela de FASE (antes do último jogo, números que não batem com a campanha)",
  "RJ 2022; RN 1997", "Vasco; Botafogo; Parnamirim SC",
  "pacote 596e7d9d7 (fonte 'RSSSF (classificação geral publicada)'): RJ 2022 3º Vasco, 4º Botafogo (site f0a64d701: Botafogo 3º); "
  "RN 1997 5º Baraúnas, 6º Pauferrense, 7º Parnamirim SC (site dfd9b513: Parnamirim 5º)",
  "rj2022: a tabela usada é a 'Final table' da Taça Guanabara (antes das semifinais e finais; 4 de 12 clubes com os números da "
  "campanha); pela D-295 (sem isento) vale a campanha toda: Botafogo 13 J 23 pts x Vasco 13 J 22; rn1997: é a 'Final Table' da 1ª fase "
  "do 2º turno (9 clubes, nenhum com os números da campanha), antes do Quadrangular; o Parnamirim jogou o Quadrangular do 1º turno (D-02: "
  "fase alcançada). O ramo 'geral' (len >= clubes, topo = campeão e vice, 'bate >= 90%' OU classificacao_final) não tem o teste do "
  "último jogo da regra nova; outras 11 edições usam tabela de fase por ele mas com a ordem igual à do site (AC 2001, BA 1951, BA 2009, "
  "DF 1987, DF 1995, ES 2005, MT 1998, RN 1953, SC 1998, SE 1995; MG 1961 é a tabela da edição, com desempate e repescagem depois: "
  "certa) | SUGESTÃO: no ramo da classificação geral, a tabela marcada que vem antes do último jogo só vale se os números batem (>= 90%) "
  "com a campanha; RJ 2022 3º Botafogo, RN 1997 Parnamirim 5º, como o site; fonte: " + R + "tablesr/rj2022.htm , " + R +
  "tablesr/rn1997.htm ; mexer em: coleta/bra-*-1/importar.py classificacao() (bloco 'geral', final_pag)",
  R + "tablesr/rj2022.htm", "alta", "coleta-brasil", "aberto"),
 ("BR31-N02", "bra-ba-1; bra-ma-1",
  "B ordem (regressão): D-296 não aplicada onde o campeão da tabela de soma de pontos é o 2º", "BA 2011; MA 2013", "",
  "pacote 596e7d9d7 (fonte 'do 3º para baixo'): BA 2011 4º Vitória da Conquista, 5º Atlético-BA ... 8º Serrano-BA, 11º Juazeiro, 12º "
  "Ipitanga (site 6121ddd97: 4º Serrano, 5º Fluminense, 6º Ipitanga, 7º Juazeiro, 8º Vitória da Conquista); MA 2013 5º Balsas, 6º "
  "Cordino, 7º Luminense, 8º São José (site: Cordino, Balsas, São José, Luminense)",
  "ba2011 e ma2013 'Final Standings' com as colunas 'PTS M W D L GP GA GD AVG' (o modelo da D-296: BA 2011 1.Vitória 2.Bahia de Feira, "
  "o campeão; MA 2013 1.Sampaio 2.Maranhão, o campeão); a D-296 cita as duas como 'vale a ordem calculada', mas o teste novo (campeão "
  "entre os dois primeiros) as deixa passar. O mesmo modelo está em AP 2009, AP 2013, MT 2013, PA 2013, RR 2013 e MA 2010 (geral), com "
  "a ordem igual à do site | SUGESTÃO: reconhecer o modelo pelas colunas (PTS ... AVG) e não usar a tabela (D-296); BA 2011 e MA 2013 "
  "como o site; fonte: " + R + "tablesae/ba2011.htm , " + R + "tablesfq/ma2013.htm ; mexer em: coleta/bra-*-1/importar.py "
  "classificacao() (filtro 'finais')",
  R + "tablesae/ba2011.htm", "media", "coleta-brasil", "aberto"),
 ("BR31-N03", "bra-ba-1",
  "A 3º lugar: tabela de soma de pontos dos dois turnos tomada como classificação final", "2006", "Fluminense-BA; Bahia",
  "pacote 596e7d9d7 (e 8e11eb4a8; fonte 'do 3º para baixo'): 3º Fluminense-BA, 4º Bahia, 5º Ipitanga, 6º Itabuna (site 6121ddd97: 3º "
  "Bahia, 4º Ipitanga, 5º Itabuna ... 8º Fluminense-BA)",
  "ba2006 'Classificação Geral' no fim da página: soma dos 22 jogos dos dois turnos ('1.Vitória 54; 2.Colo Colo 42 Campeão; "
  "3.Fluminense 34 (10 V); 4.Bahia 34 (9 V); 5.Ipitanga 34'), com o campeão em 2º e sem a fase alcançada (quartas, semifinal e final de "
  "cada turno); o leitor lê só 7 das 12 linhas. É o caso da D-296 (tabela que só soma os pontos, campeão em qualquer lugar), num formato "
  "que a D-296 não lista; o 3º muda contra o site sem id nem decisão (a coleta o lista só como 'a tabela final da página') | SUGESTÃO: "
  "não usar a 'Classificação Geral' de soma de pontos (D-296): ordem calculada, 3º Bahia como o site; fonte: " + R +
  "tablesae/ba2006.htm ; mexer em: coleta/bra-*-1/importar.py classificacao() (filtro 'finais')",
  R + "tablesae/ba2006.htm", "alta", "coleta-brasil", "aberto"),
 ("BR31-N04", "bra-al-1; bra-pi-1; bra-ro-1; bra-se-1; bra-ma-1",
  "B ordem: a regra nova derrubou a classificação final certa da página (o 3º volta ao calculado, errado)",
  "AL 2007; PI 1961; RO 1975; SE 1953; MA 1986", "ASA; Comercial-PI; Cruzeiro-RO; Sergipe; Imperatriz",
  "pacote 596e7d9d7: AL 2007 3º CRB (8e11eb4a8: ASA); PI 1961 3º Auto Esporte-PI (Comercial-PI); RO 1975 3º Ypiranga-RO (Cruzeiro-RO); "
  "SE 1953 3º Confiança, Sergipe 6º (Sergipe 3º); MA 1986 3º Tupan (Imperatriz): igual ao site, que já estava errado",
  "al2007: a 'Overall Table' da edição (28 J; 3.ASA 38, 4.CRB 37) está no alto da página, antes dos jogos; pi1961: 'Final Standings' "
  "1.Ríver ... 'Champions [2]' (a linha do campeão não é lida: a tabela fica sem ele); ro1975: '2.Flamengo 18 6 7 3' (J<>V+E+D na "
  "página) parte a tabela e o pedaço de baixo não tem o campeão; se1953: a 'Final division standings' (Divisão Principal 1 Vasco 2 "
  "Sergipe 3 Confiança) vem antes da final entre as divisões; ma1986: 'Vitória Do Mar' não liga só pela maiúscula (RC5-519 pedia ligar "
  "pelo apelido). RC5-439 (RO 1975) e BRPI1-018 (PI 1961), corrigidos em 8e11eb4a8, voltam a estar errados no pacote (e seguem no ar) | "
  "SUGESTÃO: aceitar a tabela marcada 'Overall/Final standings' também antes dos jogos quando ela tem os números da campanha (AL 2007); "
  "ler a linha do campeão com nota '[2]' e corrigir na página a linha com J<>V+E+D dentro de tabela marcada (como o CE 1994); a tabela "
  "de divisão antes da final entre divisões (SE 1953, D-02); ligar 'Vitória Do Mar' sem diferença de maiúscula; fonte: " + R +
  "tablesae/al2007.htm , " + R + "tablesfq/pi1961.htm , " + R + "tablesr/ro1975.htm , " + R + "tablessz/se1953.htm ; mexer em: "
  "coleta/comum/rsssf.py ler() (linha_tabela) e coleta/bra-*-1/importar.py classificacao()",
  R + "tablesr/ro1975.htm", "media", "coleta-brasil", "aberto"),
]
with open(S + r"\novos_BR31.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
                "quem_corrige", "situacao"])
    w.writerows(novos)
print("ok", len(reconf), len(novos))
