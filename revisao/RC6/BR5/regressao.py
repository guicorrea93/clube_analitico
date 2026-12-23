# Regressão RC6/BR5: pacote do commit 773deb0b (10/12) x pacote atual, por edição, nas 12 competições do grupo.
# Uso: python revisao/RC6/BR5/regressao.py  -> revisao/RC6/BR5/regressao_saida.txt
import sys, os, collections, re
sys.path.insert(0, os.path.dirname(__file__))
from pacotes import ler, num, SLUGS, BASE, RAIZ

SAIDA = os.path.join(os.path.dirname(__file__), "regressao_saida.txt")


def resumo(slug, commit):
    ed = {e["temporada"]: e for e in ler(slug, "edicoes", commit)}
    cl = collections.defaultdict(dict)
    ncl = collections.Counter()
    for c in ler(slug, "classificacao_final", commit):
        ncl[c["temporada"]] += 1
        pos = num(c["posicao"])
        if pos in (1, 2, 3) and pos not in cl[c["temporada"]]:
            cl[c["temporada"]][pos] = c["clube"]
    jog = collections.Counter(); gols = collections.Counter(); vaz = collections.Counter(); fora = collections.Counter()
    for p in ler(slug, "partidas", commit):
        t = p["temporada"]; jog[t] += 1
        gols[t] += (num(p["gols_mandante"]) or 0) + (num(p["gols_visitante"]) or 0)
        if not p["data"]:
            vaz[t] += 1
        else:
            e = ed.get(t)
            if e:
                a0, a1 = num(e["ano_inicio"]), num(e["ano_fim"])
                y = num(p["data"][:4])
                if a0 and a1 and y is not None and not (a0 <= y <= a1):
                    fora[t] += 1
    clubes = {c["clube"] for c in ler(slug, "clubes", commit)}
    art = collections.defaultdict(list)
    for a in ler(slug, "artilheiros", commit):
        art[a["temporada"]].append((a["jogador"], a["gols"]))
    out = {}
    for t in set(ed) | set(jog) | set(ncl):
        e = ed.get(t, {})
        out[t] = dict(campeao=e.get("campeao", ""), vice=e.get("vice", ""), co=e.get("co_campeao", ""),
                      p1=cl[t].get(1, ""), p2=cl[t].get(2, ""), p3=cl[t].get(3, ""), jogos=jog[t], gols=gols[t],
                      ncl=ncl[t], vazias=vaz[t], fora=fora[t], ano=(e.get("ano_inicio"), e.get("ano_fim")),
                      art=sorted(art[t]))
    return out, clubes


def main():
    linhas = []
    tot = collections.Counter()
    for slug in SLUGS:
        a, ca = resumo(slug, BASE)
        b, cb = resumo(slug, None)
        linhas.append(f"===== {slug}: edições {len(a)} -> {len(b)}; jogos {sum(x['jogos'] for x in a.values())} -> "
                      f"{sum(x['jogos'] for x in b.values())}; clubes {len(ca)} -> {len(cb)}")
        for t in sorted(set(a) | set(b)):
            x, y = a.get(t), b.get(t)
            if x is None:
                linhas.append(f"  {t}: EDIÇÃO NOVA ({y['jogos']} jogos, campeão {y['campeao']})"); continue
            if y is None:
                linhas.append(f"  {t}: EDIÇÃO SUMIU"); continue
            dif = []
            for k in ("campeao", "vice", "co", "p1", "p2", "p3", "jogos", "gols", "ncl", "vazias", "fora", "ano", "art"):
                if x[k] != y[k]:
                    if k == "art":
                        dif.append(f"art {x[k]} -> {y[k]}")
                    else:
                        dif.append(f"{k} {x[k]!r} -> {y[k]!r}")
                    tot[(slug, k)] += 1
            if dif:
                linhas.append(f"  {t}: " + "; ".join(dif))
        novos = sorted(cb - ca); sum_ = sorted(ca - cb)
        if novos:
            linhas.append(f"  clubes novos: {novos}")
        if sum_:
            linhas.append(f"  clubes sumidos: {sum_}")
    linhas.append("")
    linhas.append("TOTAIS (competição, campo): " + ", ".join(f"{s} {k} {n}" for (s, k), n in sorted(tot.items())))
    with open(SAIDA, "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
