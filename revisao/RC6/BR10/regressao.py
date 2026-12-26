"""Regressão BR10 (RC6, 26/12/2026): pacote atual x pacote da revisão de 23/12 (cbd8bd23).

Uso: python revisao/RC6/BR10/regressao.py > revisao/RC6/BR10/regressao_saida.txt
Só leitura (git show e arquivos do pacote).
"""
import csv, io, subprocess, sys, collections, re

BASE = "cbd8bd23"
SLUGS = ["bra-serie-c", "bra-serie-d", "bra-copa-do-brasil", "bra-sp-2"]
ARQS = ["edicoes", "partidas", "classificacao_final", "gols", "artilheiros", "fases", "clubes",
        "tabelas_publicadas", "conferencia", "cartoes", "classificacao_rodada"]
sys.stdout.reconfigure(encoding="utf-8")


def ler_old(slug, arq):
    r = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    if r.returncode:
        return None
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def ler_new(slug, arq):
    try:
        with open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return None


def chave(r):
    return tuple(r.values())


def diff_multiset(old, new):
    co = collections.Counter(chave(r) for r in old)
    cn = collections.Counter(chave(r) for r in new)
    return co - cn, cn - co


for slug in SLUGS:
    print("=" * 100)
    print(slug)
    for arq in ARQS:
        o, n = ler_old(slug, arq), ler_new(slug, arq)
        if o is None and n is None:
            continue
        if o is None or n is None:
            print(f"  {arq}: existe só em {'novo' if o is None else 'antigo'}")
            continue
        sai, entra = diff_multiset(o, n)
        print(f"-- {arq}: {len(o)} -> {len(n)} linhas; saem {sum(sai.values())}, entram {sum(entra.values())}")
        if not sai and not entra:
            continue
        cols = list(n[0].keys())
        if arq == "partidas":
            # pareia por id
            oid = {r["id"]: r for r in o}
            nid = {r["id"]: r for r in n}
            for i in sorted(set(oid) | set(nid)):
                a, b = oid.get(i), nid.get(i)
                if a == b:
                    continue
                if a is None:
                    print("   + jogo novo", i, b["data"], b["mandante"], b["gols_mandante"], "x", b["gols_visitante"], b["visitante"])
                elif b is None:
                    print("   - jogo saiu", i, a["data"], a["mandante"], a["gols_mandante"], "x", a["gols_visitante"], a["visitante"])
                else:
                    mud = {c: (a.get(c), b.get(c)) for c in cols if a.get(c) != b.get(c)}
                    print(f"   ~ {i} {b['fase']} | {b['mandante']} {b['gols_mandante']}x{b['gols_visitante']} {b['visitante']} | {mud}")
        elif arq == "tabelas_publicadas":
            # cada linha que sai é cópia de outra que fica na mesma temporada+fase?
            fica = collections.Counter()
            for r in n:
                fica[(r["temporada"], r["fase"], r["clube"], r["jogos"], r["vitorias"], r["empates"], r["derrotas"], r["gols_pro"], r["gols_contra"], r["pontos"])] += 1
            por = collections.Counter()
            semcopia = []
            for k, q in sai.items():
                r = dict(zip(cols, k))
                por[(r["temporada"], r["fase"], r["grupo"])] += q
                kk = (r["temporada"], r["fase"], r["clube"], r["jogos"], r["vitorias"], r["empates"], r["derrotas"], r["gols_pro"], r["gols_contra"], r["pontos"])
                if not fica[kk]:
                    semcopia.append(r)
            for k, q in sorted(por.items()):
                print("   - tabela", k, q, "linhas")
            print("   linhas que saem SEM cópia igual que fica (mesma temporada+fase):", len(semcopia))
            for r in semcopia[:40]:
                print("     ", r)
            for k, q in entra.items():
                print("   + ", dict(zip(cols, k)))
        else:
            for k, q in sorted(sai.items()):
                print("   -", q, dict(zip(cols, k)))
            for k, q in sorted(entra.items()):
                print("   +", q, dict(zip(cols, k)))

    # resumo por edição
    print("-- resumo por edição (antes -> depois), só onde muda")
    po, pn = ler_old(slug, "partidas"), ler_new(slug, "partidas")
    eo, en = ler_old(slug, "edicoes"), ler_new(slug, "edicoes")
    co, cn = ler_old(slug, "classificacao_final"), ler_new(slug, "classificacao_final")
    go, gn = ler_old(slug, "gols"), ler_new(slug, "gols")

    def resumo(p, e, c, g):
        d = collections.defaultdict(dict)
        for r in e:
            d[r["temporada"]]["campeao"] = r["campeao"]
            d[r["temporada"]]["vice"] = r["vice"]
        for r in p:
            x = d[r["temporada"]]
            x["jogos"] = x.get("jogos", 0) + 1
            gm = int(r["gols_mandante"] or 0) + int(r["gols_visitante"] or 0)
            x["gols"] = x.get("gols", 0) + gm
            x["sem_data"] = x.get("sem_data", 0) + (0 if r["data"] else 1)
        pid = {r["id"]: r["temporada"] for r in p}
        for r in g:
            x = d[pid.get(r["partida_id"], "?")]
            x["gols_autor"] = x.get("gols_autor", 0) + 1
        for r in c:
            x = d[r["temporada"]]
            x["n_clas"] = x.get("n_clas", 0) + 1
            if r["posicao"] == "3":
                x["3o"] = r["clube"]
            s = r["situacao"]
            if s and s not in ("campeao", "vice"):
                x.setdefault("sit", []).append(f"{r['clube']}:{s}")
        for x in d.values():
            if "sit" in x:
                x["sit"] = ";".join(sorted(x["sit"]))
        return d

    ro, rn = resumo(po, eo, co, go), resumo(pn, en, cn, gn)
    for t in sorted(set(ro) | set(rn)):
        a, b = ro.get(t, {}), rn.get(t, {})
        mud = {k: (a.get(k), b.get(k)) for k in set(a) | set(b) if a.get(k) != b.get(k)}
        if mud:
            print("  ", t, mud)

    # varreduras no pacote atual
    print("-- varreduras no pacote atual")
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
        if r["data"].startswith("0000"):
            print("   ano 0000:", r["id"])
    for k, q in vistos.items():
        if q > 1 and k[1]:
            print("   jogo repetido (mesmo dia, mesmos clubes):", k, q)
    dia_old = collections.defaultdict(list)
    for r in po:
        if r["data"]:
            dia_old[(r["data"], r["mandante"])].append(r["id"])
            dia_old[(r["data"], r["visitante"])].append(r["id"])
    n2 = [k for k, v in dia.items() if len(v) > 1]
    n2_old = {k for k, v in dia_old.items() if len(v) > 1}
    print("   clube com 2 jogos no mesmo dia: agora", len(n2), "antes", len(n2_old), "novos:", [k for k in n2 if k not in n2_old])
    for r in en:
        if r["vice"] and not r["campeao"]:
            print("   vice sem campeão:", r["temporada"])
    # gols: "?" e "/OG" nos nomes
    q = [r for r in gn if "?" in r["jogador"] or "/OG" in r["jogador"].upper()]
    print("   gols com '?' ou '/OG' no nome:", len(q), q[:5])
    # datas fora da janela: ano da data fora de [ano_inicio, ano_fim+1]
    ed = {r["temporada"]: r for r in en}
    fora = []
    for r in pn:
        if not r["data"]:
            continue
        e = ed.get(r["temporada"])
        if not e:
            continue
        y = int(r["data"][:4])
        if y < int(e["ano_inicio"]) or y > int(e["ano_fim"]) + 1:
            fora.append((r["id"], r["data"]))
    print("   datas fora da janela:", fora)
