"""RC6 / AS5 (25/12/2026): regressão do pacote chn-1 e irn-1 contra o da 1ª revisão.

chn-1: eaf5088ad (16/12, parte 1, 1994-2026) x atual; irn-1: a8e11a97f (último antes de 16/12 23:59) x atual.
Por edição: campeão, vice, 3º, nº de jogos, gols, clubes na classificação, datas vazias, datas fora da janela,
rebaixados; clubes novos/sumidos. Mais as varreduras simples no pacote atual.
Uso: python revisao/RC6/AS5/regressao.py  (da raiz do projeto)
"""
import csv, io, subprocess, sys, collections, re

sys.stdout.reconfigure(encoding="utf-8")
BASES = {"chn-1": "eaf5088ad", "irn-1": "a8e11a97f"}
ARQ = ["edicoes", "partidas", "classificacao_final", "clubes", "gols", "artilheiros"]


def ler_git(commit, slug, arq):
    try:
        txt = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True,
                             check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(txt)))


def ler_atual(slug, arq):
    with open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def resumo(p):
    ed = {r["temporada"]: r for r in p["edicoes"]}
    cl = collections.defaultdict(list)
    for r in p["classificacao_final"]:
        cl[r["temporada"]].append(r)
    jog = collections.defaultdict(list)
    for r in p["partidas"]:
        jog[r["temporada"]].append(r)
    out = {}
    for t in sorted(set(ed) | set(cl) | set(jog)):
        e = ed.get(t, {})
        js = jog.get(t, [])
        ini, fim = e.get("ano_inicio", ""), e.get("ano_fim", "")
        fora = 0
        for j in js:
            d = j["data"]
            if d and ini and fim and not (int(ini) - (0 if ini == fim else 0) <= int(d[:4]) <= int(fim) + (1 if ini == fim else 0)):
                fora += 1
        linhas = sorted(cl.get(t, []), key=lambda r: int(r["posicao"]) if r["posicao"].isdigit() else 999)
        terc = linhas[2]["clube"] if len(linhas) > 2 else ""
        gols = sum(int(j["gols_mandante"] or 0) + int(j["gols_visitante"] or 0) for j in js)
        out[t] = dict(campeao=e.get("campeao", ""), vice=e.get("vice", ""), terceiro=terc, jogos=len(js), gols=gols,
                      clubes_cl=len(linhas), datas_vazias=sum(1 for j in js if not j["data"]), fora=fora,
                      rebaixados=tuple(sorted(r["clube"] for r in linhas if "rebaix" in (r["situacao"] or ""))),
                      pontos=tuple((r["clube"], r["pontos"]) for r in linhas))
    return out


def varre(p, slug):
    av = []
    vistos = collections.Counter()
    dia = collections.Counter()
    for j in p["partidas"]:
        m, v = j["mandante"], j["visitante"]
        if m == v:
            av.append(f"clube contra ele mesmo: {j['temporada']} {j['data']} {m}")
        if j["data"]:
            vistos[(j["data"], frozenset((m, v)), j["fase"])] += 1
            dia[(j["data"], m)] += 1
            dia[(j["data"], v)] += 1
            if j["data"].startswith("0000"):
                av.append(f"ano 0000: {j['id']}")
    av += [f"jogo repetido: {k[0]} {sorted(k[1])}" for k, n in vistos.items() if n > 1]
    av += [f"2 jogos no mesmo dia: {k[0]} {k[1]}" for k, n in dia.items() if n > 1]
    for e in p["edicoes"]:
        if e["vice"] and not e["campeao"]:
            av.append(f"vice sem campeão (D-31): {e['temporada']} {e['vice']}")
    nomes = {r["clube"] for r in p["clubes"]} | {j["mandante"] for j in p["partidas"]} | {j["visitante"] for j in p["partidas"]}
    for n in nomes:
        if re.fullmatch(r"\d+", n) or "�" in n or "Ã" in n:
            av.append(f"nome suspeito: {n}")
    return av


for slug, base in BASES.items():
    print(f"===== {slug}: {base} x atual =====")
    a = {k: ler_git(base, slug, k) for k in ARQ}
    b = {k: ler_atual(slug, k) for k in ARQ}
    for k in ARQ:
        print(f"  {k}: {len(a[k])} -> {len(b[k])}")
    ra, rb = resumo(a), resumo(b)
    novas = [t for t in rb if t not in ra]
    sumidas = [t for t in ra if t not in rb]
    print(f"  edições: {len(ra)} -> {len(rb)}; novas {len(novas)} ({novas[:1]}..{novas[-1:]}); sumidas {sumidas}")
    for t in sorted(set(ra) & set(rb)):
        x, y = ra[t], rb[t]
        dif = [f"{c}: {x[c]!r} -> {y[c]!r}" for c in x if c != "pontos" and x[c] != y[c]]
        if x["pontos"] != y["pontos"]:
            mud = [f"{c}:{pa}->{dict(y['pontos']).get(c)}" for c, pa in x["pontos"] if dict(y["pontos"]).get(c) != pa]
            ordem = [c for c, _ in x["pontos"]] != [c for c, _ in y["pontos"]]
            dif.append(f"pontos/ordem: {'ORDEM MUDOU; ' if ordem else ''}{'; '.join(mud[:12])}")
        if dif:
            print(f"  {t}: " + " | ".join(dif))
    ca = {r["clube"] for r in a["clubes"]}
    cb = {r["clube"] for r in b["clubes"]}
    print(f"  clubes novos: {sorted(cb - ca)}")
    print(f"  clubes sumidos: {sorted(ca - cb)}")
    # artilheiros
    aa = {(r["temporada"], r["jogador"], r["clube"], r["gols"]) for r in a["artilheiros"]}
    ab = {(r["temporada"], r["jogador"], r["clube"], r["gols"]) for r in b["artilheiros"]}
    print(f"  artilheiros saíram: {sorted(aa - ab)}")
    print(f"  artilheiros entraram: {sorted(ab - aa)}")
    # jogos: mudanças de data, mando, placar (por temporada + par sem mando + placar)
    def chave(j):
        return (j["temporada"], j["fase"], j["id"])
    ja = {j["id"]: j for j in a["partidas"]}
    jb = {j["id"]: j for j in b["partidas"]}
    cont = collections.Counter()
    for i in set(ja) & set(jb):
        for c in ("data", "mandante", "visitante", "gols_mandante", "gols_visitante", "hora", "observacao"):
            if ja[i][c] != jb[i][c]:
                cont[c] += 1
    print(f"  jogos (mesmo id): {len(set(ja) & set(jb))}; só no antigo {len(set(ja) - set(jb))}; só no atual {len(set(jb) - set(ja))}")
    print(f"  campos mudados: {dict(cont)}")
    print("  varredura atual:")
    for x in varre(b, slug)[:60]:
        print("   ", x)
