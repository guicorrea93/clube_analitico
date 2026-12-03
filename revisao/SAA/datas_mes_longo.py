"""Jogos do bol-1 cuja data no banco não é a última data escrita na página da RSSSF antes do jogo, contando também as datas
com o nome do mês por extenso ("August 13"), que o leitor comum (rsssf_sul._DATA, mês com 3 a 5 letras) não reconhece.
Usa o texto da página como a coleta lê (coleta/bol-1/ler_rsssf.linhas), só leitura. Uso: python -I revisao/SAA/datas_mes_longo.py"""
import sys, re, sqlite3, datetime
from collections import Counter, defaultdict
sys.path[:0] = ["coleta/bol-1", "coleta/comum-sulamerica"]
import ler_rsssf, rsssf_sul
MES = {m: i + 1 for i, m in enumerate("january february march april may june july august september october november december".split())}
RX = re.compile(r"^\s*[\[(]?\s*(?:[a-z]+day,?\s+)?([a-z]+)\.?\s+(\d{1,2})\b", re.I)
def data_linha(l):
    s = l.strip()
    if not s or len(s) > 40: return None
    m = RX.match(s)
    if m and m.group(1).lower()[:3] in [k[:3] for k in MES]:
        mes = [v for k, v in MES.items() if k.startswith(m.group(1).lower()[:3])][0]
        if not re.search(r"\d\s*-\s*\d", s): return (mes, int(m.group(2)))
    return None
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
cache = {}
res = defaultdict(Counter); ex = defaultdict(list)
for temp, data, fid, m, v, gm, gv, fase in c.execute("""select e.temporada, p.data, p.fonte_id, p.mandante_id, p.visitante_id, p.gols_mandante,
        p.gols_visitante, f.nome from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f on f.fase_id=p.fase_id
        where co.slug='bol-1' and p.fonte_id like 'rsssf:bol9%' order by p.partida_id"""):
    pag = fid.split(":")[1]; n = int(re.match(r"\d+", fid.split(":")[2]).group())
    if pag not in cache:
        L = ler_rsssf.linhas(pag); cur = None; ult = []
        for l in L:
            d = data_linha(l)
            if d: cur = d
            ult.append(cur)
        cache[pag] = ult
    d = cache[pag][n] if n < len(cache[pag]) else None
    if d is None: res[temp]["página sem data antes"] += 1; continue
    if not data: res[temp]["banco sem data"] += 1; ex[temp].append(f"{fase}: {nome[m]} {gm}-{gv} {nome[v]} banco=- página={d[0]:02d}-{d[1]:02d} ({fid})"); continue
    if (int(data[5:7]), int(data[8:10])) == d: res[temp]["igual"] += 1
    else:
        res[temp]["diferente"] += 1; ex[temp].append(f"{fase}: {nome[m]} {gm}-{gv} {nome[v]} banco={data} página={d[0]:02d}-{d[1]:02d} ({fid})")
for t in sorted(res):
    print(t, dict(res[t]))
    for x in ex[t][:6]: print("   ", x)
