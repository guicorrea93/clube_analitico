"""RC5 / SA2: compara o pacote de 03/12 (fd10782e) com o atual, por edição, e faz varreduras simples.
Uso: python revisao/RC5/SA2/regressoes.py  (da raiz do projeto). Só leitura.
"""
import csv, io, subprocess, sys, collections, re, os

COMPS = ["bol-1", "ven-1", "arg-2", "col-2", "ecu-2", "uru-2", "arg-copa", "chi-copa", "col-copa",
         "ecu-copa", "par-copa", "uru-copa", "ven-copa"]
BASE = "fd10782e"
OUT = os.path.join("revisao", "RC5", "SA2")


def ler_git(slug, arq):
    try:
        t = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}"], capture_output=True,
                           check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))


def ler_atual(slug, arq):
    p = f"data/coleta/{slug}/pacote/{arq}"
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def resumo(ed, cl, pa, clubes):
    r = {}
    for e in ed:
        t = e["temporada"]
        r[t] = dict(campeao=e.get("campeao", ""), vice=e.get("vice", ""), ano_i=e.get("ano_inicio", ""),
                    ano_f=e.get("ano_fim", ""), oficial=e.get("oficial", ""), terceiro="", jogos=0, gols=0,
                    ncl=0, datas_vazias=0, fora=0, clubes=set())
    for c in cl:
        t = c["temporada"]
        r.setdefault(t, dict(campeao="", vice="", ano_i="", ano_f="", oficial="", terceiro="", jogos=0, gols=0,
                             ncl=0, datas_vazias=0, fora=0, clubes=set()))
        r[t]["ncl"] += 1
        r[t]["clubes"].add(c["clube"])
        if c["posicao"] == "3":
            r[t]["terceiro"] += ("/" if r[t]["terceiro"] else "") + c["clube"]
    for p in pa:
        t = p["temporada"]
        r.setdefault(t, dict(campeao="", vice="", ano_i="", ano_f="", oficial="", terceiro="", jogos=0, gols=0,
                             ncl=0, datas_vazias=0, fora=0, clubes=set()))
        x = r[t]
        x["jogos"] += 1
        try:
            x["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        d = p["data"]
        if not d:
            x["datas_vazias"] += 1
        else:
            y = int(d[:4])
            try:
                ai, af = int(x["ano_i"]), int(x["ano_f"] or x["ano_i"])
                if y < ai or y > af:
                    x["fora"] += 1
            except ValueError:
                pass
        x["clubes"].add(p["mandante"])
        x["clubes"].add(p["visitante"])
    return r


def varrer(slug, pa, ed, cl, clubes, saida):
    probs = []
    porjogo = collections.Counter()
    pordia = collections.Counter()
    for p in pa:
        if p["mandante"] == p["visitante"]:
            probs.append(f"clube x ele mesmo: {p['temporada']} {p['data']} {p['mandante']}")
        if p["data"]:
            k = (p["temporada"], p["data"], frozenset([p["mandante"], p["visitante"]]))
            porjogo[k] += 1
            for c in (p["mandante"], p["visitante"]):
                pordia[(p["temporada"], p["data"], c)] += 1
    for k, n in porjogo.items():
        if n > 1:
            probs.append(f"jogo repetido: {k[0]} {k[1]} {' x '.join(sorted(k[2]))} ({n})")
    dois = [k for k, n in pordia.items() if n > 1]
    for k in dois[:40]:
        probs.append(f"clube com {pordia[k]} jogos no dia: {k[0]} {k[1]} {k[2]}")
    if len(dois) > 40:
        probs.append(f"... mais {len(dois) - 40} casos de clube com 2+ jogos no dia")
    for e in ed:
        if e.get("vice") and not e.get("campeao"):
            probs.append(f"vice sem campeão (D-31): {e['temporada']} vice {e['vice']}")
        for campo in ("temporada", "ano_inicio", "ano_fim"):
            if e.get(campo, "").startswith("0000"):
                probs.append(f"ano 0000: {e['temporada']}")
    nomes = set()
    for p in pa:
        nomes.add(p["mandante"]); nomes.add(p["visitante"])
    for c in cl:
        nomes.add(c["clube"])
    for c in clubes:
        nomes.add(c["clube"])
    for n in sorted(nomes):
        if re.fullmatch(r"[\d\s.]+", n) or "�" in n or "Ã" in n or "Â" in n:
            probs.append(f"nome suspeito: {n!r}")
    cad = {c["clube"] for c in clubes}
    falt = sorted(nomes - cad)
    if falt:
        probs.append(f"clube sem cadastro em clubes.csv: {falt[:20]}")
    for p in pa:
        if p["data"].startswith("0000"):
            probs.append(f"data 0000: {p['id']}")
    return probs


def main():
    linhas = []
    for slug in COMPS:
        ea, ca, pa, ka = (ler_git(slug, a) for a in ("edicoes.csv", "classificacao_final.csv", "partidas.csv",
                                                      "clubes.csv"))
        eb, cb, pb, kb = (ler_atual(slug, a) for a in ("edicoes.csv", "classificacao_final.csv", "partidas.csv",
                                                        "clubes.csv"))
        ra, rb = resumo(ea, ca, pa, ka), resumo(eb, cb, pb, kb)
        linhas.append(f"===== {slug}: edições {len(ea)} -> {len(eb)}; jogos {len(pa)} -> {len(pb)}; "
                      f"linhas class. {len(ca)} -> {len(cb)}; clubes {len(ka)} -> {len(kb)}")
        sa, sb = {c['clube'] for c in ka}, {c['clube'] for c in kb}
        if sa - sb:
            linhas.append(f"  clubes sumidos do cadastro: {sorted(sa - sb)}")
        if sb - sa:
            linhas.append(f"  clubes novos no cadastro: {sorted(sb - sa)}")
        for t in sorted(set(ra) | set(rb)):
            a, b = ra.get(t), rb.get(t)
            if a is None:
                linhas.append(f"  {t}: EDIÇÃO NOVA camp={b['campeao']} vice={b['vice']} jogos={b['jogos']} cl={b['ncl']}")
                continue
            if b is None:
                linhas.append(f"  {t}: EDIÇÃO SUMIU (era camp={a['campeao']} vice={a['vice']} jogos={a['jogos']})")
                continue
            dif = []
            for k in ("campeao", "vice", "terceiro", "jogos", "gols", "ncl", "datas_vazias", "fora", "ano_i",
                      "ano_f", "oficial"):
                if a[k] != b[k]:
                    dif.append(f"{k} {a[k]!r}->{b[k]!r}")
            novos, sum_ = b["clubes"] - a["clubes"], a["clubes"] - b["clubes"]
            if novos:
                dif.append(f"clubes+ {sorted(novos)}")
            if sum_:
                dif.append(f"clubes- {sorted(sum_)}")
            if dif:
                linhas.append(f"  {t}: " + "; ".join(dif))
        linhas.append(f"  -- varreduras ({slug}):")
        for p in varrer(slug, pb, eb, cb, kb, linhas):
            linhas.append("   " + p)
    with open(os.path.join(OUT, "regressoes_saida.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    print(len(linhas), "linhas")


if __name__ == "__main__":
    main()
