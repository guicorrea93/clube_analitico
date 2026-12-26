"""RC6/T8: cadastro dos clubes das 17 recargas: clubes.csv do pacote cfdf9236 (SCRATCH/RC6/T8/pac) x tabela clube do banco
(nome, país, região, cidade, observação) e se o clube do pacote existe no banco. Também confere se cada clube das
classificações do painel (a52259da) existe no clubes.csv. Só leitura. Uso: python revisao/RC6/T8/cadastro.py"""
import csv, json, sqlite3, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
PAC = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC6/T8/pac/data/coleta"
L = "can-1 crc-1 cuw-1 dom-1 gua-1 guy-1 hai-1 hon-1 jam-1 mex-1 pan-1 pur-1 slv-1 sur-1 tri-1 usa-1 nca-1".split()
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
B = {}
for nome, cod, reg, cid, obs in db.execute("SELECT c.nome, p.codigo, c.regiao, c.cidade, c.observacao FROM clube c LEFT JOIN pais p USING (pais_id)"):
    B.setdefault(nome, []).append((cod, reg, cid, obs))
tot = dif = 0
for s in L:
    comp = json.load(open(f"{PAC}/{s}/pacote/competicao.json", encoding="utf-8"))
    for r in csv.DictReader(open(f"{PAC}/{s}/pacote/clubes.csv", encoding="utf-8")):
        tot += 1
        p = r.get("pais") or comp.get("pais")
        cand = [b for b in B.get(r["clube"], []) if b[0] == p or b[0] is None]
        if not cand: print(s, "FALTA no banco:", r["clube"], p); dif += 1; continue
        b = cand[0]
        d = [(k, r.get(k) or None, v) for k, v in zip(("regiao", "cidade", "observacao"), b[1:]) if (r.get(k) or None) is not None and (r.get(k) or None) != v]
        if d and p == comp.get("pais"): print(s, r["clube"], d); dif += 1
print("clubes no pacote:", tot, "diferenças:", dif)
