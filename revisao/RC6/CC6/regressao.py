"""RC6 / CC6: regressões do pacote (56be6d25^ e 48550716 [15/12] x atual) e varreduras simples.

Uso (da raiz do projeto): python -I revisao/RC6/CC6/regressao.py [slug ...]
Saídas: revisao/RC6/CC6/regressao_saida.txt (resumo) e regressao_detalhe.txt (linha a linha)
Só leitura: pacote atual do disco; os antigos com `git show <ref>:...`.
"""
import csv
import io
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

RAIZ = os.getcwd()
REFS = [("56be6d25^", "antes de 56be6d25"), ("48550716", "reconf 15/12")]
COMPS = sys.argv[1:] or ["slv-1", "crc-1", "gua-1", "mex-1", "hai-1", "sur-1", "cuw-1"]
DIR = os.path.join(RAIZ, "revisao", "RC6", "CC6")


def ler_atual(slug, arq):
    p = os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq + ".csv")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


_cache = {}


def ler_ref(ref):
    def ler(slug, arq):
        k = (ref, slug, arq)
        if k not in _cache:
            r = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"],
                               capture_output=True, cwd=RAIZ)
            _cache[k] = [] if r.returncode else list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
        return _cache[k]
    return ler


def resumo(slug, ler):
    ed = {e["temporada"]: e for e in ler(slug, "edicoes")}
    part = ler(slug, "partidas")
    cls = ler(slug, "classificacao_final")
    clubes = {c["clube"] for c in ler(slug, "clubes")}
    por = defaultdict(lambda: {"jogos": 0, "gols": 0, "sem_data": 0, "fora": 0, "clubes": set()})
    for p in part:
        d = por[p["temporada"]]
        d["jogos"] += 1
        try:
            d["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        d["clubes"].update([p["mandante"], p["visitante"]])
        if not p["data"]:
            d["sem_data"] += 1
        else:
            e = ed.get(p["temporada"])
            if e and e.get("ano_inicio"):
                a = int(p["data"][:4])
                if a < int(e["ano_inicio"]) or a > int(e["ano_fim"]):
                    d["fora"] += 1
    pos = defaultdict(dict)
    ncls = Counter()
    rebx = defaultdict(list)
    cset = defaultdict(set)
    for c in cls:
        ncls[c["temporada"]] += 1
        cset[c["temporada"]].add(c["clube"])
        if c["situacao"] == "rebaixado":
            rebx[c["temporada"]].append(c["clube"])
        pos[c["temporada"]].setdefault(c["posicao"], c["clube"])
    out = {}
    for t in set(ed) | set(por) | set(ncls):
        e = ed.get(t, {})
        d = por.get(t, {"jogos": 0, "gols": 0, "sem_data": 0, "fora": 0, "clubes": set()})
        out[t] = {
            "campeao": e.get("campeao", ""), "vice": e.get("vice", ""),
            "p1": pos[t].get("1", ""), "p2": pos[t].get("2", ""), "p3": pos[t].get("3", ""),
            "jogos": d["jogos"], "gols": d["gols"], "ncls": ncls[t],
            "sem_data": d["sem_data"], "fora": d["fora"], "num_clubes": e.get("num_clubes", ""),
            "rebaixados": "|".join(sorted(rebx[t])), "cls_clubes": cset[t],
        }
    return out, clubes


def varreduras(slug, ler):
    part = ler(slug, "partidas")
    ed = {e["temporada"]: e for e in ler(slug, "edicoes")}
    cls = ler(slug, "classificacao_final")
    clubes = ler(slug, "clubes")
    msgs = []
    vistos = Counter()
    dia = defaultdict(list)
    for p in part:
        if p["mandante"] == p["visitante"]:
            msgs.append(f"  clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']} ({p['fonte_id']})")
        if p["data"]:
            k = (p["temporada"], p["data"], frozenset([p["mandante"], p["visitante"]]))
            vistos[k] += 1
            dia[(p["temporada"], p["data"], p["mandante"])].append(p)
            dia[(p["temporada"], p["data"], p["visitante"])].append(p)
            if p["data"].startswith("0000"):
                msgs.append(f"  ano 0000: {p['temporada']} {p['fonte_id']}")
            e = ed.get(p["temporada"])
            if e and e.get("ano_inicio"):
                a = int(p["data"][:4])
                if a < int(e["ano_inicio"]) or a > int(e["ano_fim"]):
                    msgs.append(f"  data fora da temporada: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}")
    rep = [k for k, n in vistos.items() if n > 1]
    for t, d, par in sorted(rep, key=lambda x: (x[0], x[1])):
        msgs.append(f"  jogo repetido (mesmo dia, mesmos clubes): {t} {d} {' x '.join(sorted(par))}")
    dois = [(k, v) for k, v in dia.items() if len(v) > 1]
    por_ed = Counter(k[0] for k, v in dois)
    msgs.append(f"  clube com 2+ jogos no mesmo dia: {len(dois)} casos em {len(por_ed)} edições: "
                + ", ".join(f"{t} ({n})" for t, n in sorted(por_ed.items())))
    for t, e in ed.items():
        if e.get("vice") and not e.get("campeao"):
            msgs.append(f"  vice sem campeão (D-31): {t} vice {e['vice']}")
    for c in cls:
        if c["situacao"] == "vice" and not ed.get(c["temporada"], {}).get("campeao"):
            msgs.append(f"  classificação com 'vice' em edição sem campeão: {c['temporada']} {c['clube']}")
    ruins = re.compile(r"[�Ãâ]|^\d+$")
    for c in clubes:
        if ruins.search(c["clube"]):
            msgs.append(f"  nome suspeito: {c['clube']!r}")
    for c in cls:
        if ruins.search(c["clube"]):
            msgs.append(f"  nome suspeito na classificação: {c['temporada']} {c['clube']!r}")
    return msgs


def chave_jogo(p):
    return (p["temporada"], p["fonte_id"], p["mandante"], p["visitante"])


def detalhe(slug, ler_a, ler_r, rotulo):
    """Diferenças linha a linha: classificação (por temporada+clube) e jogos (por fonte_id+clubes)."""
    out = [f"===== {slug} ({rotulo} -> atual)"]
    ca = {(c["temporada"], c["clube"]): c for c in ler_a(slug, "classificacao_final")}
    cr = {(c["temporada"], c["clube"]): c for c in ler_r(slug, "classificacao_final")}
    campos = ["posicao", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra", "pontos",
              "ajuste_pontos", "situacao", "fonte"]
    for k in sorted(set(ca) | set(cr)):
        a, r = ca.get(k), cr.get(k)
        if a is None:
            out.append(f"  CLS saiu {k[0]} {k[1]} (pos {r['posicao']}, {r['situacao']})")
        elif r is None:
            out.append(f"  CLS entrou {k[0]} {k[1]}: pos {a['posicao']} {a['jogos']}j {a['pontos']}p {a['situacao']}")
        else:
            d = [f"{c} {r[c]!r}->{a[c]!r}" for c in campos if r[c] != a[c]]
            if a["observacao"] != r["observacao"]:
                d.append(f"obs -> {a['observacao'][:160]!r}")
            if d:
                out.append(f"  CLS {k[0]} {k[1]}: " + "; ".join(d))
    ea = {e["temporada"]: e for e in ler_a(slug, "edicoes")}
    er = {e["temporada"]: e for e in ler_r(slug, "edicoes")}
    for t in sorted(set(ea) | set(er)):
        a, r = ea.get(t), er.get(t)
        if not a or not r:
            out.append(f"  ED {t}: {'nova' if a else 'sumiu'}")
            continue
        d = [f"{c} {r[c][:80]!r}->{a[c][:200]!r}" for c in a if a[c] != r.get(c)]
        if d:
            out.append(f"  ED {t}: " + "; ".join(d))
    pa = {chave_jogo(p): p for p in ler_a(slug, "partidas")}
    pr = {chave_jogo(p): p for p in ler_r(slug, "partidas")}
    cnt = Counter()
    for k in sorted(set(pa) | set(pr)):
        a, r = pa.get(k), pr.get(k)
        if a is None:
            out.append(f"  JOGO saiu {k[0]} {r['data']} {k[2]} x {k[3]} {r['gols_mandante']}-{r['gols_visitante']} {r['fase']} ({k[1]})")
            cnt["saiu"] += 1
            continue
        if r is None:
            out.append(f"  JOGO entrou {k[0]} {a['data']} {k[2]} x {k[3]} {a['gols_mandante']}-{a['gols_visitante']} {a['fase']} ({k[1]})")
            cnt["entrou"] += 1
            continue
        if a["data"] != r["data"]:
            if not a["data"] and "data entre" in a["observacao"]:
                cnt["data->intervalo"] += 1
                continue
            out.append(f"  JOGO data {k[0]} {k[2]} x {k[3]} ({k[1]}): {r['data']!r} -> {a['data']!r}; obs {a['observacao'][:120]!r}")
            cnt["data outra"] += 1
        for c in ("fase", "grupo", "rodada", "gols_mandante", "gols_visitante", "penaltis_mandante",
                  "penaltis_visitante", "resultado_especial"):
            if a[c] != r[c]:
                out.append(f"  JOGO {c} {k[0]} {a['data'] or r['data']} {k[2]} x {k[3]} ({k[1]}): {r[c]!r} -> {a[c]!r}")
                cnt[c] += 1
        if a["observacao"] != r["observacao"] and a["data"] == r["data"]:
            cnt["obs"] += 1
            out.append(f"  JOGO obs {k[0]} {a['data']} {k[2]} x {k[3]} ({k[1]}): {r['observacao'][:100]!r} -> {a['observacao'][:200]!r}")
    out.append(f"  contagem jogos: {dict(cnt)}")
    return out


def main():
    linhas, det = [], []
    for slug in COMPS:
        a, ca = resumo(slug, ler_atual)
        for ref, rot in REFS:
            r, cr = resumo(slug, ler_ref(ref))
            linhas.append(f"===== {slug} [{rot} = {ref}] edições {len(r)} -> {len(a)}; clubes {len(cr)} -> {len(ca)}")
            tot = lambda d, k: sum(v[k] for v in d.values())
            for k in ("jogos", "gols", "sem_data", "fora", "ncls"):
                linhas.append(f"  total {k}: {tot(r, k)} -> {tot(a, k)}")
            for c in sorted(cr - ca):
                linhas.append(f"  clube SUMIU: {c}")
            for c in sorted(ca - cr):
                linhas.append(f"  clube NOVO: {c}")
            for t in sorted(set(a) | set(r)):
                x, y = r.get(t), a.get(t)
                if x is None:
                    linhas.append(f"  {t}: edição NOVA")
                    continue
                if y is None:
                    linhas.append(f"  {t}: edição SUMIU")
                    continue
                dif = [f"{k}: {x[k]!r} -> {y[k]!r}" for k in x if x[k] != y[k] and k != "cls_clubes"]
                if x["cls_clubes"] != y["cls_clubes"]:
                    dif.append(f"classificação: saiu {sorted(x['cls_clubes'] - y['cls_clubes'])} entrou {sorted(y['cls_clubes'] - x['cls_clubes'])}")
                if dif:
                    linhas.append(f"  {t}: " + "; ".join(dif))
            det.extend(detalhe(slug, ler_atual, ler_ref(ref), rot))
        va, vr = varreduras(slug, ler_atual), varreduras(slug, ler_ref(REFS[0][0]))
        linhas.append(f"  -- varreduras no pacote atual de {slug} (NOVO = não havia em {REFS[0][0]}):")
        linhas.extend((x if x in vr or "2+ jogos" in x else x + "   <== NOVO") for x in va)
        linhas.extend(f"  [{REFS[0][0]}] " + x.strip() for x in vr if "2+ jogos" in x)
        linhas.extend("  [sumiu] " + x.strip() for x in vr if x not in va and "2+ jogos" not in x)
    with open(os.path.join(DIR, "regressao_saida.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    with open(os.path.join(DIR, "regressao_detalhe.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(det) + "\n")
    print(len(linhas), len(det))


if __name__ == "__main__":
    main()
