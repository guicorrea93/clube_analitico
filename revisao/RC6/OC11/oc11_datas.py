# RC6 / OC11 (29/12/2026): reconferência da parte 2 (16520fc98, datas da D-228) nas 15 ligas + asa-1, van-1, van-2.
# Para cada jogo com referência rsssf:<página>:<linha>, acha na página (rsssf_oce.texto) o cabeçalho de data que vale para
# ele e compara com o pacote NO COMMIT (16520fc98), com o pacote de antes da parte 2 (16520fc98^) e com a base do site.
# Copiado de revisao/RC6/OC8/d228_cabecalhos.py (com 3 dias ou mais, o mês trocado e a "data do ogol").
# Só leitura. Rodar da raiz: python -I revisao/RC6/OC11/oc11_datas.py
import csv, glob, io, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path
sys.path.insert(0, str(Path("coleta/comum-oceania").resolve()))
import rsssf_oce  # noqa: E402  (só texto(), que lê a página local)

CUR = "16520fc98"
ANT = "16520fc98^"
BASE = {"tah-1": "6f89ec133", "tah-2": "6f89ec133", "tah-copa": "6f89ec133", "nzl-1": "6f89ec133",
        "nzl-2": "fcad2ea49", "nzl-copa": "fcad2ea49", "tga-1": "fcad2ea49", "fij-1": "fcad2ea49", "cok-1": "fcad2ea49",
        "ncl-1": "fcad2ea49", "fij-copa": "66d93b539", "sam-1": "66d93b539", "ncl-copa": "ea6b1c5a1",
        "sol-1": "fe0dc4e07", "png-1": "fe0dc4e07", "asa-1": "54b4adaf9", "van-1": "66d93b539", "van-2": "fcad2ea49"}
LIGAS = list(BASE)
SAIDA = "revisao/RC6/OC11/oc11_datas_saida.txt"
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


def ler(slug, rev):
    c = f"data/coleta/{slug}/pacote/partidas.csv"
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig")))) if not r.returncode else []


def tipo_data(d):
    d0 = re.sub(r"^[\s?]+", "", d.strip())
    if re.match(r"(early|mid|late|end of|beginning of|start of)\b", d0, re.I):
        return "vaga", None, None
    m = re.match(rf"({M})[a-z]*\.?\s+(\d{{1,2}})((?:\s*(?:-|–|/|,|&|and)\s*(?:(?:{M})[a-z]*\.?\s+)?\d{{1,2}}(?![\d:.]))*)\s*(\?)?", d0, re.I)
    if not m:
        return "outro", None, None
    m1, d1 = MES[m.group(1)[:3].lower()], int(m.group(2))
    if m.group(3):
        partes = re.findall(rf"(?:({M})[a-z]*\.?\s+)?(\d{{1,2}})", m.group(3), re.I)
        m2 = m1
        for mm, dd in partes:
            if mm:
                m2 = MES[mm[:3].lower()]
        d2 = int(partes[-1][1])
        if (m2, d2) <= (m1, d1) and m2 == m1:
            return "unica-com-numero", (m1, d1), None   # "Nov 18, 14:00" etc.
        return ("intervalo" if m2 == m1 else "intervalo-2meses"), (m1, d1), (m2, d2)
    return ("unica?" if m.group(4) else "unica"), (m1, d1), None


def cabecalho(ls, n):
    s = ls[n]
    mm = PLACAR.search(s)
    if mm:
        for x in DATA_EM.finditer(s[mm.end():]):
            return n, "jogo", x.group(1)
    for j in range(n - 1, max(-1, n - 500), -1):
        s = ls[j].strip()
        if not s:
            continue
        if PLACAR.search(" " + re.sub(r"[\[(][^\])]*[\])]", "", s) + " "):
            continue
        x = DATA_EM.search(s)
        if x and len(s) < 90:
            so = not re.sub(r"[\[(][^\])]*[\])]", "", s).strip(" :.?")
            return j, ("linha" if so else "titulo"), x.group(1)
    return None, "nenhum", ""


NOTA = re.compile(r"entre (\d+)(?:/(\d+))? e (\d+)/(\d+)")


def main():
    L = []
    for slug in LIGAS:
        b = ler(slug, CUR)
        an = {(p["temporada"], p["fonte_id"]): p for p in ler(slug, ANT)}
        ba = {(p["temporada"], p["fonte_id"]): p for p in ler(slug, BASE[slug])}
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
            n0 = int(n); n = None
            # as copas e a tah-2 contam as linhas com outro começo (o ler.py próprio): tenta o mesmo placar 0, +2, +1, -1 linhas abaixo
            for d in (0, 2, 1, -1, 3):
                k = n0 + d
                if 0 <= k < len(ls):
                    pl = f"{p['gols_mandante']}-{p['gols_visitante']}"
                    if (p["gols_mandante"] and re.search(rf"(?<!\d){p['gols_mandante']}\s*-\s*{p['gols_visitante']}(?!\d)", ls[k])) or                             (not p["gols_mandante"] and re.search(r"\s(bt|lt|awd|w/?o|-)\s", " " + ls[k] + " ")):
                        n = k; break
            if n is None:
                cont["linha desalinhada"] += 1; continue
            j, onde, cab = cabecalho(ls, n)
            t, x1, x2 = tipo_data(cab) if cab else ("nenhum", None, None)
            obs = p["observacao"]; a = an.get((p["temporada"], p["fonte_id"]), {}); s0 = ba.get((p["temporada"], p["fonte_id"]), {})
            me = NOTA.search(obs)
            if t.startswith("intervalo"):
                if p["data"]:
                    r = "INTERVALO COM DATA"
                    if "data do ogol (a RSSSF dá só o intervalo" in obs: r += " (ogol dentro, D-245)"
                    elif slug == "nzl-copa" and "data da RSSSF" not in obs: r += " (outra fonte: Wikipédia/UNZS)"
                    elif "ogol" in p["fonte_id"]: r += " (ogol SEM a nota)"
                    elif re.search(r"wikip|ogol|unzs|ultimatenz|ftf", obs, re.I): r += " (outra fonte na nota)"
                elif not me:
                    r = "intervalo sem data, SEM a nota"
                else:
                    nota = (int(me.group(1)), int(me.group(2) or me.group(4)), int(me.group(3)), int(me.group(4)))
                    certo = (x1[1], x1[0], x2[1], x2[0])
                    r = "intervalo ok" if nota == certo else "intervalo NOTA DIFERENTE"
            elif t in ("unica", "unica?", "unica-com-numero"):
                if not p["data"]:
                    r = f"ÚNICA({t}) SEM DATA"
                elif me and "ogol" not in obs:
                    r = "ÚNICA com nota 'entre'"
                else:
                    r = "única com data"
            else:
                r = f"{t}" + (" com data" if p["data"] else " sem data") + (" + nota 'entre'" if me else "")
            if a.get("data") and not p["data"]:
                r += " | PERDEU NA PARTE 2"
            elif a and a.get("data") != p["data"]:
                r += " | data mudou na parte 2"
            elif a and a.get("observacao") != obs:
                r += " | nota mudou na parte 2"
            if s0.get("data") and not p["data"] and "PERDEU" not in r:
                r += " | sem data desde a base"
            cont[r] += 1
            ex[r].append(f"{p['temporada']} {p['id']} {p['fase'][:18]}: {p['data'] or '-'} (ant {a.get('data','?') or '-'}; site {s0.get('data','?') or '-'}) {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} {p['visitante']} | {stem} l.{n} cab l.{j} {onde}: [{cab[:40]}] | obs {obs[:120]!r}")
        L.append(f"===== {slug}: " + "; ".join(f"{k}: {v}" for k, v in sorted(cont.items())))
        for k in sorted(ex):
            lim = 4 if k in ("única com data", "intervalo ok", "intervalo ok | sem data desde a base", "nenhum sem data", "nenhum com data", "outro com data", "outro sem data") else 80
            L.append(f"  -- {k} ({len(ex[k])})")
            L += ["     " + e for e in ex[k][:lim]]
    open(SAIDA, "w", encoding="utf-8").write("\n".join(L))
    for l in L:
        if l.startswith("====="):
            print(l)


if __name__ == "__main__":
    main()
