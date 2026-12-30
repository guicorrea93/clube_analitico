"""Tabela final, matriz de resultados e caixas de jogo dos artigos de temporada da MNL na Wikipédia em inglês
(data/coleta/mya-1/wikipedia/temporadas/<artigo>.txt: "2009-10.txt", "2013.txt", "2024-25.txt"), pelos módulos
"{{#invoke:sports table", "{{#invoke:sports results" e pelas caixas "{{football box collapsible". Há tabela em todas as
temporadas da MNL (2009/10 em diante), matriz em 2013, 2015 a 2017, 2020 e de 2023 em diante, e caixas de jogo com os
autores dos gols, o estádio e o público de 2013 em diante. Os artigos da Premier League de Rangum (premier-2000.txt,
premier-2003.txt a premier-2008.txt) são esboços com a tabela da RSSSF copiada e não são lidos.

- tabela(tp): [{"pos", "clube", "nome", "artigo", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] na ordem do "team_order"
  ou dos "team1=", "team2="... do primeiro "sports table" do artigo com os nomes de todos os clubes;
- resultados(tp): {(mandante, visitante): (gm, gv)} da primeira matriz "sports results";
- caixas(tp): os jogos das caixas de jogo, com os gols de cada lado.

Uso: python coleta/mya-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_mya import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "mya-1" / "wikipedia" / "temporadas"
VARIAS: set = set()
# a temporada -> o nome do arquivo do artigo (o padrão é "AAAA-AA")
ARTIGO: dict[str, str] = {}


def _texto(tp: str) -> str:
    arq = PASTA / f"{ARTIGO.get(tp, tp.replace('/', '-'))}.txt"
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


def _nomes(b: str, tp: str) -> dict[str, tuple[str, str]] | None:
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
        nome = re.sub(r"\{\{(?:nowrap|nobr)\|([^}]*)\}\}", r"\1", nome, flags=re.I)
        nome = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()
        nome = re.sub(r"^\d+\.\s*", "", nome)   # "1. Thai Port" (2009)
        c = clube(nome, tp)
        if c is None and tp in VARIAS:
            return None
        if c is None:
            raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_mya.REGRAS)")
        art = re.search(r"\[\[([^|\]]*)", v)
        saida[cod] = (c, nome, art.group(1).strip() if art else "")
    return saida


def tabela(tp: str) -> list[dict]:
    """A primeira tabela do artigo com os nomes de todos os clubes."""
    t, inicio = _texto(tp), 0
    while True:
        b = _bloco(t, "sports table", inicio)
        if not b:
            return []
        inicio = t.find(b, inicio) + len(b)
        x = _tabela(b, tp)
        if x:
            return x


def _tabela(b: str, tp: str) -> list[dict]:
    nomes = _nomes(b, tp)
    if nomes is None:
        return []
    m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)
    ordem = [x.strip() for x in m.group(1).split(",")] if m else \
        [c for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|]+)", b))]

    def num(campo: str, cod: str) -> int:
        x = re.search(rf"\|\s*{campo}_{re.escape(cod)}\s*=\s*([+-]?\d+)", b)
        return int(x.group(1)) if x else 0

    if not ordem or any(cod not in nomes for cod in ordem):
        return []

    def rebaixado(pos: int, cod: str) -> bool:   # "status_QDH=R" ou "result15=REL"
        st = re.search(rf"\|\s*status_{re.escape(cod)}\s*=\s*([A-Z]+)", b)
        rs = re.search(rf"\|\s*result{pos}\s*=\s*([A-Za-z0-9]+)", b)
        return bool(st and "R" in st.group(1)) or bool(rs and rs.group(1).upper().startswith("REL"))

    saida = []
    for i, cod in enumerate(ordem, 1):
        v, e, d = num("win", cod), num("draw", cod), num("loss", cod)
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1], "artigo": nomes[cod][2],
                      "jogos": v + e + d, "v": v, "e": e, "d": d,
                      "gp": num("gf", cod), "gc": num("ga", cod), "ajuste": num("adjust_points", cod),
                      "rebaixado": rebaixado(i, cod)})
    return saida


def resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    t, inicio = _texto(tp), 0
    while True:
        b = _bloco(t, "sports results", inicio)
        if not b:
            return {}
        inicio = t.find(b, inicio) + len(b)
        nomes = _nomes(b, tp)
        if nomes is not None:
            break
    saida = {}
    for a, c, gm, gv in re.findall(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*(\d+)\s*[–-]\s*(\d+)", b):
        if a in nomes and c in nomes:
            saida[(nomes[a][0], nomes[c][0])] = (int(gm), int(gv))
    return saida


def _campo(b: str, nome: str) -> str:
    m = re.search(rf"\|\s*{nome}\s*=(.*?)(?=\n\s*\||\n\}}\}}|$)", b, flags=re.S)
    return m.group(1).strip() if m else ""


def _limpo(v: str) -> str:
    v = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
    v = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", v)
    return re.sub(r"\s+", " ", v).strip()


def caixas(tp: str) -> list[dict]:
    """Os jogos das caixas "football box collapsible" do artigo da temporada (2004/05 em diante, em parte): [{"data",
    "mandante", "visitante", "gm", "gv", "estadio", "publico", "gols1", "gols2"}], com os gols de cada lado como
    [(jogador, minuto, acréscimo, tipo)] ("{{goal|49|pen.|60}}": dois gols, um de pênalti; "{{goal|90+2}}"; "o.g."
    é gol contra). Caixa sem placar (jogo adiado, "v") fica de fora."""
    t, saida = _texto(tp), []
    for m in re.finditer(r"\{\{\s*football box( collapsible)?", t, flags=re.I):
        b = _bloco_de(t, m.start())
        d = re.search(r"\{\{\s*start date\s*\|\s*(\d{4})\s*\|\s*(\d{1,2})\s*\|\s*(\d{1,2})", b, flags=re.I)
        data = f"{d.group(1)}-{int(d.group(2)):02d}-{int(d.group(3)):02d}" if d else _data_texto(_limpo(_campo(b, "date")))
        sc = re.match(r"^(\d+)\s*[–-]\s*(\d+)", _limpo(_campo(b, "score")))
        n1, n2 = _limpo(_campo(b, "team1")), _limpo(_campo(b, "team2"))
        if not sc or not n1 or not n2:
            continue
        c1, c2 = clube(n1, tp), clube(n2, tp)
        if c1 is None or c2 is None:
            raise SystemExit(f"clube sem regra na Wikipédia (caixa de jogo): {n1!r} / {n2!r} ({tp})")
        pub = re.sub(r"\D", "", _limpo(_campo(b, "attendance")).split("(")[0])
        saida.append({"data": data,
                      "mandante": c1, "visitante": c2, "gm": int(sc.group(1)), "gv": int(sc.group(2)),
                      "estadio": _limpo(_campo(b, "stadium")).split("(")[0].strip() or None,
                      "publico": int(pub) if pub else None,
                      "gols1": _gols(_campo(b, "goals1")), "gols2": _gols(_campo(b, "goals2")),
                      "texto1": _campo(b, "goals1"), "texto2": _campo(b, "goals2")})
    return saida


def _data_texto(v: str) -> str | None:
    """"5 January 2013", "September 18, 2004", "2015-01-10" ou "10/1/2020" (dia/mês/ano, de 2020 a 2024/25) ->
    "2013-01-05"; "Auto Win" (os W.O. de 2017) -> None."""
    import datetime
    m = re.search(r"\b(\d{4})-(\d{1,2})-(\d{1,2})\b", v)
    try:   # a data impossível da caixa ("2015-02-30") fica sem data
        if m:
            return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3))).isoformat()
        m = re.search(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b", v)
        if m:
            return datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat()
    except ValueError:
        return None
    for rx, fmt in ((r"(\d{1,2} [A-Z][a-z]+ \d{4})", "%d %B %Y"), (r"([A-Z][a-z]+ \d{1,2}, \d{4})", "%B %d, %Y")):
        m = re.search(rx, v)
        if m:
            try:
                return datetime.datetime.strptime(m.group(1), fmt).date().isoformat()
            except ValueError:
                continue
    return None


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


def _gols(v: str) -> list[tuple] | None:
    """"[[A|Roberto]] {{goal|47|pen}}<br>{{goal|20}} [[Leung Tsz Chun]]" -> [("Roberto", 47, None, "penalti"),
    ("Leung Tsz Chun", 20, None, "normal")]; None quando uma linha não tem o nome ou um minuto não se lê. Formatos:
    "{{goal|29||40}}" (dois gols), "{{goal|23',43}}" (os minutos separados por vírgula, com "{{goal}}" sem minuto como
    ícone), "{{goal|p|56}}" e "{{goal|24|p.|69}}" (o pênalti antes ou depois do minuto), "{{goal|90+}}" (acréscimo sem
    o número), "{{goal|44|[[Penalty kick (association football)|pen.]]}}"; "o.g." e "{{og|..}}" são gol contra."""
    saida = []
    for linha in re.split(r"<br\s*/?>|\n\*|\n", v):
        linha = re.sub(r"\[\[[^|\]]*\|(pen\.?|p\.?|o\.g\.?)\]\]", r"\1", linha, flags=re.I)
        if not re.search(r"\{\{\s*(goal|og|pengoal)\s*\|", linha, flags=re.I):
            continue
        # (o "*" da lista que abre o campo, "*[[Sylla Sekou]] {{goal|11}}", fica fora do nome)
        nome = _limpo(re.sub(r"\{\{[^}]*\}\}", "", linha)).strip(" ,;").lstrip("* ").strip(" ,;")
        # o tipo fora do modelo: "{{goal|49}} ([[Penalty kick ...|pen.]])" (2019/20)
        fora = re.search(r"\(\s*(pen|p|o\.?\s?g)\.?\s*\)", nome, flags=re.I)
        tipo_fora = ("contra" if fora.group(1).lower().startswith("o") else "penalti") if fora else None
        nome = re.sub(r"\s*\(\s*(pen|p|o\.?\s?g)\.?\s*\)", "", nome, flags=re.I).strip(" ,;")
        if len(nome) < 3:   # o nome curto do link ("[[James Ha|Ha]]"): o título do artigo, sem a desambiguação
            alvo = next((a for a, d in re.findall(r"\[\[([^|\]]*)\|([^\]]*)\]\]", linha) if d.strip() == nome), None)
            if alvo:
                nome = re.sub(r"\s*\([^)]*\)$", "", alvo).strip()
        if not nome:
            return None
        # o número que a Wikipédia põe para separar dois jogadores de mesmo nome ("Nyi Nyi Aung(2)", "Nyi Nyi Aung2",
        # "Nyi Nyi Aung 2", "Aung Moe Htwe(1)"): uma grafia só, "Nyi Nyi Aung (2)"
        nome = re.sub(r"\s*\(?([1-9])\)?$", r" (\1)", nome)
        for g in re.finditer(r"\{\{\s*(goal|og|pengoal)\s*\|([^}]*)\}\}", linha, flags=re.I):
            base = "contra" if g.group(1).lower() == "og" else "penalti" if g.group(1).lower() == "pengoal" else "normal"
            base = tipo_fora or base
            fichas = [p.strip() for p in re.split(r"[|,]", g.group(2))]
            pendente = None
            for f in fichas:
                fl = f.lower().strip(" .'")
                if fl in ("", "?"):
                    continue
                if fl in ("pen", "p", "penalty"):
                    tipo = "penalti"
                elif fl in ("og", "o.g", "o g", "own goal"):
                    tipo = "contra"
                else:
                    tipo = None
                if tipo:
                    if saida and pendente is None and f is not fichas[0]:
                        saida[-1] = saida[-1][:3] + (tipo,)
                    else:
                        pendente = tipo
                    continue
                mm = re.fullmatch(r"(\d+)\s*(?:\+\s*(\d*))?'?", f.strip())
                if not mm:
                    return None
                saida.append((nome, int(mm.group(1)), int(mm.group(2)) if mm.group(2) else None, pendente or base))
                pendente = None
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in tabela(sys.argv[1]):
        print(x)
    print(len(resultados(sys.argv[1])), "resultados")
