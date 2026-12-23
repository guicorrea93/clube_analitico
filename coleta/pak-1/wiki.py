"""Os artigos de temporada da Wikipédia em inglês (data/coleta/pak-1/wikipedia/temporadas/): a liga ("2004.txt",
"2018-19.txt") e o campeonato nacional ("1957-nfc.txt", "1961-62-nfc.txt"). Módulos "{{#invoke:sports table" (tabela),
"{{#invoke:sports results" (matriz de resultados) e "{{Football box" (a ficha do jogo: data, placar, autores, pênaltis).

- tabela(tp): a primeira tabela do artigo com os nomes de todos os clubes (a liga);
- resultados(tp): {(mandante, visitante): (gm, gv)} da primeira matriz de resultados;
- secoes(tp): as seções do artigo do campeonato nacional, cada uma com as tabelas e as fichas de jogo (parte2.py).

Uso: python coleta/pak-1/wiki.py <temporada>
"""
from __future__ import annotations

import datetime
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_pak import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "pak-1" / "wikipedia" / "temporadas"
MESES = {m: i + 1 for i, m in enumerate("january february march april may june july august september october november "
                                        "december".split())}


def arquivo(tp: str) -> Path:
    """"2018/19" -> 2018-19.txt (a liga, de 2004 em diante); "1961/62" -> 1961-62-nfc.txt (o campeonato nacional)."""
    base = tp.replace("/", "-")
    return PASTA / (f"{base}.txt" if tp >= "2004" else f"{base}-nfc.txt")


def _texto(tp: str) -> str:
    arq = arquivo(tp)
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def _bloco(t: str, modulo: str, inicio: int = 0) -> str:
    i = t.lower().find("{{#invoke:" + modulo, inicio)   # "Sports table" ou "sports table"
    if i < 0:
        return ""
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


def limpo(v: str) -> str:
    v = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", v, flags=re.S)
    v = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
    v = re.sub(r"\{\{(?:nowrap|nobr)\|([^}]*)\}\}", r"\1", v, flags=re.I)
    v = re.sub(r"<[^>]+>|\{\{[^}]*\}\}|'''?", "", v)
    return re.sub(r"\s+", " ", v).strip()


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_pak.REGRAS)")
    return c


def _nomes(b: str, tp: str) -> dict[str, tuple[str, str]]:
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^=|]+?)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = re.sub(r"\s*''\(withdrew\)''", "", limpo(v))
        saida[cod.strip()] = (_c(nome, tp), nome)
    return saida


def _tabela(b: str, tp: str) -> list[dict]:
    nomes = _nomes(b, tp)
    m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)
    ordem = [x.strip() for x in m.group(1).split(",")] if m else \
        [c.strip() for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^|\n]+)", b))]
    wp = re.search(r"\|\s*winpoints\s*=\s*(\d+)", b)

    def num(campo: str, cod: str) -> int:
        x = re.search(rf"\|\s*{campo}_{re.escape(cod)}\s*=\s*([+-]?\d+)", b)
        return int(x.group(1)) if x else 0

    if not ordem or any(cod not in nomes for cod in ordem):
        return []
    saida = []
    for i, cod in enumerate(ordem, 1):
        v, e, d = num("win", cod), num("draw", cod), num("loss", cod)
        st = re.search(rf"\|\s*status_{re.escape(cod)}\s*=\s*([A-Z]+)", b)
        rs = re.search(rf"\|\s*result{i}\s*=\s*([A-Za-z0-9]+)", b)
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1], "jogos": v + e + d, "v": v, "e": e, "d": d,
                      "gp": num("gf", cod), "gc": num("ga", cod), "ajuste": num("adjust_points", cod),
                      "pv": int(wp.group(1)) if wp else 3,
                      "rebaixado": bool(st and "R" in st.group(1)) or bool(rs and rs.group(1).upper().startswith("REL"))})
    return saida


def tabelas(tp: str) -> list[tuple[int, list[dict]]]:
    """Todas as tabelas do artigo, com a posição de cada uma no texto."""
    t, inicio, saida = _texto(tp), 0, []
    while True:
        b = _bloco(t, "sports table", inicio)
        if not b:
            return saida
        pos = t.find(b, inicio)
        inicio = pos + len(b)
        x = _tabela(b, tp)
        if x:
            saida.append((pos, x))


def tabela(tp: str) -> list[dict]:
    ts = tabelas(tp)
    return ts[0][1] if ts else []


def resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    t = _texto(tp)
    b = _bloco(t, "sports results")
    if not b:
        return {}
    codigos = {}
    for cod, v in re.findall(r"\|\s*name_([^=|]+?)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        codigos[cod.strip()] = _c(limpo(v), tp)
    saida = {}
    for a, c, gm, gv in re.findall(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*(?:\[[^\s\]]*\s+)?(\d+)\s*[–-]\s*(\d+)", b):
        if a in codigos and c in codigos:
            saida[(codigos[a], codigos[c])] = (int(gm), int(gv))
    return saida


def _campo(b: str, nome: str) -> str:
    """O valor do campo da ficha, também em mais de uma linha (os autores de 1957: "*Ashraf {{goal}}" numa linha e
    "*Mari {{goal}}" na de baixo), até o próximo "| campo =". """
    m = re.search(rf"^\s*\|\s*{nome}\s*=(.*?)(?=^\s*\|\s*\w+\s*=|\Z)", b, flags=re.M | re.S)
    return m.group(1).strip() if m else ""


def _data(s: str) -> str | None:
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    m = re.search(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", s)
    if m and m.group(2).lower() in MESES:
        return datetime.date(int(m.group(3)), MESES[m.group(2).lower()], int(m.group(1))).isoformat()
    return None


def gols(s: str) -> list[tuple[str, int | None, str]] | None:
    """"*Rafique {{goal}}", "Mahmood {{goal|15}} {{goal|67}}<br>Abbas {{goal|11||61}}" -> [(nome, minuto, tipo)...];
    None quando o texto não se lê ou falta um autor ("?" no lugar do nome)."""
    s = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{efn[^}]*\}\}", "", s)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\{\{(?:sortname|nowrap)\|([^}|]*)\|([^}|]*)[^}]*\}\}", r"\1 \2", s, flags=re.I)
    saida = []
    for item in re.split(r"<br\s*/?>|\n", s):
        item = item.strip(" *")
        if not item:
            continue
        m = re.fullmatch(r"(.*?)\s*((?:\{\{goal[^}]*\}\}\s*)+)", item, flags=re.I)
        if not m or not m.group(1).strip(" ,"):
            return None
        nome = re.sub(r"\s+", " ", m.group(1)).strip(" ,'")
        if nome == "?":   # o autor desconhecido: os gols do jogo ficam sem autor
            return None
        for g in re.findall(r"\{\{goal([^}]*)\}\}", m.group(2), flags=re.I):
            partes = g.split("|")[1:]
            if not partes or not any(p.strip() for p in partes):
                saida.append((nome, None, "normal"))
                continue
            sem_tipo = False
            for p in (x.strip().lower() for x in partes):
                if not p:
                    continue
                tipo = "penalti" if p.startswith("pen") else "contra" if p.rstrip(".") in ("o.g", "og") else None
                if tipo:
                    if sem_tipo and saida:
                        saida[-1] = (saida[-1][0], saida[-1][1], tipo)
                    else:
                        saida.append((nome, None, tipo))
                    sem_tipo = False
                    continue
                mm = re.fullmatch(r"~?(\d+)(?:\+(\d+))?'?", p)
                if not mm and p != "?":
                    return None
                saida.append((nome, int(mm.group(1)) + int(mm.group(2) or 0) if mm else None, "normal"))
                sem_tipo = True
    return saida


def fichas(txt: str, tp: str) -> list[dict]:
    """As fichas "{{Football box" do trecho, na ordem."""
    saida = []
    for b in re.split(r"\{\{\s*football ?box(?: collapsible)?\s*\n", txt, flags=re.I)[1:]:
        b = b.split("\n}}", 1)[0]
        n1, n2 = limpo(_campo(b, "team1")), limpo(_campo(b, "team2"))
        sc = _campo(b, "score")
        placar = re.search(r"(\d+)\s*[–-]\s*(\d+)", limpo(sc))
        pen = re.search(r"(\d+)\s*[–-]\s*(\d+)", _campo(b, "penaltyscore"))
        g1, g2 = gols(_campo(b, "goals1")), gols(_campo(b, "goals2"))
        saida.append({"data": _data(_campo(b, "date")), "data_texto": limpo(_campo(b, "date")),
                      "mandante": _c(n1, tp), "visitante": _c(n2, tp), "nome_m": n1, "nome_v": n2,
                      "gm": int(placar.group(1)) if placar else None, "gv": int(placar.group(2)) if placar else None,
                      "placar_texto": limpo(sc), "pm": int(pen.group(1)) if pen else None,
                      "pv": int(pen.group(2)) if pen else None,
                      "aet": bool(re.search(r"(?i)a\.?e\.?t|extra time", sc)) and "no extra time" not in
                      _campo(b, "note").lower(),
                      "nota": limpo(_campo(b, "note")), "gols": (g1, g2),
                      "estadio": limpo(_campo(b, "stadium")), "publico": _campo(b, "attendance")})
    return saida


def secoes(tp: str) -> list[dict]:
    """As seções do artigo, em ordem: [{"h2", "h3", "h4", "tabelas": [...], "fichas": [...]}] (só as que têm tabela ou
    ficha)."""
    t = _texto(tp)
    for fim in ("== References", "==References", "== Statistics", "==Statistics"):
        if fim in t:
            t = t[:t.find(fim)]
    partes = re.split(r"(?m)^(=+)\s*([^=\n]+?)\s*\1\s*$", t)
    saida, h = [], {2: "", 3: "", 4: ""}
    for k in range(1, len(partes), 3):
        nivel, titulo, txt = len(partes[k]), partes[k + 1].strip(), partes[k + 2]
        h[nivel] = titulo
        for n in range(nivel + 1, 5):
            h[n] = ""
        tabs = []
        inicio = 0
        while True:
            b = _bloco(txt, "sports table", inicio)
            if not b:
                break
            inicio = txt.find(b, inicio) + len(b)
            x = _tabela(b, tp)
            if x:
                tabs.append(x)
        fs = fichas(txt, tp)
        if tabs or fs:
            saida.append({"h2": h[2], "h3": h[3], "h4": h[4], "tabelas": tabs, "fichas": fs})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    tp = sys.argv[1]
    if tp < "2004":
        for s in secoes(tp):
            print(s["h2"], "|", s["h3"], "|", s["h4"], "| tabelas", [len(x) for x in s["tabelas"]], "| fichas", len(s["fichas"]))
            for j in s["fichas"]:
                print("   ", j["data"], j["mandante"], j["gm"], j["gv"], j["visitante"], j["pm"], j["pv"], j["aet"],
                      None if j["gols"][0] is None or j["gols"][1] is None else len(j["gols"][0]) + len(j["gols"][1]))
    else:
        for x in tabela(tp):
            print(x)
        print(len(resultados(tp)), "resultados")
