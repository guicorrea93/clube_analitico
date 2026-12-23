"""(cópia de revisao/RC5/BR2/fn_cmp.py para RC6/BR5) RC5 BR2: pacote (03/12 = fd10782e, ou atual) x Futebol Nacional (revisao/BRB/fn_jogos.json e revisao/BRC/fn_jogos.json)
e Bola n@ Área (revisao/BRC/bola_jogos.json). Só leitura.
Casa nomes por voto (mesma data) e jogos pelo par de clubes + data mais perto. Conta por edição: jogos da fonte,
casados, placar ok, data ok, jogos do pacote sem par.
Uso: python -I revisao/RC5/BR2/fn_cmp.py <fn|bola> <ref|atual> [slug ...]  -> revisao/RC5/BR2/cmp_<fonte>_<ref>.txt"""
import csv, io, json, re, sys, os, subprocess, collections, datetime, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
UF = {"bra-ba-1": "BA", "bra-ce-1": "CE", "bra-pe-1": "PE", "bra-al-1": "bra-al-1", "bra-pa-1": "bra-pa-1",
      "bra-mt-1": "bra-mt-1", "bra-am-1": "bra-am-1"}
FONTE = sys.argv[1] if len(sys.argv) > 1 else "fn"
REF = sys.argv[2] if len(sys.argv) > 2 else "atual"
SLUGS = sys.argv[3:] or list(UF)

if FONTE == "fn":
    J = {}
    for f in ("BRB", "BRC"):
        J.update(json.load(open(os.path.join(RAIZ, "revisao", f, "fn_jogos.json"), encoding="utf-8")))
else:
    J = json.load(open(os.path.join(RAIZ, "revisao", "BRC", "bola_jogos.json"), encoding="utf-8"))


def pacote(slug, arq):
    if REF == "atual":
        with open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", arq), encoding="utf-8") as h:
            return list(csv.DictReader(h))
    p = subprocess.run(["git", "show", f"{REF}:data/coleta/{slug}/pacote/{arq}"], cwd=RAIZ, capture_output=True)
    return list(csv.DictReader(io.StringIO(p.stdout.decode("utf-8"))))


def iso(d):
    if not d:
        return ""
    if re.match(r"\d{4}-\d\d-\d\d", d):
        return d
    return "%s-%s-%s" % (d[6:10], d[3:5], d[:2])


def placar(s):
    m = re.match(r"\s*(\d+)\s*[x-]\s*(\d+)", s or "")
    return (int(m[1]), int(m[2])) if m else None


def ch(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"-(al|pa|mt|am|ms|ba|ce|pe)\b", "", s)
    return re.sub(r"[^a-z]", "", s)


def dias(a, b):
    try:
        return abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days)
    except ValueError:
        return 9999


def g(p):
    try:
        return (int(p["gols_mandante"]), int(p["gols_visitante"]))
    except ValueError:
        return None


linhas, tot = [], collections.Counter()
for slug in SLUGS:
    eds = J.get(UF[slug], {})
    pt = pacote(slug, "partidas.csv")
    porano = collections.defaultdict(list)
    for p in pt:
        porano[p["temporada"]].append(p)
    for ano, d in sorted(eds.items()):
        if ano not in porano and not re.fullmatch(r"\d{4}", ano):
            continue
        fj = [j for j in d["jogos"] if placar(j["placar"]) or "WO" in (j["placar"] or "").upper()]
        pj = porano.get(ano, [])
        if not fj:
            continue
        votos = collections.defaultdict(collections.Counter)
        for j in fj:
            for p in pj:
                if p["data"] and p["data"] == iso(j["data"]):
                    w = 2 if g(p) == placar(j["placar"]) else 1
                    votos[j["mandante"]][p["mandante"]] += w
                    votos[j["visitante"]][p["visitante"]] += w
        nomes_p = {p["mandante"] for p in pj} | {p["visitante"] for p in pj}
        mapa = {}
        for n in {j["mandante"] for j in fj} | {j["visitante"] for j in fj}:
            exato = [x for x in nomes_p if ch(x) == ch(n)]
            cand = [x for x in nomes_p if len(ch(n)) > 3 and (ch(n) in ch(x) or ch(x) in ch(n))]
            if votos[n] and votos[n].most_common(1)[0][1] >= 3:
                mapa[n] = votos[n].most_common(1)[0][0]
            elif len(exato) == 1:
                mapa[n] = exato[0]
            elif len(cand) == 1:
                mapa[n] = cand[0]
            elif votos[n]:
                mapa[n] = votos[n].most_common(1)[0][0]
        usados = set()
        c = collections.Counter()
        dif = []
        for j in fj:
            m, v, pl, dt = mapa.get(j["mandante"]), mapa.get(j["visitante"]), placar(j["placar"]), iso(j["data"])
            c["fonte"] += 1
            cands = [p for p in pj if {p["mandante"], p["visitante"]} == {m, v} and p["id"] not in usados]
            if not cands:
                c["falta"] += 1
                dif.append(f"FALTA {dt} {j['mandante']} {j['placar']} {j['visitante']} [{j['fase']}]")
                continue

            def chave(p):
                gg = g(p)
                if gg and p["mandante"] != m:
                    gg = gg[::-1]
                return (dias(p["data"], dt) if p["data"] else 5000, gg != pl)
            p = min(cands, key=chave)
            usados.add(p["id"])
            gg = g(p)
            if gg and p["mandante"] != m:
                gg = gg[::-1]
            c["casados"] += 1
            okp = bool((gg == pl) or (pl is None and p["resultado_especial"]))
            okd = p["data"] == dt
            c["placar_ok"] += okp
            c["data_ok"] += okd
            if not okp or not okd:
                dif.append(f"{'PLACAR' if not okp else 'DATA'} fonte {dt} {j['mandante']} {j['placar']} {j['visitante']} | "
                           f"pacote {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} "
                           f"[{p['fase']}] {p['resultado_especial']}")
        sobra = [p for p in pj if p["id"] not in usados]
        c["pacote"] = len(pj)
        c["so_pacote"] = len(sobra)
        for p in sobra[:15]:
            dif.append(f"SO_PACOTE {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} [{p['fase']}] {p['resultado_especial']}")
        for k, v in c.items():
            tot[slug, k] += v
        linhas.append(f"{slug}\t{ano}\tfonte={c['fonte']} pacote={c['pacote']} casados={c['casados']} "
                      f"placar_ok={c['placar_ok']} data_ok={c['data_ok']} falta={c['falta']} so_pacote={c['so_pacote']}")
        linhas.extend(f"{slug}\t{ano}\t  {x}" for x in dif)
saida = os.path.join(AQUI, f"cmp_{FONTE}_{REF}.txt")
with open(saida, "w", encoding="utf-8") as h:
    h.write("\n".join(linhas) + "\n")
    for k, v in sorted(tot.items()):
        h.write(f"TOTAL\t{k[0]}\t{k[1]}\t{v}\n")
for k, v in sorted(tot.items()):
    print("TOTAL", k[0], k[1], v)
