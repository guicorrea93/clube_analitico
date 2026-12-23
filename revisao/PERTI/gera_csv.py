"""Grava os achados da 1ª revisão da letra b (23/12/2026), um CSV por prefixo, em SCRATCH/RC6/achados_<PREFIXO>.csv.
Uso: python -I revisao/PERTI/gera_csv.py <SCRATCH/RC6>"""
import csv, sys, os
CAB = "id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(",")
SC = "coleta-sulamerica"
A = {}
def ach(p, comp, item, ed, clube, painel, fonte_diz, fonte, grav, situ="aberto", quem=SC):
    A.setdefault(p, []).append([None, comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem, situ])

# ---------------- per-torneo-inca
ach("PERTI", "per-torneo-inca", "B classificação (punição)", "2014", "Cienciano",
    "PACOTE (fora do site): classificacao_final 2014: Cienciano 15º, 14 j 3V 2E 9D, 11 pts, ajuste_pontos 0; San Simón 16º com 9 pts. O tabelas_publicadas.csv tem os 7 pts (-4) e o texto da edição fala da punição",
    "RSSSF peru2014 (Torneo del Inca, grupo B): 'Cienciano ... 7 [-4]' (2+2 pontos tirados por dívida com o sindicato, 14/05 e 31/05) e 'Cienciano will begin Apertura Tournament with -3 points for finishing last (overall) in the Torneo del Inca'; Wikipédia en 2014 Torneo del Inca: startpoints_CIE=-4. Com o -4, Cienciano 7 pts fica abaixo do San Simón (9) | SUGESTÃO: ajuste_pontos -4 no Cienciano 2014 (pontos 7) e posição 16 (San Simón 15); fonte: https://www.rsssf.org/tablesp/peru2014.html ; mexer em: coleta/comum-sulamerica/copa_rsssf.py (a classificação calculada não leva o '[-N]' das tabelas publicadas para o ajuste_pontos; mesmo defeito do CH-015/BOL2-003 nas ligas) ou, se for só este caso, um ajuste na configuração coleta/per-torneo-inca/importar.py",
    "https://www.rsssf.org/tablesp/peru2014.html ; https://en.wikipedia.org/wiki/2014_Torneo_del_Inca", "media")
ach("PERTI", "per-torneo-inca", "C finais (prorrogação)", "2014", "Alianza Lima; Universidad San Martín",
    "PACOTE: final 21/05/2014 Alianza Lima 3-3 Universidad San Martín, pênaltis 5-3, observação vazia (os gols de 111 e 113 estão no gols.csv, mas nada diz que houve prorrogação)",
    "RSSSF peru2014: 'Alianza Lima 3-3 Univ. San Martín de P. [aet, 5-3 pen]'; Wikipédia en: score 3–3, aet=yes | SUGESTÃO: observação 'prorrogação (2-2 no tempo normal)'; fonte: https://en.wikipedia.org/wiki/2014_Torneo_del_Inca ; mexer em: coleta/comum-sulamerica/copa_rsssf.py (o rsssf_sul já devolve 'prorrogacao' no jogo lido, mas o importador das copas não o usa; quando o 'aet' vem dentro do colchete dos pênaltis ele some, e quando vem só '[aet]' vai cru para a observação: ver URUSC-001)",
    "https://www.rsssf.org/tablesp/peru2014.html ; https://en.wikipedia.org/wiki/2014_Torneo_del_Inca", "baixa")
ach("PERTI", "per-torneo-inca", "D autores (sublinhado no nome)", "2011; 2014; 2015", "Sport Huancayo; Universidad San Martín; outros",
    "PACOTE: 14 gols com '_' no nome: 'Antonio Meza_Cuadra' (9), 'Meza_Cuadra' (2011-0013), 'Juan Gonzales_Vigil' (2014-0039, 2015-0029), 'Gerardo Vonder_Putten' (2014-0054), 'Saco_Vertiz' (2011-0007). O mesmo está NO BANCO na per-1: 65 gols com '_' (ex.: 'Anrtonio Meza_Cuadra')",
    "A RSSSF do Peru liga os sobrenomes compostos com '_' (Meza Cuadra, Gonzales Vigil, Vonder Putten, Saco Vertiz) | SUGESTÃO: trocar '_' por espaço no nome do autor; fonte: https://www.rsssf.org/tablesp/peru2014.html ; mexer em: coleta/per-1/autores.py (separar(), usado pela per-1 e pelas quatro copas do Peru via coleta/per-copa-liga/copas_per.py); lista: revisao/PERTI/autores_lixo.py",
    "https://www.rsssf.org/tablesp/peru2014.html", "baixa")
ach("PERTI", "per-3", "E clubes (cadastro duplicado)", "2007; 2012", "Sporting Pizarro",
    "PACOTE per-3 (fora do site): 'Sport Pizarro' (2007, oitavas x Sport Vallejo 2-2 e 0-1) e 'Sporting Pizarro' (Tumbes, 2012) são dois cadastros; o per-torneo-inca 2011 usa 'Sporting Pizarro'",
    "Wikipédia es 'Club Sporting Pizarro' e en 'Sporting Pizarro': na Copa Perú 2007 o Sporting Pizarro (Tumbes) chegou à Etapa Nacional e caiu diante do Sport Vallejo (2-2 em Tumbes, 0-1 fora): é o 'Sport Pizarro' da RSSSF copaperu07 | SUGESTÃO: 'Sport Pizarro' 2007 = 'Sporting Pizarro' (um cadastro, Tumbes); fonte: https://es.wikipedia.org/wiki/Club_Sporting_Pizarro ; mexer em: coleta/per-3 (dicionário de clubes do Peru, clubes_per.py ou o da per-3)",
    "https://es.wikipedia.org/wiki/Club_Sporting_Pizarro ; https://en.wikipedia.org/wiki/Sporting_Pizarro", "baixa")
ach("PERTI", "per-torneo-inca", "E clubes (clube novo)", "2011", "Pedro Anselmo Bazalar",
    "PACOTE: clube novo 'Pedro Anselmo Bazalar' (Huacho, Lima), 1 jogo (16-avos 2011, 0-1 César Vallejo)",
    "Wikipédia en 'Pedro Anselmo Bazalar de Huacho': Club Social Deportivo Pedro Anselmo Bazalar Enriquez, fundado em 09/07/2003, Huacho, Liga Distrital de Huacho 2011, eliminado pela César Vallejo nos 16-avos do Torneo Intermedio 2011. No banco e em todos os pacotes per-* não há outro nome dele; o único clube de Huacho no banco é o Juventud La Palma (outro clube, 1980-1994). É clube novo de fato | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/Pedro_Anselmo_Bazalar_de_Huacho ; https://en.wikipedia.org/wiki/2011_Torneo_Intermedio", "baixa", "nao-e-erro")
ach("PERTI", "per-torneo-inca", "A competição à parte (duplicação)", "2014; 2015", "",
    "PACOTE: Torneo del Inca 2014 e 2015 como competição à parte; a per-1 2014 e 2015 só tem Apertura, Clausura e play-off",
    "0 jogos do pacote no banco nem nos pacotes per-* (mesma data e mesmo par: revisao/PERTI/dup_pacotes.py e varredura_pacote.py); Wikipédia en 2015 Torneo Descentralizado: 'The aggregate table will consist of the results of only the Torneo Apertura and Torneo Clausura' e 'the previous season's Torneo del Inca was not part of the national championship' | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/2015_Torneo_Descentralizado ; https://en.wikipedia.org/wiki/2014_Torneo_Descentralizado", "baixa", "nao-e-erro")
ach("PERTI", "per-torneo-inca", "C placares (2ª fonte)", "2014; 2015", "Cusco FC; Sporting Cristal; San Simón; Melgar; Universidad San Martín; Cienciano; Universitario",
    "PACOTE: 2014-0002 Cusco FC 1-1 Sporting Cristal, 2014-0101 Cusco FC 1-0 San Simón, 2014-0051 Melgar 2-0 USM, 2014-0032 Cienciano 1-0 Universitario",
    "A matriz da Wikipédia en (2014) dá 1-0, 1-1, 2-1 e 2-1, mas as tabelas da própria en (15 de 16 linhas) e da RSSSF fecham com o pacote; as linhas en de Universitario 2014 (12-14) e Melgar 2015 (14-15) não fecham com as dos adversários: erro da en | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/2014_Torneo_del_Inca ; https://en.wikipedia.org/wiki/2015_Torneo_del_Inca", "baixa", "nao-e-erro")

# ---------------- per-copa-liga
ach("PERCL", "per-copa-liga", "C datas (semifinal)", "2026", "Alianza Atlético; Sport Boys",
    "PACOTE: semifinal, volta: 06/10/2026 Alianza Atlético 3-0 Sport Boys (RSSSF)",
    "Wikipédia en 2026 Copa de la Liga (Peru): '5 October 2026, 15:00', Estadio Campeones del 36, Sullana; Diário Correo (notícia do jogo) atualizada em 06/10/2026 18:57 sem dizer o dia; sem 3ª fonte decisiva | SUGESTÃO: conferir com a súmula da Liga de Fútbol Profesional ou a ESPN antes de mexer; fonte: https://en.wikipedia.org/wiki/2026_Copa_de_la_Liga_(Peru) ; mexer em: coleta/per-copa-liga/copas_per.py (troca de data, se confirmada)",
    "https://en.wikipedia.org/wiki/2026_Copa_de_la_Liga_(Peru) ; https://diariocorreo.pe/deportes/alianza-atletico-goleo-3-0-al-sport-boys-y-clasifico-a-la-gran-final-copa-caliente-noticia/", "baixa")
ach("PERCL", "per-copa-liga", "D autores (fonte nova)", "2026", "",
    "PACOTE: 2 de 168 gols com autor (só a final); sem artilheiro",
    "A Wikipédia en 2026 Copa de la Liga (Peru) traz os autores em quase todos os jogos (148 marcas de gol) e a tabela de goleadores (David Camacho, UTC, e Fernando López, Bentín Tacna Heroica, 4 gols) | SUGESTÃO: ler os autores da en (conferindo a soma com o placar) e, com uma 2ª fonte que confira (D-75), o artilheiro; fonte: https://en.wikipedia.org/wiki/2026_Copa_de_la_Liga_(Peru) ; mexer em: coleta/per-copa-liga/copas_per.py (extras da Wikipédia)",
    "https://en.wikipedia.org/wiki/2026_Copa_de_la_Liga_(Peru)", "baixa")
ach("PERCL", "per-copa-liga", "C final (minuto e mando)", "2026", "Sporting Cristal; Alianza Atlético",
    "PACOTE: final 15/11/2026 Alianza Atlético 0-2 Sporting Cristal (prorrogação), gols de Lutiger 94 e González 117 (Wikipédia es)",
    "Wikipédia en: Sporting Cristal 2–0 Alianza Atlético, aet, Lutiger 94, Santiago González 114, Estadio Mansiche; a RSSSF também põe o Cristal primeiro. Campo neutro: o mando não pesa | SUGESTÃO: conferir o minuto do 2º gol (114 x 117) numa 3ª fonte; o mando pode ficar; fonte: https://en.wikipedia.org/wiki/2026_Copa_de_la_Liga_(Peru) ; mexer em: coleta/per-copa-liga/copas_per.py",
    "https://en.wikipedia.org/wiki/2026_Copa_de_la_Liga_(Peru)", "baixa")
ach("PERCL", "per-copa-liga", "A/C conferência geral", "2026", "",
    "PACOTE: 59 jogos, campeão Sporting Cristal, vice Alianza Atlético, 34 clubes (Liga1 + Liga2)",
    "Wikipédia en: os 59 jogos casam (57 iguais; as 2 diferenças nos achados acima), 39 de 40 linhas das tabelas de grupo iguais (a da Universidad San Martín na en, 6-6, não fecha com os jogos 2-2 e 3-4); campeão e vice batem com a lista da en; nenhum jogo repetido na per-1/per-2; os 34 clubes já estão no banco com a mesma cidade | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/2026_Copa_de_la_Liga_(Peru) ; https://en.wikipedia.org/wiki/Copa_de_la_Liga_Peruana", "baixa", "nao-e-erro")

# ---------------- per-copa-bicentenario
ach("PERCB", "per-copa-bicentenario", "D artilheiro", "2021", "César Vallejo",
    "PACOTE: 2021 sem artilheiro (58 de 62 gols com autor, abaixo dos 95%)",
    "A RSSSF dá Yorleys Mena (César Vallejo) com 3 e a Wikipédia en 2021 Copa Bicentenario põe a César Vallejo em 1º com 3 gols: duas fontes que se conferem (D-75) | SUGESTÃO: artilheiro 2021 Yorleys Mena, César Vallejo, 3; fonte: https://en.wikipedia.org/wiki/2021_Copa_Bicentenario ; mexer em: coleta/per-copa-bicentenario/importar.py (artilheiro pela fonte quando a contagem não fecha)",
    "https://en.wikipedia.org/wiki/2021_Copa_Bicentenario ; https://www.rsssf.org/tablesp/peru2021.html", "baixa")
ach("PERCB", "per-copa-bicentenario", "C consertos de 2021 e mando", "2019; 2021", "Atlético Grau; Carlos Mannucci; Cusco FC; Binacional",
    "PACOTE: semifinal 04/07/2021 Atlético Grau 2-2 Carlos Mannucci (Mannucci 5-3 pen) e 16-avos 11/06/2021 Cusco FC 1-1 Binacional (5-3 pen), trocados sobre a RSSSF",
    "Wikipédia en 2021 Copa Bicentenario confirma os dois (2-2 e 5-3); os 29 jogos de 2021 e os 59 de 2019 casam com a en em placar, data e pênaltis; a en inverte o mando de 21 jogos de 2021 e da final de 2019, todos em campo neutro (Lima e Callao) | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/2021_Copa_Bicentenario ; https://en.wikipedia.org/wiki/2019_Copa_Bicentenario", "baixa", "nao-e-erro")
ach("PERCB", "per-copa-bicentenario", "A competição à parte e clubes", "2019; 2021", "Deportivo Coopsol; Los Chankas",
    "PACOTE: Copa Bicentenario 2019 ('Torneo Intermedio' entre o Apertura e o Clausura da Liga1) à parte; Cultural Santa Rosa = Los Chankas; 'Deportivo Coopsol' (Liga2) é o 1 clube novo do teste de carga",
    "0 jogos repetidos no banco e nos pacotes per-*; a Liga1 2019 do banco só tem Apertura, Clausura e play-off; o 'Deportivo Coopsol' é o da per-2 nova (= Deportivo Aviación, decisão de 23/12): no banco de hoje o nome está como apelido do 'Coopsol' de Trujillo, e só passa a casar depois da recarga da per-2 | SUGESTÃO: nada no pacote; carregar a per-copa-bicentenario depois da per-2 nova",
    "https://en.wikipedia.org/wiki/Copa_Bicentenario ; docs/coleta/pedidos-sulamerica.md (23/12)", "baixa", "nao-e-erro")

# ---------------- per-supercopa
ach("PERSC", "per-supercopa", "A escopo (Copa Federación junto)", "2012; 2020", "José Gálvez; Atlético Grau",
    "PACOTE: uma competição com a Copa Federación 2012 e a Supercopa Peruana 2020, como a Wikipédia es as numera (II e III)",
    "A Wikipédia en conta a Supercopa Peruana desde 2020 (ed. 1) e a Copa Federación à parte, mas diz que em 2012 a FPF 'revived the super cup format under the name Copa Federación'. O escopo foi aprovado pelo Guilherme (recado da letra b, 23/12, item 5): sem prova nova, não reabro. Os dois jogos batem com a en (José Gálvez 1-0 Juan Aurich, 09/09/2012, Chimbote; Binacional 0-3 Atlético Grau, 23/01/2020, Callao) | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/Supercopa_Peruana ; https://en.wikipedia.org/wiki/2012_Copa_Federaci%C3%B3n ; https://en.wikipedia.org/wiki/2020_Supercopa_Peruana", "baixa", "nao-e-erro")

# ---------------- bol-copa-liga
ach("BOLCL", "bol-copa-liga", "D autores com lixo", "2023; 2025", "Vaca Díez; Gualberto Villarroel",
    "PACOTE: 2023-0027 (12/07/2023 Always Ready 3-1 Vaca Díez) autor 'Dennis Franklin Pinto 84pen] *League Cup', sem minuto e tipo normal; 2025-0108 (08/11/2025 Gualberto Villarroel 2-2 Real Oruro) autor 'Samuel Galindo 45+11pen', sem minuto e tipo normal",
    "Linha de autores da RSSSF (bol2023 e bol2025, seção da Copa): pênalti de Dennis Franklin Pinto aos 84 e de Samuel Galindo aos 45+11 | SUGESTÃO: 'Dennis Franklin Pinto', 84, penalti; 'Samuel Galindo', 45 + acréscimo 11, penalti; fonte: https://www.rsssf.org/tablesb/bol2023.html ; mexer em: coleta/bol-1/autores.py (acréscimo com 'pen' grudado, '45+11pen') e as trocas de autores de coleta/bol-copa-liga/copas_bol.py (o '] *League Cup' da linha)",
    "https://www.rsssf.org/tablesb/bol2023.html ; https://www.rsssf.org/tablesb/bol2025.html", "baixa")
ach("BOLCL", "bol-copa-liga", "C datas (quartas)", "2026", "Always Ready; The Strongest",
    "PACOTE: quartas, ida: 21/10/2026 Always Ready 1-1 The Strongest (Wikipédia es)",
    "Wikipédia en 2026 Copa Bolivia: 22/10/2026 (Municipal de Villa Ingenio); a RSSSF também dá 22/10 (recado da coleta). Duas fontes contra uma; pode ser jogo noturno com data UTC | SUGESTÃO: conferir com a FBF ou a imprensa (horário local) e, se confirmado, 22/10; fonte: https://en.wikipedia.org/wiki/2026_Copa_Bolivia ; mexer em: coleta/bol-copa-liga/copas_bol.py",
    "https://en.wikipedia.org/wiki/2026_Copa_Bolivia", "baixa")
ach("BOLCL", "bol-copa-liga", "C estádio e cidade (Wikipédia)", "2026", "",
    "PACOTE: os 54 jogos de grupo de 2026 têm o estádio com o nome curto da tabela Fixture e a cidade vazia ('Hernando Siles', 'Félix Capriles', 'Municipal de El Alto', 'Jesús Bermúdez'...), enquanto o mata-mata da mesma edição tem 'Estadio Hernando Siles'/'La Paz', 'Estadio Municipal'/'El Alto' etc.: o mesmo estádio com dois nomes",
    "Wikipédia es 2026 (tabelas Fixture x {{Partido}}) | SUGESTÃO: um nome por estádio e a cidade nos jogos de grupo (mapa estádio -> cidade); fonte: https://es.wikipedia.org/wiki/Copa_de_la_Divisi%C3%B3n_Profesional_2026 ; mexer em: coleta/bol-copa-liga/wiki_copa.py",
    "https://es.wikipedia.org/wiki/Copa_de_la_Divisi%C3%B3n_Profesional_2026", "baixa")
ach("BOLCL", "bol-copa-liga", "A/C conferência geral", "2023; 2025; 2026", "",
    "PACOTE: 3 edições, 306 jogos; campeões Bolívar, Nacional Potosí, Always Ready; vices Jorge Wilstermann, Bolívar, Real Potosí",
    "Wikipédia en: 2023 94 de 94 jogos casam (a matriz da en dá Always Ready 4-2 Independiente, mas a linha da en e a RSSSF fecham com o 3-2; as linhas en de Wilstermann e Tomayapo não fecham com a matriz dela); 2025 os 22 do mata-mata e as 16 linhas de grupo iguais; 2026 62 jogos (1 data nos achados) e 16 linhas iguais; campeões e vices batem; 0 jogos repetidos na bol-1 (banco e pacote); artilheiros 2023 (Da Costa 9, en) e 2025 (Álvarez 16, es) com 2ª fonte | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/2023_Copa_de_la_Divisi%C3%B3n_Profesional ; https://en.wikipedia.org/wiki/2025_Copa_Bolivia ; https://en.wikipedia.org/wiki/2026_Copa_Bolivia", "baixa", "nao-e-erro")

# ---------------- bol-torneo-play-off
ach("BOLPO", "bol-torneo-play-off", "C pênaltis (1ª fase)", "2010", "Bolívar; The Strongest",
    "PACOTE: 20/06/2010 The Strongest 2-0 Bolívar, pênaltis 5-4 para o The Strongest (ida Bolívar 2-0); os dois vão às quartas (Bolívar como melhor perdedor)",
    "Wikipédia en 2010 Liga de Fútbol Profesional Boliviano (Torneo de Invierno, First stage) e en 2010 Club Bolívar season: Bolívar 2–0, 0–2, desempate 4–3 com o Bolívar vencedor (The Strongest em itálico, melhor perdedor); a RSSSF dá '[5-4 pen]' na linha do Strongest. Sem 3ª fonte (soccerway não abriu o placar) | SUGESTÃO: conferir na imprensa (La Razón, Página Siete, 21/06/2010); se a en estiver certa: pênaltis 3-4 (Bolívar) e o Strongest como melhor perdedor; fonte: https://en.wikipedia.org/wiki/2010_Liga_de_F%C3%BAtbol_Profesional_Boliviano ; mexer em: coleta/bol-torneo-play-off/importar.py",
    "https://en.wikipedia.org/wiki/2010_Liga_de_F%C3%BAtbol_Profesional_Boliviano ; https://en.wikipedia.org/wiki/2010_Club_Bol%C3%ADvar_season", "baixa")
ach("BOLPO", "bol-torneo-play-off", "D artilheiros (D-75)", "2008; 2009", "San José; Bolívar",
    "PACOTE: artilheiros 2008 Alex Rodrigo Da Rosa (San José) 6 e 2009 Anderson Aparecido Gonzaga (Bolívar) 6, só pela contagem dos gols da RSSSF",
    "Não achei 2ª fonte (as páginas en das temporadas não trazem goleadores do Play Off; a es só tem a de 2010, que confirma William Ferreira 8). D-75: artilheiro só com duas fontes que se conferem | SUGESTÃO: tirar 2008 e 2009 do artilheiros.csv até haver 2ª fonte; fonte: https://en.wikipedia.org/wiki/2008_Liga_de_F%C3%BAtbol_Profesional_Boliviano ; mexer em: coleta/comum-sulamerica/copa_rsssf.py (artilheiro pela contagem de uma fonte só: exigir a 2ª fonte, como a D-75)",
    "https://en.wikipedia.org/wiki/2008_Liga_de_F%C3%BAtbol_Profesional_Boliviano ; https://en.wikipedia.org/wiki/2009_Liga_de_F%C3%BAtbol_Profesional_Boliviano", "baixa")
ach("BOLPO", "bol-torneo-play-off", "A/B conferência geral, fases e D-02", "2008; 2009; 2010", "",
    "PACOTE: 88 jogos; campeões Real Potosí, Real Potosí, Oriente Petrolero; vices La Paz FC, Bolívar, San José; 'Quartas de final' depois da 'Repescagem: final' (as datas se cruzam)",
    "Wikipédia en (seções Torneo Play Off 2008, play-off 2009 e Torneo de Invierno 2010): todos os confrontos batem por jogo (placar e desempate), menos o do achado acima; campeões e vices batem; a classificação segue a D-02 (semifinalistas, perdedores das quartas, repescagem, 1ª fase) e a regra de pontos dos confrontos só decide quem passa, não muda a ordem; 0 jogos repetidos na bol-1 | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/2008_Liga_de_F%C3%BAtbol_Profesional_Boliviano ; https://en.wikipedia.org/wiki/2009_Liga_de_F%C3%BAtbol_Profesional_Boliviano ; https://en.wikipedia.org/wiki/2010_Liga_de_F%C3%BAtbol_Profesional_Boliviano", "baixa", "nao-e-erro")

# ---------------- chi-copa-liga
ach("CHICL", "chi-copa-liga", "C estádio e cidade (Wikipédia)", "2026", "",
    "PACOTE: cidade = comuna da Wikipédia (Macul, Ñuñoa, La Florida, Las Condes, La Cisterna, La Pintana) e estádio com o nome curto ('Nacional', 'Monumental', 'Municipal'); o Santa Laura aparece como 'Santiago' aqui e como 'Independencia' na chi-supercopa 2025",
    "Wikipédia es (anexos {{Partido}}) | SUGESTÃO: estádio com o nome do cadastro (ex.: 'Estadio Nacional Julio Martínez Prádanos', 'Estadio Monumental David Arellano') e cidade 'Santiago' para as comunas da Grande Santiago, igual nas duas copas; fonte: https://es.wikipedia.org/wiki/Copa_de_la_Liga_de_Chile_2026 ; mexer em: coleta/chi-supercopa/wiki_partido.py",
    "https://es.wikipedia.org/wiki/Copa_de_la_Liga_de_Chile_2026", "baixa")
ach("CHICL", "chi-copa-liga", "A/C/D conferência geral", "2026", "Coquimbo Unido; O'Higgins; Alan Medina Silva",
    "PACOTE: 53 jogos, campeão Coquimbo Unido, vice O'Higgins, artilheiro Luis Riveros 5; Alan Medina com 4 gols nos jogos (3 na tabela de goleadores da es)",
    "Wikipédia en 2026 Copa de la Liga (Chile): os 53 jogos iguais (48 pela matriz, semifinais e final com data, placar e pênaltis), 16 de 16 linhas de grupo, final 14/11/2026 Santa Laura 3-0; artilheiro Riveros 5 (infobox e tabela); a tabela de goleadores da en é a mesma do BeSoccer que a es copia (Medina no grupo dos 3 gols): não é 2ª fonte e não muda o artilheiro | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/2026_Copa_de_la_Liga_(Chile)", "baixa", "nao-e-erro")

# ---------------- chi-supercopa
ach("CHISC", "chi-supercopa", "D artilheiros de jogo único (código comum)", "2013-2026", "",
    "PACOTE: artilheiros.csv lista todos os que marcaram na final de cada edição (2013 2 jogadores com 1 gol, 2015 3, 2019 5...); o mesmo nas outras supercopas da letra b: ecu-supercopa (2020 2, 2021 5, 2023 3, 2026 3), par-supercopa (2021 4, 2024 3), uru-supercopa (2018 4, 2020 6...), ven-supercopa 2025 (2), per-supercopa 2020 (3)",
    "Nenhuma fonte publica artilheiro de supercopa de jogo único; a D-75 pede duas fontes que se conferem | SUGESTÃO: não gravar artilheiro em edição de até 3 jogos (ou só com lista publicada); mexer em: coleta/comum-sulamerica/copa_rsssf.py (geração do artilheiros.csv)",
    "docs/revisao/decisoes-guilherme.md (D-75)", "baixa")
ach("CHISC", "chi-supercopa", "C estádio (RSSSF x Wikipédia)", "2013-2024", "",
    "PACOTE: nas 12 edições da RSSSF o estádio e a cidade só estão na observação ('campo neutro: Estadio Regional Calvo y Bascuñán, Antofagasta'); as colunas estadio e cidade ficam vazias, e em 2025-2026 (Wikipédia) estão nas colunas",
    "Recado de b3df63f7 (item 5): o local dos jogos da RSSSF continua fora do estádio; aqui o estádio vem da Wikipédia e já está no texto. Lista en de finais confirma os 13 estádios | SUGESTÃO: passar o estádio e a cidade da observação para as colunas (os 12 jogos); fonte: https://en.wikipedia.org/wiki/Supercopa_de_Chile ; mexer em: coleta/chi-supercopa/importar.py",
    "https://en.wikipedia.org/wiki/Supercopa_de_Chile", "baixa")
ach("CHISC", "chi-supercopa", "C finais (prorrogação 2014 e 2016)", "2014; 2016", "O'Higgins; Deportes Iquique; Universidad Católica; Universidad de Chile",
    "PACOTE: 2014 O'Higgins 1-1 Deportes Iquique (3-2 pen) e 2016 Universidad Católica 2-1 Universidad de Chile, sem prorrogação (a RSSSF e as páginas en das edições põem 'aet')",
    "Emol e Meganoticias (03/05/2014): 1-1 'en los 90 minutos' e direto aos pênaltis; 2016: os três gols da en são do 1º tempo (42, 44, 45+1), um 2-1 não vai à prorrogação: o 'aet' da en e da RSSSF está errado. As 14 edições batem com a en (campeão, vice, placar, pênaltis, data; 2024 com a data da conclusão, como decidido) | SUGESTÃO: nada",
    "https://www.emol.com/noticias/deportes/2014/05/03/658395/berizzo-se-despide-de-ohiggins-con-el-titulo-de-la-supercopa-tras-vencer-a-iquique.html ; https://www.meganoticias.cl/deportes/ohiggins-se-corono-campeon-de-la-supercopa-2014.html ; https://en.wikipedia.org/wiki/2016_Supercopa_de_Chile", "baixa", "nao-e-erro")

# ---------------- col-supercopa
ach("COLSC", "col-supercopa", "D autores (fonte nova)", "2012-2026", "",
    "PACOTE: 0 de 67 gols com autor (a RSSSF não traz)",
    "As páginas en de cada edição ('<ano> Superliga Colombiana') trazem 57 gols com autor e minuto | SUGESTÃO: ler os autores das 15 páginas en, conferindo a soma com o placar; fonte: https://en.wikipedia.org/wiki/2012_Superliga_Colombiana (e as outras) ; mexer em: coleta/col-supercopa/importar.py (extras ou dicionário de autores)",
    "https://en.wikipedia.org/wiki/Superliga_Colombiana", "baixa")
ach("COLSC", "col-supercopa", "A/C conferência geral", "2012-2026", "",
    "PACOTE: 15 edições, 30 jogos",
    "Wikipédia en (lista e as 15 páginas das edições): 30 de 30 jogos iguais em data, placar e pênaltis; 15 campeões e 15 vices batem; o ano da edição é o do troféu (2021 jogada em outubro de 2021, 2020 em setembro de 2020); 0 jogos repetidos na col-1 e na col-copa | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/Superliga_Colombiana", "baixa", "nao-e-erro")

# ---------------- ecu-supercopa
ach("ECUSC", "ecu-supercopa", "C mando 2020 e 2023 e contorno removido", "2020; 2021; 2023", "Delfín; Aucas; LDU de Quito",
    "PACOTE: 2020 Delfín 1-1 LDU de Quito (4-5 pen) e 2023 Aucas 0-3 Independiente del Valle, mando da Wikipédia es; 2021 final no Estadio Banco Guayaquil, Quito",
    "Wikipédia pt (fonte nova): as páginas de 2020 e 2023 põem o Delfín e o Aucas como mandantes, como a es (a ESPN e a en invertem; campo neutro); a final de 2021 no Banco Guayaquil está na en e no texto da pt (a tabela da pt diz Christian Benítez, que é de 2020). Regressão do b3df63f7: partidas e gols iguais aos de b09e2f83, só o rótulo da fonte do artilheiro mudou ('Wikipédia (es)') | SUGESTÃO: nada",
    "https://pt.wikipedia.org/wiki/Supercopa_do_Equador_de_Futebol ; https://pt.wikipedia.org/wiki/Supercopa_do_Equador_de_Futebol_de_2020 ; https://pt.wikipedia.org/wiki/Supercopa_do_Equador_de_Futebol_de_2023", "baixa", "nao-e-erro")

# ---------------- par-supercopa
ach("PARSC", "par-supercopa", "A/C conferência geral e contorno removido", "2021-2025", "Libertad",
    "PACOTE: 5 edições, 4 jogos; 2023 sem jogo (Libertad), formato 'só o campeão (título sem jogo)', classificação com a fonte 'Wikipédia (es): título sem jogo'",
    "Wikipédia en (lista e páginas 2021, 2022, 2024, 2025): os 4 jogos iguais em data, placar e campeão (a en inverte o mando, campo neutro); 2023 'Match cancelled', Libertad campeão (Última Hora); regressão do b3df63f7: partidas.csv idêntico ao de b09e2f83 (hora, estádio, cidade e público agora vêm do importador comum), só o formato de 2023 e a conferência mudaram | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/Supercopa_Paraguay ; https://en.wikipedia.org/wiki/2023_Supercopa_Paraguay", "baixa", "nao-e-erro")

# ---------------- uru-supercopa
ach("URUSC", "uru-supercopa", "C finais (prorrogação)", "2019; 2020; 2022; 2026", "Peñarol; Nacional; Liverpool de Montevideo; Plaza Colonia",
    "PACOTE: 2019 Peñarol 1-1 Nacional (3-4 pen) e 2026 Nacional 0-0 Peñarol (2-4 pen) sem nota de prorrogação (o relatório da coleta diz '0-0 com prorrogação' em 2026); 2020 e 2022 com a observação crua 'aet' (inglês)",
    "RSSSF uru2018: 'Peñarol 1-1 Nacional [aet, 3-4 pen]'; Wikipédia en 2019 e 2026 Supercopa Uruguaya: aet=yes; lista en: 2020 e 2022 'a.e.t.' | SUGESTÃO: observação 'prorrogação' nas quatro (e não 'aet'); fonte: https://en.wikipedia.org/wiki/Supercopa_Uruguaya ; mexer em: coleta/comum-sulamerica/copa_rsssf.py (o mesmo do PERTI-002: usar o 'prorrogacao' do rsssf_sul e traduzir o texto do colchete)",
    "https://www.rsssf.org/tablesu/uru2018.html ; https://en.wikipedia.org/wiki/2019_Supercopa_Uruguaya ; https://en.wikipedia.org/wiki/2026_Supercopa_Uruguaya", "baixa")
ach("URUSC", "uru-supercopa", "D autores (2025)", "2025", "Nacional; Peñarol",
    "PACOTE: 2025 Peñarol 1-2 Nacional sem autores (0 de 3)",
    "Wikipédia en 2025 Supercopa Uruguaya e es (o relatório da coleta já cita): Nicolás López 39 pen e Jeremía Recoba 44 (Nacional), Diego García 71 (Peñarol): duas fontes | SUGESTÃO: gravar os 3 autores; fonte: https://en.wikipedia.org/wiki/2025_Supercopa_Uruguaya ; mexer em: coleta/uru-supercopa/importar.py",
    "https://en.wikipedia.org/wiki/2025_Supercopa_Uruguaya", "baixa")
ach("URUSC", "uru-supercopa", "A/C conferência geral", "2018-2026", "",
    "PACOTE: 9 edições, 9 jogos",
    "Wikipédia en (lista e as 9 páginas): campeões, vices, placares, pênaltis, datas e estádios batem (a en inverte o mando em 2019, 2020, 2022, 2023, 2025 e 2026, campo neutro); 0 jogos repetidos na uru-1 | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/Supercopa_Uruguaya", "baixa", "nao-e-erro")

# ---------------- ven-supercopa
ach("VENSC", "ven-supercopa", "A/C conferência e contorno removido", "2025; 2026", "Deportivo La Guaira; Universidad Central",
    "PACOTE: 2025 Deportivo Táchira 1-1 Deportivo La Guaira (1-4 pen, após a prorrogação; árbitro na observação); 2026 sem jogo, Universidad Central, 'só o campeão (título sem jogo)'",
    "Wikipédia en (lista e 2025 Supercopa de Venezuela): placar, pênaltis, data e estádio iguais; 2026 'Match cancelled' (Universidad Central campeã da liga e da copa). A coleta já usou a en: não achei fonte independente (sem pt; a RSSSF não tem). Regressão do b3df63f7: a coluna 'arbitro' (fora do formato) saiu e o árbitro foi para a observação; o formato de 2026 passou de 'título automático' a 'título sem jogo' e a fonte da classificação a 'Wikipédia (es): título sem jogo' | SUGESTÃO: nada",
    "https://en.wikipedia.org/wiki/Supercopa_de_Venezuela ; https://en.wikipedia.org/wiki/2025_Supercopa_de_Venezuela", "baixa", "nao-e-erro")

out = sys.argv[1]
for p, rows in A.items():
    with open(os.path.join(out, f"achados_{p}.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(CAB)
        for i, r in enumerate(rows, 1):
            r[0] = f"{p}-{i:03d}"; w.writerow(r)
    print(p, len(rows))
