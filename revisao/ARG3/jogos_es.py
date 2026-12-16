"""Revisão ARG3: jogos da fase de liga das páginas de temporada da Wikipédia es (seção "Resultados", tabelas "Fecha N";
fonte que a coleta não usou fora de 2012/13 e 2026) x partidas.csv do pacote arg-3: placar e data, casando por
temporada + mandante + visitante. Uso (na raiz): python -I revisao/ARG3/jogos_es.py > revisao/ARG3/jogos_es_saida.txt"""
import csv, glob, json, re, sys, unicodedata
from collections import defaultdict, Counter
sys.stdout.reconfigure(encoding="utf-8")
C = "data/cache/revisao/ARG3/"
P = "data/coleta/arg-3/pacote/"
MES = {m: i for i, m in enumerate(["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
                                   "octubre", "noviembre", "diciembre"], 1)}
MES["setiembre"] = 9


def sa(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


ALIAS = {"sp italiano": "Deportivo Italiano", "sportivo italiano": "Deportivo Italiano", "italiano": "Deportivo Italiano",
         "dep moron": "Deportivo Morón", "moron": "Deportivo Morón", "b central": "Barracas Central",
         "acasuso": "Sportivo Acassuso", "acassuso": "Sportivo Acassuso", "d de belgrano": "Defensores de Belgrano",
         "def de belgrano": "Defensores de Belgrano", "defensores de belgrano": "Defensores de Belgrano",
         "v san carlos": "Villa San Carlos", "dep espanol": "Deportivo Español", "espanol": "Deportivo Español",
         "dep armenio": "Deportivo Armenio", "armenio": "Deportivo Armenio", "brown a": "Brown de Adrogué",
         "brown": "Brown de Adrogué", "brown de adrogue": "Brown de Adrogué", "estudiantes": "Estudiantes de Buenos Aires",
         "estudiantes ba": "Estudiantes de Buenos Aires", "talleres": "Talleres de Remedios de Escalada",
         "talleres rde": "Talleres de Remedios de Escalada", "talleres re": "Talleres de Remedios de Escalada",
         "dock sud": "Sportivo Dock Sud", "argentino q": "Argentino de Quilmes", "arg de quilmes": "Argentino de Quilmes",
         "argentino de quilmes": "Argentino de Quilmes", "argentino de merlo": "Argentino de Merlo",
         "argentino m": "Argentino de Merlo", "dep merlo": "Deportivo Merlo", "merlo": "Deportivo Merlo",
         "laferrere": "Deportivo Laferrere", "dep laferrere": "Deportivo Laferrere", "j j urquiza": "Justo José de Urquiza",
         "jj urquiza": "Justo José de Urquiza", "j j de urquiza": "Justo José de Urquiza", "liniers": "Social y Deportivo Liniers",
         "san martin b": "Social y Deportivo San Martín", "san martin": "Social y Deportivo San Martín",
         "san martin burzaco": "Social y Deportivo San Martín", "midland": "Ferrocarril Midland", "fenix": "Fénix (Argentina)",
         "sacachispas": "Sacachispas (Argentina)", "comunicaciones": "Comunicaciones (Argentina)", "san miguel": "San Miguel (Argentina)",
         "camioneros": "Camioneros", "dep riestra": "Deportivo Riestra", "riestra": "Deportivo Riestra",
         "t suarez": "Tristán Suárez", "tristan suarez": "Tristán Suárez", "a brown": "Almirante Brown",
         "alte brown": "Almirante Brown", "alm brown": "Almirante Brown", "almirante brown": "Almirante Brown",
         "n chicago": "Nueva Chicago", "def unidos": "Defensores Unidos", "d unidos": "Defensores Unidos",
         "cadu": "Defensores Unidos", "uai urquiza": "UAI Urquiza", "gral lamadrid": "General Lamadrid",
         "lamadrid": "General Lamadrid", "v dalmine": "Villa Dálmine", "san telmo": "San Telmo", "real pilar": "Real Pilar",
         "douglas haig": "Douglas Haig", "canuelas": "Cañuelas", "arsenal": "Arsenal de Sarandí", "excursionistas": "Excursionistas",
         "platense": "Platense", "atlanta": "Atlanta", "colegiales": "Colegiales", "flandria": "Flandria", "los andes": "Los Andes",
         "temperley": "Temperley", "sarmiento": "Sarmiento", "almagro": "Almagro", "all boys": "All Boys",
         "chacarita": "Chacarita Juniors", "chacarita juniors": "Chacarita Juniors", "ituzaingo": "Ituzaingó",
         "villa dalmine": "Villa Dálmine", "villa san carlos": "Villa San Carlos", "barracas central": "Barracas Central",
         "deportivo moron": "Deportivo Morón", "deportivo armenio": "Deportivo Armenio", "deportivo espanol": "Deportivo Español",
         "deportivo merlo": "Deportivo Merlo", "deportivo laferrere": "Deportivo Laferrere", "deportivo riestra": "Deportivo Riestra",
         "nueva chicago": "Nueva Chicago", "defensores unidos": "Defensores Unidos", "general lamadrid": "General Lamadrid",
         "ferrocarril midland": "Ferrocarril Midland", "sp dock sud": "Sportivo Dock Sud", "argentino": "Argentino de Quilmes",
         "estudiantes bs as": "Estudiantes de Buenos Aires", "social espanol": "Deportivo Español", "cs italiano": "Deportivo Italiano",
         "s italiano": "Deportivo Italiano", "sportivo dock sud": "Sportivo Dock Sud", "def belgrano": "Defensores de Belgrano"}


def nome(c):
    c = re.sub(r"<ref.*?(/>|</ref>)", "", c, flags=re.S)
    c = re.sub(r"(bgcolor|style|align|rowspan|colspan)\s*=\s*\"?[^|\"]*\"?\s*\|", "", c)
    c = re.sub(r"\[\[[^\]|]+\|([^\]]+)\]\]", r"\1", c)
    c = re.sub(r"\[\[([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    c = re.sub(r"\{\{[^}]*\}\}", "", c)
    return c.strip()


def jogos_es(w, ano_ini, ano_fim):
    out = []
    for tb in re.split(r"\n\{\|", w):
        cab = re.search(r"Fecha\s+(\d+)", tb[:400])
        if not cab:
            continue
        corpo = tb.split("\n|}")[0]
        data_atual = None
        for row in re.split(r"\n\|-[^\n]*", corpo)[1:]:
            cel = []
            for ln in row.split("\n"):
                if ln.startswith("|") and not ln.startswith("|}"):
                    cel += [x for x in ln[1:].split("||")]
            cel = [nome(x) for x in cel]
            if len(cel) < 3:
                continue
            m = re.match(r"^(\d+)\s*[-–:]\s*(\d+)", cel[1])
            if not m:
                continue
            for x in cel[3:]:
                d = re.match(r"(\d{1,2}) de (\w+)(?: de (\d{4}))?", x)
                if d and d.group(2).lower() in MES and x.strip() != "20 de Octubre":
                    mes = MES[d.group(2).lower()]
                    ano = int(d.group(3)) if d.group(3) else (ano_ini if (ano_ini == ano_fim or mes >= 7) else ano_fim)
                    data_atual = f"{ano}-{mes:02d}-{int(d.group(1)):02d}"
            out.append((int(cab.group(1)), cel[0], int(m.group(1)), int(m.group(2)), cel[2], data_atual))
    return out


js = defaultdict(list)
for j in csv.DictReader(open(P + "partidas.csv", encoding="utf-8")):
    js[j["temporada"]].append(j)
ed = {r["temporada"]: r for r in csv.DictReader(open(P + "edicoes.csv", encoding="utf-8"))}
res = Counter()
dec = defaultdict(Counter)
semcasar = Counter()
for f in sorted(glob.glob(C + "es_temp_*.json")):
    k = f.split("es_temp_")[1][:-5]
    t = k.replace("-", "/") if "-" in k else k
    tp = {"2014": ["2014 Grupo A", "2014 Grupo B"], "2020": ["2019/20"]}.get(t, [t])
    if not all(x in ed for x in tp):
        continue
    a0, a1 = int(ed[tp[0]]["ano_inicio"]), int(ed[tp[0]]["ano_fim"])
    if t == "2020":
        a0 = a1 = 2020
    w = json.load(open(f, encoding="utf-8"))["parse"]["wikitext"]["*"]
    lista = jogos_es(w, a0, a1)
    if not lista:
        continue
    pk = defaultdict(list)
    for x in tp:
        for j in js[x]:
            pk[(j["mandante"], j["visitante"])].append(j)
    for fecha, l, gl, gv, v, d in lista:
        L, V = ALIAS.get(sa(l)), ALIAS.get(sa(v))
        if not L or not V:
            semcasar[(t, l if not L else v)] += 1
            continue
        cand = pk.get((L, V), [])
        if not cand:
            res["sem jogo no pacote"] += 1
            print(f"{t}\tSEM JOGO NO PACOTE\tFecha {fecha}\t{d}\t{L} {gl}-{gv} {V}")
            continue
        # o jogo do pacote com a data mais próxima (liga: um por mando; com o reducido, pode haver mais de um)
        j = min(cand, key=lambda j: abs((int(j["data"][:4]) * 400 + int(j["data"][5:7]) * 32 + int(j["data"][8:])) -
                                         (int(d[:4]) * 400 + int(d[5:7]) * 32 + int(d[8:]))) if j["data"] and d else 0)
        dec[t[:3] + "0s"]["casados"] += 1
        res["casados"] += 1
        pl = (j["gols_mandante"], j["gols_visitante"]) == (str(gl), str(gv))
        if pl:
            dec[t[:3] + "0s"]["placar igual"] += 1
        else:
            print(f"{t}\tPLACAR\tFecha {fecha}\tes {d} {L} {gl}-{gv} {V}\tpacote {j['id']} {j['data']} {j['gols_mandante']}-{j['gols_visitante']} [{j['resultado_especial']}] {j['observacao'][:80]}")
        if d and j["data"]:
            if d == j["data"]:
                dec[t[:3] + "0s"]["data igual"] += 1
            else:
                dd = abs((int(d[:4]) - int(j["data"][:4])) * 365 + (int(d[5:7]) - int(j["data"][5:7])) * 30 + int(d[8:]) - int(j["data"][8:]))
                dec[t[:3] + "0s"]["data a 1 dia" if dd <= 1 else "data diferente"] += 1
                if dd > 1:
                    print(f"{t}\tDATA\tFecha {fecha}\tes {d} {L} {gl}-{gv} {V}\tpacote {j['id']} {j['data']} {j['gols_mandante']}-{j['gols_visitante']}")
print("resumo:", dict(res), file=sys.stderr)
for k, v in sorted(dec.items()):
    print(k, dict(v), file=sys.stderr)
print("sem casar:", semcasar.most_common(30), file=sys.stderr)
