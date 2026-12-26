"""RC6/AS7: regressão base x commit (aus-1 e uzb-1), só leitura (git show).
Uso: python revisao/RC6/AS7/regressao.py  (da raiz do projeto)."""
import csv, io, subprocess, sys
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
PARES = {"aus-1": ("e6a333ca9", "ad8f8620b"), "uzb-1": ("03959f53d", "75e72a94e")}

def ler(commit, slug, arq):
    try:
        t = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}"], capture_output=True, check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))

out = []
for slug, (ba, co) in PARES.items():
    A = {x: ler(ba, slug, x + ".csv") for x in ("partidas", "gols", "cartoes", "artilheiros", "edicoes", "classificacao_final", "clubes", "fases", "tabelas_publicadas", "conferencia")}
    B = {x: ler(co, slug, x + ".csv") for x in A}
    out.append(f"===== {slug} ({ba} -> {co}) =====")
    for x in A:
        out.append(f"{x}: {len(A[x])} -> {len(B[x])}")
    # edições: campeão/vice/campos
    ea = {e["temporada"]: e for e in A["edicoes"]}; eb = {e["temporada"]: e for e in B["edicoes"]}
    for t in sorted(set(ea) | set(eb)):
        a, b = ea.get(t, {}), eb.get(t, {})
        for k in sorted(set(a) | set(b)):
            if a.get(k) != b.get(k):
                if k == "observacao":
                    out.append(f"edicao {t} observacao mudou")
                else:
                    out.append(f"edicao {t} {k}: {a.get(k)!r} -> {b.get(k)!r}")
    # classificação
    ca = {(c["temporada"], c["clube"]): c for c in A["classificacao_final"]}
    cb = {(c["temporada"], c["clube"]): c for c in B["classificacao_final"]}
    for k in sorted(set(ca) | set(cb)):
        a, b = ca.get(k), cb.get(k)
        if a is None or b is None:
            out.append(f"classificacao {k}: {'novo' if a is None else 'sumiu'}"); continue
        d = [f"{f} {a[f]!r}->{b[f]!r}" for f in a if f != "observacao" and a[f] != b.get(f)]
        if d: out.append(f"classificacao {k}: " + "; ".join(d))
        if a.get("observacao") != b.get("observacao"): out.append(f"classificacao {k}: observacao mudou")
    # partidas por id
    pa = {p["id"]: p for p in A["partidas"]}; pb = {p["id"]: p for p in B["partidas"]}
    out.append(f"ids sumidos: {sorted(set(pa)-set(pb))[:40]} ({len(set(pa)-set(pb))})")
    out.append(f"ids novos: {len(set(pb)-set(pa))}; por temporada: {dict(Counter(pb[i]['temporada'] for i in set(pb)-set(pa)))}")
    campos = Counter(); trocou_jogo = []; exemplos = defaultdict(list)
    for i in set(pa) & set(pb):
        a, b = pa[i], pb[i]
        if (a["mandante"], a["visitante"]) != (b["mandante"], b["visitante"]):
            if (a["mandante"], a["visitante"]) == (b["visitante"], b["mandante"]):
                campos["mando_invertido"] += 1; exemplos["mando_invertido"].append(f"{i} {a['mandante']} {a['gols_mandante']}-{a['gols_visitante']} {a['visitante']} -> {b['mandante']} {b['gols_mandante']}-{b['gols_visitante']} {b['visitante']}")
            else:
                trocou_jogo.append(i)
        for f in a:
            if a[f] != b.get(f):
                campos[f] += 1
                if len(exemplos[f]) < 6: exemplos[f].append(f"{i}: {a[f][:60]!r} -> {b.get(f,'')[:60]!r}")
    out.append(f"ids que mudaram de jogo (clubes diferentes): {trocou_jogo[:30]} ({len(trocou_jogo)})")
    out.append("campos mudados em ids comuns: " + ", ".join(f"{k} {v}" for k, v in campos.most_common()))
    for k, v in exemplos.items():
        if k in ("observacao", "gols_texto"): v = v[:3]
        out.append(f"  ex {k}: " + " | ".join(v[:6]))
    # por temporada: jogos, gols, sem data, datas, horas, estadio, publico, gols registrados, cartões
    def resumo(D):
        r = defaultdict(Counter)
        tp = {p["id"]: p["temporada"] for p in D["partidas"]}
        for p in D["partidas"]:
            e = r[p["temporada"]]; e["jogos"] += 1
            if p["gols_mandante"] not in ("", None) and p["gols_visitante"] not in ("", None):
                e["gols"] += int(p["gols_mandante"]) + int(p["gols_visitante"])
            if not p["data"]: e["sem_data"] += 1
            if p["hora"]: e["hora"] += 1
            if p["estadio"]: e["estadio"] += 1
            if p["publico"]: e["publico"] += 1
        for g in D["gols"]: r[tp.get(g["partida_id"], "?")]["autores"] += 1
        for c in D["cartoes"]: r[tp.get(c["partida_id"], "?")]["cartoes"] += 1
        return r
    ra, rb = resumo(A), resumo(B)
    out.append("por temporada (base -> commit), só o que mudou:")
    for t in sorted(set(ra) | set(rb)):
        d = [f"{k} {ra[t][k]}->{rb[t][k]}" for k in ("jogos", "gols", "sem_data", "hora", "estadio", "publico", "autores", "cartoes") if ra[t][k] != rb[t][k]]
        if d: out.append(f"  {t}: " + "; ".join(d))
    # jogos sumidos por chave
    ch = lambda p: (p["temporada"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"])
    ka, kb = Counter(map(ch, A["partidas"])), Counter(map(ch, B["partidas"]))
    out.append(f"jogos (temp+mand+vis+placar) sumidos: {sum((ka-kb).values())} {list((ka-kb).elements())[:20]}")
    # datas que sumiram / mudaram em ids comuns
    sumiu = []; mudou = []
    for i in set(pa) & set(pb):
        a, b = pa[i], pb[i]
        if a["data"] and not b["data"]: sumiu.append(i)
        elif a["data"] and b["data"] and a["data"] != b["data"]: mudou.append(f"{i} {a['data']}->{b['data']}")
    out.append(f"datas que sumiram: {len(sumiu)} {sorted(sumiu)[:40]}")
    out.append(f"datas mudadas: {len(mudou)} {sorted(mudou)[:40]}")
    # artilheiros
    aa = {(x["temporada"], x["jogador"]): x for x in A["artilheiros"]}; ab = {(x["temporada"], x["jogador"]): x for x in B["artilheiros"]}
    out.append(f"artilheiros novos: {[ (k, ab[k]['clube'], ab[k]['gols'], ab[k]['fonte']) for k in sorted(set(ab)-set(aa))]}")
    out.append(f"artilheiros sumidos: {sorted(set(aa)-set(ab))}")
    out.append(f"artilheiros mudados: {[(k, aa[k]['gols'], ab[k]['gols']) for k in set(aa)&set(ab) if aa[k]['gols']!=ab[k]['gols'] or aa[k]['clube']!=ab[k]['clube']]}")
    cla, clb = {c["clube"] for c in A["clubes"]}, {c["clube"] for c in B["clubes"]}
    out.append(f"clubes novos {sorted(clb-cla)}; sumidos {sorted(cla-clb)}")
    out.append("")
open("revisao/RC6/AS7/regressao.txt", "w", encoding="utf-8").write("\n".join(out))
print("\n".join(out))
