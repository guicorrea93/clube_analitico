"""Revisão PAR3: grava SCRATCH/RC6/achados_PAR3.csv (1ª revisão da par-3, 23/12/2026).
Uso (na raiz): python -I revisao/PAR3/gera_csv.py <SCRATCH>"""
import csv, sys, pathlib
S = pathlib.Path(sys.argv[1]) / "RC6"
S.mkdir(parents=True, exist_ok=True)
ES = "https://es.wikipedia.org/wiki/"
RS = "https://www.rsssf.org/tablesp/"
Q = "coleta-sulamerica"
C = "par-3"
A = [
 ("B classificação (números parciais e punições)", "2004", "15 clubes; General Díaz; Atlético Colegiales",
  "pacote: classificação na ordem da 'Final Standing' da RSSSF, mas com os números de 167 dos 210 jogos: 22 ou 23 jogos por clube e os pontos recalculados (1 Silvio Pettirossi 23 j 54 pts; 2 General Díaz 22 j 39; 3 Sportivo Trinidense 22 j 41 ... 15 Atlântida 22 j 20), ajuste 0 em todos",
  "RSSSF para04 ('Final Standing', 3º nível): todos com 28 jogos; 1 Silvio Pettirossi 58, 2 General Díaz 53 (-1), 3 Trinidense 47, 4 Presidente Hayes 43, 5 Independiente 37, 6 Humaitá 36, 7 Ameliano 36, 8 Resistencia 35, 9 Colegiales 34 (-6), 10 General Caballero 33, 11 Tembetary 31, 12 Rubio Ñu 31, 12 Pilcomayo 29, 13 Recoleta 29, 15 Atlántida 27. Pelos jogos do pacote o 2º (General Díaz, 39) tem menos pontos que o 3º (Trinidense, 41) | SUGESTÃO: jogos = 28 e pontos da Final Standing, com ajuste -1 (General Díaz) e -6 (Atlético Colegiales) e o motivo 'pontos tirados (RSSSF, sem motivo)'; vitórias, empates, derrotas e gols em branco, com a observação 'a RSSSF só dá jogos e pontos; os jogos do pacote são 167 dos 210'; fonte: " + RS + "para04.html ; mexer em: coleta/par-3/ler_rsssf.py, ranking() (ler os jogos, os pontos e o '(-n)'), e coleta/par-3/importar.py, classificacao() (ramo p['ranking'])",
  RS + "para04.html", "media"),
 ("C W.O. contra a regra da própria coleta", "2006", "Pilcomayo; Resistencia",
  "pacote: 08/07/2006 (rodada 18) Pilcomayo x Resistencia sem gols, resultado_especial 'awd' ('pontos para o Resistencia; placar em campo 1-0'); a classificação conta o 1-0 de campo (Pilcomayo 26 j 7V, Resistencia 26 j 10D), então classificação e jogos não fecham (varredura: Resistencia 26/40/45 x jogos 25/40/44; Pilcomayo 26/35/39 x 25/34/39) e o jogo some do site (só mostra jogo com placar)",
  "As duas tabelas (RSSSF para06 linha 1130 e Wikipédia es 'Primera de Ascenso 2006') contam o 1-0 de campo: Resistencia 26 9-7-10 40-45 34 pts, Pilcomayo 26 7-8-11 35-39 29 pts. A regra escrita da coleta ('protestos ganhos no tribunal ficam com o placar de campo quando a tabela da página também fica', aplicada em 2005 no Cerro Corá 1-2 Resistencia e em 2015-2018) não foi aplicada aqui | SUGESTÃO: Pilcomayo 1-0 Resistencia (placar de campo) com a observação 'pontos dados ao Resistencia no tribunal; as tabelas da RSSSF e da Wikipédia contam o 1-0'; fonte: " + RS + "para06.html ; mexer em: coleta/par-3/explicacoes.py (CORRIGE, como no jogo de 2005)",
  RS + "para06.html ; " + ES + "Primera_de_Ascenso_2006", "media"),
 ("B punições sem motivo", "2015", "Atlético Colegiales; Capitán Figari; Fulgencio Yegros; Club Oriental (Paraguai)",
  "pacote: ajustes +3 (Fulgencio Yegros, 2º; Atlético Colegiales, 9º) e -3 (Capitán Figari, 4º; Oriental, 12º), todos com a observação genérica 'punição/bônus de pontos (tabela publicada)'",
  "Wikipédia es 'Primera División B 2015', notas da tabela (linhas 217-218 do texto) e dos resultados (603, 1052): 'Atlético Colegiales ganó una protesta contra el club Capitán Figari por el partido de la séptima fecha' (alineación irregular) e 'Fulgencio Yegros ganó una protesta contra el club Oriental por el partido de la decimoséptima fecha' | SUGESTÃO: observação 'ganhou os 3 pontos no tribunal (protesto, escalação irregular do Capitán Figari, 7ª rodada)' e as outras três no mesmo padrão; fonte: " + ES + "Primera_Divisi%C3%B3n_B_2015 ; mexer em: coleta/par-3/explicacoes.py, NOTA_CLASSIF['2015'] (como o PAR2-019)",
  ES + "Primera_Divisi%C3%B3n_B_2015", "baixa"),
 ("D artilheiros de uma fonte só (D-75)", "2006; 2007; 2008; 2009; 2010", "Carlos Borja; Víctor Aquino; Fabio Brizuela; Osvaldo Duarte; Rodolfo Fernández; Marcelo Ibarrola",
  "pacote: 6 artilheiros, todos só pela lista 'Topscorers' da RSSSF (para06 a para2010)",
  "As páginas de temporada da Wikipédia es (2005-2010) não têm goleadores; a lista 'List of goalscorers' da Wikipédia en (2005-2008) cita a própria RSSSF e dá só o Víctor Aquino em 2007 (o pacote tem também o Fabio Brizuela, 13): não é 2ª fonte. A D-75 manda artilheiro só onde duas fontes se conferem | SUGESTÃO: tirar os 6 (ou deixar com a observação 'só a RSSSF', se o Guilherme preferir) até achar 2ª fonte (ABC Color, Última Hora); fonte: https://en.wikipedia.org/wiki/Primera_Divisi%C3%B3n_B_Metropolitana ; mexer em: coleta/par-3/importar.py, tops_rsssf() e a gravação de artilheiros.csv",
  "https://en.wikipedia.org/wiki/Primera_Divisi%C3%B3n_B_Metropolitana", "baixa"),
 ("A vice de fonte única com divergência", "1971", "Fernando de la Mora; Sportivo Ameliano",
  "pacote: vice Fernando de la Mora (lista 'Lista de campeones' da Wikipédia es, a única fonte do vice antes de 1997)",
  "Wikipédia pt 'Primera División B Metropolitana' (lista de campeões e vices de 1952 a 1996, copiada da es: 44 dos 45 vices iguais): 1971 vice Sportivo Ameliano. A RSSSF (para3champ) e a en não têm vice antes de 1997 | SUGESTÃO: manter Fernando de la Mora com a observação 'a Wikipédia pt dá o Sportivo Ameliano' até uma 3ª fonte (ABC Color; página do Fernando de la Mora ou do Ameliano); fonte: https://pt.wikipedia.org/wiki/Primera_Divisi%C3%B3n_B_Metropolitana ; mexer em: coleta/par-3/explicacoes.py, OBS_EDICAO['1971']",
  "https://pt.wikipedia.org/wiki/Primera_Divisi%C3%B3n_B_Metropolitana ; " + ES + "Primera_Divisi%C3%B3n_B_Metropolitana_(Paraguay)", "baixa"),
 ("B edições sem classificação que a fonte permite", "1964; 2011; 2014", "Silvio Pettirossi; Atlántida; Presidente Hayes",
  "pacote: 2011 e 2014 sem classificação ('a tabela da Wikipédia só tem os pontos'); 1964 só com os 2 clubes da final; os rebaixados de 2011 (Silvio Pettirossi) e de 2014 (Atlántida, Presidente Hayes) não aparecem em lugar nenhum",
  "Wikipédia es 'Primera División B 2011' e '2014': a tabela final dá a ordem e os pontos de todos os clubes, e a ficha, os 'descendidos' (2011 Silvio Pettirossi; 2014 Atlántida e Presidente Hayes); RSSSF para64: a tabela de pontos das Series A e B. A coleta já fez isso em 2004 (ordem e pontos da 'Final Standing') | SUGESTÃO: classificação com posição, pontos e situação (rebaixado) e os outros números em branco, como em 2004; fonte: " + ES + "Primera_Divisi%C3%B3n_B_2011 e " + ES + "Primera_Divisi%C3%B3n_B_2014 ; mexer em: coleta/par-3/importar.py, classificacao() (ramo sem_jogos: aceitar tabela só com pontos)",
  ES + "Primera_Divisi%C3%B3n_B_2011 ; " + ES + "Primera_Divisi%C3%B3n_B_2014", "baixa"),
 ("B classificação de 18 jogos", "2000", "Atlético Juventud",
  "pacote: classificação 'calculada' com os 18 jogos que a RSSSF tem (3 ou 4 por clube, de uma temporada de 11 clubes): 1 General Caballero 3 j 7 pts, 2 Atlético Juventud 3 j 0 pts (3 derrotas, 2-12 de gols; vice da lista), 3 Silvio Pettirossi 4 j 8 pts",
  "RSSSF para00, 'Third Level (Primera B) 2000': só as rodadas 1, 3 e duas sem número ('Round 2 missing'), sem tabela; 'Eventual Champions: General Caballero (Zeballos Cué)'. A tabela de 3 ou 4 jogos parece a classificação final da temporada | SUGESTÃO: 2000 sem classificação, como 2001 (campeão e vice na edição e os 18 jogos na lista), ou só campeão e vice nas duas primeiras linhas com a observação 'números de 18 jogos'; fonte: " + RS + "para00.html ; mexer em: coleta/par-3/importar.py, classificacao() (edição com jogos parciais)",
  RS + "para00.html", "baixa"),
 ("F textos e cadastro da edição", "1939-1999; 1964; 2013", "",
  "pacote (edicoes.csv e fases.csv): 'formato' = 'sem jogos (só a tabela final)' nas 59 edições que não têm tabela nenhuma; 1964 com duas observações que se contradizem ('jogos parciais: só o desempate da Serie A e a final' e 'nenhuma fonte tem os jogos ou a tabela'); 2013 com num_clubes 0 e 14 clubes na classificação, formato 'desempate'; 1964 com a 'Final' (ordem 1) antes do 'Desempate da vaga' (ordem 2), que foi jogado antes",
  "Docs da coleta (docs/coleta/par-3.md, 1964 e 1939-1999) e RSSSF para64 (o desempate da Serie A decide quem joga a final) | SUGESTÃO: formato 'sem jogos (só o campeão e o vice)'; em 1964 só a 1ª observação; 2013 num_clubes 14 e formato 'pontos corridos + desempate'; fases de 1964 na ordem Desempate da vaga, Final; fonte: " + RS + "para64.html ; mexer em: coleta/par-3/importar.py (formato(), contagem de num_clubes) e coleta/par-3/edicoes.py (observação de 1964)",
  RS + "para64.html", "baixa"),
 ("C 'beat' e 'bt' sem placar", "2002; 2004", "Sportivo Trinidense; Sportivo Ameliano; Deportivo Recoleta",
  "pacote: a final de 2002 (Trinidense 'beat' General Caballero de Campo Grande) e o Ameliano x Recoleta de 2004 (rodada 19, 'bt') ficam fora da lista de jogos, com a explicação na observação da edição",
  "RSSSF para02 e para04. O defeito das outras coletas (vitória sem placar gravada como W.O.) não aparece aqui: os dois jogos ficam fora, com nota, e o campeão de 2002 vem da lista | SUGESTÃO: nenhuma (conferido)",
  RS + "para02.html ; " + RS + "para04.html", "baixa", "nao-e-erro"),
 ("A campeões e vices", "1939-2026", "",
  "pacote: 83 campeões (RSSSF para3champ; 2026 pela Wikipédia es) e 63 vices (lista da Wikipédia es)",
  "Campeões: 83 de 83 iguais aos da Wikipédia en (lista que cita a RSSSF), da es e da pt (1952-1996); vices: 28 de 28 iguais à en (1997-2025) e 44 de 45 à pt (1952-1996; 1971 é o PAR3-005). Times B campeões (Rubio Ñu 1941-1942, Sport Colombia 1944) como '(reservas)', como a es ('Rubio Ñu (B)') e a en ('Sport Colombia B'). Saída: revisao/PAR3/campeoes_saida.txt | SUGESTÃO: nenhuma (conferido)",
  "https://en.wikipedia.org/wiki/Primera_Divisi%C3%B3n_B_Metropolitana ; https://pt.wikipedia.org/wiki/Primera_Divisi%C3%B3n_B_Metropolitana", "baixa", "nao-e-erro"),
 ("B acessos, rebaixados e repescagens", "1999-2026", "",
  "pacote: campeão sobe; 37 rebaixados marcados (2004-2026); repescagens contra a Primera B Nacional (2012-2025) como 'Desempate do acesso', fora da tabela",
  "O campeão de cada ano está na par-2 do ano seguinte (banco) nos 26 anos de 1999 a 2025 em que a par-2 tem clubes; o vice sobe direto em 2005, 2006, 2008, 2009, 2011, 2019, 2022 e 2024 (ficha 'ascendidos' da Wikipédia es) e pela repescagem em 2012-2015, 2021 e 2025; não sobe em 2007 e 2010 (só o campeão) nem quando perdeu a repescagem (2016 para o 22 de Setiembre, 2017 para o R.I. 3 Corrales, 2018 para o General Caballero JLM, 2023 para o 12 de Junio): os 9 vencedores das repescagens que estão no pacote (2012, 2013, 2015-2018, 2021, 2023, 2025) estão na par-2 seguinte. Os 37 rebaixados = 'descendidos' das fichas da Wikipédia es (2005-2026) e 'Relegated' da RSSSF (2004); nenhum volta no ano seguinte. O Sport Colombia, que some em 2018 sem marca, foi excluído (licença 'APF B' negada; Wikipédia es 2018), não rebaixado: certo. Os rebaixados da par-2 que são da região de Assunção entram na par-3 seguinte (2003-2025). Saída: revisao/PAR3/sobe_desce_saida.txt | SUGESTÃO: nenhuma (conferido)",
  ES + "Primera_Divisi%C3%B3n_B_2018_(Paraguay)", "baixa", "nao-e-erro"),
 ("E General Caballero de Campo Grande (Luque) x General Caballero JLM", "1978-2015; 2018", "General Caballero de Campo Grande; General Caballero JLM; General Caballero",
  "pacote: três General Caballero separados: 'General Caballero' (Zeballos Cué, o da par-1), 'General Caballero de Campo Grande' (Luque, Central; 1978-2015) e 'General Caballero de San Felipe' (1951, 1992); o 'General Caballero JLM' (Alto Paraná) só na repescagem de 2018; mesmos nomes da par-copa nova (2c8553c8: 2018-2022 de Campo Grande, 2023 JLM)",
  "Wikipédia es 'Club General Bernardino Caballero': 'General Caballero CG ... con sede en el barrio Palma Loma de la ciudad de Luque', fundado em 1948; 'Club General Caballero (J. León Mallorquín)': Alto Paraná, Liga Ka'arendy (interior). A par-3 está certa e coerente com o pacote novo da par-copa. O BANCO ainda tem a par-copa antiga (os 5 jogos de 2018-2022 do de Campo Grande e o de 2023 do JLM no 'General Caballero' de Zeballos Cué): falta a recarga pedida no recado de 23/12 | SUGESTÃO: nenhuma na par-3; banco: recarregar a par-copa (pedido já feito)",
  ES + "Club_General_Bernardino_Caballero ; " + ES + "Club_General_Caballero_(Juan_Le%C3%B3n_Mallorqu%C3%ADn)", "baixa", "nao-e-erro"),
 ("E clubes contra o banco", "1939-2026", "61 clubes",
  "pacote: 61 clubes, 51 já no banco (par-1, par-2, par-copa) com o mesmo nome e a mesma cidade; 10 novos (15 de Mayo de Utapé, 8 de Diciembre de Caacupé, Deportivo Itapuense, General Caballero de Campo Grande, General Caballero de San Felipe, Liga Concepcionera (seleção), Peñarol (Paraguai), Rubio Ñu (reservas), Sport América (Paraguai), Sport Colombia (reservas))",
  "Banco local (só leitura; revisao/PAR3/clubes_x_banco_saida.txt): nenhum clube com cidade ou país diferente do banco; 8 de Diciembre de Caacupé separado do 8 de Diciembre de Caaguazú do banco (Wikipédia es, lista de campeões: 'Club 8 de Diciembre (Caacupé)'); o 3 de Febrero da par-3 é o de Assunção, não o de Ciudad del Este da par-2 (rebaixado em 2024, não entra na par-3 de 2025). Peñarol e Sport América sem cidade (aviso do teste de carga). O 'Silvio Pettirossi (Encarnación)' da RSSSF de 2000 ficou como o de Assunção, a escolha mais provável (o de Encarnación joga o interior; o de Assunção é vice em 1998 e 2003), sem 3ª fonte | SUGESTÃO: nenhuma (conferido)",
  ES + "Primera_Divisi%C3%B3n_B_Metropolitana_(Paraguay)", "baixa", "nao-e-erro"),
]
with open(S / "achados_PAR3.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
                "quem_corrige", "situacao"])
    for k, a in enumerate(A, 1):
        item, ed, cl, painel, fonte_diz, fonte, grav = a[:7]
        sit = a[7] if len(a) > 7 else "aberto"
        w.writerow([f"PAR3-{k:03d}", C, item, ed, cl, painel, fonte_diz, fonte, grav, Q, sit])
print(len(A), "achados")
