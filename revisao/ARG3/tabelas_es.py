"""Revisão ARG3: tabela da temporada (fase de liga, sem reducido, desempates e promoção) somada dos jogos do pacote arg-3 x
a tabela "general"/"final" das páginas de temporada da Wikipédia es (fonte que a coleta não usou fora de 2012/13 e 2026).
Também a classificação final do pacote (pontos e ordem). Uso (na raiz):
python -I revisao/ARG3/tabelas_es.py > revisao/ARG3/tabelas_es_saida.txt"""
import csv, glob, json, re, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
C = "data/cache/revisao/ARG3/"
P = "data/coleta/arg-3/pacote/"
LIGA = re.compile(r"^(Fase única|Primeira fase|Apertura|Clausura)$")


def sa(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def tabelas(w):
    """[(seção, [(rótulo, alvo, [números])])] de cada wikitable com times."""
    out = []
    sec = ""
    for bloco in re.split(r"\n\{\|", w):
        m = list(re.finditer(r"\n=+\s*([^=\n]+?)\s*=+", "\n" + bloco[:0]))
        pre = w[:w.find(bloco)] if bloco else ""
        hs = re.findall(r"\n=+\s*([^=\n]+?)\s*=+", pre[-6000:])
        sec = hs[-1] if hs else sec
        corpo = bloco.split("\n|}")[0]
        linhas = []
        for row in re.split(r"\n\|-[^\n]*", corpo):
            lk = re.search(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", row)
            if not lk or lk.group(1).startswith(("Archivo:", "File:", "Imagen:")):
                continue
            resto = row[lk.end():]
            nums = [int(x) for x in re.findall(r"(?<![\w.])(-?\d+)(?![\w.º°])", re.sub(r"<ref.*?(/>|</ref>)", "", resto, flags=re.S))]
            if len(nums) >= 7:
                linhas.append((lk.group(2) or lk.group(1), lk.group(1), nums))
        if len(linhas) >= 6:
            out.append((sec, linhas))
    return out


js = defaultdict(list)
for j in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")):
    js[j["temporada"]].append(j)
ed = {r["temporada"]: r for r in csv.DictReader(open(P + "edicoes.csv", encoding="utf-8"))}
cl = {r["clube"]: r for r in csv.DictReader(open(P + "clubes.csv", encoding="utf-8"))}
cf = defaultdict(list)
for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")):
    cf[r["temporada"]].append(r)


def soma(jogos, pv):
    t = defaultdict(lambda: [0] * 7)
    for j in jogos:
        if j["gols_mandante"] == "":
            continue
        m, v, gm, gv = j["mandante"], j["visitante"], int(j["gols_mandante"]), int(j["gols_visitante"])
        for a, ga, gb in ((m, gm, gv), (v, gv, gm)):
            x = t[a]
            x[0] += 1; x[4] += ga; x[5] += gb
            if ga > gb: x[1] += 1; x[6] += pv
            elif ga == gb: x[2] += 1; x[6] += 1
            else: x[3] += 1
    return t


def casa(rot, alvo, nomes):
    """clube do pacote para o rótulo/alvo da es."""
    cand = []
    for n in nomes:
        fontes = [n] + [x.split(":")[1] for x in cl.get(n, {}).get("nomes_fonte", "").split("|") if ":" in x]
        cand.append((n, {sa(f) for f in fontes}))
    for k in (sa(rot), sa(alvo)):
        for n, fs in cand:
            if k in fs:
                return n
    pal = lambda s: set(sa(s).split()) - {"club", "atletico", "deportivo", "social", "y", "de", "ca", "csyd", "csd", "fc", "sportivo", "la", "el", "c", "a", "b"}
    best, bn = 0, None
    for n, fs in cand:
        s = max(len(pal(rot) & pal(f)) + len(pal(alvo) & pal(f)) for f in fs | {sa(n)})
        if s > best:
            best, bn = s, n
    return bn


tot = dif_n = 0
for f in sorted(glob.glob(C + "es_temp_*.json")):
    k = f.split("es_temp_")[1][:-5]
    t = k.replace("-", "/") if "-" in k else k
    if t in ("2014", "2020", "2019/20"):
        continue   # 2014 e 2019/20-2020: grupos e transição (vistos à parte)
    if t not in ed:
        print(t, "sem edição no pacote"); continue
    pv = int(ed[t]["pontos_vitoria"])
    liga = [j for j in js[t] if LIGA.match(j["fase"]) or (j["grupo"] and j["fase"] == "Fase única")]
    s = soma(liga, pv)
    nomes = list(s) or [r["clube"] for r in cf[t]]
    w = json.load(open(f, encoding="utf-8"))["parse"]["wikitext"]["*"]
    tbs = tabelas(w)
    # a tabela "geral": a de mais jogos por clube (PJ) com o maior número de clubes
    def pj(tb):
        return max(sorted(r[2][1:3])[-1] for r in tb[1])
    cand = [tb for tb in tbs if len(tb[1]) >= len(nomes) - 1 and not re.search(r"promedio|descenso|evoluc", tb[0], re.I)]
    if not cand:
        print(f"{t}\tsem tabela geral na es (tabelas: {[(x[0], len(x[1])) for x in tbs]})"); continue
    sec, linhas = max(cand, key=lambda tb: (len(tb[1]), sum(r[2][1] for r in tb[1])))
    difs = []
    for rot, alvo, nums in linhas:
        pts, J, V, E, D, GF, GC = nums[0], nums[1], nums[2], nums[3], nums[4], nums[5], nums[6]
        if J < V:   # ordem PJ antes de Pts
            J, pts = pts, J
        c = casa(rot, alvo, nomes)
        x = s.get(c)
        tot += 1
        if not x:
            difs.append(f"{rot}: não casou ({c})"); continue
        if (J, V, E, D, GF, GC) != tuple(x[:6]):
            difs.append(f"{c}: es {J} {V}-{E}-{D} {GF}:{GC} {pts}p x jogos {x[0]} {x[1]}-{x[2]}-{x[3]} {x[4]}:{x[5]} {x[6]}p")
    dif_n += len(difs)
    print(f"{t}\tes '{sec}' {len(linhas)} clubes x pacote {len(nomes)} (jogos de liga: {len(liga)})\t{len(difs)} diferenças")
    for d in difs:
        print("   ", d)
print(f"total linhas conferidas {tot}; com diferença {dif_n}", file=sys.stderr)
