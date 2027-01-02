"""Correções e explicações da coleta da 2ª divisão argentina, edição a edição (entram no relatório).

- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str | None, str]] = {   # troca None: a linha toda sai
    ("arg2-01", 911): ("Atlético  Tucumán", "Atlético Tucumán", "espaço duplo no nome (o leitor cortava o visitante)"),
    ("arg2-01", 294): ("Defensa  y Justicia", "Defensa y Justicia",
                       "espaço duplo no nome: o mandante virava \"y Justicia\" e a linha não era lida (revisão de 23/12, item 7)"),
    ("arg2-27", 177): ("[Jan 8, 1932]", "[Jan 8, 1928]", "erro de ano da página: o jogo é do fim da temporada de 1927, em 1928 (ARG2-004)"),
    ("arg2-04", 808): ("Huracán  (Buenos Aires)", "Huracán (Buenos Aires)", "espaço duplo no nome"),
    ("arg2-04", 860): ("Huracán  (Buenos Aires)", "Huracán (Buenos Aires)", "espaço duplo no nome"),
    ("arg2-76", 916): ("lp-lp", "awd  ", "derrota dada aos dois (\"awarded 0-1 to both teams\"): resultado especial do tribunal"),
    ("arg2-87", 1431): ("Ch 1-0 CN ; CN 1-1 Ch ; G 2-2 Ch ; Ch 2-2 G ; CN 1-2 G ; G 3-2 CN", "",
                        "resumo dos jogos da temporada entre os três clubes do desempate (já contados na tabela)"),
    # 2001/02: tabelas com a posição sem o ponto
    ("arg2-02", 23): (" 8 Instituto", " 8.Instituto", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    ("arg2-02", 27): ("12 Atlético Rafaela", "12.Atlético Rafaela", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    ("arg2-02", 780): (" 8 Instituto", " 8.Instituto", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    ("arg2-02", 784): ("12 Atlético Rafaela", "12.Atlético Rafaela", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    ("arg2-02", 975): (" 3 Instituto", " 3.Instituto", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    ("arg2-02", 1158): (" 4 Atlético Rafaela", " 4.Atlético Rafaela", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    # 2016/17: o jogo Paraná x All Boys está quebrado em duas linhas (visitante na linha de baixo)
    ("arg2017", 1985): ("0-1                                        abandoned at 0-0 in 78m, awarded",
                        "0-1      Club Atlético All Boys   [abandoned at 0-0 in 78m, awarded on Jul 14]",
                        "o visitante (All Boys) e a data da decisão estão na linha de baixo da página"),
    ("arg2017", 1986): ("                                       0-0      Club Atlético All Boys            on Jul 14, Pedro Mutio, Paraná, E",
                        "", "continuação da linha de cima (já juntada)"),
    # 1939: o Talleres (RE) da tabela geral é o time principal (caiu da 1ª em 1938 e joga o Promotion Tournament), não reserva
    ("arg2-39", 45): ("  [R]", "", "o \"[R]\" do Talleres (RE) está errado: é o time principal, que joga o Promotion Tournament "
                                     "(ARG2-005)"),
    ("arg2-39", 875): ("  [R]", "", "o \"[R]\" do Talleres (RE) está errado: é o time principal, que joga o Promotion Tournament "
                                      "(ARG2-005)"),
    # 2024: o reducido (1ª fase, jogo único) traz duas linhas repetidas
    ("arg2024", 2318): ("CSyD Madryn", None, "linha repetida: Madryn 0-0 San Miguel é um jogo só (ARG2-008)"),
    ("arg2024", 2321): ("CA All Boys", None, "linha repetida: All Boys 1-1 Colón é um jogo só (ARG2-008)"),
}
_ARG2_012 = ("{j}, como diz a Wikipédia em espanhol (a página da RSSSF dá {r}): só assim a tabela publicada da página fecha "
             "com os jogos ({c}) (ARG2-012)")
CORRIGE: dict[tuple[str, str], dict] = {
    ("2016/17", "arg2017:1985"): {"esp": "awd", "motivo": "abandonado aos 78' com 0-0; o tribunal deu 0-1 contra o Paraná e "
                                                          "0-0 para o All Boys (nota da página): a tabela conta derrota para "
                                                          "um e empate para o outro"},
    ("2018/19", "arg2019:1447"): {"esp": "", "motivo": "Sarmiento 2-0 Arsenal suspenso aos 81' com 1-0 e completado em 14/11 "
                                                       "(os 9 minutos restantes): vale o 2-0, que a tabela conta"},
    # ARG2-012 (23/12/2026): placares da Wikipédia em espanhol que a tabela publicada da página confirma: com o placar da
    # RSSSF a linha dos dois clubes não fecha; com o da es, fecha (e nenhuma outra troca da amostra faz o mesmo)
    ("1938", "arg2-38:62"): {"gm": 2, "gv": 7, "motivo": _ARG2_012.format(j="Sportivo Acassuso 2-7 Argentino de Quilmes",
                                                                           r="0-6", c="Acassuso 67-69 e Argentino de Quilmes 89-50")},
    ("1938", "arg2-38:259"): {"gm": 6, "gv": 1, "motivo": _ARG2_012.format(j="All Boys 6-1 Temperley", r="6-0",
                                                                            c="All Boys 75-50 e Temperley 65-77")},
    ("1955", "arg2-55:336"): {"gm": 3, "gv": 1, "motivo": _ARG2_012.format(j="Almagro 3-1 Temperley", r="3-0",
                                                                            c="Almagro 61-86 e Temperley 71-77")},
    ("1955", "arg2-55:344"): {"gm": 0, "gv": 3, "motivo": _ARG2_012.format(j="Colón 0-3 Sarmiento", r="0-2",
                                                                            c="Sarmiento 56-49; o Colón (59-63) só fecha com esta "
                                                                              "troca e a de El Porvenir 2-0 Colón juntas")},
    ("1955", "arg2-55:529"): {"gm": 2, "gv": 0, "motivo": _ARG2_012.format(j="El Porvenir 2-0 Colón", r="3-0",
                                                                            c="El Porvenir 71-47; o Colón (59-63) só fecha com esta "
                                                                              "troca e a de Colón 0-3 Sarmiento juntas")},
    # RC5-149 (29/12/2026, parte 4): os 2 jogos de 2026 que a ESPN marca como abandonado/suspenso (por isso não casam com
    # ela e ficavam sem autores): o placar valeu nos dois (a tabela da Zona B da Wikipédia em espanhol fecha com o 1-3; o
    # Madryn seguiu no reducido). Chaves "obs" (observação do jogo) e "gols" ((lado m/v, jogador, minuto, tipo, fonte); só
    # entram se a soma bate com o placar) lidas no importar.py
    ("2026", "wiki-es_2026:3714"): {
        "obs": "abandonado (ESPN, jogo 401844023: \"STATUS_ABANDONED\"); o placar valeu (a tabela da Zona B da Wikipédia em "
               "espanhol fecha com o 1-3) (RC5-149)",
        "gols": [("m", "Juan Sánchez Sotelo", 11, "normal", "ESPN"), ("v", "Francisco Ramírez", 15, "normal", "ESPN"),
                 ("v", "Agustín Baldi", 57, "normal", "ESPN"), ("v", "Alejandro Molina", 74, "normal", "ESPN")],
        "motivo": "Güemes 1-3 Tristán Suárez (03/08/2026): abandonado segundo a ESPN; o placar valeu (a tabela da Zona B "
                  "fecha); autores pelos lances da ESPN, que fecham com o 1-3 (RC5-149)"},
    ("2026", "wiki-es_2026:5615"): {
        "obs": "suspenso aos 81' (36' do 2º tempo) com 3-1, por agressão ao goleiro visitante; o Tribunal de Disciplina da AFA "
               "deu o jogo por terminado com esse placar (Wikipédia em espanhol) (RC5-149)",
        "gols": [("m", "Fernando Bersano", 20, "normal", "Wikipédia (es)"), ("m", "Nazareno Solís", 48, "normal", "Wikipédia (es)"),
                 ("m", "Luis Silba", 63, "penalti", "Wikipédia (es)"), ("v", "Brian Orosco", 75, "penalti", "Wikipédia (es)")],
        "motivo": "Deportivo Madryn 3-1 Deportivo Maipú (14/11/2026, reducido): suspenso aos 81' com 3-1; o Tribunal de "
                  "Disciplina da AFA deu o jogo por terminado com esse placar (es); autores pela es (RC5-149)"},
    # RC5-474 (30/12/2026): "25 de Mayo wp-lp Sportsman [annulled]" (arg2-32, linha 181) é jogo anulado, como os outros
    # "[annulled]" do Sportsman e do Del Plata da página (que perderam a filiação): fora da soma; com ele a Table da página
    # fecha (25 de Mayo 25 J 14-5-6 33 pts, 4º; Acassuso 34, 3º)
    ("1932", "arg2-32:181"): {"esp": "anulado", "motivo": "\"wp-lp [annulled]\": vitória anulada (o Sportsman perdeu a filiação "
                                                          "e seus jogos foram anulados); a Table da página não conta o jogo "
                                                          "(25 de Mayo 25 J, 33 pts) (RC5-474)"},
}
EXTRAS: dict[str, list[dict]] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2016/17": ["Paraná x All Boys (27/06/2017): abandonado aos 78' com 0-0; o tribunal deu derrota de 0-1 ao Paraná e empate "
                "de 0-0 ao All Boys. O pacote guarda o jogo como 0-1 (awd); a tabela publicada dá ao All Boys um empate, e não "
                "uma vitória, desse jogo (1 linha de diferença que fica)."],
    # RC5-418 (29/12/2026)
    "1963": ["desempate do acesso (Ferro Carril Oeste, Sarmiento, Unión e San Telmo, todos com 42): ordem do 2º ao 4º pela "
             "tabela do desempate da RSSSF (arg2-63, D-74 A): 2 Sarmiento (vice), 3 Unión, 4 San Telmo, os três com 2 pontos; "
             "a página não diz o critério; pelo saldo do desempate seria o Unión (+1; San Telmo -2, Sarmiento -4)"],
}

# ARG2-012 (23/12/2026): os outros placares da amostra em que a Wikipédia em espanhol diverge da RSSSF. A 3ª fonte usada foi
# a tabela publicada da página (a es cita a RSSSF em parte, então não decide sozinha; jornais e BDFA não foram procurados jogo a
# jogo): troca só o que faz a tabela fechar; o resto fica com a RSSSF.
_FICA = "placar da RSSSF fica (ARG2-012): "
for _t, _txt in (
    ("1938", "Quilmes 1-1 Argentino de Quilmes (es: 0-1): com o placar da RSSSF as linhas dos dois clubes fecham com a tabela "
             "publicada; com o da es, não"),
    ("1945", "All Boys 1-5 Argentinos Juniors (es: 0-4) e Central Córdoba (Rosario) 5-1 Los Andes (es: 3-1): com os placares da "
             "RSSSF as linhas dos quatro clubes fecham com a tabela publicada; com os da es, não"),
    ("1955", "Central Córdoba (Rosario) 2-1 Argentino de Quilmes (es: 2-2), Sarmiento 1-4 Nueva Chicago (es: 0-3), Sarmiento "
             "2-1 Banfield (es: 2-3), Unión 1-0 Nueva Chicago (es: 2-1), Sarmiento 1-1 Argentino de Quilmes (es: 2-0), Unión 7-0 "
             "Dock Sud (es: 6-0) e Talleres (RE) 3-2 Dock Sud (es: 4-2): nenhuma destas trocas, sozinha ou junto com as outras, "
             "faz a tabela publicada fechar melhor (sobra 1 gol de diferença em Unión, Talleres, Central Córdoba, Argentino de "
             "Quilmes e Banfield); Temperley x Banfield (2-2 em campo) e Nueva Chicago x Argentinos Juniors (1-1 em campo) "
             "ficam com a decisão do tribunal, que a es não mostra"),
    ("1965", "Sarmiento 1-4 Deportivo Morón (es: 0-1): com o placar da RSSSF as linhas dos dois clubes fecham com a tabela "
             "publicada; com o da es, não. Das 68 datas diferentes de 1965, 35 vão para a da es, que o sitio do Almagro "
             "confirma (rodadas 6, 7 e 8 inteiras, uma semana antes da RSSSF, e dois jogos do Almagro; 29/12/2026); as outras "
             "33 (quase todas de 1 dia: sábado x domingo) ficam com a RSSSF, sem 3ª fonte, com a nota no jogo"),
    ("1970", "San Telmo 4-2 Defensores de Belgrano (es: 4-3), Deportivo Morón 1-0 Excursionistas (es: 2-0), Defensores de "
             "Belgrano 3-1 Liniers (es: 5-2) e Deportivo Español 0-0 Comunicaciones (es: 2-2): com os placares da RSSSF a "
             "tabela da 1ª fase fecha (menos 1 gol do Defensores, que a outra tabela da página confirma); com os da es, não"),
    ("1975", "Tigre 3-1 Lanús (es: 2-1) e Sarmiento 4-3 Dock Sud (es: 3-0): com os placares da RSSSF as linhas fecham com a "
             "tabela publicada; com os da es, não. Nueva Chicago x Flandria (2-0 em campo), Central Córdoba (Rosario) x Dock Sud "
             "e San Telmo x Sarmiento (W.O.; a es dá 2-1 e 3-1) ficam com a decisão da página"),
    ("1985", "Talleres (RE) x Deportivo Italiano (1-0 na es): fica a decisão do tribunal da página"),
    ("1990/91", "Almirante Brown 3-1 Deportivo Morón (es: 3-0): com o placar da RSSSF a tabela publicada fecha; com o da es, não"),
    ("2015", "Sportivo Belgrano 2-1 Gimnasia de Jujuy (es: 3-0; a ESPN também dá 2-1): com o placar da RSSSF a tabela publicada "
             "fecha; com o da es, não"),
):
    EXPLICACOES.setdefault(_t, []).append(_FICA + _txt)

# ARG2-012 (29/12/2026, parte 4): o resto da amostra de 03/12 contra a Wikipédia em espanhol (revisao/SAB/arg2_amostra_es.txt,
# refeita sem o corte de 40 linhas por ano). Regra: troca só onde uma 3ª fonte confirma, ou onde a tabela publicada da página
# fecha com a troca e não com o pacote; senão fica a RSSSF, com a nota na observação do jogo (OBS_JOGO). 3ª fontes achadas: o
# sitio do Almagro (campanha de cada temporada, jogo a jogo, com a data), que mostra rodadas inteiras da RSSSF com a data
# errada em 1965 (6, 7 e 8; a página põe [Apr 17], [Apr 24] e [Apr 28], uma semana depois) e em 1970 (17ª da 1ª fase, [Jul
# 27], e 1ª do Reclasificación, [Nov 5], dois dias antes da última da 1ª fase); a ESPN (2023). Sem 3ª fonte (procurei:
# footballdatabase, historical-lineups, El Gráfico, sitios de clubes): os placares, que ficam como estavam (a tabela da página
# fecha com eles ou nenhuma troca a fecha melhor), e as outras datas. A data da RSSSF que é a do fim de um jogo suspenso e
# completado depois (2015: 3 jogos) segue o critério único do QU-005 (importar.data_suspenso), não esta lista. Os jogos de
# "Gimnasia de Jujuy" com "wiki 23/08" da amostra são falhas de casamento do script (o nome), não divergências
_ALMAGRO_1965 = ("pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23341/: rodada 5 em 03/04/1965, 7 em 17/04, 8 em "
                 "24/04, 39 em 09/11 e 45 em 15/12; na 6 o Almagro folgou)")
_ALMAGRO_1970 = ("pelo sitio do Almagro (https://www.elsitiodealmagro.com.ar/torneo/23606/: 17ª rodada em 25/07/1970; última da 1ª "
                 "fase em 04/11 e 1ª do Reclasificación em 07/11)")
_ESPN = "ESPN"
_PELA_ESPN = "pela ESPN (jogo 670386: 03/09/2023, 15h30)"
_TRIBUNAL = "tribunal"
_IDA_VOLTA = "ida e volta"
_ARG2_012_DATAS = [   # (temporada, linha da página, data nova, data da RSSSF, fonte que confirma)
    ("1965", "arg2-65:149", "1965-04-10", "1965-04-17", _ALMAGRO_1965),   # Deportivo Morón 1-0 Deportivo Italiano, rodada 6
    ("1965", "arg2-65:148", "1965-04-10", "1965-04-17", _ALMAGRO_1965),   # Excursionistas 1-2 Los Andes, rodada 6
    ("1965", "arg2-65:147", "1965-04-10", "1965-04-17", _ALMAGRO_1965),   # Tigre 2-0 El Porvenir, rodada 6
    ("1965", "arg2-65:145", "1965-04-10", "1965-04-17", _ALMAGRO_1965),   # Quilmes 2-1 Arsenal de Sarandí, rodada 6
    ("1965", "arg2-65:143", "1965-04-10", "1965-04-17", _ALMAGRO_1965),   # Villa Dálmine 3-1 Argentino de Quilmes, rodada 6
    ("1965", "arg2-65:142", "1965-04-10", "1965-04-17", _ALMAGRO_1965),   # Sportivo Dock Sud 1-1 Central Córdoba de Rosario, rodada 6
    ("1965", "arg2-65:140", "1965-04-10", "1965-04-17", _ALMAGRO_1965),   # Temperley 0-1 Deportivo Español, rodada 6
    ("1965", "arg2-65:141", "1965-04-10", "1965-04-17", _ALMAGRO_1965),   # Talleres de Remedios de Escalada 3-1 Defensores de Belgrano, rodada 6
    ("1965", "arg2-65:139", "1965-04-10", "1965-04-17", _ALMAGRO_1965),   # All Boys 1-0 Nueva Chicago, rodada 6
    ("1965", "arg2-65:146", "1965-04-11", "1965-04-17", _ALMAGRO_1965),   # Sarmiento 1-3 San Telmo, rodada 6
    ("1965", "arg2-65:144", "1965-04-11", "1965-04-17", _ALMAGRO_1965),   # Unión 4-2 Colón, rodada 6
    ("1965", "arg2-65:166", "1965-04-17", "1965-04-24", _ALMAGRO_1965),   # Nueva Chicago 2-0 Temperley, rodada 7
    ("1965", "arg2-65:165", "1965-04-17", "1965-04-24", _ALMAGRO_1965),   # Deportivo Español 2-1 Talleres de Remedios de Escalada, rodada 7
    ("1965", "arg2-65:164", "1965-04-17", "1965-04-24", _ALMAGRO_1965),   # Defensores de Belgrano 0-1 Sportivo Dock Sud, rodada 7
    ("1965", "arg2-65:163", "1965-04-17", "1965-04-24", _ALMAGRO_1965),   # Central Córdoba de Rosario 2-2 Villa Dálmine, rodada 7
    ("1965", "arg2-65:162", "1965-04-17", "1965-04-24", _ALMAGRO_1965),   # Argentino de Quilmes 1-4 Unión, rodada 7
    ("1965", "arg2-65:160", "1965-04-17", "1965-04-24", _ALMAGRO_1965),   # Arsenal de Sarandí 2-0 Sarmiento, rodada 7
    ("1965", "arg2-65:159", "1965-04-17", "1965-04-24", _ALMAGRO_1965),   # San Telmo 2-2 Tigre, rodada 7
    ("1965", "arg2-65:158", "1965-04-17", "1965-04-24", _ALMAGRO_1965),   # El Porvenir 3-3 Excursionistas, rodada 7
    ("1965", "arg2-65:157", "1965-04-17", "1965-04-24", _ALMAGRO_1965),   # Los Andes 2-1 Deportivo Morón, rodada 7
    ("1965", "arg2-65:156", "1965-04-17", "1965-04-24", _ALMAGRO_1965),   # Deportivo Italiano 3-4 Almagro, rodada 7
    ("1965", "arg2-65:161", "1965-04-18", "1965-04-24", _ALMAGRO_1965),   # Colón 0-0 Quilmes, rodada 7
    ("1965", "arg2-65:183", "1965-04-24", "1965-04-28", _ALMAGRO_1965),   # Almagro 1-1 Los Andes, rodada 8
    ("1965", "arg2-65:182", "1965-04-24", "1965-04-28", _ALMAGRO_1965),   # Deportivo Morón 1-0 El Porvenir, rodada 8
    ("1965", "arg2-65:181", "1965-04-24", "1965-04-28", _ALMAGRO_1965),   # Excursionistas 1-2 San Telmo, rodada 8
    ("1965", "arg2-65:180", "1965-04-24", "1965-04-28", _ALMAGRO_1965),   # Tigre 2-4 Arsenal de Sarandí, rodada 8
    ("1965", "arg2-65:178", "1965-04-24", "1965-04-28", _ALMAGRO_1965),   # Quilmes 3-0 Argentino de Quilmes, rodada 8
    ("1965", "arg2-65:176", "1965-04-24", "1965-04-28", _ALMAGRO_1965),   # Villa Dálmine 2-0 Defensores de Belgrano, rodada 8
    ("1965", "arg2-65:175", "1965-04-24", "1965-04-28", _ALMAGRO_1965),   # Sportivo Dock Sud 0-1 Deportivo Español, rodada 8
    ("1965", "arg2-65:174", "1965-04-24", "1965-04-28", _ALMAGRO_1965),   # Talleres de Remedios de Escalada 1-1 Nueva Chicago, rodada 8
    ("1965", "arg2-65:173", "1965-04-24", "1965-04-28", _ALMAGRO_1965),   # Temperley 1-2 All Boys, rodada 8
    ("1965", "arg2-65:179", "1965-04-25", "1965-04-28", _ALMAGRO_1965),   # Sarmiento 0-0 Colón, rodada 8
    ("1965", "arg2-65:177", "1965-04-25", "1965-04-28", _ALMAGRO_1965),   # Unión 2-0 Central Córdoba de Rosario, rodada 8
    ("1965", "arg2-65:721", "1965-11-09", "1965-11-10", _ALMAGRO_1965),   # Deportivo Español 1-1 Almagro, rodada 39
    ("1965", "arg2-65:821", "1965-12-15", "1965-12-14", _ALMAGRO_1965),   # Villa Dálmine 1-1 Almagro, rodada 45
    ("1970", "arg2-70:254", "1970-07-25", "1970-07-27", _ALMAGRO_1970),   # Almagro 1-0 Estudiantes de Buenos Aires, rodada 17
    ("1970", "arg2-70:255", "1970-07-25", "1970-07-27", _ALMAGRO_1970),   # Deportivo Español 2-1 Social y Deportivo Liniers, rodada 17
    ("1970", "arg2-70:256", "1970-07-25", "1970-07-27", _ALMAGRO_1970),   # Arsenal de Sarandí 6-0 Defensores de Belgrano, rodada 17
    ("1970", "arg2-70:257", "1970-07-25", "1970-07-27", _ALMAGRO_1970),   # Deportivo Morón 1-0 Comunicaciones (Argentina), rodada 17
    ("1970", "arg2-70:258", "1970-07-25", "1970-07-27", _ALMAGRO_1970),   # Nueva Chicago 1-4 Almirante Brown, rodada 17
    ("1970", "arg2-70:259", "1970-07-25", "1970-07-27", _ALMAGRO_1970),   # All Boys 3-2 Ferro Carril Oeste, rodada 17
    ("1970", "arg2-70:260", "1970-07-25", "1970-07-27", _ALMAGRO_1970),   # Excursionistas 2-2 San Telmo, rodada 17
    ("1970", "arg2-70:261", "1970-07-25", "1970-07-27", _ALMAGRO_1970),   # Temperley 0-1 Tigre, rodada 17
    ("1970", "arg2-70:502", "1970-11-07", "1970-11-05", _ALMAGRO_1970),   # All Boys 1-4 Ferro Carril Oeste, rodada 1
    ("1970", "arg2-70:503", "1970-11-07", "1970-11-05", _ALMAGRO_1970),   # San Telmo 1-0 Deportivo Morón, rodada 1
    ("1970", "arg2-70:504", "1970-11-07", "1970-11-05", _ALMAGRO_1970),   # Estudiantes de Buenos Aires 1-0 Excursionistas, rodada 1
    ("1970", "arg2-70:505", "1970-11-07", "1970-11-05", _ALMAGRO_1970),   # Arsenal de Sarandí 1-3 Almirante Brown, rodada 1
    ("1970", "arg2-70:692", "1970-11-07", "1970-11-05", _ALMAGRO_1970),   # Defensores de Belgrano 5-2 Social y Deportivo Liniers, rodada 1
    ("1970", "arg2-70:693", "1970-11-07", "1970-11-05", _ALMAGRO_1970),   # Comunicaciones (Argentina) 1-1 Nueva Chicago, rodada 1
    ("1970", "arg2-70:694", "1970-11-07", "1970-11-05", _ALMAGRO_1970),   # Tigre 1-4 Temperley, rodada 1
    ("1970", "arg2-70:695", "1970-11-07", "1970-11-05", _ALMAGRO_1970),   # Deportivo Español 0-1 Almagro, rodada 1
    ("2023", "arg2023:1785", "2023-09-03", "2023-09-02", _PELA_ESPN),   # Flandria 2-3 Temperley, rodada 32
]
_ARG2_012_DATAS_FICAM = [   # (temporada, linha da página, data da Wikipédia es, outra fonte que confirma a da RSSSF)
    # (fora 1955 Argentinos Juniors x Nueva Chicago, 1975 Morón x Tigre e 1985 Defensores x Morón e Rosario Central x Villa
    # Dálmine: suspensos e completados depois, a es dá a data do início, que o critério único do QU-005 já grava)
    ("1945", "arg2-45:330", "1945-07-25", None),   # Excursionistas 4-3 Banfield, rodada 19, RSSSF 21/07/1945
    ("1945", "arg2-45:331", "1945-07-25", None),   # Tiro Federal 2-5 Temperley, rodada 19, RSSSF 21/07/1945
    ("1945", "arg2-45:334", "1945-07-25", None),   # Tigre 3-2 Barracas Central, rodada 19, RSSSF 21/07/1945
    ("1955", "arg2-55:73", "1955-04-29", None),   # Central Córdoba de Rosario 0-0 Defensores de Belgrano, rodada 2, RSSSF 26/04/1955
    ("1955", "arg2-55:491", "1955-12-11", None),   # El Porvenir 6-0 Central Córdoba de Rosario, rodada 30, RSSSF 10/12/1955
    ("1965", "arg2-65:60", "1965-03-07", None),   # Colón 0-1 All Boys, rodada 1, RSSSF 06/03/1965
    ("1965", "arg2-65:128", "1965-04-04", None),   # Colón 2-0 Villa Dálmine, rodada 5, RSSSF 03/04/1965
    ("1965", "arg2-65:229", "1965-05-16", None),   # Colón 2-0 Deportivo Morón, rodada 11, RSSSF 15/05/1965
    ("1965", "arg2-65:280", "1965-06-06", None),   # Sarmiento 2-1 All Boys, rodada 14, RSSSF 05/06/1965
    ("1965", "arg2-65:278", "1965-06-06", None),   # Unión 3-1 Talleres de Remedios de Escalada, rodada 14, RSSSF 05/06/1965
    ("1965", "arg2-65:295", "1965-06-13", None),   # Colón 5-0 El Porvenir, rodada 15, RSSSF 12/06/1965
    ("1965", "arg2-65:313", "1965-06-20", None),   # Sarmiento 0-2 Talleres de Remedios de Escalada, rodada 16, RSSSF 19/06/1965
    ("1965", "arg2-65:311", "1965-06-20", None),   # Unión 1-1 Villa Dálmine, rodada 16, RSSSF 19/06/1965
    ("1965", "arg2-65:328", "1965-06-27", None),   # Colón 2-0 Arsenal de Sarandí, rodada 17, RSSSF 26/06/1965
    ("1965", "arg2-65:346", "1965-07-04", None),   # Sarmiento 1-1 Villa Dálmine, rodada 18, RSSSF 03/07/1965
    ("1965", "arg2-65:372", "1965-07-11", None),   # Unión 1-1 Sarmiento, rodada 19, RSSSF 10/07/1965
    ("1965", "arg2-65:379", "1965-07-18", None),   # Sarmiento 2-0 Quilmes, rodada 20, RSSSF 17/07/1965
    ("1965", "arg2-65:389", "1965-07-18", None),   # Colón 3-0 Central Córdoba de Rosario, rodada 20, RSSSF 17/07/1965
    ("1965", "arg2-65:398", "1965-07-25", None),   # Deportivo Español 1-1 Arsenal de Sarandí, rodada 21, RSSSF 24/07/1965
    ("1965", "arg2-65:405", "1965-07-25", None),   # Unión 2-0 Excursionistas, rodada 21, RSSSF 24/07/1965
    ("1965", "arg2-65:422", "1965-08-01", None),   # Colón 3-2 Deportivo Español, rodada 22, RSSSF 31/07/1965
    ("1965", "arg2-65:551", "1965-09-18", None),   # Deportivo Italiano 1-2 Deportivo Morón, rodada 29, RSSSF 21/09/1965
    ("1965", "arg2-65:550", "1965-09-18", None),   # Los Andes 3-1 Excursionistas, rodada 29, RSSSF 21/09/1965
    ("1965", "arg2-65:549", "1965-09-18", None),   # San Telmo 7-1 Sarmiento, rodada 29, RSSSF 21/09/1965
    ("1965", "arg2-65:548", "1965-09-18", None),   # Arsenal de Sarandí 0-1 Quilmes, rodada 29, RSSSF 21/09/1965
    ("1965", "arg2-65:547", "1965-09-18", None),   # Argentino de Quilmes 3-3 Villa Dálmine, rodada 29, RSSSF 21/09/1965
    ("1965", "arg2-65:546", "1965-09-18", None),   # Central Córdoba de Rosario 1-3 Sportivo Dock Sud, rodada 29, RSSSF 21/09/1965
    ("1965", "arg2-65:545", "1965-09-18", None),   # Deportivo Español 1-5 Temperley, rodada 29, RSSSF 21/09/1965
    ("1965", "arg2-65:541", "1965-09-21", None),   # El Porvenir 2-1 Tigre, rodada 29, RSSSF 18/09/1965
    ("1965", "arg2-65:540", "1965-09-21", None),   # Defensores de Belgrano 2-1 Talleres de Remedios de Escalada, rodada 29, RSSSF 18/09/1965
    ("1965", "arg2-65:539", "1965-09-21", None),   # Nueva Chicago 0-1 All Boys, rodada 29, RSSSF 18/09/1965
    ("1965", "arg2-65:636", "1965-11-01", None),   # Unión 1-1 Nueva Chicago, rodada 34, RSSSF 16/10/1965
    ("1965", "arg2-65:672", "1965-10-26", None),   # Unión 0-0 Temperley, rodada 36, RSSSF 27/10/1965
    ("1965", "arg2-65:776", "1965-11-23", None),   # Sarmiento 3-0 Unión, rodada 42, RSSSF 27/11/1965
    ("1965", "arg2-65:766", "1965-11-24", None),   # Colón 0-0 Argentino de Quilmes, rodada 42, RSSSF 27/11/1965
    ("1965", "arg2-65:783", "1965-12-03", None),   # Villa Dálmine 1-1 Excursionistas, rodada 43, RSSSF 04/12/1965
    ("1965", "arg2-65:786", "1965-12-04", None),   # Unión 6-0 Tigre, rodada 43, RSSSF 05/12/1965
    ("1965", "arg2-65:851", "1965-12-17", None),   # Central Córdoba de Rosario 2-3 Defensores de Belgrano, rodada 46, RSSSF 18/12/1965
    ("1970", "arg2-70:193", "1970-06-17", None),   # Social y Deportivo Liniers 1-4 Almirante Brown, rodada 12, RSSSF 13/06/1970
    ("1985", "arg2-85:88", "1985-03-02", None),   # Rosario Central 0-0 Deportivo Italiano, rodada 2, RSSSF 01/03/1985
    ("1985", "arg2-85:395", "1985-07-28", None),   # Colón 4-2 Sarmiento, rodada 21, RSSSF 27/07/1985
    ("2015", "arg2015a:1506", "2015-08-11", _ESPN),   # Douglas Haig 1-0 Sportivo Belgrano de San Francisco, rodada 28, RSSSF 19/08/2015
    ("2023", "arg2023:2323", "2023-10-20", _ESPN),   # Tristán Suárez 2-0 Brown de Adrogué, rodada 33, RSSSF 07/10/2023
]
_ARG2_012_PLACARES_FICAM = [   # (temporada, linha da página, placar da Wikipédia es, motivo)
    ("1938", "arg2-38:426", "0-1", None),   # Quilmes x Argentino de Quilmes, RSSSF 1-1
    ("1945", "arg2-45:335", "0-4", None),   # All Boys x Argentinos Juniors, RSSSF 1-5
    ("1945", "arg2-45:390", "3-1", None),   # Central Córdoba de Rosario x Los Andes, RSSSF 5-1
    ("1955", "arg2-55:130", "2-2", None),   # Central Córdoba de Rosario x Argentino de Quilmes, RSSSF 2-1
    ("1955", "arg2-55:359", "0-3", None),   # Sarmiento x Nueva Chicago, RSSSF 1-4
    ("1955", "arg2-55:390", "2-3", None),   # Sarmiento x Banfield, RSSSF 2-1
    ("1955", "arg2-55:391", "2-1", None),   # Unión x Nueva Chicago, RSSSF 1-0
    ("1955", "arg2-55:445", "2-2", _TRIBUNAL),   # Temperley x Banfield, RSSSF -
    ("1955", "arg2-55:459", "1-1", _TRIBUNAL),   # Nueva Chicago x Argentinos Juniors, RSSSF -
    ("1955", "arg2-55:536", "2-0", None),   # Sarmiento x Argentino de Quilmes, RSSSF 1-1
    ("1955", "arg2-55:538", "6-0", None),   # Unión x Sportivo Dock Sud, RSSSF 7-0
    ("1955", "arg2-55:544", "4-2", None),   # Talleres de Remedios de Escalada x Sportivo Dock Sud, RSSSF 3-2
    ("1965", "arg2-65:53", "0-1", None),   # Sarmiento x Deportivo Morón, RSSSF 1-4
    ("1965", "arg2-65:450", "4-1", _IDA_VOLTA),   # Deportivo Morón x Sarmiento, RSSSF 1-0
    ("1970", "arg2-70:150", "4-3", None),   # San Telmo x Defensores de Belgrano, RSSSF 4-2
    ("1970", "arg2-70:378", "2-0", None),   # Deportivo Morón x Excursionistas, RSSSF 1-0
    ("1970", "arg2-70:418", "5-2", None),   # Defensores de Belgrano x Social y Deportivo Liniers, RSSSF 3-1
    ("1970", "arg2-70:428", "2-2", None),   # Deportivo Español x Comunicaciones (Argentina), RSSSF 0-0
    ("1975", "arg2-75:192", "2-0", _TRIBUNAL),   # Nueva Chicago x Flandria, RSSSF -
    ("1975", "arg2-75:197", "2-1", None),   # Tigre x Lanús, RSSSF 3-1
    ("1975", "arg2-75:408", "2-1", _TRIBUNAL),   # Central Córdoba de Rosario x Sportivo Dock Sud, RSSSF -
    ("1975", "arg2-75:411", "3-1", _TRIBUNAL),   # San Telmo x Sarmiento, RSSSF -
    ("1975", "arg2-75:566", "3-0", None),   # Sarmiento x Sportivo Dock Sud, RSSSF 4-3
    ("1985", "arg2-85:367", "1-0", _TRIBUNAL),   # Talleres de Remedios de Escalada x Deportivo Italiano, RSSSF -
    ("1990/91", "arg2-91:674", "3-0", None),   # Almirante Brown x Deportivo Morón, RSSSF 3-1
    ("2015", "arg2015a:1515", "3-0", _ESPN),   # Sportivo Belgrano de San Francisco x Gimnasia de Jujuy, RSSSF 2-1
    ("2023", "arg2023:2298", "0-0", _ESPN),   # Aldosivi x Villa Dálmine, RSSSF 1-1
]


def _br(d: str) -> str:
    return f"{d[8:10]}/{d[5:7]}/{d[:4]}"


for _t, _tx, _nova, _velha, _fonte in _ARG2_012_DATAS:
    assert (_t, _tx) not in CORRIGE
    CORRIGE[(_t, _tx)] = {"data": _nova,
                          "obs": f"data pela Wikipédia em espanhol e {_fonte}: {_br(_nova)} (a RSSSF dá {_br(_velha)}) "
                                 f"(ARG2-012)",
                          "motivo": f"data {_br(_nova)} pela Wikipédia em espanhol e {_fonte}; a RSSSF dá {_br(_velha)} "
                                    f"(ARG2-012)"}
# observação de jogo (sem mudar nada no jogo), lida no importar.py
OBS_JOGO: dict[tuple[str, str], str] = {}
for _t, _tx, _w, _fonte in _ARG2_012_DATAS_FICAM:
    OBS_JOGO[(_t, _tx)] = (f"a Wikipédia em espanhol dá {_br(_w)}; fica a data da RSSSF, "
                           + ("que a ESPN confirma" if _fonte == _ESPN else "sem 3ª fonte") + " (ARG2-012)")
for _t, _tx, _w, _fonte in _ARG2_012_PLACARES_FICAM:
    OBS_JOGO[(_t, _tx)] = {
        _TRIBUNAL: f"a Wikipédia em espanhol dá {_w} (o placar de campo); fica a decisão do tribunal que a página da RSSSF "
                   f"dá (ARG2-012)",
        _ESPN: f"a Wikipédia em espanhol dá {_w}; fica o placar da RSSSF, que a ESPN confirma (ARG2-012)",
        _IDA_VOLTA: f"a Wikipédia em espanhol dá {_w}, com os placares da ida e da volta trocados (o total dos dois clubes é o "
                    f"mesmo, a tabela não decide); fica o placar da RSSSF, sem 3ª fonte (ARG2-012)",
    }.get(_fonte, f"a Wikipédia em espanhol dá {_w}; fica o placar da RSSSF, sem 3ª fonte: com ele a tabela publicada da "
                  f"página fecha, ou nenhuma troca a fecha melhor (ARG2-012)")
# RC5-589 (02/01/2027): jogo casado com a ESPN em outro dia: fica a data da RSSSF (fonte-base) e a hora da ESPN sai (é a do
# jogo da ESPN, no outro dia), com a nota da data e da hora da ESPN. Chave: (temporada, "página:linha"), como a OBS_JOGO
SEM_HORA: dict[tuple[str, str], str] = {
    # arg2-2010:594-597, "[May 11]" sobre "Atl. Rafaela 2-1 C.A.I. [remaining 45']" (o resto do jogo suspenso em 04/05);
    # ESPN juegoId 283891 (https://espndeportes.espn.com/futbol/partido/_/juegoId/283891/cai-atletico-rafaela):
    # 12/05/2010, 18:30 UTC (15:30 em Buenos Aires), 2-1; sem 3ª fonte
    ("2009/10", "arg2-2010:597"): "a ESPN dá 12/05/2010, 15:30; fica a data da RSSSF (11/05/2010), sem a hora (RC5-589)",
}

# ARG2-013 (23/12/2026): Primera Nacional 2026 pela Wikipédia em espanhol (D-30; a página arg2026 da RSSSF, atualizada em
# 16/12/2026, ainda não tem a 2ª divisão)
EXPLICACOES["2026"] = [
    "jogos e tabelas das zonas pela Wikipédia em espanhol (\"Campeonato de Primera Nacional 2026\", baixada em 23/12/2026 para "
    "data/coleta/arg-2/wikipedia/es_2026.txt): 670 jogos (648 das zonas, com 36 interzonais, a final do título e 21 do "
    "reducido); as tabelas das duas zonas fecham com os jogos (ARG2-013)",
    "segunda fonte: a ESPN (liga arg.2, 670 jogos): 668 casados com o mesmo placar e a mesma data; os outros 2 (Güemes 1-3 "
    "Tristán Suárez, 03/08, e Deportivo Madryn 3-1 Deportivo Maipú, 14/11, reducido) estão na ESPN com o mesmo placar e a "
    "situação \"abandonado\"/\"suspenso\"; o placar valeu (a tabela da Zona B fecha com ele e o Madryn seguiu no reducido)",
    "rebaixados (4) pela legenda das tabelas da Wikipédia: Acassuso e San Miguel (Zona A), Nueva Chicago e Güemes (Zona B)",
    "conferir com a RSSSF quando ela publicar a temporada (D-30)",
]


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "6.Alte. Brown (Arrecifes)     32 14 11  8 44-37 50  Second Promotion Playoff":
        "arg2-01:1206: V+E+D (14+11+8 = 33) diferente de J (32) na própria página (erro de digitação da "
        "RSSSF, sem como saber qual número está errado): a linha fica fora da tabela",
    "7. Sportivo del Norte               18   7   2   8  14  22  17":
        "arg2-23:40: V+E+D (7+2+8 = 17) diferente de J (18) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "3. Progresista                      12   6   1   5    5  0  1   6  1  1   15  10  13":
        "arg2-33:309: tabela com casa e fora: as colunas de casa e de fora não fecham com o total na própria "
        "página (erro da RSSSF); a linha fica fora",
    "11. Tiro Federal (Rosario)           40  16   7  17   14  2  4   3  5 12   79  88   39":
        "arg2-45:32: tabela com casa e fora: as colunas de casa e de fora não fecham com o total na própria "
        "página (erro da RSSSF); a linha fica fora",
    "8. Almirante Brown                  38  14  13  10  36  30  55":
        "arg2012:1154: V+E+D (14+13+10 = 37) diferente de J (38) na própria página (erro de digitação da "
        "RSSSF, sem como saber qual número está errado): a linha fica fora da tabela",
    "16. Guillermo Brown (Puerto Madryn)  38   9  11  17  46  63  38  [Relegation playoff; worst average]":
        "arg2012:1162: V+E+D (9+11+17 = 37) diferente de J (38) na própria página (erro de digitação da "
        "RSSSF, sem como saber qual número está errado): a linha fica fora da tabela",
}
