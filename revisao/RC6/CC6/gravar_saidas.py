"""RC6 / CC6: grava SCRATCH/RC6/reconf_CC6.csv e SCRATCH/RC6/novos_CC6.csv (notas montadas à mão, a partir de
regressao.py, datas_intervalo.py, rebaixados_diff.py e sur_top_final.py desta pasta).
Uso (da raiz): python -I revisao/RC6/CC6/gravar_saidas.py
"""
import csv
import os

SCRATCH = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
F = "banco/site: falta recarga"

RECONF = [
    ("SUR1-003", "corrigido",
     "pacote 56be6d25: fecham as 2 partes que faltavam em 15/12: 1976/77 Robinhood com a linha da Top Final Table (18j 15-1-2 60-9 31) "
     "e 1956 sem vice (edicoes e situação; ordem dos 6 com a obs 'ordem do meio do campeonato'); continuam como em 15/12 1963/64 (9), "
     "1969 (9), 1973/74 (10, Final Table), 1975/76 (7º-10º Tuna 7, Fortuna 6, Shanti Del 5, Santos 2) e 1957/58 (ordem dos 6). "
     "À parte, novo CC6-N01 (3º da Top Final Table que não entra em 1964, 1965, 1968, 1971, 1980/81, 1981/82). " + F),
    ("RC5-055", "corrigido",
     "pacote: 2001/02 Hubentut Fortuna 10º 'rebaixado' (REBAIXADOS_OUTRAS_FONTES, obs com nedant03 'won the 2nd level'); os outros 8 seguem "
     "marcados (1932 M.S.Z., 1969/70 Wacker, 1976 Dep. Portugués, 2003/04 Inter Willemstad, 2004/05 Santa Cruz, 2014 Vesta, 2015 Sithoc, "
     "2016 Jong Colombia). " + F),
    ("RC5-107", "corrigido",
     "pacote: 1989/90 só Chalatenango 10º 'rebaixado'; Cojutepeque, CD Metapán e Dragón sem marca (código comum: _TITULO_TEMPORADA corta "
     "o resto da elsalhist no título 1990/91). Nenhum outro rebaixado mudou na slv-1. " + F),
    ("RC5-108", "corrigido",
     "pacote: 1981 sem rebaixado (Águila 9º e Firpo 10º sem marca; os dois jogam 1982 com -3 e -5); _REL_NEGADO 'reprieved'. "
     "Sem nota na linha (a sugestão aceitava sem nota). " + F),
    ("RC5-109", "corrigido",
     "pacote: 1949 La Libertad 8º sem marca, obs 'não rebaixado: perdeu a repescagem para o Uruguay, mas foi readmitido... (RSSSF cos49)'; "
     "joga 1950 (5º). Feito na liga (NAO_REBAIXADOS), não no _perdedor_playoff comum. " + F),
    ("RC5-110", "corrigido",
     "pacote: 2008 Clausura Heredia 9º sem marca, obs 'ganhou no tribunal o 1º jogo da repescagem... (RSSSF guat08)'; Malacateco 10º segue "
     "'rebaixado'. Feito na liga (NAO_REBAIXADOS). " + F),
    ("RC5-111", "corrigido",
     "pacote 1998/99: 7º-12º pela tabela acumulada de 32j (guat99 l.319-326): Cobán 44, Escuintla 40, Carchá 38, Sacachispas 37, "
     "Suchitepéquez 34, Xelajú MC 26 'rebaixado'; fase 'Grupo do rebaixamento' (15 jogos); saíram os 37 jogos da Aqua Cup (35 + 2 "
     "'Semifinal'), jogos 220->183; Comunicaciones/Municipal/Aurora 33->32j; 1º-6º = hexagonal (l.303-308). " + F),
    ("RC5-112", "corrigido",
     "pacote: 1987/88 Correcaminos UAT e 2013 Clausura Querétaro seguem 'rebaixado' com a obs 'caiu em campo, mas ficou na 1ª divisão... "
     "franquia do Deportivo Neza / do Jaguares de Chiapas' e a obs da edição (regra que o revisor recomendou). " + F),
    ("RC5-113", "corrigido",
     "pacote: 2018 Clôture Arcahaie 1-2 Don Bosco (27/12) na fase 'Final' e 2017 Clôture Racing G 2-0 Mirebalais (17/12) 'Semifinal'; "
     "voltam à soma: Don Bosco 21j 32, Arcahaie 19j, Racing des Gonaïves 21j 34, Mirebalais 18j (como 773deb0b); posições iguais. " + F),
    ("RC5-114", "corrigido",
     "pacote: 1950/51 P.V.V. 7º sem marca, obs 'não rebaixado: ...Xerxes were promoted but P.V.V. remained at the top level; joga 1952'. " + F),
    ("RC5-115", "corrigido",
     "pacote 1977/78: Voorwaarts 6 4-1-1 8-4 9, Transvaal 6 3-3-0 7-3 9, Robinhood 6 2-1-3 11-7 5, M.V.V. 6 0-1-5 1-13 1 (Final Table do "
     "Championship Playoff), depois Indramaju 7, Santos 7, Leo Victor 5, Tuna 3, Paloeloe 3 e Coronie Boys 2 (Paloeloe e Coronie Boys "
     "'rebaixado'); 1976/77 Robinhood 18j 15-1-2 60-9 31. Efeito conferido na página: 1971 Robinhood 16j 41-16 24 e 1975/76 19j 56-16 34 "
     "(Top Final Table). " + F),
    ("RC5-116", "corrigido",
     "pacote: 1956 vice vazio em edicoes e Voorwaarts 2º sem 'vice'; os 6 com a obs 'ordem do meio do campeonato (tabela at halfway stage)'. " + F),
    ("RC5-117", "corrigido",
     "pacote 1926: Ajax x Transvaal (26/09) n/p sem placar ('jogo anulado'), gols 18->13; Excelsior 5º e Transvaal 6º sem números, fonte "
     "'desistiu; todos os resultados anulados', sem 'rebaixado', obs 'readmitidos em abr/1927'. (A obs do jogo ainda começa por 'decidido "
     "fora de campo': ver CC6-N06.) " + F),
    ("RC5-118", "corrigido",
     "pacote 1955/56: Billiton 9º 'rebaixado' (obs com 'NB: Billiton S.C., N.A.K.S. and P.V.V. relegated'); Robinhood 8j 6-1-1 39-8 13 "
     "(Top Final Table, suri55 l.176). " + F),
    ("RC5-119", "corrigido",
     "pacote 1962: 3º Voorwaarts 14j 16, 4º Coronie Boys 13j 15 ajuste -2 (lê o '[-2]' da tabela de 03/12). " + F),
]

NOVOS = [
    ("CC6-N01", "sur-1", "A pódio / B classificação menor que a Top Final Table", "1971; 1964; 1965; 1968; 1980/81; 1981/82",
     "Voorwaarts; Tuna; Leo Victor; Coronie Boys",
     "pacote: 1971 3º Coronie Boys 2j, 5º P.V.V., 6º Voorwaarts, 9º Tuna (ordem da tabela de 01/04, 2 jogos; só o campeão Robinhood veio da "
     "Top Final Table); 1964, 1965, 1968, 1980/81 e 1981/82 só com campeão e vice (sem o 3º). Antigo (igual em 56be6d25^), não é regressão.",
     "RSSSF suri71 l.85-91 'Top Final Table: 1.Robinhood 16 10 4 2 41-16 24 Champions / 2.Transvaal / 3.Voorwaarts / . / 5.Tuna'; suri64 "
     "l.76-80, suri65 l.61-65, suri68 l.102-106 e suri80 l.82-86 '3.Leo Victor'; suri81 l.85-89 '3.Voorwaarts' | SUGESTÃO: as posições sem "
     "números da Top Final Table fixam a ordem: 1971 2º Transvaal, 3º Voorwaarts, 5º Tuna (o 4º a página não dá; os outros depois, pela "
     "tabela de 01/04); 1964, 1965, 1968 e 1980/81 3º Leo Victor, 1981/82 3º Voorwaarts (linha sem números, bronze no Pódio); fonte: "
     "https://www.rsssf.org/tabless/suri71.html ; mexer em: coleta/sur-1/importar.py (_campeao_da_top_final / _juntar_parcial: ler também "
     "as linhas 'N.Clube' sem números)",
     "https://www.rsssf.org/tabless/suri71.html", "media", "coleta-concacaf"),
    ("CC6-N02", "mex-1", "B classificação conta jogos anulados", "1919/20", "Tigres (1918); España de Veracruz; Pachuca; Club México; Asturias; América do México; Deportivo Español de México",
     "pacote: classificação calculada com os jogos anulados: Pachuca 6j 13-2 10, Club México 7j 8, Asturias 6j 6, América 6j 9-7 5, Dep. "
     "Español 6j 3, España de Veracruz 1j 2 (1ª rodada anulada), Tigres (1918) 5j 1; contam Pachuca 6-0 Tigres, Tigres 0-0 Asturias e os 3 "
     "'awd 1-0 ... afterwards annulled' (América, Dep. Español e Club México x Tigres). Campeão, vice e ordem certos. Antigo (mex-1 igual "
     "em 56be6d25^).",
     "RSSSF mex20 l.20 'Round 1 (annulled)', l.79 'NB: Tigres ejected after didn't show up for its last three matches; all its matches were "
     "annulled', l.131-141 'Final table: 1.Pachuca 5 3 2 0 7 2 8 / 2.Germania 5 2 3 0 8 4 7 / 3.Club México 5 2 2 1 4 3 6 / 4.Asturias 5 2 1 2 "
     "5 6 5 / 5.C.Unión/América 5 1 1 3 8 7 3 / 6.Deportivo Español 5 0 1 4 1 11 1 / -.Tigres (ejected) / -.España FC, España Veracruz "
     "(withdrew)' | SUGESTÃO: classificação = Final table (5 jogos); Tigres e España de Veracruz no fim sem números (excluído / desistiu); os "
     "jogos do Tigres e o Club México 1-3 España Veracruz como anulados (fora da soma, D-59 nos awd); fonte: "
     "https://www.rsssf.org/tablesm/mex20.html ; mexer em: coleta/mex-1/explicacoes.py (CORRIGE 'anulado') ou importar.py (tabela final da página)",
     "https://www.rsssf.org/tablesm/mex20.html", "media", "coleta-concacaf"),
    ("CC6-N03", "crc-1; hon-1; gua-1; slv-1; tri-1; blz-1; cay-1", "C datas (intervalo que atravessa o mês fica com o 1º dia)",
     "crc-1 1997/98; hon-1 1996/97, 1999; gua-1 1996/97, 1997/98; slv-1 1997/98; tri-1 1999; blz-1 2000/01, 2002/03; cay-1 1970/71, 1991/92", "",
     "pacote: 54 jogos com o 1º dia de um intervalo de dois meses: crc-1 6 ('Round 6 [Feb 28, Mar 1]', cos98), hon-1 10 ('Round 1 [Aug 31, "
     "Sep 1,5]' hond97; 'Round 13 [Mar 31, Apr 7]' hond99), gua-1 9 ('Round 11 [Nov 30,Dec 1]' guat97; 'Round 1 [Feb 28, Mar 2]' guat98), "
     "slv-1 9 ('Round 11 [Jan 31, Feb 1]' e '[Feb 28, Mar 1]', elsal98), tri-1 4 ('Round 10 [Jun 30, Jul 1]', trin99), blz-1 13, cay-1 3. "
     "Os 2.205 jogos de intervalo do mesmo mês ficaram sem data com a nota (certo).",
     "RSSSF cos98 l.315, hond97 l.49, hond99 l.116, guat97 l.109, elsal98 l.106 e l.146, trin99 l.85: o cabeçalho dá dois dias de meses "
     "diferentes; decisão do Guilherme de 23/12 (intervalo de datas: o jogo fica sem data, com 'data entre ...') | SUGESTÃO: jogo sem data, "
     "com 'data entre 28/02/1998 e 01/03/1998 (a página dá só o intervalo)' (e 'entre 31/08 e 05/09' etc.); fonte: "
     "https://www.rsssf.org/tablesc/cos98.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py intervalo() e _INTERVALO/_DATA_INTERVALO "
     "(aceitar 'Mmm d, Mmm d' e 'Mmm d,Mmm d'; hoje a docstring exclui '[Jan 31, Feb 1]'); script: revisao/RC6/CC6/datas_intervalo.py (reverso2)",
     "https://www.rsssf.org/tablesc/cos98.html", "baixa", "coleta-concacaf"),
    ("CC6-N04", "jam-1", "C datas (rodada adiada: a data do título não vale)", "2001/02",
     "Portmore United; Harbour View; Reno; Wadadah; Arnett Gardens; Waterhouse; Village United; Constant Spring; Duhaney Park; Tivoli Gardens",
     "pacote: os 5 jogos da rodada 5 com 04/11/2001 (Portmore United 1-0 Harbour View, Reno 1-1 Wadadah, Arnett Gardens 2-0 Waterhouse, "
     "Village United 0-1 Constant Spring, Duhaney Park 0-0 Tivoli Gardens). Antigo (igual em 56be6d25^).",
     "RSSSF jam02 l.63 'Round 5 [Nov 4, ppd to Nov 13,14 due to hurricane Michelle]': a rodada foi adiada e jogada em 13 ou 14/11 | "
     "SUGESTÃO: sem data, com 'data entre 13/11/2001 e 14/11/2001 (a página dá só o intervalo)' e a nota do adiamento; fonte: "
     "https://www.rsssf.org/tablesj/jam02.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py data_do_titulo() ('ppd to' / 'moved to' "
     "manda a data seguinte) ou coleta/jam-1/explicacoes.py (CORRIGE)",
     "https://www.rsssf.org/tablesj/jam02.html", "baixa", "coleta-concacaf"),
    ("CC6-N05", "cub-1; atg-1; ber-1; dma-1; lca-1", "C datas (jogo 'bt'/'lt' sem data perde a nota do intervalo)",
     "cub-1 2001/02, 2003; atg-1 2000/01, 2002/03; ber-1 2001/02; dma-1 2006/07; lca-1 2003/04", "",
     "pacote: jogos 'vitória sem placar' que perderam a data em 56be6d25 (cabeçalho com intervalo) e ficaram SEM o 'data entre ...': cub-1 6 "
     "(2001/02 Sancti Spíritus x Guantánamo e Isla de la Juventud x Villa Clara, 'Round 9 [Sep 29,30]'; 2003 4 jogos da 'Round 11 [Sep 6,7]'), "
     "atg-1 12, ber-1 1, dma-1 1, lca-1 1 (2003/04 GSYO x VSADC: obs só 'vitória do GSYO sem placar conhecido', embora o recado de 23/12 diga "
     "que a nota do intervalo foi mantida). Nos outros 2.205 jogos a nota está.",
     "RSSSF cuba02 l.128-136 'Round 9 [returns round 8] [Sep 29,30] ... Sancti Spíritus bt Guantánamo / Isla Juventud lt Villa Clara'; cuba03a "
     "l.114-122 | SUGESTÃO: obs 'vitória do X sem placar conhecido (a página diz só quem venceu); data entre 29/09/2001 e 30/09/2001 (a página "
     "dá só o intervalo)'; fonte: https://www.rsssf.org/tablesc/cuba02.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler() (a "
     "exceção da nota 'bt'/'lt' não leva o intervalo) e o _nota_jogo/gravar de cada importar.py (cub-1, atg-1, ber-1, dma-1, lca-1)",
     "https://www.rsssf.org/tablesc/cuba02.html", "baixa", "coleta-concacaf"),
    ("CC6-N06", "hai-1; sur-1", "G observação do jogo (rótulo 'decidido fora de campo' em decisão desfeita; regressão do texto)",
     "hai-1 2020/21 Ouverture; sur-1 1926", "Arcahaie; Violette; Ajax de Paramaribo; Transvaal de Paramaribo",
     "pacote: hai-1 2020/21 Ouverture, Final 2º jogo (10/01/2021) Arcahaie x Violette 'abd' com a obs 'decidido fora de campo; abandonado ou "
     "suspenso; não vale na tabela; ... awarded 0-3 on Jan 15 but that decision was revoked on Feb 6 and a replay ordered' (antes de 56be6d25 "
     "sem o rótulo), e o jogo de 24/02 perdeu a obs 'jogo repetido (o primeiro foi suspenso)'; sur-1 1926 Ajax x Transvaal 'n/p' 'decidido "
     "fora de campo; jogo anulado; annulled ...'. Placar e soma estão certos.",
     "RSSSF haiti2021 l.336-340: 'abandoned at 1-1 ...; awarded 0-3 on Jan 15 but that decision was revoked on Feb 6 and a replay ordered' / "
     "'Second Leg Replay [Feb 24 ...] Arcahaie 0-1 Violette'; suri26 l.54 'annulled' | SUGESTÃO: sem 'decidido fora de campo' quando a nota "
     "desfaz a decisão (revoked/annulled/overturned) e manter 'jogo repetido (o primeiro foi suspenso)' no replay; fonte: "
     "https://www.rsssf.org/tablesh/haiti2021.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py oficial() / _continuados() (rótulo do "
     "awd quando a nota juntada tem 'revoked')",
     "https://www.rsssf.org/tablesh/haiti2021.html", "baixa", "coleta-concacaf"),
]

CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
       "quem_corrige", "situacao"]

with open(os.path.join(SCRATCH, "reconf_CC6.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(RECONF)
with open(os.path.join(SCRATCH, "novos_CC6.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for n in NOVOS:
        w.writerow(list(n) + ["aberto"])
print(len(RECONF), len(NOVOS))
