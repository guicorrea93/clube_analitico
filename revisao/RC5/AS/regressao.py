"""RC5 (subagente AS): compara o pacote de 03/12 (fd10782e) com o atual, por edição, nas 5 ligas da Ásia,
e roda as varreduras simples no pacote atual. Só leitura.

Uso: python -I revisao/RC5/AS/regressao.py [slug ...]  (da raiz do projeto)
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
BASE = "fd10782e"
SLUGS = ["jpn-1", "kor-1", "ksa-1", "uae-1", "irn-1"]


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
    return datetime.date(ai, 1, 1) if ai == af else datetime.date(ai, 6, 1), datetime.date(af, 12, 31) if ai == af else datetime.date(af, 9, 30)


def resumo(slug, rev):
    eds = {e["temporada"]: e for e in ler(slug, "edicoes", rev)}
    par = ler(slug, "partidas", rev)
    cla = ler(slug, "classificacao_final", rev)
    clu = {c["clube"] for c in ler(slug, "clubes", rev)}
    gols = ler(slug, "gols", rev)
    por = collections.defaultdict(lambda: {"jogos": 0, "gols": 0, "sem_data": 0, "fora_janela": 0, "cla": 0,
                                           "pos3": "", "autores": 0})
    for p in par:
        r = por[p["temporada"]]
        r["jogos"] += 1
        try:
            r["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        if not p["data"]:
            r["sem_data"] += 1
        elif p["temporada"] in eds:
            j = janela(eds[p["temporada"]])
            try:
                d = datetime.date.fromisoformat(p["data"])
                if j and not (j[0] <= d <= j[1]):
                    r["fora_janela"] += 1
            except ValueError:
                r["fora_janela"] += 1
    ids = {p["id"]: p["temporada"] for p in par}
    for g in gols:
        if g["partida_id"] in ids:
            por[ids[g["partida_id"]]]["autores"] += 1
    for c in cla:
        r = por[c["temporada"]]
        r["cla"] += 1
        if c["posicao"] == "3":
            r["pos3"] = c["clube"]
    for t, e in eds.items():
        por[t]["campeao"] = e.get("campeao", "")
        por[t]["vice"] = e.get("vice", "")
        por[t]["num_clubes"] = e.get("num_clubes", "")
        por[t]["formato"] = e.get("formato", "")
    return eds, por, clu, par


def chave(p):
    return (p["temporada"], p["data"], p["mandante"], p["visitante"])


def comparar(slug, out):
    e0, r0, c0, p0 = resumo(slug, BASE)
    e1, r1, c1, p1 = resumo(slug, None)
    out.append(f"\n######## {slug}: edições {len(e0)} -> {len(e1)}; jogos {len(p0)} -> {len(p1)}; clubes {len(c0)} -> {len(c1)}")
    for t in sorted(set(e0) - set(e1)):
        out.append(f"  EDIÇÃO SUMIU: {t}")
    for t in sorted(set(e1) - set(e0)):
        out.append(f"  edição nova: {t} {dict((k, r1[t].get(k)) for k in ('campeao', 'vice', 'jogos', 'cla'))}")
    campos = ["campeao", "vice", "pos3", "jogos", "gols", "cla", "sem_data", "fora_janela", "num_clubes", "formato", "autores"]
    for t in sorted(set(e0) & set(e1)):
        dif = [f"{k}: {r0[t].get(k)!r} -> {r1[t].get(k)!r}" for k in campos if str(r0[t].get(k)) != str(r1[t].get(k))]
        if dif:
            out.append(f"  {t}: " + "; ".join(dif))
    out.append(f"  clubes sumidos: {sorted(c0 - c1)}")
    out.append(f"  clubes novos: {sorted(c1 - c0)}")
    # jogos: por (temporada, par ordenado) contar mudanças de placar/mando/data
    def idx(ps):
        d = collections.defaultdict(list)
        for p in ps:
            d[(p["temporada"], frozenset((p["mandante"], p["visitante"])))].append(p)
        return d
    i0, i1 = idx(p0), idx(p1)
    n_data = n_pl = n_mando = n_qtd = 0
    detalhes = []
    for k in sorted(set(i0) | set(i1), key=lambda x: (x[0], sorted(x[1]))):
        a, b = i0.get(k, []), i1.get(k, [])
        if len(a) != len(b):
            n_qtd += 1
            if k[0] in e0:
                detalhes.append(f"    nº jogos do par {k[0]} {sorted(k[1])}: {len(a)} -> {len(b)}")
            continue
        sa = sorted(a, key=lambda p: (p["data"], p["mandante"], p["fase"], p["rodada"]))
        sb = sorted(b, key=lambda p: (p["data"], p["mandante"], p["fase"], p["rodada"]))
        ra = collections.Counter((p["mandante"], p["gols_mandante"], p["gols_visitante"], p["resultado_especial"]) for p in a)
        rb = collections.Counter((p["mandante"], p["gols_mandante"], p["gols_visitante"], p["resultado_especial"]) for p in b)
        if ra != rb:
            ma = collections.Counter(p["mandante"] for p in a)
            mb = collections.Counter(p["mandante"] for p in b)
            if ma != mb:
                n_mando += 1
            else:
                n_pl += 1
            detalhes.append(f"    placar/mando {k[0]} {sorted(k[1])}: "
                            f"{sorted(ra.elements())} -> {sorted(rb.elements())}")
        da = collections.Counter(p["data"] for p in a)
        db = collections.Counter(p["data"] for p in b)
        if da != db:
            n_data += 1
    out.append(f"  pares com nº de jogos diferente: {n_qtd}; com mando trocado: {n_mando}; com placar diferente: {n_pl}; "
               f"com data diferente: {n_data}")
    out.extend(detalhes[:80])
    if len(detalhes) > 80:
        out.append(f"    ... +{len(detalhes) - 80}")
    # datas que existiam e sumiram
    sumiu = []
    for k in set(i0) & set(i1):
        a, b = i0[k], i1[k]
        if len(a) == len(b):
            ca = sum(1 for p in a if p["data"])
            cb = sum(1 for p in b if p["data"])
            if cb < ca:
                sumiu.append((k[0], sorted(k[1]), [p["data"] for p in a], [p["data"] for p in b]))
    out.append(f"  pares com data que existia e sumiu: {len(sumiu)}")
    for s in sorted(sumiu)[:60]:
        out.append(f"    {s}")
    return e1, p1


def varredura(slug, eds, par, out):
    out.append(f"  -- varreduras no pacote atual ({slug})")
    clubes = {c["clube"] for c in ler(slug, "clubes")}
    for p in par:
        if p["mandante"] == p["visitante"]:
            out.append(f"    clube contra ele mesmo: {p['temporada']} {p['data']} {p['mandante']}")
    rep = collections.Counter((p["temporada"], p["data"], p["mandante"], p["visitante"]) for p in par if p["data"])
    for k, n in rep.items():
        if n > 1:
            out.append(f"    jogo repetido: {k} x{n}")
    dia = collections.defaultdict(list)
    for p in par:
        if p["data"]:
            dia[(p["data"], p["mandante"])].append(p)
            dia[(p["data"], p["visitante"])].append(p)
    for (d, c), ps in sorted(dia.items()):
        if len(ps) > 1:
            out.append(f"    2 jogos no mesmo dia: {d} {c}: " + " | ".join(
                f"{p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} ({p['fase']} {p['rodada']})" for p in ps))
    for t, e in eds.items():
        if e.get("vice") and not e.get("campeao"):
            out.append(f"    vice sem campeão: {t}")
        if "0000" in (e.get("ano_inicio", ""), e.get("ano_fim", "")):
            out.append(f"    ano 0000: {t}")
        j = janela(e)
    for p in par:
        if p["data"]:
            try:
                datetime.date.fromisoformat(p["data"])
            except ValueError:
                out.append(f"    data inválida: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}")
    for p in par:
        e = eds.get(p["temporada"])
        if e and p["data"]:
            j = janela(e)
            try:
                d = datetime.date.fromisoformat(p["data"])
            except ValueError:
                continue
            if j and not (j[0] <= d <= j[1]):
                out.append(f"    data fora da janela: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']} ({p['fase']})")
    nomes = set(clubes) | {p["mandante"] for p in par} | {p["visitante"] for p in par}
    for n in sorted(nomes):
        if re.fullmatch(r"[\d\s]+", n) or re.search(r"[�Ãâ\u0080-\u009f]", n):
            out.append(f"    nome estranho: {n!r}")
    for n in sorted(({p["mandante"] for p in par} | {p["visitante"] for p in par}) - clubes):
        out.append(f"    clube do jogo fora do clubes.csv: {n!r}")
    for f in ("artilheiros", "gols"):
        for r in ler(slug, f):
            nome = r.get("jogador", "")
            if re.search(r"[�]|Ã[\x80-\xbf]", nome):
                out.append(f"    nome com caractere quebrado ({f}): {nome!r}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    slugs = sys.argv[1:] or SLUGS
    for slug in slugs:
        out = []
        eds1, par1 = comparar(slug, out)
        varredura(slug, eds1, par1, out)
        txt = "\n".join(out)
        (Path(__file__).parent / f"regressao_{slug}.txt").write_text(txt, encoding="utf-8")
        print(txt[:6000])


if __name__ == "__main__":
    main()
