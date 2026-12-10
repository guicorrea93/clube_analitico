"""RC5 BR2: compara o pacote de 03/12 (fd10782e) com o atual, por edição, nos 7 estaduais do grupo.
Só leitura. Saída: revisao/RC5/BR2/regressao_saida.txt (+ detalhe por slug em regressao_<slug>.txt)."""
import csv, io, subprocess, sys, collections, re, os
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SLUGS = ["bra-ba-1", "bra-ce-1", "bra-al-1", "bra-am-1", "bra-pe-1", "bra-mt-1", "bra-pa-1"]
REF = "fd10782e"
OUT = os.path.join(RAIZ, "revisao", "RC5", "BR2")


def ler_git(slug, arq):
    p = subprocess.run(["git", "show", f"{REF}:data/coleta/{slug}/pacote/{arq}"], cwd=RAIZ, capture_output=True)
    if p.returncode:
        return []
    return list(csv.DictReader(io.StringIO(p.stdout.decode("utf-8"))))


def ler_atual(slug, arq):
    f = os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq)
    if not os.path.exists(f):
        return []
    with open(f, encoding="utf-8", newline="") as h:
        return list(csv.DictReader(h))


def num(x):
    try:
        return int(x)
    except Exception:
        return 0


def resumo(ler, slug):
    ed = {r["temporada"]: r for r in ler(slug, "edicoes.csv")}
    part = ler(slug, "partidas.csv")
    cf = ler(slug, "classificacao_final.csv")
    clubes = {r["clube"] for r in ler(slug, "clubes.csv")}
    res = {}
    for t, e in ed.items():
        res[t] = dict(campeao=e.get("campeao", ""), vice=e.get("vice", ""), co=e.get("co_campeao", ""),
                      terceiro="", jogos=0, gols=0, nclf=0, vazias=0, fora=0, fora_larga=0, clubes=set(),
                      ai=num(e.get("ano_inicio")), af=num(e.get("ano_fim")), formato=e.get("formato", ""),
                      obs=e.get("observacao", ""))
    for r in cf:
        t = r["temporada"]
        if t not in res:
            continue
        res[t]["nclf"] += 1
        if r["posicao"] == "3" and not res[t]["terceiro"]:
            res[t]["terceiro"] = r["clube"]
    for p in part:
        t = p["temporada"]
        if t not in res:
            res[t] = dict(campeao="?", vice="?", co="", terceiro="", jogos=0, gols=0, nclf=0, vazias=0, fora=0,
                          fora_larga=0, clubes=set(), ai=num(t[:4]), af=num(t[:4]), formato="", obs="")
        d = res[t]
        d["jogos"] += 1
        d["gols"] += num(p["gols_mandante"]) + num(p["gols_visitante"])
        d["clubes"].update([p["mandante"], p["visitante"]])
        dt = p["data"]
        if not dt:
            d["vazias"] += 1
        else:
            y = num(dt[:4])
            if y < d["ai"] or y > d["af"]:
                d["fora"] += 1
                m = num(dt[5:7])
                ok = (y == d["ai"] - 1 and m >= 10) or (y == d["af"] + 1 and m <= 6)
                if not ok:
                    d["fora_larga"] += 1
    return res, clubes, part


def chave_jogo(p):
    return (p["data"], p["mandante"], p["visitante"])


def main():
    linhas_tot = []
    for slug in SLUGS:
        a, ca, pa = resumo(ler_git, slug)
        b, cb, pb = resumo(ler_atual, slug)
        det = [f"# {slug}: 03/12 (fd10782e) x atual"]
        det.append(f"edições: {len(a)} -> {len(b)}; jogos: {sum(x['jogos'] for x in a.values())} -> "
                   f"{sum(x['jogos'] for x in b.values())}; gols: {sum(x['gols'] for x in a.values())} -> "
                   f"{sum(x['gols'] for x in b.values())}; clubes.csv: {len(ca)} -> {len(cb)}")
        det.append(f"clubes novos no clubes.csv: {sorted(cb - ca)}")
        det.append(f"clubes sumidos do clubes.csv: {sorted(ca - cb)}")
        mudou = 0
        for t in sorted(set(a) | set(b)):
            x, y = a.get(t), b.get(t)
            if not x or not y:
                det.append(f"{t}: edição {'nova' if y else 'sumiu'}")
                mudou += 1
                continue
            dif = []
            for k in ["campeao", "vice", "co", "terceiro", "jogos", "gols", "nclf", "vazias", "fora", "fora_larga"]:
                if x[k] != y[k]:
                    dif.append(f"{k} {x[k]!r}->{y[k]!r}")
            nov = sorted(y["clubes"] - x["clubes"])
            sum_ = sorted(x["clubes"] - y["clubes"])
            if nov:
                dif.append(f"clubes nos jogos +{nov}")
            if sum_:
                dif.append(f"clubes nos jogos -{sum_}")
            if dif:
                mudou += 1
                det.append(f"{t}: " + "; ".join(dif))
        det.append(f"edições com mudança: {mudou}")
        # estado atual: fora da janela larga, vazias
        det.append("## atual: datas fora da janela larga (ano_inicio-1 out-dez .. ano_fim+1 jan-jun) por edição")
        det.append(str({t: y["fora_larga"] for t, y in b.items() if y["fora_larga"]}))
        with open(os.path.join(OUT, f"regressao_{slug}.txt"), "w", encoding="utf-8") as h:
            h.write("\n".join(det) + "\n")
        linhas_tot.extend(det[:4] + [det[-3]] if False else det[:2] + [f"edições com mudança: {mudou}"])
    with open(os.path.join(OUT, "regressao_saida.txt"), "w", encoding="utf-8") as h:
        h.write("\n".join(linhas_tot) + "\n")
    print("\n".join(linhas_tot))


if __name__ == "__main__":
    main()
