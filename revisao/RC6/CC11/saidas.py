"""RC6 / CC11: grava SCRATCH/RC6/reconf_CC11.csv e novos_CC11.csv (notas da reconferência de 25/12/2026)."""
import csv

S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
F = "banco/site: falta recarga"
R = [
    ("SKN1-001", "corrigido", "pacote: do 3º para baixo pela tabela da fase final (fase \"Fase final\" no tabelas_publicadas): 2002/03 3 Garden 4 Cayon; 2004/05 3 Garden 4 Newtown; 2005/06 Village, St. Paul's, Garden, Newtown, Conaree, St. Peter's, Cayon; 2010/11 3 Conaree 4 Newtown; 2012/13 3 Village 4 Garden; 2015/16 3 St. Paul's 4 Newtown; 2019/20 Cayon, Garden, St. Peter's, Conaree; 2021/22 Garden, Village, St. Peter's, Cayon; 2023 UORJ, Cayon, Conaree, Newtown; conferido por script nas 23 edições com fase final (todas batem); D-02 aplicada: sim; " + F),
    ("SKN1-002", "corrigido", "pacote 2011/12: Cayon Rockets (8º) e Mantab (9º) sem a marca, nota \"não rebaixado: a página diz que foi mantido na divisão\" (stkitts2012 l.36 \"eventually retained\"); " + F),
    ("SKN1-003", "corrigido", "pacote: 1999 St. Peter's rebaixado (linha sem números, nota stkitts00 l.12); 2001/02 St. Peter's rebaixado e Blackburns sem a marca, com a nota \"a página dá rebaixado, mas jogou 2002/03\" (stkitts02 l.78); a linha do Blackburns, porém, ficou com posicao 3 (ver CC11-N01); " + F),
    ("SKN1-004", "corrigido", "pacote: 2002/03 Blackburns 7º, 2003/04 Cayon 7º, 2006/07 Cayon 9º, 2008/09 St. Thomas 10º, 2009/10 CFBC 9º e WAHS 10º, todos rebaixados com a nota da prova; " + F),
    ("SKN1-005", "corrigido", "pacote 2001/02: a tabela da 3ª rodada saiu do tabelas_publicadas, campeão e vice sem números, num_clubes 6 -> 7; Newtown, St. Paul's e Village ficam para a lista D-38 (jogaram e estão fora da classificação); a obs da edição ainda diz \"a classificação é a tabela publicada\" (texto, baixo); " + F),
    ("SKN1-006", "corrigido", "pacote 2001/02: saiu o Cayon 1-1 Garden de 23/09/2001 (jogos 13 -> 12); " + F),
    ("SKN1-007", "corrigido", "pacote: 2008/09 Conaree 2-2 Garden e Village 3-0 St. Thomas em 16/05/2009; Challengers 3-0 Parsons \"awd\" com \"não disputado; aparentemente dado ao Challengers United\"; 2019/20 Cayon 1-0 St. Peter's em 26/11/2019; observações sem o texto da data; " + F),
    ("SKN1-008", "corrigido", "pacote: notas inteiras em 1996 (\"...suspended for first match 1997 season\"), 1997 (\"...later points awarded to Cayon anyway\"), 2008/09 (\"St Thomas walked off\"), 2010/11 (\"Newtown walked off\"), 2013/14 (\"jersey clash; Newtown held responsible\") e 2025 (\"Security Forces forfeited\"); " + F),
    ("SKN1-009", "corrigido", "pacote 2001/02: os jogos de 23 e 24/02/2002 sem rodada; os dois W.O. da Round 1 do Final Four com rodada 1; o Garden 0-2 Cayon sem a obs \"Rockets\"; " + F),
    ("SKN1-010", "corrigido", "pacote: nome por época, sem patrocinador: \"Campeonato São-Cristovense\" até 1998, \"Premier Division\" de 1999 a 2006/07, \"SKNFA Premier League 2007/08\" (confere: stkitts08 \"Bmobile SKNFA Premier League\"), \"SKNFA Super League\" de 2008/09 a 2017/18, \"SKNFA Premier League\" de 2019/20 em diante (como a sugestão; mas a RSSSF, de stkitts2020 a stkitts2027, ainda diz \"SKNFA Digicel Super League\": ver CC11-N02); " + F),
    ("SKN1-011", "corrigido", "pacote: um clube só, \"Saddlers United\" (nomes_fonte rsssf:SPD United:2012-2016 e Saddlers United:2017-2023); o SPD United saiu do clubes.csv; o Saddlers FC de 2000/01 fica à parte; D-210 aplicada: sim; " + F),
    ("SKN1-012", "corrigido", "pacote: os 7 jogos (11/10/2015, 25/09/2016, 14/04/2018, 01/05/2018, 05/03/2021, 04/04/2021 e 14/07/2024) ficam com o placar da RSSSF e a obs \"a SKNFA (sknfa.com) dá X; fica o placar da RSSSF\"; " + F),
    ("SKN1-017", "corrigido", "pacote 1978: edição incompleta com a tabela de 9 clubes da página (Superstars 13, Newtown 12, Santos 11 ... Soho 3 e Chelsea 2 rebaixados), vice Newtown, 33 jogos (27 com placar + 6 bt; os 3 sem resultado ficam fora; contei 27 com placar na página, não 28), clube novo Soho; 1963 com o Rivals em 3º, sem números; " + F),
    ("SKN1-018", "corrigido", "pacote 2004/05: Newtown x St. Peter's (19/02/2005) e St. Paul's x St. Peter's (27/02/2005) como \"emp\" sem placar (jogos 23 -> 25); " + F),
    ("SKN1-019", "corrigido", "gols.csv: \"Orlando Mitchum\" em 2009/10, sem as aspas; 2008/09, 16/07/2009, Garden 0-3 St. Paul's com Blanchette 2', Hodge 25' e Isaac 66', e a obs \"também creditado ao Rasheed Hodge\"; " + F),
    ("NCA1-001", "corrigido", "pacote: rebaixados 1998/99 Matagalpa FC (10º, \"bottom team relegated\", nica99 l.244), 2006/07 Scorpión, 2007/08 América de Managua (com San Marcos e Jalapa), 2013/14 San Marcos FC (nica2014 \"Fox Villa promoted, San Marcos relegated\"); e mais 1988 Xilotepelt (nica88 l.17 \"Relegated: Xilotepelt\"; nica08 \"relegated in 1988\"), linha sem posição que o pacote grava com posicao 3 (D-134; para não aparecer como 3º no site depende do ATG1-010 do agente 1); " + F),
    ("NCA1-002", "corrigido", "pacote 2026 Clausura: Real Madriz 10º rebaixado, com a nota da La Prensa de 26/04/2026 e da Wikipédia es; " + F),
    ("NCA1-003", "corrigido", "pacote 2006/07: 9 Deportivo Bluefields 23 pts, 10 Scorpión 37-84 23 rebaixado, com a nota da linha \"-.\" da tabela acumulada (nica07); " + F),
    ("NCA1-004", "corrigido", "pacote 2026 Apertura: o San Marcos 0-3 Matagalpa de 24/10 fica awd, como na RSSSF, com a obs \"a Liga Primera (tabela de 03/12/2026, na Wikipédia es) conta 0-0, o placar de campo\"; a ordem final não muda (San Marcos 7º, Matagalpa 10º); " + F),
    ("NCA1-005", "corrigido", "artilheiros.csv vazio (saíram 2008/09, 2009/10, 2010/11 e 2013/14, contagem de fonte única); D-75 aplicada: sim; " + F),
    ("NCA1-006", "corrigido", "pacote: 1951, 1956, 1961, 1965, 1977 e 1980 com a obs \"a Wikipédia es/en chama esta edição de 1951-52 (...) (mesmo campeão); fica o rótulo da lista da RSSSF\"; " + F),
    ("NCA1-007", "nao-e-erro", "prova nova (3ª fonte): a Wikipédia en \"2023–24 Liga Primera de Nicaragua\", tabela do Apertura 2023 com fonte Soccerway, dá Masachapa 6-3-9 18-32, Real Estelí 13-3-2 37-9 e Matagalpa 4-5-9 23-27, igual à RSSSF e ao pacote; em 2025 Clausura a matriz da própria Wikipédia es bate com os 90 jogos do pacote (é a tabela da wiki que não fecha); fica a RSSSF; no ar: não (nca-1 fora do site)"),
    ("NCA1-009", "corrigido", "clubes.csv: os 13 clubes que só estão na lista com \"rsssf-lista:\" (nenhum \"wikipedia:\"); a blz-1 não tinha \"wikipedia:\" nem antes (lá o conserto é só no código); " + F),
    ("BLZ1-001", "corrigido", "pacote 2003: Jacintoville United 7º rebaixado, com a nota da belize04a \"Relegated 2003\" (confere: belize04a l.30); " + F),
    ("BLZ1-002", "corrigido", "pacote 2001/02: Lazio (7º) e Acros (8º) rebaixados, com a nota do Relegation Tournament (belize02 l.22-23, \"League to be reduced to 8 teams\", \"San Pedro qualified for 1st level 2002/03\"); o Jacintoville continua marcado; " + F),
    ("BLZ1-003", "corrigido", "pacote: o La Victoria saiu do clubes.csv; \"Nizhee Corozal\" tem nos nomes_fonte La Victoria 1991-1999, Corozal, Victory e Nizhee Corozal 2008-2009; títulos de 1991, 1991/92, 1993/94 e 2009 Clausura; D-222 aplicada: sim; " + F),
    ("BLZ1-004", "corrigido", "pacote: 2005/06 e 2006 com \"Benque Viejo DC United\" (nomes_fonte Benque Viejo United:2005-2006 e Benque DC United:2008); o Benque Viejo United de 2022 em diante fica à parte; D-223 aplicada: sim; " + F),
    ("BLZ1-005", "corrigido", "pacote: o Toledo Ambassadors saiu do clubes.csv; o vice de 2010 Apertura é o Freedom Fighters (nomes_fonte rsssf:Toledo Ambassadors:2010); D-224 aplicada: sim; " + F),
    ("BLZ1-006", "corrigido", "artilheiros.csv vazio (saíram 2003, 2007 e 2007/08); D-75 aplicada: sim; " + F),
    ("BLZ1-007", "aberto", "a coleta deixou aberto de propósito e o motivo é verdadeiro (falta 3ª fonte): fica o mando da RSSSF, e os 4 jogos (09/10 e 04/12/2016; 08/02 e 18/03/2017) já têm a obs \"a Wikipédia en dá o mando trocado\"; procurei por 10 min (Soccerway, Amandala) e só achei a mesma página da Wikipédia en (a tabela de hat-tricks dá FC Belize 6-1 (A) em 04/12/2016), que não é fonte independente; no ar: não"),
    ("BLZ1-008", "corrigido", "a Super League of Belize fica fora; o texto do relatório (coleta/blz-1/importar.py l.554) e a docstring de edicoes.py dizem \"liga não filiada à federação, de 2006 a 2011\"; 2011 Clausura continua sem campeão; D-221 aplicada: sim; " + F),
    ("BLZ1-009", "aberto", "a coleta deixou aberto de propósito e o motivo é verdadeiro (falta 3ª fonte para 1991/92): as duas edições ficam (1991 e 1991/92, Nizhee Corozal), e a dúvida está só nas EXPLICACOES (relatório), não na obs da edição; 3ª fonte (10 min): o Amandala confirma só 1991 (\"inaugural Belize Semipro Football League ... won by La Victoria\"), nada sobre a final de 1991/92 com o Yabra; no ar: não"),
    ("BLZ1-010", "corrigido", "gols.csv: 2004-0011 \"Orlando Pinelo\", 39', pênalti; 2011-clausura-0003 \"Delwin Jones\", pênalti sem minuto; " + F),
    ("BLZ1-011", "corrigido", "edicoes.csv: ano_fim 2011 em 2010 Apertura, 2014 em 2013 Apertura e 2015 em 2014 Apertura (rótulo igual); datas fora da janela 8/13/6 -> 0; " + F),
    ("BLZ1-012", "corrigido", "as identidades da coleta ficam; a docstring de coleta/blz-1/clubes_blz.py (l.51-52) registra as divergências da lista de fundações (Dolphins/Turquoise, Corozal Victory/Sagitun, Yabra \"dissolved 2004\"); " + F),
]
N = [
    ("CC11-N01", "skn-1", "B classificação (linha sem posição)", "2001/02", "Blackburns",
     "pacote: a classificacao_final de 2001/02 tem 1 Cayon Rockets, 2 Garden Hotspurs, 3 Blackburns (sem números, situacao vazia, obs \"posição desconhecida; a página dá como rebaixado; não rebaixado: a página dá rebaixado, mas jogou 2002/03 na 1ª divisão\") e 4 St. Peter's (rebaixado). Com posicao=3, o Blackburns vira o 3º colocado (pódio) de uma edição em que não tem nenhum jogo na página.",
     "A linha só existe porque o comum põe no fim o rebaixado da frase \"Relegated: Blackburns FC and St. Peter's FC\" (stkitts02 l.78), pela linha_sem_posicao; o NAO_REBAIXADOS tirou a marca, mas deixou a linha. Sem a marca, nada justifica a linha nem a posição 3 (a única tabela da página é a da 3ª rodada, SKN1-005). | SUGESTÃO: quando o NAO_REBAIXADOS desmarca uma linha sem posição, tirar a linha (o Blackburns vai para a obs da edição: \"a página dá o Blackburns como rebaixado, mas ele jogou 2002/03 na 1ª divisão\"); de passagem, a obs da edição 2001/02 ainda diz \"a classificação é a tabela publicada\" (a tabela saiu); fonte: https://www.rsssf.org/tabless/stkitts02.html ; mexer em: coleta/comum-concacaf/classificacao_comum.py (listas_rebaixados: linha sem_posicao com NAO_REBAIXADOS) ou coleta/skn-1/importar.py",
     "https://www.rsssf.org/tabless/stkitts02.html", "media", "coleta-concacaf", "aberto"),
    ("CC11-N02", "skn-1", "A nome oficial", "2019/20 a 2025/26", "",
     "pacote: nome_oficial \"SKNFA Premier League\" de 2019/20 em diante (edicoes._nome, pela sugestão do SKN1-010, que se apoiou na Wikipédia en).",
     "As páginas da RSSSF de 2019/20 a 2026/27 têm o título \"SKNFA Digicel Super League <ano>\" (stkitts2020, 2021, 2023, 2024, 2025, 2026 e 2027, l.14). A SKNFA (sknfa.com) chama a liga 19 de \"Premier League\" desde 2015, então também não data a troca. Nenhuma fonte dá o ano em que a Super League voltou a se chamar Premier League. | SUGESTÃO: \"SKNFA Super League\" até a temporada em que uma fonte datar a troca (ou manter e anotar na obs \"a RSSSF chama de SKNFA Digicel Super League\"); fonte: https://www.rsssf.org/tabless/stkitts2020.html ; mexer em: coleta/skn-1/edicoes.py (_nome)",
     "https://www.rsssf.org/tabless/stkitts2020.html", "baixa", "coleta-concacaf", "aberto"),
]

ids = [r["id"] for r in csv.DictReader(open(S + r"\abertos_CC11.csv", encoding="utf-8"))]
assert sorted(ids) == sorted(x[0] for x in R), set(ids) ^ {x[0] for x in R}
with open(S + r"\reconf_CC11.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(R)
with open(S + r"\novos_CC11.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    w.writerows(N)
print(len(R), len(N))
