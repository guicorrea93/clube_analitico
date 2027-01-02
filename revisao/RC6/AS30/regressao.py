"""Regressão AS30 (02/01/2027, 2ª): compara o pacote de uma liga entre dois commits (só leitura, git show).

Uso: python revisao/RC6/AS30/regressao.py <slug> <commit_base> <commit_novo> [saida.txt]
"""
import csv
import io
import subprocess
import sys
from collections import Counter, defaultdict

RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"


def ler(commit, slug, arq):
    try:
        txt = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"], cwd=RAIZ,
                             capture_output=True, check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return None
    return list(csv.DictReader(io.StringIO(txt)))


def main():
    slug, cb, cn = sys.argv[1:4]
    out = []
    p = out.append
    p(f"# {slug}: base {cb} -> novo {cn}")
    arqs = ["edicoes", "partidas", "classificacao_final", "gols", "cartoes", "artilheiros", "clubes", "fases",
            "tabelas_publicadas", "conferencia", "classificacao_rodada"]
    B = {a: ler(cb, slug, a) for a in arqs}
    N = {a: ler(cn, slug, a) for a in arqs}
    for a in arqs:
        nb = len(B[a]) if B[a] is not None else None
        nn = len(N[a]) if N[a] is not None else None
        p(f"linhas {a}: {nb} -> {nn}")

    # edições
    eb = {r["temporada"]: r for r in B["edicoes"]}
    en = {r["temporada"]: r for r in N["edicoes"]}
    p(f"\n## edicoes: {len(eb)} -> {len(en)}; sumiram {sorted(set(eb)-set(en))}; novas {sorted(set(en)-set(eb))}")
    for t in sorted(set(eb) & set(en)):
        for c in en[t]:
            if eb[t].get(c) != en[t].get(c):
                if c in ("campeao", "vice"):
                    p(f"  !! {t} {c}: {eb[t].get(c)!r} -> {en[t].get(c)!r}")
                elif c == "observacao":
                    p(f"  {t} observacao mudou")
                else:
                    p(f"  {t} {c}: {eb[t].get(c)!r} -> {en[t].get(c)!r}")

    # classificação final
    def porT(rows):
        d = defaultdict(list)
        for r in rows:
            d[r["temporada"]].append(r)
        return d
    cb_ = porT(B["classificacao_final"])
    cn_ = porT(N["classificacao_final"])
    p("\n## classificacao_final")
    for t in sorted(set(cb_) | set(cn_)):
        lb = sorted(cb_.get(t, []), key=lambda r: int(r["posicao"] or 0))
        ln = sorted(cn_.get(t, []), key=lambda r: int(r["posicao"] or 0))
        ob = [r["clube"] for r in lb]
        on = [r["clube"] for r in ln]
        sb = {r["clube"]: r["situacao"] for r in lb}
        sn = {r["clube"]: r["situacao"] for r in ln}
        linhas = []
        if ob[:3] != on[:3]:
            linhas.append(f"  !! top3 {ob[:3]} -> {on[:3]}")
        if ob != on:
            mud = [f"{i+1}:{a}->{b}" for i, (a, b) in enumerate(zip(ob, on)) if a != b]
            linhas.append(f"  ordem muda ({len(ob)}->{len(on)} clubes): " + "; ".join(mud[:30]))
            if set(ob) != set(on):
                linhas.append(f"  clubes sumiram {sorted(set(ob)-set(on))} novos {sorted(set(on)-set(ob))}")
        for c in sorted(set(sb) | set(sn)):
            if sb.get(c) != sn.get(c):
                linhas.append(f"  situacao {c}: {sb.get(c)!r} -> {sn.get(c)!r}")
        # números
        kb = {r["clube"]: r for r in lb}
        for r in ln:
            o = kb.get(r["clube"])
            if o:
                dif = [f"{k}:{o[k]}->{r[k]}" for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                                          "gols_contra", "pontos", "ajuste_pontos") if o.get(k) != r.get(k)]
                if dif:
                    linhas.append(f"  números {r['clube']}: " + ", ".join(dif))
                if o.get("observacao") != r.get("observacao"):
                    linhas.append(f"  obs {r['clube']}: {o.get('observacao')!r} -> {r.get('observacao')!r}")
        if linhas:
            p(f" {t}:")
            out.extend(linhas)

    # partidas
    pb = {r["id"]: r for r in B["partidas"]}
    pn = {r["id"]: r for r in N["partidas"]}
    p(f"\n## partidas {len(pb)} -> {len(pn)}")
    sum_ids = sorted(set(pb) - set(pn))
    nov_ids = sorted(set(pn) - set(pb))
    p(f"  ids sumiram ({len(sum_ids)}): {sum_ids[:40]}")
    p(f"  ids novos ({len(nov_ids)}): {nov_ids[:40]}")
    for i in nov_ids[:40]:
        r = pn[i]
        p(f"    novo {i} {r['data']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']} fase={r['fase']}")
    for i in sum_ids[:40]:
        r = pb[i]
        p(f"    sumiu {i} {r['data']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']}")
    mudou_jogo = []
    cont = Counter()
    exemplos = defaultdict(list)
    for i in sorted(set(pb) & set(pn)):
        a, b = pb[i], pn[i]
        if {a["mandante"], a["visitante"]} != {b["mandante"], b["visitante"]}:
            mudou_jogo.append(i)
            continue
        for c in b:
            if a.get(c) != b.get(c):
                cont[c] += 1
                if len(exemplos[c]) < 12:
                    if c == "observacao":
                        exemplos[c].append(f"{i}: {a.get(c)!r} -> {b.get(c)!r}")
                    else:
                        exemplos[c].append(f"{i} {b['mandante']} x {b['visitante']}: {a.get(c)!r} -> {b.get(c)!r}")
    p(f"  partida_id que mudaram de jogo ({len(mudou_jogo)}): {mudou_jogo[:40]}")
    for c, n in cont.most_common():
        p(f"  campo {c}: {n} jogos mudaram")
        for e in exemplos[c]:
            p(f"      {e}")
    # jogos por chave (temporada, mandante, visitante, data) que sumiram
    def chave(r):
        return (r["temporada"], r["mandante"], r["visitante"], r["data"], r["gols_mandante"], r["gols_visitante"])
    kb = Counter(chave(r) for r in B["partidas"])
    kn = Counter(chave(r) for r in N["partidas"])
    falt = kb - kn
    p(f"  jogos (temporada, clubes, data, placar) da base que não estão no novo: {sum(falt.values())}")
    for k in list(falt)[:20]:
        p(f"      {k}")

    # gols / cartões por partida
    for a in ("gols", "cartoes"):
        if B[a] is None or N[a] is None:
            continue
        gb = Counter(r["partida_id"] for r in B[a])
        gn = Counter(r["partida_id"] for r in N[a])
        dif = [(i, gb[i], gn[i]) for i in set(gb) | set(gn) if gb[i] != gn[i]]
        tb = Counter(tuple(r.values()) for r in B[a])
        tn = Counter(tuple(r.values()) for r in N[a])
        p(f"\n## {a}: {len(B[a])} -> {len(N[a])}; partidas com contagem diferente {len(dif)}; linhas só na base {sum((tb-tn).values())}, só no novo {sum((tn-tb).values())}")
        for x in sorted(dif)[:15]:
            p(f"    {x}")
        # mudança só de nome de jogador
        nomes = Counter()
        for r in (tb - tn):
            pass
        jb = Counter((r["partida_id"], r["minuto"], r["jogador"]) for r in B[a])
        jn = Counter((r["partida_id"], r["minuto"], r["jogador"]) for r in N[a])
        troca = Counter()
        mb = defaultdict(list)
        for (pid, m, j) in (jb - jn):
            mb[(pid, m)].append(j)
        for (pid, m, j) in (jn - jb):
            if mb.get((pid, m)):
                troca[(mb[(pid, m)][0], j)] += 1
        p(f"    trocas de nome (mesmo jogo e minuto): {sum(troca.values())} em {len(troca)} pares")
        for (x, y), n in troca.most_common(25):
            p(f"      {x!r} -> {y!r} ({n})")

    # artilheiros
    ab = {(r["temporada"], r["jogador"], r["clube"]): r for r in B["artilheiros"]}
    an = {(r["temporada"], r["jogador"], r["clube"]): r for r in N["artilheiros"]}
    p(f"\n## artilheiros {len(ab)} -> {len(an)}; sumiram {sorted(set(ab)-set(an))[:20]}; novos {sorted(set(an)-set(ab))[:20]}")
    for k in sorted(set(ab) & set(an)):
        if ab[k]["gols"] != an[k]["gols"]:
            p(f"    gols {k}: {ab[k]['gols']} -> {an[k]['gols']}")
    # clubes
    clb = {r["clube"]: r for r in B["clubes"]}
    cln = {r["clube"]: r for r in N["clubes"]}
    p(f"\n## clubes {len(clb)} -> {len(cln)}; sumiram {sorted(set(clb)-set(cln))}; novos {sorted(set(cln)-set(clb))}")
    for k in sorted(set(clb) & set(cln)):
        if clb[k] != cln[k]:
            p(f"    {k}: mudou {[c for c in cln[k] if clb[k].get(c) != cln[k].get(c)]}")
    # fases, tabelas_publicadas, conferencia
    for a in ("fases", "tabelas_publicadas", "conferencia", "classificacao_rodada"):
        if B[a] is None or N[a] is None:
            continue
        tb = Counter(tuple(r.items()) for r in B[a])
        tn = Counter(tuple(r.items()) for r in N[a])
        so_b = list((tb - tn).elements())
        so_n = list((tn - tb).elements())
        p(f"\n## {a}: linhas só na base {len(so_b)}, só no novo {len(so_n)}")
        for r in so_b[:8]:
            p(f"    - {dict(r)}")
        for r in so_n[:8]:
            p(f"    + {dict(r)}")

    # varreduras simples no novo
    p("\n## varreduras (novo)")
    vs = []
    porDiaClube = Counter()
    rep = Counter()
    for r in N["partidas"]:
        if r["mandante"] == r["visitante"]:
            vs.append(f"clube contra ele mesmo {r['id']}")
        if r["data"]:
            rep[(r["data"], r["mandante"], r["visitante"])] += 1
            porDiaClube[(r["data"], r["mandante"])] += 1
            porDiaClube[(r["data"], r["visitante"])] += 1
            if r["data"].startswith("0000"):
                vs.append(f"ano 0000 {r['id']}")
    for k, n in rep.items():
        if n > 1:
            vs.append(f"jogo repetido {k} x{n}")
    for k, n in porDiaClube.items():
        if n > 1:
            vs.append(f"clube com {n} jogos no dia {k}")
    for t, e in en.items():
        if e.get("vice") and not e.get("campeao"):
            vs.append(f"vice sem campeão {t}")
    for r in N["clubes"]:
        nm = r["clube"]
        if nm.strip().isdigit() or any(ord(ch) < 32 or 0x80 <= ord(ch) <= 0x9f or ch == "\ufffd" for ch in nm):
            vs.append(f"nome estranho {nm!r}")
    if N["gols"]:
        for r in N["gols"]:
            nm = r["jogador"]
            if any(ord(ch) < 32 or 0x80 <= ord(ch) <= 0x9f or ch == "\ufffd" for ch in nm):
                vs.append(f"autor com caractere quebrado {r['partida_id']} {nm!r}")
    p(f"  {len(vs)} achados")
    for v in vs[:40]:
        p("   " + v)
    txt = "\n".join(out)
    if len(sys.argv) > 4:
        with open(sys.argv[4], "w", encoding="utf-8") as f:
            f.write(txt + "\n")
    print(txt[:200000])


if __name__ == "__main__":
    main()
