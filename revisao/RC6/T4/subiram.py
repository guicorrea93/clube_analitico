"""RC6 T4: nas 2ªs da Oceania, quem a fonte diz que subiu (situação 'acesso') e não aparece em 'Subiram para a 1ª' do painel
(regra de participantes() do index.html). Só leitura."""
import json, sqlite3, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R = Path(__file__).resolve().parents[3]
d = sqlite3.connect(f"file:{R/'db'/'futebol.db'}?mode=ro", uri=True)
q = """select c.nome, x.situacao from classificacao_final x join edicao e using(edicao_id) join competicao k using(competicao_id) join clube c using(clube_id) where k.slug=? and e.temporada=?"""
qj = """select distinct c.nome from partida p join edicao e using(edicao_id) join competicao k using(competicao_id) join clube c on c.clube_id in (p.mandante_id,p.visitante_id) where k.slug=? and e.ano_inicio=?"""
for s in ["nzl-2", "fij-2", "tah-2", "van-2", "sam-2", "asa-2", "tga-2"]:
    t = (R/'painel'/'dados'/f'{s}.js').read_text(encoding='utf-8'); P = json.loads(t[t.index('=')+1:].strip().rstrip(';'))
    um = s[:3] + "-1"
    for e in P["EDS"]:
        nt = [x[0] for x in e["tab"]]; mv = e.get("mv") or [[None, None]] * len(nt)
        foi = {}
        for k, c in enumerate(nt):
            f = mv[k][1]
            if e.get("ac") and f and f < 2 and c not in e["ac"]:
                f = 2
            foi[c] = f
        sit = dict(d.execute(q, (s, e["id"])).fetchall())
        for c, si in sit.items():
            if si == "acesso" and not (foi.get(c) and foi[c] < 2):
                jogou = c in {r[0] for r in d.execute(qj, (um, e["ano"] + 1))}
                print(s, e["id"], c, "situação acesso; painel foi =", foi.get(c), "| jogou a", um, e["ano"] + 1, "nos jogos:", jogou)
