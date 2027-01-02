"""BR36 (RC5-642): onde o desempate pelos pontos da última fase (RC5-480, -pts_ultima antes de -vitórias) decide contra as
vitórias/saldo/gols pró, no dfaa0825b (aproximado: refaz alcance, pontos do nível e da última fase com as constantes ORDEM,
TURNO_ALCANCE e FORA_DO_ALCANCE do importar.py de cada UF; só pares vizinhos da classificação calculada, fora da fase final).
Marca "estágio" quando a última fase do par é uma liga só (sem grupos) com os mesmos clubes da fase anterior (ninguém saiu
nem se dividiu: um turno, não uma fase).
Saída: chave_rc5480.txt."""
import ast, csv, io, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
REV = "dfaa0825b"
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
def git(c):
    r = subprocess.run(["git", "show", f"{REV}:{c}"], capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else ""
def const(src):
    out = {}
    for n in ast.parse(src).body:
        if isinstance(n, (ast.Assign, ast.AnnAssign)):
            t = n.targets[0] if isinstance(n, ast.Assign) else n.target
            if isinstance(t, ast.Name) and t.id in ("ORDEM", "TURNO_ALCANCE", "FORA_DO_ALCANCE"):
                try: out[t.id] = ast.literal_eval(n.value)
                except Exception: out[t.id] = None
    return out
res = open("revisao/RC6/BR36/chave_rc5480.txt", "w", encoding="utf-8")
tot = 0; tot_est = 0; podio = []
for uf in UFS:
    k = const(git(f"coleta/bra-{uf}-1/importar.py"))
    ORDEM, TA, FA = k.get("ORDEM") or {}, k.get("TURNO_ALCANCE") or {}, k.get("FORA_DO_ALCANCE") or set()
    eds = defaultdict(list)
    for p in csv.DictReader(io.StringIO(git(f"data/coleta/bra-{uf}-1/pacote/partidas.csv"))): eds[p["temporada"]].append(p)
    cls = defaultdict(list)
    for l in csv.DictReader(io.StringIO(git(f"data/coleta/bra-{uf}-1/pacote/classificacao_final.csv"))): cls[l["temporada"]].append(l)
    for t, ps in eds.items():
        cl = sorted(cls.get(t, []), key=lambda l: int(l["posicao"]))
        if not cl or not cl[0]["fonte"].startswith("calculada"): continue
        pv = 3 if int(t[:4]) >= 1995 else 2
        of = {}
        for p in ps:
            f = p["fase"]
            if f not in of: of[f] = 0 if f in FA else TA.get(f, ORDEM.get(f, 0))
        alc = defaultdict(int)
        for p in ps:
            for c in (p["mandante"], p["visitante"]): alc[c] = max(alc[c], of[p["fase"]])
        mx = max(alc.values(), default=0)
        riv = defaultdict(set); clubes_fase = defaultdict(set)
        for p in ps:
            riv[(p["fase"], p["mandante"])].add(p["visitante"]); riv[(p["fase"], p["visitante"])].add(p["mandante"])
            clubes_fase[p["fase"]].update((p["mandante"], p["visitante"]))
        def campanha(filtro):
            st = defaultdict(int)
            for p in ps:
                if not filtro(p): continue
                if p["gols_mandante"] == "" or p["gols_visitante"] == "":
                    continue
                x, y = int(p["gols_mandante"]), int(p["gols_visitante"])
                st[p["mandante"]] += pv * (x > y) + (x == y); st[p["visitante"]] += pv * (y > x) + (x == y)
            return st
        niv = campanha(lambda p: of[p["fase"]] >= 1)
        ult = {}
        for c in alc:
            fs = {p["fase"] for p in ps if c in (p["mandante"], p["visitante"]) and of[p["fase"]] == alc[c]}
            liga = any(len(riv[(f, c)]) >= 2 for f in fs)
            ult[c] = (campanha(lambda p, fs=fs, c=c: p["fase"] in fs and c in (p["mandante"], p["visitante"]))[c] if liga else 0, fs)
        for a, b in zip(cl[2:], cl[3:]):
            ca, cb = a["clube"], b["clube"]
            if a["situacao"] in ("campeao", "vice") or alc[ca] != alc[cb] or alc[ca] == mx: continue
            if a["pontos"] != b["pontos"] or niv[ca] != niv[cb]: continue
            ua, ub = ult[ca][0], ult[cb][0]
            if ua == ub: continue
            da = (int(a["vitorias"]), int(a["gols_pro"]) - int(a["gols_contra"]), int(a["gols_pro"]))
            db = (int(b["vitorias"]), int(b["gols_pro"]) - int(b["gols_contra"]), int(b["gols_pro"]))
            if ua > ub and da < db:
                fs = ult[ca][1] | ult[cb][1]
                ant = max((o for o in set(of.values()) if o < alc[ca] and o >= 1), default=None)
                cant = set().union(*(clubes_fase[f] for f, o in of.items() if o == ant)) if ant is not None else set()
                cult = set().union(*(clubes_fase[f] for f in fs))
                sem_grupo = all(not q["grupo"] for q in ps if q["fase"] in fs)
                estagio = bool(cant) and cult == cant and sem_grupo
                tot += 1; tot_est += estagio
                if int(a["posicao"]) <= 3: podio.append(f"{uf.upper()} {t}")
                res.write(f"bra-{uf}-1 {t}: {a['posicao']}º {ca} ({a['pontos']} p, última fase {ua}, {da[0]} V, {da[1]:+d}) "
                          f"antes de {b['posicao']}º {cb} ({b['pontos']} p, última {ub}, {db[0]} V, {db[1]:+d}) | fase {sorted(fs)}"
                          f"{' | ESTÁGIO (liga só, os mesmos clubes da fase anterior)' if estagio else ''}\n")
res.write(f"TOTAL {tot} pares (estágio: {tot_est}); no pódio: {podio}\n")
res.close()
print(tot, tot_est, podio)
