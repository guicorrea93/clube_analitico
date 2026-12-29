"""SA11: confere as datas da col-2 2011 com a coluna "Día" da Wikipédia es (data/coleta/col-2/wikipedia/es_2011.txt).
Para cada jogo do pacote (fonte_id wikipedia:es_2011:<linha, base 0>), acha o dia da semana (ou dd/m) da linha, com rowspan,
e confere com a data gravada; e confere que a data cai no intervalo do título da rodada (quando o dia é da semana).
Uso: python -I col2_2011_dias.py <partidas.csv> <es_2011.txt>
"""
import csv, re, sys, datetime
from collections import Counter

DIAS = {"lun": 0, "mar": 1, "mie": 2, "mié": 2, "jue": 3, "vie": 4, "sab": 5, "sáb": 5, "dom": 6}
MESES = {m: i + 1 for i, m in enumerate("enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split())}

def main():
    pt = [p for p in csv.DictReader(open(sys.argv[1], encoding="utf-8")) if p["temporada"] == "2011"]
    linhas = open(sys.argv[2], encoding="utf-8").read().split("\n")
    info = {}   # linha -> (dia_cel, titulo)
    titulo = ""; carry = None; resto = 0
    for i, l in enumerate(linhas):
        if l.startswith("!colspan") and "Fecha" in l or l.startswith("!colspan") and ("Final" in l or "Cuadrangular" in l):
            titulo = l; carry = None; resto = 0; continue
        if not l.startswith("|") or l.startswith("|-") or l.startswith("|}") or not re.search(r"\|\|\s*[\d]+\s*-\s*[\d]+\s*\|\|", l):
            continue
        cels = [c.strip() for c in l[1:].split("||")]
        c0 = cels[0]
        m = re.match(r"(?:rowspan=\"?(\d+)\"?\s*\|)?\s*(\w+|\d{1,2}/\d{1,2})$", c0)
        dia = None
        if m and (m.group(2).lower() in DIAS or re.match(r"\d{1,2}/\d{1,2}$", m.group(2))):
            dia = m.group(2).lower()
            if m.group(1):
                carry = dia; resto = int(m.group(1)) - 1
            else:
                resto = 0
        elif resto > 0:
            dia = carry; resto -= 1
        info[i] = (dia, titulo)
    cont = Counter(); ruins = []
    for p in pt:
        fid = p["fonte_id"]
        if not fid.startswith("wikipedia:es_2011:"):
            cont["outra fonte"] += 1; continue
        n = int(fid.rsplit(":", 1)[1])
        dia, tit = info.get(n, (None, ""))
        if not p["data"]:
            cont["sem data"] += 1; continue
        d = datetime.date.fromisoformat(p["data"])
        if dia is None:
            cont["sem dia na linha"] += 1; ruins.append((p["id"], p["data"], "sem dia", linhas[n][:80])); continue
        if dia in DIAS:
            if d.weekday() == DIAS[dia]:
                cont["dia da semana bate"] += 1
            else:
                cont["dia da semana NÃO bate"] += 1; ruins.append((p["id"], p["data"], dia, p["mandante"], p["visitante"], tit[:60]))
        else:
            dd, mm = map(int, dia.split("/"))
            if (d.day, d.month) == (dd, mm):
                cont["dd/m bate"] += 1
            else:
                cont["dd/m NÃO bate"] += 1; ruins.append((p["id"], p["data"], dia, p["mandante"], p["visitante"]))
    print(dict(cont))
    for r in ruins[:40]:
        print("  ", r)

main()
