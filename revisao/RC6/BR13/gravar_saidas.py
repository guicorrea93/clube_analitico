"""Grava SCRATCH/RC6/reconf_BR13.csv e novos_BR13.csv (RC6, 29/12/2026)."""
import csv
S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
F = "banco/site: falta recarga"
R = [
("BRSE1-002", "corrigido", f"a87cfb670: 1998-0002 Itabaiana 2-0 Lagartense em 1998-02-15; o Lagarto EC sai de 1998 (num_clubes 9 -> 8; Lagartense 19 J). {F}"),
("BRSE1-004", "corrigido", f"ajuste_pontos pela página: 1990 Estanciano -5, 2005 Maruinense -3, 2009 Olímpico -6, 2010 Sergipe, Guarany, Sete de Junho e Riachuelo -3 (América [2] 0), 2012 São Domingos -3, 2015 Coritiba -3 (-3 pts); 2009 Itabaiana sem o -1 (28). A observação 'punição de pontos (Wikipédia)' é o RC5-259/271. {F}"),
("BRSE1-006", "corrigido", f"1945-1958 sem jogo sem data nos 'Leg' e o ano agora certo (1950 Interior em fev/1951, 1953 finais em jan-mar/1954, 1954 em fev-mar/1955); 1982, 1991 e 1992 datados. {F}"),
("BRSE1-007", "corrigido", f"1997: 5ª rodada do 1º turno sem data e o 'Vasco n/p Itabaiana' agora sem data (era 1997-10-23). {F}"),
("BRSE1-008", "aberto", "feitos 2005 Itabaiana x Riachuelo 30/04, 2009 São Domingos 3-0 Guarany, 2ª fase 25 e 29/04 e final 03/05, 2015 doze jogos um dia antes, 2018 final em 07/04 e hexagonal 'Segunda fase'. Falta: 2005-02-13 Riachuelo 2-2 Olímpico (FN e Bola 1-1; a coleta mantém a página, que dá os 4 autores, sem nota da divergência) e 2015 Estanciano x Confiança (FN 23/04, Bola 22/04: fontes divergem). no ar: sim"),
("BRSE1-009", "corrigido", f"2010 Olímpico x Sergipe 28/01, Sergipe 5-4 América 25/02, Itabaiana x Olímpico 06/05; 2022 'Semifinal' e 'Final'. Itabaiana x São Domingos fica 06/03 (página e Bola; só o FN contra). {F}"),
("BRSE1-010", "corrigido", f"D-186 aplicada: sim. Vices 1962 Vasco-SE, 1963 Sergipe, 1964 Santa Cruz-SE, 1965 América-SE, 1966 e 1967 Confiança, 1983 Estanciano (2º; Itabaiana 3º, Sergipe 4º), com a nota da Wikipédia + campeoesdofutebol e, em 1983, a da tabela da RSSSF. {F}"),
("BRSE1-011", "corrigido", f"1955: 3 jogos da final pelo FN (1955-12-16 Sergipe 1-2 Santa Cruz, 12-25 2-1, 1956-01-14 2-1); campeão Sergipe e vice Santa Cruz-SE iguais; observação D-60. {F}"),
("BRSE1-012", "aberto", "cidades de época só no relatório docs/coleta/bra-se-1.md; pacote igual (um cadastro 'Pirambu', sem nome de época 'Olímpico' até 2000: a coleta passa ao agente 1, o pacote tem um nome por clube). no ar: sim"),
("BRSE1-013", "aberto", "pacote igual: sem artilheiro em 1918, 1922, 1939, 1944, 1955, 2013, 2021-2024 (D-75); a coleta não achou a 2ª fonte. no ar: não (a ausência é a regra D-75)"),
("BRSE1-014", "corrigido", f"ano_fim pelo último jogo em todas as edições (1943 1944, 1960 1961, 1978 1979 e os outros; script: nenhuma edição com ano_fim diferente do ano do último jogo). {F}"),
("BRDF1-003", "corrigido", f"1976: os 13 jogos do CEUB com a nota 'partida anulada pela federação, com os pontos para o adversário'; a classificação segue a da página (CEUB 13 J 11-1-1 23 p, por último; a 'CLASSIFICAÇÃO FINAL' de df1976 conta os jogos como jogados) + Canarinho, que a tabela não traz. {F}"),
("BRDF1-005", "corrigido", f"2012-0048 Luziânia 3-1 Brasiliense, com a nota (FN, ogol, Bola). {F}"),
("BRDF1-007", "aberto", "feitos: os 24 empates dos turnos com pênaltis, +1 de bônus a Guará, Taguatinga e Ceilândia na classificação e a regra 3-2-1-0 na observação de 1989. Falta: as tabelas dos turnos com 3-2-1-0 (a classificação e a conferência contam 2-1; conferência 1989 com 6 divergentes). no ar: sim"),
("BRDF1-008", "corrigido", f"1982 1º, 2º e 3º Turno (cada um com 'Fase final') e 'Final' (Guará x Brasília); 1984 'Nº Turno - Final' (2 jogos cada) e 'Fase final' à parte; 1988 'Semifinal' e 'Final' (Gama 4º, Brasília 5º pela fase alcançada). {F}"),
("BRDF1-009", "aberto", "D-187 aplicada: não. Adiada para o lote 5 com a D-192; o motivo confere: o Dom Pedro está nos clubes.csv da Série C e da Copa e o Real Brasília nos da Série D e da Copa (todas no site). Pacote igual: dois cadastros. no ar: sim"),
("BRDF1-011", "corrigido", f"1967 sem artilheiro (sai Luizinho 9), com a nota das duas versões (RSSSF Luizinho 9; FN Cid 10) na edição. {F}"),
("BRDF1-012", "corrigido", f"'Paulinho' (1971), 'Aderbal' (1976) e 'Wander' (1981) sem o traço; 1979 Wanner já como contra. {F}"),
("BRDF1-013", "aberto", "pacote igual: tabelas repetidas em 1962, 1987, 1998 e 2010; a coleta deixou para o lote 5 (rótulo pela posição na página, leitor comum). no ar: não"),
("BRDF1-014", "corrigido", f"ano_fim 1960 1961, 1962 1963, 1970 1971, 1973 1974, 1975 1976 (último jogo). {F}"),
("BRMS1-001", "corrigido", f"D-188 aplicada: sim. 1986 vice Comercial-MS com a nota de que a Bola e o Campeões do Futebol dão o Corumbaense e parecem deslocadas em 1985-1987. {F}"),
("BRMS1-003", "aberto", "pacote igual: 1999 com os 95 jogos e os placares da página; a coleta não fez (só o FN contra; a Bola começa em 2002). no ar: sim"),
("BRMS1-004", "corrigido", f"2005-0043 Maracaju 1-2 Operário-MS, com a nota (FN, Bola; a tabela da página fecha com 33-12). {F}"),
("BRMS1-007", "aberto", "pacote igual: tabelas repetidas em 1980, 1981, 2001, 2007, 2009, 2021, 2022; 2011 o Grupo B sem rótulo (8 linhas sem grupo); lote 5. no ar: não"),
("RC5-254", "aberto", "pacote igual: sem artilheiro em DF 1971-1975 (Dinarte 8, Celino 8, Humberto 12, Lucas 11, Nemias e Boy 6 seguem fora); a coleta deixou para o lote 5 (o D-254 pediu antes os consertos no ar): motivo confere. no ar: sim"),
("RC5-255", "aberto", "pacote igual: DF 2004 Sobradinho +3 (16 p, 6º), 2007 Luziânia -3 (7 p), 2002 Candango EC -2 (62 p); lote 5, motivo confere. no ar: sim"),
("RC5-256", "aberto", "pacote igual: MS 2002 Ponta Porã -1, 2008 Misto +2 (vice, 48 p), 2001 Moreninhas -3, 2021 Costa Rica EC -3; lote 5, motivo confere. no ar: sim"),
("RC5-259", "aberto", "pacote igual: toda linha com ajuste segue 'punição de pontos (Wikipédia)', também os bônus novos de DF 1989 (+1 dos campeões de turno) e os do SE; lote 5, motivo confere. no ar: sim"),
("RC5-260", "aberto", "pacote igual: D-247 não aplicada (MS 2000, 2001, 2003, 2008 por pontos crus); lote 5, motivo confere. D-247 aplicada: não. no ar: sim"),
("RC5-283", "corrigido", f"1950 Interior em 1951-02-11/18/25 (final estadual 1951-03-04/11); 1953 em 1954-01-31 e 02-14 e final 1954-03-14/21/28; 1954 Interior 1955-02-20/27 e 03-06 e final 1955-03-13/27; sem a nota 'ano trocado'. {F}"),
("RC5-287", "aberto", "feitos 12 dos 14 (W.O. sem gols com o placar de campo na nota): 1945, 1947, 1948, os 8 do Confiança em 1949 (Confiança 0 p, como a tabela da página) e 1974. Faltam os 2 'apparently': 1954 Cotinguiba 1-1 Confiança e 1998 Sergipe 0-0 Estanciano; prova nova: as tabelas da própria página os contam como vitória (1954 1º turno Confiança 4V 2E 1D 10 p, Cotinguiba 2V 0E 4D; 1998 1ª fase Sergipe 8V 2E 4D 26 p, Estanciano 3V 4E 7D). no ar: sim"),
("RC5-288", "corrigido", f"2015 Coritiba-SE ajuste -3 e -3 pts; 2009 Itabaiana sem ajuste (28 pts). {F}"),
("RC5-292", "corrigido", f"1987: sai o Lagarto 1-0 Estanciano suspenso de 07/06; fica o 0-0 de 10/06 (128 jogos; Estanciano 34 J, Lagarto 28 J). {F}"),
]
ent = [x["id"] for x in csv.DictReader(open(S + r"\abertos_BR13.csv", encoding="utf-8"))]
assert sorted(ent) == sorted(i for i, _s, _n in R), (set(ent) ^ {i for i, _s, _n in R})
with open(S + r"\reconf_BR13.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    ordem = {i: k for k, i in enumerate(ent)}
    for r in sorted(R, key=lambda r: ordem[r[0]]):
        w.writerow(r)
N = [
("BR13-N01", "bra-se-1", "B punições e bônus (depois do RC5-270)", "1975; 1997; 1998; 2000", "Confiança; Vasco-SE; Coritiba-SE; Lagartense; Itabaiana; Sergipe",
 "pacote (a87cfb670, igual a dfd9b513): 1975 Confiança -1 (26 p), 1997 Vasco-SE +3 (37 p), 2000 Coritiba-SE +1 (22 p), todos com 'punição de pontos (Wikipédia)'; sem os bônus da página: 1997 fase final Confiança +5, Itabaiana +1, Sergipe +1 e 1998 Lagartense +2 (só o Vasco +1 de 1998 entra)",
 "se1975: a tabela do 2º turno dá Confiança 2 0 1 1 com 0 p (erro de conta, sem nota); se1997: 3º turno Vasco 8 4 2 2 com 17 p (14 pela conta), sem nota; se2000: classificação geral Coritiba 22 5 6 11 com 22 p (21 pela conta): o BONUS de punicoes.py casa com o texto geral 'winner of each stage gets bonus points', que não é do Coritiba; se1997 'Table [bonus points between square brackets]' Itabaiana [1], Confiança [5], Sergipe [1] (3 linhas de 3 com diferença: das_tabelas toma por outra regra); se1998 'Olimpico Lagartense ... 2 extra points Final Stage'. Nenhum campeão ou vice muda | SUGESTÃO: sem ajuste em 1975 Confiança, 1997 Vasco e 2000 Coritiba (ou só com 2ª fonte); bônus 1997 Confiança +5, Itabaiana +1, Sergipe +1 e 1998 Lagartense +2 (AJUSTE_MANUAL), com a nota da página; junto com RC5-255/256 no lote 5; fonte: https://www.rsssfbrasil.com/tablessz/se1997.htm ; https://www.rsssfbrasil.com/tablessz/se2000.htm ; https://www.rsssfbrasil.com/tablessz/se1975.htm ; https://www.rsssfbrasil.com/tablessz/se1998.htm; mexer em: coleta/comum/punicoes.py (BONUS/DESCONTO pelo clube, não pela página toda) e coleta/bra-se-1/importar.py (SEM_AJUSTE/AJUSTE_MANUAL)",
 "https://www.rsssfbrasil.com/tablessz/se1997.htm", "baixa", "coleta-brasil", "aberto"),
("BR13-N02", "bra-se-1", "C fases (1954)", "1954", "",
 "pacote (a87cfb670): 29 jogos em 'Fase regional / Divisão Principal - Desempate': o desempate do 1º turno (Confiança x Paulistano 22/08, Sergipe x Paulistano 05/09) e todo o 2º turno (de 11/09/1954 a 09/01/1955, com o desempate Pirambu 0-0 Confiança); em dfd9b513 eram 'Semifinal' (1) e 'Fase final' (28), também errado; formato '4 grupos + mata-mata'",
 "se1954: 'MAIN DIVISION - FIRST STAGE' / 'Tiebreak' (Semifinals, Final) / 'MAIN DIVISION - SECOND STAGE' / 'Tiebreak' / 'MAIN DIVISION - FINALS'; o rótulo 'Desempate' da 1ª seção vale para tudo até as finais. Efeito da troca da chave 'Aracaju}' (lote 2); pódio igual (Confiança, Passagem, Pirambu); muda a ordem de 4º a 8º | SUGESTÃO: grupos 'Divisão Principal - 1º turno', '- 1º turno - Desempate', '- 2º turno', '- 2º turno - Desempate' e '- Final'; fonte: https://www.rsssfbrasil.com/tablessz/se1954.htm; mexer em: coleta/bra-se-1/rsssf_se1.py (títulos 'FIRST/SECOND STAGE' e 'Tiebreak')",
 "https://www.rsssfbrasil.com/tablessz/se1954.htm", "baixa", "coleta-brasil", "aberto"),
]
with open(S + r"\novos_BR13.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                "gravidade", "quem_corrige", "situacao"])
    for r in N:
        w.writerow(r)
print("ok", len(R), len(N))
