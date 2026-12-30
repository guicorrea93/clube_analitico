"""Grava SCRATCH/RC6/reconf_BR24.csv e novos_BR24.csv (reconferência de 30/12, pacote f0a64d701)."""
import csv

S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
R = "RECONF 30/12: f0a64d701: "
rec = [
    ("BRPI1-011", "aberto", R + "igual a fa589a5a9: 2003-07-09 River 3-3 Flamengo (2º Turno - Semifinal); 2008-04-20 4 de Julho 2-0 Piauí e 2009-04-02 Parnaíba 1-0 Flamengo seguem certos; as partes 1 a 3 não tratam: a página dá os seis autores do 3-3, o Bola 2-3 e o ogol hoje 2-2; pede decisão ou fonte de imprensa; no ar: sim"),
    ("BRPI1-018", "aberto", R + "1963 segue certo (classificação geral publicada: 5º Comercial 13, 6º Auto Esporte 12); falta 1961: 3º Auto Esporte 14, 4º Comercial 17 (calculada, pelos pontos da fase final). O motivo da parte 2 ('a página não publica a classificação final') NÃO é verdadeiro para 1961: a pi1961.htm tem 'Final Standings' com River e Piauí no topo (campeão e vice) e 3º Comercial 17, 4º Auto Esporte 14, 5º Fluminense, 6º Flamengo; o leitor do PI não a toma (a linha do River, 44-11, não fecha com o pacote, 39-8, mas pela parte 2 e pela D-263 (4)/D-74 a tabela final da página vale mesmo assim); D-74/D-263 aplicada: parcial; no ar: sim"),
    ("BRAC1-007", "corrigido", R + "AC 2003 feito: a 'Second Stage' é o 2º turno (os 21 jogos, fases.csv e tabelas_publicadas passam de 'Segunda fase' a '2º Turno') e a ordem vai pela campanha: 5º Independência 13, 6º Atlético 9, 7º Andirá 6 (a ac2003.htm só tem as tabelas dos turnos, sem classificação final); 1991, 1997, 2000 e 2004 seguem como no fa589a5a9 (2004: 3º Vasco 18, 4º Independência 16, 5º Andirá 15, 6º Atlético 11 com o -6); 2023 não é erro (D-02); D-02/D-263 aplicada: sim; banco/site: falta recarga"),
    ("BRAC1-012", "aberto", R + "igual a fa589a5a9 e a 6121ddd97: 12 gols com U+FFFD em 2004-2006 ('Bab\ufffd' 4, 'Valcl\ufffdcio' 5, 'Tat\ufffd' 2, 'W\ufffdnderson' 1); sem fonte para a letra; no ar: sim"),
    ("BRES1-004", "aberto", R + "igual: 2005-02-19 Estrela do Norte 3-1 Cachoeiro e 2005-04-30 Estrela do Norte 3-0 Jaguaré (FN e Bola 2-1 e 3-1; a tabela da página fecha com os do pacote); falta 3ª fonte; no ar: sim"),
    ("BRES1-008", "aberto", R + "igual: fica só 1980-0058 'Aor?' (Castelo, gol contra aos 57'); letra perdida na página, sem fonte; no ar: sim"),
    ("BRES1-009", "aberto", R + "clubes.csv igual: 'Sport Capixaba' (Colatina) em 2015 e 2016, sem 'Sport Linharense' em 2016; passa ao agente 1 (nome de época): motivo verdadeiro, sem prazo; no ar: sim"),
    ("BRTO1-003", "aberto", R + "igual: 2005-04-14 Intercap 0-2 Colinas (FN e Bola 1-2; a tabela da página fecha com 0-2); falta 3ª fonte (o ogol do Tocantinense começa em 2006); no ar: sim"),
    ("BRRR1-003", "aberto", R + "igual: 2005-06-04 Rio Negro 5-1 GAS com 'also reported 6-1' na observação; a página dá os 6 autores do 5-1 e a tabela do grupo fecha; FN e Bola 6-1; pede decisão; no ar: sim"),
    ("BRRR1-005", "aberto", R + "igual: falta só 'Le\ufffds' (2006-0025, Náutico-RR, 55'); a própria rr2006.htm traz o caractere quebrado (bytes EF BF BD), sem outra fonte para a letra; no ar: sim"),
    ("BRRR1-007", "aberto", R + "igual: 2004 com a 'Primeira fase' duas vezes em tabelas_publicadas.csv (8+8 linhas; São Raimundo 18 e 19 gols pró); não feito, motivo verdadeiro (só o banco grava tabela_publicada; o painel não a usa); no ar: não"),
    ("BRRO1-005", "aberto", R + "igual: 2023 Léo Mineiro 4 e 1986 sem artilheiro seguem certos; falta 2025: Ariel (Genus) 10 pela contagem, com a nota de que o FN dá 11 (D-75: 11 só com 2ª fonte, ou sem gols); D-75 aplicada: parcial; no ar: sim"),
    ("BRRO1-010", "aberto", R + "igual: tabelas repetidas em 1986 (Segunda fase), 1994 e 1995 (Fase final) e 2010 (Primeira fase); não feito, motivo verdadeiro (só o banco grava tabela_publicada; o painel não a usa); no ar: não"),
    ("RC5-268", "aberto", R + "igual: 11 gols com U+FFFD em 2004-2007 ('G\ufffd' 3, 'Fai\ufffdli' 2, 'F\ufffd', 'Big\ufffd', 'Ronni\ufffd', 'W\ufffdldon', 'Rafael Zar\ufffd', 'Mo\ufffdses'); sem fonte para a letra; o testar_carga ainda não trava U+FFFD em gols.csv; no ar: sim"),
    ("RC5-371", "corrigido", R + "as 8 edições (1945, 1952, 1960, 1969, 1979, 1981, 1982, 1989) dizem a frase do vice uma vez só ('vice: <clube>, pela Wikipédia e pelo Bola n@ Área (D-194 A); o Futebol Nacional não dá o vice'); o texto repetido do pódio saiu; nada mais mudou no edicoes.csv; banco/site: falta recarga"),
    ("RC5-443", "corrigido", R + "2004-0065 River 2-2 Parnaíba: 'Sílvio' (River) e 'Alcimar' (Parnaíba), tipo pênalti (gols.py: o 'p' sem minuto no fim do nome); nenhum outro autor mudou nas 7 ligas do grupo (o leitor novo não pegou outro nome); a trava no testar_carga não foi feita (parte secundária da sugestão); banco/site: falta recarga"),
    ("RC5-444", "corrigido", R + "1975-0033 1975-10-26 São José 1-1 Trem com fonte 'Futebol Nacional' (só a fonte mudou contra fa589a5a9); obs.: o gols_texto dele é a nota da página '[missing dates and results]' (BR24-N02); banco/site: falta recarga"),
]
with open(S + r"\reconf_BR24.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(rec)

nov = [
    ("BR24-N01", "bra-es-1", "B ordem dos eliminados (D-247, D-263)", "1976; 1977",
     "Vitória-ES; Santo Antônio-ES; Caxias-ES; III de Maio; São Mateus; São Silvano",
     "pacote: no caso da D-247 (2ª fase com o 'Grupo dos vencedores' de 6 ou 8 clubes e o 'Grupo dos perdedores' de 4 ou 5) a chave é pontos por jogo SÓ da 2ª fase e, no empate, os pontos da campanha: 1977 7º Vitória-ES (2ª fase 0,929, saldo +1) à frente de 8º Santo Antônio-ES (0,929, +2) e 11º Caxias-ES (0,625, -6) à frente de 12º III de Maio (0,625, -4); 1976 5º São Silvano (2ª fase 1,167; campanha 7 p em 10 J) à frente de 7º São Mateus (2ª fase 0,90; campanha 13 p em 14 J)",
     "a D-247 diz 'pontos por jogo (depois saldo e gols pró por jogo)' e é a D-02 (pontos da campanha) por jogo; a parte 2 ordena os outros eliminados pela campanha toda (ES 1995: Alfredo Chaves 9º com 4 pontos na 2ª fase, à frente do Colatina com 11). Pela campanha por jogo: 1976 São Mateus 5º (0,93), São Silvano e Industrial depois (0,70); 1977 Vitória 1,22, Guarapari 1,15, Santo Antônio 1,04. Pela 2ª fase com o desempate da D-247: Santo Antônio à frente do Vitória e III de Maio à frente do Caxias. A chave do pacote mistura as duas leituras. Muda contra o site (6121ddd97) só abaixo do pódio | SUGESTÃO: uma leitura só da D-247 (de preferência a campanha, como a D-02 e a parte 2) com o desempate dela (saldo e gols pró por jogo); se o BR25 achar o mesmo nas outras ligas, decidir junto; fonte: docs/revisao/decisoes-guilherme.md (D-247, D-263); mexer em: coleta/bra-es-1/importar.py (classificacao, chave da D-247) e as outras classificacao()",
     "docs/revisao/decisoes-guilherme.md", "baixa", "coleta-brasil", "aberto"),
    ("BR24-N02", "bra-ap-1", "D gols_texto com nota da página", "1975 (AP); 1957 (AC)",
     "São José-AP; Trem; Independência; Atlético-AC",
     "pacote: bra-ap-1 1975-0033 1975-10-26 São José 1-1 Trem com gols_texto '[missing dates and results]' (no site, 6121ddd97, a mesma nota estava no 1975-0036 Macapá 4-0 Trem); bra-ac-1 1957-0029 Independência 1-0 Atlético-AC com gols_texto '[other dates and results unknown] [demais datas e resultados desconhecidos]'",
     "as duas são notas da página sobre a edição, não autores de gols (o painel hoje não mostra gols_texto, mas o banco grava) | SUGESTÃO: gols_texto vazio nos dois jogos (a nota pode ir para a observação da edição); fonte: https://www.rsssfbrasil.com/tablesae/ap1975.htm; mexer em: coleta/comum/rsssf.py (colchete sem autor depois do jogo)",
     "https://www.rsssfbrasil.com/tablesae/ap1975.htm", "baixa", "coleta-brasil", "aberto"),
]
with open(S + r"\novos_BR24.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                "gravidade", "quem_corrige", "situacao"])
    w.writerows(nov)
print(len(rec), len(nov))
