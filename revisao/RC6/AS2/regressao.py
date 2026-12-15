"""RC6 (subagente AS2): regressão das 5 ligas da Ásia em 3 pacotes: fd10782e (03/12), 773deb0b (10/12, no banco/site
hoje) e o atual. Por temporada: jogos por ano da data, campeão, vice, 3º, jogos, gols, clubes na classificação, datas
vazias, datas fora da janela; jogo a jogo (773deb0b -> atual): data, placar, mando; varreduras no atual. Só leitura.

Uso: python -I revisao/RC6/AS2/regressao.py [slug ...]   (da raiz do projeto)
Saída: revisao/RC6/AS2/regressao_<slug>.txt
"""
from __future__ import annotations

import collections
import csv
import datetime
import io
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
REVS = [("0312", "fd10782e"), ("1012", "773deb0b"), ("atual", None)]
SLUGS = ["jpn-1", "kor-1", "ksa-1", "uae-1", "irn-1"]


def ler(slug, arq, rev=None):
    if rev:
        r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}.csv"], cwd=RAIZ, capture_output=True)
        if r.returncode:
            return []
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
    p = RAIZ / "data" / "coleta" / slug / "pacote" / f"{arq}.csv"
    return list(csv.DictReader(open(p, encoding="utf-8-sig"))) if p.exists() else []


def janela(ed):
    """Janela estrita da temporada: 01/07 do ano de início a 31/08 do ano de fim (ano único: o ano todo)."""
    try:
        ai, af = int(ed["ano_inicio"]), int(ed["ano_fim"])
    except Exception:
        return None
    if ai == af:
        return datetime.date(ai, 1, 1), datetime.date(af, 12, 31)
    return datetime.date(ai, 7, 1), datetime.date(af, 8, 31)


def dt(s):
    try:
        return datetime.date.fromisoformat(s)
    except ValueError:
        return None


def carregar(slug, rev):
    eds = {e["temporada"]: e for e in ler(slug, "edicoes", rev)}
    par = ler(slug, "partidas", rev)
    cla = ler(slug, "classificacao_final", rev)
    clu = {c["clube"] for c in ler(slug, "clubes", rev)}
    por = collections.defaultdict(lambda: {"jogos": 0, "gols": 0, "sem_data": 0, "fora": 0, "cla": 0, "pos3": "",
                                           "anos": collections.Counter()})
    for p in par:
        r = por[p["temporada"]]
        r["jogos"] += 1
        try:
            r["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        if not p["data"]:
            r["sem_data"] += 1
            continue
        r["anos"][p["data"][:4]] += 1
        j = janela(eds.get(p["temporada"], {}))
        d = dt(p["data"])
        if d is None or (j and not j[0] <= d <= j[1]):
            r["fora"] += 1
    for c in cla:
        por[c["temporada"]]["cla"] += 1
        if c["posicao"] == "3":
            por[c["temporada"]]["pos3"] = c["clube"]
    for t, e in eds.items():
        por[t]["campeao"], por[t]["vice"] = e.get("campeao", ""), e.get("vice", "")
    return {"eds": eds, "par": par, "por": por, "clu": clu}


def anos_txt(c):
    return " ".join(f"{a}:{n}" for a, n in sorted(c.items())) or "-"


def mesmo_dia(par):
    dia = collections.defaultdict(list)
    for p in par:
        if p["data"]:
            dia[(p["data"], p["mandante"])].append(p)
            dia[(p["data"], p["visitante"])].append(p)
    return {k: v for k, v in dia.items() if len(v) > 1}


def jogo_a_jogo(a, b, out):
    """Casa jogos por (temporada, par de clubes, fase) em ordem de data/rodada; lista mudanças."""
    def idx(ps):
        d = collections.defaultdict(list)
        for p in ps:
            d[(p["temporada"], frozenset((p["mandante"], p["visitante"])))].append(p)
        return d
    ia, ib = idx(a), idx(b)
    mud = collections.defaultdict(list)
    for k in sorted(set(ia) | set(ib), key=lambda x: (x[0], sorted(x[1]))):
        xa, xb = ia.get(k, []), ib.get(k, [])
        if len(xa) != len(xb):
            mud[k[0]].append(f"nº jogos {sorted(k[1])}: {len(xa)} -> {len(xb)}")
            continue
        sa = sorted(xa, key=lambda p: (p["fase"], p["rodada"], p["id"]))
        sb = sorted(xb, key=lambda p: (p["fase"], p["rodada"], p["id"]))
        for pa, pb in zip(sa, sb):
            difs = []
            if pa["data"] != pb["data"]:
                difs.append(f"data {pa['data'] or '-'} -> {pb['data'] or '-'}")
            if (pa["mandante"], pa["gols_mandante"], pa["gols_visitante"]) != (pb["mandante"], pb["gols_mandante"], pb["gols_visitante"]):
                difs.append(f"placar {pa['mandante']} {pa['gols_mandante']}-{pa['gols_visitante']} {pa['visitante']} -> "
                            f"{pb['mandante']} {pb['gols_mandante']}-{pb['gols_visitante']} {pb['visitante']}")
            if difs:
                mud[k[0]].append(f"{pb['fase']} R{pb['rodada']} {pb['mandante']} x {pb['visitante']}: " + "; ".join(difs))
    return mud


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    for slug in sys.argv[1:] or SLUGS:
        P = {nome: carregar(slug, rev) for nome, rev in REVS}
        out = [f"######## {slug}"]
        for nome, _ in REVS:
            out.append(f"  {nome}: edições {len(P[nome]['eds'])}, jogos {len(P[nome]['par'])}, clubes {len(P[nome]['clu'])}, "
                       f"datas fora da janela {sum(r['fora'] for r in P[nome]['por'].values())}, "
                       f"casos de clube com 2 jogos no mesmo dia {len(mesmo_dia(P[nome]['par']))}")
        out.append("  clubes 1012 -> atual: sumidos " + str(sorted(P['1012']['clu'] - P['atual']['clu']))
                   + "; novos " + str(sorted(P['atual']['clu'] - P['1012']['clu'])))
        out.append("\n  == jogos por ano da data, por temporada (só onde algum dos 3 difere)")
        ts = sorted(set().union(*[P[n]["por"].keys() for n, _ in REVS]))
        for t in ts:
            a0, a1, a2 = (P[n]["por"][t]["anos"] for n in ("0312", "1012", "atual"))
            if not (a0 == a1 == a2):
                marca = "  = igual a 03/12" if a2 == a0 else ("  = igual a 10/12" if a2 == a1 else "  DIFERENTE DOS DOIS")
                out.append(f"  {t}: 03/12 [{anos_txt(a0)}] | 10/12 [{anos_txt(a1)}] | atual [{anos_txt(a2)}]{marca}")
        out.append("\n  == resumo por temporada 10/12 -> atual (só mudanças)")
        campos = ["campeao", "vice", "pos3", "jogos", "gols", "cla", "sem_data", "fora"]
        for t in ts:
            r1, r2 = P["1012"]["por"][t], P["atual"]["por"][t]
            dif = [f"{k}: {r1.get(k)!r} -> {r2.get(k)!r}" for k in campos if str(r1.get(k)) != str(r2.get(k))]
            if dif:
                out.append(f"  {t}: " + "; ".join(dif))
        out.append("\n  == resumo por temporada 03/12 -> atual (campeão, vice, 3º, jogos, cla, sem_data; só mudanças)")
        for t in ts:
            r0, r2 = P["0312"]["por"][t], P["atual"]["por"][t]
            dif = [f"{k}: {r0.get(k)!r} -> {r2.get(k)!r}" for k in ["campeao", "vice", "pos3", "jogos", "cla", "sem_data", "fora"]
                   if str(r0.get(k)) != str(r2.get(k))]
            if dif:
                out.append(f"  {t}: " + "; ".join(dif))
        out.append("\n  == jogo a jogo 10/12 -> atual")
        mud = jogo_a_jogo(P["1012"]["par"], P["atual"]["par"], out)
        for t in sorted(mud):
            out.append(f"  {t}: {len(mud[t])} mudanças")
            for m in mud[t][:12]:
                out.append(f"      {m}")
            if len(mud[t]) > 12:
                out.append(f"      ... +{len(mud[t]) - 12}")
        # varreduras no atual
        out.append("\n  == varreduras no pacote atual")
        par, eds = P["atual"]["par"], P["atual"]["eds"]
        for p in par:
            if p["mandante"] == p["visitante"]:
                out.append(f"    clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']}")
        rep = collections.Counter((p["temporada"], p["data"], p["mandante"], p["visitante"]) for p in par if p["data"])
        for k, n in rep.items():
            if n > 1:
                out.append(f"    jogo repetido: {k} x{n}")
        md1 = mesmo_dia(P["1012"]["par"])
        for (d, c), ps in sorted(mesmo_dia(par).items()):
            novo = "" if (d, c) in md1 else "  <- NOVO (não havia em 10/12)"
            out.append(f"    2 jogos no mesmo dia: {d} {c}: " + " | ".join(
                f"{p['temporada']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} ({p['fase']} R{p['rodada']})"
                for p in ps) + novo)
        for (d, c) in sorted(set(md1) - set(mesmo_dia(par))):
            out.append(f"    (saiu desde 10/12: 2 jogos no mesmo dia {d} {c})")
        for t, e in eds.items():
            if e.get("vice") and not e.get("campeao"):
                out.append(f"    vice sem campeão: {t}")
            if "0000" in (e.get("ano_inicio", ""), e.get("ano_fim", "")):
                out.append(f"    ano 0000: {t}")
        fora1 = {(p["temporada"], p["mandante"], p["visitante"], p["data"]) for p in P["1012"]["par"]}
        for p in par:
            if not p["data"]:
                continue
            d, j = dt(p["data"]), janela(eds.get(p["temporada"], {}))
            if d is None:
                out.append(f"    data inválida: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}")
            elif j and not j[0] <= d <= j[1]:
                novo = "" if (p["temporada"], p["mandante"], p["visitante"], p["data"]) in fora1 else "  <- data nova"
                out.append(f"    fora da janela (01/07 a 31/08): {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']} ({p['fase']}){novo}")
        nomes = P["atual"]["clu"] | {p["mandante"] for p in par} | {p["visitante"] for p in par}
        for n in sorted(nomes):
            if re.fullmatch(r"[\d\s]+", n) or re.search(r"[�Ãâ\u0080-\u009f]", n):
                out.append(f"    nome estranho: {n!r}")
        for n in sorted(({p["mandante"] for p in par} | {p["visitante"] for p in par}) - P["atual"]["clu"]):
            out.append(f"    clube do jogo fora do clubes.csv: {n!r}")
        txt = "\n".join(out)
        (Path(__file__).parent / f"regressao_{slug}.txt").write_text(txt, encoding="utf-8")
        print(txt[:5000])
        print("...")


if __name__ == "__main__":
    main()
