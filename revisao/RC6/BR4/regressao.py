"""RC5 / BR1 - regressao: pacote de 10/12 (773deb0b) x pacote atual, por edicao; e varreduras simples no pacote atual.
So leitura. Uso: python -I revisao/RC6/BR4/regressao.py [slug ...]
Grava revisao/RC6/BR4/regressao_<slug>.txt e imprime o resumo."""
import csv, io, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[3]
AQUI = Path(__file__).resolve().parent
REF = "773deb0b"
SLUGS = [a for a in sys.argv[1:] if a.startswith("bra-")] or ["bra-rj-1", "bra-rs-1", "bra-pr-1", "bra-mg-1", "bra-sc-1", "bra-go-1"]


def ler_git(slug, arq):
    try:
        t = subprocess.run(["git", "show", f"{REF}:data/coleta/{slug}/pacote/{arq}"], cwd=RAIZ, capture_output=True,
                           check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))


def ler_atual(slug, arq):
    p = RAIZ / "data/coleta" / slug / "pacote" / arq
    if not p.exists():
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def num(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return 0


def fora_janela(data, ed):
    if not data:
        return False
    a = num(data[:4])
    ai, af = num(ed.get("ano_inicio")), num(ed.get("ano_fim"))
    if not ai:
        ai = af = num(ed["temporada"][:4])
    m = num(data[5:7])
    if ai <= a <= af:
        return False
    if a == af + 1 and m <= 4:
        return False
    if a == ai - 1 and m >= 10:
        return False
    return True


def resumo(ler, slug):
    eds = {e["temporada"]: e for e in ler(slug, "edicoes.csv")}
    part = ler(slug, "partidas.csv")
    cf = ler(slug, "classificacao_final.csv")
    clubes = {c["clube"] for c in ler(slug, "clubes.csv")}
    R = {}
    for t, e in eds.items():
        R[t] = dict(campeao=e.get("campeao", ""), vice=e.get("vice", ""), terceiro="", jogos=0, gols=0, ncf=0,
                    vazias=0, fora=0, clubes=set(), cf_vice="", oficial=e.get("oficial", ""))
    for p in part:
        t = p["temporada"]
        r = R.setdefault(t, dict(campeao="", vice="", terceiro="", jogos=0, gols=0, ncf=0, vazias=0, fora=0,
                                 clubes=set(), cf_vice="", oficial=""))
        r["jogos"] += 1
        r["gols"] += num(p["gols_mandante"]) + num(p["gols_visitante"])
        if not p["data"]:
            r["vazias"] += 1
        elif fora_janela(p["data"], eds.get(t, {"temporada": t})):
            r["fora"] += 1
        r["clubes"].update([p["mandante"], p["visitante"]])
    for c in cf:
        r = R.get(c["temporada"])
        if not r:
            continue
        r["ncf"] += 1
        if c["posicao"] == "3":
            r["terceiro"] = c["clube"]
        if c["situacao"] == "vice":
            r["cf_vice"] = c["clube"]
    return R, clubes, part, cf, eds


def varrer(slug, part, cf, eds, clubes):
    out = []
    porDia = defaultdict(list)
    for p in part:
        if p["mandante"] == p["visitante"]:
            out.append(f"clube x ele mesmo: {p['temporada']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} [{p['fase']}]")
        if p["data"]:
            porDia[(p["temporada"], p["data"], p["mandante"])].append(p)
            porDia[(p["temporada"], p["data"], p["visitante"])].append(p)
            if p["data"].startswith("0000") or not re.match(r"^\d{4}-\d{2}-\d{2}$", p["data"]):
                out.append(f"data esquisita: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}")
            elif fora_janela(p["data"], eds.get(p["temporada"], {"temporada": p["temporada"]})):
                out.append(f"data fora da temporada: {p['temporada']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} [{p['fase']}]")
    rep = Counter()
    for p in part:
        if p["data"]:
            rep[(p["temporada"], p["data"], frozenset([p["mandante"], p["visitante"]]))] += 1
    for k, n in rep.items():
        if n > 1:
            out.append(f"jogo repetido (mesmo dia, mesmos clubes) x{n}: {k[0]} {k[1]} {' x '.join(sorted(k[2]))}")
    for (t, d, c), js in porDia.items():
        if len(js) > 1:
            pares = {frozenset([j['mandante'], j['visitante']]) for j in js}
            if len(pares) > 1:
                out.append(f"clube 2 jogos no mesmo dia: {t} {d} {c}: " + "; ".join(f"{j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']}" for j in js))
    for t, e in eds.items():
        if e.get("vice") and not e.get("campeao"):
            out.append(f"vice sem campeão (D-31): {t} vice {e['vice']}")
    nomes = set(clubes) | {p["mandante"] for p in part} | {p["visitante"] for p in part} | {c["clube"] for c in cf}
    for n in nomes:
        if re.fullmatch(r"\d+", n or "") or re.search(r"[�▯]|Ã[\x80-\xbf ]|Ã©|Ã£|Ã§|Ã³|Ã¡|Ãº|Ã­|\?\?", n or ""):
            out.append(f"nome suspeito: {n!r}")
    for t in eds:
        if t.startswith("0000"):
            out.append(f"temporada 0000: {t}")
    return out


def main(slug):
    A, ca, pa, cfa, ea = resumo(ler_git, slug)
    B, cb, pb, cfb, eb = resumo(ler_atual, slug)
    L = [f"# {slug}: {REF} x atual", f"edições {len(A)} -> {len(B)}; jogos {len(pa)} -> {len(pb)}; linhas cf {len(cfa)} -> {len(cfb)}"]
    L.append(f"clubes.csv: {len(ca)} -> {len(cb)}; sumiram: {sorted(ca - cb)}; novos: {sorted(cb - ca)}")
    mud = 0
    for t in sorted(set(A) | set(B)):
        a, b = A.get(t), B.get(t)
        if not a or not b:
            L.append(f"{t}: edição {'nova' if b else 'sumiu'}")
            mud += 1
            continue
        d = []
        for k in ("campeao", "vice", "cf_vice", "terceiro", "jogos", "gols", "ncf", "vazias", "fora", "oficial"):
            if a[k] != b[k]:
                d.append(f"{k} {a[k]!r}->{b[k]!r}")
        sa, sb = a["clubes"] - b["clubes"], b["clubes"] - a["clubes"]
        if sa or sb:
            d.append(f"clubes nos jogos -{sorted(sa)} +{sorted(sb)}")
        if d:
            mud += 1
            L.append(f"{t}: " + " | ".join(d))
    L.append(f"edições com mudança: {mud}")
    L.append("")
    L.append("## Varreduras no pacote atual")
    v = varrer(slug, pb, cfb, eb, cb)
    cnt = Counter(x.split(":")[0] for x in v)
    L.append("contagem: " + str(dict(cnt)))
    L.extend(v)
    (AQUI / f"regressao_{slug}.txt").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(L[0]); print(L[1]); print(L[2][:600]); print(f"edições com mudança: {mud}; varreduras: {dict(cnt)}")


if __name__ == "__main__":
    for s in SLUGS:
        main(s)
