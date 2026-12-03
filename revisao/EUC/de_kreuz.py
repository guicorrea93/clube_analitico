"""gdr-1: Kreuztabelle da Wikipédia alemã (temporada) x jogos do banco. Linha i = clube na posição i da tabela da página,
casado com o clube na posição i da classificação do banco (o nome impresso permite conferir).
Uso: python -I -X utf8 revisao/EUC/de_kreuz.py 1990/91"""
import json, re, sys, sqlite3, urllib.parse
sys.path.insert(0, "revisao/EUC")
from baixar import get

temp = sys.argv[1]
slug = sys.argv[2] if len(sys.argv) > 2 else "gdr-1"
pag = sys.argv[3] if len(sys.argv) > 3 else "DDR-Fußball-Oberliga_" + temp
w = json.loads(get("https://de.wikipedia.org/w/api.php?action=parse&page=" + urllib.parse.quote(pag) +
                   "&prop=wikitext&format=json&formatversion=2"))["parse"]["wikitext"]
k = w[w.find("Kreuztabelle"):]
k = k[:k.find("\n|}")]
linhas = []
cont = 0
for bl in k.replace("{{0}}", "").split("|-")[1:]:
    m = re.search(r"^\s*\|\s*(\d+)\.\s*\|\|", bl)
    if not m and re.search(r"^\s*\|\s*style=\"text-align: ?left;?\"\s*\|\s*\[\[", bl):
        cont += 1
        m = type("M", (), {"group": lambda self, i, c=cont: str(c)})()
    if not m:
        continue
    art = re.findall(r"\[\[([^\]|]+)", bl)[0]
    corpo = bl[bl.find("]]") + 2:]
    partes = [x.strip() for x in re.split(r"\|\||\n\|", corpo)][1:]
    vals = []
    for x in partes:
        mm = re.search(r"(\d+)\s*:\s*(\d+)", x)
        if mm:
            vals.append((int(mm.group(1)), int(mm.group(2))))
        else:
            vals.append(None)
    linhas.append((int(m.group(1)), art, vals))
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
eid = c.execute("select edicao_id from edicao e join competicao co using(competicao_id) where co.slug=? and e.temporada=?",
                (slug, temp)).fetchone()[0]
pos = {p: cl for p, cl in c.execute("select posicao, clube_id from classificacao_final where edicao_id=?", (eid,))}
jogos = {}
for m_, v_, gm, gv in c.execute("select mandante_id, visitante_id, gols_mandante, gols_visitante from partida where edicao_id=?", (eid,)):
    jogos.setdefault((m_, v_), []).append((gm, gv))
import difflib, unicodedata
def norm(x):
    x = unicodedata.normalize("NFKD", x).encode("ascii", "ignore").decode().lower()
    for a, b in (("prag", "praga"), ("pilsen", "plzen"), ("brunn", "brno"), ("viktoria plzen", "viktoria plzen")):
        x = x.replace(a, b)
    return x
# tenta casar cada linha ao clube do banco pelo nome; se o casamento por nome for claro e diferente da posição, usa o nome
nomes_ed = {cl: norm(nome[cl]) for cl in pos.values()}
for i, (r, art, vals) in enumerate(linhas):
    cand = max(nomes_ed, key=lambda cl: difflib.SequenceMatcher(None, norm(art), nomes_ed[cl]).ratio())
    sc = difflib.SequenceMatcher(None, norm(art), nomes_ed[cand]).ratio()
    scp = difflib.SequenceMatcher(None, norm(art), nomes_ed.get(pos.get(r), "")).ratio() if pos.get(r) else 0
    if "sem-nome" not in sys.argv and sc >= 0.75 and cand != pos.get(r) and sc > scp + 0.25:
        print(f"  (linha {r} casada pelo nome: {art} -> {nome[cand]}, em vez de {nome[pos[r]]})")
        linhas[i] = (r, art, vals, cand)
    else:
        linhas[i] = (r, art, vals, pos.get(r))
rowclub = {r: cl for r, art, vals, cl in linhas}
ok = dif = 0
for r, art, vals, clr in linhas:
    print(f"  linha {r}: {art} = {nome[clr]} ({len(vals)} células)")
    for j, v in enumerate(vals, 1):
        if v is None or j == r or j not in rowclub:
            continue
        b = jogos.get((clr, rowclub[j]), [])
        if v in b:
            ok += 1
        else:
            dif += 1
            print("   DIF", nome[clr], "x", nome[rowclub[j]], "de", v, "banco", b)
print(temp, "Kreuztabelle de: ok", ok, "dif", dif)
