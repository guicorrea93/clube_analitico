"""Campeão e vice do ven-1 (banco) x Wikipédia em espanhol ("Anexo:Historial de la Primera División de Venezuela",
seções "Era amateur" e "Era profesional"). Imprime lado a lado; as diferenças são marcadas com '<<'.
Uso: python -I revisao/SAA/campeoes_ven.py"""
import json, re, sqlite3, unicodedata, sys
sys.path.insert(0, "revisao/SAA")
from campeoes_es import limpa, chave

w = json.loads(open("data/cache/revisao/SAA/es_anexo_hist_venezuela.json", encoding="utf-8").read())["parse"]["wikitext"]["*"]
seg = w[w.find("==== Era amateur"):w.find("==== Total de títulos")]
linhas = []
for bloco in seg.split("\n|-")[1:]:
    cels = [limpa(x) for x in re.split(r"\n\s*[|!]", "\n" + bloco) if x.strip()]
    cels = [x for x in cels if x]
    if not cels:
        continue
    m = re.search(r"(\d{4}(?:[-/]\d{2,4})?)", cels[0])
    if m and len(cels) >= 3:
        rest = [x for x in cels[1:] if not re.fullmatch(r"\d+\.?º?|\d+\.\S*", x)]
        linhas.append((m.group(1), rest[0] if rest else "", rest[1] if len(rest) > 1 else ""))

ALIAS = {"lasamericas": "americadecaracas", "loyolasc": "loyola", "unionsc": "unionsc", "universidad": "universidadcentral",
         "espanol": "deportivoespanoldecaracas", "deportivoespanol": "deportivoespanoldecaracas", "portugues": "deportivoportugues",
         "galicia": "deportivogalicia", "italia": "deportivoitalia", "portuguesa": "portuguesafc", "tachira": "deportivotachira",
         "uniondeportivacanarias": "uniondeportivacanarias", "maritimo": "csmaritimo", "caracas": "caracasfc", "minerven": "minerven",
         "estudiantes": "estudiantesdemerida", "ula": "universidaddelosandes", "mineros": "minerosdeguayana", "zamora": "zamorafc",
         "lara": "deportivolara", "monagas": "monagassc", "laguaira": "deportivolaguaira", "metropolitanos": "metropolitanos",
         "valencia": "valenciafc", "atleticozulia": "atleticozulia", "uamaracaibo": "unionatleticomaracaibo"}
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
eds = c.execute("""select e.temporada, e.campeao_id, e.vice_id from edicao e join competicao co using(competicao_id)
                   where co.slug='ven-1' order by e.ano_inicio, e.edicao_id""").fetchall()
banco = {t: (nome.get(a, "—"), nome.get(b, "—")) for t, a, b in eds}


def norm_temp(t):
    t = t.replace("-", "/")
    if "/" in t:
        a, b = t.split("/")
        return f"{a}/{b[-2:]}"
    return t


def igual(a, b):
    ka, kb = chave(a), chave(b)
    ka = ALIAS.get(ka, ka)
    return ka == kb or ka in kb or kb in ka


vistos = set()
for t, ca, vi in linhas:
    tt = norm_temp(t)
    b = banco.get(tt)
    if not b:
        print(f"{t:9} es: {ca} / {vi}   | banco: (sem edição)")
        continue
    vistos.add(tt)
    m1 = "" if igual(ca, b[0]) else " <<CAMPEÃO"
    m2 = "" if igual(vi, b[1]) else " <<VICE"
    print(f"{t:9} es: {ca} / {vi}   | banco: {b[0]} / {b[1]}{m1}{m2}")
for t in banco:
    if t not in vistos:
        print("só no banco:", t, banco[t])
