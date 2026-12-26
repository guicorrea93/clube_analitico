"""RC6 (AS9): D-228 na uae-1 (c7c6d4385) pela página da RSSSF (uae98, uae00): jogos sob cabeçalho de vários dias
("[Sep 11-15]", "[Oct 2,3]") x jogos do pacote sem data com "data entre". Só leitura.
Uso: python -I revisao/RC6/AS9/d228_uae.py   Saída: revisao/RC6/AS9/d228_uae.txt
"""
import collections, csv, io, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
MES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
CAB = re.compile(r"\[([A-Z][a-z]{2} \d[^\]]*)\]")
JOGO = re.compile(r"^\s*([A-Za-z'\.\- ]+?)\s+(\d+)-(\d+)\s+([A-Za-z'\.\- ]+?)\s*(\[[^\]]*\])?\s*$")


def ndias(txt):
    """Quantos dias o cabeçalho cobre (1 = dia simples)."""
    n, mes = 0, None
    for parte in re.split(r",\s*", txt):
        m = re.match(r"(?:([A-Z][a-z]{2})\s+)?(\d+)(?:\s*-\s*(?:([A-Z][a-z]{2})\s+)?(\d+))?", parte.strip())
        if not m:
            continue
        n += 2 if m.group(4) else 1
    return n


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    par = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", "c7c6d4385:data/coleta/uae-1/pacote/partidas.csv"],
                                                         cwd=RAIZ, capture_output=True).stdout.decode("utf-8-sig"))))
    base = {p["id"]: p for p in csv.DictReader(io.StringIO(subprocess.run(["git", "show", "e0afcd3af:data/coleta/uae-1/pacote/partidas.csv"],
                                                                        cwd=RAIZ, capture_output=True).stdout.decode("utf-8-sig")))}
    o = []
    for temp, arq in (("1997/98", "uae98.html"), ("1999/00", "uae00.html")):
        linhas = (RAIZ / "data/coleta/uae-1/rsssf" / arq).read_text(encoding="latin-1").splitlines()
        cab, cont, placares = None, collections.Counter(), collections.Counter()
        for ln in linhas:
            if re.search(r"President's Cup|Second Level|Third Level|Division One|^Cups ", ln):
                break
            j = JOGO.match(ln)
            if j:
                proprio = j.group(5) and CAB.search(j.group(5))
                n = ndias(proprio.group(1)) if proprio else (ndias(cab) if cab else 0)
                k = "intervalo" if n > 1 else "dia simples" if n == 1 else "sem data"
                cont[k] += 1
                if k == "intervalo":
                    placares[(j.group(2), j.group(3))] += 1
                continue
            m = CAB.search(ln)
            if m:
                cab = m.group(1)
            elif re.match(r"\s*Round", ln):
                cab = None
        ps = [p for p in par if p["temporada"] == temp]
        c = collections.Counter(("intervalo" if "data entre" in p["observacao"] else "-", "com data" if p["data"] else "sem data") for p in ps)
        pk = collections.Counter((p["gols_mandante"], p["gols_visitante"]) for p in ps if "data entre" in p["observacao"])
        perdeu = [p["id"] for p in ps if base.get(p["id"], {}).get("data") and not p["data"] and "data entre" not in p["observacao"]]
        o.append(f"== {temp} ({arq}): página {dict(cont)}; pacote {dict(c)}; placares sob intervalo página-pacote {dict(placares - pk)} "
                 f"pacote-página {dict(pk - placares)}; perderam a data sem intervalo: {perdeu}")
    txt = "\n".join(o)
    (Path(__file__).parent / "d228_uae.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
