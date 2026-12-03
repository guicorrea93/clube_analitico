"""Compara os jogos de uma edição do banco com o calendário completo do transfermarkt (gesamtspielplan).
uso: python -I revisao/CCA/tm_comparar.py <slug> <temporada> <arquivo_tm> [<arquivo_tm>...] [--fase-regular]
Saída: casados, placar diferente, data exata / ±1 / diferente, jogos do TM sem par no banco."""
import re, sys, sqlite3, unicodedata, datetime, html
sys.stdout.reconfigure(encoding="utf-8")

def norm(s):
    s = unicodedata.normalize("NFKD", html.unescape(s)).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    stop = {"fc", "cf", "sc", "club", "de", "deportivo", "futbol", "the", "cd", "ca", "c", "f", "s", "a", "u", "united",
            "soccer", "sporting", "atletico", "real", "unam", "del", "la", "los", "y", "1"}
    return {w for w in s.split() if w not in stop and len(w) > 1}

def tm_jogos(arqs):
    out = []
    for arq in arqs:
        t = open(arq, encoding="utf-8", errors="replace").read()
        data = None
        for row in t.split("<tr")[1:]:
            m = re.search(r"datum/(\d{4}-\d{2}-\d{2})", row)
            if m: data = m.group(1)
            r = re.search(r'class="ergebnis-link"[^>]*>\s*([^<]+?)\s*<', row)
            if not r: continue
            tit = re.findall(r'<a title="([^"]*)" href="/[^"]+/spielplan/verein/(\d+)', row)
            if len(tit) < 2: continue
            nomes = []
            for a, vid in tit:
                if not nomes or nomes[-1][1] != vid: nomes.append((a, vid))
            if len(nomes) < 2: continue
            res = r.group(1).replace("&nbsp;", "").strip()
            mm = re.match(r"(\d+):(\d+)", res)
            out.append({"data": data, "m": nomes[0][0], "v": nomes[-1][0], "res": res,
                        "g": (int(mm.group(1)), int(mm.group(2))) if mm else None})
    return out

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    slug, temp, arqs = args[0], args[1], args[2:]
    manual = {}
    for a in sys.argv[1:]:
        if a.startswith("--map="):   # --map=TMnome=Banco nome
            k, v = a[6:].split("=", 1); manual[k] = v
    db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
    eid = db.execute("select edicao_id from edicao e join competicao c using(competicao_id) where c.slug=? and e.temporada=?", (slug, temp)).fetchone()[0]
    jogos = db.execute("""select p.data, cm.nome, cv.nome, p.gols_mandante, p.gols_visitante, f.nome, p.resultado_especial from partida p
        join clube cm on cm.clube_id=p.mandante_id join clube cv on cv.clube_id=p.visitante_id join fase f on f.fase_id=p.fase_id
        where p.edicao_id=?""", (eid,)).fetchall()
    clubes = sorted({j[1] for j in jogos} | {j[2] for j in jogos})
    def casa(nome):
        if nome in manual: return manual[nome]
        n = norm(nome)
        best = max(clubes, key=lambda c: (len(n & norm(c)), -len(norm(c) ^ n)))
        return best if n & norm(best) else None
    tm = tm_jogos(arqs)
    usados, res = set(), {"casados": 0, "placar_dif": [], "data_exata": 0, "data_1": 0, "data_dif": [], "sem_par": [], "sem_nome": set()}
    mapa = {}
    for g in tm:
        m, v = casa(g["m"]), casa(g["v"])
        mapa[g["m"]] = m; mapa[g["v"]] = v
        if not m or not v:
            res["sem_nome"].add(g["m"] if not m else g["v"]); continue
        cands = [(i, j) for i, j in enumerate(jogos) if i not in usados and j[1] == m and j[2] == v]
        if not cands:
            res["sem_par"].append(g); continue
        def dd(j):
            try: return abs((datetime.date.fromisoformat(j[0]) - datetime.date.fromisoformat(g["data"])).days)
            except Exception: return 999
        i, j = min(cands, key=lambda c: dd(c[1]))
        d = dd(j)
        if d > 3 and len(cands) > 0 and g["data"]:
            # pode ser o returno: aceita mesmo assim, mas registra
            pass
        usados.add(i); res["casados"] += 1
        if g["data"]:
            if d == 0: res["data_exata"] += 1
            elif d == 1: res["data_1"] += 1
            else: res["data_dif"].append((g["data"], j[0], m, v))
        if g["g"] and (j[3], j[4]) != g["g"]:
            res["placar_dif"].append((g["data"], j[0], m, v, f"{g['g'][0]}-{g['g'][1]}", f"{j[3]}-{j[4]}", j[5], j[6]))
    print(f"== {slug} {temp}: TM {len(tm)} jogos | banco {len(jogos)} | casados {res['casados']} | data exata {res['data_exata']} | ±1 dia {res['data_1']} | data diferente {len(res['data_dif'])} | placar diferente {len(res['placar_dif'])} | sem par {len(res['sem_par'])}")
    for x in res["placar_dif"]: print("   PLACAR", x)
    for x in res["data_dif"][:15]: print("   DATA", x)
    for x in res["sem_par"][:15]: print("   SEM PAR", x["data"], x["m"], "->", mapa.get(x["m"]), "|", x["v"], "->", mapa.get(x["v"]), x["res"])
    if res["sem_nome"]: print("   SEM NOME", res["sem_nome"])
    if "--mapa" in sys.argv: print("   MAPA", {k: v for k, v in mapa.items()})
main()
