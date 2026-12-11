"""RC5/T3: compara o que o SITE mostra (texto das telas, SCRATCH/RC5/T3/altos_site.jsonl) com o pacote da coleta,
nas edições de cada id alto: pódio do Resumo (1º, 2º, 3º), jogos do Resumo e a Classificação (posição, clube, pontos, J).
Saída: revisao/RC5/T3/altos_comparar.txt. Uso: python -I revisao/RC5/T3/altos_comparar.py"""
import csv, json, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
SCR = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5"
alvos = json.load(open("revisao/RC5/T3/altos_alvos.json", encoding="utf-8"))
site = {}
for l in open(SCR + r"\T3\altos_site.jsonl", encoding="utf-8"):
    r = json.loads(l); site[r["alvo"]] = r
def norm(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()
pac = {}
def pacote(slug):
    if slug in pac: return pac[slug]
    b = f"data/coleta/{slug}/pacote/"
    ed = {r["temporada"]: r for r in csv.DictReader(open(b + "edicoes.csv", encoding="utf-8"))}
    cf = defaultdict(list)
    for r in csv.DictReader(open(b + "classificacao_final.csv", encoding="utf-8")): cf[r["temporada"]].append(r)
    nj = defaultdict(int); njp = defaultdict(int)
    for r in csv.DictReader(open(b + "partidas.csv", encoding="utf-8")):
        nj[r["temporada"]] += 1
        if r["gols_mandante"] != "" or r["resultado_especial"] in ("awd", "wo"): njp[r["temporada"]] += 1
    pac[slug] = (ed, cf, nj, njp); return pac[slug]
def podio(txt):
    m = re.search(r"\nPódio\n(.*?)(\n(Destaques|Como foi)|$)", txt, re.S)
    if not m: return {}
    ls = m.group(1).split("\n"); out = {}
    for i, l in enumerate(ls):
        mm = re.fullmatch(r"(\d)º", l.strip())
        if not mm: continue
        k = i - 1
        while k >= 0 and (re.match(r"^(\d+\s(V|pontos|ponto)\b|vice oficial$)", ls[k].strip()) or not ls[k].strip()): k -= 1
        if k >= 0 and not re.fullmatch(r"\dº", ls[k].strip()): out[int(mm.group(1))] = ls[k].strip()
    return out
def jogos(txt):
    m = re.search(r"\n(\d+)\nJOGOS\n", txt); return int(m.group(1)) if m else None
def classif(txt):
    rows = []
    h = re.search(r"\n\tCLUBE\t([^\n]*)", txt)
    cols = h.group(1).split("\t") if h else ["PTS", "J"]
    for m in re.finditer(r"\n(\d+)º\t?\n([^\n]+)\n([^\n]*)", txt):
        v = dict(zip(cols, m.group(3).split("\t")))
        pts = re.sub(r"\s*\([^)]*\)", "", v.get("PTS", "")).replace("−", "-")
        rows.append((int(m.group(1)), m.group(2).strip(), [pts, v.get("J", "")]))
    return rows
out = []
P = lambda *x: out.append(" ".join(str(y) for y in x))
for aid, v in alvos.items():
    slug = v["slug"]; ed, cf, nj, njp = pacote(slug)
    P(f"## {aid} {slug} edições: {', '.join(v['eds'][:8])}{' (+%d)' % (len(v['eds'])-8) if len(v['eds'])>8 else ''}")
    for e in v["eds"][:8]:
        rs = site.get(f"{slug}#campeonato/resumo/{e}"); rc = site.get(f"{slug}#campeonato/classificacao/{e}")
        if not rs or not rc: P("   ", e, "SEM TELA"); continue
        pe = ed.get(e)
        pd = podio(rs["texto"]); sj = jogos(rs["texto"])
        linhas = cf.get(e, [])
        p3 = next((r["clube"] for r in linhas if r["posicao"] == "3"), "")
        exp = {1: pe["campeao"] if pe else "", 2: pe["vice"] if pe else "", 3: p3}
        dif = [f"{k}º site={pd.get(k,'-')} pacote={exp[k] or '-'}" for k in (1, 2, 3) if norm(pd.get(k, "")) != norm(exp[k])]
        P("   ", e, "| pódio site:", " / ".join(f"{k}º {pd[k]}" for k in sorted(pd)) or "(sem pódio)",
          "| jogos site", sj, "pacote", nj.get(e), f"(com placar/W.O. {njp.get(e)})", "| DIF PÓDIO: " + "; ".join(dif) if dif else "| pódio = pacote")
        sc = classif(rc["texto"])
        pk = [(int(r["posicao"]), r["clube"], r["pontos"], r["jogos"]) for r in linhas]
        nd = 0; ex = []
        for i in range(max(len(sc), len(pk))):
            a = sc[i] if i < len(sc) else None; b = pk[i] if i < len(pk) else None
            if i >= 20 and not a: continue   # o site mostra 20 linhas e o botão "Ver todos os N clubes"
            if not a or not b: nd += 1; ex.append(f"linha {i+1}: site {a[:2] if a else '-'} pacote {b[:2] if b else '-'}"); continue
            pts = a[2][0] if a[2] else ""; j = a[2][1] if len(a[2]) > 1 else ""
            if i >= 20 and not a: continue
            if norm(a[1]) != norm(b[1]) or (b[2] not in ("", None) and pts not in ("", "—") and pts != b[2]) or (b[3] and j not in ("—",) and j != b[3]):
                nd += 1; ex.append(f"{a[0]}º site {a[1]} {pts}p {j}j / pacote {b[0]}º {b[1]} {b[2]}p {b[3]}j")
        P("      classificação: site", len(sc), "linhas, pacote", len(pk), "| diferenças:", nd, ("| " + " ; ".join(ex[:6])) if ex else "")
open("revisao/RC5/T3/altos_comparar.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(out), "linhas")
