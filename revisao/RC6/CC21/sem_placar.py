"""RC6 / CC21, item 3: resultado sem placar ("bt", "lt", "drw", "w/o") nas páginas da RSSSF x pacote.
Para cada linha de jogo com bt/lt/drw/w-o numa página usada pelo pacote (entre a 1ª e a última linha usada dela),
confere o resultado_especial do jogo de mesmo fonte_id (esperado: bt->vit_m, lt->vit_v, drw->emp; w/o->wo/wo_m/wo_v).
Uso: python -I revisao/RC6/CC21/sem_placar.py > revisao/RC6/CC21/sem_placar_saida.txt
"""
import sys, re, collections
from pathlib import Path
sys.path.insert(0, "revisao/RC6/CC21")
sys.path.insert(0, "coleta/comum-concacaf")
from comum import SLUGS, ler
from rsssf_concacaf import texto

TOK = re.compile(r"^\s*(?:\d+\.\s*)?[A-Za-zÀ-ÿ'\.\(\)&/\- ]{2,}?\s+(bt|lt|drw|w/o|wo|awd)\s+[A-Za-zÀ-ÿ'\.]", re.I)
ESP = {"bt": {"vit_m"}, "lt": {"vit_v"}, "drw": {"emp"}}
tot = collections.Counter()
for s in SLUGS:
    pj = ler(s, "partidas")
    por_fid = {}
    for j in pj:
        for m in re.finditer(r"rsssf:([\w\-]+):(\d+)", j["fonte_id"]):
            por_fid[m.group(0)] = j
    usadas = collections.defaultdict(list)
    for fid in por_fid:
        _, pag, ln = fid.split(":")
        usadas[pag].append(int(ln))
    prob = []
    for pag, lns in usadas.items():
        cam = Path(f"data/coleta/{s}/rsssf/{pag}.html")
        if not cam.exists():
            continue
        ls = texto(cam)
        lo, hi = min(lns), max(lns)
        for i, l in enumerate(ls):
            fora = i < lo or i > hi
            if fora and "--todas" not in sys.argv:
                continue
            m = TOK.match(l)
            if not m:
                continue
            tk = m.group(1).lower()
            j = por_fid.get(f"rsssf:{pag}:{i}")
            tot[(s, tk)] += 1
            if j is None:
                prob.append(f"  SEM JOGO{' (fora do trecho usado)' if fora else ''}  {pag}:{i} [{tk}] {l.strip()[:110]}")
                continue
            esp = j["resultado_especial"]
            placar = j["gols_mandante"] != ""
            if tk in ESP and (esp not in ESP[tk] or placar):
                prob.append(f"  {esp or 'vazio'}{' c/placar' if placar else ''} (página {tk})  {j['id']} {j['mandante']} x {j['visitante']} | {l.strip()[:90]} | obs: {j['observacao'][:90]}")
            elif tk in ("w/o", "wo", "awd") and esp not in ("wo", "wo_m", "wo_v", "awd", "n/p"):
                prob.append(f"  {esp or 'vazio'} (página {tk})  {j['id']} {j['mandante']} x {j['visitante']} {j['gols_mandante']}-{j['gols_visitante']} | {l.strip()[:90]}")
    print(f"== {s}: linhas com token {dict((k[1], v) for k, v in tot.items() if k[0] == s)}; problemas {len(prob)}")
    for p in prob:
        print(p)
