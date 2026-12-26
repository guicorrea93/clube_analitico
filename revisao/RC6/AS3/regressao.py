"""RC6/AS3: regressão do pacote (1ª revisão de 16/12 x commit atual) para tha-1 e mas-1.

Uso: python -I regressao.py <dir_base> <dir_atual> [saida.txt]
Os diretórios têm os CSVs extraídos com `git show <commit>:data/coleta/<slug>/pacote/<arq>.csv`.
"""
import csv
import sys
from collections import Counter, defaultdict


def ler(d, nome):
    try:
        with open(f"{d}/{nome}", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def resumo(d):
    ed = {r["temporada"]: r for r in ler(d, "edicoes.csv")}
    part = ler(d, "partidas.csv")
    cf = ler(d, "classificacao_final.csv")
    out = {}
    jogos = Counter(); gols = Counter(); vazias = Counter(); clubes_j = defaultdict(set)
    datas = defaultdict(list)
    for p in part:
        t = p["temporada"]; jogos[t] += 1
        try:
            gols[t] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        if not p["data"]:
            vazias[t] += 1
        else:
            datas[t].append(p["data"])
        clubes_j[t].update([p["mandante"], p["visitante"]])
    pos = defaultdict(dict); ncl = Counter(); reb = defaultdict(set)
    for r in cf:
        t = r["temporada"]; ncl[t] += 1
        pos[t][r["posicao"]] = r["clube"]
        if "rebaix" in (r["situacao"] or ""):
            reb[t].add(r["clube"])
    for t in sorted(set(ed) | set(jogos) | set(ncl)):
        e = ed.get(t, {})
        out[t] = dict(campeao=e.get("campeao", ""), vice=e.get("vice", ""), terceiro=pos[t].get("3", ""),
                      jogos=jogos[t], gols=gols[t], n_classif=ncl[t], vazias=vazias[t],
                      dmin=min(datas[t]) if datas[t] else "", dmax=max(datas[t]) if datas[t] else "",
                      clubes=clubes_j[t] | set(pos[t].values()), rebaixados=reb[t],
                      pv=e.get("pontos_vitoria", ""), ncl_ed=e.get("num_clubes", ""))
    return out, part, cf


def chave(p):
    return (p["temporada"], p["data"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"])


def varredura(part, cf, ed):
    av = []
    vistos = Counter(); dia = Counter()
    for p in part:
        if p["mandante"] == p["visitante"]:
            av.append(f"clube x ele mesmo: {p['temporada']} {p['data']} {p['mandante']}")
        k = (p["temporada"], p["data"], frozenset([p["mandante"], p["visitante"]]))
        if p["data"]:
            vistos[k] += 1
            dia[(p["data"], p["mandante"])] += 1
            dia[(p["data"], p["visitante"])] += 1
        if p["data"].startswith("0000"):
            av.append(f"ano 0000: {p['id']}")
    for k, n in vistos.items():
        if n > 1:
            av.append(f"jogo repetido: {k[0]} {k[1]} {sorted(k[2])} x{n}")
    for k, n in dia.items():
        if n > 1:
            av.append(f"clube com {n} jogos no dia: {k}")
    nomes = set()
    for p in part:
        nomes.update([p["mandante"], p["visitante"]])
    for r in cf:
        nomes.add(r["clube"])
    for n in nomes:
        if n.isdigit() or "�" in n or "Ã" in n:
            av.append(f"nome estranho: {n!r}")
    for t, e in ed.items():
        if e.get("vice") and not e.get("campeao"):
            av.append(f"vice sem campeão (D-31): {t}")
    return av


def main():
    base, atual = sys.argv[1], sys.argv[2]
    saida = open(sys.argv[3], "w", encoding="utf-8") if len(sys.argv) > 3 else sys.stdout
    rb, pb, cfb = resumo(base)
    ra, pa, cfa = resumo(atual)
    p = lambda *a: print(*a, file=saida)
    cl_b = {r["clube"] for r in ler(base, "clubes.csv")}
    cl_a = {r["clube"] for r in ler(atual, "clubes.csv")}
    p(f"clubes.csv: {len(cl_b)} -> {len(cl_a)}; sumidos: {sorted(cl_b - cl_a)}; novos: {sorted(cl_a - cl_b)}")
    p(f"partidas: {len(pb)} -> {len(pa)}; classificacao: {len(cfb)} -> {len(cfa)}")
    p(f"artilheiros: {len(ler(base, 'artilheiros.csv'))} -> {len(ler(atual, 'artilheiros.csv'))}; "
      f"gols: {len(ler(base, 'gols.csv'))} -> {len(ler(atual, 'gols.csv'))}")
    p("\n== por edição (só o que mudou) ==")
    for t in sorted(set(rb) | set(ra)):
        b, a = rb.get(t), ra.get(t)
        if not b or not a:
            p(f"{t}: edição {'nova' if a else 'sumida'}")
            continue
        dif = []
        for c in ("campeao", "vice", "terceiro", "jogos", "gols", "n_classif", "vazias", "dmin", "dmax", "pv", "ncl_ed"):
            if b[c] != a[c]:
                dif.append(f"{c} {b[c]!r}->{a[c]!r}")
        sum_c = b["clubes"] - a["clubes"]; nov_c = a["clubes"] - b["clubes"]
        if sum_c or nov_c:
            dif.append(f"clubes sumidos {sorted(sum_c)} novos {sorted(nov_c)}")
        rs = b["rebaixados"] - a["rebaixados"]; rn = a["rebaixados"] - b["rebaixados"]
        if rs or rn:
            dif.append(f"rebaixados sumidos {sorted(rs)} novos {sorted(rn)}")
        if dif:
            p(f"{t}: " + "; ".join(dif))
    # jogos: diferença por chave (com nomes atuais; clube renomeado aparece como troca)
    kb = Counter(chave(x) for x in pb); ka = Counter(chave(x) for x in pa)
    so_b = kb - ka; so_a = ka - kb
    p(f"\n== jogos: {sum(so_b.values())} só na base, {sum(so_a.values())} só no atual (chave temporada+data+clubes+placar) ==")
    for k in sorted(so_b):
        p("  - " + " | ".join(k))
    for k in sorted(so_a):
        p("  + " + " | ".join(k))
    # classificação: linhas que mudaram números ou situação
    def ck(r):
        return (r["temporada"], r["posicao"])
    cb = {ck(r): r for r in cfb}; ca = {ck(r): r for r in cfa}
    p("\n== classificação: linhas que mudaram ==")
    for k in sorted(set(cb) | set(ca)):
        b, a = cb.get(k), ca.get(k)
        if not b or not a:
            p(f"  {k}: {'nova' if a else 'sumida'} {(a or b)['clube']}")
            continue
        dif = [f"{c} {b[c]!r}->{a[c]!r}" for c in ("clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
               "gols_contra", "pontos", "ajuste_pontos", "situacao") if b[c] != a[c]]
        if dif:
            p(f"  {k[0]} {k[1]}º {a['clube']}: " + "; ".join(dif))
    ed_a = {r["temporada"]: r for r in ler(atual, "edicoes.csv")}
    p("\n== varredura no pacote atual ==")
    for x in varredura(pa, cfa, ed_a):
        p("  " + x)


if __name__ == "__main__":
    main()
