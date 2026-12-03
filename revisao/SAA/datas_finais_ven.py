"""ven-1 / bol-1: data dos jogos de fases decisivas (Final, Semifinal, Desempate, Liguilla) x a última data escrita antes do jogo
na página da RSSSF, contando os colchetes que abrem numa linha e fecham na outra ("First Leg [May 6, Estadio...;").
Usa coleta/<slug>/ler_rsssf.linhas (só leitura). Uso: python -I revisao/SAA/datas_finais_ven.py <slug> [todas]"""
import sys, re, sqlite3
slug = sys.argv[1]; todas = "todas" in sys.argv
sys.path[:0] = [f"coleta/{slug}", "coleta/comum-sulamerica"]
import ler_rsssf
MES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
RX1 = re.compile(r"\[\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\b", re.I)
RX2 = re.compile(r"^\s*[\[(]?\s*(?:[a-z]+day,?\s+)?(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\s*[\])]?\s*$", re.I)
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
cache = {}
n_ok = n_dif = 0
for temp, data, fid, m, v, gm, gv, fase in c.execute(f"""select e.temporada, p.data, p.fonte_id, p.mandante_id, p.visitante_id, p.gols_mandante,
        p.gols_visitante, f.nome from partida p join edicao e using(edicao_id) join competicao co using(competicao_id) join fase f on f.fase_id=p.fase_id
        where co.slug=? and p.fonte_id like 'rsssf:%' order by e.ano_inicio, p.data""", (slug,)):
    if not todas and not re.search(r"final|desempate|liguilla|playoff|semifinal", fase, re.I):
        continue
    pag = fid.split(":")[1]; n = int(re.match(r"\d+", fid.split(":")[2]).group())
    if pag not in cache:
        L = ler_rsssf.linhas(pag); cur = None; ult = []
        for l in L:
            mm = RX1.search(l) or RX2.match(l)
            if mm and not re.search(r"\d\s*-\s*\d", l.split("[")[0] if "[" in l else l):
                cur = (MES[mm.group(1).lower()[:3]], int(mm.group(2)))
            ult.append(cur)
        cache[pag] = ult
    d = cache[pag][n] if n < len(cache[pag]) else None
    if not d or not data:
        continue
    if (int(data[5:7]), int(data[8:10])) == d:
        n_ok += 1
    else:
        n_dif += 1
        print(f"{temp:9} {fase:28} {nome[m]} {gm}-{gv} {nome[v]}  banco={data}  página={d[0]:02d}-{d[1]:02d}  ({fid})")
print("iguais", n_ok, "diferentes", n_dif)
