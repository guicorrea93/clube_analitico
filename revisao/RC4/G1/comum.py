"""Ajudantes da reconferência RC4/G1 (só leitura): banco, site e pacotes."""
import csv
import json
import sqlite3
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")


def banco():
    return sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)


def site(slug):
    s = (RAIZ / "data/cache/revisao/RC4/site" / f"{slug}.js").read_text(encoding="utf-8")
    i = s.index("window.DADOS_COMP = ") + len("window.DADOS_COMP = ")
    return json.loads(s[i:].rstrip().rstrip(";"))


def site_jogos(slug, chave):
    """Jogos de uma edição do site: lista de (fase, mandante, visitante, gm, gv, grupo, pen)."""
    d = site(slug)
    for e in d["EDS"]:
        if str(e["id"]) == str(chave):
            tab = e["tab"]
            out = []
            for x in e["jogos"] + e.get("xj", []):
                out.append((e["grupos"][x[0]] if x[0] < len(e["grupos"]) else x[0], tab[x[1]][0], tab[x[2]][0], x[3], x[4], x[5], x[6] if len(x) > 6 else None))
            return e, out
    return None, []


def pacote(slug, arq="partidas.csv"):
    with open(RAIZ / "data/coleta" / slug / "pacote" / arq, encoding="utf-8") as f:
        return list(csv.DictReader(f))


SQL_JOGOS = """
SELECT e.temporada, p.data, cm.nome, cv.nome, p.gols_mandante, p.gols_visitante, p.penaltis_mandante, p.penaltis_visitante,
       p.resultado_especial, f.nome, p.grupo, p.rodada, p.observacao, p.gols_texto, p.fonte
FROM partida p JOIN edicao e USING(edicao_id) JOIN competicao c USING(competicao_id)
JOIN clube cm ON cm.clube_id = p.mandante_id JOIN clube cv ON cv.clube_id = p.visitante_id
LEFT JOIN fase f ON f.fase_id = p.fase_id
WHERE c.slug = ? AND e.temporada LIKE ?
"""


def jogos_banco(con, slug, temporada):
    return con.execute(SQL_JOGOS + " ORDER BY p.data", (slug, temporada)).fetchall()


def jogo_banco(con, slug, temporada, a, b):
    """Jogos entre clubes cujos nomes contêm a e b (qualquer mando)."""
    return [r for r in jogos_banco(con, slug, temporada)
            if (a in r[2] and b in r[3]) or (b in r[2] and a in r[3])]
