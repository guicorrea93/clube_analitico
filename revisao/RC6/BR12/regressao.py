# Regressão BR12 (29/12/2026): pacote do commit atual x dfd9b513, para bra-rn-1, bra-pb-1, bra-ma-1.
# Só leitura (git show). Uso: python revisao/RC6/BR12/regressao.py > revisao/RC6/BR12/regressao.txt
import csv, io, subprocess, sys, collections, datetime, re
sys.stdout.reconfigure(encoding="utf-8")
BASE = "dfd9b513"
SLUGS = ["bra-rn-1", "bra-pb-1", "bra-ma-1"]


def show(commit, path):
    r = subprocess.run(["git", "show", f"{commit}:{path}"], capture_output=True)
    if r.returncode:
        return None
    return r.stdout.decode("utf-8")


def rows(commit, slug, arq):
    t = show(commit, f"data/coleta/{slug}/pacote/{arq}.csv")
    return list(csv.DictReader(io.StringIO(t))) if t else []


def atual(slug):
    return subprocess.run(["git", "log", "-1", "--format=%h", "origin/main", "--", f"data/coleta/{slug}/pacote"],
                          capture_output=True, text=True).stdout.strip()


def chave(p):
    return (p["temporada"], p["data"], p["mandante"], p["visitante"])


for slug in SLUGS:
    c = atual(slug)
    print(f"\n######## {slug}  atual={c}  base={BASE}")
    ea = {r["temporada"]: r for r in rows(c, slug, "edicoes")}
    eb = {r["temporada"]: r for r in rows(BASE, slug, "edicoes")}
    pa, pb = rows(c, slug, "partidas"), rows(BASE, slug, "partidas")
    ca, cb = rows(c, slug, "classificacao_final"), rows(BASE, slug, "classificacao_final")
    print("edicoes", len(eb), "->", len(ea), "| partidas", len(pb), "->", len(pa))
    # edições
    print("== edicoes: campos que mudaram")
    for t in sorted(set(ea) | set(eb)):
        a, b = ea.get(t), eb.get(t)
        if a is None or b is None:
            print(" ", t, "SÓ", "atual" if a else "base")
            continue
        for k in a:
            if a.get(k) != b.get(k):
                if k in ("observacao", "fontes"):
                    print(f"  {t} {k}: [{b.get(k)[:150]}] -> [{a.get(k)[:150]}]")
                else:
                    print(f"  {t} {k}: {b.get(k)!r} -> {a.get(k)!r}")
    # ano_fim x último jogo
    print("== ano_fim x ano do último jogo (atual)")
    ult = collections.defaultdict(str)
    pri = collections.defaultdict(lambda: "9999")
    for p in pa:
        if p["data"]:
            ult[p["temporada"]] = max(ult[p["temporada"]], p["data"])
            pri[p["temporada"]] = min(pri[p["temporada"]], p["data"])
    for t, e in sorted(ea.items()):
        u = ult.get(t, "")
        if u and u[:4] != e["ano_fim"]:
            print(f"  {t}: ano_fim {e['ano_fim']} último jogo {u}")
        if pri.get(t, "9999") != "9999" and pri[t][:4] != e["ano_inicio"]:
            print(f"  {t}: ano_inicio {e['ano_inicio']} 1º jogo {pri[t]}")
    # classificação: pódio, rebaixados, ajustes
    def pod(cl):
        d = collections.defaultdict(dict)
        for r in cl:
            d[r["temporada"]][r["clube"]] = r
        return d
    da, db = pod(ca), pod(cb)
    print("== classificacao_final: posições/situação/ajuste/pontos mudados")
    for t in sorted(set(da) | set(db)):
        A, B = da.get(t, {}), db.get(t, {})
        for cl in sorted(set(A) | set(B)):
            a, b = A.get(cl), B.get(cl)
            if a is None or b is None:
                print(f"  {t} {cl}: {'entrou' if a else 'saiu'} ({(a or b)['posicao']} {(a or b)['situacao']})")
                continue
            dif = [k for k in ("posicao", "jogos", "pontos", "ajuste_pontos", "situacao") if a[k] != b[k]]
            if dif:
                print(f"  {t} {cl}: " + "; ".join(f"{k} {b[k]}->{a[k]}" for k in dif)
                      + ("" if a["observacao"] == b["observacao"] else f" | obs: {a['observacao'][:120]}"))
            elif a["observacao"] != b["observacao"]:
                print(f"  {t} {cl}: obs [{b['observacao'][:90]}] -> [{a['observacao'][:120]}]")
    # partidas
    print("== partidas por edição (n jogos, gols, sem data) base -> atual")
    def resumo(ps):
        d = collections.defaultdict(lambda: [0, 0, 0])
        for p in ps:
            x = d[p["temporada"]]
            x[0] += 1
            try:
                x[1] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
            except ValueError:
                pass
            x[2] += 0 if p["data"] else 1
        return d
    ra, rb = resumo(pa), resumo(pb)
    for t in sorted(set(ra) | set(rb)):
        if ra.get(t) != rb.get(t):
            print(f"  {t}: {rb.get(t)} -> {ra.get(t)}")
    print("== partidas: entraram/saíram/mudaram (por temporada+data+clubes; pareia por temporada+clubes)")
    ka = collections.defaultdict(list)
    kb = collections.defaultdict(list)
    for p in pa:
        ka[chave(p)].append(p)
    for p in pb:
        kb[chave(p)].append(p)
    so_a = [p for k, v in ka.items() for p in v[len(kb.get(k, [])):]]
    so_b = [p for k, v in kb.items() for p in v[len(ka.get(k, [])):]]
    campos = ("fase", "grupo", "rodada", "gols_mandante", "gols_visitante", "resultado_especial", "fonte_id", "id")
    for k in sorted(set(ka) & set(kb)):
        for a, b in zip(ka[k], kb[k]):
            dif = [f"{f} {b[f]!r}->{a[f]!r}" for f in campos if a[f] != b[f]]
            if dif:
                print(f"  MUDOU {k}: " + "; ".join(dif))
    # tentar parear só pela data mudada
    def k2(p):
        return (p["temporada"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"])
    rest_b = list(so_b)
    for a in sorted(so_a, key=lambda p: (p["temporada"], p["data"])):
        m = next((b for b in rest_b if k2(b) == k2(a)), None)
        if m:
            rest_b.remove(m)
            print(f"  DATA {a['temporada']} {a['mandante']} {a['gols_mandante']}-{a['gols_visitante']} {a['visitante']}: {m['data']!r}->{a['data']!r} fase {m['fase']!r}->{a['fase']!r} obs: {a['observacao'][:100]}")
        else:
            print(f"  ENTROU {a['temporada']} {a['data']} {a['mandante']} {a['gols_mandante']}-{a['gols_visitante']} {a['visitante']} [{a['resultado_especial']}] {a['fase']} id={a['id']} obs: {a['observacao'][:100]}")
    for b in sorted(rest_b, key=lambda p: (p["temporada"], p["data"])):
        print(f"  SAIU {b['temporada']} {b['data']} {b['mandante']} {b['gols_mandante']}-{b['gols_visitante']} {b['visitante']} [{b['resultado_especial']}] {b['fase']} id={b['id']}")
    # partida_id que mudou de jogo
    ia = {p["id"]: chave(p)[0:1] + chave(p)[2:] for p in pa}
    ib = {p["id"]: chave(p)[0:1] + chave(p)[2:] for p in pb}
    troc = [i for i in ia if i in ib and ia[i] != ib[i]]
    print(f"== partida_id com outro jogo (temporada+clubes): {len(troc)}", troc[:15])
    # varreduras simples no atual
    print("== varreduras (atual)")
    dia = collections.defaultdict(list)
    for p in pa:
        if p["mandante"] == p["visitante"]:
            print("  clube x ele mesmo", p["id"])
        if p["data"]:
            dia[(p["data"], p["mandante"])].append(p["id"])
            dia[(p["data"], p["visitante"])].append(p["id"])
    diab = collections.defaultdict(list)
    for p in pb:
        if p["data"]:
            diab[(p["data"], p["mandante"])].append(p["id"])
            diab[(p["data"], p["visitante"])].append(p["id"])
    dois_a = {k for k, v in dia.items() if len(v) > 1}
    dois_b = {k for k, v in diab.items() if len(v) > 1}
    print(f"  clube com 2 jogos no dia: base {len(dois_b)} atual {len(dois_a)}; novos: {sorted(dois_a - dois_b)}; saíram: {sorted(dois_b - dois_a)}")
    rep = collections.Counter((p["data"], p["mandante"], p["visitante"]) for p in pa if p["data"])
    print("  jogo repetido (dia, mesmos clubes):", [k for k, v in rep.items() if v > 1])
    for t, e in ea.items():
        if e["vice"] and not e["campeao"]:
            print("  vice sem campeão", t)
        if e["ano_inicio"] == "0000":
            print("  ano 0000", t)
    for r in rows(c, slug, "clubes"):
        if re.fullmatch(r"\d+", r["clube"]) or "�" in r["clube"] or "Ã" in r["clube"]:
            print("  nome estranho", r["clube"])
    cla = {r["clube"] for r in rows(c, slug, "clubes")}
    clb = {r["clube"] for r in rows(BASE, slug, "clubes")}
    print("  clubes novos:", sorted(cla - clb), "sumidos:", sorted(clb - cla))
    # artilheiros
    aa = {(r["temporada"], r["jogador"], r["clube"], r["gols"]) for r in rows(c, slug, "artilheiros")}
    ab = {(r["temporada"], r["jogador"], r["clube"], r["gols"]) for r in rows(BASE, slug, "artilheiros")}
    print("== artilheiros saíram:", sorted(ab - aa))
    print("== artilheiros entraram:", sorted(aa - ab))
    ga, gb = rows(c, slug, "gols"), rows(BASE, slug, "gols")
    print("== gols", len(gb), "->", len(ga))
    ja = show(c, f"data/coleta/{slug}/pacote/competicao.json")
    jb = show(BASE, f"data/coleta/{slug}/pacote/competicao.json")
    if ja != jb:
        print("== competicao.json mudou")
