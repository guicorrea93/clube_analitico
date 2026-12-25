"""Correções e decisões da coleta da liga de Port Vila (van-2), sempre com o motivo.

- CONSERTA_TEXTO: (página, linha) -> (trecho, troca, motivo): texto da página trocado antes da leitura;
- CORRIGE: (página, linha) -> ({campo: valor}, motivo), ou None para descartar o jogo;
- REBAIXADOS: temporada -> {clube: motivo}, quando a tabela não marca "Relegated";
- EXPLICACOES: temporada -> texto das divergências entre os jogos e a tabela que ficam (erro ou lacuna da própria página).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("vanuatu09", 239): ("[Sep-Nov]", "Round 99", "jogos de rodadas desconhecidas, entre setembro e novembro de 2009: sem isso "
                                                  "o leitor os punha na 1ª rodada, com a data dela, e o \"Sep-Nov\" ia para os "
                                                  "autores do jogo de cima"),
    ("vanuatu09", 246): ("[date?]", "[date unknown]", "data desconhecida: sem isso o \"[date?]\" ia para os autores do jogo de cima "
                                                      "e o jogo de baixo herdava a data anterior"),
    ("vanuatu09", 272): ("[date?]", "[date unknown]", "data desconhecida: sem isso o \"[date?]\" ia para os autores do jogo de cima "
                                                      "e o jogo de baixo herdava a data anterior"),
    ("vanuatu09", 287): ("Moved Match [Mar 2]", "Round 99 [Mar 2]", "jogo remarcado, de rodada desconhecida (o leitor o punha "
                                                                    "na 13ª)"),
    ("vanuatu2018", 149): ("[Mar 2,3?]", "[Mar 2 or 3]", "dois dias possíveis: os jogos ficam sem data, com \"data: 2 ou 3/03\" "
                                                         "na observação (antes ficavam com 02/03)"),
}

NOTAS: dict[tuple[str, int], str] = {
    **{("vanuatu09", n): "rodada desconhecida (jogado entre setembro e novembro de 2009, RSSSF)" for n in (240, 241, 242, 243)},
    ("vanuatu09", 288): "jogo remarcado (\"Moved Match\"), de rodada desconhecida",
}

CORRIGE: dict[tuple, tuple[dict, str] | None] = {
    # VAN2-002: o único jogo de 2011/12 do ogol que não fecha com a tabela da RSSSF (Spirit 08 19-20 x 18-20, Teouma 13-37 x 13-36)
    ("ogol", 1977244): ({}, "o ogol dá 4-0; a tabela da RSSSF conta 3-0 (o Spirit 08 com 18 gols pró e o Teouma com 36 contra)"),
    # VAN2-004: "Tupuji Imere lt Galaxy" (rodada 14, "[Feb 9?]", "[*] missing goals of match round 14"): o ogol dá 0-1 em
    # 30/03/2019 (jogo 6893651, "R14", data/coleta/van-2/ogol/2018-19.json); o outro jogo entre os dois é o 5-0 da rodada 6
    ("vanuatu2019", 171): ({"gm": 0, "gv": 1, "especial": "", "data": "2019-03-30", "nota": ""},
                           "placar e data do ogol (jogo 6893651, rodada 14); a RSSSF dá só quem venceu, em \"[Feb 9?]\", e a tabela "
                           "dela conta o jogo sem os gols"),
    # RC5-212: com o jogo da rodada 14 em 30/03 (VAN2-004), o Tupuji Imere ficava com 2 jogos no dia; o ogol dá o 4-1 sobre o
    # Ifira, da rodada 13, em 23/03 (jogo 6893650)
    ("vanuatu2019", 167): ({"data": "2019-03-23"}, "data do ogol (jogo 6893650, rodada 13); a RSSSF põe o jogo em 30/03, o dia da "
                                                   "rodada 14, em que o Tupuji Imere jogou com o ABM Galaxy"),
    ("vanuatu2019", 156): ({"data": "2019-03-16"}, "data do ogol (jogo 6893645, rodada 12); a RSSSF põe o jogo em 23/03, o dia em que "
                                                   "o Ifira jogou com o Tupuji Imere (rodada 13, ogol 6893650)"),
    ("vanuatu2018", 154): ({"gm_of": 0, "gv_of": 3}, "W.O. dado ao Shepherds United por 0-3, não 0-1: a decisão de 17/04 deu 0-1 e a "
                                                    "de 17/05 mudou para 0-3 (regulamento), o que deu o título ao Tupuji Imere no saldo "
                                                    "(nota da página; a tabela final conta o 0-3)"),
}

_REFORMA = ("foi para a Premier League, o novo 2º nível de Port Vila, na reforma de 2024/25 (só os 6 primeiros formaram a "
            "Super League; nota da RSSSF)")
REBAIXADOS: dict[str, dict[str, str]] = {
    "2009/10": {c: "caiu na repescagem com a 2ª divisão (\"Challengers Battle\", fora daqui; nota da RSSSF)"
                for c in ("Seveners United", "Westtan Broncos")},
    "2010/11": {"Yatel": "\"Relegated: Yatel FC\" (nota da RSSSF)"},
    "2011/12": {"Teouma Academy": "\"Relegated: Teouma Academy\" (nota da RSSSF)"},
    # D-174 (23/12/2026, pela recomendação): o Seveners United jogou a 2ª divisão de Port Vila em 2013/14
    "2012/13": {"Seveners United": "jogou a 2ª divisão de Port Vila em 2013/14 (RSSSF vanuatu2014: \"PVFA Lik - Fes Divisen\"); "
                                   "a página de 2012/13 não diz como caiu (talvez na repescagem, como em 2009/10)"},
    "2013/14": {"Yatel": "\"Yatel relegated\" (nota da RSSSF)"},
    "2017/18": {"Siaraga Port Vila": "perdeu a repescagem com o Yatel, da 2ª divisão (0-1 e 2-2, fora daqui; nota da RSSSF)"},
    "2018/19": {"Shepherds United": "caiu, provavelmente na repescagem (\"presumably after playoff against Shepherds, who were "
                                    "relegated\", nota da RSSSF)"},
    "2020/21": {"Seveners United": "perdeu a repescagem com o Mauriki, da 2ª divisão (2-5 e 0-1, fora daqui; nota da RSSSF)"},
    "2024": {c: _REFORMA for c in ("Erakor Golden Star", "Pango Green Bird", "Tafea", "Seveners United", "Yatel")},
}

# notas da RSSSF em inglês -> observação em português
TRADUZ: list[tuple[str, str]] = [
    (r"^also reported (\d+-\d+)$", r"a RSSSF diz que também foi publicado \1"),
    (r"^replay(; jogo repetido \(o primeiro foi suspenso\))?$", "jogo repetido"),
    (r"^award of 3-0 revoked$", "o W.O. de 3-0 foi revogado: vale o placar de campo (RSSSF)"),
]

# classificação fora da ordem da tabela publicada (a tabela fica como a página): temporada -> (ordem certa, motivo)
REORDENA: dict[str, tuple[list[str], str]] = {
    "2022/23": (["Mauriki", "Erakor Golden Star"],
                "a RSSSF lista o Erakor Golden Star (26 pontos) à frente do Mauriki (27), sem punição; os jogos fecham com os "
                "pontos (revisão de 23/12/2026, VAN2-003)"),
}

EXPLICACOES: dict[str, str] = {
    "2018/19": "o Tupuji Imere 0-1 ABM Galaxy da rodada 14 tem o placar do ogol (VAN2-004); a tabela da RSSSF conta o jogo sem "
               "os gols (\"[*] missing goals of match round 14\"): 1 gol a menos para os dois na tabela",
    "2011/12": "os jogos são do ogol; a tabela da RSSSF difere em 1 gol no Spirit 08 e no Teouma Academy, do mesmo jogo (Spirit 08 "
               "4-0 Teouma Academy, 26/11/2011: a tabela conta 3-0); pontos e V/E/D iguais nos 8 clubes",
}
