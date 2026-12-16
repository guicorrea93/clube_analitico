# RC6 / EU4: no leitor novo da RSSSF do cze-1 (RC5-041), jogos que herdam a data de um cabeçalho anterior porque o
# cabeçalho do bloco deles não é "[Mmm d]" (ex.: "[Mar 11-12]"). Lista temporada, rodada, jogo, data herdada e o
# cabeçalho ignorado, para cruzar com o pacote.
# Uso: python -I revisao/RC6/EU4/cze_cabecalhos.py   (raiz do projeto)
import sys; sys.stdout.reconfigure(encoding="utf-8")
import re, csv
from pathlib import Path
sys.path.insert(0, str(Path("coleta/cze-1").resolve()))
import rsssf_cze as R  # noqa: E402

MES = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?"
pac = list(csv.DictReader(open("data/coleta/cze-1/pacote/partidas.csv", encoding="utf-8")))
idx = {}
for p in pac:
    idx.setdefault((p["temporada"], p["rodada"]), []).append(p)
tot = 0
for arq in sorted(Path("data/coleta/cze-1/rsssf").glob("tsje*.html")):
    y = arq.stem[4:]
    if not y.isdigit():
        continue
    a = int(y) if len(y) == 4 else (1900 + int(y) if int(y) > 50 else 2000 + int(y))
    ano = a - 1   # início da temporada
    if ano > 2008:
        continue
    t = R.texto(arq)
    rodada, hdr, aceito = None, None, False
    em = False
    for l in t.split("\n"):
        s = l.strip()
        if re.match(r"(?i)^round\s+(\d+)\b", s):
            rodada = int(re.match(r"(?i)^round\s+(\d+)", s).group(1)); hdr, aceito, em = s, False, True
            continue
        if em and R.FIM_LIGA.match(s):
            break
        mw = re.match(r"^\[([A-Za-z]+)\.?\s+\d", s)
        if em and not l.startswith(" ") and mw and R.mes_de(mw.group(1)):
            hdr = s
            aceito = bool(re.match(r"^\[([A-Za-z]+)\.?\s+(\d{1,2})\]$", s) and R.mes_de(re.match(r"^\[([A-Za-z]+)", s).group(1)))
            if not aceito:
                rod_hdr = rodada
            continue
        m = R.JOGO.match(l) if em else None
        if m and not re.match(r"^\s*\d+\.", l) and not aceito and hdr and hdr.startswith("[") and rodada:
            tem = f"{ano}/{str(ano + 1)[2:]}"
            temp = f"{ano}/{ano + 1:02d}"[:4] + "/" + f"{(ano + 1) % 100:02d}"
            cands = [p for p in idx.get((temp, str(rodada)), []) if "RSSSF" in (p["observacao"] or "")]
            print(f"{temp} R{rodada} {m.group(1).strip()} {m.group(2)}-{m.group(3)} {m.group(4).strip()} | cabeçalho ignorado {hdr!r}")
            tot += 1
print("jogos sob cabeçalho ignorado:", tot)
