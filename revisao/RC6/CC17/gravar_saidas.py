"""RC6/CC17: grava SCRATCH/RC6/reconf_CC17.csv (só o cabeçalho: o grupo não tem ids) e SCRATCH/RC6/novos_CC17.csv.
Uso: python revisao/RC6/CC17/gravar_saidas.py"""
import csv
S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
with open(S + r"\reconf_CC17.csv", "w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerow(["id", "situacao_nova", "nota"])
cab = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
       "quem_corrige", "situacao"]
L = [
    ["CC17-N01", "sur-1; cub-1; atg-1; vin-1", "C observação (nota da página no jogo bt/lt perdida)",
     "sur-1 2005/06; cub-1 2000/01, 2001/02, 2002/03; atg-1 2003/04, 2005/06; vin-1 2018/19", "vários (26 jogos)",
     "pacote: os vit_m/vit_v (antes 'wo', mesma observação em a66277554) têm só 'vitória do X sem placar conhecido (a página diz só "
     "quem venceu)', sem a nota do colchete da página. Ex.: sur-1 2005/06 Boma Star x Inter Moengotapoe vit_v, FCS Nacional x "
     "Transvaal de Paramaribo vit_m, Leo Victor x Boma Star vit_m; cub-1 2002/03 11/01/2003 Sancti Spíritus x Provincia de La Habana "
     "vit_m; cub-1 2000/01 Santiago de Cuba x Industriales (1999) vit_m; atg-1 2005/06 Aston Villa (Antígua) x Empire vit_m; vin-1 "
     "2018/19 20/01/2019 Pride and Joy x Camdonia Chelsea vit_m",
     "a página traz no colchete o placar provável ou a diferença: suri06 '[0-1?]', '[2-0 or 3-1?]', '[3-1 or 4-2?]', '[inferred; "
     "reported 2-3]', '[3-2?]', '[8-1 or 7-0?]', '[2-1 or 1-0?]', '[1-4 or 0-3?]', '[1-2 or 2-3?]' (9); cuba03 l.438 'Sancti "
     "Spíritus bt Provincia LH [awarded 3-0?]', cuba01 '[4-0?]', '[1-0?]', '[by 1 goal]', '[CHA did not score; by at least 2 "
     "goals]', cuba02 '[0-1?]' e '[later]', cuba03 '[Villa Clara scored at least 3 goals]' (9); antig04 '[Police scored 1 goal but "
     "lost]', antig06 '[by 2 goals]' x3 e '[by 4 goals?]' (5); stvin2018 '[0-1 or 0-2]', '[2-1?]', '[2-4?]' (3; o VIN1-009 já "
     "citava os dois últimos). A observação diz que a página dá 'só quem venceu', o que não vale para esses 26; o vencedor e o "
     "vit_m/vit_v estão certos (os 215 das 20 ligas conferidos na linha da página). Antigo, não é regressão do e0e2d069 | "
     "SUGESTÃO: levar a nota do colchete para a observação (ex.: 'placar provável 0-1 (a página: \"[0-1?]\")'; 'a página: "
     "\"[awarded 3-0?]\"'), sem gols e sem mudar o vit_m/vit_v (no cub-1 2002/03 o '[awarded 3-0?]', com '?', não basta para "
     "W.O.); fonte: https://www.rsssf.org/tablesc/cuba03.html ; https://www.rsssf.org/tabless/stvin2018.html ; mexer em: "
     "coleta/<slug>/importar.py (ramo x.nota in ('bt', 'lt'), a observação 'vitória do X sem placar conhecido') ou o leitor "
     "comum, para guardar a nota do colchete",
     "https://www.rsssf.org/tablesc/cuba03.html ; https://www.rsssf.org/tabless/stvin2018.html", "baixa", "coleta-concacaf",
     "aberto"],
    ["CC17-N02", "vin-1", "C observação ('before' lido como 'até')", "2017", "Bequia United; Volcanoes; Pride and Joy",
     "pacote: 2017 Bequia United x Pride and Joy e Volcanoes x Pride and Joy (stvin2017:68 e 111), sem data, ganharam em e0e2d069 "
     "a observação 'jogado até 18/04/2017 (a página: \"[before Apr 18; inferred from standings for Apr 19]\")' (regra comum do "
     "RC5-185, feita para '[until Feb 9]')",
     "stvin2017 l.67 e l.110: '[date unknown; before Apr 18; inferred from standings for Apr 19]': 'before Apr 18' é antes de "
     "18/04 (até 17/04), não 'até 18/04'; no '[until Feb 9]' da bah-1 o 'até' está certo; a citação da página na observação está "
     "certa | SUGESTÃO: para 'before', 'jogado antes de 18/04/2017' (ou 'até 17/04/2017'); 'until'/'till'/'by' ficam 'jogado "
     "até'; fonte: https://www.rsssf.org/tabless/stvin2017.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (~l.695-700, "
     "ramo '[until|till|by|before ...]')",
     "https://www.rsssf.org/tabless/stvin2017.html", "baixa", "coleta-concacaf", "aberto"],
]
with open(S + r"\novos_CC17.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(cab)
    w.writerows(L)
