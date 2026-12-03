"""CL4: pares de clubes da mesma cidade que nunca jogaram juntos numa edição, mas estavam ativos no MESMO ano em
competições diferentes do banco (ex.: um no estadual e outro na Série B no mesmo ano) — sinal de cadastro duplicado.
Só leitura."""
import sys, sqlite3, collections, unicodedata, difflib
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
def k(s):
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower().strip()
info = {cid: (n, p, ci, r) for cid, n, p, ci, r in c.execute("select clube_id, nome, pais_id, cidade, regiao from clube")}
eds = collections.defaultdict(set); anos = collections.defaultdict(lambda: collections.defaultdict(set))
for cid, eid, slug, a in c.execute("""select x.cid, e.edicao_id, k.slug, e.ano_inicio from (select edicao_id, mandante_id cid from partida union select edicao_id, visitante_id from partida
     union select edicao_id, clube_id from classificacao_final) x join edicao e using(edicao_id) join competicao k using(competicao_id)"""):
    eds[cid].add(eid); anos[cid][a].add(slug)
porcid = collections.defaultdict(list)
for cid, (n, p, ci, r) in info.items():
    if ci and anos[cid]:
        porcid[(p, k(ci))].append(cid)
out = []
for (p, ci), ids in porcid.items():
    for a in range(len(ids)):
        for b in range(a + 1, len(ids)):
            i, j = ids[a], ids[b]
            if eds[i] & eds[j]:
                continue
            comum = sorted(set(anos[i]) & set(anos[j]))
            # ano em que os dois jogaram, mas em competições diferentes
            if not comum:
                continue
            sim = difflib.SequenceMatcher(None, k(info[i][0]), k(info[j][0])).ratio()
            out.append((sim, p, ci, i, j, comum))
out.sort(reverse=True)
for sim, p, ci, i, j, comum in out:
    if sim < 0.5:
        continue
    fi = ", ".join(f"{a}:{'/'.join(sorted(anos[i][a]))}" for a in comum[:4])
    fj = ", ".join(f"{a}:{'/'.join(sorted(anos[j][a]))}" for a in comum[:4])
    print(f"{sim:.2f} [{p}] {ci}: {i} {info[i][0]} x {j} {info[j][0]} | anos em comum {len(comum)}: {fi} || {fj}")
