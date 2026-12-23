"""As 38 edições da 1ª divisão da Índia no pacote ind-1 (escopo aprovado pelo Guilherme em 23/12/2026, opção A):
- NFL (National Football League), de 1996/97 a 2006/07 (11);
- I-League, de 2007/08 a 2021/22 (15; é a 2ª divisão desde 2022/23, fora do escopo);
- ISL (Indian Super League), de 2014 a 2025/26 (12). A de 2014, 2015 e 2016 (liga de exibição de ano civil, sem acesso
  e descenso nem reconhecimento da AFC) entra como edição não oficial (`oficial` = "não", como o jpn-1 2026).
Nos anos em que as duas ligas valeram como 1ª divisão (2017/18 a 2021/22), cada liga é uma edição própria da mesma
temporada, com o nome da liga no rótulo ("2017/18 I-League" e "2017/18 ISL"), como o bra-sp-1 fez com a LPF e a APEA de
1913 a 1916. Nos outros anos o rótulo é só a temporada ("1996/97", "2014/15") ou o ano (a ISL de "2014", "2015" e
"2016").

Cada edição: a página da RSSSF (arq), o artigo da temporada na Wikipédia (wiki), a edição do ogol (ogol, o id) e as
fases. Cada fase: nome, tipo ("liga", "grupos", "mata_mata"), formato da série, a âncora da página da RSSSF e, quando a
âncora tem mais de uma fase, o cabeçalho de começo (ini) e o de fim (fim). Nas fases de grupos, o grupo sai do
cabeçalho ("Group A") ou da tabela do grupo; "grupo" fixa o nome (a segunda fase de 2020/21 e 2021/22, com os pontos
acumulados da primeira: "acumulada").

Uso como biblioteca: EDICOES (lista de dicts), por_temporada(tp).
"""
from __future__ import annotations


def _liga(tp: str, arq: str, wiki: str, ogol: int | None, liga: str, anc: str = "nfl1") -> dict:
    return {"tp": tp, "liga": liga, "arq": arq, "wiki": wiki, "ogol": ogol, "oficial": "",
            "fases": [{"nome": "Liga", "tipo": "liga", "serie": "pontos_corridos", "ancora": anc}]}


def _isl(tp: str, arq: str, wiki: str, ogol: int | None, eliminatoria: bool = False, oficial: str = "") -> dict:
    fases = [{"nome": "Liga", "tipo": "liga", "serie": "pontos_corridos", "ancora": "circreg"}]
    if eliminatoria:   # de 2022/23 em diante: playoff de 6, com a eliminatória ("Round 1") do 3º ao 6º
        fases.append({"nome": "Eliminatória", "tipo": "mata_mata", "serie": "jogo_unico", "ancora": "circpo",
                      "ini": r"^Round 1", "fim": r"^Semifinals"})
    fases += [{"nome": "Semifinais", "tipo": "mata_mata", "serie": "ida_volta", "ancora": "circpo",
               "ini": r"^Semifinals", "fim": r"^Final\b"},
              {"nome": "Final", "tipo": "mata_mata", "serie": "jogo_unico", "ancora": "circpo", "ini": r"^Final\b"}]
    return {"tp": tp, "liga": "ISL", "arq": arq, "wiki": wiki, "ogol": ogol, "oficial": oficial, "fases": fases}


EDICOES: list[dict] = [
    {"tp": "1996/97", "liga": "NFL", "arq": "india97.html", "wiki": "nfl_1996-97", "ogol": 180949, "oficial": "",
     "fases": [{"nome": "Primeira fase", "tipo": "grupos", "serie": "pontos_corridos", "ancora": "nfl1",
                "ini": r"^First Stage", "fim": r"^Second Stage"},
               {"nome": "Segunda fase", "tipo": "liga", "serie": "pontos_corridos", "ancora": "nfl1",
                "ini": r"^Second Stage"}]},
    _liga("1997/98", "india98.html", "nfl_1997-98", 180952, "NFL"),
    {"tp": "1998/99", "liga": "NFL", "arq": "india99.html", "wiki": "nfl_1998-99", "ogol": 180953, "oficial": "",
     "fases": [{"nome": "Primeira fase", "tipo": "grupos", "serie": "pontos_corridos", "ancora": "nfl1",
                "ini": r"^Preliminary Stage", "fim": r"^Super League"},
               {"nome": "Segunda fase", "tipo": "liga", "serie": "pontos_corridos", "ancora": "nfl1",
                "ini": r"^Super League"}]},
    _liga("1999/00", "india00.html", "nfl_1999-00", 180957, "NFL"),
    _liga("2000/01", "india01.html", "nfl_2000-01", 180970, "NFL"),
    _liga("2001/02", "india02.html", "nfl_2001-02", 180971, "NFL"),
    _liga("2002/03", "india03.html", "nfl_2002-03", 180972, "NFL"),
    _liga("2003/04", "india04.html", "nfl_2003-04", 37750, "NFL"),
    _liga("2004/05", "india05.html", "nfl_2004-05", 37749, "NFL"),
    _liga("2005/06", "india06.html", "nfl_2005-06", 53385, "NFL"),
    _liga("2006/07", "india07.html", "nfl_2006-07", 53161, "NFL"),
    _liga("2007/08", "india08.html", "ileague_2007-08", 52937, "I-League"),
    _liga("2008/09", "india09.html", "ileague_2008-09", 7893, "I-League"),
    _liga("2009/10", "india2010.html", "ileague_2009-10", 11671, "I-League"),
    _liga("2010/11", "india2011.html", "ileague_2010-11", 53098, "I-League"),
    _liga("2011/12", "india2012.html", "ileague_2011-12", 52938, "I-League"),
    _liga("2012/13", "india2013.html", "ileague_2012-13", 51760, "I-League"),
    _liga("2013/14", "india2014.html", "ileague_2013-14", 62589, "I-League"),
    _isl("2014", "india2015.html", "isl_2014", 71172, oficial="não"),
    _liga("2014/15", "india2015.html", "ileague_2014-15", 76960, "I-League"),
    _isl("2015", "india2016.html", "isl_2015", 87971, oficial="não"),
    _liga("2015/16", "india2016.html", "ileague_2015-16", 93080, "I-League"),
    _isl("2016", "india2017.html", "isl_2016", 99578, oficial="não"),
    _liga("2016/17", "india2017.html", "ileague_2016-17", 103464, "I-League"),
    _liga("2017/18 I-League", "india2018.html", "ileague_2017-18", 119302, "I-League"),
    _isl("2017/18 ISL", "india2018.html", "isl_2017-18", 118291),
    _liga("2018/19 I-League", "india2019.html", "ileague_2018-19", 128761, "I-League"),
    _isl("2018/19 ISL", "india2019.html", "isl_2018-19", 127959),
    _liga("2019/20 I-League", "india2020.html", "ileague_2019-20", 140542, "I-League"),
    _isl("2019/20 ISL", "india2020.html", "isl_2019-20", 138123),
    {"tp": "2020/21 I-League", "liga": "I-League", "arq": "india2021.html", "wiki": "ileague_2020-21", "ogol": 150093,
     "oficial": "",
     "fases": [{"nome": "Primeira fase", "tipo": "liga", "serie": "pontos_corridos", "ancora": "nflreg"},
               {"nome": "Segunda fase", "tipo": "grupos", "serie": "pontos_corridos", "ancora": "nflch",
                "grupo": "Grupo do título", "acumulada": True},
               {"nome": "Segunda fase", "tipo": "grupos", "serie": "pontos_corridos", "ancora": "nflrel",
                "grupo": "Grupo do rebaixamento", "acumulada": True}]},
    _isl("2020/21 ISL", "india2021.html", "isl_2020-21", 149188),
    {"tp": "2021/22 I-League", "liga": "I-League", "arq": "india2022.html", "wiki": "ileague_2021-22", "ogol": 162625,
     "oficial": "",
     "fases": [{"nome": "Primeira fase", "tipo": "liga", "serie": "pontos_corridos", "ancora": "nflreg"},
               {"nome": "Segunda fase", "tipo": "grupos", "serie": "pontos_corridos", "ancora": "champ",
                "grupo": "Grupo do título", "acumulada": True},
               {"nome": "Segunda fase", "tipo": "grupos", "serie": "pontos_corridos", "ancora": "releg",
                "grupo": "Grupo do rebaixamento", "acumulada": True}]},
    _isl("2021/22 ISL", "india2022.html", "isl_2021-22", 159305),
    _isl("2022/23", "india2023.html", "isl_2022-23", 167538, eliminatoria=True),
    _isl("2023/24", "india2024.html", "isl_2023-24", 177540, eliminatoria=True),
    _isl("2024/25", "india2025.html", "isl_2024-25", 189394, eliminatoria=True),
    # 2025/26: turno único de 13 rodadas, sem playoff; a RSSSF só tem a tabela (âncora "circus")
    {"tp": "2025/26", "liga": "ISL", "arq": "india2026.html", "wiki": "isl_2025-26", "ogol": 214629, "oficial": "",
     "fases": [{"nome": "Liga", "tipo": "liga", "serie": "pontos_corridos", "ancora": "circus"}]},
]

POR_TP = {e["tp"]: e for e in EDICOES}


def por_temporada(tp: str) -> dict:
    return POR_TP[tp]


def anos(tp: str) -> tuple[int, int]:
    a = int(tp[:4])
    return (a, a + 1) if tp[4:5] == "/" else (a, a)


def isl(tp: str) -> bool:
    return POR_TP[tp]["liga"] == "ISL"
