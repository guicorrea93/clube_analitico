"""Revisão PER3: jogos da Etapa Nacional na Wikipédia em espanhol (páginas "Copa Perú <ano>", que a coleta NÃO usou de
2006 a 2022) x pacote per-3. Lê as linhas de tabela com data e placar (local || placar || visitante) e os {{Partidos}}.
Casa por temporada + par de clubes (nome normalizado, aproximado) e compara placar e data.
Uso (na raiz): python -I revisao/PER3/eswiki_x_pacote.py 2006 2007 ..."""
import csv, datetime as dt, json, re, sys, unicodedata
from difflib import SequenceMatcher
sys.stdout.reconfigure(encoding="utf-8")
MES = {m: i + 1 for i, m in enumerate("enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split())}
MES["setiembre"] = 9


def limpa(s):
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>|<[^>]+>", "", s, flags=re.S)
    s = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]", "", s)
    s = re.sub(r"\{\{(?:Bandera|bandera|flagicon|Flagicon)[^}]*\}\}", "", s)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\{\{[^{}]*\}\}", "", s)
    s = re.sub(r"'''?|(?:bgcolor|style|align|rowspan|colspan|width)=\"?[^|\"]*\"?\s*\|", "", s)
    return s.strip()


def data(s, ano):
    m = re.search(r"\b(\d{1,2})[-/.](\d{1,2})[-/.](\d{2,4})\b", s)
    if m:
        a = int(m.group(3)); a = a + 2000 if a < 100 else a
        try: return dt.date(a, int(m.group(2)), int(m.group(1)))
        except ValueError: return None
    m = re.search(r"\b(\d{1,2}) de (\w+)(?: de (\d{4}))?", s.lower())
    if m and m.group(2) in MES:
        try: return dt.date(int(m.group(3) or ano), MES[m.group(2)], int(m.group(1)))
        except ValueError: return None
    return None


def jogos_wiki(ano):
    t = json.load(open(f"data/cache/revisao/PER3/es_copaperu{ano}.json", encoding="utf-8"))["parse"]["wikitext"]["*"]
    hs = [m.start() for m in re.finditer(r"(?m)^==+\s*(Etapa|Fase) [Nn]acional", t)]
    s = t[hs[0]:] if hs else t
    out = []
    for b in re.findall(r"\{\{Partidos(.*?)\n\}\}", s, re.S):
        f = dict((k.strip(), v.strip()) for k, v in re.findall(r"\|\s*(\w+)\s*=([^\n]*)", b))
        g = re.search(r"(\d+)\s*[:\-–]\s*(\d+)", limpa(f.get("resultado", "")))
        if g: out.append((data(f.get("fecha", ""), ano), limpa(f.get("local", "")), limpa(f.get("visita", "")), (int(g.group(1)), int(g.group(2)))))
    for row in re.split(r"\n\|-", s):
        cel = [limpa(c) for c in re.split(r"\|\||\n\||\n!|!!", row)]
        cel = [c for c in cel if c is not None]
        d = None
        for c in cel:
            d = d or data(c, ano)
        if not d: continue
        for i, c in enumerate(cel):
            g = re.fullmatch(r"\s*(\d+)\s*[-–:]\s*(\d+)\s*(\(.*\))?\s*", c)
            if g and 0 < i < len(cel) - 1 and cel[i - 1] and cel[i + 1]:
                out.append((d, cel[i - 1], cel[i + 1], (int(g.group(1)), int(g.group(2))))); break
    return out


def ch(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)|\b(club|cd|fc|fbc|sc|de|la|el|deportivo|dep|asociacion|social|cultural|sport|y)\b|[^a-z ]", " ", s)
    return " ".join(s.split())


P = list(csv.DictReader(open("data/coleta/per-3/pacote/partidas.csv", encoding="utf-8")))
tot = [0, 0, 0, 0, 0]
for ano in sys.argv[1:]:
    pk = [r for r in P if r["temporada"] == ano]
    clubes = sorted({x for r in pk for x in (r["mandante"], r["visitante"])})
    wiki = jogos_wiki(int(ano))
    def acha(n):
        b = max(clubes, key=lambda c: SequenceMatcher(None, ch(n), ch(c)).ratio())
        return b if SequenceMatcher(None, ch(n), ch(b)).ratio() >= 0.55 else None
    n = pl = d0 = sp = 0; vistos = set()
    for d, m, v, res in wiki:
        cm, cv = acha(m), acha(v)
        if not cm or not cv: continue
        cand = [r for r in pk if r["mandante"] == cm and r["visitante"] == cv]
        if not cand: sp += 1; print(f"  {ano} sem par (mandante/visitante): {d} {m} x {v} {res} -> {cm} x {cv}"); continue
        cand.sort(key=lambda r: abs((dt.date.fromisoformat(r["data"]) - d).days) if r["data"] and d else 999)
        r = cand[0]
        if r["id"] in vistos: continue
        vistos.add(r["id"]); n += 1
        gp = (int(r["gols_mandante"]), int(r["gols_visitante"])) if r["gols_mandante"] else None
        if gp == res: pl += 1
        else: print(f"  {ano} PLACAR {cm} x {cv}: pacote {gp} {r['data']} {r['fase']} | wiki {res} {d}")
        if r["data"] and d:
            dd = (d - dt.date.fromisoformat(r["data"])).days
            if dd == 0: d0 += 1
            else: print(f"  {ano} DATA {cm} x {cv} ({r['fase']}): pacote {r['data']} | wiki {d} ({dd:+d})")
    print(f"{ano}: wiki {len(wiki)} linhas; casados {n} de {len(pk)} do pacote; placar igual {pl}; data igual {d0}; mando trocado/sem par {sp}")
    for i, x in enumerate((len(pk), n, pl, d0, sp)): tot[i] += x
print("TOTAL pacote/casados/placar igual/data igual/sem par:", tot)
