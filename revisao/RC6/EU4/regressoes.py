# RC6 / EU4: regressões entre o pacote de 773deb0b (banco e site de hoje) e o pacote atual, ligas da coleta Europa.
# Uso: python -I revisao/RC6/EU4/regressoes.py [slug ...]   (rodar da raiz do projeto)
# Compara por edição: campeão, vice, 3º, jogos, gols, clubes na classificação, datas vazias/fora da janela/impossíveis,
# rebaixados, ajuste_pontos; jogo a jogo (chave temporada+fase+mandante+visitante+ordem): data, placar, rodada,
# resultado_especial; gols com autor (contagem por edição); arquivos inteiros que mudaram.
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, io, subprocess, re, collections, datetime

BASE = "773deb0b"
SLUGS = sys.argv[1:] or ["aut-1", "cze-1", "den-1", "esp-1", "fra-1", "gdr-1", "ger-1", "gre-1", "ita-1", "ned-1",
                         "nor-1", "pol-1", "por-1", "sui-1", "tur-1"]
ARQS = ["edicoes.csv", "partidas.csv", "classificacao_final.csv", "clubes.csv", "gols.csv", "cartoes.csv",
        "artilheiros.csv", "fases.csv", "tabelas_publicadas.csv", "conferencia.csv", "classificacao_rodada.csv"]


def ler_old(slug, arq):
    try:
        t = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}"], capture_output=True,
                           check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))


def ler_new(slug, arq):
    try:
        with open(f"data/coleta/{slug}/pacote/{arq}", encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        return []


def gi(x):
    try:
        return int(x)
    except Exception:
        return 0


def janela(ed):
    a, b = gi(ed.get("ano_inicio")), gi(ed.get("ano_fim"))
    if not a:
        t = ed["temporada"]
        a = int(t[:4]); b = a + 1 if "/" in t else a
    if b > a:
        return datetime.date(a, 6, 1), datetime.date(b, 8, 31)
    return datetime.date(a, 1, 1), datetime.date(a, 12, 31)


def chaves_jogos(pa):
    cont = collections.Counter(); out = {}
    for p in pa:
        k = (p["temporada"], p.get("fase", ""), p["mandante"], p["visitante"])
        cont[k] += 1
        out[k + (cont[k],)] = p
    return out


def resumo(slug, ler):
    eds = {e["temporada"]: e for e in ler(slug, "edicoes.csv")}
    cl = ler(slug, "classificacao_final.csv")
    pa = ler(slug, "partidas.csv")
    go = ler(slug, "gols.csv")
    pid_t = {p["id"]: p["temporada"] for p in pa}
    r = {}

    def novo():
        return dict(campeao="", vice="", terceiro="", jogos=0, gols=0, clubes_cl=0, datas_vazias=0, fora_janela=0,
                    impossivel=0, rebaixados="", ajustes="", gols_autor=0, clubes=set())
    for t, e in eds.items():
        r[t] = novo(); r[t]["campeao"] = e.get("campeao", ""); r[t]["vice"] = e.get("vice", "")
    reb = collections.defaultdict(list); aj = collections.defaultdict(list)
    for c in cl:
        t = c["temporada"]
        r.setdefault(t, novo())
        r[t]["clubes_cl"] += 1
        r[t]["clubes"].add(c["clube"])
        if c["posicao"] == "3" and not r[t]["terceiro"]:
            r[t]["terceiro"] = c["clube"]
        if "rebaix" in (c.get("situacao") or ""):
            reb[t].append(c["clube"])
        if gi(c.get("ajuste_pontos")):
            aj[t].append(f"{c['clube']} {c['ajuste_pontos']}")
    for t in r:
        r[t]["rebaixados"] = "|".join(sorted(reb[t])); r[t]["ajustes"] = "|".join(sorted(aj[t]))
    for p in pa:
        t = p["temporada"]
        r.setdefault(t, novo())
        x = r[t]
        x["jogos"] += 1
        x["gols"] += gi(p["gols_mandante"]) + gi(p["gols_visitante"])
        x["clubes"].add(p["mandante"]); x["clubes"].add(p["visitante"])
        d = p["data"]
        if not d:
            x["datas_vazias"] += 1
            continue
        try:
            dd = datetime.date.fromisoformat(d)
        except ValueError:
            x["impossivel"] += 1
            continue
        if t in eds:
            i, f = janela(eds[t])
            if not (i <= dd <= f):
                x["fora_janela"] += 1
    for g in go:
        t = pid_t.get(g["partida_id"])
        if t in r and g.get("jogador"):
            r[t]["gols_autor"] += 1
    return r


def varrer(slug):
    out = []
    eds = {e["temporada"]: e for e in ler_new(slug, "edicoes.csv")}
    pa = ler_new(slug, "partidas.csv")
    vist = collections.Counter(); dia = collections.defaultdict(list)
    for p in pa:
        m, v, d = p["mandante"], p["visitante"], p["data"]
        if m == v:
            out.append(f"clube contra ele mesmo: {p['temporada']} {d} {m} x {v}")
        if d:
            vist[(d, m, v)] += 1
            dia[(d, m)].append(f"{m}x{v}"); dia[(d, v)].append(f"{m}x{v}")
            if d.startswith("0000"):
                out.append(f"ano 0000: {p['temporada']} {d} {m} x {v}")
        for n in (m, v):
            if re.fullmatch(r"\d+", n) or "�" in n or "Ã" in n or re.search(r"[\x80-\x9f]", n):
                out.append(f"nome estranho: {p['temporada']} {n!r}")
    for k, n in vist.items():
        if n > 1:
            out.append(f"jogo repetido: {k} x{n}")
    dois = [(d, c, js) for (d, c), js in dia.items() if len(js) > 1]
    for e in eds.values():
        if e.get("vice") and not e.get("campeao"):
            out.append(f"vice sem campeão (D-31): {e['temporada']} vice={e['vice']}")
    for arq in ("gols.csv", "cartoes.csv"):
        for g in ler_new(slug, arq):
            j = g.get("jogador", "")
            if re.search(r"[\x80-\x9f�]|Ã.|^\(|\d{2}", j):
                out.append(f"jogador estranho ({arq}): {j!r} {g.get('clube')}")
    return out, dois


def main():
    for slug in SLUGS:
        print(f"\n######## {slug}")
        mud = []
        for arq in ARQS:
            o, n = ler_old(slug, arq), ler_new(slug, arq)
            so = collections.Counter(tuple(sorted(x.items())) for x in o)
            sn = collections.Counter(tuple(sorted(x.items())) for x in n)
            if so != sn:
                mud.append(f"{arq} ({len(o)}->{len(n)} linhas; -{sum((so - sn).values())} +{sum((sn - so).values())})")
        print("arquivos mudados:", "; ".join(mud) or "nenhum")
        o, n = resumo(slug, ler_old), resumo(slug, ler_new)
        co, cn = set(), set()
        for t in o: co |= o[t]["clubes"]
        for t in n: cn |= n[t]["clubes"]
        if co - cn: print("clubes sumidos:", sorted(co - cn))
        if cn - co: print("clubes novos:", sorted(cn - co))
        tot = collections.Counter()
        for t in sorted(set(o) | set(n)):
            a, b = o.get(t), n.get(t)
            if a is None or b is None:
                print(f"  {t}: edição {'nova' if a is None else 'sumiu'}")
                continue
            dif = []
            for k in ("campeao", "vice", "terceiro", "jogos", "gols", "clubes_cl", "datas_vazias", "fora_janela",
                      "impossivel", "rebaixados", "ajustes", "gols_autor"):
                if a[k] != b[k]:
                    dif.append(f"{k} {a[k]!r}->{b[k]!r}")
                    tot[k] += 1
            sa, sb = a["clubes"] - b["clubes"], b["clubes"] - a["clubes"]
            if sa or sb:
                dif.append(f"clubes -{sorted(sa)} +{sorted(sb)}")
            if dif:
                print(f"  {t}: " + "; ".join(dif))
        print("  edições com mudança por campo:", dict(tot))
        ks = ("jogos", "gols", "datas_vazias", "fora_janela", "impossivel", "gols_autor")
        print("  totais antes:", {k: sum(o[t][k] for t in o) for k in ks})
        print("  totais agora:", {k: sum(n[t][k] for t in n) for k in ks})
        # jogo a jogo
        jo, jn = chaves_jogos(ler_old(slug, "partidas.csv")), chaves_jogos(ler_new(slug, "partidas.csv"))
        cmp = collections.Counter(); ex = collections.defaultdict(list)
        for k in sorted(set(jo) | set(jn)):
            a, b = jo.get(k), jn.get(k)
            if a is None or b is None:
                cmp["novo" if a is None else "sumiu"] += 1
                p = a or b
                ex["novo" if a is None else "sumiu"].append(f"{k[0]} {p['data']} {k[2]} {p['gols_mandante']}-{p['gols_visitante']} {k[3]}")
                continue
            for c in ("data", "gols_mandante", "gols_visitante", "rodada", "resultado_especial", "publico", "hora",
                      "observacao", "fonte"):
                if (a.get(c) or "") != (b.get(c) or ""):
                    cmp[c] += 1
                    ex[c].append(f"{k[0]} {k[2]} x {k[3]}: {a.get(c)!r}->{b.get(c)!r}")
        print("  jogo a jogo:", dict(cmp))
        for c, l in ex.items():
            for x in l[:8]:
                print(f"    [{c}] {x}")
            if len(l) > 8:
                print(f"    [{c}] ... +{len(l) - 8}")
        v, dois = varrer(slug)
        print(f"  VARREDURA: {len(v)} itens; clube com 2 jogos no mesmo dia: {len(dois)}")
        for x in v[:30]:
            print("   ", x)
        for d, c, js in sorted(dois)[:15]:
            print(f"    2 jogos/dia: {d} {c} {js}")


if __name__ == "__main__":
    main()
