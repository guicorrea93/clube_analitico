"""Rebaixados e promovidos da ficha das páginas da Wikipédia es de cada temporada (campos 'descendidos'/'ascendidos', que a
coleta não usou: ela leu só campeão, vice e goleador) contra o pacote chi-2 (situacao 'rebaixado') e contra o vizinho
(sobe_desce.py). Páginas do cache da coleta: data/coleta/chi-2/wikipedia/es_<ano>.txt.
Uso (na raiz): python -I revisao/CHI2/descensos_es.py > revisao/CHI2/descensos_es_saida.txt"""
import csv, glob, re, sys, unicodedata
sys.path.insert(0, "coleta/chi-2")
sys.stdout.reconfigure(encoding="utf-8")
from clubes_chi2 import clube  # noqa: E402  (só leitura: o mesmo nome do pacote)
def k(s): return re.sub(r"[^a-z]", "", "".join(ch for ch in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(ch) != "Mn"))
P = "data/coleta/chi-2/pacote/"
ed = {r["temporada"]: r for r in csv.DictReader(open(P + "edicoes.csv", encoding="utf-8"))}
reb = {}
for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")):
    if r["situacao"] == "rebaixado": reb.setdefault(r["temporada"], set()).add(r["clube"])
cl = {}
for r in csv.DictReader(open(P + "classificacao_final.csv", encoding="utf-8")): cl.setdefault(r["temporada"], set()).add(r["clube"])
def campo(t, nome):
    m = re.search(r"\|\s*" + nome + r"\s*=(.*?)(?=\n\s*\||\n\}\})", t, re.I | re.S)
    if not m: return None
    v = re.sub(r"\[\[Archivo:[^\]]*\]\]", "", m.group(1))
    v = re.sub(r"<ref.*?(</ref>|/>)", "", v, flags=re.S)
    nomes = re.findall(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", v)
    if not nomes:
        nomes = [x.strip() for x in re.split(r"<br\s*/?>|,", re.sub(r"'''?", "", v)) if x.strip()]
    return [n.strip() for n in nomes if n.strip() and not n.strip().startswith("{{")]
MAP = {"t": "2013 Transición", "a": "1997 Apertura", "c": "1997 Clausura"}
for f in sorted(glob.glob("data/coleta/chi-2/wikipedia/es_*.txt")):
    base = f.split("es_")[1][:-4]
    if base == "principal": continue
    if base.endswith("-T"): temp = base[:4] + " Transición"
    elif base.endswith("-A"): temp = "1997 Apertura"
    elif base.endswith("-C"): temp = "1997 Clausura"
    elif "-" in base: temp = base.replace("-", "/")
    else: temp = base
    if temp not in ed: print("?", base); continue
    t = open(f, encoding="utf-8").read()
    ano = int(ed[temp]["ano_inicio"])
    des = campo(t, "descendidos")
    asc = campo(t, "ascendidos")
    if des is None and asc is None: print(f"{temp}: ficha sem ascendidos/descendidos"); continue
    desn = {clube(x, ano) or x for x in (des or [])}
    pac = reb.get(temp, set())
    fora = {x for x in desn if x not in cl.get(temp, set())}
    linha = f"{temp}: es desc {sorted(desn)} | pacote reb {sorted(pac)}"
    if desn != pac: linha += "  <== " + (f"falta {sorted(desn - pac)}" if desn - pac else "") + (f" sobra {sorted(pac - desn)}" if pac - desn else "") + (f" (fora da classificação: {sorted(fora)})" if fora else "")
    print(linha)
    print(f"      es asc {[clube(x, ano) or x for x in (asc or [])]}")
