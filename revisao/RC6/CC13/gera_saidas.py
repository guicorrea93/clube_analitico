"""Gera SCRATCH/RC6/reconf_CC13.csv e novos_CC13.csv (reconferência CONCACAF de 25/12/2026, grupo CC13).
Uso: python revisao/RC6/CC13/gera_saidas.py <SCRATCH/RC6>
"""
import csv
import sys

S = sys.argv[1]
R = "banco/site: falta recarga"
linhas = [
    ("ARU1-001", "corrigido",
     "pacote: os 6 marcados rebaixados: 2009/10 Brazil Juniors (8º) e Sportboys (Aruba) (9º) com a nota da repescagem "
     "(aruba2010 'were both relegated'), 2011/12 Independiente Caravel (9º), 2013/14 Caiquetio (9º, nota aruba2014), 2022/23 "
     "SC United (9º) e Independiente Porto Caravel (10º) pelo CORTE_REBAIXA (ler_rsssf.py); listas com vários clubes "
     "(classificacao_comum.listas_rebaixados). Conferi na página também 2003/04 Riverplate (10º abaixo da linha; na Copa "
     "2004/05 é 'Riverplate (1)' = Division Prome, 2nd level), 1949 La Fama (abaixo da linha, 'Relegation Playoff' não "
     "jogada, A-Klasse reduzida; joga a Overgangsklasse 1950) e 2006/07 Juventud Tanki Leendert (10º abaixo da linha cheia, "
     "fora de 2007/08): certos. 2023/24 Santa Fe e 2024/25 SC United ficam sem a marca (NAO_REBAIXADOS, com a citação). "
     "Nenhum rebaixado antigo sumiu (45 -> 54, só entradas) e nenhum campeão mudou. 2005/06 Sportboys e Estudiantes (o 'a "
     "conferir' do achado) ficam sem marca: 3ª fonte não achada em 10 min, mas a própria aruba07 ('Second Level 2006/07', "
     "Division Uno) tem os dois na 2ª divisão de 2006/07: vai como CC13-N01; " + R),
    ("ARU1-002", "corrigido",
     "pacote 2002: Estrella 2-5-3 11 pontos, Caravel 2-4-4 10, Dakota 2-4-4 10, ajuste 0, nota 'a página repete na fase "
     "semifinal os pontos da fase regular' (PONTOS_REPETIDOS no importar.py); " + R),
    ("ARU1-003", "corrigido",
     "pacote: 'Riverplate (Aruba)', 'Sportboys (Aruba)' e 'Pan Am (Aruba)' em clubes, partidas, classificação e edições "
     "(campeão de 1993 e 1997 'Riverplate (Aruba)'); os nomes antigos sumiram do pacote; trava da D-35 no "
     "coleta/comum-concacaf/testar_carga.py; D-35 aplicada: sim; " + R),
    ("ARU1-004", "corrigido",
     "pacote: 1953/54 San Nicolas Juniors ajuste -10, pontos 0, com o motivo da página ('withdrew from the league before "
     "their last match...'); 1951 Hollandia (-9) e Volharding (-5) com 'had all their points deducted for abandoning "
     "matches'; os outros [-N] sem motivo dizem 'a página tira N ponto(s) sem dizer o motivo'; " + R),
    ("ARU1-005", "corrigido",
     "pacote: edição 2000 com ano_inicio 2000 e ano_fim 2001 (rótulo '2000' mantido); as 3 datas de 2001 deixaram de ficar "
     "fora da janela; " + R),
    ("SXM1-001", "corrigido",
     "pacote: 'Hot Spurs (Sint Maarten)' em clubes e partidas; 'Hot Spurs' sumiu do pacote; D-35 aplicada: sim; " + R),
    ("SXM1-002", "corrigido",
     "pacote: Antillian Racing Club e Shell (Sint Maarten) com cidade 'Cul de Sac' (e região 'Cul de Sac') no clubes.csv da "
     "sxm-1, igual ao da smn-1; " + R),
    ("SXM1-003", "corrigido",
     "pacote: Veendam (Sint Maarten) com 'ogol:Veendam FC:2016' nos nomes_fonte (à mão, NOMES_OGOL_A_MAO no importar.py); "
     + R),
    ("SMN1-001", "corrigido",
     "pacote 2018/19: campeão Junior Stars (classificação 'campeao'), vice vazio, formato 'pontos corridos (interrompido; "
     "campeão declarado)', obs com o Le Pélican de 03/12/2019 e a RSSSF; os outros campeões iguais; D-225 aplicada: sim; " + R),
    ("SMN1-002", "corrigido",
     "pacote: 'Panam (Saint-Martin)' em clubes e partidas de 1970; 'Panam' sumiu; D-35 aplicada: sim; " + R),
    ("SMN1-003", "corrigido",
     "pacote 2015/16: os dois FC Concordia x Orléans Attackers de 19/03/2016 (5ª, 3-0; 10ª, awd 3-0) ficam, com a obs 'a "
     "página lista o jogo em duas rodadas ... a tabela final conta os dois'; exceção em explicacoes.DOBROS_OK, lida pelo "
     "coleta/comum-concacaf/testar_carga.py (que roda as travas do comum; o coleta/comum/testar_carga.py citado no achado "
     "não mudou); " + R),
    ("TCA1-001", "corrigido",
     "pacote: 'ogol:Academy Eagles' só no Academy Eagles (2017-2025); o Academy Eagles (2018) ficou só com 'rsssf:Academy "
     "Eagles:2018-2019'; os títulos de 2023/24 e 2025/26 seguem no Academy Eagles; D-226 aplicada: sim (B); " + R),
    ("TCA1-002", "corrigido",
     "pacote 2012: os dois HAB FC x SWA Sharks FC de 07/04/2012 (0-3 e 3-0 awd, mandos trocados) ficam, com a obs da página "
     "('both matches ... were to be played at Apr 7 ... forfeited both fixtures'); exceção em DOBROS_OK da tca-1; " + R),
    ("TCA1-003", "corrigido",
     "pacote clubes.csv: HAB FC com 'ogol:Hab:2012', Teachers FC com 'ogol:Pedagogue:2012', Small World United FC com "
     "'ogol:Small World:2017' (NOMES_OGOL_MAIS); " + R),
    ("VIR1-001", "corrigido",
     "pacote: artilheiros.csv da vir-1 vazio (saíram as 4 linhas da contagem de 2008/09, 2013/14 e 2015/16 e o Amon Bascome "
     "de 2018/19, uma fonte só; TOPS vazio no importar.py); " + R),
    ("VIR1-002", "corrigido",
     "pacote 1997/98: MI Roc Masters campeão e Helenites vice, como a lista, com a obs 'temporada incerta: a lista marca a "
     "temporada com \"?\"; a Wikipédia en dá o título em 1998/99 e a 1997/98 como \"not played\"'; " + R),
    ("BAH1-001", "corrigido",
     "pacote: artilheiros.csv da bah-1 vazio (saíram Monestone, Davies e Havven de 2000/01); " + R),
    ("BAH1-002", "corrigido",
     "pacote: Caledonia FC com 'ogol:Caledonia Celtic:2008' (regra só em 2008-2009 no clubes_bah.py, para não juntar o "
     "Caledonia Celtic da NPFL); " + R),
    ("VGB1-001", "corrigido",
     "pacote: Wolues FC com região Tortola e cidade Road Town; a ligação com o VP Wolves segue sem fonte (o achado já "
     "dizia); " + R),
    ("VGB1-002", "corrigido", "pacote: Positive FC com 'ogol:Rhe Vibe CT105:2022'; " + R),
    ("AIA1-001", "corrigido",
     "pacote edicoes.csv com as colunas pontos_empate e pontos_derrota: 2000/01 5-3-0, 1998/99 3-2-0 (o 0-0 valendo 1 na "
     "obs); " + R),
    ("AIA1-002", "corrigido",
     "pacote: artilheiros.csv da aia-1 vazio (saiu o Glenville Allen de 2010/11; a explicação de 2010/11 diz por quê, "
     "D-75); " + R),
    ("MSR1-001", "corrigido",
     "pacote: artilheiros.csv da msr-1 vazio (saíram os dois do Ottley Laborde, 2001 e 2002/03; a Wikipédia en cita a "
     "própria RSSSF); " + R),
]
with open(f"{S}/reconf_CC13.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(linhas)

novos = [
    ("CC13-N01", "aru-1", "B rebaixados", "2005/06", "Sportboys (Aruba); Estudiantes (Aruba)",
     "pacote: 2005/06 Sportboys (Aruba) 9º (2-2-14, 8 pontos) e Estudiantes (Aruba) 10º (1-2-15, 5) sem a marca de "
     "rebaixado; a coleta deixou de fora porque 'nenhuma fonte diz isso' (recado de 24/12, ARU1-001 não feito).",
     "A página da temporada seguinte (aruba07, 'Second Level 2006/07', 'Division Uno', Table) tem os dois na 2ª divisão de "
     "2006/07: '2.SV Estudiantes 17 13 2 2 45-22 41' e '4.SV Sportboys 17 7 4 6 28-25 25' (e o Estudiantes sobe na "
     "'Promotion/Relegation 1st/2nd level' de 2006/07, 'Promoted'); a 1ª divisão de 2006/07 tem 10 clubes sem eles, com o "
     "Juventud Tanki Leendert (campeão da Division Uno 2005/06, aruba06) e o Jong Aruba no lugar. É a regra do CORTE_REBAIXA "
     "('fora da edição seguinte'), só que a tabela de 2005/06 não tem a linha tracejada. 3ª fonte (Wikipédia en/nl/pap no "
     "cache e busca na web): nada sobre 2005/06 | SUGESTÃO: marcar os dois como rebaixados, com a observação 'a RSSSF põe o "
     "clube na Division Uno de 2006/07 (aruba07); a página de 2005/06 não fala em rebaixamento'; fonte: "
     "https://www.rsssf.org/tablesa/aruba07.html ; https://www.rsssf.org/tablesa/aruba06.html ; mexer em: "
     "coleta/aru-1/explicacoes.py (REBAIXADOS_OUTRAS_FONTES, 2005/06 com os dois)",
     "https://www.rsssf.org/tablesa/aruba07.html", "alta", "coleta-concacaf", "aberto"),
    ("CC13-N02", "bah-1", "C jogos (data/intervalo)", "2016/17", "Dynamos FC; Bears FC",
     "pacote: 2016/17 Fase final Dynamos FC x Bears FC 'emp' (jogo novo do 'drw', 24/12) sem data e sem o intervalo na "
     "observação (só 'empate sem placar conhecido (a página diz só drw)').",
     "bahama2017 l.152-157: 'Inferred Results: [Feb 5] Western Warriors bt Bears ... [until Feb 9] Dynamos drw Bears': a "
     "página dá o jogo até 09/02/2017; o código comum põe o intervalo dos bt/lt na observação, mas o '[until ...]' não é "
     "lido | SUGESTÃO: observação 'jogado até 09/02/2017 (a página: \"[until Feb 9]\")', data vazia; fonte: "
     "https://www.rsssf.org/tablesb/bahama2017.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (ler '[until "
     "<data>]' como intervalo) ou coleta/bah-1/explicacoes.py",
     "https://www.rsssf.org/tablesb/bahama2017.html", "baixa", "coleta-concacaf", "aberto"),
]
with open(f"{S}/novos_CC13.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                "gravidade", "quem_corrige", "situacao"])
    w.writerows(novos)

ent = [r["id"] for r in csv.DictReader(open(f"{S}/abertos_CC13.csv", encoding="utf-8"))]
sai = [r["id"] for r in csv.DictReader(open(f"{S}/reconf_CC13.csv", encoding="utf-8"))]
print(len(ent), len(sai), sorted(ent) == sorted(sai))
