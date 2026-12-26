"""BR9 (RC6, 26/12): regressão dos 14 estaduais antigos, pacote de cbd8bd23 x pacote atual (HEAD).

Só leitura: lê os CSV com `git show`. Uso: python revisao/RC6/BR9/regressao.py [slug ...]
Saída: revisao/RC6/BR9/regressao_<slug>.txt e um resumo em regressao_resumo.txt.
"""
import csv, io, subprocess, sys, collections, os

BASE = "cbd8bd23"
SLUGS = ["bra-sp-1", "bra-rj-1", "bra-mg-1", "bra-rs-1", "bra-pr-1", "bra-sc-1", "bra-ba-1",
         "bra-pe-1", "bra-ce-1", "bra-go-1", "bra-pa-1", "bra-am-1", "bra-al-1", "bra-mt-1"]
OUT = os.path.dirname(os.path.abspath(__file__))


def ler(rev, slug, arq):
    if rev == "HEAD":
        p = f"data/coleta/{slug}/pacote/{arq}.csv"
        with open(p, encoding="utf-8") as f:
            return list(csv.DictReader(f))
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}.csv"],
                       capture_output=True)
    if r.returncode:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def chave_jogo(p):
    return (p["temporada"], p["mandante"], p["visitante"])


def tup(p):
    return (p["temporada"], p["fase"], p.get("grupo", ""), p["data"], p["mandante"], p["visitante"],
            p["gols_mandante"], p["gols_visitante"], p["penaltis_mandante"], p["penaltis_visitante"],
            p["resultado_especial"])


def fmt(t):
    s = f"{t[0]} [{t[1]}{('/' + t[2]) if t[2] else ''}] {t[3] or 'sem-data'} {t[4]} {t[6]}-{t[7]} {t[5]}"
    if t[8] or t[9]:
        s += f" (pen {t[8]}-{t[9]})"
    if t[10]:
        s += f" {{{t[10]}}}"
    return s


def comparar(slug):
    L = []
    w = L.append
    e0 = {r["temporada"]: r for r in ler(BASE, slug, "edicoes")}
    e1 = {r["temporada"]: r for r in ler("HEAD", slug, "edicoes")}
    w(f"### {slug}: edições {len(e0)} -> {len(e1)}")
    for t in sorted(set(e0) | set(e1)):
        a, b = e0.get(t), e1.get(t)
        if not a or not b:
            w(f"  EDIÇÃO {'nova' if b else 'sumiu'}: {t}")
            continue
        for c in ("campeao", "vice", "co_campeao", "oficial", "num_clubes", "formato"):
            if a.get(c, "") != b.get(c, ""):
                w(f"  ED {t} {c}: {a.get(c,'')!r} -> {b.get(c,'')!r}")
        if a.get("observacao", "") != b.get("observacao", ""):
            w(f"  ED {t} observacao: {a.get('observacao','')[:300]!r} -> {b.get('observacao','')[:300]!r}")
    # classificação
    c0 = collections.defaultdict(dict)
    c1 = collections.defaultdict(dict)
    for r in ler(BASE, slug, "classificacao_final"):
        c0[r["temporada"]][r["clube"]] = r
    for r in ler("HEAD", slug, "classificacao_final"):
        c1[r["temporada"]][r["clube"]] = r
    pod = collections.Counter(); reb = []; aj = []; pos = 0
    for t in sorted(set(c0) | set(c1)):
        a, b = c0.get(t, {}), c1.get(t, {})
        for k in ("1", "2", "3"):
            xa = [cl for cl, r in a.items() if r["posicao"] == k]
            xb = [cl for cl, r in b.items() if r["posicao"] == k]
            if sorted(xa) != sorted(xb):
                w(f"  CL {t} {k}º: {xa} -> {xb}")
                pod[k] += 1
        sa = {cl: r["situacao"] for cl, r in a.items() if r["situacao"]}
        sb = {cl: r["situacao"] for cl, r in b.items() if r["situacao"]}
        if sa != sb:
            for cl in sorted(set(sa) | set(sb)):
                if sa.get(cl) != sb.get(cl):
                    w(f"  SIT {t} {cl}: {sa.get(cl,'')!r} -> {sb.get(cl,'')!r} (pos {b.get(cl,{}).get('posicao','-')}; obs {b.get(cl,{}).get('observacao','')[:200]!r})")
                    if "rebaix" in (sa.get(cl, "") + sb.get(cl, "")):
                        reb.append((t, cl, sa.get(cl, ""), sb.get(cl, "")))
        for cl in sorted(set(a) | set(b)):
            ra, rb = a.get(cl), b.get(cl)
            if ra and rb and ra.get("ajuste_pontos", "0") != rb.get("ajuste_pontos", "0"):
                aj.append((t, cl, ra.get("ajuste_pontos"), rb.get("ajuste_pontos"), rb["pontos"], rb.get("observacao", "")[:250]))
            if ra and rb and ra["posicao"] != rb["posicao"]:
                pos += 1
            if bool(ra) != bool(rb):
                w(f"  CL {t} clube {'entrou' if rb else 'saiu'}: {cl}")
    w(f"  RESUMO classificação: pódio mudou 1º {pod['1']}, 2º {pod['2']}, 3º {pod['3']}; linhas com posição mudada {pos}; situações de rebaixado mudadas {len(reb)}; ajustes mudados {len(aj)}")
    for x in aj:
        w(f"  AJ {x[0]} {x[1]}: ajuste {x[2]} -> {x[3]} (pontos {x[4]}; obs {x[5]!r})")
    # partidas
    p0 = ler(BASE, slug, "partidas")
    p1 = ler("HEAD", slug, "partidas")
    w(f"  JOGOS: {len(p0)} -> {len(p1)}")
    m0 = collections.Counter(tup(p) for p in p0)
    m1 = collections.Counter(tup(p) for p in p1)
    sai = list((m0 - m1).elements())
    ent = list((m1 - m0).elements())
    obs1 = {}
    for p in p1:
        obs1.setdefault(tup(p), p.get("observacao", ""))
    # pareia por (temporada, mandante, visitante) ou invertido
    usados = set()
    pares = []
    for i, s in enumerate(sai):
        melhor = None
        for j, e in enumerate(ent):
            if j in usados:
                continue
            if s[0] == e[0] and ((s[4], s[5]) == (e[4], e[5]) or (s[4], s[5]) == (e[5], e[4])):
                # preferir mesmo placar, depois mesma data
                sc = (0 if (s[6], s[7]) == (e[6], e[7]) or (s[6], s[7]) == (e[7], e[6]) else 1,
                      0 if s[3] == e[3] else 1)
                if melhor is None or sc < melhor[0]:
                    melhor = (sc, j)
        if melhor:
            usados.add(melhor[1])
            pares.append((s, ent[melhor[1]]))
        else:
            pares.append((s, None))
    tipos = collections.Counter()
    for s, e in pares:
        if e is None:
            w(f"  JOGO SAIU: {fmt(s)}")
            tipos["saiu"] += 1
            continue
        d = []
        if s[1] != e[1] or s[2] != e[2]: d.append("fase")
        if s[3] != e[3]: d.append("data")
        if (s[4], s[5]) != (e[4], e[5]): d.append("mando")
        if s[6:8] != e[6:8]: d.append("placar")
        if s[8:10] != e[8:10]: d.append("pen")
        if s[10] != e[10]: d.append("especial")
        tipos["+".join(d)] += 1
        w(f"  JOGO MUDOU ({'+'.join(d)}): {fmt(s)}  =>  {fmt(e)}  | obs {obs1.get(e,'')[:160]!r}")
    for j, e in enumerate(ent):
        if j not in usados:
            w(f"  JOGO ENTROU: {fmt(e)} | obs {obs1.get(e,'')[:200]!r}")
            tipos["entrou"] += 1
    w(f"  RESUMO jogos: {dict(tipos)}")
    # clubes
    k0 = {r["clube"] for r in ler(BASE, slug, "clubes")}
    k1 = {r["clube"] for r in ler("HEAD", slug, "clubes")}
    if k0 != k1:
        w(f"  CLUBES novos: {sorted(k1 - k0)}; sumidos: {sorted(k0 - k1)}")
    # varreduras no atual
    dia = collections.defaultdict(list)
    for p in p1:
        if p["mandante"] == p["visitante"]:
            w(f"  VARR clube contra ele mesmo: {fmt(tup(p))}")
        if p["data"]:
            for cl in (p["mandante"], p["visitante"]):
                dia[(cl, p["data"])].append(p)
    dia0 = collections.defaultdict(list)
    for p in p0:
        if p["data"]:
            for cl in (p["mandante"], p["visitante"]):
                dia0[(cl, p["data"])].append(p)
    novos2 = 0
    for k, v in sorted(dia.items()):
        if len(v) > 1 and len(dia0.get(k, [])) < len(v):
            novos2 += 1
            w(f"  VARR clube 2 jogos no dia NOVO: {k[0]} {k[1]}: " + " ; ".join(fmt(tup(p)) for p in v))
    rep = collections.Counter((p["temporada"], p["data"], frozenset((p["mandante"], p["visitante"]))) for p in p1 if p["data"])
    rep0 = collections.Counter((p["temporada"], p["data"], frozenset((p["mandante"], p["visitante"]))) for p in p0 if p["data"])
    for k, n in rep.items():
        if n > 1 and rep0.get(k, 0) < n:
            w(f"  VARR par repetido no dia NOVO: {k[0]} {k[1]} {sorted(k[2])} x{n}")
    tot2 = sum(1 for v in dia.values() if len(v) > 1)
    tot2_0 = sum(1 for v in dia0.values() if len(v) > 1)
    w(f"  RESUMO varredura: clube-dia com 2+ jogos {tot2_0} -> {tot2} (novos {novos2})")
    vaz0 = sum(1 for p in p0 if not p["data"]); vaz1 = sum(1 for p in p1 if not p["data"])
    w(f"  RESUMO datas vazias: {vaz0} -> {vaz1}")
    return L


if __name__ == "__main__":
    slugs = sys.argv[1:] or SLUGS
    resumo = []
    for s in slugs:
        L = comparar(s)
        with open(os.path.join(OUT, f"regressao_{s}.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(L) + "\n")
        resumo += [L[0]] + [x for x in L if "RESUMO" in x or x.startswith("  ED ") and (" campeao:" in x or " vice:" in x)]
        print(s, "ok", len(L))
    with open(os.path.join(OUT, "regressao_resumo.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(resumo) + "\n")
