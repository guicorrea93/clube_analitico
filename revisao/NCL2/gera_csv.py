"""Revisão NCL2 (23/12/2026): grava SCRATCH/RC6/achados_NCL2.csv (1ª revisão da ncl-2). Uso (raiz): python -I revisao/NCL2/gera_csv.py"""
import csv
import os

SCRATCH = (r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub"
           r"\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6")
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
       "quem_corrige", "situacao"]
C = "ncl-2"
ROWS = [
    ["NCL2-001", C, "E identidade", "2002/03-2010, 2013-2026", "AS Wet / AS Wetr",
     "Dois clubes: 'AS Wet' (PH Sud até 2010; região Sud) e 'AS Wetr' (de 2013 em diante; região Îles Loyauté, cidade Lifou). O mesmo "
     "acontece na ncl-1 (AS Wetr da Super Ligue 2013-2023, Lifou) e na ncl-copa (AS Wet até 2012, AS Wetr de 2013).",
     "O AS Wetr da Super Ligue é da Grande Terre, não de Lifou: (1) newcal2013, a tabela marca '[Lifou]' só no SC Ne Drehu e no AS Qanono, "
     "e o Qanono (8º) cai como 'the worst club from Lifou', enquanto o AS Wetr (9º) fica; (2) newcal2016: 'the two clubs des Iles (i.e. "
     "not from Grande Terre, viz. SC Ne Drehu and Horizon Patho)', com o AS Wetr em 7º; (3) newcal2026: o AS Wetr joga a PH Sud; (4) "
     "newcal08: 'AS Wet [aka AS Wetr]' na PH Sud; newcal2009/2010: 'AS Wetr' na PH Sud, e 'AS Wetr 2' numa divisão de Nouméa de 2009. "
     "O 'ES Wetr'/'Entente Wetr' da liga de Lifou (newcal08, newcal09, newcal2009) é outro clube. | SUGESTÃO (decisão NCL2-D1): um "
     "clube só 'AS Wetr' (Grande Terre, região Sud, cidade vazia ou Nouméa se houver fonte), com 'AS Wet' como nome de fonte, na ncl-2, "
     "na ncl-1 e na ncl-copa; o 'ES Wetr' de 2009 da copa fica à parte; mexer em: coleta/ncl-2/clubes_ncl2.py (regras '^(as )?wetr?$' "
     "até 2012 e '^(as )?wetr$' de 2013), coleta/ncl-copa/clubes_copa.py (ANTES e CIDADE do AS Wetr) e coleta/ncl-1/ (clubes).",
     "https://www.rsssf.org/tablesn/newcal2013.html ; https://www.rsssf.org/tablesn/newcal2016.html ; "
     "https://www.rsssf.org/tablesn/newcal08.html ; https://www.rsssf.org/tablesn/newcal2026.html", "media", "coleta-oceania", "aberto"],
    ["NCL2-002", C, "C clube nas duas divisões", "2007/08", "Thio Sport",
     "PH Sud, 20/10/2007: AS Wet 2-0 Thio Sport (observação 'RSSSF: [?]').",
     "O Thio Sport jogou a Division d'Honneur de 2007/08 (ncl-1: 6º, grupo do rebaixamento; newcal08 linhas 82 e 282). Não está na "
     "tabela nem em outro jogo da PH Sud. A própria RSSSF marca o jogo com '[?]'. Não é jogo da PH (pode ser amistoso ou copa). O "
     "'AS Wet 1-0 JS Maré [?]' do dia 27/10 tem a mesma marca, mas o JS Maré joga a PH Sud. | SUGESTÃO: tirar o AS Wet x Thio "
     "Sport da PH (ou gravar 'n/p' com a nota), e manter o x JS Maré com a nota; fonte: newcal08, linha 758; mexer em: "
     "coleta/ncl-2/importar.py (CORRECOES/ignorar linha).",
     "https://www.rsssf.org/tablesn/newcal08.html", "media", "coleta-oceania", "aberto"],
    ["NCL2-003", C, "C vitória sem placar", "2002-2010", "",
     "64 jogos 'bt'/'lt' (a RSSSF diz só quem venceu) gravados como 'wo' sem gols. Na tela, vai aparecer W.O. em jogos que foram "
     "disputados.",
     "Mesmo defeito do CIV1-014 e do LCA1-007: 'bt' na RSSSF é 'beat', vitória de placar desconhecido, não ausência. Os W.O. de verdade "
     "('forfait', 'dns', 'awarded') já estão separados ('awd' ou 'W.O.: vitória sem placar; RSSSF: [forfait ...]'). | SUGESTÃO: um "
     "resultado próprio (ex.: 'vit' sem gols, como o 'emp' do 'drw'), que o painel mostra como 'vitória (placar desconhecido)'; mexer "
     "em: o leitor comum da Oceania (rsssf_oce, tradução de 'bt'/'lt') e o carregador/painel para o novo código.",
     "https://www.rsssf.org/tablesn/newcal02.html (ex.: rodada 6 da PH Nord, ASLN Kouaoua bt FC Koh)", "baixa", "coleta-oceania", "aberto"],
    ["NCL2-004", C, "E identidade", "2026", "ES Nengone / CS Nengone",
     "'ES Nengone' da PH Maré de 2026 juntado ao 'CS Nengone' da copa (2023-2026).",
     "A mesma página (newcal2026) escreve 'CS Nengone' na copa (Trio Sport 3-2 CS Nengone, 17/05) e 'ES Nengone' na PH Maré; nenhuma "
     "fonte diz que são o mesmo clube. Há também a 'Entente Sportive de Maré' (newcal2009, 3º nível de Nouméa; a ES Maréenne da copa), "
     "e 'ES' costuma ser 'Entente Sportive'. Pela regra do Pas Hamedan, sem prova fica separado. | SUGESTÃO (decisão NCL2-D3): 'ES "
     "Nengone' como clube à parte (Maré); mexer em: coleta/ncl-2/clubes_ncl2.py (regra '^(es|cs) nengone$').",
     "https://www.rsssf.org/tablesn/newcal2026.html", "baixa", "coleta-oceania", "aberto"],
    ["NCL2-005", C, "E identidade", "2008/09-2010", "FC Thuahaïck / SC Thuahaïck",
     "'FC Thuahaïck' (PH Sud 2008/09-2010) separado do 'SC Thuahaïck' da copa (2004-2005).",
     "Há um só Thuahaïck por ano nas páginas: 'SC Thuahaick' (newcal04), 'Thuahaick SC (D2)' (newcal05), 'Thuahaïck (D1)' e 'Thuahaick "
     "FC (D1)' (newcal06), 'Thuahaïck' (newcal07), 'FC Thuahaick' (newcal08), 'FC Thuahaïck' (newcal09, PH). A sequência sugere troca de "
     "SC para FC, mas nenhuma fonte diz isso, e o caso Wet/Wetr mostra que a mesma tribo pode ter dois clubes. | SUGESTÃO (decisão "
     "NCL2-D2): manter separado (Pas Hamedan), com a dúvida na observação do clube.",
     "https://www.rsssf.org/tablesn/newcal05.html ; https://www.rsssf.org/tablesn/newcal06.html ; "
     "https://www.rsssf.org/tablesn/newcal09.html", "baixa", "coleta-oceania", "aberto"],
    ["NCL2-006", C, "E identidade", "2002-2004/05", "ESN / Entente du Sud",
     "'ESN' (PH Sud 2002/03-2004/05) separado do 'Entente du Sud' (PH Sud 2002).",
     "newcal2009: o 'ESN' (9º, 16 jogos, linhas 690-757) e o 'Entente du Sud' (AS Nadoro 4-3 Entente du Sud, linha 775) jogam divisões "
     "diferentes no mesmo ano: são dois clubes. | SUGESTÃO: nada a mudar.",
     "https://www.rsssf.org/tablesn/newcal2009.html", "baixa", "coleta-oceania", "nao-e-erro"],
    ["NCL2-007", C, "A acessos e barragens", "2003/04-2023", "",
     "Promovidos na observação; barragens de 2016, 2018, 2019, 2022 e 2023.",
     "Wikipédia fr (temporadas da Super Ligue): os promovidos de 2003/04 (RS Koumac, Saint-Louis), 2004/05 (Stade Koniambo, Thio Sport), "
     "2016 (AGJP, JS Baco), 2017 (Trio Kedeigne, Thio Sport), 2019 (JS Baco, AS Kunié), 2020 (Dumbéa, Qanono, Poindimié), 2022 (Gaïca) "
     "e 2023 (CA Saint-Louis) batem. Os 7 jogos de barragem de 2016, 2022 e 2023 têm placar, mando e pênaltis iguais (2016: 0-1 e 2-0; "
     "2022: Dumbéa 3-1 Ponérihouen, Gaïca 2-1 Trio Kedeigne; 2023: Poindimié 1-2 Kunié, Saint-Louis 2-2 Wetr 5-4 pên., Waguelilo 0-5 "
     "Horizon Patho). A 2003/04 da fr também dá como promovidos o Gaïtcha e o ASLN Kouaoua, o que confirma o Gaïtcha como promovido de "
     "2002/03 (2º na tabela). | SUGESTÃO: nada a mudar.",
     "https://fr.wikipedia.org/wiki/Championnat_de_Nouvelle-Cal%C3%A9donie_de_football_2016 (e 2003-2004, 2004-2005, 2017, 2019, 2021, "
     "2022, 2023)", "baixa", "coleta-oceania", "nao-e-erro"],
    ["NCL2-008", C, "A coerência com a ncl-1", "2002-2026", "",
     "Clubes da PH (sem a barragem) x Super Ligue/DH da mesma temporada.",
     "revisao/NCL2/coerencia_divisoes.txt: só o Thio Sport de 2007/08 está nas duas (NCL2-002). Os que entram na ncl-1 vêm da PH (as "
     "exceções são das ilhas: Kirikitr, Qanono, Wédrumel), e os que saem da ncl-1 aparecem na PH seguinte quando há tabela. Os nomes são "
     "os da ncl-1 (nomes_parecidos.txt sem nenhum caso novo). | SUGESTÃO: nada a mudar.",
     "pacotes ncl-2 e ncl-1", "baixa", "coleta-oceania", "nao-e-erro"],
]
with open(os.path.join(SCRATCH, "achados_NCL2.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(CAB)
    w.writerows(ROWS)
print(len(ROWS), "linhas")
