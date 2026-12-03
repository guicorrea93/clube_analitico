"""Bloco C, eras antigas: placares (e datas, quando a fonte tem) contra fontes que a coleta não usou.
- sui-1: Wikipédia em italiano, 'Tabellone' de cada grupo (it: 'Serie A 19xx-19yy' / 'Divisione Nazionale ...');
- den-1: haslund.info (tabela cruzada com data e placar, 1. division);
- aut-1: RSSSF (páginas de temporada oostNN.html, com datas por rodada; a coleta usou só as tabelas e as notas delas).
Uso: python -I revisao/EUD/antigos.py <slug> <temporada> [...]"""
import datetime as dt
import html
import re
import sys, os
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import pegar, wiki
from base import pacote, RAIZ
from casar import casar, EXTRA
from wt import limpar

sys.stdout.reconfigure(encoding="utf-8")

EXTRA["sui-1"].update({"grasshoppers": "Grasshopper", "zurigo": "Zürich", "san gallo": "St. Gallen", "bruhl": "Brühl St. Gallen",
                       "neumunster": "Neumünster Zürich", "young fellows": "Young Fellows Juventus", "blue stars": "Blue Stars Zürich",
                       "basilea": "Basel", "old boys": "Old Boys Basel", "nordstern": "Nordstern Basel", "berna": "FC Bern",
                       "lucerna": "Luzern", "bienne": "Biel-Bienne", "losanna": "Lausanne-Sport", "ginevra": "Servette",
                       "servette": "Servette", "cantonal": "Neuchâtel Xamax", "etoile": "Étoile-Sporting", "chaux-de-fonds": "La Chaux-de-Fonds",
                       "urania": "Urania Genève", "aarau": "Aarau", "lugano": "Lugano", "bellinzona": "Bellinzona", "chiasso": "Chiasso",
                       "concordia": "Concordia Basel", "friburgo": "Fribourg", "montriond": "Lausanne-Sport", "veltheim": "Veltheim"})
EXTRA["den-1"].update({"b1903": "B 1903", "b1909": "B 1909", "b1913": "B 1913", "b1901": "Nykøbing FC", "hvidov": "Hvidovre",
                       "b.93": "B.93", "aab": "AaB", "ob": "OB", "kb": "KB", "agf": "AGF", "ab": "AB", "frem": "Frem",
                       "vejle": "Vejle", "esbjerg": "Esbjerg", "køge": "Køge", "næstved": "Næstved", "brøndby": "Brøndby",
                       "lyngby": "Lyngby", "ikast": "Ikast", "herfølge": "Herfølge", "silkeborg": "Silkeborg", "randers fr": "Randers Freja",
                       "horsens": "AC Horsens", "esbj": "Esbjerg", "fra": "Fremad Amager", "holb": "Holbæk", "rand": "Randers Freja", "slag": "Slagelse", "vanl": "Vanløse", "brnd": "Brøndby", "brns": "Brønshøj", "hern": "Herning Fremad", "hvid": "Hvidovre", "kold": "Kolding", "frhavn": "Frederikshavn", "skov": "Skovshoved", "b1909 ": "B 1909", "skovsh": "Skovshoved", "fremad a": "Fremad Amager", "helsing": "FC Helsingør"})
EXTRA["aut-1"].update({"austria": "Austria Viena", "rapid": "Rapid Viena", "vienna": "First Vienna", "sportclub": "Wiener Sport-Club",
                       "wac": "Wiener AC", "gak": "Grazer AK", "lask": "LASK", "svs linz": "SVS Linz", "wacker": "Wacker Viena",
                       "admira": "Admira Wacker", "simmering": "Simmeringer SC", "wr. neustadt": "Wiener Neustädter SC",
                       "austria salzburg": "Red Bull Salzburg", "sturm": "Sturm Graz", "fac": "Floridsdorfer AC", "wiener af": "Wiener AF",
                       "waf": "Wiener AF", "hakoah": "Hakoah Viena", "hertha": "Hertha Viena", "slovan": "Slovan HAC",
                       "rudolfshügel": "Rudolfshügel", "voest": "VÖEST Linz", "kapfenberg": "Kapfenberger SV",
                       "schwechat": "Schwechater SC", "dornbirn": "Dornbirn", "innsbruck": "Wacker Innsbruck", "wacker innsbruck": "Wacker Innsbruck"})


def it_tabellone(t):
    a, b = t.split("/")
    a = int(a); b = a + 1
    w = wiki("it", f"Serie A {a}-{b}")
    if not w or "Svizzera" not in w and "svizzer" not in w:
        w = wiki("it", f"Serie A {a}-{b} (Svizzera)")
    url = f"https://it.wikipedia.org/wiki/Serie_A_{a}-{b}"
    jogos = []
    for m in re.finditer(r"=== ?Tabellone ?===\s*\{\|(.*?)\n\|\}", w, flags=re.S):
        corpo = m.group(1)
        linhas = re.split(r"\n\|-[^\n]*", corpo)
        cab = [x.strip() for x in re.split(r"!!", linhas[0].split("\n", 1)[1].lstrip("!"))]
        cab = [c for c in cab if c]
        for ln in linhas[1:]:
            mm = re.search(r'\|\s*style="text-align:left"\|(.*?)\n(.*)', ln, flags=re.S)
            if not mm:
                continue
            casa = limpar(mm.group(1))
            celulas = re.split(r"\|\|", mm.group(2).lstrip("|"))
            celulas = [c for c in celulas]
            for k, c in enumerate(celulas[:len(cab)]):
                c2 = limpar(c)
                s = re.search(r"(\d+)\s*[-–]\s*(\d+)", c2)
                if s and "–––" not in c2:
                    jogos.append({"m": casa, "vcod": cab[k], "gm": int(s.group(1)), "gv": int(s.group(2)), "txt": c2, "data": None})
        # código do visitante -> nome: pela ordem das linhas
        nomes = [limpar(re.search(r'\|\s*style="text-align:left"\|(.*?)\n', l).group(1)) for l in linhas[1:] if re.search(r'\|\s*style="text-align:left"\|', l)]
        cod = dict(zip(cab, nomes))
        for j in jogos:
            if "v" not in j and j["vcod"] in cod:
                j["v"] = cod[j["vcod"]]
    return [j for j in jogos if "v" in j], url


def haslund(t):
    ano = t if "/" not in t else f"{t[:4]}_{int(t[:4]) + 1}"
    u = f"https://www.haslund.info/10_danmark/30_danmarksturneringen/{ano}/division_1.asp"
    tx = pegar(u)
    tx = re.sub(r"<style.*?</style>", "", tx, flags=re.S)
    x = html.unescape(re.sub(r"<[^>]+>", "|", tx))
    x = re.sub(r"\|[\s|]*\|", "|", x)
    i = x.find("|Hold|")
    if i < 0:
        return [], u
    seg = x[i + 6:]
    toks = [s.strip() for s in seg.split("|")]
    j = toks.index("Hold") if "Hold" in toks else len(toks)
    toks = toks[:j]
    # cabeçalho: nomes até o primeiro nome repetido
    cab = []
    for s in toks:
        if s in cab:
            break
        cab.append(s)
    n = len(cab)
    resto = toks[n:]
    jogos = []
    casa = None
    col = 0
    i = 0
    while i < len(resto):
        s = resto[i]
        if s in cab and (i + 1 < len(resto) and re.match(r"\d{2}\.\d{2}$", resto[i + 1]) or s == cab[-1] and casa == cab[-2]):
            casa = s; col = 0; i += 1; continue
        if casa and re.match(r"\d{2}\.\d{2}$", s) and i + 1 < len(resto):
            vis_list = [v for v in cab if v != casa]
            if col < len(vis_list):
                sc = resto[i + 1]
                m = re.match(r"(\d+)\s*-\s*(\d+)$", sc)
                jogos.append({"m": casa, "v": vis_list[col], "dia": s, "gm": int(m.group(1)) if m else None,
                              "gv": int(m.group(2)) if m else None, "txt": s + " " + sc})
            col += 1
            i += 2
            continue
        i += 1
    return jogos, u


def rsssf_aut(t):
    a = int(t[:4]) + 1
    p = RAIZ / "data" / "coleta" / "aut-1" / "rsssf" / f"oost{str(a)[2:]}.html"
    u = f"https://www.rsssf.org/tableso/oost{str(a)[2:]}.html"
    if not p.exists():
        return [], u
    tx = p.read_bytes().decode("latin-1")
    tx = html.unescape(re.sub(r"<[^>]+>", "", tx))
    MES = {m: i for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}
    jogos = []
    dia = None
    for ln in tx.split("\n"):
        md = re.match(r"^\s*\[([A-Z][a-z]{2})[a-z]*\.? (\d{1,2})\]", ln)
        if md and md.group(1) in MES:
            mes = MES[md.group(1)]
            dia = dt.date(a - 1 if mes >= 7 else a, mes, int(md.group(2)))
            continue
        m = re.match(r"^(\S[^\t]*?)\s+(\d+):(\d+)\s+(\S.*?)\s*$", ln)
        if m and not re.match(r"^\s*\d+\.", ln):
            jogos.append({"m": m.group(1).strip(), "v": m.group(4).strip(), "gm": int(m.group(2)), "gv": int(m.group(3)),
                          "data": dia.isoformat() if dia else None, "txt": ln.strip()})
    return jogos, u


FONTE = {"sui-1": it_tabellone, "den-1": haslund, "aut-1": rsssf_aut}


def main(slug, temporadas):
    ed, porj, porc = pacote(slug)
    tot = defaultdict(int)
    for t in temporadas:
        fj, u = FONTE[slug](t)
        pj = [p for p in porj.get(t, []) if not p["fase"].startswith("Desempate") and p["fase"] in ("Liga", "Grupos", "Grupo final", "Fase regular")]
        clubes = {p["mandante"] for p in pj} | {p["visitante"] for p in pj}
        mp = casar(slug, {j["m"] for j in fj} | {j["v"] for j in fj}, clubes)
        sem = sorted(n for n, c in mp.items() if not c)
        por = defaultdict(list)
        for j in fj:
            a, b = mp.get(j["m"]), mp.get(j["v"])
            if a and b:
                por[(a, b)].append(j)
        lin = []
        n = ok = dok = 0
        for p in pj:
            c = por.get((p["mandante"], p["visitante"]))
            if not c:
                continue
            n += 1
            j = c[0]
            if len(c) > 1 and p["data"]:
                j = min(c, key=lambda x: abs((dt.date.fromisoformat(x["data"]) - dt.date.fromisoformat(p["data"])).days) if x.get("data") else 999)
            gm, gv = p["gols_mandante"], p["gols_visitante"]
            if j["gm"] is None or gm == "" or (int(gm), int(gv)) != (j["gm"], j["gv"]):
                tot["placar"] += 1
                lin.append(f"PLACAR {p['data']} {p['mandante']} x {p['visitante']}: pacote {gm}-{gv} {p['resultado_especial']} {p['observacao'][:60]} | fonte {j['txt'][:60]}")
            else:
                ok += 1
            if j.get("data") and p["data"]:
                if j["data"] != p["data"]:
                    tot["data"] += 1
                    lin.append(f"DATA {p['mandante']} x {p['visitante']} {gm}-{gv}: pacote {p['data']} | fonte {j['data']}")
                else:
                    dok += 1
            elif j.get("dia") and not p["data"]:
                tot["data_nova"] += 1
        tot["jogos"] += n; tot["placar_ok"] += ok; tot["data_ok"] += dok
        print(f"{t}: pacote {len(pj)}, fonte {len(fj)}, comparados {n}, placar ok {ok}, data ok {dok}; sem casar {sem}; {u}")
        for l in lin:
            print("    " + l)
    print(dict(tot))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
