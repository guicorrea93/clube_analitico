"""RC6 / SA7 (Chile): regressão do pacote do commit atual (origin/main) contra 06582ab0 (o que a revisão de 23/12 viu).
Uso: python revisao/RC6/SA7/regressao.py <dir_base> <dir_novo> > saida   (cada dir com <slug>/<arquivo>.csv, extraídos
por `git show`). Só leitura.
"""
import csv, collections, sys, os, re

COMPS = ["chi-1", "chi-2", "chi-3", "chi-copa", "chi-copa-liga", "chi-supercopa"]
BASE, NOVO = sys.argv[1], sys.argv[2]
sys.stdout.reconfigure(encoding="utf-8")


def ler(d, s, a):
    p = os.path.join(d, s, a)
    if not os.path.exists(p) or os.path.getsize(p) == 0:
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


# trocas de nome aprovadas (D-198 1954, D-200, ok do Guilherme de 26/12 item 6, CHI3-014, Arturo Prat de Hualañé):
# aplicadas ao pacote BASE antes de comparar jogos, para que sobre só o que mudou de verdade
RENOMES = {
    "*": {"Unión Santa Cruz": "Deportes Santa Cruz"},
    "chi-2": {("1954", "O'Higgins"): "O'Higgins Braden"},
    "chi-3": {"Deportes Los Andes": "Trasandino", "Arturo Prat de Punta Arenas": "Arturo Prat de Hualañé"},
}


def ren(s, t, nome):
    r = RENOMES.get(s, {})
    return r.get((t, nome)) or r.get(nome) or RENOMES["*"].get(nome) or nome


def resumo(d, s):
    ed = {e["temporada"]: e for e in ler(d, s, "edicoes.csv")}
    cl = collections.defaultdict(list)
    for c in ler(d, s, "classificacao_final.csv"):
        cl[c["temporada"]].append(c)
    pa = collections.defaultdict(list)
    for p in ler(d, s, "partidas.csv"):
        if d == BASE:
            p["mandante"] = ren(s, p["temporada"], p["mandante"]); p["visitante"] = ren(s, p["temporada"], p["visitante"])
        pa[p["temporada"]].append(p)
    return ed, cl, pa


def jogo_k(p):
    return (p["temporada"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"])


for s in COMPS:
    eb, cb, pb = resumo(BASE, s)
    en, cn, pn = resumo(NOVO, s)
    print(f"\n######## {s}: edições {len(eb)} -> {len(en)}; jogos {sum(map(len, pb.values()))} -> "
          f"{sum(map(len, pn.values()))}; linhas de classificação {sum(map(len, cb.values()))} -> "
          f"{sum(map(len, cn.values()))}")
    so_b = sorted(set(eb) - set(en)); so_n = sorted(set(en) - set(eb))
    if so_b: print("  edições que SAÍRAM:", so_b)
    if so_n: print("  edições NOVAS:", so_n, [(t, en[t]["campeao"], en[t]["vice"]) for t in so_n])
    tot = collections.Counter()
    for t in sorted(set(eb) & set(en) | set(cb) | set(cn), key=lambda x: (x[:4], x)):
        a, b = eb.get(t, {}), en.get(t, {})
        linhas = []
        for campo in ("campeao", "vice", "ano_inicio", "ano_fim", "formato", "nome_oficial"):
            if a.get(campo, "") != b.get(campo, ""):
                linhas.append(f"{campo}: {a.get(campo, '')!r} -> {b.get(campo, '')!r}")
                if campo in ("campeao", "vice"): tot[campo] += 1
        ca, cn_ = cb.get(t, []), cn.get(t, [])
        def pos(l, n):
            return "/".join(c["clube"] for c in l if c["posicao"] == str(n))
        for n in (1, 2, 3):
            if pos(ca, n) != pos(cn_, n):
                linhas.append(f"{n}º: {pos(ca, n)!r} -> {pos(cn_, n)!r}")
        ra = sorted(c["clube"] for c in ca if "rebaix" in c["situacao"])
        rn = sorted(c["clube"] for c in cn_ if "rebaix" in c["situacao"])
        if ra != rn:
            linhas.append(f"rebaixados: {ra} -> {rn}"); tot["rebaixados"] += 1
        if len(ca) != len(cn_):
            linhas.append(f"clubes na classificação: {len(ca)} -> {len(cn_)}")
        ordem_a = [c["clube"] for c in sorted(ca, key=lambda c: int(c["posicao"] or 0))]
        ordem_n = [c["clube"] for c in sorted(cn_, key=lambda c: int(c["posicao"] or 0))]
        if ordem_a != ordem_n and len(ca) == len(cn_) and ca:
            nmud = sum(1 for x, y in zip(ordem_a, ordem_n) if x != y)
            linhas.append(f"ordem mudou em {nmud} posições"); tot["ordem"] += 1
        ja, jn = pb.get(t, []), pn.get(t, [])
        if len(ja) != len(jn):
            linhas.append(f"jogos: {len(ja)} -> {len(jn)}")
        # jogos que sumiram / entraram (por temporada, clubes, placar)
        ka = collections.Counter(jogo_k(p) for p in ja); kn = collections.Counter(jogo_k(p) for p in jn)
        sumiu = ka - kn; entrou = kn - ka
        if sumiu:
            linhas.append(f"jogos (clubes+placar) que SUMIRAM: {sum(sumiu.values())}: " +
                          "; ".join(f"{k[1]} {k[3]}-{k[4]} {k[2]}" for k in list(sumiu)[:12]))
            tot["sumiu"] += sum(sumiu.values())
        if entrou:
            linhas.append(f"jogos (clubes+placar) NOVOS/trocados: {sum(entrou.values())}: " +
                          "; ".join(f"{k[1]} {k[3]}-{k[4]} {k[2]}" for k in list(entrou)[:12]))
            tot["entrou"] += sum(entrou.values())
        # datas: perderam e trocaram (pelo id e pelo jogo)
        ida = {p["id"]: p for p in ja}; idn = {p["id"]: p for p in jn}
        perd = []; troc = []; mudou_jogo = []
        for i, p in ida.items():
            q = idn.get(i)
            if not q: continue
            if (p["mandante"], p["visitante"]) != (q["mandante"], q["visitante"]) and \
               (p["mandante"], p["visitante"]) != (q["visitante"], q["mandante"]):
                mudou_jogo.append(f"{i}: {p['mandante']} x {p['visitante']} -> {q['mandante']} x {q['visitante']}")
            elif p["data"] and not q["data"]:
                perd.append((i, p, q))
            elif p["data"] and q["data"] and p["data"] != q["data"]:
                troc.append(f"{i} {q['mandante']} x {q['visitante']} {p['data']}->{q['data']}")
        if perd:
            sem_nota = [x for x in perd if "data entre" not in x[2]["observacao"]]
            linhas.append(f"jogos que PERDERAM a data: {len(perd)} (sem a nota 'data entre': {len(sem_nota)})" +
                          ("; ex. sem nota: " + "; ".join(f"{i} {q['mandante']} x {q['visitante']} {p['data']} "
                                                         f"obs={q['observacao'][:60]!r}" for i, p, q in sem_nota[:5])
                           if sem_nota else ""))
            tot["perdeu_data"] += len(perd); tot["perdeu_sem_nota"] += len(sem_nota)
        if troc:
            linhas.append(f"datas trocadas: {len(troc)}: " + "; ".join(troc[:6])); tot["data_trocada"] += len(troc)
        if mudou_jogo:
            linhas.append(f"partida_id com OUTRO jogo: {len(mudou_jogo)}: " + "; ".join(mudou_jogo[:3]))
            tot["id_outro_jogo"] += len(mudou_jogo)
        ga = jn and ja
        # gols
        def gols(l):
            g = 0
            for p in l:
                try: g += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
                except ValueError: pass
            return g
        if gols(ja) != gols(jn):
            linhas.append(f"gols: {gols(ja)} -> {gols(jn)}")
        # clube com 2 jogos no mesmo dia
        def dois(l):
            c = collections.Counter()
            for p in l:
                if p["data"]:
                    for x in (p["mandante"], p["visitante"]): c[(p["data"], x)] += 1
            return {k for k, n in c.items() if n > 1}
        d2 = dois(jn) - dois(ja)
        if d2:
            linhas.append(f"clube com 2 jogos no dia NOVO: {sorted(d2)[:8]}"); tot["dois_no_dia"] += len(d2)
        if linhas:
            print(f"  [{t}] " + "\n         ".join(linhas))
    # clubes
    ca = {c["clube"]: c for c in ler(BASE, s, "clubes.csv")}; cn2 = {c["clube"]: c for c in ler(NOVO, s, "clubes.csv")}
    print(f"  clubes que saíram: {sorted(set(ca) - set(cn2))}")
    print(f"  clubes novos: {sorted(set(cn2) - set(ca))}")
    mud = [f"{k}: {ca[k]['cidade']}/{ca[k]['regiao']} -> {cn2[k]['cidade']}/{cn2[k]['regiao']}" for k in set(ca) & set(cn2)
           if (ca[k]["cidade"], ca[k]["regiao"]) != (cn2[k]["cidade"], cn2[k]["regiao"])]
    if mud: print(f"  cidade/região mudou: {mud}")
    print(f"  TOTAIS {s}: {dict(tot)}")
