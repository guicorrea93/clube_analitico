"""Varredura de coerência dos pacotes das copas da letra b (América do Sul, 1ª revisão de 23/12/2026).
Adapta revisao/ARG3/varredura_pacote.py (copiado, não editado) para copas e acrescenta:
- jogos do pacote que já existem no banco (mesma data, mesmo par de clubes) em qualquer competição (duplicação);
- clubes do pacote que não existem no banco pelo nome (identidade);
- coerência campeão/vice x final, pênaltis, prorrogação (observação), edições sem jogo (fonte_titulo).
Uso (na raiz): python -I revisao/PERTI/varredura_pacote.py <slug> [<slug> ...]"""
import csv, re, sys, sqlite3, os
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome_id = {}
for cid, n in db.execute("select clube_id, nome from clube"): nome_id[n] = cid
alias = defaultdict(set)
for cid, n in db.execute("select clube_id, nome from clube_nome"): alias[n].add(cid)
idnome = {v: k for k, v in nome_id.items()}
jogos_db = defaultdict(list)
for d, m, v, gm, gv, slug, temp in db.execute("""select p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, co.slug, e.temporada
    from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) where p.data is not null"""):
    jogos_db[(d, frozenset((m, v)))].append((slug, temp, idnome.get(m), gm, idnome.get(v), gv))
ING = re.compile(r"\b(round|stage|phase|group|relegation|playoffs?|first|second|third|quarter|semi-?finals?)\b", re.I)
for slug in sys.argv[1:]:
    P = f"data/coleta/{slug}/pacote/"
    L = lambda f: list(csv.DictReader(open(P + f, encoding="utf-8")))
    ed = {r["temporada"]: r for r in L("edicoes.csv")}
    fases = defaultdict(list)
    for r in L("fases.csv"): fases[r["temporada"]].append(r)
    jogos = defaultdict(list)
    for r in L("partidas.csv"): jogos[r["temporada"]].append(r)
    cf = defaultdict(list)
    for r in L("classificacao_final.csv"): cf[r["temporada"]].append(r)
    gols = defaultdict(list)
    for r in L("gols.csv"): gols[r["partida_id"]].append(r)
    clubes = L("clubes.csv")
    out = []
    def acha(t, tipo, txt): out.append((t, tipo, txt))
    print(f"===== {slug}: {len(ed)} edições, {sum(len(v) for v in jogos.values())} jogos, {len(clubes)} clubes")
    for t, e in ed.items():
        js = jogos[t]; fs = sorted(fases[t], key=lambda f: int(f["ordem"]))
        pf = defaultdict(list)
        for j in js: pf[j["fase"]].append(j)
        c = cf[t]; pos = {r["clube"]: int(r["posicao"]) for r in c}
        print(f"  {t}: {len(js)} jogos; campeão {e['campeao']}; vice {e['vice'] or '-'}; fases {[f['fase'] for f in fs]}; fontes {e['fontes']}")
        if not js:
            print(f"    sem jogo: classificação {[(r['posicao'], r['clube'], r['fonte']) for r in c]}")
        for f in fs:
            if ING.search(f["fase"]) and f["fase"] not in ("Final",): acha(t, "fase em inglês", f["fase"])
        fn = set(pf) - {f["fase"] for f in fs}
        if fn: acha(t, "fase do jogo fora do fases.csv", str(fn))
        ini = []
        for f in fs:
            ds = [j["data"] for j in pf[f["fase"]] if j["data"]]
            if ds: ini.append((f["fase"], min(ds), max(ds)))
        for a, b in zip(ini, ini[1:]):
            if b[1] < a[1]: acha(t, "fase começa antes da anterior", f"'{b[0]}' ({b[1]}..{b[2]}) depois de '{a[0]}' ({a[1]}..{a[2]})")
        if "Final" in pf:
            fj = pf["Final"]
            cl = {x for j in fj for x in (j["mandante"], j["visitante"])}
            if len(fj) > 3 or len(cl) > 2: acha(t, "Final com jogos demais", f"{len(fj)} jogos, {len(cl)} clubes")
            if e["campeao"] not in cl or e["vice"] not in cl: acha(t, "pódio x final", f"final {sorted(cl)}; campeão {e['campeao']}, vice {e['vice']}")
            # quem ganha a final
            ag = Counter(); pen = Counter()
            for j in fj:
                if j["gols_mandante"] == "": continue
                ag[j["mandante"]] += int(j["gols_mandante"]); ag[j["visitante"]] += int(j["gols_visitante"])
                if j["penaltis_mandante"]: pen[j["mandante"]] += int(j["penaltis_mandante"]); pen[j["visitante"]] += int(j["penaltis_visitante"])
            for j in fj:
                print(f"    final: {j['data']} {j['hora']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} pen {j['penaltis_mandante']}-{j['penaltis_visitante']} esp={j['resultado_especial']} est={j['estadio']!r} cid={j['cidade']!r} pub={j['publico']} fonte={j['fonte']} obs={j['observacao'][:160]!r}")
            if len(cl) == 2 and len(fj) <= 2:
                a, b = sorted(cl)
                if ag[a] != ag[b]: venc = a if ag[a] > ag[b] else b
                elif pen[a] != pen[b]: venc = a if pen[a] > pen[b] else b
                else: venc = None
                if venc and venc != e["campeao"]: acha(t, "campeão x placar da final", f"vence {venc} ({dict(ag)} pen {dict(pen)}); campeão {e['campeao']}")
                if venc is None: acha(t, "final empatada sem pênaltis", f"{dict(ag)}")
        for j in js:
            if j["mandante"] == j["visitante"]: acha(t, "clube contra ele mesmo", f"{j['mandante']} {j['data']}")
            if j["penaltis_mandante"] and j["gols_mandante"] != j["gols_visitante"] and j["fase"] != "Final" and "ida" not in j["observacao"].lower():
                pass
            if j["penaltis_mandante"] and j["penaltis_mandante"] == j["penaltis_visitante"]: acha(t, "pênaltis empatados", j["id"])
            if j["gols_mandante"] == "" and not j["resultado_especial"]: acha(t, "jogo sem placar e sem resultado especial", f"{j['id']} {j['mandante']} x {j['visitante']}")
            if j["resultado_especial"]: acha(t, "resultado especial", f"{j['id']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} {j['resultado_especial']} {j['observacao'][:100]}")
            if not j["data"]: acha(t, "jogo sem data", j["id"])
            if re.search(r"\b(aet|a\.e\.t|pen|awd|w\.?o|abandon|annul)", j["gols_texto"] + j["observacao"], re.I) and not j["resultado_especial"] and not j["penaltis_mandante"]:
                acha(t, "texto fala de aet/pen/awd/abandono", f"{j['id']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} | {j['observacao'][:150]}")
        dup = Counter((j["data"], frozenset((j["mandante"], j["visitante"]))) for j in js if j["data"])
        for k, n in dup.items():
            if n > 1: acha(t, "jogo repetido", f"{k[0]} {sorted(k[1])} {n}x")
        par = Counter((j["fase"], j["grupo"], j["mandante"], j["visitante"]) for j in js if "grupo" in j["fase"].lower() or j["grupo"])
        for k, n in par.items():
            if n > 1: acha(t, "mesmo mando repetido na fase de grupos", f"{k} {n}x")
        dia = Counter((j["data"], x) for j in js if j["data"] for x in (j["mandante"], j["visitante"]))
        for (d, x), n in dia.items():
            if n > 1: acha(t, "clube 2 jogos no mesmo dia", f"{x} em {d}")
        for j in js:
            if j["data"] and not (int(t[:4]) - 1 <= int(j["data"][:4]) <= int(t[:4]) + 1): acha(t, "data longe do ano", f"{j['id']} {j['data']}")
        jogaram = {x for j in js for x in (j["mandante"], j["visitante"])}
        if jogaram - set(pos): acha(t, "jogou e não está na classificação", ", ".join(sorted(jogaram - set(pos))))
        if js and set(pos) - jogaram: acha(t, "na classificação sem jogar", ", ".join(sorted(set(pos) - jogaram)))
        if c and pos.get(e["campeao"]) != 1: acha(t, "campeão não é 1º", f"{e['campeao']} {pos.get(e['campeao'])}")
        if c and e["vice"] and pos.get(e["vice"]) != 2: acha(t, "vice não é 2º", f"{e['vice']} {pos.get(e['vice'])}")
        ps = [int(r["posicao"]) for r in c]
        if len(set(ps)) != len(ps): acha(t, "posição repetida", str(sorted(p for p, n in Counter(ps).items() if n > 1)))
        if e["num_clubes"] and int(e["num_clubes"]) != len(c): acha(t, "num_clubes x classificação", f"{e['num_clubes']} x {len(c)}")
        gp = Counter(); gc = Counter(); n = Counter(); V = Counter(); E = Counter(); D = Counter()
        for j in js:
            if j["gols_mandante"] == "": continue
            gm, gv = int(j["gols_mandante"]), int(j["gols_visitante"])
            m, v = j["mandante"], j["visitante"]
            gp[m] += gm; gc[m] += gv; gp[v] += gv; gc[v] += gm; n[m] += 1; n[v] += 1
            if gm > gv: V[m] += 1; D[v] += 1
            elif gm < gv: V[v] += 1; D[m] += 1
            else: E[m] += 1; E[v] += 1
        for r in c:
            if r["jogos"]:
                Jr, Vr, Er, Dr = (int(r[k] or 0) for k in ("jogos", "vitorias", "empates", "derrotas"))
                if Jr != Vr + Er + Dr: acha(t, "J != V+E+D", r["clube"])
                pv = int(e["pontos_vitoria"] or 3)
                if r["pontos"] and int(r["pontos"]) != pv * Vr + Er + int(r["ajuste_pontos"] or 0): acha(t, "pontos != pv*V+E+ajuste", f"{r['clube']} {r['pontos']} ({Vr}V {Er}E aj {r['ajuste_pontos']})")
                if (Jr, Vr, Er, Dr, int(r["gols_pro"]), int(r["gols_contra"])) != (n[r["clube"]], V[r["clube"]], E[r["clube"]], D[r["clube"]], gp[r["clube"]], gc[r["clube"]]):
                    acha(t, "classificação x soma dos jogos", f"{r['clube']}: {Jr}/{Vr}/{Er}/{Dr} {r['gols_pro']}-{r['gols_contra']} x jogos {n[r['clube']]}/{V[r['clube']]}/{E[r['clube']]}/{D[r['clube']]} {gp[r['clube']]}-{gc[r['clube']]}")
        for j in js:
            g = gols.get(j["id"], [])
            if g and j["gols_mandante"] != "":
                gm = sum(1 for x in g if x["clube"] == j["mandante"])
                gv = sum(1 for x in g if x["clube"] == j["visitante"])
                if gm + gv != len(g): acha(t, "gol de clube que não jogou", j["id"])
                if gm > int(j["gols_mandante"]) or gv > int(j["gols_visitante"]): acha(t, "gols com autor > placar", f"{j['id']} {j['mandante']} {j['gols_mandante']}x{j['gols_visitante']} {j['visitante']} (autores {gm}+{gv})")
                for x in g:
                    if re.search(r"[\d\(\)\[\]/;]|pen\b|og\b|\?", x["jogador"]) or len(x["jogador"]) < 2: acha(t, "autor com lixo", f"{j['id']} {x['jogador']!r}")
                    if x["minuto"] and int(x["minuto"]) > 125: acha(t, "minuto > 125", f"{j['id']} {x['jogador']} {x['minuto']}")
                fontes_g = {x["fonte"] for x in g}
                if fontes_g and j["fonte"] and not any(j["fonte"].split()[0].lower() in f.lower() for f in fontes_g): acha(t, "fonte dos gols != fonte do jogo", f"{j['id']} jogo {j['fonte']} gols {fontes_g}")
        # duplicação no banco
        for j in js:
            mi = nome_id.get(j["mandante"]); vi = nome_id.get(j["visitante"])
            if mi and vi and j["data"]:
                for x in jogos_db.get((j["data"], frozenset((mi, vi))), []):
                    acha(t, "JOGO JÁ NO BANCO", f"{j['id']} {j['data']} {j['fase']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} == {x}")
    for r in clubes:
        if r["clube"] not in nome_id:
            outros = alias.get(r["clube"], set())
            acha("-", "clube fora do banco (nome)", f"{r['clube']} | {r['cidade']} {r['regiao']} {r['pais']} | nomes_fonte={r['nomes_fonte']} | alias no banco: {[idnome.get(x) for x in outros]}")
        else:
            pais = db.execute("select p.codigo from clube c join pais p using(pais_id) where c.clube_id=?", (nome_id[r["clube"]],)).fetchone() if False else None
    for t, tipo, txt in out: print(f"  [{t}] {tipo}: {txt}")
    print("  RESUMO", dict(Counter(x[1] for x in out)))
