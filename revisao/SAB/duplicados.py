"""Revisão SAB: clubes da 2ª divisão que podem ser cadastro duplicado de outro clube do mesmo país no banco.

Compara a chave do nome (sem acento, minúsculo, sem palavras genéricas) de cada clube que joga <pais>-2 com todos os
clubes do mesmo país; mostra pares parecidos, com as competições e anos de cada um. Uso: python -I revisao/SAB/duplicados.py <slug>
"""
import sqlite3, sys, unicodedata, re, difflib
sys.stdout.reconfigure(encoding="utf-8")

slug = sys.argv[1]
con = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
GEN = {"club", "clube", "atletico", "deportivo", "sporting", "fc", "cd", "ca", "sc", "de", "del", "la", "el", "los", "y",
       "futbol", "football", "sport", "social", "cultural", "asociacion", "union", "independiente", "reservas", "time", "b"}


def chave(n):
    n = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    return " ".join(w for w in re.findall(r"[a-z0-9]+", n) if w not in GEN)


pais = con.execute("SELECT pais_id FROM competicao WHERE slug = ?", (slug,)).fetchone()[0]
onde = {}
for cid, s, a0, a1 in con.execute("""SELECT f.clube_id, k.slug, MIN(e.ano_inicio), MAX(e.ano_inicio)
        FROM classificacao_final f JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id) GROUP BY 1, 2
        UNION SELECT c.clube_id, k.slug, MIN(e.ano_inicio), MAX(e.ano_inicio) FROM partida p JOIN edicao e USING (edicao_id)
        JOIN competicao k USING (competicao_id) JOIN clube c ON c.clube_id IN (p.mandante_id, p.visitante_id) GROUP BY 1, 2"""):
    onde.setdefault(cid, {})[s] = (a0, a1)
clubes = con.execute("SELECT clube_id, nome, cidade FROM clube WHERE pais_id = ?", (pais,)).fetchall()
meus = [c for c in clubes if slug in onde.get(c[0], {})]
ja = set()
for a in meus:
    ka = chave(a[1])
    for b in clubes:
        if b[0] == a[0] or (b[0], a[0]) in ja:
            continue
        kb = chave(b[1])
        r = difflib.SequenceMatcher(None, ka, kb).ratio() if ka and kb else 0
        mesma_cidade = a[2] and b[2] and a[2] == b[2]
        if (ka and ka == kb) or r >= 0.85 or (mesma_cidade and r >= 0.6):
            ja.add((a[0], b[0]))
            fa = ", ".join(f"{s} {x[0]}-{x[1]}" for s, x in sorted(onde.get(a[0], {}).items()))
            fb = ", ".join(f"{s} {x[0]}-{x[1]}" for s, x in sorted(onde.get(b[0], {}).items()))
            print(f"{a[1]} [{a[2]}] ({fa})  ~  {b[1]} [{b[2]}] ({fb})  r={r:.2f}")
