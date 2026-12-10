"""RC5 (subagente AF1): compara o pacote de 03/12 (fd10782e) com o atual, por edição, nas 6 ligas do grupo
(ang-1, cod-1, sdn-1, egy-1, tun-1, alg-1), e roda as varreduras simples no pacote atual. Só leitura.

Uso: python -I revisao/RC5/AF1/regressao.py [slug ...]  (da raiz do projeto)
Saída: revisao/RC5/AF1/regressao_<slug>.txt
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
SLUGS = ["ang-1", "cod-1", "sdn-1", "egy-1", "tun-1", "alg-1"]
# clubes juntados pela D-66 c (Angola): nome antigo -> atual, para comparar pares de jogos
RENOMES = {"ang-1": {"Desportivo da TAAG": "ASA de Luanda", "Diabos Verdes": "Sporting de Luanda",
                     "Leões de Luanda": "Sporting de Luanda", "Estrela Vermelha": "Benfica do Huambo",
                     "Mambroa do Huambo": "Benfica do Huambo"}}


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
    return datetime.date(ai, 6, 1), datetime.date(af, 10, 31)


def gi(x):
    try:
        return int(x)
    except Exception:
        return None


def resumo(slug, rev):
    ren = RENOMES.get(slug, {}) if rev else {}
    eds = {e["temporada"]: e for e in ler(slug, "edicoes", rev)}
    par = ler(slug, "partidas", rev)
    for p in par:
        p["mandante"] = ren.get(p["mandante"], p["mandante"])
        p["visitante"] = ren.get(p["visitante"], p["visitante"])
    cla = ler(slug, "classificacao_final", rev)
    for c in cla:
        c["clube"] = ren.get(c["clube"], c["clube"])
    clu = {c["clube"] for c in ler(slug, "clubes", rev)}
    gols = ler(slug, "gols", rev)
    art = ler(slug, "artilheiros", rev)
    fas = ler(slug, "fases", rev)
    por = collections.defaultdict(lambda: {"jogos": 0, "gols": 0, "sem_data": 0, "fora_janela": 0, "cla": 0,
                                           "pos3": "", "autores": 0, "sem_rodada": 0, "art": 0, "fases": "",
                                           "pts_fora_ordem": 0, "excluidos": 0, "grupos": ""})
    grupos = collections.defaultdict(set)
    for p in par:
        r = por[p["temporada"]]
        r["jogos"] += 1
        r["gols"] += (gi(p["gols_mandante"]) or 0) + (gi(p["gols_visitante"]) or 0)
        if not p["rodada"]:
            r["sem_rodada"] += 1
        if p["grupo"]:
            grupos[p["temporada"]].add(p["grupo"])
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
    porcla = collections.defaultdict(list)
    for c in cla:
        porcla[c["temporada"]].append(c)
        r = por[c["temporada"]]
        r["cla"] += 1
        if c["posicao"] == "3":
            r["pos3"] = c["clube"]
        if "anulad" in (c.get("fonte", "") + c.get("observacao", "")).lower() or "exclu" in c.get("observacao", "").lower():
            r["excluidos"] += 1
    for t, cs in porcla.items():
        cs = sorted(cs, key=lambda c: gi(c["posicao"]) or 999)
        for a, b in zip(cs, cs[1:]):
            pa, pb = gi(a["pontos"]), gi(b["pontos"])
            ja, jb = gi(a["jogos"]), gi(b["jogos"])
            if pa is not None and pb is not None and pb > pa and ja == jb:
                por[t]["pts_fora_ordem"] += 1
    for a in art:
        por[a["temporada"]]["art"] += 1
    fs = collections.defaultdict(list)
    for f in fas:
        fs[f["temporada"]].append(f["fase"])
    for t, e in eds.items():
        por[t]["campeao"] = e.get("campeao", "")
        por[t]["vice"] = e.get("vice", "")
        por[t]["num_clubes"] = e.get("num_clubes", "")
        por[t]["formato"] = e.get("formato", "")
        por[t]["nome"] = e.get("nome_oficial", "")
        por[t]["anos"] = f"{e.get('ano_inicio')}-{e.get('ano_fim')}"
        por[t]["fases"] = "|".join(fs.get(t, []))
        por[t]["grupos"] = ",".join(sorted(grupos.get(t, [])))
    return eds, por, clu, par, porcla


def comparar(slug, out):
    e0, r0, c0, p0, k0 = resumo(slug, BASE)
    e1, r1, c1, p1, k1 = resumo(slug, None)
    out.append(f"######## {slug}: edições {len(e0)} -> {len(e1)}; jogos {len(p0)} -> {len(p1)}; clubes {len(c0)} -> {len(c1)}")
    for t in sorted(set(e0) - set(e1)):
        out.append(f"  EDIÇÃO SUMIU: {t}")
    for t in sorted(set(e1) - set(e0)):
        out.append(f"  edição nova: {t} {dict((k, r1[t].get(k)) for k in ('campeao', 'vice', 'jogos', 'cla'))}")
    campos = ["campeao", "vice", "pos3", "jogos", "gols", "cla", "sem_data", "fora_janela", "sem_rodada", "num_clubes",
              "anos", "nome", "formato", "autores", "art", "pts_fora_ordem", "excluidos", "fases", "grupos"]
    tot = collections.Counter()
    for t in sorted(set(e0) & set(e1)):
        dif = []
        for k in campos:
            if str(r0[t].get(k)) != str(r1[t].get(k)):
                tot[k] += 1
                if k in ("formato", "nome") and len(str(r1[t].get(k))) > 60:
                    dif.append(f"{k} mudou")
                else:
                    dif.append(f"{k}: {r0[t].get(k)!r} -> {r1[t].get(k)!r}")
        if dif:
            out.append(f"  {t}: " + "; ".join(dif))
    out.append(f"  edições com mudança, por campo: {dict(tot)}")
    out.append(f"  clubes sumidos: {sorted(c0 - c1)}")
    out.append(f"  clubes novos: {sorted(c1 - c0)}")
    # classificação: ordem dos clubes mudou?
    mud = []
    for t in sorted(set(k0) & set(k1)):
        a = [c["clube"] for c in sorted(k0[t], key=lambda c: gi(c["posicao"]) or 999)]
        b = [c["clube"] for c in sorted(k1[t], key=lambda c: gi(c["posicao"]) or 999)]
        if a != b:
            mud.append(f"    {t}: {len(a)} -> {len(b)} linhas; 1ºs antes {a[:4]} / agora {b[:4]}; sumiram {sorted(set(a)-set(b))}; entraram {sorted(set(b)-set(a))}")
    out.append(f"  classificações com ordem/clubes diferentes: {len(mud)}")
    out.extend(mud[:60])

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
        ra = collections.Counter((p["mandante"], p["gols_mandante"], p["gols_visitante"], p["resultado_especial"]) for p in a)
        rb = collections.Counter((p["mandante"], p["gols_mandante"], p["gols_visitante"], p["resultado_especial"]) for p in b)
        if ra != rb:
            ma = collections.Counter(p["mandante"] for p in a)
            mb = collections.Counter(p["mandante"] for p in b)
            if ma != mb:
                n_mando += 1
            else:
                n_pl += 1
            detalhes.append(f"    placar/mando {k[0]} {sorted(k[1])}: {sorted(ra.elements())} -> {sorted(rb.elements())}")
        da = collections.Counter(p["data"] for p in a)
        db = collections.Counter(p["data"] for p in b)
        if da != db:
            n_data += 1
    out.append(f"  pares com nº de jogos diferente: {n_qtd}; com mando trocado: {n_mando}; com placar diferente: {n_pl}; "
               f"com data diferente: {n_data}")
    out.extend(detalhes[:120])
    if len(detalhes) > 120:
        out.append(f"    ... +{len(detalhes) - 120}")
    sumiu = []
    for k in set(i0) & set(i1):
        a, b = i0[k], i1[k]
        if len(a) == len(b):
            ca = sum(1 for p in a if p["data"])
            cb = sum(1 for p in b if p["data"])
            if cb < ca:
                sumiu.append((k[0], sorted(k[1]), [p["data"] for p in a], [p["data"] for p in b],
                              [p["observacao"][:90] for p in b if not p["data"]]))
    out.append(f"  pares com data que existia e sumiu: {len(sumiu)}")
    for s in sorted(sumiu)[:80]:
        out.append(f"    {s}")
    return e1, p1, k1


def varredura(slug, eds, par, cla, out):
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
    n2 = 0
    for (d, c), ps in sorted(dia.items()):
        if len(ps) > 1:
            n2 += 1
            out.append(f"    2 jogos no mesmo dia: {d} {c}: " + " | ".join(
                f"{p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} ({p['fase']} {p['grupo']} r{p['rodada']}; {p['resultado_especial']})" for p in ps))
    out.append(f"    total clube com 2 jogos no mesmo dia: {n2}")
    for t, e in eds.items():
        if e.get("vice") and not e.get("campeao"):
            out.append(f"    vice sem campeão: {t}")
        if "0000" in (e.get("ano_inicio", ""), e.get("ano_fim", "")):
            out.append(f"    ano 0000: {t}")
        cs = sorted(cla.get(t, []), key=lambda c: gi(c["posicao"]) or 999)
        if e.get("campeao") and cs and cs[0]["clube"] != e["campeao"]:
            out.append(f"    campeão fora do 1º: {t} campeão {e['campeao']} / 1º {cs[0]['clube']}")
        if e.get("vice") and len(cs) > 1 and cs[1]["clube"] != e["vice"]:
            out.append(f"    vice fora do 2º: {t} vice {e['vice']} / 2º {cs[1]['clube']}")
    for p in par:
        if p["data"]:
            try:
                datetime.date.fromisoformat(p["data"])
            except ValueError:
                out.append(f"    data inválida: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']}")
    nf = 0
    for p in par:
        e = eds.get(p["temporada"])
        if e and p["data"]:
            j = janela(e)
            try:
                d = datetime.date.fromisoformat(p["data"])
            except ValueError:
                continue
            if j and not (j[0] <= d <= j[1]):
                nf += 1
                if nf <= 40:
                    out.append(f"    data fora da janela: {p['temporada']} {p['data']} {p['mandante']} x {p['visitante']} ({p['fase']})")
    out.append(f"    total data fora da janela: {nf}")
    nomes = set(clubes) | {p["mandante"] for p in par} | {p["visitante"] for p in par}
    for n in sorted(nomes):
        if re.fullmatch(r"[\d\s]+", n) or re.search(r"[�Ãâ\u0080-\u009f]", n):
            out.append(f"    nome estranho: {n!r}")
    for n in sorted(({p["mandante"] for p in par} | {p["visitante"] for p in par}) - clubes):
        out.append(f"    clube do jogo fora do clubes.csv: {n!r}")
    for f in ("artilheiros", "gols"):
        for r in ler(slug, f):
            nome = r.get("jogador", "")
            if re.search(r"[�]|Ã[\x80-\xbf]", nome) or re.fullmatch(r"[\d\s]*", nome) or "]" in nome:
                out.append(f"    nome estranho ({f}): {nome!r}")
    for t, cs in cla.items():
        cs = sorted(cs, key=lambda c: gi(c["posicao"]) or 999)
        for a, b in zip(cs, cs[1:]):
            pa, pb = gi(a["pontos"]), gi(b["pontos"])
            if pa is not None and pb is not None and pb > pa and gi(a["jogos"]) == gi(b["jogos"]):
                out.append(f"    pontos fora de ordem: {t} {a['posicao']}º {a['clube']} {pa} < {b['posicao']}º {b['clube']} {pb} ({b['fonte'][:50]})")
        dup = [c for c, n in collections.Counter(c["clube"] for c in cs).items() if n > 1]
        if dup:
            out.append(f"    clube duplicado na classificação: {t} {dup}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    slugs = sys.argv[1:] or SLUGS
    for slug in slugs:
        out = []
        eds1, par1, cla1 = comparar(slug, out)
        varredura(slug, eds1, par1, cla1, out)
        txt = "\n".join(out)
        (Path(__file__).parent / f"regressao_{slug}.txt").write_text(txt, encoding="utf-8")
        print(f"{slug}: {len(out)} linhas")


if __name__ == "__main__":
    main()
