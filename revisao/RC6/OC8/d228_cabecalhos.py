# RC6 / OC8: D-228 nas 13 competições. Para cada jogo com referência rsssf:<página>:<linha>, acha na página (rsssf_oce.texto)
# o cabeçalho de data que vale para ele (a própria linha do jogo, a linha só de data, o título da rodada ou da fase acima)
# e compara com o pacote atual e com o de a66277554. Só leitura. Rodar da raiz: python -I revisao/RC6/OC8/d228_cabecalhos.py
import csv, glob, io, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce  # noqa: E402  (só texto(), que lê a página local)

L13 = ["nzl-1","nzl-2","nzl-copa","tga-1","fij-1","fij-2","cok-1","tah-1","tah-2","tah-copa","ncl-1","ncl-2","van-2",
       "asa-1","asa-2","asa-copa","cok-copa","fij-copa","kir-1","ncl-copa","png-1","sam-1","sam-2","sam-copa","sol-1","sol-copa","tga-2","tga-copa","tuv-1","tuv-copa","van-1"]
BASE = "a66277554"
SAIDA = "revisao/RC6/OC8/d228_cabecalhos_saida.txt"
M = "jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec"
MES = {m: i for i, m in enumerate(M.split("|"), 1)}
MD = rf"(?:{M})[a-z]*\.?\s+\d{{1,2}}"
DATA_EM = re.compile(rf"[\[(]([^\[\]()]*?\b{MD}[^\[\]()]*)[\])]", re.I)
PLACAR = re.compile(r"\s\d{1,2}\s*-\s*\d{1,2}(\s|$)|\s(?:w/?o|bt|awd)\s", re.I)
cache = {}

def pagina(slug, stem):
    k = (slug, stem)
    if k not in cache:
        fs = [f"data/coleta/{slug}/rsssf/{stem}.html"] + glob.glob(f"data/coleta/*/rsssf/{stem}.html")
        f = next((x for x in fs if Path(x).exists()), None)
        cache[k] = rsssf_oce.texto(Path(f)) if f else None
    return cache[k]

def ler(slug, rev=None):
    c = f"data/coleta/{slug}/pacote/partidas.csv"
    t = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True).stdout.decode("utf-8-sig") if rev else open(c, encoding="utf-8-sig").read()
    return list(csv.DictReader(io.StringIO(t)))

def tipo_data(d):
    """conteúdo do colchete -> (tipo, (mês, d1), (mês2, d2))"""
    d0 = d.strip()
    if re.match(r"(early|mid|late|end of|beginning of|start of)\b", d0, re.I):
        return "vaga", None, None
    m = re.match(rf"({M})[a-z]*\.?\s+(\d{{1,2}})\s*(?:(-|–|/|,|&|and)\s*(?:({M})[a-z]*\.?\s+)?(\d{{1,2}})(?!\d))?\s*(\?)?", d0, re.I)
    if not m:
        return "outro", None, None
    m1, d1 = MES[m.group(1)[:3].lower()], int(m.group(2))
    if m.group(5):
        m2 = MES[m.group(4)[:3].lower()] if m.group(4) else m1
        return ("intervalo" if m.group(4) is None else "intervalo-2meses"), (m1, d1), (m2, int(m.group(5)))
    return ("unica?" if m.group(6) else "unica"), (m1, d1), None

def cabecalho(ls, n):
    s = ls[n]
    # data na própria linha do jogo (depois do placar)
    mm = PLACAR.search(s)
    if mm:
        for x in DATA_EM.finditer(s[mm.end():]):
            return n, "jogo", x.group(1)
    for j in range(n - 1, max(-1, n - 500), -1):
        s = ls[j].strip()
        if not s:
            continue
        if PLACAR.search(" " + re.sub(r"[\[(][^\])]*[\])]", "", s) + " "):
            continue   # outro jogo
        x = DATA_EM.search(s)
        if x and len(s) < 90:
            so = not re.sub(r"[\[(][^\])]*[\])]", "", s).strip(" :.")
            return j, ("linha" if so else "titulo"), x.group(1)
    return None, "nenhum", ""

def main():
    L = []
    geral = Counter()
    for slug in L13:
        b = ler(slug)
        a = {(p["temporada"], p["fonte_id"]): p for p in ler(slug, BASE)}
        cont = Counter(); ex = defaultdict(list)
        for p in b:
            ref = next((r for r in p["fonte_id"].split("|") if r.startswith("rsssf:")), None)
            if not ref:
                continue
            if ref.count(":") != 2:
                cont["ref sem linha"] += 1; continue
            _, stem, n = ref.split(":")
            ls = pagina(slug, stem)
            if ls is None:
                cont["sem página"] += 1; continue
            n = int(n)
            if n >= len(ls) or not (PLACAR.search(" " + ls[n] + " ") or re.search(r"\s(bt|lt|drw|bye|-)\s", " " + ls[n] + " ")):
                cont["linha desalinhada"] += 1; continue
            j, onde, cab = cabecalho(ls, n)
            t, x1, x2 = tipo_data(cab) if cab else ("nenhum", None, None)
            obs = p["observacao"]; ant = a.get((p["temporada"], p["fonte_id"]), {})
            me = re.search(r"data entre (\d+)(?:/(\d+))? e (\d+)/(\d+)", obs)
            if t.startswith("intervalo"):
                if p["data"]:
                    r = "INTERVALO COM DATA"
                    if slug == "nzl-copa" and "data da RSSSF" not in obs: r += " (data de outra fonte: Wikipédia/UNZS)"
                    elif "ogol:" in p["fonte_id"]: r += " (data do ogol)"
                    elif "wikip" in obs.lower() or "ogol" in obs.lower() or "unzs" in obs.lower() or "ultimatenz" in obs.lower(): r += " (outra fonte na nota)"
                elif not me:
                    r = "intervalo sem data, SEM a nota 'data entre'"
                else:
                    nota = (int(me.group(1)), int(me.group(2) or me.group(4)), int(me.group(3)), int(me.group(4)))
                    certo = (x1[1], x1[0], x2[1], x2[0])
                    r = "intervalo ok" if nota == certo else f"intervalo NOTA DIFERENTE"
            elif t in ("unica", "unica?"):
                if not p["data"]:
                    r = "ÚNICA SEM DATA" + (" (perdeu agora)" if ant.get("data") else " (já estava)")
                elif me:
                    r = "ÚNICA com nota 'data entre'"
                else:
                    r = "única com data"
            else:
                r = f"{t}" + (" com data" if p["data"] else " sem data")
                if me: r += " + nota 'data entre'"
            if ant.get("data") and not p["data"]:
                r += " | perdeu agora"
            cont[r] += 1
            ex[r].append(f"{p['temporada']} {p['id']} {p['fase'][:20]}: {p['data'] or '-'} (antes {ant.get('data','?') or '-'}) {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | {stem} l.{n} cab l.{j} {onde}: [{cab[:40]}] | obs {obs[:110]!r}")
        L.append(f"===== {slug}: " + "; ".join(f"{k}: {v}" for k, v in sorted(cont.items())))
        for k in sorted(ex):
            if k in ("única com data", "INTERVALO COM DATA (data de outra fonte: Wikipédia/UNZS)", "INTERVALO COM DATA (data do ogol)", "intervalo ok | perdeu agora", "intervalo ok", "outro com data", "nenhum com data", "nenhum sem data", "outro sem data"):
                lim = 3
            else:
                lim = 60
            L.append(f"  -- {k} ({len(ex[k])})")
            L += ["     " + e for e in ex[k][:lim]]
        geral.update({f"{slug}: {k}": v for k, v in cont.items()})
    open(SAIDA, "w", encoding="utf-8").write("\n".join(L))
    for l in L:
        if l.startswith("====="): print(l)

main()
