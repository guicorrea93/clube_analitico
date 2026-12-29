# RC6 / OC11: os jogos do pacote (16520fc98) que ficam debaixo das linhas que o re.sub novo muda (saída de oc11_virgula.py).
# Só leitura. python -I revisao/RC6/OC11/oc11_virgula_jogos.py
import re, sys
sys.path.insert(0, "revisao/RC6/OC11")
import oc11_datas as D
mud = {}
for l in open("revisao/RC6/OC11/oc11_virgula_saida.txt", encoding="utf-8"):
    m = re.match(r"(\S+) (\S+) l\.(\d+): (.*)", l)
    if m: mud.setdefault(m.group(1), set()).add((m.group(2), int(m.group(3))))
for slug in ["cok-1", "tga-1", "sam-1", "sol-1", "png-1", "van-1", "van-2", "asa-1"]:
    n = 0
    for p in D.ler(slug, D.CUR):
        ref = next((r for r in p["fonte_id"].split("|") if r.startswith("rsssf:")), None)
        if not ref or ref.count(":") != 2: continue
        _, stem, k = ref.split(":")
        ls = D.pagina(slug, stem)
        if not ls: continue
        k = int(k)
        # o cabeçalho mais perto acima (até 40 linhas), sem pular para outro bloco
        for j in range(k, max(-1, k - 40), -1):
            if (stem, j) in mud.get(slug, set()):
                n += 1
                print(f"{slug} {p['id']} {p['data'] or '-'} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | {stem} l.{k} sob l.{j} {ls[j].strip()[:40]!r} | obs {p['observacao'][:90]!r}")
                break
            if j < k and D.DATA_EM.search(ls[j]) and len(ls[j].strip()) < 90:
                break
    print(f"== {slug}: {n}")
