"""RC6/AS4: regressão do pacote (1ª revisão de 16/12 x atual) para aus-1 e uzb-1.

Uso: python revisao/RC6/AS4/regressao.py  (da raiz do projeto). Só leitura (git show).
"""
import csv, io, subprocess, sys
from collections import defaultdict, Counter

COMMITS = {"aus-1": "480d940d7", "uzb-1": "8f85e2e70"}
JANELA = {}  # temporada -> (min, max) aceitos


def ler_git(commit, slug, arq):
    try:
        t = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}"],
                           capture_output=True, check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))


def ler_atual(slug, arq):
    with open(f"data/coleta/{slug}/pacote/{arq}", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def janela(temp):
    if "/" in temp:
        a = int(temp[:4]); return (f"{a}-06-01", f"{a+1}-07-31")
    a = int(temp[:4]); return (f"{a-1}-12-01", f"{a+1}-01-31")


def resumo(part, clas, edi):
    r = defaultdict(lambda: defaultdict(int))
    for p in part:
        t = p["temporada"]; e = r[t]
        e["jogos"] += 1
        if p["gols_mandante"] != "" and p["gols_visitante"] != "":
            e["gols"] += int(p["gols_mandante"]) + int(p["gols_visitante"])
        if not p["data"] or p["data"].startswith("0000"):
            e["sem_data"] += 1
        else:
            lo, hi = janela(t)
            if not (lo <= p["data"] <= hi):
                e["fora_janela"] += 1
    for c in clas:
        r[c["temporada"]]["n_clas"] += 1
        if "rebaix" in c["situacao"]:
            r[c["temporada"]]["rebaixados"] += 1
    info = {}
    for e in edi:
        info[e["temporada"]] = (e["campeao"], e["vice"])
    terc = {}
    for c in clas:
        if c["posicao"] == "3":
            terc[c["temporada"]] = c["clube"]
    return r, info, terc


def main():
    out = []
    for slug, com in COMMITS.items():
        a_p, a_c, a_e = (ler_git(com, slug, x) for x in ("partidas.csv", "classificacao_final.csv", "edicoes.csv"))
        b_p, b_c, b_e = (ler_atual(slug, x) for x in ("partidas.csv", "classificacao_final.csv", "edicoes.csv"))
        ra, ia, ta = resumo(a_p, a_c, a_e)
        rb, ib, tb = resumo(b_p, b_c, b_e)
        out.append(f"===== {slug} ({com} x atual) =====")
        out.append(f"total jogos {len(a_p)} -> {len(b_p)}; classificação {len(a_c)} -> {len(b_c)}; edições {len(a_e)} -> {len(b_e)}")
        for t in sorted(set(ra) | set(rb) | set(ia) | set(ib)):
            dif = []
            if ia.get(t) != ib.get(t):
                dif.append(f"campeão/vice {ia.get(t)} -> {ib.get(t)}")
            if ta.get(t) != tb.get(t):
                dif.append(f"3º {ta.get(t)} -> {tb.get(t)}")
            for k in ("jogos", "gols", "n_clas", "sem_data", "fora_janela", "rebaixados"):
                if ra[t][k] != rb[t][k]:
                    dif.append(f"{k} {ra[t][k]} -> {rb[t][k]}")
            if dif:
                out.append(f"{t}: " + "; ".join(dif))
        # clubes
        ca = {r["clube"] for r in ler_git(com, slug, "clubes.csv")}
        cb = {r["clube"] for r in ler_atual(slug, "clubes.csv")}
        out.append(f"clubes novos: {sorted(cb - ca)}; sumidos: {sorted(ca - cb)}")
        # rebaixados que sumiram
        reb_a = {(c["temporada"], c["clube"]) for c in a_c if "rebaix" in c["situacao"]}
        reb_b = {(c["temporada"], c["clube"]) for c in b_c if "rebaix" in c["situacao"]}
        out.append(f"rebaixados sumidos: {sorted(reb_a - reb_b)}")
        out.append(f"rebaixados novos: {sorted(reb_b - reb_a)}")
        # jogos sumidos: chave temporada+data+mandante+visitante; e por temporada+par
        def chave(p):
            return (p["temporada"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"])
        ka = Counter(chave(p) for p in a_p); kb = Counter(chave(p) for p in b_p)
        sum_ = ka - kb; nov = kb - ka
        out.append(f"jogos (temporada+mandante+visitante+placar) que sumiram: {sum(sum_.values())}; novos: {sum(nov.values())}")
        por_t = Counter(k[0] for k in sum_.elements())
        out.append("  sumiram por temporada: " + ", ".join(f"{t} {n}" for t, n in sorted(por_t.items())))
        por_t = Counter(k[0] for k in nov.elements())
        out.append("  novos por temporada: " + ", ".join(f"{t} {n}" for t, n in sorted(por_t.items())))
        # datas que existiam e sumiram (mesmo id)
        da = {p["id"]: p for p in a_p}; sumiu = Counter(); mudou = Counter()
        for p in b_p:
            q = da.get(p["id"])
            if q and q["mandante"] == p["mandante"] and q["visitante"] == p["visitante"]:
                if q["data"] and not p["data"]:
                    sumiu[p["temporada"]] += 1
                elif q["data"] and p["data"] and q["data"] != p["data"]:
                    mudou[p["temporada"]] += 1
        out.append("datas que existiam e sumiram (mesmo id e clubes): " + ", ".join(f"{t} {n}" for t, n in sorted(sumiu.items())))
        out.append("datas mudadas (mesmo id e clubes): " + ", ".join(f"{t} {n}" for t, n in sorted(mudou.items())))
        # varreduras simples
        dia = Counter(); rep = Counter(); auto = []; digit = []; quebr = []; zero = []
        for p in b_p:
            if p["mandante"] == p["visitante"]:
                auto.append(p["id"])
            if p["data"]:
                if p["data"].startswith("0000"):
                    zero.append(p["id"])
                rep[(p["data"], frozenset((p["mandante"], p["visitante"])))] += 1
                dia[(p["data"], p["mandante"])] += 1; dia[(p["data"], p["visitante"])] += 1
            for n in (p["mandante"], p["visitante"]):
                if n.strip().isdigit():
                    digit.append(n)
                if "�" in n or "Ã" in n:
                    quebr.append(n)
        out.append(f"varredura: clube x ele mesmo {auto}; ano 0000 {zero}; nome só dígitos {set(digit)}; caractere quebrado {set(quebr)}")
        out.append(f"jogo repetido (mesmo dia, mesmos clubes): {[k for k, v in rep.items() if v > 1][:20]}")
        dois = [k for k, v in dia.items() if v > 1]
        out.append(f"clube com 2 jogos no mesmo dia: {len(dois)} {dois[:20]}")
        sem_camp = [e["temporada"] for e in b_e if not e["campeao"] and e["vice"]]
        out.append(f"vice em edição sem campeão (D-31): {sem_camp}")
        out.append("")
    with open("revisao/RC6/AS4/regressao.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    sys.stdout.reconfigure(encoding="utf-8")
    print("\n".join(out))


main()
