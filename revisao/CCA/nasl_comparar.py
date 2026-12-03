"""NASL: classificação do banco (J V E D GP GC PTS) x tabelas da Wikipédia en (temporada). Casa por nome."""
import json, re, sys, sqlite3, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
def n(s): return re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().replace("(nasl)", ""))
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
for ano in sys.argv[1:]:
    t = json.load(open(f"data/cache/revisao/CCA/en_nasl_{ano}.json", encoding="utf-8"))["parse"]["wikitext"]["*"]
    wiki = {}
    # formato de tabela: |-\n|1||[[Team]]||GP||W||L||... ou linhas separadas
    for row in t.split("|-"):
        r = re.sub(r"<ref.*?</ref>|<ref[^>]*/>", "", row, flags=re.S)
        m = re.search(r"\[\[([^\]|]*)(?:\|([^\]]*))?\]\]", r)
        nums = re.findall(r"(?:\|\||\n\|)\s*'*(\d{1,3})'*\s*(?=\|\||\n|$)", r)
        if m and len(nums) >= 6:
            wiki.setdefault(n(m.group(2) or m.group(1)), (m.group(2) or m.group(1), nums))
    eid = db.execute("select edicao_id from edicao e join competicao c using(competicao_id) where c.slug='usa-1' and e.temporada=?", (ano,)).fetchone()[0]
    ok = dif = sem = 0
    for nome, j, v, e, d, gp, gc, pts in db.execute("select c.nome, cf.jogos, cf.vitorias, cf.empates, cf.derrotas, cf.gols_pro, cf.gols_contra, cf.pontos from classificacao_final cf join clube c using(clube_id) where edicao_id=?", (eid,)):
        k = n(nome)
        w = next((x for kk, x in wiki.items() if k == kk or k in kk or kk in k), None)
        if not w: sem += 1; print("  sem par:", nome); continue
        nums = list(map(int, w[1]))
        if pts in nums and gp in nums and gc in nums and v in nums: ok += 1
        else: dif += 1; print("  DIF", ano, nome, (j, v, e, d, gp, gc, pts), "wiki", w)
    print(f"NASL {ano}: iguais {ok}, diferentes {dif}, sem par {sem}")
