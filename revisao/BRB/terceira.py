"""3ª opinião (ogol, calendários que a coleta já guardou em data/coleta/<slug>/ogol/*.json) para as diferenças de
placar e de data (> 1 dia) entre o pacote e o Futebol Nacional. Uso: python -I revisao/BRB/terceira.py"""
import glob, json, re, sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum
from fn_comparar import sim
AQUI = Path(__file__).resolve().parent
PREF = {"bra-ce-1": "ce1", "bra-go-1": "go1", "bra-sc-1": "sc1", "bra-ba-1": "ba1", "bra-pe-1": "pe1"}


def d(s):
    try:
        return date(int(s[:4]), int(s[5:7]), int(s[8:10]))
    except Exception:
        return None


def ogol(slug, t):
    f = comum.RAIZ / "data" / "coleta" / slug / "ogol" / ("%s_%s.json" % (PREF[slug], t))
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


RX = re.compile(r"(bra-\S+) (\S+) (PLACAR|data)\s+(\S+) (.+?) (\d+)-(\d+) (.+?) \| FN (\S+) (.+?) (\d+|WO)-(\d+|WO) (.+?)( \(invertido\))?$")
res = Counter(); out = []
for arq, tipo in (("saida_fn_placares.txt", "placar"), ("saida_fn_datas.txt", "data")):
    for l in open(AQUI / arq, encoding="utf-8"):
        m = RX.match(l.strip())
        if not m:
            continue
        slug, t, _, dp, pm, gm, gv, pv, dfn, fm, fgm, fgv, fv, inv = m.groups()
        og = ogol(slug, t)
        if not og:
            res[(slug, tipo, "sem ogol")] += 1; continue
        cand = []
        for j in og:
            s1 = sim(j["mandante"], pm) + sim(j["visitante"], pv)
            s2 = sim(j["mandante"], pv) + sim(j["visitante"], pm)
            if max(s1, s2) < 1.2:
                continue
            dj = d(j["data"] or "")
            ref = d(dp) or d(dfn)
            dist = abs((dj - ref).days) if dj and ref else 999
            cand.append((dist, -max(s1, s2), j, s2 > s1))
        if not cand:
            res[(slug, tipo, "jogo fora do ogol")] += 1; continue
        cand.sort(key=lambda x: (x[0], x[1]))
        dist, _, j, invj = cand[0]
        if tipo == "placar":
            og_pl = (j["gols_mandante"], j["gols_visitante"])
            if invj:
                og_pl = og_pl[::-1]
            pac = (int(gm), int(gv))
            fnp = (int(fgm), int(fgv)) if fgm.isdigit() and fgv.isdigit() else None
            if fnp and inv:
                fnp = fnp[::-1]
            v = "ogol=pacote" if og_pl == pac else ("ogol=FN" if og_pl == fnp else "ogol diferente")
        else:
            v = "ogol=pacote" if j["data"] == dp else ("ogol=FN" if j["data"] == dfn else (
                "ogol perto do FN" if d(j["data"]) and d(dfn) and abs((d(j["data"]) - d(dfn)).days) <= 1 else (
                "ogol perto do pacote" if d(j["data"]) and d(dp) and abs((d(j["data"]) - d(dp)).days) <= 1 else "ogol diferente")))
        res[(slug, tipo, v)] += 1
        out.append("%s | ogol %s %s %s-%s %s -> %s" % (l.strip(), j["data"], j["mandante"], j["gols_mandante"], j["gols_visitante"], j["visitante"], v))
(AQUI / "saida_terceira.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
for k, v in sorted(res.items()):
    print(k, v)
