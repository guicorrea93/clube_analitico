"""RC6/T10 (de RC6/T9/dica_ano.py): RC5-214/RC5-300 no 5a862453. Refaz, nas 161 painel/dados/*.js, o ano que a dica de "Chegou" /
"No ano seguinte" mostra com a regra nova do index.html (rotAno: o rótulo da 1ª EDS daquele ano, anoT cortado no espaço;
sem edição naquele ano, aaaa/aa se a edição aberta cruza o ano) e conta: (a) dicas com ano que não é rótulo de nenhuma
edição da competição naquele ano (deve dar 0); (b) as 257 do T8 (dica_ano.txt) e o que mostram agora; (c) anos com mais
de um rótulo (a dica fica com o da 1ª edição). Também: rótulos repetidos no seletor com a regra do RC5-216
(anoT + comp quando ano·nome se repete). Só leitura. Saída: revisao/RC6/T10/dica_ano.txt"""
import json, subprocess, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
REV = "5a862453"
def P(s):
    t = subprocess.run(["git", "show", f"{REV}:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
slugs = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", REV, "painel/dados/"], capture_output=True, text=True).stdout.split()]
out = open("revisao/RC6/T10/dica_ano.txt", "w", encoding="utf-8"); tot = collections.Counter(); amb = collections.Counter(); ndica = 0
mostra_de = {}
anoT = lambda x: x.get("t") or x["ano"]
for s in slugs:
    D = P(s); N = D["CONF"].get("nivel")
    # seletor (RC5-216)
    rs = lambda e: f"{anoT(e)} · {e.get('nome')}"
    n = collections.Counter(rs(e) for e in D["EDS"])
    comp = {e["id"]: (D["EDP"][k].get("comp") if k < len(D.get("EDP", [])) else "") for k, e in enumerate(D["EDS"])}
    lab = collections.Counter(f"{anoT(e)}{(' ' + comp[e['id']]) if n[rs(e)] > 1 and comp[e['id']] else ''} · {e.get('nome')}" for e in D["EDS"])
    rep = [k for k, v in lab.items() if v > 1]
    if rep: out.write(f"SELETOR-REPETIDO\t{s}\t{rep}\n")
    if not N: continue
    rot_ano = collections.defaultdict(set); rotAno = {}
    for e in D["EDS"]:
        rot_ano[e["ano"]].add(str(anoT(e)).split(" ")[0])
        rotAno.setdefault(e["ano"], str(anoT(e)).split(" ")[0])
    for e in D["EDS"]:
        cruz = "/" in (e.get("t") or "")
        for r, m in zip(e["tab"], e.get("mv") or []):
            for k, de in ((0, True), (1, False)):
                v = m[k]
                sem = (not de) and e.get("ac") is not None and v and v > 0 and v < N and r[0] not in e["ac"]
                if not (v in (0, -1) or sem): continue
                if v == 0 and N == 1 and (de or r[0] in (e.get("rb") or [])): continue
                a = (m[2] if de else m[3]) if len(m) > 2 and (m[2] if de else m[3]) else (e["ano"] - 1 if de else e["ano"] + 1)
                mostra = rotAno.get(a) or (f"{a}/{str(a + 1)[2:]}" if cruz else str(a))
                ndica += 1
                mostra_de[(s, e["id"], "veio" if de else "foi", r[0])] = mostra
                if rot_ano.get(a) and len(rot_ano[a]) > 1: amb[s] += 1
                if rot_ano.get(a) and mostra not in rot_ano[a]:
                    tot[s] += 1
                    out.write(f"ERRADO\t{s}\t{e['id']}\t{'veio' if de else 'foi'}\t{r[0]}\tv={v}\tdica '{mostra}'\tedições de {a}: {sorted(rot_ano[a])}\n")
# as 257 do T8
ant = [l.rstrip("\n").split("\t") for l in open("revisao/RC6/T8/dica_ano.txt", encoding="utf-8") if l.count("\t") >= 6]
ok = 0
for l in ant:
    s, eid, lado, clube = l[0], l[1], l[2], l[3]
    novo = mostra_de.get((s, eid, lado, clube))
    certos = l[6].split(": ", 1)[1]
    bom = novo is not None and f"'{novo}'" in certos
    ok += bom
    out.write(f"T8\t{s}\t{eid}\t{lado}\t{clube}\tantes {l[5]}\tagora '{novo}'\t{'certo' if bom else 'CONFERIR'}\t{l[6]}\n")
out.write(f"\ndicas: {ndica}; erradas: {sum(tot.values())} {dict(tot)}; anos com 2+ rótulos (dica fica com o 1º): {dict(amb)}; T8: {len(ant)}, certas agora {ok}\n")
print(ndica, sum(tot.values()), dict(tot), dict(amb), len(ant), ok)
