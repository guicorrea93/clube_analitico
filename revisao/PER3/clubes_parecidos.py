"""Revisão PER3/PER2: pares de clubes com nome parecido entre os pacotes per-1, per-2 e per-3 (possível clube partido em
dois) e clubes do pacote cujo nome já existe no banco ligado a OUTRO país (homônimo que o painel juntaria pelo nome).
Uso (na raiz): python -I revisao/PER3/clubes_parecidos.py"""
import csv, re, sqlite3, sys, unicodedata
from difflib import SequenceMatcher
sys.stdout.reconfigure(encoding="utf-8")
PAL = r"\b(club|cd|fc|fbc|sc|sport|sporting|deportivo|dep|atletico|asociacion|ad|de|la|el|los|las|del|union|social|cultural|juventud|reservas|y)\b"


def ch(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return " ".join(re.sub(PAL + r"|[^a-z ]", " ", s).split())


cl = {}
for s in ("per-1", "per-2", "per-3"):
    for r in csv.DictReader(open(f"data/coleta/{s}/pacote/clubes.csv", encoding="utf-8")):
        cl.setdefault(r["clube"], set()).add(s)
nomes = sorted(cl)
print("== pares parecidos (pelo menos um na per-3 ou per-2)")
for i, a in enumerate(nomes):
    for b in nomes[i + 1:]:
        if not ({"per-3", "per-2"} & (cl[a] | cl[b])): continue
        ka, kb = ch(a), ch(b)
        if not ka or not kb: continue
        r = SequenceMatcher(None, ka, kb).ratio()
        if r >= 0.8 or (len(ka) > 3 and (ka in kb.split() or kb in ka.split())) or ka == kb:
            print(f"   {a} [{','.join(sorted(cl[a]))}]  ~  {b} [{','.join(sorted(cl[b]))}]  ({r:.2f})")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
pais = dict(db.execute("select clube_id, (select codigo from pais p where p.pais_id=c.pais_id) from clube c")) if any(
    r[1] == "codigo" for r in db.execute("pragma table_info(pais)")) else {}
print("== nomes do pacote que já existem no banco em outro país")
colp = [r[1] for r in db.execute("pragma table_info(pais)")]
cod = "codigo" if "codigo" in colp else colp[1]
for n in nomes:
    for cid, p in db.execute(f"select c.clube_id, p.{cod} from clube c join pais p using(pais_id) where c.nome=?", (n,)):
        if p not in ("PER", "Peru", "Perú"):
            print(f"   {n} [{','.join(sorted(cl[n]))}] -> banco clube {cid} país {p}")
