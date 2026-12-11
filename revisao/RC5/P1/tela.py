# uso: python tela.py <nome> <url-relativa> [larg] [shot|dom|ambos]
import subprocess, sys, os, re, html
S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5\P1"
CH = r"C:/Program Files/Google/Chrome/Application/chrome.exe"
def rodar(nome, rel, larg="1400", modo="ambos"):
    url = "https://clubeanalitico.pages.dev/" + rel
    base = [CH, "--headless=new", "--disable-gpu", "--user-data-dir=" + os.path.join(S, os.environ.get("PERFIL", "chrome-perfil")),
            "--window-size=%s,900" % larg, "--virtual-time-budget=8000"]
    out = {}
    if modo in ("dom", "ambos"):
        r = subprocess.run(base + ["--dump-dom", url], capture_output=True, timeout=120)
        dom = r.stdout.decode("utf-8", "replace")
        open(os.path.join(S, "dom_" + nome + ".html"), "w", encoding="utf-8").write(dom)
        out["dom"] = dom
    if modo in ("shot", "ambos"):
        subprocess.run(base + ["--screenshot=" + os.path.join(S, "tela_" + nome + ".png"), url], capture_output=True, timeout=120)
    return out
def texto(dom, ini=None, n=3000):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", dom, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t); t = html.unescape(re.sub(r"\s+", " ", t))
    if ini and ini in t: t = t[t.index(ini):]
    return t[:n]
if __name__ == "__main__":
    a = sys.argv[1:]
    o = rodar(a[0], a[1], a[2] if len(a) > 2 else "1400", a[3] if len(a) > 3 else "ambos")
    if "dom" in o: print(texto(o["dom"], a[4] if len(a) > 4 else None))
