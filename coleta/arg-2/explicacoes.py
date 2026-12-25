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
}
EXTRAS: dict[str, list[dict]] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2016/17": ["Paraná x All Boys (27/06/2017): abandonado aos 78' com 0-0; o tribunal deu derrota de 0-1 ao Paraná e empate "
                "de 0-0 ao All Boys. O pacote guarda o jogo como 0-1 (awd); a tabela publicada dá ao All Boys um empate, e não "
                "uma vitória, desse jogo (1 linha de diferença que fica)."],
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
             "publicada; com o da es, não. As 68 datas diferentes de 1965 (rodadas inteiras com 1 semana a mais na es) ficam "
             "com a RSSSF: não há 3ª fonte"),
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
