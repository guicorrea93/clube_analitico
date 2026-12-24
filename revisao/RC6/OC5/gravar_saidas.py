# RC6/OC5: grava SCRATCH/RC6/reconf_OC5.csv e SCRATCH/RC6/novos_OC5.csv (uso: python gravar_saidas.py <SCRATCH>)
import csv, sys, os
from collections import Counter
sys.stdout.reconfigure(encoding="utf-8")
S = sys.argv[1]
F = "banco/site: falta recarga (copa ainda não está no banco nem no site)"
A = "no ar: não (a copa não está no site)"
R = [
("COKC-001", "corrigido", f"2011-12-10: Nikao Sokattak 4-0 Titikaveka e Takuvaine 1-5 Tupapa Maraerenga, sem resultado_especial, autores no gols_texto e nota do Cook Islands News (12/12/2011). {F}"),
("COKC-002", "corrigido", f"os 3 \"bt\" que sobraram (finais de 1998/99 Avatiu x Tupapa e 2007 Nikao x Tupapa, quartas 2011 Titikaveka x Puaikura) agora \"vit_m\", placar vazio, vencedor = campeão, nota \"vitória do X sem placar conhecido\"; as 2 semifinais de 2011 ganharam placar (COKC-001); nenhum \"wo\" na cok-copa. Rótulo do painel (SEM_PLACAR) pedido ao agente 1. {F}"),
("COKC-003", "corrigido", f"D-169 aplicada: sim. 1984 só com o campeão Titikaveka (sem jogo, sem vice, 1 linha na classificação, formato \"só o campeão\"), nota \"parece o mesmo jogo, que fica só na cok-1\"; o 6-1 continua só na cok-1. {F}"),
("COKC-004", "corrigido", f"final abandonada de 2016 em 2016-12-17 (\"abd\"), nota \"Cook Islands News: on Saturday; a RSSSF dá 16/12\"; repetição 2016-12-21 6-2 igual; observação da edição ajustada. {F}"),
("COKC-005", "corrigido", f"2013: semifinais 2013-12-06 (Matavera 0-5 Tupapa) e 2013-12-07 (Puaikura 2-1 Nikao), final 2013-12-14; 2017: final 2017-12-16, todas com nota do Cook Islands News. {F}"),
("COKC-006", "corrigido", f"final de 2011 com gols_texto \"Jonathon Rowe\" e nota \"a RSSSF dá Romeo Keu, o capitão\". {F}"),
("COKC-007", "corrigido", f"como a sugestão: data 2024-12-14 mantida, com a nota \"o Cook Islands News (20/12/2024) diz que a final foi numa quarta-feira (18/12); fica a data da RSSSF\" (sem 3ª fonte, não troca). {F}"),
("COKC-008", "corrigido", f"uma linha (o campeão) nas 18 edições só com o campeão (1950, 1978-1983, 1985, 1991-1997, 2005, 2008 e agora 1984); 2 linhas em 2000, 2001 e 2004 (\"calculada (só a final)\"); as finais das páginas do ano como antes. Resta só a diferença de 2007 (gols 0 e 0 em vez de vazio, ver OC5-N01). {F}"),
("COKC-009", "corrigido", f"documentar.py: a ficha cok-copa.md diz \"1950 a 1997: sem a informação\" e \"não se aplica\" (sem linhas vazias) e a Identidade lê coleta/cok-1/clubes_cok.py com a docstring; sam/asa/tga/tuv-copa idem. {F}"),
("SAMC-001", "corrigido", f"1999: as 4 quartas e a final Moata'a x Moaula United (08/12) agora \"vit_m\"/\"vit_v\" (2+3), placar vazio, vencedor da final = campeão Moaula; os 3 \"wo\" de 2005 (w/o de verdade) ficam. {F}"),
("SAMC-002", "corrigido", f"1998, 2002 e 2014 com uma linha (o campeão, \"só o campeão (lista de campeões)\"). {F}"),
("ASAC-001", "corrigido", f"final de 2014 Utulei Youth 2-1 Lion Heart em 2014-11-29, com a nota sobre o \"sábado, 28/11\" da FFAS. {F}"),
("ASAC-002", "corrigido", f"final de 2013 FC SKBC 3-2 Taputimu Youth (14/12) com estadio \"Pago Park\", cidade \"Pago Pago\" e gols_texto \"Gun Kang 3 (pên.)\". {F}"),
("TGAC-001", "corrigido", f"D-170 aplicada: sim. Oitavas 2020-11-28 Lotoha'apai United x Nukuhetulu \"emp\" com pênaltis 4-5 e a nota da D-170; a classificação (Nukuhetulu 8º quartas, Lotoha'apai 9º) agora bate. Detalhe: a observação repete \"empate sem placar conhecido\" duas vezes. {F}"),
("TGAC-002", "aberto", f"pacote igual: final 2011-07-16 Marist 4-3 Lotoha'apai com a nota \"o 4-3 pode incluir os pênaltis\". O motivo da coleta é só meio verdadeiro: o site está fora do ar, mas o Wayback tem a página (web.archive.org/web/20190719173843/https://www.tongafootball.to/archives-285/, TFA 18/07/2011): Marist 2-1 no intervalo, Lafaele Moala empatou aos 15 do 2º tempo, \"the dead lock could not be broken even after extra time\", \"An additional 2 goals to Marist from the penalty shoot out... Final score 4-3\" = 2-2 (prorrogação) e pênaltis 2-1 Marist; a archives-395 (12/07/2011) confirma as semifinais 2-1 e 5-2. Falta gravar 2-2 com pênaltis 2-1 para o Marist e a nota. Cópias em data/cache/revisao/RC6/OC5/. {A}"),
("TGAC-003", "corrigido", f"final de 1988 Ngele'ia 3-3 Navutoka em 1988-08-06. {F}"),
("TGAC-004", "corrigido", f"finais de 1985 (Ngele'ia x Houmakelikao) e 2002 (Ngele'ia x Ma'ufanga, 26/10) agora \"vit_m\", placar vazio, vencedor = campeão; o w/o de 2009 (Ha'amoko United B x Longoteme) fica \"wo\". {F}"),
("TGAC-005", "corrigido", f"uma linha (o campeão) em 1981-1984, 1986, 1987, 1989 e 2003. {F}"),
("TUVC-001", "corrigido", f"D-75 aplicada: sim. artilheiros.csv vazio (saíram Kelesoma 5 e Nathan 5 de 2020); autores ficam no gols_texto. O texto gerado (docs/coleta/tuv-copa.md e a ficha) ainda diz \"artilheiros de 2020 pela linha Topscorers\" (OC5-N02). {F}"),
("TUVC-002", "corrigido", f"finais de 2020 (Tofaga x Manu Laeva, 10/10) e 2023 (Ha'apai United x Tofaga, 30/09) agora \"vit_m\", placar vazio, vencedor = campeão. {F}"),
("SOLC-001", "corrigido", f"volta das quartas 2012-08-08 KOSSA 0-3 Koloale com a nota \"1-4 e 0-3 (4-4): o KOSSA passou pelos gols fora (SOLC-001)\". {F}"),
("FIJC-001", "corrigido", f"1991 semifinal Ba FC x Nasinu e 2011 semifinal Labasa x Lautoka (13/06) \"vit_m\", 2011 grupos Navua x Labasa (10/06) \"vit_v\"; placar vazio; nenhum \"wo\" na fij-copa. {F}"),
("FIJC-002", "aberto", f"pacote igual (semifinais e final no mesmo dia de 2000 a 2012, ex.: 2004-06-14, 2012-05-20); a coleta deixou aberto pedindo imprensa: motivo verdadeiro. 3ª fonte por 10 min: Fiji Sun (\"Ba chase first Fiji FACT title since 2010\") e oceaniafootball.com (archives-5375, de 2014) só dão placar e estádio, nenhuma data das semifinais e finais de 2000-2012. {A}"),
("NCLC-001", "corrigido", f"1991: observação \"o vice aparece como AS Magenta Le Nickel, fusão temporária ... (contado como AS Magenta)\"; campeão JS Baco, vice AS Magenta. {F}"),
("NCLC-002", "corrigido", f"Croix Bleue: região Nord, cidade Ponérihouen no clubes.csv da ncl-copa e da ncl-1 (antes Sud/Nouméa). {F}"),
("NCLC-003", "corrigido", f"final de 2010 AS Magenta 2-1 Gaïtcha FC em 2010-08-14, com a nota de Les Nouvelles Calédoniennes (12 e 16/08/2010). {F}"),
("NCLC-004", "aberto", f"os 17 \"bt\"/\"lt\" agora \"vit_m\"/\"vit_v\" (6+11), placar vazio (1999, 2001, 2002, 2011 as 4 quartas e 2 semifinais, 2012, 2013); o único \"wo\" que sobrou é W.O. de verdade (2013 ES Maréenne x Espadons de Bélep). Falta o 18º: 2003/04 US Gélima x AS Poum continua \"awd\" sem placar (a nota já diz \"vitória do US Gélima, placar desconhecido\"); a parte 1 o deixou para depois e a parte 5 não fez. {A}"),
("NCLC-005", "corrigido", f"as 44 edições de 1954 a 1998 com 2 linhas (campeão e vice, \"calculada (só a final)\"), como a fij-copa e a ncl-copa de 2010. {F}"),
("NCLC-006", "corrigido", f"final de 1988-10-16 Wé-Luécilla 1-0 CA Saint-Louis com a observação \"data: RSSSF newcal88\" (e 1985 com \"data: RSSSF newcal85\"). {F}"),
("NCLC-007", "corrigido", f"D-171 aplicada: sim. \"AS Wet\" (2002, 2004/05, 2012) entra no AS Wetr (Sud) na ncl-copa, ncl-1 e ncl-2; o \"ES Wetr\" de 2008/09 (0-5 Gaïtcha, 14/02/2009) é clube à parte (Îles Loyauté/Lifou), como a D-171 manda; as 3 competições usam a mesma regra. {F}"),
("TAHC-001", "corrigido", f"2005: as 4 voltas sem data, com \"data entre 9 e 11/04 (RSSSF: Apr 9-11)\" e \"entre 6 e 8/05 (RSSSF: May 6-8)\"; idas 2005-02-25 e 2005-04-22/24 mantidas; os 3 jogos repetidos e os 6 clubes com 2 jogos no dia sumiram da varredura; 2003 (quartas, Apr 23-27) e 2006 (oitavas, Feb 24-26) com a mesma nota. Leitor comum (rsssf_oce.py) mudado. {F}"),
("TAHC-002", "corrigido", f"observação de 2000: \"a RSSSF põe o AS Pirae perdendo nas oitavas (Central Sport (Div 1) 2-1 AS Pirae) e jogando a semifinal e a final, que ganhou (contradição da página; TAHC-002)\"; o jogo fica. {F}"),
("TAHC-003", "corrigido", f"regra (r\"^a s p t$\", \"AS PTT\") em clubes_copa.py; \"ASPT\" sumiu do clubes.csv; os 3 jogos de 1969/70 e 1970 agora com o AS PTT (nomes_fonte rsssf:A.S.P.T.:1969-1970). A docstring de clubes_copa.py e a ficha ainda dizem \"ASPT ... como a RSSSF\" (OC5-N02). {F}"),
("TAHC-004", "corrigido", f"os 47 \"wo\" agora 31 \"vit_m\" + 16 \"vit_v\", placar e gols vazios; as 6 finais (1977, 1979 Central Sport x Pirae; 1986 AS PTT x Pirae; 1990, 1992 Vénus x Pirae; 1996 Pirae x Dragon) com vencedor = campeão e classificação 1º/2º com gols em branco; nenhum \"wo\" na tah-copa. {F}"),
("TAHC-005", "corrigido", f"as 6 datas da FTF: semifinais 2016/17 em 2017-05-24; quartas 2019/20 Vénus x Tohiea e Tiare Tahiti x Pirae em 2020-02-19, Central Sport x Taravao e Jeunes Tahitiens x Mataiea em 2020-02-28; nota \"data da FTF; a RSSSF dá ...\". {F}"),
("TAHC-006", "corrigido", f"\"Oitavas de final\" em 2016/17, 2017/18, 2018/19, 2019/20, 2021, 2023 e 2024 (56 jogos), no partidas e no fases.csv (e no formato de 2018/19); nenhuma fase de 8 jogos antes das quartas com outro nome. {F}"),
("TAHC-007", "corrigido", f"semifinal 2005-04-24 AS Tiare Tahiti 2-3 AS Pirae com gols_texto \"; Walea Kalama (2)\" (sem os \"?\"). {F}"),
("TAHC-008", "corrigido", f"1 linha nas 19 edições só com o campeão (1938, 1945, 1946, 1971-1976, 1978, 1980-1983, 1987, 1989, 1991, 1994, 1998) e 2 nas 33 só com a final (1947-1968, 1977, 1979, 1984-1986, 1988, 1990, 1992, 1995-1997), \"calculada (só a final)\". {F}"),
]
N = [
("OC5-N01", "cok-copa", "B classificação (final sem placar)", "2007", "Nikao Sokattak; Tupapa Maraerenga",
 "pacote: 2007 (só a final, Nikao Sokattak x Tupapa Maraerenga \"vit_m\", sem placar) com a classificação \"calculada (fase alcançada, pontos, saldo, gols pró)\": Nikao J1 V1 GP 0 GC 0 e Tupapa J1 D1 GP 0 GC 0",
 "A regra única da classificação mínima (rsssf_oce.classificacao_minima, parte 1 de 23/12: \"a final sem placar conhecido fica com os gols em branco\") deixa gols_pro/gols_contra vazios nas finais \"vit_m\" da tah-copa (1977, 1979, 1986, 1990, 1992, 1996) e da tga-copa (1985, 2002); a cok-copa 2007 passa pela conta geral e grava 0 e 0, como uma vitória sem gols. É a única edição só com a final e sem placar com números (script revisao/RC6/OC5/checar_classif_minima.py) | SUGESTÃO: na cok-copa, as edições só com a final vindas da página do ano pela classificacao_minima(), ou ao menos gols em branco em 2007; fonte: data/coleta/tah-copa/pacote/classificacao_final.csv (1977) e docs/coleta/pedidos-oceania.md (parte 1, item 5); mexer em: coleta/cok-copa/importar.py (montagem do classificacao_final.csv)",
 "data/coleta/cok-copa/pacote/classificacao_final.csv", "baixa", "coleta-oceania", "aberto"),
("OC5-N02", "tuv-copa", "A documentação desatualizada", "2020; 2023 (tuv-copa); 1969/70; 1970 (tah-copa)", "Kelesoma; Nathan; AS PTT",
 "pacote: docs/coleta/tuv-copa.md (gerado por coleta/tuv-copa/importar.py, linhas 378-380) ainda diz \"bt (finais de 2020 e 2023): resultado sem placar (`wo`...)\" e \"artilheiros de 2020 pela linha Topscorers da RSSSF (5 gols...)\", e a ficha coleta/comum-oceania/documentacao/tuv-copa.md (linha 243) \"Artilheiros de 2020 pela linha 'Topscorers' (5 gols)\"; na tah-copa, a docstring de coleta/tah-copa/clubes_copa.py (linha 9) e a ficha tah-copa.md (linha 338) dizem \"ASPT e ASTG como a RSSSF\"",
 "O pacote já não tem artilheiros de 2020 (TUVC-001, D-75), as finais são \"vit_m\" (TUVC-002) e o ASPT é o AS PTT (TAHC-003): o texto contradiz os dados | SUGESTÃO: trocar as frases por \"finais de 2020 e 2023 sem placar: vit_m\", \"artilheiros de 2020 fora (fonte única que a página contradiz, D-75)\" e \"ASPT = AS PTT (aka A.S. Postes)\"; fonte: data/coleta/tuv-copa/pacote/artilheiros.csv e data/coleta/tah-copa/pacote/clubes.csv; mexer em: coleta/tuv-copa/importar.py (bloco \"## Decisões\" e o texto da ficha) e coleta/tah-copa/clubes_copa.py (docstring)",
 "docs/coleta/tuv-copa.md ; coleta/tah-copa/clubes_copa.py", "baixa", "coleta-oceania", "aberto"),
]
ent = [r["id"] for r in csv.DictReader(open(os.path.join(S, "RC6", "abertos_OC5.csv"), encoding="utf-8"))]
assert len(R) == 38 and sorted(ent) == sorted(x[0] for x in R), set(ent) ^ set(x[0] for x in R)
ordem = {i: n for n, i in enumerate(ent)}
R.sort(key=lambda x: ordem[x[0]])
with open(os.path.join(S, "RC6", "reconf_OC5.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"]); w.writerows(R)
with open(os.path.join(S, "RC6", "novos_OC5.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"])
    w.writerows(N)
print(Counter(x[1] for x in R))
