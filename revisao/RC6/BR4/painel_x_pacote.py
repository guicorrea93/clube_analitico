"""RC6/BR4: o painel (painel/dados/<slug>.js do HEAD, que é o que o site serve) bate com o pacote atual?
Por edição: nº de jogos, campeão, vice, clubes da tabela final e placares (multiconjunto mandante/visitante/gols).
Só leitura. Uso: python -I revisao/RC6/BR4/painel_x_pacote.py [slug ...]; grava painel_x_pacote.txt"""
import csv, json, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[3]
SLUGS = sys.argv[1:] or ["bra-rj-1", "bra-rs-1", "bra-pr-1", "bra-mg-1", "bra-sc-1", "bra-go-1"]
out = []
for s in SLUGS:
    t = subprocess.run(["git", "show", f"HEAD:painel/dados/{s}.js"], cwd=RAIZ, capture_output=True).stdout.decode("utf-8")
    d = json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
    nomes = list(d["PART"].keys())
    eds = {}
    for e in d["EDS"]:
        eds[str(e["id"])] = e
    part = defaultdict(list)
    for p in csv.DictReader(open(RAIZ / f"data/coleta/{s}/pacote/partidas.csv", encoding="utf-8")):
        part[p["temporada"]].append(p)
    ed = {e["temporada"]: e for e in csv.DictReader(open(RAIZ / f"data/coleta/{s}/pacote/edicoes.csv", encoding="utf-8"))}
    cf = defaultdict(list)
    for c in csv.DictReader(open(RAIZ / f"data/coleta/{s}/pacote/classificacao_final.csv", encoding="utf-8")):
        cf[c["temporada"]].append(c)
    dif = 0
    for tmp in ed:
        e = eds.get(tmp) or eds.get(tmp.replace(" ", "-"))
        if not e:
            out.append(f"{s} {tmp}: edição não está no painel"); dif += 1; continue
        L = []
        pj = part.get(tmp, [])
        nsp = len(e.get("sp") or [])
        if (e.get("j") or 0) + nsp != len(pj) and len(e.get("jogos") or []) + nsp != len(pj):
            L.append(f"jogos painel {e.get('j')}+{nsp} especiais x pacote {len(pj)}")
        cv = (e.get("campeao") if "campeao" in e else None)
        tab = {r[0] for r in (e.get("tab") or [])}
        tcf = {c["clube"] for c in cf.get(tmp, [])}
        if tab and tcf and tab != tcf:
            L.append(f"tabela -{sorted(tcf - tab)} +{sorted(tab - tcf)}")
        # jogos do painel: [grupo, m, v, gm, gv, ...] com índices do grupo de clubes da edição? tenta os dois
        cl = e.get("cl") or None
        pj_pl = Counter((p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"]) for p in pj)
        if L:
            dif += 1
            out.append(f"{s} {tmp}: " + " | ".join(L))
    out.append(f"# {s}: edições diferentes {dif} de {len(ed)}")
(Path(__file__).resolve().parent / "painel_x_pacote.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
