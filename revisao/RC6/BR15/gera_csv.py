"""RC6 BR15: grava reconf_BR15.csv e novos_BR15.csv no SCRATCH/RC6 (pacote de a87cfb670, regressão contra dfd9b513)."""
import csv, os
S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
FR = "banco/site: falta recarga"
R = [
 ("BRAC1-003", "corrigido", f"2004 Atlético-AC ajuste_pontos -6 (11 pontos; AJUSTE_MANUAL da 1ª fase); 1995 Juventus e Atlético +2 e 2010 Plácido de Castro -6 continuam; {FR}"),
 ("BRAC1-006", "corrigido", f"2003-06-05 Rio Branco 1-0 Vasco da Gama na fase 'Primeira fase - Desempate' (fases.csv 2003: Primeira fase, Desempate, Segunda fase); {FR}"),
 ("BRAC1-007", "aberto", "classificações de 1991, 1997, 2000, 2003, 2004 e 2023 iguais a dfd9b513 (2004: 3º Independência 16, 4º Andirá 15, 5º Vasco 18, 6º Atlético 11 com o -6); é o RC5-014 (código comum), adiado para o lote 5 (motivo verdadeiro: a87cfb670 não mexe no código comum da classificação); D-02/D-247 aplicada: não; no ar: sim"),
 ("BRAC1-008", "corrigido", f"2010 Juliano César 14, 2011 Jô e Nílton Goiano 11, 2014 Gustavo 9, 2017 Marcelo Brás 11 (Bola + Campeões do Futebol); 1989, 1990, 2000 e 2002 sem artilheiro com as duas versões na observação (D-75); 2020 Ciel 10 e 2021 Digão 7 com RSSSF + Bola; 2025 sem artilheiro (só o CdF; D-75); {FR}"),
 ("BRAC1-009", "corrigido", f"2008-05-25 Náuas 0-1 Plácido de Castro (placares_corrigidos.csv, nota ogol e Bola); a ordem 4º Plácido/5º Independência de 2008 mudou por isso; {FR}"),
 ("BRAC1-010", "nao-e-erro", "D-179 A: vice 1951 Independência; a observação agora traz o América do Campeões do Futebol e do Na Marca da Cal e o vice dividido do Futebol Nacional; D-179 aplicada: sim"),
 ("BRAC1-012", "aberto", "feitos Pitiú, Vanílson, Mássimo, Juscelíneo (contra), Gessé e João Paulo (2022) e os '(2)'; ficam 12 gols com U+FFFD: 2004-2006 'Bab\ufffd' (4), 'Valcl\ufffdcio' (5), 'Tat\ufffd' (2), 'W\ufffdnderson' (1) (a coleta diz sem fonte para a letra; a grafia da sugestão não está no cache da revisão); no ar: sim"),
 ("BRAC1-013", "corrigido", f"2022, 2023 e 2024: 'Primeira fase' (2 grupos) e 'Fase final' (hexagonal; nome genérico no lugar de 'Hexagonal final'); 2024 também 'Torneio de rebaixamento' antes da Fase final; com a ordem nova o 3º de 2024 passa a Vasco da Gama (8 pts no hexagonal) e o Rio Branco a 4º (7); {FR}"),
 ("RC5-265", "corrigido", f"nenhum autor com '(n)' no gols.csv do AC: 2009 Josa, Leonardo, Artemar (3 gols), Carlinhos, Rafael, Araújo, Aílton, Testinha, Juliano César, Milton Melgar e 1950 Andremedes (2 pênaltis) com os n gols; gols sem jogador 18 -> 7; {FR}"),
 ("BRES1-003", "corrigido", f"D-190 A: o 'Santos' de 1942 é o Santos de Aribiri (Vila Velha; Vitória 4-1 Santos de Aribiri, 9º), com a nota na edição; 'Santos de Vitória' saiu do clubes.csv (ver BR15-N01: o nomes_fonte perdeu o nome de 1963); D-190 aplicada: sim; {FR}"),
 ("BRES1-004", "aberto", "2005-02-19 Estrela do Norte 3-1 Cachoeiro e 2005-04-30 Estrela do Norte 3-0 Jaguaré iguais (FN e Bola 2-1 e 3-1; a tabela da página fecha com os do pacote); falta 3ª fonte (o ogol não tem 2005: es1_2005.json vazio); no ar: sim"),
 ("BRES1-005", "aberto", "feitos 8 (2005 Estrela x Vitória 09/04 e Serra x Veneciano 29/04; 2009 Rio Bananal x São Mateus, Vilavelhense x São Mateus e GEL x Rio Branco; 2013 Real Noroeste x Conilon, Aracruz x Conilon, final 19/05) e a semifinal Aracruz 4-2 Real Noroeste de volta a 06/05; faltam 12 em que FN, Bola E o ogol concordam contra a página: 2009 Serra 2-1 Desportiva 23/01 (24/01), Serra 1-2 Linhares FC 30/01 (31/01), Desportiva 1-0 Jaguaré e Vilavelhense 1-0 Linhares 15/02 (14/02), Desportiva 1-1 Rio Bananal e GEL 2-1 Linhares 01/03 (28/02), Desportiva 0-1 Rio Branco 15/03 (14/03), Linhares 1-1 Desportiva 22/03 (20/03), Desportiva 3-0 GEL 19/04 (18/04); 2013 Linhares 1-3 Real Noroeste 16/02 (17/02), Rio Branco 4-0 Espírito Santo 30/03 (31/03), Espírito Santo 1-3 Conilon 21/04 (20/04); e 2005 CTE Colatina 3-0 Veneciano e São Mateus 2-0 Vilavelhense 10/04 (FN e Bola 09/04, como o Estrela x Vitória do mesmo dia, que foi corrigido); revisao/RC6/BR15/fn_bola.txt; no ar: sim"),
 ("BRES1-006", "corrigido", f"observação de 1982 e 1983: datas da página com clubes em dois jogos no mesmo dia (22/07/1982; 15/05, 29/05, 19/06 e 07/08/1983), sem 2ª fonte; {FR}"),
 ("BRES1-007", "corrigido", f"2013 David Dener 14 com a nota de que o FN dá 9; 2014 só Geraldo 10, com a nota dos 12 do FN e do Madison só na RSSSF (Madison saiu); {FR}"),
 ("BRES1-008", "aberto", "feitos 'Marco Antônio og' (2012, 2 gols contra), 'Marcelo Cabeção' sem o parêntese, 'Willian pen' (pênalti) e os '?'; fica só 1980-0058 'Aor?' (a coleta: letra perdida na página); no ar: sim"),
 ("BRES1-009", "aberto", "clubes.csv igual: 'Sport Capixaba' (Colatina) em 2015 e 2016, sem 'Sport Linharense' de 2016; a coleta passa ao agente 1 (o pacote tem um nome por clube; nome de época como o BRSE1-012): motivo verdadeiro, mas sem prazo; no ar: sim"),
 ("RC5-262", "corrigido", f"1998: os 3 jogos de 'Scores missing' (Rio Branco x Comercial awd, Mimosense x Comercial e Estrela x RBVN) sem data; os 5 jogos de 'April 25th and 26th' sem data com a nota 'data entre 25/04 e 26/04' (D-228), entre eles o Rio Branco x Linhares awd; nenhum clube com 2 jogos em 05/04/1998; {FR}"),
 ("RC5-263", "corrigido", f"1998: Linhares 3-1 Aracruz, RBVN 1-1 Mimosense, Vitória 1-0 Desportiva e Estrela 1-1 São Mateus de volta a 1998-03-18; {FR}"),
 ("RC5-264", "corrigido", f"2024: semifinais Vitória 0-1 RBVN 23/03, Rio Branco 2-1 Porto Vitória 30/03 e RBVN 2-1 Vitória 31/03 (ogol, datas_corrigidas.csv); RBVN 1-2 Rio Branco (07/04) e Rio Branco 0-1 RBVN (13/04) de volta à fase 'Final'; fases.csv 2024 com Semifinal mata_mata e Final; {FR}"),
 ("RC5-268", "aberto", "feitos Roniê, Yomísio e Élcio; ficam 11 gols com U+FFFD em 2004-2007: 'G\ufffd' (3), 'Fai\ufffdli' (2), 'F\ufffd', 'Big\ufffd', 'Ronni\ufffd', 'W\ufffdldon', 'Rafael Zar\ufffd', 'Mo\ufffdses' (este só cabe Moisés); testar_carga ainda não trava U+FFFD em gols.csv; no ar: sim"),
 ("BRTO1-002", "aberto", "D-192 aplicada: não; adiada para o lote 5 junto com a D-187 (COMECE-AQUI da coleta Brasil): é verdade, coleta/bra-serie-c/importar.py ainda tem _INTERCAP = ('3293', ...) e a Série C (pacote de 6121ddd97) tem 'Paraíso' com os nomes rsssf INTERCAP(TO)/Intercap de 1995; no ar: sim"),
 ("BRTO1-003", "aberto", "2005-04-14 Intercap 0-2 Colinas igual (FN e Bola 1-2; a tabela da página fecha com 0-2, Intercap 18-33); falta 3ª fonte (o ogol do Tocantinense começa em 2006); no ar: sim"),
 ("BRTO1-004", "corrigido", f"2003: 6º Interporto e 7º Tocantins-TO (a classificação geral publicada só vale quando segue a fase alcançada, D-02); {FR}"),
 ("BRTO1-005", "corrigido", f"2020 Thiago Accioli e Afonso, 5 (FN); 2023 Everson Bilau e Tony Love, 5 (FN e Bola); {FR}"),
 ("BRTO1-006", "aberto", "clubes.csv: 'Paraíso' (3293) com cidade 'Paraíso'; adiado para o lote 5 com a D-192 (cadastro comum e Série C): motivo verdadeiro; no ar: sim"),
 ("BRAP1-002", "corrigido", f"2008 Independente 2-0 Macapá, Santos 3-1 São Paulo e São Paulo 1-1 Macapá (placares_corrigidos.csv); conferencia 2008: 0 tabelas divergentes; a ordem 5º-8º de 2008 segue a tabela da página; {FR}"),
 ("BRAP1-003", "corrigido", f"2005: finais São José 3-3 Amapá em 10/08 e Amapá 0-1 São José em 17/08 (Bola; datas_corrigidas.csv); ninguém com 2 jogos em 10/07; {FR}"),
 ("BRAP1-005", "aberto", "feitos 11 dos 15 (2005 18/06; 2006 23/03, 08/04, 27/04; 2007 07/07; 2008 21/04, 26/04, 25/06, 01/07; 2013 10/10; 2022 05/05) e mais a 2ª final de 2013 (12/10); faltam 4 em que FN e Bola concordam: 2007 São Paulo 0-1 São José 06/06 (08/06), 2008 São Paulo 1-2 Trem 25/04 (24/04), 2011 São Paulo 0-2 São José 30/07 (31/07, mando invertido nas duas) e 2011 Trem 0-0 Ypiranga 09/09 (08/09; o FN tem o mesmo mando e placar, a coleta diz que 'não casou pelo placar'); revisao/RC6/BR15/fn_bola.txt; no ar: sim"),
 ("BRAP1-006", "corrigido", f"D-194 A: vices 1945 Macapá, 1952 Macapá, 1960 Trem, 1964 e 1965 Independente-AP, 1969 Ypiranga-AP, 1974 Guarany-AP (também vice na classificação), 1979 Trem, 1981 Independente-AP, 1982 e 1989 Amapá, com a nota 'pela Wikipédia e pelo Bola n@ Área (D-194 A)' (ver BR15-N02: o texto antigo 'vice pela Wikipédia e pelo Futebol Nacional' ficou em 8 delas); D-194 aplicada: sim; {FR}"),
 ("BRAP1-007", "corrigido", f"observação de 2021: a semifinal Santos x Ypiranga (24 e 28/10) jogada depois da final (21 e 24/09) e as semifinais Santos x Independente de 14 e 17/09 canceladas (FN), o ogol e o Bola com as do Independente; {FR}"),
 ("BRAP1-008", "corrigido", f"1975 Antúsio 12 com a nota 'o Futebol Nacional (resumo) dá Antúsio com 11 gols'; {FR}"),
 ("BRAP1-011", "aberto", "1975 continua sem o São José 1-1 Trem de 26/10 (FN); a coleta adia para o lote 5 (o Amapaense não tem o JOGOS_DO_FN do Capixaba: verdade); 1973 só o Santana 5-2 Guarany (a página só tem esse); no ar: sim"),
 ("RC5-261", "corrigido", f"1973: os 5 jogos de 'JOGOS QUE FALTAM OS RESULTADOS' (Trem x Independente, Ypiranga x Independente, Macapá x Guarany, São José x Trem, Amapá x Treze de Setembro) sem data; ninguém com 2 jogos em 18/11/1973; {FR}"),
 ("RC5-266", "corrigido", f"1995 Amapá ajuste_pontos -5 e -4 pontos na classificação final e em tabelas_publicadas (Segunda fase); {FR}"),
]
ab = list(csv.DictReader(open(os.path.join(S, "abertos_BR15.csv"), encoding="utf-8")))
ids = [a["id"] for a in ab]
assert sorted(ids) == sorted(r[0] for r in R) and len(R) == len(set(r[0] for r in R)), (set(ids) ^ set(r[0] for r in R))
with open(os.path.join(S, "reconf_BR15.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"])
    por = {r[0]: r for r in R}
    for i in ids:
        w.writerow(por[i])
N = [
 ("BR15-N01", "bra-es-1", "nomes da fonte (regressão)", "1963", "Santos de Aribiri",
  "pacote: clubes.csv do Santos de Aribiri com nomes_fonte 'fn:Santos de Aribiri:1964|rsssf:SANTOS:1942'; em dfd9b513 era 'fn:Santos de Aribiri:1964|rsssf:Santos de Aribiri:1963' (o vice de 1963, edição sem jogos, continua Santos de Aribiri)",
  "com a D-190 o clube ganhou o nome 'rsssf:SANTOS' de 1942 e a condição do pódio sem jogos (not any(not k.startswith('rsssf:' + bruto[3:] + '|') ...)) deixa de gravar o nome do vice de 1963; só o nomes_fonte muda (usado pelo baixar_escudos.py) | SUGESTÃO: gravar também 'rsssf:Santos de Aribiri:1963' (o nome do pódio entra sempre que ainda não está no nomes_fonte); fonte: git show dfd9b513:data/coleta/bra-es-1/pacote/clubes.csv; mexer em: coleta/bra-es-1/pacote.py (linhas 229-233, PODIO_SEM_JOGOS)",
  "data/coleta/bra-es-1/pacote/clubes.csv", "baixa", "coleta-brasil", "aberto"),
 ("BR15-N02", "bra-ap-1", "observação da edição (D-194)", "1945; 1952; 1960; 1969; 1979; 1981; 1982; 1989", "",
  "pacote: edicoes.csv diz 'vice pela Wikipédia e pelo Futebol Nacional' e, na mesma observação, 'vice: <clube>, pela Wikipédia e pelo Bola n@ Área (D-194 A); o Futebol Nacional não dá o vice'",
  "o texto do pódio sem jogos ('vice pela Wikipédia e pelo Futebol Nacional'; em dfd9b513 'vice indefinido (só a Wikipédia o dá)') contradiz a nota da D-194 nas 8 edições sem jogos | SUGESTÃO: nas edições do vice da D-194, o texto do pódio 'vice pela Wikipédia e pelo Bola n@ Área (D-194 A)', sem repetir; fonte: docs/revisao/decisoes-guilherme.md (D-194); mexer em: coleta/bra-ap-1/pacote.py (vice_txt, linha 240)",
  "data/coleta/bra-ap-1/pacote/edicoes.csv", "baixa", "coleta-brasil", "aberto"),
]
with open(os.path.join(S, "novos_BR15.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"])
    for n in N:
        w.writerow(n)
print(len(R), "reconf;", len(N), "novos")
