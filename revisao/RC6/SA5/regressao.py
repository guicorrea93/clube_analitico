"""RC6 / SA5 (23/12): regressões do pacote (8c2778dd para arg-1 e arg-2; 5a2fdd07 para a arg-3, que não existia em 8c2778dd) x atual, e varreduras simples.

Uso: python -I revisao/RC6/SA5/regressao.py [slug ...]  (da raiz do projeto)
Saída: revisao/RC6/SA5/regressao_<slug>.txt e regressao_resumo.txt
Só leitura: lê o pacote atual do disco e o de referência com `git show {REF}:...`.
Jogos casados por temporada + fase + mandante + visitante + nº da ocorrência (nunca por id).
"""
import csv
import io
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

RAIZ = os.getcwd()
REFS = {"arg-1": "8c2778dd", "arg-2": "8c2778dd", "arg-3": "5a2fdd07"}
REF = None
COMPS = sys.argv[1:] or ["arg-1", "arg-2", "arg-3"]
DIR = os.path.join(RAIZ, "revisao", "RC6", "SA5")


def ler_atual(slug, arq):
    p = os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq + ".csv")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def ler_ref(slug, arq):
    r = subprocess.run(["git", "show", f"{REF}:data/coleta/{slug}/pacote/{arq}.csv"],
                       capture_output=True, cwd=RAIZ)
    if r.returncode:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def gi(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return 0


def carregar(slug, ler):
    ed = {e["temporada"]: e for e in ler(slug, "edicoes")}
    part = ler(slug, "partidas")
    cls = ler(slug, "classificacao_final")
    clubes = {c["clube"] for c in ler(slug, "clubes")}
    art = ler(slug, "artilheiros")
    return ed, part, cls, clubes, art


def resumo(ed, part, cls):
    por = defaultdict(lambda: {"jogos": 0, "gols": 0, "sem_data": 0, "fora": 0})
    for p in part:
        d = por[p["temporada"]]
        d["jogos"] += 1
        d["gols"] += gi(p["gols_mandante"]) + gi(p["gols_visitante"])
        if not p["data"]:
            d["sem_data"] += 1
        else:
            e = ed.get(p["temporada"])
            if e and re.match(r"\d{4}", p["data"]):
                a = int(p["data"][:4])
                if a < gi(e["ano_inicio"]) or a > gi(e["ano_fim"]):
                    d["fora"] += 1
    pos = defaultdict(dict)
    ncls = Counter()
    reb = defaultdict(set)
    ordem = defaultdict(list)
    for c in cls:
        t = c["temporada"]
        ncls[t] += 1
        pos[t].setdefault(c["posicao"], c["clube"])
        ordem[t].append((gi(c["posicao"]), c["clube"], c["jogos"], c["pontos"], c["ajuste_pontos"], c["situacao"]))
        if "rebaix" in c["situacao"]:
            reb[t].add(c["clube"])
    out = {}
    for t in set(ed) | set(por) | set(ncls):
        e = ed.get(t, {})
        d = por.get(t, {"jogos": 0, "gols": 0, "sem_data": 0, "fora": 0})
        out[t] = {
            "campeao": e.get("campeao", ""), "vice": e.get("vice", ""),
            "p1": pos[t].get("1", ""), "p2": pos[t].get("2", ""), "p3": pos[t].get("3", ""),
            "jogos": d["jogos"], "gols": d["gols"], "ncls": ncls[t],
            "sem_data": d["sem_data"], "fora": d["fora"], "num_clubes": e.get("num_clubes", ""),
            "rebaixados": ", ".join(sorted(reb[t])),
        }
    return out, ordem


def chave_jogos(part):
    occ = Counter()
    m = {}
    for p in part:
        k = (p["temporada"], p["fase"], p["mandante"], p["visitante"])
        occ[k] += 1
        m[k + (occ[k],)] = p
    return m


def varreduras(ed, part, cls, clubes):
    msgs = []
    vistos = Counter()
    dia = defaultdict(list)
    for p in part:
        if p["mandante"] == p["visitante"]:
            msgs.append(f"clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']} ({p['fonte_id']})")
        if p["data"] and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", p["data"]):
            msgs.append(f"data fora do formato: {p['temporada']} {p['data']!r} {p['mandante']} x {p['visitante']}")
        if p["data"].startswith("0000"):
            msgs.append(f"ano 0000: {p['temporada']} {p['fonte_id']}")
        if p["data"]:
            k = (p["temporada"], p["data"], frozenset([p["mandante"], p["visitante"]]))
            vistos[k] += 1
            dia[(p["temporada"], p["data"], p["mandante"])].append(p)
            dia[(p["temporada"], p["data"], p["visitante"])].append(p)
            e = ed.get(p["temporada"])
            if e and re.match(r"\d{4}", p["data"]):
                a = int(p["data"][:4])
                if a < gi(e["ano_inicio"]) or a > gi(e["ano_fim"]):
                    msgs.append(f"data fora da temporada: {p['temporada']} {p['data']} {p['mandante']} "
                                f"{p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} ({p['fase']})")
    for t, d, par in sorted((k for k, n in vistos.items() if n > 1), key=lambda x: (x[0], x[1])):
        msgs.append(f"jogo repetido (mesmo dia, mesmos clubes): {t} {d} {' x '.join(sorted(par))}")
    dois = [(k, v) for k, v in dia.items() if len(v) > 1]
    por_ed = Counter(k[0] for k, v in dois)
    msgs.append(f"clube com 2+ jogos no mesmo dia: {len(dois)} casos em {len(por_ed)} edições: "
                + ", ".join(f"{t} ({n})" for t, n in sorted(por_ed.items())))
    for t, e in ed.items():
        if e.get("vice") and not e.get("campeao"):
            msgs.append(f"vice sem campeão (D-31): {t} vice {e['vice']}")
    cam = defaultdict(list)
    for c in cls:
        if c["situacao"] == "vice" and not ed.get(c["temporada"], {}).get("campeao"):
            msgs.append(f"classificação com 'vice' em edição sem campeão: {c['temporada']} {c['clube']}")
        if c["situacao"] == "campeao":
            cam[c["temporada"]].append(c["posicao"])
    for t, ps in cam.items():
        if "1" not in ps:
            msgs.append(f"campeão fora do 1º: {t} posições {ps}")
    for t, e in ed.items():
        if e.get("campeao"):
            p1 = [c for c in cls if c["temporada"] == t and c["posicao"] == "1"]
            if p1 and p1[0]["clube"] != e["campeao"] and "dividido" not in (e.get("observacao") or ""):
                msgs.append(f"1º da classificação != campeão da edição: {t} 1º {p1[0]['clube']} campeão {e['campeao']}")
    ruins = re.compile(r"[�Ãâ]|^\d+$")
    for c in sorted(clubes):
        if ruins.search(c):
            msgs.append(f"nome suspeito: {c!r}")
    return msgs


def main():
    resumo_geral = []
    global REF
    for slug in COMPS:
        REF = REFS[slug]
        eda, pa, ca, cla, aa = carregar(slug, ler_atual)
        edr, pr, cr, clr, ar = carregar(slug, ler_ref)
        a, oa = resumo(eda, pa, ca)
        r, orr = resumo(edr, pr, cr)
        L = [f"===== {slug}: edições {len(r)} -> {len(a)}; clubes {len(clr)} -> {len(cla)}"]
        tot = lambda d, k: sum(v[k] for v in d.values())
        for k in ("jogos", "gols", "sem_data", "fora", "ncls"):
            L.append(f"  total {k}: {tot(r, k)} -> {tot(a, k)}")
        for c in sorted(clr - cla):
            L.append(f"  clube SUMIU: {c}")
        for c in sorted(cla - clr):
            L.append(f"  clube NOVO: {c}")
        L.append("-- por edição (só o que mudou):")
        for t in sorted(set(a) | set(r)):
            x, y = r.get(t), a.get(t)
            if x is None:
                L.append(f"  {t}: edição NOVA {y}")
                continue
            if y is None:
                L.append(f"  {t}: edição SUMIU")
                continue
            dif = [f"{k}: {x[k]!r} -> {y[k]!r}" for k in x if x[k] != y[k]]
            if dif:
                L.append(f"  {t}: " + "; ".join(dif))
        L.append("-- classificação: edições com ordem/números diferentes (posições que mudaram):")
        for t in sorted(set(oa) | set(orr)):
            if oa.get(t) != orr.get(t):
                ra = {c[1]: c for c in orr.get(t, [])}
                aa_ = {c[1]: c for c in oa.get(t, [])}
                mud = []
                for clube in sorted(set(ra) | set(aa_), key=lambda c: (aa_.get(c, (99,))[0])):
                    u, v = ra.get(clube), aa_.get(clube)
                    if u != v:
                        mud.append(f"{clube} {u and u[0]}º/{u and u[2]}J/{u and u[3]}p/{u and u[5]}"
                                   f" -> {v and v[0]}º/{v and v[2]}J/{v and v[3]}p/{v and v[5]}")
                L.append(f"  {t}: {len(mud)} linhas: " + "; ".join(mud[:6]) + (" ..." if len(mud) > 6 else ""))
        # jogos
        ja, jr = chave_jogos(pa), chave_jogos(pr)
        so_r = sorted(set(jr) - set(ja))
        so_a = sorted(set(ja) - set(jr))
        L.append(f"-- jogos: só em {REF} {len(so_r)}, só no atual {len(so_a)}")
        for k in so_r[:2000]:
            p = jr[k]
            L.append(f"  SAIU: {k[0]} | {k[1]} | {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}")
        for k in so_a[:2000]:
            p = ja[k]
            L.append(f"  ENTROU: {k[0]} | {k[1]} | {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}")
        mud_placar, mud_data = [], defaultdict(list)
        for k in sorted(set(ja) & set(jr)):
            u, v = jr[k], ja[k]
            if (u["gols_mandante"], u["gols_visitante"], u["resultado_especial"], u["penaltis_mandante"],
                    u["penaltis_visitante"]) != (v["gols_mandante"], v["gols_visitante"], v["resultado_especial"],
                                                 v["penaltis_mandante"], v["penaltis_visitante"]):
                mud_placar.append(f"  PLACAR: {k[0]} | {k[1]} | {v['data']} {v['mandante']} "
                                  f"{u['gols_mandante']}-{u['gols_visitante']}{u['resultado_especial'] and ' ' + u['resultado_especial']}"
                                  f" -> {v['gols_mandante']}-{v['gols_visitante']}{v['resultado_especial'] and ' ' + v['resultado_especial']}"
                                  f" {v['visitante']}")
            if u["data"] != v["data"]:
                mud_data[k[0]].append(f"{u['data'] or '-'}->{v['data'] or '-'} {v['mandante']} x {v['visitante']}")
        L.append(f"-- placares mudados: {len(mud_placar)}")
        L.extend(mud_placar)
        L.append(f"-- datas mudadas: {sum(len(v) for v in mud_data.values())} em {len(mud_data)} edições")
        for t in sorted(mud_data):
            v = mud_data[t]
            L.append(f"  {t} ({len(v)}): " + "; ".join(v[:12]) + (" ..." if len(v) > 12 else ""))
        # artilheiros
        sa = {(x["temporada"], x.get("jogador", ""), x.get("gols", "")) for x in aa}
        sr = {(x["temporada"], x.get("jogador", ""), x.get("gols", "")) for x in ar}
        L.append(f"-- artilheiros: saiu {sorted(sr - sa)} entrou {sorted(sa - sr)}")
        va = varreduras(eda, pa, ca, cla)
        vr = varreduras(edr, pr, cr, clr)
        L.append(f"-- varreduras no pacote atual (NOVO = não havia em {REF}):")
        L.extend("  " + (x if x in vr or "2+ jogos" in x else x + "   <== NOVO") for x in va)
        L.extend(f"  [{REF}] " + x for x in vr if "2+ jogos" in x)
        L.extend(f"  [sumiu desde {REF}] " + x for x in vr if x not in va and "2+ jogos" not in x)
        with open(os.path.join(DIR, f"regressao_{slug}.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(L) + "\n")
        resumo_geral.extend(L[:6])
        print(f"{slug}: {len(L)} linhas")
    with open(os.path.join(DIR, "regressao_resumo.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(resumo_geral) + "\n")


if __name__ == "__main__":
    main()
