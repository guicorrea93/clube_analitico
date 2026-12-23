"""Tabela final, matriz de resultados e caixas de jogo dos artigos de temporada da Wikipédia em inglês
(data/coleta/tpe-1/wikipedia/temporadas/<temporada com hífen>.txt: "2005.txt", "2015-16.txt", "2025-26.txt"; o de 2017 é
o da 1ª TFPL, a 2016/17 da RSSSF). De 1983 a 2004 os artigos são esboços (só 1985, 1994, 1997 e 2000/01 têm a tabela).

- tabela(tp): [{"pos", "clube", "nome", "artigo", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] da primeira tabela
  "{{#invoke:sports table" do artigo em que todos os nomes têm regra no clubes_tpe.py (a tabela do classificatório, com
  clubes de fora da liga, é pulada) e com `minimo` clubes ou mais;
- resultados(tp): {(mandante, visitante): (gm, gv)} da primeira matriz "{{#invoke:sports results" com os nomes de todos
  os clubes (2008, 2013, 2014, 2015/16, 2018 em parte, 2020, 2022...);
- caixas(tp): os jogos em "{{football box" / "{{footballbox" (2005, 2006 e 2007): a data, os clubes, o placar, o
  estádio, os gols (com o minuto, o pênalti e o gol contra) e os cartões ("{{yel|18}}", "{{sent off|0|87}}" vermelho
  direto, "{{sent off|1|5|40}}" e "{{sent off|2|43|77}}" o amarelo e depois o vermelho). Os nomes dos jogadores ficam como
  o artigo os escreve (muitos em caracteres chineses, sem a romanização).

Uso: python coleta/tpe-1/wiki.py <temporada> [-c]   (-c: as caixas)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_tpe import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "tpe-1" / "wikipedia" / "temporadas"
MESES = {m: i + 1 for i, m in enumerate("january february march april may june july august september october november "
                                        "december".split())}


def _texto(tp: str) -> str:
    arq = PASTA / f"{tp.replace('/', '-')}.txt"
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def _bloco(t: str, modulo: str, inicio: int = 0) -> str:
    # "{{#invoke:sports table" ou "{{ #invoke:Sports table" (2022 em diante)
    m = re.compile(r"\{\{\s*#invoke:\s*" + re.escape(modulo).replace(r"\ ", r"\s+"), re.I).search(t, inicio)
    if not m:
        return ""
    i = m.start()
    nivel, j = 0, i
    while j < len(t):
        if t.startswith("{{", j):
            nivel, j = nivel + 1, j + 2
        elif t.startswith("}}", j):
            nivel, j = nivel - 1, j + 2
            if nivel == 0:
                return t[i:j]
        else:
            j += 1
    return t[i:]


def _limpo(v: str) -> str:
    v = re.sub(r"\{\{\s*(?:nowrap|nobr)\s*\|((?:[^{}]|\{\{[^}]*\}\})*)\}\}", r"\1", v, flags=re.I)
    nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
    nome = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()
    return re.sub(r"^\d+\.\s*", "", nome)


def _nomes(b: str, tp: str) -> dict[str, tuple[str, str, str]] | None:
    """código -> (clube, nome, artigo); None quando algum nome não tem regra (outra tabela: o classificatório)."""
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = _limpo(v)
        c = clube(nome, tp)
        if c is None:
            return None
        art = re.search(r"\[\[([^|\]]*)", v)
        saida[cod.strip()] = (c, nome, art.group(1).strip() if art else "")
    return saida


def tabela(tp: str, minimo: int = 3) -> list[dict]:
    t, inicio = _texto(tp), 0
    while True:
        b = _bloco(t, "sports table", inicio)
        if not b:
            return []
        inicio = t.find(b, inicio) + len(b)
        x = _tabela(b, tp)
        if x and len(x) >= minimo:
            return x


def tabelas(tp: str) -> list[list[dict]]:
    """Todas as tabelas do artigo em que todos os nomes têm regra (as das fases de 2010, 2014, 2015/16 e 2017)."""
    t, inicio, saida = _texto(tp), 0, []
    while True:
        b = _bloco(t, "sports table", inicio)
        if not b:
            return saida
        inicio = t.find(b, inicio) + len(b)
        x = _tabela(b, tp)
        if x:
            saida.append(x)


def _tabela(b: str, tp: str) -> list[dict]:
    nomes = _nomes(b, tp)
    if not nomes:
        return []
    m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)
    ordem = [x.strip() for x in m.group(1).split(",")] if m else \
        [c for _, c in sorted((int(n), c.strip()) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|]+)", b))]

    def num(campo: str, cod: str) -> int:
        x = re.search(rf"\|\s*{campo}_{re.escape(cod)}\s*=\s*([+-]?\d+)", b)
        return int(x.group(1)) if x else 0

    if not ordem or any(cod not in nomes for cod in ordem):
        return []
    saida = []
    for i, cod in enumerate(ordem, 1):
        v, e, d = num("win", cod), num("draw", cod), num("loss", cod)
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1], "artigo": nomes[cod][2],
                      "jogos": v + e + d, "v": v, "e": e, "d": d,
                      "gp": num("gf", cod), "gc": num("ga", cod), "ajuste": num("adjust_points", cod)})
    return saida


def resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    t, inicio = _texto(tp), 0
    while True:
        b = _bloco(t, "sports results", inicio)
        if not b:
            return {}
        inicio = t.find(b, inicio) + len(b)
        nomes = _nomes(b, tp)
        if nomes:
            break
    saida = {}
    for a, c, gm, gv in re.findall(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*\[?\[?[^|\]\n]*?\|?(\d+)\s*[–-]\s*(\d+)", b):
        if a in nomes and c in nomes:
            saida[(nomes[a][0], nomes[c][0])] = (int(gm), int(gv))
    return saida


def resultados_todos(tp: str) -> list[tuple[str, str, int, int]]:
    """Todos os resultados das matrizes "sports results" do artigo (as que têm regra para todos os nomes; a do
    classificatório fica de fora), também os de três turnos ("match1_FTR_HY = 1–0", "match2_...", 2024 e 2025/26): [(mandante, visitante, gm, gv)]. Casa vazia ("—", "-")
    fica de fora."""
    t, inicio, saida = _texto(tp), 0, []
    while True:
        b = _bloco(t, "sports results", inicio)
        if not b:
            return saida
        inicio = t.find(b, inicio) + len(b)
        nomes = _nomes(b, tp)
        if not nomes:
            continue
        for a, c, gm, gv in re.findall(r"\|\s*match\d*_([^\s_=|]+)_([^\s_=|]+)\s*=\s*\[?\[?[^|\]\n]*?\|?(\d+)\s*[–-]\s*(\d+)", b):
            if a in nomes and c in nomes:
                saida.append((nomes[a][0], nomes[c][0], int(gm), int(gv)))
        # as outras matrizes do artigo também (2014 e 2015/16: uma por fase)


def _data(s: str) -> str | None:
    m = re.search(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", s) or None
    if m and m.group(2).lower() in MESES:
        return f"{m.group(3)}-{MESES[m.group(2).lower()]:02d}-{int(m.group(1)):02d}"
    m = re.search(r"([A-Za-z]+)\s+(\d{1,2}),?\s+(\d{4})", s)
    if m and m.group(1).lower() in MESES:
        return f"{m.group(3)}-{MESES[m.group(1).lower()]:02d}-{int(m.group(2)):02d}"
    return None


def _minuto(s: str) -> tuple[int | None, int | None]:
    m = re.match(r"\s*(\d+)(?:\s*\+\s*(\d+))?", s or "")
    if not m:
        return None, None
    mi, ac = int(m.group(1)), int(m.group(2)) if m.group(2) else None
    if ac is None and mi > 90:
        mi, ac = 90, mi - 90
    return mi, ac


def _lances(campo: str) -> tuple[list[dict], list[dict]]:
    """Os gols e os cartões de um lado da caixa ("goals1 = ..."): cada item separado por <br>, com o nome (link ou texto)
    e os modelos {{goal|..}}, {{yel|..}}, {{sent off|..}}."""
    gols, cartoes = [], []
    for item in re.split(r"<br\s*/?>", campo):
        modelos = re.findall(r"\{\{\s*(goal|yel|sent off)\s*\|((?:[^{}]|\{\{[^}]*\}\}|\[\[[^\]]*\]\])*)\}\}", item, flags=re.I)
        nome = re.sub(r"\{\{(?:[^{}]|\{\{[^}]*\}\})*\}\}", "", item)
        nome = _limpo(nome).strip(" ,;")
        if not modelos or not nome or nome == "?":   # "?": o autor não é conhecido (2006); o jogo fica sem os autores
            continue
        for mod, args in modelos:
            partes = [p.strip() for p in re.split(r"\|(?![^\[]*\]\])", args)]
            mod = mod.lower()
            if mod == "goal":
                mi, ac = _minuto(partes[0])
                extra = " ".join(partes[1:]).lower()
                tipo = "contra" if re.search(r"\bo\.?g\b|own goal", extra) else "penalti" if "pen" in extra else "normal"
                gols.append({"jogador": nome, "minuto": mi, "acrescimo": ac, "tipo": tipo})
            elif mod == "yel":
                mi, ac = _minuto(partes[0])
                cartoes.append({"jogador": nome, "minuto": mi, "acrescimo": ac, "cor": "amarelo"})
            else:   # sent off: 0 = vermelho direto; 1 ou 2 = o amarelo (1º minuto) e depois o vermelho (2º)
                if partes[0] == "0":
                    mi, ac = _minuto(partes[1] if len(partes) > 1 else "")
                    cartoes.append({"jogador": nome, "minuto": mi, "acrescimo": ac, "cor": "vermelho"})
                else:
                    mi1, ac1 = _minuto(partes[1] if len(partes) > 1 else "")
                    mi2, ac2 = _minuto(partes[2] if len(partes) > 2 else "")
                    cartoes.append({"jogador": nome, "minuto": mi1, "acrescimo": ac1, "cor": "amarelo"})
                    cartoes.append({"jogador": nome, "minuto": mi2, "acrescimo": ac2, "cor": "vermelho"})
    return gols, cartoes


def caixas(tp: str) -> list[dict]:
    saida = []
    for b in re.findall(r"\{\{\s*football ?box(.*?)\n\}\}", _texto(tp), flags=re.S | re.I):
        campos = {}
        for k, v in re.findall(r"\n\s*\|\s*(\w+)\s*=(.*)", b):
            campos[k.strip().lower()] = v.strip().rstrip("|").strip()   # "[[Lukuang football team|Lukuang]] |" (2005)
        placar = re.search(r"(\d+)\s*[–-]\s*'*(\d+)", re.sub(r"'", "", campos.get("score", "")))
        t1, t2 = _limpo(campos.get("team1", "")).strip(" |"), _limpo(campos.get("team2", "")).strip(" |")
        if not placar or not t1 or not t2:
            continue
        g1, c1 = _lances(campos.get("goals1", ""))
        g2, c2 = _lances(campos.get("goals2", ""))
        est = _limpo(campos.get("stadium", "")).split(",")[0].strip() or None
        saida.append({"data": _data(campos.get("date", "")), "team1": t1, "team2": t2,
                      "mandante": clube(t1, tp), "visitante": clube(t2, tp),
                      "gm": int(placar.group(1)), "gv": int(placar.group(2)), "estadio": est,
                      "gols": [dict(g, lado=0) for g in g1] + [dict(g, lado=1) for g in g2],
                      "cartoes": [dict(c, lado=0) for c in c1] + [dict(c, lado=1) for c in c2]})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    tp = sys.argv[1]
    if "-c" in sys.argv:
        for x in caixas(tp):
            print(x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["estadio"], "| gols",
                  len(x["gols"]), "cartões", len(x["cartoes"]))
        raise SystemExit
    for x in tabela(tp):
        print(x)
    r = resultados(tp)
    print(len(r), "resultados")
