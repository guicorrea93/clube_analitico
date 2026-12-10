"""RC5 AF1: datas e placares do pacote atual x transfermarkt (gesamtspielplan) em egy-1, tun-1 e alg-1.
Reaproveita o leitor de revisao/AFA/transfermarkt.py (sem rodar o main dele). Só leitura.
Uso: python -I revisao/RC5/AF1/tm_datas.py"""
import csv, html, re, sys, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from baixar import pegar, RAIZ
sys.stdout.reconfigure(encoding="utf-8")
src = (RAIZ / "revisao" / "AFA" / "transfermarkt.py").read_text(encoding="utf-8")
src = src.split("def main():")[0].replace("from baixar import pegar, RAIZ", "")
ns = {"pegar": pegar, "RAIZ": str(RAIZ), "__file__": str(RAIZ / "revisao" / "AFA" / "transfermarkt.py")}
exec(compile(src, "tm", "exec"), ns)
toks, LIGAS = ns["toks"], ns["LIGAS"]

def tm(slug, ano):
    nome, cod = LIGAS[slug]
    url = f"https://www.transfermarkt.com/{nome}/gesamtspielplan/wettbewerb/{cod}/saison_id/{ano}"
    return ns["tm"].__wrapped__(slug, ano) if hasattr(ns["tm"], "__wrapped__") else ns["tm"](slug, ano)

PEDIDOS = {"egy-1": [2000, 2005, 2010, 2015, 2019, 2020, 2023, 2024], "tun-1": [2000, 2005, 2010, 2015, 2019, 2020, 2024],
           "alg-1": [2000, 2005, 2010, 2015, 2019, 2020, 2024]}
res, dets = [], []
for slug, anos in PEDIDOS.items():
    part = collections.defaultdict(list)
    for p in csv.DictReader(open(RAIZ / "data" / "coleta" / slug / "pacote" / "partidas.csv", encoding="utf-8-sig")):
        part[p["temporada"]].append(p)
    for ano in anos:
        temp = f"{ano}/{str(ano + 1)[-2:]}"
        if ano == 2015 and slug == "egy-1":
            nome = "tm_egy1_2015.html"
        else:
            nome = f"tm_{LIGAS[slug][1]}_{ano}.html"
        u = f"https://www.transfermarkt.com/{LIGAS[slug][0]}/gesamtspielplan/wettbewerb/{LIGAS[slug][1]}/saison_id/{ano}"
        t = pegar(u, nome).decode("utf-8", "ignore")
        ns["pegar"] = lambda url, n=None, _t=t: _t.encode()
        js = ns["tm"](slug, ano)
        if not js or temp not in part:
            res.append(f"{slug} {temp}: sem jogos no tm ou no pacote"); continue
        clubes = sorted({x for p in part[temp] for x in (p["mandante"], p["visitante"])})
        nomes_tm = sorted({x for j in js for x in (j[1], j[2])})
        mapa, usa, usb = {}, set(), set()
        for s, a, b in sorted(((-len(toks(a) & toks(b)) / max(1, len(toks(b))), a, b) for a in nomes_tm for b in clubes)):
            if s < 0 and a not in usa and b not in usb:
                mapa[a] = b; usa.add(a); usb.add(b)
        idx = collections.defaultdict(list)
        for p in part[temp]:
            idx[(p["mandante"], p["visitante"])].append(p)
        n = okd = ano_dif = outra = vazia = okp = 0
        for d, a, b, gm, gv in js:
            ps = idx.get((mapa.get(a), mapa.get(b)), [])
            if not ps: continue
            n += 1; p = ps[0]
            if p["gols_mandante"] != "" and (int(p["gols_mandante"]), int(p["gols_visitante"])) == (gm, gv): okp += 1
            if p["data"] == d: okd += 1
            elif not p["data"]: vazia += 1
            elif p["data"][5:] == (d or "")[5:]:
                ano_dif += 1; dets.append(f"{slug} {temp} ANO r{p['rodada']} {p['mandante']} x {p['visitante']}: tm {d} | pacote {p['data']}")
            else:
                outra += 1; dets.append(f"{slug} {temp} DATA r{p['rodada']} {p['mandante']} x {p['visitante']}: tm {d} | pacote {p['data']}")
        res.append(f"{slug} {temp}: tm {len(js)}; casados {n}; placar igual {okp}; data igual {okd}; só o ANO diferente {ano_dif}; outra data {outra}; sem data no pacote {vazia}")
txt = "\n".join(res) + "\n\nDETALHES (só ANO)\n" + "\n".join(x for x in dets if " ANO " in x) + "\n\nDETALHES (outra data)\n" + "\n".join(x for x in dets if " DATA " in x)
(Path(__file__).parent / "tm_datas.txt").write_text(txt, encoding="utf-8")
print("\n".join(res))
