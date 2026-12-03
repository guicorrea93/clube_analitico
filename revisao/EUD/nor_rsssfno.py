"""nor-1 contra o rsssf.no (RSSSF Norge; a coleta usou o rsssf.org): jogos (placar e data) e tabela final, 1963-2025."""
import html
import re
import sys, os
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar import pegar
from base import pacote
from casar import casar

sys.stdout.reconfigure(encoding="utf-8")
LOG = []


def ler(ano):
    nome = "First" if ano <= 1990 else "Premier"
    u = f"http://www.rsssf.no/{ano}/{nome}.html"
    t = pegar(u)
    if not t:
        return None, None, u
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    jogos = []
    dia = None
    tabela = []
    parte = t
    i = t.rfind("Final table")
    for ln in t.split("\n"):
        m = re.match(r"^(?:(\d{1,2})/(\d{1,2}):)?\s+(\S.*?)\s+-\s+(\S.*?)\s+(\d+)-(\d+)\b(.*)$", ln)
        if m and not re.match(r"^\s*\S.*\s+\d+\s+\d+\s+\d+\s+\d+", ln):
            if m.group(1):
                dia = (int(m.group(1)), int(m.group(2)))
            jogos.append({"dia": dia, "m": m.group(3).strip(), "v": m.group(4).strip(), "gm": int(m.group(5)),
                          "gv": int(m.group(6)), "resto": m.group(7).strip()})
    # tabela final: último bloco de linhas "Nome  J V E D GP-GC Pts" depois de "Final table"
    bruto = pegar(u)
    k = bruto.find('name="table"')
    if k >= 0:
        fim = html.unescape(re.sub(r"<[^>]+>", "", bruto[k:]))
        for ln in fim.split("\n")[1:]:
            m = re.match(r"^\s*(?:\d+\.?\s+)?([^\d\s].*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)", ln)
            if m:
                tabela.append([m.group(1).strip()] + [int(m.group(k2)) for k2 in range(2, 9)])
            elif tabela and ln.strip() and not ln.strip().startswith("-") and not ln.strip().startswith("Home"):
                break
    return jogos, tabela, u


def main(anos):
    ed, porj, porc = pacote("nor-1")
    tot = defaultdict(int)
    for ano in anos:
        t = str(ano)
        if t not in porj:
            continue
        jogos, tab, u = ler(ano)
        if jogos is None:
            print(t, "sem página", u)
            continue
        pj = [p for p in porj[t] if p["fase"] == "Liga"]
        clubes = {p["mandante"] for p in pj} | {p["visitante"] for p in pj}
        nomes = {j["m"] for j in jogos} | {j["v"] for j in jogos} | {r[0] for r in tab}
        mp = casar("nor-1", nomes, clubes)
        sem = [n for n, c in mp.items() if c is None]
        # jogos do rsssf.no por par
        porpar = defaultdict(list)
        for j in jogos:
            a, b = mp.get(j["m"]), mp.get(j["v"])
            if a and b:
                porpar[(a, b)].append(j)
        ds = []
        for p in pj:
            par = (p["mandante"], p["visitante"])
            cand = porpar.get(par, [])
            tot["jogos"] += 1
            if not cand:
                tot["sem_par"] += 1
                ds.append(f"sem o jogo na fonte: {p['mandante']} x {p['visitante']} {p['gols_mandante']}-{p['gols_visitante']} {p['data']}")
                continue
            # escolhe o da mesma data, se houver
            dd = p["data"][5:] if p["data"] else ""
            dia_p = (int(dd[3:]), int(dd[:2])) if dd else None
            j = next((c for c in cand if c["dia"] == dia_p), cand[-1])
            if p["gols_mandante"] == "" or int(p["gols_mandante"]) != j["gm"] or int(p["gols_visitante"]) != j["gv"]:
                tot["placar"] += 1
                ds.append(f"PLACAR {p['data']} {p['mandante']} x {p['visitante']}: pacote {p['gols_mandante']}-{p['gols_visitante']} ({p['resultado_especial']}) | rsssf.no {j['gm']}-{j['gv']} {j['resto']}")
            else:
                tot["placar_ok"] += 1
            if dia_p and j["dia"] and j["dia"] != dia_p:
                import datetime as _d
                d1 = _d.date.fromisoformat(p["data"]); d2 = _d.date(d1.year, j["dia"][1], j["dia"][0])
                dd_ = (d2 - d1).days
                tot["data"] += 1
                tot["data_%s" % ("1" if abs(dd_) == 1 else "2+")] += 1
                ds.append(f"DATA({dd_:+d}) {p['mandante']} x {p['visitante']} {p['gols_mandante']}-{p['gols_visitante']}: pacote {p['data']} | rsssf.no {j['dia'][0]}/{j['dia'][1]}")
            elif dia_p:
                tot["data_ok"] += 1
        # tabela
        cf = {x["clube"]: x for x in porc[t]}
        dt = []
        for pos, r in enumerate(tab, 1):
            c = mp.get(r[0])
            x = cf.get(c)
            tot["linhas"] += 1
            if not x:
                dt.append(f"tabela: {r[0]} sem casar"); continue
            pts = int(x["pontos"]) if x["pontos"] else None
            a = [int(x["posicao"]), int(x["jogos"]), int(x["vitorias"]), int(x["empates"]), int(x["derrotas"]), int(x["gols_pro"]), int(x["gols_contra"]), pts]
            b = [pos] + r[1:]
            if a != b:
                tot["linhas_dif"] += 1
                dt.append(f"TABELA {c}: pacote {a} | rsssf.no {b}")
        print(f"{t}: {len(pj)} jogos no pacote, {len(jogos)} na fonte; sem casar {sem}; {u}")
        for d in ds + dt:
            print("   ", d)
    print(dict(tot))


if __name__ == "__main__":
    a = int(sys.argv[1]); b = int(sys.argv[2])
    main(range(a, b + 1))
