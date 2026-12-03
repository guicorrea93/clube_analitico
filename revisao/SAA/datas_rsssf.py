"""Confere a data de cada jogo do banco com a última data escrita antes da linha do jogo na página da RSSSF
(fonte_id 'rsssf:<pagina>:<linha>'). Reconhece "[Jul 30]", "July 30", "Jul 30", "30 July", "(Jul 30)".
Uso: python -I revisao/SAA/datas_rsssf.py <slug> [temporada...]"""
import html, re, sqlite3, sys, os
from collections import Counter, defaultdict

slug = sys.argv[1]
temps = sys.argv[2:]
MES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
RX = [re.compile(r"^\s*\[?\(?\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\b", re.I),
      re.compile(r"^\s*\[?\(?\s*(\d{1,2})\s+(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b", re.I)]


def linhas(pag):
    f = f"data/coleta/{slug}/rsssf/{pag}.html"
    b = open(f, "rb").read()
    if b[1:2] == b"\x00" or b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        t = b.decode("utf-16", "replace")
    else:
        t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\x00", "")
    return t.splitlines()


cache = {}
def data_antes(pag, n):
    if pag not in cache:
        L = linhas(pag)
        ult = [None] * (len(L) + 2)
        cur = None
        for i, l in enumerate(L, 1):
            for k, rx in enumerate(RX):
                m = rx.match(l)
                if m and len(l.strip()) < 40:
                    a, b = m.groups()
                    mes, dia = (MES[a[:3].lower()], int(b)) if k == 0 else (MES[b[:3].lower()], int(a))
                    cur = (mes, dia)
                    break
            ult[i] = cur
        cache[pag] = ult
    u = cache[pag]
    return u[n] if n < len(u) else None


c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
q = """select e.temporada, p.data, p.fonte_id, p.mandante_id, p.visitante_id, p.gols_mandante, p.gols_visitante, f.nome
       from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f on f.fase_id=p.fase_id
       where co.slug=? and p.fonte_id like 'rsssf:%'"""
res = defaultdict(Counter)
exemplos = defaultdict(list)
for temp, data, fid, m, v, gm, gv, fase in c.execute(q, (slug,)):
    if temps and temp not in temps:
        continue
    pag, n = fid.split(":")[1], int(re.match(r"\d+",fid.split(":")[2]).group())
    d = data_antes(pag, n)
    if d is None:
        res[temp]["sem data na página"] += 1
        continue
    if not data:
        res[temp]["sem data no banco, página tem"] += 1
        exemplos[temp].append(f"{fase}: {nome[m]} {gm}-{gv} {nome[v]} banco=None página={d[0]:02d}-{d[1]:02d} ({fid})")
        continue
    mm, dd = int(data[5:7]), int(data[8:10])
    if (mm, dd) == d:
        res[temp]["igual"] += 1
    else:
        res[temp]["diferente"] += 1
        exemplos[temp].append(f"{fase}: {nome[m]} {gm}-{gv} {nome[v]} banco={data} página={d[0]:02d}-{d[1]:02d} ({fid})")
tot = Counter()
for t in res:
    tot.update(res[t])
    if res[t]["diferente"] or res[t]["sem data no banco, página tem"]:
        print(t, dict(res[t]))
        for x in exemplos[t][:4]:
            print("   ", x)
print("TOTAL", dict(tot))
