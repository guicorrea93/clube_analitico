"""Edições cuja página da RSSSF (cópia em data/coleta/<slug>/rsssfbrasil/) tem um título de classificação final
e em que o pacote f0a64d701 NÃO marca a classificação como publicada; mostra a ordem da página e a do pacote.
Uso: python -I revisao/RC6/BR24/classif_pagina.py"""
import csv, io, subprocess, sys, re, html, os, collections
sys.stdout.reconfigure(encoding="utf-8")
R = "f0a64d701"
SLUGS = ["bra-rr-1", "bra-ro-1", "bra-pi-1", "bra-ac-1", "bra-es-1", "bra-to-1", "bra-ap-1"]
TIT = re.compile(r"(final\s+standings|classifica[cç][aã]o\s+final|overall\s+table|final\s+table|classifica[cç][aã]o\s+geral|general\s+table)", re.I)
def ler(slug, arq):
    r = subprocess.run(["git", "show", f"{R}:data/coleta/{slug}/pacote/{arq}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
for slug in SLUGS:
    pasta = f"data/coleta/{slug}/rsssfbrasil"
    cl = collections.defaultdict(list)
    for r in ler(slug, "classificacao_final.csv"): cl[r["temporada"]].append(r)
    alias = {}
    for c in ler(slug, "clubes.csv"):
        for parte in c.get("nomes_fonte", "").split("|") if "nomes_fonte" in c else []:
            pass
    clubes = ler(slug, "clubes.csv"); col = [k for k in clubes[0].keys()][-1] if clubes else None
    for c in clubes:
        for parte in (c.get(col) or "").split("|"):
            b = parte.split(":")
            if len(b) >= 3 and b[0] == "rsssf":
                anos = b[-1]; nome = ":".join(b[1:-1])
                alias.setdefault(nome.lower(), []).append((c["clube"], anos))
    for arq in sorted(os.listdir(pasta)):
        m = re.search(r"(\d{4})", arq)
        if not m or not arq.endswith(".htm"): continue
        ano = m.group(1)
        raw = open(os.path.join(pasta, arq), "rb").read()
        try: t = raw.decode("utf-8")
        except UnicodeDecodeError: t = raw.decode("cp1252", "replace")
        t = html.unescape(re.sub(r"<[^>]+>", "", t))
        ms = list(TIT.finditer(t))
        if not ms: continue
        mm = ms[-1]
        bloco = t[mm.end(): mm.end() + 2500]
        nomes = []
        for linha in bloco.splitlines():
            x = re.match(r"\s*(\d+)\s*[.)º°]?\s*([^\d\t]+?)\s{1,}\d+\s", linha)
            if x: nomes.append(x.group(2).strip())
            elif nomes and not linha.strip().startswith("-") and linha.strip() and not re.match(r"\s*\[", linha) and len(nomes) > 2 and not x:
                break
        tem = [r for r in cl.get(ano, [])]
        if not tem: continue
        fonte = tem[0]["fonte"]
        ped = [r["clube"] for r in sorted(tem, key=lambda r: int(r["posicao"]))]
        def mapa(n):
            for (c, anos) in alias.get(n.lower(), []):
                return c
            for c in ped:
                if c.lower() == n.lower() or c.lower().startswith(n.lower() + "-") or c.lower().startswith(n.lower() + " ("):
                    return c
            return n
        pag = [mapa(n) for n in nomes]
        dif = [(i + 1, a, b) for i, (a, b) in enumerate(zip(pag, ped)) if a != b]
        if "publicada" not in fonte or dif:
            print(f"{slug} {ano} título {mm.group(0)!r} fonte pacote: {fonte[:40]!r}; página {len(pag)} x pacote {len(ped)}; diferenças: {dif[:8]}")
