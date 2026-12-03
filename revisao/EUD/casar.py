"""Casamento de nomes de clubes entre uma fonte e o pacote, dentro de uma temporada."""
import difflib
import re
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import ler_csv
from titulos import translit, STOP

_AL = {}
EXTRA = {
    "nor-1": {"vålerengen": "Vålerenga", "valerengen": "Vålerenga", "gjøvik/lyn": "Gjøvik-Lyn", "ham-kam": "HamKam",
              "hamkam": "HamKam", "odd": "Odd", "kfum oslo": "KFUM", "ik start": "Start", "bodø/glimt": "Bodø/Glimt"},
    "den-1": {}, "sui-1": {}, "aut-1": {},
}


def tok(s):
    return [t for t in re.split(r"[\s./()-]+", translit(s)) if t and t not in STOP]


def aliases(slug):
    if slug in _AL:
        return _AL[slug]
    d = {}
    for c in ler_csv(slug, "clubes.csv"):
        nome = c["clube"]
        d.setdefault(" ".join(tok(nome)), set()).add(nome)
        for nf in (c["nomes_fonte"] or "").split("|"):
            p = nf.split(":")
            if len(p) >= 2:
                d.setdefault(" ".join(tok(p[1])), set()).add(nome)
    _AL[slug] = d
    return d


def casar(slug, nomes_fonte, clubes_temporada):
    """devolve {nome_fonte: clube_pacote ou None}."""
    al = aliases(slug)
    ex = {translit(k).strip(): v for k, v in EXTRA.get(slug, {}).items()}
    res = {}
    livres = set(clubes_temporada)
    for n in sorted(nomes_fonte, key=len, reverse=True):
        t = translit(n).strip()
        k = " ".join(tok(n))
        cand = None
        if t in ex and ex[t] in livres:
            cand = ex[t]
        if not cand:
            cs = [c for c in al.get(k, ()) if c in clubes_temporada]
            if len(cs) == 1:
                cand = cs[0]
        if not cand:
            st = set(k.split())
            cs = [c for c in clubes_temporada if st and (st <= set(tok(c)) or set(tok(c)) <= st) and tok(c)]
            if len(cs) == 1:
                cand = cs[0]
        if not cand:
            # por algum nome de fonte do clube
            melhor, r = None, 0
            for c in clubes_temporada:
                nomes = [" ".join(tok(c))] + [a for a, s in al.items() if c in s]
                for a in nomes:
                    q = difflib.SequenceMatcher(None, k, a).ratio()
                    if q > r:
                        melhor, r = c, q
            if r >= 0.75:
                cand = melhor
        res[n] = cand
    usados = {c for c in res.values() if c}
    falta = [n for n, c in res.items() if not c]
    livres = [c for c in clubes_temporada if c not in usados]
    if len(falta) == 1 and len(livres) == 1:
        res[falta[0]] = livres[0]
    return res
