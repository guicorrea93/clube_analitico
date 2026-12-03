"""Grava SCRATCH/achados_BRA.csv (achados da revisão BRA, 4ª rodada: Carioca, Mineiro, Gaúcho, Paranaense).
Uso: python -I revisao/BRA/gerar_achados.py <SCRATCH>"""
import csv
import sys
from collections import Counter

SCR = sys.argv[1]
FNRJ = ("https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name="
        "CAF3DECC099DB1D10A15062E5DA29A786A90237F8126E74F62C2B9ACAE780838&state=RJ&country=BR")
FNMG = ("https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name="
        "F816564FADE709942CB9F163E512A0CF95EC6C45C2C376D7E8C4D326DCBC1E6E&state=MG&country=BR")
FNRS = ("https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name="
        "9E5624EA1B14399FB52320324E3882C9202A667AD0ACEFB8B962B5632FD2B97C&state=RS&country=BR")
FNPR = ("https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name="
        "1CA7BEEFD6958E5E9B52EC5435200C74725430B74E60DA227DDFCC7AFB8F35AF&state=PR&country=BR")
FN17 = "https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code=DE1D7D106023ECDBDBDD9030719ECEC0&lang=pt-br"
PTRJ = "https://pt.wikipedia.org/wiki/Campeonato_Carioca_de_Futebol (quadro de títulos por clube, coluna dos vices)"
PTRS = "https://pt.wikipedia.org/wiki/Campeonato_Ga%C3%BAcho_de_Futebol (quadro de títulos por clube)"
PTPR = "https://pt.wikipedia.org/wiki/Campeonato_Paranaense_de_Futebol (tabela ano a ano)"
FGF1918 = "https://fgf.com.br/noticia/fgf-entrega-ao-14-de-julho-trofeu-do-titulo-honorifico-do-gauchao-de-1918"
UOL1918 = ("https://www.uol.com.br/esporte/futebol/ultimas-noticias/2022/01/22/"
           "como-tres-times-viraram-campeoes-gauchos-mais-de-100-anos-apos-o-titulo.htm")
L = []


def a(id_, comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem="coleta-brasil", sit="aberto"):
    L.append(dict(id=id_, competicao=comp, item=item, edicao=ed, clube=clube, o_que_esta_no_painel=painel,
                  o_que_a_fonte_diz=fonte_diz, fonte=fonte, gravidade=grav, quem_corrige=quem, situacao=sit))


# ------------------------------------------------------------------ Carioca
R = "bra-rj-1"
a("BRARJ1-001", R, "A vice", "1915, 1921, 1922, 1923, 1955, 1972, 1974, 1975, 1983, 1998, 2013, 2017, 2018, 2020, 2025", "",
  "Vices: 1915 Rio Cricket; 1921 Americano FC Rio; 1922 Vasco; 1923 Villa Isabel; 1955 Vasco; 1972 Vasco; 1974 América-RJ; "
  "1975 Vasco; 1983 Bangu; 1998 Friburguense; 2013 Fluminense; 2017 Cabofriense; 2018 Flamengo; 2020 Boavista-RJ; "
  "2025 Sampaio Corrêa-RJ (pódio e Classificação no site)",
  "Futebol Nacional (resumo) e Wikipédia pt (quadro de títulos por clube) concordam nos 15: 1915 Fluminense; 1921 America; "
  "1922 Flamengo; 1923 Flamengo; 1955 America; 1972 Fluminense; 1974 Vasco; 1975 Botafogo; 1983 Flamengo; 1998 Flamengo; "
  "2013 Flamengo; 2017 Fluminense; 2018 Vasco; 2020 Fluminense; 2025 Fluminense | SUGESTÃO: vice = o da lista "
  "(VICES_MANUAIS com o motivo, como em coleta/bra-al-1/importar.py) e o vice em 2º na classificação; fonte: " + FNRJ +
  " ; mexer em: coleta/bra-rj-1/importar.py (classificacao(): o vice só sai da fase 'Final'; criar VICES_MANUAIS e usar "
  "VICES_WIKI, que campeoes() já lê, para conferir e parar quando divergir)",
  FNRJ + " ; " + PTRJ, "alta")
a("BRARJ1-002", R, "B classificação (fase desconhecida no topo)", "1915, 1921, 1922, 1923, 1998, 2017", "",
  "Clubes de repescagem, torneio de rebaixamento ou da Série B logo abaixo do campeão: 1915 Rio Cricket 2º e Andarahy 3º "
  "(Prova Eliminatória, 3 jogos sem data); 2017 Cabofriense 2º, Carapebus 3º, Bonsucesso 4º, Tigres 5º e Fluminense "
  "(finalista) 6º; 1921 'Final' = Americano FC Rio x Palmeiras-RJ (decisão do último lugar da Série B); 1922-1923 clubes "
  "da Série B do LMDT (Vasco 1922; Villa Isabel e Mangueira 1923) acima do 2º da Série A; 1998 Friburguense 2º e Madureira 3º",
  "Causa no código: classificacao() dá alcance 50 (o máximo) a toda fase que não está em ORDEM ('Prova Eliminatória', "
  "'Quadrangular de Descenso', a 'Final' da Série B...). FN: 1915 só 'Fase Única'; 1921 'Decisão do Último Lugar da "
  "Série B' e 'Jogo Desempate da Série A' (Flamengo 1-1 America, prorrogação 1-0); 2017 'Fase Especial - Quadrangular de "
  "Descenso' | SUGESTÃO: fase sem ORDEM = erro (não 50); repescagem, rebaixamento e Série B em FORA_DO_ALCANCE ou fase "
  "'Desempate...' fora da tabela (plano de coleta 2.2); nomes por ano em rsssf_rj1 (FASE_ANO, como no Mineiro); fonte: " +
  FNRJ + " ; mexer em: coleta/bra-rj-1/importar.py (classificacao, ORDEM, FORA_DO_ALCANCE) e coleta/bra-rj-1/rsssf_rj1.py",
  FN17 + " (2017); revisao/BRA/podio_check_saida.txt", "alta")
a("BRARJ1-003", R, "B classificação (fase final de liga)", "1955, 1972, 1974, 1975, 1983", "",
  "Na fase final em triangular/hexagonal a ordem segue a soma dos pontos de todas as fases: 1972 Vasco 2º (fase final: "
  "Flamengo, Fluminense, Vasco); 1974 América 2º (fase final: Flamengo, Vasco, América); 1975 Vasco 2º (Botafogo 2º na fase "
  "final); 1983 Bangu 2º (fase final: Fluminense, Flamengo, Bangu); 1955 Vasco 2º (3º turno: America 1º, Flamengo 2º)",
  "D-02 (aceita em 22/11): campeão e vice; depois a ordem da última fase de liga | SUGESTÃO: ordenar quem chegou à fase final "
  "pela tabela dela (com bônus), não pela campanha; fonte: " + FNRJ + " e " + PTRJ + " ; mexer em: coleta/bra-rj-1/importar.py "
  "(classificacao(): pontos da última fase de liga antes dos pontos da campanha)",
  FNRJ + " ; revisao/BRA/podio_check_saida.txt", "alta")
a("BRARJ1-004", R, "C fases (Taça Guanabara/Taça Rio)", "2017, 2018, 2019, 2020, 2025, 2026", "",
  "Fases misturadas: 2017 'Final' com 4 jogos e 4 clubes (semifinais + final) e a 'Primeira fase' que é a fase preliminar; "
  "2018 'Final' com 3 jogos (inclui Boavista 0-2 Flamengo, final da Taça Guanabara) e 'Semifinal' em liga com 6 clubes; "
  "2019 'Final' com 4 jogos (finais da TG e da TR e a final); 2020 'Final' = só a final da TG (Flamengo x Boavista) e a final "
  "Fla x Flu dentro de 'Semifinal'; 2025 'Final' com a final da Taça Rio (Madureira x Sampaio Corrêa, 12 e 15/03) e "
  "'Semifinal' com 8 jogos; 2026 'Final' com Botafogo 3-1 Bangu (final da Taça Rio, 07/03) e 'Semifinal' com as semis da TR",
  "FN: '1º Turno - Final - Taça Guanabara', 'Final - Taça Rio', '3ª Fase - Semifinal', '4ª Fase - Final' (2018, 2019); 2020 "
  "'3ª Fase - Final' 12/07 Fluminense 1-2 Flamengo e 15/07 Flamengo 1-0 Fluminense; 2025 e 2026 'Taça Rio - Semifinal/Final' "
  "à parte | SUGESTÃO: fases '1º Turno - Final', '2º Turno - Final', 'Taça Rio - Semifinal/Final' (já em FORA_DO_ALCANCE) e "
  "'Final' só com a decisão; fonte: FN de cada edição; mexer em: coleta/bra-rj-1/importar.py (fase_do_ogol, para 2025-2026 "
  "em BASE_OGOL) e coleta/bra-rj-1/rsssf_rj1.py (TURNOS/_estagios, 2017-2020)",
  FN17 + " (2017) e as páginas de 2018-2026 do FN (códigos em revisao/BRA/fn_resumo.json)", "media")
a("BRARJ1-005", R, "C datas impossíveis", "2019, 2020", "",
  "2020: três jogos em 2019-02-29 (data que não existe: Americano 2-1 Nova Iguaçu, Cabofriense 1-4 Flamengo, Resende 1-1 "
  "Vasco), Vasco 0-1 Flamengo em 2019-01-22 e a final da TG em 2019-02-17; 2019: 6 jogos com ano 2018 (2018-02-22 Bangu 0-2 "
  "Fluminense ... 2018-03-28 Bangu 0-1 Vasco)",
  "FN: 29/02/2020, 22/01/2020, 22/02/2020; 22/02/2019, 28/02/2019, 20/03/2019, 21/03/2019, 27/03/2019, 28/03/2019 | "
  "SUGESTÃO: o ano da edição nessas datas; fonte: FN 2019 e 2020; mexer em: data/coleta/bra-rj-1/datas_corrigidas.csv "
  "(aplicador coleta/comum/datas_corrigidas.py) ou a virada de ano do leitor",
  "FN 2019 e 2020; revisao/BRA/fn_diferencas_bra-rj-1.csv", "media")
a("BRARJ1-006", R, "C jogos duplicados (sem data)", "1952, 1953, 1984, 1991", "",
  "Jogos da RSSSF sem data ao lado dos mesmos jogos do ogol: 1952 120 jogos (FN 110; 35 sem data), 1953 160 (FN 147; 42 sem "
  "data), 1984 143 (FN 135; 25 sem data), 1991 144 sem data; placares de um turno com a data do outro (ex.: 1952 Bangu 4-0 "
  "Bonsucesso em 09/11 e Bangu 3-1 Bonsucesso sem data)",
  "FN: 1952 110 jogos, 1953 147, 1984 135, todos com data (09/11/1952 Bangu 3-1 Bonsucesso) | SUGESTÃO: casar RSSSF e ogol "
  "por clubes + turno, tirar o jogo sem par e corrigir os placares; fonte: FN 1952, 1953, 1984; mexer em: "
  "coleta/bra-rj-1/importar.py (juntar_ogol / completar_sem_ogol)",
  "revisao/BRA/fn_diferencas_bra-rj-1.csv (tipos 'só no banco' e 'data (999 d)')", "media")
a("BRARJ1-007", R, "C jogo repetido no mesmo dia", "1913, 1919, 1929, 1930, 1932, 1935 FMD, 1963, 1977, 1993, 1996, 2000, 2005, 2006, 2007", "",
  "28 jogos a mais: mesmo dia e mesmos clubes duas vezes, quase sempre com placares diferentes (ex.: 1929-11-03 América 1-0 "
  "Botafogo e América 11-2 Botafogo; 1996: 8 pares; 2000: 6 pares 'Fase preliminar' x '1º Turno')",
  "Impossível (um jogo por dia); lista em revisao/BRA/duplicados_saida.txt | SUGESTÃO: manter o jogo que bate com a tabela "
  "e o FN e corrigir a data do outro; fonte: FN de cada ano; mexer em: coleta/bra-rj-1/importar.py (juntar_ogol) ou "
  "data/coleta/bra-rj-1/datas_corrigidas.csv",
  "revisao/BRA/duplicados_saida.txt; revisao/BRA/varredura_saida.txt", "media")
a("BRARJ1-008", R, "C jogos a mais", "1996", "",
  "160 jogos; 28 na 'Primeira fase' sem par no FN (ex.: 1996-01-28 Vasco 0-0 Flamengo, 1996-01-28 Fluminense 4-1 Bangu, "
  "1996-02-07 Bangu 0-2 Flamengo)",
  "FN 1996: 132 jogos | SUGESTÃO: conferir se é outro torneio (pré-temporada) e tirar; fonte: FN 1996; mexer em: "
  "coleta/bra-rj-1/rsssf_rj1.py (ANOS_A_PARTE / _taca_a_parte)",
  "revisao/BRA/fn_diferencas_bra-rj-1.csv", "media")
a("BRARJ1-009", R, "C placares", "1906-2026 (164 jogos)", "",
  "164 placares diferentes do FN: 1950s 35, 1910s 26, 1900s 22 (12 são W.O. de 1908, representação), 1990s 21",
  "Lista com data, clubes e as duas versões em revisao/BRA/fn_diferencas_bra-rj-1.csv (tipo 'placar') | SUGESTÃO: decidir "
  "por 3ª fonte (ogol ou jornal da Hemeroteca, D-13); até lá manter; mexer em: coleta/bra-rj-1/importar.py (decidir_placar)",
  FNRJ, "media")
a("BRARJ1-010", R, "C W.O. com gols", "1906", "Rio Cricket, Paysandu-RJ, Football and Athletic",
  "3 jogos de 1906 com placar 1-0 e sem 'awd': 16/06 Rio Cricket 1-0 Paysandu, 16/09 Paysandu 1-0 Bangu, 27/10 Football "
  "and Athletic 1-0 Rio Cricket",
  "FN: W.O. ('O Paysandu não compareceu'; 'Bangu não compareceu'; 'Rio Cricket não compareceu'), em 17/06 e 28/10 | "
  "SUGESTÃO: resultado_especial 'awd', sem gols (D-15), vencedor na observação; datas 17/06 e 28/10; fonte: FN 1906; mexer "
  "em: coleta/bra-rj-1/importar.py (wo_do_ogol)",
  "FN 1906", "baixa")
a("BRARJ1-011", R, "C W.O. decididos pela tabela", "1928", "Syrio e Libanez",
  "110 jogos: 10 vitórias por W.O. sobre o Syrio e Libanez no 1º turno (15/04 a 17/06/1928, todas 'awd')",
  "FN 1928: 100 jogos, sem esses 10 | SUGESTÃO: conferir na RSSSF/jornal se os jogos existiram ou se o clube entrou depois; "
  "sem prova, tirar; fonte: FN 1928; mexer em: coleta/bra-rj-1/importar.py (wo_do_ogol)",
  "FN 1928", "media")
a("BRARJ1-012", R, "C jogos que faltam", "1912 AFRJ, 1980, 1995", "",
  "1912 AFRJ: 27 jogos; 1980: 138 (sem o Turno de Classificação); 1995: 170 (sem repescagem e Torneio da Morte)",
  "FN: 1912 AFRJ 36 jogos (ex.: 07/09 Cattete 2-1 Internacional, 29/09 Internacional 0-3 Paulistano, 06/10 SC Americano 2-1 "
  "Germânia); 1980 21 jogos do 'Turno de Classificação' (17/08 a 07/09/1980); 1995 13 jogos (repescagem Entrerriense 3-2 "
  "Barra em 23/03 e o 'Torneio da Morte') | SUGESTÃO: importar os jogos do FN; mexer em: coleta/bra-rj-1/importar.py "
  "(fonte nova FN, como JOGOS_EXTRA do Paulista)",
  "FN 1912 AFRJ, 1980 e 1995", "media")
a("BRARJ1-013", R, "C clube contra ele mesmo", "1991", "Bangu", "Jogo 'Bangu 2-0 Bangu' sem data (1991)",
  "Impossível | SUGESTÃO: achar o adversário pelo jogo que falta ao Bangu no FN 1991; mexer em: coleta/bra-rj-1/rsssf_rj1.py "
  "(CORRECOES de rj1991.htm)", "revisao/BRA/varredura_saida.txt", "media")
a("BRARJ1-014", R, "C datas (ogol +1 dia)", "2025, 2026", "",
  "18 jogos de 2025 e 13 de 2026 um dia depois do FN (ex.: 2025-01-16 Volta Redonda 1-0 Fluminense)",
  "FN: 15/01/2025 (jogo noturno: o ogol grava o dia seguinte, regra da revisão) | SUGESTÃO: datas do FN; mexer em: "
  "data/coleta/bra-rj-1/datas_corrigidas.csv",
  "FN 2025 e 2026", "baixa")
a("BRARJ1-015", R, "F fases em inglês e fora de ordem", "1941, 1972-1975, 1981, 1983, 1987, 1988, 1991, 1997, 2002-2006, 2009, 2016, 2021-2024", "",
  "Fases 'First Round' (1973), 'Taça Rio de Janeiro winner qualified to the final playoff' (1983), 'Second Place Playoff' "
  "(1991), 'Championship Playoff' (1997), 'Vasco da Gama won the 2nd stage' (2004), 'LEAGUE FINALS (if needed)' (2009), "
  "'2° TURNO'/'1° TURNO', 'Taça Euzëbio de Andrade' (1987); '3º Turno (Taça ...)' com ordem antes do 1º turno (1972, 1974, "
  "1975, 1981, 1987, 1988), '4º Turno' antes do 1º (1941), 'Semifinal' depois do '2º Turno - Final' (2002-2006, 2021-2024)",
  "Varredura de tela | SUGESTÃO: nomes em português e ordem pela data; mexer em: coleta/bra-rj-1/rsssf_rj1.py (FASE_ANO por "
  "ano, como em rsssf_mg1) e importar.py (ORDEM, FASES_PT)",
  "revisao/BRA/varredura_saida.txt", "baixa")
a("BRARJ1-016", R, "A vice em dúvida", "1933 AMEA", "Andarahy", "Vice Andarahy (Olaria 3º)",
  "FN: vice Olaria; a Wikipédia pt não traz | SUGESTÃO: conferir com a tabela de rj1933.htm e o FN; mexer em: "
  "coleta/bra-rj-1/importar.py (VICES_MANUAIS)", FNRJ, "media")
a("BRARJ1-017", R, "D artilheiros (gols)", "1908, 1934 AMEA, 1935 FMD, 2015", "",
  "1908 Edwin Cox 12; 1934 AMEA Bianco 18; 1935 FMD Ladislau 19; 2015 Fred 12",
  "FN: 11, 17, 18 e 11 | SUGESTÃO: conferir com rjtops.htm e anotar a divergência (regra ES-005); mexer em: "
  "coleta/bra-rj-1/pacote.py (artilheiros)", FNRJ, "baixa")
a("BRARJ1-018", R, "E clubes (nome, cidade, escudo)", "", "Petropolitano F.C, Carioca FC e outros",
  "'Petropolitano F.C' (nome com sigla), Carioca FC com cidade 'Rio de janeiro'; sem cidade: Syrio e Libanez, União "
  "Nacional, Saquarema FC, Paduano, Olympico FC, Miguel Couto, Barra-RJ, Petropolitano; 7 sem escudo",
  "Folha de escudos dos 83 clubes em SCRATCH/BRA/escudos_bra-rj-1.png (nenhum escudo trocado visto) | SUGESTÃO: "
  "'Petropolitano' (Petrópolis), cidade 'Rio de Janeiro'; mexer em: coleta/bra-rj-1/clubes_rj1.py (MANUAL_NOVO, "
  "FICHA_CORRIGIDA)", "SCRATCH/BRA/clubes_bra-rj-1.tsv", "baixa")
a("BRARJ1-019", R, "F 'Grupo C' em liga de grupo único", "1911, 1912 AFRJ, 1915, 1934 LCF, 1944 e outras", "",
  "Edições de turno único com os jogos no 'Grupo C'",
  "Varredura | SUGESTÃO: grupo vazio em fase única; mexer em: coleta/bra-rj-1/rsssf_rj1.py (_grupos_pelas_tabelas)",
  "revisao/BRA/varredura_saida.txt", "baixa")

# ------------------------------------------------------------------ Mineiro
M = "bra-mg-1"
a("BRAMG1-001", M, "C jogo repetido no mesmo dia", "1937, 1940, 1959, 1973, 1982, 1983, 1985, 1986", "",
  "25 jogos a mais: 1959 (11 pares em 05/07/1959, ex.: Asas 1-2 Bela Vista e Asas 0-0 Bela Vista), 1973 (4), 1982 (4 no "
  "Torneio de rebaixamento), 1985 (Cruzeiro 1-3 Atlético na 'Fase final' e 0-0 na 'Final' em 08/12), 1940 (Atlético 1-3 "
  "Cruzeiro em 'Primeira fase' e em 'Final', 29/12), 1937, 1983, 1986",
  "Impossível; lista em revisao/BRA/duplicados_saida.txt; o FN 1959 tem os mesmos 194 jogos com 23 datas diferentes | "
  "SUGESTÃO: data do FN para o 2º jogo de cada par; mexer em: data/coleta/bra-mg-1/datas_corrigidas.csv ou "
  "coleta/bra-mg-1/importar.py (juntar_ogol)",
  "revisao/BRA/duplicados_saida.txt; " + FNMG, "media")
a("BRAMG1-002", M, "C datas", "1973-1976, 1981, 1982, 1985", "",
  "168 datas diferentes do FN nos anos 1970 e 104 nos 1980 (1973: 30; 1974: 30; 1975: 23; 1976: 73; 1981: 24; 1982: 22; "
  "1985: 19)",
  "Lista em revisao/BRA/fn_diferencas_bra-mg-1.csv (tipo 'data') | SUGESTÃO: 3ª fonte (ogol/jornal) por amostra; se o FN "
  "confirmar a RSSSF, ficar com elas; mexer em: data/coleta/bra-mg-1/datas_corrigidas.csv",
  FNMG, "media")
a("BRAMG1-003", M, "C placares", "1915-2026 (117 jogos)", "",
  "117 placares diferentes do FN, sobretudo 1910s (19), 1920s (25), 1930s (17) e 1980s (21; 1985: 9)",
  "Lista em revisao/BRA/fn_diferencas_bra-mg-1.csv (tipo 'placar') | SUGESTÃO: 3ª fonte (D-13); mexer em: "
  "coleta/bra-mg-1/importar.py (decidir_placar)", FNMG, "media")
a("BRAMG1-004", M, "C jogos que faltam", "1915, 1916, 1918, 1919, 1920, 1924, 1926, 1927, 1928, 1930, 1940, 1942", "",
  "Edições antigas com menos jogos que o FN: 1918 17 (FN 30), 1928 72 (81), 1930 42 (52), 1940 23 (31), 1927 58 (65), "
  "1926 31 (37), 1942 30 (36), 1920 32 (38)",
  "FN (fora os jogos marcados 'Cancelado') | SUGESTÃO: importar os que faltam pelo FN, que dá data e placar; mexer em: "
  "coleta/bra-mg-1/importar.py (fonte nova)", FNMG, "media")
a("BRAMG1-005", M, "D artilheiros", "1922, 1926, 1942, 1956, 1974, 1993", "",
  "1922 Gerson 10; 1926 Mário de Castro 20; 1942 Tião 12; 1956 Tomazinho 15; 1974 Dario 23; 1993 Hamílton 10",
  "FN: Gerson 16; Mário de Castro 23; Tião 13; Tomazinho 17; Dario 24; Hamílton 12 | SUGESTÃO: conferir com mgtops.htm e a "
  "página do ano; mexer em: coleta/bra-mg-1/pacote.py (artilheiros)", FNMG, "media")
a("BRAMG1-006", M, "B clubes fora da classificação", "1931", "América-MG, Sete de Setembro-MG",
  "Têm jogos em 1931 e não estão na classificação (somem da tabela; os jogos contam para os adversários)",
  "FN 1931: 37 jogos 'Cancelado' (América, Sete de Setembro e Villa Nova saíram); o banco tem 24 | SUGESTÃO: tirar os jogos "
  "cancelados que sobraram (como em 1936, RSSSF_FORA); mexer em: coleta/bra-mg-1/importar.py (RSSSF_FORA)", FNMG, "baixa")
a("BRAMG1-007", M, "A campeão fora do 1º", "1956", "Atlético-MG, Cruzeiro",
  "campeao = Atlético-MG, mas a classificação tem o Cruzeiro em 1º e o Atlético em 2º",
  "Formato D-07 (23/11): campeao é o 1º da classificação | SUGESTÃO: campeao = Cruzeiro e co_campeao = Atlético-MG, ou o "
  "Atlético em 1º; mexer em: coleta/bra-mg-1/importar.py (CAMPEOES_DIVIDIDOS)", "revisao/BRA/varredura_saida.txt", "baixa")
a("BRAMG1-008", M, "C data", "1958", "",
  "'Segunda fase - Desempate' em 1958-04-05 a 1958-04-12, antes da 'Segunda fase' (1959-01-10 a 1959-03-29)",
  "Fora de ordem: o desempate é depois da fase | SUGESTÃO: ano 1959; mexer em: data/coleta/bra-mg-1/datas_corrigidas.csv",
  "revisao/BRA/varredura_saida.txt", "baixa")
a("BRAMG1-009", M, "E escudos e nomes", "", "Fluminense-BH, Grêmio Calafate e outros",
  "Fluminense-BH (1931-1932) com o escudo do Fluminense do Rio; Grêmio Calafate (1932, BH) com o escudo 'Grêmio do Calafate "
  "2010' (clube do Acre); 7 sem escudo; 'Divinopolis' sem acento (Guarani-MG), '13 De Maio', 'Nacional Atl. Muriaé', "
  "'Atl. Três Corações'; sem cidade: Christovam Colombo, Progresso-BH, Ipanema, Hellênico-MG, Syrio Horizontino",
  "Folha de escudos dos 96 clubes em SCRATCH/BRA/escudos_bra-mg-1.png | SUGESTÃO: tirar os dois escudos (melhor sem que "
  "errado); nomes e cidades; mexer em: baixar_escudos.py (PAGINAS) e coleta/bra-mg-1/clubes_mg1.py (FICHA_CORRIGIDA)",
  "SCRATCH/BRA/escudos_bra-mg-1.png", "baixa", "banco-painel")

# ------------------------------------------------------------------ Gaúcho
G = "bra-rs-1"
a("BRARS1-001", G, "E clube duplicado e nome quebrado (campeão)", "1927-1975; título de 1933", "SÃO PAULO-RS / São Paulo-RS",
  "Campeão de 1933 'SÃ▯O PAULO-RS' (no ar: pódio e Resumo de 1933); esse cadastro (12 temporadas, 1927-1975, sem cidade) é o "
  "São Paulo de Rio Grande, que aparece como 'São Paulo-RS' de 1977 a 2018 (Séries A, B e D)",
  "Wikipédia pt e FN: campeão de 1933 o Sport Club São Paulo, de Rio Grande | SUGESTÃO: 'São Paulo', 'SÃO PAULO' e "
  "'SC Sao Paulo' (rsssf, 1927-1975) no código do São Paulo-RS (o de 1977-2018); fonte: " + FNRS + " ; mexer em: "
  "coleta/bra-rs-1/importar.py (NOME_CODIGO) e o cadastro comum data/coleta/comum/clubes_ogol.json (tirar o código "
  "'rs-rs1-...' do SÃO PAULO)",
  PTRS + " ; " + FNRS + " ; data/coleta/bra-rs-1/pacote/clubes.csv linhas 115 e 120", "alta")
a("BRARS1-002", G, "A vice", "1921, 1986, 1993, 2013", "",
  "Vices: 1921 FC Riograndense (Rio Grande); 1986 Passo Fundo; 1993 Juventude; 2013 Juventude",
  "FN e Wikipédia pt concordam: 1921 Riograndense de Santa Maria; 1986 Internacional; 1993 Internacional (2º do octogonal "
  "final; no banco o Inter fica em 8º); 2013 Lajeadense | SUGESTÃO: VICES_MANUAIS com o motivo; 1986 se resolve com "
  "BRARS1-003; 1993 pela ordem do octogonal (D-02); fonte: " + FNRS + " ; mexer em: coleta/bra-rs-1/importar.py (VICES_WIKI "
  "já é lido: usar quando divergir; classificacao())",
  FNRS + " ; " + PTRS, "alta")
a("BRARS1-003", G, "B Segunda Divisão dentro da 1ª", "1986, 1987", "",
  "1986: 43 clubes e 487 jogos (Passo Fundo vice; Brasil de Pelotas com 57 jogos); 1987: 52 clubes e 696 jogos (Elite 3º, "
  "Guarany-RS 4º, Dínamo 6º); entram como participantes da 1ª divisão Igrejinha, Oriental, Rosário, Santa Bárbara, Tabajara "
  "Guaíba, Três Passos, Dalban, Botafogo/TM e outros",
  "A página da RSSSF tem 'First Level' e 'Second Level'; o FN tem só a 1ª: 1986 14 clubes e 195 jogos; 1987 236 jogos | "
  "SUGESTÃO: ler só o 'First Level' (cortar o texto em 'Second Level') e reimportar; fonte: "
  "https://rsssfbrasil.com/tablesr/rs1986.htm e rs1987.htm, FN; mexer em: coleta/bra-rs-1/rsssf_rs1.py (CORRECOES de "
  "rs1986.htm e rs1987.htm)",
  "data/coleta/bra-rs-1/rsssfbrasil/rs1986.htm (linha 'Second Level'); " + FNRS, "alta")
a("BRARS1-004", G, "B fases a mais", "1984", "",
  "344 jogos; 132 da 'First Phase' de cada turno (os 12 do interior entre si, Copa ACEG) somados à tabela: Brasil de Pelotas "
  "com 58 jogos",
  "FN 1984: só os turnos de 14 clubes e a fase final (212 jogos); 'Novo Hamburgo vence a Copa ACEG' | SUGESTÃO: confirmar se "
  "a 1ª fase de cada turno contava para o campeonato; se não, fora como torneio à parte; fonte: FN 1984 e rs1984.htm; mexer "
  "em: coleta/bra-rs-1/rsssf_rs1.py (ANOS_A_PARTE/A_PARTE)", FNRS, "media")
a("BRARS1-005", G, "C datas que faltam", "1935, 1939, 1962-1974, 1978, 1979, 1988, 1995-1997", "",
  "2.773 jogos sem data: todos os de 1962 a 1974 (119 a 352 por ano), 1995 (112), 1996 (100), 1988 (58), 1997 (47), 1978 "
  "(42), 1979 (37)",
  "O FN tem a data de todos (ex.: 09/06/1963 Grêmio 1-1 Pelotas) | SUGESTÃO: datas do FN para os jogos que casam por clubes "
  "e placar (casamento pronto em revisao/BRA/fn_comparar.py); mexer em: data/coleta/bra-rs-1/datas_corrigidas.csv "
  "(aplicador coleta/comum/datas_corrigidas.py)",
  "revisao/BRA/fn_diferencas_bra-rs-1.csv (tipo 'data (999 d)')", "media")
a("BRARS1-006", G, "C datas impossíveis", "1949, 1978, 1997", "",
  "1997: 17 jogos com data '0000-00-00'; 1978: Grêmio 5-0 Cruzeiro-RS em '0978-09-24'; 1949: Novo Hamburgo 4-2 Brasil de "
  "Pelotas em 1947-12-04",
  "Datas impossíveis | SUGESTÃO: datas do FN (1997, 1978) e da página de 1949; mexer em: "
  "data/coleta/bra-rs-1/datas_corrigidas.csv", "revisao/BRA/fn_diferencas_bra-rs-1.csv", "media")
a("BRARS1-007", G, "C datas (1977)", "1977", "", "157 jogos 7 dias depois do FN (ex.: 1977-04-27 Estrela 1-1 Bagé)",
  "FN: 20/04/1977; a RSSSF também dá a semana anterior (a coleta seguiu o ogol, 'nome firme') | SUGESTÃO: ficar com RSSSF + "
  "FN (duas fontes) ou 3ª fonte (jornal); mexer em: coleta/bra-rs-1/importar.py (escolha da data em juntar_ogol)",
  FNRS, "media")
a("BRARS1-008", G, "C jogo repetido no mesmo dia", "1986, 1989, 1993, 1995, 2002, 2018", "",
  "13 jogos a mais; 1995: 8 pares (ex.: 1995-04-12 Veranópolis 1-0 São Luiz duas vezes; jogos da 'Fase final' repetidos na "
  "'Primeira fase'); 1989 e 1993 pares idênticos",
  "Lista em revisao/BRA/duplicados_saida.txt | SUGESTÃO: tirar o repetido; mexer em: coleta/bra-rs-1/importar.py "
  "(juntar_ogol)", "revisao/BRA/duplicados_saida.txt", "media")
a("BRARS1-009", G, "C jogos que faltam", "1962, 1968, 1970, 1978, 1996", "",
  "1978: 248 jogos (FN 417: faltam as etapas da 1ª fase); 1970: 190 (FN 234); 1962: 119 (FN 133); 1968: 175 (FN 182); "
  "1996: 217 (FN 233)",
  "FN | SUGESTÃO: importar os que faltam pelo FN; mexer em: coleta/bra-rs-1/importar.py (fonte nova)", FNRS, "media")
a("BRARS1-010", G, "E identidade de clubes", "1925-1994", "Rio-Grandense, BRASfL/FAR, Lajeado, 14 de Julho/L, Dínamo, Gen. Osório",
  "Cadastros prováveis em dobro: 'BRASfL/FAR' (1994, erro de leitura) e Brasil de Farroupilha (no mesmo ano); 'Lajeado' "
  "(1975) e Lajeadense; 'Rio-Grandense' (1975, 1986, 1987, sem cidade) ao lado de FC Riograndense e Riograndense; "
  "'14 de Julho/L' (1960) e 14 de Julho; 'Dínamo' (1986-1987) e Dínamo de Santa Rosa; 'Gen. Osório - Rio Grande' (1925) e "
  "'General Osório' (1935)",
  "Nomes da página escaneada | SUGESTÃO: GRAFIAS ('BRASfL/FAR' -> Brasil/FAR) e NOME_CODIGO/NOME_ANO com a cidade de cada "
  "um; mexer em: coleta/bra-rs-1/rsssf_rs1.py (GRAFIAS) e importar.py (NOME_CODIGO, NOME_ANO)",
  "SCRATCH/BRA/clubes_bra-rs-1.tsv", "media")
a("BRARS1-011", G, "E nomes de exibição e escudos", "", "vários",
  "Nomes da página como nome de exibição: 'Osório(???) - D. Pedrito', 'Italo-Brasileiro -', 'Juventude-gup', 'Tabajara - "
  "Erechim', 'Rio Branco - STV', 'Grêmio E. 7º RI - SM', 'Cruzeiro do Sul - Jaguarão', '15 de Novembro - D. Pedrito', "
  "'Brasil - Júlio de Castilhos', 'Botafogo/TM', 'Botafogo/FV', 'Armour (Particulares)'; 60 clubes sem cidade; 76 de 136 "
  "sem escudo",
  "Folha SCRATCH/BRA/escudos_bra-rs-1.png | SUGESTÃO: nome com a cidade por extenso ('General Osório (Dom Pedrito)'); "
  "mexer em: coleta/bra-rs-1/importar.py (NOME_CODIGO/MANUAL_NOVO)", "SCRATCH/BRA/clubes_bra-rs-1.tsv", "baixa")
a("BRARS1-012", G, "A títulos honoríficos de 1918 (D-26)", "1918", "Brasil de Pelotas, Cruzeiro-RS, 14 de Julho",
  "Edição 1918 sem jogos com três campeões; o título conta no painel (Brasil de Pelotas 2, Cruzeiro-RS 2, 14 de Julho 1)",
  "FGF (12/04/2022): 'O título honorífico se trata de uma homenagem aos clubes e não se aplica aos mesmos o título oficial de "
  "campeão estadual daquele ano' | SUGESTÃO: decisão D-26 (recomendação: edição 'não oficial', com aviso e sem título, como "
  "na D-10); mexer em: coleta/bra-rs-1/importar.py (coluna oficial = 'não' em 1918)",
  FGF1918 + " ; " + UOL1918, "alta")
a("BRARS1-013", G, "D artilheiros", "1948, 1986, 1990, 2010", "",
  "1948 Ghizoni 5; 1986 'Balalo' 14; 1990 Nilson 21; 2010 Jéferson 14",
  "FN: Ghizzoni 6; Babalo 14; Nilson 22; Jefferson 13 | SUGESTÃO: grafias Babalo e Ghizzoni; gols a conferir em rstops.htm; "
  "mexer em: coleta/bra-rs-1/pacote.py", FNRS, "baixa")

# ------------------------------------------------------------------ Paranaense
P = "bra-pr-1"
a("BRAPR1-001", P, "A vice", "1923, 1940", "", "Vices: 1923 Palestra Itália; 1940 Ferroviário-PR",
  "Wikipédia pt e FN: 1923 Operário Ferroviário (FN 'Operário FC'); 1940 Operário | SUGESTÃO: VICES_MANUAIS 'Operário-PR', "
  "com a nota de que a final estadual não está na página; fonte: " + FNPR + " ; mexer em: coleta/bra-pr-1/importar.py "
  "(VICES_WIKI/VICES_MANUAIS)",
  FNPR + " ; " + PTPR, "alta")
a("BRAPR1-002", P, "A vice em dúvida", "1924, 1926", "Coritiba", "Vice Coritiba nos dois anos",
  "Três versões: Wikipédia pt Operário Ferroviário; FN 1924 Savóia (Água Verde) e 1926 Athletico; a RSSSF não traz final com "
  "o Operário | SUGESTÃO: 3ª fonte (FPF/jornal); até lá, nota na edição; mexer em: coleta/bra-pr-1/importar.py (OBS_EDICAO)",
  FNPR + " ; " + PTPR, "media")
a("BRAPR1-003", P, "C jogos duplicados", "1920, 1963, 1968", "",
  "1963: 71 jogos repetidos (mesmo dia, clubes e placar: ex.: 16/06/1963 Sertaneja 1-2 Cambará duas vezes), Guarani-PR com "
  "61 jogos na classificação (no ar); 1920: 9 pares idênticos; 1968: 1",
  "Impossível | SUGESTÃO: tirar os repetidos e recalcular a classificação; mexer em: coleta/bra-pr-1/rsssf_pr1.py "
  "(_POR_PAGINA: as listas da mesma página se somam, e os jogos da zona de 1963 entram duas vezes)",
  "revisao/BRA/duplicados_saida.txt; https://clubeanalitico.pages.dev/?c=bra-pr-1#campeonato/classificacao/1963", "alta")
a("BRAPR1-004", P, "C datas com o ano errado", "1934, 1957, 1960-1965, 1972, 2003, 2005", "",
  "Jogos com o ano seguinte: 1960 (95; ex.: 1961-05-22 Independente 0-3 Londrina), 1961 (143, alguns também com dia e mês "
  "trocados: 1961-01-05 Palestra 2-2 Britânia), 1962 (139), 1963 (229), 1964 (173), 1965 (115), 1972 (90, até 2 anos), "
  "1957 (10); 2003: 'Disputa do 3º lugar' em 3003-03-16 e 3003-03-20; 2005: 2 jogos '0000-00-00'",
  "FN: 22/05/1960, 01/05/1961, 21/11/1971...; diferença de 365 dias em 128 jogos de 1960 e 108 de 1961 | SUGESTÃO: virada "
  "de ano do leitor só no mês da virada; datas do FN; mexer em: coleta/bra-pr-1/rsssf_pr1.py (conversores de data) e "
  "data/coleta/bra-pr-1/datas_corrigidas.csv",
  "revisao/BRA/fn_diferencas_bra-pr-1.csv (tipo 'data (365 d)')", "media")
a("BRAPR1-005", P, "C datas que faltam", "1938, 1955, 1969, 1970, 1973, 1978, 1984, 1987, 1988, 1990-1993, 1996", "",
  "2.425 jogos sem data (1955, 1969, 1970, 1978, 1984, 1991, 1992, 1993 e 1996 inteiros)",
  "O FN tem as datas (ex.: 02/06/1984 Atlético 0-0 Toledo) | SUGESTÃO: datas do FN para os jogos que casam; mexer em: "
  "data/coleta/bra-pr-1/datas_corrigidas.csv", "revisao/BRA/fn_diferencas_bra-pr-1.csv", "media")
a("BRAPR1-006", P, "C jogos que faltam", "1924, 1955, 1980, 1996", "",
  "1955: 82 jogos (FN 130); 1980: 258 (FN 390: falta o 'Torneio Descenso', 132 jogos); 1996: 110 (FN 192); 1924: 24 (FN 34, "
  "falta parte do 1º turno)",
  "FN | SUGESTÃO: importar pelo FN; mexer em: coleta/bra-pr-1/importar.py (fonte nova)", FNPR, "media")
a("BRAPR1-007", P, "C placares", "1966", "",
  "32 de 132 placares diferentes do FN (ex.: 24/09/1966 Coritiba 0-0 Primavera; 25/09 Ferroviário 3-1 União Bandeirante; "
  "01/10 Ferroviário 5-0 Seleto)",
  "FN: Coritiba 1-0 Primavera; Ferroviário 1-1 União Bandeirante; Ferroviário 2-0 Seleto | SUGESTÃO: 3ª fonte (jornal); a "
  "quantidade sugere leitura errada da página; mexer em: coleta/bra-pr-1/rsssf_pr1.py (pr1966.htm)", FNPR, "media")
a("BRAPR1-008", P, "B classificação (torneio à parte na fase final)", "2014", "Prudentópolis, Rio Branco-PR",
  "Prudentópolis 3º e Rio Branco-PR 4º (jogos na 'Fase final' junto com a final); os semifinalistas Coritiba 5º e Athletico 6º",
  "Mesmo caso da Final do Interior de 2015-2016, que a coleta já tirou (A_PARTE) | SUGESTÃO: os jogos Prudentópolis x Rio "
  "Branco fora (título à parte) e Coritiba/Athletico em 3º-4º; mexer em: coleta/bra-pr-1/rsssf_pr1.py (A_PARTE)",
  "revisao/BRA/varredura_saida.txt", "alta")
a("BRAPR1-009", P, "E clube duplicado", "1915-1956", "Monte Alegre/CAMA, América-PR/América-Paraná, Água Verde/Água Verde FBC",
  "'Monte Alegre' (1951, 1953, 1955, campeão de 1955) e 'CAMA' (1952, 1954, 1956) se alternam; 'América-PR' (1915-1916, "
  "1919-1922) e 'América-Paraná' (1917-1918, campeão de 1917) se alternam; 'Água Verde FBC' (1918-1919) no meio do Água "
  "Verde (1916-1917, 1920-)",
  "Wikipédia pt: campeão de 1955 o Clube Atlético Monte Alegre (CAMA, Telêmaco Borba); FN: 'CAMA' | SUGESTÃO: um cadastro só "
  "em cada caso (CAMA -> Monte Alegre; América-Paraná -> América-PR; Água Verde FBC -> Água Verde, se a pesquisa confirmar); "
  "mexer em: coleta/bra-pr-1/importar.py (NOME_CODIGO)",
  PTPR + " ; " + FNPR, "media")
a("BRAPR1-010", P, "D artilheiros", "1969, 1993, 2015, 2021, 2024", "",
  "1969 Paquito 22; 1993 Renaldo 22; 2015 Douglas 8; 2021 Rodrigo 7; 2024 Róbson 9",
  "FN: 1969 21; 1993 23; 2015 Raphael Lucas (Coritiba) 12; 2021 Bassani (Maringá) 7; 2024 Robson (Coritiba) 11 | "
  "SUGESTÃO: artilheiros de 2015 em diante pela FPF/FN; mexer em: coleta/bra-pr-1/pacote.py", FNPR, "media")
a("BRAPR1-011", P, "E escudos e cidades", "", "Britânia, Palestra Itália e outros",
  "95 de 142 clubes sem escudo, entre eles campeões (Britânia 7 títulos, Palestra Itália 3, Monte Alegre, América-Paraná, "
  "Internacional-PR) e clubes de muitas temporadas (Apucarana 29, Toledo FC 17, Guarani-PR 16); 100 clubes sem cidade",
  "Folha SCRATCH/BRA/escudos_bra-pr-1.png | SUGESTÃO: escudos pela Wikipédia pt; cidades pela lista de participantes da "
  "RSSSF; mexer em: baixar_escudos.py (PAGINAS) e coleta/bra-pr-1/clubes_pr1.py", "SCRATCH/BRA/clubes_bra-pr-1.tsv",
  "baixa", "banco-painel")

with open(f"{SCR}/achados_BRA.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(L[0].keys()))
    w.writeheader()
    w.writerows(L)
print(len(L), sorted(Counter((x["competicao"], x["gravidade"]) for x in L).items()))
