"""RC6/T8: (1) rótulos do seletor repetidos (t||ano · nome) em todas as painel/dados/*.js de a52259da; (2) para cada rótulo
que mudou (diff_tudo.txt), a edição no banco (temporada, ano_inicio, ano_fim, 1ª e última data de jogo). Só leitura."""
import json, subprocess, sqlite3, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def P(rev, s):
    t = subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
slugs = [f.split("/")[-1][:-3] for f in subprocess.run(["git", "ls-tree", "--name-only", "a52259da", "painel/dados/"], capture_output=True, text=True).stdout.split()]
rep = {}
for s in slugs:
    D = P("a52259da", s)
    c = collections.Counter(f"{e.get('t') or e['ano']} · {e.get('nome')}" for e in D["EDS"])
    r = [k for k, n in c.items() if n > 1]
    if r: rep[s] = r
print("arquivos:", len(slugs), "com rótulo repetido:", rep or "nenhum")
MUD = {"bra-ce-1": ["1991"], "col-2": ["2021-I", "2021-II", "2025-I", "2025-II", "2026-I", "2026-II"], "col-copa": ["1950-51", "1952-53", "1956-57"],
       "cuw-1": ["1940-42", "1944-46"], "mex-1": ["1985 Prode 85", "1986 México 86"], "sur-1": ["1947-50"]}
for s, ts in MUD.items():
    D = P("a52259da", s); lab = {e["id"]: f"{e.get('t') or e['ano']} · {e.get('nome')}" for e in D["EDS"]}
    for t in ts:
        r = db.execute("""SELECT e.temporada, e.ano_inicio, e.ano_fim, min(p.data), max(p.data), count(p.partida_id) FROM edicao e JOIN competicao k USING (competicao_id)
                          LEFT JOIN partida p ON p.edicao_id = e.edicao_id WHERE k.slug = ? AND e.temporada = ? GROUP BY e.edicao_id""", (s, t)).fetchone()
        print(s, repr(t), "->", lab.get(t), "| banco:", r)
# regra nova: edições em que o nome começa por ano diferente de ano_inicio, sem '/', e ano_fim > ano_inicio (todas as 131)
print("\nedições do banco que a regra nova pega (temporada sem '/', 4 primeiros dígitos <> ano_inicio, ano_fim > ano_inicio):")
for r in db.execute("""SELECT k.slug, e.temporada, e.ano_inicio, e.ano_fim FROM edicao e JOIN competicao k USING (competicao_id)
                       WHERE instr(e.temporada, '/') = 0 AND substr(e.temporada, 1, 4) GLOB '[0-9][0-9][0-9][0-9]'
                       AND CAST(substr(e.temporada, 1, 4) AS INTEGER) <> e.ano_inicio AND e.ano_fim > e.ano_inicio"""):
    print("  ", r, "no site" if r[0] in slugs else "fora do site")
print("\ntemporadas com hífen nas competições do site:")
for r in db.execute("""SELECT k.slug, e.temporada, e.ano_inicio, e.ano_fim FROM edicao e JOIN competicao k USING (competicao_id) WHERE e.temporada LIKE '%-%'"""):
    if r[0] in slugs: print("  ", r)
