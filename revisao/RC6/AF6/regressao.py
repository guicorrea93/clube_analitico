"""RC6/AF6: regressão do pacote (cgo-1, zam-1) contra a 1ª revisão de 16/12 e entre os commits da coleta.

Uso: python revisao/RC6/AF6/regressao.py <slug> <commit_antigo> <commit_novo|WORK> [saida.txt]
Só leitura (git show). Compara por edição: campeão, vice, 3º, nº de jogos, gols, clubes na classificação,
datas vazias, datas fora da janela, rebaixados, clubes novos/sumidos; e lista jogos que mudaram (por
temporada+data+clubes), mudanças de data, rodada, fase/grupo e posições.
"""
import csv, io, subprocess, sys
from collections import defaultdict, Counter

sys.stdout.reconfigure(encoding="utf-8")
slug, c_old, c_new = sys.argv[1:4]
saida = sys.argv[4] if len(sys.argv) > 4 else None


def ler(commit, arq):
    if commit == "WORK":
        with open(f"data/coleta/{slug}/pacote/{arq}", encoding="utf-8") as f:
            txt = f.read()
    else:
        txt = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}"],
                             capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(txt)))


out = []
def p(*a):
    out.append(" ".join(str(x) for x in a))

E0 = {r["temporada"]: r for r in ler(c_old, "edicoes.csv")}
E1 = {r["temporada"]: r for r in ler(c_new, "edicoes.csv")}
P0 = ler(c_old, "partidas.csv"); P1 = ler(c_new, "partidas.csv")
C0 = ler(c_old, "classificacao_final.csv"); C1 = ler(c_new, "classificacao_final.csv")
CL0 = {r["clube"] for r in ler(c_old, "clubes.csv")}; CL1 = {r["clube"] for r in ler(c_new, "clubes.csv")}
A0 = ler(c_old, "artilheiros.csv"); A1 = ler(c_new, "artilheiros.csv")
F0 = ler(c_old, "fases.csv"); F1 = ler(c_new, "fases.csv")

def por_temp(rows):
    d = defaultdict(list)
    for r in rows:
        d[r["temporada"]].append(r)
    return d

PT0, PT1 = por_temp(P0), por_temp(P1)
CT0, CT1 = por_temp(C0), por_temp(C1)

def janela(e):
    try:
        a0, a1 = int(e["ano_inicio"]), int(e["ano_fim"])
    except Exception:
        return None
    return (a0 - 1, a1 + 1)

p(f"== {slug}: {c_old} -> {c_new}")
p(f"edições: {len(E0)} -> {len(E1)}; jogos {len(P0)} -> {len(P1)}; clubes {len(CL0)} -> {len(CL1)}")
p("clubes novos:", sorted(CL1 - CL0))
p("clubes sumidos:", sorted(CL0 - CL1))
for t in sorted(set(E0) - set(E1)):
    p("EDIÇÃO SUMIU", t)
for t in sorted(set(E1) - set(E0)):
    p("EDIÇÃO NOVA", t)

def gols(rows):
    s = 0
    for r in rows:
        try:
            s += int(r["gols_mandante"]) + int(r["gols_visitante"])
        except Exception:
            pass
    return s

def ndv(rows):
    return sum(1 for r in rows if not r["data"])

def fora(rows, e):
    j = janela(e)
    if not j:
        return 0
    n = 0
    for r in rows:
        if r["data"]:
            y = int(r["data"][:4])
            if y < j[0] or y > j[1]:
                n += 1
    return n

def pos(rows, k):
    for r in rows:
        if r["posicao"] == str(k):
            return r["clube"]
    return ""

def reb(rows):
    return sorted(r["clube"] for r in rows if r["situacao"] == "rebaixado")

p("\n-- por edição (só onde muda) --")
for t in sorted(set(E0) & set(E1)):
    e0, e1 = E0[t], E1[t]
    linhas = []
    for campo in ("campeao", "vice", "num_clubes", "pontos_vitoria", "formato"):
        if e0.get(campo) != e1.get(campo):
            linhas.append(f"{campo}: {e0.get(campo)!r} -> {e1.get(campo)!r}")
    if e0.get("observacao") != e1.get("observacao"):
        linhas.append(f"obs: {e0.get('observacao')!r} -> {e1.get('observacao')!r}")
    a, b = PT0.get(t, []), PT1.get(t, [])
    if len(a) != len(b):
        linhas.append(f"jogos {len(a)} -> {len(b)}")
    if gols(a) != gols(b):
        linhas.append(f"gols {gols(a)} -> {gols(b)}")
    if ndv(a) != ndv(b):
        linhas.append(f"datas vazias {ndv(a)} -> {ndv(b)}")
    if fora(a, e0) != fora(b, e1):
        linhas.append(f"datas fora da janela {fora(a, e0)} -> {fora(b, e1)}")
    c0, c1 = CT0.get(t, []), CT1.get(t, [])
    if len(c0) != len(c1):
        linhas.append(f"clubes na classificação {len(c0)} -> {len(c1)}")
    for k in (1, 2, 3):
        if pos(c0, k) != pos(c1, k):
            linhas.append(f"{k}º: {pos(c0, k)!r} -> {pos(c1, k)!r}")
    if reb(c0) != reb(c1):
        linhas.append(f"rebaixados: {reb(c0)} -> {reb(c1)}")
    s0 = {r["clube"] for r in c0}; s1 = {r["clube"] for r in c1}
    if s0 != s1:
        linhas.append(f"classif. +{sorted(s1 - s0)} -{sorted(s0 - s1)}")
    o0 = [r["clube"] for r in sorted(c0, key=lambda r: int(r["posicao"] or 999))]
    o1 = [r["clube"] for r in sorted(c1, key=lambda r: int(r["posicao"] or 999))]
    if o0 != o1 and s0 == s1:
        mud = [f"{c}:{o0.index(c)+1}->{o1.index(c)+1}" for c in o1 if o0.index(c) != o1.index(c)]
        linhas.append(f"posições mudam ({len(mud)}): " + ", ".join(mud[:12]) + (" ..." if len(mud) > 12 else ""))
    j0 = Counter((r["mandante"], r["visitante"]) for r in a)
    j1 = Counter((r["mandante"], r["visitante"]) for r in b)
    if j0 != j1:
        linhas.append(f"pares de jogos: +{sum((j1 - j0).values())} -{sum((j0 - j1).values())}")
    if linhas:
        p(f"[{t}]")
        for l in linhas:
            p("   ", l)

# mudanças jogo a jogo (pela chave temporada+mandante+visitante+ocorrência)
p("\n-- jogo a jogo: data/rodada/fase/grupo/placar/especial --")
def chave(rows):
    d = defaultdict(list)
    for r in rows:
        d[(r["temporada"], r["mandante"], r["visitante"])].append(r)
    return d
K0, K1 = chave(P0), chave(P1)
cont = Counter()
amostra = defaultdict(list)
for k in K1:
    l0 = sorted(K0.get(k, []), key=lambda r: r["id"]); l1 = sorted(K1[k], key=lambda r: r["id"])
    for r0, r1 in zip(l0, l1):
        for campo in ("data", "rodada", "fase", "grupo", "gols_mandante", "gols_visitante", "resultado_especial", "observacao"):
            if r0[campo] != r1[campo]:
                cont[(r1["temporada"], campo)] += 1
                if len(amostra[campo]) < 400:
                    amostra[campo].append(f"{r1['temporada']} {r1['mandante']} x {r1['visitante']}: {r0[campo]!r} -> {r1[campo]!r}")
tot = Counter()
for (t, c), n in cont.items():
    tot[c] += n
p("totais por campo:", dict(tot))
for c in ("data", "rodada", "fase", "grupo", "gols_mandante", "gols_visitante", "resultado_especial"):
    if tot[c]:
        p(f"  {c} por temporada:", {t: n for (t, cc), n in sorted(cont.items()) if cc == c})
for c in ("gols_mandante", "gols_visitante", "resultado_especial", "fase", "grupo"):
    for l in amostra[c][:80]:
        p("   ", c, l)
p("\n-- amostra de datas mudadas (até 60) --")
for l in amostra["data"][:60]:
    p("   ", l)
p("\n-- amostra de rodadas mudadas (até 40) --")
for l in amostra["rodada"][:40]:
    p("   ", l)

p("\n-- artilheiros --")
sa0 = {(r["temporada"], r["jogador"], r["gols"]) for r in A0}
sa1 = {(r["temporada"], r["jogador"], r["gols"]) for r in A1}
p(f"{len(A0)} -> {len(A1)}; +{sorted(sa1 - sa0)}")
p(f"   -{sorted(sa0 - sa1)}")
p("\n-- fases --")
sf0 = {tuple(r.values()) for r in F0}; sf1 = {tuple(r.values()) for r in F1}
for r in sorted(sf1 - sf0):
    p("   +", r)
for r in sorted(sf0 - sf1):
    p("   -", r)

txt = "\n".join(out)
print(txt)
if saida:
    with open(saida, "w", encoding="utf-8") as f:
        f.write(txt + "\n")
