"""RC5 AF1: grava SCRATCH/RC5/reconf_AF1.csv e SCRATCH/RC5/novos_AF1.csv.
A conferência foi feita com os scripts desta pasta (regressao.py, mesmo_dia.py, tm_datas.py, rodadas_fora_ordem.py,
autores_sumidos.py, autores_jogos.py) e à mão no pacote e nas páginas em cache.
Uso: python -I revisao/RC5/AF1/gravar_saidas.py"""
import csv
from pathlib import Path

S = Path(r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub"
         r"\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5")
B = "banco/site: falta recarga"

R = [
    ("ANG1-001", "corrigido",
     "pacote 1979: 1ª fase de 1979-12-08 a 1980-02-23 (jan-fev em 1980), semis 1980-03-02 e 03-09, jogo extra 1980-03-16, "
     "final 1º de Agosto 2-1 Nacional de Benguela em 1980-03-23; nenhum clube com 2 jogos no dia. Sobra: edicoes.csv 1979 "
     "segue com ano_fim 1979 (novo AF1-N05) e as semis de ida e a final com rodada 10; " + B),
    ("ANG1-002", "corrigido",
     "pacote: 2008 Petro do Huambo 0-2 1º de Agosto em 2008-06-30; 2022/23 Desp. da Lunda Sul 2-0 Sporting de Cabinda em "
     "2023-03-21; refeitos em 2010-05-03 (FC Cabinda x Sagrada Esperança), 2024-04-15 (Sporting de Cabinda x 1º de Agosto) "
     "e 2025-02-09 (Lunda Sul x Petro de Luanda), o abandonado fica na data dele; " + B),
    ("ANG1-003", "corrigido",
     "pacote: 'Desportivo da TAAG' saiu; ASA de Luanda vice de 1980 e 1981 e nos jogos de 1979-1991 (nomes_fonte "
     "'Desportivo da TAAG:1979-1991'); nenhum clube duplicado na temporada. D-66 c aplicada: sim; " + B),
    ("ANG1-004", "corrigido",
     "pacote: um clube só, Sporting de Luanda (Luanda/Luanda), nomes_fonte Diabos Verdes 1979-1980 e Leões de Luanda "
     "1981-1986; os cadastros antigos saíram. D-66 c aplicada: sim; " + B),
    ("ANG1-005", "corrigido",
     "pacote: Benfica do Huambo com nomes_fonte Estrela Vermelha 1979 e Mambroa (do Huambo) 1980-1988; cadastros antigos "
     "saíram. D-66 c aplicada: sim; " + B),
    ("ANG1-006", "nao-e-erro",
     "D-66 c parte 4 = B (Desportivo da Chela e Benfica do Lubango separados; as notas da RSSSF se contradizem); pacote "
     "igual, explicado no relatório. D-66 c aplicada: sim"),
    ("ANG1-007", "corrigido",
     "clubes.csv: Vitória AC Cuíto (Bié), Luta Cabinda, Diabos Negros Ndalatando (Cuanza Norte), 14 de Abril Luena "
     "(Moxico), Construção e Habitação Uíge; Diabos Verdes agora no Sporting de Luanda (Luanda); " + B),
    ("ANG1-008", "corrigido",
     "artilheiros.csv com 48 linhas (47 temporadas; 2002 Flávio e Loló, 16): 1979 Machado 18, 1980 Carlos Alves 29, 1999 "
     "Isaac 16, 2016 Dala 23, 2021/22 Azulão 21; fonte pt ou RSSSF em cada linha; " + B),
    ("ANG1-009", "nao-e-erro",
     "D-19 (regulamento da época) e a própria sugestão: sem o regulamento de 1994 fica a RSSSF (Progresso 3º pelo saldo, "
     "+8 x +4); pacote igual, explicação no relatório (documentacao/ang-1.md). D-19 aplicada: sim"),
    ("COD1-001", "corrigido",
     "pacote 2015/16 a 2017/18: grupos 'Est', 'Ouest', 'Centre-Sud' nos jogos e nas tabelas_publicadas (2015/16: 8, 10 e "
     "10 clubes); formato '3 grupos + fase final'; " + B),
    ("COD1-002", "corrigido",
     "pacote 1998: fases 'Eliminatórias' (ordem 1, 10 jogos) e 'Fase final' (12), sem 'Final'. Efeito: o vice passou de TP "
     "Mazembe a AS Vita Club, 2º da tabela da fase final (8 pts; zaire98), o que está certo; " + B),
    ("COD1-003", "corrigido",
     "pacote 2005/06: Eliminatórias (17), 1ª fase em grupos A, B, C e 4 (6 jogos cada), Fase final (30); tudo de 2006-01-08 "
     "a 2006-09-19; SC Cilu x DC Motema Pembe em 2006-03-26 e 2006-04-05; o SC Cilu x AS Dragons da Uniffac saiu; " + B),
    ("COD1-004", "corrigido",
     "pacote 2010: Primeira fase em 6 grupos regionais (Kinshasa, Matadi, Mbuji-Mayi, Lubumbashi, Goma, Kisangani), "
     "Segunda fase grupos A e B (12+12), Fase final (12); " + B),
    ("COD1-005", "corrigido",
     "pacote: 2006/07 AS Vita 0-1 DCMP em 2007-09-16; 2007/08 DCMP 3-2 Mazembe em 2008-09-27; 1972/73 final 1973-03-04 e "
     "03-18; 1984 Muungano 3-1 Zaire Bank 1984-09-09; 2001 Mazembe 0-0 Onatra 2001-10-11; 2004 Imana 0-1 Vita 2004-05-30; "
     "2008/09 semis 08-20/21/23/24, final 09-03 e 09-06. Outros cabeçalhos com texto em AF1-N07; " + B),
    ("COD1-007", "nao-e-erro",
     "3ª fonte: Wikipédia fr 'Championnat du Zaïre de football 1971' (final: FC Renaissance ligado a [[TV Tshipepele]], ida "
     "no Stade des Jeûnes, Kananga), com a RSSSF zaire71 ('Renaissance later renamed Tshipepele') e zairechamp ('FC "
     "Renaissance (Kananga)'); só a fr da copa diz Kisangani. Pacote: vice de 1971 Tshipepele, como deve"),
    ("COD1-009", "aberto",
     "artilheiros.csv agora tem 2003, 2006/07, 2007/08, 2013 e 2015/16 (fr onde se confere). Falta 2001, 2002, 2004, 2005, "
     "2008/09 a 2012 e 2014/15 da lista da fr (sem fonte citada; em 2004 e 2005 a RSSSF dá outro): não há decisão escrita "
     "para a fr sem fonte fora da D-61 (depende de confirmação do Guilherme); segue a linha 1988 'Mongwale 1 gol (contagem "
     "dos gols com autor)'. no ar: sim"),
    ("SDN1-001", "nao-e-erro",
     "D-28 A: 2026 fica com o Al-Hilal de Omdurman até o CAS decidir; pacote: campeão Al-Hilal, vice Al-Merreikh, nota do "
     "clássico de 10/06 (2-0 anulado, recurso ao CAS); a coleta conferiu em 10/12 e não há decisão do CAS. D-28 aplicada: sim"),
    ("SDN1-002", "corrigido",
     "pacote 1965: vice Al-Shati de Atbara (clube novo, Atbara), formato 'sem jogos (só o campeão e o vice)'; " + B),
    ("SDN1-003", "corrigido",
     "competicao.json abre com o aviso da contagem local (anos 1960-1970 e 1988; D-44); campeões da RSSSF mantidos; a nota "
     "própria de 1988 (as Wikipédias dão o Al-Mawrada) só está no relatório (explicacoes.py), não na observação da edição. "
     "D-44 aplicada: sim (parcial na nota de 1988); " + B),
    ("SDN1-004", "corrigido",
     "pacote: 2000 com 63 jogos de 2001-01 a 2001-03 (rodada 1 em 2000-10-25); 2020/21 clássico Al-Merreikh 1-2 Al-Hilal em "
     "2021-09-26, nada em 2020-09; 2025: o '[Jul 13, in Berber]' é da rodada 4 e o Al-Hilal 0-0 Al-Ahli de Wad Medani é da "
     "rodada 3, '[Jul 10, in Ad-Damar]' (soed2025): 2025-07-10 está certo. Sobra 2019/20 (AF1-N04, igual em 03/12); " + B),
    ("SDN1-005", "corrigido",
     "pacote 2009: 1-1 e 3-2 da RSSSF mantidos, com a observação 'a Wikipédia en (e o ogol) dá 1-0' / '3-0' nos dois jogos; "
     + B),
    ("SDN1-006", "corrigido",
     "pacote: 1962 a 1991 'Campeonato Sudanês (Shield)' (27 edições), 1992 em diante 'Sudan Premier League'; nada em "
     "francês; " + B),
    ("EGY1-001", "aberto",
     "corrigido em 15 das 16 edições (fora da janela 0; transfermarkt 2015/16 303/306, 2020/21 303/306, 2024/25 153/153 "
     "datas iguais; os 29/02 agora em 2016 e 2024). Falta 2019/20: o acerto de ano levou as rodadas 24 a 34 e adiados das "
     "18-20 (103 jogos) para set-out/2019; o tm dá 2020 (91 casados só com o ano diferente; ex. Aswan x Zamalek r28 "
     "tm 2020-09-18, pacote 2019-09-18) e 16 clubes ficam com 2 jogos no mesmo dia (AF1-N01). no ar: sim"),
    ("EGY1-002", "corrigido",
     "pacote 1977/78: 13º Factory 36 26 3-9-14 12-26 15 rebaixado (RSSSF egy78), 14º Belbeis 9 rebaixado; a mesma regra "
     "pôs o Factory 36 na tabela de 1975/76 (23 -> 24 clubes); " + B),
    ("EGY1-003", "corrigido",
     "pacote 1993/94: 13º El-Merreikh de Port Said 26 3-14-9 19-28 20 rebaixado, 14º El-Mansoura 18 rebaixado (3-14-9 "
     "fecha com os jogos e os 2 pontos por vitória; a fr dá 2-14-10, mesma posição); " + B),
    ("EGY1-005", "corrigido",
     "artilheiros.csv com 2 linhas em 1948/49 (Ad-Diba e El-Sayed El-Dhizui, 15), 1976/77 (Ali Khalil e Hassan Shehata, 17), "
     "1993/94 (El-Kass e Bashir Abdel Samad, 15), 1994/95 (El-Sawy e Ahmed Sary, 10), 2008/09 e 2010/11; " + B),
    ("EGY1-007", "corrigido",
     "pacote 2013/14 Zamalek 0-2 Haras El-Hodoud (W.O., 2014-01-19): gols_texto vazio, nota na observação (o mesmo tipo de "
     "lixo segue no gols_texto de outras ligas: AF1-N09); " + B),
    ("EGY1-008", "aberto",
     "2010/11: os 8 jogos corrigidos pela matriz da en (tm 240/240 placares iguais); 2015/16: o tm também tem o Al-Ahly em "
     "casa 2 vezes contra o Makkasa (não é erro). Falta 2000/01: Al-Mokawloon 1-0 El-Qanah (2000-09-15), Al-Ittihad 1-0 "
     "Sohag e Al-Masry 1-0 Dina Farms (2000-09-28) com o mando repetido; tm e ogol (data/coleta/egy-1/ogol/37342.json: 'El "
     "Qanah 0-1 El Mokawloon' 15/09, 'Dina Farms 0-1 Al-Masry' 27/09) dão o mando invertido. no ar: sim"),
    ("ALG1-001", "corrigido",
     "pacote 2019/20: vice MC Alger; ordem pela média: CR Belouizdad 40/21, MC Alger 37/21, ES Sétif 37/22, JS Kabylie "
     "36/22; observação da média; " + B),
    ("ALG1-002", "corrigido", "pacote 1999/00: vice MO Constantine (38, 2º), MC Oran 3º (38); " + B),
    ("ALG1-003", "corrigido",
     "pacote: 1974/75 e 1975/76 com 240 jogos (+8 cada), os 16 da fr sem data, fonte 'Wikipédia fr', aviso no formato ('8 "
     "jogos da Wikipédia fr...'), ex. CR Belouizdad 8-2 USM Sétif, ES Sétif 1-0 MC Alger. D-61 aplicada: sim (B); " + B),
    ("ALG1-004", "corrigido",
     "pacote: alg 1967/68 Hamra Annaba 7º (43); alg 1981/82 USM Alger 12º (58, depois dos empatados); tun 1990/91 CS "
     "Hammam-Lif 7º (60) acima do JS Kairouan (59); regra comum reposiciona_pelos_pontos; " + B),
    ("ALG1-005", "corrigido",
     "pacote: 1963/64 os 7 jogos de 'Nov 31' sem data, com o motivo na observação; 2010/11 ES Sétif x MC Alger em 2010-12-31 "
     "(ogol); 1965/66 rodadas 4 e 5 sem data, motivo na observação; " + B),
    ("TUN1-001", "aberto",
     "corrigido em 2001/02, 2007/08, 2011/12, 2012/13, 2018/19, 2020/21, 2022/23 e 2024/25 (fora da janela 0; tm 2024/25 "
     "208/210 e 2020/21 154/156 datas iguais). Falta 2010/11: rodadas 24-26 (21 jogos) em 2010-07 (tm 2011-07-03/06/10); e "
     "2019/20: rodadas 18-26 em ago-set/2019, tm e tun2020 dão ago-set/2020 (54 casados só com o ano diferente) (AF1-N02). "
     "no ar: sim"),
    ("TUN1-002", "aberto",
     "entraram 1962/63 (132 jogos da fr, sem data, aviso no formato; Avenir Musulman = AS Marsa pela D-29 a) e 1986/87 (98 "
     "da tun87, rodadas 13-26; a 26 com ano errado, AF1-N02). Falta 1981/82, 1983/84 a 1985/86 e as rodadas 1-12 de 1986/87: "
     "a coleta diz 'leitura estrita da D-61, combinada com o Guilherme' (a fr cita páginas da RSSSF que dão 404), mas não há "
     "registro em decisoes-guilherme.md (a D-61 C diz 'onde a fr cita fonte'): depende de confirmação do Guilherme; 1955/56 e "
     "1956/57 (sem fonte) ficam de fora pela D-61 C. D-61 aplicada: parcial. no ar: sim"),
    ("TUN1-003", "corrigido",
     "pacote: tun 2007/08 refeitos CS Hammam-Lif x CA Bizertin e AS Marsa x EGS Gafsa em 2007-10-17, Espérance x Stade "
     "Gabésien em 2007-10-24, Béja x Jendouba sem a nota; mar 1999/00 AS Salé 2-3 Raja em 2000-04-12; alg 2004/05 CS "
     "Constantine 0-1 MC Oran em 2005-05-12; " + B),
]

N = [
    ("AF1-N01", "egy-1", "C datas (ano errado; regressão do acerto de ano)", "2019/20",
     "vários (ENPPI, Ismaily, Pyramids, Al-Ahly...)",
     "pacote: rodadas 24 a 34 (99 jogos) e 4 adiados das rodadas 18-20 em set-out/2019 (ex. Aswan x Zamalek r28 2019-09-18; "
     "Haras El-Hodoud 1-2 Al-Masry r18 2019-09-14), antes da rodada 1 (2019-09-21); 16 clubes com 2 jogos no mesmo dia (ex. "
     "2019-09-21 ENPPI: Pyramids 4-0 ENPPI r1 e ENPPI 1-0 Ismaily r28). Em 03/12 estavam em 2021 (também errado)",
     "transfermarkt EGY1 saison 2019 (cache em data/cache/revisao/RC5/AF1/tm_EGY1_2019.html): 91 jogos casados com só o ano "
     "diferente, todos em 2020 (Aswan x Zamalek 2020-09-18); a liga parou em março/2020 (Covid) e voltou em agosto/2020 | "
     "SUGESTÃO: os jogos depois da parada em ago-out/2020; a temporada dura mais de 12 meses, então o acerto pelo mês não "
     "basta: usar a ordem das rodadas (rodada depois da parada não volta para antes da rodada 1) ou a data do ogol; fonte: "
     "https://www.transfermarkt.com/egyptian-premier-league/gesamtspielplan/wettbewerb/EGY1/saison_id/2019 ; mexer em: "
     "coleta/comum-africa/rsssf_africa.py acerta_anos() (temporada com mais de 12 meses)",
     "https://www.transfermarkt.com/egyptian-premier-league/gesamtspielplan/wettbewerb/EGY1/saison_id/2019",
     "media", "coleta-africa", "aberto"),
    ("AF1-N02", "tun-1", "C datas (ano errado; regressão do acerto de ano)", "2010/11; 2019/20; 1986/87", "vários",
     "pacote: 2010/11 rodadas 24-26 (21 jogos) em 2010-07-03/06/10, antes da rodada 1 (2010-07-23); 2019/20 rodadas 18-26 "
     "(63 jogos) em ago-set/2019 (ex. Stade Tunisien 0-1 JS Kairouan r18 2019-08-08; CS Sfaxien com 2 jogos em 2019-08-25); "
     "1986/87 rodada 26 (7 jogos, dados novos da tun87) em 1986-07-04. Em 03/12 2010/11 e 2019/20 estavam um ano depois "
     "(2012 e 2021)",
     "tm TUN1 2010: 'CA Bizertin x CS Hammam-Lif 2011-07-03' (21 casados só com o ano diferente); tm TUN1 2019 e RSSSF "
     "tun2020 (rodada 18 '[Aug 8]' depois da parada da Covid): 54 casados em 2020; RSSSF tun87 'Round 26: 04/07/87' | "
     "SUGESTÃO: 2010/11 r24-26 em 2011-07; 2019/20 r17 em diante em 2020; 1986/87 r26 em 1987-07-04; fonte: "
     "https://www.transfermarkt.com/ligue-professionnelle-1/gesamtspielplan/wettbewerb/TUN1/saison_id/2019 ; "
     "https://www.rsssf.org/tablest/tun87.html ; mexer em: coleta/comum-africa/rsssf_africa.py acerta_anos() (temporada com "
     "12 meses ou mais; data com o ano escrito na página não muda)",
     "https://www.transfermarkt.com/ligue-professionnelle-1/gesamtspielplan/wettbewerb/TUN1/saison_id/2019",
     "media", "coleta-africa", "aberto"),
    ("AF1-N03", "alg-1", "C datas (ano errado em temporada que terminou depois de setembro)", "1990/91; 1991/92; 1992/93",
     "vários",
     "pacote: 1990/91 rodadas 28-30 (24 jogos) de 1990-09-18 a 1990-10-01 (rodada 1 em 1990-08-30); 1991/92 rodada 30 (8 "
     "jogos) em 1991-10-12 (rodada 1 em 1991-10-24; as 26-29 já estão em 1992-09); 1992/93 rodadas 28-30 (24 jogos) de "
     "1992-10-11 a 10-21 (rodada 1 em 1992-10-26; as 25-27 já em 1993-09). Em 03/12 1990/91 era igual e 1991/92 e 1992/93 "
     "tinham mais rodadas erradas",
     "RSSSF alg91: 'championship was suspended in May 1991 and restarted in september' (Round 28 [Sep 18], 29 [Sep 21], 30 "
     "[Oct 1]); alg92: Round 30 [Oct 12] depois da 29 [Sep 26]; alg93: Round 28 [Oct 11], 29 [Oct 14], 30 [Oct 21] depois da "
     "27 [Sep 13] | SUGESTÃO: 1990/91 r28-30 em 1991; 1991/92 r30 em 1992-10-12; 1992/93 r28-30 em 1993-10; fonte: "
     "https://www.rsssf.org/tablesa/alg91.html ; https://www.rsssf.org/tablesa/alg92.html ; "
     "https://www.rsssf.org/tablesa/alg93.html ; mexer em: coleta/comum-africa/rsssf_africa.py acerta_anos() (rodada mais "
     "adiantada não volta para antes da rodada 1)",
     "https://www.rsssf.org/tablesa/alg91.html", "media", "coleta-africa", "aberto"),
    ("AF1-N04", "sdn-1", "C datas (ano errado; temporada com parada da Covid)", "2019/20", "vários",
     "pacote: rodadas 27-34 e adiados das 23-26 (cerca de 69 jogos) em set-out/2019, com a rodada 1 em ago/2019; 21 casos de "
     "clube com 2 jogos no mesmo dia (ex. 2019-09-28 Al-Merreikh 4-0 Al-Ahli de Cartum r4 e Al-Ahli de Cartum 2-2 "
     "Al-Merreikh r29); Al-Hilal de Al-Fasher 0-0 Al-Hilal de Omdurman (r9) em 2019-10-18 com a página dizendo '[Oct 18, "
     "2020]'. Igual em 03/12 (não é regressão; o acerto de ano do SDN1-004 não pegou)",
     "RSSSF soed2020: 'NB: ... postponed match round 9, which was eventually drawn 0-0 on Oct 18, 2020'; Round 27 [Sep 16], "
     "28 [Sep 19], 29 [Sep 28], 32 [Oct 6], 33 [Oct 16] depois da parada da Covid; '1/8 Finals [cancelled due to Covid-19 "
     "pandemic]' | SUGESTÃO: os jogos depois da parada (rodadas 27-34 e adiados) em 2020; o jogo de '[Oct 18, 2020]' em "
     "2020-10-18; fonte: https://www.rsssf.org/tabless/soed2020.html ; mexer em: coleta/comum-africa/rsssf_africa.py "
     "acerta_anos() (respeitar o ano escrito no cabeçalho; temporada com mais de 12 meses)",
     "https://www.rsssf.org/tabless/soed2020.html", "media", "coleta-africa", "aberto"),
    ("AF1-N05", "ang-1; sdn-1", "F anos da edição", "ang-1 1979; sdn-1 2000", "—",
     "pacote: edicoes.csv ang-1 1979 com ano_inicio 1979 e ano_fim 1979, mas 78 jogos de 1980-01-05 a 1980-03-23; sdn-1 "
     "2000 com ano_fim 2000 e 55 jogos de 2001-01-12 a 2001-03-29 (depois do acerto de ano do ANG1-001 e do SDN1-004)",
     "RSSSF ango79 'Started on Dec 8 1979. Ended on Mar 23 1980'; soed00 (rodadas 8 em diante em jan-mar do ano seguinte) "
     "| SUGESTÃO: ano_fim 1980 (Angola 1979) e 2001 (Sudão 2000), a temporada continua '1979' e '2000' (como pedia o "
     "ANG1-001); fonte: https://www.rsssf.org/tablesa/ango79.html ; mexer em: coleta/ang-1/edicoes.py e "
     "coleta/sdn-1/edicoes.py (ano_fim)",
     "https://www.rsssf.org/tablesa/ango79.html", "baixa", "coleta-africa", "aberto"),
    ("AF1-N06", "ang-1", "B classificação / rebaixamento (linha da tabela não lida)", "2007",
     "Atlético do Namibe; Juventude do Moxico",
     "pacote: 13º Juventude do Moxico (6 pts, rebaixado), 14º Atlético do Namibe 26 4-4-18 20-41 16 pts, 'calculada (fora "
     "das tabelas publicadas)', SEM rebaixamento (pontos fora de ordem). Igual em 03/12",
     "RSSSF ango07: '13. Atlético Namibe 25 4 4 18 20-41 16 Relegated' e '14. Juventude Moxico 26 0 6 20 8-53 6 Relegated' "
     "(a linha do Namibe tem J 25 e V+E+D 26 e não é lida; mesmo defeito do EGY1-002/003) | SUGESTÃO: 13º Atlético do "
     "Namibe rebaixado, 14º Juventude do Moxico; fonte: https://www.rsssf.org/tablesa/ango07.html ; mexer em: "
     "coleta/ang-1/explicacoes.py CONSERTA_TEXTO (J da linha do Namibe) ou o leitor comum de tabela (linha com V+E+D "
     "diferente de J)",
     "https://www.rsssf.org/tablesa/ango07.html", "media", "coleta-africa", "aberto"),
    ("AF1-N07", "cod-1", "C datas (cabeçalho com texto lido ao pé da letra)", "2001; 2002; 2003",
     "TP Mazembe; FC Saint-Eloi Lupopo; US Bankin; TS Malekesa",
     "pacote: 2001 final FC Saint-Eloi Lupopo 0-0 TP Mazembe e TP Mazembe 3-1 Lupopo os dois em 2001-10-28 (rodada 6); 2002 "
     "TP Mazembe 0-1 Lupopo em 2002-07-14 (cabeçalho '[played before Jul 14]'); 2003 US Bankin 2-2 TS Malekesa em 2003-07-24 "
     "(cabeçalho '[Jul 24 - moved forward to a date before Jul 22]'). Em 03/12 as três datas também estavam erradas "
     "(2001-10-14, 2002-07-10, 2003-07-13)",
     "RSSSF zaire01 'First Leg [Oct 28]' e 'Second Leg (Replay?) [Lubumbashi, Oct 30]'; zaire02 '[played before Jul 14]'; "
     "zaire03 '[Jul 24 - moved forward to a date before Jul 22]' | SUGESTÃO: 2ª mão da final de 2001 em 2001-10-30 (sem "
     "rodada); os outros dois sem data, com o texto na observação; fonte: https://www.rsssf.org/tablesz/zaire01.html ; mexer "
     "em: coleta/comum-africa/rsssf_africa.py rotulo_com_data() e data_com_texto() (rótulo com parênteses antes do "
     "colchete; 'played before' e 'moved forward' não são a data do jogo)",
     "https://www.rsssf.org/tablesz/zaire01.html", "baixa", "coleta-africa", "aberto"),
    ("AF1-N08", "egy-1; cod-1", "D autores (nome com a aspa final cortada; regressão)",
     "egy-1 2003/04 a 2010/11; cod-1 2006/07 e 2007/08", "vários",
     "pacote gols.csv: 34 gols no egy-1 e 11 no cod-1 com a aspa final cortada: 'Mohamed Abdel Rahman \"Henkesh' (x4), "
     "'Mahmoud Abdel Razek \"Shikabala' (x3), 'Ahmed Salah \"Hamada Shannah' (x3), 'Patou\" Kabangu Mulota' (x7), "
     "'Ghislain Mvete Luyeye \"King' (x3). Em 03/12 os nomes estavam certos ('...\"Henkesh\"', '\"Patou\" Kabangu Mulota')",
     "pacote de 03/12 (git show fd10782e:data/coleta/egy-1/pacote/gols.csv) e as páginas da RSSSF (apelido entre aspas) | "
     "SUGESTÃO: não cortar a aspa que fecha o apelido (só pontuação solta no fim, sem par); fonte: "
     "https://www.rsssf.org/tablese/egy04.html ; mexer em: coleta/egy-1/autores.py e coleta/cod-1/autores.py "
     "_limpa_jogador() (e as cópias nas outras ligas); lista em revisao/RC5/AF1/autores_jogos.txt",
     "https://www.rsssf.org/tablese/egy04.html", "media", "coleta-africa", "aberto"),
    ("AF1-N09", "alg-1; ang-1; cod-1; tun-1", "D autores (autores válidos perdidos e lixo novo; regressão)",
     "alg-1 1997/98 a 2005/06; ang-1 2005; cod-1 2005/06 e 2007/08; tun-1 2010/11", "vários",
     "pacote gols.csv: jogos que tinham autores em 03/12 e ficaram sem nenhum: alg-1 MC Oran 0-3 OMR El Annasser "
     "(2005-01-13; saíram Djelloul Ouhala e Nabil Hemani), USM Annaba 4-1 CS Constantine (2006-02-02; Athmani x2, Bensaid, "
     "Ali Boudar), GC Mascara 1-2 MC Alger (2004-08-20), RC Kouba 3-3 CA Bordj Bou Arréridj (6 autores); ang-1 2005 "
     "Académica do Lobito 2-1 Interclube (Botale, Miloy), Desp. da Huíla 3-0 Sporting de Cabinda (António), Interclube 0-2 "
     "ASA (Love); cod-1 AC Mbilingos 1-6 TP Mazembe (2006-03-03; Mbokani x2, Ilunga Mukadi x3, Ghislain Mvete), AS Maniema "
     "Union 1-2 TP Mazembe (2008-05-25). Lixo novo como jogador: 'result stood' (alg-1 2001/02 USM Alger x USM Annaba; tun-1 "
     "2010/11 Olympique Béja x AS Marsa) e 'revoked' (alg-1 2002/03 CA Batna x RC Kouba). gols_texto ainda com texto de "
     "nota em 17 jogos do cod-1, 5 do tun-1, 3 do alg-1 e 1 do ang-1 (ex. cod-1 2003 SC Cilu x Lupopo 'Mampuya 84pen; "
     "Patrice Mungunu 56] match, Lupopo players attacked referee')",
     "pacote de 03/12 (fd10782e) e as linhas da RSSSF (ex. alg05: 'Djelloul Ouhala 25, Nabil Hemani 45, 57]  result "
     "stood') | SUGESTÃO: limpar só o pedaço com lixo e manter os autores válidos (Nabil Hemani 45 e 57); não gravar "
     "'result stood'/'revoked' como jogador; gols_texto sem o texto da nota (como no EGY1-007); fonte: "
     "https://www.rsssf.org/tablesa/alg05.html ; mexer em: coleta/<slug>/autores.py _limpa_jogador() e o corte do "
     "gols_texto; lista em revisao/RC5/AF1/autores_jogos.txt e autores_sumidos.txt",
     "https://www.rsssf.org/tablesa/alg05.html", "baixa", "coleta-africa", "aberto"),
]


def main():
    ids = [r["id"] for r in csv.DictReader(open(S / "abertos_AF1.csv", encoding="utf-8"))]
    meus = [r[0] for r in R]
    assert sorted(ids) == sorted(meus) and len(set(meus)) == len(meus), set(ids) ^ set(meus)
    ordem = {i: n for n, i in enumerate(ids)}
    with open(S / "reconf_AF1.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "situacao_nova", "nota"])
        w.writerows(sorted(R, key=lambda r: ordem[r[0]]))
    with open(S / "novos_AF1.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                    "gravidade", "quem_corrige", "situacao"])
        w.writerows(N)
    print(len(R), "reconf;", len(N), "novos")


if __name__ == "__main__":
    main()
