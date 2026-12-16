"""RC6/SA3: grava SCRATCH/RC6/reconf_SA3.csv e novos_SA3.csv (notas escritas à mão a partir das conferências desta pasta)."""
import csv
import os

SCRATCH = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
FR = "banco/site: falta recarga"

RECONF = [
    ("UY-006", "corrigido", "uru-1: 2001, 2002 e 2004 pela soma (37/37/35 J; 2001 Nacional 74, Danubio 79 vice; 2004 Danubio 84); 2007/08 pela Aggregate Table (30 J: Defensor 66, Peñarol 54 vice, River 61, Nacional 55); 2025 Nacional 79 (-3), Peñarol 78; 2023 Liverpool 74, Peñarol 69; 2014/15 Peñarol -1. Nenhuma das 28 edições fica com a 1ª fase. D-02 aplicada: sim. " + FR),
    ("AR-023", "corrigido", "arg-1: 1929 desempates Boca x San Lorenzo 19/01, 26/01, 02/02/1930 e final 09/02/1930; 1920 Asociación jogos do Boca 17/10 a 09/01/1921 e os 36 W.O. sem data (não herdam 09/01/1921); 1907 os 10 W.O. sem data; 1926 Asociación 09/05, 20/06, 18/07, 25/07, 08/08, 22/08, 12/12; os casos que sobram (1929 W.O. em 22/12 e 1926 Amateurs atrasados em 31/10) têm a data da página e explicação. Clube com 2 jogos no mesmo dia: 108 -> 87. " + FR),
    ("CO-004", "aberto", "col-1 1966 continua com 350 de 364 jogos (14 pares com 3 jogos; a coleta deixou aberto: sem fonte; não achei 3ª fonte); além disso a classificação é calculada desses jogos (49-51 J) e não pela Final Table da RSSSF col66:12-25 (52 J: Santa Fe 66, Medellín 63, Pereira 61, Once Caldas 61... Cúcuta 7º, Júnior 8º, Magdalena 9º, Nacional 12º, Tolima 13º; no pacote Magdalena 7º, Cúcuta 8º, Júnior 9º, Tolima 12º, Nacional 13º) e a conferência de 1966 diz 0 tabelas lidas. Campeão e vice certos. no ar: sim"),
    ("CO-015", "aberto", "col-1: igual ao de 773deb0b: 1974 Apertura Cali 2-2 América, 1977 Apertura Nacional 1-0 Cali, 1979 Apertura Cali 2-0 Magdalena e os 6 jogos x ESPN (2005 Fi América 3-2 Once Caldas, 2006 Ap Envigado 2-0 Pereira e Millonarios 1-0 Cúcuta, 2007 Fi Nacional 2-0 América, 2010 Ap Pereira 1-2 Cali, 2018 Fi Medellín 2-1 Tolima); a coleta deixou aberto (3ª fonte). no ar: sim"),
    ("CO-016", "aberto", "col-1: 1995 Cortuluá (Tuluá) -2 certo; bônus das fases finais (1984 América 2,00, Millonarios 0,25; 1998 Once Caldas 1,5...) só na observação, ajuste_pontos 0 (a coleta espera o agente 1 aceitar fração). no ar: sim"),
    ("CO-019", "corrigido", "col-1 1986 num_clubes 14 (era 8); 1989 15 e 1995 16 seguem certos. " + FR),
    ("CO-020", "aberto", "col-1: nenhuma data mudou desde 773deb0b fora de 1995/96; seguem sem data 1952-1953, 1955, 1958-1959, 1963, 1968-1973, 1976, 1980-1981, 1984-1988 (trabalho grande, a coleta deixou aberto). no ar: não"),
    ("CO-022", "aberto", "col-1: docs/coleta/col-1.md ainda tem 268 divergências 'a página não diz qual' (a coleta deixou aberto: trabalho grande). no ar: não"),
    ("EC-004", "corrigido", "ecu-1: 142 rebaixados; os 48 de 1970-1981 com a observação 'rebaixado ao fim da 1ª etapa (D-18 a)'. D-18 aplicada: sim. " + FR),
    ("EC-017", "aberto", "ecu-1 1988: LDU de Portoviejo segue com 2 jogos em 20/04/1988 (Esmeraldas Petrolero 2-2, rodada 9, e Macará 3-1, rodada 11): data da página, sem 3ª fonte (a coleta deixou aberto; minha busca também não achou). 2006 continua certo. no ar: não"),
    ("PE-003", "corrigido", "per-1: 1979 León de Huánuco 'rebaixado' (16º); 1938 Alianza Lima e Progresista; 1970 SIMA e Atlético Grau; 1977 nenhum; 2002 Juan Aurich e Coopsol; 2006 José Gálvez e Unión Huaral; 2008 Atlético Minero e Sport Boys; 2014 Los Caimanes e San Simón (nenhuma marca errada). " + FR),
    ("PE-017", "aberto", "per-1: seguem 1975 Melgar 1-1 Alianza (07/12/1975) e 1999 Juan Aurich 3-1 Alianza Atlético (08/12/1999), da RSSSF, sem 3ª fonte (a coleta deixou aberto; procurei na web, não achei). no ar: sim"),
    ("CH-007", "aberto", "chi-1 1985: vice Everton e classificação pela RSSSF (Everton 19-12-7, 50) certos; os 2 jogos seguem do ogol: San Marcos de Arica 0-0 Everton (04/08/1985) e San Luis 2-1 O'Higgins (20/10/1985). 3ª fonte: a tabela de confrontos da Wikipédia em inglês (1985 Primera División de Chile) dá Arica 0-2 Everton e San Luis 2-2 O'Higgins, o que fecha Everton 19-12-7 e San Luis 8-12-18 (lida por ferramenta, conferir à mão; geocities rorellac 1985ruta deu 403). no ar: sim (placares na aba Jogos)"),
    ("CH-012", "corrigido", "chi-1: 2005 Apertura final volta em 09/07/2005 (ida 03/07); repescagem 2007 Clausura Cobreloa x Ñublense em 28/11/2007 e 2008 Clausura Everton x Cobreloa em 12/11/2008, como a ESPN; clube com 2 jogos no mesmo dia em 2005 Ap, 2007 Cl e 2008 Cl: 0. " + FR),
    ("CH-013", "aberto", "chi-1: os 7 placares sugeridos seguem certos; as outras divergências de 1985-1991 e 1993 não foram reabertas: seguem 1991 O'Higgins 3-1 Palestino (20/10; transfermarkt 3-0) e 1994 Colo Colo 5-1 La Serena (08/05; tm 5-0) (revisao/CH/saida_tm_jogos.txt); nenhum placar do chi-1 mudou desde 773deb0b; a coleta deixou aberto (3ª fonte). no ar: sim"),
    ("CH-014", "corrigido", "chi-1 1988: Naval 1-1 O'Higgins sem data e sem rodada (não herda mais 28/08/1988); 1986 segue certo; nenhum clube com 2 jogos no mesmo dia em 1988. " + FR),
    ("CH-018", "corrigido", "chi-1: 1968 Eladio Zárate 32 (es, campeonatochileno.cl, national-football-teams); 1998 Pedro González 23 (RSSSF + Cooperativa 2005 como 3ª fonte; es e NFT dão 25, anotado no relatório, não na linha); 2013/14 Cl Paredes 16, 2014/15 Ap Paredes 12, 2014/15 Cl Paredes e Pineda 11, 2020 Zampedri 20. D-17 aplicada: sim. " + FR),
    ("CH-028", "aberto", "chi-1: datas iguais a 773deb0b em 1951-1957, 1959, 1964, 1967, 1969-1971, 1977, 1982 (trabalho grande, a coleta deixou aberto). no ar: não"),
    ("QU-005", "aberto", "arg-1: seguem Gimnasia 1-1 Boca 09/09/1945, Ferro 0-0 Boca 16/10/1954, Boca 2-1 Vélez 21/08/1977 e Mandiyú 2-2 Boca 18/03/1990 (historiadeboca: 03/10/1945, 18/10/1954, 19/08/1977, 25/03/1990); só River 1-0 Boca 1945 corrigido; a coleta deixou aberto (3ª fonte). no ar: não"),
    ("RC4-021", "corrigido", "chi-1 1997 Clausura: Unión Española (13º) e Deportes Antofagasta (11º) 'rebaixado'; 1997 Apertura sem rebaixados e com a ordem certa. " + FR),
    ("PN4-016", "corrigido", "chi-1 e chi-copa: Green Cross de Santiago com região 'Metropolitana de Santiago'; nenhum clube com 'Metropolitana' sozinha nos dois clubes.csv. " + FR),
    ("RC5-023", "corrigido", "ecu-1 1972: Emelec 1º 'campeao' (42), El Nacional 2º 'vice' (36), Barcelona 3º (39); só 1972 mudou (e 1995 8º-11º pela ordem_fases determinística, explicado). " + FR),
    ("RC5-024", "corrigido", "chi-1 2020: Universidad de Concepción, Deportes Iquique (17º) e Coquimbo Unido (18º) 'rebaixado'. " + FR),
    ("RC5-025", "corrigido", "par-1: 1998-2007 pela soma da temporada (1998 Olimpia 38 J 64, Cerro 36 J 79 vice, Guaraní 3º; 2007 Libertad 46 J 99); J da classificação = jogos do pacote nessas edições (só sobram 2003/2005/2007 com 1 jogo abandonado ou desempate). D-02 aplicada: sim. " + FR),
    ("RC5-026", "corrigido", "per-1 1912-1921 num_clubes 8, 8, 8, 7, 9, 13, 14, 14, 9, 11 (= clubes da classificação). " + FR),
    ("RC5-027", "corrigido", "par-1 2017 Clausura: Nacional 1-1 Olimpia (29/07) e Cerro 1-0 Trinidense (30/07) no 'Estadio Defensores del Chaco', Asunción; nenhum 'Tarija' no partidas.csv. " + FR),
    ("RC5-028", "aberto", "col-1 1995/96: a rodada 'Oct 10 (A vs B)' entra uma vez e em 10/10/1995 (8 jogos a menos), mas a 'Fecha 16 (derbies)' continua duas vezes (col96:153-160 = :275-282, sem data, ex.: Junior 1-1 Unión Magdalena, Cali 1-0 América): 19 jogos por clube na Copa Mustang I em vez de 18 (tabelas da página: 16 J + 2 de bônus) e a classificação calculada com 1 jogo a mais. no ar: sim"),
]

NOVOS = [
    {"id": "SA3-N01", "competicao": "per-1", "item": "C datas (ano errado)", "edicao": "1968",
     "clube": "Sporting Cristal; Juan Aurich; Centro Iqueño; Mariscal Sucre",
     "o_que_esta_no_painel": "pacote: Desempate do título Sporting Cristal 2-1 Juan Aurich e Desempate do rebaixamento Centro Iqueño 1-0 Mariscal Sucre em 1968-01-15, 5 meses ANTES do 1º jogo da temporada (1968-06-15); a última rodada é de 12/01/1969. Já estava assim em 03/12 e em 773deb0b (não é regressão)",
     "o_que_a_fonte_diz": "RSSSF peru68 linhas 31-35: 'Championship playoff [Jan 15]' e 'Relegation playoff [Jan 15]' depois da tabela final de uma temporada que acaba em jan/1969 | SUGESTÃO: 1969-01-15 nos 2 jogos; fonte: https://www.rsssf.org/tablesp/peru68.html; mexer em: coleta/per-1/importar.py (ano das datas sem ano depois da virada: usar o ano do jogo anterior, como nas rodadas) ou explicacoes.py",
     "fonte": "https://www.rsssf.org/tablesp/peru68.html", "gravidade": "media", "quem_corrige": "coleta-sulamerica", "situacao": "aberto"},
    {"id": "SA3-N02", "competicao": "ecu-1", "item": "C datas (data impossível)", "edicao": "1969",
     "clube": "7 jogos da rodada 13",
     "o_que_esta_no_painel": "pacote: os 7 jogos da rodada 13 (ex.: Deportivo Quito 0-0 Barcelona, LDU de Quito 1-1 El Nacional) em 1969-01-01, 249 dias antes da data seguinte da edição (07/09/1969, rodada 12) e antes das rodadas 21-25 (09/11 a 14/12/1969). Já estava assim em 03/12 (não é regressão)",
     "o_que_a_fonte_diz": "RSSSF ecua69 linha 140: 'Round 13 [Jan  1]' entre 'Round 12 ... [Sep 7]' e 'Round 21 [Nov 9]': nem 01/01/1969 nem 01/01/1970 cabem na ordem das rodadas (erro de digitação da página) | SUGESTÃO: deixar os 7 jogos sem data (como a coleta já faz com data impossível) ou achar a data na Wikipédia es 'Campeonato Ecuatoriano de Fútbol 1969'; fonte: https://www.rsssf.org/tablese/e/ecua69.html; mexer em: coleta/ecu-1/explicacoes.py (CONSERTA_TEXTO ou data vazia)",
     "fonte": "https://www.rsssf.org/tablese/e/ecua69.html", "gravidade": "baixa", "quem_corrige": "coleta-sulamerica", "situacao": "aberto"},
]


def main():
    ids = [r["id"] for r in csv.DictReader(open(os.path.join(SCRATCH, "abertos_SA3.csv"), encoding="utf-8"))]
    assert sorted(ids) == sorted(x[0] for x in RECONF), set(ids) ^ {x[0] for x in RECONF}
    with open(os.path.join(SCRATCH, "reconf_SA3.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "situacao_nova", "nota"])
        ordem = {x[0]: x for x in RECONF}
        for i in ids:
            w.writerow(ordem[i])
    cab = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
           "gravidade", "quem_corrige", "situacao"]
    with open(os.path.join(SCRATCH, "novos_SA3.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cab)
        w.writeheader()
        w.writerows(NOVOS)
    print(len(ids), "ids;", len(NOVOS), "novos")


if __name__ == "__main__":
    main()
