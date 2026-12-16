"""Revisão BOL2 (16/12/2026): grava SCRATCH/RC6/achados_BOL2.csv. Uso: python -I revisao/BOL2/gravar_achados.py <SCRATCH>"""
import csv, sys, pathlib
S = pathlib.Path(sys.argv[1]) / "RC6"
S.mkdir(parents=True, exist_ok=True)
C = "bol-2"; Q = "coleta-sulamerica"
RS = "https://www.rsssf.org/tablesb/"
ASC = "https://es.wikipedia.org/wiki/Copa_Sim%C3%B3n_Bol%C3%ADvar_(ascenso)"
SW = "https://int.soccerway.com/bolivia/"
WES = "https://es.wikipedia.org/wiki/Copa_Sim%C3%B3n_Bol%C3%ADvar_{}_(Bolivia)"
A = []
def a(item, ed, clube, painel, fonte_diz, fonte, grav, quem=Q, sit="aberto"):
    A.append([f"BOL2-{len(A) + 1:03d}", C, item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit])

a("B classificação (fase contada duas vezes)", "2012/13; 2013/14; 2014/15", "os 6 do hexagonal de cada edição (18 linhas)",
  "classificacao_final: o hexagonal final entra duas vezes, pelos 30 jogos da Wikipédia (fase 'Hexagonal final') e pela tabela da RSSSF do mesmo hexagonal (fase 'Fase final', tratada como 'fase só com a tabela publicada'): J=28 em vez de 18. Ex.: 2012/13 Guabirá 28 J 18 V 60 pts; 2013/14 Universitario de Pando 28 J 62 pts; 2014/15 Ciclón 28 J 58 pts. O relatório da coleta diz 'Fase final (bol2013:1041): os números delas entram na campanha'.",
  "A tabela 'Hexagonal Final' da RSSSF (bol2013 l.1041, bol2014 l.908, bol2015 l.905) é exatamente a soma dos 30 jogos da fase 'Hexagonal final' do pacote (revisao/BOL2: as 18 linhas fecham). 1ª fase (8 J) + hexagonal (10 J) = 18 J. | SUGESTÃO: 2012/13 Guabirá 18J 12V 3E 3D 41-22 39pts; Sport Boys Warnes 18J 11-4-3 39-21 37; Ciclón 18J 9-7-2 38-17 34; Real Santa Cruz 18J 10-5-3 42-24 35; Oruro Royal 18J 6-3-9 26-37 21; Flamengo de Sucre 18J 3-8-7 19-28 17. 2013/14 Universitario de Pando 18J 11-6-1 43-22 39; Petrolero de Yacuiba 18J 11-4-3 41-12 37; García Agreda 18J 11-1-6 28-23 34; Empresa Minera Huanuni 18J 7-6-5 28-26 27; Municipal Tiquipaya 18J 6-6-6 21-26 24; Calleja 18J 6-5-7 37-29 23. 2014/15 Ciclón 18J 11-4-3 45-24 37; Atlético Bermejo 18J 13-2-3 41-17 41; Guabirá 18J 9-5-4 35-20 32; Ramiro Castillo 18J 8-2-8 39-33 26; Destroyers 18J 7-6-5 36-23 27; Unión Maestranza 18J 7-2-9 27-30 23 (antes dos ajustes do BOL2-003); fonte: " + RS + "bol2013.html ; mexer em: coleta/bol-2/ler_rsssf.py (o título 'Hexagonal' vira 'Fase final', l.33) x coleta/bol-2/wikipedia_jogos.py ('Hexagonal final', l.56): o mesmo nome nas duas; e em importar.montar(), bloco 'fases que só têm a tabela publicada', não somar a tabela cujos clubes e números fecham com os jogos de outra fase da edição.",
  RS + "bol2013.html ; " + RS + "bol2014.html ; " + RS + "bol2015.html", "alta")

a("B classificação (desempates somados, RC5-137)", "2011/12; 2024", "Petrolero de Yacuiba, Destroyers (2011/12); ABB, Real Potosí, Municipal Tiquipaya, Amanecer, Deportivo FATIC, Wilstermann Cooperativas (2024)",
  "Herdou o RC5-137 (o mesmo do PAR2-006): conferir.soma() conta os jogos das fases 'Desempate' entre clubes da edição. 2011/12: o 'Desempate do título' (Destroyers 1-3 Petrolero, 22/04/2012) soma 1 jogo: Petrolero 19 J 34-21 (sem ele 18 J 31-20), Destroyers 19 J (18). 2024: o 'Desempate departamental' (semifinais, finais e 3º lugar departamentais de Cochabamba, La Paz, Potosí e Tarija, 26 jogos) soma só para quem também tem jogos nacionais: ABB 22 J (20), Real Potosí 16 (14), Municipal Tiquipaya 15 (14), Amanecer 15 (14), Deportivo FATIC 16 (14), Wilstermann Cooperativas 16 (14); os outros 10 clubes desses jogos (Millonarios, Enrique Happ, El Tejar, Sporting Coroico, Río San Juan Humi, Luis Pavía, García Agreda, Olimpia Chaco Petrolero, Universitario de Tarija, Ciclón) não somam. E a fase vem depois da promoção na ordem (junho depois de dezembro: varredura 'fase fora de ordem').",
  "Plano de coleta 2.2 (docs/coleta/plano-de-coleta.md): fase 'Desempate' fica fora da tabela; RC5-137 (recado-rc6-2026-12-15.md, Agente 4). | SUGESTÃO: soma() sem as fases 'Desempate' (como na par-2); em 2024 os mata-matas departamentais ou entram para todos (renomear para 'Mata-mata departamental', fora do prefixo 'Desempate') ou para nenhum; ordem da fase antes da 'Segunda fase'; fonte: " + RS + "bol2024.html (l.1170-1351); mexer em: coleta/bol-2/conferir.py soma() e coleta/bol-2/importar.py montar() (calc) e a ordem em fases.csv.",
  RS + "bol2024.html ; " + RS + "bol2012.html", "media")

a("B classificação (punições e bônus)", "2012/13; 2013/14; 2014/15; 2016/17; 2021; 2023; 2024", "Sport Boys Warnes, Flamengo de Sucre, Huayna Potosí Palcoco e outros",
  "ajuste_pontos = 0 nas 665 linhas. As tabelas publicadas do pacote têm pontos diferentes da conta 3V+E em 9 linhas e nada disso chega à classificação: 2012/13 hexagonal Sport Boys Warnes 19 (conta 17) e Flamengo de Sucre 1 (conta 4); 2023 grupo 4 Huayna Potosí Palcoco gravado com 2 pts (a página diz '-2 [-3]': o sinal de menos se perdeu); sem nota: 2013/14 Municipal Tiquipaya 11 (9), 2014/15 Guabirá 16 (15), 2016/17 Atlético Bermejo 5 (4), 2021 Atlético La U de Padilla 2 (1), 2024 grupo 9A García Agreda e Comercio Bermejo 11 (10). Também o jogo Flamengo 1-1 Sport Boys (09/03/2013) está como empate comum.",
  "RSSSF bol2013 l.1041-1051: 'the match Flamengo-Sport Boys finished 1-1 and counted as a draw but Sport Boys were awarded 3 points and Flamengo 0 as Flamengo used too many foreign players; in addition, Flamengo had 2 more points deducted' (o Soccerway dá 0-3); bol2023 l.1317 'Huayna Potosí Palcoco 8 0 0 8 7-42 -2 [-3]'. | SUGESTÃO: 2012/13 Sport Boys Warnes ajuste +2 e Flamengo de Sucre -3 (com a nota; o jogo de 09/03/2013 com observação 'pontos ao Sport Boys'); 2023 Huayna Potosí Palcoco -3 (ler o sinal de menos na tabela); os +1/+2 sem nota: conferir numa 3ª fonte (a Wikipédia es da temporada) antes de aplicar; fonte: " + RS + "bol2013.html ; mexer em: coleta/bol-2/explicacoes.py (CORRIGE/ajustes) e o leitor de tabelas (coleta/bol-2/ler_rsssf.py, pontos negativos).",
  RS + "bol2013.html ; " + RS + "bol2023.html", "media")

a("C placar (2012/13, dúvida resolvida pela 3ª fonte)", "2012/13", "Universitario de Cochabamba x Guabirá; Ciclón x García Agreda",
  "Universitario de Cochabamba 3-1 Guabirá (25/11/2012) e Ciclón 0-0 García Agreda (18/11/2012), da Wikipédia; a coleta escolheu o placar que a RSSSF marca com '?' (EXPLICACOES de 2012/13) e por isso 4 linhas da tabela da RSSSF não fecham.",
  "Soccerway (Nacional B 2012/13, resultados): Universitario Cochabamba 1-2 Guabira e Ciclon 2-2 Garcia Agreda, iguais à RSSSF (bol2013 l.958 '1-2 [3-1?]' e l.1004 '2-2 [0-0?]'); com 1-2 e 2-2 as tabelas dos grupos B e C da RSSSF (l.982 e l.1030) fecham. São 2 fontes contra 1. | SUGESTÃO: 1-2 e 2-2 (e a EXPLICACOES de 2012/13 reescrita); fonte: " + SW + "nacional-b-2012-2013/results/ ; mexer em: coleta/bol-2/explicacoes.py (EXPLICACOES/CORRIGE de 2012/13; a fase de grupos fica com a Wikipédia, mas estes 2 jogos com a RSSSF).",
  SW + "nacional-b-2012-2013/results/ ; " + RS + "bol2013.html", "media")

a("C placar (semifinal de 2020)", "2020", "Real Tomayapo x Fancesa",
  "Semifinal, volta, 20/12/2020: Real Tomayapo 0-1 Fancesa, pênaltis 5-4 (Wikipédia es: o campo 'resultado = 0:1').",
  "RSSSF bol2020 l.705 'Real Tomayapo 2-1 Fancesa [5-4 pen]'; Soccerway 20/12/2020 Tomayapo 3-1 Fancesa (o feed soma 1 gol ao vencedor dos pênaltis); a própria página da Wikipédia dá os gols Javier Martínez 67' e Matías Vicedo 90+4' (Tomayapo) e Ronald Gallegos 58' (Fancesa), e pênaltis só existem se a série empatou. | SUGESTÃO: Real Tomayapo 2-1 Fancesa, pênaltis 5-4; fonte: " + RS + "bol2020.html ; mexer em: coleta/bol-2/explicacoes.py (CORRIGE, ('2020', 'wikipedia:es_2020:...')).",
  RS + "bol2020.html ; " + SW + "copa-simon-bolivar-2020/results/ ; " + WES.format(2020), "media")

a("C jogo faltando (promoção de 2024)", "2024", "Real Oruro x Royal Pari",
  "Desempate da promoção 2024: só a ida (Royal Pari 4-0 Real Oruro, 21/12/2024); fases.csv diz 'jogo_unico'. O Real Oruro (vice) aparece promovido sem jogo que explique: na tela, perdeu a única partida por 4-0.",
  "RSSSF bol2024 l.1100-1107: 'Second Leg [Dec 23] Totora Real Oruro abd Royal Pari [abandoned at 3-0 in 81', Royal Pari walked off] ... NB: CD Totora Real Oruro promoted, Royal Pari relegated'; Wikipédia es 2024 (Play-off de ascenso, vuelta 23/12, 'Abandonado', gols Bravo 9', Pérez 34' contra, Gustavo Ribeiro 38'). | SUGESTÃO: incluir Real Oruro 3-0 Royal Pari em 23/12/2024 com resultado_especial 'abd' e observação 'abandonado aos 81', o Royal Pari saiu de campo; Real Oruro promovido'; fase 'ida_volta'; fonte: " + RS + "bol2024.html ; mexer em: coleta/bol-2/explicacoes.py (EXTRAS de 2024) ou o leitor da Wikipédia (resultado 'Abandonado' é descartado).",
  RS + "bol2024.html ; " + WES.format(2024), "media")

a("C jogo faltando (2019)", "2019", "Deportivo Fortaleza x Independiente Petrolero",
  "Conferência de 2019: Independiente Petrolero e Deportivo Fortaleza com 1 jogo a menos que a tabela da RSSSF ('faltam 1 jogo(s) do clube na página').",
  "Soccerway (Copa Simón Bolívar 2019, rodada 5, 18/08/2019): Deportivo Fortaleza 2-1 Independiente Petrolero. Com ele as duas linhas da RSSSF fecham (bol2019 l.1247: Independiente 14 J 7 V 43-21; Fortaleza 14 J 1 V 10 D 14-62): os gols de campo contam e a vitória foi dada ao Independiente (resultado de mesa). | SUGESTÃO: incluir o jogo de 18/08/2019, placar de campo 2-1, resultado_especial 'awd' a favor do Independiente Petrolero, com as duas fontes; fonte: " + SW + "copa-simon-bolivar-2019/results/ ; mexer em: coleta/bol-2/explicacoes.py (EXTRAS de 2019).",
  SW + "copa-simon-bolivar-2019/results/ ; " + RS + "bol2019.html", "media")

a("C mando e data (mata-mata de 2026)", "2026", "30 jogos de oitavas, quartas, semifinal e final",
  "Os 30 jogos do mata-mata de 2026 vêm só do chaveamento da Wikipédia, sem data e com 'mando presumido' (está marcado na observação). O mando presumido está invertido em 21 dos 30 (ex.: oitavas Ciudad Nueva Santa Cruz x Mineros Potosí; quartas Integración del Norte San Juan x Empresa Minera Huanuni; semifinal San Martín de Yacuiba x Mineros Potosí).",
  "Soccerway (Copa Simón Bolívar 2026, resultados) tem os 30 jogos com data e mando (10/10 a 05/12/2026); os placares batem em 30 de 30. Lista em revisao/BOL2/sw_saida.txt (linhas '2026 mando' e '2026 sem data no pacote'). | SUGESTÃO: datas e mandos do Soccerway nos 30 jogos (observação 'data e mando: Soccerway'), tirando o 'mando presumido'; fonte: " + SW + "copa-simon-bolivar-2026/results/ ; mexer em: coleta/bol-2/wikipedia_jogos.py _chaveamento() (ou EXTRAS/CORRIGE em explicacoes.py com as datas).",
  SW + "copa-simon-bolivar-2026/results/", "media")

a("C datas (leitor da Wikipédia e mata-mata sem data)", "2024; 2025", "quartas, semifinais e final de 2024; mata-mata de 2025",
  "2024: os 14 jogos das quartas, semifinais e final (Wikipédia) ficaram sem data: a página escreve '{{fecha|1|12|}}' (sem o ano) e _data_ano() só aceita '{{fecha|d|m|aaaa}}'. 2025: os 30 jogos do mata-mata (RSSSF, que não dá as datas) sem data. Também nenhuma hora é lida, embora a Wikipédia dê ('15:00 (UTC-4)').",
  "Wikipédia es 2024 l.834-1001 ('fecha = {{fecha|6|11|}}' ... final {{fecha|1|12|}}); Soccerway 2024 e 2025 dão as 44 datas (ex.: final de 2024 Real Oruro 2-0 ABB em 28/11 e ABB 3-0 Real Oruro em 01/12/2024). | SUGESTÃO: em _data_ano() aceitar o ano vazio ('\\{\\{fecha\\|(\\d{1,2})\\|(\\d{1,2})\\|(\\d{4})?') com o ano da temporada; 2025 pelas datas do Soccerway (com a fonte no jogo); fonte: " + SW + "copa-simon-bolivar-2024/results/ ; mexer em: coleta/bol-2/wikipedia_jogos.py _data_ano() (o mesmo leitor da ven-2: conferir lá) e explicacoes.py (2025).",
  WES.format(2024) + " ; " + SW + "copa-simon-bolivar-2024/results/ ; " + SW + "copa-simon-bolivar-2025/results/", "media")

a("C datas diferentes do Soccerway", "2012/13; 2013/14; 2014/15; 2017", "6 jogos (lista em revisao/BOL2/sw_saida.txt)",
  "6 datas a mais de 1 dia do Soccerway, todas da Wikipédia (mais 4 em 2023 e 2026 entre clubes que se enfrentaram 3 ou 4 vezes no ano, onde o pareamento pode estar errado). Em 2013/14 duas datas trocadas criam o PSJ La Palmera com 2 jogos em 15/11/2013 (varredura): Universidad Cruceña 9-0 Municipalidad de Yacuiba em 18/11 e PSJ La Palmera 0-2 Universitario de Pando em 29/11.",
  "Soccerway: Universidad Cruceña 9-0 Yacuiba em 29/11/2013, PSJ 0-2 Universitario de Pando em 18/11/2013, Yacuiba 1-7 PSJ em 13/11/2013; 2012/13 Flamengo 0-0 Oruro Royal 04/04/2013 (pacote 23/03); 2014/15 Universitario de Beni x Real Mapajo 05/11/2014 (30/11); 2017 Flamengo x Ciclón 10/11 (12/11). | SUGESTÃO: 2013/14 trocar as duas datas (resolve o PSJ com 2 jogos no dia); as outras com a data do Soccerway onde a Wikipédia não tem a data na ficha do jogo; fonte: " + SW + "nacional-b-2013-2014/results/ ; mexer em: coleta/bol-2/explicacoes.py (CORRIGE).",
  SW + "nacional-b-2013-2014/results/", "baixa")

a("C mandos diferentes do Soccerway (fora de 2026)", "2012/13; 2013/14; 2017; 2018; 2022; 2023", "10 jogos",
  "10 jogos com o mando contrário ao do Soccerway, mesma data e mesmo placar: 2012/13 cinco do grupo A (Vaca Díez x Universitario de Beni 07/11, Real Santa Cruz x Real Mamoré 07/11, Real Santa Cruz x Vaca Díez 05/11, Real Santa Cruz x Universitario de Beni 01/11, Sport Boys x Vaca Díez 01/11/2012); 2013/14 García Agreda x Ciclón 20/10; os jogos extras das finais de 2017 (20/12) e 2018 (18/12), a final única de 2022 (24/11, campo neutro?); 2023 Universidad Cruceña x River 66.",
  "Soccerway (lista em revisao/BOL2/sw_saida.txt, linhas 'mando'). Uma fonte contra outra; nos jogos extras e na final única o campo pode ser neutro. | SUGESTÃO: conferir os 5 de 2012/13 na RSSSF (bol2013, grupo A) antes de trocar; nas finais, observação 'campo neutro' se a 3ª fonte confirmar; fonte: " + SW + "nacional-b-2012-2013/results/ ; mexer em: coleta/bol-2/explicacoes.py (CORRIGE).",
  SW + "nacional-b-2012-2013/results/", "baixa")

a("C placares e pênaltis (fonte única x Soccerway)", "2012/13 a 2024", "16 jogos e 6 séries de pênaltis",
  "Placares diferentes do Soccerway sem 3ª fonte em 16 jogos (ex.: 2013/14 García Agreda 0-3 e 3-0 Petrolero, onde a tabela da RSSSF fecha com o pacote: o pacote está certo; 2017 Quebracho 3-0 Atlético Sucre x 2-0; 2023 San Antonio Bulo Bulo 5-2 Ciudad Nueva x 5-3). Pênaltis: faltam em 3 jogos que vieram da Wikipédia (2018 Independiente Petrolero 4-1 Mariscal Sucre [2-3 pen]; 2019 Palmaflor 3-1 Real Santa Cruz [3-4 pen] e Real Tomayapo 2-1 Real Santa Cruz [2-4 pen], RSSSF); e aparecem nas duas pernas em 3 séries (2020 Cochabamba FC x Stormers San Lorenzo, 2021 Mojocoya x García Agreda, 2022 Stormers x Enrique Happ), como a RSSSF escreve, mas o Soccerway só tem na volta.",
  "Soccerway (lista em revisao/BOL2/sw_saida.txt); RSSSF bol2018 l.1155, bol2019 l.1263 e l.1277, bol2020 l.670 e 678. | SUGESTÃO: os 3 pênaltis que faltam pela RSSSF; tirar os pênaltis da ida nas 3 séries; os 16 placares só com 3ª fonte (manter); fonte: " + RS + "bol2019.html ; mexer em: coleta/bol-2/explicacoes.py (CORRIGE) e importar.py (na fase que vem da Wikipédia, os pênaltis da RSSSF do mesmo jogo).",
  SW + "copa-simon-bolivar-2019/results/ ; " + RS + "bol2019.html", "baixa")

a("E clube (homônimo juntado)", "2021", "San José",
  "2021, 1ª fase, grupo E (Oruro): 'San José (Oruro)' da RSSSF ligado ao Club San José de Oruro (bol-1), que jogava a 1ª divisão em 2021: o clube aparece nas duas divisões no mesmo ano (6 J, 0 pts na bol-2).",
  "Wikipédia es 2021 (l.143 e nota l.408): 'San José es Oruro de Caracollo ... El Club es un equipo amateur perteneciente a la localidad de Caracollo y que no forma parte del equipo liguero, el Club San José, ni es de su propiedad filial'; campeão interprovincial da AFO 2021. | SUGESTÃO: clube novo 'San José es Oruro' (Caracollo, Oruro) em 2021; fonte: " + WES.format(2021) + " ; mexer em: coleta/bol-2/clubes_bol2.py (REGRAS_2 e CLUBES_2: 'san jose es oruro' e 'san jose (oruro)' em 2021).",
  WES.format(2021), "media")

a("E clube (cidade errada, dado da bol-1)", "várias", "ABB; Atlético Pompeya; Gualberto Villarroel",
  "clubes.csv (bol-2 e bol-1; banco e site pela bol-1): ABB em Sucre (Chuquisaca); Atlético Pompeya em Santa Cruz de la Sierra; Gualberto Villarroel em San José de Chiquitos (Santa Cruz). A coleta registrou os três como 'dados da bol-1 que a bol-2 contradiz' e não corrigiu.",
  "ABB: sempre no grupo de La Paz (RSSSF bol04 Group A '[La Paz]', bol2023 Grupo 4 (La Paz), bol2024 Grupo 4 (La Paz)); Wikipédia es 2024 'ABB de la Paz', final no Municipal de Villa Ingenio, El Alto. Atlético Pompeya: 'Atlético Pompeya (Beni)' e 'Atletico Pompeya (Trinidad)' na RSSSF (bol98 l.769, bol99); Wikipédia es (ascenso): Departamento del Beni. Gualberto Villarroel: Grupo 5 (Oruro) da RSSSF 2023 (l.1325); Wikipédia es 2023: 'Departamento de Oruro'. | SUGESTÃO: ABB: La Paz (La Paz; El Alto se a coleta achar a sede); Atlético Pompeya: Trinidad (Beni); Gualberto Villarroel: Oruro (Oruro); fonte: " + ASC + " ; mexer em: coleta/bol-1/clubes_bol.py (CLUBES) e recarregar bol-1 e bol-2.",
  ASC + " ; " + RS + "bol2023.html ; " + RS + "bol98.html", "media")

a("E clube (31 de Octubre de 2010)", "2010", "31 de Octubre",
  "2010, grupo A1: o '31 de Octubre-Huanuni [Oruro]' ficou como o 31 de Octubre de La Paz (o da bol-1 de 1966; a regra 'a conferir' de clubes_bol2.py).",
  "RSSSF bol2010 l.1189: '31 de Octubre-Huanuni ... [Oruro]'; Wikipédia es 2010 liga o clube a 'Club Empresa Minera Huanuni'; o artigo desse clube: 'hasta el año 2012 conocido bajo el nombre de 31 de Octubre ... sede en Huanuni (Oruro) ... Fue refundado en 2012' e 'Temporadas en Primera División: 1 (1975)' (o '31 de Octubre de Oruro' da bol-1). Não é o de La Paz. | SUGESTÃO: decisão BOL2-D1 (recomendação: 2010 = '31 de Octubre de Oruro', o clube da bol-1 de 1975, separado do Empresa Minera Huanuni pela refundação de 2012, D-29 a (2)); fonte: https://es.wikipedia.org/wiki/Club_Empresa_Minera_Huanuni ; mexer em: coleta/bol-2/clubes_bol2.py (regra '31 de octubre huanuni').",
  "https://es.wikipedia.org/wiki/Club_Empresa_Minera_Huanuni ; " + RS + "bol2010.html ; " + WES.format(2010), "media")

a("E clube (mesmo clube com dois nomes?)", "1989-2023 (bol-2); 1969-1972 (bol-1)", "Universidad Cruceña x Universidad Santa Cruz",
  "Universidad Cruceña (bol-2, Santa Cruz de la Sierra, campeão de 1990 e vice de 1989 e 1996) e 'Universidad Santa Cruz' (bol-1, 1969-1972) são dois cadastros.",
  "Wikipédia es 'Club Deportivo Universidad Cruceña' (clube da UAGRM, Santa Cruz de la Sierra, fundado em 24/04/1954): 'Temporadas en Primera División: 1 (1972)' e participações na Copa Simón Bolívar 1989, 1990, 1996, 2011-12, 2013-14, 2018 e 2023; subcampeão 1989 e 1996. A Wikipédia en também (fundado em 1954). | SUGESTÃO: decisão BOL2-D2 (recomendação: juntar, com 'Universidad Santa Cruz' como nome de época); fonte: https://es.wikipedia.org/wiki/Club_Deportivo_Universidad_Cruce%C3%B1a ; mexer em: coleta/bol-1/clubes_bol.py.",
  "https://es.wikipedia.org/wiki/Club_Deportivo_Universidad_Cruce%C3%B1a", "media")

a("E clube (nome errado na fonte, bol-1)", "1975 (bol-1)", "Francesa x Fancesa",
  "bol-1 1975: clube 'Francesa' (Sucre), cadastro à parte da Fancesa (Sucre) da bol-2.",
  "RSSSF bolhist l.807 '5. Francesa Sucre'; a mesma RSSSF escreve 'Francesa' para a Fancesa em 2013/14 (bol2014 l.892), que a própria coleta já trata como erro (REGRAS_2 'francesa' -> Fancesa, só de 2011 em diante). A Fancesa foi fundada em 10/03/1965 em Sucre (Wikipédia en 'Academia Deportiva Fancesa'). | SUGESTÃO: decisão BOL2-D3 (recomendação: juntar, 'Francesa' = erro de digitação da fonte); fonte: https://en.wikipedia.org/wiki/Academia_Deportiva_Fancesa ; mexer em: coleta/bol-1/clubes_bol.py.",
  "https://en.wikipedia.org/wiki/Academia_Deportiva_Fancesa ; " + RS + "bolhist.html", "baixa")

a("E clube (sem cidade)", "1992; várias", "Universidad Católica (Bolívia); 48 clubes",
  "O vice de 1992, 'Universidad Católica (Bolívia)', está sem cidade e sem departamento; 48 clubes só com o departamento (limite da fonte, dito pela coleta).",
  "Wikipédia es (ascenso), 1992: 'Departamento de La Paz' Universidad Católica. | SUGESTÃO: região La Paz (cidade em branco até uma 2ª fonte); os 48: tentar a ficha dos clubes nas páginas da Wikipédia es das temporadas (tabela 'Equipos participantes' com a cidade) e o Soccerway; fonte: " + ASC + " ; mexer em: coleta/bol-2/clubes_bol2.py (CLUBES_2).",
  ASC, "baixa")

a("D artilheiros", "várias", "",
  "Artilheiro só em 3 edições: 2006 Aldo Peña e Juan Maraude, 8 (contagem dos gols com autor), 2010 Derlis Miguel Paredes 8 (contagem), 2015/16 Francescoly Bejarano 12 (ficha da Wikipédia).",
  "Wikipédia es (ascenso), coluna 'Goleador': 1996 Víctor Hugo Antelo 14; 2003 Ronald Justiniano 14; 2006 Juan Maraude 15; 2009 Gonzalo Acosta 16; 2010 Derlis Paredes 8; 2011/12 Gróber Cuéllar 9; 2012/13 Juan Maraude; 2013/14 Josué de Souza; 2014/15 Leandro Vogliotti 16; 2015/16 Francescoly Bejarano 12; 2016/17 Matías Vicedo 10; 2017 Anderson Gonzaga 15; 2018 Primo Romero 15; 2019 Juan Carlos Silos 16; 2020 Maximiliano Martínez 13; 2021 Adalid Aceituno 14; 2022 Thabiso Brown 12; 2023 Roler Ferrufino 19; 2024 Ulises Navarro 25. Conferem com o pacote 2010 e 2015/16; 2006 diverge (8 empatados x Maraude 15, talvez com a etapa departamental). | SUGESTÃO: pela D-75 (duas fontes que se conferem): manter 2010 e 2015/16; 2006 sem artilheiro (ou com nota) até a 2ª fonte; as outras 17 com a 2ª fonte (ficha 'goleador' da página es de cada temporada, que a coleta já baixou, ou a 'list of topscorers' da RSSSF); fonte: " + ASC + " ; mexer em: coleta/bol-2/campeoes_wiki.py (artilheiros) e importar.py.",
  ASC, "media")

a("A finais de 1989-1997 (fonte nova)", "1989-1997", "",
  "1989-1997 sem jogos (só campeão e vice da lista da RSSSF).",
  "Wikipédia es (ascenso) dá o placar das duas partidas da final de cada ano (1989 2:0 0:0; 1990 2:0 0:0; 1991 2:4 2:0 e 3:0 na prorrogação; 1992 4:0 3:1; 1993 6:0 3:1; 1994 0:3 5:0; 1995 2:1 5:1; 1996 2:2 4:2; 1997 6:2 2:1), sem data e sem mando, e 'Renunció al ascenso' em 1989-1992. | SUGESTÃO: só se o Guilherme quiser jogos sem data e com mando presumido (como 2026): fica como fonte para a coleta; ao menos a nota 'renunciou ao acesso' em 1989-1992 (Enrique Happ e Universidad Cruceña); fonte: " + ASC + " ; mexer em: coleta/bol-2/edicoes.py (observação) ou explicacoes.py (EXTRAS).",
  ASC, "baixa")

a("C fases e grupos", "1998-2000; 2006-2010; 2024", "",
  "fases.csv: 1998, 1999 e 2000 com 'Primeira/Segunda/Terceira fase' como 'liga, pontos_corridos', mas são rodadas eliminatórias de ida e volta ('First Round [Oct 10 and 17] ... qualify as best losers'); 2006, 2007, 2009 e 2010: o grupo de 6 com duas tabelas de 3 (A1/A2, B1/B2) deixa os 12 jogos entre as metades sem grupo; 2008: as tabelas A1 e A2 gravadas as duas como 'A'; 2024: a promoção como 'jogo_unico' (é ida e volta, BOL2-006).",
  "RSSSF bol98 l.768-798, bol09 (Group A com as tabelas 'Grupo A1' e 'Grupo A2'), bol08. Mesmo tipo do PAR2-007 (acerta_grupos). | SUGESTÃO: 1998-2000 como mata_mata ida_volta; 2006-2010 grupo 'A' (e 'B') para os 18 jogos do grupo, com as sub-tabelas A1/A2 só na conferência; 2008 'A1'/'A2' nas tabelas; fonte: " + RS + "bol98.html ; mexer em: coleta/bol-2/importar.py (tipo das fases, acerta_grupos) e edicoes.py.",
  RS + "bol98.html ; " + RS + "bol09.html", "baixa")

a("C detalhes das finais", "2000; 2009", "Iberoamericana x Aurora; Ciclón x Guabirá",
  "2000: final decidida nos pênaltis 4-2 (RSSSF). 2009: a volta da final Ciclón x Guabirá (03/12/2009) é 'awd' sem placar de campo.",
  "Wikipédia es (ascenso): 2000 '(6:5 pen.)' (a RSSSF bolcuphist também diz [4-2 pen]: fica a RSSSF, sem 3ª fonte); 2009 '2:1 2:3* ... Ciclón perdió el partido de vuelta por hacer actuar cinco jugadores extranjeros' (Wikipédia en 2009: Ciclón 3-2 Guabirá em 04/12). | SUGESTÃO: 2009 observação 'Ciclón venceu 3-2 em campo; vitória dada ao Guabirá (5 estrangeiros)'; 2000 nota da divergência dos pênaltis; fonte: " + ASC + " ; mexer em: coleta/bol-2/explicacoes.py.",
  ASC + " ; https://en.wikipedia.org/wiki/Copa_Sim%C3%B3n_Bol%C3%ADvar_2009", "baixa")

a("F ficha e textos", "", "",
  "Ficha coleta/comum-sulamerica/documentacao/bol-2.md: 'No banco: ainda não; último commit do pacote: nenhum' (a liga já está no banco local, competicao 143, 38 edições e 2.485 jogos iguais ao pacote). Docstrings copiadas de outras ligas: campeoes_wiki.py, conferir.py e wiki_tabelas.py dizem 'per-2'; wikipedia_jogos.py fala da '2ª divisão chilena'.",
  "db/futebol.db (só leitura) x pacote: edições, campeões, jogos e classificação iguais (revisao/BOL2/pacote_x_banco.py). | SUGESTÃO: rodar de novo documentar.py depois do commit e da carga; trocar 'per-2' por 'bol-2' nas docstrings; mexer em: coleta/bol-2/campeoes_wiki.py, conferir.py, wiki_tabelas.py, wikipedia_jogos.py (docstrings) e coleta/comum-sulamerica/documentar.py (rodar).",
  "", "baixa")

a("E clube (Unión Central x Unión Tarija)", "1998-2007 x 2025-2026", "Unión Central; Unión Tarija",
  "Dois cadastros: Unión Central (campeão de 1998) e Unión Tarija (2025-2026). O Soccerway chama o Unión Tarija de 'Central Union' e a Wikipédia es liga o Unión Central de 1998 ao artigo do Unión Tarija.",
  "Wikipédia es 'Club Unión Tarija': 'fundado el 8 de abril de 1980 bajo el nombre de Club Unión Central, siendo refundado en 2008'; 'se decide que desaparezca Unión Central Tarija y ... se refunda el club con nombre de club Unión Tarija'. Refundação = outro clube (D-29 a (2)): separados está certo.",
  "https://es.wikipedia.org/wiki/Club_Uni%C3%B3n_Tarija", "baixa", sit="nao-e-erro")

a("B rebaixados e regex (PAR2-002/003)", "1998-2026", "",
  "Nenhum 'rebaixado' marcado e nenhuma nota 'Relegation' na classificação.",
  "Na Copa Simón Bolívar e na Nacional B não há rebaixamento da etapa nacional (os clubes voltam às ligas departamentais; o 'Relegated'/'Relegation Playoff' das páginas é da 1ª divisão). Os defeitos PAR2-002/003 não se aplicam. Acesso conferido: o campeão de 1993-2025 (menos Enrique Happ e Universidad Cruceña, que renunciaram em 1989-1992) está na bol-1 seguinte, e quem venceu a promoção também (1995 Chaco Petrolero, 1999 Mariscal Braun, 2003 Real Santa Cruz, 2011/12 Jorge Wilstermann, 2012/13 Sport Boys, 2013/14 Petrolero, 2019-2024 o vice); nenhum clube nas duas divisões no mesmo ano, fora o BOL2-013.",
  RS + "bolcuphist.html ; " + ASC, "baixa", sit="nao-e-erro")

with open(S / "achados_BOL2.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    w.writerows(A)
from collections import Counter
print(len(A), Counter((x[8], x[10]) for x in A))
