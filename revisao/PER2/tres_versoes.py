"""Revisão PER2: banco local (db/futebol.db, só leitura) x pacote antigo (48e96788, o da 1ª carga) x pacote atual.
Jogos por temporada + data + clubes + placar (nunca pelo id). Uso (na raiz): python -I revisao/PER2/tres_versoes.py [commit_antigo]"""
import csv, io, sqlite3, subprocess, sys
from collections import Counter, defaultdict
sys.stdout.reconfigure(encoding="utf-8")
ANT = sys.argv[1] if len(sys.argv) > 1 else "48e96788"
P = "data/coleta/per-2/pacote/"


def pk_atual(f):
    return list(csv.DictReader(open(P + f, encoding="utf-8")))


def pk_antigo(f):
    txt = subprocess.run(["git", "show", f"{ANT}:{P}{f}"], capture_output=True, text=True, encoding="utf-8").stdout
    return list(csv.DictReader(io.StringIO(txt)))


db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(db.execute("select clube_id, nome from clube"))
Q = " join edicao e using(edicao_id) join competicao k using(competicao_id) where k.slug='per-2'"


def jogos_pk(rows):
    return Counter((r["temporada"], r["data"], r["mandante"], r["visitante"], r["gols_mandante"], r["gols_visitante"]) for r in rows)


j_db = Counter((t, d or "", nome[m], nome[v], "" if gm is None else str(gm), "" if gv is None else str(gv)) for t, d, m, v, gm, gv in db.execute(
    "select e.temporada, p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante from partida p" + Q))
A, N = {}, {}
for f in ("partidas.csv", "edicoes.csv", "classificacao_final.csv", "clubes.csv", "gols.csv", "artilheiros.csv", "tabelas_publicadas.csv"):
    A[f], N[f] = pk_antigo(f), pk_atual(f)
ja, jn = jogos_pk(A["partidas.csv"]), jogos_pk(N["partidas.csv"])
print(f"== jogos: banco {sum(j_db.values())}, antigo {sum(ja.values())}, atual {sum(jn.values())}")
print("   banco x antigo: só no banco", sum((j_db - ja).values()), "só no antigo", sum((ja - j_db).values()))
for k in list(j_db - ja)[:5]: print("     só banco", k)
for k in list(ja - j_db)[:5]: print("     só antigo", k)
# antigo x atual: quais nomes de clube mudaram
sa, sn = ja - jn, jn - ja
print("   antigo x atual: só no antigo", sum(sa.values()), "só no atual", sum(sn.values()))
troca = Counter()
idx = defaultdict(list)
for k in sn: idx[(k[0], k[1], k[4], k[5])].append(k)
semPar = []
for k in sa:
    cand = idx.get((k[0], k[1], k[4], k[5]), [])
    achou = None
    for c in cand:
        if (c[2] == k[2]) or (c[3] == k[3]):
            achou = c; break
    if achou:
        if achou[2] != k[2]: troca[(k[2], achou[2], k[0])] += 1
        if achou[3] != k[3]: troca[(k[3], achou[3], k[0])] += 1
    else:
        semPar.append(k)
porpar = defaultdict(list)
for (a, b, t), n in sorted(troca.items()): porpar[(a, b)].append(f"{t}:{n}")
for (a, b), ts in porpar.items(): print(f"     troca de nome: {a} -> {b}: {', '.join(ts)}")
print("     sem par (mudança que não é só de nome):", len(semPar))
for k in sorted(semPar)[:30]: print("       ", k)
# edições
ea = {r["temporada"]: r for r in A["edicoes.csv"]}; en = {r["temporada"]: r for r in N["edicoes.csv"]}
ed_db = {t: (nome.get(c), nome.get(v)) for t, c, v in db.execute("select e.temporada, e.campeao_id, e.vice_id from edicao e join competicao k using(competicao_id) where k.slug='per-2'")}
print("== edições: banco", len(ed_db), "antigo", len(ea), "atual", len(en))
for t in en:
    a = (ea[t]["campeao"], ea[t]["vice"]) if t in ea else None
    n = (en[t]["campeao"], en[t]["vice"]); b = ed_db.get(t)
    if a != n or tuple(x or "" for x in (b or ("", ""))) != tuple(x or "" for x in (a or ("", ""))):
        print(f"   {t}: banco {b} | antigo {a} | atual {n}")
    for c in ("nome_oficial", "num_clubes", "formato", "observacao"):
        if t in ea and ea[t][c] != en[t][c]: print(f"   {t} {c}: '{ea[t][c][:120]}' -> '{en[t][c][:120]}'")
# classificação
def cl(rows): return Counter((r["temporada"], r["clube"], r["posicao"], r["jogos"], r["pontos"], r["situacao"]) for r in rows)
ca, cn = cl(A["classificacao_final.csv"]), cl(N["classificacao_final.csv"])
c_db = Counter((t, nome[c], str(p), "" if j is None else str(j), "" if pt is None else str(pt), s or "") for t, c, p, j, pt, s in db.execute(
    "select e.temporada, f.clube_id, f.posicao, f.jogos, f.pontos, f.situacao from classificacao_final f" + Q))
print("== classificação: banco", sum(c_db.values()), "antigo", sum(ca.values()), "atual", sum(cn.values()))
d = c_db - ca
print("   banco x antigo: só no banco", sum(d.values()), "só no antigo", sum((ca - c_db).values()))
print("     temporadas só no banco:", sorted(Counter(k[0] for k in d).items())[:80])
for k in sorted(ca - c_db)[:20]: print("     só antigo", k)
print("   antigo x atual: só no antigo", sum((ca - cn).values()), "só no atual", sum((cn - ca).values()))
for k in sorted(ca - cn): print("     -", k)
for k in sorted(cn - ca): print("     +", k)
# clubes
ka = {r["clube"]: r for r in A["clubes.csv"]}; kn = {r["clube"]: r for r in N["clubes.csv"]}
print("== clubes: antigo", len(ka), "atual", len(kn), "saíram", sorted(set(ka) - set(kn)), "entraram", sorted(set(kn) - set(ka)))
for c in sorted(set(ka) & set(kn)):
    if ka[c] != kn[c]: print("   mudou", c, {k: (ka[c][k], kn[c][k]) for k in ka[c] if ka[c][k] != kn[c][k]})
# gols e artilheiros
print("== gols: antigo", len(A["gols.csv"]), "atual", len(N["gols.csv"]), "| artilheiros:", len(A["artilheiros.csv"]), len(N["artilheiros.csv"]))
ga = Counter((r["clube"], r["jogador"], r["minuto"]) for r in A["gols.csv"]); gn = Counter((r["clube"], r["jogador"], r["minuto"]) for r in N["gols.csv"])
print("   gols só antigo", sum((ga - gn).values()), "só atual", sum((gn - ga).values()), "clubes:", Counter(k[0] for k in (ga - gn)), Counter(k[0] for k in (gn - ga)))
ta, tn = Counter(tuple(r.values()) for r in A["tabelas_publicadas.csv"]), Counter(tuple(r.values()) for r in N["tabelas_publicadas.csv"])
print("== tabelas publicadas: só antigo", sum((ta - tn).values()), "só atual", sum((tn - ta).values()))
for k in sorted(ta - tn)[:12]: print("   -", k[:6])
for k in sorted(tn - ta)[:12]: print("   +", k[:6])
