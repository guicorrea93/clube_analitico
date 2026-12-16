"""RC6 (subagente AF4, 16/12): compara o pacote de 773deb0b (no banco e no site hoje) com o atual (HEAD de trabalho), por edição, nas 7 ligas
do grupo AF2 (mar-1, rsa-1, nga-1, tan-1, mli-1, cmr-1, gha-1), e roda as varreduras simples no pacote atual. Só leitura.

Olha em especial: datas que sumiram ("data impossível fica sem data"), pontos/posições trocados na classificação e
clubes excluídos (resultados anulados).

Uso (da raiz do projeto): python -I revisao/RC6/AF4/regressao.py [slug ...]
Saídas: revisao/RC6/AF4/regressao_<slug>.txt (resumo) e regressao_<slug>_detalhe.txt (listas completas).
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
BASE = "773deb0b"
SLUGS = ["rsa-1", "nga-1", "tan-1", "mli-1", "cmr-1", "cod-1"]
AQUI = Path(__file__).parent


def ler(slug, arq, rev=None):
    if rev:
        r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}.csv"], cwd=RAIZ,
                           capture_output=True)
        if r.returncode:
            return []
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))
    p = RAIZ / "data" / "coleta" / slug / "pacote" / f"{arq}.csv"
    return list(csv.DictReader(open(p, encoding="utf-8-sig"))) if p.exists() else []


def janela(ed):
    try:
        ai, af = int(ed["ano_inicio"]), int(ed["ano_fim"])
    except Exception:
        return None
    if ai == af:
        return datetime.date(ai, 1, 1), datetime.date(af, 12, 31)
    return datetime.date(ai, 6, 1), datetime.date(af, 9, 30)


def data_ok(s):
    try:
        return datetime.date.fromisoformat(s)
    except ValueError:
        return None


def resumo(slug, rev):
    eds = {e["temporada"]: e for e in ler(slug, "edicoes", rev)}
    par = ler(slug, "partidas", rev)
    cla = ler(slug, "classificacao_final", rev)
    clu = {c["clube"] for c in ler(slug, "clubes", rev)}
    gols = ler(slug, "gols", rev)
    art = ler(slug, "artilheiros", rev)
    por = collections.defaultdict(lambda: {"jogos": 0, "gols": 0, "sem_data": 0, "fora_janela": 0, "cla": 0,
                                           "pos3": "", "autores": 0, "sem_rodada": 0, "artilheiros": 0})
    for p in par:
        r = por[p["temporada"]]
        r["jogos"] += 1
        try:
            r["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        if not p["rodada"]:
            r["sem_rodada"] += 1
        if not p["data"]:
            r["sem_data"] += 1
        elif p["temporada"] in eds:
            j = janela(eds[p["temporada"]])
            d = data_ok(p["data"])
            if d is None or (j and not (j[0] <= d <= j[1])):
                r["fora_janela"] += 1
    ids = {p["id"]: p["temporada"] for p in par}
    for g in gols:
        if g["partida_id"] in ids:
            por[ids[g["partida_id"]]]["autores"] += 1
    for a in art:
        por[a["temporada"]]["artilheiros"] += 1
    clas = collections.defaultdict(dict)
    for c in cla:
        r = por[c["temporada"]]
        r["cla"] += 1
        if c["posicao"] == "3":
            r["pos3"] = c["clube"]
        clas[c["temporada"]][c["clube"]] = c
    for t, e in eds.items():
        por[t]["campeao"] = e.get("campeao", "")
        por[t]["vice"] = e.get("vice", "")
        por[t]["num_clubes"] = e.get("num_clubes", "")
        por[t]["formato"] = e.get("formato", "")
    return eds, por, clu, par, clas


def comparar(slug, out, det):
    e0, r0, c0, p0, k0 = resumo(slug, BASE)
    e1, r1, c1, p1, k1 = resumo(slug, None)
    out.append(f"######## {slug}: edições {len(e0)} -> {len(e1)}; jogos {len(p0)} -> {len(p1)}; clubes {len(c0)} -> {len(c1)}")
    for t in sorted(set(e0) - set(e1)):
        out.append(f"  EDIÇÃO SUMIU: {t}")
    for t in sorted(set(e1) - set(e0)):
        out.append(f"  edição nova: {t} {dict((k, r1[t].get(k)) for k in ('campeao', 'vice', 'jogos', 'cla', 'formato'))}")
    campos = ["campeao", "vice", "pos3", "jogos", "gols", "cla", "sem_data", "fora_janela", "num_clubes", "formato",
              "autores", "artilheiros", "sem_rodada"]
    tot = collections.Counter()
    for t in sorted(set(e0) & set(e1)):
        dif = []
        for k in campos:
            a, b = r0[t].get(k), r1[t].get(k)
            if str(a) != str(b):
                dif.append(f"{k}: {a!r} -> {b!r}")
                tot[k] += 1
        if dif:
            linha = f"  {t}: " + "; ".join(dif)
            det.append(linha)
            # no resumo, só o que pesa (não só rodada/autores/fora_janela)
            if any(not d.startswith(("sem_rodada", "autores", "formato")) for d in dif):
                out.append(linha)
    out.append(f"  edições com mudança por campo: {dict(tot)}")
    out.append(f"  clubes sumidos: {sorted(c0 - c1)}")
    out.append(f"  clubes novos: {sorted(c1 - c0)}")

    # classificação: clube por clube
    det.append("  -- classificação (posição/pontos/jogos/situação) que mudou")
    n_cla = 0
    for t in sorted(set(k0) & set(k1)):
        a, b = k0[t], k1[t]
        for cl in sorted(set(a) | set(b)):
            x, y = a.get(cl), b.get(cl)
            if x is None or y is None:
                det.append(f"    {t} {cl}: {'SUMIU da classificação' if y is None else 'NOVO na classificação'} "
                           f"({(x or y)['posicao']}º {(x or y)['pontos']} pts {(x or y)['situacao']} {(x or y)['fonte']})")
                n_cla += 1
                continue
            mud = [f"{c}: {x[c]!r} -> {y[c]!r}" for c in ("posicao", "jogos", "pontos", "gols_pro", "gols_contra",
                                                           "situacao") if x[c] != y[c]]
            if mud:
                det.append(f"    {t} {cl}: " + "; ".join(mud))
                n_cla += 1
    out.append(f"  linhas de classificação que mudaram: {n_cla} (lista no detalhe)")

    # jogos
    def idx(ps):
        d = collections.defaultdict(list)
        for p in ps:
            d[(p["temporada"], frozenset((p["mandante"], p["visitante"])))].append(p)
        return d
    i0, i1 = idx(p0), idx(p1)
    n_data = n_pl = n_mando = n_qtd = 0
    detq, detp = [], []
    for k in sorted(set(i0) | set(i1), key=lambda x: (x[0], sorted(x[1]))):
        a, b = i0.get(k, []), i1.get(k, [])
        if len(a) != len(b):
            n_qtd += 1
            detq.append(f"    nº jogos do par {k[0]} {sorted(k[1])}: {len(a)} -> {len(b)}")
            continue
        ra = collections.Counter((p["mandante"], p["gols_mandante"], p["gols_visitante"], p["resultado_especial"]) for p in a)
        rb = collections.Counter((p["mandante"], p["gols_mandante"], p["gols_visitante"], p["resultado_especial"]) for p in b)
        if ra != rb:
            ma = collections.Counter(p["mandante"] for p in a)
            mb = collections.Counter(p["mandante"] for p in b)
            if ma != mb:
                n_mando += 1
            else:
                n_pl += 1
            detp.append(f"    placar/mando {k[0]} {sorted(k[1])}: {sorted(ra.elements())} -> {sorted(rb.elements())}")
        if collections.Counter(p["data"] for p in a) != collections.Counter(p["data"] for p in b):
            n_data += 1
    out.append(f"  pares com nº de jogos diferente: {n_qtd}; mando trocado: {n_mando}; placar diferente: {n_pl}; "
               f"data diferente: {n_data}")
    out.extend(detq[:40])
    if len(detq) > 40:
        out.append(f"    ... +{len(detq) - 40} (detalhe)")
    out.extend(detp[:40])
    if len(detp) > 40:
        out.append(f"    ... +{len(detp) - 40} (detalhe)")
    det.append("  -- pares com nº de jogos diferente")
    det.extend(detq)
    det.append("  -- placar/mando")
    det.extend(detp)

    # datas que existiam e sumiram (jogo a jogo pelo par; se o par tem o mesmo nº de jogos)
    sumiu = []
    for k in set(i0) & set(i1):
        a, b = i0[k], i1[k]
        if len(a) == len(b):
            ca = sorted(p["data"] for p in a if p["data"])
            cb = sorted(p["data"] for p in b if p["data"])
            if len(cb) < len(ca):
                obs = [p["observacao"] for p in b if not p["data"]]
                sumiu.append((k[0], sorted(k[1]), ca, cb, obs))
    out.append(f"  pares com data que existia e sumiu: {len(sumiu)}")
    for s in sorted(sumiu):
        out.append(f"    {s[0]} {s[1]}: {s[2]} -> {s[3]} | obs: {s[4]}")
    # datas que mudaram de mês/ano: contagem por edição
    mud = collections.Counter()
    for k in set(i0) & set(i1):
        a, b = i0[k], i1[k]
        if len(a) == len(b):
            da = sorted(p["data"] for p in a)
            db = sorted(p["data"] for p in b)
            for x, y in zip(da, db):
                if x and y and x != y:
                    mud[k[0]] += 1
    det.append("  -- jogos com data mudada, por edição")
    for t, n in sorted(mud.items()):
        det.append(f"    {t}: {n}")
    out.append(f"  jogos com data mudada: {sum(mud.values())} em {len(mud)} edições (lista no detalhe)")
    return e1, p1, k1


def varredura(slug, eds, par, clas, out, rev=None):
    out.append(f"  -- varreduras no pacote {'de 773deb0b' if rev else 'atual'} ({slug})")
    clubes = {c["clube"] for c in ler(slug, "clubes", rev)}
    n = collections.Counter()
    linhas = []
    for p in par:
        if p["mandante"] == p["visitante"]:
            linhas.append(f"    clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']}")
            n["contra si"] += 1
    rep = collections.Counter((p["temporada"], p["data"], p["mandante"], p["visitante"]) for p in par if p["data"])
    for k, m in rep.items():
        if m > 1:
            linhas.append(f"    jogo repetido: {k} x{m}")
            n["repetido"] += 1
    dia = collections.defaultdict(list)
    for p in par:
        if p["data"]:
            dia[(p["data"], p["mandante"])].append(p)
            dia[(p["data"], p["visitante"])].append(p)
    for (d, c), ps in sorted(dia.items()):
        if len(ps) > 1:
            linhas.append(f"    2 jogos no mesmo dia: {ps[0]['temporada']} {d} {c}: " + " | ".join(
                f"{p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} ({p['fase']} {p['rodada']})"
                for p in ps))
            n["mesmo dia"] += 1
    for t, e in eds.items():
        if e.get("vice") and not e.get("campeao"):
            linhas.append(f"    vice sem campeão (D-31): {t} vice {e['vice']}")
            n["vice sem campeão"] += 1
        if "0000" in (e.get("ano_inicio", ""), e.get("ano_fim", "")) or "0000" in t:
            linhas.append(f"    ano 0000: {t}")
            n["0000"] += 1
        # vice da edição sem campeão na classificação
        if not e.get("campeao"):
            for cl, c in clas.get(t, {}).items():
                if c.get("situacao") in ("vice", "vice-campeao", "vice_campeao"):
                    linhas.append(f"    classificação com vice em edição sem campeão: {t} {cl}")
                    n["vice sem campeão"] += 1
    for p in par:
        if p["data"]:
            d = data_ok(p["data"])
            if d is None:
                linhas.append(f"    data inválida: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}")
                n["data inválida"] += 1
                continue
            e = eds.get(p["temporada"])
            j = janela(e) if e else None
            if j and not (j[0] <= d <= j[1]):
                linhas.append(f"    data fora da janela: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']} "
                              f"({p['fase']})")
                n["fora da janela"] += 1
    nomes = set(clubes) | {p["mandante"] for p in par} | {p["visitante"] for p in par}
    for nm in sorted(nomes):
        if re.fullmatch(r"[\d\s]+", nm) or re.search(r"[�\u0080-\u009f]|Ã[\x80-\xbf]", nm):
            linhas.append(f"    nome estranho: {nm!r}")
            n["nome estranho"] += 1
    for nm in sorted(({p["mandante"] for p in par} | {p["visitante"] for p in par}) - clubes):
        linhas.append(f"    clube do jogo fora do clubes.csv: {nm!r}")
        n["fora clubes.csv"] += 1
    for t, cs in clas.items():
        for nm in cs:
            if nm not in clubes:
                linhas.append(f"    clube da classificação fora do clubes.csv: {t} {nm!r}")
                n["fora clubes.csv"] += 1
    for f in ("artilheiros", "gols"):
        for r in ler(slug, f, rev):
            nome = r.get("jogador", "")
            if re.search(r"[�]|Ã[\x80-\xbf]|[\];?]|^\d+$|\blater\b|\bNB\b", nome):
                linhas.append(f"    nome com lixo ({f}): {nome!r}")
                n["autor com lixo"] += 1
    # clube duplicado na mesma edição (mesmo nome duas vezes)
    for t, cs in clas.items():
        pass
    # excluídos
    for t, cs in clas.items():
        for nm, c in cs.items():
            if "anulad" in (c.get("fonte", "") + c.get("observacao", "")).lower() or c.get("situacao") == "excluido":
                linhas.append(f"    excluído/anulado: {t} {c['posicao']}º {nm} J={c['jogos']} pts={c['pontos']} "
                              f"sit={c['situacao']!r} fonte={c['fonte']!r} obs={c['observacao'][:90]!r}")
    out.append(f"    contagem: {dict(n)}")
    return linhas


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    slugs = sys.argv[1:] or SLUGS
    for slug in slugs:
        out, det = [], []
        eds1, par1, cla1 = comparar(slug, out, det)
        e0, _, _, p0, k0 = resumo(slug, BASE)
        base = []
        lin0 = varredura(slug, e0, p0, k0, base, BASE)
        out.append(base[-1].replace("contagem", "contagem no pacote de 773deb0b"))
        linhas = varredura(slug, eds1, par1, cla1, out)
        novas = sorted(set(linhas) - set(lin0))
        out.append(f"  -- linhas de varredura NOVAS (não estavam em 773deb0b): {len(novas)}")
        out.extend(novas[:60])
        det.append("  -- varreduras (todas as linhas)")
        det.extend(linhas)
        # no resumo, só as varreduras que não são "mesmo dia"/"fora da janela" (essas vão com até 30 linhas)
        md = [l for l in linhas if "2 jogos no mesmo dia" in l]
        fj = [l for l in linhas if "fora da janela" in l]
        outras = [l for l in linhas if l not in md and l not in fj]
        out.extend(outras)
        out.extend(fj[:30] + ([f"    ... +{len(fj) - 30} fora da janela"] if len(fj) > 30 else []))
        out.extend(md[:30] + ([f"    ... +{len(md) - 30} mesmo dia"] if len(md) > 30 else []))
        (AQUI / f"regressao_{slug}.txt").write_text("\n".join(out), encoding="utf-8")
        (AQUI / f"regressao_{slug}_detalhe.txt").write_text("\n".join(det), encoding="utf-8")
        print("\n".join(out)[:3000])
        print()


if __name__ == "__main__":
    main()
