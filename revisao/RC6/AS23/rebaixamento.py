# -*- coding: utf-8 -*-
"""RC6/AS23 (02/01/2027): rebaixamento edição a edição. Para cada temporada do pacote NO COMMIT: os clubes com situação
(fora o campeão), quem some da temporada seguinte, e as linhas da página da RSSSF da temporada (e da seguinte) que falam
de rebaixamento, acesso, desistência, exclusão, repescagem ou "no relegation". Só leitura (git show e o cache da coleta).
Uso (raiz): python -I revisao/RC6/AS23/rebaixamento.py <slug> <commit> > revisao/<PREFIXO>/rebaixamento.txt"""
import csv, html, io, json, re, subprocess, sys
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
slug, commit = sys.argv[1:3]


def P(arq):
    r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/{arq}.csv"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))


def texto(b):
    t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


def norm_temp(tit):
    m = re.search(r"(\d{4})\s*/\s*(\d{2,4})", tit)
    if m:
        return f"{m.group(1)}/{m.group(2)[-2:]}"
    m = re.search(r"(\d{4})", tit)
    return m.group(1) if m else None


pag = json.load(open(f"data/coleta/{slug}/rsssf/paginas.json", encoding="utf-8"))
pag_por = defaultdict(list)
for arq, tit in pag.items():
    t = norm_temp(tit)
    if t:
        pag_por[t].append(arq)
KW = re.compile(r"relegat|promot|demot|withdr|expell|exclu|disband|dissolv|no relegation|remain|spared|reprie|replac|"
                r"play-?off|playout|stay|kept|not relegated|folded|dropped|merged|expan|enlarg|reduc|vacat|licen|admitted|"
                r"elevated|invited|Premier League|First League|second level|2nd level|did not", re.I)
ed = P("edicoes"); cl = P("classificacao_final")
por = defaultdict(list)
for r in cl:
    por[r["temporada"]].append(r)
ts = [e["temporada"] for e in ed]
for i, t in enumerate(ts):
    ls = sorted(por[t], key=lambda x: int(x["posicao"]) if x["posicao"].isdigit() else 999)
    n = len(ls)
    print(f"## {t} ({n} clubes)")
    for r in ls:
        if r["situacao"] and r["situacao"] != "campeao":
            print(f"   P {r['posicao']:>3}/{n} {r['clube']} [{r['situacao']}] {r['observacao'][:200]}")
    if i + 1 < len(ts) and ls and por[ts[i + 1]]:
        prox = {r["clube"] for r in por[ts[i + 1]]}
        sem = [f"{r['posicao']}º {r['clube']}" for r in ls if r["clube"] not in prox and "rebaix" not in r["situacao"]]
        com = [f"{r['posicao']}º {r['clube']}" for r in ls if r["clube"] in prox and "rebaix" in r["situacao"]]
        ent = sorted(prox - {r["clube"] for r in ls})
        if sem:
            print(f"   SOME em {ts[i+1]} SEM a marca: {sem}")
        if com:
            print(f"   REBAIXADO e joga {ts[i+1]}: {com}")
        print(f"   entram em {ts[i+1]}: {ent}")
    for arq in pag_por.get(t, []):
        try:
            tx = texto(open(f"data/coleta/{slug}/rsssf/{arq}", "rb").read())
        except OSError:
            continue
        ach = [l.rstrip() for l in tx.split("\n") if KW.search(l)]
        for l in ach[:30]:
            print(f"      R {arq}| {l[:200]}")
