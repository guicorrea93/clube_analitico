"""RC6 / CC20 (copiado do CC16): regressão das 41 ligas da CONCACAF (pacote de e0e2d069f, o do site, x origin/main = 430c1fe4).
Uso: python revisao/RC6/CC20/regressao.py > revisao/RC6/CC20/regressao_saida.txt
     (detalhe linha a linha em revisao/RC6/CC20/regressao_detalhe.txt)
"""
import csv, io, subprocess, re, sys
from collections import defaultdict, Counter

BASE = "e0e2d069f"
NOVO = "origin/main"
SLUGS = [s + "-1" for s in "aia aru atg bah ber blz bon brb can cay crc cub cuw dma dom glp grn gua guf guy hai hon jam lca mex msr mtq nca pan pur skn slv smn sur sxm tca tri usa vgb vin vir".split()]
DET = open("revisao/RC6/CC20/regressao_detalhe.txt", "w", encoding="utf-8")


def ler_atual(slug, arq):
    return ler_antigo(slug, arq, NOVO)


def ler_antigo(slug, arq, ref=BASE):
    try:
        t = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True,
                           check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))


def pos(lista, p):
    return [r["clube"] for r in lista if r["posicao"] == str(p)]


def ngols(js):
    n = 0
    for j in js:
        try:
            n += int(j["gols_mandante"] or 0) + int(j["gols_visitante"] or 0)
        except ValueError:
            pass
    return n


def chave_jogo(j):
    return (j["temporada"], j["fonte_id"], j["mandante"], j["visitante"])


def motivo_data(obs):
    o = obs.lower()
    for k, rot in [("data entre", "intervalo"), ("dá só o mês", "mês"), ("adiad", "adiado/ppd"), ("ppd", "adiado/ppd"),
                   ("não jogad", "not played"), ("not played", "not played"), ("cancel", "cancelado"),
                   ("data provável", "data provável")]:
        if k in o:
            return rot
    return "SEM MOTIVO NA OBS"


def main():
    tot = Counter()
    for slug in SLUGS:
        print("=" * 110)
        print(slug)
        DET.write("=" * 110 + f"\n{slug}\n")
        eda = {e["temporada"]: e for e in ler_antigo(slug, "edicoes")}
        edn = {e["temporada"]: e for e in ler_atual(slug, "edicoes")}
        cla, cln = defaultdict(list), defaultdict(list)
        for r in ler_antigo(slug, "classificacao_final"):
            cla[r["temporada"]].append(r)
        for r in ler_atual(slug, "classificacao_final"):
            cln[r["temporada"]].append(r)
        pa, pn = ler_antigo(slug, "partidas"), ler_atual(slug, "partidas")
        arta, artn = ler_antigo(slug, "artilheiros"), ler_atual(slug, "artilheiros")
        clua = {c["clube"]: c for c in ler_antigo(slug, "clubes")}
        clun = {c["clube"]: c for c in ler_atual(slug, "clubes")}
        ga, gn = ler_antigo(slug, "gols"), ler_atual(slug, "gols")
        print(f"edições {len(eda)} -> {len(edn)}; jogos {len(pa)} -> {len(pn)}; gols(linhas) {len(ga)} -> {len(gn)}; "
              f"artilheiros {len(arta)} -> {len(artn)}; clubes {len(clua)} -> {len(clun)}; "
              f"linhas de classificação {sum(map(len, cla.values()))} -> {sum(map(len, cln.values()))}")
        if set(clua) ^ set(clun):
            print("  clubes sumidos:", sorted(set(clua) - set(clun)), "| novos:", sorted(set(clun) - set(clua)))
        if set(eda) ^ set(edn):
            print("  edições sumidas:", sorted(set(eda) - set(edn)), "| novas:", sorted(set(edn) - set(eda)))
        # clubes: campos mudados
        for c in sorted(set(clua) & set(clun)):
            a, n = clua[c], clun[c]
            dif = [k for k in n if a.get(k) != n.get(k)]
            if dif:
                DET.write(f"  clube {c}: " + "; ".join(f"{k}: {a.get(k)!r} -> {n.get(k)!r}" for k in dif) + "\n")
                tot[(slug, "clube mudado")] += 1
        # edições
        for t in edn:
            a, n = eda.get(t), edn[t]
            if not a:
                continue
            for k in ("campeao", "vice", "num_clubes", "ano_inicio", "ano_fim", "pontos_vitoria"):
                if a.get(k) != n.get(k):
                    print(f"  EDIÇÃO {t} {k}: {a.get(k)!r} -> {n.get(k)!r}")
            for k in ("formato", "fontes", "observacao", "nome_oficial"):
                if a.get(k) != n.get(k):
                    DET.write(f"  edição {t} {k}: {a.get(k)!r} -> {n.get(k)!r}\n")
                    tot[(slug, f"edição {k}")] += 1
        # classificação
        rebA = {(t, r["clube"]) for t, l in cla.items() for r in l if r["situacao"] == "rebaixado"}
        rebN = {(t, r["clube"]) for t, l in cln.items() for r in l if r["situacao"] == "rebaixado"}
        print(f"  rebaixados {len(rebA)} -> {len(rebN)}")
        tot["reb_antes"] += len(rebA); tot["reb_depois"] += len(rebN)
        for t, c in sorted(rebN - rebA):
            r = [x for x in cln[t] if x["clube"] == c][0]
            sp = "SEM POSIÇÃO/NÚMEROS" if not r["jogos"] else f"{r['posicao']}º {r['jogos']}j"
            ant = [x for x in cla.get(t, []) if x["clube"] == c]
            print(f"    + {t} {c} ({sp}; pos {r['posicao']}; antes: {'linha existia' if ant else 'sem linha'}) "
                  f"obs: {r['observacao'][:150]!r}")
        for t, c in sorted(rebA - rebN):
            r = [x for x in cln.get(t, []) if x["clube"] == c]
            print(f"    - {t} {c} (agora: {r[0]['situacao'] + ' | ' + r[0]['observacao'][:150] if r else 'linha sumiu'})")
        for t in sorted(set(cla) | set(cln)):
            la, ln = cla.get(t, []), cln.get(t, [])
            if pos(la, 1) != pos(ln, 1) or pos(la, 2) != pos(ln, 2) or pos(la, 3) != pos(ln, 3):
                print(f"  PÓDIO {t}: {pos(la,1)}/{pos(la,2)}/{pos(la,3)} -> {pos(ln,1)}/{pos(ln,2)}/{pos(ln,3)}")
            ca = [r["clube"] for r in la if r["situacao"] == "campeao"]
            cn = [r["clube"] for r in ln if r["situacao"] == "campeao"]
            if ca != cn:
                print(f"  CAMPEÃO (situação) {t}: {ca} -> {cn}")
            va = [r["clube"] for r in la if r["situacao"] == "vice"]
            vn = [r["clube"] for r in ln if r["situacao"] == "vice"]
            if va != vn:
                print(f"  VICE (situação) {t}: {va} -> {vn}")
            if len(la) != len(ln):
                print(f"  classificação {t}: {len(la)} -> {len(ln)} linhas; saíram {sorted({r['clube'] for r in la} - {r['clube'] for r in ln})}, "
                      f"entraram {sorted({r['clube'] for r in ln} - {r['clube'] for r in la})}")
            ma = {r["clube"]: r for r in la}
            for r in ln:
                a = ma.get(r["clube"])
                if not a:
                    continue
                dif = [k for k in ("posicao", "jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra",
                                   "pontos", "ajuste_pontos", "situacao", "fonte", "observacao") if a[k] != r[k]]
                if dif:
                    DET.write(f"  classif {t} {r['clube']}: " + "; ".join(f"{k}: {a[k]!r} -> {r[k]!r}" for k in dif) + "\n")
                    num = [k for k in dif if k not in ("fonte", "observacao", "situacao")]
                    if num:
                        tot[(slug, "classif números")] += 1
                        print(f"  classif-números {t} {r['clube']}: " + "; ".join(f"{k} {a[k]}->{r[k]}" for k in num))
            # sem posição no fim e não vice
            sp = [r for r in ln if not r["posicao"] or (not r["jogos"] and "posição desconhecida" in r["observacao"])]
            for r in ln:
                if not r["posicao"]:
                    tot["pos_vazia"] += 1
                    DET.write(f"  POSIÇÃO VAZIA {t} {r['clube']} jogos={r['jogos']!r} situação={r['situacao']} fonte={r['fonte']!r} obs={r['observacao'][:120]!r}\n")
                    if r["jogos"] or r["situacao"] in ("campeao", "vice"):
                        print(f"  !! posição vazia em linha com números/campeão/vice: {t} {r['clube']} {r['situacao']}")
            if sp:
                maxcom = max([int(r["posicao"]) for r in ln if r not in sp and r["posicao"]] or [0])
                for r in sp:
                    ok = (not r["posicao"] or int(r["posicao"]) > maxcom) and r["situacao"] != "vice"
                    DET.write(f"  sem-posição {t} {r['clube']} pos {r['posicao']} (máx. com posição {maxcom}) "
                              f"situação {r['situacao']} -> {'OK' if ok else 'PROBLEMA'}\n")
                    if not ok:
                        print(f"  !! sem-posição fora do fim/vice: {t} {r['clube']} pos {r['posicao']} {r['situacao']}")
        # jogos
        ia = defaultdict(list)
        for j in pa:
            ia[chave_jogo(j)].append(j)
        inn = defaultdict(list)
        for j in pn:
            inn[chave_jogo(j)].append(j)
        so_a = [j for k, l in ia.items() for j in l[len(inn.get(k, [])):]]
        so_n = [j for k, l in inn.items() for j in l[len(ia.get(k, [])):]]
        # segunda tentativa: mesmo temporada+mandante+visitante+data
        def k2(j):
            return (j["temporada"], j["mandante"], j["visitante"], j["data"], j["gols_mandante"], j["gols_visitante"])
        m2 = defaultdict(list)
        for j in so_n:
            m2[k2(j)].append(j)
        pares = []
        resto_a = []
        for j in so_a:
            l = m2.get(k2(j))
            if l:
                pares.append((j, l.pop(0)))
            else:
                resto_a.append(j)
        resto_n = [j for l in m2.values() for j in l]
        for j in resto_a:
            print(f"  JOGO SUMIU: {j['temporada']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} "
                  f"{j['visitante']} [{j['resultado_especial']}] {j['fonte_id']} obs={j['observacao'][:80]!r}")
        cnt_novo = Counter()
        for j in resto_n:
            cnt_novo[(j["temporada"], j["resultado_especial"])] += 1
            DET.write(f"  jogo novo: {j['temporada']} {j['data']} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} "
                      f"{j['visitante']} [{j['resultado_especial']}] {j['fonte_id']} obs={j['observacao'][:120]!r}\n")
        if resto_n:
            print(f"  jogos novos: {len(resto_n)}: " + ", ".join(f"{t} {e or '-'} x{n}" for (t, e), n in sorted(cnt_novo.items())))
        # pares: mudanças de campo
        for k in ia:
            for a, n in zip(ia[k], inn.get(k, [])):
                pares.append((a, n))
        mud = Counter()
        datas = Counter()
        for a, n in pares:
            dif = [f for f in ("data", "hora", "fase", "grupo", "rodada", "mandante", "visitante", "gols_mandante",
                               "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial",
                               "observacao", "fonte_id", "gols_texto") if a[f] != n[f]]
            if not dif:
                continue
            for f in dif:
                mud[f] += 1
            if "data" in dif:
                tipo = ("tinha->vazia " + motivo_data(n["observacao"])) if a["data"] and not n["data"] else \
                       ("vazia->tem" if not a["data"] else "trocou")
                datas[tipo] += 1
                DET.write(f"  DATA {n['temporada']} {a['data'] or '-'} -> {n['data'] or '-'} [{tipo}] {n['mandante']} x "
                          f"{n['visitante']} {n['fonte_id']} obs={n['observacao'][:160]!r}\n")
                if tipo in ("trocou", "vazia->tem") or "SEM MOTIVO" in tipo:
                    print(f"  data {tipo}: {n['temporada']} {a['data'] or '-'} -> {n['data'] or '-'} {n['mandante']} x "
                          f"{n['visitante']} {n['fonte_id']} obs={n['observacao'][:120]!r}")
            outros = [f for f in dif if f not in ("data", "observacao")]
            if outros:
                DET.write(f"  jogo {n['temporada']} {n['data']} {n['mandante']} x {n['visitante']} {n['fonte_id']}: " +
                          "; ".join(f"{f}: {a[f]!r} -> {n[f]!r}" for f in dif if f != "observacao") +
                          (f"; obs: {a['observacao'][:100]!r} -> {n['observacao'][:140]!r}" if "observacao" in dif else "") + "\n")
                if any(f in outros for f in ("gols_mandante", "gols_visitante", "resultado_especial", "mandante", "visitante")):
                    print(f"  jogo mudou {n['temporada']} {n['data']} {n['mandante']} x {n['visitante']} {n['fonte_id']}: " +
                          "; ".join(f"{f}: {a[f]!r}->{n[f]!r}" for f in outros if f not in ("fonte_id",)))
            elif dif == ["observacao"]:
                DET.write(f"  obs {n['temporada']} {n['data']} {n['mandante']} x {n['visitante']} {n['fonte_id']}: "
                          f"{a['observacao'][:120]!r} -> {n['observacao'][:160]!r}\n")
        pid = [(a, n) for a, n in pares if a["id"] != n["id"]]
        if pid:
            print(f"  partida_id mudou em {len(pid)} jogos pareados; ex.: " + "; ".join(f"{a['id']}->{n['id']} ({n['temporada']} {n['mandante']} x {n['visitante']})" for a, n in pid[:4]))
        tot["pid_mud"] += len(pid)
        tot["jogos_a"] += len(pa); tot["jogos_n"] += len(pn)
        trans = Counter((a["resultado_especial"], n["resultado_especial"]) for a, n in pares if a["resultado_especial"] != n["resultado_especial"])
        if trans:
            print("  resultado_especial (antes->agora):", dict(trans))
        for a, n in pares:
            if n["resultado_especial"] in ("vit_m", "vit_v") and a["resultado_especial"] != n["resultado_especial"]:
                ok = (a["resultado_especial"] == "wo" and not n["gols_mandante"] and not n["gols_visitante"]
                      and "sem placar" in n["observacao"] and a["observacao"] == n["observacao"])
                DET.write(f"  VIT {n['temporada']} {n['data']} {n['mandante']} x {n['visitante']} {a['resultado_especial']}->{n['resultado_especial']} "
                          f"placar={n['gols_mandante']!r}-{n['gols_visitante']!r} obs={n['observacao'][:120]!r} {'OK' if ok else 'VER'}\n")
                if not ok:
                    print(f"  !! vit_m/vit_v a conferir: {n['temporada']} {n['data']} {n['mandante']} x {n['visitante']} {n['fonte_id']} "
                          f"{a['resultado_especial']!r}->{n['resultado_especial']} placar {n['gols_mandante']!r}-{n['gols_visitante']!r} obs={n['observacao'][:100]!r}")
        if mud:
            print("  campos mudados nos jogos pareados:", dict(mud))
        if datas:
            print("  datas:", dict(datas))
        # edições: nº de jogos, gols, datas vazias, fora da janela
        ja, jn = defaultdict(list), defaultdict(list)
        for j in pa:
            ja[j["temporada"]].append(j)
        for j in pn:
            jn[j["temporada"]].append(j)
        for t in sorted(set(ja) | set(jn)):
            A, N = ja.get(t, []), jn.get(t, [])
            va, vn = sum(1 for j in A if not j["data"]), sum(1 for j in N if not j["data"])
            if len(A) != len(N) or ngols(A) != ngols(N) or va != vn:
                DET.write(f"  ed {t}: jogos {len(A)}->{len(N)}, gols {ngols(A)}->{ngols(N)}, datas vazias {va}->{vn}\n")
            e = edn.get(t)
            if e:
                fora = [j for j in N if j["data"] and not (int(e["ano_inicio"]) <= int(j["data"][:4]) <= int(e["ano_fim"]))]
                foraA = [j for j in A if j["data"] and not (int(eda[t]["ano_inicio"]) <= int(j["data"][:4]) <= int(eda[t]["ano_fim"]))] if t in eda else []
                if len(fora) > len(foraA):
                    print(f"  DATA FORA DA JANELA {t}: {len(foraA)} -> {len(fora)}")
        # artilheiros
        ka = {(r["temporada"], r["jogador"], r["clube"], r["gols"]) for r in arta}
        kn = {(r["temporada"], r["jogador"], r["clube"], r["gols"]) for r in artn}
        for x in sorted(ka - kn):
            print(f"  artilheiro saiu: {x}")
        for x in sorted(kn - ka):
            print(f"  artilheiro entrou: {x}")
        # varreduras simples no atual
        vist = Counter()
        dia = Counter()
        for j in pn:
            if j["mandante"] == j["visitante"]:
                print(f"  VARREDURA clube x ele mesmo: {j['temporada']} {j['data']} {j['mandante']}")
            if j["data"] and j["resultado_especial"] not in ("anulado",):
                vist[(j["data"], j["mandante"], j["visitante"])] += 1
                dia[(j["data"], j["mandante"])] += 1
                dia[(j["data"], j["visitante"])] += 1
        rep = [k for k, n in vist.items() if n > 1]
        dois = [k for k, n in dia.items() if n > 1]
        print(f"  varredura: jogos repetidos (mesmo dia, clubes) {len(rep)}; clube 2x no dia {len(dois)}")
        for k in rep:
            DET.write(f"  repetido {k}\n")
        for t, e in edn.items():
            if e["vice"] and not e["campeao"]:
                print(f"  vice sem campeão (D-31): {t}")
        for c in clun:
            if re.fullmatch(r"[\d\s]+", c) or "�" in c or "Ã" in c:
                print(f"  nome estranho: {c!r}")
        if any("0000" in (j["data"] or "") for j in pn):
            print("  ano 0000!")
    print("=" * 110)
    print(f"TOTAL jogos {tot['jogos_a']} -> {tot['jogos_n']}; partida_id mudado {tot['pid_mud']}")
    print(f"TOTAL rebaixados nas 41: {tot['reb_antes']} -> {tot['reb_depois']}; linhas com posição vazia: {tot['pos_vazia']}")


main()
DET.close()
