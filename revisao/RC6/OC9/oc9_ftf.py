"""OC9: confere os gols da FTF do pacote (tah-1, tah-2, tah-copa) contra as páginas de jogo (data/cache/ftf-tah/<id>.html),
com um leitor próprio (bloco de resumo por equipe + cronologia). Uso: python -I revisao/RC6/OC9/oc9_ftf.py"""
import csv, html, re, sys, json, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[3]
CACHE = RAIZ / "data" / "cache" / "ftf-tah"
OUT = Path(__file__).resolve().parent


def limpo(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def chave(n):
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", n)


def pagina(gid):
    arq = CACHE / f"{gid}.html"
    if not arq.exists():
        return None
    t = arq.read_text(encoding="utf-8", errors="ignore")
    ti = limpo(re.search(r"<title>(.*?)</title>", t, re.S).group(1))
    dir_ = ti.rsplit(":", 1)[1].strip()
    a, b = dir_.split(" - ", 1) if " - " in dir_ else (None, None)
    sc = re.search(r"<!-- Score -->\s*<div[^>]*>\s*<h1[^>]*>\s*(\d+)\s*<span[^>]*>-</span>\s*(\d+)", t)
    score = (int(sc.group(1)), int(sc.group(2))) if sc else None

    def resumo(rot):
        i = t.find(rot)
        if i < 0:
            return []
        j = t.find("</div>", t.find("flex-column", i))
        out = []
        for m in re.finditer(r'<p class="m-0">(.*?)</p>', t[i:j], re.S):
            x = m.group(1)
            mm = re.search(r'<span class="m[se]-3">(.*?)</span>', x, re.S)
            out.append((limpo(re.sub(r'<span class="m[se]-3">.*?</span>', " ", x, flags=re.S)), limpo(mm.group(1))))
        return out
    r1, r2 = resumo("<!-- Équipe 1 - goals -->"), resumo("<!-- Équipe 2 - goals -->")
    tl = t[t.find('id="nav-timeline"'):] if 'id="nav-timeline"' in t else ""
    crono = []
    for bl in tl.split('<div class="d-flex gradient')[1:]:
        if "BUT !" not in bl:
            continue
        mi = limpo(re.search(r'<p class="text-center h5 m-0">(.*?)</p>', bl, re.S).group(1))
        h4 = limpo(re.search(r'<h4 class="fw-normal">(.*?)</h4>', bl, re.S).group(1))
        au = re.search(r'<p class="m-0 mt-4">(.*?)</p>', bl, re.S).group(1)
        nome = limpo(re.search(r'<span class="fw-bolder">(.*?)</span>', au, re.S).group(1))
        crono.append((mi, h4, nome, "contre son camp" in au))
    MES = {"janvier": 1, "fevrier": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6, "juillet": 7, "aout": 8, "septembre": 9,
           "octobre": 10, "novembre": 11, "decembre": 12}
    md = re.search(r"(?:lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche)\s+(\d{1,2})\s+(\S+)\s+(\d{4})", t)
    data = None
    if md:
        mes = unicodedata.normalize("NFKD", md.group(2)).encode("ascii", "ignore").decode().lower()
        data = f"{md.group(3)}-{MES.get(mes, 0):02d}-{int(md.group(1)):02d}"
    neg = any(re.search(r"(^|\s)-\d", h4) for _, h4, _, _ in crono)
    return dict(t1=a, t2=b, score=score, r1=r1, r2=r2, crono=crono, titulo=ti, data=data, neg=neg)


def minbase(s):
    m = re.match(r"(\d+)'?(?:\s*\+\s*(\d+))?", s)
    return int(m.group(1)), (int(m.group(2)) if m.group(2) else None)


ach = []
stats = Counter()
pares = defaultdict(Counter)
amostra = []
nomes_clube = defaultdict(lambda: defaultdict(Counter))
grafias = defaultdict(Counter)
acresc = []
difd = []
for slug in ["tah-1", "tah-2", "tah-copa"]:
    P = RAIZ / "data" / "coleta" / slug / "pacote"
    part = list(csv.DictReader(open(P / "partidas.csv", encoding="utf-8")))
    gols = defaultdict(list)
    for g in csv.DictReader(open(P / "gols.csv", encoding="utf-8")):
        gols[g["partida_id"]].append(g)
    ids_part = {p["id"] for p in part}
    orf = [k for k in gols if k not in ids_part]
    if orf:
        ach.append((slug, "", "", "", "", f"gols de partida inexistente: {orf[:5]}"))
    pid_por_ftf = defaultdict(list)
    for p in part:
        ids = [x.rsplit(":", 1)[-1] for x in re.findall(r"ftf:([^|]+)", p["fonte_id"])]
        if len(set(ids)) > 1:
            ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], f"dois ftf: {ids}"))
        for i in set(ids):
            pid_por_ftf[i].append(p)
        fontes = Counter(x["fonte"] for x in gols[p["id"]])
        if fontes.get("FTF") and len(fontes) > 1:
            ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], f"gols de 2 fontes {dict(fontes)}"))
    for i, ps in pid_por_ftf.items():
        if len(ps) > 1:
            ach.append((slug, ps[0]["temporada"], ps[0]["data"], ps[0]["mandante"], ps[0]["visitante"],
                        f"ftf:{i} em {len(ps)} jogos"))
    for p in part:
        g = [x for x in gols[p["id"]] if x["fonte"] == "FTF"]
        tem_ftf = "ftf:" in p["fonte_id"]
        if not g:
            if tem_ftf and slug != "tah-2":
                if (p["gols_mandante"], p["gols_visitante"]) != ("0", "0"):
                    ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], "fonte_id com ftf e sem gols FTF"))
                else:
                    stats[slug + " jogos com |ftf: e 0-0"] += 1
                    pg = pagina([x.rsplit(":", 1)[-1] for x in re.findall(r"ftf:([^|]+)", p["fonte_id"])][0])
                    if pg and pg["score"] != (0, 0):
                        ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], f"0-0 ligado a FTF {pg['score']}"))
            continue
        if not tem_ftf:
            ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], "gols FTF sem ftf no fonte_id"))
            continue
        stats[slug + " jogos com gols FTF"] += 1
        stats[slug + " gols FTF"] += len(g)
        gm, gv = int(p["gols_mandante"]), int(p["gols_visitante"])
        cm = sum(1 for x in g if x["clube"] == p["mandante"])
        cv = sum(1 for x in g if x["clube"] == p["visitante"])
        if cm + cv != len(g):
            ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], "gol de clube de fora do jogo"))
        if (cm, cv) != (gm, gv):
            ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], f"soma {cm}-{cv} placar {gm}-{gv}"))
        for x in g:
            if not (0 <= int(x["minuto"]) <= 130):
                ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], f"minuto {x['minuto']}"))
            grafias[slug][x["jogador"]] += 1
        mins = [int(x["minuto"]) for x in g]
        if mins != sorted(mins):
            stats[slug + " jogos com gols fora da ordem do minuto"] += 1
        fid = [x.rsplit(":", 1)[-1] for x in re.findall(r"ftf:([^|]+)", p["fonte_id"])][0]
        pg = pagina(fid)
        if pg is None:
            stats[slug + " sem pagina no cache"] += 1
            continue
        stats[slug + " conferidos na pagina"] += 1
        pm = Counter((chave(x["jogador"]), int(x["minuto"])) for x in g if x["clube"] == p["mandante"])
        pv = Counter((chave(x["jogador"]), int(x["minuto"])) for x in g if x["clube"] == p["visitante"])
        f1 = Counter((chave(n), minbase(m)[0]) for n, m in pg["r1"])
        f2 = Counter((chave(n), minbase(m)[0]) for n, m in pg["r2"])
        if (pm, pv) == (f1, f2):
            ori = "igual"
        elif (pm, pv) == (f2, f1):
            ori = "invertido"
        else:
            ori = None
            ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"],
                        f"gols != resumo FTF {fid}: m={sorted(pm.elements())} v={sorted(pv.elements())} "
                        f"ftf1={sorted(f1.elements())} ftf2={sorted(f2.elements())}"))
        if ori:
            stats[slug + " orientacao " + ori] += 1
            a, b = (pg["t1"], pg["t2"]) if ori == "igual" else (pg["t2"], pg["t1"])
            pares[slug][(a, p["mandante"])] += 1
            pares[slug][(b, p["visitante"])] += 1
            sc = pg["score"] if ori == "igual" else pg["score"][::-1]
            if sc != (gm, gv):
                ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], f"placar FTF {sc} != pacote {gm}-{gv}"))
            if ori == "igual" and p["data"] and False:
                pass
        if pg["neg"]:
            ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], f"placar negativo na cronologia FTF {fid}"))
        if pg["data"] != p["data"]:
            stats[slug + " data FTF != pacote"] += 1
            difd.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], fid, pg["data"], ori))
        og_ftf = Counter(chave(n) for _, _, n, og in pg["crono"] if og)
        og_pac = Counter(chave(x["jogador"]) for x in g if x["tipo"] == "contra")
        if og_ftf != og_pac:
            ach.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], f"gol contra FTF {dict(og_ftf)} pacote {dict(og_pac)}"))
        for mi, _, n, _ in pg["crono"]:
            b_, ac = minbase(mi)
            if ac is not None:
                stats[slug + " gols com acrescimo na FTF (perdido)"] += 1
                acresc.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], fid, n, mi))
        if slug != "tah-copa":
            stats[slug + " gols >95 min em liga"] += sum(1 for x in g if int(x["minuto"]) > 95)
        for x in g:
            if x["tipo"] != "contra":
                nomes_clube[slug][chave(x["jogador"])][f'{x["clube"]}|{p["temporada"]}'] += 1
        amostra.append((slug, p["temporada"], p["data"], p["mandante"], p["visitante"], fid, len(g), ori))
for k in sorted(stats):
    print(k, stats[k])
print("achados:", len(ach))
for a in ach:
    print("  ", a)
for slug, c in pares.items():
    por = defaultdict(Counter)
    for (f, pc), n in c.items():
        por[f][pc] += n
    print("== pares FTF -> pacote", slug)
    for f in sorted(por, key=str):
        print("   ", f, "->", dict(por[f]))
json.dump({s: {k: dict(v) for k, v in d.items()} for s, d in nomes_clube.items()},
          open(OUT / "oc9_nomes_clube.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump({s: dict(v) for s, v in grafias.items()}, open(OUT / "oc9_grafias.json", "w", encoding="utf-8"), ensure_ascii=False)
with open(OUT / "oc9_jogos_conferidos.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["slug", "temporada", "data", "mandante", "visitante", "ftf_id", "gols", "orientacao"])
    w.writerows(amostra)
with open(OUT / "oc9_acrescimos_perdidos.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["slug", "temporada", "data", "mandante", "visitante", "ftf_id", "jogador_ftf", "minuto_ftf"])
    w.writerows(acresc)

print("== datas diferentes (pacote x FTF)")
for d in difd:
    print("  ", d)
