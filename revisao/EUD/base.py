"""Leitura comum do grupo EUD (nor-1, den-1, sui-1, aut-1): pacote, banco (só leitura) e painel."""
import csv
import json
import sqlite3
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
SLUGS = ["nor-1", "den-1", "sui-1", "aut-1"]
CACHE = RAIZ / "data" / "cache" / "revisao" / "EUD"


def ler_csv(slug, nome):
    p = RAIZ / "data" / "coleta" / slug / "pacote" / nome
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def painel(slug):
    t = (RAIZ / "painel" / "dados" / f"{slug}.js").read_text(encoding="utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))


def banco():
    return sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)


def pacote(slug):
    ed = ler_csv(slug, "edicoes.csv")
    pa = ler_csv(slug, "partidas.csv")
    cf = ler_csv(slug, "classificacao_final.csv")
    porj = defaultdict(list)
    for p in pa:
        porj[p["temporada"]].append(p)
    porc = defaultdict(list)
    for c in cf:
        porc[c["temporada"]].append(c)
    return ed, porj, porc
