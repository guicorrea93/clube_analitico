"""RC6 (subagente AF8, 25/12): regressão das ligas da África no site (e gui-1, bot-1) entre o pacote de 16/12 (o último
commit até 16/12 23:59, que é o que está no banco e no site) e o atual (ccb16f58, e7c6e094, 1eb8e345, 0f66d140, 541ed9fe).
Só leitura.

Uso: python -I revisao/RC6/AF8/regressao8.py [--de REV] [--para REV] [slug ...]   (da raiz do projeto)
REV: um commit; --de omitido = o pacote de 16/12; --para omitido = o pacote atual (disco). Com --de/--para, o banco não é
comparado e a saída vai para reg_<slug>_<de>_<para>.txt.
Saída: revisao/RC6/AF8/reg_<slug>.txt e uma linha de resumo por liga na tela.
"""
from __future__ import annotations

import collections
import csv
import datetime
import io
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
SLUGS = ["egy-1", "mar-1", "alg-1", "tun-1", "rsa-1", "nga-1", "gha-1", "cmr-1", "tan-1", "ang-1", "cod-1", "sdn-1",
         "mli-1", "civ-1", "lby-1", "gui-1", "bot-1"]
ENTRE = re.compile(r"data entre (\d\d)/(\d\d)/(\d{4}) e (\d\d)/(\d\d)/(\d{4})")


def git(*a):
    return subprocess.run(["git", *a], cwd=RAIZ, capture_output=True).stdout.decode("utf-8", "replace").strip()


def base(slug):
    return git("log", "--until=2026-12-16T23:59", "-1", "--format=%h", "--", f"data/coleta/{slug}/pacote")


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


def chave_jogo(p):
    return (p["temporada"], p["mandante"], p["visitante"], (p["fonte_id"].split() or [""])[0])


def carrega(slug, rev):
    eds = {e["temporada"]: e for e in ler(slug, "edicoes", rev)}
    par = ler(slug, "partidas", rev)
    cla = ler(slug, "classificacao_final", rev)
    tab = ler(slug, "tabelas_publicadas", rev)
    pc = collections.defaultdict(list)
    for c in cla:
        pc[c["temporada"]].append(c)
    pt = collections.defaultdict(list)
    for t in tab:
        pt[(t["temporada"], t["fase"], t["grupo"])].append(tuple(t[k] for k in ("posicao", "clube", "jogos", "vitorias",
                                                                                  "empates", "derrotas", "gols_pro",
                                                                                  "gols_contra", "pontos")))
    jogos = {}
    cont = collections.Counter()
    for p in par:
        k = chave_jogo(p)
        cont[k] += 1
        jogos[k + (cont[k],)] = p
    return eds, par, pc, pt, jogos


def resumo_ed(eds, par, pc):
    por = collections.defaultdict(lambda: {"jogos": 0, "gols": 0, "sem_data": 0, "dia2": 0})
    dia = collections.defaultdict(list)
    for p in par:
        r = por[p["temporada"]]
        r["jogos"] += 1
        r["gols"] += (gi(p["gols_mandante"]) or 0) + (gi(p["gols_visitante"]) or 0)
        if not p["data"]:
            r["sem_data"] += 1
            continue
        dia[(p["temporada"], p["data"], p["mandante"])].append(p)
        dia[(p["temporada"], p["data"], p["visitante"])].append(p)
    for (t, d, c), ps in dia.items():
        if len(ps) > 1:
            por[t]["dia2"] += 1
    for t in set(eds) | set(pc):
        cs = sorted(pc.get(t, []), key=lambda c: gi(c["posicao"]) or 999)
        r = por[t]
        e = eds.get(t, {})
        r["campeao"] = e.get("campeao", "")
        r["vice"] = e.get("vice", "")
        r["3o"] = next((c["clube"] for c in cs if c["posicao"] == "3"), "")
        r["rebaixados"] = ",".join(sorted(c["clube"] for c in cs if "rebaix" in c.get("situacao", "")))
        r["n_cla"] = len(cs)
        r["formato"] = e.get("formato", "")
        r["num_clubes"] = e.get("num_clubes", "")
    return por, dia


def banco(slug):
    """Datas do banco por (temporada, 1º token da fonte_id, mandante, visitante) e campeões."""
    db = RAIZ / "db" / "futebol.db"
    c = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    q = """SELECT e.temporada, p.fonte_id, cm.nome, cv.nome, p.data, p.rodada, p.observacao FROM partida p
           JOIN edicao e USING(edicao_id) JOIN competicao k ON k.competicao_id=e.competicao_id
           JOIN clube cm ON cm.clube_id=p.mandante_id JOIN clube cv ON cv.clube_id=p.visitante_id WHERE k.slug=?"""
    rows = c.execute(q, (slug,)).fetchall()
    camp = dict(c.execute("""SELECT e.temporada, cl.nome FROM edicao e JOIN competicao k USING(competicao_id)
                             LEFT JOIN clube cl ON cl.clube_id=e.campeao_id WHERE k.slug=?""", (slug,)).fetchall())
    return rows, camp


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    de = para = None
    if "--de" in args:
        i = args.index("--de"); de = args[i + 1]; del args[i:i + 2]
    if "--para" in args:
        i = args.index("--para"); para = args[i + 1]; del args[i:i + 2]
    slugs = args or SLUGS
    for slug in slugs:
        b = de or base(slug)
        A = carrega(slug, b)
        B = carrega(slug, para)
        out = [f"######## {slug}: base {b} (16/12) x atual; edições {len(A[0])} / {len(B[0])}; jogos {len(A[1])} / {len(B[1])}"]
        ra, da = resumo_ed(A[0], A[1], A[2])
        rb, db_ = resumo_ed(B[0], B[1], B[2])
        temps = sorted(set(ra) | set(rb))
        campos = ["campeao", "vice", "3o", "rebaixados", "n_cla", "jogos", "gols", "sem_data", "dia2", "formato", "num_clubes"]
        tot = collections.Counter()
        out.append("== por temporada (base -> atual), só o que muda")
        for t in temps:
            x, y = ra.get(t), rb.get(t)
            if x is None or y is None:
                out.append(f"  {t}: falta em {'base' if x is None else 'atual'}")
                tot["edicao_falta"] += 1
                continue
            lin = []
            for k in campos:
                if str(x.get(k)) != str(y.get(k)):
                    tot[k] += 1
                    lin.append(f"{k}: {x.get(k)!r} -> {y.get(k)!r}")
            if lin:
                out.append(f"  {t}: " + "; ".join(lin))
        # classificação final linha a linha
        out.append("== classificação final: edições com qualquer linha diferente")
        ncla = 0
        for t in temps:
            ca = sorted((c["posicao"], c["clube"], c["jogos"], c["vitorias"], c["empates"], c["derrotas"], c["gols_pro"],
                         c["gols_contra"], c["pontos"], c["ajuste_pontos"], c["situacao"]) for c in A[2].get(t, []))
            cb = sorted((c["posicao"], c["clube"], c["jogos"], c["vitorias"], c["empates"], c["derrotas"], c["gols_pro"],
                         c["gols_contra"], c["pontos"], c["ajuste_pontos"], c["situacao"]) for c in B[2].get(t, []))
            if ca != cb:
                ncla += 1
                sa, sb = set(ca), set(cb)
                pos_mud = [f"{x[1]} {x[0]}->{next((z[0] for z in cb if z[1] == x[1]), '-')}" for x in ca
                           if any(z[1] == x[1] and z[0] != x[0] for z in cb)]
                num_mud = [x[1] for x in sa - sb if any(z[1] == x[1] and z[0] == x[0] and z[2:10] != x[2:10] for z in cb)]
                sit_mud = [f"{x[1]} {x[10]!r}->{next((z[10] for z in cb if z[1] == x[1]), '-')!r}" for x in ca
                           if any(z[1] == x[1] and z[10] != x[10] for z in cb)]
                out.append(f"  {t}: posições {pos_mud[:30]}; números {num_mud[:20]}; situação {sit_mud[:20]}; "
                           f"saíram {[x[1] for x in ca if x[1] not in {z[1] for z in cb}]}; "
                           f"entraram {[z[1] for z in cb if z[1] not in {x[1] for x in ca}]}")
        tot["classificacao_edicoes"] = ncla
        # tabelas publicadas
        ka, kb = set(A[3]), set(B[3])
        tmud = [k for k in sorted(ka | kb) if A[3].get(k) != B[3].get(k)]
        out.append(f"== tabelas publicadas: base {len(ka)} / atual {len(kb)}; diferentes {len(tmud)}")
        for k in tmud[:40]:
            out.append(f"  {k}: base {len(A[3].get(k, []))} linhas / atual {len(B[3].get(k, []))}"
                       f"{' (mesmas linhas, outra ordem)' if sorted(A[3].get(k, [])) == sorted(B[3].get(k, [])) else ''}")
        tot["tabelas_pub"] = len(tmud)
        # jogo a jogo
        ja, jb = A[4], B[4]
        n = collections.Counter()
        det = collections.defaultdict(list)
        for k in sorted(set(ja) | set(jb)):
            a, c = ja.get(k), jb.get(k)
            if a is None:
                n["jogo_novo"] += 1
                det["jogo_novo"].append(f"{k[0]} {c['data']} {k[1]} {c['gols_mandante']}-{c['gols_visitante']} {k[2]} ({c['resultado_especial']}) {k[3]}")
                continue
            if c is None:
                n["jogo_sumiu"] += 1
                det["jogo_sumiu"].append(f"{k[0]} {a['data']} {k[1]} {a['gols_mandante']}-{a['gols_visitante']} {k[2]} ({a['resultado_especial']}) {k[3]}")
                continue
            if a["data"] != c["data"]:
                ent = ENTRE.search(c["observacao"])
                if not c["data"]:
                    cat = "data_sumiu_entre" if ent else "data_sumiu_SEM_entre"
                elif not a["data"]:
                    cat = "data_nova"
                else:
                    cat = "data_trocada"
                n[cat] += 1
                det[cat].append(f"{k[0]} {k[1]} x {k[2]} r{a['rodada']}->{c['rodada']} {' '.join(c['fonte_id'].split())}: "
                                f"{a['data']!r} -> {c['data']!r} | obs {c['observacao'][:120]!r}")
            elif ENTRE.search(c["observacao"]) and not ENTRE.search(a["observacao"]):
                n["data_igual_com_entre"] += 1
                det["data_igual_com_entre"].append(f"{k[0]} {k[1]} x {k[2]} {' '.join(c['fonte_id'].split())}: {c['data']} | {c['observacao'][:100]!r}")
            if a["rodada"] != c["rodada"]:
                n["rodada"] += 1
                det["rodada"].append(f"{k[0]} {c['data'] or a['data']} {k[1]} x {k[2]} ({c['fase']}): r{a['rodada']!r} -> r{c['rodada']!r}")
            if (a["fase"], a["grupo"]) != (c["fase"], c["grupo"]):
                n["fase_grupo"] += 1
                det["fase_grupo"].append(f"{k[0]} {k[1]} x {k[2]}: {a['fase']}/{a['grupo']} -> {c['fase']}/{c['grupo']}")
            if (a["gols_mandante"], a["gols_visitante"], a["resultado_especial"], a["penaltis_mandante"], a["penaltis_visitante"]) != \
               (c["gols_mandante"], c["gols_visitante"], c["resultado_especial"], c["penaltis_mandante"], c["penaltis_visitante"]):
                n["placar"] += 1
                det["placar"].append(f"{k[0]} {c['data']} {k[1]} x {k[2]}: {a['gols_mandante']}-{a['gols_visitante']} {a['resultado_especial']!r} -> {c['gols_mandante']}-{c['gols_visitante']} {c['resultado_especial']!r}")
            if a["observacao"] != c["observacao"] and not (ENTRE.search(c["observacao"]) and ENTRE.sub("", c["observacao"]).strip(" ;") == ENTRE.sub("", a["observacao"]).strip(" ;")):
                n["obs"] += 1
                det["obs"].append(f"{k[0]} {k[1]} x {k[2]}: {a['observacao'][:120]!r} -> {c['observacao'][:160]!r}")
        out.append(f"== jogo a jogo base -> atual: {dict(n)}")
        for cat, ls in det.items():
            out.append(f"  -- {cat} ({len(ls)})")
            out.extend("    " + x for x in ls[:600])
            if len(ls) > 600:
                out.append(f"    ... +{len(ls) - 600}")
        # D-228 no atual
        com_entre = [p for p in B[1] if ENTRE.search(p["observacao"])]
        dentro, fora_iv, sem = 0, [], 0
        for p in com_entre:
            m = ENTRE.search(p["observacao"])
            ini = datetime.date(int(m[3]), int(m[2]), int(m[1]))
            fim = datetime.date(int(m[6]), int(m[5]), int(m[4]))
            if not p["data"]:
                sem += 1
            else:
                d = datetime.date.fromisoformat(p["data"])
                if ini <= d <= fim:
                    dentro += 1
                else:
                    fora_iv.append(f"{p['temporada']} {p['data']} {p['mandante']} x {p['visitante']} | {m[0]}")
        out.append(f"== D-228 no atual: {len(com_entre)} com 'data entre' ({sem} sem data, {dentro} com dia dentro, "
                   f"{len(fora_iv)} com dia FORA do intervalo)")
        out.extend("    FORA " + x for x in fora_iv[:50])
        # varreduras simples
        par = B[1]
        out.append("== varreduras no atual")
        for p in par:
            if p["mandante"] == p["visitante"]:
                out.append(f"    clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']}")
        rep = collections.Counter((p["temporada"], p["data"], p["mandante"], p["visitante"]) for p in par if p["data"])
        for k, cc in rep.items():
            if cc > 1:
                out.append(f"    jogo repetido: {k} x{cc}")
        n2a = sum(1 for v in da.values() if len(v) > 1)
        n2 = sum(1 for v in db_.values() if len(v) > 1)
        out.append(f"    clube com 2 jogos no mesmo dia: base {n2a} / atual {n2}")
        for (t, d, cl), ps in sorted(db_.items()):
            if len(ps) > 1 and len(da.get((t, d, cl), [])) < 2:
                out.append(f"    NOVO 2 jogos no dia: {t} {d} {cl}: " + " | ".join(f"{p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} r{p['rodada']}" for p in ps))
        for t, ed in B[0].items():
            if ed.get("vice") and not ed.get("campeao"):
                out.append(f"    vice sem campeão: {t}")
            if "0000" in (ed.get("ano_inicio", ""), ed.get("ano_fim", "")):
                out.append(f"    ano 0000: {t}")
        # banco
        try:
            rows, camp = banco(slug) if not (de or para) else ([], {})
        except Exception as e:  # noqa
            rows, camp = [], {}
            out.append(f"== banco: erro {e}")
        if rows:
            bd = collections.Counter((t, " ".join((f or "").split()), d or "") for t, f, m, v, d, r, o in rows)
            sa = collections.Counter((p["temporada"], " ".join(p["fonte_id"].split()), p["data"]) for p in A[1])
            sb = collections.Counter((p["temporada"], " ".join(p["fonte_id"].split()), p["data"]) for p in B[1])
            iga = sum((bd & sa).values())
            igb = sum((bd & sb).values())
            cb_ = sum(1 for t, e in B[0].items() if camp.get(t) and camp.get(t) == e["campeao"])
            out.append(f"== banco: {len(rows)} jogos; (jogo, data) iguais à base {iga}, iguais ao atual {igb}; campeões "
                       f"do banco = do atual em {cb_}/{sum(1 for e in B[0].values() if e['campeao'])}")
            banco_txt = f"banco={len(rows)} igual_base={iga} igual_atual={igb}"
        else:
            banco_txt = "banco=?"
        suf = f"_{de or 'base'}_{para or 'atual'}" if (de or para) else ""
        (Path(__file__).parent / f"reg_{slug}{suf}.txt").write_text("\n".join(out), encoding="utf-8")
        print(f"{slug} [{b}]: {dict(tot)}; jogo a jogo {dict(n)}; D-228 {len(com_entre)} ({sem} sem data, {dentro} dentro, "
              f"{len(fora_iv)} fora); dia2 {n2a}->{n2}; {banco_txt}")


if __name__ == "__main__":
    main()
