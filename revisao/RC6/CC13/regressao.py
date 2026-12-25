"""Regressão CC13 (RC6, 25/12/2026): pacote da 1ª revisão (78959d9d) x pacote atual, nas 10 ligas pequenas.
Uso: python revisao/RC6/CC13/regressao.py > revisao/RC6/CC13/regressao_saida.txt
"""
import csv
import io
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
BASE = "78959d9d"
LIGAS = ["aru-1", "sxm-1", "smn-1", "tca-1", "vir-1", "bah-1", "vgb-1", "aia-1", "msr-1", "bon-1"]
sys.stdout.reconfigure(encoding="utf-8")


def ler_atual(slug, arq):
    p = RAIZ / "data/coleta" / slug / "pacote" / f"{arq}.csv"
    if not p.exists():
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ler_base(slug, arq):
    r = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}.csv"], cwd=RAIZ,
                       capture_output=True)
    if r.returncode:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def gols(p):
    try:
        return int(p["gols_mandante"]) + int(p["gols_visitante"])
    except ValueError:
        return 0


def resumo(ed, pa, cl):
    out = {}
    jog = defaultdict(list)
    for p in pa:
        jog[p["temporada"]].append(p)
    clas = defaultdict(list)
    for c in cl:
        clas[c["temporada"]].append(c)
    for e in ed:
        t = e["temporada"]
        js = jog.get(t, [])
        rb = sorted(c["clube"] for c in clas.get(t, []) if "rebaix" in (c["situacao"] or ""))
        out[t] = dict(campeao=e["campeao"], vice=e["vice"], ano=(e["ano_inicio"], e["ano_fim"]),
                      jogos=len(js), gols=sum(gols(p) for p in js), nclas=len(clas.get(t, [])),
                      sem_data=sum(1 for p in js if not p["data"]), rebaixados=rb,
                      fora=sum(1 for p in js if p["data"] and not (str(int(e["ano_inicio"]) ) <= p["data"][:4] <= str(int(e["ano_fim"]) + 0))),
                      num_clubes=e["num_clubes"], formato=e["formato"], pv=e.get("pontos_vitoria", ""))
    return out


def varreduras(slug, ed, pa, clubes):
    msgs = []
    vistos = Counter()
    dia = Counter()
    for p in pa:
        if p["mandante"] == p["visitante"]:
            msgs.append(f"  clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']}")
        if p["data"]:
            k = (p["temporada"], p["data"], frozenset((p["mandante"], p["visitante"])))
            vistos[k] += 1
            dia[(p["data"], p["mandante"])] += 1
            dia[(p["data"], p["visitante"])] += 1
    for k, n in vistos.items():
        if n > 1:
            msgs.append(f"  jogo repetido: {k[0]} {k[1]} {sorted(k[2])} x{n}")
    for k, n in dia.items():
        if n > 1:
            msgs.append(f"  clube com {n} jogos no mesmo dia: {k[0]} {k[1]}")
    for e in ed:
        if e["vice"] and not e["campeao"]:
            msgs.append(f"  vice sem campeão (D-31): {e['temporada']} {e['vice']}")
        if "0000" in (e["ano_inicio"], e["ano_fim"]):
            msgs.append(f"  ano 0000: {e['temporada']}")
    for c in clubes:
        n = c["clube"]
        if n.strip().isdigit() or "�" in n or "Ã" in n:
            msgs.append(f"  nome estranho: {n!r}")
    return msgs


for slug in LIGAS:
    print(f"\n======== {slug}")
    eb, ea = ler_base(slug, "edicoes"), ler_atual(slug, "edicoes")
    pb, pa = ler_base(slug, "partidas"), ler_atual(slug, "partidas")
    cb, ca = ler_base(slug, "classificacao_final"), ler_atual(slug, "classificacao_final")
    kb, ka = ler_base(slug, "clubes"), ler_atual(slug, "clubes")
    arb, ara = ler_base(slug, "artilheiros"), ler_atual(slug, "artilheiros")
    gb, ga = ler_base(slug, "gols"), ler_atual(slug, "gols")
    print(f"edições {len(eb)} -> {len(ea)}; jogos {len(pb)} -> {len(pa)}; classificação {len(cb)} -> {len(ca)}; "
          f"clubes {len(kb)} -> {len(ka)}; artilheiros {len(arb)} -> {len(ara)}; gols(autor) {len(gb)} -> {len(ga)}")
    rb_b = sum(1 for c in cb if "rebaix" in (c["situacao"] or ""))
    rb_a = sum(1 for c in ca if "rebaix" in (c["situacao"] or ""))
    print(f"rebaixados {rb_b} -> {rb_a}")
    nb = {k["clube"] for k in kb}
    na = {k["clube"] for k in ka}
    if nb - na:
        print("clubes sumidos:", sorted(nb - na))
    if na - nb:
        print("clubes novos:", sorted(na - nb))
    # nomes_fonte/cidade mudados
    kbd = {k["clube"]: k for k in kb}
    for k in ka:
        o = kbd.get(k["clube"])
        if o and (o["cidade"], o["regiao"], o["nomes_fonte"]) != (k["cidade"], k["regiao"], k["nomes_fonte"]):
            print(f"clube mudou: {k['clube']}: cidade {o['cidade']!r}->{k['cidade']!r}; regiao {o['regiao']!r}->"
                  f"{k['regiao']!r}; nomes_fonte +{sorted(set(k['nomes_fonte'].split(';'))-set(o['nomes_fonte'].split(';')))}"
                  f" -{sorted(set(o['nomes_fonte'].split(';'))-set(k['nomes_fonte'].split(';')))}")
    rb_, ra_ = resumo(eb, pb, cb), resumo(ea, pa, ca)
    for t in sorted(set(rb_) | set(ra_)):
        b, a = rb_.get(t), ra_.get(t)
        if b is None or a is None:
            print(f"  {t}: edição {'nova' if b is None else 'sumiu'}")
            continue
        dif = []
        for c in ["campeao", "vice", "ano", "jogos", "gols", "nclas", "sem_data", "fora", "rebaixados", "num_clubes", "pv"]:
            if b[c] != a[c]:
                dif.append(f"{c}: {b[c]} -> {a[c]}")
        if b["formato"] != a["formato"]:
            dif.append(f"formato: {b['formato']!r} -> {a['formato']!r}")
        if dif:
            print(f"  {t}: " + "; ".join(dif))
    # jogos: chave temporada+data+clubes
    def chaves(ps):
        return Counter((p["temporada"], p["data"], p["mandante"], p["visitante"], p["gols_mandante"],
                        p["gols_visitante"], p["resultado_especial"]) for p in ps)
    ren = {}
    for o in nb - na:
        for n in na - nb:
            if n.startswith(o + " (") or n.replace(" (Aruba)", "") == o:
                ren[o] = n
    def norm(ps):
        out = []
        for p in ps:
            q = dict(p)
            q["mandante"] = ren.get(q["mandante"], q["mandante"])
            q["visitante"] = ren.get(q["visitante"], q["visitante"])
            out.append(q)
        return out
    kb2, ka2 = chaves(norm(pb)), chaves(pa)
    sai = kb2 - ka2
    ent = ka2 - kb2
    if sai or ent:
        print(f"jogos que saíram ({sum(sai.values())}) / entraram ({sum(ent.values())}) (renomes: {ren}):")
        for k in sorted(sai):
            print("   -", k)
        for k in sorted(ent):
            print("   +", k)
    # classificação: linhas mudadas
    def ck(cs):
        return {(c["temporada"], ren.get(c["clube"], c["clube"])): c for c in cs}
    cbm, cam = ck(cb), ck(ca)
    for k in sorted(set(cbm) | set(cam)):
        b, a = cbm.get(k), cam.get(k)
        if b is None:
            print(f"   classif + {k}: pos {a['posicao']} sit {a['situacao']!r} obs {a['observacao'][:120]!r}")
        elif a is None:
            print(f"   classif - {k}: pos {b['posicao']} sit {b['situacao']!r}")
        else:
            cols = ["posicao", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos",
                    "ajuste_pontos", "situacao"]
            d = [f"{c} {b[c]!r}->{a[c]!r}" for c in cols if b[c] != a[c]]
            if d:
                print(f"   classif ~ {k}: " + ", ".join(d))
    # artilheiros
    sa = {tuple(r.values()) for r in arb} - {tuple(r.values()) for r in ara}
    for r in sorted(sa):
        print("   artilheiro saiu:", r[:4])
    for r in sorted({tuple(r.values()) for r in ara} - {tuple(r.values()) for r in arb}):
        print("   artilheiro entrou:", r[:4])
    v = varreduras(slug, ea, pa, ka)
    print("varreduras:" + (" nada" if not v else ""))
    for m in v:
        print(m)
