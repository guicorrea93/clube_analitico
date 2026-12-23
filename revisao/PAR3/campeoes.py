"""Revisão PAR3: campeão e vice do pacote x listas da Wikipédia en e pt (e a lista es que a coleta usou, para saber de
onde vem cada vice). Uso: python -I revisao/PAR3/campeoes.py"""
import csv, json, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "coleta" / "par-3")); sys.path.insert(0, str(R / "coleta" / "comum-sulamerica"))
C = R / "data/cache/revisao/PAR3"

def wt(f):
    return json.load(open(C / f, encoding="utf-8"))["parse"]["wikitext"]["*"]

def limpa(c):
    c = re.sub(r"<ref[^>]*/>|<ref.*?</ref>|\{\{[^}]*\}\}|<[^>]+>", " ", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"^\s*(align|style|bgcolor|colspan)\s*=\s*\"?[^|\"]*\"?\s*\|", "", c.strip())
    return re.sub(r"\s+", " ", c.replace("'''", "").replace("''", "")).strip()

def en():
    t = wt("en_primera_b_metro.json")
    t = t[t.index("==List of champions=="):t.index("==Titles by club==")]
    out = {}
    for l in t.split("\n"):
        m = re.match(r"^\|\s*(?:\[\[[^|\]]*\|)?(\d{4})(?:\]\])?(?:<ref.*?</ref>)?\s*\|\|(.*)$", l)
        if m:
            cs = [limpa(x) for x in m.group(2).split("||")]
            out[m.group(1)] = (cs[0], cs[1] if len(cs) > 1 else "")
    return out

def pt():
    t = wt("pt_primera_b_metro.json")
    out = {}
    for bloco in re.split(r"\n\|-[^\n]*", t):
        cels = [limpa(x) for x in bloco.split("\n|") if x.strip()]
        for k, c in enumerate(cels):
            if re.fullmatch(r"\d{4}", c) and k + 1 < len(cels):
                out[c] = (cels[k + 1], cels[k + 2] if k + 2 < len(cels) else "")
                break
    return out

def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)

if __name__ == "__main__":
    from campeoes_wiki import lista
    es = lista()
    E, P = en(), pt()
    from clubes_par3 import clube
    eds = list(csv.DictReader(open(R / "data/coleta/par-3/pacote/edicoes.csv", encoding="utf-8")))
    nc = nv = okc_en = okc_pt = okv_pt = okv_en = 0
    for e in eds:
        t = e["temporada"]; a = int(e["ano_inicio"])
        ce, ve = E.get(t, ("", "")); cp, vp = P.get(t, ("", "")); ces, ves = es.get(t, ("", ""))
        def ok(nome, alvo):
            if not nome: return None
            try: c = clube(nome, a)
            except Exception: c = None
            return c == alvo or norm(nome) in norm(alvo) or norm(alvo) in norm(nome)
        r = [t, e["campeao"], e["vice"] or "-", "| en:", ce, ve or "-", "| pt:", cp, vp or "-", "| es:", ces, ves or "-"]
        f = []
        for nome, alvo, lab in ((ce, e["campeao"], "C-en"), (cp, e["campeao"], "C-pt"), (ve, e["vice"], "V-en"), (vp, e["vice"], "V-pt")):
            if nome and alvo is not None:
                o = ok(nome, alvo)
                if o is False: f.append(lab)
            if nome and not alvo and lab.startswith("V"): f.append(lab + "(pacote sem vice)")
        print(" ".join(map(str, r)), "  <<" + ",".join(f) if f else "")
