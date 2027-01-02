"""BR34: trechos de uma página da RSSSF em cache (texto puro) em volta das linhas que casam com um padrão.
Uso: python -B -I pag.py <arquivo> <regex> [linhas depois=16] [linhas antes=0]"""
import html, re, sys
sys.stdout.reconfigure(encoding="utf-8")
b = open(sys.argv[1], "rb").read()
try:
    t = b.decode("utf-8")
except UnicodeDecodeError:
    t = b.decode("latin-1")
t = re.sub(r"(?i)<br\b[^>]*>", "\n", t)
t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").expandtabs(8)
L = t.splitlines()
dep = int(sys.argv[3]) if len(sys.argv) > 3 else 16
ant = int(sys.argv[4]) if len(sys.argv) > 4 else 0
for k, l in enumerate(L):
    if re.search(sys.argv[2], l):
        print(f"--- linha {k}")
        print("\n".join(L[max(0, k - ant):k + dep]))
