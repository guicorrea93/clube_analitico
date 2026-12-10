# RC5 / OC: regressão pacote 03/12 (fd10782e) x pacote atual, 9 ligas da Oceania. Só leitura.
import csv, io, subprocess, sys, re
from collections import Counter, defaultdict

LIGAS = ["fij-1", "ncl-1", "nzl-1", "png-1", "sam-1", "tah-1", "sol-1", "van-1", "cok-1"]
BASE = "fd10782e"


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


RENOMES = {"Tauranga City United": "Tauranga City", "Takapuna City": "Takapuna", "Lae FC": "Lae City",
           "Admiralty Palaiau": "Admiralty Island"}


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
    clubes = {c.get("nome") or c.get("clube") or list(c.values())[0] for c in ler(slug, "clubes", rev)}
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
        datas = {(p["data"], p["mandante"], p["visitante"]) for p in ps if p["data"]}
        out[t] = dict(
            campeao=e.get("campeao", ""), vice=e.get("vice", ""), terceiro="/".join(terc),
            jogos=len(ps), gols=sum(gi(p["gols_mandante"]) + gi(p["gols_visitante"]) for p in ps),
            nclas=len(c), vazias=sum(1 for p in ps if not p["data"]), fora=fora,
            clubes={x["clube"] for x in c} | {p["mandante"] for p in ps} | {p["visitante"] for p in ps},
            datas=datas,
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
            al.append(f"2 jogos no mesmo dia: {k[0]} {k[1]} {k[2]}: " + "; ".join(f"{p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} ({p['fase']})" for p in v))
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
    linhas = []
    for slug in LIGAS:
        a, ca = resumo(slug, BASE)
        b, cb = resumo(slug, None)
        linhas.append(f"===== {slug} =====")
        tot = lambda r, k: sum(v[k] for v in r.values())
        linhas.append(f"total: jogos {tot(a,'jogos')} -> {tot(b,'jogos')}; gols {tot(a,'gols')} -> {tot(b,'gols')}; "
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
            if len(x["fora"]) != len(y["fora"]) or set(x["fora"]) != set(y["fora"]):
                dif.append(f"fora da janela {len(x['fora'])}->{len(y['fora'])} {y['fora'][:3]}")
            if x["clubes"] != y["clubes"]:
                dif.append(f"clubes -{sorted(x['clubes']-y['clubes'])} +{sorted(y['clubes']-x['clubes'])}")
            # datas que existiam e sumiram (mesmo par de clubes, data antiga já não aparece em nenhum jogo do par)
            pares_b = defaultdict(set)
            for d, m, v in y["datas"]:
                pares_b[(m, v)].add(d)
            sumiu = [(d, m, v) for d, m, v in x["datas"] if (m, v) in pares_b and d not in pares_b[(m, v)]]
            semdata = [(d, m, v) for d, m, v in x["datas"] if (m, v) not in pares_b]
            if sumiu:
                dif.append(f"datas mudadas {len(sumiu)}: " + ", ".join(f"{m} x {v} {d}->{'/'.join(sorted(pares_b[(m, v)]))}" for d, m, v in sumiu))
            if semdata:
                dif.append(f"par com data antes e sem data/ausente agora {len(semdata)}: {semdata[:4]}")
            if dif:
                linhas.append(f"  {t}: " + "; ".join(dif))
        al = varreduras(slug)
        al0 = set(varreduras(slug, BASE))
        novos = [x for x in al if x not in al0]
        linhas.append(f"  varreduras: {len(al0)} em 03/12 -> {len(al)} hoje; novos {len(novos)}:")
        for x in novos:
            linhas.append("    " + x)
        for x in sorted(al0 - set(al)):
            linhas.append("    (saiu) " + x)
    txt = "\n".join(linhas)
    open("revisao/RC5/OC/regressao_saida.txt", "w", encoding="utf-8").write(txt)
    print(txt)


main()
