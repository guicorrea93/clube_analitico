"""Revisão SAB (4ª rodada, 03/12/2026): grava SCRATCH/achados_SAB.csv (arg-2, col-2, ecu-2, uru-2). Uso: python -I revisao/SAB/gerar_achados.py <arquivo de saída>"""
import csv, sys

C = "coleta-sulamerica"
A = []


def a(id_, comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem=C, sit="aberto"):
    A.append([id_, comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit])


# ---------------------------------------------------------------- arg-2
a("ARG2-001", "arg-2", "A campeão e vice", "1970", "Deportivo Morón; Ferro Carril Oeste; Almirante Brown",
  "Campeão Deportivo Morón (1º só da fase regular de 30 rodadas) e vice Almirante Brown; Ferro Carril Oeste em 7º. A dupla Morón/Almirante Brown não é a de nenhuma fonte.",
  "RSSSF arg2-70: Ferro 1º do Championship Group (5V 0E 2D, 10 pts) e promovido no reclassificatório; Morón 8º e último do grupo. Wikipédia es da temporada e do Ferro: campeão Ferro, vice Almirante Brown; es do Morón: 0 títulos de 2ª. Contra: lista arg2champ e lista da es 'Primera B (Argentina)' dão Morón/Arsenal (fase regular). | SUGESTÃO: decisão D-26 (rec.: campeão Ferro Carril Oeste, vice Almirante Brown; Morón com nota '1º da fase regular'); fonte: https://www.rsssf.org/tablesa/arg2-70.html ; https://es.wikipedia.org/wiki/Campeonato_de_Primera_Divisi%C3%B3n_B_1970_(Argentina) ; mexer em: coleta/arg-2/edicoes.py (campeão de 1970 no dicionário da lista, l. ~172) e importar.py (vice); classificação no ARG2-007",
  "https://www.rsssf.org/tablesa/arg2-70.html ; https://es.wikipedia.org/wiki/Club_Ferro_Carril_Oeste ; https://es.wikipedia.org/wiki/Club_Deportivo_Mor%C3%B3n ; https://clubeanalitico.pages.dev/?c=arg-2#campeonato/resumo/1970",
  "alta")
a("ARG2-002", "arg-2", "E clube juntado", "2024; 2025", "Talleres",
  "Os jogos do Talleres de Remedios de Escalada na Primera Nacional 2024 (39) e 2025 (34) estão no Talleres (Córdoba), que jogava a 1ª ao mesmo tempo (arg-1 2024: 27 jogos). No site: 'Caíram da Argentino: ... Talleres' e 'Subiram: ... Talleres (33º)' em 2024, com o escudo do Talleres de Córdoba.",
  "ESPN 'Talleres de Remedios' (2024-2025) e RSSSF 'CA Talleres' estão no nomes_fonte do Talleres (Córdoba); o Talleres (RE) subiu da Primera B Metropolitana 2023. | SUGESTÃO: regra em coleta/arg-2/clubes_arg2.py: 'CA Talleres' e ESPN 'Talleres de Remedios' de 2024 em diante -> 'Talleres de Remedios de Escalada' (cadastro que já existe); fonte: https://es.wikipedia.org/wiki/Campeonato_de_Primera_Nacional_2024 (equipos participantes); mexer em: coleta/arg-2/clubes_arg2.py",
  "data/coleta/arg-2/pacote/clubes.csv (linha Talleres); revisao/SAB/duas_divisoes.py; https://clubeanalitico.pages.dev/?c=arg-2#campeonato/participantes/2024",
  "alta")
a("ARG2-003", "arg-2", "E clube juntado", "2015", "Unión",
  "Os 42 jogos do Unión de Mar del Plata na B Nacional 2015 estão no Unión (Santa Fe), que jogou a 1ª 2015 (30 jogos no mesmo período); o painel mostra o Unión de Santa Fe na 1ª e na 2ª em 2015.",
  "ESPN 'Unión (MDP)' (2015) no nomes_fonte do Unión; RSSSF 'Club Atlético Unión' 2015. | SUGESTÃO: clube novo 'Unión de Mar del Plata' (Mar del Plata, Buenos Aires; nome livre no banco) para 'Club Atlético Unión' 2015 e ESPN 'Unión (MDP)'; fonte: https://es.wikipedia.org/wiki/Campeonato_de_Primera_B_Nacional_2015 ; mexer em: coleta/arg-2/clubes_arg2.py",
  "data/coleta/arg-2/pacote/clubes.csv (linha Unión); revisao/SAB/duas_divisoes.py",
  "alta")
a("ARG2-004", "arg-2", "C datas (ano errado)", "1927, 1928, 1930, 1987/88, 1989/90, 1990/91, 1994/95, 1996/97 a 2000/01, 2016/17, 2019/20, 2020, 2021, 2023, 2025", "vários",
  "2.000 jogos com o ano errado (ex.: 1927: 117 jogos em 1932; 1930: 205 em 1931; 1998/99 a 2000/01: 815 um ano depois; 2025: 96 em 2026); 1 data inválida (2019/20 Brown de Adrogué x Ramón Santamarina '2021-02-29'); 1.404 jogos com a observação 'jogo adiado: data da ESPN', que na verdade é só o ano errado da RSSSF corrigido pela ESPN.",
  "Causa no leitor comum: rsssf_sul.ler().fixa_data guarda o ano escrito numa data ('[Jan 8, 1932]', erro da RSSSF em arg2-27, era 1928) para todos os jogos seguintes, e a 'virada de ano' (mês >= 10 seguido de mês <= 3) dispara com um jogo adiado listado fora de ordem e pode passar de ano_fim. | SUGESTÃO: em fixa_data, ano escrito vale só para aquela linha; virada só uma vez e nunca além de ano_fim (temporada de um ano: não vira); CONSERTA_TEXTO arg2-27 '[Jan 8, 1932]' -> 1928; o aviso 'jogo adiado' só quando dia/mês diferem; reimportar e rodar revisao/SAB/datas_ano_errado.py (deve dar 0); fonte: páginas da RSSSF (arg2-27, arg2-30...) e ESPN; mexer em: coleta/comum-sulamerica/rsssf_sul.py (ler/fixa_data), coleta/arg-2/explicacoes.py (CONSERTA_TEXTO), coleta/arg-2/importar.py (l. ~460, obs 'adiado')",
  "revisao/SAB/arg2_datas_ano_errado.txt ; revisao/SAB/datas_ano_errado.py ; https://www.rsssf.org/tablesa/arg2-27.html",
  "media")
a("ARG2-005", "arg-2", "E clube (reservas)", "1939", "Talleres de Remedios de Escalada",
  "O Talleres (RE) de 1939 está como 'Talleres de Remedios de Escalada (reservas)'; o time principal some da 2ª divisão em 1939 (tinha caído da 1ª em 1938).",
  "RSSSF arg2-39 marca '[R]' na tabela geral, mas o mesmo Talleres (RE) está no 'Promotion Tournament' ('only points between second level teams'); es 'Primera B (Argentina)', Movilidad: Talleres (RdE) desceu em 1938 para a 2ª de 1939. | SUGESTÃO: tirar o '[R]' da linha 23 da tabela de arg2-39 (Talleres (RE) = time principal); fonte: https://www.rsssf.org/tablesa/arg2-39.html ; mexer em: coleta/arg-2/explicacoes.py (CONSERTA_TEXTO)",
  "https://www.rsssf.org/tablesa/arg2-39.html ; https://es.wikipedia.org/wiki/Primera_B_(Argentina)#Movilidad_interdivisional",
  "media")
a("ARG2-006", "arg-2", "C jogos que faltam", "1970", "Almagro, Comunicaciones, Deportivo Español, Defensores de Belgrano, Tigre, Temperley, Nueva Chicago, Liniers",
  "1970 tem 268 jogos (fase regular + Championship Group); falta o 'Relegation Group' dos 8 últimos (28 jogos, 7 rodadas, Tigre rebaixado).",
  "RSSSF arg2-70 traz o 'Relegation Group' (tabela e 7 rodadas) depois do reclassificatório da Primera A; a Wikipédia es da temporada também (296 jogos no total). | SUGESTÃO: incluir o trecho 'Relegation Group' de arg2-70 como fase 'Grupo do rebaixamento' (como em 1976 2º e 1981); fonte: https://www.rsssf.org/tablesa/arg2-70.html ; mexer em: coleta/arg-2/edicoes.py (trechos da edição 1970)",
  "https://www.rsssf.org/tablesa/arg2-70.html",
  "media")
a("ARG2-007", "arg-2", "B classificação", "1969; 1970; 2004/05; 2005/06; 2006/07", "vários",
  "A classificação final é a tabela de uma fase ou de um torneio: 1969 = grupo final (16 jogos; a temporada teve 32); 2004/05 a 2006/07 = tabela do Clausura (19 jogos; a temporada teve 38 a 42; 2005/06: Nueva Chicago vice com 2V 13E 4D); 1970: ordem 'calculada' põe Morón (44 pts), Almirante Brown e Arsenal acima do Ferro (7º), que ganhou o grupo final.",
  "Contra a regra D-02 A (campeão e vice; depois a ordem da última fase de liga; números = soma de todos os jogos). | SUGESTÃO: nessas edições, classificação calculada com todos os jogos da temporada; em 1970, o grupo final (Ferro, Almirante Brown, Arsenal, Estudiantes BA, All Boys, San Telmo, Excursionistas, Morón) nos 8 primeiros, depois o grupo do rebaixamento; fonte: https://www.rsssf.org/tablesa/arg2-05.html , arg2-06, arg2-07, arg2-69, arg2-70; mexer em: coleta/arg-2/importar.py (escolha da tabela publicada x calculada)",
  "data/coleta/arg-2/pacote/classificacao_final.csv ; https://clubeanalitico.pages.dev/?c=arg-2#campeonato/classificacao/2005/06",
  "alta")
a("ARG2-017", "arg-2", "C jogos duplicados", "1996/97", "16 jogos interzonais (Instituto x Atlético Rafaela, Belgrano x Talleres, Atlanta x Chacarita Juniors...)",
  "32 jogos a mais: as rodadas interzonais (6 e 17, 28-29/09 e 16-18/11/1996) estão duas vezes, uma no grupo A1 (ou B1) e outra no A2 (ou B2), com o mesmo placar e a mesma data.",
  "A página arg2-97 da RSSSF lista a 'Round 6 [Interzonal]' (e a do returno) dentro de cada grupo; o jogo é um só. | SUGESTÃO: ler a rodada interzonal só uma vez (pular a cópia no 2º grupo) e conferir a tabela de 1996/97 de novo; fonte: https://www.rsssf.org/tablesa/arg2-97.html ('Round 6 [Interzonal]', linhas 98-102 e 295-299 do texto); mexer em: coleta/arg-2/edicoes.py (zonas/trechos de 1996/97) ou explicacoes.py (CONSERTA_TEXTO)",
  "revisao/SAB/varredura.py (jogo repetido)", "media")
a("ARG2-008", "arg-2", "C jogos duplicados", "2024", "Deportivo Madryn, San Miguel (Argentina), All Boys, Colón",
  "Reducido 1ª fase (jogo único) com 2 jogos repetidos: Deportivo Madryn 0-0 San Miguel (03/11) duas vezes e All Boys 1-1 Colón (04/11) duas vezes.",
  "A página arg2024 da RSSSF repete as duas linhas; a fase foi de jogo único (7 jogos). | SUGESTÃO: apagar a 2ª linha de cada par em CONSERTA_TEXTO; fonte: https://www.rsssf.org/tablesa/arg2024.html (Reducido, [Nov 3] e [Nov 4]); mexer em: coleta/arg-2/explicacoes.py (CONSERTA_TEXTO)",
  "revisao/SAB/varredura.py (jogo repetido)",
  "media")
a("ARG2-009", "arg-2", "C ligação com a ESPN", "2016/17; 2023; 2025", "Instituto, Independiente Rivadavia, Flandria, Alvarado, Racing de Córdoba, All Boys, San Martín de Tucumán",
  "7 jogos ligados a um jogo da ESPN de outros clubes (ex.: 2025 Racing de Córdoba 2-1 Alvarado <- ESPN Agropecuario 2-1 Estudiantes de Río Cuarto); hora, estádio, gols e cartões vêm do jogo errado e os nomes ESPN errados foram para o nomes_fonte.",
  "outras_fontes.casar(), 1º passo: quando nenhum lado do jogo da ESPN é reconhecido, aceita o único jogo da RSSSF de mesmo placar em +-2 dias. | SUGESTÃO: exigir ao menos um lado reconhecido; limpar os nomes ESPN de outros clubes do clubes.csv; lista em revisao/SAB/arg2_espn_trocado.txt; mexer em: coleta/arg-2/outras_fontes.py (casar)",
  "revisao/SAB/espn_trocado.py ; revisao/SAB/arg2_espn_trocado.txt",
  "media")
a("ARG2-010", "arg-2", "A vice", "1948", "El Porvenir",
  "Edição abandonada, sem campeão, mas com vice El Porvenir (2º na tabela com 27 pts, abaixo de Tiro Federal 34 e Colón 33).",
  "RSSSF: abandonado, Argentinos Juniors liderava; es 'Primera B (Argentina)': 1948 'No hubo'. | SUGESTÃO: sem vice em 1948 (vice da Wikipédia só quando há campeão); fonte: https://es.wikipedia.org/wiki/Primera_B_(Argentina)#Palmar%C3%A9s ; mexer em: coleta/arg-2/importar.py (vice da Wikipédia)",
  "data/coleta/arg-2/pacote/edicoes.csv (1948)", "baixa")
a("ARG2-011", "arg-2", "A campeão", "2014 Zona A; 2014 Zona B", "Colón; Unión",
  "Duas edições com campeão (Colón e Unión, 1º de cada zona).",
  "Wikipédia es da temporada: 'campeón = No hubo' (torneio de transição, 10 subiram); en idem (relatório da coleta); só a RSSSF lista os dois. | SUGESTÃO: decisão D-28 (rec.: sem campeão, como 1948 e 2019/20, com nota dos 1ºs de zona); fonte: https://es.wikipedia.org/wiki/Campeonato_de_Primera_B_Nacional_2014 ; mexer em: coleta/arg-2/edicoes.py",
  "https://es.wikipedia.org/wiki/Campeonato_de_Primera_B_Nacional_2014", "media")
a("ARG2-012", "arg-2", "C placares e datas (amostra)", "1938, 1945, 1955, 1965, 1970, 1975, 1985, 1990/91, 2005/06, 2015, 2023", "vários",
  "Amostra de 4.045 jogos casados com a Wikipédia es: 3.908 iguais; 32 placares diferentes (25 de placar e 7 jogos sem placar no pacote, W.O./tribunal; ex.: 1955 Unión 1-0 Nueva Chicago, es 2-1; 1970 Deportivo Morón 1-0 Excursionistas, es 2-0) e 104 datas diferentes (1965: 68, rodadas inteiras com 1 semana de diferença).",
  "Wikipédia es (temporadas) x RSSSF (base do pacote); a es cita a RSSSF em parte, então não decide sozinha. | SUGESTÃO: conferir as 30 linhas numa 3ª fonte (jornais El Gráfico/Clarín, BDFA) antes de mexer; lista em revisao/SAB/arg2_amostra_es.txt; mexer em: coleta/arg-2/explicacoes.py (CORRIGE), só com prova",
  "revisao/SAB/amostra_wiki.py ; revisao/SAB/arg2_amostra_es.txt", "media")
a("ARG2-013", "arg-2", "A edição que falta", "2026", "Godoy Cruz",
  "Sem a Primera Nacional 2026, já terminada.",
  "Wikipédia es 'Primera B Nacional': 2026 campeão Godoy Cruz, vice Tristán Suárez; a arg-1 já tem 2026. | SUGESTÃO: incluir 2026 (D-01: o que já terminou entra); fonte: https://es.wikipedia.org/wiki/Primera_B_Nacional#Campeones ; mexer em: coleta/arg-2/edicoes.py",
  "https://es.wikipedia.org/wiki/Primera_B_Nacional", "baixa")
a("ARG2-014", "arg-2", "E identidade", "1899; 1900", "Banfield",
  "Os títulos de 1899 e 1900 contam para o Club Atlético Banfield (10 títulos).",
  "RSSSF arg2champ: 'Banfield Athletic' e, na contagem, 8 títulos para o CA Banfield ('Does not include the Banfield AC titles'); a Wikipédia es do Banfield conta 1899 e 1900. | SUGESTÃO: decisão D-31 (rec.: manter, como a es e o clube); fonte: https://www.rsssf.org/tablesa/arg2champ.html ; https://es.wikipedia.org/wiki/Club_Atl%C3%A9tico_Banfield ; mexer em: coleta/arg-2/clubes_arg2.py (só se mudar)",
  "https://www.rsssf.org/tablesa/arg2champ.html", "baixa")
a("ARG2-015", "arg-2", "A acessos e rebaixamentos", "1937-2025", "—",
  "Subiram e caíram (painel, pela 1ª do banco no ano seguinte) conferidos edição a edição.",
  "Batem com a 'Movilidad interdivisional' da Wikipédia es (1937-1985) e com a lista da Primera Nacional (1986/87-2025), inclusive 1940 (Argentinos campeão sem subir), 1961 (Quilmes no lugar do Newell's), 1963 (Newell's pela justiça), 1967-1970 (reclassificatórios) e as promoções de 1999/00-2011/12; as exceções são os ids ARG2-002, ARG2-003, ARG2-005 e o ano fora de sincronia já registrado (PN4-004).",
  "https://es.wikipedia.org/wiki/Primera_B_(Argentina)#Movilidad_interdivisional ; revisao/SAB/sobe_desce.py", "baixa", sit="nao-e-erro")
a("ARG2-016", "arg-2", "A vice (critério)", "1963; 1976 1º; 1982; 1983; 1999/00", "Sarmiento; Lanús; Atlanta; Chacarita Juniors; Quilmes",
  "Vice = 2º da fase que decidiu o título (RSSSF).",
  "A lista da es dá outro vice (Unión, Tigre, Gimnasia LP, Tigre, Los Andes) por outro critério (2º da tabela ou ganhador do reducido); o do pacote é defensável e segue a RSSSF.",
  "https://es.wikipedia.org/wiki/Primera_B_(Argentina)#Palmar%C3%A9s ; https://es.wikipedia.org/wiki/Primera_B_Nacional#Campeones", "baixa", sit="nao-e-erro")

# ---------------------------------------------------------------- col-2
a("COL2-001", "col-2", "A campeão", "2025", "Cúcuta Deportivo; Jaguares de Córdoba",
  "Uma edição 2025, campeão Jaguares e vice Cúcuta Deportivo.",
  "Dimayor e Wikipédia es: dois campeões em 2025 (Apertura: Jaguares 0-0 e 3-0 Patriotas; Finalización: Cúcuta x Real Cundinamarca 0-1, 2-1, 3-2 nos pênaltis); a grande final não foi jogada porque os dois campeões subiram pela reclassificação. A RSSSF (col2champ) dá só Jaguares, vice Cúcuta. | SUGESTÃO: decisão D-27 (rec.: duas edições, 2025-I e 2025-II, como em 2021); fonte: https://es.wikipedia.org/wiki/Primera_B_2025_(Colombia) ; https://dimayor.com.co/2025/06/22/jaguares-fc-campeon-del-torneo-betplay-dimayor-l-2025/ ; mexer em: coleta/col-2/edicoes.py (dividir 2025 pelo prefixo da fase, como 2021-I/II)",
  "data/coleta/col-2/wikipedia/es_2025.txt (ficha, l. 12-13 e 27) ; https://clubeanalitico.pages.dev/?c=col-2#campeonato/resumo/2025", "alta")
a("COL2-002", "col-2", "A vice", "2002", "Deportes Tolima (reservas); Alianza Petrolera",
  "Vice Deportes Tolima (reservas) (finalista do torneio misto com os reservas).",
  "Wikipédia es (lista 'homologada pela Dimayor'): final Centauros 0-0 e 1-0 Alianza Petrolera; RSSSF: Deportes Tolima B. | SUGESTÃO: decisão D-29 (rec.: Alianza Petrolera, porque o vice de uma 2ª divisão não pode ser um time reserva que não sobe; Tolima B na nota); fonte: https://es.wikipedia.org/wiki/Categor%C3%ADa_Primera_B#Palmar%C3%A9s ; mexer em: coleta/col-2/explicacoes.py / importar.py (vice de 2002)",
  "https://es.wikipedia.org/wiki/Categor%C3%ADa_Primera_B", "media")
a("COL2-003", "col-2", "A edições que faltam", "2026-I; 2026-II", "Envigado; Deportes Quindío",
  "Sem 2026 (já terminado).",
  "Wikipédia es: 2026-I Envigado (vice Real Cartagena), 2026-II Deportes Quindío (vice Boca Juniors de Cali). | SUGESTÃO: incluir (D-01); fonte: https://es.wikipedia.org/wiki/Categor%C3%ADa_Primera_B ; mexer em: coleta/col-2/edicoes.py", "https://es.wikipedia.org/wiki/Categor%C3%ADa_Primera_B", "baixa")
a("COL2-004", "col-2", "E cadastro", "1995; vários", "Deportivo Antioquia; Unicosta; Real Cundinamarca; Expreso Rojo; Orsomarso; Real Santander",
  "nomes_fonte com '|' dentro do nome ('wikipedia:Deportivo Unicosta|Deportivo Antioquia:1995' no Deportivo Antioquia e no Unicosta: o link da Wikipédia entrou inteiro) e 4 clubes sem cidade nem departamento.",
  "O separador do campo é '|'. | SUGESTÃO: usar o texto do link (depois do '|') ao guardar nomes da Wikipédia; cidade: Real Cundinamarca (Soacha), Expreso Rojo (Zipaquirá/Fusagasugá conforme o ano), Orsomarso (Palmira/Yumbo), Real Santander (Floridablanca/Piedecuesta) pela Wikipédia es de cada clube; mexer em: coleta/col-2/wikipedia_jogos.py (nomes) e coleta/col-2/clubes_col2.py (cidades)",
  "data/coleta/col-2/pacote/clubes.csv", "baixa")
a("COL2-005", "col-2", "A campeões e acessos", "1991-2025", "—",
  "Campeões, vices e quem subiu/caiu (pela col-1 do ano seguinte).",
  "Batem com a lista da Wikipédia es (homologada pela Dimayor) e com o 'Anexo:Ascensos y descensos de la Categoría Primera A' em todas as edições, fora 2025 (COL2-001) e o vice de 2002 (COL2-002); 1999 'Itagüí FC' = Deportivo Antioquia e 2006 'La Equidad' = Internacional de Bogotá pela identidade da coleta.",
  "https://es.wikipedia.org/wiki/Anexo:Ascensos_y_descensos_de_la_Categor%C3%ADa_Primera_A ; revisao/SAB/sobe_desce.py", "baixa", sit="nao-e-erro")

# ---------------------------------------------------------------- ecu-2
a("ECU2-001", "ecu-2", "B classificação", "2000; 2014; 2015; 2016; 2017; 2018; 2021; 2022; 2023; 2024", "vários",
  "A classificação final é a tabela de UMA etapa (18 ou 22 jogos) com o campeão e o vice puxados para cima; a temporada teve 36 ou 44 jogos por clube. Ex. 2018: Mushuc Runa 1º com 34 pts, Fuerza Amarilla 2º (35), América de Quito 3º (38); 2022: El Nacional 28 pts, Independiente Juniors 20. Em 2000 é a tabela do Clausura.",
  "A Wikipédia es usa a 'Tabla acumulada' (soma das etapas) para campeão, vice e acessos; somando os jogos do próprio pacote: 2018 Mushuc Runa 80, América 74 (+28), Fuerza Amarilla 74 (+8), Olmedo 72; 2022 El Nacional 63, Independiente Juniors 56, Libertad 56. D-02 A: números = soma de todos os jogos. | SUGESTÃO: classificação pela tabela acumulada (ou calculada com todos os jogos) quando a edição tem duas etapas; fonte: https://es.wikipedia.org/wiki/Campeonato_Ecuatoriano_de_F%C3%BAtbol_Serie_B_2018 ; mexer em: coleta/ecu-2/importar.py (escolha da tabela da classificação) e coleta/ecu-2/wiki_tabelas.py (tabela acumulada)",
  "https://clubeanalitico.pages.dev/?c=ecu-2#campeonato/classificacao/2018 ; data/coleta/ecu-2/pacote/classificacao_final.csv", "alta")
a("ECU2-002", "ecu-2", "A vice", "2018", "Fuerza Amarilla; América de Quito",
  "Vice Fuerza Amarilla.",
  "Wikipédia es da temporada (ficha e texto): subcampeón América de Quito, que subiu como 2º da tabela acumulada; os 44 jogos do pacote dão América 74 pts e SG +28 contra Fuerza Amarilla 74 e +8; a lista es 'Serie B de Ecuador' também dá América. Só a RSSSF (ecua2champ) dá Fuerza Amarilla. | SUGESTÃO: vice América de Quito; fonte: https://es.wikipedia.org/wiki/Campeonato_Ecuatoriano_de_F%C3%BAtbol_Serie_B_2018 ; mexer em: coleta/ecu-2/explicacoes.py / importar.py (vice de 2018)",
  "https://es.wikipedia.org/wiki/Serie_B_de_Ecuador#Historial", "alta")
a("ECU2-003", "ecu-2", "A campeão / E identidade", "1988", "9 de Octubre; Delfín",
  "Pacote: campeão Delfín, mas o 1º da tabela (7V 0E 3D, 28-9) é '9 de Octubre', ligado ao 9 de Octubre de Guayaquil. (O lado do painel é o PN4-002.)",
  "RSSSF ecua2champ: '1988 Delfín Sporting Club (Nueve de Octubre)'; Wikipédia es do Delfín: fundado em 01/03/1989 'tras la cesión de la franquicia del Club Deportivo 9 de Octubre de Manta'. O 1º da tabela é o 9 de Octubre de MANTA, não o de Guayaquil; o campeão e o 1º são o mesmo time. | SUGESTÃO: decisão D-30 (rec.: clube novo '9 de Octubre de Manta', campeão e 1º de 1988, com nota da franquia que virou o Delfín, pela regra do plano 2.2: compra de vaga gera outro clube); fonte: https://es.wikipedia.org/wiki/Delf%C3%ADn_Sporting_Club ; https://www.rsssf.org/tablese/ecua2champ.html ; mexer em: coleta/ecu-2/clubes_ecu2.py (regra '9 de Octubre' 1988) e edicoes.py (campeão 1988)",
  "https://clubeanalitico.pages.dev/?c=ecu-2#campeonato/resumo/1988", "alta")
a("ECU2-004", "ecu-2", "A vices que faltam", "1974-1981 (etapas), 1975, 1989-1992 (etapas), 1993-1999", "vários",
  "30 edições com vice '—'.",
  "A própria lista da RSSSF (ecua2champ, base da coleta) traz o vice dessas edições (ex.: 1974 1ª etapa América de Quito; 1993 LDU de Portoviejo; 1997 Delfín) e a Wikipédia es ('Serie B de Ecuador', Historial) também. | SUGESTÃO: preencher o vice pela lista da RSSSF, conferido com a es; fonte: https://www.rsssf.org/tablese/ecua2champ.html ; https://es.wikipedia.org/wiki/Serie_B_de_Ecuador#Historial ; mexer em: coleta/ecu-2/edicoes.py (vices da lista) / ler_rsssf.py (leitura da lista: linhas 'Segunda Etapa')",
  "https://www.rsssf.org/tablese/ecua2champ.html", "media")
a("ECU2-005", "ecu-2", "C placar (amostra)", "2009", "Deportivo Azogues; Imbabura",
  "Deportivo Azogues 0-0 Imbabura (28/06/2009, RSSSF).",
  "Wikipédia es 2009: 2-0. Amostra de 2009: 180 jogos casados, 179 iguais. | SUGESTÃO: conferir numa 3ª fonte (jornal El Universo/El Comercio) antes de mexer; fonte: https://es.wikipedia.org/wiki/Campeonato_Ecuatoriano_de_F%C3%BAtbol_Serie_B_2009 ; mexer em: coleta/ecu-2/explicacoes.py, só com prova",
  "revisao/SAB/amostra_wiki.py", "media")
a("ECU2-006", "ecu-2", "E cidades", "vários", "Abdón Calderón, Atlético Porteño, Atlético Vinotinto, Audaz Octubrino, Brasilia, Chacaritas, El Globo, Estudiantes del Guayas, Independiente Juniors, Leones (Equador), Leones del Norte, Palestino, San Antonio, San Pedro, Vargas Torres",
  "15 clubes sem cidade nem província.",
  "Vários têm artigo na Wikipédia es (Audaz Octubrino: Machala; Chacaritas: Pelileo; Independiente Juniors: Sangolquí; Leones del Norte: Ibarra; Vargas Torres: Esmeraldas; Atlético Vinotinto: Quito). | SUGESTÃO: completar pela Wikipédia es de cada clube; mexer em: coleta/ecu-2/clubes_ecu2.py",
  "data/coleta/ecu-2/pacote/clubes.csv", "baixa")
a("ECU2-007", "ecu-2", "A edição que falta", "2026", "Atlético Rojiblanco",
  "Sem a Serie B 2026, já terminada.",
  "Wikipédia es 'Serie B de Ecuador', Historial: 2026 campeão Atlético Rojiblanco, vice Vinotinto Ecuador. | SUGESTÃO: incluir (D-01); mexer em: coleta/ecu-2/edicoes.py", "https://es.wikipedia.org/wiki/Serie_B_de_Ecuador#Historial", "baixa")
a("ECU2-008", "ecu-2", "A campeões e acessos", "1967-2025", "—",
  "Campeões e vices de 1971-2025 e acessos pela ecu-1.",
  "Os campeões batem com a lista da RSSSF e com o Historial da Wikipédia es em todas as edições (1973 e 1983-1988: a es diz que a Serie B foi unificada; o pacote usa a Segunda, como a RSSSF); vices iguais onde o pacote tem vice, fora 2018 (ECU2-002).",
  "https://es.wikipedia.org/wiki/Serie_B_de_Ecuador#Historial", "baixa", sit="nao-e-erro")

# ---------------------------------------------------------------- uru-2
a("URU2-001", "uru-2", "A vice / B classificação", "2009/10, 2010/11, 2011/12, 2012/13, 2013/14, 2014/15, 2015/16, 2017, 2019, 2020, 2021, 2022, 2023, 2024, 2025", "vários",
  "Vice = clube do playoff do 3º acesso (ordem 'calculada' por fase alcançada), e o 2º da tabela anual desce: 2022 vice Cerro e La Luz (2º da tabela, subiu direto) em 6º; 2024 vice Uruguay Montevideo e Montevideo City Torque fora do pódio; 2025 vice Atenas e Central Español fora.",
  "Wikipédia es: ficha de cada temporada ('segundo') e lista 'Títulos de Liga por año' dão o 2º da tabela/2º acesso: 2009/10 Bella Vista, 2010/11 Cerrito, 2011/12 Juventud, 2012/13 Rentistas, 2013/14 Atenas, 2014/15 Plaza Colonia, 2015/16 Villa Española, 2017 Atenas, 2019 Deportivo Maldonado, 2020 Villa Española, 2021 Danubio, 2022 La Luz, 2023 Progreso, 2024 Torque, 2025 Central Español; RSSSF uru2022: La Luz 2º 'Promoted'. Precedente D-22 d (uru-1: 2º da tabela anual). | SUGESTÃO: vice = 2º da tabela anual; o playoff do 3º acesso (Semifinal/Final) não muda a ordem do 2º em diante (D-02 A: ordem da última fase de liga); fonte: https://es.wikipedia.org/wiki/Segunda_Divisi%C3%B3n_Profesional_de_Uruguay#T%C3%ADtulos_de_Liga_por_a%C3%B1o ; mexer em: coleta/uru-2/importar.py (classificação calculada e vice) e campeoes_wiki.py (vice da ficha como 2ª fonte)",
  "https://clubeanalitico.pages.dev/?c=uru-2#campeonato/classificacao/2022 ; data/coleta/uru-2/wikipedia/es_2022.txt (ficha)", "alta")
a("URU2-002", "uru-2", "A vices que faltam", "1961-1964, 1966-1968, 1971-1982, 1999-2004, 2006/07-2008/09", "vários",
  "Vice '—' em 28 edições de 1942 em diante.",
  "A lista 'Títulos de Liga por año' da Wikipédia es tem o vice (ex.: 1961 Sud América, 1971 Fénix, 1999 Villa Española). | SUGESTÃO: preencher pela lista es (2ª fonte: RSSSF anual quando houver); fonte: https://es.wikipedia.org/wiki/Segunda_Divisi%C3%B3n_Profesional_de_Uruguay ; mexer em: coleta/uru-2/edicoes.py (vices)",
  "revisao/SAB/uru2_es_lista.py", "baixa")
a("URU2-003", "uru-2", "C datas", "2022; 2023", "La Luz, Racing de Montevideo; Progreso, Juventud de Las Piedras",
  "Final da Competencia com a data da rodada anterior: 2022 La Luz 0-2 Racing em 17/04; 2023 Progreso 5-1 Juventud em 22/04.",
  "RSSSF uru2022 '[Apr 24, Estadio Centenario]' e uru2023 '[Apr 29, Estadio Parque Viera]': a data com o estádio entre colchetes não é lida e fica a anterior. | SUGESTÃO: aceitar '[Mmm d, <texto>]' como data no leitor (e conferir outras linhas assim); fonte: https://www.rsssf.org/tablesu/uru2022.html ; mexer em: coleta/comum-sulamerica/rsssf_sul.py (regex da data) ou coleta/uru-2/ler_rsssf.py",
  "revisao/SAB/datas_repetidas.py", "baixa")
a("URU2-004", "uru-2", "C jogo suspenso", "2018", "Cerro Largo; Tacuarembó",
  "Cerro Largo x Tacuarembó: o jogo suspenso (abd) e o resto (3-1) os dois em 29/09/2018; o abd tem 'Oct 6] and waterlogged pitch' no gols_texto.",
  "RSSSF uru2018: suspenso por campo alagado, os 51' restantes em 6/out. | SUGESTÃO: data 2018-10-06 no 2º registro e texto na observação; fonte: https://www.rsssf.org/tablesu/uru2018.html ; mexer em: coleta/uru-2/explicacoes.py (CORRIGE)",
  "revisao/SAB/varredura.py", "baixa")
a("URU2-005", "uru-2", "C placares e datas (amostra)", "1943, 1947, 1950, 1953, 1955, 1993, 2014/15, 2019, 2022, 2024", "vários",
  "Amostra de 1.173 jogos casados com a Wikipédia es: 1.169 iguais (1993: o mando do 2º turno é ambíguo nas duas fontes). Diferenças: 2014/15 Central Español 1-2 Plaza Colonia (es 1-3); 2022 Cerro 3-0 La Luz em 17/08 (es 21/06); 2024 Colón 1-2 Rentistas em 03/11 (es 02/11).",
  "Wikipédia es x RSSSF (base). | SUGESTÃO: conferir as 3 numa 3ª fonte (AUF, Ovación) antes de mexer; mexer em: coleta/uru-2/explicacoes.py, só com prova",
  "revisao/SAB/amostra_wiki.py", "media")
a("URU2-006", "uru-2", "A campeões e acessos", "1903-2025", "—",
  "Campeões e quem subiu/caiu (pela uru-1).",
  "Campeões batem com a lista es (1942-2025) e com a RSSSF uru2champ; os acessos de 1942-2025 batem com a uru-1 do banco (1999-2004 sem tabela: limite de fonte).",
  "https://es.wikipedia.org/wiki/Segunda_Divisi%C3%B3n_Profesional_de_Uruguay ; revisao/SAB/sobe_desce.py", "baixa", sit="nao-e-erro")

with open(sys.argv[1], "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    w.writerows(A)
print(len(A), "achados")
