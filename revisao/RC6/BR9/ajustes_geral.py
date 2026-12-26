"""BR9: os ajustes de pontos tirados da 'classificação geral da página' (punicoes.py) nos 14 estaduais antigos.
Para cada um, os pontos do clube por fase (jogos do pacote). Suspeito: o ajuste negativo é igual aos pontos de uma fase de
mata-mata ou de uma fase final (a tabela geral da página repetiu os pontos de uma fase só, como o SP 2008)."""
import csv, re, collections, sys

SLUGS = ["sp", "rj", "mg", "rs", "pr", "sc", "ba", "pe", "ce", "go", "pa", "am", "al", "mt"]
out = []
for uf in SLUGS:
    slug = f"bra-{uf}-1"
    log = open(f"docs/coleta/{slug}.md", encoding="utf-8").read().splitlines()
    ano = None
    casos = []
    for l in log:
        m = re.match(r"^### (\S.*)$", l)
        if m:
            ano = m.group(1).strip()
        m = re.match(r"^- classificação geral da página: (.+?) ([+-]\d+) ponto\(s\) no total", l)
        if m:
            casos.append((ano, m.group(1), int(m.group(2)), l))
    if not casos:
        continue
    pv = {r["temporada"]: int(r["pontos_vitoria"] or 2) for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/edicoes.csv", encoding="utf-8"))}
    tipos = {(r["temporada"], r["fase"]): r["tipo"] for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/fases.csv", encoding="utf-8"))}
    jogos = collections.defaultdict(list)
    for r in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
        jogos[r["temporada"]].append(r)
    for ano, clube, d, l in casos:
        p = pv.get(ano, 2)
        por_fase = collections.Counter()
        for r in jogos.get(ano, []):
            if clube not in (r["mandante"], r["visitante"]):
                continue
            esp = r["resultado_especial"]
            if esp in ("n/p", "abd", "anl"):
                continue
            gm, gv = r["gols_mandante"], r["gols_visitante"]
            casa = r["mandante"] == clube
            if esp == "awd" or esp == "":
                if gm == "" or gv == "":
                    # vitória sem placar: quem venceu está na observação
                    ob = r["observacao"]
                    venc = re.search(r"vitória do (.+?)(?:[;(]|$)", ob)
                    if venc and venc.group(1).strip() == clube:
                        por_fase[r["fase"]] += p
                    continue
                a, b = (int(gm), int(gv)) if casa else (int(gv), int(gm))
                por_fase[r["fase"]] += p if a > b else 1 if a == b else 0
            elif esp == "emp":
                por_fase[r["fase"]] += 1
        susp = [f for f, x in por_fase.items() if d < 0 and x == -d and tipos.get((ano, f)) != "liga"]
        out.append(f"{slug} {ano} {clube} {d:+d}: pontos por fase {dict(por_fase)}; tipos {[(f, tipos.get((ano, f))) for f in por_fase]}"
                   + (f"  <<< SUSPEITO: igual aos pontos de {susp}" if susp else ""))
open("revisao/RC6/BR9/ajustes_geral_saida.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
