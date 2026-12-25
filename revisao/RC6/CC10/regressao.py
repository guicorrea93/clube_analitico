"""RC6 / CC10: regressões do pacote (cay-1, mtq-1, glp-1, guf-1) entre a 1ª revisão (78959d9d) e o atual (cfdf9236).

Compara, por edição, o pacote da 1ª revisão (16/12: a73b43a4 atg-1, b4f244c8 vin-1; é também o de 56be6d25^)
com o pacote atual (56be6d25). Só leitura (git show). Uso: python revisao/RC6/CC10/regressao.py > revisao/RC6/CC10/regressao.txt
"""
import csv
import io
import subprocess
import sys
from collections import Counter, defaultdict

sys.stdout.reconfigure(encoding="utf-8")

PACOTES = {s: "78959d9d" for s in ("cay-1", "mtq-1", "glp-1", "guf-1")}
# junções por decisão (D-137, D-138): o nome antigo vira o atual antes de comparar jogos
RENOMES = {"cay-1": {}, "mtq-1": {}, "glp-1": {}, "guf-1": {"AS Jahouvey": "AS Javouhey", "AOJ Mana": "AS Javouhey"}}
ARQS = ["edicoes", "partidas", "classificacao_final", "clubes", "gols", "artilheiros", "fases", "conferencia"]


def ler(ref, slug, arq):
    if ref is None:
        with open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    out = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    if out.returncode:
        return []
    return list(csv.DictReader(io.StringIO(out.stdout.decode("utf-8"))))


def janela(temp, data):
    """Data dentro de ano_inicio-07 .. ano_fim-08 (folga larga)."""
    if not data:
        return True
    a = int(temp[:4])
    b = int(temp[:2] + temp[5:7]) if "/" in temp else a
    if b < a:
        b += 100
    if "/" not in temp:
        return data[:4] in (str(a), str(a + 1))
    return f"{a}-07" <= data[:7] <= f"{b}-09"


def resumo(p):
    ed = {e["temporada"]: e for e in p["edicoes"]}
    jog = defaultdict(list)
    for j in p["partidas"]:
        jog[j["temporada"]].append(j)
    cl = defaultdict(list)
    for c in p["classificacao_final"]:
        cl[c["temporada"]].append(c)
    gols_id = Counter(g["partida_id"] for g in p["gols"])
    r = {}
    for t in sorted(set(ed) | set(jog) | set(cl)):
        js = jog[t]
        ng = sum(int(j["gols_mandante"] or 0) + int(j["gols_visitante"] or 0) for j in js)
        cs = sorted(cl[t], key=lambda c: int(c["posicao"] or 999))
        pos = {c["posicao"]: c["clube"] for c in cs}
        r[t] = dict(
            campeao=ed.get(t, {}).get("campeao"), vice=ed.get(t, {}).get("vice"),
            terceiro=pos.get("3", ""), jogos=len(js), gols=ng, clas=len(cs),
            vazias=sum(1 for j in js if not j["data"]),
            fora=sum(1 for j in js if not janela(t, j["data"])),
            rebaix=sorted(c["clube"] for c in cs if c["situacao"] == "rebaixado"),
            num_clubes=ed.get(t, {}).get("num_clubes"),
            gols_autor=sum(gols_id[j["id"]] for j in js),
        )
    return r


def varreduras(slug, p):
    print(f"\n### Varreduras no pacote atual ({slug})")
    js = p["partidas"]
    n = 0
    for j in js:
        if j["mandante"] == j["visitante"]:
            print("  clube contra ele mesmo:", j["id"], j["mandante"]); n += 1
    chave = Counter((j["temporada"], j["data"], frozenset((j["mandante"], j["visitante"]))) for j in js if j["data"])
    for k, v in chave.items():
        if v > 1:
            print("  jogo repetido (mesmo dia, mesmos clubes):", k[0], k[1], sorted(k[2]), v); n += 1
    dia = Counter()
    for j in js:
        if j["data"]:
            dia[(j["data"], j["mandante"])] += 1
            dia[(j["data"], j["visitante"])] += 1
    for k, v in sorted(dia.items()):
        if v > 1:
            print("  clube com 2 jogos no mesmo dia:", k, v); n += 1
    # pares repetidos na temporada sem data (possível duplicata)
    for e in p["edicoes"]:
        if e["vice"] and not e["campeao"]:
            print("  vice sem campeão (D-31):", e["temporada"]); n += 1
    for j in js:
        if not janela(j["temporada"], j["data"]):
            print("  data fora da temporada:", j["id"], j["temporada"], j["data"], j["mandante"], j["visitante"]); n += 1
        if "0000" in (j["data"] or "") or "0000" in j["temporada"]:
            print("  ano 0000:", j["id"]); n += 1
    nomes = {c["clube"] for c in p["clubes"]}
    for nm in nomes | {j["mandante"] for j in js} | {j["visitante"] for j in js}:
        if nm.strip().isdigit() or "�" in nm or "Ã" in nm or "â€" in nm:
            print("  nome estranho:", repr(nm)); n += 1
    soltos = ({j["mandante"] for j in js} | {j["visitante"] for j in js} | {c["clube"] for c in p["classificacao_final"]}) - nomes
    for s in sorted(soltos):
        print("  clube fora do clubes.csv:", s); n += 1
    print(f"  total de ocorrências: {n}")


def main():
    for slug, ref in PACOTES.items():
        a = {x: ler(ref, slug, x) for x in ARQS}
        b = {x: ler(None, slug, x) for x in ARQS}
        print(f"\n================ {slug}: {ref} (1ª revisão) -> atual")
        for x in ARQS:
            print(f"  {x}: {len(a[x])} -> {len(b[x])}")
        ra, rb = resumo(a), resumo(b)
        print("  rebaixados:", sum(len(v["rebaix"]) for v in ra.values()), "->", sum(len(v["rebaix"]) for v in rb.values()))
        for t in sorted(set(ra) | set(rb)):
            x, y = ra.get(t), rb.get(t)
            if x is None:
                print(f"  {t}: EDIÇÃO NOVA {y}"); continue
            if y is None:
                print(f"  {t}: EDIÇÃO SUMIU (era {x})"); continue
            dif = {k: (x[k], y[k]) for k in x if x[k] != y[k]}
            if dif:
                pr = []
                for k, v in dif.items():
                    if k == "rebaix":
                        pr.append(f"rebaix +{sorted(set(v[1]) - set(v[0]))} -{sorted(set(v[0]) - set(v[1]))}")
                    else:
                        pr.append(f"{k} {v[0]!r} -> {v[1]!r}")
                print(f"  {t}: " + "; ".join(pr))
        ca = {c["clube"]: c for c in a["clubes"]}
        cb = {c["clube"]: c for c in b["clubes"]}
        print("  clubes sumidos:", sorted(set(ca) - set(cb)))
        print("  clubes novos:", sorted(set(cb) - set(ca)))
        for c in sorted(set(ca) & set(cb)):
            if ca[c] != cb[c]:
                d = {k: (ca[c][k], cb[c][k]) for k in ca[c] if ca[c][k] != cb[c].get(k)}
                print(f"  clube mudou {c}: {d}")
        # datas que existiam e sumiram (mesmo jogo: temporada+clubes+placar)
        ren = RENOMES[slug]
        def chave(j):
            return (j["temporada"], ren.get(j["mandante"], j["mandante"]), ren.get(j["visitante"], j["visitante"]), j["gols_mandante"], j["gols_visitante"])
        da = defaultdict(list)
        for j in a["partidas"]:
            da[chave(j)].append(j["data"])
        db = defaultdict(list)
        for j in b["partidas"]:
            db[chave(j)].append(j["data"])
        perdeu = Counter(); perdeu_sem_nota = []
        obs_b = defaultdict(list)
        for j in b["partidas"]:
            obs_b[chave(j)].append(j["observacao"])
        ganhou = Counter()
        mudou = Counter()
        for k in set(da) | set(db):
            sa, sb = sorted(da.get(k, [])), sorted(db.get(k, []))
            if sa == sb:
                continue
            if len(sa) == len(sb):
                for u, v in zip(sa, sb):
                    if u and not v:
                        perdeu[k[0]] += 1
                        if not any("data entre" in (o or "") or "data provável" in (o or "") for o in obs_b[k]):
                            perdeu_sem_nota.append((k, u))
                    elif v and not u:
                        ganhou[k[0]] += 1
                    elif u != v:
                        mudou[k[0]] += 1
        print("  datas perdidas por temporada:", dict(sorted(perdeu.items())))
        print("  datas perdidas SEM nota de intervalo:", perdeu_sem_nota)
        print("  datas ganhas por temporada:", dict(sorted(ganhou.items())))
        print("  datas trocadas por temporada:", dict(sorted(mudou.items())))
        so_a = Counter(); so_b = Counter()
        for k in set(da) | set(db):
            na, nb = len(da.get(k, [])), len(db.get(k, []))
            if na > nb:
                so_a[k] += na - nb
            elif nb > na:
                so_b[k] += nb - na
        print(f"  jogos (temporada, mandante, visitante, placar) só no antigo: {sum(so_a.values())}; só no atual: {sum(so_b.values())}")
        for k in sorted(so_a):
            print("    -", k, "x", so_a[k])
        for k in sorted(so_b):
            if True:
                print("    +", k, "x", so_b[k])
        varreduras(slug, b)


main()
