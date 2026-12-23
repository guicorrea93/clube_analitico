"""Compara jogos e tabelas de uma página da Wikipédia (wikitext em cache) com o pacote de uma copa.
Lê {{Football box}}/{{footballbox collapsible}}/{{Partido}}/{{Partidos}} (data, clubes, placar, pênaltis, prorrogação, estádio)
e os módulos {{#invoke:Sports table}} (linhas V/E/D/GP/GC e a matriz match_X_Y).
Uso: python -I revisao/PERTI/wiki_x_pacote.py <slug> <temporada> <arquivo_wikitext> [<arquivo2> ...]
Saída: jogos casados (mesmo par de clubes; data e placar comparados), jogos da página sem par no pacote, e o inverso."""
import csv, re, sys, unicodedata
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
MESES = {m: i + 1 for i, m in enumerate("january february march april may june july august september october november december".split())}
MESES.update({m: i + 1 for i, m in enumerate("enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split())})
MESES["setiembre"] = 9
STOP = set("club deportivo deportes de del la el los las fc cd sc ac cf sd csd cs fbc sporting atletico atletico futbol football sport social cultural asociacion union".split())
def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9 ]", " ", s)
def toks(s): return {t for t in norm(s).split() if t not in STOP and len(t) > 1}
def limpa(s):
    s = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{(?:flagicon|fb|flag)[^}]*\}\}", "", s)
    m = re.search(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", s)
    if m: return (m.group(2) or m.group(1)).strip(), m.group(1).strip()
    s = re.sub(r"\{\{[^}]*\}\}|'''?|<[^>]+>", "", s).strip()
    return s, s
def data(s):
    s = re.sub(r"<ref.*?</ref>|<ref[^>]*/>", "", s, flags=re.S)
    m = re.search(r"(\d{4})\|(\d{1,2})\|(\d{1,2})", s)
    if m: return f"{m.group(1)}-{int(m.group(2)):02d}-{int(m.group(3)):02d}"
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m: return m.group(0)
    m = re.search(r"(\d{1,2})\s+(?:de\s+)?([A-Za-z]+)\s+(?:de\s+)?(\d{4})", s)
    if m and m.group(2).lower() in MESES: return f"{m.group(3)}-{MESES[m.group(2).lower()]:02d}-{int(m.group(1)):02d}"
    m = re.search(r"([A-Za-z]+)\s+(\d{1,2}),?\s+(\d{4})", s)
    if m and m.group(1).lower() in MESES: return f"{m.group(3)}-{MESES[m.group(1).lower()]:02d}-{int(m.group(2)):02d}"
    return ""
def blocos(txt, nomes):
    """Devolve o corpo de cada {{<nome> ...}} com chaves balanceadas."""
    out = []
    for m in re.finditer(r"\{\{\s*(" + "|".join(nomes) + r")\b", txt, re.I):
        i = m.start(); prof = 0; j = i
        while j < len(txt):
            if txt.startswith("{{", j): prof += 1; j += 2; continue
            if txt.startswith("}}", j):
                prof -= 1; j += 2
                if prof == 0: break
                continue
            j += 1
        out.append((m.group(1).lower(), txt[i:j]))
    return out
def params(b):
    corpo = b[2:-2]
    partes = []; prof = 0; cur = ""; k = 0
    while k < len(corpo):
        if corpo.startswith("{{", k) or corpo.startswith("[[", k): prof += 1; cur += corpo[k:k+2]; k += 2; continue
        if corpo.startswith("}}", k) or corpo.startswith("]]", k): prof -= 1; cur += corpo[k:k+2]; k += 2; continue
        if corpo[k] == "|" and prof == 0: partes.append(cur); cur = ""; k += 1; continue
        cur += corpo[k]; k += 1
    partes.append(cur)
    d = {}
    for p in partes[1:]:
        if "=" in p:
            a, b2 = p.split("=", 1); d[a.strip().lower()] = b2.strip()
    return d
def placar(s):
    s = re.sub(r"<ref.*?</ref>|<ref[^>]*/>", "", s, flags=re.S)
    s = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", s).replace("&ndash;", "–")
    m = re.search(r"(\d+)\s*[–\-:]\s*(\d+)", s)
    return (int(m.group(1)), int(m.group(2))) if m else None
def jogos_wiki(txt):
    js = []
    for nome, b in blocos(txt, ["football box collapsible", "footballbox collapsible", "football box", "footballbox", "partido", "partidos", "fb-rt"]):
        p = params(b)
        if nome.startswith("partido"):
            t1 = p.get("local", ""); t2 = p.get("visita", ""); sc = p.get("resultado", ""); dt = p.get("fecha", "")
            pen = p.get("penaltis", "") or p.get("resultado penalti", "") or p.get("penales", "")
            prorr = "prórroga" in b.lower() or "(pr" in sc.lower() or p.get("prórroga", "")
            est = p.get("estadio", "")
        else:
            t1 = p.get("team1", ""); t2 = p.get("team2", ""); sc = p.get("score", ""); dt = p.get("date", "")
            pen = p.get("penaltyscore", ""); prorr = p.get("aet", "") or "a.e.t" in sc.lower() or "aet" in sc.lower()
            est = p.get("stadium", "")
        if not t1 or not t2: continue
        js.append(dict(m=limpa(t1)[0], ml=limpa(t1)[1], v=limpa(t2)[0], vl=limpa(t2)[1], placar=placar(sc), data=data(dt), pen=placar(pen) if pen else None,
                       aet=bool(prorr), est=limpa(est)[0] if est else "", bruto=sc[:40]))
    tabs = []
    for nome, b in blocos(txt, [r"#invoke:\s*sports table"]):
        p = params(b)
        nomes = {k[5:].upper(): limpa(v)[0] for k, v in p.items() if k.startswith("name_")}
        for k, v in p.items():
            m = re.match(r"match_(\w+?)_(\w+)$", k)
            if m and placar(v) and m.group(1).upper() in nomes and m.group(2).upper() in nomes:
                js.append(dict(m=nomes[m.group(1).upper()], ml="", v=nomes[m.group(2).upper()], vl="", placar=placar(v), data="", pen=None, aet=False, est="", bruto="matriz"))
        for c, n in nomes.items():
            g = lambda x: int((re.match(r"\s*-?\d+", p.get(f"{x}_{c.lower()}", "0") or "0") or re.match("0","0")).group())
            tabs.append(dict(clube=n, V=g("win"), E=g("draw"), D=g("loss"), GP=g("gf"), GC=g("ga"), aj=g("startpoints") if p.get(f"startpoints_{c.lower()}") else 0))
    return js, tabs
def casa(nome, clubes, extra):
    if nome in extra: return extra[nome]
    if nome in clubes: return nome
    t = toks(nome)
    best = max(clubes, key=lambda c: (len(t & toks(c)) / (len(t | toks(c)) or 1)))
    return best if t & toks(best) else None
if __name__ == "__main__":
    slug, temp = sys.argv[1], sys.argv[2]
    extra = {}
    arqs = []
    for a in sys.argv[3:]:
        if "=" in a and not a.endswith(".txt"):
            k, v = a.split("=", 1); extra[k] = v
        else: arqs.append(a)
    P = f"data/coleta/{slug}/pacote/"
    pj = [r for r in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")) if r["temporada"] == temp]
    cf = [r for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")) if r["temporada"] == temp]
    tp = [r for r in csv.DictReader(open(P + "tabelas_publicadas.csv", encoding="utf-8")) if r["temporada"] == temp]
    clubes = sorted({x for j in pj for x in (j["mandante"], j["visitante"])} | {r["clube"] for r in cf})
    wj = []; wt = []
    for a in arqs:
        j, t = jogos_wiki(open(a, encoding="utf-8").read()); wj += j; wt += t
    mapa = {}
    for j in wj:
        for k in ("m", "v"):
            if j[k] not in mapa: mapa[j[k]] = casa(j[k], clubes, extra)
    print(f"== {slug} {temp}: pacote {len(pj)} jogos; página {len(wj)} jogos ({sum(1 for j in wj if j['bruto']=='matriz')} da matriz)")
    print("mapa de nomes:", {k: v for k, v in mapa.items() if k != v})
    usados = set(); bate = 0; dif = []; sem = []
    porpar = defaultdict(list)
    for r in pj: porpar[(r["mandante"], r["visitante"])].append(r)
    for j in wj:
        m, v = mapa[j["m"]], mapa[j["v"]]
        cand = [r for r in porpar.get((m, v), []) if r["id"] not in usados]
        inv = False
        if not cand:
            cand = [r for r in porpar.get((v, m), []) if r["id"] not in usados]; inv = bool(cand)
        if j["data"]:
            c2 = [r for r in cand if r["data"] == j["data"]]
            if c2: cand = c2
            elif cand: cand = sorted(cand, key=lambda r: abs(int(r["data"].replace("-", "") or 0) - int(j["data"].replace("-", ""))))
        if not cand: sem.append(j); continue
        r = cand[0]; usados.add(r["id"])
        pl = (int(r["gols_mandante"]), int(r["gols_visitante"])) if r["gols_mandante"] != "" else None
        if inv and pl: pl = pl[::-1]
        pen = (int(r["penaltis_mandante"]), int(r["penaltis_visitante"])) if r["penaltis_mandante"] else None
        if inv and pen: pen = pen[::-1]
        aet = "prorroga" in norm(r["observacao"]) or "prorrogacao" in norm(r["observacao"])
        probs = []
        if j["placar"] and pl != j["placar"]: probs.append(f"placar pacote {pl} x página {j['placar']}")
        if j["data"] and r["data"] != j["data"]: probs.append(f"data pacote {r['data']} x página {j['data']}")
        if j["pen"] and pen != j["pen"]: probs.append(f"pênaltis pacote {pen} x página {j['pen']}")
        if pen and not j["pen"] and j["bruto"] != "matriz": probs.append(f"pênaltis no pacote {pen}, página sem")
        if j["bruto"] != "matriz" and j["aet"] != aet: probs.append(f"prorrogação pacote {aet} x página {j['aet']}")
        if inv and j["bruto"] != "matriz": probs.append("mando invertido")
        if inv and j["bruto"] == "matriz": probs.append("mando invertido (matriz)")
        if probs: dif.append((r, j, probs))
        else: bate += 1
    print(f"casados {bate + len(dif)}: iguais {bate}, com diferença {len(dif)}; da página sem par {len(sem)}; do pacote sem par {len(pj) - len(usados)}")
    for r, j, probs in dif: print(f"  DIF {r['id']} {r['data']} {r['fase']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']}: {'; '.join(probs)} [est página {j['est']!r}; pacote {r['estadio']!r}/{r['cidade']!r}]")
    for j in sem: print(f"  PÁGINA SEM PAR: {j['data']} {j['m']} {j['placar']} {j['v']} ({j['bruto']})")
    for r in pj:
        if r["id"] not in usados: print(f"  PACOTE SEM PAR: {r['id']} {r['data']} {r['fase']} {r['mandante']} {r['gols_mandante']}-{r['gols_visitante']} {r['visitante']}")
    if wt:
        print("tabelas da página x jogos do pacote (V/E/D/GP/GC só da fase de grupos):")
        V = Counter(); E = Counter(); D = Counter(); GP = Counter(); GC = Counter()
        for r in pj:
            if "grupo" not in r["fase"].lower() and "primeira fase" not in r["fase"].lower(): continue
            if r["gols_mandante"] == "": continue
            gm, gv = int(r["gols_mandante"]), int(r["gols_visitante"]); m, v = r["mandante"], r["visitante"]
            GP[m] += gm; GC[m] += gv; GP[v] += gv; GC[v] += gm
            if gm > gv: V[m] += 1; D[v] += 1
            elif gm < gv: V[v] += 1; D[m] += 1
            else: E[m] += 1; E[v] += 1
        ok = 0
        for t in wt:
            c = mapa.get(t["clube"]) or casa(t["clube"], clubes, extra)
            a = (V[c], E[c], D[c], GP[c], GC[c]); b = (t["V"], t["E"], t["D"], t["GP"], t["GC"])
            if a == b: ok += 1
            else: print(f"  TAB {t['clube']} -> {c}: pacote {a} x página {b}")
        print(f"  linhas iguais: {ok} de {len(wt)}")
