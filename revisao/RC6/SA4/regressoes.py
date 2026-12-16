"""RC6 / SA4: compara o pacote de 773deb0b (o que está no banco e no site) com o atual, por edição, e faz
varreduras simples. Uso: python revisao/RC6/SA4/regressoes.py  (da raiz do projeto). Só leitura.
Saída: revisao/RC6/SA4/regressoes_saida.txt
"""
import csv, io, subprocess, collections, re, os

COMPS = ["bol-1", "ven-1", "arg-2", "col-2", "ecu-2", "uru-2", "par-2", "arg-copa", "chi-copa", "col-copa",
         "ecu-copa", "par-copa", "uru-copa", "ven-copa"]
BASE = "773deb0b"
OUT = os.path.join("revisao", "RC6", "SA4")


def ler_git(slug, arq):
    try:
        t = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}"], capture_output=True,
                           check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))


def ler_atual(slug, arq):
    p = f"data/coleta/{slug}/pacote/{arq}"
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def novo():
    return dict(campeao="", vice="", ano_i="", ano_f="", oficial="", terceiro="", jogos=0, gols=0, ncl=0,
                datas_vazias=0, fora=0, clubes=set(), rebaixados=set(), obs_ed="", obs_cl=0, nfases=0,
                fases="", wo=0)


def resumo(ed, cl, pa, fa):
    r = collections.defaultdict(novo)
    for e in ed:
        x = r[e["temporada"]]
        x.update(campeao=e.get("campeao", ""), vice=e.get("vice", ""), ano_i=e.get("ano_inicio", ""),
                 ano_f=e.get("ano_fim", ""), oficial=e.get("formato", ""), obs_ed=e.get("observacao", ""))
    for c in cl:
        x = r[c["temporada"]]
        x["ncl"] += 1
        x["clubes"].add(c["clube"])
        if c["posicao"] == "3":
            x["terceiro"] += ("/" if x["terceiro"] else "") + c["clube"]
        if "rebaix" in (c.get("situacao") or ""):
            x["rebaixados"].add(c["clube"])
        if c.get("observacao"):
            x["obs_cl"] += 1
    for f in fa:
        x = r[f["temporada"]]
        x["nfases"] += 1
    fs = collections.defaultdict(list)
    for f in fa:
        fs[f["temporada"]].append((int(f["ordem"] or 0), f["fase"], f["tipo"], f.get("num_grupos", "")))
    for t, l in fs.items():
        r[t]["fases"] = " | ".join(f"{a}:{b}({c}{','+d if d else ''})" for a, b, c, d in sorted(l))
    for p in pa:
        x = r[p["temporada"]]
        x["jogos"] += 1
        try:
            x["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        if p.get("resultado_especial"):
            x["wo"] += 1
        d = p["data"]
        if not d:
            x["datas_vazias"] += 1
        else:
            y = int(d[:4])
            try:
                ai, af = int(x["ano_i"]), int(x["ano_f"] or x["ano_i"])
                if y < ai or y > af:
                    x["fora"] += 1
            except ValueError:
                pass
        x["clubes"].add(p["mandante"])
        x["clubes"].add(p["visitante"])
    return r


def chave(p):
    return (p["temporada"], p["fase"], p["mandante"], p["visitante"])


def dif_jogos(pa, pb):
    """Jogos por (temporada, fase, mandante, visitante) em ordem; lista as mudanças de placar/data/especial."""
    ga, gb = collections.defaultdict(list), collections.defaultdict(list)
    for p in pa:
        ga[chave(p)].append(p)
    for p in pb:
        gb[chave(p)].append(p)
    out = collections.defaultdict(list)
    for k in set(ga) | set(gb):
        la, lb = ga.get(k, []), gb.get(k, [])
        if len(la) != len(lb):
            out[k[0]].append(f"{k[1]}: {k[2]} x {k[3]}: {len(la)} -> {len(lb)} jogos")
            continue
        la = sorted(la, key=lambda p: (p["data"], p["id"]))
        lb = sorted(lb, key=lambda p: (p["data"], p["id"]))
        for a, b in zip(la, lb):
            d = []
            if (a["gols_mandante"], a["gols_visitante"]) != (b["gols_mandante"], b["gols_visitante"]):
                d.append(f"placar {a['gols_mandante']}-{a['gols_visitante']}->{b['gols_mandante']}-{b['gols_visitante']}")
            if (a["penaltis_mandante"], a["penaltis_visitante"]) != (b["penaltis_mandante"], b["penaltis_visitante"]):
                d.append(f"pên {a['penaltis_mandante']}-{a['penaltis_visitante']}->{b['penaltis_mandante']}-{b['penaltis_visitante']}")
            if a["resultado_especial"] != b["resultado_especial"]:
                d.append(f"esp {a['resultado_especial']!r}->{b['resultado_especial']!r}")
            if a["data"] != b["data"]:
                d.append(f"data {a['data'] or '-'}->{b['data'] or '-'}")
            if a["grupo"] != b["grupo"]:
                d.append(f"grupo {a['grupo']!r}->{b['grupo']!r}")
            if d:
                out[k[0]].append(f"{k[1]}: {k[2]} x {k[3]} ({b['data'] or a['data']}): " + ", ".join(d))
    return out


def varrer(slug, pa, ed, cl, clubes, fa):
    probs = []
    porjogo = collections.Counter()
    pordia = collections.Counter()
    for p in pa:
        if p["mandante"] == p["visitante"]:
            probs.append(f"clube x ele mesmo: {p['temporada']} {p['data']} {p['mandante']}")
        if p["data"]:
            k = (p["temporada"], p["data"], frozenset([p["mandante"], p["visitante"]]))
            porjogo[k] += 1
            for c in (p["mandante"], p["visitante"]):
                pordia[(p["temporada"], p["data"], c)] += 1
    for k, n in porjogo.items():
        if n > 1:
            probs.append(f"jogo repetido: {k[0]} {k[1]} {' x '.join(sorted(k[2]))} ({n})")
    dois = sorted(k for k, n in pordia.items() if n > 1)
    for k in dois[:30]:
        probs.append(f"clube com {pordia[k]} jogos no dia: {k[0]} {k[1]} {k[2]}")
    if len(dois) > 30:
        probs.append(f"... mais {len(dois) - 30} casos de clube com 2+ jogos no dia")
    probs.append(f"total clube com 2+ jogos no dia: {len(dois)}")
    for e in ed:
        if e.get("vice") and not e.get("campeao"):
            probs.append(f"vice sem campeão (D-31): {e['temporada']} vice {e['vice']}")
        for campo in ("temporada", "ano_inicio", "ano_fim"):
            if e.get(campo, "").startswith("0000"):
                probs.append(f"ano 0000: {e['temporada']}")
    nomes = set()
    for p in pa:
        nomes.add(p["mandante"]); nomes.add(p["visitante"])
    for c in cl:
        nomes.add(c["clube"])
    for c in clubes:
        nomes.add(c["clube"])
    for n in sorted(nomes):
        if re.fullmatch(r"[\d\s.]+", n) or "�" in n or "Ã" in n or "Â" in n:
            probs.append(f"nome suspeito: {n!r}")
    cad = {c["clube"] for c in clubes}
    falt = sorted(nomes - cad)
    if falt:
        probs.append(f"clube sem cadastro em clubes.csv: {falt[:20]}")
    for p in pa:
        if p["data"].startswith("0000"):
            probs.append(f"data 0000: {p['id']}")
    # data fora da janela da edição
    jan = {e["temporada"]: (e.get("ano_inicio"), e.get("ano_fim") or e.get("ano_inicio")) for e in ed}
    fora = []
    for p in pa:
        if p["data"] and p["temporada"] in jan:
            try:
                ai, af = int(jan[p["temporada"]][0]), int(jan[p["temporada"]][1])
            except (TypeError, ValueError):
                continue
            if not ai <= int(p["data"][:4]) <= af:
                fora.append(f"{p['temporada']} {p['data']} {p['mandante']} x {p['visitante']} ({p['fase']})")
    for x in fora:
        probs.append("data fora da edição: " + x)
    # fases 'Desempate' dentro da soma da classificação (J da classificação = jogos fora de Desempate?)
    tipos = {(f["temporada"], f["fase"]): f["tipo"] for f in fa}
    jtot = collections.Counter()
    jsem = collections.Counter()
    for p in pa:
        for c in (p["mandante"], p["visitante"]):
            jtot[(p["temporada"], c)] += 1
            if not p["fase"].startswith("Desempate"):
                jsem[(p["temporada"], c)] += 1
    soma_desemp = []
    for c in cl:
        k = (c["temporada"], c["clube"])
        try:
            j = int(c["jogos"] or -1)
        except ValueError:
            continue
        if jtot[k] != jsem[k] and j == jtot[k] and j != jsem[k]:
            soma_desemp.append(f"{c['temporada']} {c['clube']} J={j} (com Desempate {jtot[k]}, sem {jsem[k]})")
    for x in soma_desemp:
        probs.append("classificação soma Desempate: " + x)
    # grupos: fase tipo grupos com jogos sem grupo; fase liga com jogos com grupo
    for (t, fase), tipo in sorted(tipos.items()):
        js = [p for p in pa if p["temporada"] == t and p["fase"] == fase]
        if not js:
            continue
        com = sum(1 for p in js if p["grupo"])
        if tipo == "grupos" and com < len(js):
            probs.append(f"fase de grupos com jogos sem grupo: {t} {fase}: {len(js) - com} de {len(js)}")
        if tipo == "liga" and com:
            probs.append(f"fase liga com grupo: {t} {fase}: {com} de {len(js)}")
    # rebaixados por playoff/relegation playoff
    for c in cl:
        if "rebaix" in (c.get("situacao") or "") and re.search(r"(?i)playoff", c.get("observacao") or ""):
            probs.append(f"rebaixado com 'playoff' na nota: {c['temporada']} {c['clube']}: {c['observacao'][:120]}")
    return probs


def main():
    linhas = []
    for slug in COMPS:
        ea, ca, pa, ka, fa_ = (ler_git(slug, a) for a in ("edicoes.csv", "classificacao_final.csv", "partidas.csv",
                                                           "clubes.csv", "fases.csv"))
        eb, cb, pb, kb, fb = (ler_atual(slug, a) for a in ("edicoes.csv", "classificacao_final.csv",
                                                            "partidas.csv", "clubes.csv", "fases.csv"))
        ra, rb = resumo(ea, ca, pa, fa_), resumo(eb, cb, pb, fb)
        linhas.append(f"===== {slug}: edições {len(ea)} -> {len(eb)}; jogos {len(pa)} -> {len(pb)}; "
                      f"linhas class. {len(ca)} -> {len(cb)}; clubes {len(ka)} -> {len(kb)}")
        sa, sb = {c['clube'] for c in ka}, {c['clube'] for c in kb}
        if sa - sb:
            linhas.append(f"  clubes sumidos do cadastro: {sorted(sa - sb)}")
        if sb - sa:
            linhas.append(f"  clubes novos no cadastro: {sorted(sb - sa)}")
        da = {c["clube"]: c for c in ka}
        for c in kb:
            a = da.get(c["clube"])
            if a and (a["regiao"], a["cidade"]) != (c["regiao"], c["cidade"]):
                linhas.append(f"  cadastro {c['clube']}: {a['regiao']}/{a['cidade']} -> {c['regiao']}/{c['cidade']}")
            if a and a["nomes_fonte"] != c["nomes_fonte"]:
                xa, xb = set(a["nomes_fonte"].split("|")), set(c["nomes_fonte"].split("|"))
                linhas.append(f"  nomes_fonte {c['clube']}: +{sorted(xb - xa)[:6]} -{sorted(xa - xb)[:6]}")
        dj = dif_jogos(pa, pb)
        for t in sorted(set(ra) | set(rb)):
            a, b = ra.get(t), rb.get(t)
            if t not in ra or not (a["campeao"] or a["jogos"] or a["ncl"]):
                linhas.append(f"  {t}: EDIÇÃO NOVA camp={b['campeao']} vice={b['vice']} jogos={b['jogos']} cl={b['ncl']}")
                continue
            if t not in rb or not (b["campeao"] or b["jogos"] or b["ncl"]):
                linhas.append(f"  {t}: EDIÇÃO SUMIU (era camp={a['campeao']} vice={a['vice']} jogos={a['jogos']})")
                continue
            dif = []
            for k in ("campeao", "vice", "terceiro", "jogos", "gols", "ncl", "datas_vazias", "fora", "ano_i",
                      "ano_f", "oficial", "wo", "obs_cl", "nfases"):
                if a[k] != b[k]:
                    dif.append(f"{k} {a[k]!r}->{b[k]!r}")
            if a["rebaixados"] != b["rebaixados"]:
                dif.append(f"rebaixados +{sorted(b['rebaixados'] - a['rebaixados'])} -{sorted(a['rebaixados'] - b['rebaixados'])}")
            if a["obs_ed"] != b["obs_ed"]:
                dif.append("obs_edição mudou")
            if a["fases"] != b["fases"]:
                dif.append(f"fases [{a['fases']}] -> [{b['fases']}]")
            novos, sum_ = b["clubes"] - a["clubes"], a["clubes"] - b["clubes"]
            if novos:
                dif.append(f"clubes+ {sorted(novos)}")
            if sum_:
                dif.append(f"clubes- {sorted(sum_)}")
            if dif or dj.get(t):
                linhas.append(f"  {t}: " + ("; ".join(dif) if dif else "(só jogos)"))
            if dj.get(t):
                l = dj[t]
                for x in l[:12]:
                    linhas.append(f"      jogo {x}")
                if len(l) > 12:
                    linhas.append(f"      ... mais {len(l) - 12} jogos mudados em {t}")
        # mudanças na classificação (posição por clube)
        pa_ = {(c["temporada"], c["clube"]): c for c in ca}
        mud = collections.defaultdict(list)
        for c in cb:
            a = pa_.get((c["temporada"], c["clube"]))
            if a is None:
                continue
            ks = [k for k in ("posicao", "jogos", "pontos", "ajuste_pontos", "situacao") if a[k] != c[k]]
            if ks:
                mud[c["temporada"]].append(f"{c['clube']}: " + ", ".join(f"{k} {a[k]}->{c[k]}" for k in ks))
        for t in sorted(mud):
            linhas.append(f"  classif {t}: " + "; ".join(mud[t][:8]) + (f" (+{len(mud[t]) - 8})" if len(mud[t]) > 8 else ""))
        linhas.append(f"  -- varreduras ({slug}) [NOVO = não estava em {BASE}]:")
        va = set(varrer(slug, pa, ea, ca, ka, fa_))
        vb = varrer(slug, pb, eb, cb, kb, fb)
        for p in vb:
            linhas.append(("   NOVO " if p not in va and not p.startswith("total") else "   ") + p)
        for p in sorted(va - set(vb)):
            if not p.startswith("total"):
                linhas.append("   SAIU " + p)
    with open(os.path.join(OUT, "regressoes_saida.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    print(len(linhas), "linhas")


if __name__ == "__main__":
    main()
