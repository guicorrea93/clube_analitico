"""BR25 (30/12, pedido do coordenador): em quantas edições das 27 a página da RSSSF publica a classificação final
("Final standings/table/classification/placings", "Classificação final/geral", "Overall table/standings") e o pacote
f0a64d701 não a segue (D-74, D-263 item 4). Lê as páginas guardadas pela coleta (data/coleta/bra-<uf>-1/rsssfbrasil/),
pega a tabela logo abaixo do título (linhas "N. Clube ..."), liga os nomes aos do pacote pela tabelas_publicadas da
edição (nome_fonte -> clube) e, sem ela, pelo nome normalizado. Só conta a tabela que começa pelo campeão do pacote e tem
ao menos 60% dos clubes da edição. Saída: final_pagina_x_pacote.txt."""
import csv, io, re, html, pathlib, subprocess, unicodedata
from collections import defaultdict
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
REV = "f0a64d701"
RAIZ = pathlib.Path(r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\coleta")
TIT = re.compile(r"(?i)final\s+(standings|table|placings|classification)|classifica\S{0,3}\s+(final|geral)\b|overall\s+(table|standings|classification)")
LIN = re.compile(r"^\s*(\d{1,2})\s*[.º°)]\s*(?:\)\s*)?([^\d\t][^\t\d]*?)\s*(?:\t|\s{2,}|\s(?=\d))\s*\d")
def show(c):
    r = subprocess.run(["git", "show", f"{REV}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []
def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)|/\w+|\*|\[.*?\]", " ", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()
def texto(p):
    b = p.read_bytes()
    try: t = b.decode("utf-8")
    except UnicodeDecodeError: t = b.decode("cp1252", "replace")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").split("\n")
def tabelas_finais(ls):
    out = []
    for i, l in enumerate(ls):
        if not TIT.search(l) or re.search(r"(?i)first|second|1st|2nd|stage|phase|fase|turno|group|grupo|both|after", l):
            continue   # "Overall table - First and Second Stages" é de fase, não da edição
        nomes, falhas = [], 0
        for x in ls[i + 1:i + 60]:
            m = LIN.match(x)
            if m:
                nomes.append(m.group(2).strip()); falhas = 0
            elif nomes and x.strip() and not re.match(r"^\s*[-=_ ]+\s*$", x):
                falhas += 1
                if falhas > 1: break
        if len(nomes) >= 4:
            out.append((l.strip(), nomes))
    return out
res = open("revisao/RC6/BR25/final_pagina_x_pacote.txt", "w", encoding="utf-8")
tot = defaultdict(int)
for uf in UFS:
    s = f"bra-{uf}-1"
    cf = defaultdict(list)
    for l in show(f"data/coleta/{s}/pacote/classificacao_final.csv"):
        cf[l["temporada"]].append(l)
    mapa = defaultdict(dict)
    for l in show(f"data/coleta/{s}/pacote/tabelas_publicadas.csv"):
        mapa[l["temporada"]][norm(l["nome_fonte"])] = l["clube"]
    for p in sorted((RAIZ / s / "rsssfbrasil").glob(f"{uf}*.htm*")):
        m = re.match(rf"{uf}(\d{{4}})", p.name)
        if not m or m.group(1) not in cf: continue
        t = m.group(1)
        ls = sorted(cf[t], key=lambda l: int(l["posicao"]))
        clubes = [l["clube"] for l in ls]
        porn = {norm(c): c for c in clubes}
        for tit, nomes in tabelas_finais(texto(p)):
            lig = []
            for n in nomes:
                k = norm(n)
                c = mapa[t].get(k) or porn.get(k) or next((c for kk, c in porn.items() if k and (k in kk or kk.startswith(k.split()[0]) and len(k.split()[0]) > 3)), None)
                lig.append(c)
            if len(nomes) < 0.6 * len(clubes) or lig[0] != clubes[0]:
                continue
            tot["edicoes com tabela final"] += 1
            top = [l["clube"] for l in ls if l["situacao"] in ("campeao", "vice")]
            pag = [c for c in dict.fromkeys(c for c in lig if c) if c not in top]
            pac = [c for c in clubes if c in pag]
            usa = ls[0]["fonte"].startswith("RSSSF")
            terc_k = next((c for c in clubes if c not in top), None)
            terc_p = pag[0] if pag else None
            if terc_k not in pag:
                tot["3º do pacote fora da tabela (nome não ligado)"] += 1
                break
            if usa: tot["pacote usa a da página"] += 1
            if pag != pac: tot[f"ordem (do 3º para baixo) diferente da página: {'usa' if usa else 'calculada'}"] += 1
            if terc_p != terc_k: tot[f"3º diferente da página: {'usa' if usa else 'calculada'}"] += 1
            if pag != pac or terc_p != terc_k:
                iguais = sum(1 for a, b in zip(pag, pac) if a == b)
                res.write(f"{'3º! ' if terc_p != terc_k else ''}{uf.upper()} {t} [{'usa' if usa else 'calculada'}] '{tit[:40]}' ({len(nomes)} na página, {len(clubes)} no pacote): "
                          f"3º página {terc_p} x pacote {terc_k}; iguais {iguais} de {len(pag)}; página {pag[:6]} | pacote {pac[:6]}\n")
            break
res.write(f"TOTAL: {dict(tot)}\n")
res.close()
