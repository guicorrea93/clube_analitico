"""Correções e explicações da coleta do 3º nível uruguaio (uru-3), edição a edição (entram no relatório).

- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- EXTRAS: jogos que a página traz em texto corrido (à mão, com a fonte).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2009/10: o Basáñez foi desclassificado (todos os resultados anulados); a linha de baixo da tabela é o retrospecto dele
    # na hora da desclassificação, não um clube
    ("uru2010", 1451): ("record at disqualification:", "", "retrospecto do Basáñez desclassificado (não é linha da tabela)"),
    ("uru2010", 1669): ("record at disqualification:", "", "retrospecto do Basáñez desclassificado (não é linha da tabela)"),
    # (URU3-014, parte 3b) 2024, Los Halcones 1-2 Durazno: ";:" antes do 1º autor do Durazno (o nome saía ": Joaquín...")
    ("uru2024", 2141): (";: Joaquín", "; Joaquín", "erro de digitação da página: ';:' entre os autores dos dois clubes"),
    # (URU3-007, parte 3b) a Final Promoción de 2024 ficava sem data: "[Dec 30. Paladino (Montevideo)]", ponto no lugar da vírgula
    ("uru2024", 2423): ("[Dec 30. Paladino", "[Dec 30, Paladino", "erro de digitação da página: ponto no lugar da vírgula da data"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # URU3-019 (parte 3b, 25/12/2026): Huracán x Boston River de 11/10/2006 é um jogo só: abandonado aos 50' com 0-2 e, em
    # 01/11, "remaining 40' not played due to irrelevance; result stood" (uru3-06, linhas 65-68). Fica a linha do jogo, com o
    # placar que valeu; a linha de 01/11 (a decisão) sai
    ("2006", "uru3-06:65"): {"esp": "", "gm": 0, "gv": 2,
                             "nota": "abandonado aos 50 min com 0-2; os 40 min restantes não foram jogados (sem importância "
                                     "para a classificação) e o resultado ficou (RSSSF uru3-06, linhas 65 a 68)",
                             "motivo": "abandonado aos 50' com 0-2; o resultado ficou (uru3-06:68): um jogo só (URU3-019)"},
    ("2006", "uru3-06:68"): {"descartar": True, "motivo": "a mesma partida da linha 65 (o 'result stood' de 01/11): sai (URU3-019)"},
    # URU3-001 (parte 3b): os 3 jogos da Promotion Final de 1999 voltaram; o leitor junta aos autores as escalações e os
    # cartões vermelhos das linhas de baixo (uru3-99, linhas 276-286, 291 e 296-305): ficam só os autores da página
    ("1999", "uru3-99:275"): {"autores": "", "motivo": "0-0; o texto entre colchetes é a escalação, não autores (uru3-99:276)"},
    ("1999", "uru3-99:289"): {"autores": "20': Javier Méndez; 64': Jorge Grive",
                              "motivo": "autores da linha 290; a linha 291 é a dos cartões vermelhos"},
    ("1999", "uru3-99:294"): {"autores": "41': Eduardo Rodríguez", "motivo": "autor da linha 295; as linhas 296-305 são escalações"},
    # Resposta do Guilherme de 29/12/2026 (1998): a nota "[*] originally 1-1, awarded 1-3 to Parque del Plata due to Alto Perú
    # fielding an ineligible player" (uru98, linhas 1116-1117) é do jogo marcado com [*] (Alto Perú awd Parque del Plata, linha
    # 1107); o leitor a punha no jogo de cima da nota (Villa Teresa 1-0 Huracán, linha 1114), que ficava 1-3 decidido fora de campo
    # RC5-500 (30/12/2026): "Colon  awd Platense  [finished 0-2; points awarded to Colon (goals 0-2) as Carlos López
    # (Platense) not eligible]" (uru3-00, linhas 141-142): os pontos para o Colón e os gols do campo na tabela da página (1ª
    # fase: Colón 17-10, Platense 18-7; sem eles, Platense 16 gols pró e Colón 8 contra): W.O. com o placar de campo 0-2
    ("2000", "uru3-00:140"): {"esp": "wo_m", "gm": 0, "gv": 2,
                              "motivo": "pontos para o Colón, gols do campo 0-2 na tabela da página (\"points awarded to "
                                        "Colon (goals 0-2)\", uru3-00:141; 1ª fase: Colón 17-10, Platense 18-7) (RC5-500)"},
    ("1998", "uru98:1107"): {"esp": "awd", "gm": 1, "gv": 3,
                             "nota": "1-1 em campo; jogo dado ao Parque del Plata porque o Alto Perú escalou jogador irregular "
                                     "(RSSSF uru98, linhas 1107 e 1116-1117)",
                             "motivo": "nota [*] da página (linhas 1116-1117): 1-1 em campo, 1-3 dado ao Parque del Plata"},
    ("1998", "uru98:1114"): {"esp": "", "gm": 1, "gv": 0, "nota": "", "sem_placar_campo": True,
                             "motivo": "jogo normal, 1-0 (uru98:1114); a nota [*] é do Alto Perú x Parque del Plata (linha 1107)"},
    # Resposta do Guilherme de 29/12/2026 (2006): Mar de Fondo 1-0 Huracán, abandonado aos 55 min e não continuado; a página
    # diz "result stood" (uru3-06, linhas 92-95): vale 1-0 na tabela
    ("2006", "uru3-06:92"): {"esp": "", "gm": 1, "gv": 0, "autores": "Sergio Bartora 29og",
                             "nota": "abandonado aos 55 min e não continuado; o resultado valeu (uru3-06:92-95)",
                             "motivo": "abandonado aos 55' com 1-0, não continuado; 'result stood' (uru3-06:92-95): vale 1-0"},
    # RC5-416 (29/12/2026, página uru2026 de 22/12/2026): o colchete da nota divide as linhas dos autores com a coluna da direita
    # (o leitor juntava a nota aos autores); ficam os autores e a nota em português
    ("2026", "uru2026:2833"): {"autores": "Agustín Francisco Borello Hatay 78; Lucas Nicolás Rodríguez Lavecchia 38",
                               "nota": "o Italiano escalou jogador irregular; os gols do jogo ficam",
                               "motivo": "1-1 em campo, vitória dada ao Huracán Buceo (uru2026, linhas 2833 a 2835): autores "
                                         "sem a nota da coluna da direita"},
    ("2026", "uru2026:2015"): {"autores": "Elián Osvaldo Peralta Villamayor 8; Facundo Ezequiel De Cuadro Melgar 10, 48",
                               "nota": "o Bella Vista escalou técnico suspenso; os gols do jogo ficam",
                               "motivo": "3-0 em campo, vitória dada ao Los Halcones (uru2026, linhas 2015 a 2017): autores "
                                         "sem a nota da coluna da direita"},
    ("2026", "uru2026:2928"): {"autores": "Nahuel Marzochi Silva 24, 29, 44, 49, 69, 84, Franco Damián Olivera Rodríguez 47, "
                                          "Luca Gutiérrez Corletto 82, 87; Guillermo Ezequiel Ferrer Castillo 42pen",
                               "motivo": "Mar de Fondo 9-1 Los Halcones: falta a vírgula entre '84' e 'Franco' na página "
                                         "(uru2026, linhas 2929 e 2930); 9 gols do Mar de Fondo e 1 do Los Halcones"},
}
# RC5-420 (29/12/2026): as observações dos jogos com o texto da RSSSF em inglês ("aet", "pen", "not played", "awarded",
# "dns"...), em português. Pedaços, na ordem: (regex, troca). A 1ª parte completa as notas cortadas no fim da linha (o
# colchete continua na coluna da direita das linhas de baixo; o texto que falta está na página, citada) e tira os restos que
# caíam no jogo de baixo; a 2ª traduz o que se repete. O importar avisa no relatório o que ainda sobrar em inglês.
SOBRAS_DO_JOGO_DE_CIMA = {   # observação inteira que é o fim da nota do jogo de cima (a nota completa fica lá, abaixo)
    "incidents in past rounds]", "for failing to pay debts]", "result stood]", "failure to pay fees]", "failed to pay fees]",
    "security]", "Alto Perú fielded ineligible player]", "continued due to irrelevance;",
}
TRADUZ_OBS: list[tuple[str, str]] = [
    # notas cortadas (completadas pela página). RC5-465 (30/12/2026): o leitor comum (rsssf_sul.nota_em_coluna) agora
    # junta a nota da coluna da direita ao jogo que a abriu: o fim que vem junto ("... for failing to pay debts]") é
    # engolido pela troca, que já tem o texto inteiro
    (r"awarded (\d+)-(\d+) to (.+?) since Parque(?:\s.*)?$",   # uru98, linhas 1206-1207 e 1211-1212
     r"placar dado \1-\2 ao \3: o Parque del Plata não pagou a taxa de inscrição a tempo"),
    (r"awarded (\d+)-(\d+), Platense did not play due to(?:\s.*)?$",   # uru3-99, linhas 140-142 (e 145, 160, 189)
     r"placar dado \1-\2: o Platense não jogou por não ter pago uma dívida de 2.000 dólares por incidentes em rodadas anteriores"),
    (r"finished 0-2; points awarded to Colon \(goals 0-2\)(?: as .*)?",   # uru3-00, linhas 140-141
     "terminou 0-2; pontos para o Colón (gols 0-2), porque Carlos López (Platense) não tinha condição de jogo"),
    (r"awarded 4-0; abandoned at half-time at(?:\s.*)?$",   # uru3-01, linhas 161-163
     "placar dado 4-0; abandonado no intervalo, com 4-0, por tumulto da torcida do Platense"),
    (r"on Oct 6 abandoned at 0-0 in 22' due to storm", "em 6/10, abandonado com 0-0 aos 22 min por causa de temporal"),
    (r"awarded (\d+)-(\d+), Parque del(?:\s.*)?$", r"placar dado \1-\2 (o Parque del Plata não compareceu)"),   # uru3-06, 104-105
    (r"abandoned at 0-2 in 82' due(?:\s.*)?$",   # uru3-09, linhas 130-132
     "abandonado com 0-2 aos 82 min por lesão de um jogador do Parque del Plata; o resultado ficou"),
    (r"abandoned at 0-8 in 70'; Mar de(?:\s.*)?$",   # uru3-09, linhas 210-211
     "abandonado com 0-8 aos 70 min: o Mar de Fondo saiu de campo; o resultado ficou"),
    (r"awarded (\d+)-(\d+); Basáñez suspended(?:\s.*)?$",   # uru3-09, linhas 294-295 (e as 9 seguintes)
     r"placar dado \1-\2: o Basáñez estava suspenso por dívidas"),
    (r"abandoned at 3-2 in 82'; result(?:\s.*)?$", "abandonado com 3-2 aos 82 min; o resultado ficou"),   # uru3-09, 377-378
    (r"awarded 3-1; originally 1-1,(?:\s.*)?$",   # uru3-09, linhas 380-381
     "placar dado 3-1 (em campo 1-1): o Platense escalou jogadores irregulares"),
    (r"awarded 4-7; originally 4-4; .*Platense used suspended players(?:\s.*)?$",   # uru2010, linhas 1716-1718
     "placar dado 4-7 (em campo 4-4): o Platense escalou jogador suspenso (Fabio Silvera)"),
    (r"abandoned at 3-0 in 63'(?:\s.*)?$",   # uru2010 (2010/11), linhas 1788-1790
     "abandonado com 3-0 aos 63 min por agressão ao árbitro; o resultado ficou"),
    (r"awarded 2-2 win to Potencia due to ineligibly(?:\s.*)?$",   # uru2016, linhas 1473-1474
     "o Alto Perú escalou jogador irregular; os gols do jogo ficam"),
    (r"awarded 3-0; Huracán Buceo suspended for(?:\s.*)?$",   # uru2018, linhas 1621-1622
     "placar dado 3-0: o Huracán Buceo estava suspenso por não pagar as taxas"),
    (r"abandoned at 1-1 in 90\+3' due to incidents;(?:\s.*)?$",   # uru2019, linhas 1676-1677
     "abandonado com 1-1 aos 90+3 min por incidentes; o resultado ficou"),
    (r"abandoned at 0-0 in 68' due to insufficient(?:\s.*)?$",   # uru2023, linhas 2092-2093
     "abandonado com 0-0 aos 68 min por falta de segurança"),
    (r"awarded 0-0 win to Sud América; originally 0-0,(?:\s.*)?$",   # uru2025, linhas 1943-1944
     "o Alto Perú escalou jogador irregular"),
    (r"awarded 0-0 win to Alto Perú; Cooper(?:\s.*)?$", "o Cooper não pagou as taxas"),   # uru2026, linhas 2012-2013
    # o que se repete
    (r"\baet, (\d+)-(\d+) pen\b", r"com prorrogação; pênaltis \1-\2"),
    (r"\b(\d+)-(\d+) pen \(no extra time(?: played)?\)", r"pênaltis \1-\2 (sem prorrogação)"),
    (r"\b(\d+)-(\d+) pen\b", r"pênaltis \1-\2"),
    (r"\baet\b", "com prorrogação"),
    (r"\bnot played due to irrelevance\b", "não jogado (sem importância para a classificação)"),
    (r"; annulled$", ""),   # "jogo anulado (2-1)" já diz
    (r"\bawarded (\d+)-(\d+), match not played\b", r"placar dado \1-\2, jogo não disputado"),
    (r"\bawarded (\d+)-(\d+), (.+?) dns\b", r"placar dado \1-\2 (o \3 não compareceu)"),
    (r"\bawarded (\d+)-(\d+), (.+?) forfeited\b", r"placar dado \1-\2 (o \3 perdeu por W.O.)"),
    (r"\bawarded (\d+)-(\d+); (.+?) showed with (\d+) players\b", r"placar dado \1-\2: o \3 se apresentou com \4 jogadores"),
    (r"\baward of win to (.+?) revoked\b", r"a vitória dada ao \1 foi revogada"),
    # depois de "pontos para o X (decisão fora de campo); placar em campo a-b" (o importar): o texto em inglês repete
    (r"; (?:awarded (?:\d+-\d+ )?win to [^;(]+?|win awarded to [^;(]+?);? ?\(?(?:goals stood|goal records unchanged)\)?(?=;|$)",
     "; os gols do jogo ficam"),
    (r"; awarded (?:\d+-\d+ )?win to [^;]+$", ""),
    (r"\babandoned at (\d+)-(\d+) in (\d+(?:\+\d+)?)'", r"abandonado com \1-\2 aos \3 min"),
    (r"; result stood\b", "; o resultado ficou"),
    (r" as fence collapsed\b", " (o alambrado caiu)"),
    (r" for security reasons\b", " por falta de segurança"),
    (r" due to injury player\b", " por lesão de jogador"),
    (r"\bawarded (\d+)-(\d+)(?=;|$)", r"placar dado \1-\2"),
]
# URU3-013 (D-75, parte 3b): a lista "Topscorers" da página da RSSSF, quando é a da temporada inteira (o topo dela, como a
# página escreve): (jogador, clube, gols, onde). Vale com a coluna "Goleador" da Wikipédia em espanhol, que confere o nome.
# Ficam de fora as listas parciais (2006: só o Apertura; 2008/09: uma por torneio) e as que divergem da es (2002)
TOPS_RSSSF: dict[str, list[tuple[str, str, int, str]]] = {
    "1998": [("Andrés Bazzano", "CA Platense", 11, "uru98, linha 1262")],
    "2003": [("Daniel Martínez", "La Luz", 11, "uru3-03, linha 170")],
    "2004": [("Claudio Acosta", "Boston River", 10, "uru3-04, linha 236; inclui o playoff")],
    "2007": [("Martín Álvarez Camargo", "Parque del Plata", 10, "uru3-08, linha 199; lista de 03/12, depois do último jogo")],
}
# Regra da revisão de 25/12/2026: nada que mude campeão, vice ou títulos entra sem o ok do Guilherme. Edição com o conserto
# feito no código e o vice que espera o ok: temporada -> vice de antes (None: sem classificação). Vazio desde 26/12/2026: o
# Guilherme deu o ok às 7 da parte 3b (1994 Juventud de Las Piedras, 1999 Uruguay Montevideo, 2010/11 e 2020 Colón, 2011/12
# Canadian, 2023 Cooper, 2025 Huracán de Paso de la Arena). O mecanismo fica para a próxima pergunta.
ESPERA_OK: dict[str, str | None] = {}
# Edição sem vice até a fonte fechar a temporada: temporada -> nota. Vazio desde 29/12/2026: o 2026 (URU3-005, decisão de
# 25/12/2026, à espera da última rodada do Torneo Final e do Segundo Ascenso) tem o vice da D-260 (Sportivo Bella Italia; a
# nota está em edicoes.py, EDICOES[-1].obs). O mecanismo fica para a próxima edição em aberto.
SEM_VICE: dict[str, str] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    # 2021: a Segunda Fase começa com os pontos e os gols da Primera Fase (os do Grupo A multiplicados por 10/9): a tabela
    # "at start" e a final dela somam as duas fases, com pontos ajustados, e não fecham com os jogos de uma fase só
    ("2021", "uru2021:1696"): "tabela de início da Segunda Fase (pontos e gols trazidos da Primera Fase, sem jogos)",
    ("2021", "uru2021:1785"): "tabela final da Segunda Fase com os pontos e os gols trazidos da Primera Fase (ajustados)",
}
EXPLICACOES: dict[str, list[str]] = {
    "1996": ["A página da RSSSF começa na 3ª rodada da 1ª fase: faltam as rodadas 1 e 2 (por isso a tabela da 1ª fase tem 1 "
             "ou 2 jogos a mais por clube)."],
    "2020": ["Platense: a página diz \"3 points deducted\" (uru2020, linha 1669), mas a tabela do Grupo A dá 2 pontos com 0 "
             "vitórias e 2 empates (0 x 3 + 2): a punição não aparece nos números, e fica de fora (URU3-011; a regra comum só "
             "aceita a punição que fecha com a tabela)."],
    "2021": ["Segunda Fase em turno único com os pontos e os gols trazidos da Primera Fase (os do Grupo A multiplicados por "
             "10/9): as tabelas dela somam as duas fases e ficam fora da conferência."],
    "2026": ["Torneo Inicial (três séries e mata-mata) e Torneo Final (turno único entre os 6 primeiros de cada série), "
             "com a página da RSSSF de 22/12/2026 (uru2026, guardada na pasta da uru-3): o Torneo Final completo (153 jogos) "
             "e o Segundo Ascenso (Bella Italia 2-0 Deutscher FK, 13/12, fora da campanha); vice Sportivo Bella Italia e "
             "CD Colonia em 3º (D-260, URU3-005 e RC5-416); os Repechajes foram "
             "cancelados."],
}
