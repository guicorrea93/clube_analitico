"""Tabela final, matriz de resultados e caixas de jogo dos artigos de temporada da Wikipédia em inglês
(data/coleta/mdv-1/wikipedia/temporadas/<artigo>.txt: "2007.txt", "2019-20.txt"; de 2000 a 2006 não há artigo).

- tabela(tp, fase): [{"pos", "clube", "nome", "artigo", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] na ordem do
  "team_order" ou dos "team1=", "team2="... do "sports table" do artigo com os nomes de todos os clubes; com fase=2, a
  segunda tabela completa (a do playoff do título de 2011 a 2014 e 2019/20, ou a da segunda fase de 2007 e 2008);
- resultados(tp): {(mandante, visitante): (gm, gv)} da primeira matriz "sports results" (2015 a 2017, 2019/20 e
  2025/26);
- caixas(tp): os jogos das caixas "football box collapsible" e "footballbox collapsible" (poucas em 2008, 2012 e 2013;
  as rodadas 1 a 14 de 2012 nos artigos de rodada, rodadas/2012-1.txt e 2012-2.txt; quase todos os jogos de 2014 a
  2019/20 e de 2025/26; parte de 2023): data, clubes, placar, estádio, público, os gols de cada lado
  ("[[Viliam Macko|Viliam]] {{goal|19}}"; o nome é o título do artigo do jogador, sem a desambiguação, quando há o
  link) e os cartões ("{{yel|16}}" amarelo; "{{sent off|0|86}}" e "{{sent off|1|86}}" vermelho).

Uso: python coleta/mdv-1/wiki.py <temporada>
"""
from __future__ import annotations

import datetime
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_mdv import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "mdv-1" / "wikipedia" / "temporadas"
# os nomes que não são da liga (a repescagem com os clubes da 2ª divisão), para conferir: {(temporada, nome)}
FORA: set = set()


def _texto(tp: str, rodadas: bool = False) -> str:
    arq = PASTA / f"{tp.replace('/', '-')}.txt"
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    if rodadas:   # as caixas de jogo dos artigos de rodada (2012), antes das do artigo da temporada
        rod = sorted((PASTA.parent / "rodadas").glob(f"{tp.replace('/', '-')}-*.txt"))
        t = "\n".join(a.read_text(encoding="utf-8") for a in rod) + "\n" + t
    return t


def _bloco(t: str, modulo: str, inicio: int = 0) -> str:
    i = t.lower().find("{{#invoke:" + modulo, inicio)   # "Sports table" ou "sports table"
    if i < 0:
        return ""
    return _bloco_de(t, i)


def _bloco_de(t: str, i: int) -> str:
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


def _nomes(b: str, tp: str) -> dict[str, tuple[str, str, str]] | None:
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
        nome = re.sub(r"\{\{(?:nowrap|nobr)\|([^}]*)\}\}", r"\1", nome, flags=re.I)
        nome = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()
        c = clube(nome, tp)
        art = re.search(r"\[\[([^|\]]*)", v)
        if c is None and art:
            c = clube(art.group(1), tp)
        if c is None:   # a tabela ou a matriz de outra competição (a repescagem com os da 2ª divisão): fica de fora
            FORA.add((tp, nome))
            return None
        saida[cod] = (c, nome, art.group(1).strip() if art else "")
    return saida


def tabelas(tp: str) -> list[list[dict]]:
    """As tabelas "sports table" do artigo com os nomes de todos os clubes, na ordem."""
    t, inicio, saida = _texto(tp), 0, []
    while True:
        b = _bloco(t, "sports table", inicio)
        if not b:
            return saida
        inicio = t.find(b, inicio) + len(b)
        x = _tabela(b, tp)
        if x:
            saida.append(x)


def tabela(tp: str, fase: int = 1) -> list[dict]:
    ts = tabelas(tp)
    return ts[fase - 1] if len(ts) >= fase else []


def _tabela(b: str, tp: str) -> list[dict]:
    nomes = _nomes(b, tp)
    if not nomes:
        return []
    m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)
    ordem = [x.strip() for x in m.group(1).split(",") if x.strip()] if m else \
        [c for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|]+)", b))]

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


def resultados(tp: str) -> list[tuple[str, str, int, int]]:
    """As casas de todas as matrizes "sports results" da liga: [(clube da linha, clube da coluna, gols da linha, gols da
    coluna)]. Nas Maldivas a matriz é por turno ("Round 1 ╲ Round 2", 2015 e 2019/20; "Round One & Two", 2017; a do 3º
    turno à parte, 2016 e 2019/20) ou repete a tabela de confrontos (2025/26), e não por mando: a conferência é pelo par."""
    t, inicio, saida = _texto(tp), 0, []
    while True:
        b = _bloco(t, "sports results", inicio)
        if not b:
            return saida
        inicio = t.find(b, inicio) + len(b)
        nomes = _nomes(b, tp)
        if not nomes:
            continue
        for a, c, gm, gv in re.findall(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*(\d+)\s*[–-]\s*(\d+)", b):
            if a in nomes and c in nomes:
                saida.append((nomes[a][0], nomes[c][0], int(gm), int(gv)))


def _parametros(b: str) -> dict[str, str]:
    """Os parâmetros "nome=valor" do modelo, separados pelos "|" de fora dos [[...]] e {{...}} (as caixas de 2023 vêm
    numa linha só)."""
    corpo = b[2:-2] if b.startswith("{{") and b.endswith("}}") else b
    partes, nivel, atual, i = [], 0, "", 0
    while i < len(corpo):
        par = corpo[i:i + 2]
        if par in ("{{", "[["):
            nivel, atual, i = nivel + 1, atual + par, i + 2
        elif par in ("}}", "]]"):
            nivel, atual, i = max(nivel - 1, 0), atual + par, i + 2
        elif corpo[i] == "|" and nivel == 0:
            partes.append(atual)
            atual, i = "", i + 1
        else:
            atual, i = atual + corpo[i], i + 1
    partes.append(atual)
    saida = {}
    for p in partes[1:]:
        if "=" in p:
            k, v = p.split("=", 1)
            saida[k.strip().lower()] = v.strip()
    return saida


_CACHE_PARAM: dict[int, dict] = {}


def _campo(b: str, nome: str) -> str:
    chave = hash(b)
    if chave not in _CACHE_PARAM:
        _CACHE_PARAM[chave] = _parametros(b)
    return _CACHE_PARAM[chave].get(nome, "")


def _limpo(v: str) -> str:
    v = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
    v = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", v)
    return re.sub(r"\s+", " ", v).strip()


MESES = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august",
                                      "september", "october", "november", "december"], 1)}


def _data(v: str) -> str | None:
    d = re.search(r"\{\{\s*start date\s*\|\s*(\d{4})\s*\|\s*(\d{1,2})\s*\|\s*(\d{1,2})", v, flags=re.I)
    if d:
        return f"{d.group(1)}-{int(d.group(2)):02d}-{int(d.group(3)):02d}"
    s = _limpo(v)
    m = re.search(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", s)
    if m and m.group(2).lower() in MESES:
        return datetime.date(int(m.group(3)), MESES[m.group(2).lower()], int(m.group(1))).isoformat()
    m = re.search(r"([A-Za-z]+)\s+(\d{1,2}),?\s+(\d{4})", s)
    if m and m.group(1).lower() in MESES:
        return datetime.date(int(m.group(3)), MESES[m.group(1).lower()], int(m.group(2))).isoformat()
    return None


def _jogador(linha: str) -> str:
    """O nome do jogador da linha: o título do artigo (sem a desambiguação) quando há o link, ou o texto."""
    sem = re.sub(r"\{\{[^}]*\}\}", "", linha)
    link = re.search(r"\[\[([^|\]]*)(?:\|([^\]]*))?\]\]", sem)
    if link:
        return re.sub(r"\s*\([^)]*\)$", "", link.group(1)).strip()
    return _limpo(sem).strip(" ,;")


def _lado(v: str) -> tuple[list[tuple], list[tuple]] | None:
    """Gols e cartões de um lado da caixa: ([(jogador, minuto, acréscimo, tipo)], [(jogador, minuto, acréscimo, cor)]);
    None quando um gol não se lê (linha sem nome ou minuto estranho). "{{goal|29||40}}" são dois gols; "{{goal|90+1|pen.}}"
    é pênalti no acréscimo; "o.g." é gol contra."""
    gols, cartoes = [], []
    for linha in re.split(r"<br\s*/?>|\n\*|\n", v):
        linha = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", linha)
        linha = re.sub(r"\[\[[^|\]]*\|(pen\.?|p\.?|o\.g\.?)\]\]", r"\1", linha, flags=re.I)
        tem_gol = re.search(r"\{\{\s*(goal|og|pengoal)\s*\|", linha, flags=re.I)
        tem_cartao = re.search(r"\{\{\s*(yel|sent off|red)\s*\|", linha, flags=re.I)
        if not tem_gol and not tem_cartao:
            continue
        nome = _jogador(linha)
        if not nome:
            if tem_gol:
                return None
            continue
        for c in re.finditer(r"\{\{\s*(yel|sent off|red)\s*\|([^}]*)\}\}", linha, flags=re.I):
            partes = [p.strip() for p in c.group(2).split("|")]
            if c.group(1).lower() == "sent off":
                partes = partes[1:]
            mm = re.fullmatch(r"(\d+)(?:\+(\d*))?'?", partes[0]) if partes else None
            cor = "amarelo" if c.group(1).lower() == "yel" else "vermelho"
            cartoes.append((nome, int(mm.group(1)) if mm else None, int(mm.group(2)) if mm and mm.group(2) else None, cor))
        for g in re.finditer(r"\{\{\s*(goal|og|pengoal)\s*\|([^}]*)\}\}", linha, flags=re.I):
            base = "contra" if g.group(1).lower() == "og" else "penalti" if g.group(1).lower() == "pengoal" else "normal"
            fichas = [p.strip() for p in re.split(r"[|,]", g.group(2))]
            for k, f in enumerate(fichas):
                fl = f.lower().strip(" .'")
                if fl in ("", "?"):
                    continue
                tipo = "penalti" if fl in ("pen", "p", "penalty") else "contra" if fl in ("og", "o.g", "o g", "own goal") else None
                if tipo:
                    if gols and k > 0:
                        gols[-1] = gols[-1][:3] + (tipo,)
                    continue
                mm = re.fullmatch(r"(\d+)\s*(?:\+\s*(\d*))?'?", f)
                if not mm:
                    return None
                gols.append((nome, int(mm.group(1)), int(mm.group(2)) if mm.group(2) else None, base))
    return gols, cartoes


def caixas(tp: str) -> list[dict]:
    """Os jogos das caixas "football box collapsible" do artigo da temporada, na ordem. Caixa sem placar (jogo adiado,
    "v") fica de fora."""
    t, saida = _texto(tp, rodadas=True), []
    # "football box" e "footballbox" (sem o espaço, as 71 caixas de 2014; conferência de 30/12/2026)
    for m in re.finditer(r"\{\{\s*football ?box( collapsible)?", t, flags=re.I):
        b = _bloco_de(t, m.start())
        sc = re.match(r"^(\d+)\s*[–-]\s*(\d+)", _limpo(_campo(b, "score")))
        n1, n2 = _campo(b, "team1"), _campo(b, "team2")
        if not sc or not _limpo(n1) or not _limpo(n2):
            continue
        c1 = clube(_limpo(n1), tp) or clube(_jogador(n1), tp)
        c2 = clube(_limpo(n2), tp) or clube(_jogador(n2), tp)
        if c1 is None or c2 is None:   # o jogo da repescagem ou da copa com um clube de fora: fica de fora
            FORA.add((tp, _limpo(n1) if c1 is None else _limpo(n2)))
            continue
        pub = re.sub(r"\D", "", _limpo(_campo(b, "attendance")).split("(")[0])
        l1, l2 = _lado(_campo(b, "goals1")), _lado(_campo(b, "goals2"))
        saida.append({"data": _data(_campo(b, "date")), "rodada": _limpo(_campo(b, "round")),
                      "mandante": c1, "visitante": c2, "gm": int(sc.group(1)), "gv": int(sc.group(2)),
                      "placar_texto": _limpo(_campo(b, "score")),
                      "estadio": _limpo(_campo(b, "stadium")).split(",")[0].strip() or None,
                      "publico": int(pub) if pub else None,
                      "gols1": l1[0] if l1 else None, "gols2": l2[0] if l2 else None,
                      "cartoes1": l1[1] if l1 else [], "cartoes2": l2[1] if l2 else [],
                      "texto1": _campo(b, "goals1"), "texto2": _campo(b, "goals2")})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for k, tb in enumerate(tabelas(sys.argv[1]), 1):
        print("tabela", k)
        for x in tb:
            print(" ", x["pos"], x["clube"], x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"], x["ajuste"])
    print(len(resultados(sys.argv[1])), "casas de matriz")
    cx = caixas(sys.argv[1])
    print("fora:", sorted(FORA))
    print(len(cx), "caixas;", sum(1 for x in cx if x["gols1"] is None or x["gols2"] is None), "sem gols lidos")
    for x in cx[:3]:
        print(x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], x["gols1"], x["gols2"], x["cartoes1"])
