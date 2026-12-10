"""RC5/CC1 - grava SCRATCH/RC5/reconf_CC1.csv e novos_CC1.csv (decisões da reconferência; ver regressao_resumo.txt).
uso: python revisao/RC5/CC1/gerar_saidas.py <SCRATCH>"""
import csv, sys
S = sys.argv[1]
B = "banco/site: falta recarga"
R = [
("USA1-001", "corrigido", f"1926/27: vice Boston Wonder Workers 25-7-12 57 pts ajuste 0, Fall River 3º 56 (CONSERTA_TEXTO asli:169); {B}"),
("USA1-002", "corrigido", f"linhas de volta: 1921/22 Harrison 4º 23; 1922/23 Harrison 7º; 1925/26 Bethlehem 4º 52 e J&P Coats 8º; 1926/27 Newark 10º; 1928/29 Providence 4º 24 J 31 (1º turno); 1929/30 Providence 4º; 1930 J&P Coats 9º; 1932/33 NY Americans 3º 14. A linha de 1930 entrou com 0 V e ajuste +18 (ver CC1-N04); {B}"),
("USA1-003", "corrigido", f"1923/24 Fall River 44 ajuste 0; 2001 Colorado 23 ajuste 0; Jersey City Celtics 1921/22 com nota no relatório. Os outros ajustes (1924/25 Philadelphia -2, 1925/26 e 1928/29 Newark -1, 1930 NY Nationals +2, 1932 Boston -1, 1932/33 NY Americans -1 e Queens -2) têm os mesmos pontos na Wikipédia en de cada temporada (data/coleta/usa-1/wiki/*.wikitext): escolha da coleta com fonte. Fica só o 1930 J&P Coats +18 (CC1-N04); {B}"),
("USA1-004", "corrigido", f"1996: 160 de 160 jogos da fase regular com o mando do transfermarkt (revisao/RC5/CC1/usa1996_mando.py); estreia San Jose 1-0 DC United, público 31.683; {B}"),
("USA1-005", "corrigido", f"115 de 115 jogos da lista (ESPN) com a data certa ±1 dia (fases_finais_datas.py); MLS Cup 2019 10/11, 2003 23/11, 1999 21/11; finais de conferência de 1999 em 31/10, 07/11 e 13/11; {B}"),
("USA1-006", "corrigido", f"transfermarkt x pacote (tm_pacote.py): 1999 191/192, 2000 190/192, 2001 158/158, 2002 140/140 com data igual ou ±1 (só 2000 Miami x MetroStars 26/03, igual à RSSSF, difere 2 dias do TM); {B}"),
("USA1-007", "corrigido", f"fase 'Final': 2001 LA 1-2 SJ (21/10), 2002 NE 0-1 LA (20/10), 2010 Colorado 2-1 Dallas (21/11); {B}"),
("USA1-008", "aberto", "tabelas de 1999 e 2002 lidas (tabelas_publicadas) e a soma com os playoffs segue a D-02 (escolha da coleta coerente com a decisão); 2002 fecha (LA 34 J 66 = 51 + 5 vitórias). Falta 1999: pontos ainda 3-1-0 com o shootout como empate, DC United 73 (=3x21+10) e LA 71, quando a tabela publicada dá 57 e 54 (shootout perdido = 0 ponto) e os playoffs somam ~13; o mesmo em 1996 (DC 65; publicada 46). D-02 aplicada: sim; no ar: sim"),
("USA1-009", "corrigido", f"2004: MetroStars 0-1 DC United (01/10) e final do Leste DC United 3-3 New England (4-3 pên., 06/11) em EXTRAS; 159 -> 161 jogos; {B}"),
("USA1-010", "aberto", "D-33 A aplicada em parte: artilheiro só da fase regular; 2003-2025 batem com a Chuteira de Ouro (2025 Messi 29, 2019 Vela 34, 2018 Martínez 31, 2014 BWP 27, 2010 Wondolowski 18, 2011 Wondolowski e De Rosario 16). Falta 1996 (pacote Lassiter 24; oficial 27, en 'MLS Golden Boot') e os anos sem artilheiro 1997-2002, 2006 (Cunningham 16) e 2007 (Luciano Emilio 20) pela lista oficial. D-33 aplicada: parcial; no ar: sim"),
("USA1-011", "corrigido", f"0 gols com parêntese no nome em usa-1 (1996: 570 autores limpos); {B}"),
("USA1-012", "corrigido", f"um cadastro 'Toronto Blizzard' (nomes rsssf 1971-1984), campeão de 1976 e vice de 1983 e 1984; D-65 a aplicada: sim; {B}"),
("USA1-013", "corrigido", f"'New York Giants (1923)' (1923/24-1930) e 'New York Nationals' (3º 1928/29, campeão 1931); 'Fall River FC (1932)' campeão 1932/33 à parte; Boston Bears = Boston SC renomeado (en 'Boston Bears (soccer)': 'originally known as the Boston Soccer Club'); D-65 b aplicada: sim; {B}"),
("USA1-014", "corrigido", f"1968 Detroit Cougars 6-4-21 48-65 (CONSERTA_TEXTO nasl:151); {B}"),
("USA1-016", "corrigido", f"1996: Quartas de final 12, Semifinal de conferência 4, Final 1; 2020: play-in em 'Repescagem' (2 jogos); {B}"),
("MEX1-001", "corrigido", f"1930/31 e 2020 Clausura sem campeão e sem vice em edicoes e na classificação (importar.situacao: vice só com campeão); D-31 aplicada: sim; {B}"),
("MEX1-002", "corrigido", f"1961/62 Guadalajara 41; 1924/25 22-14-13-11-9-9-6; 1937/38 Marte 10, España/América/Atlante 7; 1910/11 9-5-5-3; 2020 Clausura Pachuca 14, Querétaro 14, San Luis 13, Toluca 10, Tijuana 9, Atlas 9, Monterrey 5; ajuste 0 (ficam só Aurrerá 1926/27, ADO 1945/46, Veracruz 2018/2019, com nota da página); {B}"),
("MEX1-003", "corrigido", f"Copa Tower fora: 1920/21 Liga Mexicana 19 -> 15 jogos, 1921/22 15 -> 11; sem 'Final'/'Semifinal' nessas edições; {B}"),
("MEX1-004", "aberto", "fase 'Desempate do rebaixamento' em 13 edições e os 3 jogos de 1972/73 ok. Falta: 1968/69 Oro 1-0 Jabatos (13/03/1969, 'Second replay' do rebaixamento) segue em 'Desempate do título'; e a classificação ainda soma esses jogos (1971/72 Veracruz 36 J, Torreón 37, Necaxa 36, Irapuato 37; 1970/71 Pachuca e Atlas 37), contra o 'fora da tabela' do plano 2.2 e do recado; no ar: sim"),
("MEX1-005", "corrigido", f"96 de 96 jogos da lista (ESPN) com a data certa ±1 (ex.: 2024 Clausura final 23/05 e 26/05; 2003 Apertura 17/12 e 20/12); {B}"),
("MEX1-006", "corrigido", f"torneios curtos de 2011 Apertura em diante por fase alcançada + soma dos jogos (ex.: 2024 Clausura: América, Cruz Azul, Monterrey, Guadalajara); 15 terceiros mudaram; D-32 a aplicada: sim; {B}"),
("MEX1-007", "corrigido", f"'Paulinho' (Toluca) em 2024 Apertura 13, 2025 Clausura 12 e 2025 Apertura 14; 'Uros Djurdjevic' igual ao nome dos gols (ESPN): grafia com fonte; {B}"),
("MEX1-008", "corrigido", f"0 autor com anotação da fonte no nome (o único parêntese é o clube 'Tigres (1918)'); total de gols igual; {B}"),
("MEX1-010", "nao-e-erro", "1902/03: a RSSSF mex1903 dá o campo de cada jogo, coerente com o mandante dela (México CC 0-5 Reforma, 'Grounds of México Cricket Club'; Orizaba 1-0 Pachuca, 'Campo Santa Gertrudis de Orizaba'; British x Pachuca 07/12); a divergência com a Wikipédia es está no relatório (docs/coleta/mex-1.md). Prova: https://www.rsssf.org/tablesm/mex1903.html"),
("MEX1-011", "corrigido", f"Atlante e Necaxa um clube só, com a cidade de cada época na coluna nova 'observacao' do clubes.csv (Atlante: Cancún do Apertura 2007 a 2020; Necaxa: Aguascalientes desde o Apertura 2003); 'Títulos por estado' depende do agente 1 (pedido feito); D-29 d aplicada: sim; {B}"),
("CAN1-001", "corrigido", f"Vancouver na tabela: 1987 4º 9-3-8 37-27 21; 1988 campeão 21-6-1 84-30 48; 1989 18-6-2 65-33 42; 1990 17-6-3 69-26 40; 1992 vice 11-3-6 42-28 36; {B}"),
("CAN1-002", "corrigido", f"Inter Toronto (York9): 2019 3º 9-7-12 39-37 34; 2020 5º 2-4-1 8-7 10; {B}"),
("CAN1-003", "corrigido", f"1988 Toronto Blizzard (CSL) 3º 28 8-13-7 44-31 29; {B}"),
("CAN1-004", "corrigido", f"1987 Edmonton 7-6-7 20 e Toronto 6-8-6 20; 1990 Winnipeg 7-8-11 22 e Edmonton 6-6-14 18; ajuste 0 (ficam London e Toronto -3 em 1992); {B}"),
("CAN1-005", "corrigido", f"datas dos playoffs pelos títulos: 2019 final 26/10 e 02/11; 2022 semis 15 e 23/10, final 30/10; 2023 11/10, 14/10, 21/10, final 28/10; 2024 final 09/11; {B}"),
("CAN1-006", "corrigido", f"artilheiro da CPL 2019-2026 (Wikipédia en): 2019 Borges 13 ... 2026 Kwemi 15; {B}"),
("CAN1-007", "aberto", "playoffs de 2025 com data (ok). As 4 datas de 2026 ficaram as do ogol, com nota. 3ª fonte achada (Wikipédia en, páginas de temporada dos clubes, data local; cache data/cache/revisao/RC5/CC1/en_2026_*.wikitext): Vancouver FC x HFX 04/04, Vancouver FC x Forge 12/04, Inter Toronto x Atlético Ottawa 01/05, Forge x Vancouver FC 07/08 (o ogol põe 1 dia depois); e 17 dos 39 jogos casados têm a mesma diferença de 1 dia (can2026_wiki.txt); no ar: sim"),
("CUW1-001", "corrigido", f"S.U.B.T. nas 12 edições (2013 7º 18 4-8-6 15-17 20; 2017 e 2025/26 10º rebaixado); conferir_pacote: 0 clube fora; {B}"),
("CUW1-002", "corrigido", f"2023/24 com os 10 clubes da tabela no abandono (Jong Colombia 29, Scherpenheuvel 28, Dominguito 27...), sem campeão, vice nem situação; a parte do painel (não pintar pódio) foi pedida ao agente 1; D-31 aplicada: sim; {B}"),
("CUW1-003", "corrigido", f"0 datas fora da temporada: 2003/04 de 2003-10 a 2004-05; 2006/07 de 2006-11 a 2007-07; 2010/11 de 2010-11 a 2011-09 (a coleta seguiu a página onde a lista do revisor errava o ano); {B}"),
("CUW1-004", "corrigido", f"finais: 2015-10-25, 2017-09-17, 2026-05-31; {B}"),
("CUW1-005", "corrigido", f"1980 com 8 clubes pela D-02 (S.U.B.T., Sithoc, Jong Holland 32, Undeba 23, Victory Boys 19, Jong Colombia 18, Scherpenheuvel 17, Centro Dominguito 10 rebaixado), J e pontos; 1993 e 1994 só têm a final na página (a tabela é da Kopa Antiano); {B}"),
]
assert len(R) == 37 and len({r[0] for r in R}) == 37
with open(S + r"\RC5\reconf_CC1.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(R)

N = [
("CC1-N01", "cuw-1", "C rebaixados (regressão)", "1932; 1969/70; 1976; 2001/02; 2003/04; 2004/05; 2014; 2015; 2016",
 "M.S.Z.; Wacker; Deportivo Portugués de Willemstad; Hubentut Fortuna; Inter Willemstad; Santa Cruz de Curaçao; Vesta; Sithoc; Jong Colombia",
 "pacote: 9 clubes perderam a situação 'rebaixado' que tinham em 03/12 (1932 M.S.Z., 1969/70 Wacker, 1976 Dep. Portugués, 2001/02 Hubentut, 2003/04 Inter Willemstad, 2004/05 Santa Cruz, 2014 Vesta, 2015 Sithoc, 2016 Jong Colombia); nenhum joga a temporada seguinte. As outras 14 saídas (quem só foi à repescagem e ficou) estão certas.",
 "RSSSF: nedant32 'NB: Bismarck promoted, M.S.Z. relegated'; nedant70, tabela da repescagem: 'Wacker ... Relegated'; nedant76 'NB: Victory Boys promoted' (o Portugués perdeu e desistiu); nedant04 'NB: Inter Willemstad relegated, Vesta promoted'; nedant05 'Santa Cruz relegated'; curacao2014 'VESTA relegated', curacao2015 'Sithoc relegated', curacao2016 'Jong Colombia relegated'; nedant02: Hubentut 10º 'Relegation Playoff' e fora de 2002/03 (provável) | SUGESTÃO: 'rebaixado' para esses 9; ler as linhas 'NB: ... X relegated' / 'X relegated' depois da repescagem e a tabela da repescagem; fonte: https://www.rsssf.org/tablesc/curacao2016.html ; mexer em: coleta/cuw-1/importar.py situacao() e coleta/comum-concacaf/classificacao_comum.py (REBAIXADO)",
 "https://www.rsssf.org/tablesc/curacao2016.html", "media", "coleta-concacaf", "aberto"),
("CC1-N02", "mex-1", "C rebaixados (perdedor do desempate)", "1968/69; 1970/71; 1982/83", "Jabatos de Nuevo León; Atlas; Zacatepec",
 "pacote: perdedor do 'Desempate do rebaixamento' sem 'rebaixado': 1968/69 Jabatos (tinha em 03/12: regressão), 1970/71 Atlas, 1982/83 Zacatepec (1976/77 Tigres x Zacatepec e 1932/33 Asturias x Leones a conferir).",
 "RSSSF mex69 'Jabatos Nuevo León relegated'; mex71 'Atlas relegated' e 'Relegated from first level: Atlas'; mex83 'Zacatepec relegated' | SUGESTÃO: 'rebaixado' para os três; ler a linha 'X relegated' depois da repescagem; fonte: https://www.rsssf.org/tablesm/mex71.html ; mexer em: coleta/mex-1/importar.py situacao() / coleta/comum-concacaf/classificacao_comum.py",
 "https://www.rsssf.org/tablesm/mex71.html", "media", "coleta-concacaf", "aberto"),
("CC1-N03", "mex-1", "C datas (ano da temporada)", "1959/60; 1962/63; 1964/65; 1965/66", "todos",
 "pacote: as 4 edições inteiras com o ano de fim: 1959/60 de 1960-06-28 a 1960-12-27, 1962/63 de 1963-06-28 a 1963-12-23, 1964/65 de 1965-06-04 a 1965-12-27, 1965/66 de 1966-05-27 a 1966-12-19 (844 jogos). Depois da correção do 1963/64 (agora em 1963, certo), 17 clubes ficaram com 2 jogos no mesmo dia em 1963; o mesmo já acontecia em 1960 e 1966.",
 "RSSSF mex60 ('On June 24, 1959 the owner of Toluca...'; 'On July 2, 1959, the three teams of Mexico City agreed...'); mex63, mex65 e mex66 com datas sem ano a partir de [Jun 28], [Jun 4], [May 27]: a temporada começa no ano de início, como 1960/61 e 1963/64 no pacote | SUGESTÃO: datas de maio a dezembro no ano de início (1959, 1962, 1964, 1965) e de janeiro a abril no ano seguinte; fonte: https://www.rsssf.org/tablesm/mex60.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py ler()/fixa_data (ano pela temporada) ou coleta/mex-1/edicoes.py (ano das páginas mex60, mex63, mex65, mex66)",
 "https://www.rsssf.org/tablesm/mex60.html", "media", "coleta-concacaf", "aberto"),
("CC1-N04", "usa-1", "B pontos (bônus inventado)", "1930", "J&P Coats (Pawtucket Rangers)",
 "pacote: 1930 J&P Coats 9º, 31 J, 0 V, 8 E, 14 D, 54-26, 26 pts, ajuste_pontos +18 ('punição/bônus de pontos'); a linha entrou pelo USA1-002.",
 "RSSSF asli 1930 e Wikipédia en '1930 American Soccer League' trazem '31 0 8 14 54 26 26 .419' (a Wikipédia repete a RSSSF); 26 pts = 2x9 + 8, 9+8+14 = 31 e .419 = 26/62: o '0' é erro de digitação de 9 | SUGESTÃO: 9 V, ajuste 0, com nota 'a página traz 0 V; 9 pela soma e pelos pontos'; fonte: data/coleta/usa-1/rsssf/asli.html (linha 353) ; mexer em: coleta/usa-1/explicacoes.py CONSERTA_TEXTO (asli, 353)",
 "data/coleta/usa-1/rsssf/asli.html", "media", "coleta-concacaf", "aberto"),
("CC1-N05", "cuw-1", "C data incerta", "2003/04", "Jong Holland; Inter Willemstad",
 "pacote: Jong Holland 0-0 Inter Willemstad (rodada 18, resultado 'inferred') em 2004-04-02, o mesmo dia de Centro Dominguito 1-0 Inter Willemstad (rodada 17); varredura: clube com 2 jogos no mesmo dia (novo; em 03/12 a data era vazia).",
 "RSSSF nedant04 linhas 254-256: 'Round 18 [Apr 2?] Jong Holland 0-0 Inter [inferred]' (data com interrogação) | SUGESTÃO: deixar a data vazia ou anotar 'data incerta (Apr 2?)'; fonte: https://www.rsssf.org/tablesn/nedant04.html ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (data com '?')",
 "https://www.rsssf.org/tablesn/nedant04.html", "baixa", "coleta-concacaf", "aberto"),
]
with open(S + r"\RC5\novos_CC1.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                "gravidade", "quem_corrige", "situacao"])
    w.writerows(N)
print("ok", len(R), len(N))
