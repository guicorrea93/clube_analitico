"""Regressão BR21: pacote do fa589a5a9 x 6121ddd97 (o que está no site), 18 ligas."""
import csv, io, subprocess, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
LIGAS = ("bra-sc-1 bra-sp-1 bra-pa-1 bra-al-1 bra-am-1 bra-ba-1 bra-go-1 bra-mg-1 bra-pe-1 bra-pr-1 bra-rs-1 bra-rj-1 "
         "bra-ce-1 bra-mt-1 bra-sp-2 bra-serie-c bra-serie-d bra-copa-do-brasil").split()
if len(sys.argv) > 1: LIGAS = sys.argv[1:]
ATUAL = "f0a64d701"
BASES = {"bra-sp-1": "fa589a5a9"}
import os
MODO = os.environ.get("MODO", "site")
BASE = "6121ddd97"
def show(c, slug, arq):
    r = subprocess.run(["git", "show", f"{c}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def dobra(rs):
    c = Counter()
    for r in rs:
        if r["data"] and (r["gols_mandante"] != "" or r["resultado_especial"] in ("awd", "wo", "W.O.")):
            c[(r["temporada"], r["data"], r["mandante"])] += 1; c[(r["temporada"], r["data"], r["visitante"])] += 1
    return {k for k, v in c.items() if v > 1}
for slug in LIGAS:
    BASE = BASES.get(slug, '6121ddd97') if MODO == 'site' else 'fa589a5a9'
    print(f"\n######## {slug} ({ATUAL} x {BASE})")
    # edições
    a, b = show(BASE, slug, "edicoes.csv"), show(ATUAL, slug, "edicoes.csv")
    ea = {r["temporada"]: r for r in a}; eb = {r["temporada"]: r for r in b}
    obs_mud = 0
    for t in sorted(set(ea) | set(eb)):
        ra, rb = ea.get(t), eb.get(t)
        if not ra or not rb: print(f"  EDIÇÃO {t}: {'entrou' if rb else 'saiu'}"); continue
        for k in rb:
            if ra.get(k) != rb.get(k):
                if k == "observacao": obs_mud += 1; continue
                print(f"  ED {t} {k}: {ra.get(k)!r} -> {rb.get(k)!r}"[:300])
    if obs_mud: print(f"  (edições com observação mudada: {obs_mud})")
    # classificação
    a, b = show(BASE, slug, "classificacao_final.csv"), show(ATUAL, slug, "classificacao_final.csv")
    ca = defaultdict(dict); cb = defaultdict(dict)
    for r in a: ca[r["temporada"]][r["clube"]] = r
    for r in b: cb[r["temporada"]][r["clube"]] = r
    n_obs = n_fonte = 0
    for t in sorted(set(ca) | set(cb)):
        xa, xb = ca.get(t, {}), cb.get(t, {})
        if set(xa) != set(xb): print(f"  CF {t} clubes: saíram {sorted(set(xa)-set(xb))} entraram {sorted(set(xb)-set(xa))}")
        mud = []
        for c in xb:
            if c not in xa: continue
            ra, rb = xa[c], xb[c]
            d = [k for k in ("posicao", "situacao", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "ajuste_pontos") if ra[k] != rb[k]]
            if d: mud.append(f"{c}: " + ", ".join(f"{k} {ra[k]}->{rb[k]}" for k in d))
            if ra["observacao"] != rb["observacao"]: n_obs += 1
            if ra["fonte"] != rb["fonte"]: n_fonte += 1
        if mud: print(f"  CF {t}: " + "; ".join(mud)[:900])
        pa = {r["posicao"]: c for c, r in xa.items() if r["posicao"] in ("1", "2", "3")}
        pb = {r["posicao"]: c for c, r in xb.items() if r["posicao"] in ("1", "2", "3")}
        if pa != pb: print(f"  PÓDIO {t}: {sorted(pa.items())} -> {sorted(pb.items())}")
        ra_ = sorted(c for c, r in xa.items() if "rebaix" in r["situacao"]); rb_ = sorted(c for c, r in xb.items() if "rebaix" in r["situacao"])
        if ra_ != rb_: print(f"  REBAIXADOS {t}: {ra_} -> {rb_}")
    if n_obs or n_fonte: print(f"  (classificação: {n_obs} linhas com observação mudada, {n_fonte} com fonte mudada)")
    # partidas
    a, b = show(BASE, slug, "partidas.csv"), show(ATUAL, slug, "partidas.csv")
    print(f"  partidas {len(a)} -> {len(b)}")
    ia = {r["id"]: r for r in a}; ib = {r["id"]: r for r in b}
    ren = Counter(); outros = Counter(); data_mud = []
    for i in sorted(set(ia) & set(ib)):
        ra, rb = ia[i], ib[i]
        dif = [k for k in rb if ra.get(k) != rb.get(k)]
        if not dif: continue
        for lado in ("mandante", "visitante"):
            if ra[lado] != rb[lado]: ren[(ra[lado], rb[lado], ra["temporada"][:4])] += 1
        mudou_jogo = (ra["temporada"] != rb["temporada"]) or (ra["data"] != rb["data"] and ra["data"] and rb["data"]) or \
            ({ra["mandante"], ra["visitante"]} != {rb["mandante"], rb["visitante"]} and ra["mandante"] == rb["mandante"] or False)
        sig = [k for k in dif if k not in ("observacao", "fonte", "fonte_id", "gols_texto", "hora", "estadio", "cidade", "publico", "mandante", "visitante")]
        for k in dif:
            if k not in sig and k not in ("mandante", "visitante"): outros[k] += 1
        if sig:
            print(f"  P {i} [{rb['temporada']} {rb['fase']} | {ra['mandante']} x {ra['visitante']}]: " + "; ".join(f"{k} {ra.get(k)!r}->{rb.get(k)!r}" for k in sig)[:400])
    for (x, y, t), n in sorted(ren.items()): print(f"  NOME {t}: {x!r} -> {y!r} ({n} lados)")
    if outros: print(f"  (campos menores mudados: {dict(outros)})")
    for i in sorted(set(ia) - set(ib)): r = ia[i]; print(f"  ID SAIU {i}: {r['temporada']} {r['data']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']} {r['resultado_especial']}")
    for i in sorted(set(ib) - set(ia)): r = ib[i]; print(f"  ID NOVO {i}: {r['temporada']} {r['data']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']} {r['resultado_especial']}")
    nov = dobra(b) - dobra(a); sai = dobra(a) - dobra(b)
    if nov: print(f"  NOVOS clube 2 jogos no dia ({len(nov)}): {sorted(nov)[:12]}")
    if sai: print(f"  (saíram {len(sai)} casos clube-dia)")
    va = sum(1 for r in a if not r["data"]); vb = sum(1 for r in b if not r["data"])
    if va != vb: print(f"  datas vazias {va} -> {vb}")
    # gols
    a, b = show(BASE, slug, "gols.csv"), show(ATUAL, slug, "gols.csv")
    if a != b:
        ta = Counter(x["partida_id"][:4] for x in a); tb = Counter(x["partida_id"][:4] for x in b)
        dd = {t: tb[t] - ta[t] for t in set(ta) | set(tb) if tb[t] != ta[t]}
        print(f"  gols {len(a)} -> {len(b)} ({len(b)-len(a):+d}); por ano: {dict(sorted(dd.items()))}"[:600])
        if not dd:
            sa_ = Counter(tuple(r.values()) for r in a); sb_ = Counter(tuple(r.values()) for r in b)
            print(f"    mesma contagem; linhas diferentes {sum((sa_-sb_).values())}")
    for arq in ("clubes.csv", "fases.csv", "tabelas_publicadas.csv", "artilheiros.csv"):
        a, b = show(BASE, slug, arq), show(ATUAL, slug, arq)
        if a == b: continue
        sa_ = Counter(tuple(r.values()) for r in a); sb_ = Counter(tuple(r.values()) for r in b)
        print(f"  [{arq}] {len(a)} -> {len(b)}; saíram {sum((sa_-sb_).values())}, entraram {sum((sb_-sa_).values())}")
        for x in list((sa_-sb_))[:6]: print(f"      - {x}"[:240])
        for x in list((sb_-sa_))[:6]: print(f"      + {x}"[:240])
