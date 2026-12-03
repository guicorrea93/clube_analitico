"""Clubes das 4 ligas AFA no banco: país, presença em competições de outro país, nomes iguais ou quase iguais (sem acento,
sem hífen) a clubes de outros países, e nomes parecidos dentro da mesma liga (possível duplicado).
Uso: python -I revisao/AFA/clubes.py"""
import re, sqlite3, sys, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
MEUS = ("egy-1", "mar-1", "alg-1", "tun-1")
cols = [r[1] for r in c.execute("pragma table_info(clube)")]
print("colunas clube:", cols)
comp_de = defaultdict(set)
for cid, slug in c.execute("""select p.mandante_id, co.slug from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
                              union select p.visitante_id, co.slug from partida p join edicao e using(edicao_id) join competicao co using(competicao_id)
                              union select f.clube_id, co.slug from classificacao_final f join edicao e using(edicao_id) join competicao co using(competicao_id)"""):
    comp_de[cid].add(slug)
pais_col = "pais_id" if "pais_id" in cols else ("pais" if "pais" in cols else None)
cl = {r[0]: r[1:] for r in c.execute(f"select clube_id, nome, {pais_col} from clube")}
meus = [cid for cid, s in comp_de.items() if s & set(MEUS)]
print(len(meus), "clubes nas 4 ligas")
for cid in meus:
    outras = comp_de[cid] - set(MEUS)
    ligas = comp_de[cid] & set(MEUS)
    if outras or len(ligas) > 1:
        print("EM OUTRAS COMPETIÇÕES:", cl[cid], sorted(comp_de[cid]))


def n(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(al|el|de|du|la|club|fc|sc)\b", "", s)
    return re.sub(r"[^a-z]", "", s)


idx = defaultdict(list)
for cid, (nome, pais) in cl.items():
    idx[n(nome)].append(cid)
for cid in meus:
    for c2 in idx[n(cl[cid][0])]:
        if c2 != cid:
            print("NOME QUASE IGUAL:", cl[cid], "<->", cl[c2], sorted(comp_de[c2]))
# palavras-chave de homônimos conhecidos
for chave in ["ahly", "ahli", "hilal", "ittihad", "olympi", "constantin", "sfax", "nasr", "shabab", "masry", "merre", "wydad", "raja", "esperance", "etoile", "sahel", "africain", "kabyl", "oran"]:
    nomes = [(cl[x][0], cl[x][1], sorted(comp_de[x])[:2]) for x in cl if chave in n(cl[x][0])]
    if len({p for _, p, _ in nomes}) > 1:
        print(f"[{chave}]", nomes)
