# RC6/CC5: rebaixados novos (773deb0b -> atual) nas 5 ligas: linha do pacote + linhas "relegat" da página RSSSF em cache
import csv, io, subprocess, re, html, glob, os
LIGAS = ["pan-1", "jam-1", "tri-1", "sur-1", "hai-1"]
def ler(slug, rev=None):
    p = f"data/coleta/{slug}/pacote/classificacao_final.csv"
    t = subprocess.run(["git", "show", f"{rev}:{p}"], capture_output=True).stdout.decode() if rev else open(p, encoding="utf-8").read()
    return list(csv.DictReader(io.StringIO(t)))
def reb(r):
    return "rebaix" in r["situacao"] or "rebaix" in (r["observacao"] or "").lower()
def pagina(slug, nome):
    f = f"data/coleta/{slug}/rsssf/{nome}.html"
    if not os.path.exists(f):
        return []
    b = open(f, "rb").read()
    try: t = b.decode("utf-8")
    except UnicodeDecodeError: t = b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).splitlines()
for slug in LIGAS:
    a = {(r["temporada"], r["clube"]) for r in ler(slug, "773deb0b") if reb(r)}
    rows = ler(slug)
    for r in rows:
        k = (r["temporada"], r["clube"])
        if reb(r) and k not in a:
            m = re.search(r"\(([a-z]+\d+[a-z]?)", r["fonte"])
            print(f"## {slug} {k[0]} pos {r['posicao']} {r['clube']} sit={r['situacao']} fonte={r['fonte']}")
            if m:
                L = pagina(slug, m.group(1))
                for i, l in enumerate(L):
                    if re.search(r"relegat|descend|degrad", l, re.I):
                        print(f"    {m.group(1)}:{i+1}: {l.strip()[:150]}")
