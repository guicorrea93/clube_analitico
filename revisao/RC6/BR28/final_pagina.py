"""BR28 (30/12, 2ª reconferência): RC5-490 no pacote 8e11eb4a8.
Para cada edição dos 27 estaduais com a fonte "RSSSF (classificação final publicada, do 3º para baixo)":
- campeão e vice iguais ao site (base por liga) e a f0a64d701; 3º e rebaixados contra o site;
- qual tabela da página foi usada: procura, entre as tabelas da página (linhas "N.Clube ..."), a que dá a ordem do 3º
  para baixo do pacote, e diz o título acima dela, as linhas entre o título e a tabela, quantas linhas de jogo vêm DEPOIS
  dela na página (muitas = tabela de fase, não a classificação final da edição) e quantos clubes ela tem.
Também lista as edições com tabela final na página que o pacote NÃO usa (calculada).
Saída: final_pagina.txt (e final_pagina.tsv)."""
import csv, io, re, html, pathlib, subprocess, unicodedata, sys
from collections import defaultdict
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
NOVO = "8e11eb4a8"
BASE = {uf: "f0a64d701" for uf in UFS}
for uf in "am ba ma mg pa rs sc se".split():
    BASE[uf] = "6121ddd97"
BASE["rn"] = "dfd9b513"
RAIZ = pathlib.Path(r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico\data\coleta")
FONTE = "RSSSF (classificação final publicada, do 3º para baixo)"
TIT = re.compile(r"(?i)final\s+(?:division\s+)?(standings|table|placings|classification)|classifica\S{0,3}\s+(final|geral)\b|overall\s+(table|standings|classification)")
LIN = re.compile(r"^\s*(\d{1,2})\s*[.º°)\-]\s*(?:\)\s*)?([^\d\t][^\t\d]*?)\s*(?:\t|\s{2,}|\s(?=\d))\s*\d")
JOGO = re.compile(r"\S\s+\d{1,2}\s*[-x]\s*\d{1,2}\s+\S")


def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)|/\w+|\*|\[.*?\]", " ", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def texto(p):
    b = p.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("cp1252", "replace")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").split("\n")


def tabelas(ls):
    """Todas as tabelas da página: (linha inicial, [nomes], linhas de texto acima até 6 não vazias)."""
    out, i = [], 0
    while i < len(ls):
        m = LIN.match(ls[i])
        if m and int(m.group(1)) == 1:
            ini, nomes, j, falhas = i, [], i, 0
            while j < len(ls):
                m2 = LIN.match(ls[j])
                if m2:
                    nomes.append(m2.group(2).strip()); falhas = 0
                elif ls[j].strip() and not re.match(r"^\s*[-=_ ]+\s*$", ls[j]):
                    # outro grupo logo abaixo ("Group B:") continua a mesma "tabela final" de grupos
                    falhas += 1
                    if falhas > 1:
                        break
                j += 1
            acima = [x.strip() for x in ls[max(0, ini - 8):ini] if x.strip()][-4:]
            out.append((ini, nomes, acima, j))
            i = j
        else:
            i += 1
    return out


def por_edicao(rows):
    d = defaultdict(list)
    for l in rows:
        d[l["temporada"]].append(l)
    for t in d:
        d[t].sort(key=lambda l: int(l["posicao"]))
    return d


out = open("revisao/RC6/BR28/final_pagina.txt", "w", encoding="utf-8")
tsv = open("revisao/RC6/BR28/final_pagina.tsv", "w", encoding="utf-8")
tsv.write("uf\tano\tsite3\tnovo3\tcamp_vice_ok\treb_site\treb_novo\ttitulo\tacima\tlinhas_tab\tclubes\tjogos_depois\tordem_ok\tterc_pag\n")
tot = defaultdict(int)
for uf in UFS:
    s = f"bra-{uf}-1"
    novo = por_edicao(show(NOVO, f"data/coleta/{s}/pacote/classificacao_final.csv"))
    base = por_edicao(show(BASE[uf], f"data/coleta/{s}/pacote/classificacao_final.csv"))
    f0 = por_edicao(show("f0a64d701", f"data/coleta/{s}/pacote/classificacao_final.csv"))
    mapa = defaultdict(dict)
    for l in show(NOVO, f"data/coleta/{s}/pacote/tabelas_publicadas.csv"):
        mapa[l["temporada"]][norm(l["nome_fonte"])] = l["clube"]
    for t, ls in sorted(novo.items()):
        if ls[0]["fonte"] != FONTE:
            continue
        tot["edições com a fonte nova"] += 1
        b = base.get(t, [])
        clubes = [l["clube"] for l in ls]
        top_n = [l["clube"] for l in ls if l["situacao"] in ("campeao", "vice")]
        top_b = [l["clube"] for l in b if l["situacao"] in ("campeao", "vice")]
        top_f = [l["clube"] for l in f0.get(t, []) if l["situacao"] in ("campeao", "vice")]
        cv_ok = top_n == top_b == top_f
        if not cv_ok:
            tot["campeão/vice mudou!"] += 1
        terc_n = next((c for c in clubes if c not in top_n), None)
        terc_b = next((l["clube"] for l in b if l["clube"] not in top_b), None)
        reb_n = sorted(l["clube"] for l in ls if l["situacao"] == "rebaixado")
        reb_b = sorted(l["clube"] for l in b if l["situacao"] == "rebaixado")
        resto = [c for c in clubes if c not in top_n]
        # a página
        pags = sorted((RAIZ / s / "rsssfbrasil").glob(f"{uf}{t}*.htm*"))
        melhor = None
        for p in pags:
            lt = texto(p)
            porn = {norm(c): c for c in clubes}
            for ini, nomes, acima, fim in tabelas(lt):
                lig = []
                for n in nomes:
                    k = norm(n)
                    c = mapa[t].get(k) or porn.get(k) or next((c for kk, c in porn.items() if k and (k in kk or kk.startswith(k.split()[0]) and len(k.split()[0]) > 3)), None)
                    lig.append(c)
                sem_top = [c for c in dict.fromkeys(c for c in lig if c) if c not in top_n]
                if not sem_top:
                    continue
                bate = resto[:len(sem_top)] == sem_top
                jogos_depois = sum(1 for x in lt[fim:] if JOGO.search(x))
                tit = next((a for a in reversed(acima) if TIT.search(a)), "")
                if not tit:
                    continue
                cand = (len(sem_top), ini, bate, p.name, acima, len(nomes), jogos_depois, tit, sem_top)
                if melhor is None or cand[:2] >= melhor[:2]:
                    melhor = cand
        if melhor is None:
            melhor = (0, 0, False, "", [], 0, -1, "", [])
        n_sem, ini, bate, pn, acima, nl, jd, tit, pag = melhor
        terc_pag = pag[0] if pag else None
        so_pag = [c for c in resto if c in pag]
        iguais = sum(1 for a, b2 in zip(pag, so_pag) if a == b2)
        ordem_ok = so_pag == pag
        tot[f"ordem do 3º para baixo = a da página: {ordem_ok}"] += 1
        tot[f"3º = o da página: {terc_pag == terc_n}"] += 1
        if jd > 5:
            tot["tabela com mais de 5 jogos depois (suspeita de fase)"] += 1
        muda3 = terc_n != terc_b
        if muda3:
            tot["3º muda contra o site"] += 1
        if reb_n != reb_b:
            tot["rebaixados mudam contra o site"] += 1
        flag = ("3º! " if muda3 else "") + ("FASE? " if jd > 5 else "") + ("" if ordem_ok else "ORDEM≠PÁGINA ") + ("3º≠PÁGINA " if terc_pag != terc_n else "") + ("" if cv_ok else "CV! ")
        out.write(f"{flag}{uf.upper()} {t}: site 3º {terc_b} -> {terc_n}; tabela linha {ini} de {pn} ({nl} linhas, {len(clubes)} clubes), "
                  f"jogos depois {jd}; acima {acima}; reb site {reb_b} novo {reb_n}\n")
        out.write(f"   página ({len(pag)}): {pag}\n   pacote : {resto}\n")
        tsv.write("\t".join(map(str, [uf, t, terc_b, terc_n, cv_ok, ";".join(reb_b), ";".join(reb_n), tit, " | ".join(acima), nl, len(clubes), jd, ordem_ok, terc_pag])) + "\n")
out.write(f"TOTAL: {dict(tot)}\n")
out.close(); tsv.close()
print(dict(tot))
