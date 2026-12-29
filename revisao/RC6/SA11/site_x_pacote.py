"""SA11: campeão, vice e 3º do site (dados/<slug>.js, lista ED) contra o pacote no commit.
Uso: python -I site_x_pacote.py <dir_site> <dir_pacote_novo> slug [slug...]
"""
import csv, json, os, sys

def site(d, s):
    t = open(os.path.join(d, s + ".js"), encoding="utf-8").read()
    i = t.index("{"); j = t.rstrip().rstrip(";").rstrip()
    dados = json.loads(t[i:len(j)])
    eds = {}
    for e in dados.get("EDS", []):
        eds[chave(e)] = e
    for e in dados["ED"]:
        x = eds.get(chave(e), {})
        e["j"] = x.get("j"); e["g"] = x.get("g")
    return dados["ED"]

def chave(e):
    if e.get("t"):
        return e["t"]
    return str(e["ano"]) + (" " + e["comp"] if e.get("comp") else "")

def main():
    ds, dn = sys.argv[1], sys.argv[2]
    for s in sys.argv[3:]:
        ed = site(ds, s)
        pac = {e["temporada"]: e for e in csv.DictReader(open(os.path.join(dn, s, "edicoes.csv"), encoding="utf-8"))}
        cl = {}
        for c in csv.DictReader(open(os.path.join(dn, s, "classificacao_final.csv"), encoding="utf-8")):
            if c["posicao"] == "3":
                cl[c["temporada"]] = c["clube"]
        jogos = {}
        for x in csv.DictReader(open(os.path.join(dn, s, "partidas.csv"), encoding="utf-8")):
            a, b = jogos.get(x["temporada"], (0, 0))
            try:
                gg = int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0)
            except ValueError:
                gg = 0
            jogos[x["temporada"]] = (a + 1, b + gg)
        vistos = set(); dif = []
        for e in ed:
            t = chave(e)
            if t not in pac:
                cand = [k for k in pac if k.startswith(str(e["ano"])) and k not in vistos]
                t = cand[0] if len(cand) == 1 else t
            vistos.add(t)
            p = pac.get(t)
            if p is None:
                dif.append((t, "só no site", e.get("campeao"))); continue
            for k_s, k_p in (("campeao", "campeao"), ("vice", "vice")):
                if (e.get(k_s) or "") != (p[k_p] or ""):
                    dif.append((t, k_s, e.get(k_s), "->", p[k_p]))
            if (e.get("terceiro") or "") != cl.get(t, "") and (e.get("terceiro") or cl.get(t)):
                dif.append((t, "3º", e.get("terceiro"), "->", cl.get(t, "")))
            jj, gg = jogos.get(t, (0, 0))
            if e.get("j") is not None and (e["j"], e["g"]) != (jj, gg):
                dif.append((t, "jogos/gols", e["j"], e["g"], "->", jj, gg))
        for k in pac:
            if k not in vistos:
                dif.append((k, "só no pacote", pac[k]["campeao"]))
        print("==", s, "edições no site:", len(ed), "no pacote:", len(pac), "diferenças:", len(dif))
        for x in dif:
            print("   ", x)

main()
