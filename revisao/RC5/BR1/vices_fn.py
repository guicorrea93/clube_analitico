"""RC5/BR1: campeão e vice do pacote (03/12 e hoje) x resumo do Futebol Nacional. Só leitura.
Uso: python -I revisao/RC5/BR1/vices_fn.py"""
import csv, io, json, re, subprocess, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
UF = {"bra-sc-1": "SC", "bra-go-1": "GO"}
SLUGS = ["bra-rj-1", "bra-rs-1", "bra-pr-1", "bra-mg-1", "bra-sc-1", "bra-go-1"]


def k(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)|-(rj|rs|pr|mg|sc|go)\b", "", s)
    return re.sub(r"[^a-z0-9]", "", s)


def parecido(a, b):
    a, b = k(a), k(b)
    if not a or not b:
        return a == b
    return a[:5] == b[:5] or a in b or b in a


def eds(slug, ref):
    if ref:
        t = subprocess.run(["git", "show", f"{ref}:data/coleta/{slug}/pacote/edicoes.csv"], cwd=RAIZ, capture_output=True, check=True).stdout.decode("utf-8")
    else:
        t = (RAIZ / f"data/coleta/{slug}/pacote/edicoes.csv").read_text(encoding="utf-8")
    return {r["temporada"]: r for r in csv.DictReader(io.StringIO(t))}


for slug in SLUGS:
    if slug in UF:
        fn = json.loads((RAIZ / "revisao/BRB/fn_resumo.json").read_text(encoding="utf-8"))[UF[slug]]["linhas"]
    else:
        fn = json.loads((RAIZ / "revisao/BRA/fn_resumo.json").read_text(encoding="utf-8"))[slug]["edicoes"]
    fnd = {}
    for e in fn:
        fnd.setdefault(e["temporada"], e)
    a, b = eds(slug, "fd10782e"), eds(slug, None)
    print("##", slug)
    for t in b:
        f = fnd.get(t) or fnd.get(t.split()[0])
        if not f:
            continue
        for campo in ("campeao", "vice"):
            hoje, antes = b[t][campo], a.get(t, {}).get(campo, "")
            ok_h, ok_a = parecido(hoje, f[campo]), parecido(antes, f[campo])
            if not ok_h:
                tag = "NOVO≠" if ok_a else ("mudou, segue≠" if hoje != antes else "igual 03/12")
                print(f"  {t} {campo}: pacote={hoje!r} (03/12 {antes!r}) FN={f[campo]!r} [{tag}] obs={b[t].get('observacao','')[:120]!r}")
