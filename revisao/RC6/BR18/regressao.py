"""BR18: regressão do pacote no commit novo contra a base no site (só leitura).
uso: python -I regressao.py <dir_base> <dir_novo> <slug> [renome_antigo=novo ...]
"""
import csv, sys, collections

def ler(d, s, f):
    try:
        with open(f"{d}/{s}/{f}", encoding="utf-8", newline="") as fh:
            return list(csv.DictReader(fh))
    except FileNotFoundError:
        return []

base, novo, slug = sys.argv[1:4]
ren = dict(a.split("=", 1) for a in sys.argv[4:])
R = lambda c: ren.get(c, c)

def resumo(d, renomear):
    f = (lambda c: R(c)) if renomear else (lambda c: c)
    ed = {e["temporada"]: e for e in ler(d, slug, "edicoes.csv")}
    cl = collections.defaultdict(list)
    for r in ler(d, slug, "classificacao_final.csv"):
        cl[r["temporada"]].append(r)
    pa = collections.defaultdict(list)
    for r in ler(d, slug, "partidas.csv"):
        pa[r["temporada"]].append(r)
    out = {}
    for t in sorted(set(ed) | set(cl) | set(pa)):
        e = ed.get(t, {})
        c = sorted(cl.get(t, []), key=lambda r: int(r["posicao"] or 999))
        p = pa.get(t, [])
        gols = sum(int(r["gols_mandante"] or 0) + int(r["gols_visitante"] or 0) for r in p)
        jogos = collections.Counter((r["data"], f(r["mandante"]), f(r["visitante"]), r["gols_mandante"], r["gols_visitante"], r["resultado_especial"]) for r in p)
        ids = {r["id"]: (r["data"], f(r["mandante"]), f(r["visitante"])) for r in p}
        out[t] = dict(
            campeao=f(e.get("campeao", "")), vice=f(e.get("vice", "")), co=f(e.get("co_campeao", "")),
            p3=f(c[2]["clube"]) if len(c) > 2 else "",
            rebaixados=tuple(sorted(f(r["clube"]) for r in c if "rebaix" in r["situacao"])),
            ordem=tuple(f(r["clube"]) for r in c),
            pontos={f(r["clube"]): r["pontos"] for r in c},
            ajustes=tuple(sorted((f(r["clube"]), r["ajuste_pontos"]) for r in c if r["ajuste_pontos"] not in ("", "0"))),
            njogos=len(p), gols=gols, nclubes=len(c),
            vazias=sum(1 for r in p if not r["data"]), jogos=jogos, ids=ids,
            obs=e.get("observacao", ""),
        )
    return out

B, N = resumo(base, True), resumo(novo, False)
print(f"### {slug}: edições base {len(B)}, novo {len(N)}")
for t in sorted(set(B) | set(N)):
    b, n = B.get(t), N.get(t)
    if not b or not n:
        print(t, "EDIÇÃO", "sumiu" if b else "nova"); continue
    linhas = []
    for k in ("campeao", "vice", "co", "p3", "rebaixados", "njogos", "gols", "nclubes", "vazias", "ajustes"):
        if b[k] != n[k]:
            linhas.append(f"  {k}: {b[k]} -> {n[k]}")
    if b["ordem"] != n["ordem"]:
        mud = [f"{i+1}:{x}" for i, x in enumerate(n["ordem"]) if i >= len(b["ordem"]) or b["ordem"][i] != x]
        linhas.append(f"  ordem mudou em {len(mud)} posições: {' '.join(mud[:12])}")
    pm = [f"{c} {b['pontos'][c]}->{n['pontos'][c]}" for c in n["pontos"] if c in b["pontos"] and b["pontos"][c] != n["pontos"][c]]
    if pm:
        linhas.append(f"  pontos: {'; '.join(pm[:12])}")
    sai = b["jogos"] - n["jogos"]; entra = n["jogos"] - b["jogos"]
    for j in sai.elements():
        linhas.append(f"  - jogo {j}")
    for j in entra.elements():
        linhas.append(f"  + jogo {j}")
    troca = [i for i in n["ids"] if i in b["ids"] and b["ids"][i] != n["ids"][i]]
    if troca:
        linhas.append(f"  partida_id com outro jogo: {len(troca)} (ex.: {troca[:3]})")
    if b["obs"] != n["obs"]:
        linhas.append(f"  obs: {b['obs'][:200]!r}\n     -> {n['obs'][:300]!r}")
    if linhas:
        print(t); print("\n".join(linhas))
