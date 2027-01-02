# -*- coding: utf-8 -*-
"""RC6/AS23 (02/01/2027): para cada edição do pacote NO COMMIT (git show), lista campeão, vice, a classificação com a
situação, quem sai e quem entra na temporada seguinte, e as linhas da página da RSSSF da temporada que falam de
rebaixamento, acesso, desistência, exclusão ou repescagem. Serve para conferir o rebaixamento edição a edição.
Uso (raiz): python -I revisao/RC6/AS23/dump_edicoes.py <slug> <commit> > revisao/<PREFIXO>/edicoes.txt  (só leitura)"""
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
        a = m.group(1); b = m.group(2)[-2:]
        return f"{a}/{b}"
    m = re.search(r"(\d{4})", tit)
    return m.group(1) if m else None


pag = json.load(open(f"data/coleta/{slug}/rsssf/paginas.json", encoding="utf-8"))
pag_por = defaultdict(list)
for arq, tit in pag.items():
    t = norm_temp(tit)
    if t:
        pag_por[t].append(arq)
KW = re.compile(r"relegat|promot|demot|withdr|excluded|expelled|disband|dissolv|no relegation|remain|spared|merged|replaced|"
                r"play-?off|playout|annul|abandon|suspend|disqualif|deducted|docked|point|NB|Note|reprieved|stay|folded|"
                r"left the|joined|licen|expan|reduc|ceased|bankrupt|did not|dropped", re.I)
ed = P("edicoes"); cl = P("classificacao_final")
por = defaultdict(list)
for r in cl:
    por[r["temporada"]].append(r)
ts = [e["temporada"] for e in ed]
for i, e in enumerate(ed):
    t = e["temporada"]
    print("=" * 100)
    print(f"{t} | clubes {e['num_clubes']} | pv {e['pontos_vitoria']} | C: {e['campeao']} | V: {e['vice']} | co: {e['co_campeao']} | oficial {e.get('oficial','')}")
    print(f"   formato: {e['formato'][:200]}")
    if e["observacao"]:
        print(f"   obs: {e['observacao'][:900]}")
    linhas = sorted(por[t], key=lambda x: int(x["posicao"]) if x["posicao"].isdigit() else 999)
    for r in linhas:
        aj = f" aj{r['ajuste_pontos']}" if r["ajuste_pontos"] else ""
        print(f"   {r['posicao']:>3} {r['clube'][:34]:34} {r['jogos']:>3} {r['vitorias']:>3}-{r['empates']:>2}-{r['derrotas']:>2} "
              f"{r['gols_pro']:>3}:{r['gols_contra']:<3} {r['pontos']:>3}{aj} [{r['situacao']}] {r['observacao'][:170]}")
    if i + 1 < len(ts):
        a = {r["clube"] for r in linhas}; b = {r["clube"] for r in por[ts[i + 1]]}
        if a and b:
            print(f"   SAEM ({ts[i+1]}): {sorted(a - b)}")
            print(f"   ENTRAM: {sorted(b - a)}")
    for arq in pag_por.get(t, []):
        try:
            tx = texto(open(f"data/coleta/{slug}/rsssf/{arq}", "rb").read())
        except OSError:
            continue
        ls = [l.rstrip() for l in tx.split("\n")]
        achou = [l for l in ls if KW.search(l) and len(l.strip()) > 2]
        print(f"   --- RSSSF {arq}: {len(achou)} linhas")
        for l in achou[:40]:
            print("      | " + l[:220])
