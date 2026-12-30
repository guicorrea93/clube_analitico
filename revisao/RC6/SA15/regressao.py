"""RC6 / SA12 (29/12): regressões do pacote do commit (git log -1 origin/main -- pacote) x 06582ab0, e varreduras.

Uso: python -I revisao/RC6/SA12/regressao.py [slug ...]   (da raiz do projeto)
Saída: revisao/RC6/SA12/regressao_<slug>.txt e regressao_resumo.txt. Só leitura (git show).
Jogos casados por temporada + mandante + visitante + nº da ocorrência (a fase é comparada à parte); também
por mandante/visitante trocados (mando trocado). partida_id: o mesmo id com outro jogo.
"""
import csv
import io
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

RAIZ = os.getcwd()
BASE = "c91955e24"
ATUAL = "95cd0159e"
DIR = os.path.join(RAIZ, "revisao", "RC6", "SA15")
COMPS = sys.argv[1:] or ["arg-1","arg-2","arg-3","arg-copa","arg-copa-superliga","uru-1","uru-2","uru-3","par-1","par-2","par-3"]
REN = {}


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, cwd=RAIZ).stdout.decode("utf-8")


def ler(ref, slug, arq):
    t = git("show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv")
    return list(csv.DictReader(io.StringIO(t))) if t else []


def gi(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return 0


def carregar(ref, slug, filtro=None, ren=None):
    ren = ren or {}

    def f(rows):
        out = []
        for r in rows:
            if "temporada" in r:
                if filtro is not None and r["temporada"] not in filtro:
                    continue
                r["temporada"] = ren.get(r["temporada"], r["temporada"])
            out.append(r)
        return out
    ed = {e["temporada"]: e for e in f(ler(ref, slug, "edicoes"))}
    return dict(ed=ed, part=f(ler(ref, slug, "partidas")), cls=f(ler(ref, slug, "classificacao_final")),
                clubes={c["clube"] for c in ler(ref, slug, "clubes")}, art=f(ler(ref, slug, "artilheiros")),
                gols=f(ler(ref, slug, "gols")))


def resumo(d):
    por = defaultdict(lambda: Counter())
    for p in d["part"]:
        x = por[p["temporada"]]
        x["jogos"] += 1
        x["gols"] += gi(p["gols_mandante"]) + gi(p["gols_visitante"])
        x["sem_data"] += not p["data"]
    pos = defaultdict(dict)
    ncls = Counter()
    reb = defaultdict(set)
    ace = defaultdict(set)
    for c in d["cls"]:
        t = c["temporada"]
        ncls[t] += 1
        pos[t].setdefault(c["posicao"], c["clube"])
        s = c["situacao"]
        if "rebaix" in s:
            reb[t].add(c["clube"])
        if "acesso" in s or "promov" in s or "sobe" in s:
            ace[t].add(c["clube"])
    out = {}
    for t in set(d["ed"]) | set(por) | set(ncls):
        e = d["ed"].get(t, {})
        x = por.get(t, Counter())
        out[t] = {"campeao": e.get("campeao", ""), "vice": e.get("vice", ""),
                  "p1": pos[t].get("1", ""), "p2": pos[t].get("2", ""), "p3": pos[t].get("3", ""),
                  "jogos": x["jogos"], "gols": x["gols"], "ncls": ncls[t], "sem_data": x["sem_data"],
                  "num_clubes": e.get("num_clubes", ""), "rebaixados": ", ".join(sorted(reb[t])),
                  "acesso": ", ".join(sorted(ace[t]))}
    return out


def chave(part, troca=False):
    occ = Counter()
    m = {}
    for p in part:
        a, b = p["mandante"], p["visitante"]
        if troca:
            a, b = sorted([a, b])
        k = (p["temporada"], a, b)
        occ[k] += 1
        m[k + (occ[k],)] = p
    return m


def dois_no_dia(part):
    dia = defaultdict(list)
    for p in part:
        if p["data"]:
            for c in (p["mandante"], p["visitante"]):
                dia[(p["data"], c)].append(p)
    return {k: v for k, v in dia.items() if len(v) > 1}


def varrer(a, fmt):
    vv = []
    vist = Counter()
    for p in a["part"]:
        if p["mandante"] == p["visitante"]:
            vv.append(f"contra ele mesmo: {fmt(p)}")
        if p["data"] and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", p["data"]):
            vv.append(f"data fora do formato: {fmt(p)}")
        if p["data"]:
            vist[(p["temporada"], p["data"], frozenset([p["mandante"], p["visitante"]]))] += 1
        e = a["ed"].get(p["temporada"])
        if e and p["data"][:4].isdigit() and not (gi(e["ano_inicio"]) <= int(p["data"][:4]) <= gi(e["ano_fim"])):
            vv.append(f"data fora da temporada: {fmt(p)}")
    for k, n in vist.items():
        if n > 1:
            vv.append(f"jogo repetido: {k[0]} {k[1]} {' x '.join(sorted(k[2]))}")
    for t, e in a["ed"].items():
        if e.get("vice") and not e.get("campeao"):
            vv.append(f"vice sem campeão (D-31): {t} {e['vice']}")
    for c in sorted(a["clubes"]):
        if re.search(r"[�Ãâ]|^\d+$", c):
            vv.append(f"nome suspeito: {c!r}")

    return vv


def main():
    resumo_geral = []
    for slug in COMPS:
        atual = ATUAL
        r = carregar(BASE, slug)
        a = carregar(atual, slug)
        ra, rr = resumo(a), resumo(r)
        L = [f"===== {slug}: {BASE} x {atual}; edições {len(rr)} -> {len(ra)}; clubes {len(r['clubes'])} -> {len(a['clubes'])}"]
        for k in ("jogos", "gols", "sem_data", "ncls"):
            L.append(f"  total {k}: {sum(v[k] for v in rr.values())} -> {sum(v[k] for v in ra.values())}")
        L.append(f"  gols com autor: {len(r['gols'])} -> {len(a['gols'])}; artilheiros: {len(r['art'])} -> {len(a['art'])}")
        for c in sorted(r["clubes"] - a["clubes"]):
            L.append(f"  clube SUMIU: {c}")
        for c in sorted(a["clubes"] - r["clubes"]):
            L.append(f"  clube NOVO: {c}")
        L.append("-- por edição (só o que mudou; campeão/vice/p1-p3/rebaixados/acesso em destaque):")
        for t in sorted(set(ra) | set(rr)):
            x, y = rr.get(t), ra.get(t)
            if x is None:
                L.append(f"  {t}: edição NOVA {y}")
                continue
            if y is None:
                L.append(f"  {t}: edição SUMIU {x}")
                continue
            dif = [f"{k}: {x[k]!r} -> {y[k]!r}" for k in x if x[k] != y[k]]
            if dif:
                forte = any(k in ("campeao", "vice", "rebaixados", "acesso") and x[k] != y[k] for k in x)
                L.append(f"  {'!! ' if forte else ''}{t}: " + "; ".join(dif))
        ja, jr = chave(a["part"]), chave(r["part"])
        so_r = sorted(set(jr) - set(ja))
        so_a = sorted(set(ja) - set(jr))
        # mando trocado: casa pelo par ordenado
        ta = {}
        for k in so_a:
            p = ja[k]
            ta.setdefault((k[0], *sorted([k[1], k[2]])), []).append(p)
        mando, sairam = [], []
        for k in so_r:
            p = jr[k]
            kk = (k[0], *sorted([k[1], k[2]]))
            lst = ta.get(kk)
            if lst:
                q = lst.pop(0)
                mando.append((p, q))
            else:
                sairam.append(p)
        usados = {id(q) for _, q in mando}
        entraram = [ja[k] for k in so_a if id(ja[k]) not in usados]
        L.append(f"-- jogos: saíram {len(sairam)}, entraram {len(entraram)}, mando trocado {len(mando)}")
        fmt = lambda p: (f"{p['temporada']} | {p['fase']} | {p['data'] or '-'} {p['mandante']} {p['gols_mandante']}-"
                         f"{p['gols_visitante']}{(' ' + p['resultado_especial']) if p['resultado_especial'] else ''} {p['visitante']} [{p['fonte_id']}]")
        for p in sairam:
            L.append("  SAIU: " + fmt(p))
        for p in entraram:
            L.append("  ENTROU: " + fmt(p))
        for p, q in mando:
            L.append(f"  MANDO: {fmt(p)}  ->  {q['mandante']} {q['gols_mandante']}-{q['gols_visitante']} {q['visitante']} {q['data']}")
        pl, fa, dt = [], [], defaultdict(list)
        d228, vazio_sem_nota = [], []
        for k in sorted(set(ja) & set(jr)):
            u, v = jr[k], ja[k]
            cu = (u["gols_mandante"], u["gols_visitante"], u["resultado_especial"], u["penaltis_mandante"], u["penaltis_visitante"])
            cv = (v["gols_mandante"], v["gols_visitante"], v["resultado_especial"], v["penaltis_mandante"], v["penaltis_visitante"])
            if cu != cv:
                pl.append(f"  PLACAR: {fmt(v)}  era {'-'.join(x for x in cu[:2])} {cu[2]} pen {cu[3]}-{cu[4]} -> pen {cv[3]}-{cv[4]}")
            if u["fase"] != v["fase"] or u["grupo"] != v["grupo"]:
                fa.append((k[0], u["fase"], u["grupo"], v["fase"], v["grupo"]))
            if u["data"] != v["data"]:
                if u["data"] and not v["data"]:
                    if "data entre" in (v["observacao"] or ""):
                        d228.append((u, v))
                    else:
                        vazio_sem_nota.append((u, v))
                else:
                    dt[k[0]].append(f"{u['data'] or '-'}->{v['data'] or '-'} {v['mandante']} x {v['visitante']}")
        L.append(f"-- placares mudados: {len(pl)}")
        L.extend(pl)
        fc = Counter(fa)
        L.append(f"-- fase/grupo mudados: {len(fa)}")
        for (t, f1, g1, f2, g2), n in sorted(fc.items()):
            L.append(f"  {t}: '{f1}'/{g1!r} -> '{f2}'/{g2!r}: {n}")
        L.append(f"-- datas tiradas pela D-228 (com 'data entre'): {len(d228)}; por edição: "
                 + ", ".join(f"{t} ({n})" for t, n in sorted(Counter(v['temporada'] for _, v in d228).items())))
        L.append(f"-- datas tiradas SEM a nota 'data entre': {len(vazio_sem_nota)}")
        for u, v in vazio_sem_nota:
            L.append(f"  SEM DATA: {fmt(v)} (era {u['data']}) obs={v['observacao'][:120]!r}")
        L.append(f"-- outras datas mudadas: {sum(len(v) for v in dt.values())} em {len(dt)} edições")
        for t in sorted(dt):
            v = dt[t]
            L.append(f"  {t} ({len(v)}): " + "; ".join(v[:15]) + (" ..." if len(v) > 15 else ""))
        # classificação: posições e situação por edição
        def cl(d):
            m = defaultdict(dict)
            for c in d["cls"]:
                m[c["temporada"]][c["clube"]] = (c["posicao"], c["situacao"], c["jogos"], c["pontos"])
            return m
        ca, cr = cl(a), cl(r)
        L.append("-- classificação: mudanças de posição/situação/jogos/pontos por edição")
        for t in sorted(set(ca) | set(cr)):
            x, y = cr.get(t, {}), ca.get(t, {})
            dd = []
            for c in sorted(set(x) | set(y), key=lambda c: gi((y.get(c) or x.get(c))[0])):
                if x.get(c) != y.get(c):
                    dd.append(f"{c} {x.get(c)}->{y.get(c)}")
            if dd:
                L.append(f"  {t} ({len(dd)}): " + "; ".join(dd[:25]) + (" ..." if len(dd) > 25 else ""))
        # observações mudadas
        nobs = Counter()
        for k in set(ja) & set(jr):
            if jr[k]["observacao"] != ja[k]["observacao"]:
                nobs[k[0]] += 1
        L.append(f"-- observações de jogos mudadas: {sum(nobs.values())}: " + ", ".join(f"{t} ({n})" for t, n in sorted(nobs.items())))
        # partida_id que mudou de jogo
        ida = {p["id"]: p for p in a["part"]}
        idr = {p["id"]: p for p in r["part"]}
        mud_id = [(i, idr[i], ida[i]) for i in sorted(set(ida) & set(idr))
                  if {idr[i]["mandante"], idr[i]["visitante"]} != {ida[i]["mandante"], ida[i]["visitante"]}
                  or idr[i]["temporada"] != ida[i]["temporada"]]
        L.append(f"-- partida_id: só no base {len(set(idr) - set(ida))}, só no atual {len(set(ida) - set(idr))}, "
                 f"mesmo id com outro jogo {len(mud_id)}")
        for i, u, v in mud_id[:60]:
            L.append(f"  ID {i}: {u['temporada']} {u['mandante']} x {u['visitante']} -> {v['temporada']} {v['mandante']} x {v['visitante']}")
        if len(mud_id) > 60:
            L.append(f"  ... mais {len(mud_id) - 60}")
        L.append("  ids só no base: " + ", ".join(sorted(set(idr) - set(ida))[:40]))
        L.append("  ids só no atual: " + ", ".join(sorted(set(ida) - set(idr))[:40]))
        # 2 jogos no mesmo dia novos
        da, dr = dois_no_dia(a["part"]), dois_no_dia(r["part"])
        novos = sorted(set(da) - set(dr))
        L.append(f"-- clube com 2+ jogos no mesmo dia: base {len(dr)}, atual {len(da)}, NOVOS {len(novos)}")
        for k in novos:
            L.append(f"  NOVO 2 no dia: {k[0]} {k[1]}: " + " | ".join(f"{p['temporada']} {p['fase']} {p['mandante']}-{p['visitante']}" for p in da[k]))
        vv0 = varrer(r, fmt)
        vv = [x for x in varrer(a, fmt) if x not in set(vv0)]
        L.append(f"-- varreduras NOVAS no atual (não estavam no base): {len(vv)} (base tinha {len(vv0)})")
        L.extend("  " + x for x in vv[:200])
        with open(os.path.join(DIR, f"regressao_{slug}.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(L) + "\n")
        resumo_geral.extend(L[:7])
        print(slug, len(L))
    with open(os.path.join(DIR, "regressao_resumo.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(resumo_geral) + "\n")


if __name__ == "__main__":
    main()
