# RC6 / OC7: confere as datas novas da nzl-copa (NZLC-014, fa25fa5c: "data da RSSSF" quando falta a da Wikipédia).
# Para cada jogo com "data da RSSSF", acha na página da RSSSF a linha do jogo (fonte_id rsssf:nzXX:N) e o título da rodada
# (ou a linha só de data) logo acima, e compara a data gravada com o colchete. Só leitura.
# Rodar da raiz do projeto: python -I revisao/RC6/OC7/nzlc_datas_rsssf.py
import csv, re, sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce  # noqa: E402  (só a função texto(), que lê a página local)

RS = Path("data/coleta/nzl-copa/rsssf")
MES = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}
TIT = re.compile(r"^\s*(Preliminary Round|Qualifying Round|Round \w+|\d+(?:st|nd|rd|th) Round|(First|Second|Third|Fourth|Fifth|Sixth) Round|"
                 r"Quar?ter[- ]?finals?|Semi[- ]?finals?|Final|Replays?|Competition Proper|Last 16|Round of 16)\b", re.I)
PLACAR = re.compile(r"\d\s*-\s*\d|\bw/?o\b|\bbt\b|\blt\b|\bwbd\b|\blbd\b|\bbye\b", re.I)
TEM_DATA = re.compile(r"\b(?:" + "|".join(MES) + r")[a-z]*\.?\s+\d", re.I)
SAIDA = "revisao/RC6/OC7/nzlc_datas_rsssf_saida.txt"
cache = {}


def pagina(stem):
    if stem not in cache:
        cache[stem] = rsssf_oce.texto(RS / f"{stem}.html")
    return cache[stem]


def cabecalho(ls, i):
    """Título de rodada ou linha só de data mais próxima acima da linha i."""
    for j in range(i - 1, max(0, i - 400), -1):
        s = ls[j].strip()
        if not s:
            continue
        fora = re.sub(r"\[[^\]]*\]", "", s)
        if TIT.match(s) and not PLACAR.search(fora):
            return j, s
        if s.startswith("[") and s.endswith("]") and not fora.strip() and TEM_DATA.search(s):
            return j, s
    return None, ""


def datas_do(s):
    m = re.search(r"\[([^\]]*)\]", s)
    if not m:
        return "sem", []
    d = m.group(1)
    out = []
    for mes, dia, resto in re.findall(r"([A-Za-z]{3})[a-z]*\.?\s+(\d{1,2})((?:\s*[-,&/]\s*\d{1,2}(?!\d))*)", d):
        if mes.lower() not in MES:
            continue
        out.append((MES[mes.lower()], int(dia)))
        for x in re.findall(r"\d{1,2}", resto):
            out.append((MES[mes.lower()], int(x)))
    if not out:
        return "sem", []
    if len(out) == 1:
        return "unica", out
    if re.search(r"\d\s*-\s*(?:[A-Za-z]{3}\s+)?\d", d):
        return "intervalo", out
    return "lista", out


def main():
    ps = list(csv.DictReader(open("data/coleta/nzl-copa/pacote/partidas.csv", encoding="utf-8-sig")))
    L, cont, ex = [], Counter(), defaultdict(list)
    for p in ps:
        obs = p["observacao"]
        if not p["data"] or "data da RSSSF" not in obs:
            continue
        ref = next((r for r in p["fonte_id"].split("|") if r.startswith("rsssf:")), None)
        if not ref:
            cont["sem ref rsssf"] += 1
            continue
        _, stem, n = ref.split(":")
        ls = pagina(stem)
        j, cab = cabecalho(ls, int(n))
        tipo, ds = datas_do(cab)
        y, mo, da = map(int, p["data"].split("-"))
        aprox = "data aproximada" in obs
        if tipo == "unica":
            res = "ok" if (mo, da) == ds[0] else "DIFERENTE"
        elif tipo == "sem":
            res = "HERDADA (título sem data)"
        else:
            res = f"{tipo} (1º dia)" if (mo, da) == ds[0] else f"{tipo} DIFERENTE"
            if (mo, da) == ds[0] and not aprox:
                res += " sem nota aproximada"
        cont[res] += 1
        ex[res].append(f"{p['temporada']} {p['id']} {p['fase']}: {p['data']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} "
                       f"{p['visitante']} | {stem} l.{n} título l.{j}: {cab[:60]!r} | obs {obs[:90]!r}")
    L.append("Jogos da nzl-copa com 'data da RSSSF', pelo título da rodada na página: " + str(dict(cont)))
    por_ano = defaultdict(Counter)
    for k, v in ex.items():
        for e in v:
            por_ano[k][e[:4]] += 1
    for k in sorted(ex):
        L.append(f"\n== {k}: {len(ex[k])} jogos; por edição {dict(sorted(por_ano[k].items()))}")
        L += ["  " + e for e in ex[k][: (400 if k != 'ok' else 15)]]
    ap = Counter(p["temporada"] for p in ps if "data aproximada" in p["observacao"])
    L.append(f"\nnzl-copa: jogos com 'data aproximada' (D-228: devem ficar sem data): {sum(ap.values())} {dict(sorted(ap.items()))}")
    open(SAIDA, "w", encoding="utf-8").write("\n".join(L))
    for k in sorted(ex):
        print(k, len(ex[k]), dict(sorted(por_ano[k].items())))
    print(L[-1])


main()
