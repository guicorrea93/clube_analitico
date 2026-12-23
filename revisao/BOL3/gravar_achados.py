"""Revisão BOL3 (23/12/2026): grava os achados da 1ª revisão da bol-3 em <SCRATCH>/RC6/achados_BOL3.csv.
Uso (na raiz): python -I revisao/BOL3/gravar_achados.py <SCRATCH>"""
import csv, sys
from pathlib import Path
CAB = "id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(",")
RS = "https://www.rsssf.org/tablesb/"
ES = "https://es.wikipedia.org/wiki/"
W = "data/coleta/bol-3/wikipedia/"
A = []


def a(item, ed, clube, painel, fonte_diz, fonte, grav, quem="coleta-sulamerica", sit="aberto"):
    A.append([f"BOL3-{len(A) + 1:03d}", "bol-3", item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit])


a("B classificação (3º lugar) e ordem das fases", "2013 (e a ordem das fases de 2012 a 2014)", "Calleja; Destroyers",
  "2013: Destroyers 3º (15 pts) e Calleja 4º (9 pts), embora o Calleja tenha ganho a 'Disputa do 3º lugar' (2-2, pênaltis 3-2) "
  "e subido à Nacional B 2013/14; no fases.csv a 'Disputa do 3º lugar' tem ordem 2 (antes da Semifinal, ordem 3) e tipo 'liga' "
  "em 2012, 2013 e 2014 (varredura: 'fase fora de ordem' em 2012 e 2013)",
  "RSSSF bol2013 (3º lugar Calleja 2-2 Destroyers, pênaltis; 'Los 3 primeros clasificaron al Nacional B'); Wikipédia es "
  "'Nacional B 2013/14': Calleja 'Tercer lugar Copa Bolivia 2013'. Em 2012 e 2014 o vencedor do 3º lugar (Sport Boys, Ramiro "
  "Castillo) já era 3º pelos pontos. | SUGESTÃO: 'Disputa do 3º lugar' depois da Semifinal (ordem 3, tipo mata_mata, "
  "jogo_unico) e o vencedor dela em 3º (D-02); 2013: 3º Calleja, 4º Destroyers; fonte: " + RS + "bol2013.html ; " + ES +
  "Campeonato_Nacional_B_2013-14_(Bolivia) ; mexer em: coleta/bol-3/importar.py (ordem das fases e ordem do pódio)",
  "RSSSF bol2013 (seção Copa Bolivia); varredura (revisao/CHI3/varredura_pacote.py bol-3)", "media")
a("E clubes (compra de franquia)", "2012 (e bol-1/bol-2 1989-2024)", "Enrique Happ",
  "o campeão de 2012 'Enrique Happ Real Trópico' é o cadastro 'Enrique Happ' de Entre Ríos (Cochabamba), o mesmo da bol-2 "
  "(campeão da Copa Simón Bolívar de 1989, 1991 e 1992) e da bol-1, que já estão no banco",
  "Wikipédia es 'Copa Bolivia 2012': 'Real Trópico de Entre Ríos (Trópico Cochabambino), compró la franquicia de la Escuela de "
  "Fútbol Enrique Happ y fusionó el nombre a Enrique Happ-Real Trópico'; 'Escuela de Fútbol Enrique Happ': instituição da "
  "cidade de Cochabamba, fundada em 1968, Copa Simón Bolívar 1989, 1991, 1992; 'Real Trópico': clube de Entre Ríos. D-29 a "
  "(2): compra de vaga ou de franquia que cria time novo = outro clube. | SUGESTÃO: 'Enrique Happ' (Cochabamba) até a "
  "venda (2011/12) e 'Real Trópico' (Entre Ríos) de 2012 em diante, com o nome de época 'Enrique Happ Real Trópico'/'Enrique "
  "Happ del Trópico' na observação; conferir na bol-2 em que temporada passa de um ao outro; fonte: " + ES +
  "Copa_Bolivia_2012 ; " + ES + "Escuela_de_F%C3%BAtbol_Enrique_Happ ; " + ES + "Real_Tr%C3%B3pico ; mexer em: "
  "coleta/bol-2/clubes_bol2.py (regra 'enri(que|co) happ...', l.257, e CONTEXTO), coleta/bol-3/clubes_bol3.py (l.61) e "
  "coleta/bol-1/clubes_bol.py",
  W + "es_2012.txt (linha 141)", "media")
a("E clubes (cidade)", "2012; 2013", "ABB",
  "ABB em Sucre (Chuquisaca) no pacote, como na bol-2 e no banco (bol-1)",
  "RSSSF bol2013: 'Academia del Balompié Boliviano (ABB) (third place La Paz)' e 'ABB (La Paz)' na tabela; Wikipédia es "
  "'Nacional B 2013/14': localidade La Paz; 'Copa Bolivia de Ascenso': departamento La Paz. É o BOL2-014 (aberto). | "
  "SUGESTÃO: La Paz (La Paz), no cadastro comum; fonte: " + RS + "bol2013.html ; mexer em: coleta/bol-1/clubes_bol.py "
  "(cidade do ABB), que a bol-2 e a bol-3 herdam",
  "RSSSF bol2013", "media")
a("A campeão de 2015 e 2016 (pergunta)", "2015; 2016", "Royal Pari; García Agreda; Destroyers; Always Ready",
  "2015 campeão Royal Pari e vice García Agreda; 2016 campeão Destroyers e vice Always Ready (3º lugar e final cancelados)",
  "RSSSF bol2015 'third place match and final cancelled due to organisatorial problems; Royal Pari Sión declared champions "
  "on better goal difference' e bol2016 'Destroyers declared champions on better record than Always Ready'; bolcuphist lista "
  "os dois; a ficha es 2015 dá 'primero Royal Pari'. Mas o artigo es 'Copa Bolivia de Ascenso' diz, nas duas: 'Solo "
  "ganadores por zonas, sin campeón general' (e conta só 3 títulos, embora a 'Clasificación general' do mesmo artigo dê 1 "
  "título ao Destroyers e ao Royal Pari). Decisão: BOL3-D1. | SUGESTÃO: manter (RSSSF, 'declared'), com a nota do "
  "cancelamento na observação da edição; fonte: " + RS + "bol2015.html ; " + RS + "bol2016.html ; " + ES +
  "Copa_Bolivia_(Segunda_Divisi%C3%B3n_de_Bolivia) ; mexer em: coleta/bol-3/edicoes.py (só se a decisão for B)",
  "RSSSF bol2015 l.929-930, bol2016; Wikipédia es Copa Bolivia de Ascenso (Ediciones)", "media")
a("C datas", "2013; 2015", "Deportivo Kivón; 23 de Marzo; grupo B de 2013",
  "2015: Deportivo Kivón e 23 de Marzo com 2 jogos em 07/10/2015 (rodadas 4 e 5: Kivón 5-0 23 de Marzo e, no mesmo dia, Kivón "
  "7-5 Real Mapajo e Tiluchi 0-0 23 de Marzo); 2013, grupo B (RSSSF): rodadas 3 a 5 em 27/09, 29/09 e 01/10",
  "2015: a página es dá as duas rodadas no mesmo dia (erro dela; as rodadas do grupo B vão de 02 a 07/10). 2013: a página es "
  "dá 26/09, 28/09 e 30/09 para as mesmas rodadas (os placares das duas fontes são iguais nos 34 jogos). Sem 3ª fonte. | "
  "SUGESTÃO: 2015, a rodada 4 de 06/10 (as outras partidas dela são de 06/10) com nota; 2013 fica a RSSSF até uma 3ª fonte; "
  "fonte: " + ES + "Copa_Bolivia_2015 ; " + RS + "bol2013.html ; mexer em: coleta/bol-3/explicacoes.py (CORRIGE da data)",
  W + "es_2015.txt (554, 572, 579); revisao/BOL3/wiki_x_rsssf_saida.txt", "baixa")
a("C jogos de 2016 (fonte nova, parcial)", "2016", "os 10 clubes",
  "2016 sem nenhum jogo (só as tabelas dos dois grupos)",
  "O jornal Los Tiempos (Cochabamba) tem jogos da Copa Bolivia 2016: 16/09/2016 Always Ready 1-1 Aurora no Hernando Siles (La "
  "Paz), com o saldo da série 'gol diferencia (11 contra 4)', que bate com a tabela da RSSSF (Always Ready 12-1, Aurora 6-2); "
  "13/09/2016 Destroyers 2-0 Universitario de Vinto (série de Santa Cruz). | SUGESTÃO: buscar a série inteira na imprensa "
  "(Los Tiempos, El Deber, Opinión, Página Siete) e entrar só com os jogos que fecham com a tabela da RSSSF (D-78/D-139); "
  "fonte: https://www.lostiempos.com/node/113090 ; mexer em: coleta/bol-3/explicacoes.py (EXTRAS de 2016)",
  "https://www.lostiempos.com/node/113090", "baixa")
a("F texto da competição e formato de 2016", "todas; 2016", "",
  "observação: 'o torneio nacional dos vices das ligas departamentais... os primeiros subiam à Nacional B'; nome no painel "
  "'3ª divisão boliviana'; 2016 com formato 'mata-mata' e sem linhas no fases.csv (só tem os dois grupos)",
  "Wikipédia es 'Nacional B 2013/14': os participantes da Nacional B eram os campeões das 9 associações departamentais, o "
  "campeão do Interprovincial, os 3 primeiros da Copa Bolivia e os 2 rebaixados da Liga; 'Copa Bolivia de Ascenso': criada "
  "'para que los segundos de las asociaciones tuvieran una oportunidad más'. Ou seja, o 3º nível são as ligas departamentais "
  "(e o Interprovincial) e a Copa Bolivia é o torneio de promoção dos vices: o campeão dela não é 'o campeão do 3º nível'. "
  "Em 2016 (fim da Nacional B) a vaga era na Copa Simón Bolívar 2016/17. | SUGESTÃO: dizer isso na observação (o escopo A "
  "fica), 'Copa Simón Bolívar 2016/17' em 2016, e 2016 com a fase 'Primeira fase' (grupos) no fases.csv e formato '2 grupos'; "
  "fonte: " + ES + "Campeonato_Nacional_B_2013-14_(Bolivia) ; " + ES + "Copa_Bolivia_(Segunda_Divisi%C3%B3n_de_Bolivia) ; "
  "mexer em: coleta/bol-3/importar.py (texto da competição) e edicoes.py (2016)",
  "Wikipédia es (Formato da Nacional B 2013/14)", "baixa")
a("A campeões, vices e acessos (2ª fonte)", "2012-2016", "",
  "5 campeões e 5 vices; os 3 primeiros (4 em 2015) na Nacional B/Copa Simón Bolívar seguinte",
  "RSSSF bolcuphist e o artigo es 'Copa Bolivia de Ascenso' (lista de edições): 2012 Enrique Happ (Real Trópico) 1-1 Ciclón "
  "(5-4 pen), 2013 ABB 2-0 García Agreda, 2014 El Torno 0-0 Atlético Bermejo (4-3 pen): iguais; 2015 e 2016: BOL3-004. "
  "Acessos (bol-2 do pacote): 2012 Enrique Happ, Ciclón, Sport Boys; 2013 ABB, García Agreda, Calleja; 2014 El Torno, Bermejo, "
  "Ramiro Castillo; 2015 Royal Pari, García Agreda, Quebracho, Arauco Prado; 2016 Destroyers, Always Ready, Aurora (Aurora "
  "posta pela ANF, Los Tiempos). Clube na bol-2 e na bol-3 no mesmo ano é normal (a Nacional B era refeita a cada ano pelas "
  "ligas departamentais). Placares de 2013 (RSSSF) x página es: 34 de 34 iguais. | SUGESTÃO: nada; fonte: " + RS +
  "bolcuphist.html ; mexer em: nada",
  "revisao/BOL3/wiki_x_rsssf_saida.txt", "baixa", sit="nao-e-erro")
a("E clubes (homônimos)", "2012; 2013; 2016", "San Joaquín de Guayaramerín; Universitario; Mariscal Sucre de Cobija; Stormers",
  "San Joaquín (2013, vice do Interprovincial) à parte do San Joaquín Gota de Oro da bol-2; 'Universitario' pelo grupo (Pando "
  "2012; Cochabamba e Beni 2013; Vinto 2016); Mariscal Sucre de Cobija; Stormers de Sucre",
  "A página es 2013 liga o San Joaquín a 'San Joaquín de Guayaramerín' (não há artigo 'San Joaquín Gota de Oro'); a RSSSF "
  "bol2013 dá 'Universitario (Trinidad) (runners-up Beni)' e 'Universitario (runners-up Cochabamba)', como o pacote; nenhum "
  "nome da bol-3 está no banco com outro país ou cidade (revisao/CHI3/clubes_x_banco.py bol-3 BOL). | SUGESTÃO: nada (o San "
  "Joaquín fica à parte até prova de que é o mesmo clube); fonte: " + RS + "bol2013.html ; mexer em: nada",
  W + "es_2013.txt (107)", "baixa", sit="nao-e-erro")

a("E clubes (mesmo clube em dois cadastros? pergunta)", "2014", "Escara; Deportivo Escara",
  "clube novo 'Escara' (Escara, Oruro), 5º da Copa Bolivia 2014 (vice de Oruro); o banco já tem 'Deportivo Escara' (Escara, "
  "Oruro), da bol-2 2016/17, 2017, 2019 e 2026",
  "Página es 2014: '[[Escara]]' (o link é o da localidade, sem artigo do clube); a bol-2 tem 'Deportivo Escara' pela "
  "Wikipédia es (2016-2026). Escara é um município pequeno (província Litoral, Oruro): o mais provável é ser o mesmo clube, mas "
  "nenhuma fonte diz. Decisão: BOL3-D2. | SUGESTÃO: juntar ao 'Deportivo Escara' (recomendação da BOL3-D2); fonte: " + ES +
  "Copa_Bolivia_2014 ; mexer em: coleta/bol-3/clubes_bol3.py (regra 'escara')",
  W + "es_2014.txt (56-57, 140); revisao/BOL3/clubes_x_banco_saida.txt", "baixa")

saida = Path(sys.argv[1]) / "RC6" / "achados_BOL3.csv"
with saida.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(CAB); w.writerows(A)
print(saida, len(A))
