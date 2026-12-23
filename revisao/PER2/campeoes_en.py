"""Revisão PER2: campeão e vice do pacote per-2 x Wikipédia em inglês (fonte que a coleta não usou): Liga 2 (Peru),
Peruvian Segunda División (1912–1925) e División Intermedia (1926–1940), no cache data/cache/revisao/PER2/.
Uso (na raiz): python -I revisao/PER2/campeoes_en.py"""
import csv, json, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
C = "data/cache/revisao/PER2/"


def limpa(t):
    t = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"\{\{refn[^}]*\}\}", "", t)
    t = re.sub(r"\{\{small\|[^}]*\}\}", "", t)
    t = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\{\{center\|([^}]*)\}\}", r"\1", t)
    return t


en = {}
for f in ("en_seg1912", "en_intermedia", "en_liga2"):
    t = limpa(json.load(open(C + f + ".json", encoding="utf-8"))["parse"]["wikitext"]["*"])
    if f == "en_liga2":
        t = t[t.find("==Champions=="):t.find("==Titles by club")]
    else:
        t = t[t.find("Champion"):]
        t = t[:t.find("|}")]
    for linha in t.split("\n"):
        cel = [c.strip() for c in linha.lstrip("|").split("||")]
        if len(cel) >= 3 and re.fullmatch(r"\d{4}", cel[1]):
            en.setdefault(cel[1], (cel[2], cel[3] if len(cel) > 3 else ""))


def chave(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(club|fbc|fc|de|la|el|sport|deportivo|atletico|asociacion|association|universidad|no|n)\b|[^a-z ]", " ", s)
    return " ".join(s.split())


pk = list(csv.DictReader(open("data/coleta/per-2/pacote/edicoes.csv", encoding="utf-8")))
iguais = dif_c = dif_v = 0
for r in pk:
    ano = r["temporada"][:4]
    e = en.get(ano)
    if not e:
        print(f"{r['temporada']}: sem linha na en.wiki | pacote {r['campeao']} / {r['vice']}"); continue
    ok_c = chave(e[0]) == chave(r["campeao"]) or chave(e[0]) in chave(r["campeao"]) or chave(r["campeao"]) in chave(e[0])
    ok_v = (not r["vice"] and not e[1]) or (r["vice"] and e[1] and (chave(e[1]) == chave(r["vice"]) or chave(e[1]) in chave(r["vice"]) or chave(r["vice"]) in chave(e[1])))
    if ok_c and ok_v: iguais += 1
    else:
        dif_c += not ok_c; dif_v += not ok_v
        print(f"{r['temporada']}: pacote {r['campeao']!r} / {r['vice']!r} | en.wiki {e[0]!r} / {e[1]!r}" + ("" if ok_c else "  <-- CAMPEÃO") + ("" if ok_v else "  <-- vice"))
print(f"\nedições {len(pk)}; iguais em campeão e vice {iguais}; campeão diferente {dif_c}; vice diferente {dif_v}")
print("anos só na en.wiki:", sorted(set(en) - {r['temporada'][:4] for r in pk}))
