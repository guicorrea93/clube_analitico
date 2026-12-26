"""Regressão BR7 (RC6, 26/12): pacote da revisão de 23/12 (cbd8bd23) x pacote atual (disco = HEAD).

Uso: python revisao/RC6/BR7/regressao.py > revisao/RC6/BR7/regressao_saida.txt
Só leitura.
"""
import csv, io, subprocess, sys
from collections import Counter, defaultdict

BASE = "cbd8bd23"
SLUGS = ["bra-df-1", "bra-ms-1", "bra-rr-1", "bra-ro-1"]
sys.stdout.reconfigure(encoding="utf-8")


def antigo(slug, arq):
    try:
        t = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}"],
                           capture_output=True, check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))


def atual(slug, arq):
    with open(f"data/coleta/{slug}/pacote/{arq}", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def por_temp(rows, k="temporada"):
    d = defaultdict(list)
    for r in rows:
        d[r[k]].append(r)
    return d


def chave_jogo(r):
    return (r["temporada"], r["data"], r["mandante"], r["visitante"], r["gols_mandante"], r["gols_visitante"],
            r["penaltis_mandante"], r["penaltis_visitante"], r["resultado_especial"], r["fase"])


def resumo_ed(ed, cf, pt):
    out = {}
    for t, e in ((r["temporada"], r) for r in ed):
        c = sorted(cf.get(t, []), key=lambda r: int(r["posicao"]) if r["posicao"].isdigit() else 999)
        p = pt.get(t, [])
        gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in p)
        out[t] = dict(
            campeao=e["campeao"], vice=e["vice"], co=e.get("co_campeao", ""),
            terceiro=next((x["clube"] for x in c if x["posicao"] == "3"), ""),
            jogos=len(p), gols=gols, ncf=len(c),
            sem_data=sum(1 for x in p if not x["data"]),
            fora=sum(1 for x in p if x["data"] and not (int(e["ano_inicio"]) <= int(x["data"][:4]) <= int(e["ano_fim"]) + 1)),
            rebaix=",".join(sorted(x["clube"] for x in c if "rebaix" in x["situacao"])),
            ajuste=",".join(f"{x['clube']}{x['ajuste_pontos']}" for x in c if x["ajuste_pontos"] not in ("", "0")),
            ordem=[x["clube"] for x in c],
            pontos=[(x["clube"], x["pontos"]) for x in c],
            ano_fim=e["ano_fim"], obs=e["observacao"], oficial=e.get("oficial", ""),
        )
    return out


for slug in SLUGS:
    print("=" * 100)
    print(slug)
    A = {a: antigo(slug, a) for a in ("edicoes.csv", "classificacao_final.csv", "partidas.csv", "gols.csv",
                                       "artilheiros.csv", "clubes.csv", "tabelas_publicadas.csv", "fases.csv")}
    B = {a: atual(slug, a) for a in A}
    ra = resumo_ed(A["edicoes.csv"], por_temp(A["classificacao_final.csv"]), por_temp(A["partidas.csv"]))
    rb = resumo_ed(B["edicoes.csv"], por_temp(B["classificacao_final.csv"]), por_temp(B["partidas.csv"]))
    print(f"edições {len(ra)} -> {len(rb)}; jogos {len(A['partidas.csv'])} -> {len(B['partidas.csv'])}; "
          f"gols.csv {len(A['gols.csv'])} -> {len(B['gols.csv'])}; artilheiros {len(A['artilheiros.csv'])} -> "
          f"{len(B['artilheiros.csv'])}; tabelas_publicadas {len(A['tabelas_publicadas.csv'])} -> "
          f"{len(B['tabelas_publicadas.csv'])}; clubes {len(A['clubes.csv'])} -> {len(B['clubes.csv'])}")
    for t in sorted(set(ra) | set(rb)):
        a, b = ra.get(t), rb.get(t)
        if a is None or b is None:
            print(f"  {t}: edição {'nova' if a is None else 'sumiu'}")
            continue
        dif = []
        for k in ("campeao", "vice", "co", "terceiro", "jogos", "gols", "ncf", "sem_data", "fora", "rebaix", "ajuste",
                  "ano_fim", "oficial"):
            if a[k] != b[k]:
                dif.append(f"{k}: {a[k]!r} -> {b[k]!r}")
        if a["ordem"] != b["ordem"] and not any(d.startswith("ncf") for d in dif):
            dif.append("ordem da classificação mudou: " + "; ".join(
                f"{i+1}º {x}->{y}" for i, (x, y) in enumerate(zip(a["ordem"], b["ordem"])) if x != y))
        if a["pontos"] != b["pontos"] and a["ordem"] == b["ordem"]:
            dif.append("pontos mudaram: " + "; ".join(f"{x[0]} {x[1]}->{y[1]}" for x, y in zip(a["pontos"], b["pontos"]) if x != y))
        if a["obs"] != b["obs"]:
            dif.append(f"obs: {a['obs'][:200]!r} -> {b['obs'][:300]!r}")
        if dif:
            print(f"  {t}: " + " | ".join(dif))
    # jogos entraram / saíram
    ka = Counter(chave_jogo(r) for r in A["partidas.csv"])
    kb = Counter(chave_jogo(r) for r in B["partidas.csv"])
    sai = ka - kb
    ent = kb - ka
    # emparelhar por (temporada, mandante, visitante) para mostrar mudanças
    print(f"  chaves de jogo que saíram: {sum(sai.values())}; entraram: {sum(ent.values())}")
    conf_a = defaultdict(list)
    for k in sai.elements():
        conf_a[(k[0], k[2], k[3])].append(k)
    usados = set()
    for k in sorted(ent.elements()):
        par = conf_a.get((k[0], k[2], k[3]))
        if par:
            o = par.pop(0)
            difs = [n for n, x, y in zip(("data", "gm", "gv", "pm", "pv", "esp", "fase"),
                                         (o[1], o[4], o[5], o[6], o[7], o[8], o[9]),
                                         (k[1], k[4], k[5], k[6], k[7], k[8], k[9])) if x != y]
            print(f"    MUDOU {k[0]} {k[2]} x {k[3]}: {o[1]} {o[4]}-{o[5]} ({o[6]}-{o[7]}) {o[8]} [{o[9]}] -> "
                  f"{k[1]} {k[4]}-{k[5]} ({k[6]}-{k[7]}) {k[8]} [{k[9]}]  ({','.join(difs)})")
        else:
            print(f"    ENTROU {k[0]} {k[1]} {k[2]} {k[4]}-{k[5]} {k[3]} pen {k[6]}-{k[7]} esp={k[8]} [{k[9]}]")
    for lst in conf_a.values():
        for o in lst:
            print(f"    SAIU {o[0]} {o[1]} {o[2]} {o[4]}-{o[5]} {o[3]} pen {o[6]}-{o[7]} esp={o[8]} [{o[9]}]")
    # clubes novos/sumidos
    ca = {r["clube"] for r in A["clubes.csv"]}
    cb = {r["clube"] for r in B["clubes.csv"]}
    print(f"  clubes novos: {sorted(cb - ca)}; sumidos: {sorted(ca - cb)}")
    # artilheiros
    aa = {(r["temporada"], r["jogador"], r["clube"], r["gols"]) for r in A["artilheiros.csv"]}
    ab = {(r["temporada"], r["jogador"], r["clube"], r["gols"]) for r in B["artilheiros.csv"]}
    print(f"  artilheiros saíram: {sorted(aa - ab)}")
    print(f"  artilheiros entraram: {sorted(ab - aa)}")
    # gols por tipo
    print(f"  tipos de gol: {Counter(r['tipo'] for r in A['gols.csv'])} -> {Counter(r['tipo'] for r in B['gols.csv'])}")
    # varreduras simples no pacote atual
    P = B["partidas.csv"]
    contra = [r for r in P if r["mandante"] == r["visitante"]]
    rep = Counter((r["data"], frozenset((r["mandante"], r["visitante"]))) for r in P if r["data"])
    rep = {k: v for k, v in rep.items() if v > 1}
    dia = Counter()
    for r in P:
        if r["data"]:
            dia[(r["data"], r["mandante"])] += 1
            dia[(r["data"], r["visitante"])] += 1
    dois = sorted(k for k, v in dia.items() if v > 1)
    PA = A["partidas.csv"]
    dia_a = Counter()
    for r in PA:
        if r["data"]:
            dia_a[(r["data"], r["mandante"])] += 1
            dia_a[(r["data"], r["visitante"])] += 1
    dois_a = {k for k, v in dia_a.items() if v > 1}
    print(f"  varredura: clube x ele mesmo {len(contra)}; jogo repetido mesmo dia {len(rep)} {list(rep)[:5]}; "
          f"clube 2 jogos no dia {len(dois)} (antes {len(dois_a)}); NOVOS: {[k for k in dois if k not in dois_a]}")
    ed = {r["temporada"]: r for r in B["edicoes.csv"]}
    vsc = [t for t, r in ed.items() if r["vice"] and not r["campeao"]]
    a0 = [r["id"] for r in P if r["data"].startswith("0000")]
    nomes = sorted({n for r in P for n in (r["mandante"], r["visitante"]) if n.strip().isdigit() or "�" in n})
    gq = sorted({r["jogador"] for r in B["gols.csv"] if "�" in r["jogador"] or "?" in r["jogador"] or "/OG" in r["jogador"]
                 or r["jogador"].endswith(" -")})
    print(f"  vice sem campeão: {vsc}; ano 0000: {a0}; nomes ruins: {nomes}; autores suspeitos: {gq}")
