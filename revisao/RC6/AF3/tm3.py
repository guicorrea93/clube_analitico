"""RC6 AF3: datas do pacote (773deb0b e atual) x calendário do transfermarkt já em cache (sem baixar nada).
Reaproveita o leitor de revisao/AFA/transfermarkt.py (sem rodar o main). Só leitura.
Uso: python -I revisao/RC6/AF3/tm3.py   -> revisao/RC6/AF3/tm3.txt"""
import collections, csv, io, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
CACHES = [RAIZ / "data" / "cache" / "revisao" / p for p in ("RC5/AF1", "AFA", "AFB", "AFC", "RC4")]


def pegar(url, nome=None):
    for d in CACHES:
        if nome and (d / nome).exists():
            return (d / nome).read_bytes()
    return b""


src = (RAIZ / "revisao" / "AFA" / "transfermarkt.py").read_text(encoding="utf-8")
src = src.split("def main():")[0].replace("from baixar import pegar, RAIZ", "")
ns = {"pegar": pegar, "RAIZ": str(RAIZ), "__file__": str(RAIZ / "revisao" / "AFA" / "transfermarkt.py")}
exec(compile(src, "tm", "exec"), ns)
toks, LIGAS = ns["toks"], ns["LIGAS"]

PEDIDOS = {"egy-1": [2000, 2005, 2010, 2015, 2019, 2020, 2023, 2024], "tun-1": [2000, 2005, 2010, 2015, 2019, 2020, 2024],
           "alg-1": [2000, 2005, 2010, 2015, 2019, 2020, 2024], "mar-1": [2000, 2005, 2010, 2015, 2020, 2024]}


def partidas(slug, rev):
    if rev:
        t = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/partidas.csv"], cwd=RAIZ,
                           capture_output=True).stdout.decode("utf-8-sig")
    else:
        t = (RAIZ / "data" / "coleta" / slug / "pacote" / "partidas.csv").read_text(encoding="utf-8-sig")
    part = collections.defaultdict(list)
    for p in csv.DictReader(io.StringIO(t)):
        part[p["temporada"]].append(p)
    return part


res, dets = [], []
for slug, anos in PEDIDOS.items():
    revs = {"773": partidas(slug, "773deb0b"), "atual": partidas(slug, None)}
    for ano in anos:
        temp = f"{ano}/{str(ano + 1)[-2:]}"
        nome = "tm_egy1_2015.html" if (ano == 2015 and slug == "egy-1") else f"tm_{LIGAS[slug][1]}_{ano}.html"
        t = pegar("", nome)
        if not t:
            res.append(f"{slug} {temp}: sem cache do tm")
            continue
        ns["pegar"] = lambda url, n=None, _t=t: _t
        js = ns["tm"](slug, ano)
        lin = []
        for rn, part in revs.items():
            if not js or temp not in part:
                lin.append(f"{rn}: sem jogos")
                continue
            clubes = sorted({x for p in part[temp] for x in (p["mandante"], p["visitante"])})
            nomes_tm = sorted({x for j in js for x in (j[1], j[2])})
            mapa, usa, usb = {}, set(), set()
            for s, a, b in sorted(((-len(toks(a) & toks(b)) / max(1, len(toks(b))), a, b) for a in nomes_tm for b in clubes)):
                if s < 0 and a not in usa and b not in usb:
                    mapa[a] = b; usa.add(a); usb.add(b)
            idx = collections.defaultdict(list)
            for p in part[temp]:
                idx[(p["mandante"], p["visitante"])].append(p)
            n = okd = ano_dif = outra = vazia = 0
            for d, a, b, gm, gv in js:
                ps = idx.get((mapa.get(a), mapa.get(b)), [])
                if not ps:
                    continue
                n += 1
                p = ps[0]
                if p["data"] == d:
                    okd += 1
                elif not p["data"]:
                    vazia += 1
                elif p["data"][5:] == (d or "")[5:]:
                    ano_dif += 1
                    if rn == "atual":
                        dets.append(f"{slug} {temp} ANO r{p['rodada']} {p['mandante']} x {p['visitante']}: tm {d} | pacote {p['data']}")
                else:
                    outra += 1
                    if rn == "atual":
                        dets.append(f"{slug} {temp} DATA r{p['rodada']} {p['mandante']} x {p['visitante']}: tm {d} | pacote {p['data']}")
            lin.append(f"{rn}: casados {n}, data igual {okd}, só o ano diferente {ano_dif}, outra data {outra}, sem data {vazia}")
        res.append(f"{slug} {temp} (tm {len(js)}): " + " | ".join(lin))
txt = "\n".join(res) + "\n\nDETALHES do atual (só o ANO)\n" + "\n".join(x for x in dets if " ANO " in x) + \
      "\n\nDETALHES do atual (outra data)\n" + "\n".join(x for x in dets if " DATA " in x)
(Path(__file__).parent / "tm3.txt").write_text(txt, encoding="utf-8")
print("\n".join(res))
