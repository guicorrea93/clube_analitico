"""RC6 (AS9): o site (data/cache/revisao/RC6/AS9/site/<slug>.js, baixado em 26/12) x a base e o commit de cada liga.
Por edição: jogos, gols, cobertura de autores (cob), campeão, vice; diz a qual pacote o site é igual. Só leitura.
Uso: python -I revisao/RC6/AS9/site_vs_pacote.py   Saída: revisao/RC6/AS9/site_vs_pacote.txt
"""
import collections, csv, io, json, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
LIGAS = {"jpn-1": ("69852980b", "5e73b3118"), "kor-1": ("fd24e3485", "92a877e96"),
         "ksa-1": ("e0afcd3af", "a7661e6c0"), "uae-1": ("e0afcd3af", "c7c6d4385")}


def ler(slug, arq, rev):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{arq}.csv"], cwd=RAIZ, capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))


def resumo(slug, rev):
    par = ler(slug, "partidas", rev)
    tem = {p["id"]: p["temporada"] for p in par}
    r = collections.defaultdict(lambda: {"j": 0, "g": 0, "a": 0})
    for p in par:
        r[p["temporada"]]["j"] += 1
        try:
            r[p["temporada"]]["g"] += int(p["gols_mandante"]) + int(p["gols_visitante"])
        except ValueError:
            pass
    for g in ler(slug, "gols", rev):
        r[tem[g["partida_id"]]]["a"] += 1
    for e in ler(slug, "edicoes", rev):
        r[e["temporada"]]["c"], r[e["temporada"]]["v"] = e["campeao"], e["vice"]
    return r


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    o = []
    for slug, (rb, rn) in LIGAS.items():
        s = (RAIZ / f"data/cache/revisao/RC6/AS9/site/{slug}.js").read_text(encoding="utf-8")
        js = json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
        ed = {(e["t"] or str(e["ano"])): e for e in js["ED"]}
        B, N = resumo(slug, rb), resumo(slug, rn)
        cont = collections.Counter()
        difs = []
        for e in js["EDS"]:
            t = e["t"] or str(e["ano"])
            site = (e["j"], e["g"], round(e.get("cob") or 0, 2), ed.get(t, {}).get("campeao"), ed.get(t, {}).get("vice"))
            def tup(R):
                x = R[t]
                return (x["j"], x["g"], round(x["a"] / x["g"], 2) if x["g"] else 0, x.get("c"), x.get("v"))
            tb, tn = tup(B), tup(N)
            igual_b = site[:2] == tb[:2] and abs(site[2] - tb[2]) <= 0.01 and site[3:] == tb[3:]
            igual_n = site[:2] == tn[:2] and abs(site[2] - tn[2]) <= 0.01 and site[3:] == tn[3:]
            cont["igual à base" if igual_b else "igual ao commit" if igual_n else "diferente dos dois"] += 1
            if not igual_b:
                difs.append(f"   {t}: site {site} | base {tb} | commit {tn}")
        o.append(f"== {slug}: {len(js['EDS'])} edições no site: {dict(cont)}")
        o.extend(difs[:30])
    txt = "\n".join(o)
    (Path(__file__).parent / "site_vs_pacote.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
