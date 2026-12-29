"""Regressão AS11 (29/12/2026): compara o pacote de dois commits, arquivo por arquivo.
uso: python regressao.py <pasta_base> <pasta_nova>
Imprime: edições (campeão, vice, nº jogos, gols, clubes), classificação (posição/situação/números), jogos por id
(par, placar, data, hora, especial, mando), jogos sumidos/novos por (temporada, data, par), gols por jogo, artilheiros,
e varreduras simples no pacote novo.
"""
import csv, sys, collections, re

def ler(p, f):
    try:
        with open(f"{p}/{f}.csv", encoding="utf-8") as h:
            return list(csv.DictReader(h))
    except FileNotFoundError:
        return []

A, B = sys.argv[1], sys.argv[2]
print("== edicoes")
ea = {r["temporada"]: r for r in ler(A, "edicoes")}; eb = {r["temporada"]: r for r in ler(B, "edicoes")}
for t in sorted(set(ea) | set(eb)):
    a, b = ea.get(t), eb.get(t)
    if not a or not b:
        print(" edição", t, "só em", "base" if a else "nova"); continue
    for k in a:
        if k != "observacao" and a.get(k) != b.get(k):
            print(" ", t, k, repr(a[k]), "->", repr(b.get(k)))
    if a.get("observacao") != b.get("observacao"):
        print(" ", t, "observacao mudou")

print("== classificacao_final")
ca = {(r["temporada"], r["clube"]): r for r in ler(A, "classificacao_final")}
cb = {(r["temporada"], r["clube"]): r for r in ler(B, "classificacao_final")}
for k in sorted(set(ca) | set(cb)):
    a, b = ca.get(k), cb.get(k)
    if not a or not b:
        print(" ", k, "só em", "base" if a else "nova"); continue
    for c in a:
        if a[c] != b.get(c):
            print(" ", k, c, repr(a[c])[:150], "->", repr(b.get(c))[:150])

print("== partidas")
pa = {r["id"]: r for r in ler(A, "partidas")}; pb = {r["id"]: r for r in ler(B, "partidas")}
print(" jogos base", len(pa), "nova", len(pb))
CAMPOS = ["temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante", "gols_visitante",
          "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade", "publico", "gols_texto"]
cont = collections.Counter(); mud_jogo = []
for i in sorted(set(pa) | set(pb)):
    a, b = pa.get(i), pb.get(i)
    if not a or not b:
        print(" id", i, "só em", "base" if a else "nova", (a or b)["data"], (a or b)["mandante"], (a or b)["visitante"]); continue
    if {a["mandante"], a["visitante"]} != {b["mandante"], b["visitante"]}:
        mud_jogo.append(i)
        print(" ID MUDOU DE JOGO", i, a["data"], a["mandante"], a["visitante"], "->", b["data"], b["mandante"], b["visitante"])
    for c in CAMPOS:
        if a[c] != b[c]:
            cont[c] += 1
            if c in ("mandante", "visitante", "gols_mandante", "gols_visitante", "resultado_especial", "data", "penaltis_mandante",
                     "penaltis_visitante", "temporada", "fase"):
                print("  ", i, c, repr(a[c]), "->", repr(b[c]), "|", b["mandante"], "x", b["visitante"])
    if a["observacao"] != b["observacao"]:
        cont["observacao"] += 1
print(" campos mudados:", dict(cont))
print(" ids que mudaram de jogo:", mud_jogo)

print("== gols")
ga = collections.Counter(r["partida_id"] for r in ler(A, "gols")); gb = collections.Counter(r["partida_id"] for r in ler(B, "gols"))
print(" gols base", sum(ga.values()), "nova", sum(gb.values()))
for i in sorted(set(ga) | set(gb)):
    if ga[i] != gb[i]:
        print("  ", i, ga[i], "->", gb[i])
na = collections.Counter(r["jogador"] for r in ler(A, "gols")); nb = collections.Counter(r["jogador"] for r in ler(B, "gols"))
print(" nomes que somem:", len(set(na) - set(nb)), " nomes novos:", len(set(nb) - set(na)))
tipa = collections.Counter(r["tipo"] for r in ler(A, "gols")); tipb = collections.Counter(r["tipo"] for r in ler(B, "gols"))
print(" tipos", dict(tipa), "->", dict(tipb))

print("== artilheiros")
aa = {(r["temporada"], r["jogador"], r["gols"]) for r in ler(A, "artilheiros")}
ab = {(r["temporada"], r["jogador"], r["gols"]) for r in ler(B, "artilheiros")}
for x in sorted(aa - ab): print("  -", x)
for x in sorted(ab - aa): print("  +", x)

print("== varreduras no pacote novo")
jog = ler(B, "partidas")
for r in jog:
    if r["mandante"] == r["visitante"]: print("  contra ele mesmo", r["id"])
dia = collections.Counter((r["data"], c) for r in jog if r["data"] for c in (r["mandante"], r["visitante"]))
for (d, c), n in dia.items():
    if n > 1: print("  2 jogos no mesmo dia", d, c, n)
par = collections.Counter((r["data"], r["mandante"], r["visitante"]) for r in jog if r["data"])
for k, n in par.items():
    if n > 1: print("  jogo repetido", k)
ed = {r["temporada"]: r for r in ler(B, "edicoes")}
for t, r in ed.items():
    if r["vice"] and not r["campeao"]: print("  vice sem campeão", t)
    js = [x for x in jog if x["temporada"] == t and x["data"]]
    for x in js:
        y = int(x["data"][:4])
        if not (int(r["ano_inicio"]) <= y <= int(r["ano_fim"])): print("  data fora da temporada", x["id"], x["data"])
mando = collections.Counter((r["temporada"], r["fase"], r["grupo"], r["mandante"], r["visitante"]) for r in jog)
for k, n in mando.items():
    if n > 1 and "liga" in (k[1] or "").lower(): print("  mesmo mando repetido", k, n)
for f in ("gols", "partidas", "clubes", "artilheiros"):
    for r in ler(B, f):
        for v in r.values():
            if v and re.search(r"[\x00-\x08\x0b-\x1f\x7f-\x9f�]", v):
                print("  caractere quebrado", f, list(r.values())[:3]); break
