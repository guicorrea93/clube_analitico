# RC6 / OC11 (29/12): regressão base do site (por liga) x pacote no commit 16520fc98 e, à parte, 16520fc98^ x 16520fc98.
# Copiado de revisao/RC6/OC8/regressao.py. Só leitura. python -I revisao/RC6/OC11/oc11_regressao.py
# mexidas pelas partes 1 e 6. Só leitura. Copiado de revisao/RC6/OC2/regressao.py; partidas por (temporada, fonte_id).
import csv, io, subprocess, re
from collections import Counter, defaultdict

LIGAS_VELHO = ["asa-1","asa-2","asa-copa","cok-1","cok-copa","fij-1","fij-2","fij-copa","kir-1","ncl-1","ncl-2","ncl-copa","nzl-1","nzl-2","nzl-copa","png-1","sam-1","sam-2","sam-copa","sol-1","sol-copa","tah-1","tah-2","tah-copa","tga-1","tga-2","tga-copa","tuv-1","tuv-copa","van-1","van-2"]
import sys
sys.path.insert(0, "revisao/RC6/OC11")
from oc11_datas import BASE as BASES  # noqa: E402
LIGAS = list(BASES)
CUR = "16520fc98"
BASE = None
SAIDA = "revisao/RC6/OC11/oc11_regressao_saida.txt"


def ler(slug, arq, rev=None):
    caminho = f"data/coleta/{slug}/pacote/{arq}.csv"
    rev = rev or CUR
    if rev:
        r = subprocess.run(["git", "show", f"{rev}:{caminho}"], capture_output=True)
        if r.returncode:
            return []
        txt = r.stdout.decode("utf-8-sig")
    else:
        try:
            txt = open(caminho, encoding="utf-8-sig").read()
        except FileNotFoundError:
            return []
    return list(csv.DictReader(io.StringIO(txt)))


def gi(x):
    try:
        return int(x)
    except Exception:
        return 0


def resumo(slug, rev):
    ed = {e["temporada"]: e for e in ler(slug, "edicoes", rev)}
    cl = defaultdict(list)
    for c in ler(slug, "classificacao_final", rev):
        cl[c["temporada"]].append(c)
    pa = defaultdict(list)
    for p in ler(slug, "partidas", rev):
        pa[p["temporada"]].append(p)
    out = {}
    for t in sorted(set(ed) | set(pa) | set(cl)):
        e = ed.get(t, {})
        ps = pa.get(t, [])
        c = cl.get(t, [])
        terc = sorted([x["clube"] for x in c if x["posicao"] == "3"])
        a0, a1 = gi(e.get("ano_inicio")), gi(e.get("ano_fim"))
        fora = [(p["data"], p["mandante"], p["visitante"]) for p in ps
                if p["data"] and a0 and not (a0 <= gi(p["data"][:4]) <= a1)]
        out[t] = dict(campeao=e.get("campeao", ""), vice=e.get("vice", ""), terceiro="/".join(terc),
                      jogos=len(ps), gols=sum(gi(p["gols_mandante"]) + gi(p["gols_visitante"]) for p in ps),
                      nclas=len(c), vazias=sum(1 for p in ps if not p["data"]), fora=fora,
                      clubes={x["clube"] for x in c} | {p["mandante"] for p in ps} | {p["visitante"] for p in ps})
    return out


def diff_linhas(slug, arq, chave):
    a = ler(slug, arq, BASE)
    b = ler(slug, arq, None)
    ka = {chave(r): r for r in a}
    kb = {chave(r): r for r in b}
    so_a = [k for k in ka if k not in kb]
    so_b = [k for k in kb if k not in ka]
    mud = defaultdict(list)  # coluna -> [(chave, antes, depois)]
    for k in ka.keys() & kb.keys():
        for col in ka[k]:
            if ka[k].get(col) != kb[k].get(col):
                mud[col].append((k, ka[k].get(col), kb[k].get(col)))
    return len(a), len(b), so_a, so_b, mud


def varreduras(slug, rev=None):
    ed = {e["temporada"]: e for e in ler(slug, "edicoes", rev)}
    ps = ler(slug, "partidas", rev)
    al = []
    vistos = Counter()
    dia = defaultdict(list)
    for p in ps:
        if p["mandante"] == p["visitante"]:
            al.append(f"clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']}")
        if p["data"]:
            k = (p["temporada"], p["data"], frozenset((p["mandante"], p["visitante"])))
            vistos[k] += 1
            for c in (p["mandante"], p["visitante"]):
                dia[(p["temporada"], p["data"], c)].append(p)
        for c in (p["mandante"], p["visitante"]):
            if re.fullmatch(r"\d+", c) or "�" in c or "Ã" in c:
                al.append(f"nome estranho: {p['temporada']} {c}")
        if p["data"].startswith("0000"):
            al.append(f"ano 0000: {p['temporada']} {p['mandante']} x {p['visitante']}")
        if "None" in (p.get("observacao") or "") or "None" in (p.get("gols_texto") or ""):
            al.append(f"texto com None: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}: {p['observacao'][:80]}")
    for k, n in vistos.items():
        if n > 1:
            al.append(f"jogo repetido: {k[0]} {k[1]} {' x '.join(sorted(k[2]))} ({n}x)")
    for k, v in dia.items():
        if len(v) > 1 and len({frozenset((p['mandante'], p['visitante'])) for p in v}) > 1:
            al.append(f"2 jogos no mesmo dia: {k[0]} {k[1]} {k[2]}: " + "; ".join(
                f"{p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} ({p['fase']})" for p in v))
    for t, e in ed.items():
        if e.get("vice") and not e.get("campeao"):
            al.append(f"vice sem campeão (D-31): {t} vice {e['vice']}")
    for c in ler(slug, "clubes", rev):
        for v in c.values():
            if v and ("�" in v or re.fullmatch(r"\d+", v.strip() or "x")):
                al.append(f"clubes.csv estranho: {c}")
                break
    return al


def main():
    global BASE
    L = []
    for slug, b0 in [(s_, BASES[s_]) for s_ in LIGAS] + [(s_ , "16520fc98^") for s_ in LIGAS]:
        BASE = b0
        a, b = resumo(slug, BASE), resumo(slug, None)
        L.append(f"===== {slug} ({BASE} -> {CUR}) =====")
        tot = lambda r, k: sum(v[k] for v in r.values())
        L.append(f"total: edições {len(a)} -> {len(b)}; jogos {tot(a,'jogos')} -> {tot(b,'jogos')}; gols {tot(a,'gols')} -> {tot(b,'gols')}; "
                 f"datas vazias {tot(a,'vazias')} -> {tot(b,'vazias')}; fora da janela {sum(len(v['fora']) for v in a.values())} -> {sum(len(v['fora']) for v in b.values())}")
        for t in sorted(set(a) | set(b)):
            x, y = a.get(t), b.get(t)
            if not x or not y:
                L.append(f"  {t}: edição {'nova' if y else 'sumiu'}" + (f" (campeão {y['campeao']}, vice {y['vice']}, {y['jogos']} jogos, {y['gols']} gols, {y['nclas']} na classificação)" if y else ""))
                continue
            dif = [f"{k} {x[k]!r}->{y[k]!r}" for k in ("campeao", "vice", "terceiro", "jogos", "gols", "nclas", "vazias") if x[k] != y[k]]
            if set(x["fora"]) != set(y["fora"]):
                dif.append(f"fora da janela {len(x['fora'])}->{len(y['fora'])} {y['fora'][:3]}")
            if x["clubes"] != y["clubes"]:
                dif.append(f"clubes -{sorted(x['clubes']-y['clubes'])} +{sorted(y['clubes']-x['clubes'])}")
            if dif:
                L.append(f"  {t}: " + "; ".join(dif))
        # diff linha a linha
        for arq, chave in [("partidas", lambda r: (r["temporada"], r["fonte_id"] or r["id"])),
                           ("edicoes", lambda r: r["temporada"]),
                           ("classificacao_final", lambda r: (r["temporada"], r["clube"])),
                           ("tabelas_publicadas", lambda r: (r["temporada"], r["fase"], r["grupo"], r["nome_fonte"])),
                           ("clubes", lambda r: r["clube"]),
                           ("artilheiros", lambda r: (r["temporada"], r["jogador"], r["clube"])),
                           ("conferencia", lambda r: r["temporada"]),
                           ("fases", lambda r: (r["temporada"], r["ordem"]))]:
            na, nb, so_a, so_b, mud = diff_linhas(slug, arq, chave)
            if not (so_a or so_b or mud):
                continue
            L.append(f"  [{arq}] linhas {na} -> {nb}; saíram {len(so_a)}; entraram {len(so_b)}; mudaram: " +
                     ", ".join(f"{c} {len(v)}" for c, v in sorted(mud.items())))
            if so_a:
                L.append(f"     saíram (amostra): {so_a[:6]}")
            if so_b and arq != "partidas":
                L.append(f"     entraram (amostra): {so_b[:6]}")
            if so_b and arq == "partidas":
                L.append(f"     entraram: temporadas {Counter(k[0] for k in so_b)}")
            for c, v in sorted(mud.items()):
                for k, x0, y0 in v[:40 if c in ('data', 'mandante', 'visitante', 'gols_mandante', 'gols_visitante', 'campeao', 'vice', 'clube', 'posicao') else 6]:
                    L.append(f"     {c} {k}: {x0!r} -> {y0!r}"[:300])
        # gols por partida
        ga = Counter(g["partida_id"] for g in ler(slug, "gols", BASE))
        gb = Counter(g["partida_id"] for g in ler(slug, "gols", None))
        dg = {k: (ga[k], gb[k]) for k in set(ga) | set(gb) if ga[k] != gb[k]}
        if dg:
            L.append(f"  [gols] {sum(ga.values())} -> {sum(gb.values())}; partidas com nº de gols mudado {len(dg)}: {sorted(dg.items())[:12]}")
        al = varreduras(slug)
        al0 = set(varreduras(slug, BASE))
        novos = [x for x in al if x not in al0]
        L.append(f"  varreduras: {len(al0)} na base -> {len(al)} no commit; novos {len(novos)}:")
        L += ["    " + x for x in novos]
        L += ["    (saiu) " + x for x in sorted(al0 - set(al))]
    txt = "\n".join(L)
    open(SAIDA, "w", encoding="utf-8").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
