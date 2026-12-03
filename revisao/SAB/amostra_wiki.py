"""Revisão SAB: amostra de placares e datas do pacote contra as tabelas de "Resultados" de uma página da Wikipédia em espanhol.

Uso: python -I revisao/SAB/amostra_wiki.py <slug> <temporada do pacote> <arquivo .txt (wikitext) ou JSON da API> [max]
Lê as linhas de tabela "Local | Resultado | Visitante | ... | Fecha" (com rowspan da data), casa cada jogo com o pacote
(mesmo par mandante x visitante na edição; os nomes pelo nomes_fonte do clubes.csv ou por semelhança) e compara placar e data.
Imprime um resumo e as divergências.
"""
import csv, difflib, json, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")

slug, temp, arq = sys.argv[1], sys.argv[2], sys.argv[3]
maxi = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 6
MESES = {m: i + 1 for i, m in enumerate("enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split())}
MESES["setiembre"] = 9


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", lambda m: " " + m.group(0)[1:-1] + " ", s)
    w = [x for x in re.findall(r"[a-z0-9]+", s) if x not in {"club", "f", "c", "fc", "s", "sc", "cd", "ca", "a", "de", "del", "la", "el"}]
    return " ".join(w)


texto = open(arq, encoding="utf-8").read()
if texto.lstrip().startswith('{"'):
    texto = json.loads(texto)["parse"]["wikitext"]["*"]
texto = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", texto, flags=re.S)
texto = re.sub(r"\[\[(?:[^]|]*\|)?([^]]*)\]\]", r"\1", texto)
texto = re.sub(r"<br\s*/?>", " ", texto)
texto = re.sub(r"\{\{[^{}]*\}\}", "", texto)


def limpa(c):
    c = c.strip()
    if "|" in c and not re.match(r"^\d", c):
        partes = c.split("|")
        if re.search(r"(bgcolor|rowspan|colspan|style|align|class)\s*=", partes[0]):
            c = "|".join(partes[1:])
    c = c.replace("'''", "").replace("''", "").strip()
    return c


jogos_wiki, rows, cur = [], [], []
for l in texto.split("\n"):
    s = l.strip()
    if s.startswith("|-") or s.startswith("{|") or s.startswith("|}") or s.startswith("!"):
        if cur:
            rows.append(cur)
        cur = []
        if s.startswith("!"):
            rows.append(["__HEAD__", s])
        continue
    if s.startswith("|"):
        for c in re.split(r"\|\|", s[1:]):
            raw = c
            rs = re.search(r"rowspan\s*=\s*\"?(\d+)", raw)
            cur.append((limpa(raw), int(rs.group(1)) if rs else 1))
if cur:
    rows.append(cur)
data_viva, resto = None, 0
for r in rows:
    if r and r[0] == "__HEAD__":
        data_viva, resto = None, 0
        continue
    cels = [c for c, _ in r]
    idx = next((i for i, c in enumerate(cels) if re.fullmatch(r"\d+\s*[-:–]\s*\d+(\s*\(.*\))?", c)), None)
    if idx is None or idx == 0 or idx + 1 >= len(cels):
        continue
    gm, gv = map(int, re.findall(r"\d+", cels[idx])[:2])
    m, v = cels[idx - 1], cels[idx + 1]
    data = None
    for c, rs in r[idx + 2:]:
        mm = re.search(r"(\d{1,2})\s+de\s+([a-zá-ú]+)", c.lower())
        if mm and mm.group(2) in MESES:
            data = (MESES[mm.group(2)], int(mm.group(1)))
            data_viva, resto = data, rs - 1
            break
    else:
        if resto > 0:
            data, resto = data_viva, resto - 1
    jogos_wiki.append((m, v, gm, gv, data))

clubes = {}
for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/clubes.csv", encoding="utf-8")):
    clubes[r["clube"]] = r
pac = [r for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")) if r["temporada"] == temp]
nomes_ed = {r["mandante"] for r in pac} | {r["visitante"] for r in pac}
alias = {}
for c in nomes_ed:
    alias[norm(c)] = c
    for x in clubes[c]["nomes_fonte"].split("|"):
        p = x.split(":")
        if len(p) >= 2:
            alias.setdefault(norm(p[1]), c)


def acha(n):
    k = norm(n)
    if k in alias:
        return alias[k]
    best = difflib.get_close_matches(k, list(alias), n=1, cutoff=0.6)
    return alias[best[0]] if best else None


ok = dif_placar = dif_data = sem_par = invertido = 0
saida = []
for m, v, gm, gv, data in jogos_wiki[:maxi]:
    cm, cv = acha(m), acha(v)
    if not cm or not cv:
        sem_par += 1
        saida.append(f"  SEM CLUBE: {m} x {v} {gm}-{gv}")
        continue
    cands = [r for r in pac if r["mandante"] == cm and r["visitante"] == cv]
    if not cands:
        inv = [r for r in pac if r["mandante"] == cv and r["visitante"] == cm]
        if inv:
            invertido += 1
            saida.append(f"  MANDO? wiki {cm} {gm}-{gv} {cv} {data} | pacote só {cv} x {cm}: " + "; ".join(f"{r['data']} {r['gols_mandante']}-{r['gols_visitante']}" for r in inv))
        else:
            sem_par += 1
            saida.append(f"  SEM JOGO NO PACOTE: {cm} {gm}-{gv} {cv} {data}")
        continue
    if data:
        dist = lambda r: (min(abs(x - (data[0] * 31 + data[1])), 403 - abs(x - (data[0] * 31 + data[1])))
                          if (x := (int(r["data"][5:7]) * 31 + int(r["data"][8:10])) if r["data"] else None) is not None else 999)
        cands.sort(key=dist)
        if dist(cands[0]) > 21 and dist(cands[0]) != 999:
            sem_par += 1
            saida.append(f"  SEM JOGO PERTO DA DATA (outro torneio?): {cm} {gm}-{gv} {cv} {data} | pacote: " + "; ".join(f"{r['data']} {r['gols_mandante']}-{r['gols_visitante']}" for r in cands))
            continue
    iguais = [r for r in cands if (r["gols_mandante"], r["gols_visitante"]) == (str(gm), str(gv))]
    r = iguais[0] if iguais else cands[0]
    if not iguais and not data:
        trocado = [x for x in pac if x["mandante"] == cv and x["visitante"] == cm and (x["gols_mandante"], x["gols_visitante"]) == (str(gv), str(gm))]
        if trocado:
            invertido += 1
            continue
    if not iguais:
        dif_placar += 1
        saida.append(f"  PLACAR: {cm} x {cv}: wiki {gm}-{gv} ({data}) | pacote {r['gols_mandante']}-{r['gols_visitante']} {r['data']} ({r['fonte_id']})")
        continue
    if data and r["data"] and (int(r["data"][5:7]), int(r["data"][8:10])) != data:
        dif_data += 1
        saida.append(f"  DATA: {cm} {gm}-{gv} {cv}: wiki {data[1]:02d}/{data[0]:02d} | pacote {r['data']} ({r['fonte_id']})")
        continue
    ok += 1
n = min(len(jogos_wiki), maxi)
print(f"{slug} {temp}: {n} jogos da página; iguais {ok}; placar diferente {dif_placar}; data diferente {dif_data}; mando trocado (mesmo placar) ou só o jogo de volta {invertido}; sem par {sem_par}")
for x in saida[:40]:
    print(x)
