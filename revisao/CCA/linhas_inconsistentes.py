"""Linhas de tabela das páginas da RSSSF (asli, nasl, CSL) em que J != V+E+D: o leitor da coleta (tabelas_texto) as descarta."""
import re, sys, html, os
STRICT = int(os.environ.get("STRICT", "1"))
sys.stdout.reconfigure(encoding="utf-8")
for arq in sys.argv[1:]:
    t = html.unescape(re.sub(r"<[^>]+>", "", open(arq, encoding="latin-1").read()))
    ano = ""
    for n, l in enumerate(t.splitlines()):
        s = l.strip()
        if re.match(r"^(19|20)\d\d(/\d\d|-\d\d)?( \(.*\))?$", s): ano = s
        m = re.match(r"^\s*([A-Za-z&'./()\- ]*?[A-Za-z.)])\s*((?:\d{1,3}\s+){3,10}\d{1,3})\s*(\.\d{3})?\s*$", l)
        if m:
            nums = [int(x) for x in m.group(2).split()]
            if len(nums) >= 4:
                j, v, e, d = nums[:4]
                if v + e + d != j and not (STRICT==0 and v + d == j):
                    print(arq.split("/")[-1], n, ano, "|", l.strip())
