"""Resume saida_fn_CE_GO_SC_BA_PE.txt: por década, datas faltando no pacote, diferenças de 1 dia e maiores; lista os
placares diferentes em saida_fn_placares.txt e as datas diferentes (>1 dia) em saida_fn_datas.txt."""
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
AQUI = Path(__file__).resolve().parent
cur = None; st = defaultdict(Counter); plac = []; datas = []


def d(s):
    try:
        return date(int(s[:4]), int(s[5:7]), int(s[8:10]))
    except Exception:
        return None


for l in open(AQUI / "saida_fn_CE_GO_SC_BA_PE.txt", encoding="utf-8"):
    m = re.match(r"(bra-\S+) (\S+):", l)
    if m:
        cur = (m.group(1), m.group(2)); continue
    m = re.match(r"\s+(PLACAR|data  ) (\S*) ?(.*?) \| FN (\S+) (.*)", l)
    if m and cur:
        tipo, dp, resto, dfn, _ = m.groups()
        dec = cur[0] + " " + cur[1][:3] + "0s"
        if tipo == "PLACAR":
            plac.append("%s %s %s" % (cur[0], cur[1], l.strip()))
        a, b = d(dp), d(dfn)
        if not a:
            st[dec]["pac_sem_data"] += 1
        elif not b:
            st[dec]["fn_sem_data"] += 1
        elif a == b:
            pass
        elif abs((a - b).days) <= 1:
            st[dec]["dif_1dia"] += 1
        else:
            st[dec]["dif_maior"] += 1
            datas.append("%s %s %s" % (cur[0], cur[1], l.strip()))
for k in sorted(st):
    print(k, dict(st[k]))
(AQUI / "saida_fn_placares.txt").write_text("\n".join(plac) + "\n", encoding="utf-8")
(AQUI / "saida_fn_datas.txt").write_text("\n".join(datas) + "\n", encoding="utf-8")
print(len(plac), len(datas))
