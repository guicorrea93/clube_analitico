"""RC6/CC9: grava SCRATCH/RC6/reconf_CC9.csv e novos_CC9.csv (notas da reconferência, escritas à mão abaixo).
Uso: python revisao/RC6/CC9/gera_saidas.py"""
import csv
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")
S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
R = "banco/site: falta recarga"
N = "no ar: não"
reconf = [
    ("ATG1-001", "corrigido", f"pacote 56be6d25: 1997/98 Swamp 9º (18 J, 17) e Hoppers 10º (16 J, 8) rebaixados; 1998/99 Attackers 9º e Glanvilles 10º rebaixados (nota da ordem); 1999/00 Liberta rebaixado e Bassa sem marca com a nota da Qualifying Playoff 2000; 2002/03 Freemansville, Aston Villa (ex-Villa Lions), Liberta e Lion Hill rebaixados; 2022/23 Liberta 16º rebaixado ('the bottom-2'); os marcados de antes continuam; {R}"),
    ("ATG1-002", "corrigido", f"D-137 aplicada: sim; Celtics sai, Smitty com rsssf:Goldsmitty:2009, Smitty:2010, Celtics:2012 e ogol:Goldsmitty Celtic:2009-2012; rebaixado de 2012/13 = Smitty; {R}"),
    ("ATG1-003", "aberto", f"D-138 aplicada: parcial; Villa Lions e Aston Villa juntos em 'Aston Villa (Antígua)' (St. John's; títulos 1983/84 e 1985/86; o de 1974/75 no mesmo clube), mas a dúvida de 1974/75 (D-138 b: 'com a dúvida na observação') está só no relatório (docs/coleta/atg-1.md, EXPLICACOES['1974/75']); no pacote a observação da edição 1974/75 e a linha do clube estão sem ela; {N}"),
    ("ATG1-004", "corrigido", f"1997/98: Empire, English Harbour (18 J, 29 pts), SAP, Bassa, Swamp 9º e Hoppers 10º; Parham, Liberta, Glanvilles e Old Road só nos jogos (lista D-38); 1998/99 Attackers e Glanvilles como linhas sem números; {R}"),
    ("ATG1-005", "corrigido", f"1999/00 igual à sugestão: Empire 18 J 14-4-0 34-9 46; English Harbour 18 8-4-6 16-23 28; Jennings 16 5-6-5 16-16 21; Parham 16 5-5-6 21-12 20; conferência 3 tabelas ok, 0 divergentes; {R}"),
    ("ATG1-006", "corrigido", f"15 jogos 'emp' sem placar com 'empate sem placar conhecido (a página diz só drw)': 7 em 1999/00, 5 em 2000/01, 1 em 2001/02, 2 em 2002/03; {R}"),
    ("ATG1-007", "corrigido", f"1998/99 Parham 2-0 Liberta awd ('awarded 2-0 to Parham, originally draw'); 1999/00 Parham x Liberta W.O. com o Parham vencedor na observação; {R}"),
    ("ATG1-008", "corrigido", f"os 5 jogos sem nota alheia (Old Road 3-2 Attackers, English Harbour 3-2 SAP, SAP 1-2 Aston Villa, SAP 1-0 Parham, Glanvilles 0-2 Grenades); as 8 notas completas (ex.: All Saints 3-4 Empire 'abandoned ... result apparently stood'); 2014/15 Ottos x Old Road, Hoppers x Urlings e SAP x Parham em 2015-01-25; {R}"),
    ("ATG1-009", "corrigido", f"D-139 aplicada: sim; 2011/12 com 90 jogos fonte 'ogol', só o placar, data vazia e a data/rodada do ogol na observação (como o recado pediu); classificação = tabela da RSSSF (Old Road 42); diferença de 1 gol na observação da edição; {R}"),
    ("ATG1-010", "aberto", f"feito: vice 1983 Empire, 3º 1984/85 Tryum, 1985/86 Tryum 9º rebaixado; falta: Empire (1983/84) e Tryum (1994/95) rebaixados sem posição, hoje só na observação da edição (o banco exige posição: é do agente 1, banco-painel); {N}"),
    ("ATG1-011", "corrigido", f"artilheiros.csv 0 -> 7: 2000/01 e 2001/02 Conrad Whyte (21, 26), 2002/03 Rackley Thomas 20, 2004/05 Peter Byers 18, 2006/07 Ranjae Christian 15, 2008/09 Stefan Smith 17, 2024/25 Raheem Deterville 19 (grafia da RSSSF na fonte); {R}"),
    ("ATG1-012", "corrigido", f"2022/23, 2023/24 e 2024/25 com 'Primeira fase' + 'Fase final' (grupos: 4, 3 e 2; 2022/23 A a D com 6 jogos cada); classificação geral igual; {R}"),
    ("ATG1-013", "corrigido", f"1997/98 os 5 da 'Round 11 [Nov 26-30]' e 2001/02 os 7 da 'Round 18? [Jan 4-7]' sem data, com 'data entre ...'; os jogos de 1997/98 depois da rodada 12 sem rodada; a regra foi estendida às 41 ligas (decisão de 23/12), mas os 'bt/lt' ficaram sem a nota (CC9-N01); {R}"),
    ("ATG1-014", "corrigido", f"tabelas_publicadas 1997/98 com grupo vazio (não mais 'Parham Ppd English Harbour'); jogo adiado fora, com nota no relatório; {R}"),
    ("ATG1-015", "corrigido", f"clubes.csv: Pan Am Jets rsssf:Arsenal:1962, Parham FC rsssf:J and J Construction:1989, Atomic/Liberta FC/Supa Stars com rótulo rsssf (sem 'wikipedia:'); {R}"),
    ("ATG1-016", "corrigido", f"cidade: Swamp = Old Road, West Ham (Antígua) = Point, Aston Villa (Antígua) = St. John's; {R}"),
    ("ATG1-017", "corrigido", f"edicoes: pontos_vitoria vazio nas edições só com o campeão; 2019/20 com fonte 'RSSSF (antig2020)' e conferida; ficha regerada em 56be6d25 ('No banco: sim; commit 56be6d25', 'menos' e 'mais jogos' separados, fases de 2022/23 a 2024/25 listadas); detalhe: a ficha mostra '1961 a 1973: ' em branco em vez de 'desconhecido'; {R}"),
    ("ATG1-019", "corrigido", f"D-140 aplicada: sim; 2000/01 Police e Lion Hill sem marca, com a contradição antig01 x antig02 na observação da edição; {R}"),
    ("ATG1-020", "corrigido", f"fica o 4-2 da RSSSF com a observação da divergência (ogol e en dão 3-2; falta 3ª fonte), o caminho 'sem ela' da sugestão; 3ª fonte tentada por 10 min: betexplorer indisponível no Brasil, soccerway sem os jogos; {R}"),
    ("VIN1-001", "corrigido", f"D-143 aplicada: sim; 2003/04 = só a final Samba 1-0 Hope (30/04/2004, Victoria Park, Bevan Burgin 15', Searchlight), campeão Samba, vice Hope; 2004/05 = tabela da stvin06 (Hope 16 J 40; System 3 16 10-2-4 27-17 32) e 44 jogos (grade + System 3 com ano 2005, 'mando não informado'), sem duplicata (varredura 0); 2005/06 saiu; detalhe: num_clubes de 2003/04 = 2 (CC9-N02); {R}"),
    ("VIN1-002", "corrigido", f"2016: Jugglers (11º) e Prospect United (12º) rebaixados, com Parkside e Doves (4 no total); {R}"),
    ("VIN1-003", "corrigido", f"2016: 5 Jebelle, 6 Sion Hill, 7 Avenues, 8 BESCO Pastures, 9 Greggs, 10 SV United, números de abril e a nota do Searchlight em cada linha; {R}"),
    ("VIN1-004", "corrigido", f"2013/14: 3 System 3, 4 Camdonia, 5 Jebelle, 6 Layou, 7 Hope, 8 Prospect e o resto pelas zonas; Jebelle 0-3 Avenues (19/01/2014, Searchlight; não é mais W.O.) e Camdonia 8-2 Layou (17/01/2014) no pacote; {R}"),
    ("VIN1-005", "corrigido", f"D-144 aplicada: sim; 2014/15 com 77 jogos do ogol (Primeira fase A 21 + B 28, Fase final 28), data com o aviso 'data do ogol (a da rodada...)'; Hope campeão, vice Camdonia Chelsea, 3º System 3; num_clubes 16; K&R Strikers fora, com nota; {R}"),
    ("VIN1-006", "corrigido", f"2012: vice BESCO Pastures 16 pts e 3º Layou 15 pts (8 J), Carib Warriors só na nota; 2010/11: Avenues 11 J 29, System 3 4º 20, Jebelle 5º, BESCO 8º 12, num_clubes 12; {R}"),
    ("VIN1-007", "corrigido", f"artilheiros.csv vazio (saíram as 2 linhas de 2010/11 por contagem); {R}"),
    ("VIN1-008", "corrigido", f"2018/19 Camdonia Chelsea x Bequia United de 09/03/2019 como 'emp' sem placar, com 'empate sem placar conhecido'; 2018/19 127 -> 128 jogos; {R}"),
    ("VIN1-009", "aberto", f"falta o código de 'vitória sem placar' do agente 1 (LCA1-007): os 9 'bt/lt' de 2018/19 seguem resultado_especial=wo, todos com a observação 'vitória do X sem placar conhecido (a página diz só quem venceu)' (conferido); o de 19/01/2014 já tem placar 0-3; {N}"),
    ("VIN1-010", "corrigido", f"2024/25 SV United x Avenues 0-3 com 'awarded 0-3; originally 4-2, SV United fielded ineligible player'; Jebelle x Hope sem observação; {R}"),
    ("VIN1-011", "corrigido", f"2009/10 (2 jogos) e 2017 (5 jogos) sem data, com 'data entre 14/11/2009 e 15/11/2009' e 'data entre 22/07/2017 e 23/07/2017'; replay Prospect 0-4 Camdonia sem data, com 'data provável 12/01/2014'; {R}"),
    ("VIN1-012", "corrigido", f"1998/99: fase 'Semifinal' (mata_mata, jogo_unico) com a dúvida 'Semifinals (?)' nos 2 jogos; {R}"),
    ("VIN1-013", "corrigido", f"clubes.csv: Eagles 'rsssf:Eagles:1961'; {R}"),
    ("VIN1-014", "aberto", f"feito: docstring de outras_fontes.py (São Vicente) e a ficha regerada ('No banco: sim; commit 56be6d25'); falta na ficha (documentar.py, comum): a seção 3 ainda diz 'campeão e vice, com a lista de campeões da Wikipédia' (conferência não feita) e 'Edições com menos jogos que o esperado: nenhuma' com 9 edições de jogos incompletos; {N}"),
]

N01_PAINEL = ("pacote: 12 jogos 'bt/lt' (resultado_especial=wo) perderam a data e ficaram SEM a nota 'data entre ...' (a observação só diz "
              "'vitória do X sem placar conhecido'): 2000/01 rodada 9 (era 2000-11-03) Bassa x Jennings United, SAP x Bullets, Empire x Lion Hill Spliff; "
              "rodada 10 (era 2000-11-17) Lion Hill Spliff x Bullets, Parham FC x SAP, Bassa x English Harbour; rodada 13 (era 2000-12-16) English Harbour x Lion Hill Spliff; "
              "rodada 17 (era 2001-01-12) Empire x Parham FC; rodada 22 (era 2001-02-17) Police (Antígua) x Parham FC, Jennings United x Bassa; "
              "2002/03 (era 2002-12-07) Freemansville x Lion Hill Spliff e (era 2002-12-14) Liberta Black Hawks x English Harbour. "
              "E 2000/01 Empire 0-3 Lion Hill Spliff (awd) ficou com a nota de intervalo no meio da nota da página: "
              "'...ineligible; data entre 17/02/2001 e 18/02/2001 (a página dá só o intervalo) player Empire (C.Whyte); award apparently later revoked'")
N01_FONTE = ("antig01 l.136 'Round 10 [Nov 17-20]', l.244 'Round 22 [Feb 17,18]' (e as rodadas 9, 13 e 17 com intervalo); antig03 '[Dec 7,8]' e '[Dec 14,15]': "
             "pela regra de 23/12 (decisão do Guilherme, ATG1-013) a data sai e entra 'data entre ...'; nos 'bt/lt' a data sai e a nota não entra (jogo sem data e sem motivo). "
             "O mesmo aparece em outras ligas (revisao/RC6/CC9/datas_sem_nota_concacaf.txt: ber-1 1, cub-1 7, dma-1 1, dom-1 2, lca-1 1 W.O.; pur-1 2) "
             "| SUGESTÃO: pôr 'data entre dd/mm/aaaa e dd/mm/aaaa (a página dá só o intervalo)' também na observação dos 'bt/lt' (junto de 'vitória do X sem placar conhecido'), "
             "e a nota de intervalo DEPOIS da nota da página juntada (Empire x Lion Hill: 'awarded 0-3; originally 9-1; ineligible player Empire (C.Whyte); award apparently later revoked; data entre 17/02/2001 e 18/02/2001 ...'); "
             "fonte: https://www.rsssf.org/tablesa/antig01.html ; https://www.rsssf.org/tablesa/antig03.html ; "
             "mexer em: coleta/comum-concacaf/rsssf_concacaf.py (nota de intervalo, ~l.565) e coleta/atg-1/importar.py (observação dos 'bt/lt', ~l.346, que descarta x.nota quando é 'bt'/'lt')")
N02_PAINEL = ("pacote: edicoes.csv 2003/04 (Guinness National Club Championship 2004) com num_clubes = 2 (só os finalistas); "
              "a observação da mesma edição diz '28 clubes'. Em b4f244c8 era 9")
N02_FONTE = ("Searchlight de 30/04/2004 e 07/05/2004 (citados na D-143): a '2004 Guinness National Club Championship' teve 28 clubes (fev. a abr. de 2004); "
             "em 2010/11 e 2014/15 a coleta já usa NUM_CLUBES pela imprensa | SUGESTÃO: num_clubes = 28 em 2003/04 (NUM_CLUBES, como em 2010/11), "
             "com a nota de que só a final está no pacote; fonte: https://www.searchlight.vc/sports/2004/05/07/samba-snuffs-out-nemwil-hope/ ; "
             "mexer em: coleta/vin-1/importar.py / explicacoes.py (NUM_CLUBES['2003/04'])")
novos = [
    ("CC9-N01", "atg-1", "C datas (intervalo) nos W.O. 'bt/lt'", "2000/01; 2002/03",
     "Bassa; SAP; Empire; Lion Hill Spliff; Parham FC; English Harbour; Police (Antígua); Jennings United; Freemansville; Liberta Black Hawks",
     N01_PAINEL, N01_FONTE, "https://www.rsssf.org/tablesa/antig01.html ; https://www.rsssf.org/tablesa/antig03.html", "baixa", "coleta-concacaf", "aberto"),
    ("CC9-N02", "vin-1", "A número de clubes", "2003/04", "—", N02_PAINEL, N02_FONTE,
     "https://www.searchlight.vc/sports/2004/05/07/samba-snuffs-out-nemwil-hope/", "baixa", "coleta-concacaf", "aberto"),
]
with open(S + r"\reconf_CC9.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(reconf)
with open(S + r"\novos_CC9.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    w.writerows(novos)
ids = [r["id"] for r in csv.DictReader(open(S + r"\abertos_CC9.csv", encoding="utf-8"))]
assert len(ids) == len(reconf) and sorted(ids) == sorted(r[0] for r in reconf), set(ids) ^ {r[0] for r in reconf}
print(len(reconf), Counter((r[0][:4], r[1]) for r in reconf))
