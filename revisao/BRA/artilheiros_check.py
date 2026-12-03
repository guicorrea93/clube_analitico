"""Artilheiro de cada edição: banco (só leitura) x Futebol Nacional (resumo). Mostra as edições em que o nome ou os gols diferem.
Uso: python -I revisao/BRA/artilheiros_check.py <slug> [...]"""
import json, re, sqlite3, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from fn_temporada import temporada  # noqa: E402
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)


def k(s):
    return re.sub(r"[^a-z ]", "", unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower())


res = json.loads((AQUI / "fn_resumo.json").read_text(encoding="utf-8"))
for slug in sys.argv[1:]:
    fn = {temporada(slug, r["temporada"]): r["artilheiro"] for r in res[slug]["edicoes"]}
    n = ok = 0
    difs = []
    for t, eid in c.execute("select temporada, edicao_id from edicao e join competicao k using(competicao_id) where slug=? order by ano_inicio, edicao_id", (slug,)):
        art = c.execute("select jogador, gols from artilheiro where edicao_id=? order by gols desc", (eid,)).fetchall()
        f = fn.get(t)
        if not art or not f or f == "-":
            continue
        n += 1
        mg = re.search(r"(\d+)\s*gols?", f)
        gfn = int(mg[1]) if mg else None
        top = [a for a in art if a[1] == art[0][1]]
        nome_ok = any(any(p in k(f) for p in k(a[0]).split() if len(p) > 3) for a in top)
        if nome_ok and (gfn is None or gfn == art[0][1]):
            ok += 1
        else:
            difs.append(f"{t}: banco {[(a[0], a[1]) for a in top]} | FN {f}")
    print(f"== {slug}: {ok} de {n} batem")
    for d in difs:
        print("  ", d)
