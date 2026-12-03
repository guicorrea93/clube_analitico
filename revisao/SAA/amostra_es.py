"""Amostra de placares e datas: jogos das páginas de temporada da Wikipédia em espanhol (tabelas "Local | Resultado | Visitante |
Estadio | Fecha") x banco. Uso: python -I revisao/SAA/amostra_es.py <slug> <temporada_no_banco> <arquivo_cache.json> [ano] [n]
Casa os clubes só entre os que jogaram a edição (nome, nomes da fonte em clube_nome e "contém"). Imprime cada jogo e o resumo."""
import json, re, sqlite3, sys, unicodedata, random
from collections import defaultdict

slug, temp, arq = sys.argv[1], sys.argv[2], sys.argv[3]
ano = int(sys.argv[4]) if len(sys.argv) > 4 else None
nmax = int(sys.argv[5]) if len(sys.argv) > 5 else 0
MES = {m: i + 1 for i, m in enumerate("enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split())}
MES["setiembre"] = 9


def chave(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(club|deportivo|fc|f\.c\.|sc|cd|c\.d\.|futbol|de|del|la|el|the|e|y)\b", " ", s)
    return re.sub(r"[^a-z0-9]", "", s)


def limpa(c):
    c = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:Archivo|File):[^\]]*\]\]", "", c)
    c = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"\[\[([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"<[^>]+>", " ", c)
    if re.match(r'^\s*(?:rowspan|colspan|bgcolor|style|align|width)[^|]*\|', c) and not re.match(r"^\s*\d", c):
        c = c.split("|", 1)[1]
    return re.sub(r"\s+", " ", c.replace("'''", "").replace("''", "")).strip()


w = json.loads(open("data/cache/revisao/SAA/" + arq, encoding="utf-8").read())["parse"]["wikitext"]["*"]
jogos = []
data_ant = None
for bloco in re.split(r"\n\|-", w):
    cels = []
    for l in bloco.split("\n"):
        if l.startswith("|") and not l.startswith("|}") and not l.startswith("|+"):
            cels += [limpa(x) for x in l[1:].split("||")]
        elif l.startswith("!"):
            data_ant = None if "Jornada" in l or "Fecha" in l else data_ant
    for i in range(1, len(cels) - 1):
        m = re.fullmatch(r"(\d{1,2})\s*[-–:]\s*(\d{1,2})(?:\s*\(.*\))?", cels[i])
        if m and cels[i - 1] and cels[i + 1] and not re.search(r"\d", cels[i - 1] + cels[i + 1]):
            d = None
            for x in cels[i + 1:]:
                md = re.search(r"(\d{1,2}) de ([a-záéíóú]+)(?: de (\d{4}))?", x.lower())
                if md and md.group(2) in MES:
                    d = (int(md.group(3)) if md.group(3) else None, MES[md.group(2)], int(md.group(1)))
                    break
            if d:
                data_ant = d
            else:
                d = data_ant
            jogos.append((cels[i - 1], int(m.group(1)), int(m.group(2)), cels[i + 1], d))
            break

c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
banco = []
for tt in temp.split("|"):
    eid = c.execute("select edicao_id from edicao e join competicao co using(competicao_id) where co.slug=? and e.temporada=?", (slug, tt)).fetchone()[0]
    banco += c.execute("""select p.data, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, e.temporada || ' ' || f.nome
                         from partida p join fase f using(fase_id) join edicao e on e.edicao_id=p.edicao_id where p.edicao_id=?""", (eid,)).fetchall()
ids = {x for r in banco for x in (r[1], r[2])}
nomes = defaultdict(set)
for cid, n in c.execute("select clube_id, nome from clube"):
    if cid in ids:
        nomes[cid].add(chave(n))
for cid, n in c.execute("select clube_id, nome from clube_nome"):
    if cid in ids:
        nomes[cid].add(chave(n))
nome = dict(c.execute("select clube_id, nome from clube"))


def acha(n):
    k = chave(n)
    hit = [cid for cid, ks in nomes.items() if k in ks]
    if len(hit) == 1:
        return hit[0]
    hit = [cid for cid, ks in nomes.items() if any(k and (k in x or x in k) for x in ks if len(x) > 3)]
    return hit[0] if len(hit) == 1 else None


random.seed(42)
amostra = jogos if not nmax or len(jogos) <= nmax else random.sample(jogos, nmax)
res = defaultdict(int)
for a, ga, gb, b, d in amostra:
    ia, ib = acha(a), acha(b)
    if not ia or not ib:
        res["clube não casado"] += 1
        print(f"  ? {a} {ga}-{gb} {b} (clube não casado)")
        continue
    cand = [r for r in banco if {r[1], r[2]} == {ia, ib}]
    if not cand:
        res["jogo não está no banco"] += 1
        print(f"  FALTA {nome[ia]} {ga}-{gb} {nome[ib]} {d}")
        continue
    def dist(r):
        if not (d and r[0]):
            return 999
        return abs((int(r[0][5:7]) - d[1]) * 31 + int(r[0][8:10]) - d[2])
    def ordem(r):
        mesmo = r[1] == ia
        placar = (r[3], r[4]) == ((ga, gb) if mesmo else (gb, ga))
        return (dist(r) != 0, not mesmo, not placar, dist(r))
    cand.sort(key=ordem)
    r = cand[0]
    gm, gv = (r[3], r[4]) if r[1] == ia else (r[4], r[3])
    mando = r[1] == ia
    okp = (gm, gv) == (ga, gb)
    okd = d is None or (r[0] and dist(r) == 0)
    res["placar igual" if okp else "placar DIFERENTE"] += 1
    if d:
        res["data igual" if okd else "data diferente"] += 1
    if not mando:
        res["mando invertido"] += 1
    flag = ("" if okp else " <<PLACAR") + ("" if okd else " <<DATA") + ("" if mando else " <<MANDO")
    print(f"  es: {a} {ga}-{gb} {b} {d} | banco: {nome[r[1]]} {r[3]}-{r[4]} {nome[r[2]]} {r[0]} [{r[5]}]{flag}")
print("jogos na página:", len(jogos), "amostra:", len(amostra), dict(res))
