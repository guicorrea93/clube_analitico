# RC6/OC13 (30/12): RC5-423. Cada jogo da nzl-2 que mudou de 7d95b2cfd para 7eba611be, conferido contra a linha da página
# (rsssf:nzYY:L, 1-based no rsssf_oce.texto): placar, nomes (tabela de pares para olhar à mão), data do cabeçalho [Mon D]
# mais próximo acima e "Round N" acima. Também: clube com 2 jogos no mesmo dia; homônimos. Só leitura.
# python -I revisao/RC6/OC13/oc13_nzl2.py
import csv, io, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce
def ler(rev):
    t = subprocess.run(["git","show",f"{rev}:data/coleta/nzl-2/pacote/partidas.csv"],capture_output=True).stdout.decode("utf-8-sig")
    return {p["id"]: p for p in csv.DictReader(io.StringIO(t))}
A, B = ler("7d95b2cfd"), ler("7eba611be")
MES = {m: i+1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
MR = "|".join(MES)
pags = {}
def pag(yy):
    if yy not in pags: pags[yy] = rsssf_oce.texto(Path(f"data/coleta/nzl-1/rsssf/nz{yy}.html"))
    return pags[yy]
rx = re.compile(r"^\s*(\S.*?)\s+(\d{1,2})-(\d{1,2})\s+(\S.*?)\s*(\[.*)?$")
out = []; pares = Counter(); prob = []; nd = Counter(); semdata = []
for i, b in sorted(B.items()):
    a = A[i]
    if a == b: continue
    m = re.search(r"rsssf:nz(\d\d):(\d+)", b["fonte_id"])
    if not m: prob.append(f"{i} sem fonte_id rsssf"); continue
    ls = pag(m[1]); L = int(m[2]) - 1; l = ls[L]
    g = rx.match(l)
    if not g: prob.append(f"{i} linha não é jogo: {l!r}"); continue
    hm, gm, gv, vi = g[1], g[2], g[3], g[4]
    if (gm, gv) != (b["gols_mandante"], b["gols_visitante"]): prob.append(f"{i} PLACAR {b['gols_mandante']}-{b['gols_visitante']} x página {l!r}")
    pares[(hm.strip(), b["mandante"])] += 1; pares[(vi.strip(), b["visitante"])] += 1
    # data e rodada acima
    d = r = None; iv = None
    for k in range(L, max(0, L-80), -1):
        x = ls[k]
        if d is None and iv is None:
            md = re.match(r"^\s*\[(?:\w+ )?(" + MR + r")[a-z]* (\d{1,2})\]\s*$", x)
            if md: d = (MES[md[1]], int(md[2]))
            elif re.match(r"^\s*\[(?:\w+ )?(?:" + MR + r")[a-z]* \d[^\]]*\]\s*$", x) and k != L: iv = x.strip()
        mr = re.match(r"^\s*Round (\d+)\b(.*)$", x)
        if mr:
            r = mr[1]
            if d is None and iv is None:
                md = re.search(r"\[(" + MR + r")[a-z]* (\d{1,2})\]", mr[2])
                if md: d = (MES[md[1]], int(md[2]))
                elif "[" in mr[2]: iv = mr[2].strip()
            break
    if r != b["rodada"]: prob.append(f"{i} RODADA pacote {b['rodada']} x página {r} ({l.strip()})")
    if b["data"]:
        nd[b["temporada"]] += 1
        if d is None or (int(b["data"][5:7]), int(b["data"][8:10])) != d: prob.append(f"{i} DATA pacote {b['data']} x página {d} iv={iv} ({l.strip()})")
    else:
        semdata.append(f"{i} r{b['rodada']} '{b['observacao']}' <- página {iv!r} / {d}")
        if d is not None: prob.append(f"{i} SEM DATA mas a página dá {d}")
out.append(f"linhas mudadas: {sum(1 for i in B if A[i]!=B[i])}; com data nova por ano {dict(nd)} total {sum(nd.values())}; sem data (rodada+nota) {len(semdata)}")
out.append("PROBLEMAS:"); out += prob
out.append("SEM DATA:"); out += semdata
out.append("PARES nome da página -> pacote (vezes):")
por = defaultdict(set)
for (p, c), n in sorted(pares.items()):
    out.append(f"  {p!r:28} -> {c} ({n})"); por[p].add(c)
out.append("NOME DA PÁGINA COM 2 CLUBES:"); out += [f"  {p}: {s}" for p, s in por.items() if len(s) > 1]
# clube com 2 jogos no mesmo dia (pacote todo, só nzl-2), antes e depois
def dupl(P):
    c = Counter()
    for p in P.values():
        if p["data"]:
            c[(p["data"], p["mandante"])] += 1; c[(p["data"], p["visitante"])] += 1
    return {k for k, v in c.items() if v > 1}
da, db = dupl(A), dupl(B)
out.append(f"clube com 2 jogos no mesmo dia: base {len(da)}, agora {len(db)}; novos: {sorted(db - da)}")
Path("revisao/RC6/OC13/oc13_nzl2_saida.txt").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out[:3])); print(len(prob), "problemas")
