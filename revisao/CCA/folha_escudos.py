"""Folha de contato dos escudos dos clubes de usa-1, mex-1 e can-1 (ordem: mais temporadas primeiro). Saída: HTML no SCRATCH."""
import sqlite3, sys, json, re, html
sys.stdout.reconfigure(encoding="utf-8")
saida = sys.argv[1]
t = open("painel/index.html", encoding="utf-8").read()
esc = json.loads(re.search(r"const ESCUDOS = (\{.*?\});", t).group(1))
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
blocos = []
for slug in ["mex-1", "usa-1", "can-1"]:
    rows = db.execute("""select c.nome, (select codigo from pais where pais_id=c.pais_id), count(distinct cf.edicao_id) n from classificacao_final cf
        join edicao e using(edicao_id) join competicao co using(competicao_id) join clube c on c.clube_id=cf.clube_id where co.slug=?
        group by c.clube_id order by n desc""", (slug,)).fetchall()
    com = sum(1 for r in rows if r[0] in esc)
    print(slug, len(rows), "clubes;", com, "com escudo;", "sem:", [r[0] for r in rows if r[0] not in esc][:60])
    cel = "".join(f'<div class=c><img src="file:///C:/Users/guilhermecorrea/Downloads/Gui/GitHub/clube_analitico/painel/{esc[n]}"><span>{html.escape(n)} ({p}, {k})</span></div>'
                  for n, p, k in rows if n in esc)
    blocos.append(f"<h2>{slug}: {com} de {len(rows)} com escudo</h2><div class=g>{cel}</div>")
open(saida, "w", encoding="utf-8").write("<html><head><meta charset=utf-8><style>body{font:11px sans-serif;background:#fff}.g{display:flex;flex-wrap:wrap}.c{width:120px;height:92px;text-align:center;margin:2px;border:1px solid #ddd}.c img{width:56px;height:56px;object-fit:contain;display:block;margin:2px auto}</style></head><body>" + "".join(blocos) + "</body></html>")
