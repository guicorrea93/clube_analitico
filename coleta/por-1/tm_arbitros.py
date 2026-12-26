"""Árbitro e público de cada jogo do Campeonato Português pela ficha do transfermarkt (revisão PT-020, 25/12/2026).

O football-data de Portugal não traz o árbitro e a ESPN do por-1 também não; a ficha do transfermarkt (spielbericht) traz,
desde 1989/90, numa linha "Referee:" com o link do perfil do árbitro ("/joao-pinheiro/profil/schiedsrichter/14261"), e o
público ("Attendance: 20.530"). As fichas são baixadas por `baixar.py arbitros` (todas as do calendário de cada temporada,
em data/cache/tm-por-1/fichas/<id>.html).

Casamento com o jogo do pacote: o código de cada clube no transfermarkt sai, temporada a temporada, dos jogos do calendário
de mesmo placar a até 1 dia de distância que só servem a um jogo do pacote (voto); depois, cada ficha é casada pelo par
mandante x visitante, que é único na temporada, e só entra quando o placar bate (no jogo decidido fora de campo, o placar
de campo). A data diferente em mais de 1 dia fica marcada na ficha (data_diferente), mas não barra a ficha (o
transfermarkt erra o dia em alguns jogos: Vizela x Gil Vicente de 2023/24 em 03/09/2023, com o mesmo público da ESPN, que
dá 01/09).

Nome do árbitro: uma grafia por pessoa, a do perfil do transfermarkt (o código do perfil é a pessoa), com os acentos
portugueses; GRAFIA corrige o nome de um perfil (conferido com a ficha do ogol) e MESMA_PESSOA junta dois perfis da mesma
pessoa. Conferência: o nome da ficha do ogol (data/cache/ogol-por-1/fichas/<id>.html, quando já foi baixada), por
`mesmo_nome`.

Uso como biblioteca: ficha(html) -> dict | None; fichas(cache, ano) -> ([dict], faltam, calendário); casar(jogos, lista,
cal) -> ({(m, v): ficha}, [avisos]); arbitro_ogol(html) -> nome | None; mesmo_nome(a, b) -> bool; nome(ficha) -> grafia.
"""
from __future__ import annotations

import html as html_m
import re
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path


# grafia corrigida de um perfil do transfermarkt: código do perfil -> nome (motivo no comentário)
GRAFIA: dict[str, str] = {
    # sem os acentos portugueses no transfermarkt; a grafia é a da ficha do ogol
    "75693": "Lourenço Ferreira",     # transfermarkt "Lourenco Ferreira"
    "76636": "Francisco Caroço",      # transfermarkt "Francisco Caroco"
    "76615": "Ezequiel Feijão",       # transfermarkt "Ezequiel Feijao"
    # sem os acentos portugueses no transfermarkt (sem ficha do ogol guardada, ou o ogol escreve outra forma do nome)
    "23151": "José António Pereira",  # transfermarkt "Jose Antonio Pereira"; o ogol, "José Pereira II"
    "76116": "José Silvano",          # transfermarkt "Jose Silvano"
    "76648": "Mário Leal",            # transfermarkt "Mario Leal"
    "6642": "Vítor Correia",          # transfermarkt "Vitor Correia"
    # o acento diferencial de "Rôla" caiu na ortografia de 1945; o ogol escreve "António Rola"
    "54568": "António Rola",
    # o transfermarkt escreve só "Soares Dias" (1989/90 a 1996/97), que se confunde com o Artur Soares Dias (perfil 186, de
    # 2004/05 em diante); o ogol dá Manuel Soares Dias (perfil 3209 dele) nos jogos conferidos
    "64060": "Manuel Soares Dias",
    # perfis que ficam com os jogos de outro perfil da mesma pessoa (MESMA_PESSOA): a grafia deles
    "211": "Paulo Baptista",
    "38943": "Luís Miranda",
}
# perfis do transfermarkt que são a mesma pessoa: código -> código do perfil que fica
MESMA_PESSOA: dict[str, str] = {
    # "Paulo Jorge Lourenco Batista" (1 jogo, Sporting x Estrela da Amadora de 10/04/2004): o perfil 211, Paulo Baptista,
    # tem o nome completo "Paulo Jorge Lourenço Baptista" e a mesma data de nascimento (19/12/1969); o ogol dá Paulo Baptista
    "11429": "211",
    # "Luis Miranda" (1 jogo, Estrela da Amadora x Belenenses de 21/09/1997): o ogol dá Luís Miranda (perfil 3188 dele), o
    # mesmo dos jogos do perfil 38943 do transfermarkt (Luís Miranda, 1993/94 a 2001/02)
    "41829": "38943",
}


def ficha(texto: str) -> dict | None:
    """Data, placar, clubes (código e nome), árbitro (nome e código) e público da ficha; None se a página não for ficha de
    jogo com placar."""
    placar = re.search(r'class="sb-endstand">\s*(\d+):(\d+)', texto)
    times = re.findall(r'<div class="sb-team sb-(heim|gast)">\s*<a title="([^"]*)" href="[^"]*/verein/(\d+)', texto)
    if not placar or len(times) < 2:
        return None
    lado = {t[0]: (t[2], html_m.unescape(t[1])) for t in times}
    if set(lado) != {"heim", "gast"}:
        return None
    d = re.search(r'class="sb-datum[^"]*">(.*?)</p>', texto, re.S)
    dd = re.search(r"datum/(\d{4}-\d{2}-\d{2})", d.group(1)) if d else None
    arb = re.search(r'<strong>Referee:</strong>.*?<a title="([^"]+)" href="[^"]*/schiedsrichter/(\d+)"', texto, re.S)
    pub = re.search(r"<strong>Attendance:\s*([\d.,]+)\s*</strong>", texto)
    publico = int(re.sub(r"\D", "", pub.group(1))) if pub else None
    return {"data": dd.group(1) if dd else None, "gm": int(placar.group(1)), "gv": int(placar.group(2)),
            "m_id": lado["heim"][0], "m": lado["heim"][1], "v_id": lado["gast"][0], "v": lado["gast"][1],
            "arbitro": " ".join(html_m.unescape(arb.group(1)).split()) if arb else None,
            "arbitro_id": arb.group(2) if arb else None, "publico": publico or None}


def nome(f: dict) -> str | None:
    """A grafia do árbitro da ficha: a do perfil que fica (MESMA_PESSOA), corrigida por GRAFIA."""
    if not f.get("arbitro_id"):
        return f.get("arbitro")
    perfil = MESMA_PESSOA.get(f["arbitro_id"], f["arbitro_id"])
    if perfil != f["arbitro_id"] and perfil not in GRAFIA:
        raise ValueError(f"perfil {perfil} do transfermarkt (MESMA_PESSOA) sem a grafia em GRAFIA")
    return GRAFIA.get(perfil, f["arbitro"])


def calendario(texto: str) -> list[dict]:
    """O calendário da temporada, com o código do transfermarkt de cada clube (para o voto em casar). A data só aparece na
    primeira linha de cada dia: as linhas seguintes repetem a de cima."""
    res, data = [], None
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", texto, re.S):
        d = re.search(r'class="hide-for-small">[^<]*<a href="[^"]*datum/(\d{4}-\d{2}-\d{2})', tr)
        if d:
            data = d.group(1)
        m = (re.search(r'class="ergebnis-link" id="(\d+)"[^>]*>\s*(\d+):(\d+)\s*<', tr)
             or re.search(r'<a [^>]*href="[^"]*/spielbericht/(\d+)"[^>]*>\s*(\d+):(\d+)\s*<', tr))
        if not m:
            continue
        ids = re.findall(r'href="[^"]*/spielplan/verein/(\d+)', tr)
        if len(ids) < 2:
            continue
        res.append({"id": m.group(1), "data": data, "gm": int(m.group(2)), "gv": int(m.group(3)),
                    "m_id": ids[0], "v_id": ids[-1]})
    return res


def fichas(cache: Path, ano: int) -> tuple[list[dict], int, list[dict]]:
    """As fichas já baixadas da temporada (pelo calendário cal/<ano>.html), quantas do calendário faltam baixar e o
    calendário. Sem o calendário: ([], -1, [])."""
    cal = cache / "cal" / f"{ano}.html"
    if not cal.exists():
        return [], -1, []
    jogos_cal = calendario(cal.read_text(encoding="utf-8", errors="replace"))
    res, falta = [], 0
    for tid in dict.fromkeys(x["id"] for x in jogos_cal):
        arq = cache / "fichas" / f"{tid}.html"
        if not arq.exists():
            falta += 1
            continue
        f = ficha(arq.read_text(encoding="utf-8", errors="replace"))
        if f:
            f["id"] = tid
            res.append(f)
    return res, falta, jogos_cal


def dias(a: str | None, b: str | None) -> int | None:
    if not a or not b:
        return None
    return abs((date.fromisoformat(a) - date.fromisoformat(b)).days)


def casar(jogos: list[dict], lista: list[dict], cal: list[dict]) -> tuple[dict, list[str]]:
    """{(m, v): ficha} para os jogos do pacote (chaves m e v do cadastro, gm, gv, data e, no jogo decidido fora de campo,
    campo = "g-g") e os avisos das fichas que não entram."""
    votos = defaultdict(Counter)
    for f in cal:
        c = [j for j in jogos if (j["gm"], j["gv"]) == (f["gm"], f["gv"]) and j["data"] and f["data"]
             and dias(j["data"], f["data"]) <= 1]
        if len(c) == 1:
            votos[f["m_id"]][c[0]["m"]] += 1
            votos[f["v_id"]][c[0]["v"]] += 1
    mapa, avisos = {}, []
    for tid, cont in votos.items():
        (k, n), *resto = cont.most_common()
        if n >= 3 and n > 2 * sum(x[1] for x in resto):
            mapa[tid] = k
    usados = Counter(mapa.values())
    for tid in [t for t, k in mapa.items() if usados[k] > 1]:
        del mapa[tid]
    por_par = {(j["m"], j["v"]): j for j in jogos}
    res: dict[tuple, dict] = {}
    for f in sorted(lista, key=lambda x: int(x["id"])):
        par = (mapa.get(f["m_id"]), mapa.get(f["v_id"]))
        j = por_par.get(par)
        txt = f"ficha {f['id']} do transfermarkt ({f['m']} {f['gm']}-{f['gv']} {f['v']}, {f['data']})"
        if j is None:
            avisos.append(f"{txt}: sem jogo no pacote (clube sem código casado)")
            continue
        placares = {(j["gm"], j["gv"])}
        if j.get("campo") and re.fullmatch(r"\d+-\d+", j["campo"]):
            placares.add(tuple(int(x) for x in j["campo"].split("-")))
        if (f["gm"], f["gv"]) not in placares:
            avisos.append(f"{txt}: placar diferente do pacote ({j['gm']}-{j['gv']}); fica sem árbitro")
            continue
        d = dias(f["data"], j["data"])
        if d is None or d > 1:
            f["data_diferente"] = True
        if par in res:
            avisos.append(f"{txt}: segunda ficha para {j['m']} x {j['v']} (fica a {res[par]['id']})")
            continue
        res[par] = f
    return res, avisos


def arbitro_ogol(texto: str) -> str | None:
    """Nome do árbitro principal na ficha do ogol (bloco "Árbitros", linha "Árbitro"; ou o formato antigo, com o rótulo
    "Árbitro" num card-data__row)."""
    i = texto.find('<div class="section">Árbitro</div>')
    if i >= 0:
        m = re.search(r'<a href="/referee\.php\?id=\d+">([^<]+)</a>', texto[i:i + 1500])
        if m:
            return " ".join(html_m.unescape(m.group(1)).split())
    m = re.search(r'href="/(?:arbitro|referee)[^"]*"[^>]*>.{0,400}?Árbitro.{0,300}?card-data__value">(?:\s*<span[^>]*></span>)?'
                  r'\s*([^<]+?)\s*<', texto, re.S)
    return " ".join(html_m.unescape(m.group(1)).split()) if m else None


def tokens(s: str | None) -> list[str]:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    # "ii", "iii": o ogol numera os homônimos ("José Pereira II")
    return [t for t in re.findall(r"[a-z]+", s) if t not in {"de", "da", "do", "dos", "das", "e", "ii", "iii"}]


def mesmo_nome(a: str | None, b: str | None) -> bool:
    """Mesmo árbitro: os nomes sem acento têm o último sobrenome igual e um contém o outro (ou o primeiro nome igual)."""
    ta, tb = tokens(a), tokens(b)
    if not ta or not tb or ta[-1] != tb[-1]:
        return False
    return set(ta) <= set(tb) or set(tb) <= set(ta) or ta[0] == tb[0]
