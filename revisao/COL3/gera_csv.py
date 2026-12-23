"""Grava SCRATCH/RC6/achados_COL3.csv. Uso: python -I revisao/COL3/gera_csv.py <SCRATCH/RC6>"""
import csv, sys
S = sys.argv[1]
C = "col-3"; Q = "coleta-sulamerica"
ES = "https://es.wikipedia.org/wiki/Categor%C3%ADa_Primera_C"
CH = "https://www.rsssf.org/tablesc/col3champ.html"
R = lambda p: f"https://www.rsssf.org/tablesc/{p}.html"
A = [
("A edições (faltando)", "1992; 2002", "Deportes Quindío (reservas); Ferro Club; Expreso Rojo; Once Caldas (reservas)",
 "Sem as edições 1992 e 2002 (a RSSSF marca \"not played\")",
 "O Historial da es dá 1992: Deportes Quindío \"B\" campeão, Ferro Club vice (final em Pereira; El Tiempo de 05/12/1992 e 04/03/1993), e conta que a ficha do Quindío B foi vendida à Fiorentina (El Tiempo, 21/03/1993); 2002: Expreso Rojo campeão, Once Caldas \"B\" vice (Difútbol, cópia de 11/12/2002 no archive.org). O acesso confirma as duas: a Fiorentina de Florencia está na col-2 de 1993 do banco e o Expreso Rojo na de 2003 | SUGESTÃO: decisão COL3-D1; fonte: " + ES + " (Historial de campeones); mexer em: coleta/col-3/edicoes.py",
 ES + " ; " + CH, "alta"),
("A edições (faltando)", "2005", "La Tebaida FC; Ipiales FC",
 "Sem a edição 2005 (a RSSSF marca \"not played\")",
 "O Historial da es dá La Tebaida F.C. campeão e Ipiales F.C. vice (final em Ipiales), com um blog local como fonte (larazonlatebaida.blogspot.com, dez/2005). O La Tebaida FC está no grupo A de 2007 da RSSSF | SUGESTÃO: decisão COL3-D1 (fonte fraca); fonte: " + ES + " ; mexer em: coleta/col-3/edicoes.py",
 ES, "media"),
("A título (divergência de fontes)", "2000", "Boyacá Chicó; Deportivo El Cerrito",
 "Campeão Boyacá Chicó (\"Chicó FC\"), vice Real San Jorge (lista da RSSSF)",
 "A página da RSSSF de 2000 foi feita antes do fim (só a 1ª rodada da semifinal) e só acrescenta \"Chicó FC (Bogotá) were champions\". O Historial da es dá El Cerrito F.C. campeão e Atlético Bucaramanga \"B\" vice, e diz que o Chicó entrou na Primera B comprando a ficha de um clube da B, não pelo título (El Tiempo, 02/03/2001, \"Unión Meta, fuera de la Primera B\"). O El Cerrito está na Primera B 2001 (RSSSF col01 \"Club Deportivo El Cerrito\"; col-2 2001 do banco) | SUGESTÃO: decisão COL3-D2; fonte: " + ES + " ; " + R("col01") + " ; mexer em: coleta/col-3/edicoes.py",
 R("col00") + " ; " + ES, "alta"),
("A vice (divergência de fontes)", "1996; 1998; 2000; 2001; 2004", "Milán de Bogotá; Deportivo Junior de Bogotá; Real San Jorge; Compensar",
 "Vices da RSSSF: 1996 Milán FC (Bogotá), 1998 Deportivo Junior (Bogotá), 2000 e 2001 Real San Jorge (Montelíbano), 2004 Compensar (Bogotá)",
 "Historial da es: 1996 Milán F.C. do Valle del Cauca; 1998 Junior \"B\" (Barranquilla); 2000 Atlético Bucaramanga \"B\"; 2001 Deportivo Pereira \"B\"; 2004 Escuela Carlos Sarmiento. A RSSSF repete o Real San Jorge em 2000 e 2001 | SUGESTÃO: decisão COL3-D2 (sem 3ª fonte: manter a RSSSF com a divergência na observação); fonte: " + ES + " ; mexer em: coleta/col-3/edicoes.py",
 CH + " ; " + ES, "media"),
("E clubes (clube errado)", "1991", "Deportes Dinastía",
 "Vice Deportes Dinastía (o clube profissional), que no mesmo ano joga a Primera B (col-2 1991 do banco; também 1992)",
 "O Historial da es dá Deportes Dinastía \"B\" (o time reserva); a RSSSF só diz \"Deportivo Dinastia (Riosucio)\" | SUGESTÃO: \"Deportes Dinastía (reservas)\", como os outros times B da coleta; fonte: " + ES + " ; mexer em: coleta/col-3/clubes_col3.py",
 ES + " ; " + CH, "media"),
("B classificação (tabela não lida)", "2007", "Boca Juniors de Soledad; Alianza Llanos; Once Caldas (reservas); Independiente Santa Fe (reservas)",
 "Classificação com 1 jogo por clube (só os 2 jogos com placar); fase \"Fase única\", grupo \"B\"; tabelas_publicadas.csv sem nada de 2007",
 "A página traz a tabela final do \"Championship Playoff\" (em Barranquilla): Boca Juniors 3 2-1-0 7, Alianza Llanos 3 1-1-1 4, Once Caldas 3 0-2-1 2, Santa Fe 3 0-2-1 2; e as tabelas dos grupos A (6 clubes) e B (5). São tabelas sem gols, que o leitor não lê | SUGESTÃO: classificação pela tabela do playoff (J, V, E, D, pts; gols vazios) e depois os eliminados dos grupos (D-02); fase \"Quadrangular final\" sem grupo; fonte: " + R("col07") + " (Third Division 2007); mexer em: coleta/col-3/ler_rsssf.py ou coleta/col-3/explicacoes.py (EXTRAS de tabela)",
 R("col07"), "media"),
("B classificação (tabela não lida)", "2003", "Once Caldas (reservas); Millonarios (reservas); Escuela Carlos Sarmiento Lora; Expreso Rojo",
 "Sem classificação; o relatório diz \"só a tabela do torneio final (em Manizales)\", mas ela não está no pacote",
 "\"División C Final Tournament (in Manizales)\": Once Caldas 3 3-0-0 9, Millonarios 3 1-1-1 4, Esc. Carlos Sarmiento 3 0-2-1 2, Expreso Rojo 3 0-1-2 1 (tabela sem gols) | SUGESTÃO: classificação de 2003 com os 4 clubes dessa tabela; fonte: " + R("col03") + " (Third Level 2003); mexer em: coleta/col-3/ler_rsssf.py (tabela sem gols)",
 R("col03"), "media"),
("A relatório (texto de outra competição)", "1991; 1995; 1997; 1999; 2000; 2008", "",
 "O relatório docs/coleta/col-3.md traz, nessas edições, divergências da Primera B: \"Girardot FC x El Cóndor (col00:1165)\", \"Copa Premier I, quadrangulares\", \"tabela do hexagonal col95:65\", tabelas da Wikipédia que não batem",
 "coleta/col-3/explicacoes.py é cópia do da col-2 (EXPLICACOES, CORRIGE e TABELAS_FORA da 2ª divisão, até com a docstring \"col-2\"); a Primera C dessas edições não tem jogos | SUGESTÃO: esvaziar EXPLICACOES, CORRIGE e TABELAS_FORA do col-3 e deixar só o que é da Primera C; mexer em: coleta/col-3/explicacoes.py",
 "", "baixa"),
("A edições (observação do acesso)", "1991-2002", "",
 "Observação da competição: \"até 2002 o campeão subia à Primera B\"",
 "es: em 1991 o torneio não deu acesso (\"no otorgó cupos para subir de categoría. Para 1992 se aprobó el sistema de ascenso\"); quando o campeão era um time B, a ficha ia para outro clube: 1992 Quindío B para a Fiorentina, 1993 Unión Magdalena B para o Deportivo Samarios (col-2 1994), 1996 América B para o Atlético Buenaventura (col-2 1997), 1998 América B para o Palmira | SUGESTÃO: observação por edição (1991 sem acesso; quem subiu no lugar do time B); fonte: " + ES + " (Historia); mexer em: coleta/col-3/edicoes.py",
 ES, "baixa"),
("A edições (formato)", "21 edições", "",
 "Formato \"sem jogos (só a tabela final)\" em edições que não têm tabela nenhuma (só campeão e vice)",
 "SUGESTÃO: formato \"só o campeão e o vice\"; mexer em: coleta/col-3/edicoes.py (mesmo texto da ecu-3)",
 "", "baixa"),
("E clubes (identidade a conferir)", "2010; 2026", "Uniautónoma",
 "O vice de 2010 (Universidad Autónoma del Caribe) e o de 2026 (Uniautónoma, torneio amador) ligados ao Uniautónoma profissional (col-1 2014-2015, col-2 2011-2014)",
 "A es linka artigos diferentes: [[Universidad Autónoma Fútbol Club]] em 2010 e [[Uniautónoma Fútbol Club]] em 2026; o profissional deixou a Dimayor depois de 2015 | SUGESTÃO: conferir a continuidade do clube de 2026 (sem prova = separado, regra do Pas Hamedan); mexer em: coleta/col-3/clubes_col3.py",
 ES, "baixa"),
("E clubes (identidade)", "1993; 1994; 1999; 2000", "Unión Magdalena (reservas); Santa Rosa de Cabal FC; Deportivo Pereira (reservas); Boyacá Chicó",
 "Unión Magdalena B; Ferroclub = Santa Rosa de Cabal FC; Corpereira = Deportivo Pereira (reservas); Chicó FC = Boyacá Chicó",
 "Conferido: es \"Unión Magdalena B\" (a ficha virou o Deportivo Samarios, que é outro clube no banco: certo pela D-29 a); es \"Ferro Club\" de Risaralda, e o Santa Rosa de Cabal está na col-2 de 1995 (a RSSSF diz Bogotá); es \"Deportivo Pereira B\"; o banco já liga \"Bogotá Chicó\" e \"Manpower Chicó\" (col-2 2003) ao Boyacá Chicó",
 ES, "baixa"),
("D artilheiros e edições sem campeão (D-75, D-31)", "todas", "",
 "Sem artilheiros; as edições \"not played\" da RSSSF não entram",
 "Nenhuma fonte com artilheiro da Primera C (D-75: fica vazio, certo); edição sem campeão não entra nem tem vice (D-31, certo)",
 CH, "baixa"),
]
with open(S + "/achados_COL3.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    for k, (item, ed, cl, pac, fonte_diz, fonte, grav) in enumerate(A, 1):
        w.writerow([f"COL3-{k:03d}", C, item, ed, cl, "pacote: " + pac, fonte_diz, fonte, grav, Q,
                    "nao-e-erro" if k > len(A) - 2 else "aberto"])
print(len(A), "achados")
