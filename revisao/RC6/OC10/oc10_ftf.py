"""OC10: confere os gols da FTF do pacote NO COMMIT (tah-1, tah-2, tah-copa) contra as páginas de jogo
(data/cache/ftf-tah/<id>.html e data/cache/revisao/RC6/OC10/<id>.html), com leitor próprio (resumo por equipe + cronologia,
o mesmo do OC9 com acréscimo e '(j)'). Uso: python -I oc10_ftf.py <dir_novo> <dir_base>"""
import csv, html, re, sys, unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[3]
CACHES = [RAIZ / "data" / "cache" / "ftf-tah", RAIZ / "data" / "cache" / "revisao" / "RC6" / "OC10"]
N, B = Path(sys.argv[1]), Path(sys.argv[2])


def limpo(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def chave(n):
    n = re.sub(r"\(\s*j\s*\)", " ", n, flags=re.I)
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", n)


MES = {"janvier": 1, "fevrier": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6, "juillet": 7, "aout": 8, "septembre": 9,
       "octobre": 10, "novembre": 11, "decembre": 12}


def pagina(gid):
    arq = next((c / f"{gid}.html" for c in CACHES if (c / f"{gid}.html").exists()), None)
    if arq is None:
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
    md = re.search(r"(?:lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche)\s+(\d{1,2})\s+(\S+)\s+(\d{4})", t)
    data = None
    if md:
        mes = unicodedata.normalize("NFKD", md.group(2)).encode("ascii", "ignore").decode().lower()
        data = f"{md.group(3)}-{MES.get(mes, 0):02d}-{int(md.group(1)):02d}"
    neg = any(re.search(r"(^|\s)-\d", h4) for _, h4, _, _ in crono)
    return dict(t1=a, t2=b, score=score, r1=r1, r2=r2, crono=crono, titulo=ti, data=data, neg=neg)


def minac(s):
    m = re.match(r"(\d+)'?(?:\s*\+\s*(\d+))?", s)
    return int(m.group(1)), (int(m.group(2)) if m.group(2) else None)


def ftfids(p):
    return [x.rsplit(":", 1)[-1] for x in re.findall(r"ftf:([^|]+)", p["fonte_id"])]


ach = []
st = Counter()
nomes = Counter()
for slug in ["tah-1", "tah-2", "tah-copa"]:
    part = list(csv.DictReader(open(N / slug / "partidas.csv", encoding="utf-8")))
    base = {p["id"]: p for p in csv.DictReader(open(B / slug / "partidas.csv", encoding="utf-8"))}
    gols = defaultdict(list)
    for g in csv.DictReader(open(N / slug / "gols.csv", encoding="utf-8")):
        gols[g["partida_id"]].append(g)
        if g["fonte"] == "FTF":
            nomes[(slug, g["jogador"])] += 1
    usados = Counter(i for p in part for i in set(ftfids(p)))
    for i, n in usados.items():
        if n > 1:
            ach.append((slug, "ftf em 2 jogos", i))
    for p in part:
        ids = ftfids(p)
        g = [x for x in gols[p["id"]] if x["fonte"] == "FTF"]
        if not ids:
            if g:
                ach.append((slug, p["id"], "gols FTF sem ftf no fonte_id"))
            continue
        st[slug + " jogos ligados"] += 1
        pg = pagina(ids[0])
        if pg is None:
            st[slug + " sem página no cache"] += 1
            if g:
                st[slug + " gols FTF sem página para conferir"] += len(g)
                ach.append((slug, p["id"], "sem página", ids[0], len(g)))
            continue
        gm = int(p["gols_mandante"]) if p["gols_mandante"] else None
        gv = int(p["gols_visitante"]) if p["gols_visitante"] else None
        f1 = Counter((chave(n), minac(m)[0]) for n, m in pg["r1"])
        f2 = Counter((chave(n), minac(m)[0]) for n, m in pg["r2"])
        pm = Counter((chave(x["jogador"]), int(x["minuto"])) for x in g if x["clube"] == p["mandante"])
        pv = Counter((chave(x["jogador"]), int(x["minuto"])) for x in g if x["clube"] == p["visitante"])
        if pg["data"] and p["data"] != pg["data"]:
            dd = (date.fromisoformat(p["data"]) - date.fromisoformat(pg["data"])).days if p["data"] else None
            st[slug + " data pacote != FTF"] += 1
            ach.append((slug, p["id"], p["data"], p["mandante"], p["visitante"], "data FTF", pg["data"], "dif", dd, p["observacao"][:60]))
        if pg["score"] and pg["score"] != (gm, gv):
            if pg["score"][::-1] == (gm, gv):
                st[slug + " placar/mando invertido em relação à FTF"] += 1
                ach.append((slug, p["id"], p["data"], p["mandante"], p["visitante"], "MANDO invertido x FTF", pg["titulo"][-60:], p["observacao"][:70]))
            else:
                ach.append((slug, p["id"], p["data"], p["mandante"], p["visitante"], f"placar FTF {pg['score']} pacote {gm}-{gv}", p["resultado_especial"]))
        elif pg["score"] and pg["score"][0] == pg["score"][1] and g and (pm, pv) == (f2, f1) and (pm, pv) != (f1, f2):
            ach.append((slug, p["id"], p["data"], p["mandante"], p["visitante"], "MANDO invertido x FTF (empate, pelos autores)"))
        if not g:
            if (gm, gv) == (0, 0):
                st[slug + " ligados 0-0"] += 1
            else:
                motivo = "neg" if pg["neg"] else "outro"
                st[slug + f" ligados sem gols ({motivo})"] += 1
                ach.append((slug, p["id"], p["data"], p["mandante"], gm, gv, p["visitante"], "ligado sem gols", ids[0], motivo,
                            "crono", len(pg["crono"]), "resumo", sum(f1.values()) + sum(f2.values()), p["resultado_especial"]))
            continue
        st[slug + " jogos com gols FTF"] += 1
        st[slug + " gols FTF"] += len(g)
        if pg["neg"]:
            ach.append((slug, p["id"], "gols de página com placar negativo", ids[0]))
        cm = sum(1 for x in g if x["clube"] == p["mandante"])
        cv = sum(1 for x in g if x["clube"] == p["visitante"])
        if (cm, cv) != (gm, gv):
            ach.append((slug, p["id"], f"soma autores {cm}-{cv} placar {gm}-{gv}"))
        if (pm, pv) == (f1, f2):
            st[slug + " resumo igual (mesmo mando)"] += 1
        elif (pm, pv) == (f2, f1):
            st[slug + " resumo igual (mando invertido)"] += 1
            ach.append((slug, p["id"], p["data"], p["mandante"], p["visitante"], "autores batem só invertidos", ids[0]))
        else:
            ach.append((slug, p["id"], p["data"], p["mandante"], p["visitante"], "autores != resumo", ids[0],
                        sorted((pm - f1).elements()), sorted((f1 - pm).elements()), sorted((pv - f2).elements()), sorted((f2 - pv).elements())))
        og_f = Counter(chave(n) for _, _, n, og in pg["crono"] if og)
        og_p = Counter(chave(x["jogador"]) for x in g if x["tipo"] == "contra")
        if og_f != og_p:
            ach.append((slug, p["id"], "gol contra", dict(og_f), dict(og_p)))
        st[slug + " gols contra"] += sum(og_p.values())
        esp = Counter()
        for mi, _, n, _ in pg["crono"]:
            b_, ac = minac(mi)
            if ac is not None:
                st[slug + " acréscimos na FTF"] += 1
                if ac > 20:
                    st[slug + " acréscimos > 20 na FTF"] += 1
                    ach.append((slug, p["id"], "acréscimo > 20 na FTF", mi, n))
            esp[(chave(n), b_, ac if ac is not None and ac <= 20 else None)] += 1
        tem = Counter((chave(x["jogador"]), int(x["minuto"]), int(x["acrescimo"]) if x["acrescimo"] else None) for x in g)
        st[slug + " acréscimos no pacote"] += sum(1 for x in g if x["acrescimo"])
        if esp != tem:
            ach.append((slug, p["id"], "minuto/acréscimo != cronologia", sorted((tem - esp).elements(), key=str), sorted((esp - tem).elements(), key=str)))
        q = base[p["id"]]
        if (q["mandante"], q["visitante"]) != (p["mandante"], p["visitante"]):
            st[slug + " mando trocado base->novo"] += 1
            if "mando da FTF" not in p["observacao"]:
                ach.append((slug, p["id"], "mando trocado sem observação"))
for k in sorted(st):
    print(k, st[k])
print("achados:", len(ach))
for a in ach:
    print("  ", a)
print("== nomes suspeitos")
for (s, n), c in sorted(nomes.items()):
    if re.search(r"\(|\)| - |-[a-zà-ÿ]|[a-zà-ÿ][A-ZÀ-Þ]|^[^A-ZÀ-Þ]|\d|Utilis|  ", n):
        print("  ", s, repr(n), c)
