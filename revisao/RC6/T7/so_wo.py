"""RC6/T7: os 6 valores só com W.O. (RC5-181): valor em 933b90a6 e os jogos do clube no ano olhado (todas as divisões do
país), com fase, placar, resultado_especial e observação. Só leitura."""
import json, subprocess, sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
CASOS = [("arg-1", "1925 Asociación", "foi", "Sportivo Barracas", 1926), ("arg-1", "1927", "veio", "Sportivo Barracas", 1926),
         ("bra-pr-1", "1918", "foi", "Acadêmica-PR", 1919), ("per-1", "1990", "foi", "FBC Aurora", 1991),
         ("per-1", "1992", "veio", "Unión Minas", 1991), ("tga-1", "2022", "foi", "Fasi moe Afi", 2023)]
def P(slug):
    s = subprocess.run(["git", "show", f"933b90a6:painel/dados/{slug}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
for slug, ed, campo, clube, ano in CASOS:
    D = P(slug); e = next(e for e in D["EDS"] if e["id"] == ed)
    k = [r[0] for r in e["tab"]].index(clube); v = e["mv"][k][0 if campo == "veio" else 1]
    pais, tipo, reg = db.execute("SELECT pais_id, tipo, regiao FROM competicao WHERE slug=?", (slug,)).fetchone()
    print(f"\n== {slug} {ed} {campo} {clube}: valor no painel = {v}")
    q = """SELECT k.slug, e.temporada, fa.nome, pa.data, m.nome, v.nome, pa.gols_mandante, pa.gols_visitante, pa.resultado_especial, substr(coalesce(pa.observacao,''),1,90)
           FROM partida pa JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id) JOIN fase fa ON fa.fase_id = pa.fase_id
           JOIN clube m ON m.clube_id = pa.mandante_id JOIN clube v ON v.clube_id = pa.visitante_id
           WHERE k.pais_id = ? AND k.tipo = ? AND coalesce(k.regiao,'') = coalesce(?, '') AND k.nivel IS NOT NULL AND e.ano_inicio = ? AND ? IN (m.nome, v.nome) ORDER BY pa.data"""
    rs = db.execute(q, (pais, tipo, reg if tipo == "estadual" else None, ano, clube)).fetchall()
    for r in rs: print("  ", r)
    cl = db.execute("""SELECT k.slug, e.temporada, f.posicao, f.jogos, f.pontos, f.situacao FROM classificacao_final f JOIN edicao e USING (edicao_id)
           JOIN competicao k USING (competicao_id) JOIN clube c USING (clube_id) WHERE k.pais_id=? AND e.ano_inicio=? AND c.nome=?""", (pais, ano, clube)).fetchall()
    print("   classificação:", cl)
