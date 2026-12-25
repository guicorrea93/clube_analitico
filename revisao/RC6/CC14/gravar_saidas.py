"""RC6/CC14: grava SCRATCH/RC6/reconf_CC14.csv e SCRATCH/RC6/novos_CC14.csv (reconferência CONCACAF de 25/12/2026).
Uso: python revisao/RC6/CC14/gravar_saidas.py"""
import csv, os

SCRATCH = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
FR = "banco/site: falta recarga"

RECONF = [
    ("CUB1-013", "corrigido",
     "pacote: artilheiros.csv 11 -> 47 linhas; a cubatops (copiada em data/coleta/cub-1/rsssf/cubatops.html) entrou onde confere com a "
     "Wikipédia es: 1941 Tuñas 28, 1944 Vinyets 12, 1975-1977 Núñez 9/11/13, 1979 os 4 com 7, 1981 A. Pérez 8, 1983-1987, 1992-1998, "
     "2005/06 Tielves 11, 2008/09 Celada e Montero 16, 2012 Linares 12, 2013 Márquez 16, 2015 e 2016 Sander 15/16, mais as 10 de duas "
     "fontes (2006 Zuaznabar 15, 2009/10 Sander 29...); os 5 anos a mais que a coleta pôs (seção 4 do recado) conferem com cubatops e es "
     "(es rotula pelo ano de início, mesmo campeão): 1978/79 Urbano Ankle 14, 1988/89 R. García e F. Pérez 6, 1989/90 Depestre 7, "
     "1990/91 Kindelán e W. Sánchez 5, 1991/92 R. García 5; ficam fora 2007/08 (21 x 22) e 1980 (cubatops só Delgado 9, es Delgado e "
     "Núñez 9); D-75 aplicada: sim; " + FR),
    ("LCA1-001", "corrigido",
     "pacote: 2016 Ciceron Seagulls e Rovers United no fim da classificação (posicao 4 e 5, depois dos 3 com posição), sem números, "
     "situacao rebaixado, nota 'posição desconhecida; a página dá como rebaixado', em ordem alfabética (fixa); observação da edição com o "
     "'Relegated:' da stlucia2016; 2010 segue certo (5º-8º pela tabela de 23/08, Roots Alley Ballers e GSYO rebaixados); D-134 aplicada: "
     "sim no pacote (a posição 4/5 é só a ordem, porque posicao é NOT NULL: o painel precisa tratá-las como sem posição, CC14-N01); " + FR),
    ("LCA1-007", "aberto",
     "pacote igual: os 8 'bt/lt' (2000: 3; 2003/04: 2; 2011: 3) seguem resultado_especial 'wo' com a observação 'vitória do X sem placar "
     "conhecido'; o motivo da coleta ('falta o código do agente 1') não é mais verdadeiro: 'vit_m'/'vit_v' existe no painel desde 24/12 "
     "(gerar_dashboard_v2.py SEM_PLACAR/jogoSP; docs/revisao/pedidos-painel.md, eec35fa2, 24/12 18:32: 'LCA1-007 e VIN1-009 já podem usar "
     "o código') e a coleta NÃO usou (nenhum vit_m/vit_v em coleta/comum-concacaf, lca-1 ou vin-1); falta trocar 'wo' por vit_m/vit_v "
     "(vencedor mandante/visitante) nos bt/lt; no ar: não"),
    ("ATG1-003", "corrigido",
     "pacote: a dúvida da D-138 b está na observação da edição 1974/75 ('o Aston Villa da tabela fica no mesmo clube ... com dúvida: a "
     "Wikipédia en dá o clube como fundado em 1968...'), na linha do Aston Villa (Antígua) da classificação de 1974/75 (4º) e na coluna "
     "nova observacao do clubes.csv (o carregar_pacotes.py já lê clubes.observacao); D-138 aplicada: sim; " + FR),
    ("ATG1-010", "corrigido",
     "pacote: 1983 vice Empire, 1984/85 3º Tryum, 1985/86 Tryum 9º rebaixado (como antes) e agora 1983/84 Empire e 1994/95 Tryum no fim, "
     "sem números, situacao rebaixado (não vice; edicoes.vice vazio), nota 'posição desconhecida; rebaixado: antigchamp [*5]' / "
     "'antig95'; as duas ficam com posicao 2 por ser a única depois do campeão (o painel mostra '2º' na tabela e na trajetória: CC14-N01); "
     "D-134/D-38 aplicada: sim no pacote; " + FR),
    ("VIN1-009", "aberto",
     "pacote igual: os 9 'bt/lt' de 2018/19 seguem 'wo' com a observação (o de 19/01/2014 tem placar 0-3); como no LCA1-007, o código "
     "vit_m/vit_v já existe no painel desde 24/12 e a coleta não o usou: o motivo do recado ('falta o código do agente 1') não vale mais; "
     "falta gravar vit_m/vit_v; no ar: não"),
    ("VIN1-014", "corrigido",
     "ficha coleta/comum-concacaf/documentacao/vin-1.md: seção 3 diz 'lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a "
     "edição diz...)', 'No banco: sim', e as 9 edições de jogos incompletos estão listadas à parte ('Edições só com parte dos jogos (9): "
     "1998/99 ... 2018/19'); o 'menos jogos que o esperado: nenhuma' passa a ser só das edições completas; docstring de outras_fontes.py "
     "já era de São Vicente; " + FR),
    ("RC5-153", "corrigido",
     "pacote atg-1: os 12 'bt/lt' de 2000/01 (rodadas 9, 10, 13, 17 e 22) e de 2002/03 (07-08/12 e 14-15/12) sem data, com 'vitória do X "
     "sem placar conhecido ...; data entre dd/mm/aaaa e dd/mm/aaaa (a página dá só o intervalo)'; Empire 0-3 Lion Hill Spliff (awd) com a "
     "nota inteira e a de intervalo no fim ('...award apparently later revoked; data entre 17/02/2001 e 18/02/2001'); também cub-1 2001/02 "
     "e 2003, lca-1 2003/04 e dom-1 2005 (fora do id: os 2 jogos da pur-1 2005 citados no texto do id seguem sem data e sem nota, "
     "CC14-N06); " + FR),
    ("RC5-154", "corrigido",
     "pacote vin-1: edicoes 2003/04 num_clubes 2 -> 28 (NUM_CLUBES, Searchlight 30/04 e 07/05/2004, D-143), observação '28 clubes: ...; o "
     "pacote tem só a final'; " + FR),
    ("RC5-155", "corrigido",
     "pacote dom-1: Moca FC com nomes_fonte 'ogol:Moca FC:2015-2026|rsssf:Moca:2007-2014|rsssf:Moca FC:2015-2025' (saiu o 'ogol:Don "
     "Bosco:2023-2026'); nenhum clube tem 'ogol:Don Bosco'; data/escudos/ogol_auto.json: escudo do Moca FC é o da página 36927 (o dele); "
     + FR),
    ("RC5-156", "corrigido",
     "pacote dom-1 2005: as semifinais Don Bosco Jarabacoa x Sporting e Bayaguana x La Romana sem data, com 'vitória do X sem placar "
     "conhecido ...; data entre 10/12/2005 e 11/12/2005 (a página dá só o intervalo)'; quartas, 3º lugar e final com as suas notas; o "
     "código comum guarda o intervalo em Jogo.intervalo; " + FR),
    ("RC5-157", "corrigido",
     "pacote sur-1: 1971 Robinhood, Transvaal, Voorwaarts (3º), Coronie Boys (4º, 'posição desconhecida'), Tuna (5º) e os outros na ordem "
     "da tabela de 01/04; 3º sem números com fonte 'RSSSF (suriAA, Top Final Table)': Leo Victor em 1964, 1965, 1968 e 1980/81, "
     "Voorwaarts em 1981/82; os rebaixados sem posição vêm depois; " + FR),
    ("RC5-158", "corrigido",
     "pacote mex-1 1919/20: a 1ª rodada (Club México x España de Veracruz) e os 5 jogos do Tigres (2 de campo e os 3 'awd ... annulled') "
     "viraram n/p, fora da soma; classificação = Final table: Pachuca 5 3-2-0 7-2 8, Germania 5 7, Club México 5 2-2-1 4-3 6, Asturias "
     "5, América 3, Dep. Español 1; Tigres (1918) e España de Veracruz no fim sem números, com o motivo ('ejected'/'withdrew'); campeão e "
     "vice iguais; " + FR),
    ("RC5-159", "aberto",
     "feito em crc-1 1997/98 (6 jogos: 'data entre 28/02/1998 e 01/03/1998'), hon-1 1996/97 (31/08 a 05/09) e 1999 (30/01-03/02 e "
     "31/03-07/04), gua-1 1996/97 e 1997/98, slv-1 1997/98 (9), tri-1 1999 (4), blz-1 2000/01 (9) e cay-1 1970/71 e 1991/92 (3), todos "
     "sem data e com a nota; falta blz-1 2002/03 'Round 11 [Nov 30, Dec 1: inferred]' (belize03 l.154): os 4 jogos (Nizhee Corozal x "
     "Sagitún, Griga United x Belmopan Bandits, Verdes x San Pedro Sea Hawks, Kulture Yabra x Juventus) seguem com 30/11/2002 (o ':' "
     "antes de 'inferred' escapa da regra; script revisao/RC6/CC14/reverso_datas.py); no ar: não (blz-1 fora do site)"),
    ("RC5-160", "corrigido",
     "pacote jam-1 2001/02: os 5 jogos da rodada 5 sem data, com 'data entre 13/11/2001 e 14/11/2001 (a página dá só o intervalo); rodada "
     "adiada de 04/11/2001 por causa do furacão Michelle' (código comum 'ppd to' + CORRIGE jam02:64-68); só esses 5 mudaram pela "
     "regra; " + FR),
    ("RC5-161", "corrigido",
     "pacote: hai-1 2020/21 Ouverture final 2º jogo (10/01/2021) Arcahaie x Violette só 'abd' ('abandonado ou suspenso; não vale na "
     "tabela; ... revoked on Feb 6 and a replay ordered'), sem 'decidido fora de campo'; o replay de 24/02 com 'jogo repetido (o "
     "primeiro, de 10/01, foi abandonado com 1-1; o 0-3 dado ao Violette foi revogado)'; sur-1 1926 Ajax x Transvaal n/p 'jogo anulado; "
     "annulled; awarded 5-0, Transvaal dns'; feito por CORRIGE nas ligas, não no oficial() comum: o mesmo rótulo segue em 3 jogos da "
     "hai-1 e 2 da atg-1 (CC14-N09); " + FR),
]

NOVOS_CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
             "quem_corrige", "situacao"]
NOVOS = [
    ("CC14-N01", "sur-1", "B rebaixado sem posição tratado como posição (pódio/trajetória)",
     "sur-1 1953, 1979/80, 1982/83, 1983/84, 1984, 1985/86, 1986, 1987/88, 1988; atg-1 1983/84, 1994/95",
     "Xerxes de Paramaribo; Indramaju; Boxel; Paraguay; Producers; Jai Hind; Santos de Nickerie; Empire; Tryum",
     "pacote: o rebaixado que a página dá fora da classificação parcial entra no fim, sem números, com nota 'posição desconhecida', mas "
     "com posicao = última + 1 (NOT NULL). Nas 9 edições da sur-1 só com campeão e vice ele fica com posicao 3 (1953 Xerxes, 1979/80 "
     "Indramaju, 1982/83 Boxel, 1983/84 Paraguay, 1984 Producers, 1985/86 Jai Hind, 1986 Producers, 1987/88 Santos de Nickerie, 1988 Jai "
     "Hind); na atg-1 1983/84 Empire e 1994/95 Tryum com posicao 2. O mesmo nas ligas novas: nca-1 1988 Xilotepelt (3), skn-1 1999 "
     "St. Peter's (3) e 2001/02 Blackburns (3), dma-1 1986 e 2007/08, grn-1 2002, guf-1 2001/02 (2)",
     "D-38 (11/12) e D-134 A: quem está fora da classificação vai para a lista embaixo ('Jogaram nesta edição, fora da classificação "
     "final'), e lanterna e destaques não o pegam. Hoje o gerar_dashboard_v2.py usa a posição como verdade: campeoes() dá "
     "'terceiro' = posição 3 quando há vice (o Xerxes ganha bronze no Pódio por clube e na Corrida dos terceiros), mostrar() põe tp[2] no "
     "degrau 3 e a tabela mostra '3º'/'2º' com traços; a trajetória da posição final mostra o Empire 2º em 1983/84, rebaixado | SUGESTÃO: "
     "na carga ou no painel, tratar linha sem números com 'posição desconhecida' como sem posição (posição NULL -> lista D-38, fora do "
     "pódio, da trajetória e da lanterna), ou campeoes()/tp ignorarem essas linhas; fonte: RSSSF suri53 l.71 'Relegated: Xerxes', suri88 "
     "l.76 'Relegated: Jai Hind, P.V.V.', antigchamp [*5]; mexer em: futebol/carregar_pacotes.py (classificacao_final) ou "
     "gerar_dashboard_v2.py (campeoes(), mostrar(): tp e o pódio); no ar: não (sur-1 está no site, mas sem recarga desde cfdf9236: "
     "aparece na próxima)",
     "https://www.rsssf.org/tabless/suri53.html ; https://www.rsssf.org/tabless/suri88.html ; https://www.rsssf.org/tablesa/antigchamp.html",
     "media", "banco-painel", "aberto"),
    ("CC14-N02", "sur-1", "C jogo de outra competição (regressão do drw)", "1991/92", "Robinhood; Santos de Nickerie",
     "pacote: jogo novo '1991/92 Fase única 09/02/1992 Robinhood x Santos de Nickerie emp' ('empate sem placar conhecido (a página diz "
     "só drw); 7-8 pen') e edicoes 1991/92 num_clubes 10 -> 11 (o Santos conta como participante); não estava em 78959d9d",
     "RSSSF suri91 l.32-39: 'Promoted: Boxel, Santos' e, depois da tabela da liga, '<b>Cup Tournament 1992</b> / Known result [Feb 9, "
     "1992] / Robinhood drw Santos [7-8 pen] / Winners: P.V.V.': é jogo da copa, e o Santos (promovido) não jogou a liga de 1991/92; "
     "entrou porque o leitor comum passou a ler o 'drw' (cfdf9236, item 3) | SUGESTÃO: tirar o jogo (CORRIGE descartando suri91:39, ou o "
     "trecho da edição parar no título 'Cup Tournament') e num_clubes 10; fonte: https://www.rsssf.org/tabless/suri91.html ; mexer em: "
     "coleta/sur-1/explicacoes.py (CORRIGE) ou coleta/sur-1/edicoes.py (fim do trecho de 1991/92); no ar: não (sem recarga desde "
     "cfdf9236)",
     "https://www.rsssf.org/tabless/suri91.html", "media", "coleta-concacaf", "aberto"),
    ("CC14-N03", "crc-1", "A pódio / B ordem da classificação", "1988/89",
     "Uruguay de Coronado; San Carlos; Alajuelense; Guanacasteca; Ramonense",
     "pacote: 1 Saprissa, 2 Herediano (vice), 3 Uruguay de Coronado (36 J), 4 San Carlos (36 J), 5 Alajuelense, 6 Municipal "
     "Puntarenas, 7 Cartaginés, 8 Limón Northern (10 J do Hexagonal), 9 Ramonense (novo em cfdf9236: rebaixado, 'posição "
     "desconhecida'); o Guanacasteca não está; o site mostra 'terceiro: Uruguay de Coronado' (painel/dados/crc-1.js). A ordem é antiga "
     "(igual em 78959d9d), só a linha do Ramonense é nova",
     "RSSSF cos88 l.19-43: Regular Stage 'Final Standings': 1-6 Saprissa, Herediano, Alajuelense, Cartaginés, Municipal Puntarenas, "
     "Limón Northern 'Hexagonal'; 7.Uruguay de Coronado 36 ... 29; 8.San Carlos 36 ... 29; 9.AD Guanacasteca; 10.AD Ramonense "
     "'Relegated'; Hexagonal Final: 1.Saprissa, 2.Alajuelense, 3.Municipal Puntarenas, 4.Cartaginés, 5.Herediano, 6.Limón; coschamp: "
     "vice Herediano. Pela D-02 (fase alcançada) os 6 do Hexagonal vêm antes dos 2 que não se classificaram, e a página dá a posição "
     "do Ramonense (10º, não 'desconhecida') | SUGESTÃO: 1 Saprissa, 2 Herediano (vice da lista), 3 Alajuelense, 4 Municipal Puntarenas, "
     "5 Cartaginés, 6 Limón Northern (ordem do Hexagonal sem o Herediano), 7 Uruguay de Coronado, 8 San Carlos, 9 Guanacasteca e 10 "
     "Ramonense (rebaixado), estes dois sem números e com a posição da página; fonte: https://www.rsssf.org/tablesc/cos88.html ; "
     "mexer em: coleta/crc-1/importar.py (classificação das edições 'sem jogos' com Final Standings + Hexagonal) ou "
     "coleta/crc-1/explicacoes.py; no ar: sim (3º Uruguay de Coronado no pódio do site)",
     "https://www.rsssf.org/tablesc/cos88.html ; https://www.rsssf.org/tablesc/coschamp.html", "media", "coleta-concacaf", "aberto"),
    ("CC14-N04", "pan-1", "C jogo abandonado sumiu (regressão da nota inteira)", "2007 Apertura", "Plaza Amador; Atlético Chiriquí",
     "pacote: saiu o '2007-03-02 Plaza Amador x Atlético Chiriquí abd' ('abandoned at 0-0 in 63' due to crowd trouble'), que estava em "
     "78959d9d (pan-1 4519 -> 4518 jogos); fica o n/p de 23/03 'annulled; originally 1-0 after remaining 27' behind closed doors; jogo "
     "repetido (o primeiro foi suspenso)' (aponta para um primeiro jogo que não existe mais) e o replay de 09/05 (0-2)",
     "RSSSF panama07 l.50-58: 'Plaza Amador abd Atl. Chiriquí [abandoned at 0-0 in 63' due to crowd trouble]' (02/03), '[Mar 23] Plaza "
     "Amador ann Atl. Chiriquí [annulled; originally 1-0 after remaining 27' behind closed doors]', '[May 9] Plaza Amador 0-2 Atl. "
     "Chiriquí [complete replay]'. Com a nota do n/p agora inteira (cfdf9236), a regra da pan-1 'abd seguido do mesmo jogo com "
     "remaining: fica só a continuação' tira o abd, mas a continuação foi anulada; nenhum id ou recado explica | SUGESTÃO: manter o abd "
     "de 02/03 (a regra só quando a continuação vale, não quando é 'ann'), ou levar 'abandonado em 02/03/2007 com 0-0 aos 63' (crowd "
     "trouble)' para a observação do n/p; fonte: https://www.rsssf.org/tablesp/panama07.html ; mexer em: coleta/pan-1/ler_rsssf.py "
     "(~l.381, 'jogo abandonado e completado depois'); no ar: não (o site ainda tem o abd; some na recarga)",
     "https://www.rsssf.org/tablesp/panama07.html", "baixa", "coleta-concacaf", "aberto"),
    ("CC14-N05", "usa-1", "C datas ('cancelled' no título da rodada)", "2001",
     "Colorado Rapids; Columbus Crew; DC United; FC Dallas; New York Red Bulls; Miami Fusion; Los Angeles Galaxy; San Jose Earthquakes",
     "pacote: os 4 n/p da rodada 27 (Colorado x Columbus, DC United x FC Dallas, NY Red Bulls x Miami Fusion, LA Galaxy x San Jose) "
     "perderam a data 12/09/2001 (estava em 78959d9d) e não têm observação nenhuma; os 6 n/p da rodada 28, também cancelada, ficam com "
     "15 e 16/09",
     "RSSSF usa01 l.281: 'Round 27 [Sep 12 - cancelled after terrorist attacks Sep 11]' e l.287 'Round 28 [cancelled after terrorist "
     "attacks Sep 11]' + '[Sep 15]'. A regra nova do código comum ('not played'/'cancelled' no título: sem data, cfdf9236 item 4) apaga a "
     "data marcada e não põe o motivo | SUGESTÃO: manter a data marcada (12/09/2001) nos n/p, como na rodada 28, ou pôr na observação "
     "'cancelado depois dos atentados de 11/09/2001 (estava marcado para 12/09/2001)'; fonte: https://www.rsssf.org/tablesu/usa01.html ; "
     "mexer em: coleta/comum-concacaf/rsssf_concacaf.py (~l.670, ramo 'not played/cancelled' do título da rodada); no ar: não (sem "
     "recarga desde cfdf9236)",
     "https://www.rsssf.org/tablesu/usa01.html", "baixa", "coleta-concacaf", "aberto"),
    ("CC14-N06", "pur-1", "C datas ('inferred' no título da rodada)", "2005",
     "Huracanes de Caguas; Mayagüez FC; Academia Quintana; Magic de San Juan",
     "pacote: Huracanes de Caguas x Mayagüez FC e Academia Quintana x Magic de San Juan (Grupo 1, rodada 1; p-rico05:180-181) sem data "
     "e sem observação; tinham 23/10/2005 até 56be6d25^ (perderam em 56be6d25; citados no texto do RC5-153, que só tratou os bt/lt)",
     "RSSSF p-rico05 l.177: 'Round 1 [Oct 23; inferred]'; a mesma marca em jogo ('[Apr 16, inferred]', hai-1 2003) fica com a data | "
     "SUGESTÃO: data 23/10/2005 com 'data deduzida pela página (inferred)' na observação, ou sem data com 'data provável 23/10/2005 (a "
     "página: inferred)'; fonte: https://www.rsssf.org/tablesp/p-rico05.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py "
     "(data_incerta()/data do título 'Round N [Mmm d; inferred]'); no ar: sim (a pur-1 foi recarregada em 4f43dbc1, depois de 56be6d25)",
     "https://www.rsssf.org/tablesp/p-rico05.html", "baixa", "coleta-concacaf", "aberto"),
    ("CC14-N07", "sur-1", "F formato da edição sem campeão", "jam-1 1978/79; tri-1 1971; sur-1 1941/42, 1955; cuw-1 1923/24, 1939, 1946", "",
     "pacote: edicoes.formato 'só o campeão' (antes 'sem jogos (só a tabela final)') em 7 edições SEM campeão nem vice (D-31): jam-1 "
     "1978/79 ('temporada abandonada, sem título'), tri-1 1971 ('não terminada, sem campeão'), sur-1 1941/42 e 1955, cuw-1 1923/24, 1939 e "
     "1946 ('abandonado, sem campeão')",
     "a observação dessas edições diz que não há campeão; o texto novo do formato (cfdf9236, item 6) é o das edições com só o campeão | "
     "SUGESTÃO: formato 'sem campeão (só a nota)' (ou 'sem título') quando sem_campeao; fonte: a observação das próprias edições (lista de "
     "campeões da RSSSF); mexer em: coleta/<liga>/importar.py (formato das edições sem jogos, ~l.394 na jam-1 e na cuw-1: ramo "
     "'só o campeão e o vice' if vice else 'só o campeão'); no ar: não",
     "https://www.rsssf.org/tabless/surichamp.html", "baixa", "coleta-concacaf", "aberto"),
    ("CC14-N08", "sur-1", "B nota do rebaixado perdida", "1955/56", "Billiton",
     "pacote: a linha 9 Billiton (rebaixado) perdeu a observação 'rebaixado: RSSSF suri55 («NB: Billiton S.C., N.A.K.S. and P.V.V. "
     "relegated; no clubs promoted»)', que tinha em 78959d9d; a marca continua (N.A.K.S. e P.V.V. também marcados, sem nota)",
     "o recado (seção 1) diz que a nota da lista REBAIXADOS_OUTRAS_FONTES 'vai também quando a marca já existia'; coleta/sur-1/"
     "explicacoes.py l.123 ainda tem a entrada ('1955/56', 'Billiton') | SUGESTÃO: voltar a nota (nas três linhas, já que o comum agora "
     "lê os três); fonte: https://www.rsssf.org/tabless/suri55.html ; mexer em: coleta/comum-concacaf/classificacao_comum.py "
     "(listas_rebaixados) ou coleta/sur-1/importar.py; no ar: não",
     "https://www.rsssf.org/tabless/suri55.html", "baixa", "coleta-concacaf", "aberto"),
    ("CC14-N09", "hai-1", "G rótulo 'decidido fora de campo' em decisão desfeita (resto do RC5-161)",
     "hai-1 2003 Ouverture, 2025 Spécial; atg-1 2000/01", "AS Capoise; Cavaly; Tempête; FICA; Baltimore; Empire",
     "pacote: n/p com 'decidido fora de campo; não disputado; a ESPN registra 3-0; ...' em hai-1 2003 Ouverture 05/04 AS Capoise x "
     "Cavaly ('award later annulled') e 2025 Spécial 23/05 AS Capoise x Tempête e FICA x Baltimore ('awarded 3-0 but annulled after "
     "round 2'); atg-1 2000/01 Empire x Bassa (15/02) e Empire x Lion Hill Spliff (awd 0-3, 'award apparently later revoked'). Antigo "
     "(igual em 78959d9d)",
     "RC5-161 pediu tirar o rótulo quando a nota desfaz a decisão (revoked/annulled/overturned) no oficial() comum; a coleta fez só os 2 "
     "jogos citados, por CORRIGE na hai-1 e na sur-1 (recado seção 4: 'consertos que ficaram na liga e podem valer para o comum') | "
     "SUGESTÃO: no oficial(), sem 'decidido fora de campo' quando a nota tem 'annulled'/'revoked'/'overturned' depois do 'awarded'; nos 2 "
     "da atg-1 ('apparently'), conferir se o placar de campo (5-2 e 9-1) volta a valer; fonte: https://www.rsssf.org/tablesh/haiti03.html "
     "; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (oficial()); no ar: sim (hai-1 no site)",
     "https://www.rsssf.org/tablesh/haiti03.html ; https://www.rsssf.org/tablesh/haiti2025.html ; https://www.rsssf.org/tablesa/antig01.html",
     "baixa", "coleta-concacaf", "aberto"),
]

with open(os.path.join(SCRATCH, "reconf_CC14.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(RECONF)
with open(os.path.join(SCRATCH, "novos_CC14.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(NOVOS_CAB)
    w.writerows(NOVOS)
ent = [r["id"] for r in csv.DictReader(open(os.path.join(SCRATCH, "abertos_CC14.csv"), encoding="utf-8"))]
assert sorted(ent) == sorted(r[0] for r in RECONF), (set(ent) ^ {r[0] for r in RECONF})
assert all(len(r) == len(NOVOS_CAB) for r in NOVOS)
print("ok", len(RECONF), len(NOVOS))
