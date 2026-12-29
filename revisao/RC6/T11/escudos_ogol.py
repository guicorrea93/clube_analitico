"""RC6/T11: RC5-335. Para cada escudo novo (SAIDA/escudos_novos.tsv), a URL do ogol de onde veio (data/escudos/ogol_auto.json
ou espn_auto.json em 6691e064) e o nome que o ogol põe no arquivo ("..._logo_<nome>.png"); compara o nome do clube com esse
nome (palavras em comum, sem acento). 'SEM-NOME' quando o arquivo do ogol não traz nome (imgbank). Só leitura.
Uso: python -I -X utf8 revisao/RC6/T11/escudos_ogol.py SAIDA -> SAIDA/escudos_ogol.tsv"""
import json, subprocess, sys, os, re, unicodedata
S = sys.argv[1]
def J(p): return json.loads(subprocess.run(["git", "show", f"6691e064:{p}"], capture_output=True).stdout.decode("utf-8"))
og, es = J("data/escudos/ogol_auto.json"), J("data/escudos/espn_auto.json")
og0 = json.loads(subprocess.run(["git", "show", "5a862453:data/escudos/ogol_auto.json"], capture_output=True).stdout.decode("utf-8"))
norm = lambda t: re.sub(r"[^a-z0-9 ]", " ", unicodedata.normalize("NFKD", t.lower()).encode("ascii", "ignore").decode())
FRACAS = set("fc sc cf ac as cs club clube de da do du la le el the united city football futebol sport sports esporte us ca cd ad ec sd u fk sk the and e real atletico athletic association asc js aj ae ss jsc".split())
o = open(os.path.join(S, "escudos_ogol.tsv"), "w", encoding="utf-8"); n = {}
for l in open(os.path.join(S, "escudos_novos.tsv"), encoding="utf-8"):
    s, c, arq, h, cid, nf = l.rstrip("\n").split("\t")
    url = og.get(c) or es.get(c) or ""
    ogn = [x.split(":")[1] for x in nf.split("|") if x.startswith("ogol:")]
    m = re.search(r"_logo_(?:\d{14}_)?([^/]+?)\.(?:png|jpg|gif|jpeg|webp)$", url)
    nome_arq = m.group(1).replace("_", " ") if m else ""
    a = set(norm(c + " " + " ".join(ogn)).split()) - FRACAS; b = set(norm(nome_arq).split()) - FRACAS
    st = "SEM-URL" if not url else "SEM-NOME" if not nome_arq else "BATE" if a & b else "NAO-BATE"
    n[st] = n.get(st, 0) + 1
    o.write("\t".join([st, s, c, cid, "|".join(ogn), nome_arq, url, arq, "novo-no-json" if c not in og0 else "ja-no-json"]) + "\n")
print(n)
