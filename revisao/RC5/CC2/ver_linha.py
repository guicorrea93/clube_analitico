"""RC5/CC2: mostra as linhas N-a..N+b de uma página RSSSF da coleta (numeração do leitor = linha do texto sem HTML? confere).
Uso: python -I revisao/RC5/CC2/ver_linha.py slug pagina linha [antes] [depois]"""
import html, re, sys
sys.stdout.reconfigure(encoding="utf-8")
slug, pag, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); a = int(sys.argv[4]) if len(sys.argv) > 4 else 12; b = int(sys.argv[5]) if len(sys.argv) > 5 else 4
raw = open(f"data/coleta/{slug}/rsssf/{pag}.html", "rb").read()
try: t = raw.decode("utf-8")
except UnicodeDecodeError: t = raw.decode("latin-1")
L = t.splitlines()
for i in range(max(0, n - a), min(len(L), n + b)): print(i + 1, re.sub(r"<[^>]+>", "", html.unescape(L[i])))
