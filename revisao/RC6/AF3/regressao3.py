"""RC6 (subagente AF3): compara o pacote de 03/12 (fd10782e), o de 11/12 (773deb0b, hoje no banco e no site) e o
atual, por temporada, nas ligas do grupo. Só leitura.

Uso: python -I revisao/RC6/AF3/regressao3.py [slug ...]   (da raiz do projeto)
Saída: revisao/RC6/AF3/reg_<slug>.txt
Por temporada: jogos por ano (fd / 773 / atual), jogos fora da janela, clube com 2 jogos no mesmo dia, campeão, vice,
3º, nº de jogos e de gols, rebaixados, nº de autores; depois, por jogo (temporada + clubes + linha da página):
data, placar e autores que mudaram entre 773deb0b e o atual, e o lixo nos autores.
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
REVS = ["fd10782e", "773deb0b", None]
NOMES = {"fd10782e": "fd", "773deb0b": "773", None: "atual"}
SLUGS = ["egy-1", "tun-1", "alg-1", "sdn-1", "mar-1", "gha-1", "ang-1"]
LIXO = re.compile(r"result stood|revoked|later|date\?|\]|\[|due to|awarded|abandon|match|referee|played|NB\b|"
                  r"inferred|postponed|\?|^\W|\d", re.I)


def ler(slug, arq, rev=None):
    if rev:
        r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}.csv"], cwd=RAIZ, capture_output=True)
        if r.returncode:
            return []
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
    p = RAIZ / "data" / "coleta" / slug / "pacote" / f"{arq}.csv"
    return list(csv.DictReader(open(p, encoding="utf-8-sig"))) if p.exists() else []


def gi(x):
    try:
        return int(x)
    except Exception:
        return None


def janela(e):
    ai, af = gi(e.get("ano_inicio")), gi(e.get("ano_fim"))
    if ai is None or af is None:
        return None
    if ai == af:
        return datetime.date(ai, 1, 1), datetime.date(af, 12, 31)
    return datetime.date(ai, 6, 1), datetime.date(af, 10, 31)


def carrega(slug, rev):
    eds = {e["temporada"]: e for e in ler(slug, "edicoes", rev)}
    par = ler(slug, "partidas", rev)
    cla = ler(slug, "classificacao_final", rev)
    gols = ler(slug, "gols", rev)
    gp = collections.defaultdict(list)
    for g in gols:
        gp[g["partida_id"]].append((g["clube"], g["jogador"], g["minuto"], g["tipo"]))
    por = collections.defaultdict(lambda: {"anos": collections.Counter(), "jogos": 0, "gols": 0, "fora": 0,
                                           "dia2": 0, "autores": 0, "sem_data": 0})
    dia = collections.defaultdict(list)
    for p in par:
        r = por[p["temporada"]]
        r["jogos"] += 1
        r["gols"] += (gi(p["gols_mandante"]) or 0) + (gi(p["gols_visitante"]) or 0)
        r["autores"] += len(gp.get(p["id"], []))
        if not p["data"]:
            r["sem_data"] += 1
            continue
        r["anos"][p["data"][:4]] += 1
        e = eds.get(p["temporada"])
        try:
            d = datetime.date.fromisoformat(p["data"])
        except ValueError:
            r["fora"] += 1
            continue
        j = janela(e) if e else None
        if j and not (j[0] <= d <= j[1]):
            r["fora"] += 1
        dia[(p["temporada"], p["data"], p["mandante"])].append(p)
        dia[(p["temporada"], p["data"], p["visitante"])].append(p)
    for (t, d, c), ps in dia.items():
        if len(ps) > 1:
            por[t]["dia2"] += 1
    pc = collections.defaultdict(list)
    for c in cla:
        pc[c["temporada"]].append(c)
    for t in set(eds) | set(pc):
        cs = sorted(pc.get(t, []), key=lambda c: gi(c["posicao"]) or 999)
        r = por[t]
        e = eds.get(t, {})
        r["campeao"] = e.get("campeao", "")
        r["vice"] = e.get("vice", "")
        r["3o"] = next((c["clube"] for c in cs if c["posicao"] == "3"), "")
        r["rebaixados"] = ",".join(sorted(c["clube"] for c in cs if "rebaix" in c.get("situacao", "")))
        r["n_cla"] = len(cs)
    jogos = {}
    cont = collections.Counter()
    for p in par:
        k = (p["temporada"], p["mandante"], p["visitante"], (p["fonte_id"].split() or [""])[0])
        cont[k] += 1
        jogos[k + (cont[k],)] = (p, sorted(gp.get(p["id"], [])))
    return eds, por, jogos, par, gp, dia


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    slugs = sys.argv[1:] or SLUGS
    for slug in slugs:
        dados = {NOMES[r]: carrega(slug, r) for r in REVS}
        out = []
        e = {n: d[0] for n, d in dados.items()}
        out.append(f"######## {slug}: edições fd {len(e['fd'])} / 773 {len(e['773'])} / atual {len(e['atual'])}; "
                   f"jogos {len(dados['fd'][3])} / {len(dados['773'][3])} / {len(dados['atual'][3])}")
        temps = sorted(set().union(*[d[1].keys() for d in dados.values()]))
        out.append("== por temporada: só as que mudam (fd -> 773 -> atual) e as que hoje têm defeito")
        campos = ["jogos", "gols", "sem_data", "fora", "dia2", "campeao", "vice", "3o", "rebaixados", "n_cla", "autores"]
        tot = collections.Counter()
        for t in temps:
            r = {n: dados[n][1].get(t) for n in dados}
            if any(v is None for v in r.values()):
                out.append(f"  {t}: falta em {[n for n, v in r.items() if v is None]}")
                continue
            lin = []
            for k in campos:
                vs = [r[n].get(k) for n in ("fd", "773", "atual")]
                if len(set(map(str, vs))) > 1:
                    tot[k] += 1
                    lin.append(f"{k}: {vs[0]!r} -> {vs[1]!r} -> {vs[2]!r}")
            an = [dict(sorted(r[n]["anos"].items())) for n in ("fd", "773", "atual")]
            if an[1] != an[2] or an[0] != an[1]:
                tot["anos"] += 1
                lin.append(f"anos: {an[0]} -> {an[1]} -> {an[2]}")
            if r["atual"]["fora"] or r["atual"]["dia2"]:
                lin.append(f"[HOJE fora={r['atual']['fora']} dia2={r['atual']['dia2']}]")
            if lin:
                out.append(f"  {t}: " + "; ".join(lin))
        out.append(f"  temporadas com mudança, por campo: {dict(tot)}")
        # por jogo, 773 -> atual
        j1, j2 = dados["773"][2], dados["atual"][2]
        n = collections.Counter()
        det = collections.defaultdict(list)
        for k in sorted(set(j1) | set(j2)):
            a, b = j1.get(k), j2.get(k)
            if a is None:
                n["jogo_novo"] += 1
                det["jogo_novo"].append(f"{k[0]} {b[0]['data']} {k[1]} {b[0]['gols_mandante']}-{b[0]['gols_visitante']} {k[2]} ({b[0]['resultado_especial']}) {k[3]}")
                continue
            if b is None:
                n["jogo_sumiu"] += 1
                det["jogo_sumiu"].append(f"{k[0]} {a[0]['data']} {k[1]} {a[0]['gols_mandante']}-{a[0]['gols_visitante']} {k[2]} ({a[0]['resultado_especial']}) {k[3]}")
                continue
            pa, pb = a[0], b[0]
            if pa["data"] != pb["data"]:
                n["data"] += 1
                det["data"].append(f"{k[0]} {k[1]} x {k[2]} r{pb['rodada']} {k[3]}: {pa['data']!r} -> {pb['data']!r}")
            if (pa["gols_mandante"], pa["gols_visitante"], pa["resultado_especial"]) != (pb["gols_mandante"], pb["gols_visitante"], pb["resultado_especial"]):
                n["placar"] += 1
                det["placar"].append(f"{k[0]} {pb['data']} {k[1]} x {k[2]}: {pa['gols_mandante']}-{pa['gols_visitante']} {pa['resultado_especial']!r} -> {pb['gols_mandante']}-{pb['gols_visitante']} {pb['resultado_especial']!r}")
            if pa["observacao"] != pb["observacao"]:
                n["obs"] += 1
                det["obs"].append(f"{k[0]} {pb['data']} {k[1]} x {k[2]}: {pa['observacao'][:110]!r} -> {pb['observacao'][:160]!r}")
            if pa["gols_texto"] != pb["gols_texto"]:
                n["gols_texto"] += 1
                det["gols_texto"].append(f"{k[0]} {k[1]} x {k[2]}: {pa['gols_texto'][:120]!r} -> {pb['gols_texto'][:120]!r}")
            if a[1] != b[1]:
                sa, sb = collections.Counter(a[1]), collections.Counter(b[1])
                saiu, entrou = sa - sb, sb - sa
                if not b[1]:
                    n["autores_todos_sairam"] += 1
                    det["autores_todos_sairam"].append(f"{k[0]} {pb['data']} {k[1]} {pb['gols_mandante']}-{pb['gols_visitante']} {k[2]}: saíram {[x[1] for x in saiu.elements()]} | gols_texto {pb['gols_texto'][:100]!r}")
                else:
                    n["autores_mudaram"] += 1
                    det["autores_mudaram"].append(f"{k[0]} {pb['data']} {k[1]} {pb['gols_mandante']}-{pb['gols_visitante']} {k[2]}: saíram {[x[1:3] for x in saiu.elements()]} entraram {[x[1:3] for x in entrou.elements()]}")
        out.append(f"== jogo a jogo 773deb0b -> atual: {dict(n)}")
        for cat, ls in det.items():
            out.append(f"  -- {cat} ({len(ls)})")
            out.extend("    " + x for x in ls[:400])
            if len(ls) > 400:
                out.append(f"    ... +{len(ls) - 400}")
        # autores: lixo e aspas no atual
        def suspeitos(gp):
            lixo, aspas = [], []
            for pid, gs in gp.items():
                for c, jog, mi, tp in gs:
                    if jog and (re.search(r"result stood|revoked|\blater\b|date\?|[\[\]]|due to|awarded|referee|"
                                           r"inferred|postponed|\bNB\b|\d|missing|unknown", jog, re.I)
                                or len(jog) < 3 or re.fullmatch(r"[a-z].*", jog)):
                        lixo.append(f"{c}: {jog!r}")
                    if jog.count('"') % 2:
                        aspas.append(f"{pid} {c}: {jog!r}")
            return lixo, aspas
        lixo, aspas = suspeitos(dados["atual"][4])
        l773, a773 = suspeitos(dados["773"][4])
        novos_lixo = sorted((collections.Counter(lixo) - collections.Counter(l773)).elements())
        tot_g = [sum(map(len, dados[x][4].values())) for x in ("fd", "773", "atual")]
        out.append(f"== autores (linhas do gols.csv): fd {tot_g[0]} / 773 {tot_g[1]} / atual {tot_g[2]}")
        out.append(f"== autores suspeitos de lixo: 773 {len(l773)} / atual {len(lixo)} (a mais no atual: {len(novos_lixo)}); "
                   f"aspa sem par: 773 {len(a773)} / atual {len(aspas)}")
        out.extend("    ATUAL " + x for x in sorted(lixo)[:60])
        out.extend("    NOVO " + x for x in novos_lixo[:80])
        out.extend("    ASPA " + x for x in sorted(aspas)[:60])
        gt = [p for p in dados["atual"][3] if re.search(r"\]|result stood|due to|referee|abandon|NB\b", p["gols_texto"], re.I)]
        out.append(f"== gols_texto com cara de nota no atual: {len(gt)}")
        out.extend(f"    {p['temporada']} {p['mandante']} x {p['visitante']}: {p['gols_texto'][:150]!r}" for p in gt[:40])
        # varreduras simples no atual
        par = dados["atual"][3]
        out.append("== varreduras no atual")
        for p in par:
            if p["mandante"] == p["visitante"]:
                out.append(f"    clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']}")
            if p["data"]:
                try:
                    datetime.date.fromisoformat(p["data"])
                except ValueError:
                    out.append(f"    data inválida: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}")
        rep = collections.Counter((p["temporada"], p["data"], p["mandante"], p["visitante"]) for p in par if p["data"])
        for k, c in rep.items():
            if c > 1:
                out.append(f"    jogo repetido: {k} x{c}")
        dia = dados["atual"][5]
        n2 = 0
        for (t, d, c), ps in sorted(dia.items()):
            if len(ps) > 1:
                n2 += 1
                out.append(f"    2 jogos no mesmo dia: {t} {d} {c}: " + " | ".join(
                    f"{p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} ({p['fase']} r{p['rodada']} {p['resultado_especial']})" for p in ps))
        out.append(f"    total clube com 2 jogos no mesmo dia: {n2}")
        for t, ed in dados["atual"][0].items():
            if ed.get("vice") and not ed.get("campeao"):
                out.append(f"    vice sem campeão: {t}")
            if "0000" in (ed.get("ano_inicio", ""), ed.get("ano_fim", "")):
                out.append(f"    ano 0000: {t}")
        nomes = {p["mandante"] for p in par} | {p["visitante"] for p in par}
        for nm in sorted(nomes):
            if re.fullmatch(r"[\d\s]+", nm) or re.search(r"[�Ãâ\u0080-\u009f]", nm):
                out.append(f"    nome estranho: {nm!r}")
        (Path(__file__).parent / f"reg_{slug}.txt").write_text("\n".join(out), encoding="utf-8")
        print(f"{slug}: {len(out)} linhas; {dict(tot)}; jogo a jogo {dict(n)}; autores {tot_g}; lixo 773 {len(l773)} atual {len(lixo)} a mais {len(novos_lixo)}; aspas {len(a773)}/{len(aspas)}; gt {len(gt)} dia2 {n2}")


if __name__ == "__main__":
    main()
