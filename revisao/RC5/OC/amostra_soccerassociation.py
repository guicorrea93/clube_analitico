# RC5 / OC: amostra das datas novas da NZ (2022-2025) conferida contra as páginas brutas do soccerassociation.com (cache da
# coleta), com um leitor próprio (não usa o json da coleta). python -I revisao/RC5/OC/amostra_soccerassociation.py
import csv, glob, html, random, re, unicodedata
from datetime import datetime
PASTA = {"2022": "2122", "2023": "2223", "2024": "2324", "2025": "2425"}
DIA = re.compile(r"^(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day, (\d+ \w+ \d{4})$")
def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = s.replace("twenty eleven", "twenty 11").replace(" afc", "").replace(" fc", "")
    return re.sub(r"[^a-z0-9]", "", s)
def jogos_pasta(p):
    out = []
    for f in sorted(glob.glob(f"data/cache/soccerassociation-nzl-1/{p}/A*.htm")):
        s = open(f, encoding="utf-8", errors="replace").read()
        t = [x.strip() for x in html.unescape(re.sub(r"<[^>]+>", "\n", s)).split("\n") if x.strip()]
        if "Results" not in t: continue
        d = None
        for i in range(t.index("Results"), len(t)):
            m = DIA.match(t[i])
            if m:
                d = datetime.strptime(m.group(2), "%d %B %Y").strftime("%Y-%m-%d"); continue
            sc = re.fullmatch(r"(\d+)-(\d+)", t[i])
            if sc and d and i >= 2 and re.fullmatch(r"\d+", t[i-2]) and i + 1 < len(t):
                out.append((d, norm(t[i-1]), int(sc.group(1)), int(sc.group(2)), norm(t[i+1]), t[i-1], t[i+1], f[-13:]))
    return set(out)
P = [p for p in csv.DictReader(open("data/coleta/nzl-1/pacote/partidas.csv", encoding="utf-8-sig"))
     if p["temporada"] in PASTA and p["fase"] == "Fase regional" and "soccerassociation" in p["fonte"]]
random.seed(20261210)
amostra = random.sample(P, 48)
SA = {t: jogos_pasta(PASTA[t]) for t in PASTA}
ok = 0
for p in sorted(amostra, key=lambda p: (p["temporada"], p["data"])):
    h, a, gh, ga = norm(p["mandante"]), norm(p["visitante"]), int(p["gols_mandante"]), int(p["gols_visitante"])
    mesmo = [j for j in SA[p["temporada"]] if j[1] == h and j[4] == a]
    if not mesmo:   # nome diferente: tenta pelo começo do nome
        mesmo = [j for j in SA[p["temporada"]] if j[1][:6] == h[:6] and j[4][:6] == a[:6]]
    datas = sorted({j[0] for j in mesmo})
    placar = sorted({f"{j[2]}-{j[3]}" for j in mesmo})
    bate = p["data"] in datas
    ok += bate
    print(f"{'OK ' if bate else 'XX '} {p['temporada']} {p['data']} {p['mandante']} {gh}-{ga} {p['visitante']} | SA: {datas} {placar} {mesmo[0][7] if mesmo else ''}")
print(f"{ok}/{len(amostra)} batem (data do pacote = data do soccerassociation para o mesmo mando)")
# conferência completa (todos os jogos com soccerassociation na fonte)
ruins = []
for p in P:
    h, a = norm(p["mandante"]), norm(p["visitante"])
    mesmo = [j for j in SA[p["temporada"]] if j[1] == h and j[4] == a] or [j for j in SA[p["temporada"]] if j[1][:6] == h[:6] and j[4][:6] == a[:6]]
    if p["data"] not in {j[0] for j in mesmo}:
        ruins.append((p["temporada"], p["data"], p["mandante"], p["visitante"], sorted({j[0] for j in mesmo})))
    else:
        jj = [j for j in mesmo if j[0] == p["data"]][0]
        if (jj[2], jj[3]) != (int(p["gols_mandante"]), int(p["gols_visitante"])):
            ruins.append((p["temporada"], p["data"], p["mandante"], f"{p['gols_mandante']}-{p['gols_visitante']}", p["visitante"], "SA placar", f"{jj[2]}-{jj[3]}", p["observacao"][:90]))
print(f"completo: {len(P)} jogos; divergentes {len(ruins)}")
for r in ruins: print("  ", r)
