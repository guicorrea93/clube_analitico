"""RC6 (AS2): IRN1-002. Para as temporadas do achado, compara a data de cada jogo do pacote atual (e do 773deb0b) com a do
transfermarkt (data/coleta/irn-1/transfermarkt/<ano>.json; nomes ligados por votos: mesmo placar e data a até 1 dia) e
com a da RSSSF (coleta/irn-1/ler_rsssf.pagina + clubes_irn.clube). Só leitura.
Uso: python -I revisao/RC6/AS2/irn_datas_tm.py > revisao/RC6/AS2/irn_datas_tm.txt"""
import collections, datetime, json, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(RAIZ / "coleta" / "irn-1"))
from regressao import ler  # noqa: E402
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import ler_rsssf as LR  # noqa: E402
    from clubes_irn import clube  # noqa: E402
sys.stdout.reconfigure(encoding="utf-8")
TS = ["2006/07", "2007/08", "2008/09", "2012/13", "2013/14", "2017/18", "2018/19"]


def perto(a, b, d):
    return a and b and abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days) <= d


def tm_map(fim, jogos):
    arq = RAIZ / "data" / "coleta" / "irn-1" / "transfermarkt" / f"{fim - 1}.json"
    tm = [t for t in json.loads(arq.read_text(encoding="utf-8")) if t["data"]]
    votos = collections.defaultdict(collections.Counter)
    for t in tm:
        for j in jogos:
            if (str(t["gm"]), str(t["gv"])) == (j["gols_mandante"], j["gols_visitante"]) and perto(t["data"], j["data"], 1):
                votos[t["m"]][j["mandante"]] += 1
                votos[t["v"]][j["visitante"]] += 1
    mapa = {k: v.most_common(1)[0][0] for k, v in votos.items() if v.most_common(1)[0][1] >= 3}
    pp = collections.defaultdict(list)
    for t in tm:
        pp[(mapa.get(t["m"]), mapa.get(t["v"]))].append(t)
    return {k: v[0] for k, v in pp.items() if None not in k and len(v) == 1}


def rsssf(fim):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            pg = LR.pagina(fim)
    except Exception as e:
        return {}, str(e)
    out = {}
    for j in pg["jogos"]:
        if j.get("fora"):
            continue
        m, v = clube(j.get("mandante") or j.get("m") or "", fim), clube(j.get("visitante") or j.get("v") or "", fim)
        if m and v and j.get("data"):
            out[(m, v)] = j
    return out, ""


atual_all = ler("irn-1", "partidas")
velho_all = ler("irn-1", "partidas", "773deb0b")
for t in TS:
    fim = int(t[:4]) + 1
    at = [p for p in atual_all if p["temporada"] == t and p["fase"] == "Liga"]
    ve = {(p["mandante"], p["visitante"]): p for p in velho_all if p["temporada"] == t and p["fase"] == "Liga"}
    tm = tm_map(fim, at)
    rs, err = rsssf(fim)
    dif_tm = []; conf = collections.Counter()
    for p in at:
        k = (p["mandante"], p["visitante"])
        x = tm.get(k); r = rs.get(k)
        d_old = ve.get(k, {}).get("data")
        if x and x["data"] != p["data"]:
            dif_tm.append((p, x, r))
        if d_old != p["data"]:
            conf["mudou"] += 1
            conf["mudou=TM" if x and x["data"] == p["data"] else "mudou!=TM"] += 1
            if r:
                conf["mudou=RSSSF" if r["data"] == p["data"] else "mudou!=RSSSF"] += 1
                if r["data"] != p["data"]:
                    print(f"    mudou e difere da RSSSF: {t} R{p['rodada']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: "
                          f"10/12 {d_old}, atual {p['data']} (TM), RSSSF {r['data']}")
            else:
                conf["mudou, RSSSF sem o jogo"] += 1
    print(f"{t}: jogos {len(at)}; casados com TM {sum(1 for p in at if (p['mandante'], p['visitante']) in tm)}; "
          f"com RSSSF {sum(1 for p in at if (p['mandante'], p['visitante']) in rs)} {err}; datas mudadas desde 10/12: {dict(conf)}; "
          f"ainda diferentes do TM: {len(dif_tm)}")
    for p, x, r in dif_tm:
        print(f"    {p['mandante']} x {p['visitante']} R{p['rodada']} {p['gols_mandante']}-{p['gols_visitante']}: pacote {p['data']}, "
              f"TM {x['data']} ({x['gm']}-{x['gv']}), RSSSF {r['data'] if r else '-'}")
