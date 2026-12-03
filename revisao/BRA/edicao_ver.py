"""Mostra uma edição do banco (só leitura): fases (ordem, nº de jogos, clubes), classificação final e os jogos de uma fase.
Uso: python -I revisao/BRA/edicao_ver.py <slug> <temporada> [fase para listar jogos]"""
import sqlite3, sys
sys.stdout.reconfigure(encoding="utf-8")
slug, temp = sys.argv[1], sys.argv[2]
fase_l = sys.argv[3] if len(sys.argv) > 3 else None
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
eid, camp, vice, obs = c.execute("select edicao_id, campeao_id, vice_id, e.observacao from edicao e join competicao k using(competicao_id) where slug=? and temporada=?", (slug, temp)).fetchone()
print(temp, "campeão", nome.get(camp), "vice", nome.get(vice), "| obs:", obs)
for fid, o, fn, tp in c.execute("select fase_id, ordem, nome, tipo from fase where edicao_id=? order by ordem", (eid,)):
    js = c.execute("select data, mandante_id, visitante_id, gols_mandante, gols_visitante, grupo, resultado_especial from partida where edicao_id=? and fase_id=? order by data", (eid, fid)).fetchall()
    cl = sorted({nome[x] for j in js for x in j[1:3]})
    print(f"  fase {o} {fn} [{tp}] jogos={len(js)} datas={js[0][0] if js else ''}..{js[-1][0] if js else ''} clubes={len(cl)} {cl if len(cl) <= 6 else ''}")
    if fase_l and fase_l.lower() in fn.lower():
        for j in js:
            print("     ", j[0], nome[j[1]], j[3], "x", j[4], nome[j[2]], j[5] or "", j[6] or "")
for r in c.execute("select posicao, clube_id, jogos, vitorias, empates, derrotas, gols_pro, gols_contra, pontos, situacao from classificacao_final where edicao_id=? order by posicao", (eid,)):
    print("   ", r[0], nome[r[1]], r[2:])
