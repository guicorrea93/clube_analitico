"""RC6 (AS9): jpn-1 (5e73b3118) pênaltis e gols contra da ESPN, conferidos numa amostra com o transfermarkt (fonte
independente): fichas dos jogos (spielbericht) de 2023, achadas no gesamtspielplan JAP1 saison_id 2022 do cache ASI.
Baixa no máximo 1 página a cada 2 s para data/cache/revisao/RC6/AS9/tm/. Só leitura do pacote.
Uso: python -I revisao/RC6/AS9/jpn_tm_amostra.py   Saída: revisao/RC6/AS9/jpn_tm_amostra.txt
"""
import collections, csv, datetime, glob, html, io, random, re, subprocess, sys, time, urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
CACHE = RAIZ / "data/cache/revisao/RC6/AS9/tm"
UA = "clube-analitico-revisao/1.0 (uso pessoal)"


def ler(a):
    r = subprocess.run(["git", "show", f"5e73b3118:data/coleta/jpn-1/pacote/{a}.csv"], cwd=RAIZ, capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))


def baixar(mid):
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / f"spielbericht_{mid}.html"
    if not f.exists():
        req = urllib.request.Request(f"https://www.transfermarkt.com/x/index/spielbericht/{mid}", headers={"User-Agent": UA})
        for _ in range(3):
            try:
                f.write_bytes(urllib.request.urlopen(req, timeout=60).read())
                break
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    time.sleep(45)
                else:
                    raise
        time.sleep(2)
    return f.read_text(encoding="utf-8", errors="replace")


def gols_tm(t):
    """[(minuto_aprox, jogador, tipo)] da seção de gols da ficha."""
    sec = t.split('id="sb-tore"')[1].split('class="box"')[0] if 'id="sb-tore"' in t else ""
    out = []
    for li in re.findall(r"<li class=\"sb-aktion-(?:heim|gast)\">(.*?)</li>", sec, re.S):
        tx = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", li))).strip()
        nome = re.findall(r'title="([^"]+)"', li)
        tipo = "contra" if re.search(r"Own-goal|own goal", tx, re.I) else "penalti" if re.search(r"Penalty", tx) else "normal"
        out.append((nome[0] if nome else "?", tipo, tx[:120]))
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    par = {p["id"]: p for p in ler("partidas") if p["temporada"] == "2023"}
    gols = collections.defaultdict(list)
    for g in ler("gols"):
        if g["partida_id"] in par:
            gols[g["partida_id"]].append(g)
    pen = [i for i in par if any(g["tipo"] == "penalti" for g in gols[i])]
    og = [i for i in par if any(g["tipo"] == "contra" for g in gols[i])]
    random.seed(9)
    amostra = sorted(set(random.sample(pen, 8) + random.sample(og, 8)))
    gp = glob.glob(str(RAIZ / "data/cache/revisao/ASI/*JAP1_saison_id_2022_*"))[0]
    t = open(gp, encoding="utf-8", errors="replace").read()
    tm = []
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S):
        m = re.search(r"spielbericht/(\d+)", r)
        if m:
            nomes = re.findall(r'title="([^"]+)"', r)
            tm.append((m.group(1), " | ".join(nomes)))
    o = []
    for i in amostra:
        p = par[i]
        def chave(n):
            return n.replace("FC ", "").replace("F.C.", "").split()[0][:5].lower()
        cand = [x for x in tm if chave(p["mandante"]) in x[1].lower() and chave(p["visitante"]) in x[1].lower()
                and x[1].lower().find(chave(p["mandante"])) < x[1].lower().find(chave(p["visitante"]))]
        if len(cand) != 1:
            o.append(f"{i} {p['mandante']} x {p['visitante']}: sem casamento único no transfermarkt ({len(cand)})")
            continue
        g_tm = gols_tm(baixar(cand[0][0]))
        g_pk = [(g["jogador"], g["tipo"], g["minuto"], g["clube"]) for g in sorted(gols[i], key=lambda g: (int(g["minuto"] or 0), int(g["acrescimo"] or 0)))]
        tp = collections.Counter(x[1] for x in g_pk)
        tt = collections.Counter(x[1] for x in g_tm)
        og_pk = sorted(x[0].split()[-1] for x in g_pk if x[1] == "contra")
        og_tm = sorted(x[0].split()[-1] for x in g_tm if x[1] == "contra")
        pen_pk = sorted(x[0].split()[-1] for x in g_pk if x[1] == "penalti")
        pen_tm = sorted(x[0].split()[-1] for x in g_tm if x[1] == "penalti")
        ok = tp == tt and og_pk == og_tm and pen_pk == pen_tm
        o.append(f"{'OK ' if ok else 'DIF'} {i} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} "
                 f"(tm {cand[0][0]}): pacote {dict(tp)} pên {pen_pk} contra {og_pk} | tm {dict(tt)} pên {pen_tm} contra {og_tm}")
        if not ok:
            o.append("      pacote: " + "; ".join(f"{a} {c}' {b} ({d})" for a, b, c, d in g_pk))
            o.append("      tm: " + "; ".join(x[2] for x in g_tm))
    o.append(f"resumo: {sum(1 for x in o if x.startswith('OK '))} OK de {len(amostra)}")
    txt = "\n".join(o)
    (Path(__file__).parent / "jpn_tm_amostra.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
