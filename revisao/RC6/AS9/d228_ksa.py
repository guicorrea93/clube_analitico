"""RC6 (AS9): D-228/D-245 na ksa-1 (a7661e6c0) pela página da RSSSF (sau98, sau00) e pelo ogol guardado da coleta.
Conta os jogos sob cabeçalho de vários dias na página e confere com o pacote: sem data + "data entre", ou dia do ogol
dentro do intervalo (o ogol dá aquele dia àquele jogo). Só leitura.
Uso: python -I revisao/RC6/AS9/d228_ksa.py   Saída: revisao/RC6/AS9/d228_ksa.txt
"""
import collections, csv, io, json, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
MES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
CAB = re.compile(r"\[((?:[A-Z][a-z]{2} [\d, ]+(?:-\s*\d+)?)(?:,\s*[A-Z][a-z]{2} [\d, ]+)*)\]")
JOGO = re.compile(r"^\s*([A-Za-z'\- ]+?)\s+(\d+)-(\d+)\s+([A-Za-z'\- ]+?)\s*(\[.*\])?\s*$")


def dias(txt, ano0, ano1):
    out, mes = [], None
    for parte in re.split(r",\s*", txt):
        m = re.match(r"([A-Z][a-z]{2})\s+(\d+)", parte)
        if m:
            mes, d = MES[m.group(1)], int(m.group(2))
        elif parte.strip().isdigit() and mes:
            d = int(parte)
        else:
            continue
        out.append((ano0 if mes >= 7 else ano1, mes, d))
    return out


def pagina(arq, ano0, ano1):
    linhas = (RAIZ / "data/coleta/ksa-1/rsssf" / arq).read_text(encoding="latin-1").splitlines()
    cab, jogos = None, []
    for ln in linhas:
        if re.match(r"\s*(Table|Final Table|Promoted|Playoffs|Semifinals|CROWN|Federation|Second Level)", ln):
            if "Table" in ln and jogos:
                break
        m = CAB.search(ln)
        if m and not JOGO.match(ln):
            cab = dias(m.group(1), ano0, ano1)
            continue
        if re.match(r"\s*Round", ln) and not m:
            cab = None
            continue
        j = JOGO.match(ln)
        if j:
            proprio = j.group(5)
            d = dias(proprio.strip("[]"), ano0, ano1) if proprio and CAB.search(proprio) else None
            jogos.append((j.group(1).strip(), j.group(4).strip(), int(j.group(2)), int(j.group(3)), d or cab, bool(d)))
    return jogos


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    par = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", "a7661e6c0:data/coleta/ksa-1/pacote/partidas.csv"],
                                                         cwd=RAIZ, capture_output=True).stdout.decode("utf-8-sig"))))
    o = []
    for temp, arq, a0, a1, ogol in (("1997/98", "sau98.html", 1997, 1998, None), ("1999/00", "sau00.html", 1999, 2000, "2000.json")):
        js = pagina(arq, a0, a1)
        multi = [j for j in js if j[4] and len(j[4]) > 1]
        simp = [j for j in js if j[4] and len(j[4]) == 1]
        sem = [j for j in js if not j[4]]
        o.append(f"== {temp} ({arq}): jogos da fase de liga na página {len(js)}; sob intervalo {len(multi)}; com dia simples {len(simp)};"
                 f" sem cabeçalho de data {len(sem)}")
        liga = [p for p in par if p["temporada"] == temp and p["fase"] == "Liga"]
        c = collections.Counter()
        for p in liga:
            ob = p["observacao"]
            c[("intervalo" if "data entre" in ob else "-", "com data" if p["data"] else "sem data")] += 1
        o.append(f"   pacote (Liga): {dict(c)}")
        # gols por (placar) para casar página x pacote: por rodada não dá (nomes); casa pelo par de placares por intervalo
        pk = collections.Counter()
        for p in liga:
            m = re.search(r"data entre (\d+)(?:/(\d+))? e (\d+)/(\d+)", p["observacao"])
            if m:
                pk[(m.group(1), m.group(3), m.group(4), p["gols_mandante"], p["gols_visitante"])] += 1
        pg = collections.Counter()
        for j in multi:
            d0, d1 = j[4][0], j[4][-1]
            pg[(str(d0[2]), str(d1[2]), f"{d1[1]:02d}", str(j[2]), str(j[3]))] += 1
        o.append(f"   (intervalo, placar) na página e não no pacote: {dict(pg - pk)}")
        o.append(f"   (intervalo, placar) no pacote e não na página: {dict(pk - pg)}")
        if ogol:
            og = json.loads((RAIZ / "data/coleta/ksa-1/ogol" / ogol).read_text(encoding="utf-8"))
            porplac = collections.defaultdict(list)
            for g in og:
                porplac[(g["gols_mandante"], g["gols_visitante"])].append(g)
            ok = ruim = 0
            for p in liga:
                ob = p["observacao"]
                if "data entre" not in ob:
                    continue
                cand = [g for g in porplac[(int(p["gols_mandante"]), int(p["gols_visitante"]))]
                        if p["mandante"].split()[0].replace("Al-", "")[:4].lower() in g["mandante"].lower().replace("al-", "")
                        or p["visitante"].split()[0].replace("Al-", "")[:4].lower() in g["visitante"].lower().replace("al-", "")]
                if p["data"]:
                    if "dia do ogol" in ob and any(g["data"] == p["data"] for g in cand):
                        ok += 1
                    else:
                        ruim += 1
                        o.append(f"   ? {p['id']} {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']}: ogol {[(g['data'], g['mandante'], g['visitante']) for g in cand]} | {ob[:120]}")
                else:
                    m = re.search(r"o ogol dá (\d\d)/(\d\d)/(\d{4})", ob)
                    if m and not any(g["data"] == f"{m.group(3)}-{m.group(2)}-{m.group(1)}" for g in cand):
                        o.append(f"   ? sem data {p['id']}: a nota diz ogol {m.group(0)}, ogol tem {[(g['data'], g['mandante'], g['visitante']) for g in cand]}")
            o.append(f"   com dia do ogol: confere com o ogol {ok}, não confere {ruim}")
    txt = "\n".join(o)
    (Path(__file__).parent / "d228_ksa.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
