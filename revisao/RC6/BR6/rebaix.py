# Frases "X e Y foram rebaixados" das páginas contra os rebaixados do pacote (só leitura).
import re, html, sys, os, csv, collections
sys.stdout.reconfigure(encoding="utf-8")
for uf in ["rn", "pb", "ma", "se"]:
    reb = collections.defaultdict(list)
    for r in csv.DictReader(open(f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv", encoding="utf-8")):
        if "rebaix" in r["situacao"]:
            reb[r["temporada"]].append(r["clube"])
    raiz = f"data/coleta/bra-{uf}-1/rsssfbrasil"
    for f in sorted(os.listdir(raiz)):
        m = re.match(rf"{uf}(\d{{4}})\.htm$", f)
        if not m:
            continue
        b = open(os.path.join(raiz, f), "rb").read()
        try:
            t = b.decode("utf-8")
        except UnicodeDecodeError:
            t = b.decode("latin-1")
        t = html.unescape(re.sub(r"<[^>]+>", "", t))
        frases = [l.strip() for l in t.splitlines() if re.search(r"(foram|foi|são|serão|was|were) (rebaixad|relegated)|rebaixados?:", l, re.I) and not re.search(r"serão|últimos|piores|bottom|lanterna|pior", l, re.I)]
        if frases:
            n = max(len(re.split(r",| e | and ", re.split(r"(foram|foi|was|were)", fr)[0])) for fr in frases)
            if n > len(reb.get(m.group(1), [])):
                print(uf, m.group(1), "pacote:", reb.get(m.group(1), []), "| página:", frases[:2])
