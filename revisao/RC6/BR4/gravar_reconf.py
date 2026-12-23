"""RC6/BR4: grava SCRATCH/RC6/reconf_BR4.csv (situação nova de cada id de abertos_BR4.csv) e novos_BR4.csv.
As notas vêm da conferência feita com regressao.py, varr_diff.py, fn_pacote.py, sumidos.py, d67_datas.py, ver.py e
painel_x_pacote.py (saídas nesta pasta). Uso: python -I revisao/RC6/BR4/gravar_reconf.py <SCRATCH>"""
import csv
import sys

S = sys.argv[1] + r"\RC6"
OK = "banco/site: no ar (painel/dados de 22/12 = pacote)"
R = [
    ("BRASC1-004", "corrigido", "SC 1976: 08/08 Juventus de Rio do Sul x Figueirense agora 'awd' sem gols, com 'placar de campo 1-1' na observação (D-59/D-15); vice Juventus de Rio do Sul; a final cancelada saiu; a nova final de 03/10 e 10/10 com o Joinville está lá; gols de 1976 413 -> 411. D-59 aplicada: sim; " + OK),
    ("BRASC1-010", "aberto", "SC: 1964-1993 completados (D-60), mas seguem sem nenhum jogo 1925, 1926, 1934, 1943 e 1945, que o FN tem com placar (13, 19, 20, 8 e 8 jogos; 1928: 3), e a nota 'edição sem jogos em nenhuma fonte' continua falsa; pelo critério da D-60 (abaixo de 90%) entram, como já entraram 1924, 1935 e 1954 (CL4-022 parte 1). D-60 aplicada: parcial; no ar: sim"),
    ("BRARJ1-002", "corrigido", "RJ: 1921 Flamengo, América, Andarahy, Bangu, Botafogo, São Cristóvão, Fluminense 7º (repescagem) e a Série B (Villa Isabel, Carioca FC, Vasco, Americano FC Rio, Palmeiras-RJ) abaixo; 1922 3º Fluminense; 1923 3º São Cristóvão; 1915, 1998 e 2017 seguem certos; " + OK),
    ("BRARJ1-006", "corrigido", "RJ: sem data 1952 0, 1953 0, 1984 0, 1991 3 (Miguel Couto, cancelados no FN); placar diferente do FN nesses anos 24/32/18/12 -> 0/0/0/0; iguais ao FN 1952 100/110, 1953 145/147, 1984 128/135, 1991 246/260 (o resto com 1 a 3 dias de diferença); " + OK),
    ("BRARJ1-007", "corrigido", "RJ: nenhum jogo repetido (mesmo dia e clubes) no pacote; saíram 1913-11-23 São Cristóvão x América (anulado, refeito em 30/11) e o Carioca FC x Palmeiras-RJ de 06/01/1920 (anulado); 2000 Volta Redonda 0-1 Americano em 09/02 (FN); " + OK),
    ("BRARJ1-009", "aberto", "RJ: placar diferente do FN 197 -> 112 (a queda vem do BRARJ1-006 e dos W.O.); o resto espera jornal (D-13); 3ª fonte tentada (busca na web; 10 min no total com MG e Independente-PR): nada novo. D-13 aplicada: sim (mantém); no ar: sim"),
    ("BRARJ1-010", "corrigido", "RJ 1906: os 3 W.O. (17/06 Rio Cricket x Paysandu, 16/09 Paysandu x Bangu, 28/10 Football and Athletic x Rio Cricket) agora 'awd' sem gols, vencedor na observação (D-59/D-15). Sobram 6 'awd' com gols em 1998, 2000 e 2002 (ex.: 2000-02-09 Serrano 1-0 Cabofriense), fora deste id. D-59 aplicada: sim; " + OK),
    ("BRARJ1-012", "corrigido", "RJ 1980 159 jogos = FN (158 iguais em data e placar; 1 'awd'), sem jogo em dobro nem clube com 2 jogos no dia; 1912 AFRJ 27 jogos e o FN tem 26 com placar (6 'Cancelado'); 1995 fica com 170 de 182 (93%, sem o Torneio da Morte e a repescagem), fora do critério de 90% da D-60 que a D-67 manda seguir. D-67 aplicada: sim; " + OK),
    ("BRARJ1-015", "corrigido", "RJ: 2002 na ordem da data (1º Turno, 2º Turno, Segunda fase, Semifinal, Final); 2004 com 1º Turno - Semifinal/Final e 2º Turno - Semifinal/Final em fases próprias, sem o falso 'Torneio de rebaixamento'; " + OK),
    ("BRAMG1-001", "corrigido", "MG: 1937 Retiro 1-2 Atlético de 02/01/1938 (só ogol) saiu; 1959 Curvelo 1-1 Guarani em 09/08 (FN); nenhum par repetido real (a varredura só acha 1940-12-29 Atlético x Cruzeiro 'n/p' da fase única, que a RSSSF dá como não jogado, ao lado do 1º jogo da final); " + OK),
    ("BRAMG1-003", "aberto", "MG: 114 placares diferentes do FN (10/12: 114); a coleta deixou aberto (D-13, jornal); 3ª fonte tentada (busca na web): nada novo. D-13 aplicada: sim (mantém); no ar: sim"),
    ("BRAMG1-004", "nao-e-erro", "MG: o pacote tem todos os jogos com placar do FN: 1918 17 (FN 15 com placar; 10 'Cancelado' e 3 'resultado desconhecido'), 1928 72 (69), 1930 42 (40), 1940 23 (22; 9 'Cancelado'), 1926 31 (26), 1927 58 (58), 1942 30 (30), 1920 32 (31); pelo critério da D-60/D-67 nenhum ano do Mineiro no escopo entra (só 1976 e 2026, torneios à parte). D-67 aplicada: sim; prova: revisao/BRA/fn_jogos_bra-mg-1.json e revisao/RC6/BR4/fn_comparar_bra-mg-1.txt; no ar: não"),
    ("BRARS1-005", "corrigido", "RS: sem data 614 -> 99; só 9 deles casam com jogo do FN que tem data (anos de zonas, 1934-1939); os outros o FN também dá sem data (1925-1941, 1960); 1962-1974 com 0 a 27 sem data; " + OK),
    ("BRARS1-007", "corrigido", "RS 1977: 311 jogos, os 311 iguais ao FN em data e placar (data diferente 18 -> 0); " + OK),
    ("BRARS1-008", "corrigido", "RS: nenhum jogo repetido no pacote; 1995 Brasil de Farroupilha 2-2 Grêmio em 30/06 (FN) e 0-0 em 08/07 (fase final); 1978 vem todo do FN (D-67), com Esportivo 0-1 Inter em 04/10 (sobra 1995-06-18 com o Brasil de Farroupilha em 3 jogos, que é do RC5-100); " + OK),
    ("BRARS1-009", "corrigido", "RS 1970 234, 1978 417 e 1979 499 jogos = FN (todos iguais em data e placar, sem jogo em dobro RSSSF/FN); 1962 119 (FN 129 com placar, 92%), 1968 175 (177) e 1996 217 (233, 93%: faltam os 16 jogos do 15 de Novembro) ficam pelo critério de 90%. Mas a data do FN em 1979 pôs 9 jogos em 01/04 (BR4-N02). D-67 aplicada: sim; " + OK),
    ("BRAPR1-004", "corrigido", "PR: datas fora da temporada 1963 79 -> 0, 1964 40 -> 0, 1965 42 -> 0, 1960 6 -> 0 (Portuguesa Londrinense pelo FN); 2005 J.Malucelli 2-0 Iraty em 27/02; 1957, 1961, 1962, 1972 e 2003 seguem certos; " + OK),
    ("BRAPR1-005", "corrigido", "PR: sem data 530 -> 59; só 4 casam com jogo do FN que tem data (1970 Ferroviário 2-0 Athletico, 15/04; 1993 Paraná 1-1 Londrina, 14/07; e 2 de 1993 que o FN põe em 1997, fora pela trava); " + OK),
    ("BRAPR1-006", "corrigido", "PR 1924 34, 1955 130, 1980 390 e 1996 192 jogos = FN em data e placar, sem jogo em dobro nem clube com 2 jogos no dia; mas os nomes do FN 'Toledo FC' (1980), 'Toledo EC' e 'Maringá FC' (1996) caíram nos cadastros errados (BR4-N01). D-67 aplicada: sim; " + OK),
    ("RC5-001", "corrigido", "RJ 1999: os 8 jogos da Fase preliminar com o 'Cabofriense' (AD); clubes.csv: rsssf:Cabofriense:1999-2021 no Cabofriense e a AA Cabofriense só até 1992; " + OK),
    ("RC5-002", "corrigido", "RJ 2000: 153 jogos = FN; seletiva Madureira 1-1 América em 29/01 e 2-1 Bangu em 01/03; os do 1º Turno (12/04 e 22/04) de volta; " + OK),
    ("RC5-003", "corrigido", "RS: 1978 Grêmio 3-0 Estrela em 03/09 (1978 todo do FN); 1980 Inter 0-0 Grêmio de 23/11 de volta (270 = FN); 1995 os dois Ypiranga 1-0 Inter (15/04 e 19/07; o 2º com a data do ogol, FN 21/07); 1978 Esportivo 0-1 Inter em 04/10; " + OK),
    ("RC5-004", "corrigido", "MG: 1973 125 jogos = FN (Nacional Atl. Muriaé 0-2 Valeriodoce de volta); 1982 200 jogos (Caldense 1-2 Valeriodoce de volta, FN 14/11); " + OK),
    ("RC5-005", "corrigido", "RJ 1907: Fluminense e Botafogo 'campeao', ninguém 'vice' (Football and Athletic 3º) (D-07); " + OK),
    ("RC5-006", "corrigido", "MG 1956: Atlético-MG e Cruzeiro 'campeao', Democrata-SL 3º sem 'vice' (D-07); " + OK),
    ("RC5-007", "corrigido", "SC 1964 vice Internacional-SC (com a nota do vice dividido do FN) e 1966 vice Comercial-SC; o Metropol fica 3º nos dois; " + OK),
    ("RC5-008", "corrigido", "PR 1964: vice Seleto; a Fase final tem os 5 jogos da página (14/03 a 11/04/1965: Grêmio Maringá 2-1 Cambará, Seleto 3-1 Cambará, Seleto 2-2 Grêmio Maringá, Cambará 0-1 Grêmio Maringá, Grêmio Maringá 2-0 Seleto); Cambará 3º; " + OK),
    ("RC5-009", "corrigido", "PR 1961-1962: clube novo 'Operário (Cambará)' com os jogos da Zona Norte Velho; o Operário-PR sem 2 jogos no mesmo dia; " + OK),
    ("RC5-010", "corrigido", "SC: sem data 909 -> 179 (1971 2, 1982 82, 1988 0, 1998 1, 1999 2); só 18 casam com jogo do FN que tem data; os 82 de 1982 o FN não tem (FN 172 jogos, pacote 307); 1988-01-28 só com 1 jogo; " + OK),
    ("RC5-011", "corrigido", "GO 2018 Vila Nova 1-3 Aparecidense em 04/03 (FN); 1996 e 1997 sem nenhum jogo sem data; " + OK),
    ("RC5-020", "corrigido", "= RC5-001: Carioca 1999 no 'Cabofriense' (AD); a AA Cabofriense só 1987-1992; " + OK),
    ("RC5-101", "corrigido", "RS 1979: um só '14 de Julho-PF' (11º, 50 J); 20 clubes na classificação; 1979 inteiro do FN (499 jogos); " + OK),
    ("RC5-102", "corrigido", "PR: clube novo 'Guarani (Bandeirantes)' em 1961 (18 J), 1963 (17) e 1964 (11); o Guarani-PR de Ponta Grossa com 28, 27 e 23; sobra 1963-11-17 com o Guarani (Bandeirantes) e o Cambará em 2 jogos, por um jogo que a página dá sem data (BR4-N03); " + OK),
]
N = [
    ("BR4-N01", "bra-pr-1", "E clube (identidade; regressão da D-67)", "1980; 1996", "Toledo FC; Maringá FC 1995",
     "pacote: nos anos que vieram do Futebol Nacional (D-67, f74759fa) os jogos do 'Toledo FC' foram para o cadastro 'Toledo' (o Toledo EC de 2006-2021) em 1980 (33 jogos) e 1996 (9), e os do 'Maringá FC 1995' para o 'Maringá' (o de 2014-2026) em 1996 (24 jogos); no pacote o Toledo FC joga 1979 e 1981-1997 e o Maringá FC 1995 joga 1997-1998, com 1980 e 1996 no meio em outro cadastro; clubes.csv: Toledo = fn:Toledo EC:1996, fn:Toledo FC:1980, ogol:Toledo:2006-2021; Maringá = fn:Maringá FC:1996, ogol:Maringá:2014-2026. Em 10/12 os dois anos tinham Toledo FC e Maringá FC 1995 (revisao/RC6/BR4/sumidos_saida.txt)",
     "O próprio clubes.csv dá ao 'Toledo FC' rsssf:Toledo:1979-1997 (e o FN escreve 'Toledo FC' em 1980) e ao 'Maringá FC 1995' rsssf:Maringá:1997-1998; o cadastro 'Toledo' (Toledo Colônia Work/Toledo EC) só aparece de 2006 em diante e o 'Maringá' de 2014 em diante | SUGESTÃO: 1980 e 1996 'Toledo FC'; 1996 'Maringá FC 1995'; a coleta disse 'nenhum clube novo', mas o casamento do nome do FN pegou o cadastro errado; fonte: data/coleta/bra-pr-1/pacote/clubes.csv e revisao/BRA/fn_jogos_bra-pr-1.json (1980 e 1996); mexer em: coleta/bra-pr-1 (mapa de nomes do FN da D-67, fn:Toledo FC/Toledo EC/Maringá FC)",
     "data/coleta/bra-pr-1/pacote/clubes.csv", "media", "coleta-brasil", "aberto"),
    ("BR4-N02", "bra-rs-1", "C datas (clube com 2 jogos no mesmo dia; regressão da D-67)", "1979", "",
     "pacote: 18 jogos do 1º Turno em 1979-04-01, 15 clubes com 2 jogos nesse dia (ex.: Grêmio: Brasil de Pelotas 0-0 Grêmio e Grêmio 3-1 Farroupilha; Novo Hamburgo: 1-0 Farroupilha e 1-0 14 de Julho-PF). Em 10/12, 9 deles estavam em 04/04 (Brasil de Pelotas 1-0 Bagé, Caxias 1-1 Esportivo, Estrela 1-1 Gaúcho) e 05/04 (SE São Borja 0-0 São Paulo, Avenida 2-1 Guarany de Bagé, Cachoeira 0-0 Riograndense, Inter-SM 0-0 Juventude, Grêmio 3-1 Farroupilha; Novo Hamburgo 1-0 14 de Julho também no ogol)",
     "O FN põe duas rodadas em 01/04/1979; a RSSSF dá a rodada do meio da semana em 04 e 05/04 e o ogol confirma 05/04 (a coleta já tinha visto isso em 15/12: 'o FN põe dois jogos do 14 de Julho em 01/04'). A D-67 trouxe o ano inteiro do FN e tirou o datas_corrigidas.csv | SUGESTÃO: os 9 jogos com as datas da RSSSF (04/04 e 05/04), que a RSSSF e o ogol dão; fonte: data/coleta/bra-rs-1/rsssfbrasil (rs1979) e git show 773deb0b:data/coleta/bra-rs-1/pacote/partidas.csv; mexer em: coleta/bra-rs-1 (caminho do FN da D-67: aplicar a trava 'clube que já joga no dia' ou uma correção de data por cima do FN)",
     "revisao/RC6/BR4/varr_diff_saida.txt; revisao/RC6/BR4/d67_datas_saida.txt", "media", "coleta-brasil", "aberto"),
    ("BR4-N03", "bra-pr-1", "C jogo repetido (data herdada)", "1963", "Guarani (Bandeirantes); Cambará",
     "pacote: 2º Turno da Norte Velho com Guarani (Bandeirantes) 1-3 Cambará duas vezes (1963-09-15 e 1963-11-17); o de 17/11 deixa os dois clubes com 2 jogos no dia (Cambará 2-0 Jacarezinho; Guarani (Bandeirantes) 3-2 Ribeirão Claro); o Cambará W-0 Santa Mariana da página não está no pacote (já era assim em 10/12, com o nome Guarani-PR)",
     "RSSSF pr1963 'RETURNO NORTE VELHO': [sep 15] Guarani 1-3 Cambará; no fim, '[date unknowed] Cambará W-0 Santa Mariana | Guarani 1-3 Cambará' (o leitor herdou a data de [nov 17]) | SUGESTÃO: o 2º Guarani 1-3 Cambará sem data (ou fora, se for a repetição do de 15/09, conferindo com a tabela do returno) e o Cambará W-0 Santa Mariana como 'awd'; fonte: data/coleta/bra-pr-1/rsssfbrasil/pr1963.htm; mexer em: coleta/bra-pr-1/rsssf_pr1.py (bloco '[date unknowed]')",
     "data/coleta/bra-pr-1/rsssfbrasil/pr1963.htm", "baixa", "coleta-brasil", "aberto"),
]
ent = [r["id"] for r in csv.DictReader(open(S + r"\abertos_BR4.csv", encoding="utf-8"))]
assert sorted(x[0] for x in R) == sorted(ent) and len(R) == len(ent), set(ent) ^ {x[0] for x in R}
ordem = {i: n for n, i in enumerate(ent)}
R.sort(key=lambda x: ordem[x[0]])
with open(S + r"\reconf_BR4.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"]); w.writerows(R)
with open(S + r"\novos_BR4.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"])
    w.writerows(N)
from collections import Counter
print(len(R), Counter(x[1] for x in R), len(N))
