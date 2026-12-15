# RC6 / CC5: regressão pacote 10/12 (773deb0b) x pacote atual, 5 ligas CONCACAF (pan, jam, tri, sur, hai). Só leitura.
import csv, io, subprocess, re, sys
from collections import Counter, defaultdict

LIGAS = ["pan-1", "jam-1", "tri-1", "sur-1", "hai-1"]
BASE = "773deb0b"
SAIDA = "revisao/RC6/CC5/regressao_saida.txt"
DETALHE = "revisao/RC6/CC5/regressao_detalhe.txt"


def ler(slug, arq, rev=None):
    caminho = f"data/coleta/{slug}/pacote/{arq}.csv"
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


RENOMES = {"Nautico": "Nautico de Paramaribo"}


def ren(p):
    p = dict(p)
    for k in ("mandante", "visitante"):
        p[k] = RENOMES.get(p[k], p[k])
    return p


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
        pa[p["temporada"]].append(ren(p))
    clubes = {c["clube"] for c in ler(slug, "clubes", rev)}
    out = {}
    for t in sorted(set(ed) | set(pa) | set(cl)):
        e = ed.get(t, {})
        ps = pa.get(t, [])
        c = cl.get(t, [])
        terc = sorted([x["clube"] for x in c if x["posicao"] == "3"])
        a0, a1 = gi(e.get("ano_inicio")), gi(e.get("ano_fim"))
        fora = []
        for p in ps:
            d = p["data"]
            if d:
                y = gi(d[:4])
                if a0 and (y < a0 or y > a1):
                    fora.append((d, p["mandante"], p["visitante"]))
        out[t] = dict(
            campeao=e.get("campeao", ""), vice=e.get("vice", ""), terceiro="/".join(terc),
            jogos=len(ps), gols=sum(gi(p["gols_mandante"]) + gi(p["gols_visitante"]) for p in ps),
            nclas=len(c), vazias=sum(1 for p in ps if not p["data"]), fora=fora,
            clubes={x["clube"] for x in c} | {p["mandante"] for p in ps} | {p["visitante"] for p in ps},
            jogos_set=Counter((p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"]) for p in ps),
            datas=Counter((p["data"], p["mandante"], p["visitante"]) for p in ps if p["data"]),
        )
    return out, clubes


def varreduras(slug, rev=None):
    ed = {e["temporada"]: e for e in ler(slug, "edicoes", rev)}
    ps = [ren(p) for p in ler(slug, "partidas", rev)]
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
            e = ed.get(p["temporada"], {})
            a0, a1 = gi(e.get("ano_inicio")), gi(e.get("ano_fim"))
            y = gi(p["data"][:4])
            if a0 and (y < a0 or y > a1):
                al.append(f"data fora da temporada: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}")
        for c in (p["mandante"], p["visitante"]):
            if re.fullmatch(r"\d+", c) or "�" in c or "Ã" in c:
                al.append(f"nome estranho: {p['temporada']} {c}")
        if p["data"].startswith("0000"):
            al.append(f"ano 0000: {p['temporada']} {p['mandante']} x {p['visitante']}")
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
    linhas, det = [], []
    for slug in LIGAS:
        a, ca = resumo(slug, BASE)
        b, cb = resumo(slug, None)
        linhas.append(f"===== {slug} =====")
        det.append(f"===== {slug} =====")
        tot = lambda r, k: sum(v[k] for v in r.values())
        linhas.append(f"total: edições {len(a)} -> {len(b)}; jogos {tot(a,'jogos')} -> {tot(b,'jogos')}; gols {tot(a,'gols')} -> {tot(b,'gols')}; "
                      f"datas vazias {tot(a,'vazias')} -> {tot(b,'vazias')}; fora da janela {sum(len(v['fora']) for v in a.values())} -> {sum(len(v['fora']) for v in b.values())}; "
                      f"clubes.csv {len(ca)} -> {len(cb)}")
        if ca - cb:
            linhas.append(f"  clubes.csv sumidos: {sorted(ca - cb)}")
        if cb - ca:
            linhas.append(f"  clubes.csv novos: {sorted(cb - ca)}")
        for t in sorted(set(a) | set(b)):
            x, y = a.get(t), b.get(t)
            if not x or not y:
                linhas.append(f"  {t}: edição {'nova' if y else 'sumiu'}")
                continue
            dif = []
            for k in ("campeao", "vice", "terceiro", "jogos", "gols", "nclas", "vazias"):
                if x[k] != y[k]:
                    dif.append(f"{k} {x[k]!r}->{y[k]!r}")
            if len(x["fora"]) != len(y["fora"]):
                dif.append(f"fora da janela {len(x['fora'])}->{len(y['fora'])} {y['fora'][:3]}")
            if x["clubes"] != y["clubes"]:
                dif.append(f"clubes -{sorted(x['clubes']-y['clubes'])} +{sorted(y['clubes']-x['clubes'])}")
            # jogos (placar) sumidos/novos, ignorando data e fase
            sum_j = x["jogos_set"] - y["jogos_set"]
            nov_j = y["jogos_set"] - x["jogos_set"]
            if sum_j or nov_j:
                dif.append(f"jogos sumidos {sum(sum_j.values())} novos {sum(nov_j.values())}")
                det.append(f"  {t} jogos sumidos: {sorted(sum_j.elements())[:40]}")
                det.append(f"  {t} jogos novos: {sorted(nov_j.elements())[:40]}")
            # datas: jogos com data em 03/12 que hoje estão sem data
            pares_b = defaultdict(set)
            for (d, m, v) in y["datas"]:
                pares_b[(m, v)].add(d)
            mud = [(d, m, v) for (d, m, v) in x["datas"] if (m, v) in pares_b and d not in pares_b[(m, v)]]
            sem = [(d, m, v) for (d, m, v) in x["datas"] if (m, v) not in pares_b]
            if mud:
                dif.append(f"datas mudadas {len(mud)}")
                det.append(f"  {t} datas mudadas: " + ", ".join(f"{m} x {v} {d}->{'/'.join(sorted(pares_b[(m, v)]))}" for d, m, v in mud[:60]))
            if sem:
                dif.append(f"par com data antes e sem data/ausente agora {len(sem)}")
                det.append(f"  {t} sem data/ausente agora: {sem[:40]}")
            if dif:
                linhas.append(f"  {t}: " + "; ".join(dif))
        al = varreduras(slug)
        al0 = set(varreduras(slug, BASE))
        novos = [x for x in al if x not in al0]
        cont = Counter(x.split(":")[0] for x in al)
        cont0 = Counter(x.split(":")[0] for x in al0)
        linhas.append(f"  varreduras: {len(al0)} em 03/12 -> {len(al)} hoje; por tipo hoje {dict(cont)} (03/12 {dict(cont0)}); novos {len(novos)}:")
        for x in novos:
            linhas.append("    " + x)
        det.append(f"  varreduras que saíram: {len(al0 - set(al))}")
    open(SAIDA, "w", encoding="utf-8").write("\n".join(linhas))
    open(DETALHE, "w", encoding="utf-8").write("\n".join(det))
    print("\n".join(linhas))


main()


# --- RC6: classificação clube a clube (posição, J, pts, situação) e rebaixados, 773deb0b x atual
def classif(slug, rev):
    d = {}
    for c in ler(slug, "classificacao_final", rev):
        d[(c["temporada"], c["clube"])] = c
    return d


def main2():
    out = []
    for slug in LIGAS:
        a, b = classif(slug, BASE), classif(slug, None)
        out.append(f"===== {slug} classificação =====")
        reb_a = {k for k, v in a.items() if "rebaix" in v["situacao"] or "rebaix" in v.get("observacao", "").lower()}
        reb_b = {k for k, v in b.items() if "rebaix" in v["situacao"] or "rebaix" in v.get("observacao", "").lower()}
        out.append(f"  rebaixados (situação ou observação): {len(reb_a)} -> {len(reb_b)}")
        for k in sorted(reb_a - reb_b):
            out.append(f"    PERDEU rebaixado: {k} {b.get(k, {}).get('situacao', 'SUMIU')}")
        for k in sorted(reb_b - reb_a):
            out.append(f"    novo rebaixado: {k} pos {b[k]['posicao']} sit {b[k]['situacao']!r} obs {b[k]['observacao'][:80]!r}")
        for k in sorted(set(a) | set(b)):
            x, y = a.get(k), b.get(k)
            if not x:
                out.append(f"  + {k} pos {y['posicao']} {y['jogos']}j {y['pontos']}p {y['situacao']}")
                continue
            if not y:
                out.append(f"  - {k} pos {x['posicao']} {x['jogos']}j {x['pontos']}p {x['situacao']}")
                continue
            dif = [f"{c} {x[c]!r}->{y[c]!r}" for c in ("posicao", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "ajuste_pontos", "situacao") if x[c] != y[c]]
            if dif:
                out.append(f"  ~ {k}: " + "; ".join(dif))
    open("revisao/RC6/CC5/classificacao_diff.txt", "w", encoding="utf-8").write("\n".join(out))
    print("\n".join(l for l in out if "rebaix" in l or "=====" in l))


main2()
