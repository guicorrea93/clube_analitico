"""Revisão CHI3: campeão e vice de cada edição da chi-3 (pacote) x Wikipédia en (Tercera A (Chile) e Segunda División
Profesional de Chile), Wikipédia pt (Quarta Divisão 1981-2011 e Terceira Divisão 2012+, que citam o Almanaque del fútbol
chileno e a ANFP) e o historial da Wikipédia es (data/coleta/chi-3/wikipedia/es_tercera.txt e es_segunda.txt, fonte do vice
da coleta). Uso (na raiz): python -I revisao/CHI3/campeoes.py"""
import csv, json, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
C = "data/cache/revisao/CHI3/"
wt = lambda f: json.load(open(C + f, encoding="utf-8"))["parse"]["wikitext"]["*"]


def limpa(s):
    s = re.sub(r"<ref.*?(</ref>|/>)", "", s)
    s = re.sub(r"\{\{Tooltip\|([^|}]*)\|[^}]*\}\}", r"\1", s)
    s = re.sub(r"\{\{[^}]*\}\}", "", s)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    return s.replace("'''", "").strip()


def n(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", "", s)
    for a, b in [("club de deportes ", ""), ("deportes ", ""), ("club deportivo ", ""), ("deportivo ", ""), ("c.d. ", ""),
                 ("arturo ", ""), ("a.c. ", ""), ("nuble unido", "nublense"), ("de talcahuano", ""), ("naval", "naval"),
                 ("municipal iquique", "iquique"), ("talcahuano", "naval"), ("san luis de quillota", "san luis"),
                 ("san luis quillota", "san luis"), ("lautaro de buin", "lautaro"), ("iberia los angeles", "iberia"),
                 ("los angeles", ""), ("super", "super"), ("barnechea f.c.", "barnechea"), ("magallanes", "magallanes"),
                 (" unido", " unido")]:
        s = s.replace(a, b)
    return re.sub(r"[^a-z]", "", s)


EN = {}
for f in ("en_tercera.json", "en_sdp.json"):
    t = wt(f)
    for m in re.finditer(r"\|\|\s*([^|\n]+?)\s*\|\|\s*([^|\n]*(?:\|[^|\n]*\]\])?[^|\n]*)\|\|\s*(.+)", t):
        ano = limpa(m.group(1)); ch = limpa(m.group(2)); vi = limpa(m.group(3))
        ano = ano.replace("–", "/").replace("2013/14", "2013/14")
        if re.match(r"^\d{4}", ano):
            if f == "en_tercera.json" and int(ano[:4]) >= 2012: continue
            EN[ano] = (ch, vi)
PT = {}
for f in ("pt_quarta.json", "pt_tercera.json"):
    t = wt(f)
    if f == "pt_quarta.json":
        for m in re.finditer(r"\|\s*style=\"text-align:right;\"\s*\|\s*(.+?)\|\|(.+?)\|\|(.+?)\|\|", t):
            ano = limpa(m.group(1))
            if re.match(r"^\d{4}", ano) and int(ano[:4]) <= 2011: PT[ano] = (limpa(m.group(2)), limpa(m.group(3)))
    else:
        for m in re.finditer(r"\|\s*\d+\.º\s*\n\|\s*(.+?)\n\|\s*(.+?)\n\|\s*(.+?)\n", t):
            PT[limpa(m.group(1))] = (limpa(m.group(2)), limpa(m.group(3)))
ES = {}
for f in ("es_tercera.txt", "es_segunda.txt"):
    linhas = open("data/coleta/chi-3/wikipedia/" + f, encoding="utf-8").read().split("\n")
    for i, l in enumerate(linhas):
        m = re.match(r"\|\s*align=center\s*\|\s*\[\[[^|\]]*\|([^\]]+)\]\]\s*$", l)
        if m and i + 2 < len(linhas) and linhas[i + 1].startswith("|") and linhas[i + 2].startswith("|"):
            ano = m.group(1).strip()
            ch, vi = limpa(linhas[i + 1][1:]), limpa(linhas[i + 2][1:])
            ch = re.sub(r"\s*\(\d+\)$", "", ch)
            if f == "es_tercera.txt" and re.match(r"^\d{4}$", ano) and int(ano) >= 2012: continue
            ES.setdefault(ano, (ch, vi))


def chave_fontes(t):
    """temporada do pacote -> chaves das listas"""
    m = {"1985 Apertura": ["Apertura 1985", "1985"], "1985 Clausura": ["Clausura 1985", "1985"],
         "2013 Transición": ["2013", "2013-T", "Transición 2013"], "2013/14": ["2013/14", "2013-14", "2013-2014"],
         "2014/15": ["2014/15", "2014-15", "2014-2015"], "2015/16": ["2015/16", "2015-16", "2015-2016"],
         "2016/17": ["2016/17", "2016-17", "2016-2017"], "2017 Transición": ["2017 Transición", "2017-T", "Transición 2017", "2017"]}
    return m.get(t, [t])


ed = list(csv.DictReader(open("data/coleta/chi-3/pacote/edicoes.csv", encoding="utf-8")))
conf = {"en": [0, 0, 0, 0], "pt": [0, 0, 0, 0], "es": [0, 0, 0, 0]}
for e in ed:
    t = e["temporada"]; linha = [t, f"pacote {e['campeao']} / {e['vice']}"]
    for nome, D in (("en", EN), ("pt", PT), ("es", ES)):
        k = next((k for k in chave_fontes(t) if k in D), None)
        if not k:
            linha.append(f"{nome} -"); continue
        ch, vi = D[k]
        okc = n(ch) == n(e["campeao"]) or n(ch) in n(e["campeao"]) or n(e["campeao"]) in n(ch)
        okv = n(vi) == n(e["vice"]) or (n(vi) and (n(vi) in n(e["vice"]) or n(e["vice"]) in n(vi)))
        conf[nome][0] += 1; conf[nome][1] += okc; conf[nome][2] += 1; conf[nome][3] += bool(okv)
        linha.append(f"{nome} {'=' if okc else 'X ' + ch} / {'=' if okv else 'X ' + vi}")
    print("\t".join(linha))
print("\nconferidos (campeões iguais/total, vices iguais/total):", {k: f"{v[1]}/{v[0]} e {v[3]}/{v[2]}" for k, v in conf.items()})
