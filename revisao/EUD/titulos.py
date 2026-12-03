"""Bloco A: campeão, vice (e 3º) de todas as edições contra listas na língua do país (fontes que a coleta não usou):
aut-1: de 'Österreichischer Meister (Fußball)'; den-1: da 'Danmarksmesterskab (fodbold)';
sui-1: it "Albo d'oro del campionato svizzero di calcio"; nor-1: it 'Eliteserien' (albo d'oro) + no 'Eliteserien i fotball for menn' (medalhas por clube)."""
import re
import sys, os
import unicodedata
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import wiki
from wt import tabelas, limpar
from base import pacote

sys.stdout.reconfigure(encoding="utf-8")

STOP = {"fc", "sk", "sc", "fk", "if", "bk", "ik", "il", "ac", "sv", "fs", "fb", "afc", "club", "football", "fussballclub",
        "fodbold", "boldklub", "boldklubben", "the", "de", "of", "af", "1893", "1879", "1896", "sportklub", "sportclub",
        "ballklub", "fotball", "fotballklubb", "toppfotball", "calcio", "spg", "asv", "ask", "ssv"}
ALIAS = {
    # aut
    "wiener amateur-sv": "austria viena", "fk austria wien": "austria viena", "sk rapid wien": "rapid viena",
    "first vienna fc 1894": "first vienna", "sk admira wien": "admira wacker", "sc wacker wien": "wacker viena",
    "linzer ask": "lask", "sv austria salzburg": "red bull salzburg", "fc red bull salzburg": "red bull salzburg",
    "fc swarovski tirol": "swarovski tirol", "fc tirol innsbruck": "tirol innsbruck", "fc wacker innsbruck": "wacker innsbruck",
    "sk voest linz": "voest linz", "sc hakoah wien": "hakoah viena", "hakoah wien": "hakoah viena",
    "wiener sport-club": "wiener sport-club", "wiener sportclub": "wiener sport-club", "wiener sc": "wiener sport-club",
    "sk sturm graz": "sturm graz", "grazer ak": "grazer ak", "fc admira/wacker": "admira wacker",
    "sc wacker innsbruck": "wacker innsbruck", "ssw innsbruck": "wacker innsbruck", "fc admira wacker mödling": "admira wacker",
    "wiener ac": "wiener ac", "wiener af": "wiener af", "floridsdorfer ac": "floridsdorfer ac", "sc rapid wien": "rapid viena",
    "fc wien": "fc wien", "1. simmeringer sc": "simmeringer sc", "wiener neustädter sc": "wiener neustadt",
    "fc kärnten": "kärnten", "sk austria kärnten": "austria kärnten",
    # sui
    "grasshoppers": "grasshopper", "zurigo": "zürich", "berna": "fc bern", "old boys basilea": "old boys basel",
    "san gallo": "st. gallen", "basilea": "basel", "losanna": "lausanne-sport", "ginevra": "servette",
    "lucerna": "luzern", "bienna": "biel-bienne", "sion": "sion", "neuchatel xamax": "neuchâtel xamax", "xamax": "neuchâtel xamax",
    "chaux-de-fonds": "la chaux-de-fonds", "young fellows": "young fellows juventus", "lugano": "lugano",
    "etoile la chaux-de-fonds": "étoile-sporting", "etoile": "étoile-sporting", "nordstern": "nordstern basel",
    "bruhl": "brühl st. gallen", "anglo-american club": "anglo-american zürich", "winterthur": "winterthur",
    "aarau": "aarau", "bellinzona": "bellinzona", "thun": "thun", "vaduz": "vaduz", "chiasso": "chiasso",
    "grenchen": "grenchen", "losanna sport": "lausanne-sport", "cantonal neuchatel": "neuchâtel xamax", "servette": "servette",
    "young boys": "young boys", "urania ginevra": "urania genève", "montriond losanna": "lausanne-sport",
    "fc bern": "fc bern", "berner": "fc bern", "lugano": "lugano", "zurich": "zürich",
    # den
    "f.c. københavn": "copenhague", "fc københavn": "copenhague", "kb": "kb", "b 93": "b.93", "b93": "b.93",
    "akademisk boldklub": "ab", "esbjerg fb": "esbjerg", "vejle b": "vejle", "vejle bk": "vejle", "bk frem": "frem",
    "fc midtjylland": "midtjylland", "fc nordsjælland": "nordsjælland", "brøndby if": "brøndby", "agf": "agf", "aab": "aab",
    "ob": "ob", "lyngby bk": "lyngby", "køge bk": "køge", "hvidovre if": "hvidovre", "silkeborg if": "silkeborg",
    "herfølge bk": "herfølge", "b 1903": "b 1903", "b 1909": "b 1909", "b 1913": "b 1913", "b 1901": "nykøbing fc",
    "næstved if": "næstved", "ikast fs": "ikast", "randers fc": "randers", "sønderjyske": "sønderjyske", "ac horsens": "horsens",
    "fremad amager": "fremad amager", "skovshoved if": "skovshoved", "helsingør if": "fc helsingør", "kfum": "kfum",
    "odense bk": "ob", "frem": "frem", "b.93": "b.93", "aalborg bk": "aab", "brønshøj bk": "brønshøj",
    # nor
    "lyn oslo": "lyn", "valerenga": "vålerenga", "stromsgodset": "strømsgodset", "lillestrom": "lillestrøm",
    "bodo/glimt": "bodø/glimt", "bodø/glimt": "bodø/glimt", "fram larvik": "fram larvik", "odd": "odd", "stabaek": "stabæk",
}


def translit(s):
    s = s.lower().replace("ø", "o").replace("æ", "ae").replace("å", "a").replace("ß", "ss")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9/ .-]", " ", s)


ALIAS_T = {}


def norm(s):
    if not ALIAS_T:
        for k, v in ALIAS.items():
            ALIAS_T[" ".join(translit(k).split())] = v
    s = " ".join(translit(s.strip()).split())
    s = ALIAS_T.get(s, s)
    return translit(s)


def chave(s):
    toks = [t for t in re.split(r"[\s.]+", norm(s)) if t and t not in STOP]
    return " ".join(toks)


def igual(a, b):
    if not a and not b:
        return True
    if not a or not b:
        return False
    ka, kb = chave(a), chave(b)
    if ka == kb:
        return True
    sa, sb = set(ka.split()), set(kb.split())
    return bool(sa and sb and (sa <= sb or sb <= sa))


def temporada(raw, limpo):
    m = re.search(r"(\d{4})\s*[/–-]\s*(\d{2,4})", raw) or re.search(r"(\d{4})\s*[/–-]\s*(\d{2,4})", limpo)
    if m:
        a = int(m.group(1)); b = m.group(2)[-2:]
        return f"{a}/{b}"
    m = re.search(r"\b(\d{4})\b", limpo)
    return m.group(1) if m else None


def lista_aut():
    w = wiki("de", "Österreichischer Meister (Fußball)")
    tb = tabelas(w)
    out = {}
    for i in (2, 3, 4, 5):
        for r in tb[i]:
            if len(r) < 2:
                continue
            t = temporada(r[0][0], r[0][1])
            if not t or not re.match(r"\d{4}/\d{2}$", t):
                continue
            if i == 2:
                out[t] = (r[1][1], None, None)
            else:
                out[t] = (r[1][1], r[2][1] if len(r) > 2 else None, None)
    return out, "https://de.wikipedia.org/wiki/%C3%96sterreichischer_Meister_(Fu%C3%9Fball)"


def lista_den():
    w = wiki("da", "Danmarksmesterskab (fodbold)")
    tb = tabelas(w)
    out = {}
    for i in range(6):
        for r in tb[i]:
            if len(r) < 2 or not re.match(r"\d{4}", r[0][1]):
                continue
            t = r[0][1].replace("-", "/")
            if "/" in t:
                a, b = t.split("/"); t = f"{a}/{b[-2:]}"
            out[t] = tuple((r[k][1] if len(r) > k else None) for k in (1, 2, 3))
    return out, "https://da.wikipedia.org/wiki/Danmarksmesterskab_(fodbold)"


def lista_sui():
    w = wiki("it", "Albo d'oro del campionato svizzero di calcio")
    tb = tabelas(w)
    out = {}
    for r in tb[0][1:]:
        t = r[0][1].replace("-", "/")
        if not re.match(r"\d{4}/\d{2}$", t):
            continue
        out[t] = tuple((r[k][1] if len(r) > k else None) for k in (1, 2, 3))
    return out, "https://it.wikipedia.org/wiki/Albo_d%27oro_del_campionato_svizzero_di_calcio"


def lista_nor():
    w = wiki("it", "Eliteserien")
    out = {}
    for m in re.finditer(r"^\* \[\[[^|\]]*\|([0-9-]+)\]\]: (.*)$", w, flags=re.M):
        t = m.group(1)
        if "-" in t:
            a, b = t.split("-"); t = f"{a}/{b[-2:]}"
        out[t] = (limpar(re.sub(r"\(\d+º\)", "", m.group(2))), None, None)
    return out, "https://it.wikipedia.org/wiki/Eliteserien (Albo d'oro)"


FONTES = {"aut-1": lista_aut, "den-1": lista_den, "sui-1": lista_sui, "nor-1": lista_nor}

if __name__ == "__main__":
    for slug in sys.argv[1:] or FONTES:
        lst, url = FONTES[slug]()
        ed, porj, porc = pacote(slug)
        print(f"== {slug}: {len(ed)} edições no pacote; {len(lst)} na lista ({url})")
        nc = nv = n3 = 0
        conf_c = conf_v = conf_3 = 0
        for e in ed:
            t = e["temporada"]
            if t not in lst:
                print("   sem na lista:", t, e["campeao"], e["vice"])
                continue
            c, v, tr = lst[t]
            terc = [x["clube"] for x in porc[t] if x["posicao"] == "3"]
            conf_c += 1
            if not igual(c, e["campeao"]):
                nc += 1; print(f"   CAMPEÃO {t}: pacote {e['campeao']} | lista {c}")
            if v:
                conf_v += 1
                vs = [x.strip() for x in re.split(r"/| e |,", v) if x.strip()] if "/" in v else [v]
                if not any(igual(x, e["vice"]) for x in vs):
                    nv += 1; print(f"   VICE {t}: pacote {e['vice']} | lista {v}")
            if tr:
                conf_3 += 1
                ts = [x.strip() for x in tr.split("/")]
                if not any(igual(x, y) for x in ts for y in terc):
                    n3 += 1; print(f"   3º {t}: pacote {terc} | lista {tr}")
        extra = sorted(set(lst) - {e['temporada'] for e in ed})
        print(f"   conferidos: campeão {conf_c} (dif {nc}), vice {conf_v} (dif {nv}), 3º {conf_3} (dif {n3}); na lista e fora do pacote: {extra}")
