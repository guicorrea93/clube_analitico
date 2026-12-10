# CZE1-002 (RC5): o leitor da RSSSF (coleta/cze-1/rsssf_cze.jogos) aceita como data a linha de autor de um gol só
# ("[Janda 82]" -> jan 82; "[Mares 69]" -> mar 69). Esta varredura lista os jogos que herdam essa "data".
import sys; sys.stdout.reconfigure(encoding="utf-8")
import re, datetime
from pathlib import Path
sys.path.insert(0, "coleta/cze-1")
import rsssf_cze as R
MES = {m: i for i, m in enumerate(["jan","feb","mar","apr","may","jun","jul","aug","sep","oct","nov","dec"], 1)}
LONGO = {"january","february","march","april","may","june","july","august","september","sept","october","november","december"}
tot = inval = 0
for arq in sorted(Path("data/coleta/cze-1/rsssf").glob("tsje*.html")):
    n = arq.stem[4:]
    if not n.isdigit():
        continue
    a = (int(n) if len(n) == 4 else (1900 + int(n) if int(n) > 50 else 2000 + int(n))) - 1
    if a > 2008:
        continue   # o importador só troca a data até 2008/09
    rod, falsa = None, None
    for l in R.texto(arq).split("\n"):
        s = l.strip()
        m = re.match(r"(?i)^round\s+(\d+)\b", s)
        if m:
            rod, falsa = m.group(1), None; continue
        m = re.match(r"^\[([A-Za-z]{3})(\w*)\s+(\d{1,2})\]$", s)
        if m and rod:
            w = (m.group(1) + m.group(2)).lower()
            falsa = s if (m.group(1).lower() in MES and len(w) > 3 and w not in LONGO) else None
            continue
        if falsa and (R.JOGO.match(l) or R.JOGO2.match(l)) and not re.match(r"^\s*\d+\.", l):
            mm = re.match(r"^\[([A-Za-z]{3})\w*\s+(\d{1,2})\]$", falsa)
            mes = MES[mm.group(1).lower()]; d = f"{a + (1 if mes < 7 else 0)}-{mes:02d}-{int(mm.group(2)):02d}"
            try:
                datetime.date.fromisoformat(d); ok = "válida (errada)"
            except ValueError:
                ok = "INVÁLIDA"; inval += 1
            tot += 1
            print(f"{a}/{str(a+1)[2:]} R{rod} {d} {ok} <- linha {falsa!r}: {s}")
print("jogos com data tirada de linha de autor:", tot, "| inválidas:", inval)
