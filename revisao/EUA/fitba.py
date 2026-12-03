"""sco-1 contra o fitbastats.com (terceira fonte): tabela final de cada temporada e resultados de um clube.
Uso: python -I revisao/EUA/fitba.py tabelas [ano ...]   |   python -I revisao/EUA/fitba.py jogos <clube_fitba> <ano> [...]"""
import re, sqlite3, sys, unicodedata
sys.path.insert(0, "revisao/EUA")
from pegar import pegar
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
t = open("data/cache/revisao/EUA/fitba_celtic_55.html", encoding="utf-8", errors="replace").read()
IDS = {b: a for a, b in re.findall(r'value="(\d+)"[^>]*>(\d{4}/\d{4})', re.search(r'<select name="from"[^>]*>(.*?)</select>', t, re.S).group(1))}
ALIAS = {"heart of midlothian": "hearts", "airdrieonians (1878-2002)": "airdrieonians", "morton": "greenock morton",
         "clydebank (1914-32)": "clydebank (1914)", "clydebank (1888-95)": "clydebank (1914)", "inverness caledonian thistle": "inverness ct", "dunfermline athletic": "dunfermline",
         "st. mirren": "st mirren", "st. johnstone": "st johnstone", "st. bernard's": "st bernard's"}
def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    return ALIAS.get(s, s)
def temp(a): return f"{a}/{a+1}"
def fitba_tab(a):
    sid = IDS[temp(a)]
    p = pegar(f"https://www.fitbastats.com/celtic/comphist_tables.php?opposition=0&from={sid}&to={sid}&competition=1&venue=0", f"fitba_tab_{a}.html")
    h = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"Scottish League \(([^)]*\)?)\) Table(.*?)Additional Info", h, re.S)
    if not m: return None, []
    rows = []
    ths = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", m.group(2), re.S)]
    ip = next((i for i, x in enumerate(ths) if x == "Points"), 8)
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", m.group(2), re.S):
        tds = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(tds) > ip and tds[2].isdigit() and tds[3].isdigit():
            pt = tds[ip]
            rows.append(dict(pos=tds[0], clube=tds[1], j=int(tds[2]), v=int(tds[3]), e=int(tds[4]), d=int(tds[5]), gp=int(tds[6]), gc=int(tds[7]), pts=float(pt) if "." in pt else int(pt), obs=" ".join(tds[ip+1:]).strip()))
    return m.group(1), rows
def banco_tab(a):
    q = """select cl.nome, cf.posicao, cf.jogos, cf.vitorias, cf.empates, cf.derrotas, cf.gols_pro, cf.gols_contra, cf.pontos, cf.situacao
           from classificacao_final cf join edicao e using(edicao_id) join competicao co using(competicao_id) join clube cl using(clube_id)
           where co.slug='sco-1' and e.ano_inicio=? order by cf.posicao"""
    return {norm(r[0]): r for r in c.execute(q, (a,))}
def tabelas(anos):
    tot = dif = 0
    for a in anos:
        if temp(a) not in IDS: continue
        div, fr = fitba_tab(a); bt = banco_tab(a)
        if not fr or not bt: print(a, "sem tabela", div, len(fr), len(bt)); continue
        probs = []
        grupos = {}
        for r in fr: grupos.setdefault(int(r["pos"].lstrip("=")), []).append(r)
        for r in fr:
            b = bt.get(norm(r["clube"]))
            if not b: probs.append(f"{r['clube']}: não achado no banco"); continue
            fb = (r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"]); bb = tuple(b[2:9])
            pf = int(r["pos"].lstrip("=")); 
            if fb != bb: probs.append(f"{b[0]}: banco {bb} fitba {fb}")
            elif not (pf <= b[1] <= pf + len(grupos[pf]) - 1): probs.append(f"{b[0]}: posição banco {b[1]} fitba {r['pos']}")
        tot += 1; dif += bool(probs)
        print(temp(a), "OK" if not probs else "DIVERGE", "; ".join(probs))
    print(f"## {tot} temporadas, {dif} com diferença")
def jogos(clube, anos):
    for a in anos:
        sid = IDS[temp(a)]
        p = pegar(f"https://www.fitbastats.com/{clube}/team_results_season.php?opposition=0&from={sid}&to={sid}&competition=1&venue=0", f"fitba_{clube}_{a}.html")
        h = open(p, encoding="utf-8", errors="replace").read()
        fj = []
        for tr in re.findall(r"<tr onmouseout.*?</tr>", h, re.S):
            tds = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
            if len(tds) < 6: continue
            d, m, y = tds[0].split("/"); gp, gc = map(int, tds[5].split("-"))
            fj.append(dict(data=f"{y}-{m}-{d}", venue=tds[1], adv=norm(tds[3]), gp=gp, gc=gc))
        nomeclube = {"celtic": "Celtic", "rangers": "Rangers", "hearts": "Hearts", "falkirk": "Falkirk", "aberdeen": "Aberdeen", "hibs": "Hibernian", "motherwell": "Motherwell", "dundee": "Dundee", "kilmarnock": "Kilmarnock", "partickthistle": "Partick Thistle", "stmirren": "St Mirren", "thirdlanark": "Third Lanark", "clyde": "Clyde", "qofs": "Queen of the South", "abercorn": "Abercorn"}[clube]
        q = """select p.data, cm.nome, cv.nome, p.gols_mandante, p.gols_visitante from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
               join clube cm on cm.clube_id=p.mandante_id join clube cv on cv.clube_id=p.visitante_id where co.slug='sco-1' and e.ano_inicio=? and (cm.nome=? or cv.nome=?)"""
        bj = []
        for d, m, v, gm, gv in c.execute(q, (a, nomeclube, nomeclube)):
            casa = m == nomeclube
            bj.append(dict(data=d, venue="Home" if casa else "Away", adv=norm(v if casa else m), gp=gm if casa else gv, gc=gv if casa else gm))
        usados = set(); ok = 0; probs = []
        for b in bj:
            cand = [i for i, f in enumerate(fj) if i not in usados and f["adv"] == b["adv"] and f["venue"][0] == b["venue"][0]]
            if not cand: probs.append(f"sem par: {b['data']} {b['venue']} {b['adv']} {b['gp']}-{b['gc']}"); continue
            i = min(cand, key=lambda i: (fj[i]["data"] != b["data"], (fj[i]["gp"], fj[i]["gc"]) != (b["gp"], b["gc"])))
            f = fj[i]; usados.add(i)
            if (f["gp"], f["gc"]) != (b["gp"], b["gc"]): probs.append(f"placar: {b['data']} {b['venue']} {b['adv']} banco {b['gp']}-{b['gc']} fitba {f['gp']}-{f['gc']} ({f['data']})")
            elif f["data"] != b["data"]: probs.append(f"data: {b['venue']} {b['adv']} {b['gp']}-{b['gc']} banco {b['data']} fitba {f['data']}")
            else: ok += 1
        print(f"== {clube} {temp(a)}: banco {len(bj)}, fitba {len(fj)}, iguais {ok}; " + " | ".join(probs[:30]))
if __name__ == "__main__":
    if sys.argv[1] == "tabelas":
        anos = [int(x) for x in sys.argv[2:]] or [a for a in range(1890, 2026) if not 1939 <= a <= 1945]
        tabelas(anos)
    else:
        jogos(sys.argv[2], [int(x) for x in sys.argv[3:]])
