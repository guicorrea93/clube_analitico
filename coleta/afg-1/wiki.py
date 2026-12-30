"""Tabelas, matriz de resultados e caixas de jogo dos artigos de temporada da Wikipédia em inglês
(data/coleta/afg-1/wikipedia/temporadas/<artigo>.txt: "2007-kabul.txt" (a Kabul Premier League de 2007), "2012.txt" a
"2020.txt" (a Afghan Premier League), "2022.txt", "2024.txt", "2024-25.txt" e "2025.txt" (a Champions League; o artigo
"2025–26" é o mesmo da "2025"); 2021 e 2026 não têm artigo).

- tabelas(tp): as tabelas do artigo com os nomes de todos os clubes, na ordem: as "sports table" (2016 a 2025) e as
  tabelas em wikitext ("{| class="wikitable"", 2007 e 2012 a 2015: "|align=left| De Maiwand Atalan |3||2||1||0||7||2|||+5||
  '''7'''"); cada uma [{"pos", "clube", "nome", "artigo", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}];
- resultados(tp): as casas da matriz "sports results" (2024/25);
- caixas(tp): os jogos das caixas "football box (collapsible)" (2012 a 2016, a fase final de 2017 a 2020 e 2024):
  data, clubes, placar, estádio, público, os gols de cada lado ("[[Sohrab Afghan]] {{goal|69}}, [[Shayak Dost]]
  {{goal|75}}"; "Farhad {{goal}}", sem o minuto; o nome é o título do artigo do jogador, sem a desambiguação, quando
  há o link) e os cartões ("{{yel|16}}" amarelo; "{{sent off|0|86}}" e "{{sent off|1|86}}" vermelho).

Uso: python coleta/afg-1/wiki.py <temporada>
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_afg import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "afg-1" / "wikipedia" / "temporadas"
# os nomes que não são da liga (a repescagem com os clubes da 2ª divisão), para conferir: {(temporada, nome)}
FORA: set = set()


def _texto(tp: str) -> str:
    arq = PASTA / (f"{tp}-kabul.txt" if tp < "2012" else f"{tp.replace('/', '-')}.txt")
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def _wikitables(tp: str) -> list[list[dict]]:
    """As tabelas em wikitext ("{| class="wikitable"") com os nomes de todos os clubes e os números (jogos, V, E, D,
    GP, GC, [saldo,] pontos)."""
    saida = []
    for bloco in re.findall(r"\{\|.*?\n\|\}", _texto(tp), flags=re.S):
        linhas_t = []
        for linha in re.split(r"\n\|-[^\n]*", bloco):
            celulas = []
            for l in linha.split("\n"):
                l = l.strip()
                if not l.startswith("|") or l.startswith(("|}", "|-", "|+")):
                    continue
                for c in l[1:].split("||"):
                    c = c.strip().lstrip("|")   # "|||+5" (2012): a célula do saldo depois de "||"
                    c = re.sub(r"^\s*(?:style|align|bgcolor)\s*=[^|\[]*\|", "", c)   # o atributo da célula
                    celulas.append(c.strip())
            nome_i = next((k for k, c in enumerate(celulas) if re.search(r"[A-Za-z]{3}", _limpo(c))), None)
            if nome_i is None:
                continue
            nums = []
            for c in celulas[nome_i + 1:]:
                m = re.fullmatch(r"([+\-–−]?)\s*(\d+)", _limpo(c))
                if not m:
                    break
                nums.append(-int(m.group(2)) if m.group(1) in "-–−" and m.group(1) else int(m.group(2)))
            if len(nums) < 7:
                continue
            pts = nums[7] if len(nums) >= 8 and nums[6] == nums[4] - nums[5] else nums[6]
            nome = _limpo(celulas[nome_i])
            art = re.search(r"\[\[([^|\]]*)", celulas[nome_i])
            c = clube(nome, tp) or (clube(art.group(1), tp) if art else None)
            if c is None:
                FORA.add((tp, nome))
                linhas_t = []
                break
            linhas_t.append({"pos": len(linhas_t) + 1, "clube": c, "nome": nome, "artigo": art.group(1) if art else "",
                             "jogos": nums[0], "v": nums[1], "e": nums[2], "d": nums[3], "gp": nums[4], "gc": nums[5],
                             "pontos": pts, "ajuste": pts - 3 * nums[1] - nums[2]})
        if linhas_t:
            saida.append(linhas_t)
    return saida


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
    """As tabelas "sports table" do artigo com os nomes de todos os clubes, na ordem; sem nenhuma, as em wikitext."""
    t, inicio, saida = _texto(tp), 0, []
    while True:
        b = _bloco(t, "sports table", inicio)
        if not b:
            return saida or _wikitables(tp)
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
    coluna)]. Só a 2024/25 tem matriz ("null" nos jogos que ela não tem)."""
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
    v = html.unescape(v)   # "1 &ndash; 3" (2014)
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
    m = re.search(r"(\d{1,2})\.(\d{1,2})\.(\d{4})", s)   # "18.09.2012" (2012)
    if m:
        return datetime.date(int(m.group(3)), int(m.group(2)), int(m.group(1))).isoformat()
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
    v = re.sub(r"\{\{\s*goal\s*\}\}\s*(\d+)'", r"{{goal|\1}}", v, flags=re.I)   # "Noorzai, {{goal}} 75'" (2012)
    v = re.sub(r"\{\{\s*goal\s*\}\}", "{{goal|semminuto}}", v, flags=re.I)   # "Farhad {{goal}}" (2014): sem o minuto
    for linha in re.split(r"<br\s*/?>|\n\*|\n|(?<=\}\})\s*,\s*", v):
        linha = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", linha).strip().lstrip("*").strip()   # "* Khairkhah" (2020)
        linha = re.sub(r"\[\[[^|\]]*\|(pen\.?|p\.?|o\.g\.?)\]\]", r"\1", linha, flags=re.I)
        contra = bool(re.search(r"\(\s*o\.?\s*g\.?\s*\)", linha, flags=re.I))   # "Gariwal (o.g.) {{goal|30}}" (2014)
        linha = re.sub(r"\(\s*o\.?\s*g\.?\s*\)", "", linha, flags=re.I)
        # "Agha {{goal|59}} <small>([[Penalty kick (association football)|pen.]])</small>" (2014): pênalti
        penal = bool(re.search(r"\(\s*pen\.?\s*\)", linha, flags=re.I))
        linha = re.sub(r"<small>\s*\(\s*pen\.?\s*\)\s*</small>|\(\s*pen\.?\s*\)", "", linha, flags=re.I)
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
            base = "contra" if g.group(1).lower() == "og" or contra else \
                "penalti" if g.group(1).lower() == "pengoal" or penal else "normal"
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
                if fl == "semminuto":
                    gols.append((nome, None, None, base))
                    continue
                mm = re.fullmatch(r"(\d+)\s*(?:\+\s*(\d*))?'?", f)
                if not mm:
                    return None
                gols.append((nome, int(mm.group(1)), int(mm.group(2)) if mm.group(2) else None, base))
    return gols, cartoes


def caixas(tp: str) -> list[dict]:
    """Os jogos das caixas "football box collapsible" do artigo da temporada, na ordem. Caixa sem placar (jogo adiado,
    "v") fica de fora."""
    t, saida = _texto(tp), []
    for m in re.finditer(r"\{\{\s*football ?box( collapsible)?", t, flags=re.I):   # "footballbox collapsible" (2012)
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
        # a hora local da caixa ("16:00 AFT", "<small>14:30 AFT</small>", "15:30"; "13:0", quebrada, fica sem)
        hr = re.search(r"(?<!\d)(\d{1,2})[:.](\d{2})\b", _campo(b, "time"))
        saida.append({"data": _data(_campo(b, "date")), "rodada": _limpo(_campo(b, "round")),
                      "hora": f"{int(hr.group(1)):02d}:{hr.group(2)}" if hr else None,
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
