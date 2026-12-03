"""PN4: checagem automática dos dados do painel (painel/dados/<slug>.js) nas 100 competições.

Só lê. Saída em revisao/PN4/checar_dados_saida.txt (e um resumo por competição em checar_dados_resumo.csv).
Uso, na raiz do projeto: python -I revisao/PN4/checar_dados.py
"""
import csv
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from carregar import RAIZ, carregar, comps  # noqa: E402

SAI = Path(__file__).parent
DB = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)

INGLES = re.compile(r"\b(round|group|stage|finals|semi-finals?|quarter-?finals?|play-?offs?|relegation|championship|league|"
                    r"first|second|third|match|replay|qualifying|preliminary|knockout|winners|losers|section|pool|"
                    r"cup|promotion|series|table|top six|bottom|regular season|phase|north|south|east|west|tournament|"
                    r"poule|poules|groupe|tour|aller|retour|ronda|cuadrangular|hexagonal|octogonal|torneo|liguilla)\b", re.I)
ORDEM_MM = ["oitavas", "quartas", "semifinal", "final"]


def nivel_mm(nome):
    n = nome.lower()
    if n.startswith("desempate"):
        return None
    for k, x in enumerate(ORDEM_MM):
        if re.match(rf"^{x}\b", n) or n == x:
            return k
    return None


def main():
    out = []
    resumo = []
    p = lambda *a: out.append(" ".join(str(x) for x in a))
    tot = Counter()
    for C in comps():
        s = C["s"]
        D = carregar(s)
        EDS, ED = D["EDS"], D["ED"]
        tipo = D["CONF"]["tipo"]
        pontos_db = {}
        for temp, clube, pts, aj in DB.execute(
                """SELECT e.temporada, cl.nome, f.pontos, f.ajuste_pontos FROM classificacao_final f JOIN edicao e USING (edicao_id)
                   JOIN competicao k USING (competicao_id) JOIN clube cl USING (clube_id) WHERE k.slug = ?""", (s,)):
            pontos_db[(temp, clube)] = pts
        achados = defaultdict(list)
        if len(EDS) != len(ED):
            achados["ED_x_EDS"].append(f"ED {len(ED)} x EDS {len(EDS)}")
        # mesmo ano com mais de uma edição: a ordem
        por_ano = defaultdict(list)
        for e in EDS:
            por_ano[e["ano"]].append(e["id"])
        for a, ids in por_ano.items():
            if len(ids) > 1:
                achados["mesmo_ano"].append(f"{a}: {' > '.join(ids)}")
        for k, e in enumerate(EDS):
            ed = ED[k] if k < len(ED) else {}
            t = e["tab"]
            tp = [r for r in t if r[1] is not None]
            fora = [r[0] for r in t if r[1] is None]
            if fora:
                achados["fora_tabela"].append(f"{e['id']}: {', '.join(fora)}")
            if not t:
                achados["sem_tabela"].append(e["id"])
                continue
            # campeão
            camp = ed.get("campeao")
            if e.get("of"):
                if not any(r[0] == e["of"] for r in tp):
                    achados["campeao_oficial_fora_da_tabela"].append(f"{e['id']}: campeão oficial {e['of']} não está na tabela; 1º da tabela: {tp[0][0] if tp else '-'} (o pódio do Por campeonato mostra o 1º da tabela)")
                else:
                    achados["campeao_oficial_nao_1o"].append(f"{e['id']}: {e['of']} campeão, 1º da tabela {tp[0][0]}")
            elif camp and tp and camp != tp[0][0] and camp not in (e.get("co") or []):
                achados["campeao_ED_dif_tabela"].append(f"{e['id']}: História {camp} x 1º tabela {tp[0][0]}")
            # posições
            poss = [r[1] for r in tp]
            rep = [x for x, n in Counter(poss).items() if n > 1]
            if rep and not e.get("co"):
                achados["posicao_repetida"].append(f"{e['id']}: {rep[:5]}")
            # números
            for r in tp:
                c, pos, J, V, E_, Dd, GP, GC = r[:8]
                parcial = len(r) > 10 and r[10]
                if parcial:
                    continue
                if V + E_ + Dd != J:
                    achados["VED_dif_J"].append(f"{e['id']} {c}: {J} J, {V}/{E_}/{Dd}")
                if J == 0 and e["j"]:
                    achados["zero_jogos"].append(f"{e['id']} {c}")
                pts = e["pv"] * V + e.get("pe", 1) * E_ + e.get("pd", 0) * Dd + (r[8] or 0) if e["pv"] else None
                if pts is not None and pts < 0:
                    achados["pontos_negativos"].append(f"{e['id']} {c}: {pts}")
                pdb = pontos_db.get((e["id"], c))
                semPts = e["mata"] or len(e["disputa"]) > 1
                if pts is not None and pdb is not None and pts != pdb and not semPts:
                    achados["pontos_painel_x_banco"].append(f"{e['id']} {c}: painel {pts} x banco {pdb}")
            # soma de gols da tabela completa
            if tp and all(not (len(r) > 10 and r[10]) for r in tp) and not e.get("inc"):
                gp, gc = sum(r[6] for r in tp), sum(r[7] for r in tp)
                if gp != gc:
                    achados["GP_dif_GC"].append(f"{e['id']}: GP {gp} x GC {gc}")
            # fases
            for g in e["grupos"]:
                if INGLES.search(g) and not re.match(r"^Rodada \d+$", g):
                    achados["fase_em_ingles"].append(f"{e['id']}: {g}")
            nv = [(nivel_mm(g), g) for g in e["grupos"]]
            nv = [x for x in nv if x[0] is not None]
            for a, b in zip(nv, nv[1:]):
                if b[0] < a[0]:
                    achados["fase_fora_de_ordem"].append(f"{e['id']}: '{a[1]}' antes de '{b[1]}'")
            if len(set(e["grupos"])) != len(e["grupos"]):
                achados["fase_repetida"].append(f"{e['id']}: {e['grupos']}")
            # jogos
            if e["j"] == 0:
                achados["edicao_sem_jogos(info)"].append(e["id"])
            for x in e["jogos"]:
                if x[1] == x[2]:
                    achados["clube_contra_ele_mesmo"].append(f"{e['id']}: {t[x[1]][0]}")
            # liga em copa e vice-versa
            if tipo == "copa" and e.get("cor"):
                achados["copa_com_corrida"].append(e["id"])
            # mv sem sentido
            mv = e.get("mv")
            if mv and len(mv) != len(t):
                achados["mv_tamanho"].append(e["id"])
        # títulos por estado
        uf = D["CUR"]["campeoes"].get("uf") or []
        for nome_uf, n, cl in uf:
            if not nome_uf or "?" in nome_uf or len(nome_uf) < 2:
                achados["titulos_por_estado_estranho"].append(f"{nome_uf!r}: {cl}")
        if uf and s[:3] != "bra":
            achados["titulos_por_estado_em_liga_estrangeira"].append(", ".join(f"{u} ({n})" for u, n, _ in uf[:6]) + (" ..." if len(uf) > 6 else ""))
        # nomes de clube estranhos
        for c in D["PART"]:
            if re.search(r"[?�]|^\s|\s$|\s{2}|\bnan\b|None", c):
                achados["nome_clube_estranho"].append(c)
        # textos que dizem "a hoje" em liga que acabou
        ultimo = EDS[-1]["ano"]
        if ultimo < 2024 and "a hoje" in D["TX"]["pt-info"]:
            achados["texto_a_hoje_em_liga_extinta"].append(D["TX"]["pt-info"])
        p(f"\n=== {s} ({C['nome']}) · {len(EDS)} edições · tipo {tipo}")
        for k, v in achados.items():
            tot[k] += len(v)
            p(f"  [{k}] {len(v)}")
            for x in v[:40]:
                p("     ", x)
            if len(v) > 40:
                p(f"      ... mais {len(v) - 40}")
        resumo.append({"slug": s, "edicoes": len(EDS), **{k: len(v) for k, v in achados.items()}})
    p("\n=== TOTAIS")
    for k, n in tot.most_common():
        p(f"  {k}: {n}")
    (SAI / "checar_dados_saida.txt").write_text("\n".join(out), encoding="utf-8")
    chaves = ["slug", "edicoes"] + [k for k, _ in tot.most_common()]
    with open(SAI / "checar_dados_resumo.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, chaves, restval=0)
        w.writeheader()
        w.writerows(resumo)
    print("\n".join(out[-40:]))


if __name__ == "__main__":
    main()
