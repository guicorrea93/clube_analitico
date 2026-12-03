"""Mostra fases, jogos e classificação de uma edição no banco (só leitura).
Uso: python -I revisao/SAA/ver_edicao.py <slug> <temporada> [fase_substr] [--class]"""
import sqlite3, sys

c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
slug, temp = sys.argv[1], sys.argv[2]
filtro = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else ""
nome = dict(c.execute("select clube_id, nome from clube"))
e = c.execute("""select e.edicao_id, e.temporada, e.campeao_id, e.vice_id, e.observacao from edicao e join competicao co using(competicao_id)
                 where co.slug=? and e.temporada=?""", (slug, temp)).fetchone()
cols = [r[1] for r in c.execute("pragma table_info(edicao)")]
print("edição", e[1], "campeão", nome.get(e[2]), "vice", nome.get(e[3]))
print("obs:", e[4])
for fid, o, fn, ft in c.execute("select fase_id, ordem, nome, tipo from fase where edicao_id=? order by ordem", (e[0],)).fetchall():
    if filtro and filtro.lower() not in fn.lower():
        continue
    js = c.execute("""select data, coalesce(grupo,''), coalesce(rodada,''), mandante_id, visitante_id, gols_mandante, gols_visitante,
                      penaltis_mandante, penaltis_visitante, coalesce(resultado_especial,''), coalesce(fonte,''), coalesce(observacao,'')
                      from partida where fase_id=? order by data, partida_id""", (fid,)).fetchall()
    print(f"== {o} {fn} ({ft}) {len(js)} jogos")
    if filtro or len(js) <= 40:
        for j in js:
            pen = f" pen {j[7]}-{j[8]}" if j[7] is not None else ""
            print(f"  {j[0]} {j[1]:>8} r{j[2]:<3} {nome[j[3]]} {j[5]}-{j[6]} {nome[j[4]]}{pen} {j[9]} [{j[10][:30]}] {j[11][:80]}")
if "--class" in sys.argv:
    for r in c.execute("""select posicao, clube_id, jogos, vitorias, empates, derrotas, gols_pro, gols_contra, pontos, coalesce(fonte,''), coalesce(observacao,'')
                          from classificacao_final where edicao_id=? order by posicao""", (e[0],)):
        print(f"  {r[0]:>3} {nome[r[1]]:<28} {r[2]} {r[3]} {r[4]} {r[5]} {r[6]}-{r[7]} {r[8]} [{r[9][:40]}] {r[10][:60]}")
