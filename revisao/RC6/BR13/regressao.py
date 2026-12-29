"""Regressão BR13 (RC6, 29/12/2026): pacote do commit atual x pacote no site (dfd9b513).

Uso: python revisao/RC6/BR13/regressao.py > revisao/RC6/BR13/regressao_saida.txt
Só leitura (git show).
"""
import csv, io, subprocess, sys, collections, re

BASE = "dfd9b513"
SLUGS = ["bra-se-1", "bra-df-1", "bra-ms-1"]
sys.stdout.reconfigure(encoding="utf-8")


def commit_de(slug):
    r = subprocess.run(["git", "log", "-1", "--format=%h", "origin/main", "--", f"data/coleta/{slug}/pacote"],
                       capture_output=True, text=True)
    return r.stdout.strip()


def ler(ref, slug, arq):
    r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    if r.returncode:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def jogo(r):
    return f"{r['id']} {r['data'] or '(sem data)'} {r['fase']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']} {r['resultado_especial']}"


for slug in SLUGS:
    NOVO = commit_de(slug)
    print("=" * 100)
    print(slug, "commit", NOVO, "x", BASE)
    E = {k: {r["temporada"]: r for r in ler(ref, slug, "edicoes")} for k, ref in (("o", BASE), ("n", NOVO))}
    P = {k: ler(ref, slug, "partidas") for k, ref in (("o", BASE), ("n", NOVO))}
    C = {k: ler(ref, slug, "classificacao_final") for k, ref in (("o", BASE), ("n", NOVO))}
    G = {k: ler(ref, slug, "gols") for k, ref in (("o", BASE), ("n", NOVO))}
    A = {k: ler(ref, slug, "artilheiros") for k, ref in (("o", BASE), ("n", NOVO))}
    CL = {k: ler(ref, slug, "clubes") for k, ref in (("o", BASE), ("n", NOVO))}
    F = {k: ler(ref, slug, "fases") for k, ref in (("o", BASE), ("n", NOVO))}

    print("-- edições: campos que mudam")
    for t in sorted(set(E["o"]) | set(E["n"])):
        a, b = E["o"].get(t), E["n"].get(t)
        if a is None or b is None:
            print("  ", t, "edição", "nova" if a is None else "sumiu")
            continue
        for c in b:
            if a.get(c) != b.get(c):
                if c == "observacao":
                    print(f"   {t} observacao:\n      ANTES: {a.get(c)}\n      DEPOIS: {b.get(c)}")
                else:
                    print(f"   {t} {c}: {a.get(c)!r} -> {b.get(c)!r}")

    print("-- classificação: pódio, rebaixados, ajuste, nº de clubes")
    def clas(rows):
        d = collections.defaultdict(dict)
        for r in rows:
            x = d[r["temporada"]]
            x.setdefault("pos", {})[r["posicao"]] = r["clube"]
            x["n"] = x.get("n", 0) + 1
            if r["situacao"] and r["situacao"] not in ("campeao", "vice"):
                x.setdefault("sit", []).append(f"{r['clube']}:{r['situacao']}")
            if r["ajuste_pontos"] not in ("", "0"):
                x.setdefault("aj", []).append(f"{r['clube']}:{r['ajuste_pontos']}")
            x.setdefault("linha", {})[r["clube"]] = r
        return d
    co, cn = clas(C["o"]), clas(C["n"])
    for t in sorted(set(co) | set(cn)):
        a, b = co.get(t, {}), cn.get(t, {})
        pa, pb = a.get("pos", {}), b.get("pos", {})
        for p in ("1", "2", "3"):
            if pa.get(p) != pb.get(p):
                print(f"   {t} {p}º: {pa.get(p)} -> {pb.get(p)}")
        if a.get("n") != b.get("n"):
            print(f"   {t} nº clubes: {a.get('n')} -> {b.get('n')}")
        if sorted(a.get("sit", [])) != sorted(b.get("sit", [])):
            print(f"   {t} situação: {sorted(a.get('sit', []))} -> {sorted(b.get('sit', []))}")
        if sorted(a.get("aj", [])) != sorted(b.get("aj", [])):
            print(f"   {t} ajuste: {sorted(a.get('aj', []))} -> {sorted(b.get('aj', []))}")
        # ordem completa
        oa = [pa[k] for k in sorted(pa, key=lambda z: int(z))]
        ob = [pb[k] for k in sorted(pb, key=lambda z: int(z))]
        if oa != ob and oa[:3] == ob[:3]:
            print(f"   {t} ordem muda (fora do pódio): {oa} -> {ob}")
        # observação das linhas
        for clube, rb in b.get("linha", {}).items():
            ra = a.get("linha", {}).get(clube)
            if ra and ra["observacao"] != rb["observacao"]:
                print(f"   {t} obs {clube}: {ra['observacao']!r} -> {rb['observacao']!r}")
            if ra and (ra["pontos"], ra["jogos"], ra["gols_pro"], ra["gols_contra"]) != (rb["pontos"], rb["jogos"], rb["gols_pro"], rb["gols_contra"]):
                print(f"   {t} {clube}: J/P/GP/GC {ra['jogos']}/{ra['pontos']}/{ra['gols_pro']}/{ra['gols_contra']} -> {rb['jogos']}/{rb['pontos']}/{rb['gols_pro']}/{rb['gols_contra']}")

    print("-- jogos (pareados por temporada + clubes + nº de ordem do par)")
    def chaves(rows):
        cont = collections.Counter()
        d = {}
        for r in rows:
            k0 = (r["temporada"], r["mandante"], r["visitante"])
            cont[k0] += 1
            d[k0 + (cont[k0],)] = r
        return d
    jo, jn = chaves(P["o"]), chaves(P["n"])
    # pareamento melhor: por (temporada, mandante, visitante, data) primeiro
    def idx(rows):
        d = collections.defaultdict(list)
        for r in rows:
            d[(r["temporada"], r["mandante"], r["visitante"], r["data"])].append(r)
        return d
    io_, in_ = idx(P["o"]), idx(P["n"])
    sobra_o, sobra_n = [], []
    pares = []
    for k in set(io_) | set(in_):
        a, b = io_.get(k, []), in_.get(k, [])
        m = min(len(a), len(b))
        pares += list(zip(a[:m], b[:m]))
        sobra_o += a[m:]
        sobra_n += b[m:]
    # segundo pareamento: mesma temporada e clubes, data diferente
    def idx2(rows):
        d = collections.defaultdict(list)
        for r in rows:
            d[(r["temporada"], r["mandante"], r["visitante"])].append(r)
        return d
    i2o, i2n = idx2(sobra_o), idx2(sobra_n)
    so2, sn2 = [], []
    for k in set(i2o) | set(i2n):
        a, b = i2o.get(k, []), i2n.get(k, [])
        a = sorted(a, key=lambda r: r["data"]); b = sorted(b, key=lambda r: r["data"])
        m = min(len(a), len(b))
        pares += list(zip(a[:m], b[:m]))
        so2 += a[m:]; sn2 += b[m:]
    # terceiro: mesma temporada, data e clubes invertidos ou um clube trocado
    for r in sorted(so2, key=lambda r: r["id"]):
        print("   - SAIU", jogo(r))
    for r in sorted(sn2, key=lambda r: r["id"]):
        print("   + ENTROU", jogo(r))
    cols = ["fase", "grupo", "rodada", "data", "gols_mandante", "gols_visitante", "penaltis_mandante",
            "penaltis_visitante", "resultado_especial", "estadio", "fonte", "observacao", "id"]
    mud_por = collections.Counter()
    for a, b in sorted(pares, key=lambda p: p[1]["id"]):
        mud = {c: (a[c], b[c]) for c in cols if a.get(c) != b.get(c)}
        if mud:
            for c in mud:
                mud_por[c] += 1
            print(f"   ~ {b['temporada']} {b['mandante']} x {b['visitante']} ({a['id']}->{b['id']}): {mud}")
    print("   mudanças por campo:", dict(mud_por))

    print("-- resumo por edição (jogos, gols, sem data, ano do último jogo x ano_fim)")
    def resumo(p):
        d = collections.defaultdict(lambda: {"jogos": 0, "gols": 0, "sem_data": 0, "ult": ""})
        for r in p:
            x = d[r["temporada"]]
            x["jogos"] += 1
            x["gols"] += int(r["gols_mandante"] or 0) + int(r["gols_visitante"] or 0)
            x["sem_data"] += 0 if r["data"] else 1
            if r["data"] > x["ult"]:
                x["ult"] = r["data"]
        return d
    ro, rn = resumo(P["o"]), resumo(P["n"])
    for t in sorted(set(ro) | set(rn)):
        a, b = ro.get(t), rn.get(t)
        mud = {k: (a and a[k], b and b[k]) for k in ("jogos", "gols", "sem_data") if (a and a[k]) != (b and b[k])}
        if mud:
            print("  ", t, mud)
    print("-- ano_fim x ano do último jogo (commit)")
    for t, e in sorted(E["n"].items()):
        ult = rn.get(t, {}).get("ult", "") if t in rn else ""
        if ult and ult[:4] != e["ano_fim"]:
            print(f"   {t}: ano_fim {e['ano_fim']} x último jogo {ult}")
        if not ult and e["ano_fim"] != e["ano_inicio"]:
            print(f"   {t}: sem jogo datado, ano_fim {e['ano_fim']} ano_inicio {e['ano_inicio']}")

    print("-- gols (autores): diferenças por partida")
    gid_o = collections.defaultdict(collections.Counter); gid_n = collections.defaultdict(collections.Counter)
    pido = {r["id"]: r for r in P["o"]}; pidn = {r["id"]: r for r in P["n"]}
    for r in G["o"]:
        gid_o[r["partida_id"]][(r["clube"], r["jogador"], r["minuto"], r["tipo"])] += 1
    for r in G["n"]:
        gid_n[r["partida_id"]][(r["clube"], r["jogador"], r["minuto"], r["tipo"])] += 1
    # pareia pelos pares de jogos
    vistos = set()
    ng = 0
    for a, b in pares:
        vistos.add(b["id"])
        if gid_o.get(a["id"], collections.Counter()) != gid_n.get(b["id"], collections.Counter()):
            ng += 1
            sai = gid_o.get(a["id"], collections.Counter()) - gid_n.get(b["id"], collections.Counter())
            ent = gid_n.get(b["id"], collections.Counter()) - gid_o.get(a["id"], collections.Counter())
            print(f"   {b['temporada']} {b['mandante']} x {b['visitante']} {b['data']}: sai {dict(sai)} entra {dict(ent)}")
    print("   jogos com autores mudados:", ng)

    print("-- artilheiros")
    ka = lambda r: (r["temporada"], r["jogador"], r["clube"], r["gols"], r["fonte"])
    sa = collections.Counter(map(ka, A["o"])); sb = collections.Counter(map(ka, A["n"]))
    for k in sorted(sa - sb): print("   -", k)
    for k in sorted(sb - sa): print("   +", k)
    print("-- clubes")
    kc = lambda r: tuple(r.values())
    sa = {r["clube"]: r for r in CL["o"]}; sb = {r["clube"]: r for r in CL["n"]}
    for c in sorted(set(sa) | set(sb)):
        if sa.get(c) != sb.get(c):
            print("   ", c, sa.get(c), "->", sb.get(c))
    print("-- fases")
    sa = collections.Counter(tuple(r.values()) for r in F["o"]); sb = collections.Counter(tuple(r.values()) for r in F["n"])
    for k in sorted(sa - sb): print("   -", k)
    for k in sorted(sb - sa): print("   +", k)

    print("-- varreduras no commit")
    pn = P["n"]
    dup = collections.Counter((r["temporada"], r["data"], frozenset((r["mandante"], r["visitante"]))) for r in pn if r["data"])
    for k, q in dup.items():
        if q > 1:
            print("   jogo repetido (mesmo dia e clubes):", k, q)
    def dia2(rows):
        dia = collections.defaultdict(list)
        for r in rows:
            if r["data"]:
                for c in (r["mandante"], r["visitante"]):
                    dia[(r["data"], c)].append(r["id"])
        return {k: v for k, v in dia.items() if len(v) > 1}
    d2o = dia2(P["o"]); d2n = dia2(pn)
    print("   clube com 2 jogos no mesmo dia: antes", len(d2o), "depois", len(d2n))
    for k in sorted(set(d2n) - set(d2o)):
        print("     NOVO:", k, [jogo(pidn[i]) for i in d2n[k]])
    for r in pn:
        if r["mandante"] == r["visitante"]:
            print("   clube contra ele mesmo:", jogo(r))
        for c in (r["mandante"], r["visitante"]):
            if re.fullmatch(r"\d+", c) or "�" in c or "Ã" in c:
                print("   nome estranho:", c, r["id"])
        if r["data"] and not (r["temporada"][:4] <= r["data"][:4] <= str(int(r["temporada"][:4]) + 1)):
            print("   data fora da temporada:", jogo(r))
        if "0000" in r["data"]:
            print("   ano 0000:", jogo(r))
    for t, e in E["n"].items():
        if e["vice"] and not e["campeao"]:
            print("   vice sem campeão:", t)
    # autores com caractere quebrado
    for r in G["n"]:
        if "�" in r["jogador"] or "Ã" in r["jogador"]:
            print("   autor quebrado:", r["partida_id"], r["jogador"])
