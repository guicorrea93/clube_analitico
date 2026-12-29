"""Regressão BR14 (RC6, 29/12/2026): pacote no commit atual x pacote do site (dfd9b513).

Uso: python revisao/RC6/BR14/regressao.py > revisao/RC6/BR14/regressao_saida.txt
Só leitura (git show). Jogos pareados por temporada + data + clubes (não por partida_id).
"""
import csv, io, subprocess, sys, collections, re

BASE = "dfd9b513"
SLUGS = {"bra-rr-1": None, "bra-ro-1": None, "bra-pi-1": None}
ARQS = ["edicoes", "partidas", "classificacao_final", "gols", "artilheiros", "fases", "clubes",
        "tabelas_publicadas", "conferencia"]
sys.stdout.reconfigure(encoding="utf-8")


def git(*a):
    return subprocess.run(["git", *a], capture_output=True).stdout.decode("utf-8")


def ler(commit, slug, arq):
    r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    if r.returncode:
        return None
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def chave_jogo(r):
    return (r["temporada"], r["data"], r["mandante"], r["visitante"])


for slug in SLUGS:
    novo = git("log", "-1", "--format=%h", "origin/main", "--", f"data/coleta/{slug}/pacote").strip()
    print("=" * 100)
    print(slug, "commit", novo, "x", BASE)
    for arq in ARQS:
        o, n = ler(BASE, slug, arq), ler(novo, slug, arq)
        if o is None and n is None:
            continue
        if o is None or n is None:
            print(f"  {arq}: existe só em {'novo' if o is None else 'antigo'}")
            continue
        co = collections.Counter(tuple(r.values()) for r in o)
        cn = collections.Counter(tuple(r.values()) for r in n)
        sai, entra = co - cn, cn - co
        print(f"-- {arq}: {len(o)} -> {len(n)} linhas; saem {sum(sai.values())}, entram {sum(entra.values())}")
        if not sai and not entra:
            continue
        cols = list(n[0].keys())
        if arq == "partidas":
            ok = collections.defaultdict(list)
            for r in o:
                ok[chave_jogo(r)].append(r)
            nk = collections.defaultdict(list)
            for r in n:
                nk[chave_jogo(r)].append(r)
            for k in sorted(set(ok) | set(nk)):
                a, b = ok.get(k, []), nk.get(k, [])
                if len(a) != len(b):
                    for x in a:
                        print("   - saiu", x["id"], x["fase"], x["data"], x["mandante"], x["gols_mandante"], "x", x["gols_visitante"], x["visitante"], x["resultado_especial"])
                    for x in b:
                        print("   + entrou", x["id"], x["fase"], x["data"], x["mandante"], x["gols_mandante"], "x", x["gols_visitante"], x["visitante"], x["resultado_especial"], "|", x["observacao"][:150])
                    continue
                for x, y in zip(a, b):
                    if x != y:
                        mud = {c: (x.get(c), y.get(c)) for c in cols if x.get(c) != y.get(c)}
                        print(f"   ~ {y['id']} {y['fase']} {y['data']} {y['mandante']} {y['gols_mandante']}x{y['gols_visitante']} {y['visitante']} | {mud}")
        elif arq == "gols":
            por = collections.Counter()
            for k, q in sai.items():
                por[dict(zip(cols, k))["partida_id"][:4]] -= q
            for k, q in entra.items():
                por[dict(zip(cols, k))["partida_id"][:4]] += q
            print("   saldo por ano (entra - sai, linhas de gols mudadas):", dict(sorted(por.items())))
            nsai = collections.Counter(dict(zip(cols, k))["partida_id"][:4] for k in sai.elements())
            nent = collections.Counter(dict(zip(cols, k))["partida_id"][:4] for k in entra.elements())
            print("   linhas que saem por ano:", dict(sorted(nsai.items())))
            print("   linhas que entram por ano:", dict(sorted(nent.items())))
            for k, q in sorted(sai.items())[:400]:
                d = dict(zip(cols, k)); print("   -", q, d["partida_id"], d["clube"], d["jogador"], d["minuto"], d["tipo"])
            for k, q in sorted(entra.items())[:400]:
                d = dict(zip(cols, k)); print("   +", q, d["partida_id"], d["clube"], d["jogador"], d["minuto"], d["tipo"])
        elif arq == "tabelas_publicadas":
            por = collections.Counter()
            for k, q in sai.items():
                r = dict(zip(cols, k)); por[("sai", r["temporada"], r["fase"], r["grupo"])] += q
            for k, q in entra.items():
                r = dict(zip(cols, k)); por[("entra", r["temporada"], r["fase"], r["grupo"])] += q
            for k, q in sorted(por.items()):
                print("  ", k, q, "linhas")
        else:
            for k, q in sorted(sai.items()):
                print("   -", q, dict(zip(cols, k)))
            for k, q in sorted(entra.items()):
                print("   +", q, dict(zip(cols, k)))

    print("-- resumo por edição (site -> commit), só onde muda")
    po, pn = ler(BASE, slug, "partidas"), ler(novo, slug, "partidas")
    eo, en = ler(BASE, slug, "edicoes"), ler(novo, slug, "edicoes")
    co, cn = ler(BASE, slug, "classificacao_final"), ler(novo, slug, "classificacao_final")
    go, gn = ler(BASE, slug, "gols"), ler(novo, slug, "gols")

    def resumo(p, e, c, g):
        d = collections.defaultdict(dict)
        for r in e:
            x = d[r["temporada"]]
            x["campeao"], x["vice"], x["ano_fim"] = r["campeao"], r["vice"], r["ano_fim"]
        for r in p:
            x = d[r["temporada"]]
            x["jogos"] = x.get("jogos", 0) + 1
            x["gols"] = x.get("gols", 0) + int(r["gols_mandante"] or 0) + int(r["gols_visitante"] or 0)
            x["sem_data"] = x.get("sem_data", 0) + (0 if r["data"] else 1)
            if r["resultado_especial"]:
                x["esp"] = x.get("esp", 0) + 1
            x["ult"] = max(x.get("ult", ""), r["data"] or "")
        pid = {r["id"]: r["temporada"] for r in p}
        for r in g:
            x = d[pid.get(r["partida_id"], "?")]
            x["gols_autor"] = x.get("gols_autor", 0) + 1
        for r in c:
            x = d[r["temporada"]]
            x["n_clas"] = x.get("n_clas", 0) + 1
            if r["posicao"] in ("1", "2", "3"):
                x["p" + r["posicao"]] = r["clube"]
            if r["ajuste_pontos"]:
                x.setdefault("aj", []).append(f"{r['clube']}:{r['ajuste_pontos']}")
            s = r["situacao"]
            if s and s not in ("campeao", "vice"):
                x.setdefault("sit", []).append(f"{r['clube']}:{s}")
        for x in d.values():
            for k in ("sit", "aj"):
                if k in x:
                    x[k] = ";".join(sorted(x[k]))
        return d

    ro, rn = resumo(po, eo, co, go), resumo(pn, en, cn, gn)
    for t in sorted(set(ro) | set(rn)):
        a, b = ro.get(t, {}), rn.get(t, {})
        mud = {k: (a.get(k), b.get(k)) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)}
        if mud:
            print("  ", t, mud)

    print("-- varreduras no pacote do commit")
    vistos = collections.Counter()
    dia = collections.defaultdict(list)
    for r in pn:
        if r["mandante"] == r["visitante"]:
            print("   clube contra ele mesmo:", r["id"])
        vistos[(r["temporada"], r["data"], frozenset((r["mandante"], r["visitante"])))] += 1
        if r["data"]:
            dia[(r["data"], r["mandante"])].append(r["id"])
            dia[(r["data"], r["visitante"])].append(r["id"])
        for c in (r["mandante"], r["visitante"]):
            if re.fullmatch(r"\d+", c) or "�" in c or "Ã" in c:
                print("   nome estranho:", r["id"], c)
        if r["data"][:4] == "0000":
            print("   ano 0000:", r["id"])
    for k, q in vistos.items():
        if q > 1 and k[1]:
            print("   jogo repetido:", k, q)
    # 2 jogos no mesmo dia: só os novos (não existiam em dfd9b513)
    diao = collections.defaultdict(list)
    for r in po:
        if r["data"]:
            diao[(r["data"], r["mandante"])].append(r["id"])
            diao[(r["data"], r["visitante"])].append(r["id"])
    n2 = [(k, v) for k, v in dia.items() if len(v) > 1]
    novos2 = [(k, v) for k, v in n2 if len(diao.get(k, [])) < 2]
    print(f"   clube com 2 jogos no mesmo dia: {len(n2)} (novos em relação a dfd9b513: {len(novos2)})")
    for k, v in novos2:
        print("     novo:", k, v)
    ed = {r["temporada"]: r for r in en}
    for r in en:
        if r["vice"] and not r["campeao"]:
            print("   vice sem campeão:", r["temporada"])
    ult = collections.defaultdict(str)
    pri = collections.defaultdict(lambda: "9999")
    for r in pn:
        if r["data"]:
            ult[r["temporada"]] = max(ult[r["temporada"]], r["data"])
            pri[r["temporada"]] = min(pri[r["temporada"]], r["data"])
    for t, r in ed.items():
        if t in ult:
            if ult[t][:4] != r["ano_fim"] or pri[t][:4] != r["ano_inicio"]:
                print(f"   ano_inicio/fim x jogos: {t} {r['ano_inicio']}-{r['ano_fim']} | jogos {pri[t]} .. {ult[t]}")
        elif r["ano_inicio"] != r["ano_fim"]:
            print(f"   edição sem jogos com ano_fim diferente: {t} {r['ano_inicio']}-{r['ano_fim']}")
    gg = ler(novo, slug, "gols")
    for r in gg:
        j = r["jogador"]
        if "�" in j or "?" in j or ";" in j or "[" in j or "/" in j or "Ã" in j:
            print("   autor estranho:", r["partida_id"], r["clube"], j, r["tipo"])
    for r in ler(novo, slug, "artilheiros"):
        j = r["jogador"]
        if "�" in j or "?" in j or "[" in j:
            print("   artilheiro estranho:", r["temporada"], j)
