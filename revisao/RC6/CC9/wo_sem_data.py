"""RC6/CC9: jogos sem data e sem a nota 'data entre' cujo cabeçalho de rodada na página tem data.
Uso: python -I revisao/RC6/CC9/wo_sem_data.py  (lê as páginas da RSSSF da coleta; só leitura)"""
import csv, re, sys
sys.stdout.reconfigure(encoding="utf-8")
for slug in ("atg-1", "vin-1"):
    cache = {}
    n = 0
    for j in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
        if j["data"] or "data entre" in j["observacao"] or not j["fonte_id"].startswith("rsssf:"):
            continue
        _, pag, lin = j["fonte_id"].split(":")
        if pag not in cache:
            try:
                cache[pag] = open(f"data/coleta/{slug}/rsssf/{pag}.html", "rb").read().decode("cp1252", "ignore").splitlines()
            except FileNotFoundError:
                cache[pag] = []
        t = cache[pag]
        i = int(lin) - 1
        cab = ""
        for k in range(i, max(-1, i - 40), -1):
            if k < len(t) and re.search(r"\[(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)", t[k]) and k != i:
                cab = t[k].strip(); break
            if k < len(t) and k != i and not t[k].strip():
                pass
        linha = t[i].strip() if i < len(t) else ""
        if cab and re.search(r"\d\s*[-,]\s*\d|-(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)", cab):
            n += 1
            print(slug, j["temporada"], j["mandante"], "x", j["visitante"], j["resultado_especial"], "|", linha[:60], "| cab:", cab[:50])
    print(slug, "total:", n)
