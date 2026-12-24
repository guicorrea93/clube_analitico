"""RC6 / CC7: regressão do pacote (1ª revisão de 16/12, 56be6d25^ e atual) de dom-1, guy-1 e pur-1.

Uso: python -I revisao/RC6/CC7/regressao.py <slug> <commit_rev1> [<commit_antes>]
Compara por edição: campeão, vice, 3º, nº de jogos, gols, clubes na classificação, datas vazias,
datas fora da janela, rebaixados; e jogo a jogo (pelo id interno) os campos que mudaram.
Saída: texto em stdout.
"""
import csv, io, subprocess, sys, collections, re

RAIZ = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
ARQS = ["edicoes", "partidas", "classificacao_final", "clubes", "gols", "artilheiros", "fases", "tabelas_publicadas", "conferencia"]


def ler(slug, commit, arq):
    if commit == "atual":
        try:
            with open(f"{RAIZ}\\data\\coleta\\{slug}\\pacote\\{arq}.csv", encoding="utf-8") as f:
                return list(csv.DictReader(f))
        except FileNotFoundError:
            return []
    r = subprocess.run(["git", "-C", RAIZ, "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    if r.returncode != 0:
        return []
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def resumo(slug, commit):
    d = {a: ler(slug, commit, a) for a in ARQS}
    ed = {e["temporada"]: e for e in d["edicoes"]}
    por = collections.defaultdict(lambda: {"jogos": 0, "gols": 0, "sem_data": 0, "fora": [], "clas": 0, "terceiro": "", "rebaix": set(), "data_entre": 0})
    for p in d["partidas"]:
        t = p["temporada"]; x = por[t]
        x["jogos"] += 1
        try:
            x["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        if not p["data"]:
            x["sem_data"] += 1
        else:
            e = ed.get(t)
            if e:
                a = int(p["data"][:4])
                if a < int(e["ano_inicio"]) or a > int(e["ano_fim"]) + (1 if e["ano_fim"] == e["ano_inicio"] else 0):
                    x["fora"].append(p["data"] + " " + p["mandante"] + " x " + p["visitante"])
        if "data entre" in (p.get("observacao") or ""):
            x["data_entre"] += 1
    for c in d["classificacao_final"]:
        x = por[c["temporada"]]
        x["clas"] += 1
        if c["posicao"] == "3":
            x["terceiro"] = c["clube"]
        if "rebaix" in (c["situacao"] or ""):
            x["rebaix"].add(c["clube"])
    return d, ed, por


def main():
    slug = sys.argv[1]
    commits = sys.argv[2:] + ["atual"]
    res = {c: resumo(slug, c) for c in commits}
    print(f"### {slug}: {' -> '.join(commits)}")
    for c in commits:
        d, ed, por = res[c]
        print(f"{c}: edições {len(ed)}, jogos {len(d['partidas'])}, clubes {len(d['clubes'])}, gols c/autor {len(d['gols'])}, artilheiros {len(d['artilheiros'])}, "
              f"tabelas {len(d['tabelas_publicadas'])}, fases {len(d['fases'])}, sem data {sum(v['sem_data'] for v in por.values())}, "
              f"'data entre' {sum(v['data_entre'] for v in por.values())}")
    # por edição: pares consecutivos
    for a, b in zip(commits, commits[1:]):
        print(f"\n== mudanças por edição {a} -> {b}")
        da, eda, pa = res[a]; db, edb, pb = res[b]
        for t in sorted(set(eda) | set(edb)):
            ea, eb = eda.get(t), edb.get(t)
            if not ea or not eb:
                print(f"  {t}: edição {'nova' if eb else 'sumiu'}")
                continue
            ms = []
            for k in ("campeao", "vice", "num_clubes", "formato", "nome_oficial", "pontos_vitoria"):
                if ea[k] != eb[k]:
                    ms.append(f"{k}: {ea[k]!r} -> {eb[k]!r}")
            xa, xb = pa[t], pb[t]
            for k in ("jogos", "gols", "sem_data", "clas", "terceiro", "data_entre"):
                if xa[k] != xb[k]:
                    ms.append(f"{k}: {xa[k]} -> {xb[k]}")
            if xa["rebaix"] != xb["rebaix"]:
                ms.append(f"rebaixados: -{sorted(xa['rebaix'] - xb['rebaix'])} +{sorted(xb['rebaix'] - xa['rebaix'])}")
            if len(xa["fora"]) != len(xb["fora"]):
                ms.append(f"fora da janela: {len(xa['fora'])} -> {len(xb['fora'])} {xb['fora'][:3]}")
            if ea["observacao"] != eb["observacao"]:
                ms.append("observação mudou")
            if ms:
                print(f"  {t}: " + "; ".join(ms))
        # clubes
        ca = {c["clube"]: c for c in da["clubes"]}; cb = {c["clube"]: c for c in db["clubes"]}
        print(f"  clubes sumidos: {sorted(set(ca) - set(cb))}")
        print(f"  clubes novos: {sorted(set(cb) - set(ca))}")
        for k in sorted(set(ca) & set(cb)):
            for f in ("cidade", "regiao", "nomes_fonte"):
                if ca[k][f] != cb[k][f]:
                    print(f"  clube {k}: {f} {ca[k][f]!r} -> {cb[k][f]!r}")
        # jogos por id
        ja = {p["id"]: p for p in da["partidas"]}; jb = {p["id"]: p for p in db["partidas"]}
        print(f"  jogos: ids sumidos {len(set(ja) - set(jb))}, novos {len(set(jb) - set(ja))}")
        cnt = collections.Counter()
        exemplos = collections.defaultdict(list)
        for i in sorted(set(ja) & set(jb)):
            for f in ja[i]:
                if f in jb[i] and ja[i][f] != jb[i][f]:
                    cnt[f] += 1
                    if len(exemplos[f]) < 400:
                        exemplos[f].append((i, ja[i], jb[i]))
        print(f"  campos mudados: {dict(cnt)}")
        for f in ("data", "mandante", "visitante", "gols_mandante", "gols_visitante", "resultado_especial", "fase", "rodada", "grupo"):
            for i, x, y in exemplos.get(f, []):
                if f == "grupo" and re.search(r"(?i)table", x["grupo"]) and not y["grupo"]:
                    continue  # grupo falso "Final Table" (e3514d61, GUY1-016)
                print(f"    [{f}] {x['temporada']} {x['data']} {x['mandante']} {x['gols_mandante']}-{x['gols_visitante']} {x['visitante']} ({x['fase']}/{x['grupo']}/{x['rodada']}/{x['resultado_especial']})"
                      f"  ->  {y['data']} {y['mandante']} {y['gols_mandante']}-{y['gols_visitante']} {y['visitante']} ({y['fase']}/{y['grupo']}/{y['rodada']}/{y['resultado_especial']})")
        # datas que existiam e sumiram
        sumiu = [(i, ja[i]) for i in set(ja) & set(jb) if ja[i]["data"] and not jb[i]["data"]]
        print(f"  datas que existiam e sumiram: {len(sumiu)}")
        for i, x in sorted(sumiu, key=lambda z: z[1]["data"])[:60]:
            print(f"    {x['temporada']} {x['data']} {x['mandante']} x {x['visitante']} | obs nova: {jb[i]['observacao'][:140]}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
