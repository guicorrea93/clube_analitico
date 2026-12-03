"""Apelidos (clube_nome) suspeitos dos clubes das 4 competições: nenhuma palavra em comum com o nome ou a cidade do clube."""
import re, sqlite3, unicodedata
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def toks(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return {t for t in re.findall(r"[a-z]{4,}", s)}
GEN = {"club", "sport", "sportowy", "klub", "fotbal", "futbal", "spartak", "dynamo", "lokomotive", "lokomotiva", "lokomotiv", "stahl", "motor",
       "chemie", "turbine", "rotation", "empor", "aktivist", "vorwarts", "einheit", "wismut", "praha", "prague", "praga"}
for slug in ["gdr-1", "tch-1", "cze-1", "pol-1"]:
    ids = [r[0] for r in c.execute("""select distinct clube_id from classificacao_final cf join edicao e using(edicao_id)
        join competicao co using(competicao_id) where co.slug=?""", (slug,))]
    for cid in ids:
        nome, cidade = c.execute("select nome, cidade from clube where clube_id=?", (cid,)).fetchone()
        base = toks(nome) | toks(cidade)
        for ap, fo, a0, a1 in c.execute("select nome, fonte, ano_inicio, ano_fim from clube_nome where clube_id=?", (cid,)):
            t = toks(ap) - GEN
            if t and not (t & base):
                print(slug, "|", nome, "|", ap, "|", fo, a0, a1)
