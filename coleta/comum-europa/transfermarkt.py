"""Transfermarkt: calendário da temporada (gesamtspielplan) e autores dos gols na ficha do jogo (spielbericht).

Revisão PT-019 (Português) e DE-010 (Alemão): completa os jogos que ficam sem autor (a ESPN falta ou não fecha com o
placar, a ficha do ogol vem incompleta). Só os jogos que faltam são baixados (a lista de pendentes de cada liga).

Calendário: cada jogo é um link "ergebnis-link" com o id da ficha e o placar ("3:0"); a data vem do link "datum/AAAA-MM-DD"
da linha e fica em branco nos jogos seguintes do mesmo dia.
Ficha: a seção id="sb-tore" traz um <li> por gol, "sb-aktion-heim" (gol do mandante) ou "sb-aktion-gast"; o minuto é a
posição do sprite do relógio (36 px por minuto, 10 por linha: minuto = x/36 + 1 + 10 * y/36) e o acréscimo, o texto do
sprite ("+2"); "Penalty" = pênalti; "Own-goal" = gol contra (fica no lado que ganhou o gol).

Uso como biblioteca: calendario(html) -> [{"id", "data", "gm", "gv"}]; gols(html) -> [(lado, jogador, minuto, acrescimo,
tipo)], com lado "m" ou "v"; achar(calendario, data, gm, gv, mandante, visitante) -> id ou None.
"""
from __future__ import annotations

import html as html_m
import re
import unicodedata
from datetime import date, timedelta

URL_CAL = "https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/{comp}?saison_id={ano}"
URL_FICHA = "https://www.transfermarkt.com/x/index/spielbericht/{id}"


def calendario(texto: str) -> list[dict]:
    res, data = [], None
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", texto, re.S):
        d = re.search(r'class="hide-for-small">[^<]*<a href="[^"]*datum/(\d{4}-\d{2}-\d{2})', tr)
        if d:
            data = d.group(1)
        m = (re.search(r'class="ergebnis-link" id="(\d+)"[^>]*>\s*(\d+):(\d+)\s*<', tr)   # (o link "Match preview" tem a
             or re.search(r'<a [^>]*href="[^"]*/spielbericht/(\d+)"[^>]*>\s*(\d+):(\d+)\s*<', tr))   # ficha no href)
        if not m:
            continue
        times = re.findall(r'<a title="([^"]+)" href="[^"]*/spielplan/verein/', tr)   # mandante primeiro, visitante por último
        res.append({"id": m.group(1), "data": data, "gm": int(m.group(2)), "gv": int(m.group(3)),
                    "m": html_m.unescape(times[0]) if times else "", "v": html_m.unescape(times[-1]) if len(times) > 1 else ""})
    return res


def _tokens(s: str) -> set[str]:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return {t for t in re.findall(r"[a-z]{3,}", s)} - {"club", "clube", "sport", "futebol", "football", "verein"}


def achar(cal: list[dict], data: str | None, gm: int, gv: int, m: str = "", v: str = "") -> str | None:
    """Id do jogo de mesmo placar na mesma data (ou a um dia dela), quando só um serve; com mais de um, o que tem palavras
    dos nomes dos dois clubes (m, v)."""
    if not data:
        return None
    d = date.fromisoformat(data)
    for delta in (0, 1, -1):
        dd = (d + timedelta(days=delta)).isoformat()
        c = [x for x in cal if x["data"] == dd and (x["gm"], x["gv"]) == (gm, gv)]
        if len(c) > 1:
            c = [x for x in c if _tokens(m) & _tokens(x["m"]) and _tokens(v) & _tokens(x["v"])]
        if len(c) == 1:
            return c[0]["id"]
        if c:
            return None
    return None


def gols(texto: str) -> list[tuple]:
    i = texto.find('id="sb-tore"')
    if i < 0:
        return []
    bloco = texto[i:texto.find("</ul>", i)]
    res = []
    for m in re.finditer(r'<li class="sb-aktion-(heim|gast)">(.*?)</li>', bloco, re.S):
        b = m.group(2)
        p = re.search(r'background-position:\s*(-?\d+)px\s+(-?\d+)px;?"[^>]*>([^<]*)<', b)
        a = re.search(r'<div class="sb-aktion-aktion">(.*?)</div>', b, re.S)
        if not p or not a:
            continue
        minuto = -int(p.group(1)) // 36 + 1 + 10 * (-int(p.group(2)) // 36)
        ac = re.search(r"\+\s*(\d+)", html_m.unescape(p.group(3)))
        nome = re.search(r'<a [^>]*title="([^"]+)"', a.group(1))
        txt = re.sub(r"<[^>]+>", " ", a.group(1))
        tipo = ("contra" if re.search(r"(?i)own[- ]goal", txt) else
                "penalti" if re.search(r"(?i)\bpenalty\b(?! rebound)", txt) else "normal")
        res.append(("m" if m.group(1) == "heim" else "v", html_m.unescape(nome.group(1)).strip() if nome else None, minuto,
                    int(ac.group(1)) if ac else None, tipo))
    return res


def ficha(cache, ano: int, data: str | None, gm: int, gv: int, pendentes: list, m: str = "", v: str = "") -> tuple[str, list] | None:
    """Autores dos gols de um jogo pela ficha guardada em `cache` (cal/<ano>.html e fichas/<id>.html): (id, gols) quando a
    soma fecha com o placar. Sem o calendário ou sem a ficha, o jogo vai para `pendentes` (baixar(): uma rodada só)."""
    cal = cache / "cal" / f"{ano}.html"
    if not cal.exists():
        pendentes.append({"ano": ano, "data": data, "gm": gm, "gv": gv, "m": m, "v": v})
        return None
    tid = achar(calendario(cal.read_text(encoding="utf-8", errors="replace")), data, gm, gv, m, v)
    if tid is None:
        return None
    arq = cache / "fichas" / f"{tid}.html"
    if not arq.exists():
        pendentes.append({"ano": ano, "data": data, "gm": gm, "gv": gv, "m": m, "v": v})
        return None
    g = gols(arq.read_text(encoding="utf-8", errors="replace"))
    if (sum(x[0] == "m" for x in g), sum(x[0] == "v" for x in g)) != (gm, gv) or not all(x[1] for x in g):
        return None
    return tid, g


def baixar(pendentes: list, cache, comp: str, pegar) -> None:
    """Baixa o calendário de cada temporada pendente e a ficha de cada jogo pendente (pelo placar e a data)."""
    for p in pendentes:
        cal = cache / "cal" / f"{p['ano']}.html"
        d = pegar(URL_CAL.format(comp=comp, ano=p["ano"]), cal, espera=3.0)
        tid = achar(calendario((d or b"").decode("utf-8", "replace")), p["data"], p["gm"], p["gv"], p.get("m", ""),
                    p.get("v", ""))
        if tid is None:
            print(f"transfermarkt {p['ano']} {p['data']} {p['gm']}-{p['gv']}: jogo não achado no calendário", flush=True)
            continue
        f = pegar(URL_FICHA.format(id=tid), cache / "fichas" / f"{tid}.html", espera=3.0)
        print(f"transfermarkt {p['ano']} {p['data']} {p['gm']}-{p['gv']}: ficha {tid}, {len(f or b'')} bytes", flush=True)


# ------------------------------------------------------------------ datas que faltam (26/12/2026: KAZ1-017, BLR1-002)
def votar_nomes(cal: list[dict], jogos: list[dict], m: str = "m", v: str = "v", gm: str = "gm", gv: str = "gv",
                rodadas: int = 6) -> dict:
    """Nome do transfermarkt -> chave do clube, numa temporada inteira. 1º pelas palavras (a palavra principal do nome do
    tm igual, ou transliteração, à de uma só chave: epocas._mesma); depois, em rodadas, pelos jogos: cada jogo do
    calendário com um lado já casado vota no outro lado entre os jogos do pacote do mesmo clube, no mesmo lado, com o
    mesmo placar; fica o voto com pelo menos o dobro do 2º. `jogos`: dicts com mandante, visitante e gols nas chaves m,
    v, gm, gv. Confira as sugestões antes de pô-las no cadastro (ALIASES do clubes_<pais>.py).
    Devolve {nome_tm: (chave, "palavras" | "jogos")}."""
    from collections import Counter, defaultdict
    import epocas
    chaves = sorted({j[m] for j in jogos} | {j[v] for j in jogos})
    nomes = sorted({x["m"] for x in cal} | {x["v"] for x in cal})
    res = {}
    for n in nomes:
        pn = epocas._palavras(n)
        cand = [k for k in chaves if pn and any(epocas._mesma(pn[0], q, 0.8) for q in epocas._palavras(k)[:1])]
        if len(cand) == 1:
            res[n] = (cand[0], "palavras")
    usados = Counter(k for k, _ in res.values())
    for k in [k for k, c in usados.items() if c > 1]:   # (duas grafias do tm na mesma chave: só se a temporada tiver as duas)
        for n in [n for n, (kk, _) in res.items() if kk == k]:
            del res[n]
    jg = [j for j in jogos if j.get(gm) is not None]
    for _ in range(rodadas):
        voto = defaultdict(Counter)
        for x in cal:
            for lado, outro, cm, co in (("m", "v", m, v), ("v", "m", v, m)):
                if x[lado] in res and x[outro] not in res:
                    k = res[x[lado]][0]
                    cand = [j for j in jg if j[cm] == k and (int(j[gm]), int(j[gv])) == (x["gm"], x["gv"])]
                    for j in cand:
                        voto[x[outro]][j[co]] += 1 / len(cand)
        novos = 0
        ja = {k for k, _ in res.values()}
        for n, c in voto.items():
            top = c.most_common(2)
            if top and top[0][0] not in ja and (len(top) == 1 or top[0][1] >= 2 * top[1][1]) and top[0][1] >= 2:
                res[n] = (top[0][0], "jogos")
                ja.add(top[0][0])
                novos += 1
        if not novos:
            break
    return res


def casar(cal: list[dict], jogos: list[dict], nome_tm, m: str = "m", v: str = "v", gm: str = "gm", gv: str = "gv") -> list:
    """Os jogos do pacote (`jogos`) com o jogo do calendário: o mesmo mandante, o mesmo visitante (pelo nome_tm(nome) ->
    chave) e o mesmo placar. Devolve [(jogo, jogo_tm | None, como)], com como "par e placar" (um só candidato), "mando
    invertido" (o par do outro lado com o placar visto do outro lado: não mude o mando por isso, D-02 da coleta: só com
    2 fontes), "placar diferente" (o par existe com outro placar: não use a data), "ambíguo" (dois jogos do par com o mesmo
    placar: resolva pela ordem das rodadas) ou "sem par". A data do transfermarkt entra só no jogo SEM data (D-245 se
    houver intervalo: intervalos.decidir) ou pela data_por_fontes (datas.py) quando outra fonte concorda."""
    from collections import defaultdict
    idx = defaultdict(list)
    for x in cal:
        a, b = nome_tm(x["m"]), nome_tm(x["v"])
        if a and b:
            idx[(a, b)].append(x)
    res, usados = [], set()
    for j in jogos:
        if j.get(gm) is None:
            res.append((j, None, "sem par"))
            continue
        g = (int(j[gm]), int(j[gv]))
        c = [x for x in idx.get((j[m], j[v]), []) if (x["gm"], x["gv"]) == g and x["id"] not in usados]
        if len(c) == 1:
            usados.add(c[0]["id"])
            res.append((j, c[0], "par e placar"))
        elif len(c) > 1:
            res.append((j, None, "ambíguo"))
        elif [x for x in idx.get((j[v], j[m]), []) if (x["gm"], x["gv"]) == (g[1], g[0])]:
            res.append((j, None, "mando invertido"))
        elif idx.get((j[m], j[v])):
            res.append((j, None, "placar diferente"))
        else:
            res.append((j, None, "sem par"))
    return res
