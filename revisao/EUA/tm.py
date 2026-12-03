"""Confere uma temporada inteira (placar e data) contra o 'gesamtspielplan' do transfermarkt.
Uso: python -I revisao/EUA/tm.py <slug> <ano_inicio> [<ano_inicio> ...]
Casa os clubes pelo voto (mesma data e mesmo placar) e lista: jogos sem par, placar diferente, data diferente."""
import re, sqlite3, sys, html, datetime
from collections import Counter, defaultdict
sys.path.insert(0, "revisao/EUA")
from pegar import pegar
TM = {"ned-1": ("eredivisie", "NL1"), "bel-1": ("jupiler-pro-league", "BE1"), "sco-1": ("scottish-premiership", "SC1")}
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))

def tm_jogos(slug, ano):
    liga, cod = TM[slug]
    p = pegar(f"https://www.transfermarkt.com/{liga}/gesamtspielplan/wettbewerb/{cod}/saison_id/{ano}", f"tm_{cod}_{ano}.html")
    t = open(p, encoding="utf-8", errors="replace").read()
    jogos = []; data = None; rodada = None
    for bloco in re.split(r'<div class="content-box-headline">', t)[1:]:
        m = re.match(r'\s*(\d+)\.Matchday', bloco); rodada = int(m.group(1)) if m else None
        for tr in re.findall(r"<tr>(.*?)</tr>", bloco, re.S):
            md = re.search(r'datum/(\d{4}-\d{2}-\d{2})', tr)
            if md: data = md.group(1)
            ms = re.search(r'class="ergebnis-link"[^>]*>([^<]+)</a>', tr)
            hs = re.findall(r'<td class="[^"]*hauptlink[^"]*">(?:(?!</td>).)*?<a title="([^"]*)" href="/([^/]+)/spielplan', tr, re.S)
            if not ms or len(hs) < 2: continue
            r = ms.group(1).strip()
            mm = re.match(r"(\d+):(\d+)", r)
            if not mm: continue
            jogos.append(dict(data=data, rodada=rodada, m=hs[0][1], v=hs[-1][1], gm=int(mm.group(1)), gv=int(mm.group(2)), txt=r))
    return jogos

def comparar(slug, ano):
    tj = tm_jogos(slug, ano)
    db = c.execute("""select p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, f.nome, p.resultado_especial
        from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f using(fase_id)
        where co.slug=? and e.ano_inicio=?""", (slug, ano)).fetchall()
    voto = defaultdict(Counter)
    idx = defaultdict(list)
    for j in tj: idx[(j["data"], j["gm"], j["gv"])].append(j)
    for d, m, v, gm, gv, f, re_ in db:
        for j in idx.get((d, gm, gv), []):
            voto[m][j["m"]] += 1; voto[v][j["v"]] += 1
    mapa = {k: v.most_common(1)[0][0] for k, v in voto.items() if v}
    usados = set(); prob = []
    par = defaultdict(list)
    for i, j in enumerate(tj): par[(j["m"], j["v"])].append(i)
    ok = 0
    for d, m, v, gm, gv, f, re_ in db:
        k = (mapa.get(m), mapa.get(v))
        cand = [i for i in par.get(k, []) if i not in usados]
        if not cand:
            prob.append(("sem par no TM", d, nome[m], nome[v], f"{gm}-{gv}", f)); continue
        def dist(i):
            try: return abs((datetime.date.fromisoformat(tj[i]["data"]) - datetime.date.fromisoformat(d)).days)
            except Exception: return 9999
        i = min(cand, key=dist); usados.add(i); j = tj[i]
        if (j["gm"], j["gv"]) != (gm, gv):
            prob.append(("placar", d, nome[m], nome[v], f"banco {gm}-{gv}", f"TM {j['txt']} ({j['data']})"))
        elif j["data"] != d:
            prob.append(("data", d, nome[m], nome[v], f"{gm}-{gv}", f"TM {j['data']} (dif {dist(i)} d)"))
        else: ok += 1
    sobra = [tj[i] for i in range(len(tj)) if i not in usados]
    print(f"== {slug} {ano}: banco {len(db)} jogos, TM {len(tj)}; iguais (placar e data) {ok}; problemas {len(prob)}; TM sem par {len(sobra)}")
    for p in prob[:400]: print("  ", *p)
    for j in sobra[:15]: print("   TM sem par:", j["data"], j["m"], j["txt"], j["v"])
    return ok, prob, sobra

if __name__ == "__main__":
    slug = sys.argv[1]
    for a in sys.argv[2:]: comparar(slug, int(a))
