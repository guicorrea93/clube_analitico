"""RC6/CC10: linhas de data com intervalo ou dois dias (sem "?") nas páginas x jogos logo abaixo, no pacote atual.
O número de linha do fonte_id tem deslocamento variável; o jogo é achado pela página, pelo placar e pela linha mais
próxima (até 8 linhas). Uso: python revisao/RC6/CC10/intervalos.py <slug> [<slug>...]"""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
RX = re.compile(r"\[(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) ?\d{1,2} ?([,.-]|or|&) ?(\d{1,2}|[A-Z][a-z]{2} ?\d{1,2})\]")
PL = re.compile(r"\s(\d{1,2})-(\d{1,2})\s")
for slug in sys.argv[1:]:
    js = list(csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")))
    por = {}
    for j in js:
        for f in j["fonte_id"].split():
            if f.startswith("rsssf:"):
                _, pg, n = f.split(":")
                por.setdefault(pg, []).append((int(n), j))
    tot = com = sem = 0; falta = []
    for pg in sorted(por):
        try:
            L = open(f"data/coleta/{slug}/rsssf/{pg}.html", encoding="utf-8", errors="replace").read().splitlines()
        except FileNotFoundError:
            continue
        usados = set()
        for i, lin in enumerate(L, 1):
            if not RX.search(lin):
                continue
            k = i + 1
            while k <= len(L) and L[k - 1].strip() and not L[k - 1].strip().startswith("[") and not re.match(r"\s*(Round|<)", L[k - 1]):
                m = PL.search(" " + L[k - 1] + " ")
                if m:
                    cands = [(abs(n - k), n, j) for n, j in por[pg] if (j["gols_mandante"], j["gols_visitante"]) == m.groups() and abs(n - k) <= 8 and id(j) not in usados]
                    if cands:
                        _, n, j = min(cands, key=lambda x: x[0])
                        usados.add(id(j)); tot += 1
                        if "data entre" in j["observacao"]:
                            com += 1
                        else:
                            sem += 1
                            falta.append(f"{pg}:{i} {lin.strip()[:24]} -> {j['temporada']} {j['data'] or '(sem data)'} {j['mandante']} {j['gols_mandante']}-{j['gols_visitante']} {j['visitante']} | {j['observacao'][:50]}")
                k += 1
    print(f"{slug}: jogos (com placar) sob linha de intervalo {tot}; com 'data entre' {com}; sem {sem}")
    for x in falta:
        print("   ", x)
