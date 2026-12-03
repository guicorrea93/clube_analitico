"""gdr-1: campeão, vice, 3º e 4º da Wikipédia alemã (Liste der deutschen Fußballmeister, 'Oberliga-Meister (DDR)'
e 'Ostzonen-Meisterschaften') x banco. Compara pelo alvo do link (artigo do clube)."""
import re, sqlite3
w = open("revisao/EUC/de_meister.txt", encoding="utf-8").read()
def alvos(s):
    return [l for l in re.findall(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", s) if not l.startswith("Datei")]
rows = []
for sec, fim in (("=== Ostzonen-Meisterschaften", "=== Meister der Ehrenliga"), ("=== Oberliga-Meister (DDR)", "=== Bundesliga (Bundesrepublik")):
    bloco = w[w.find(sec): w.find(fim)]
    for r in bloco.split("|-")[1:]:
        ls = alvos(r)
        if len(ls) >= 3 and ("Oberliga" in ls[0] or "Ostzonen" in ls[0]):
            m = re.search(r"\|(\d{4}(?:/\d\d)?)\]\]", r)
            if not m:
                print("?", r[:120].replace(chr(10), " ")); continue
            t = m.group(1)
            rows.append((t, ls[1:5]))
ART = {"FSV Zwickau": "FSV Zwickau", "SG Planitz": "FSV Zwickau(SG Planitz)", "SG Dresden-Friedrichstadt": "SG Friedrichstadt", "SV Dessau 05": "Motor Dessau",
       "FC Rot-Weiß Erfurt": "Rot-Weiß Erfurt", "BSG Chemie Leipzig (1950)": "Chemie Leipzig", "Dynamo Dresden": "Dynamo Dresden",
       "Turbine Halle": "Hallescher FC", "Hallescher FC": "Hallescher FC", "SC Einheit Dresden (Fußball)": "Einheit Dresden", "FC Erzgebirge Aue": "Erzgebirge Aue",
       "SC Wismut Karl-Marx-Stadt": "Erzgebirge Aue", "BFC Dynamo": "BFC Dynamo", "1. FC Frankfurt": "Vorwärts Frankfurt/Oder", "FC Carl Zeiss Jena": "Carl Zeiss Jena",
       "F.C. Hansa Rostock": "Hansa Rostock", "1. FC Lokomotive Leipzig": "VfB Leipzig", "SC Rotation Leipzig": "Rotation Leipzig", "1. FC Magdeburg": "1. FC Magdeburg",
       "Chemnitzer FC": "Chemnitzer FC", "FC Energie Cottbus": "Energie Cottbus", "1. FC Union Berlin": "Union Berlin", "FSV Lokomotive Dresden": "?"}
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
b = {}
for t, eid in c.execute("select e.temporada, e.edicao_id from edicao e join competicao co using(competicao_id) where co.slug='gdr-1'"):
    b[t] = [nome[x] for p, x in c.execute("select posicao, clube_id from classificacao_final where edicao_id=? order by posicao", (eid,))][:4]
mp = {"1947/48": "1948", "1948/49": "1949"}
ok = 0
for t, ls in rows:
    tt = mp.get(t, t)
    s = [ART.get(x, x) for x in ls]
    bb = b.get(tt)
    n = len(s)
    if bb and bb[:n] == s: ok += 1
    else: print("DIF", tt, "de:", s, "| banco:", bb[:n] if bb else None)
print("linhas", len(rows), "ok", ok)
