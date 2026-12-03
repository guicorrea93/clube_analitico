"""pol-1: 1º, 2º e 3º da Wikipédia polonesa (Mistrzostwa Polski w piłce nożnej mężczyzn, 'Mistrzowie i pozostali medaliści') x banco."""
import re, sqlite3
w = open("revisao/EUC/pl_mp.txt", encoding="utf-8").read()
i = w.find("== Mistrzowie i pozostali"); j = w.find("== Statystyka")
def alvo(s):
    return [m for m in re.findall(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", s)]
rows = []
for l in w[i:j].split("\n"):
    if not l.startswith("{{Rozgrywki statystyki |1 |"): continue
    l = re.sub(r"<ref[^>]*?/>|<ref[^>]*>.*?</ref>|\{\{u\|[^}]*\}\}", "", l)
    p = [x.strip() for x in l[2:-2].split("|")]
    # reagrupa campos com links [[a|b]] partidos pelo split
    txt = l[len("{{Rozgrywki statystyki |1 |"):-2]
    campos, buf, prof = [], "", 0
    for ch in txt:
        if ch == "[" : prof += 1
        if ch == "]" : prof -= 1
        if ch == "{" : prof += 1
        if ch == "}" : prof -= 1
        if ch == "|" and prof == 0: campos.append(buf.strip()); buf = ""
        else: buf += ch
    campos.append(buf.strip())
    temp = re.sub(r"\[\[[^\]|]*\|([^\]]+)\]\]", r"\1", campos[0])
    if len(campos) < 8 or not alvo(campos[5] if len(campos) > 5 else ""): continue
    rows.append((temp, alvo(campos[5]), alvo(campos[6]), alvo(campos[7])))
MAP = {"Cracovia (piłka nożna)": "Cracovia", "Polonia Warszawa (piłka nożna)": "Polonia Varsóvia", "Warta Poznań (piłka nożna)": "Warta Poznań",
       "Pogoń Lwów (piłka nożna)": "Pogoń Lwów", "ŁKS Łódź (piłka nożna)": "ŁKS Łódź", "Wisła Kraków (piłka nożna)": "Wisła Cracóvia",
       "Legia Warszawa (piłka nożna)": "Legia Varsóvia", "Garbarnia Kraków": "Garbarnia Cracóvia", "Ruch Chorzów": "Ruch Chorzów",
       "Lech Poznań": "Lech Poznań", "Górnik Zabrze": "Górnik Zabrze", "Polonia Bytom (piłka nożna)": "Polonia Bytom",
       "Widzew Łódź": "Widzew Łódź", "Zagłębie Sosnowiec": "Zagłębie Sosnowiec", "Stal Mielec": "Stal Mielec",
       "Śląsk Wrocław (piłka nożna)": "Śląsk Wrocław", "Zagłębie Lubin (piłka nożna)": "Zagłębie Lubin", "GKS Katowice": "GKS Katowice",
       "Pogoń Szczecin": "Pogoń Szczecin", "Szombierki Bytom": "Szombierki Bytom", "Jagiellonia Białystok": "Jagiellonia Białystok",
       "Piast Gliwice": "Piast Gliwice", "Raków Częstochowa": "Raków Częstochowa", "Amica Wronki": "Amica Wronki",
       "Wisła Płock": "Wisła Płock", "Korona Kielce": "Korona Kielce", "Dyskobolia Grodzisk Wielkopolski": "Dyskobolia"}
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
b = {}
for t, eid, ca, vi in c.execute("select e.temporada, e.edicao_id, e.campeao_id, e.vice_id from edicao e join competicao co using(competicao_id) where co.slug='pol-1'"):
    cf = c.execute("select posicao, clube_id from classificacao_final where edicao_id=? order by posicao", (eid,)).fetchall()
    b[t] = (nome.get(ca), nome.get(vi), [nome[x] for p, x in cf if p == 3], [nome[x] for p, x in cf[:4]])
ok = 0; vistos = set()
for t, ca, vi, te in rows:
    tt = t.replace("/19", "/").replace("/20", "/") if "/" in t else t
    if tt not in b: print("SEM NO BANCO:", t); continue
    vistos.add(tt)
    s = (MAP.get(ca[0], ca[0]), MAP.get(vi[0], vi[0]) if vi else None, sorted(MAP.get(x, x) for x in te))
    bb = b[tt]
    if (bb[0], bb[1], sorted(bb[2])) == s: ok += 1
    else: print("DIF", tt, "pl:", s, "| banco C/V/3:", bb[0], "/", bb[1], "/", bb[2], "| top4:", bb[3])
print("linhas pl", len(rows), "ok", ok, "| no banco e não na pl:", sorted(set(b) - vistos))
