"""Jogos do pacote x Futebol Nacional (fn_jogos.json): casa os nomes por voto (mesma data e placar) e os jogos pelo
par de clubes e data próxima; compara placar e data. Saída por década e a lista das diferenças.
Uso: python -I revisao/BRB/fn_comparar.py [uf ...]"""
import json, re, sys, unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comum
AQUI = Path(__file__).resolve().parent
FN = json.loads((AQUI / "fn_jogos.json").read_text(encoding="utf-8"))
PAR = {"ec", "fc", "sc", "ac", "ae", "aa", "ad", "esporte", "clube", "sport", "club", "futebol", "de", "do", "da", "e",
       "sporting", "atletico", "esportiva", "associacao", "ce", "go", "pe", "ba"}


def tok(n):
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    ts = [t for t in re.split(r"[^a-z0-9]+", n) if t]
    return set(t for t in ts if t not in PAR) or set(ts)


def sim(a, b):
    ta, tb = tok(a), tok(b)
    if not ta or not tb:
        return 0
    if ta == tb:
        return 1
    if ta <= tb or tb <= ta:
        return .8
    s = len(ta & tb) / len(ta | tb)
    if s == 0:
        for x in ta:
            for y in tb:
                if len(x) >= 4 and len(y) >= 4 and (x.startswith(y) or y.startswith(x)):
                    s = .6
    return s


def dt(s):
    try:
        return date(int(s[:4]), int(s[5:7]), int(s[8:10]))
    except Exception:
        return None


def placar(s):
    m = re.match(r"(\d+)\s*[-xX]\s*(\d+)", s or "")
    return (int(m[1]), int(m[2])) if m else None


def mapa_nomes(fj, pj):
    votos = defaultdict(Counter)
    for f in fj:
        pf = placar(f["placar"]); df = dt(f["data"] or "")
        for p in pj:
            if not p["gols_mandante"] or pf is None:
                continue
            dp = dt(p["data"])
            if df and dp and abs((df - dp).days) <= 1:
                pp = (int(p["gols_mandante"]), int(p["gols_visitante"]))
                if pp == pf:
                    votos[f["mandante"]][p["mandante"]] += 1 + sim(f["mandante"], p["mandante"])
                    votos[f["visitante"]][p["visitante"]] += 1 + sim(f["visitante"], p["visitante"])
                if pp == pf[::-1]:
                    votos[f["mandante"]][p["visitante"]] += .5 + sim(f["mandante"], p["visitante"])
                    votos[f["visitante"]][p["mandante"]] += .5 + sim(f["visitante"], p["mandante"])
    nomes_p = {p["mandante"] for p in pj} | {p["visitante"] for p in pj}
    for n in {f["mandante"] for f in fj} | {f["visitante"] for f in fj}:
        for q in nomes_p:
            s = sim(n, q)
            if s >= .6:
                votos[n][q] += s
    pares = sorted(((v, a, b) for a, c in votos.items() for b, v in c.items()), reverse=True)
    m, usados = {}, set()
    for v, a, b in pares:
        if a not in m and b not in usados and v >= .6:
            m[a] = b; usados.add(b)
    return m


def comparar(uf, slug):
    pac = defaultdict(list)
    for p in comum.pacote(slug, "partidas"):
        pac[p["temporada"]].append(p)
    res = []
    for t, pj in sorted(pac.items()):
        f = FN.get(uf, {}).get(t[:4]) if t[:4] == t else FN.get(uf, {}).get(t)
        if not f:
            res.append((t, None, pj, [], [], [])); continue
        fj = [x for x in f["jogos"] if placar(x["placar"])]
        m = mapa_nomes(fj, pj)
        livres = list(range(len(fj)))
        pares = []
        sem = []
        for p in sorted(pj, key=lambda p: p["data"] or "9"):
            dp = dt(p["data"]); alvo = {p["mandante"], p["visitante"]}
            melhor = None
            for i in livres:
                x = fj[i]
                if {m.get(x["mandante"]), m.get(x["visitante"])} != alvo:
                    continue
                dx = dt(x["data"] or "")
                d = abs((dx - dp).days) if dx and dp else 999
                if d > 60 and dp:
                    continue
                pf = placar(x["placar"]); inv = m.get(x["mandante"]) != p["mandante"]
                pf2 = pf[::-1] if inv else pf
                igual = p["gols_mandante"] != "" and pf2 == (int(p["gols_mandante"]), int(p["gols_visitante"]))
                ch = (d, not igual, inv)
                if melhor is None or ch < melhor[0]:
                    melhor = (ch, i, x, inv, pf2)
            if melhor:
                livres.remove(melhor[1]); pares.append((p, melhor[2], melhor[3], melhor[4]))
            else:
                sem.append(p)
        res.append((t, f, pj, pares, sem, [fj[i] for i in livres]))
    return res


def main():
    ufs = sys.argv[1:] or list(comum.SLUGS.values())
    inv_slug = {v: k for k, v in comum.SLUGS.items()}
    out, dec_out = [], []
    for uf in ufs:
        slug = inv_slug[uf]
        dec = defaultdict(Counter)
        for t, f, pj, pares, sem, sobra in comparar(uf, slug):
            d = t[:3] + "0s"
            dec[d]["pacote"] += len(pj)
            if f is None:
                dec[d]["edicao_sem_fn"] += 1
                out.append("%s %s: sem edição no FN" % (slug, t)); continue
            dec[d]["fn"] += len(f["jogos"]); dec[d]["casados"] += len(pares)
            pl = dtq = 0
            dif = []
            for p, x, inv, pf in pares:
                ok_p = p["gols_mandante"] != "" and pf == (int(p["gols_mandante"]), int(p["gols_visitante"]))
                ok_d = (x["data"] or "") == p["data"]
                pl += ok_p; dtq += ok_d
                if not ok_p or not ok_d:
                    dif.append("   %s %s %s %s-%s %s | FN %s %s %s %s%s" % (
                        "PLACAR" if not ok_p else "data  ", p["data"], p["mandante"], p["gols_mandante"], p["gols_visitante"],
                        p["visitante"], x["data"], x["mandante"], x["placar"], x["visitante"], " (invertido)" if inv else ""))
            dec[d]["placar_igual"] += pl; dec[d]["data_igual"] += dtq
            out.append("%s %s: pacote %d, FN %d (%s registrados), casados %d, placar igual %d, data igual %d, só no pacote %d, só no FN %d" % (
                slug, t, len(pj), len(f["jogos"]), f["jogos_registrados"], len(pares), pl, dtq, len(sem), len(sobra)))
            out += dif
            for p in sem[:12]:
                out.append("   só pacote: %s %s %s %s-%s %s [%s]" % (p["fase"], p["data"], p["mandante"], p["gols_mandante"], p["gols_visitante"], p["visitante"], p["fonte"]))
            for x in sobra[:12]:
                out.append("   só FN: %s %s %s %s %s" % (x["fase"], x["data"], x["mandante"], x["placar"], x["visitante"]))
        for d, c in sorted(dec.items()):
            dec_out.append("%s %s %s" % (slug, d, dict(c)))
    (AQUI / ("saida_fn_%s.txt" % "_".join(ufs))).write_text("\n".join(dec_out + [""] + out) + "\n", encoding="utf-8")
    print("\n".join(dec_out))


if __name__ == "__main__":
    main()
