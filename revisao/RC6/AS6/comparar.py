"""AS6 (RC6, 26/12/2026): compara o pacote chn-1 da base (994407802) com o do commit f4b32e486.

Uso (raiz do projeto): python -I revisao/RC6/AS6/comparar.py > revisao/RC6/AS6/comparar.txt
Lê os CSVs direto do git (git show), não o disco.
"""
import csv
import io
import subprocess
from collections import Counter, defaultdict

BASE, NOVO = "994407802", "f4b32e486"
P = "data/coleta/chn-1/pacote/"


def ler(commit, arq):
    txt = subprocess.run(["git", "show", f"{commit}:{P}{arq}"], capture_output=True, check=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(txt)))


def resumo(commit):
    ed = {r["temporada"]: r for r in ler(commit, "edicoes.csv")}
    pa = ler(commit, "partidas.csv")
    go = ler(commit, "gols.csv")
    cl = ler(commit, "classificacao_final.csv")
    ar = ler(commit, "artilheiros.csv")
    por = defaultdict(lambda: Counter())
    for r in pa:
        t = r["temporada"]
        por[t]["jogos"] += 1
        try:
            por[t]["gols"] += int(r["gols_mandante"]) + int(r["gols_visitante"])
        except ValueError:
            por[t]["semplacar"] += 1
        if not r["data"]:
            por[t]["semdata"] += 1
        if "data entre" in (r["observacao"] or ""):
            por[t]["entre"] += 1
    temp_de = {r["id"]: r["temporada"] for r in pa}
    for g in go:
        por[temp_de.get(g["partida_id"], "?")]["autores"] += 1
    pos = defaultdict(dict)
    for r in cl:
        por[r["temporada"]]["classif"] += 1
        pos[r["temporada"]][r["posicao"]] = r["clube"]
        if r["situacao"]:
            por[r["temporada"]]["sit_" + r["situacao"]] += 1
    art = defaultdict(list)
    for r in ar:
        art[r["temporada"]].append(f'{r.get("jogador")} {r.get("gols")}')
    return ed, pa, go, cl, por, pos, art


def main():
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    eb, pb, gb, cb, rb, posb, ab = resumo(BASE)
    en, pn, gn, cn, rn, posn, an = resumo(NOVO)
    print(f"jogos {len(pb)} -> {len(pn)}; autores {len(gb)} -> {len(gn)}; classif {len(cb)} -> {len(cn)}")
    print("\n== edições: campeão / vice / 3º e contagens que mudaram ==")
    for t in sorted(set(eb) | set(en)):
        a, b = eb.get(t, {}), en.get(t, {})
        dif = []
        for c in ("campeao", "vice", "co_campeao", "num_clubes", "pontos_vitoria", "formato"):
            if a.get(c) != b.get(c):
                dif.append(f"{c}: {a.get(c)!r} -> {b.get(c)!r}")
        p3a, p3b = posb[t].get("3"), posn[t].get("3")
        if p3a != p3b:
            dif.append(f"3º: {p3a} -> {p3b}")
        for k in sorted(set(rb[t]) | set(rn[t])):
            if rb[t][k] != rn[t][k]:
                dif.append(f"{k} {rb[t][k]}->{rn[t][k]}")
        if ab[t] != an[t]:
            dif.append(f"artilheiros {ab[t]} -> {an[t]}")
        if dif:
            print(t, "|", "; ".join(dif))
    print("\n== jogos da base: sumiram ou mudaram (por id e por par) ==")
    idx = {r["id"]: r for r in pn}
    campos = ("temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
              "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "publico")
    mud = Counter()
    exemplos = defaultdict(list)
    for r in pb:
        n = idx.get(r["id"])
        if not n:
            print("SUMIU id", r["id"], r["mandante"], r["visitante"], r["data"])
            continue
        for c in campos:
            if r[c] != n[c]:
                mud[c] += 1
                if len(exemplos[c]) < 8:
                    exemplos[c].append(f'{r["id"]} {r[c]!r}->{n[c]!r}')
        if r["observacao"] != n["observacao"]:
            mud["observacao"] += 1
            if len(exemplos["observacao"]) < 4:
                exemplos["observacao"].append(f'{r["id"]} {r["observacao"][:80]!r} -> {n["observacao"][:160]!r}')
    for c, k in mud.items():
        print(f"mudou {c}: {k}; ex.: {exemplos[c]}")
    print("\n== classificação: linhas que mudaram ==")
    kb = {(r["temporada"], r["clube"]): r for r in cb}
    kn = {(r["temporada"], r["clube"]): r for r in cn}
    for k in sorted(set(kb) | set(kn)):
        a, b = kb.get(k), kn.get(k)
        if a is None or b is None:
            print("linha", "nova" if a is None else "sumiu", k, dict(b or a))
            continue
        d = {c: (a[c], b[c]) for c in a if a[c] != b[c]}
        if d:
            print("mudou", k, d)


if __name__ == "__main__":
    main()
