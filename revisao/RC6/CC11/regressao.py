"""RC6 / CC11: regressão skn-1, blz-1, nca-1 (pacote de 78959d9d x pacote atual) e varreduras simples.
Uso: python revisao/RC6/CC11/regressao.py > revisao/RC6/CC11/regressao_saida.txt
"""
import csv, io, subprocess, sys, re, unicodedata
from collections import defaultdict, Counter

BASE = "78959d9d"
SLUGS = ["skn-1", "blz-1", "nca-1"]


def ler_atual(slug, arq):
    with open(f"data/coleta/{slug}/pacote/{arq}.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def ler_antigo(slug, arq):
    try:
        t = subprocess.run(["git", "show", f"{BASE}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True, check=True).stdout.decode("utf-8")
    except subprocess.CalledProcessError:
        return []
    return list(csv.DictReader(io.StringIO(t)))


def resumo(slug, ler):
    ed = {e["temporada"]: e for e in ler(slug, "edicoes")}
    cl = defaultdict(list)
    for r in ler(slug, "classificacao_final"):
        cl[r["temporada"]].append(r)
    pa = defaultdict(list)
    for r in ler(slug, "partidas"):
        pa[r["temporada"]].append(r)
    gols = ler(slug, "gols")
    art = ler(slug, "artilheiros")
    clubes = {c["clube"] for c in ler(slug, "clubes")}
    return ed, cl, pa, gols, art, clubes


def pos(lista, p):
    for r in lista:
        if r["posicao"] == str(p):
            return r["clube"]
    return ""


def ngols(js):
    n = 0
    for j in js:
        try:
            n += int(j["gols_mandante"] or 0) + int(j["gols_visitante"] or 0)
        except ValueError:
            pass
    return n


def fora_janela(e, j):
    d = j["data"]
    if not d:
        return False
    a = int(d[:4])
    return a < int(e["ano_inicio"]) or a > int(e["ano_fim"])


def main():
    for slug in SLUGS:
        print("=" * 100)
        print(slug)
        A = resumo(slug, ler_antigo)
        N = resumo(slug, ler_atual)
        eda, cla, paa, gola, arta, clua = A
        edn, cln, pan, goln, artn, clun = N
        print(f"edições {len(eda)} -> {len(edn)}; jogos {sum(map(len, paa.values()))} -> {sum(map(len, pan.values()))}; "
              f"gols(linhas) {len(gola)} -> {len(goln)}; artilheiros {len(arta)} -> {len(artn)}; clubes {len(clua)} -> {len(clun)}")
        print("clubes sumidos:", sorted(clua - clun))
        print("clubes novos:", sorted(clun - clua))
        print("edições sumidas:", sorted(set(eda) - set(edn)), "novas:", sorted(set(edn) - set(eda)))
        rebA = {(t, r["clube"]) for t, l in cla.items() for r in l if r["situacao"] == "rebaixado"}
        rebN = {(t, r["clube"]) for t, l in cln.items() for r in l if r["situacao"] == "rebaixado"}
        print(f"rebaixados {len(rebA)} -> {len(rebN)}")
        print("  rebaixados novos:", sorted(rebN - rebA))
        print("  rebaixados sumidos:", sorted(rebA - rebN))
        for t in sorted(set(eda) | set(edn), key=lambda x: (edn.get(x) or eda.get(x))["ano_inicio"] + x):
            ea, en = eda.get(t), edn.get(t)
            if not ea or not en:
                continue
            dif = []
            for c in ["campeao", "vice", "ano_inicio", "ano_fim", "num_clubes", "nome_oficial", "formato", "pontos_vitoria"]:
                if ea[c] != en[c]:
                    dif.append(f"{c}: {ea[c]!r} -> {en[c]!r}")
            p3a, p3n = pos(cla[t], 3), pos(cln[t], 3)
            if p3a != p3n:
                dif.append(f"3º: {p3a!r} -> {p3n!r}")
            orda = [r["clube"] for r in cla[t]]
            ordn = [r["clube"] for r in cln[t]]
            if orda != ordn:
                dif.append(f"ordem classif: {orda} -> {ordn}")
            if len(paa[t]) != len(pan[t]):
                dif.append(f"jogos {len(paa[t])} -> {len(pan[t])}")
            if ngols(paa[t]) != ngols(pan[t]):
                dif.append(f"gols {ngols(paa[t])} -> {ngols(pan[t])}")
            va = sum(1 for j in paa[t] if not j["data"]); vn = sum(1 for j in pan[t] if not j["data"])
            if va != vn:
                dif.append(f"datas vazias {va} -> {vn}")
            fa = sum(1 for j in paa[t] if fora_janela(ea, j)); fn = sum(1 for j in pan[t] if fora_janela(en, j))
            if fa != fn or fn:
                dif.append(f"datas fora da janela {fa} -> {fn}")
            # jogos: mudanças de data/placar/resultado por chave (data+clubes)
            ka = Counter((j["mandante"], j["visitante"], j["data"], j["gols_mandante"], j["gols_visitante"], j["resultado_especial"]) for j in paa[t])
            kn = Counter((j["mandante"], j["visitante"], j["data"], j["gols_mandante"], j["gols_visitante"], j["resultado_especial"]) for j in pan[t])
            sai = list((ka - kn).elements()); entra = list((kn - ka).elements())
            if sai or entra:
                if len(sai) + len(entra) <= 12:
                    dif.append(f"jogos saem {sai} entram {entra}")
                else:
                    dif.append(f"jogos: {len(sai)} saem / {len(entra)} entram (chave mand,vis,data,placar,res)")
            oa = Counter(j["observacao"] for j in paa[t]); on = Counter(j["observacao"] for j in pan[t])
            nobs = len(list((on - oa).elements()))
            if nobs:
                dif.append(f"observações de jogo novas/mudadas: {nobs}")
            if ea["observacao"] != en["observacao"]:
                dif.append("obs da edição mudou")
            if dif:
                print(f"-- {t}")
                for d in dif:
                    print("    ", d)
        # varreduras no atual
        print("-- varreduras (pacote atual)")
        for t, js in pan.items():
            vistos = Counter()
            dia = Counter()
            for j in js:
                if j["mandante"] == j["visitante"]:
                    print("  clube x ele mesmo:", t, j["id"], j["mandante"])
                if j["data"]:
                    vistos[(j["data"], frozenset([j["mandante"], j["visitante"]]))] += 1
                    dia[(j["data"], j["mandante"])] += 1
                    dia[(j["data"], j["visitante"])] += 1
                if j["data"].startswith("0000"):
                    print("  ano 0000:", t, j["id"])
            for k, v in vistos.items():
                if v > 1:
                    print("  jogo repetido:", t, k[0], sorted(k[1]), v)
            for k, v in dia.items():
                if v > 1:
                    print("  2 jogos no dia:", t, k)
        for t, e in edn.items():
            if e["vice"] and not e["campeao"]:
                print("  vice sem campeão:", t)
        for c in clun:
            if re.fullmatch(r"[\d\W]+", c) or "�" in c or "Ã" in c:
                print("  nome estranho:", c)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
