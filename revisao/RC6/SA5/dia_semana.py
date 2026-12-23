"""RC6/SA5: dia da semana da data do pacote x o dia da semana que a RSSSF escreve no título da data ("[Nov 29, Sun]").
Para cada jogo com fonte rsssf:<página>:<linha>, procura na página os títulos com o mesmo mês e dia; se todos dão o
mesmo dia da semana e ele não bate com a data do pacote, marca (ano provavelmente errado). Só leitura.
Uso: python -I revisao/RC6/SA5/dia_semana.py arg-1 arg-2 arg-3"""
import csv, os, re, sys
from datetime import date
sys.stdout.reconfigure(encoding="utf-8")
MES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
DS = "Mon Tue Wed Thu Fri Sat Sun".split()
PASTAS = ["data/coleta/arg-1/rsssf", "data/coleta/arg-2/rsssf", "data/coleta/arg-3/rsssf"]
cache = {}


def titulos(pag):
    if pag in cache:
        return cache[pag]
    out = {}
    for d in PASTAS:
        p = os.path.join(d, pag + ".html")
        if os.path.exists(p):
            t = open(p, encoding="latin-1").read()
            for m in re.finditer(r"\[([A-Z][a-z]{2})\w*\.? (\d{1,2}),? ?(?:(\d{4}),? ?)?([A-Z][a-z]{2})[a-z]*\]", t):
                if m.group(1) in MES and m.group(4) in DS:
                    w = m.group(4)
                    if m.group(3):   # o título traz o ano: o dia da semana vem do próprio ano
                        try:
                            w = DS[date(int(m.group(3)), MES[m.group(1)], int(m.group(2))).weekday()] + "*"
                        except ValueError:
                            continue
                    out.setdefault((MES[m.group(1)], int(m.group(2))), set()).add(w)
            break
    cache[pag] = out
    return out


for slug in sys.argv[1:] or ["arg-1", "arg-2", "arg-3"]:
    n = ruins = 0
    L = []
    for p in csv.DictReader(open(f"data/coleta/{slug}/pacote/partidas.csv", encoding="utf-8")):
        m = re.search(r"rsssf:([\w-]+):\d+", p["fonte_id"])
        if not m or not p["data"]:
            continue
        t = titulos(m.group(1))
        y, mo, d = map(int, p["data"].split("-"))
        w = t.get((mo, d))
        if not w or len(w) != 1:
            continue
        n += 1
        ws = DS[date(y, mo, d).weekday()]
        w = next(iter(w))
        if w.endswith("*"):   # título com ano: não dá para comparar só o dia da semana do mesmo dia e mês
            continue
        if ws != w:
            ruins += 1
            certo = [a for a in (y - 1, y + 1) if DS[date(a, mo, d).weekday()] == w] if not (mo == 2 and d == 29) else []
            L.append(f"  {p['temporada']} | {p['fase']} | {p['data']} ({ws}) {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} "
                     f"{p['visitante']} | a página: [{mo:02d}-{d:02d}, {w}] -> ano {certo} | {p['fonte_id']}")
    print(f"== {slug}: {n} jogos com título de data com dia da semana; {ruins} com o dia da semana diferente")
    print("\n".join(L))
