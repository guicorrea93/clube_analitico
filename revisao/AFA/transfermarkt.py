"""Amostra de placares e datas: calendário completo do transfermarkt (gesamtspielplan) x pacote.
Liga os nomes do transfermarkt aos clubes da edição pelo melhor casamento de pedaços do nome (com apelidos à mão)
e compara, para cada jogo mandante x visitante, o placar e a data.
Uso: python -I revisao/AFA/transfermarkt.py"""
import csv, html, os, re, sys, unicodedata
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from baixar import pegar, RAIZ

LIGAS = {"egy-1": ("egyptian-premier-league", "EGY1"), "mar-1": ("botola-pro-inwi", "MAR1"),
         "alg-1": ("ligue-professionnelle-1", "ALG1"), "tun-1": ("ligue-professionnelle-1", "TUN1")}
TEMPORADAS = [1995, 2000, 2005, 2010, 2015, 2020, 2024]
GEN = set("fc sc ac as cs es js us club sportif de du el al la le sporting olympique union athletic chabab ittihad "
          "mouloudia raja wydad nadi stade sport sports".split())
APEL = {"harras": "haras", "hodood": "hodoud", "dakhlia": "dakhleya", "makasa": "makkasa", "maqassa": "makkasa",
        "talaea": "gaish", "mahalla": "mahalla", "entag": "entag", "shorta": "shorta", "mokawloon": "mokawloon",
        "alex": "alexandria", "belouizdad": "belouizdad", "kabylie": "kabylie", "staifien": "setif", "tunis": "tunis",
        "sfaxien": "sfaxien", "sahel": "sahel", "africain": "africain", "esperance": "esperance"}


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", s)).strip()


def toks(s):
    out = set()
    for t in norm(s).split():
        if t in GEN or len(t) < 3:
            continue
        out.add(APEL.get(t, t))
    return out


def tm(slug, ano):
    nome, cod = LIGAS[slug]
    url = f"https://www.transfermarkt.com/{nome}/gesamtspielplan/wettbewerb/{cod}/saison_id/{ano}"
    t = pegar(url, f"tm_{cod}_{ano}.html").decode("utf-8", "ignore")
    t = re.sub(r"<script.*?</script>", "", t, flags=re.S)
    jogos, data = [], None
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, flags=re.S):
        cel = [re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", c))).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", r, flags=re.S)]
        if len(cel) < 7:
            continue
        m = re.search(r"(\d{2})/(\d{2})/(\d{2})", cel[0])
        if m:
            data = f"20{m.group(3)}-{m.group(2)}-{m.group(1)}" if int(m.group(3)) < 50 else f"19{m.group(3)}-{m.group(2)}-{m.group(1)}"
        pl = re.fullmatch(r"(\d+):(\d+)", cel[4])
        if not pl:
            continue
        man = re.sub(r"^\(\d+\.\)\s*|\s*\(\d+\.\)$", "", cel[2])
        vis = re.sub(r"^\(\d+\.\)\s*|\s*\(\d+\.\)$", "", cel[6])
        jogos.append((data, man, vis, int(pl.group(1)), int(pl.group(2))))
    return jogos


def main():
    res, dets = [], []
    for slug in LIGAS:
        part = defaultdict(list)
        eds = {e["temporada"]: e for e in csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", "edicoes.csv"), encoding="utf-8"))}
        for p in csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", "partidas.csv"), encoding="utf-8")):
            part[p["temporada"]].append(p)
        for ano in TEMPORADAS:
            temp = f"{ano}/{str(ano + 1)[-2:]}"
            if temp not in eds:
                continue
            js = tm(slug, ano)
            if not js:
                res.append(f"{slug} {temp}: transfermarkt sem jogos")
                continue
            clubes = sorted({x for p in part[temp] for x in (p["mandante"], p["visitante"])})
            nomes_tm = sorted({x for j in js for x in (j[1], j[2])})
            mapa = {}
            pares = sorted(((-len(toks(a) & toks(b)) / max(1, len(toks(b))), a, b) for a in nomes_tm for b in clubes))
            usa, usb = set(), set()
            for s, a, b in pares:
                if s < 0 and a not in usa and b not in usb:
                    mapa[a] = b; usa.add(a); usb.add(b)
            idx = defaultdict(list)
            for p in part[temp]:
                idx[(p["mandante"], p["visitante"])].append(p)
            n = ok_pl = ok_dt = dt1 = semmapa = 0
            for d, a, b, gm, gv in js:
                if a not in mapa or b not in mapa:
                    semmapa += 1
                    continue
                ps = idx.get((mapa[a], mapa[b]), [])
                if not ps:
                    semmapa += 1
                    continue
                n += 1
                p = ps[0]
                if p["gols_mandante"] != "" and (int(p["gols_mandante"]), int(p["gols_visitante"])) == (gm, gv):
                    ok_pl += 1
                else:
                    dets.append(f"{slug} {temp} PLACAR {mapa[a]} x {mapa[b]}: tm {gm}-{gv} ({d}) | pacote {p['gols_mandante']}-{p['gols_visitante']} {p['resultado_especial']} ({p['data']}) [{p['fonte']}]")
                if p["data"] == d:
                    ok_dt += 1
                else:
                    if p["data"][5:] == (d or "")[5:]:
                        dt1 += 1
                    dets.append(f"{slug} {temp} DATA {mapa[a]} x {mapa[b]}: tm {d} | pacote {p['data']}")
            res.append(f"{slug} {temp}: tm {len(js)} jogos; casados {n}; placar igual {ok_pl}; data igual {ok_dt}; "
                       f"data com só o ANO diferente {dt1}; sem par {semmapa}; nomes tm sem clube: {[x for x in nomes_tm if x not in mapa]}")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "saida", "transfermarkt.txt")
    open(out, "w", encoding="utf-8").write("\n".join(res) + "\n\nDETALHES\n" + "\n".join(dets) + "\n")
    print("\n".join(res))


main()
