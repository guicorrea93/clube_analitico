"""uru-3: a "Tabla Anual" (ou "Table Anual"/"Overall") de cada página da RSSSF (seção do 3º nível) x a ordem da
classificação do pacote (as 8 primeiras). Uso (na raiz): python -I revisao/URU3/tabla_anual.py"""
import csv, re, sys, html, importlib.util
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "coleta/uru-3")
spec = importlib.util.spec_from_file_location("edicoes", "coleta/uru-3/edicoes.py"); ed = importlib.util.module_from_spec(spec)
sys.modules["edicoes"] = ed; spec.loader.exec_module(ed)
cf = defaultdict(list)
for r in csv.DictReader(open("data/coleta/uru-3/pacote/classificacao_final.csv", encoding="utf-8")): cf[r["temporada"]].append(r)
for e in ed.EDICOES:
    if not e.trechos: continue
    pag, a, b = e.trechos[0]
    base = "data/coleta/uru-3/rsssf/" if pag.startswith("uru3") else "data/coleta/uru-1/rsssf/"
    ls = open(base + pag + ".html", encoding="latin-1").read().split("\n")
    fim = b or next((k for k in range(a + 5, len(ls)) if re.search(r"(?i)name=\"divd\"|<hr>", ls[k]) and k > a + 20), len(ls))
    trecho = ls[a:fim]
    for k, l in enumerate(trecho):
        if re.search(r"(?i)tabla anual|table anual|annual table|overall table|aggregate table", re.sub("<[^>]+>", "", l)) and not re.search(r"href=\"#", l.split(">")[0] if l.startswith("<a") else ""):
            linhas = []
            for l2 in trecho[k + 1:k + 40]:
                m = re.match(r"\s*(\d+|-|\s)\.?\s*([^\d\[]+?)\s{2,}(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)", html.unescape(re.sub("<[^>]+>", "", l2)))
                if m: linhas.append((m.group(2).strip(), int(m.group(9))))
                elif linhas and not l2.strip(): break
            if len(linhas) >= 4:
                pac = [(r["clube"], r["pontos"]) for r in cf[e.temporada]]
                print(f"{e.temporada}\t{pag}:{a + k + 1}\tRSSSF: {linhas[:8]}")
                print(f"\t\tpacote: {pac[:8]}")
                break
