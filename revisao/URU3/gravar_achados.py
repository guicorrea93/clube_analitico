"""Grava SCRATCH/RC6/achados_URU3.csv (achados da 1ª revisão da uru-3, 16/12/2026).
Uso (na raiz): python -I revisao/URU3/gravar_achados.py <arquivo_csv>"""
import csv, sys

RS = "https://www.rsssf.org/tablesu/"
ES = "https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_Amateur_de_Uruguay#Ediciones_disputadas"
ES3 = "https://es.wikipedia.org/wiki/Tercera_categor%C3%ADa_de_f%C3%BAtbol_en_Uruguay#T%C3%ADtulos_por_a%C3%B1o"
C = "coleta-sulamerica"

A = [
    # 001
    ("B classificação/jogos", "1999", "Uruguay Montevideo",
     "63 de 65 jogos; 7 jogos com 'Uruguay Mvdeo.' descartados como 'linha de nota que repete o jogo' (uru3-99 linhas 82, "
     "184, 225, 240, 253, 289, 294): Huracán x UM e Oriental 0-1 UM (1ª fase), Villa Teresa 5-1 UM, Huracán 0-4 UM, Oriental "
     "1-1 UM (2ª fase) e 2 dos 3 jogos da 'Promotion Final' (VT 1-1 UM, VT 1-0 UM). Vice: Huracán de Paso de la Arena",
     "RSSSF uru3-99: 'Promotion Final' UM 0-0 VT (05/12), VT 1-1 UM (11/12), VT 1-0 UM (19/12); a final decide o título; "
     "Wikipédia es (Primera División Amateur, 1999): Villa Teresa '0:0, 1:1 y 1:0', subcampeón Uruguay Montevideo | SUGESTÃO: "
     "voltar os 7 jogos (os 3 da Promotion Final na fase 'Final', fora da tabela de liga), vice Uruguay Montevideo; fonte: "
     + RS + "uru3-99.html ; " + ES + "; mexer em: coleta/uru-3/conferir.py (filtro 'linha de nota que repete o jogo': o texto "
     "termina em 'Mvdeo.' e casa [A-Za-z]{5}\\.$; tratar 'Mvdeo.' como abreviação de clube) e ler_rsssf.py (FASES: 'Promotion "
     "Final' -> 'Final')",
     "alta"),
    # 002
    ("A vice", "2010/11; 2020", "Colón de Montevideo",
     "2010/11 vice Platense de Montevideo (Colón 4º); 2020 vice Basáñez (eliminado nas quartas) e Colón (finalista) abaixo; "
     "a ordem de 2020 é a da 1ª fase",
     "RSSSF uru2011 (Playoff): 'Final ... between winners Tabla Anual and winners semifinal': Villa Teresa 4-1 Colón "
     "(31/07/2011); uru2020 'Segunda Fase' em mata-mata, Final Colón 1-1 UM e UM 2-1 Colón [aet]; Wikipédia es: 2010-11 "
     "subcampeón Colón (4:1), 2020 subcampeón Colón (1:1 y 2:1). A regra 'playoff_acesso' (ano >= 2009, cópia do URU2-001 da "
     "uru-2) trata a final como 3º acesso, mas no 3º nível ela decide o título | SUGESTÃO: vice Colón nas duas; 2020 pela "
     "D-02 (campeão, vice, semifinalistas La Luz e Huracán, depois as quartas); fonte: " + RS + "uru2011.html#3play ; " + RS
     + "uru2020.html#3seg ; " + ES + "; mexer em: coleta/uru-3/importar.py, classificacao() (playoff_acesso = e.ano_inicio "
     ">= 2009 não vale no 3º nível)",
     "alta"),
    # 003
    ("A vice / B ordem", "2023; 2025; 2014/15; 2024", "Cooper; Huracán de Paso de la Arena",
     "2023: vice Basáñez, Cooper 4º; 2025: vice Durazno FC, Huracán de Paso de la Arena 3º; 2014/15: Potencia 3º e Albion 4º; "
     "2024: Deportivo Colonia 4º acima de Durazno (ordem calculada por fase alcançada + pontos com os jogos de mata-mata)",
     "RSSSF 'Tabla Anual' (a tabela oficial, que dá o acesso): 2023 Colón 43, Cooper 42 ('Cooper are promoted as well'), "
     "Basáñez 40 (uru2023 linha 2573); 2025 Paysandú 36, Huracán 31 'Promoted', Bella Vista 30, Terremoto 29, Durazno 27 "
     "(uru2025 linha 2491); 2014/15 Oriental 39, Basáñez 34, Albion 32, Potencia 26 (uru2015 linha 1721); 2024 Artigas, "
     "Central Español, Bella Vista, Durazno 29, Colonia 26 (uru2024 linha 2416); Wikipédia es: subcampeón 2023 Cooper, 2025 "
     "Huracán; 3º de 2014-15 Albion | SUGESTÃO: onde a página traz a Tabla Anual (campeão = 1º dela), a ordem é a da Tabla "
     "Anual (D-74 A), com os eliminados antes dela abaixo; vices 2023 Cooper e 2025 Huracán de Paso de la Arena; fonte: " + RS
     + "uru2023.html ; " + RS + "uru2025.html#3anu ; " + ES + "; mexer em: coleta/uru-3/importar.py, classificacao() e "
     "ordem_final.tabela_da_edicao (aceitar a 'Tabla Anual' como tabela da edição); lista em revisao/URU3/tabla_anual_saida.txt",
     "alta"),
    # 004
    ("B classificação", "1994", "Juventud de Las Piedras; Villa Teresa",
     "classificação pela 'First Stage' com 7 clubes: 1 Platense, 2 Villa Teresa (vice), 3 Juventud...; faltam Villa Española, "
     "Huracán e Parque del Plata (a tabela tem 10); a 'Liguilla Final' não entra",
     "RSSSF uru94 (Third Level, Primera C): First Stage com 10 clubes e 'Liguilla Final': 1 Platense 9 'Promoted', 2 Juventud "
     "8 'Playoff', 3 Villa Teresa 5, 4 Salús 2; Wikipédia es: 1994 Platense, subcampeón Juventud | SUGESTÃO (D-74): Platense, "
     "Juventud (vice), Villa Teresa, Salus (liguilla); depois Albion, Oriental, Alto Perú, Villa Española (sem V/E/D, 11-17, "
     "5 pts), Huracán de Paso de la Arena, Parque del Plata; fonte: " + RS + "uru94.html ; " + ES + "; mexer em: "
     "coleta/uru-3/edicoes.py (tabelas de 1994: ('uru94', 517, 545)) e clubes_uru3.py ('Parque Plata', 'Huracán' de 1994)",
     "alta"),
    # 005
    ("B classificação", "2026", "Deutscher FK; Deportivo Colonia",
     "vice Deutscher FK (13º do Torneo Final, 17 pts); a ordem por fase alcançada põe os semifinalistas do Torneo Inicial "
     "(Rampla 3º, Lito 4º) no alto; Deportivo Colonia (2º do Torneo Final) em 8º; Bella Italia (3º) em 11º",
     "RSSSF uru2026 'Torneo Final' (turno único dos 18): 1 Bella Vista 37 'Promoted', 2 Deportivo Colonia 34 (17 J), 3 Bella "
     "Italia 32 (16 J), 4 Salto 30...; o 'Segundo Ascenso' (Deutscher, campeão do Torneo Inicial, x o 2º do Torneo Final) "
     "ainda sem resultado; Wikipédia es: 'Ascensos: Bella Vista y Bella Italia' | SUGESTÃO: ordem pela tabela do Torneo Final "
     "(D-74 A) e os 11 eliminados no Inicial abaixo; vice = o 2º do Torneo Final quando a última rodada sair (hoje Colonia; "
     "a es indica Bella Italia); até lá, vice vazio com nota (D-01/D-30); fonte: " + RS + "uru2026.html#3seg ; " + ES
     + "; mexer em: coleta/uru-3/edicoes.py (EDICOES[-1].fases) e importar.py, classificacao()",
     "alta"),
    # 006
    ("B fases / classificação", "1998", "El Tanque Sisley; Villa Teresa",
     "'Fase final' de 1998 com 17 jogos: a liguilla (12), a 'Championship and Promotion Playoff' Cerrito x Villa Teresa (22 e "
     "29/11) e o playoff de março de 1999 Villa Teresa x El Tanque Sisley (vaga na 2ª divisão de 1999, 3 jogos); El Tanque "
     "Sisley (clube da uru-2 de 1998) na classificação da uru-3 de 1998 (4º); Villa Teresa com 5 jogos a mais",
     "RSSSF uru98: 'Championship and Promotion Playoff' (Cerrito 3-0 e 4-2) e 'an additional playoff for the 14th place' (VT "
     "1-0, 1-2, 1-2 ETS, março de 1999; 'El Tanque Sisley qualified for 1999 second division'); Wikipédia es 1998: 'en marzo "
     "de 1999 Villa Teresa ... repechaje ante El Tanque Sisley (que había descendido)' | SUGESTÃO: Cerrito x VT na fase "
     "'Final'; os 3 jogos de 1999 em 'Desempate da promoção (contra a 2ª divisão)', fora da tabela, e o ETS fora da "
     "classificação; fonte: " + RS + "uru98.html ; " + ES + "; mexer em: coleta/uru-3/ler_rsssf.py (FASES)",
     "media"),
    # 007
    ("B fases", "2004; 2024; 2025", "",
     "títulos da página não reconhecidos viram jogos da fase anterior: 2004 'Apertura Playoff' (Oriental 1-1 Mar de Fondo, 3-1 "
     "pen) no Apertura, 'Clausura Playoff' (Boston River 1-0 Oriental) e 'Championship Final' (Oriental 5-4 Boston River aet) "
     "no Clausura; 2024 e 2025 'Apertura Semifinals' e 'Apertura Final' na 'Primeira fase' sem grupo e 'Clausura Final' dentro "
     "do 'Clausura'; 2024 'Final Promoción' sem data",
     "RSSSF uru3-04 linhas 107, 216 e 245; uru2024 (Apertura Semifinals 30/09, Apertura Final 06/10, Clausura Final 26/12, Final "
     "Promoción 30/12); uru2025 (Apertura Semifinals, Apertura Final, Clausura Final 05/10) | SUGESTÃO: fases próprias "
     "(semifinal e final do Apertura, final do Clausura, 'Final'), fora das tabelas de liga; data 2024-12-30 na Final "
     "Promoción; fonte: " + RS + "uru3-04.html ; " + RS + "uru2024.html ; " + RS + "uru2025.html ; mexer em: "
     "coleta/uru-3/ler_rsssf.py (FASES: 'Apertura Playoff', 'Clausura Playoff', 'Championship Final', 'Apertura Semifinals', "
     "'Apertura Final', 'Clausura Final', 'Final Promoci')",
     "media"),
    # 008
    ("C grupos", "2017; 2024; 2025; 2026", "",
     "Clausura de 2017 (50 jogos), 2024 (31) e 2025 (43) com todos os jogos no grupo 'B' (são as séries A e B; fases.csv diz "
     "'liga'); 2026: os 9 jogos do Cooper sem grupo (série A)",
     "RSSSF uru2017 'Torneo Clausura ... to be played in 2 groups' (Serie A 8, Serie B 7); uru2024 e uru2025 'Clausura ... "
     "played in 2 groups'; uru2026 Serie A com o Cooper ('excluded for financial reasons') | SUGESTÃO: grupo de cada jogo pela "
     "tabela publicada da série (como o acerta_grupos faz nos quadrangulares); fonte: " + RS + "uru2017.html#sgbc ; " + RS
     + "uru2024.html#3seg ; mexer em: coleta/uru-3/importar.py, acerta_grupos() (hoje só fase '' e 'Quadrangulares "
     "semifinais'; família do PAR2-007)",
     "media"),
    # 009
    ("B classificação", "2011/12", "Canadian",
     "2011/12 sem classificação e sem vice (0 clubes), embora a página tenha a 'Table Anual' completa",
     "RSSSF uru2012 'Segunda División B Amateur' (linha 1316): 1 Torque 64 'Promoted', 2 Canadian 63, 3 Colón 53, 4 Basáñez 51 "
     "... 13 La Luz 9, Parque del Plata (desistiu após o Apertura); Wikipédia es: 2011-12 Torque, subcampeón Canadian | "
     "SUGESTÃO: classificação pela Table Anual (14 linhas), vice Canadian; fonte: " + RS + "uru2012.html#sgb ; " + ES
     + "; mexer em: coleta/uru-3/edicoes.py (2011/12: só as tabelas, ('uru2012', 1312, ...))",
     "media"),
    # 010
    ("B desempates", "2002; 2006; 2008/09; 2021; 2024", "",
     "RC5-137 herdado: os jogos 'Desempate do título'/'Desempate do 2º lugar' somam na classificação: 2002 UM e La Luz (14 J, "
     "são 13), 2006 Boston River e Alto Perú (12, são 11), 2008/09 Oriental e Torque (23, são 22), 2021 La Luz e Tacuarembó "
     "(18, são 17), 2024 Artigas (16, são 15) e Central Español (18, são 17)",
     "revisao/URU3/recalc_saida.txt (classificação x soma dos jogos sem as fases Desempate); plano de coleta 2.2 | SUGESTÃO: "
     "tirar os jogos das fases 'Desempate' da soma (como na par-2, PAR2-006); fonte: docs/coleta/plano-de-coleta.md (2.2); "
     "mexer em: coleta/uru-3/importar.py, montar() (calc = soma(jogos, ...) usa todos os jogos)",
     "media"),
    # 011
    ("B punições", "1998; 1999; 2002; 2010/11; 2020", "Platense de Montevideo; Oriental de La Paz",
     "ajuste 0 nas classificações calculadas; só 2003 tem ajuste (tabela da RSSSF)",
     "RSSSF: uru98 linha 1091 'Platense had 2 points deducted'; uru3-99 linha 27 '5 points deducted' (Platense); uru3-02 linha "
     "28 'Platense have 3 points deducted'; uru2011 linha 1292 'Oriental 12 points deducted'; uru2020 linha 1659 'Platense 3 "
     "points deducted' | SUGESTÃO: ajuste_pontos -2, -5, -3, -12 e -3 nessas linhas; fonte: " + RS + "uru2011.html ; " + RS
     + "uru2020.html ; mexer em: coleta/uru-3/importar.py (punições por temporada)",
     "media"),
    # 012
    ("E clubes", "2022-2026 (uru-3); 2022-2023 (uru-copa)", "Deportivo Italiano de Montevideo",
     "o mesmo 'Italiano'/'CD Italiano' é Deportivo Italiano de Montevideo na uru-3 (2022-2026) e Sportivo Italiano de "
     "Montevideo na uru-copa (2022 e 2023, já no site)",
     "Wikipédia es (Primera División Amateur, equipos 2026): 'Deportivo Italiano, Montevideo, fundación 1999'; RSSSF "
     "uru2023-uru2026 'CD Italiano'; o Sportivo Italiano é o campeão de 1985 (uru3champ 'C.S. Italiano'), na uru-2 até 1994 | "
     "SUGESTÃO: na uru-copa de 2022-2023, 'Italiano' = Deportivo Italiano de Montevideo; fonte: " + ES + " ; " + RS
     + "uru2023.html ; mexer em: coleta/uru-copa/clubes_copa.py (regra r'italiano' -> 'Sportivo Italiano de Montevideo')",
     "media"),
    # 013
    ("D artilheiros", "1999; 2007/08; 2010/11; 2015/16; 2019; 2021; 2022", "",
     "artilheiros pela contagem dos gols com autor (fonte única); divergem da Wikipédia es em 1999 (': Martín Cardozo', VT, 10), "
     "2010/11 (Diego Vitabar, UM, 21), 2019 (Rodrigo Hernández, Huracán Buceo, 12) e 2022 (Ernesto Ocampo e Álex Perdomo, 8); "
     "empates incompletos em 2007/08, 2015/16 e 2021; 'Topscorers' da RSSSF de 1998, 2002, 2003, 2004 e 2006 não usados",
     "Wikipédia es, coluna 'Goleador': 1999 Raúl Gervasio Traverso (UM), 2010-11 Jorge Luis Rivero, 2019 Edwin Salazar (Rocha), "
     "2022 Douglas Jardel (Tacuarembó), 2015-16 William Perera e Sebastián Donnángelo, 2021 Guillermo Méndez, Martín Mederos e "
     "Gustavo Bortoli; batem 2000, 2003, 2013/14, 2018, 2020, 2023, 2024, 2025 e 2026; RSSSF uru98 'Topscorers: 11 Andrés "
     "Bazzano' (= es) | SUGESTÃO (D-75): manter só onde as duas fontes batem (2000, 2003, 2013/14, 2018, 2020, 2023-2026, e "
     "1998 Bazzano); tirar 1999, 2010/11, 2019 e 2022; fonte: " + ES + " ; " + RS + "uru98.html ; mexer em: "
     "coleta/uru-3/importar.py (artilheiros)",
     "media"),
    # 014
    ("D autores", "1999", "",
     "184 gols de 1999 com o nome começando por ': ' (ex.: ': Martín Cardozo', ': Raúl Traverso')",
     "RSSSF uru3-99 escreve '[41': Jorge Borreani, ...]' (minuto antes do nome) | SUGESTÃO: tirar o ': ' que sobra do minuto; "
     "fonte: " + RS + "uru3-99.html ; mexer em: coleta/uru-3/autores.py (formato \"<min>': <nome>\")",
     "baixa"),
    # 015
    ("A vice", "1974; 1979; 1980; 1982; 1989-1993; Extra e Intermedia", "",
     "vice vazio de 1913 a 1993",
     "Wikipédia es (Primera División Amateur): subcampeón 1974 La Luz, 1979 El Tanque, 1980 Uruguay Montevideo, 1982 Parque del "
     "Plata, 1989 La Luz, 1990 La Luz, 1991 Villa Teresa, 1992 Villa Española, 1993 Juventud; Wikipédia es (Tercera "
     "categoría): 1915 Liverpool, 1916 Sayago, 1921 Uruguayo, 1927 Basáñez, 1939 Olivol, 1941 Maroñas, 1942 Olivol, 1943 "
     "Deportivo Juventud, 1954 Misiones, 1959 La Luz, 1962 Boston River | SUGESTÃO: vice da es com a nota 'só a Wikipédia es' "
     "(precedente URU2-002, VICES_ES da uru-2); fonte: " + ES + " ; " + ES3 + "; mexer em: coleta/uru-3/importar.py "
     "(VICES_ES, hoje vazio)",
     "baixa"),
    # 016
    ("A vice", "1996; 2012/13", "Salus; Uruguay Montevideo",
     "1996 vice El Tanque Sisley; 2012/13 vice Basáñez",
     "1996: a 2ª fase da RSSSF tem só 2 rodadas (ETS e Salus com 4 pts); a es dá subcampeón Salus e 3º El Tanque Sisley. "
     "2012/13: a RSSSF (uru2013) só tem a 'Liguilla Final' (Canadian, Basáñez, Oriental, UM); a es diz que Canadian ganhou a "
     "semifinal de UM nos pênaltis e dá subcampeón Uruguay Montevideo | SUGESTÃO: manter (fonte base) com nota da divergência; "
     "2012/13 com nota de que só há os 4 da liguilla; fonte: " + RS + "uru96.html ; " + RS + "uru2013.html#3final ; " + ES
     + "; mexer em: coleta/uru-3/explicacoes.py (EXPLICACOES)",
     "baixa"),
    # 017
    ("A edições", "2007/08", "",
     "edição '2007/08' (ano_fim 2008)",
     "RSSSF uru3-08: 'Two round robins: Apertura 2007 & Clausura 2007 ... single match for the championship 2007'; jogos do "
     "pacote de 26/08 a 02/12/2007; Wikipédia es: '2007' | SUGESTÃO: temporada 2007 (início e fim 2007); fonte: " + RS
     + "uru3champ.html ; " + ES + "; mexer em: coleta/uru-3/edicoes.py (caso _a == 2007)",
     "baixa"),
    # 018
    ("B classificação / E clubes", "2006; 2007/08", "Huracán Buceo; Villa Española",
     "2006: Huracán Buceo e Villa Española na classificação (8º e 9º) com 0 jogos; as tabelas publicadas de 2006 e 2007/08 "
     "ligam 'CSyD Huracán [Paso de la Arena]' ao Huracán Buceo (divergência falsa na conferência: 'Huracán Buceo tabela [6..] "
     "jogos [0..]')",
     "RSSSF uru3-06: '-.CSyD Huracán Buceo excluded', '-.CSyD Villa Española excluded' (suspensos nas 2 primeiras rodadas e "
     "excluídos); '5.CSyD Huracán ... [Paso de la Arena, Montevideo]' | SUGESTÃO: tirar os dois excluídos da classificação (ou "
     "nota 'excluído, sem jogos'); nas tabelas, 'CSyD Huracán' com '[Paso de la Arena]' = Huracán de Paso de la Arena; fonte: "
     + RS + "uru3-06.html ; " + RS + "uru3-08.html ; mexer em: coleta/uru-3/clubes_uru3.py (regra 'CSyD Huracán') e importar.py",
     "baixa"),
    # 019
    ("C jogos", "2006", "Huracán de Paso de la Arena; Boston River",
     "Huracán x Boston River duas vezes: 'abd' em 11/10/2006 e 0-2 em 01/11/2006 (o clube aparece com 2 jogos no dia 01/11)",
     "RSSSF uru3-06 linhas 63-67: 'abandoned at 0-2 in 50'' e '[Nov 1] ... remaining 40' not played due to irrelevance; "
     "result stood' (o mesmo jogo; 01/11 é a data da decisão) | SUGESTÃO: um jogo só, 0-2, em 11/10/2006, com a nota; fonte: "
     + RS + "uru3-06.html ; mexer em: coleta/uru-3/explicacoes.py (CORRIGE)",
     "baixa"),
    # 020
    ("A campeão", "1913", "Independencia",
     "campeão da División Extra 1913: Independencia (que também é o campeão da Segunda/uru-2 de 1913 e sobe à uru-1 em 1914)",
     "RSSSF uruexchamp: 1913 Independencia; Wikipédia es (Tercera categoría): 1913 Defensor ('Primera edición de la Tercera "
     "Extra'), citando elarea (2022); Wikipédia es (Segunda División de Uruguay): 1913 Independencia | SUGESTÃO: decisão "
     "URU3-D2; fonte: " + RS + "uruexchamp.html ; " + ES3 + "; mexer em: coleta/uru-3/edicoes.py (_EXTRA[1913])",
     "media"),
    # 021
    ("A edições", "1932-1935", "",
     "1932-1935 pela División Extra da AUF: Última Hora, La Luz, Artigas, Bolton Wanderers",
     "Wikipédia es (Tercera categoría): de 1932 a 1935 o 3º nível é a 'Divisional Intermedia (Liga Amateur)': Wilson 1932, "
     "Montevideo Olimpia 1933, Maroñas 1934, Miramar 1935 ('Segunda categoría de la estructura amateur'); a uru-2 do banco já "
     "usa a Primera División da Liga Amateur como 2º nível em 1932-1934 (Misiones, Colón, Liverpool); a RSSSF (uru3champ) "
     "chama essa Intermedia de '2nd level' | SUGESTÃO: decisão URU3-D1 (recomendação: a Intermedia da Liga Amateur, coerente "
     "com a uru-2); fonte: " + ES3 + " ; " + RS + "uru3champ.html ; mexer em: coleta/uru-3/edicoes.py (_EXTRA de 1932 a 1935)",
     "media"),
    # 022
    ("A campeões", "1914-2026", "",
     "campeões da Extra (1914-1931, 1936-1941), da Intermedia (1942-1971) e da Segunda Amateur e sucessoras (1972-2026)",
     "Wikipédia es (Primera División Amateur e Tercera categoría): 54 de 54 campeões de 1972-2026 iguais, 30 de 30 de 1942-1971 "
     "(1948 sem campeão nas duas), 22 de 22 da Extra fora 1913 (URU3-020) e 1932-1935 (URU3-021); acessos de 2009/10 a 2025 "
     "batem com a uru-2 seguinte do banco | SUGESTÃO: nenhuma; fonte: " + ES + " ; " + ES3,
     "baixa", "nao-e-erro"),
    # 023
    ("B rebaixados", "1994-2026", "",
     "nenhum rebaixado marcado (REBAIXADOS vazio em coleta/uru-3/importar.py, como VEN2-004/PAR2-002)",
     "Wikipédia es (Primera División Amateur, 'Descensos'): 'Si bien existe una categoría por debajo, la Divisional D, no "
     "existen los descensos hacia esa divisional hasta el momento'; Tercera categoría: descenso 'Ninguno (1979-)'; nenhuma "
     "tabela do 3º nível da RSSSF marca 'Relegated' | SUGESTÃO: nenhuma (o defeito herdado não se aplica); fonte: " + ES,
     "baixa", "nao-e-erro"),
    # 024
    ("E clubes", "2023-2026", "Artigas de Montevideo",
     "'CA Artigas (Artigas)' de 2023-2026 ligado ao Artigas de Montevideo (campeão de 2024)",
     "RSSSF uru2023-uru2026 'CA Artigas (Artigas)'; coleta/uru-2/clubes_uru2.py: 'o Artigas de 2025 é o Club Atlético Artigas "
     "de Montevideo (o grupo que o gerencia levou o mando para o departamento de Artigas)': mesmo cadastro da uru-2 (D-29 a 1) | "
     "SUGESTÃO: manter; só a nota da cidade de mando (Artigas) de 2023 em diante; fonte: " + RS + "uru2024.html#3anu ; mexer em: "
     "coleta/uru-3/clubes_uru3.py (observação)",
     "baixa", "nao-e-erro"),
]

w = csv.writer(open(sys.argv[1], "w", encoding="utf-8", newline=""))
w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
for k, a in enumerate(A, 1):
    item, edi, clube, painel, fonte_diz, grav = a[:6]
    sit = a[6] if len(a) > 6 else "aberto"
    url = fonte_diz.split("fonte: ")[-1].split(" ;")[0].split(";")[0].strip() if "fonte: " in fonte_diz else ""
    w.writerow([f"URU3-{k:03d}", "uru-3", item, edi, clube, "PACOTE (fora do site): " + painel, fonte_diz, url, grav, C, sit])
print(len(A), "achados")
