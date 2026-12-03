"""Bloco D: artilheiro de cada edição (gols e clube) contra listas na língua do país (a coleta usou a RSSSF)."""
import re
import sys, os
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import wiki
from wt import tabelas
from base import ler_csv
from titulos import igual

sys.stdout.reconfigure(encoding="utf-8")


def t_de_ano(slug, s):
    s = s.strip()
    m = re.match(r"(\d{4})\s*[/–-]\s*(\d{2,4})", s)
    if m:
        return f"{m.group(1)}/{m.group(2)[-2:]}"
    return s[:4]


def fonte(slug):
    out = defaultdict(list)
    if slug == "aut-1":
        w = wiki("de", "Liste der Fußball-Torschützenkönige (Österreich)")
        for r in tabelas(w)[1][1:]:
            if len(r) >= 6 and r[1][1].isdigit():
                out[t_de_ano(slug, r[0][1])].append((int(r[1][1]), r[5][1], r[3][0]))
        url = "https://de.wikipedia.org/wiki/Liste_der_Fu%C3%9Fball-Torsch%C3%BCtzenk%C3%B6nige_(%C3%96sterreich)"
    elif slug == "sui-1":
        w = wiki("de", "Liste der Fussball-Torschützenkönige (Schweiz)")
        for r in tabelas(w)[0][1:]:
            if len(r) >= 4:
                gols = r[2][1].split()
                if gols and gols[0].isdigit():
                    out[t_de_ano(slug, r[0][1])].append((int(gols[0]), r[3][0], r[1][0]))
        url = "https://de.wikipedia.org/wiki/Liste_der_Fussball-Torsch%C3%BCtzenk%C3%B6nige_(Schweiz)"
    elif slug == "den-1":
        w = wiki("da", "Topscorere i Danmarksturneringen i fodbold")
        for tb in tabelas(w)[:2]:
            for r in tb[1:]:
                if len(r) >= 4 and r[3][1].isdigit():
                    out[r[0][1][:4]].append((int(r[3][1]), r[2][1], r[1][1]))
        url = "https://da.wikipedia.org/wiki/Topscorere_i_Danmarksturneringen_i_fodbold"
    else:
        w = wiki("it", "Eliteserien")
        for tb in tabelas(w):
            if tb and tb[0] and tb[0][0][1] == "Anno":
                for r in tb[1:]:
                    if len(r) >= 4 and r[3][1].isdigit():
                        out[t_de_ano(slug, r[0][1])].append((int(r[3][1]), r[2][1], r[1][1]))
        url = "https://it.wikipedia.org/wiki/Eliteserien (Capocannonieri)"
    return out, url


def chave_fonte(slug, t):
    if slug == "den-1":
        if "/" in t:
            return str(int(t[:4]) + 1)
        return t
    return t


if __name__ == "__main__":
    for slug in sys.argv[1:] or ["nor-1", "den-1", "sui-1", "aut-1"]:
        src, url = fonte(slug)
        art = defaultdict(list)
        for a in ler_csv(slug, "artilheiros.csv"):
            art[a["temporada"]].append(a)
        ed = [e["temporada"] for e in ler_csv(slug, "edicoes.csv")]
        n = ok = 0
        print(f"== {slug} ({url}); temporadas com artilheiro no pacote: {len(art)}")
        for t in ed:
            k = chave_fonte(slug, t)
            s = src.get(k)
            p = art.get(t)
            if not s and not p:
                continue
            if not p:
                print(f"   {t}: pacote SEM artilheiro | fonte {s[0][0]} gols ({s[0][1]})")
                continue
            if not s:
                continue
            n += 1
            gp = max(int(x["gols"]) for x in p)
            gs = max(x[0] for x in s)
            clubes_p = {x["clube"] for x in p if int(x["gols"]) == gp}
            clubes_s = {x[1] for x in s if x[0] == gs}
            okc = any(igual(a, b) or b.lower() in a.lower() or a.lower() in b.lower() for a in clubes_p for b in clubes_s)
            if gp == gs and okc:
                ok += 1
            else:
                print(f"   {t}: pacote {gp} {sorted(clubes_p)} {[x['jogador'] for x in p]} | fonte {gs} {sorted(clubes_s)} {[re.sub(r'[{}|]', ' ', x[2])[:40] for x in s]}")
        print(f"   conferidos {n}, iguais {ok}")
