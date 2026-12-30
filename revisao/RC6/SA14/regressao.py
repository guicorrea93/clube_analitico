"""RC6 / SA14 (Peru, Chile, Bolívia): regressão do pacote 95cd0159e contra c91955e24.
Uso: python -I revisao/RC6/SA14/regressao.py <dir_base> <dir_novo> > saida   (cada dir com <slug>/<arquivo>.csv, extraídos
por `git show`). Só leitura.
Por edição: campeão, vice, 1º-4º, rebaixados, ordem, jogos que sumiram/entraram (por clubes+placar), datas perdidas/trocadas,
placar e resultado_especial que mudaram (mesmo id e mesmos clubes), partida_id que passou a ser outro jogo, clube com 2 jogos
no dia novo, ajuste_pontos.
"""
import csv, collections, sys, os

COMPS = ["per-1", "per-2", "per-3", "chi-1", "chi-2", "chi-3", "chi-copa", "chi-supercopa", "bol-1", "bol-2", "bol-3"]
BASE, NOVO = sys.argv[1], sys.argv[2]
sys.stdout.reconfigure(encoding="utf-8")


def ler(d, s, a):
    p = os.path.join(d, s, a)
    if not os.path.exists(p) or os.path.getsize(p) == 0:
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def resumo(d, s):
    ed = {e["temporada"]: e for e in ler(d, s, "edicoes.csv")}
    cl = collections.defaultdict(list)
    for c in ler(d, s, "classificacao_final.csv"):
        cl[c["temporada"]].append(c)
    pa = collections.defaultdict(list)
    for p in ler(d, s, "partidas.csv"):
        pa[p["temporada"]].append(p)
    return ed, cl, pa


def jogo_k(p):
    return (p["temporada"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"])


def ordem_temp(x):
    return (x[:4], x)


for s in COMPS:
    eb, cb, pb = resumo(BASE, s)
    en, cn, pn = resumo(NOVO, s)
    print(f"\n######## {s}: edições {len(eb)} -> {len(en)}; jogos {sum(map(len, pb.values()))} -> "
          f"{sum(map(len, pn.values()))}; linhas de classificação {sum(map(len, cb.values()))} -> "
          f"{sum(map(len, cn.values()))}")
    so_b = sorted(set(eb) - set(en)); so_n = sorted(set(en) - set(eb))
    if so_b: print("  edições que SAÍRAM:", so_b)
    if so_n: print("  edições NOVAS:", so_n)
    tot = collections.Counter()
    ids_outro = []; ids_novos = []; ids_sumidos = []
    for t in sorted(set(eb) | set(en) | set(cb) | set(cn), key=ordem_temp):
        a, b = eb.get(t, {}), en.get(t, {})
        linhas = []
        for campo in b.keys() | a.keys():
            if campo == "temporada": continue
            if a.get(campo, "") != b.get(campo, ""):
                va, vb = a.get(campo, ""), b.get(campo, "")
                if campo == "observacao":
                    linhas.append(f"edicoes.observacao mudou: {va[:90]!r} -> {vb[:140]!r}")
                else:
                    linhas.append(f"edicoes.{campo}: {va!r} -> {vb!r}")
                if campo in ("campeao", "vice"): tot[campo] += 1
        ca, cn_ = cb.get(t, []), cn.get(t, [])
        def pos(l, n):
            return "/".join(c["clube"] for c in l if c["posicao"] == str(n))
        for n in (1, 2, 3, 4):
            if pos(ca, n) != pos(cn_, n):
                linhas.append(f"{n}º: {pos(ca, n)!r} -> {pos(cn_, n)!r}")
                if n <= 3: tot[f"pos{n}"] += 1
        sa = {c["clube"]: c["situacao"] for c in ca}; sn = {c["clube"]: c["situacao"] for c in cn_}
        dif_sit = [f"{k}: {sa.get(k)!r}->{sn.get(k)!r}" for k in sorted(set(sa) | set(sn)) if sa.get(k) != sn.get(k)]
        if dif_sit:
            linhas.append("situacao mudou: " + "; ".join(dif_sit[:10])); tot["situacao"] += 1
        aja = {c["clube"]: c.get("ajuste_pontos", "") for c in ca}; ajn = {c["clube"]: c.get("ajuste_pontos", "") for c in cn_}
        dif_aj = [f"{k}: {aja.get(k)!r}->{ajn.get(k)!r}" for k in sorted(set(aja) | set(ajn))
                  if (aja.get(k) or "0") != (ajn.get(k) or "0")]
        if dif_aj: linhas.append("ajuste_pontos: " + "; ".join(dif_aj))
        if len(ca) != len(cn_):
            linhas.append(f"clubes na classificação: {len(ca)} -> {len(cn_)}: saíram {sorted(set(sa)-set(sn))} entraram {sorted(set(sn)-set(sa))}")
        ordem_a = [c["clube"] for c in sorted(ca, key=lambda c: int(c["posicao"] or 0))]
        ordem_n = [c["clube"] for c in sorted(cn_, key=lambda c: int(c["posicao"] or 0))]
        if ordem_a != ordem_n and ca:
            mud = [f"{i+1}:{x}->{y}" for i, (x, y) in enumerate(zip(ordem_a, ordem_n)) if x != y]
            linhas.append(f"ordem mudou em {len(mud)} posições: " + "; ".join(mud[:8])); tot["ordem"] += 1
        # números da classificação
        num_a = {c["clube"]: tuple(c.get(k, "") for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")) for c in ca}
        num_n = {c["clube"]: tuple(c.get(k, "") for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos")) for c in cn_}
        dn = [f"{k} {num_a[k]}->{num_n[k]}" for k in set(num_a) & set(num_n) if num_a[k] != num_n[k]]
        if dn: linhas.append(f"números mudaram em {len(dn)} clubes: " + "; ".join(sorted(dn)[:4]))
        ja, jn = pb.get(t, []), pn.get(t, [])
        if len(ja) != len(jn):
            linhas.append(f"jogos: {len(ja)} -> {len(jn)}")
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
        ida = {p["id"]: p for p in ja}; idn = {p["id"]: p for p in jn}
        ids_novos += sorted(set(idn) - set(ida)); ids_sumidos += sorted(set(ida) - set(idn))
        perd = []; troc = []; ganh = []; mudou_jogo = []; placar = []; obs = 0; fase = 0
        for i, p in ida.items():
            q = idn.get(i)
            if not q: continue
            if frozenset((p["mandante"], p["visitante"])) != frozenset((q["mandante"], q["visitante"])):
                mudou_jogo.append(f"{i}: {p['mandante']} x {p['visitante']} -> {q['mandante']} x {q['visitante']}")
                continue
            if p["data"] and not q["data"]:
                perd.append((i, p, q))
            elif q["data"] and not p["data"]:
                ganh.append(f"{i} {q['data']}")
            elif p["data"] != q["data"]:
                troc.append(f"{i} {q['mandante']} x {q['visitante']} {p['data']}->{q['data']}")
            if (p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"], p["resultado_especial"]) != \
               (q["mandante"], q["visitante"], q["gols_mandante"], q["gols_visitante"], q["resultado_especial"]):
                placar.append(f"{i} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} "
                              f"[{p['resultado_especial']}] -> {q['mandante']} {q['gols_mandante']}-{q['gols_visitante']} "
                              f"{q['visitante']} [{q['resultado_especial']}]")
            if p["observacao"] != q["observacao"]: obs += 1
            if p["fase"] != q["fase"]: fase += 1
        ids_outro += [x.split(":")[0] for x in mudou_jogo]
        if perd:
            sem_nota = [x for x in perd if "data entre" not in x[2]["observacao"]]
            linhas.append(f"jogos que PERDERAM a data: {len(perd)} (sem 'data entre': {len(sem_nota)})" +
                          ("; ex.: " + "; ".join(f"{i} {q['mandante']} x {q['visitante']} {p['data']} "
                                                f"obs={q['observacao'][:70]!r}" for i, p, q in sem_nota[:5]) if sem_nota else ""))
            tot["perdeu_data"] += len(perd)
        if ganh: linhas.append(f"jogos que GANHARAM data: {len(ganh)}: " + "; ".join(ganh[:6])); tot["ganhou_data"] += len(ganh)
        if troc: linhas.append(f"datas trocadas: {len(troc)}: " + "; ".join(troc[:6])); tot["data_trocada"] += len(troc)
        if placar: linhas.append(f"placar/especial mudou: {len(placar)}: " + "; ".join(placar[:6])); tot["placar"] += len(placar)
        if obs: linhas.append(f"observação de jogo mudou: {obs}"); tot["obs"] += obs
        if fase: linhas.append(f"fase de jogo mudou: {fase}"); tot["fase"] += fase
        if mudou_jogo:
            linhas.append(f"partida_id com OUTRO jogo: {len(mudou_jogo)}: " + "; ".join(mudou_jogo[:3]))
            tot["id_outro_jogo"] += len(mudou_jogo)
        def gols(l):
            g = 0
            for p in l:
                try: g += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
                except ValueError: pass
            return g
        if gols(ja) != gols(jn):
            linhas.append(f"gols: {gols(ja)} -> {gols(jn)}")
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
    ca = {c["clube"]: c for c in ler(BASE, s, "clubes.csv")}; cn2 = {c["clube"]: c for c in ler(NOVO, s, "clubes.csv")}
    if set(ca) - set(cn2): print(f"  clubes que saíram: {sorted(set(ca) - set(cn2))}")
    if set(cn2) - set(ca): print(f"  clubes novos: {sorted(set(cn2) - set(ca))}")
    mud = [f"{k}: {ca[k]} -> {cn2[k]}" for k in set(ca) & set(cn2) if ca[k] != cn2[k]]
    if mud: print(f"  clubes.csv mudou em {len(mud)}: " + " || ".join(mud[:4]))
    for arq in ("fases.csv", "tabelas_publicadas.csv", "gols.csv", "artilheiros.csv", "conferencia.csv", "cartoes.csv"):
        xa = ler(BASE, s, arq); xn = ler(NOVO, s, arq)
        if xa != xn:
            sa_ = collections.Counter(tuple(sorted(r.items())) for r in xa); sn_ = collections.Counter(tuple(sorted(r.items())) for r in xn)
            print(f"  {arq}: {len(xa)} -> {len(xn)} linhas; saíram {sum((sa_-sn_).values())}, entraram {sum((sn_-sa_).values())}")
    print(f"  partida_id com outro jogo: {len(ids_outro)} {ids_outro[:6]}; novos: {len(ids_novos)} {ids_novos[:8]}; sumidos: {len(ids_sumidos)} {ids_sumidos[:8]}")
    print(f"  TOTAIS {s}: {dict(tot)}")
