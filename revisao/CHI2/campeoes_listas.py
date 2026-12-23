"""Campeão e vice das edições do pacote chi-2 contra três listas: Wikipédia en (Campeonato Nacional Primera B, "List of
champions"), pt (Campeonato Chileno de Futebol - Segunda Divisão, "Campeões", cita o Almanaque de Gatica e a RedGol) e es
(Liga de Ascenso de Chile, "Historial"). A coleta usou a lista da RSSSF (1952-2020) e o historial es só de 2021 a 2026.
Uso (na raiz): python -I revisao/CHI2/campeoes_listas.py > revisao/CHI2/campeoes_listas_saida.txt"""
import csv, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
C = "data/cache/revisao/CHI2/"
def k(s):
    s = "".join(ch for ch in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(ch) != "Mn")
    return re.sub(r"[^a-z0-9]", "", s)
def nome(cel):
    cel = re.sub(r"<ref.*?(</ref>|/>)", "", cel)
    m = re.search(r"\{\{Tooltip\|([^|}]+)", cel)
    if m: return m.group(1).strip()
    m = re.search(r"\[\[([^\]|]+)\|([^\]]+)\]\]", cel)
    if m: return m.group(2).strip()
    m = re.search(r"\[\[([^\]]+)\]\]", cel)
    if m: return m.group(1).strip()
    return re.sub(r"'''|''", "", cel).strip()
def en():
    t = open(C + "en_primera_b.txt", encoding="utf-8").read()
    t = t[t.index("==List of champions=="):t.index("==Titles by club==")]
    out = {}; ano = None
    for ln in t.split("\n"):
        ln = ln.strip()
        if not ln.startswith("|") or ln.startswith("|-") or ln.startswith("|}"): continue
        cs = [c.strip() for c in re.split(r"\|\|", ln.lstrip("| "))]
        m = re.search(r"\|(\d{4}(?:[–-]\d{2})?)\]\]", ln)
        if m: ano = m.group(1)
        if len(cs) >= 4 and m:
            out[ano] = (nome(cs[-2]), nome(cs[-1]))
        elif len(cs) >= 3 and cs[0] in ("Apertura", "Clausura"):
            out[ano + " " + cs[0]] = (nome(cs[1]), nome(cs[2]))
        elif "Apertura" in ln:
            out[ano + " Apertura"] = (nome(cs[-2]), nome(cs[-1]))
    return out
def tabela_linhas(t):
    linhas, cur = [], []
    for ln in t.split("\n"):
        if ln.startswith("|-") or ln.startswith("|}"):
            if cur: linhas.append(cur); cur = []
        elif ln.startswith("|") and not ln.startswith("|+"):
            cur += [c for c in re.split(r"\|\|", ln[1:])]
    if cur: linhas.append(cur)
    return linhas
def pt():
    t = open(C + "pt_list.txt", encoding="utf-8").read()
    t = t[t.index("== Campeões =="):]; t = t[:t.index("|}")]
    out = {}
    for cs in tabela_linhas(t):
        cs = [c.strip() for c in cs]
        if len(cs) >= 4:
            ano = re.sub(r".*\|", "", re.sub(r"\]\]", "", cs[1])).strip()
            out[ano] = (nome(cs[2]), nome(cs[3]))
    return out
def es():
    t = open(C + "es_liga_ascenso.txt", encoding="utf-8").read()
    t = t[t.index("== Historial =="):t.index("== Palmarés ==")]
    out = {}
    for cs in tabela_linhas(t):
        cs = [c.strip() for c in cs]
        if len(cs) >= 3 and re.search(r"\d{4}", cs[0]):
            a = re.sub(r"align=center \|", "", cs[0]); a = re.sub(r"\[\[[^|\]]*\|", "", a).replace("]]", "").strip()
            out[a] = (nome(cs[1]), nome(cs[2]))
    return out
ALIAS = {"thomasbata": "Soinca Bata", "ohigginsbraden": "O'Higgins Braden", "america": "América de Rancagua", "rangers": "Rangers de Talca",
         "sanluis": "San Luis de Quillota", "greencross": "Green Cross de Santiago", "listerrossel": "Deportes Linares",
         "ferrobadminton": "Ferrobádminton", "antofagastaportuario": "Deportes Antofagasta", "naval": "Naval de Talcahuano",
         "everton": "Everton de Viña del Mar", "ovalle": "Deportes Ovalle", "magallanes": "Magallanes", "deportesmagallanes": "Magallanes",
         "iberia": "Iberia", "municipaliquique": "Deportes Iquique", "barnechea": "Deportes Barnechea", "laserena": "Deportes La Serena",
         "cdcobreloa": "Cobreloa", "universidadcatolica": "Universidad Católica", "trasandino": "Trasandino", "deportesarica": "San Marcos de Arica",
         "concepcion": "Deportes Concepción", "lotaschwager": "Lota Schwager", "fernandezvial": "Fernández Vial", "audax": "Audax Italiano",
         "ohiggins": "O'Higgins", "temuco": "Deportes Temuco", "iquique": "Deportes Iquique", "melipilla": "Deportes Melipilla",
         "copiapo": "Deportes Copiapó", "sanfelipe": "Unión San Felipe", "uconcepcion": "Universidad de Concepción",
         "provincialosorno": "Provincial Osorno", "osorno": "Provincial Osorno", "huachipato": "Huachipato", "palestino": "Palestino"}
def norm(n):
    return ALIAS.get(k(n), n)
P = "data/coleta/chi-2/pacote/"
ed = list(csv.DictReader(open(P + "edicoes.csv", encoding="utf-8")))
L = {"en": en(), "pt": pt(), "es": es()}
for f, d in L.items(): print(f"# {f}: {len(d)} linhas", file=sys.stderr)
def acha(d, t):
    cand = [t, t.replace("/", "–"), t.replace(" Transición", ""), t.split("/")[0], t.replace("/", "-")]
    if t.endswith("/14"): cand += ["2013–14", "2013-14"]
    for c in cand:
        if c in d: return d[c]
    for c in d:
        if c.replace("–", "/").replace("-", "/") == t: return d[c]
    return None
nc = nv = tc = tv = 0
for e in ed:
    t = e["temporada"]
    if int(t[:4]) < 1952: continue
    linha = [t, f"pacote: {e['campeao']} / {e['vice']}"]
    dif = []
    for f, d in L.items():
        x = acha(d, t)
        if not x: linha.append(f"{f}: -"); continue
        c, v = norm(x[0]), norm(x[1])
        okc = k(c) == k(e["campeao"]); okv = k(v) == k(e["vice"])
        linha.append(f"{f}: {x[0]} / {x[1]}" + ("" if okc and okv else "  <== " + ("C" if not okc else "") + ("V" if not okv else "")))
        if f == "en":
            tc += 1; tv += 1; nc += okc; nv += okv
        if not (okc and okv): dif.append(f)
    print(("DIF " if dif else "ok  ") + " | ".join(linha))
print(f"en: campeões {nc}/{tc}, vices {nv}/{tv}", file=sys.stderr)
