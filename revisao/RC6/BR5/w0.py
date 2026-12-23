# W.O. escrito "W0-0" / "0-W0" (com o algarismo zero) nas páginas da RSSSF Brasil das coletas do grupo: estão no pacote?
# Uso: python -I revisao/RC6/BR5/w0.py -> revisao/RC6/BR5/w0_saida.txt
import sys, os, re, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pacotes import jogos, RAIZ, SLUGS

SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "w0_saida.txt")
out = []
for slug in SLUGS:
    for f in sorted(glob.glob(os.path.join(RAIZ, "data", "coleta", slug, "rsssfbrasil", "*.htm"))):
        t = re.sub(r"<[^>]+>", "", open(f, encoding="latin-1").read())
        ls = [l.strip() for l in t.splitlines() if re.search(r"\bW0-0|0-W0\b", l)]
        if not ls:
            continue
        m = re.search(r"(\d{4})", os.path.basename(f))
        ano = m.group(1)
        J = [p for p in jogos(slug) if p["temporada"].startswith(ano)]
        esp = [p for p in J if p["resultado_especial"]]
        out.append(f"{slug} {os.path.basename(f)}: 'W0' na página {len(ls)} | jogos com resultado_especial no pacote {len(esp)} "
                   f"| fontes {sorted(set(p['fonte'] for p in J))}")
        for l in ls:
            out.append("     página: " + l[:90])
        for p in esp:
            out.append(f"     pacote: {p['data']} {p['mandante']} - {p['visitante']} [{p['resultado_especial']}] {p['observacao'][:60]}")
open(SAIDA, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(x for x in out if not x.startswith("     ")))
